"""Finish the supplied narration, captions, music, and foley for the picture."""

import json
from pathlib import Path
import re
import shutil
import subprocess

import numpy as np


PROJECT = Path(__file__).resolve().parent
RAW = PROJECT / 'Raw'
SFX = PROJECT.parent / 'too-big-to-fire' / 'sounds' / 'SFX'
RATE = 48_000
FRAME_COUNT = json.loads((PROJECT / 'Blender' / 'project.json').read_text())['frames']
SAMPLES = FRAME_COUNT * RATE // 30

# Inclusive last token index, approved caption, and optional onset correction
# from the raw waveform when the recognizer assigns timing to a short pause.
CAPTIONS = [
    (2, 'A man in', .14), (4, 'dark sunglasses', None), (6, 'walked into', None),
    (8, 'a bank.', None), (10, 'Three withdrawals', None), (11, 'later,', None),
    (13, 'someone else', None), (15, 'was out', None), (18, 'about $25,000.', None),
    (21, 'That’s the story', 8.12), (23, 'a bank', None), (24, 'employee', None),
    (26, 'told online.', None), (28, 'It starts', None), (29, 'with', None),
    (32, 'a phone call.', None), (34, 'The man', None), (37, 'on the line', None),
    (38, 'says', None), (40, 'his money', None), (42, 'is gone.', None),
    (44, 'His ID', None), (47, 'is missing, too.', None),
    (49, 'The employee', None), (51, 'pulls up', None), (53, 'a withdrawal', None),
    (54, 'slip.', None), (56, '$17,000.', None), (59, 'In the corner,', 20.86),
    (61, 'a note', None), (62, 'says', None), (64, 'the customer', None),
    (67, 'is legally blind.', None), (70, 'Then the man', None), (73, 'on the phone', None),
    (74, 'says,', None), (76, '“I wasn’t', None), (79, 'at the bank', None),
    (81, 'that week.”', None), (83, 'According to', 28.20), (85, 'the account,', None),
    (87, 'the man', None), (90, 'at the counter', None), (91, 'had', None),
    (94, 'the customer’s ID,', None), (96, 'dark glasses,', None), (99, 'and a cane.', None),
    (101, 'The signature', None), (103, 'looked off.', None), (105, 'The manager', None),
    (108, 'had a theory.', None), (110, 'Imagine being', 37.00), (112, 'the teller', None),
    (115, 'about to ask', None), (117, 'the guy', None), (120, 'with the cane', None),
    (124, 'if he’s faking it.', None), (126, 'The slip', None), (128, 'had the', None),
    (130, 'right name', None), (132, 'on it.', None), (135, 'The wrong man', None),
    (137, 'walked away', None), (140, 'with the cash.', None),
]

# Timestamp, Mixkit asset number, relative dB, maximum seconds, stereo pan.
FOLEY = [
    (.04, '1490', -22, .32, 0), (1.56, '2182', -26, .14, -.15),
    (1.93, '2182', -27, .12, -.05), (2.33, '2182', -26, .13, .06),
    (2.73, '2182', -27, .12, .15), (3.16, '2364', -17, .14, 0),
    (5.26, '3005', -23, .25, 0), (5.78, '600', -21, .40, .16),
    (7.71, '1489', -23, .23, -.15), (10.75, '1356', -26, .56, .18),
    (11.27, '2364', -21, .13, .18), (11.58, '1489', -28, .31, .18),
    (14.37, '386', -23, .19, -.12), (16.27, '2364', -22, .12, -.17),
    (18.33, '386', -21, .30, -.17), (18.59, '600', -24, .37, .08),
    (20.43, '1489', -28, .22, 0), (23.79, '675', -25, .53, 0),
    (27.60, '1490', -20, .26, 0), (29.47, '2364', -22, .12, .23),
    (31.54, '1489', -23, .21, .14), (32.72, '2182', -22, .12, -.14),
    (33.61, '386', -25, .18, .21), (35.18, '3005', -26, .22, 0),
    (36.94, '675', -25, .60, 0), (40.63, '386', -22, .18, -.16),
    (42.64, '386', -18, .28, .15), (43.11, '1489', -25, .30, .14),
    (43.84, '2182', -24, .14, .04), (44.23, '2182', -26, .12, .13),
    (44.63, '2182', -27, .12, .23), (45.03, '2182', -32, .09, .31),
]


def normalized(text):
    return re.sub(r'[^a-z\d]', '', text.lower())


def write_captions():
    source = RAW / 'whisper-words.json'
    if not source.is_file():
        shutil.copyfile(RAW / 'words.json', source)
    words = json.loads(source.read_text(encoding='utf-8'))
    captions = []
    first = 0
    for last, caption, onset in CAPTIONS:
        recognized = ' '.join(word['w'] for word in words[first:last + 1])
        if normalized(caption) != normalized(recognized):
            raise ValueError(f'Caption differs from this take at {first}: {recognized!r}')
        start = words[first]['s'] if onset is None else onset
        end = words[last]['e']
        if last == 140:
            end = 44.34  # Sustained word tail measured in the source recording.
        captions.append({'w': caption, 's': start, 'e': end})
        first = last + 1
    assert first == len(words)
    for caption, following in zip(captions, captions[1:]):
        assert caption['s'] < caption['e'] <= following['s'] + .021, caption
    (RAW / 'words.json').write_text(json.dumps(captions, indent=2) + '\n', encoding='utf-8')


def decode(path, filters=None):
    args = ['ffmpeg', '-v', 'error', '-i', str(path)]
    if filters:
        args += ['-af', filters]
    args += ['-ac', '2', '-ar', str(RATE), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.check_output(args), np.float32).reshape(-1, 2).copy()


def gain(db):
    return 10 ** (db / 20)


def rms(samples):
    return float(np.sqrt(np.mean(samples ** 2)))


def mix():
    voice = decode(RAW / 'elevenlabs-narration.mp3',
                   'highpass=f=72,acompressor=threshold=-21dB:ratio=2.7:attack=8:release=78:makeup=2')
    if len(voice) > SAMPLES:
        raise ValueError('The chosen narration exceeds the picture length.')
    voice_rms = rms(voice[np.abs(voice[:, 0]) > .016])
    voice *= gain(-17) / voice_rms
    main = np.zeros((SAMPLES, 2), np.float32)
    main[:len(voice)] = voice
    peak = float(np.max(np.abs(voice)))
    t = np.arange(SAMPLES) / RATE
    music = decode(RAW / 'secret-garden.mp3', 'highpass=f=65')[:SAMPLES]
    music *= gain(-36) / rms(music)
    intensity = 1 - .56 * np.exp(-((t - 37.79) / 3.2) ** 2)
    intensity *= 1 - .34 * np.exp(-((t - 25.52) / 1.4) ** 2)
    intensity *= np.minimum(1, t / .19) * np.minimum(1, (SAMPLES / RATE - t) / .61)
    main += music * intensity[:, None]

    stock = {}
    for seconds, number, level, length, pan in FOLEY:
        if number not in stock:
            source, = SFX.glob(f'{number}_*.mp3')
            stock[number] = decode(source, 'highpass=f=68')
        start = round(seconds * RATE)
        cue = stock[number][:min(round(length * RATE), SAMPLES - start)].copy()
        cue *= peak * gain(level) / np.max(np.abs(cue))
        cue *= (1 - max(0, pan), 1 + min(0, pan))
        fade = min(round(.023 * RATE), len(cue) // 2)
        cue[-fade:] *= np.linspace(1, 0, fade)[:, None]
        main[start:start + len(cue)] += cue

    ffmpeg = ['ffmpeg', '-hide_banner', '-y', '-f', 'f32le', '-ar', str(RATE), '-ac', '2', '-i', '-']
    norm = 'loudnorm=I=-14:TP=-2:LRA=7'
    data = main.tobytes()
    measurement = subprocess.run(ffmpeg + ['-af', norm + ':print_format=json', '-f', 'null', '-'],
                                 input=data, stderr=subprocess.PIPE, check=True).stderr.decode(errors='replace')
    measured = json.loads(measurement[measurement.rfind('{'):measurement.rfind('}') + 1])
    norm += (f':linear=true:measured_I={measured["input_i"]}:measured_TP={measured["input_tp"]}'
             f':measured_LRA={measured["input_lra"]}:measured_thresh={measured["input_thresh"]}'
             f':offset={measured["target_offset"]},aresample=48000,apad,atrim=end_sample={SAMPLES}')
    subprocess.run(ffmpeg + ['-loglevel', 'error', '-af', norm, '-c:a', 'pcm_s24le', str(RAW / 'mix.wav')],
                   input=data, check=True)
    print(f'{SAMPLES / RATE:.3f} seconds; {len(FOLEY)} synchronized foley cues')


if __name__ == '__main__':
    write_captions()
    mix()

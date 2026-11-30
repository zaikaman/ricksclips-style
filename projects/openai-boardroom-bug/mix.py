"""Make caption timings and a stereo master for the supplied ElevenLabs take."""
import json
from pathlib import Path
import subprocess
import wave

import numpy as np


PROJECT = Path(__file__).resolve().parent
RAW = PROJECT / 'Raw'
SOUNDS = PROJECT.parent / 'too-big-to-fire' / 'sounds'
RATE = 48000
SFX = [
    (.14, '1492_cinematic_whoosh_fast_transition', -23, .47),
    (1.72, '1489_air_woosh', -22, .33),
    (4.43, '386_newspaper_falling_to_the_floor', -20, .40),
    (5.12, '2350_magic_sparkle_whoosh', -21, .56),
    (6.40, '2182_wood_hard_hit', -23, .19),
    (8.93, '2364_hard_pop_click', -26, .16),
    (10.35, '675_cartoon_string_suspense', -25, .93),
    (11.70, '2364_hard_pop_click', -26, .18),
    (12.09, '2364_hard_pop_click', -27, .16),
    (12.82, '3005_explainer_video_pops_whoosh_light_pop', -22, .38),
    (15.29, '2364_hard_pop_click', -21, .20),
    (17.40, '1489_air_woosh', -24, .32),
    (19.88, '2876_funny_fail_low_tone', -18, .80),
    (21.26, '675_cartoon_string_suspense', -23, .93),
    (22.22, '386_newspaper_falling_to_the_floor', -24, .25),
    (22.41, '2364_hard_pop_click', -23, .13),
    (22.70, '1489_air_woosh', -24, .28),
    (24.06, '1046_bell_tick_tock_timer', -24, .84),
    (26.71, '3005_explainer_video_pops_whoosh_light_pop', -22, .40),
    (28.76, '2350_magic_sparkle_whoosh', -24, .62),
    (29.98, '600_achievement_bell', -22, .62),
    (31.60, '1133_camera_shutter_click', -25, .21),
    (33.44, '386_newspaper_falling_to_the_floor', -24, .32),
    (36.87, '2364_hard_pop_click', -24, .20),
    (38.57, '2182_wood_hard_hit', -23, .24),
    (40.51, '2359_silly_pop_cluster', -23, .71),
    (43.18, '2350_magic_sparkle_whoosh', -23, .44),
    (46.43, '1133_camera_shutter_click', -23, .19),
    (48.20, '386_newspaper_falling_to_the_floor', -22, .40),
    (50.00, '1489_air_woosh', -22, .36),
    (52.27, '931_service_bell', -18, .95),
]


def gain(db):
    return 10 ** (db / 20)


def audio(path, filters='anull'):
    command = ['ffmpeg', '-v', 'error', '-i', str(path), '-af', filters,
               '-ac', '2', '-ar', str(RATE), '-f', 'f32le', '-']
    samples = subprocess.run(command, check=True, capture_output=True).stdout
    return np.frombuffer(samples, dtype='<f4').reshape(-1, 2).copy()


def rms(samples):
    return np.sqrt(np.mean(np.square(samples)))


def edge_fade(samples, start, end):
    for length, edge in ((start, samples), (end, samples[::-1])):
        size = min(len(samples), round(length * RATE))
        if size:
            edge[:size] *= np.linspace(0, 1, size)[:, None]


def time_captions():
    saved = RAW / 'words-asr.json'
    if not saved.exists():
        saved.write_bytes((RAW / 'words.json').read_bytes())
    words = json.loads(saved.read_text(encoding='utf-8'))
    cleaned = []
    i = 0
    while i < len(words):
        first = words[i]
        spelling = ' '.join(word['w'] for word in words[i:i+4])
        if spelling == 'Abdul Rahman Al -Fuzan,':
            cleaned.append({'w': 'Abdulrahman', 's': first['s'], 'e': words[i+1]['e']})
            cleaned.append({'w': 'Alfozan,', 's': words[i+2]['s'], 'e': words[i+3]['e']})
            i += 4
        elif spelling.startswith('Al -Fuzan pleaded '):
            cleaned.append({'w': 'Alfozan', 's': first['s'], 'e': words[i+1]['e']})
            i += 2
        else:
            cleaned.append({**first})
            i += 1
    # Match caption onsets to the measured speech after the longer pauses.
    for row in cleaned:
        if row['s'] == 26.12 and row['w'] == 'OpenAI':
            row['s'] = 26.72
        elif row['s'] == 31.54:
            row['s'] = 31.60
        elif row['s'] == 38.40:
            row['s'] = 38.49
        if row['s'] >= row['e']:
            raise ValueError(f'Caption lacks duration: {row}')
    (RAW / 'words.json').write_text(json.dumps(cleaned, indent=1)+'\n', encoding='utf-8')


def master():
    frames = json.loads((PROJECT / 'Blender' / 'project.json').read_text())['frames']
    length = frames * RATE // 30
    voice = audio(RAW / 'elevenlabs-narration.mp3',
                  'highpass=f=75,acompressor=threshold=-19dB:ratio=3:attack=6:release=70:makeup=2')
    if len(voice) > length:
        raise ValueError('Picture is shorter than the supplied take.')
    level = gain(-17)
    active = np.max(np.abs(voice), axis=1) > .015
    mix = np.zeros((length, 2), dtype=np.float32)
    mix[:len(voice)] = voice * level / rms(voice[active])

    bed = audio(SOUNDS / 'Music' / '301_never_going_broke.mp3', 'highpass=f=80')[:length]
    bed *= level * gain(-20) / rms(bed)
    edge_fade(bed, .22, .32)
    t = np.arange(len(bed)) / RATE
    bed *= (1 - .46 * np.clip((t-20.6)/.7, 0, 1) + .36 * np.clip((t-26.7)/.86, 0, 1)
            - .29 * np.clip((t-38.4)/.66, 0, 1) + .35 * np.clip((t-49.6)/.6, 0, 1))[:, None]
    mix[:len(bed)] += bed

    for at, name, peak, limit in SFX:
        offset = round(at * RATE)
        sample = audio(SOUNDS / 'SFX' / f'{name}.mp3')[:min(round(limit * RATE), length - offset)]
        edge_fade(sample, .006, .051)
        mix[offset:offset+len(sample)] += sample * gain(peak) / max(np.max(np.abs(sample)), .001)

    intermediate = RAW / 'pre-master.wav'
    with wave.open(str(intermediate), 'wb') as target:
        target.setparams((2, 2, RATE, 0, 'NONE', 'not compressed'))
        target.writeframes((np.clip(mix, -.999, .999) * 32767).astype('<i2').tobytes())
    loudness = 'loudnorm=I=-14:TP=-2:LRA=7'
    first = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(intermediate),
                            '-af', loudness+':print_format=json', '-f', 'null', '-'],
                           check=True, capture_output=True, text=True)
    stats = json.loads(first.stderr[first.stderr.rfind('{'):first.stderr.rfind('}')+1])
    filters = (loudness + f":measured_I={stats['input_i']}:measured_TP={stats['input_tp']}"
               f":measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}"
               f":offset={stats['target_offset']}:linear=true,aresample={RATE},apad,atrim=end_sample={length}")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(intermediate), '-af', filters,
                    '-c:a', 'pcm_s24le', str(RAW / 'mix.wav')], check=True)


if __name__ == '__main__':
    time_captions()
    master()

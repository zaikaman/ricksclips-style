"""Shorten measured gaps, prepare word-locked captions and build original Foley."""

import json
import math
from pathlib import Path
import re
import subprocess
import sys
import wave

import numpy as np


ROOT = Path(__file__).resolve().parent
RAW = ROOT / 'Raw'
RATE = 48000
SOURCE = RAW / 'elevenlabs-narration.mp3'
ALIGNMENT = RAW / 'alignment'
RANDOM = np.random.default_rng(371)


def save_wave(path, signal):
    channels = signal.shape[1] if signal.ndim == 2 else 1
    with wave.open(str(path), 'wb') as out:
        out.setparams((channels, 2, RATE, len(signal), 'NONE', 'not compressed'))
        out.writeframes((np.clip(signal, -1, 1) * 32767).astype('<i2').tobytes())


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def tighten():
    original = ALIGNMENT / 'source-words.json'
    aligned = ALIGNMENT / 'words.json'
    if not original.exists():
        original.write_bytes(aligned.read_bytes())
    words = json.loads(original.read_text(encoding='utf-8-sig'))
    script = re.sub(r'\[[^\]]+\]', '', (ROOT / 'script.txt').read_text(encoding='utf-8')).split()
    normalize = lambda word: re.sub(r"[^\w']", '', word.lower())
    changes = [(i, old['w'], new) for i, (old, new) in enumerate(zip(words, script))
               if normalize(old['w']) != normalize(new)]
    if len(words) != len(script) or [(old, new) for _, old, new in changes] not in ([], [('an', 'in')]):
        raise ValueError(f'Unexpected transcript differences: {changes}')
    for old, new in zip(words, script):
        old['w'] = new

    source = np.frombuffer(subprocess.check_output([
        'ffmpeg', '-v', 'error', '-i', str(SOURCE), '-ac', '1', '-ar', str(RATE), '-f', 'f32le', '-'
    ]), dtype='<f4').copy()
    scan = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(SOURCE), '-af',
        'silencedetect=noise=-43dB:d=0.17', '-f', 'null', '-'], capture_output=True, text=True, check=True)
    starts = re.findall(r'silence_start: ([\d.]+)', scan.stderr)
    ends = re.findall(r'silence_end: ([\d.]+)', scan.stderr)
    cuts = []
    previous = 0
    chunks = []
    ramp = np.linspace(0, 1, 144, dtype=np.float32)
    for a, b in zip(map(float, starts), map(float, ends)):
        if b-a < .19 or b > len(source)/RATE - .10:
            continue
        first, last = round((a+.064)*RATE), round((b-.064)*RATE)
        if np.abs(source[first:last]).max() > .009:
            raise ValueError(f'Audio at {first/RATE:.3f} is above the silence threshold')
        source[first-len(ramp):first] *= ramp[::-1]
        source[last:last+len(ramp)] *= ramp
        chunks.append(source[previous:first])
        previous = last
        cuts.append((first/RATE, last/RATE))
    end = min(len(source), round((float(starts[-1]) + .095)*RATE))
    if np.abs(source[end:]).max(initial=0) > .009:
        raise ValueError('Narration tail is above the silence threshold')
    voice = np.concatenate([*chunks, source[previous:end]])
    save_wave(RAW / 'narration-tightened.wav', voice)
    return words, cuts, len(voice)


def edit_time(at, cuts):
    return round(at - sum(max(0., min(at, end)-start) for start, end in cuts), 5)


def clock(seconds):
    return np.arange(round(seconds*RATE)) / RATE


def pluck(t, hz, decay):
    return np.sin(2*np.pi*hz*t) * (1-np.exp(-t*260)) * np.exp(-t/decay)


def foley_and_score(cuts, duration):
    directory = RAW / 'foley'
    directory.mkdir(exist_ok=True)

    def output(name, signal):
        path = directory / (name + '.wav')
        save_wave(path, .78 * signal / np.max(np.abs(signal)))
        return path.relative_to(ROOT).as_posix()

    def effect(name, seconds, peaks=(), grain=0.):
        t = clock(seconds)
        dust = RANDOM.normal(0, 1, len(t))
        signal = grain * (dust - np.roll(dust, 1)) * np.sin(np.pi*t/seconds)**2
        for at, hz, decay, amp in peaks:
            start = round(at*RATE)
            signal[start:] += amp*pluck(t[:len(t)-start], hz, decay)
        return output(name, signal)

    coin = effect('Coins down cobbles', .66,
        [(0, 2060, .077, 1), (.11, 2750, .053, .7), (.22, 1735, .064, .8), (.37, 2220, .065, .55)], .025)
    sweep = effect('Air from hand', .82, [(0, 88, .2, .8), (.18, 182, .15, .32)], .08)
    step = effect('Boot on stones', .24, [(0, 142, .049, 1), (.07, 264, .035, .35)], .055)
    bird = effect('Chicken notes', .63, [(0, 493, .037, .67), (.11, 550, .04, 1), (.28, 431, .087, .7)], .035)
    fire = effect('Fire snaps', 1.45, [(float(x), float(RANDOM.integers(210, 1040)), .022, .6)
        for x in np.arange(.025, 1.4, .091)], .24)
    shell = effect('Shell breaks', .4, [(0, 975, .021, 1), (.077, 1467, .024, .76)], .13)
    board = effect('Chalk strokes', .58, [(0, 393, .083, .2)], .22)
    music = np.zeros((len(clock(duration)), 2))
    for i, onset in enumerate(np.arange(.07, duration-.65, .335)):
        t = clock(.60)
        step_index = (0, 7, 12, 7, 3, 7, 10, 7, 0, 5, 12, 5, 2, 9, 14, 9)[i % 16]
        pitch = (220 if (i//16)%4 in (0, 3) else 196) * 2**(step_index/12)
        tone = pluck(t, pitch, .113) + .29*pluck(t, pitch*2, .083)
        if i % 4 == 0:
            tone += .68*pluck(t, pitch/2, .21)
        pan = (.77, .49) if i % 2 else (.53, .81)
        k = round(onset*RATE)
        music[k:k+len(t)] += tone[:, None]*pan
    track = output('A chicken apiece', music)
    cues = [(0.0, coin, .66, -18), (2.22, step, .24, -23), (3.25, bird, .63, -25),
            (4.51, board, .58, -24), (6.91, sweep, .82, -22), (9.08, coin, .66, -24),
            (10.53, sweep, .82, -24), (11.37, sweep, .72, -25), (15.36, sweep, .72, -23),
            (16.39, bird, .63, -21), (18.37, fire, 1.45, -25), (20.05, shell, .29, -23),
            (24.51, bird, .63, -26), (26.20, shell, .27, -24), (27.69, bird, .63, -24),
            (30.06, step, .24, -23), (30.43, step, .24, -25), (32.91, shell, .26, -24),
            (34.22, board, .58, -25), (35.64, board, .58, -25), (38.53, shell, .40, -19),
            (38.96, bird, .63, -24), (40.79, bird, .63, -26), (43.37, step, .24, -26),
            (45.28, shell, .38, -25), (49.40, bird, .57, -26), (51.72, bird, .63, -24),
            (53.86, step, .24, -23), (56.07, shell, .31, -20), (63.09, coin, .66, -23)]
    write_json(ROOT / 'sound-cues.json', {'music': {'file': track, 'level_db': -32.6,
        'gain': [[0, .4], [.25, .82], [edit_time(15, cuts), .7], [edit_time(37.6, cuts), .47],
                 [edit_time(40.05, cuts), .83], [duration-.45, .7], [duration, 0]]},
        'effects': [{'at': edit_time(at, cuts), 'file': file, 'seconds': seconds, 'peak_db': peak}
                    for at, file, seconds, peak in cues]})


def main():
    words, cuts, samples = tighten()
    word_times = [{**w, 's': edit_time(w['s'], cuts), 'e': edit_time(w['e'], cuts)} for w in words]
    write_json(ALIGNMENT / 'words.json', word_times)
    write_json(RAW / 'silence-cuts.json', cuts)
    frames = math.ceil(samples*30/RATE)
    duration = frames / 30
    spec_file = ROOT / 'Blender/project.json'
    spec = json.loads(spec_file.read_text(encoding='utf-8-sig'))
    spec['frames'] = frames
    write_json(spec_file, spec)
    foley_and_score(cuts, duration)
    subprocess.run([sys.executable, str(ROOT.parents[1] / 'tools/prepare_cinematic_audio.py'),
                    str(ROOT), '--narration-edit', str(RAW / 'narration-tightened.wav')], check=True)
    print(f'{len(words)} spoken words, {len(cuts)} quiet gaps tightened, {duration:.3f} s at 30 fps')


if __name__ == '__main__':
    main()

"""Prepare the original score and time the local Foley to picture."""
import json
from pathlib import Path
import shutil
import wave

import numpy as np


PROJECT = Path(__file__).resolve().parent
RAW = PROJECT / 'Raw'
RATE = 48_000
FOLEY = RAW / 'foley'


def write_wave(path, signal):
    pcm = (32767 * np.clip(signal, -1, 1)).astype('<i2')
    with wave.open(str(path), 'wb') as stream:
        stream.setnchannels(signal.shape[1])
        stream.setsampwidth(2)
        stream.setframerate(RATE)
        stream.writeframes(pcm.tobytes())


def score(seconds):
    """A light mallet and bass bed with room for the narration."""
    result = np.zeros((round(seconds * RATE), 2))
    interval = 60 / 106
    progression = ((55, 59, 62, 66), (52, 55, 59, 62), (48, 52, 55, 59), (50, 54, 57, 62))
    texture = ((0, 2, .46), (.76, 3, .31), (1.48, 1, .34), (2.02, 2, .49),
               (2.73, 3, .30), (3.51, 0, .35))

    def note(when, midi, gain, duration, pan):
        first = round(when * RATE)
        length = min(round(duration * RATE), len(result) - first)
        if length <= 0:
            return
        t = np.arange(length) / RATE
        phase = 2 * np.pi * 440 * 2 ** ((midi - 69) / 12) * t
        envelope = np.minimum(1, t / .008) * np.exp(-9.0 * t / duration)
        harmonics = np.sin(phase) + .25 * np.sin(2.01 * phase) * np.exp(-14 * t)
        result[first:first + length] += (gain * envelope * harmonics)[:, None] * (1 - pan, pan)

    for bar in range(int(seconds / (4 * interval)) + 1):
        chord = progression[bar % len(progression)]
        start = bar * 4 * interval
        note(start, chord[0] - 12, .37, 1.26, .51)
        note(start + 2 * interval, chord[2] - 12, .27, .94, .49)
        for phase, index, gain in texture:
            note(start + phase * interval, chord[index] + 12, gain, .93, .36 + .12 * index)
        if bar % 2:
            note(start + 3.52 * interval, chord[1] + 24, .18, .75, .44)
    return result


def water_ambience(seconds):
    rng = np.random.default_rng(256)
    t = np.arange(round(seconds * RATE)) / RATE
    noise = rng.standard_normal((len(t), 2))
    swell = .15 + .8 * (.5 + .50 * np.sin(2 * np.pi * t * .82)) ** 2
    smooth = np.cumsum(np.pad(noise, ((64, 0), (0, 0))), axis=0)
    return ((smooth[64:] - smooth[:-64]) / 17) * swell[:, None]


def main():
    FOLEY.mkdir(parents=True, exist_ok=True)
    sources = {
        'cloth.wav': ('skylab-space-junk', 'sound', 'softer-rustle.wav'),
        'motor.mp3': ('skylab-space-junk', 'sound', 'engine-full.mp3'),
        'switch.wav': ('skylab-space-junk', 'sound', 'mechanical-click.wav'),
        'fan-air.wav': ('skylab-space-junk', 'sound', 'cabin-air.wav'),
        'bag-latch.wav': ('born-at-eighty', 'foley', 'briefcase_latch.wav'),
        'footsteps.wav': ('born-at-eighty', 'foley', 'hall step.wav'),
        'paper-slide.wav': ('born-at-eighty', 'foley', 'paper_slide.wav'),
        'dish.wav': ('born-at-eighty', 'foley', 'tin cup.wav'),
        'gate.wav': ('born-at-eighty', 'foley', 'door_click.wav'),
        'case-down.wav': ('born-at-eighty', 'foley', 'bullion catch.wav'),
        'signal.wav': ('cashier-lottery-sting', 'foley', 'scanner_beep.wav'),
        'dock-thump.wav': ('skylab-space-junk', 'sound', 'lawn-hit.wav'),
    }
    for local, (project, directory, source) in sources.items():
        shutil.copyfile(PROJECT.parent / project / 'Raw' / directory / source, FOLEY / local)
    duration = json.loads((PROJECT / 'Blender/project.json').read_text(encoding='utf-8'))['frames'] / 30
    write_wave(FOLEY / 'Bayside mallets.wav', score(duration))
    write_wave(FOLEY / 'Shore wash.wav', water_ambience(6))
    cues = [
        (1, 'cloth.wav', .51, -19), (25, 'Shore wash.wav', 2.45, -27),
        (79, 'motor.mp3', 1.45, -31), (113, 'paper-slide.wav', .5, -22),
        (158, 'cloth.wav', .72, -22), (203, 'Shore wash.wav', 2.03, -28),
        (305, 'gate.wav', .33, -26), (350, 'gate.wav', .25, -24),
        (382, 'bag-latch.wav', .24, -25), (422, 'cloth.wav', .52, -28),
        (468, 'cloth.wav', .44, -28), (515, 'dish.wav', .36, -22),
        (546, 'cloth.wav', .57, -22), (590, 'fan-air.wav', 1.05, -28),
        (622, 'switch.wav', .22, -23), (656, 'cloth.wav', .54, -26),
        (683, 'paper-slide.wav', .33, -27), (709, 'paper-slide.wav', .33, -28),
        (741, 'footsteps.wav', .42, -24), (761, 'dock-thump.wav', .34, -24),
        (789, 'switch.wav', .25, -21), (809, 'motor.mp3', .76, -20),
        (850, 'switch.wav', .25, -25), (894, 'switch.wav', .16, -29),
        (924, 'footsteps.wav', .46, -25), (942, 'footsteps.wav', .42, -27),
        (985, 'signal.wav', .24, -23), (1030, 'bag-latch.wav', .39, -21),
        (1104, 'gate.wav', .35, -25), (1132, 'cloth.wav', .45, -27),
        (1166, 'Shore wash.wav', 1.65, -26), (1183, 'dock-thump.wav', .34, -23),
        (1211, 'case-down.wav', .43, -26), (1256, 'bag-latch.wav', .20, -27),
        (1294, 'case-down.wav', .38, -22), (1309, 'motor.mp3', 2.44, -29),
        (1360, 'Shore wash.wav', 2.34, -27), (1410, 'cloth.wav', .49, -34),
    ]
    data = {'music': {'file': 'Raw/foley/Bayside mallets.wav', 'level_db': -35.8,
                      'gain': [[0, .83], [5.1, 1.0], [19.6, .67], [29.7, .56],
                               [34.5, .79], [42.9, .94], [46.1, .35], [48.1, 0]]},
            'effects': [{'at': frame / 30, 'file': f'Raw/foley/{name}', 'seconds': length,
                         'peak_db': level} for frame, name, length, level in cues]}
    (PROJECT / 'sound-cues.json').write_text(json.dumps(data, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()

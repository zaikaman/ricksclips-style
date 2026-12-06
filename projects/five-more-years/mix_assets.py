"""Build an original score and Foley for the prison Short."""
import json
import runpy
from pathlib import Path
import wave

import numpy as np

RATE = 48000
ROOT = Path(__file__).resolve().parent
CLOCK = runpy.run_path(str(ROOT / 'Blender/edit_clock.py'))
AT = CLOCK['picture_time']
FOLEY = ROOT / 'Raw' / 'foley'
FOLEY.mkdir(parents=True, exist_ok=True)
random = np.random.default_rng(42059)


def clock(length):
    return np.arange(round(RATE * length)) / RATE


def tone(time, hz, decay):
    return (1 - np.exp(-time * 380)) * np.exp(-time / decay) * np.sin(2*np.pi*hz*time)


def noise(time, low, high):
    freqs = np.fft.rfftfreq(len(time), 1/RATE)
    spectrum = np.fft.rfft(random.standard_normal(len(time)))
    signal = np.fft.irfft(spectrum * (freqs/(freqs+low))**2 /
                          (1+(freqs/high)**4), n=len(time))
    return signal / np.max(np.abs(signal))


def save(name, samples):
    if samples.ndim == 1:
        samples = np.stack((samples, samples), axis=-1)
    path = FOLEY / (name+'.wav')
    with wave.open(str(path), 'wb') as out:
        out.setparams((2, 2, RATE, len(samples), 'NONE', 'not compressed'))
        out.writeframes((samples * (26000/np.max(np.abs(samples)))).astype('<i2').tobytes())
    return path.relative_to(ROOT).as_posix()


def foley(name, length, low, high, peaks):
    time = clock(length)
    signal = noise(time, low, high) * np.sin(np.pi*time/length)**1.8
    for at, pitch, decay, gain in peaks:
        start = round(at*RATE)
        signal[start:] += gain*tone(time[:len(time)-start], pitch, decay)
    return save(name, signal)


paper = foley('paper', .38, 530, 4800, [(0, 173, .045, .2)])
latch = foley('latch', .23, 1290, 5400, [(0, 1152, .024, .75)])
bench = foley('bunk', .55, 192, 1100, [(0, 94, .16, .72), (.21, 173, .13, .24)])
gavel = foley('gavel', .28, 218, 2400, [(0, 156, .055, 1.4), (.026, 405, .055, .47)])
step = foley('hall step', .19, 200, 1850, [(0, 79, .038, .88)])
ring = foley('phone pickup', .19, 650, 3000, [(0, 660, .041, .67), (.055, 502, .047, .54)])
electric = foley('sign', .51, 700, 3600, [(0, 108, .29, .71), (.05, 218, .19, .42)])
scrape = foley('scrape', .6, 510, 2130, [(0, 271, .14, .62), (.22, 190, .10, .51)])
gold_slide = foley('bullion slide', 1.26, 260, 1900, [(0, 133, .25, .54), (.61, 108, .17, .55)])
catch = foley('bullion catch', .45, 165, 1500, [(0, 79, .14, 1.3), (.055, 421, .11, .39)])
tap = foley('counting', .20, 450, 3150, [(0, 323, .045, .66)])

score = np.zeros((round(52*RATE), 2))
for index, onset in enumerate(np.arange(.05, 51.1, .39)):
    time = clock(.81)
    first = round(onset*RATE)
    if first + len(time) > len(score):
        break
    harmony = (0, -2, -5, -3)[(index//8)%4]
    note = harmony + (0, 7, 3, 7, 0, 10, 7, 3)[index%8]
    hz = 130.81*2**(note/12)
    pulse = tone(time, hz, .17) + .31*tone(time, 2*hz, .12) + .11*tone(time, 3.01*hz, .10)
    if index % 4 == 0:
        pulse += .68*tone(time, hz/2, .24)
    if AT(37.6) < onset < AT(41.7):
        pulse *= .46
    pan = (.89, .72) if index%2 else (.73, .89)
    score[first:first+len(time)] += pulse[:, None]*pan
music = save('After closing', score)

cues = [
    (0, paper, .38, -22), (2.88, paper, .38, -23), (7.53, latch, .23, -22),
    (11.22, paper, .38, -25), (11.84,gavel,.28,-17),
    (12.72,step,.19,-24), (13.20,step,.19,-24), (13.69,step,.19,-24),
    (14.19,step,.19,-23), (14.68,step,.19,-25), (15.80, bench, .55, -22), (18.11, electric, .51, -22),
    (23.56, scrape, .60, -18), (25.66, latch, .23, -24), (32.29, tap, .20, -23),
    (33.72, tap, .20, -24), (34.73,ring,.19,-22), (36.40, tap, .20, -23), (39.23, gold_slide, 1.26, -19),
    (41.17, catch, .45, -15), (46.90, bench, .55, -25), (50.61, tap, .20, -21),
]
config = {
    'music': {'file': music, 'level_db': -35,
              'gain': [[AT(at), gain] for at, gain in [[0, 0], [.25, .76], [21.8, .8], [23.3, .46], [28.4, .57],
                       [29.8, .85], [39.4, .74], [41.12, .27], [42.1, .91],
                       [50.9, .78], [51.71, 0]]]},
    'effects': [dict(at=AT(at), file=file, seconds=length, peak_db=peak)
                for at, file, length, peak in cues],
}
(ROOT / 'sound-cues.json').write_text(json.dumps(config, indent=2)+'\n', encoding='utf-8')




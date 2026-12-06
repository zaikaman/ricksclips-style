"""Synthesize an original sneaky-heist score and cartoon Foley WAVs, and write sound-cues.json."""
import json
import wave
from pathlib import Path
import numpy as np

RATE = 48000
ROOT = Path(__file__).resolve().parent
FOLEY = ROOT / "Raw" / "foley"
FOLEY.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(77031)


def tgrid(sec):
    return np.arange(round(RATE * sec), dtype=np.float64) / RATE


def tone(t, hz, decay, attack=380.0):
    return (1.0 - np.exp(-t * attack)) * np.exp(-t / decay) * np.sin(2.0 * np.pi * hz * t)


def noise(t, low, high):
    freqs = np.fft.rfftfreq(len(t), 1.0 / RATE)
    spec = np.fft.rfft(rng.standard_normal(len(t)))
    bp = (freqs / (freqs + low)) ** 2 / (1.0 + (freqs / high) ** 4)
    sig = np.fft.irfft(spec * bp, n=len(t))
    peak = np.max(np.abs(sig))
    return sig / peak if peak > 1e-9 else sig


def save_wav(name, samples):
    if samples.ndim == 1:
        samples = np.stack((samples, samples), axis=-1)
    peak = np.max(np.abs(samples))
    if peak > 1e-9:
        samples = samples * (26000.0 / peak)
    path = FOLEY / f"{name}.wav"
    with wave.open(str(path), "wb") as wf:
        wf.setparams((2, 2, RATE, len(samples), "NONE", "not compressed"))
        wf.writeframes(np.clip(samples, -32767, 32767).astype("<i2").tobytes())
    return path.relative_to(ROOT).as_posix()


def make_foley(name, sec, low, high, tones):
    t = tgrid(sec)
    sig = noise(t, low, high) * (np.sin(np.pi * t / sec) ** 1.6) * 0.65
    for at, hz, dec, gain in tones:
        s0 = round(at * RATE)
        if s0 < len(t):
            sig[s0:] += gain * tone(t[: len(t) - s0], hz, dec)
    return save_wav(name, sig)


def build_score():
    total = 70.0
    score = np.zeros((round(total * RATE), 2), dtype=np.float64)
    step = 0.28
    # Playful sneaky pizzicato / marimba (0-42s) -> tense low pulse (42-51.3s) -> sly bass groove (51.3-68.2s)
    onsets = np.arange(0.04, 68.5, step)
    for idx, onset in enumerate(onsets):
        s0 = round(onset * RATE)
        if onset < 42.0:
            # Sneaky C-minor / F-minor marimba + pizzicato
            bar = (idx // 8) % 4
            root = (0, 5, 3, 7)[bar]
            mel = (0, 7, 3, 7, 10, 7, 3, 2)[idx % 8]
            hz = 196.0 * (2.0 ** ((root + mel) / 12.0))
            nt = tgrid(0.42)
            p = tone(nt, hz, 0.11, 520.0) + 0.35 * tone(nt, 2.0 * hz, 0.08, 600.0)
            if idx % 2 == 0:
                b_hz = 98.0 * (2.0 ** (root / 12.0))
                p += 0.65 * tone(nt, b_hz, 0.18, 280.0)
            pan = np.array([0.88, 0.72]) if idx % 2 == 0 else np.array([0.72, 0.88])
        elif onset < 51.3:
            # Tense sting / waiting reveal low pulse
            nt = tgrid(0.55)
            hz = 130.81 if idx % 4 == 0 else 196.0
            p = 0.85 * tone(nt, hz, 0.26, 220.0) + 0.25 * tone(nt, hz * 1.498, 0.14, 300.0)
            if idx % 2 == 1:
                p *= 0.35
            pan = np.array([0.82, 0.82])
        else:
            # Sly investigative bass & tick groove
            bar = (idx // 8) % 4
            root = (0, -2, -4, -5)[bar]
            mel = (0, 3, 7, 3, 10, 7, 5, 3)[idx % 8]
            hz = 146.83 * (2.0 ** ((root + mel) / 12.0))
            nt = tgrid(0.40)
            p = tone(nt, hz, 0.14, 420.0) + 0.28 * tone(nt, 2.0 * hz, 0.09, 500.0)
            if idx % 4 == 0:
                p += 0.75 * tone(nt, hz * 0.5, 0.22, 240.0)
            pan = np.array([0.86, 0.74]) if idx % 2 == 0 else np.array([0.74, 0.86])

        n_add = min(len(p), len(score) - s0)
        if n_add > 0:
            score[s0 : s0 + n_add] += p[:n_add, None] * pan
    return save_wav("Lucky_Break_Score", score)


def main():
    music_file = build_score()

    f_scanner = make_foley("scanner_beep", 0.22, 1600, 5200, [(0.0, 1980, 0.06, 1.4), (0.07, 2340, 0.07, 1.2)])
    f_chime = make_foley("jackpot_chime", 0.58, 900, 6200, [
        (0.0, 1046.5, 0.16, 1.1), (0.08, 1318.5, 0.18, 1.1), (0.16, 1568.0, 0.24, 1.3), (0.24, 2093.0, 0.26, 1.2)
    ])
    f_paper = make_foley("paper_slide", 0.32, 650, 4800, [(0.0, 210, 0.04, 0.25)])
    f_bell = make_foley("door_bell", 0.42, 1200, 5600, [(0.0, 1760, 0.18, 1.3), (0.09, 2217, 0.20, 1.0)])
    f_click = make_foley("door_click", 0.20, 900, 5200, [(0.0, 620, 0.025, 1.2), (0.03, 980, 0.02, 0.9)])
    f_trash = make_foley("trash_dive", 0.48, 220, 2600, [(0.0, 145, 0.11, 1.1), (0.14, 340, 0.08, 0.6)])
    f_wallet = make_foley("wallet_snap", 0.22, 700, 4400, [(0.0, 420, 0.03, 1.1), (0.05, 860, 0.025, 0.8)])
    f_pop = make_foley("firework_pop", 0.45, 180, 3800, [(0.0, 95, 0.12, 1.3), (0.06, 1480, 0.14, 0.55)])
    f_car = make_foley("car_hum", 0.65, 90, 650, [(0.0, 110, 0.35, 0.8), (0.0, 165, 0.35, 0.5)])
    f_alarm = make_foley("alarm_button", 0.24, 800, 4600, [(0.0, 740, 0.03, 1.2), (0.06, 1180, 0.06, 0.9)])
    f_tick = make_foley("clock_tick", 0.16, 1400, 6000, [(0.0, 1620, 0.02, 1.2)])
    f_door = make_foley("heavy_door", 0.45, 140, 1800, [(0.0, 96, 0.14, 1.3), (0.08, 260, 0.09, 0.7)])
    f_sting = make_foley("badge_sting", 0.52, 240, 2800, [(0.0, 146.8, 0.28, 1.3), (0.02, 220.0, 0.26, 0.9), (0.04, 293.6, 0.24, 0.8)])
    f_pin = make_foley("pin_thwack", 0.20, 450, 3600, [(0.0, 310, 0.035, 1.2), (0.03, 780, 0.02, 0.8)])
    f_print = make_foley("printer_whirr", 0.55, 520, 3400, [(0.0, 320, 0.24, 0.55), (0.18, 420, 0.18, 0.45)])
    f_latch = make_foley("briefcase_latch", 0.22, 1100, 5600, [(0.0, 1080, 0.03, 1.3), (0.05, 1520, 0.03, 0.9)])
    f_whoosh = make_foley("whoosh", 0.28, 320, 2900, [(0.05, 240, 0.08, 0.3)])

    effects = [
        {"at": 0.04, "file": f_paper, "seconds": 0.30, "peak_db": -22},
        {"at": 1.15, "file": f_whoosh, "seconds": 0.25, "peak_db": -25},
        {"at": 1.55, "file": f_scanner, "seconds": 0.22, "peak_db": -18},
        {"at": 2.85, "file": f_chime, "seconds": 0.56, "peak_db": -17},
        {"at": 4.95, "file": f_whoosh, "seconds": 0.25, "peak_db": -25},
        {"at": 5.85, "file": f_paper, "seconds": 0.30, "peak_db": -22},
        {"at": 7.85, "file": f_whoosh, "seconds": 0.25, "peak_db": -25},
        {"at": 11.85, "file": f_bell, "seconds": 0.40, "peak_db": -20},
        {"at": 13.60, "file": f_click, "seconds": 0.20, "peak_db": -19},
        {"at": 15.10, "file": f_trash, "seconds": 0.45, "peak_db": -18},
        {"at": 16.50, "file": f_paper, "seconds": 0.30, "peak_db": -22},
        {"at": 17.35, "file": f_whoosh, "seconds": 0.25, "peak_db": -24},
        {"at": 18.85, "file": f_paper, "seconds": 0.30, "peak_db": -22},
        {"at": 19.85, "file": f_wallet, "seconds": 0.22, "peak_db": -18},
        {"at": 21.55, "file": f_whoosh, "seconds": 0.28, "peak_db": -22},
        {"at": 23.15, "file": f_pop, "seconds": 0.42, "peak_db": -20},
        {"at": 24.45, "file": f_pop, "seconds": 0.42, "peak_db": -21},
        {"at": 25.80, "file": f_pop, "seconds": 0.42, "peak_db": -20},
        {"at": 26.85, "file": f_trash, "seconds": 0.36, "peak_db": -23},
        {"at": 28.40, "file": f_whoosh, "seconds": 0.26, "peak_db": -24},
        {"at": 29.40, "file": f_car, "seconds": 0.62, "peak_db": -23},
        {"at": 31.85, "file": f_whoosh, "seconds": 0.26, "peak_db": -24},
        {"at": 32.35, "file": f_paper, "seconds": 0.30, "peak_db": -21},
        {"at": 36.25, "file": f_chime, "seconds": 0.48, "peak_db": -21},
        {"at": 37.45, "file": f_alarm, "seconds": 0.24, "peak_db": -18},
        {"at": 38.80, "file": f_whoosh, "seconds": 0.25, "peak_db": -25},
        {"at": 39.45, "file": f_tick, "seconds": 0.15, "peak_db": -20},
        {"at": 40.35, "file": f_tick, "seconds": 0.15, "peak_db": -20},
        {"at": 41.25, "file": f_tick, "seconds": 0.15, "peak_db": -20},
        {"at": 42.15, "file": f_door, "seconds": 0.44, "peak_db": -17},
        {"at": 44.30, "file": f_whoosh, "seconds": 0.26, "peak_db": -24},
        {"at": 46.80, "file": f_sting, "seconds": 0.50, "peak_db": -17},
        {"at": 49.30, "file": f_door, "seconds": 0.32, "peak_db": -22},
        {"at": 51.35, "file": f_pin, "seconds": 0.20, "peak_db": -18},
        {"at": 53.55, "file": f_whoosh, "seconds": 0.26, "peak_db": -24},
        {"at": 57.95, "file": f_whoosh, "seconds": 0.26, "peak_db": -24},
        {"at": 59.55, "file": f_pin, "seconds": 0.20, "peak_db": -18},
        {"at": 60.90, "file": f_print, "seconds": 0.52, "peak_db": -20},
        {"at": 62.10, "file": f_latch, "seconds": 0.22, "peak_db": -18},
        {"at": 63.45, "file": f_latch, "seconds": 0.22, "peak_db": -18},
        {"at": 64.25, "file": f_bell, "seconds": 0.40, "peak_db": -20},
        {"at": 66.35, "file": f_scanner, "seconds": 0.22, "peak_db": -18},
    ]

    cues = {
        "music": {
            "file": music_file,
            "level_db": -35.5,
            "gain": [
                [0.0, 0.0],
                [0.25, 0.85],
                [41.5, 0.82],
                [42.1, 0.52],
                [46.5, 0.88],
                [51.3, 0.78],
                [67.5, 0.76],
                [68.18, 0.0],
            ],
        },
        "effects": effects,
    }
    (ROOT / "sound-cues.json").write_text(json.dumps(cues, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(effects)} Foley cues + score {music_file} to sound-cues.json")


if __name__ == "__main__":
    main()

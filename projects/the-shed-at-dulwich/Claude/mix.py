"""Build the timed narration, burnt-in caption source and stereo soundtrack."""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf


PROJECT = Path(__file__).resolve().parents[1]
KIT = PROJECT.parents[1]
RAW = PROJECT / "Raw"
SFX = KIT / "projects" / "too-big-to-fire" / "sounds" / "SFX"
SR = 48_000
DURATION = 48


def decode(path, channels, filters=None):
    args = ["ffmpeg", "-v", "error", "-i", str(path)]
    if filters:
        args += ["-af", filters]
    args += ["-ar", str(SR), "-ac", str(channels), "-f", "f32le", "-"]
    audio = subprocess.check_output(args)
    return np.frombuffer(audio, dtype=np.float32).reshape((-1, channels)).copy()


def trim_voice(raw):
    size = SR // 100
    n = len(raw) // size
    rms = np.sqrt((raw[:n * size].reshape(n, size) ** 2).mean(axis=1) + 1e-12)
    active = np.convolve((rms > 10 ** (-58 / 20)).astype(int), np.ones(19, int), "same") > 0
    boundaries = np.where(np.diff(np.r_[False, ~active, False]))[0]
    keep = 9
    cuts = [
        ((start + keep) * size, (end - keep) * size)
        for start, end in boundaries.reshape(-1, 2)
        if start > 0 and end < n and end - start > keep * 2
    ]
    chunks = []
    position = 0
    for start, end in cuts:
        chunks.append(raw[position:start])
        position = end
    chunks.append(raw[position:])
    return np.concatenate(chunks), cuts


def captions(cuts):
    def retime(seconds):
        source = round((seconds + .095) * SR)
        removed = sum(max(0, min(source, end) - start) for start, end in cuts)
        return (source - removed) / SR

    exact = json.loads((RAW / "voice-aligned.json").read_text(encoding="utf-8"))
    pairs = {
        ("NUMBER", "ONE"), ("OOBAH", "BUTLER"), ("GARDEN", "SHED"),
        ("SHAVING", "FOAM"), ("HIS", "FOOT"), ("FULLY", "BOOKED"),
        ("SIX", "MONTHS"), ("HE", "OPENED"), ("READY", "MEAL"), ("FINE", "DINING"),
        ("BOOK", "AGAIN"), ("BEST", "PART")
    }
    entries = []
    for item in exact:
        text = item["w"].upper().strip(".,?!")
        entry = {"w": text, "s": max(0., retime(item["s"])), "e": retime(item["e"])}
        if entries and (entries[-1]["w"], text) in pairs:
            entries[-1]["w"] += " " + text
            entries[-1]["e"] = entry["e"]
        else:
            entries.append(entry)
    dest = RAW / "captions.json"
    dest.write_text(json.dumps(entries, indent=2), encoding="utf-8")
    subprocess.run([sys.executable, str(KIT / "tools" / "captions.py"), str(dest),
                    str(RAW / "captions.ass")], check=True)


def normalized(audio, target):
    rms = np.sqrt(np.mean(audio * audio))
    return audio * min(2.8, target / max(1e-6, rms))


def fade(audio, intro, outro):
    i, j = round(SR * intro), round(SR * outro)
    if i:
        audio[:i] *= np.linspace(0, 1, i)[:, None]
    if j:
        audio[-j:] *= np.linspace(1, 0, j)[:, None]
    return audio


def add(mix, audio, seconds):
    start = round(seconds * SR)
    end = min(len(mix), start + len(audio))
    mix[start:end] += audio[:end - start]


def add_score(audio, retime):
    for name, start, source, length, level, fi, fo in [
        ("secret-garden", 0, 1.9, 32.32, .018, .18, .42),
        ("fun-jazz", 32.67, 1.35, 15.33, .017, .28, .33),
    ]:
        track = decode(RAW / f"{name}.mp3", 2)
        new_start = retime(start)
        new_length = retime(start + length) - new_start
        clip = track[round(source * SR):round((source + new_length) * SR)]
        add(audio, fade(normalized(clip, level), fi, fo), new_start)

    effects = {f.name.split("_", 1)[0]: f for f in SFX.iterdir() if f.suffix == ".mp3"}
    cues = {
        "600": [(0.09, .74, .042), (28.31, .76, .048)],
        "2350": [(1.52, .77, .025), (39.95, .83, .025), (46.45, .87, .036)],
        "1489": [(2.57, .38, .029), (6.27, .31, .018), (17.30, .39, .025), (25.00, .38, .020),
                 (31.60, .42, .022), (35.30, .40, .026), (44.60, .37, .023)],
        "744": [(3.55, .74, .031)],
        "3005": [(4.18, .37, .018), (8.48, .36, .018), (19.32, .53, .031), (23.24, .43, .023)],
        "2364": [(7.50, .30, .030), (20.12, .18, .034), (20.52, .17, .034), (22.71, .19, .026),
                 (32.75, .26, .030), (37.50, .24, .022), (47.31, .25, .024)],
        "2894": [(11.94, .49, .031), (38.42, .48, .026)],
        "1133": [(14.37, .40, .035), (16.54, .40, .036)],
        "2359": [(18.00, .54, .029), (42.97, .47, .028)],
        "1356": [(21.94, .82, .049), (24.67, .80, .033)],
        "518": [(27.99, 1.14, .020), (43.83, .77, .010)],
        "1490": [(29.60, .44, .021), (39.30, .42, .020), (46.12, .48, .027)],
        "931": [(32.75, .65, .035), (36.69, .68, .046), (46.94, .80, .042)],
        "2151": [(34.52, .31, .021), (40.04, .26, .021)],
    }
    for effect, placements in cues.items():
        samples = decode(effects[effect], 2, "highpass=f=95")
        for start, length, level in placements:
            clip = normalized(samples[:round(SR * length)], level)
            add(audio, fade(clip, .012, .10), retime(start))


def master(audio, work):
    pre_master = work / "pre-master.wav"
    sf.write(pre_master, audio, SR, subtype="FLOAT")
    stats = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(pre_master),
                            "-af", "loudnorm=I=-14:TP=-2.6:LRA=6:print_format=json", "-f", "null", "-"],
                           capture_output=True, text=True, check=True).stderr
    info, _ = json.JSONDecoder().raw_decode(stats[stats.rfind("{"):])
    settings = "loudnorm=I=-14:TP=-2.6:LRA=6:linear=true:" + ":".join(
        f"{out}={info[key]}"
        for out, key in [("measured_I", "input_i"), ("measured_TP", "input_tp"),
                         ("measured_LRA", "input_lra"), ("measured_thresh", "input_thresh"),
                         ("offset", "target_offset")]
    )
    data = decode(pre_master, 2, settings)
    sf.write(work / "mix.wav", data, SR, subtype="PCM_24")
    print(f"{len(data)/SR:.3f}s stereo master")


def main():
    raw = decode(RAW / "voice-aligned.mp3", 1)
    voice, cuts = trim_voice(raw)
    captions(cuts)
    sf.write(RAW / "narration.wav", voice, SR)
    voice = decode(RAW / "narration.wav", 2,
                   "highpass=f=88,acompressor=threshold=0.105:ratio=3:attack=8:release=95:makeup=1.43")
    audio = np.zeros((SR * DURATION, 2), dtype=np.float32)
    add(audio, voice[:len(audio)], 0)
    add_score(audio, lambda t: t)
    master(audio, RAW)


if __name__ == "__main__":
    main()

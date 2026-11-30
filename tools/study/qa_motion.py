"""Measure motion and compare against the kit's defaults or a supplied reference."""
import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent


def analyze(video):
    fps_ratio = subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=avg_frame_rate", "-of", "csv=p=0", str(video)
    ], text=True).strip()
    numerator, denominator = map(int, fps_ratio.split("/"))
    fps = numerator / denominator
    with tempfile.TemporaryDirectory() as temp:
        cache = Path(temp) / "flow.npz"
        subprocess.run([sys.executable, str(HERE / "motion.py"), str(video), str(cache)], check=True)
        with np.load(cache) as data:
            flow = data["data"]
            d = {key: flow[:, i] for i, key in enumerate(data["cols"])}
    duration = len(d["diff"]) / fps
    if duration <= 0:
        raise ValueError("Motion analysis needs at least two video frames")
    zoom = np.abs(d["scale"] - 1) * 90
    camera = np.maximum(d["glob_mag"], zoom)
    local = d["moving_frac"]
    dead = (camera <= .08) & (local <= .01)
    spans = np.where(np.diff(np.r_[False, dead, False]))[0].reshape(-1, 2)
    longest = max((end - begin for begin, end in spans), default=0)

    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", str(video), "-vf", "scale=36:64:flags=area",
        "-pix_fmt", "rgb24", "-f", "rawvideo", "-"
    ])
    frames = np.frombuffer(raw, np.uint8).reshape(-1, 64, 36, 3)
    hist = np.array([
        np.concatenate([np.histogram(frame[..., c], 16, (0, 256))[0] for c in range(3)]) / frame[..., 0].size
        for frame in frames
    ])
    window = max(2, round(fps * 8 / 30))
    jump = np.abs(hist[1:] - hist[:-1]).sum(1)
    drift = np.abs(hist[window:] - hist[:-window]).sum(1)
    events = []
    i = 0
    while i < len(drift):
        if drift[i] <= .9:
            i += 1
            continue
        j = i + 1
        while j < len(drift) and drift[j] > .9:
            j += 1
        values = jump[i:j + window]
        peak = i + int(values.argmax()) + 1
        is_cut = values.max() / max(values.sum(), 1e-6) > .5
        events.append({"time": round(peak / fps, 3), "kind": "cut" if is_cut else "move"})
        i = j + window
    cuts = sum(event["kind"] == "cut" for event in events)
    return {
        "duration": duration,
        "moving": float(100 * np.mean(~dead)),
        "local": float(100 * np.mean(local > .01)),
        "dead": float(100 * np.mean(dead)),
        "longest": longest / fps,
        "area": float(100 * local.mean()),
        "composition": duration / max(len(events), 1),
        "cuts": cuts,
        "cuts_minute": cuts * 60 / duration,
        "roll": float(100 * np.mean(np.abs(d["rot"]) > .03)),
        "pullback": float(100 * np.mean(d["scale"] < .9992)),
        "events": events,
    }


def report(candidate, reference):
    fields = [
        ("moving", "Anything moving %", ">=", 95),
        ("local", "Local (non-camera) moving %", ">=", 91),
        ("dead", "Dead frames %", "<=", 4.5),
        ("longest", "Longest dead stretch s", "<=", .7),
        ("area", "Average moving area %", ">=", 30),
        ("composition", "Composition interval s", "<=", 2.2),
        ("cuts", "Detected hard cuts", "<=", 2),
        ("roll", "Camera roll frames %", ">=", 25),
        ("pullback", "Pull-back frames %", ">=", 14),
    ]
    if reference:
        print(f"{'Metric':31s} {'Candidate':>11s} {'Reference':>11s} {'Change':>10s}")
        for key, label, *_ in fields:
            a, b = candidate[key], reference[key]
            print(f"{label:31s} {a:11.2f} {b:11.2f} {a-b:+10.2f}")
        key = "cuts_minute"
        print(f"{'Detected hard cuts/min':31s} {candidate[key]:11.2f} {reference[key]:11.2f}")
        print("Optical flow measures image movement. Review pacing and transitions alongside the footage.")
    else:
        failed = 0
        for i, (key, label, condition, target) in enumerate(fields):
            value = candidate[key]
            passed = value >= target if condition == ">=" else value <= target
            advisory = i >= 7
            failed += int(not passed and not advisory)
            status = ("ok" if passed else "LOW") if advisory else ("PASS" if passed else "FAIL")
            print(f"{status:4s}  {label:31s} {value:7.2f}   ({condition} {target})")
        print("\nRESULT:", "PASS" if not failed else f"{failed} FAIL(S)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("--reference", type=Path, help="Compare with this clip instead of the default thresholds.")
    parser.add_argument("--json", type=Path, help="Write metrics and detected transition times.")
    args = parser.parse_args()
    candidate = analyze(args.video.resolve())
    reference = analyze(args.reference.resolve()) if args.reference else None
    report(candidate, reference)
    if args.json:
        args.json.write_text(json.dumps({"candidate": candidate, "reference": reference}, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()

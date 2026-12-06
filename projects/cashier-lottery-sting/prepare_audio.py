"""Safely tighten quiet gaps in the ElevenLabs narration and reconcile alignment."""
import json
import math
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

RATE = 48000
FPS = 30
ROOT = Path(__file__).resolve().parent
RAW = ROOT / "Raw"
KIT = ROOT.parents[1]


def normalized(word):
    return re.sub(r"[^\w']", "", word.casefold().replace("’", "'"), flags=re.UNICODE)


def script_words():
    raw = (ROOT / "script.txt").read_text(encoding="utf-8-sig")
    return re.sub(r"\[[^\]\r\n]+\]", "", raw).split()


def tighten_audio(src: Path, dst: Path):
    pcm = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", str(src), "-ac", "1", "-ar", str(RATE), "-f", "f32le", "-"
    ])
    y = np.frombuffer(pcm, dtype="<f4").copy()
    audible = np.abs(y) >= 0.012
    guard = int(round(0.070 * RATE))
    kernel = np.ones(2 * guard + 1, dtype=np.int32)
    keep = np.convolve(audible.astype(np.int32), kernel, mode="same") > 0

    # Find contiguous runs of keep / quiet
    diff = np.diff(keep.astype(np.int8), prepend=1 - int(keep[0]), append=1 - int(keep[-1]))
    # Compute runs cleanly via state changes
    changes = np.flatnonzero(keep[1:] != keep[:-1]) + 1
    bounds = np.concatenate(([0], changes, [len(keep)]))

    chunks = []
    fade_len = int(round(0.006 * RATE))
    trimmed_total = 0.0
    for idx in range(len(bounds) - 1):
        a, b = int(bounds[idx]), int(bounds[idx + 1])
        is_keep = bool(keep[a])
        seg = y[a:b].copy()
        dur = len(seg) / RATE
        if is_keep:
            chunks.append(seg)
            continue
        if idx == 0:
            if dur > 0.06:
                k = int(round(0.03 * RATE))
                trimmed_total += dur - 0.03
                seg = seg[-k:]
            chunks.append(seg)
        elif idx == len(bounds) - 2:
            k = min(len(seg), int(round(0.32 * RATE)))
            trimmed_total += dur - k / RATE
            chunks.append(seg[:k])
        else:
            if dur >= 0.24:
                target = int(round(0.14 * RATE))
                half = target // 2
                left = seg[:half].copy()
                right = seg[len(seg) - (target - half):].copy()
                f = min(fade_len, len(left), len(right))
                if f > 0:
                    ramp = np.linspace(1.0, 0.0, f, dtype=np.float32)
                    left[-f:] *= ramp
                    right[:f] *= ramp[::-1]
                trimmed_total += dur - target / RATE
                seg = np.concatenate([left, right])
            chunks.append(seg)

    out = np.concatenate(chunks)
    subprocess.run([
        "ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(RATE), "-ac", "1", "-i", "-",
        "-c:a", "pcm_s24le", str(dst)
    ], input=out.tobytes(), check=True)
    print(f"Tightened audio: {len(y)/RATE:.3f}s -> {len(out)/RATE:.3f}s (trimmed {trimmed_total:.3f}s silence)")
    return len(out) / RATE


def reconcile_alignment(align_dir: Path, expected):
    words_path = align_dir / "words.json"
    raw_backup = align_dir / "whisper-raw.json"
    words = json.loads(words_path.read_text(encoding="utf-8-sig"))
    raw_backup.write_text(json.dumps(words, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Merge expected hyphenated tokens and fix known Whisper ASR tokens
    merged = []
    i = 0
    while i < len(words):
        cur = words[i]
        nxt = words[i + 1] if i + 1 < len(words) else None
        pair = (normalized(cur["w"]), normalized(nxt["w"])) if nxt else None
        if pair == ("million", "dollar"):
            merged.append({"w": "million-dollar", "s": cur["s"], "e": nxt["e"]})
            i += 2
            continue
        if pair == ("brand", "new"):
            merged.append({"w": "brand-new", "s": cur["s"], "e": nxt["e"]})
            i += 2
            continue
        if pair == ("two", "hour"):
            merged.append({"w": "two-hour", "s": cur["s"], "e": nxt["e"]})
            i += 2
            continue
        w = cur["w"]
        if normalized(w) == "click":
            w = "clicks"
        elif normalized(w) == "notice":
            w = "noticed"
        elif normalized(w) == "10":
            w = "ten."
        merged.append({"w": w, "s": cur["s"], "e": cur["e"]})
        i += 1

    spoken = [normalized(w["w"]) for w in merged]
    exp_norm = [normalized(w) for w in expected]
    if spoken != exp_norm:
        idx = next((k for k, (a, b) in enumerate(zip(exp_norm, spoken)) if a != b), min(len(exp_norm), len(spoken)))
        raise RuntimeError(f"Reconciled alignment mismatch at {idx}: expected={exp_norm[idx:idx+3]} got={spoken[idx:idx+3]}")

    # Copy exact script punctuation for clean captions
    final_words = [{"w": sw, "s": mw["s"], "e": mw["e"]} for sw, mw in zip(expected, merged)]
    words_path.write_text(json.dumps(final_words, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Reconciled {len(final_words)} words matching script.txt 100%.")
    return final_words


def main():
    src = RAW / "elevenlabs-narration.mp3"
    dst = RAW / "narration-tightened.wav"
    dur = tighten_audio(src, dst)
    frames = math.ceil(dur * FPS)

    align_dir = RAW / "alignment"
    subprocess.run([
        sys.executable, str(KIT / "tools/timing.py"), str(dst), str(ROOT / "script.txt"),
        "--out", str(align_dir)
    ], check=True)
    words = reconcile_alignment(align_dir, script_words())

    proj_path = ROOT / "Blender/project.json"
    spec = json.loads(proj_path.read_text(encoding="utf-8-sig"))
    spec["frames"] = frames
    spec["max_seconds"] = 75
    spec["character_palette"] = "flat"
    proj_path.write_text(json.dumps(spec, indent=2) + "\n", encoding="utf-8")
    print(f"Updated project.json: frames={frames} ({frames/FPS:.3f}s), max_seconds=75")

    print("\n--- Final Clause Timings ---")
    cur = []
    for w in words:
        cur.append(w)
        if re.search(r"[,.;:!?][\"”']?$", w["w"]):
            txt = " ".join(x["w"] for x in cur)
            print(f"  {cur[0]['s']:6.2f}-{cur[-1]['e']:6.2f}s (f{round(cur[0]['s']*30):4d}-{round(cur[-1]['e']*30):4d}): {txt}")
            cur = []
    if cur:
        txt = " ".join(x["w"] for x in cur)
        print(f"  {cur[0]['s']:6.2f}-{cur[-1]['e']:6.2f}s (f{round(cur[0]['s']*30):4d}-{round(cur[-1]['e']*30):4d}): {txt}")


if __name__ == "__main__":
    main()

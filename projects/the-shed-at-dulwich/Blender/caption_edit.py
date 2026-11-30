"""Restore script casing and punctuation before applying the cinematic subtitle style."""
import json
import re
import subprocess
import sys
from pathlib import Path


PROJECT = Path(__file__).resolve().parents[1]
KIT = PROJECT.parents[1]
RAW = PROJECT / "Raw"


def canonical(value):
    return re.sub(r"[^a-z0-9]", "", value.lower())


def main():
    spans = json.loads((RAW / "captions.json").read_text(encoding="utf-8"))
    script = (PROJECT / "script.txt").read_text(encoding="utf-8-sig").split()
    pos = 0
    for span in spans:
        words = span["w"].split()
        original = script[pos:pos + len(words)]
        if canonical(" ".join(original)) != canonical(span["w"]):
            raise ValueError(f"Caption/voice alignment differs at {span['w']!r}, near {original}")
        span["w"] = " ".join(original)
        pos += len(words)
    if pos != len(script):
        raise ValueError("Some script words have no caption time")
    merged = []
    i = 0
    while i < len(spans):
        a = spans[i]
        if i + 1 < len(spans):
            b = spans[i + 1]
            pair = a["w"] + " " + b["w"]
            if (a["e"] - a["s"] < .14 and b["s"] - a["e"] < .10
                    and not a["w"].endswith((".", ",", "!", "?"))
                    and len(pair) < 19 and len(pair.split()) <= 3):
                merged.append({"w": pair, "s": a["s"], "e": b["e"]})
                i += 2
                continue
        merged.append(a)
        i += 1
    source = RAW / "cinematic-captions.json"
    source.write_text(json.dumps(merged, indent=2), encoding="utf-8")
    dest = RAW / "cinematic-captions.ass"
    subprocess.run([sys.executable, str(KIT / "tools" / "captions.py"), str(source),
                    str(dest), "--look", "cinematic"], check=True)


if __name__ == "__main__":
    main()

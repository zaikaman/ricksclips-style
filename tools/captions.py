"""Convert word timings to the standard or cinematic ASS caption style."""
import argparse
import json
import re
from pathlib import Path


STYLES = {
    "standard": {
        "font": "Lilita One", "size": 104, "bold": 0, "outline": 9,
        "shadow": 3, "y": 1250, "pop": True,
    },
    "cinematic": {
        "font": "Arial", "size": 80, "bold": -1, "outline": 7,
        "shadow": 2, "y": 1352, "pop": False,
    },
}


def fix_words(words, fixes):
    merged = []
    i = 0
    while i < len(words):
        a = words[i]
        if i + 1 < len(words):
            b = words[i + 1]
            pair = (a["w"] + " " + b["w"]).lower().strip(".,!?")
            if pair in fixes:
                merged.append({"w": fixes[pair], "s": a["s"], "e": b["e"]})
                i += 2
                continue
        word = a["w"]
        core = word.strip(".,!?\"'").lower()
        if core in fixes:
            word = re.sub(re.escape(core), lambda _: fixes[core], word, count=1, flags=re.IGNORECASE)
        merged.append({**a, "w": word})
        i += 1
    return merged


def timestamp(time):
    centiseconds = max(0, round(time * 100))
    minutes, remainder = divmod(centiseconds, 6000)
    hours, minutes = divmod(minutes, 60)
    seconds, fraction = divmod(remainder, 100)
    return f"{hours}:{minutes:02d}:{seconds:02d}.{fraction:02d}"


def write_ass(words, dst, style):
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: W,{style['font']},{style['size']},&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,{style['bold']},0,0,0,100,100,1,0,1,{style['outline']},{style['shadow']},5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    pos = rf"\pos(540,{style['y']})"
    if style["pop"]:
        pos += r"\fscx88\fscy88\t(0,70,\fscx100\fscy100)"
    lines = []
    for index, word in enumerate(words):
        end = word["e"] + .1
        if index + 1 < len(words):
            next_start = words[index + 1]["s"]
            if next_start - word["e"] < .4:
                end = next_start
        if timestamp(end) == timestamp(word["s"]):
            continue
        text = word["w"].replace("{", r"\{").replace("}", r"\}").replace("\n", r"\N")
        lines.append(f"Dialogue: 0,{timestamp(word['s'])},{timestamp(end)},W,,0,0,0,,{{{pos}}}{text}")
    dst.write_text(head + "\n".join(lines) + "\n", encoding="utf-8")
    return len(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--look", choices=STYLES, default="standard")
    parser.add_argument("--fix", default="", help="Comma-separated source=replacement pairs.")
    args = parser.parse_args()
    fixes = dict((a.strip().lower(), b.strip()) for a, b in
                 (part.split("=", 1) for part in args.fix.split(",") if part))
    words = json.loads(args.source.read_text(encoding="utf-8-sig"))
    count = write_ass(fix_words(words, fixes), args.output, STYLES[args.look])
    print(count, "captions ->", args.output)


if __name__ == "__main__":
    main()

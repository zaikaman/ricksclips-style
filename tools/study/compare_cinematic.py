"""Compare a reference and recent cuts with matching filmstrip sampling and measurements."""
import argparse
import json
from pathlib import Path
import re
import subprocess

from PIL import Image, ImageDraw

from audit_cinematic import probe
from qa_motion import analyze


WIDTH, HEIGHT = 144, 256
FRAME_BYTES = WIDTH * HEIGHT * 3


def filmstrips(video, folder, interval):
    """Sample the first decoded frame at or after each interval, including frame zero."""
    bucket = f"floor((t+.0005)/{interval})"
    selection = f"select=isnan(prev_selected_t)+gt({bucket}\\,{bucket.replace('(t+', '(prev_selected_t+')})"
    result = subprocess.run([
        "ffmpeg", "-hide_banner", "-nostats", "-v", "info", "-xerror", "-i", str(video), "-map", "0:v:0", "-an",
        "-vf", f"{selection},scale={WIDTH}:{HEIGHT}:flags=lanczos,showinfo", "-fps_mode", "passthrough",
        "-c:v", "rawvideo", "-threads:v", "1", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"
    ], capture_output=True, check=True)
    data = result.stdout
    times = [float(value) for value in re.findall(rb"\bpts_time:\s*(-?[\d.]+)", result.stderr)]
    frames, remainder = divmod(len(data), FRAME_BYTES)
    if remainder or not frames or len(times) != frames:
        raise ValueError(f"Could not read comparison frames and timestamps from {video}")
    columns, per_page, row_height = 8, 16, HEIGHT + 24
    for page, start in enumerate(range(0, frames, per_page), 1):
        count = min(per_page, frames-start)
        sheet = Image.new("RGB", (columns*WIDTH, row_height*((count+columns-1)//columns)), "#21242a")
        draw = ImageDraw.Draw(sheet)
        for local, index in enumerate(range(start, start+count)):
            y, x = divmod(local, columns)
            first = index * FRAME_BYTES
            picture = Image.frombytes("RGB", (WIDTH, HEIGHT), data[first:first+FRAME_BYTES])
            sheet.paste(picture, (x*WIDTH,y*row_height))
            draw.text((x*WIDTH+5,y*row_height+HEIGHT+4), f"{times[index]:06.2f}s", fill="white")
        sheet.save(folder / f"filmstrip-{page:02d}.jpg", quality=93)


def loudness(video):
    result = subprocess.run([
        "ffmpeg", "-hide_banner", "-nostats", "-i", str(video), "-map", "0:a:0",
        "-af", "ebur128=peak=true", "-f", "null", "-"
    ], capture_output=True, text=True, check=True)
    summary = result.stderr.rsplit("Summary:",1)[-1]
    patterns = {"integrated_lufs": r"\bI:\s+(-?\d+\.\d+) LUFS",
                "range_lu": r"\bLRA:\s+(-?\d+\.\d+) LU",
                "true_peak_dbtp": r"\bPeak:\s+(-?\d+\.\d+) dBFS"}
    return {name: float(match[1]) if (match := re.search(pattern, summary)) else None
            for name,pattern in patterns.items()}


def inspect(label, video, out, interval):
    meta = probe(video)
    picture = next(s for s in meta["streams"] if s["codec_type"] == "video")
    folder = out / label
    folder.mkdir(parents=True, exist_ok=True)
    filmstrips(video, folder, interval)
    return {
        "file": video.name, "duration": float(meta["format"]["duration"]),
        "video": {key: picture.get(key) for key in ("width", "height", "avg_frame_rate", "bit_rate")},
        "audio": loudness(video) if any(s["codec_type"]=="audio" for s in meta["streams"]) else None,
        "motion": analyze(video),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("candidates", nargs="+", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--interval", type=float, default=2.)
    args = parser.parse_args()
    if not .2 <= args.interval <= 10:
        parser.error("--interval must be between 0.2 and 10 seconds")
    report = {"sample_interval_seconds": args.interval, "clips": []}
    args.out.mkdir(parents=True, exist_ok=True)
    for number, video in enumerate([args.reference,*args.candidates]):
        label = "reference" if number==0 else f"{number:02d}-{video.stem}"
        print(f"Measuring {video.name}", flush=True)
        report["clips"].append({"sheets": label, **inspect(label, video, args.out, args.interval)})
    (args.out/"comparison.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")


if __name__ == "__main__":
    main()

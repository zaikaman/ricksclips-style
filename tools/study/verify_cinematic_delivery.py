"""Check the soundtrack and burned-in caption placement of a cinematic export."""
from pathlib import Path
import math
import re
import subprocess
import sys
import tempfile

import numpy as np


TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
from captions import STYLES, write_ass
from prepare_cinematic_audio import read_json, script_words


WIDTH, HEIGHT = 270, 480
FPS = 30


def stereo_samples(path):
    data = subprocess.check_output(["ffmpeg", "-v", "error", "-xerror", "-i", str(path),
                                    "-map", "0:a:0", "-ac", "2", "-ar", "16000", "-f", "f32le", "-"])
    return np.frombuffer(data, dtype="<f4")


def verify_sound(video, mix):
    expected, actual = stereo_samples(mix), stereo_samples(video)
    length = min(len(expected), len(actual))
    if not length or abs(len(expected) - len(actual)) > 800:
        raise ValueError("The exported audio and approved mix have different decoded durations.")
    similarity = float(np.corrcoef(expected[:length], actual[:length])[0, 1])
    if not similarity >= .99:
        raise ValueError(f"The exported soundtrack does not match the approved mix ({similarity:.4f}).")
    log = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(video), "-vn",
                          "-af", "ebur128=peak=true", "-f", "null", "-"], check=True,
                         capture_output=True, text=True).stderr.rsplit("Summary:", 1)[-1]
    loudness = float(re.search(r"\bI:\s+(-?\d+(?:\.\d+)?) LUFS", log)[1])
    peak = float(re.search(r"\bPeak:\s+(-?\d+(?:\.\d+)?) dBFS", log)[1])
    return {"audio_correlation_with_mix": similarity, "loudness_lufs": loudness, "true_peak_dbtp": peak}


def decode_samples(inputs, filters, folder, count):
    data = subprocess.check_output(["ffmpeg", "-v", "error", "-xerror", *inputs, "-vf",
                                    filters, "-fps_mode", "passthrough", "-frames:v", str(count),
                                    "-an", "-pix_fmt", "gray", "-f", "rawvideo", "-"], cwd=folder)
    return np.frombuffer(data, dtype=np.uint8).reshape(count, HEIGHT, WIDTH)


def verify_captions(project, video, frames):
    groups = read_json(project / "Raw/words.json")
    if not groups or script_words(project / "script.txt") != [w for g in groups for w in g["w"].split()]:
        raise ValueError("The caption words differ from the approved script.")
    previous = 0
    samples = []
    for group in groups:
        start, end = group["s"], group["e"]
        if not previous <= start < end <= frames / FPS:
            raise ValueError(f"Overlapping or out-of-range caption: {group['w']!r}.")
        first = math.ceil(start * FPS)
        last = min(frames - 1, math.ceil(end * FPS) - 1)
        if first > last:
            raise ValueError(f"Caption has no picture frames: {group['w']!r}.")
        samples.append((first + last) // 2)
        previous = end
    selection = "select=" + "+".join(f"eq(n\\,{frame})" for frame in samples)
    scale = f"scale={WIDTH}:{HEIGHT}:flags=lanczos"
    video = video.resolve()
    with tempfile.TemporaryDirectory(prefix="cinematic-caption-audit-") as directory:
        write_ass(groups, Path(directory) / "captions.ass", STYLES["cinematic"])
        mask = decode_samples(["-f", "lavfi", "-i",
                               f"color=c=black:s=1080x1920:r={FPS}:d={(frames + 1) / FPS}"],
                              f"{selection},ass=captions.ass,{scale}", directory, len(samples))
        picture = decode_samples(["-i", str(video)], f"{selection},{scale}", directory, len(samples))
    visibility = []
    for group, frame, expected, actual in zip(groups, samples, mask, picture):
        glyphs = expected > 190
        row, col = np.where(glyphs)
        if (not len(col) or col.min() < 10 or col.max() > WIDTH - 11
                or row.min() < 300 or row.max() > 371):
            raise ValueError(f"Caption outside the cinematic safe area at frame {frame}: {group['w']!r}.")
        visible = float((actual[glyphs] > 165).mean())
        if visible < .94:
            raise ValueError(f"Caption glyphs missing at frame {frame}: {group['w']!r} ({visible:.1%}).")
        visibility.append(visible)
    return {"captions": len(groups), "lowest_glyph_visibility": min(visibility)}


def picture_flags(video):
    log = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-xerror", "-i", str(video),
                          "-map", "0:v:0", "-vf",
                          "blackdetect=d=0.11:pix_th=0.03:pic_th=0.96,freezedetect=n=-72dB:d=0.40",
                          "-an", "-f", "null", "-"], check=True, capture_output=True, text=True).stderr
    return [line.strip() for line in log.splitlines() if "black_start:" in line or "freeze_start:" in line]


def verify_delivery(project, video, frames):
    return {
        **verify_sound(video, project / "Raw/mix.wav"),
        **verify_captions(project, video, frames),
        "black_or_frozen_spans_to_review": picture_flags(video),
    }

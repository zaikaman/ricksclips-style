"""Build the final 48-second H.264/AAC short from its Blender image sequence."""
import argparse
import json
import subprocess
import sys
from pathlib import Path


PROJECT = Path(__file__).resolve().parents[1]
RAW = PROJECT / "Raw"
RENDERED = PROJECT / "Rendered"
BASENAME = "The-Fake-Restaurant-That-Became-Number-1-in-London-Blender"


def verify(output, frame_count=1440):
    probe = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries",
        "format=duration:stream=codec_type,codec_name,width,height,avg_frame_rate,nb_frames,duration",
        "-of", "json", str(output)
    ], text=True)
    data = json.loads(probe)
    video, audio = data["streams"]
    duration = float(data["format"]["duration"])
    if (video["codec_type"] != "video" or video["codec_name"] != "h264"
            or (video["width"], video["height"]) != (1080, 1920)
            or video["avg_frame_rate"] != "30/1" or int(video["nb_frames"]) != frame_count
            or audio["codec_type"] != "audio" or audio["codec_name"] != "aac"
            or abs(duration - frame_count / 30) > .02
            or abs(float(audio["duration"]) - frame_count / 30) > .035):
        raise ValueError(f"Unexpected video format: {probe}")
    subprocess.run([
        "ffmpeg", "-v", "error", "-xerror", "-i", str(output), "-f", "null", "-"
    ], check=True)
    return duration


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("frames", type=Path)
    args = parser.parse_args()
    frames = args.frames.resolve()
    for index in range(1440):
        image = frames / f"f{index:04d}.jpg"
        if not image.is_file() or image.stat().st_size < 1024:
            raise FileNotFoundError(f"Frame {index} is missing or incomplete")
    subprocess.run([sys.executable, str(PROJECT / "Blender" / "caption_edit.py")], check=True)
    RENDERED.mkdir(exist_ok=True)
    output = RENDERED / (BASENAME + ".mp4")
    version = 2
    while output.exists():
        output = RENDERED / f"{BASENAME}_v{version}.mp4"
        version += 1
    encoded = output.with_suffix(".partial.mp4")
    subprocess.run([
        "ffmpeg", "-hide_banner", "-loglevel", "warning", "-nostats", "-n",
        "-framerate", "30", "-i", str(frames / "f%04d.jpg"), "-i", "Raw/mix.wav",
        "-vf", "scale=in_color_matrix=bt601:out_color_matrix=bt709:in_range=full:out_range=limited,ass=Raw/cinematic-captions.ass",
        "-map", "0:v:0", "-map", "1:a:0", "-t", "48",
        "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
        "-metadata", "title=The Fake Restaurant That Became #1 in London Without Serving Food",
        "-metadata", "comment=Original animated reenactment based on Oobah Butler's 2017 VICE account. Music: Secret Garden by Eugenio Mininni and Fun Jazz by Francisco Alvear (Mixkit).",
        str(encoded)
    ], cwd=PROJECT, check=True)
    duration = verify(encoded)
    encoded.rename(output)
    print(f"{output} | 1080x1920, 30 fps, {duration:.3f}s")


if __name__ == "__main__":
    main()

"""Burn in the timed captions and multiplex the finished MP4."""
import subprocess
from pathlib import Path


PROJECT = Path(__file__).resolve().parents[1]
NAME = "The-Fake-Restaurant-That-Became-Number-1-in-London.mp4"


def main():
    output = PROJECT / "Rendered" / NAME
    version = 2
    while output.exists():
        output = output.with_name(f"{Path(NAME).stem}_v{version}.mp4")
        version += 1
    subprocess.run([
        "ffmpeg", "-hide_banner", "-loglevel", "warning", "-nostats", "-n",
        "-i", "Raw/picture.mp4", "-i", "Raw/mix.wav",
        "-vf", "scale=in_color_matrix=bt601:out_color_matrix=bt709,ass=Raw/captions.ass:fontsdir=../../tools/fonts",
        "-map", "0:v:0", "-map", "1:a:0", "-t", "48",
        "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
        "-metadata", "title=The Fake Restaurant That Became #1 in London Without Serving Food",
        "-metadata", "comment=Based on Oobah Butler's 2017 VICE account. Music: Secret Garden by Eugenio Mininni and Fun Jazz by Francisco Alvear (Mixkit).",
        str(output),
    ], cwd=PROJECT, check=True)
    print(output)


if __name__ == "__main__":
    main()

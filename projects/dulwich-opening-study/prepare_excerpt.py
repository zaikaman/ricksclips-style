"""Prepare the opening excerpt from the previously approved Dulwich audio."""
import json
from pathlib import Path
import shutil
import subprocess


PROJECT = Path(__file__).resolve().parent
SOURCE = PROJECT.parent / "the-shed-at-dulwich" / "Raw"


def main():
    raw = PROJECT / "Raw"
    raw.mkdir(exist_ok=True)
    spec = json.loads((PROJECT/"Blender/project.json").read_text(encoding="utf-8-sig"))
    duration = spec["frames"]/30
    approved = SOURCE / "ElevenLabs"
    captions = json.loads((approved/"words.json").read_text(encoding="utf-8-sig"))
    if any(word["s"] < duration < word["e"] for word in captions):
        raise ValueError("The excerpt would end in the middle of a caption.")
    narration = "elevenlabs-narration.mp3"
    shutil.copyfile(SOURCE/narration, raw/narration)
    subprocess.run([
        "ffmpeg", "-v", "error", "-y", "-i", str(approved/"mix.wav"), "-t", f"{duration:.9f}",
        "-c:a", "pcm_s24le", str(raw/"mix.wav")
    ], check=True)
    words = [word for word in captions if word["e"] <= duration]
    (raw/"words.json").write_text(json.dumps(words,indent=2)+"\n",encoding="utf-8")


if __name__ == "__main__":
    main()

"""Rebuild the approved Japan Short's captions and mix from its local inputs."""
from pathlib import Path
import subprocess
import sys


PROJECT = Path(__file__).resolve().parent
KIT = PROJECT.parents[1]


if __name__ == "__main__":
    raise SystemExit(subprocess.call([
        sys.executable, str(KIT / "tools/prepare_cinematic_audio.py"), str(PROJECT), *sys.argv[1:],
    ]))

"""Prepare cinematic caption timing and stereo mix from the approved narration."""
import argparse
import json
import math
from pathlib import Path
import re
import subprocess
import sys
import tempfile

import numpy as np


RATE = 48000
FPS = 30
VOICE_EXTENSIONS = {".mp3", ".wav", ".m4a", ".aac", ".flac", ".ogg"}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def script_words(path):
    return re.sub(r"\[[^\]\r\n]+\]", "", path.read_text(encoding="utf-8-sig")).split()


def normalized(word):
    return re.sub(r"[^\w']", "", word.casefold().replace("’", "'"), flags=re.UNICODE)


def caption_groups(script, phrases, alignment, duration):
    groups = [" ".join(phrase.split()) for phrase in re.split(r"[|\n]+", phrases) if phrase.strip()]
    flattened = " ".join(groups).split()
    if not script or flattened != script:
        raise ValueError("Caption phrases must cover the tagged script in order, with tags removed.")
    spoken = [normalized(word["w"]) for word in alignment]
    expected = [normalized(word) for word in script]
    if spoken != expected:
        index = next((i for i, (a, b) in enumerate(zip(expected, spoken)) if a != b),
                     min(len(expected), len(spoken)))
        raise ValueError(f"Alignment differs at word {index + 1}. Listen to the take and reconcile the script and alignment.")
    result = []
    cursor = 0
    previous = 0
    for phrase in groups:
        count = len(phrase.split())
        start, end = alignment[cursor]["s"], alignment[cursor + count - 1]["e"]
        if not previous <= start < end <= duration:
            raise ValueError(f"Check overlapping or out-of-range caption timing for {phrase!r}.")
        result.append({"w": phrase, "s": start, "e": end})
        previous = end
        cursor += count
    return result


def decode(path, filters):
    data = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(path), "-af", filters,
                                    "-ac", "2", "-ar", str(RATE), "-f", "f32le", "-"])
    return np.frombuffer(data, dtype="<f4").reshape(-1, 2)


def level(db):
    return 10 ** (db / 20)


def mix_tracks(narration, frames, config, directory):
    length = frames * RATE // FPS
    voice = decode(narration, "highpass=f=70,acompressor=threshold=-20dB:ratio=2.2:attack=6:release=74")
    if not 0 < len(voice) <= length:
        raise ValueError("Set picture frames at 30 fps to contain the complete approved take.")
    active = voice[np.max(np.abs(voice), axis=1) > .012]
    if not len(active):
        raise ValueError("The narration contains no audible signal.")
    master = np.zeros((length, 2), np.float32)
    master[:len(voice)] = voice * level(-17) / np.sqrt(np.mean(active ** 2))
    if music := config.get("music"):
        track = decode(directory / music["file"], "highpass=f=69")
        if not len(track):
            raise ValueError("The music bed is empty.")
        track = np.tile(track, (math.ceil(length / len(track)), 1))[:length]
        rms = np.sqrt(np.mean(track ** 2))
        if not rms:
            raise ValueError("The music bed is silent.")
        keys = music.get("gain", [[0, 0], [min(.25, length / RATE / 2), 1], [length / RATE, 0]])
        if (not keys or any(not 0 <= at <= length / RATE or gain < 0 for at, gain in keys)
                or any(a[0] >= b[0] for a, b in zip(keys, keys[1:]))):
            raise ValueError("Use increasing music gain times within the picture and nonnegative gains.")
        gain = np.interp(np.arange(length) / RATE, *zip(*keys))
        master += track * (gain * level(music.get("level_db", -35.5)) / rms)[:, None]
    effects = {}
    for cue in config.get("effects", []):
        path = directory / cue["file"]
        start, duration = round(cue["at"] * RATE), round(cue["seconds"] * RATE)
        if not 0 <= start < length or duration <= 0:
            raise ValueError(f"Sound cue needs an in-range start and positive duration: {cue}")
        if path not in effects:
            effects[path] = decode(path, "highpass=f=48")
        cut = effects[path][:min(length - start, duration)].copy()
        if not len(cut):
            raise ValueError(f"Empty sound effect: {path}")
        fade = min(round(RATE * .032), len(cut) // 2)
        if fade:
            cut[:fade] *= np.linspace(0, 1, fade)[:, None]
            cut[-fade:] *= np.linspace(1, 0, fade)[:, None]
        master[start:start + len(cut)] += cut * level(cue["peak_db"]) / max(np.max(np.abs(cut)), .001)
    return master


def write_mix(master, destination):
    base = ["ffmpeg", "-hide_banner", "-y", "-f", "f32le", "-ar", str(RATE), "-ac", "2", "-i", "-"]
    audio = master.tobytes()
    norm = "loudnorm=I=-14:TP=-2:LRA=7"
    scan = subprocess.run(base + ["-af", norm + ":print_format=json", "-f", "null", "-"],
                          input=audio, check=True, capture_output=True).stderr.decode(errors="replace")
    fields = json.loads(scan[scan.rfind("{"):scan.rfind("}") + 1])
    measured = ":".join(f"measured_{name}={fields[f'input_{name.lower()}']}"
                        for name in ("I", "TP", "LRA", "thresh"))
    filters = (f"{norm}:{measured}:offset={fields['target_offset']}:linear=true,"
               f"aresample={RATE},apad,atrim=end_sample={len(master)}")
    subprocess.run(base + ["-loglevel", "error", "-af", filters, "-c:a", "pcm_s24le", str(destination)],
                   input=audio, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--out", type=Path, help="Output directory. Defaults to the project's Raw directory.")
    parser.add_argument("--narration-edit", type=Path,
                        help="Mix an edited copy of the approved take using its edited word alignment.")
    args = parser.parse_args()
    project = args.project.resolve()
    raw = project / "Raw"
    out = args.out or raw
    try:
        source = [path for path in raw.glob("elevenlabs-narration.*")
                  if path.is_file() and path.suffix.lower() in VOICE_EXTENSIONS]
        if len(source) != 1:
            raise ValueError("Place the one approved ElevenLabs take in Raw/elevenlabs-narration.<ext>.")
        frames = read_json(project / "Blender/project.json")["frames"]
        if type(frames) is not int or frames < 1:
            raise ValueError("Set a positive picture frame count in Blender/project.json.")
        groups = caption_groups(script_words(project / "script.txt"),
                                (project / "caption-phrases.txt").read_text(encoding="utf-8-sig"),
                                read_json(raw / "alignment/words.json"), frames / FPS)
        config = read_json(project / "sound-cues.json")
        if not isinstance(config, dict):
            raise ValueError("sound-cues.json must contain a JSON object.")
        mixed = mix_tracks(args.narration_edit or source[0], frames, config, project)
        out.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=out) as directory:
            temp = Path(directory)
            write_mix(mixed, temp / "mix.wav")
            (temp / "words.json").write_text(json.dumps(groups, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            for name in ("mix.wav", "words.json"):
                (temp / name).replace(out / name)
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Audio preparation failed. {error}\n")
    print(f"Prepared {len(groups)} captions and {frames / FPS:.3f}s of audio in {out}.")


if __name__ == "__main__":
    main()

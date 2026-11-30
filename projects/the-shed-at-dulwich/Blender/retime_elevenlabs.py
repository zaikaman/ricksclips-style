"""Retime the approved Blender image sequence to the supplied ElevenLabs narration."""
import argparse
from functools import lru_cache
import json
import math
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import PchipInterpolator

from finish import BASENAME, PROJECT, RAW, RENDERED, verify


KIT = PROJECT.parents[1]
WORK = RAW / "ElevenLabs"
FPS = 30
SOURCE_FRAMES = 1440
ANCHOR_PHRASES = (
    "reviews. It had", "It had never", "In 2017,", "writer Oobah", "listed his",
    "The menu", "You could order", "Good luck", "He staged", "shaving foam.",
    "One dish", "his foot.", "His friends", "The only thing", "When people called,",
    "he told them", "Suddenly,", "Six months later,", "The Shed at Dulwich",
    "number one in London.", "Then Oobah", "He opened.", "For one night,",
    "a DJ played", "cover the microwave.", "The main course?", "A one-pound",
    "plated like fine", "And the best part?", "Some guests", "book again.",
    "London's toughest", "garden shed with", "with a microwave."
)


def canonical(text):
    return re.sub(r"[^a-z0-9]", "", text.lower())


def locate(script, phrase):
    target = [canonical(word) for word in phrase.split()]
    normalized = [canonical(word) for word in script]
    hits = [i for i in range(len(script)) if normalized[i:i+len(target)] == target]
    if len(hits) != 1:
        raise ValueError(f"Expected one timing anchor for {phrase!r}, found {len(hits)}")
    return hits[0]


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def source_words(script):
    out = []
    for span in read_json(RAW / "captions.json"):
        text = span["w"].split()
        duration = (span["e"] - span["s"]) / len(text)
        for i, word in enumerate(text):
            out.append({"w": word, "s": span["s"] + i*duration, "e": span["s"] + (i+1)*duration})
    if [canonical(entry["w"]) for entry in out] != [canonical(word) for word in script]:
        raise ValueError("The approved picture's captions differ from the saved script.")
    return out


def new_words(script, voice_length):
    heard = read_json(WORK / "whisper/words.json")
    aliases = {"uba": "oobah", "delwich": "dulwich"}
    out = []
    cursor = 0
    for word in script:
        want = canonical(word)
        start = cursor
        tokens = []
        while cursor < len(heard):
            token = canonical(heard[cursor]["w"])
            cursor += 1
            tokens.append(aliases.get(token, token))
            candidate = "".join(tokens)
            if candidate == want or (want == "plated" and candidate == "playedit"):
                break
            if not want.startswith(candidate) and not (want == "plated" and candidate == "played"):
                raise ValueError(f"Check the supplied take near {word!r}: heard {candidate!r}")
        else:
            raise ValueError(f"The take ended before {word!r}.")
        out.append({"w": word, "s": heard[start]["s"], "e": heard[cursor-1]["e"]})
    if cursor != len(heard):
        raise ValueError("The supplied take has extra words after the script.")
    # The waveform puts the start of the closing sentence after the pause.
    out[locate(script, "London's toughest")]["s"] = 50.275
    out[-1]["e"] = voice_length
    return out


def group_captions(words):
    pairs = {("number", "one"), ("oobah", "butler"), ("garden", "shed"), ("shaving", "foam"),
             ("his", "foot"), ("fully", "booked"), ("six", "months"), ("he", "opened"),
             ("ready", "meal"), ("fine", "dining"), ("book", "again"), ("best", "part")}
    groups = []
    i = 0
    while i < len(words):
        a = words[i]
        if i+1 < len(words):
            b = words[i+1]
            phrase = a["w"] + " " + b["w"]
            small = (a["e"] - a["s"] < .14 and b["s"] - a["e"] < .12
                     and not a["w"].endswith((",", ".", "!", "?")) and len(phrase) < 20)
            if (canonical(a["w"]), canonical(b["w"])) in pairs or small or b["s"] <= a["s"]:
                groups.append({"w": phrase, "s": a["s"], "e": max(a["e"],b["e"])})
                i += 2
                continue
        groups.append(a)
        i += 1
    return groups


def prepare():
    from importlib.util import module_from_spec, spec_from_file_location
    spec = spec_from_file_location("dulwich_original_score", PROJECT / "Claude" / "mix.py")
    score = module_from_spec(spec)
    spec.loader.exec_module(score)
    voice = score.decode(RAW / "elevenlabs-narration.mp3", 2,
                         "highpass=f=78,acompressor=threshold=0.125:ratio=2.3:attack=7:release=90:makeup=1.15")
    voice_length = len(voice) / score.SR
    frame_count = math.ceil((voice_length + .25) * FPS)
    duration = frame_count / FPS
    if duration >= 60:
        raise ValueError("The supplied take and end beat exceed the under-60-second cut.")
    script = (PROJECT / "script.txt").read_text(encoding="utf-8-sig").split()
    original = source_words(script)
    replacement = new_words(script, voice_length)
    picks = sorted({locate(script, phrase) for phrase in ANCHOR_PHRASES})
    prior = [0., *(original[i]["s"] for i in picks), SOURCE_FRAMES/FPS]
    current = [0., *(replacement[i]["s"] for i in picks), duration]
    if np.any(np.diff(prior) <= 0) or np.any(np.diff(current) <= 0):
        raise ValueError("The picture or narration anchor points are out of order.")
    to_new = PchipInterpolator(prior, current)
    to_source = PchipInterpolator(current, prior)
    samples = np.clip(to_source(np.arange(frame_count)/FPS)*FPS, 0, SOURCE_FRAMES-1)
    words = group_captions(replacement)
    (WORK / "words.json").write_text(json.dumps(words, indent=2), encoding="utf-8")
    (WORK / "retime-plan.json").write_text(json.dumps({
        "frames": frame_count, "duration": duration, "voice_duration": voice_length,
        "anchors": [{"phrase": " ".join(script[i:i+5]), "old": original[i]["s"],
                     "elevenlabs": replacement[i]["s"]} for i in picks],
        "source_frames": samples.tolist()
    }, indent=2), encoding="utf-8")
    subprocess.run([sys.executable, str(KIT / "tools" / "captions.py"),
                    str(WORK / "words.json"), str(WORK / "captions.ass"), "--look", "cinematic"], check=True)
    audio = np.zeros((frame_count * (score.SR//FPS), 2), dtype=np.float32)
    score.add(audio, voice, 0)
    score.add_score(audio, to_new)
    score.master(audio, WORK)
    print(f"{len(picks)} speech anchors, {frame_count} frames, {duration:.3f}s", flush=True)


@lru_cache(maxsize=4)
def image_bytes(folder, index):
    return (folder / f"f{index:04d}.jpg").read_bytes()


def export(folder):
    plan = read_json(WORK / "retime-plan.json")
    count, duration = plan["frames"], plan["duration"]
    if duration >= 60 or abs(duration - count / FPS) > .001:
        raise ValueError("The timing plan must match its frame count and stay under 60 seconds.")
    for index in range(SOURCE_FRAMES):
        frame = folder / f"f{index:04d}.jpg"
        if not frame.is_file() or frame.stat().st_size < 1024:
            raise FileNotFoundError(f"Missing or incomplete source frame: {frame}")
    positions = plan["source_frames"]
    if (len(positions) != count or any(not 0 <= position < SOURCE_FRAMES for position in positions)
            or any(a > b for a,b in zip(positions,positions[1:]))):
        raise ValueError("The retime must map each output frame to an ordered source position.")
    name = BASENAME + "-ElevenLabs"
    RENDERED.mkdir(exist_ok=True)
    output = RENDERED / f"{name}.mp4"
    i = 2
    while output.exists() or output.with_suffix(".partial.mp4").exists():
        output = RENDERED / f"{name}_v{i}.mp4"
        i += 1
    partial = output.with_suffix(".partial.mp4")
    args = [
        "ffmpeg", "-v", "error", "-xerror", "-nostats", "-n", "-f", "image2pipe", "-framerate", str(FPS),
        "-c:v", "mjpeg", "-i", "pipe:0", "-i", "mix.wav",
        "-vf", "scale=in_color_matrix=bt601:out_color_matrix=bt709:in_range=full:out_range=limited,ass=captions.ass",
        "-map", "0:v:0", "-map", "1:a:0", "-t", f"{duration:.9f}",
        "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-threads", "6", "-pix_fmt", "yuv420p",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
        "-metadata", "title=The Fake Restaurant That Became #1 in London Without Serving Food",
        "-metadata", "comment=ElevenLabs narration supplied by the user. Music: Secret Garden by Eugenio Mininni and Fun Jazz by Francisco Alvear (Mixkit).",
        str(partial),
    ]
    with (WORK / "encode.log").open("wb") as log:
        with subprocess.Popen(args, cwd=WORK, stdin=subprocess.PIPE, stderr=log) as process:
            try:
                for j, source in enumerate(positions):
                    # Preserve complete Blender frames. Warping adjacent frames smears small
                    # screen lettering and duplicates moving silhouettes at occlusion edges.
                    index = min(SOURCE_FRAMES - 1, math.floor(source + .5))
                    process.stdin.write(image_bytes(folder, index))
                    if (j+1)%300 == 0:
                        print(f"Retimed {j+1}/{count} frames", flush=True)
            except BrokenPipeError as error:
                raise RuntimeError(f"FFmpeg stopped. See {log.name}") from error
            finally:
                process.stdin.close()
            if process.wait() != 0:
                raise RuntimeError(f"FFmpeg returned {process.returncode}. See {log.name}")
    actual = verify(partial, count)
    partial.rename(output)
    print(f"{output} | 1080x1920, {FPS} fps, {actual:.3f}s", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("prepare", "export"))
    parser.add_argument("--frames-dir", type=Path, default=RAW / "clean-cut-frames")
    args = parser.parse_args()
    if args.mode == "prepare":
        prepare()
    else:
        export(args.frames_dir.resolve())

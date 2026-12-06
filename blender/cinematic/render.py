"""Render and review a cinematic project from the kit."""
import argparse
import hashlib
import importlib.util
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


HERE = Path(__file__).resolve().parent
KIT = HERE.parents[1]
FPS = 30
PROFILES = {"stills": (".48", "10"), "review": (".48", "8"), "proxy": (".30", "5"), "final": ("1", "12")}
SHARED = [
    KIT / "blender/parts/a_lib.py", KIT / "blender/parts/b_props.py",
    HERE / "surfaces.py", HERE / "stage.py",
]
EXPORTER = HERE / "export_cards.mjs"
VOICE_EXTENSIONS = {".mp3", ".wav", ".m4a", ".aac", ".flac", ".ogg"}


def fingerprint(paths):
    h = hashlib.sha256()
    for source in sorted(paths):
        h.update(str(source.relative_to(KIT)).encode())
        h.update(source.read_bytes())
    return h.hexdigest()[:12]


def require_program(name):
    if not shutil.which(name):
        raise ValueError(f"{name} was not found on PATH.")


def blender_path(explicit):
    if explicit:
        found = shutil.which(explicit)
        if not found:
            raise ValueError(f"Blender executable not found: {explicit}")
        return found
    found = shutil.which("blender")
    if found:
        return found
    if os.name == "nt":
        installed = Path(os.environ.get("ProgramFiles", "C:/Program Files")) / "Blender Foundation"
        candidates = sorted(installed.glob("Blender */blender.exe"), key=lambda p: p.parent.name, reverse=True)
        portable_root = Path(os.environ.get("LOCALAPPDATA", "")) / "Programs" / "BlenderPortable"
        if portable_root.is_dir():
            candidates.extend(sorted(portable_root.glob("**/blender.exe"), key=lambda p: p.parent.name, reverse=True))
        if candidates:
            return str(candidates[0])
    raise ValueError("Blender was not found. Supply --blender with its executable path.")


def probe(media):
    return json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries",
        "format=duration:stream=codec_type,codec_name,width,height,avg_frame_rate,nb_frames",
        "-of", "json", str(media)
    ], text=True))


def require_narration(raw):
    sources = [path for path in raw.glob("elevenlabs-narration.*")
               if path.is_file() and path.suffix.lower() in VOICE_EXTENSIONS]
    if len(sources) != 1:
        raise ValueError(
            "Production needs one user-supplied ElevenLabs audio file. "
            "Send the tagged script and ask the user to upload their take. "
            "Save the chosen take as Raw/elevenlabs-narration.<ext>."
        )
    source = sources[0]
    require_program("ffprobe")
    data = probe(source)
    if ([stream.get("codec_type") for stream in data["streams"]] != ["audio"]
            or float(data["format"].get("duration", 0)) <= 0):
        raise ValueError(f"The supplied narration must be a playable audio file: {source}")
    return source


def check_media(project, frame_count):
    audio, words_file = (project / "Raw" / name for name in ("mix.wav", "words.json"))
    missing = [path.name for path in (audio, words_file) if not path.is_file()]
    if missing:
        raise ValueError(f"Final export needs {', '.join(missing)} in Raw. Stills and proxy are available.")
    duration = frame_count / FPS
    data = probe(audio)
    if [stream.get("codec_type") for stream in data["streams"]] != ["audio"]:
        raise ValueError("Raw/mix.wav must contain one audio stream.")
    if float(data["format"]["duration"]) > duration + .02:
        raise ValueError("The edited mix is longer than the picture. Set the frame count from the final mix.")
    words = json.loads(words_file.read_text(encoding="utf-8-sig"))
    if not isinstance(words, list) or not words:
        raise ValueError("Raw/words.json must contain timed captions.")
    previous = -1
    for word in words:
        if (not isinstance(word, dict) or not isinstance(word.get("w"), str) or not word["w"].strip()
                or not all(type(word.get(k)) in (int, float) for k in ("s", "e"))
                or not previous < word["s"] < word["e"] <= duration + .01 or word["s"] < 0):
            raise ValueError(f"Check caption text and timestamps near {word!r}.")
        previous = word["s"]
    filters = subprocess.check_output(["ffmpeg", "-hide_banner", "-filters"], text=True)
    if not re.search(r"\bass\s+V->V", filters):
        raise ValueError("FFmpeg needs the libass filter to burn in cinematic captions.")
    return audio, words_file


def pose_bank(project, raw):
    build_dir = project / "Blender"
    pose_inputs = [p for p in build_dir.rglob("*") if p.suffix in (".mjs", ".js")]
    pose_inputs += [EXPORTER, KIT / "characters/rick.js"]
    data = raw / f"poses-{fingerprint(pose_inputs)}"
    if not (data / "cards/hands.json").is_file():
        with tempfile.TemporaryDirectory(prefix="pose-export-", dir=raw) as folder:
            generated = Path(folder) / "generated"
            subprocess.run(["node", str(EXPORTER), str(build_dir / "cast.mjs"), str(generated / "cards")], check=True)
            try:
                generated.rename(data)
            except OSError:
                if not (data / "cards/hands.json").is_file():
                    raise
    return data


def render(args, project, parts, raw, folder, ranges, count, palette):
    require_program("node")
    if not (KIT / "tools/node_modules/playwright/index.mjs").is_file():
        raise ValueError("Install the kit's pose exporter dependencies once with npm ci --prefix tools.")
    executable = blender_path(args.blender)
    data = pose_bank(project, raw)
    scale, samples = PROFILES[args.mode]
    with tempfile.TemporaryDirectory(prefix="stage-", dir=raw) as temporary:
        source = Path(temporary) / "scene.py"
        subprocess.run(
            [sys.executable, str(KIT / "blender/build.py"), str(source), "--parts", *map(str, parts)],
            check=True
        )
        graphics = ["--gpu-backend", "vulkan", "--gpu-device", args.device, "--gpu-device-no-fallback"] if args.device else []
        shot_range = {
            "stills": ["--still-midpoints"],
            "review": ["--review", "--resume"],
        }.get(args.mode, ["--resume"])
        frames = ",".join(f"{first}-{last}" for first,last in ranges)
        subprocess.run([
            executable, "-b", *graphics, "--python-exit-code", "13", "-P", str(source), "--",
            "--demo", "--cinematic", "--batch-static", "--data", str(data), "--out", str(folder),
            "--total-frames", str(count), "--frames", frames, "--scale", scale, "--samples", samples,
            "--character-palette", palette, *shot_range,
        ], cwd=project, check=True)
    print(f"Frames: {folder}", flush=True)


def validate_frames(folder, count):
    for index in range(count):
        image = folder / f"f{index:04d}.jpg"
        if not image.is_file() or image.stat().st_size < 1024:
            raise ValueError(f"Missing or incomplete frame: {image}")


def frames_ready(folder, indices):
    return all(path.is_file() and path.stat().st_size >= 1024
               for path in (folder / f"f{index:04d}.jpg" for index in indices))


def frame_ranges(value, count):
    ranges = []
    for part in value.split(","):
        match = re.fullmatch(r"(\d+)(?:-(\d+))?", part)
        if not match:
            raise ValueError("Use inclusive frame ranges like 45-82,132-169.")
        first = int(match[1])
        last = int(match[2] or match[1])
        if not 0 <= first <= last < count:
            raise ValueError(f"Frame range must fall within 0-{count-1}.")
        ranges.append((first,last))
    ranges.sort()
    if any(a[1] >= b[0] for a,b in zip(ranges,ranges[1:])):
        raise ValueError("Frame ranges must not overlap.")
    return ranges


def cache_manifest(folder, manifest):
    folder.mkdir(exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=folder, delete=False) as stream:
        json.dump(manifest, stream, indent=2)
        temp = Path(stream.name)
    temp.replace(folder / "cache.json")


def reuse_frames(previous, folder, ranges, manifest):
    previous = previous.resolve()
    if previous == folder or previous.parent != folder.parent:
        raise ValueError("--reuse-from must point to an earlier cache inside this project's Raw folder.")
    old = json.loads((previous / "cache.json").read_text(encoding="utf-8"))
    if old != manifest:
        raise ValueError("The earlier cache has different render settings, narration, or frame count.")
    count = manifest["frames"]
    validate_frames(previous, count)
    changed = {i for first,last in ranges for i in range(first,last+1)}
    reused = 0
    for i in range(count):
        if i in changed:
            continue
        name = f"f{i:04d}.jpg"
        destination = folder / name
        try:
            os.link(previous / name, destination)
        except FileExistsError:
            continue
        except OSError:
            shutil.copyfile(previous / name,destination)
        reused += 1
    print(f"Reused {reused} frames. Rendering selected changes only.", flush=True)


def review_sheets(folder):
    from PIL import Image, ImageDraw

    samples = json.loads((folder / "review.json").read_text(encoding="utf-8"))
    items = sorted((int(frame), labels) for frame,labels in samples.items())
    per_sheet = 20
    for start in range(0,len(items),per_sheet):
        batch = items[start:start+per_sheet]
        sheet = Image.new("RGB",(800,304*math.ceil(len(batch)/5)),"#191919")
        draw = ImageDraw.Draw(sheet)
        for i,(frame,labels) in enumerate(batch):
            x,y = (i%5)*160,(i//5)*304
            with Image.open(folder / f"f{frame:04d}.jpg") as pic:
                pic.thumbnail((150,267),Image.Resampling.LANCZOS)
                sheet.paste(pic,(x+5,y))
            draw.text((x+5,y+269),f"f{frame:04d}  {frame/FPS:.2f}s",fill="white")
            first_label = labels[-1]
            draw.text((x+5,y+285),first_label[:25],fill="white")
        output = folder / f"review-{start//per_sheet+1:02d}.jpg"
        sheet.save(output,quality=91)
        print(f"Review sheet: {output}")


def export_proxy(folder, ranges, audio):
    for first,last in ranges:
        count = last-first+1
        preview = folder / f"proxy-{first:04d}-{last:04d}.mp4"
        # FFmpeg can read ahead into a gap when several distant ranges share one cache.
        with tempfile.TemporaryDirectory(prefix="proxy-", dir=folder) as temporary:
            sequence = Path(temporary)
            for frame in range(first,last+1):
                name = f"f{frame:04d}.jpg"
                try:
                    os.link(folder/name,sequence/name)
                except OSError:
                    shutil.copyfile(folder/name,sequence/name)
            command = [
                "ffmpeg", "-v", "error", "-xerror", "-y", "-framerate", str(FPS),
                "-start_number", str(first), "-i", str(sequence / "f%04d.jpg"),
            ]
            if audio is not None and audio.is_file():
                command += ["-ss", f"{first/FPS:.9f}", "-i", str(audio), "-map", "0:v:0",
                            "-map", "1:a:0", "-af", "apad", "-c:a", "aac"]
            command += ["-frames:v", str(count), "-t", f"{count/FPS:.9f}", "-c:v", "libx264",
                        "-crf", "18", "-pix_fmt", "yuv420p", str(preview)]
            subprocess.run(command, check=True)
        print(f"Preview: {preview}")


def export_final(project, folder, count, title, audio, words):
    raw = project / "Raw"
    pattern = str(folder / "f%04d.jpg")
    validate_frames(folder, count)
    rendered = project / "Rendered"
    rendered.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="encode-", dir=raw) as temporary:
        work = Path(temporary)
        ass = work / "captions.ass"
        encoded = work / "master.mp4"
        subprocess.run([
            sys.executable, str(KIT / "tools/captions.py"), str(words), str(ass), "--look", "cinematic"
        ], check=True)
        subprocess.run([
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-framerate", str(FPS), "-i", pattern,
            "-i", str(audio), "-vf",
            "scale=in_color_matrix=bt601:out_color_matrix=bt709:in_range=full:out_range=limited,ass=captions.ass",
            "-af", "apad", "-map", "0:v:0", "-map", "1:a:0", "-t", f"{count/FPS:.9f}",
            "-frames:v", str(count), "-c:v", "libx264", "-preset", "fast", "-crf", "17",
            "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-metadata", f"title={title}",
            str(encoded),
        ], cwd=work, check=True)
        data = probe(encoded)
        video, sound = data["streams"]
        duration = float(data["format"]["duration"])
        if (video["codec_name"] != "h264" or sound["codec_name"] != "aac"
                or (video["width"],video["height"]) != (1080,1920)
                or video["avg_frame_rate"] != f"{FPS}/1" or int(video["nb_frames"]) != count
                or abs(duration-count/FPS) > .012):
            raise ValueError(f"The encoded export differs from the project spec: {data}")
        subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", str(encoded), "-f", "null", "-"], check=True)
        version = 1
        while True:
            name = project.name if version == 1 else f"{project.name}_v{version}"
            output = rendered / f"{name}.mp4"
            try:
                os.link(encoded, output)
                break
            except FileExistsError:
                version += 1
        print(f"{output} | 1080x1920, {FPS} fps, {duration:.3f}s", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("mode", choices=(*PROFILES, "encode"))
    parser.add_argument("--frames", metavar="FIRST-LAST[,FIRST-LAST]", help="Render selected ranges. Final ranges require a separate encode.")
    parser.add_argument("--reuse-from", type=Path, metavar="CACHE",
                        help="Carry forward unaffected frames from an earlier complete proxy or final cache.")
    parser.add_argument("--calibration", action="store_true", help="Run a silent starter-scene setup check.")
    parser.add_argument("--blender", help="Blender executable path.")
    parser.add_argument("--device", help="Blender Vulkan device ID.")
    args = parser.parse_args()
    try:
        project = args.project.resolve()
        if project.parent != (KIT / "projects").resolve():
            raise ValueError("The project must be inside the kit's projects folder.")
        work = project / "Blender"
        if args.calibration and args.mode not in ("stills", "review", "proxy"):
            raise ValueError("--calibration is for silent setup checks using stills, review, or proxy.")
        spec_path = work / "project.json"
        parts = [*SHARED, work / "world.py", work / "timeline.py", HERE / "project_stage.py"]
        for required in [*parts, spec_path, work / "cast.mjs"]:
            if not required.is_file():
                raise ValueError(f"Missing project input: {required}")
        spec = json.loads(spec_path.read_text(encoding="utf-8-sig"))
        count = spec.get("frames")
        title = spec.get("title")
        if type(count) is not int or count < 1 or not isinstance(title, str) or not title.strip():
            raise ValueError("Set title and a positive integer frame count in Blender/project.json.")
        palette = spec.get("character_palette", "lit")
        if palette not in ("flat", "lit"):
            raise ValueError('character_palette must be "flat" or "lit".')

        if args.calibration and (count != 36 or any(
            (work / name).read_bytes() != (HERE / "starter" / name).read_bytes()
            for name in ("cast.mjs", "world.py", "timeline.py")
        )):
            raise ValueError("--calibration requires the unchanged 36-frame starter scene.")
        limit = spec.get("max_seconds")
        if limit is not None and (type(limit) not in (float, int) or not math.isfinite(limit) or limit <= count / FPS):
            raise ValueError("The picture must be shorter than the project's max_seconds.")
        if args.frames is not None and args.mode not in ("proxy", "final"):
            raise ValueError("Use --frames with proxy or final.")
        if args.reuse_from and (args.frames is None or args.calibration):
            raise ValueError("--reuse-from needs explicit changed --frames in production proxy or final mode.")
        ranges = frame_ranges(args.frames,count) if args.frames is not None else [(0,count-1)]
        raw = project / "Raw"
        raw.mkdir(exist_ok=True)
        narration = None if args.calibration else require_narration(raw)
        profile = "final" if args.mode == "encode" else args.mode
        if args.calibration:
            profile = f"calibration-{profile}"
        project_inputs = [p for p in work.rglob("*") if p.is_file() and "__pycache__" not in p.parts]
        if narration is not None:
            project_inputs.append(narration)
        source = fingerprint(set([*parts, *project_inputs, EXPORTER, KIT / "characters/rick.js", Path(__file__).resolve()]))
        frame_folder = raw / f"frames-{profile}-{source}"
        if args.mode in ("final", "encode") and args.frames is None:
            require_program("ffmpeg")
            require_program("ffprobe")
            audio, words = check_media(project, count)
        elif args.mode == "proxy":
            require_program("ffmpeg")
        elif args.mode == "review" and importlib.util.find_spec("PIL") is None:
            raise ValueError("Install Pillow for contact sheets with python -m pip install Pillow.")
        if args.mode != "encode":
            manifest = {
                "frames": count, "profile": profile, "fps": FPS,
                "settings": list(PROFILES[args.mode]),
                "shared": fingerprint([*SHARED, HERE / "project_stage.py", EXPORTER,
                                       KIT / "characters/rick.js", Path(__file__).resolve()]),
                "narration": fingerprint([narration]) if narration else None,
            }
            cache_manifest(frame_folder,manifest)
            if args.reuse_from:
                reuse_frames(args.reuse_from,frame_folder,ranges,manifest)
            if args.mode in ("proxy", "final"):
                indices = (i for first,last in ranges for i in range(first,last+1))
            elif args.mode == "review" and (frame_folder / "review.json").is_file():
                indices = map(int,json.loads((frame_folder / "review.json").read_text(encoding="utf-8")))
            else:
                indices = None
            if indices is not None and frames_ready(frame_folder,indices):
                print(f"Cached frames: {frame_folder}", flush=True)
            else:
                render(args, project, parts, raw, frame_folder, ranges, count, palette)
        if args.mode == "review":
            review_sheets(frame_folder)
        elif args.mode == "proxy":
            export_proxy(frame_folder,ranges,None if args.calibration else raw / "mix.wav")
        elif args.mode in ("final", "encode") and args.frames is None:
            export_final(project, frame_folder, count, title, audio, words)
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Render failed. {error}\n")


if __name__ == "__main__":
    main()

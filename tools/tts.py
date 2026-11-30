"""Import a supplied ElevenLabs take, or assist with an explicitly requested generation.

Usage:
  python3 tools/tts.py script.txt out.mp3 --web                   # explicitly open the Web UI and watch for a download
  python3 tools/tts.py script.txt out.mp3 --web --voice VOICE_ID  # open the Web UI with the chosen voice
  python3 tools/tts.py script.txt out.mp3 --check                 # prints the character/credit estimate and stops
  python3 tools/tts.py script.txt out.mp3 --from path/to/dl.mp3   # imports an already-downloaded ElevenLabs audio file
  python3 tools/tts.py script.txt out.mp3 --api --voice ID --yes  # legacy paid/API mode using ELEVEN_API_KEY

Explicit Web UI mode:
  1. Prints character count & estimated credit usage (~1 credit/char on Eleven v3).
  2. Copies the script text (including [audio tags]) to your clipboard.
  3. Opens ElevenLabs Text-to-Speech in your default browser using your logged-in account.
  4. Watches your Downloads folder and automatically moves the downloaded audio to `out.mp3`.

Optional `.env` / environment variables:
  ELEVEN_VOICE_ID        Default voice ID (optional in Web UI mode, required in --api mode)
  ELEVEN_VOICEOVERS_DIR  Optional folder to also save a backup copy of every generated voiceover
  ELEVEN_API_KEY         Only needed if running with --api

Rules:
- For video production, give the user the tagged script and receive their ElevenLabs download first.
- One take per generation. Never loop takes.
- Say the credit cost before generating (eleven_v3 costs about 1 credit per character).
- Recommended Web UI settings: Model = Eleven v3, Speed = 1.05, Stability = 0.35, Similarity = 0.80, Style = 0.45, Speaker Boost = On.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import time
import urllib.request
import webbrowser
from pathlib import Path

TTS_WEB_URL = "https://elevenlabs.io/app/speech-synthesis/text-to-speech"
AUDIO_EXTS = {".mp3", ".wav", ".m4a", ".aac", ".ogg", ".flac"}
PARTIAL_EXTS = {".crdownload", ".part", ".tmp", ".download", ".opdownload"}


def load_dotenv(path: str = ".env") -> dict[str, str]:
    """Read key=value pairs from a local .env file if present."""
    env: dict[str, str] = {}
    if not os.path.exists(path):
        return env
    with open(path, encoding="utf-8") as fh:
        for raw in fh:
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip().strip('"').strip("'")
    return env


def get_config(name: str, dotenv: dict[str, str]) -> str | None:
    """Resolve config value from environment first, then .env."""
    return os.environ.get(name) or dotenv.get(name)


def default_downloads_dir() -> Path:
    """Return the user's Downloads directory across Windows, macOS, and Linux."""
    if sys.platform.startswith("win"):
        try:
            import winreg

            with winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                r"Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders",
            ) as key:
                val, _ = winreg.QueryValueEx(key, "{374DE290-123F-4565-9164-39C4925E467B}")
                expanded = Path(os.path.expandvars(val))
                if expanded.is_dir():
                    return expanded
        except OSError:
            pass
    return Path.home() / "Downloads"


def copy_to_clipboard(text: str) -> bool:
    """Copy UTF-8 text to the system clipboard. Returns True on success."""
    try:
        if sys.platform.startswith("win"):
            ps_cmd = (
                "[Console]::InputEncoding = [System.Text.Encoding]::UTF8; "
                "Set-Clipboard -Value ([Console]::In.ReadToEnd())"
            )
            res = subprocess.run(
                ["powershell", "-NoProfile", "-Command", ps_cmd],
                input=text.encode("utf-8"),
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            return res.returncode == 0
        if sys.platform == "darwin":
            res = subprocess.run(["pbcopy"], input=text.encode("utf-8"))
            return res.returncode == 0
        for cmd in (
            ["wl-copy"],
            ["xclip", "-selection", "clipboard"],
            ["xsel", "--clipboard", "--input"],
        ):
            if shutil.which(cmd[0]):
                res = subprocess.run(cmd, input=text.encode("utf-8"))
                if res.returncode == 0:
                    return True
    except OSError:
        return False
    return False


def probe_duration(audio_path: Path) -> float | None:
    """Return duration in seconds via ffprobe, or None if unavailable."""
    if not shutil.which("ffprobe"):
        return None
    res = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "csv=p=0",
            str(audio_path),
        ],
        capture_output=True,
        text=True,
    )
    try:
        return float(res.stdout.strip())
    except ValueError:
        return None


def snapshot_audio_files(watch_dir: Path) -> dict[str, tuple[int, int]]:
    """Capture current audio files in watch_dir as {name: (size, mtime_ns)}."""
    snap: dict[str, tuple[int, int]] = {}
    if not watch_dir.is_dir():
        return snap
    for entry in watch_dir.iterdir():
        if not entry.is_file():
            continue
        if entry.suffix.lower() in AUDIO_EXTS:
            try:
                st = entry.stat()
                snap[entry.name] = (st.st_size, st.st_mtime_ns)
            except OSError:
                continue
    return snap


def wait_for_download(watch_dir: Path, baseline: dict[str, tuple[int, int]], timeout: int) -> Path:
    """Wait for a newly downloaded audio file in watch_dir to finish writing."""
    deadline = time.monotonic() + timeout
    stable_sizes: dict[Path, tuple[int, int]] = {}

    while time.monotonic() < deadline:
        has_partial = False
        candidates: list[tuple[int, Path]] = []

        for entry in watch_dir.iterdir():
            if not entry.is_file() or entry.name.startswith((".", "~$")):
                continue
            suf = entry.suffix.lower()
            if suf in PARTIAL_EXTS:
                has_partial = True
                continue
            if suf not in AUDIO_EXTS:
                continue
            try:
                st = entry.stat()
            except OSError:
                continue
            if st.st_size <= 0:
                continue
            prev = baseline.get(entry.name)
            if prev is None or (st.st_size, st.st_mtime_ns) != prev:
                candidates.append((st.st_mtime_ns, entry))

        if candidates and not has_partial:
            # Pick the most recently modified new audio file
            candidates.sort(reverse=True)
            target = candidates[0][1]
            try:
                size_now = target.stat().st_size
                with open(target, "rb"):
                    pass
            except OSError:
                time.sleep(0.5)
                continue

            prev_size, count = stable_sizes.get(target, (-1, 0))
            if size_now == prev_size:
                count += 1
            else:
                count = 1
            stable_sizes[target] = (size_now, count)
            if count >= 2:
                return target

        time.sleep(0.5)

    raise TimeoutError(f"Timed out after {timeout}s waiting for a downloaded audio file in {watch_dir}")


def finalize_audio(src: Path, dst: Path, keep_download: bool, voiceovers_dir: str | None) -> None:
    """Place or convert src to dst, and optionally copy to Voiceovers."""
    dst.parent.mkdir(parents=True, exist_ok=True)
    src_ext = src.suffix.lower()
    dst_ext = dst.suffix.lower()

    if dst_ext and src_ext != dst_ext and shutil.which("ffmpeg"):
        cmd = ["ffmpeg", "-y", "-v", "error", "-i", str(src)]
        if dst_ext == ".mp3":
            cmd += ["-c:a", "libmp3lame", "-b:a", "128k"]
        elif dst_ext == ".wav":
            cmd += ["-c:a", "pcm_s16le"]
        cmd.append(str(dst))
        res = subprocess.run(cmd)
        if res.returncode != 0:
            raise RuntimeError(f"ffmpeg failed converting {src} -> {dst}")
        if not keep_download and src.resolve() != dst.resolve():
            src.unlink(missing_ok=True)
    else:
        if src.resolve() != dst.resolve():
            if keep_download:
                shutil.copy2(src, dst)
            else:
                shutil.move(str(src), str(dst))

    dur = probe_duration(dst)
    dur_str = f" ({dur:.2f}s)" if dur is not None else ""
    print(f"wrote {dst}{dur_str}")

    if voiceovers_dir:
        vdir = Path(voiceovers_dir)
        vdir.mkdir(parents=True, exist_ok=True)
        backup = vdir / dst.name
        if backup.resolve() != dst.resolve():
            shutil.copy2(dst, backup)
            print(f"saved backup copy -> {backup}")


def run_api(text: str, out: Path, voice: str | None, key: str | None, voiceovers_dir: str | None) -> None:
    """Legacy ElevenLabs REST API generation."""
    if not voice:
        sys.exit("Pass --voice VOICE_ID or set ELEVEN_VOICE_ID for --api mode.")
    if not key:
        sys.exit("Set ELEVEN_API_KEY (env var or .env) for --api mode, or omit --api to use the free Web UI.")
    body = {
        "text": text,
        "model_id": "eleven_v3",
        "voice_settings": {
            "stability": 0.35,
            "similarity_boost": 0.8,
            "style": 0.45,
            "use_speaker_boost": True,
            "speed": 1.05,
        },
    }
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{voice}?output_format=mp3_44100_128",
        data=json.dumps(body).encode("utf-8"),
        method="POST",
        headers={"xi-api-key": key, "Content-Type": "application/json", "Accept": "audio/mpeg"},
    )
    out.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(req, timeout=300) as r, open(out, "wb") as f:
        f.write(r.read())
    dur = probe_duration(out)
    dur_str = f" ({dur:.2f}s)" if dur is not None else ""
    print(f"wrote {out}{dur_str}")
    if voiceovers_dir:
        vdir = Path(voiceovers_dir)
        vdir.mkdir(parents=True, exist_ok=True)
        backup = vdir / out.name
        if backup.resolve() != out.resolve():
            shutil.copy2(out, backup)
            print(f"saved backup copy -> {backup}")


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Import a supplied ElevenLabs recording, or explicitly request Web UI or API assistance.",
    )
    p.add_argument("script", help="Path to script.txt")
    p.add_argument("out", help="Destination audio file (e.g. voice.mp3)")
    p.add_argument("--voice", help="ElevenLabs Voice ID (or set ELEVEN_VOICE_ID)")
    p.add_argument("--check", action="store_true", help="Print character/credit estimate and exit without opening browser")
    p.add_argument("--yes", action="store_true", help="Confirm generation (required in --api mode; optional in Web UI mode)")
    p.add_argument("--api", action="store_true", help="Use paid ElevenLabs REST API instead of the Web UI")
    p.add_argument("--web", action="store_true", help="Explicitly open ElevenLabs Web UI and watch for the download")
    p.add_argument("--from", dest="from_file", help="Import an already-downloaded audio file instead of watching Downloads")
    p.add_argument("--watch-dir", help="Downloads folder to watch (defaults to your OS Downloads folder)")
    p.add_argument("--keep-download", action="store_true", help="Copy instead of moving the downloaded file from Downloads")
    p.add_argument("--voiceovers", help="Also copy final audio into this Voiceovers folder (or set ELEVEN_VOICEOVERS_DIR)")
    p.add_argument("--no-browser", action="store_true", help="Do not open a browser tab (just copy script & watch Downloads)")
    p.add_argument("--no-clipboard", action="store_true", help="Do not overwrite your clipboard")
    p.add_argument("--timeout", type=int, default=1800, help="Seconds to wait for Web UI download (default: 1800)")
    return p.parse_args()


def main() -> None:
    args = parse_args()
    dotenv = load_dotenv()
    voice = args.voice or get_config("ELEVEN_VOICE_ID", dotenv)
    voiceovers_dir = args.voiceovers or get_config("ELEVEN_VOICEOVERS_DIR", dotenv)
    out = Path(args.out)

    if args.from_file:
        src = Path(args.from_file)
        if not src.is_file():
            sys.exit(f"Downloaded audio file not found: {src}")
        finalize_audio(src, out, keep_download=True, voiceovers_dir=voiceovers_dir)
        return

    if not (args.check or args.web or args.api):
        sys.exit("Provide the tagged script and ask the user for their ElevenLabs recording. Import it with --from.")

    script_path = Path(args.script)
    if not script_path.is_file():
        sys.exit(f"Script file not found: {script_path}")
    text = script_path.read_text(encoding="utf-8").strip()
    if not text:
        sys.exit(f"Script file is empty: {script_path}")

    print(f"{len(text)} characters  ->  about {len(text)} credits (eleven_v3), 1 take")
    if args.check:
        print("Check only (--check). Not opened or generated.")
        return

    if args.api and not args.web:
        if not args.yes:
            sys.exit("Not generated. Re-run with --yes once the cost is approved.")
        run_api(text, out, voice, get_config("ELEVEN_API_KEY", dotenv), voiceovers_dir)
        return

    watch_dir = Path(args.watch_dir).expanduser() if args.watch_dir else default_downloads_dir()
    if not watch_dir.is_dir():
        sys.exit(f"Watch folder does not exist: {watch_dir} (pass --watch-dir <folder>)")

    baseline = snapshot_audio_files(watch_dir)

    if not args.no_clipboard:
        copied = copy_to_clipboard(text)
        if copied:
            print("Script copied to clipboard (ready to paste with Ctrl+V).")
        else:
            print(f"Could not copy to clipboard automatically; copy from {script_path}.")

    url = f"{TTS_WEB_URL}?voiceId={voice}" if voice else TTS_WEB_URL
    print("\nRecommended Web UI settings:")
    print("  Model: Eleven v3  |  Speed: 1.05  |  Stability: 0.35  |  Similarity: 0.80  |  Style: 0.45  |  Speaker Boost: On")
    if voice:
        print(f"  Voice ID: {voice}")

    if not args.no_browser:
        print(f"Opening ElevenLabs Web UI: {url}")
        webbrowser.open(url)

    print(f"\nIn your browser: paste the script, click Generate (1 take), then click Download.")
    print(f"Watching {watch_dir} for the downloaded audio file (Ctrl+C to cancel)...")
    try:
        downloaded = wait_for_download(watch_dir, baseline, timeout=args.timeout)
    except KeyboardInterrupt:
        sys.exit("\nCancelled.")
    except TimeoutError as exc:
        sys.exit(str(exc))

    print(f"Detected download: {downloaded.name}")
    finalize_audio(downloaded, out, keep_download=args.keep_download, voiceovers_dir=voiceovers_dir)


if __name__ == "__main__":
    main()

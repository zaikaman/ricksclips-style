"""Reproduce the historical Edge narration when explicitly requested."""
import argparse
import asyncio
import json
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
RAW = PROJECT / "Raw"


async def main():
    import edge_tts

    story = (PROJECT / "script.txt").read_text(encoding="utf-8-sig").strip()
    speaker = edge_tts.Communicate(story, "en-GB-RyanNeural", rate="+13%", boundary="WordBoundary")
    words = []
    with (RAW / "voice-aligned.mp3").open("wb") as voice:
        async for packet in speaker.stream():
            if packet["type"] == "audio":
                voice.write(packet["data"])
            elif packet["type"] == "WordBoundary":
                start = packet["offset"] / 10_000_000
                end = start + packet["duration"] / 10_000_000
                words.append({"w": packet["text"], "s": start, "e": end})
    (RAW / "voice-aligned.json").write_text(json.dumps(words, indent=2), encoding="utf-8")
    print(f"{len(words)} timed words, last word ends at {words[-1]['e']:.2f}s")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reproduce-edge-draft", action="store_true",
                        help="Use Edge TTS only when the user explicitly asks for the historical draft voice.")
    if not parser.parse_args().reproduce_edge_draft:
        parser.error("Send the tagged script and ask for the user's ElevenLabs recording for production.")
    asyncio.run(main())

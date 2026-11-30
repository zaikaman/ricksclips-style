"""Assemble the standard stage or a project-specific Blender stage."""
import argparse
from pathlib import Path


HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", nargs="?", type=Path, default=HERE / "scene.py")
    parser.add_argument("--parts", type=Path, nargs="+", help="Ordered project and kit parts. Kit filenames resolve under blender/parts.")
    args = parser.parse_args()
    parts = args.parts or sorted((HERE / "parts").glob("*.py"))
    parts = [p if p.is_file() else HERE / "parts" / p for p in parts]
    text = []
    for part in parts:
        if not part.is_file():
            parser.error(f"Blender part does not exist: {part}")
        text.append(f"\n# --- {part.name} ---\n{part.read_text(encoding='utf-8')}")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(text), encoding="utf-8")
    print(f"Built {args.output} from {len(parts)} parts")


if __name__ == "__main__":
    main()

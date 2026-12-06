"""Scaffold a narrated Short with the kit’s cinematic Blender workflow."""
import argparse
import json
import re
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def cinematic(project, title):
    template = ROOT / "blender" / "cinematic" / "starter"
    shutil.copytree(template, project / "Blender", ignore=shutil.ignore_patterns("__pycache__", "shot-plan.md"))
    shutil.copyfile(template / "shot-plan.md", project / "shot-plan.md")
    spec = {"title": title, "frames": 36, "max_seconds": 60, "character_palette": "flat"}
    (project / "Blender" / "project.json").write_text(json.dumps(spec, indent=2) + "\n", encoding="utf-8")
    (project / "caption-phrases.txt").touch()
    (project / "sound-cues.json").write_text('{}\n', encoding="utf-8")
    for name in ("Raw", "Rendered"):
        (project / name).mkdir()


def web(project):
    target = project / "web"
    shutil.copytree(ROOT / "engine" / "web", target)
    shutil.copyfile(target / "main_template.js", target / "main.js")
    shutil.copyfile(ROOT / "kit" / "example" / "soldier" / "story.js", target / "story_reference.js")
    (project / f"{project.name}_cast.js").write_text("export const CAST = {};\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slug", help="Project directory name, such as my-short.")
    parser.add_argument("--title", help="Video title and MP4 metadata.")
    parser.add_argument("--web", action="store_true", help="Use the original three.js scaffold.")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-zA-Z0-9]+(?:[-_][a-zA-Z0-9]+)*", args.slug):
        parser.error("Use a slug with letters, digits, hyphens, and underscores.")
    project = ROOT / "projects" / args.slug
    if project.exists():
        parser.error(f"Project already exists: {project}")
    project.mkdir(parents=True)
    if args.web:
        web(project)
    else:
        cinematic(project, args.title or args.slug.replace("-", " ").replace("_", " ").title())
    (project / "script.txt").touch()
    print(f"Created {project}")
    if not args.web:
        print(f"Render the calibration scene: python blender/cinematic/render.py projects/{args.slug} review --calibration")
        print("Plan story beats and realistic surroundings in shot-plan.md. See the approved cut and examples in docs/14_ISLAND_WITH_ONE_RULE_STANDARD.md.")


if __name__ == "__main__":
    main()

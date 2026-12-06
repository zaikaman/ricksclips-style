# Ricks Clips Style Kit

Made by **@caesarscales** (X). Free and open source.

Make narrated vertical shorts with flat stickmen acting in detailed, realistic Blender sets. *The €4,000 Island With One Rule* sets the look and pacing for the cinematic workflow. The kit also includes the original browser-based renderer.

It's built from a measured, frame-by-frame study of 19 Ricks Clips videos (~33,000 frames) and every lesson learned making
videos with it. Copy the *style*; write your own stories, scripts, characters and shots.

## Read first
| Doc | What |
|---|---|
| **[RULEBOOK.md](RULEBOOK.md)** | **The mandatory rules + pre-delivery checklist.** |
| [CLAUDE.md](CLAUDE.md) | Instructions for Claude sessions working in this repo |
| [docs/01_STYLE_BIBLE.md](docs/01_STYLE_BIBLE.md) | Locked character style, motion rules, camera, sets, glow, captions, audio |
| [docs/02_SCRIPT_WRITING.md](docs/02_SCRIPT_WRITING.md) | The Ricks script formula |
| [docs/03_HOOK_WRITING.md](docs/03_HOOK_WRITING.md) | Triple hook: context, lean, contrarian snapback |
| [docs/04_PIPELINE.md](docs/04_PIPELINE.md) | Script → voice → timing → captions → cast → world → stills → mix → PC render |
| [docs/05_LESSONS_AND_FEEDBACK.md](docs/05_LESSONS_AND_FEEDBACK.md) | Mistakes already made once, so they never happen twice |
| [docs/07_RICKS_DEEP_STUDY.md](docs/07_RICKS_DEEP_STUDY.md) | **Measured frame-by-frame study of 19 Ricks videos**: motion layers, camera, transitions, hooks, scripts, sound, targets |
| [docs/08_SET_QUALITY_CELYXI_STUDY.md](docs/08_SET_QUALITY_CELYXI_STUDY.md) | The set-quality bar: why detailed sets read as expensive |
| [docs/09_CINEMATIC_BLENDER.md](docs/09_CINEMATIC_BLENDER.md) | Textured Blender sets, pose attachments, and reference-based motion review |
| [docs/10_X_VIDEO_QUALITY.md](docs/10_X_VIDEO_QUALITY.md) | The X reference and the kit’s measured quality comparisons |
| **[Production standard](docs/14_ISLAND_WITH_ONE_RULE_STANDARD.md)** | **The approved island cut, realistic sets, flat stickmen, fast coverage, and delivery checks** |

For Blender, compare motion with `tools/study/qa_motion.py VIDEO --reference reference/island-with-one-rule/approved-visual-reference.mp4` and run `tools/study/audit_cinematic.py PROJECT MP4 --verify-delivery`. The no-reference motion thresholds belong to the earlier web workflow.

## Layout
```
characters/   rick.js (LOCKED renderer), rick_ext.js (extra outfits/hats/props), sheets/ (roster)
engine/web/   three.js world, ink/DOF/grade passes, motion helpers, toonbase; main_template.js
tools/        tts.py, tighten_voice.py, timing.py, captions.py, build_toon.py, new_project.py,
              render.mjs (cloud stills), render_pc.mjs + RENDER.bat (PC GPU render), sheet.py, fonts/
tools/study/  the measurement tools (motion, audio, transcripts) + the qa_motion gate
reference/    Style measurements and look-match reports
kit/          the original cartoon-short-kit this grew out of
```

## Quick start for cinematic Blender

```powershell
npm ci --prefix tools
python -m pip install Pillow numpy
python tools/new_project.py my-video
python blender/cinematic/render.py projects/my-video review --calibration
```

The first render is a silent setup check in a detailed workshop with bundled photographic materials. For production, send the user the tagged ElevenLabs script and ask for their downloaded take. Once it arrives, time the performance and captions to it. Check the difficult interactions with `review` and `proxy --frames` before the full render. The scaffold includes a flat cast palette, an acted pose-bank example, a shot plan with a set-detail section, caption phrases and sound-cue inputs. [Cinematic Blender workflow](docs/09_CINEMATIC_BLENDER.md) · [Approved island cut and source](docs/14_ISLAND_WITH_ONE_RULE_STANDARD.md)

## Quick start for the original web pipeline
```bash
python3 tools/new_project.py my-video --web  # scaffold the three.js project
# Write the script, send the tagged version, and wait for the user's ElevenLabs download.
python3 tools/tts.py projects/my-video/script.txt voice.mp3 --from path/to/elevenlabs-download.mp3
python3 tools/tighten_voice.py voice.mp3 voice_tight.wav            # silence-only trimming
python3 tools/timing.py voice_tight.wav projects/my-video/script.txt --out projects/my-video/work
python3 tools/captions.py projects/my-video/work/words.json projects/my-video/captions.ass
python3 tools/build_toon.py projects/my-video
```
Then the world, story, stills check, mix and the PC render: see docs/04_PIPELINE.md.

For an explicitly requested generation, `tools/tts.py --web` assists with the user's ElevenLabs browser session and `--api --yes` uses an approved API key. Keep any credentials local.

Start with the [approved Island With One Rule visual reference](reference/island-with-one-rule/approved-visual-reference.mp4). For more prop contact and staging examples, watch [Five More Years](reference/five-more-years/approved-visual-reference.mp4), [LEGO Octopus](reference/lego-octopus/approved-visual-reference.mp4) and [Japan office](reference/japan-office/approved-visual-reference.mp4). These are silent playback copies with the original edit and captions. Narration, working audio, and the full production exports stay local.
Built on the cartoon-short-kit and github.com/mromidev/claude-animated-shorts (MIT).

## How the original web pipeline makes a video
1. **Script**: pick the story and write it (docs/02, docs/03).
2. **Voice handoff**. Give the user the tagged script and wait for their ElevenLabs download. Import it with `tools/tts.py --from`, then tighten pauses without clipping words.
3. **Word timing**: Whisper (`tools/timing.py`) records when every word is said; everything is timed to it.
4. **Characters**: drawn with code on an HTML canvas (circles, lines, colours), not an AI image generator. Every pose is a flat cutout card.
5. **Frame plan**: three.js plans the camera path and where each character stands.
6. **3D world**: Python builds every set in Blender from simple shapes with cartoon light and an ink outline (`blender/`).
7. **Render**: EEVEE on your GPU, frame by frame, with the character cards placed in the 3D world.
8. **Sound**: real sound effects from free sites (Mixkit, Pixabay) on the exact frames where things happen.
9. **Captions**: `tools/captions.py` turns the word times into 1-2 word captions.
10. **Finish**: ffmpeg joins the frames, adds a soft glow, burns in captions and mixes the sound.
11. **One click**: the heavy steps run on your PC from a .bat file, not in the cloud.

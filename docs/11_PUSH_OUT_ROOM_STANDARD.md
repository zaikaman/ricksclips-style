# Japan office Short staging study

The revised cut of *The Job Where You're Paid to Do Nothing* is a secondary reference for object handoffs, doorway staging and held reactions. The Japan master is a 59.333-second, 1080 × 1920 Blender short at 30 fps with the approved narration. Start new projects with the [Island With One Rule production standard](14_ISLAND_WITH_ONE_RULE_STANDARD.md). The [X study](10_X_VIDEO_QUALITY.md) remains a comparison for pacing, depth and motivated camera movement. For each new project, use the supplied visual reference where available and design original characters, environments and story actions.

[Watch or download the bundled visual reference](../reference/japan-office/approved-visual-reference.mp4). It preserves the full edit at 720 × 1280 and 30 fps, including the captions. Follow the beats below with the matching scene files open.

## Watch these beats before staging

| Time in the approved cut | Look for | Where to find the implementation |
| --- | --- | --- |
| 0.0–2.1 s | The manager pushes a supported folder. The worker follows it with their eyes, blinks, recoils and lifts a hand. Both people and the folder read in the same geography. | `assignment`, `TRANSFER`, `TRANSFER_ARM`, worker `notice` bank |
| 6.9–12.4 s | The two walk cycles have different phases. The handle moves with the door, and the wrist clears the jamb. The camera sees the room through a real opening. | `walk`, `door`, `DOOR_HINGE`, `HANDLE_LOCAL`, `attached_props` |
| 12.4–16.5 s | The camera pulls back from the clock far enough to show both chairs. The neighbor raises the phone, looks up from it, then changes expression. | `room`, `phone`, `PHONE`, neighbor `phone` bank |
| 24.8–26.3 s | A can falls into a modeled pickup recess and settles on its shelf behind the lip. | `vend`, `VEND_CAN`, `animated_props` |
| 35.9–40.1 s | The empty seat and the worker’s reaction share a frame. The mug ring is the follow-up detail. | `morning`, `empty`, `mug`, worker `missing` bank |
| 50.8–59.3 s | The hand pushes and releases the supported form. The clock leads back to the worker as the room loses light. | `forms`, `PAPER_ARM`, `RESIGN`, `end`, `ROOM_TUBE_GAIN` |

[Shot plan](../projects/japans-push-out-room/shot-plan.md) · [Cast and timed actions](../projects/japans-push-out-room/Blender/cast.mjs) · [3D sets and lighting](../projects/japans-push-out-room/Blender/world.py) · [Camera, blocking and contact markers](../projects/japans-push-out-room/Blender/timeline.py)

## Build the new short

1. Scaffold from the kit root with `python tools/new_project.py <slug>`. Write a tagged script and wait for the user’s chosen ElevenLabs take. Keep the downloaded file in `Raw/elevenlabs-narration.<ext>`. The finished example uses the original delivery speed.
2. Make the hardest story beat first. In `shot-plan.md`, identify what the audience sees, what the character notices, when the reaction changes, and which object or body part supports the action. Block the approach, contact, closest clearance, travel and release. Shoot it with a near edge, a readable subject and a background the camera can reveal.
3. Build the character acting in `cast.mjs`. Set `acted: true` on the production character. Use a 25-sample `acting` bank as a starting point for a short reaction. Put the first look, blink, recoil, gesture and recovery on different keys. Let the body settle and keep the reaction visible long enough to read. Stagger different actors’ movements. Use the generated [acting example](../blender/cinematic/starter/acting.mjs) and [pose and walk helpers](../blender/cinematic/starter/performance.py).
4. Build original 3D sets at a consistent scale. Use a textured near edge, modeled midground furniture or props, and actual geometry behind openings. Add detail where the lens gets close. Use a visible light source and a softer fill. Let light color or intensity change when the story changes. Read the folder, handle, chair and can sequences as examples of camera framing around real contact.
5. Mark story cues, support changes and minimum clearance in `REVIEW_TIMES`. Use `review` to inspect first, middle and last frames and the intermediate camera keys. Use `proxy --frames` with the approved mix to play the hardest actions at speed. Check the full storyboard and the captions at phone size before the final render.
6. Run the full delivery audit after encoding. It checks the file and makes consecutive-frame sheets. Inspect all shot rows and all contact windows, then review the edit in motion. For a local repair, rerender every affected range, including incoming dissolves, and audit the new version again. [Commands and recovery workflow](09_CINEMATIC_BLENDER.md#render-repair-and-deliver)

## Time the captions and sound

Run `timing.py` on the chosen take and save its word alignment in `Raw/alignment`. Listen at disagreements before correcting the word timings or script. Write `caption-phrases.txt` with one short phrase per line or use `|` between phrases. Keep the wording and punctuation from the tagged script, with performance tags removed. Write `sound-cues.json` using local assets with appropriate reuse rights.

```powershell
python tools/timing.py projects/my-video/Raw/elevenlabs-narration.mp3 projects/my-video/script.txt --out projects/my-video/Raw/alignment
python tools/prepare_cinematic_audio.py projects/my-video
```

Set `Blender/project.json` to contain the complete chosen take at 30 fps before preparing the mix. The helper checks transcript coverage, preserves approved take speed, and builds `Raw/words.json` and a frame-aligned stereo `Raw/mix.wav`. It targets −14 LUFS and −2 dBTP. Optional `music` takes a `file`, `level_db` and ordered `gain` pairs of seconds and linear gain. Optional `effects` entries use `at`, `file`, `peak_db` and `seconds`. Resolve sound paths from the project folder. An empty JSON object prepares a voice-only mix. Keep the music and effects beneath the narration and audition the cuts.

[Approved caption phrasing](../projects/japans-push-out-room/caption-phrases.txt) · [Approved sound cues](../projects/japans-push-out-room/sound-cues.json) show the caption groupings and where the edit places effects and ducks the music. Choose appropriately licensed sounds for the new action. The starter accepts a voice-only mix while you block the first shot.

## Verify against the benchmark

Install OpenCV with `python -m pip install opencv-python` to run the motion comparison. The revised cut passed 24 shot reviews, 31 marked contact windows and 85 caption checks. Its encoded soundtrack measured −14.0 LUFS and −2.0 dBTP. The motion estimator found 36.55% average moving area and a 2.04-second interval between detected composition changes. The X mine reference measured 34.09% and 1.75 seconds respectively. The approved office edit uses 14 detected hard cuts and the mine reference uses 9. Use the comparison to locate pacing and coverage gaps, then judge the actual acting, contact, transitions and legibility by eye.

```powershell
python tools/study/qa_motion.py projects/my-video/Rendered/my-video.mp4 --reference reference/japan-office/approved-visual-reference.mp4
python tools/study/audit_cinematic.py projects/my-video projects/my-video/Rendered/my-video.mp4 --verify-delivery
```

The bundled reference is a silent copy for visual comparisons. The full master and working audio are local. Use the mix targets above and audition the new short with its own soundtrack.

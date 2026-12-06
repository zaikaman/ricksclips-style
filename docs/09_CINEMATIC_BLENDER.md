# Textured Blender workflow for future Shorts

Use this workflow with the [approved Island With One Rule cut and production standard](14_ISLAND_WITH_ONE_RULE_STANDARD.md). Its timestamped examples show how the finished cut connects realistic sets, flat stickmen, performance and camera.

## Start a new short

Use Python, Node.js, Microsoft Edge, Blender 5.3, FFmpeg with the libass filter, Pillow for review sheets, NumPy for audio preparation and delivery checks, and OpenCV for motion comparisons. These commands run from the kit root. Install faster-whisper for word-level alignment to the new narration.

```powershell
npm ci --prefix tools
python -m pip install Pillow numpy opencv-python faster-whisper
python tools/new_project.py my-video --title "My Video"
python blender/cinematic/render.py projects/my-video review --calibration
```

The silent 36-frame calibration checks the renderer and shows how photographic texture maps, modelled hardware, foreground props and practical light read around a flat character. For production, send the user the script with `[excited]` on the hook and on the major turns, using the [narration style guide](02_SCRIPT_WRITING.md#direct-the-narration). Ask them to upload their downloaded take and wait for it before timing or rendering the video. If the user has already uploaded the chosen take, use it directly.

Use `shot-plan.md` to map the opening, physical story beats, payoff and set details. Plan the hardest interaction before building the other shots. Use the [island scene walkthrough](14_ISLAND_WITH_ONE_RULE_STANDARD.md#what-to-study-in-the-cut) to find worked examples. [Five More Years](13_FIVE_MORE_YEARS_STANDARD.md#plan-the-action-before-the-camera), [Japan office](11_PUSH_OUT_ROOM_STANDARD.md) and the [X video comparison](10_X_VIDEO_QUALITY.md) cover additional approaches to staging, depth and pacing.

| Input | What to put there |
| --- | --- |
| `script.txt` | The original narration. |
| `Raw/elevenlabs-narration.<ext>` | The original, user-supplied ElevenLabs download. Keep one chosen take here. Accepts MP3, WAV, M4A, AAC, FLAC, and OGG. |
| `Blender/project.json` | Video title, total picture frames at 30 fps, and an optional exclusive runtime limit. Round up from the edited mix so every spoken word fits. |
| `Blender/world.py` | Original 3D geometry, practical lights, materials, and set registrations in `SETS` and `SET_LIGHT`. Register each animated object or its parent in `MOVING_OBJECTS` so batching preserves it. Keep project-specific assets under `Blender/` so edits invalidate the render cache. |
| `Blender/assets/` | Local photographs or texture maps and their source notes. The starter includes two wood materials ready to use. |
| `Blender/cast.mjs` | New character wardrobe and pose banks exported as `cast` and `banks`. The pose ID is character, action, and frame joined by hyphens. |
| `Blender/timeline.py` | Ordered `SHOTS` starting at zero, with 3D camera keys and f-stops. Define `actors(shot, time)` and `animated_props(shot, time)`. Use `attached_props(shot,time,hands)` for physical hand attachments and `accent_at(shot,time,key)` for optional close-ups. Add accent midpoints to `ACCENT_MIDPOINTS` and physical action beats to `REVIEW_TIMES`. |
| `Raw/alignment/words.json` | Reviewed word timing from `tools/timing.py` on the audio used in the edit. |
| `caption-phrases.txt` and `sound-cues.json` | Script phrases in spoken order and local music and effect cues. |
| `Raw/mix.wav` and `Raw/words.json` | Final frame-aligned stereo mix and timed caption groups from `tools/prepare_cinematic_audio.py`. The benchmark was mastered to −14 LUFS and −2 dBTP. |

## Tighten long pauses when needed

Keep the original download in `Raw/elevenlabs-narration.<ext>`. If the take has dragging gaps, make a separate silence-only edit, keep its playback speed at 1.0, and compare the edited word order and phrase edges with the original. Time the animation and Foley from the approved edit. Set picture frames from the edit duration at 30 fps, rounding up to fit the complete audio.

Use `python tools/timing.py PROJECT/Raw/narration-tightened.wav PROJECT/script.txt --out PROJECT/Raw/alignment` on the edited take. Run `python tools/prepare_cinematic_audio.py PROJECT --narration-edit PROJECT/Raw/narration-tightened.wav` after the alignment, caption groups and sound cues are ready. The [Five More Years audio preparation](../projects/five-more-years/prepare_edit.py) shows how the worked project applied measured silence cuts. Measure the gaps in each new take.

## Block acting to the narration

Start with the generated `Blender/acting.mjs` example. Choose original wardrobe and edit the bank to fit the story beat.

```javascript
// Blender/cast.mjs
import { notice } from './acting.mjs';

export const cast = {
  worker: { acted: true, outfit: 'suit', hairStyle: 'hair', hair: '#342a32', top: '#376d83' },
};
export const banks = { worker: { notice } };
```

Load the cue helper from the project working directory, then choose the matching bank by narration time.

```python
# In world.py
from pathlib import Path

performance = Path('Blender/performance.py')
exec(compile(performance.read_text(encoding='utf-8-sig'), str(performance), 'exec'))

# In timeline.py, inside actors(shot, t)
return [pose_actor('worker', (-.3, 0, .5), t, [(5.48, 'notice', .68)],
                   samples=25, weight_shifts=[(5.52, -.06, .11, .30)], scale=.86)]
```

Give important gestures a clear onset, a quick move, and enough time for the ending pose to read. Start with about 0.25–0.45 seconds for a glance, reach, or reaction. Give heavier or more deliberate actions the time they need. On a long close-up, give the character another action when the story changes what they know. Cut on the action or hold the reaction for the payoff.

Match arm positions where banks meet inside a shot. Use small weight shifts around the planted feet and stagger secondary reactions so the cast moves at different times. Place props from the resulting hand anchors and keep grasp, transfer, and release timed to the same motion. Review the scene at normal speed with sound. Check that each action reads through the current crop and stays on its contact point.

For close reactions, set `acted: true` on the cast design and add an `acting` array to its pose bank in `cast.mjs`. Each key has a normalized `at` time starting at 0. Subsequent keys can change `expr`, `look`, `lookY`, `turn`, `closure`, `brow`, `headTilt`, `headShift`, `headDrop`, `L`, or `R`. Omitted channels hold their previous values. Set `steps` in the bank and pass that count as `samples` to `pose_actor` or as the fourth field in an individual cue. Twenty-five samples suit an action that plays for roughly a second. Keep nonverbal mouth movement tied to a reaction and use `talk` when the character actually speaks.

For movement across the floor, set `walk: true` and tune `plantedWalk` in the cast bank. Drive the bank with `walk_actor`. Set a different phase or onset for each character and review the planted part of the step against the floor. The helper moves along a straight path. Stage turns separately.

In the LEGO pickup, the search and discovery banks give Adam separate gaze, blink and expression keys. The `pose: "crouch"` bank keeps his feet near the ground for the reach. A detached 3D arm connects the shoulder anchor to the moving glove. The camera keeps the octopus visible as it rises to Adam’s reaction. [Cast banks](../projects/lego-octopus-lost-at-sea/Blender/cast.mjs) · [Timed blocking](../projects/lego-octopus-lost-at-sea/Blender/timeline.py)

## Stage a moving reveal

Keep a readable foreground edge, the subject, and a useful background at different depths. Choreograph where the audience should look before choosing the camera move. A move can take the viewer from a prop to the person who reacts, or bring a relevant detail into view without breaking the geography. Start with `from` and `to` when two poses cover the beat. Use `camera_keys` for a more directed move.

```python
# This shot begins at 3.4 s. Its next shot begins at 5.6 s.
{'time':3.4, 'set':'terrace', 'beat':'Lift and look',
 'fstop':4.15, 'focus_target':(.07,1.03,1.09),
 'camera_keys': [
     (0.,  (.54,1.71,2.55, .065,1.22,.96, 42)),
     (.74, (.37,1.74,2.48, .09,1.18,1.01, 44)),
     (1.27,(.21,1.71,2.44, .15,1.16,1.00, 44)),
     (2.20,(.11,1.60,2.53, .29,1.26,.77, 43)),
 ]}
```

Each key uses seconds from the start of its shot. Supply a key at zero and another at the next cut or project end. The camera interpolates smoothly through the keys. Use a world-space focus target to hold a handle or other hero object in focus while the camera aims elsewhere. Existing shots using `from` and `to` retain their two-point path and drift controls.

Use `practical_lantern(parent, position, power=54)` for a warm visible fixture, then choose separate fill or rim sources for the set. Use `practical_glow()` once in the world file for a restrained Blender 5.3 halo around the brightest sources. `solid(..., ink=.0012)` and `round_prop(..., ink=.0012)` add optional thin ink to selected forms. Check the thickness in the actual crop. Small bevels, chamfered silhouettes, shadow edges, and material highlights can carry most of the separation.

For a location with dust or mist, load the scaffold's `Blender/lighting.py` the same way as `performance.py`. Point its `haze_spot` from an in-world fixture to the action. Surround the visible length of the beam with the fog box so its edges stay out of the shot. Keep the density low enough to see the local shadow and the far end of the set. Check the beam at the final resolution for banding. [Blender’s EEVEE volume settings](https://docs.blender.org/manual/en/5.0/render/eevee/render_settings/volumes.html)

```python
haze_spot(room,'Pool from hanging lamp',(-.4,2.44,.5),(-.17,.5,.8),
          fog_center=(0,1.12,.60),fog_size=(3.2,2.6,2.9),density=.035)
```

## Quality check before final render

Use the approved Island With One Rule cut and the user’s current reference to judge the look and pacing. Start with the shot where contact is hardest to sell. Build its main set, lighting, and physical action before filling out the other shots. For each beat, identify what supports the object, what moves it, and what the camera must show. Keep these answers in the scene and action code so the next edit can follow them.

| Check in the shot | Ready for final render |
| --- | --- |
| Set and props | Build at a consistent scale. Set the bottom of each prop at the support height and leave clearance around it. Check dish rims, paper corners, cabinet faces, feet, chairs, and cutlery from the widest and closest cameras. Where a door opens, model the cavity, hinge, and swept space. |
| Environment detail | Compare the set’s widest and tightest views to the approved island cut. Check that the visible materials have scale, roughness and relief, the construction and wear fit the location, and hardware holds up in close-up. Use foreground, middle and background depth. At phone size the faces, hands and story props should still read clearly. |
| Contact and motion | Check approach, first contact, travel, and release at speed. The hand reaches the handle before the prop moves and stays with it while it is carried. Route the wrist and arm around the prop. Allow space for a lid’s low edge or a door’s outer edge throughout its arc. Check the actor’s hands, legs and body against the table, chair and surrounding set across the motion. Keep a supporting foot fixed during a step. |
| Lighting and framing | Build around a practical light with softer fill. Keep contact shadows legible and foreground edges textured. Use the camera move to reveal the action. Keep faces, handles, labels, and the payoff legible in the vertical crop and clear of captions. |
| Edit and sound | Open on a readable action and introduce a second visual development early. Give each change in framing a story purpose. Hold the payoff long enough to register and check that captions leave the prop and face readable. Play the supplied ElevenLabs take with the edit and check cuts and captions against it. Check interim frames for ghosting after retiming. |

At 30 fps, write action markers as seconds and a short label in `timeline.py`. For example, `REVIEW_TIMES = [(3.2, 'Hand grips lid'), (3.8, 'Lid clears plate'), (12.1, 'Door reaches stop')]`. The runner samples four frames before and after each marker as well as the marker itself. Review shows the start, middle, and end of every shot, the interior camera keys, and any marked camera accents. Open the full review JPEG for a close look.

```powershell
python blender/cinematic/render.py projects/my-video review
python blender/cinematic/render.py projects/my-video proxy --frames 82-133,343-381
```

Use the proxy ranges for the hardest shots during layout and for fast checks after changes. Each range produces a playable clip and uses the corresponding part of `Raw/mix.wav` when available. Once the shots pass in isolation, play the full `proxy` for narration, pacing, and transitions. The runner checks the supplied ElevenLabs take before production and uses a new frame cache if the take or scene changes. Rebuild timings and mix for each replacement take. Compare the assembled cut with `python tools/study/qa_motion.py VIDEO --reference reference/island-with-one-rule/approved-visual-reference.mp4`. Replay slow or repeated stretches and check what new information the camera or action delivers.

## Render, repair, and deliver

```powershell
python blender/cinematic/render.py projects/my-video final
```

The runner reports its cache folder and puts the verified MP4 in `Rendered/`. The final is 1080 × 1920 at 30 fps with H.264 video and AAC audio. The runner checks the duration and frame count, then decodes the whole file. For a large job, use separate `final --frames FIRST-LAST` calls on different Vulkan devices if available, then run `encode`. Blender is discovered on PATH or in Windows Program Files. Use `--blender` to supply a path or `--device` to select a GPU.

Preserve the reported cache path when a job is interrupted. Resume the same mode, source, take and frame range to skip completed frames. If using multiple GPUs, assign disjoint ranges and encode once all frames are present. Check actual frame throughput on the current power source before splitting the job. On the benchmark machine, the integrated GPU was faster while the discrete GPU was severely throttled on battery. Record the saved ranges and machine state when handing off a long render.

For a localized correction after a full render, note the previous `frames-final-*` folder before editing. Review the changed shots and rerender their inclusive frame ranges. Include the earlier shot's frames where they dissolve into an affected shot. If a set, cast member, or prop is shared, include all appearances touched by the edit. Render a fresh cache for global edits or when you cannot confidently bound the change.

```powershell
python blender/cinematic/render.py projects/my-video final --frames 82-133,343-381 --reuse-from projects/my-video/Raw/frames-final-PREVIOUS
python blender/cinematic/render.py projects/my-video encode
```

The previous cache must be complete and use the same narration, frame count, and rendering profile. The repair command carries forward the frames outside the requested ranges. It leaves the previous cache and export available. Run a second audit on the newly encoded MP4, including shots that were carried forward from the earlier cache.

```powershell
python tools/study/audit_cinematic.py projects/my-video projects/my-video/Rendered/my-video.mp4 --verify-delivery
```

The command decodes the complete picture and audio, verifies runtime and frame count, and writes audit sheets under `Raw/audit-<video stem>`. With `--verify-delivery` it also compares the soundtrack to the approved mix, checks caption text and sampled glyph visibility, measures loudness and flags black or frozen spans for review. Review every shot row for framing, continuity and captions, then inspect each contact sheet in order. It includes consecutive frames on both sides of each `REVIEW_TIMES` marker so you can see a collision that happens between the regular review stills. Change `--contact-radius` or add markers if the approach or release extends past the sheet.

For moving props, mark the closest pass to neighboring objects as well as first contact, landing and release. Check the full width, height and depth of the prop as it turns. For hanging limbs and carried props, trace what supports the weight at each step. After an edit, review every affected shot, play the changed range with sound, and run the same full-export audit before sharing.

## Look and movement

New projects use `"character_palette": "flat"`. It isolates the colors on the pose card from set lighting and preserves cast contact shadows. Use saturated wardrobe colors with distinct silhouettes and clean light faces. For a narrow black arm reaching through 3D space, declare `detachedArm` for that action, build the rig with `stick_arm(set_parent, name)`, register its root `rig[0]` in `MOVING_OBJECTS`, and call `pose_stick_arm(rig, hands[actor_index, 'shoulder'], palm, elbow_offset)` in `attached_props`. Hide its root when the card renders the arm. The Five More Years paper push and gold catch show where the palm is positioned relative to the prop.

Build hero props and foreground architecture at real scale. Use bevels, material roughness and shallow relief to distinguish wood, fabric, stone and metal. Detail visible joints, fittings, upholstery and wear. Use `photo_surface('Floorboards', Path('Blender/assets/interior'), scale=.9)` to box-project the starter’s local color, roughness and height maps in set space. Change the mapping scale and grain direction to suit the surface. Include enough set above and below the actors for a wide reveal, and put believable silhouettes and environmental movement into the distance. [Island set examples](14_ISLAND_WITH_ONE_RULE_STANDARD.md#build-realistic-surroundings-around-the-stickmen)

Light each set around a practical source and add a softer, cooler fill. Let the walls fall off away from the light. Use focus distance and f-stop as shot settings. Frame a prop when it drives the action. Follow with a face or a wider view when the reaction carries the joke.

Export the drawn character poses and their hand positions together. The stage projects the pose's hand positions into the 3D set so an actor can carry a phone, plate lid, or another model through a gesture. Keep feet anchored and use a short contact shadow in addition to the shadow cast by the card.

When an action reaches across the depth of a set, export the shoulder anchor with `detachedArm: 'L'` or `'R'` in the cast action. Create the 3D arm with `reaching_arm(set_parent)` and keep its root, the first tuple item, in `MOVING_OBJECTS`. In `attached_props`, pose it with `pose_reaching_arm(rig, hands[actor_index, 'shoulder'], grip, elbow_bend)`. Position `grip` from the prop's actual handle in set space and choose an elbow offset that keeps the limb clear throughout the motion. Hide the rig in beats where the character's arms are drawn on the card.

Use the [LEGO project source](12_LEGO_OCTOPUS_STANDARD.md#watch-these-beats-before-staging) for grounded pickups, visible prop travel and a moving camera reveal. See the [Japan office project](11_PUSH_OUT_ROOM_STANDARD.md#watch-these-beats-before-staging) for the folder transfer and doorway. The Dulwich source has worked layouts for tables and appliances. In `world.py`, follow `table3` and `dinner_table` for furniture and supported objects, `silver_cover` for a centered handle and rim, and `mic3` for a hinged housing with room inside. In `timeline.py`, follow `attached_props` for the cover, phone, and door. Reuse the construction and contact mechanics for original story assets.

Change the shot when the place, action or point of view changes. The 48.667-second island master averaged 1.43 seconds between detected composition changes across 33 shots. Use the motion report to locate quiet stretches, then watch them to see whether the viewer has something new to follow or a payoff worth holding. The shot count and detector counts measure different things.

For a quick prop reveal inside a longer camera move, use the stage's camera accent hook. Push toward the actual model on the corresponding narration, drift through the close-up, and pull back to the main path. This keeps the screen, plate, or control readable without adding a cut to every beat.

## Reusable tools

| Tool | Purpose |
| --- | --- |
| `blender/build.py --parts …` | Assemble a project from an explicit list of shared and project parts. The default still builds the demonstration stage. |
| `blender/cinematic/surfaces.py` | Textured materials, masonry, shared bevel meshes, metal and glass, lettering, practical lights, and contact shadows. |
| `blender/cinematic/stage.py` | A deterministic frame driver for a focus-tracked camera, shaded pose cards, hand attachments, timed props, and moving dissolves. |
| `blender/cinematic/export_cards.mjs` | Export pose images and normalized hand and optional shoulder coordinates from a project's cast module. |
| `tools/prepare_cinematic_audio.py PROJECT` | Turn reviewed alignment, script phrases and local sound cues into the stereo mix and caption timings. |
| `tools/captions.py --look cinematic` | Use mixed-case captions in bold Arial at about 70% of frame height. Align brief caption groups to the final narration. |
| `tools/study/qa_motion.py VIDEO --reference REFERENCE --json METRICS` | Measure both clips and record detected transition times. |
| `tools/study/compare_cinematic.py REFERENCE CUT [CUT ...] --out PATH` | Compare several cuts with timestamped filmstrips, motion metrics, FFprobe and loudness data. Use Pillow, NumPy and OpenCV. |

## Rebuild the historical Dulwich example

The Dulwich project shows how the original sets, camera moves, and performances were built. Its PowerShell runner renders the source animation and uses the prepared ElevenLabs timing and mix for the final export. Use the shared runner and the ElevenLabs handoff above for new production.

```powershell
& projects/the-shed-at-dulwich/Blender/render.ps1 -Mode Stills
& projects/the-shed-at-dulwich/Blender/render.ps1 -Mode Proxy
& projects/the-shed-at-dulwich/Blender/render.ps1 -Mode Final
```

The runner uses Blender 5.3, Microsoft Edge with the kit's Playwright installation, and FFmpeg. Supply `-Blender` if the executable is installed elsewhere. Use `-FrameStart` and `-FrameEnd` for a limited range. Use `-Revision` when changing the cameras, poses, or assets so those frames can render into a clean directory. Static mesh batching combines background meshes in a temporary render scene. Edit the source models in the project file.

To assemble frames from a split Dulwich render, run `python projects/the-shed-at-dulwich/Blender/retime_elevenlabs.py export --frames-dir PATH` with the complete source frame folder.

On a machine with more than one GPU, list the Blender Vulkan devices with `blender -b --gpu-backend vulkan --gpu-device help`. Pass the device ID to the runner as `-Device ID`.

Check a still from every camera beat and watch a moving preview. Look for framing that cuts through a reaction, props intersecting hands, uneven perceived speed, and captions blocking the subject. Check cuts with an eye on text, faces, and foreground edges. The Dulwich retime selects complete Blender frames to preserve their shapes. For a hero action that needs smoother timing, render it at the correct narration timestamps. Check the final encoded file's duration, frame count, and decode integrity.

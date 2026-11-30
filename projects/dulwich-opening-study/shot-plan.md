# Dulwich opening study

This is a 305-frame restage of the existing Dulwich opening. The narration, caption timings and mix come from the approved Dulwich ElevenLabs take. The X reference supplies the staging ideas. The shot geometries are original to this study.

## Hero action

| Narration cue and time | Action and visible result | How contact works | Reaction | Sound in this test |
| --- | --- | --- | --- | --- |
| “It had never served dinner,” 3.68–4.94 s | The host raises the metal cover to expose an empty plate. | Shoulder anchor drives the reach. The hand contacts the knob at 3.91 s and waits until 4.10 s before the lift. First move up, then move the rim sideways once it has cleared the plate. | Guest looks down, then recoils at the empty plate. Keep the dish in view as the camera shifts to the guest. | Keep the original mix for comparison. |
| “Listed,” 7.82–8.32 s | Oobah reaches for the mouse and the listing status changes. | Scale the status from the click at 7.98 s. Keep the click beside the computer so the hand follows a clear path. | Hold the screen long enough to read its new state and let Oobah smile. | Keep the original mix for comparison. |

## Coverage

| Time | New fact for the viewer | First → middle → last composition | Near / subject / far |
| --- | --- | --- | --- |
| 0–3.40 s | Number one and five stars | Shared view of diners and table → push in on the rank and covered dinner → arc to the guest | Paper card and table edge / table and diners / doorway and lamp |
| 3.40–5.60 s | The service has been a sham | Hand and cover → empty dish → guest with dish | Review card edge / hand, cover, dish / reaction and door |
| 5.60–7.60 s | The restaurant is a garden shed | Wide shed and garden terrace → move toward writer | Terrace edge / writer and door / interior recess |
| 7.60–10.167 s | The listing goes live | Writer next to laptop → click → proof on screen | Desk edge / mouse and laptop / actor, wall and shelves |

## Reproduce

```powershell
python projects/dulwich-opening-study/prepare_excerpt.py
python blender/cinematic/render.py projects/dulwich-opening-study review
python blender/cinematic/render.py projects/dulwich-opening-study proxy --frames 101-167,229-255
python blender/cinematic/render.py projects/dulwich-opening-study final
```

Pass the versioned MP4 path printed by the runner to `python tools/study/audit_cinematic.py projects/dulwich-opening-study <encoded-video>`.

The shared camera helper is demonstrated in [the timeline](Blender/timeline.py). [The world](Blender/world.py) shows the lamps, contact geometry, selective ink and restrained highlight glow. [The X comparison](../../docs/10_X_VIDEO_QUALITY.md) documents the broader benchmark.

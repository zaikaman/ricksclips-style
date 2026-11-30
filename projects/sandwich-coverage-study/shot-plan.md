# Sandwich handoff coverage study

The first 3.70 seconds of the approved Sandwich take provide a second test of the camera helper. The [original cut](../the-sandwich-nobody-was-allowed-to-eat/Rendered/the-sandwich-nobody-was-allowed-to-eat_v2.mp4) and this study use the same characters, plate rig, plate travel and narration cues. The new camera path follows the already animated action through the whole sequence. A tighter pool and a weaker fill shape the saloon lighting.

| Time | What the uninterrupted move follows |
| --- | --- |
| 0–0.72 s | Open on the sandwich. Keep the plate rim and the hand in view as the hand closes and the plate clears the table. |
| 0.72–1.66 s | Back away to read the server and the physical gap between tables. |
| 1.66–3.22 s | Follow the plate through the crossing. Show it touch down before the grip releases. |
| 3.22–3.70 s | Hold the plate and the recipient together so the handoff has an ending. |

The [timeline](Blender/timeline.py) contains the new move at its end. The project is a camera and lighting test using the original local assets and mix.

```powershell
python blender/cinematic/render.py projects/sandwich-coverage-study review
python blender/cinematic/render.py projects/sandwich-coverage-study proxy
```

# The €4,000 Island With One Rule production standard

Start every new cinematic Short by watching the approved 48.667-second island cut. Use its realistic surroundings, flat stickmen, and quick visual developments as the quality bar for a new story. Choose materials, architecture and props for the new location and period. [Approved visual reference](../reference/island-with-one-rule/approved-visual-reference.mp4) · [Shot plan and source](../projects/island-with-one-rule/shot-plan.md)

## Build realistic surroundings around the stickmen

1. Pull real-world visual references for the major locations. Record the period and place, the main materials, and what the place looks like at the time of day in the story. Give each set an identity through its construction, furnishings, light and signs of use.
2. Block wide and close views in real-scale 3D. Put a meaningful foreground edge or prop in the camera path, let the midground carry the acting, and extend the background past the first wall or tree line where the frame needs it. Add depth between landmarks so movement reveals new space.
3. Build the details that sell the setting. Examples include boards with seams and inset fasteners, framing around windows, aged paint, fixtures, handles, fittings, cables, folds in cloth and weathering where people touch or water collects. Give foliage irregular branches and layered silhouettes. Add fitted parts and wear to close-up machinery. Show how hero props are supported and how doors, lids and hinges actually open.
4. Use correctly scaled photographic or high-quality procedural materials with distinct roughness and shallow surface relief. Set grain direction for real construction, keep edge bevels believable, and break up repeating textures. Use modelled geometry for details that change the silhouette or catch a shadow. Keep any licensed assets local to the project with their sources.
5. Light from a plausible source. Balance window, sun or fixture light with soft fill, contact shadows, and reflection where the material calls for it. Give water, foliage, cloth, reflections and practical lights movement where the scene warrants it.
6. Keep `"character_palette": "flat"`. Stickmen have clean light faces, saturated wardrobe, narrow dark limbs and round hands. Stage tone, depth and focus so the eyes, hands and the action read at phone size against the detailed set.

## What to study in the cut

| Finished time | Scene and visual development |
| --- | --- |
| 0.00–3.43 s | The mat is already whipping in frame zero. At 0.87 s, the dock, guest and launch resolve into a wider view. Pine branches, plank seams and mooring hardware establish three depths. |
| 6.43–13.90 s | The buoy and launch reveal the cove. The cabin has a seamed roof, sash windows and painted trim. The sign rotation carries the viewer into the entrance rule. |
| 15.37–19.60 s | The yoga deck stays readable as the camera lifts. The dinner insert cuts down to the cloche, cutlery, glass and linen. The towel moves in the breeze. |
| 19.60–24.60 s | Louver and indicator details announce the air-conditioning failure. A bedside clock, pine cladding and pleated curtains establish the cabin at midnight. |
| 24.60–33.37 s | The camera goes from boarding to ignition, outboard, router and forest trail. Real hardware, exposed roots and ripples give the quick inserts distinct silhouettes. |
| 38.83–43.37 s | The rubber fender closes against the hull. The suitcase grip passes between two hands and the wheels land on the deck. |
| 43.37–48.67 s | The boat pulls away through broken foam. The camera returns to the brochure and the empty deck at dusk. |

[Set materials, pines and sky](../projects/island-with-one-rule/Blender/environment.py) · [Shore and launch](../projects/island-with-one-rule/Blender/shore.py) · [Interiors and trail](../projects/island-with-one-rule/Blender/sets.py) · [Camera and acting timeline](../projects/island-with-one-rule/Blender/timeline.py)

## Apply the standard to a new production

1. Run `python tools/new_project.py <slug>`. Fill in the opening, actions, payoff, and set details in `shot-plan.md`. The starter includes a textured calibration workshop with a close-up, a wider angle, and an acted reaction. [Cinematic workflow](09_CINEMATIC_BLENDER.md)
2. Send the tagged script with `[excited]` on the hook and the major turns. Time production animation and sound to the chosen ElevenLabs take. Tighten quiet gaps at original speaking speed and verify all spoken words. [Narration guide](02_SCRIPT_WRITING.md#direct-the-narration)
3. Build the hardest contact first, then finish a representative shot of each set at both its widest and closest view. Check construction, texture scale, depth, light and stickman readability. Add foreground and background motion that supports the beat. Aim for a visual development within about a second of frame zero, with subsequent composition changes around the benchmark’s 1.4-second cadence.
4. Review every shot’s first, middle and last frames. Mark the approach, grip, travel, closest clearance, release and landing in `REVIEW_TIMES` where they apply. Review the relevant proxy ranges, then watch the full proxy with the mix at phone size. Compare in stills and motion with the approved island cut and with any supplied project reference.
5. Render, encode and audit the master. Inspect the encoded shot rows and consecutive frames around each contact. After a localized repair, include every affected shot and run the full-export audit again.

```powershell
python tools/study/qa_motion.py projects/my-video/Rendered/my-video.mp4 --reference reference/island-with-one-rule/approved-visual-reference.mp4
python tools/study/audit_cinematic.py projects/my-video projects/my-video/Rendered/my-video.mp4 --verify-delivery
```

The island master ran at 30 fps and had **1,460 frames, 33 shots, 15 reviewed contact windows, and 53 verified caption groups**. Motion analysis found a **1.43-second composition interval** and no frozen stretches. The bundled copy keeps the full picture edit and captions. The project master with narration and mix is in `projects/island-with-one-rule/Rendered/` when available locally.

For more worked examples, study [Five More Years](13_FIVE_MORE_YEARS_STANDARD.md) for reveal coverage and contact, [LEGO Octopus](12_LEGO_OCTOPUS_STANDARD.md) for pickups and shore staging, and [Japan office](11_PUSH_OUT_ROOM_STANDARD.md) for doorway and folder transfers.

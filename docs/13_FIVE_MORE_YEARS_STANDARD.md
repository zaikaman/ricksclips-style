# Five More Years staging study

The approved 48-second recut of *The Prisoner Who Asked for Five More Years* shows how to stage fast clues, grounded contact, and a cast that reads across different lighting. Start new cinematic Shorts with the [Island With One Rule production standard](14_ISLAND_WITH_ONE_RULE_STANDARD.md). [Five More Years visual reference](../reference/five-more-years/approved-visual-reference.mp4) · [Shot plan and source](../projects/five-more-years/shot-plan.md)

The bundled copy preserves the finished cut and captions. The local master with narration, score and Foley is `projects/five-more-years/Rendered/five-more-years_v4.mp4`. For a new story, create its own hook, cast, settings, props and payoff. Use the LEGO Octopus and Japan office projects for additional examples of grounded contact and continuous reveals. [LEGO Octopus](12_LEGO_OCTOPUS_STANDARD.md) · [Japan office](11_PUSH_OUT_ROOM_STANDARD.md)

## Plan the action before the camera

- Frame the hook already happening. Within about a second, change what the viewer knows. The release form is in motion at frame zero. At 0.93 s, the courtroom reveals who is refusing it.
- Outline the middle in verbs and consequences. Every cut or move should show an action, bring a clue into view, change scale or geography, or reveal a reaction. When two beats reuse the same framing and information, combine them or find a different physical event to show.
- Use distinct locations where the story takes you. When the action stays in one room, reveal a different part of the space, move to a prop that advances the story, or reverse the angle to show who reacts. The approved cut uses seven sets across 33 shots. The story determines how many a new Short needs.
- Keep the image active through a held expression or object close-up. Use timed camera movement and foreground parallax, or carry motion with a footstep, a glance, a settling prop, a practical light or another actor. A brief hold can let a result register. Play it at speed to judge how long it earns.
- Block each physical action in short, decisive bursts. A glance or reach often lands in 0.25–0.55 s. Give the reaction a separate onset and a visible follow-up when the narration introduces something new. Use planted feet and shoulder or hand anchors for real contacts.

| Finished time | What to study | Where it is built |
| --- | --- | --- |
| 0.00–6.00 s | Paper slides, the camera lifts to the court, and a different angle follows the push before the request comes from the prisoner’s face. | `release_form`, `bench`, `request`, `plea` |
| 6.00–13.87 s | The briefcase stops, the gallery laughs, the gavel strikes, and the escort walks through changing pools of light. Each beat introduces a different action and scale. | `case`, `gallery`, `gavel`, `escort`, `cell_door` |
| 15.03–26.70 s | The bank sign flickers on, bars pass near the camera, and the guard’s flashlight sweeps under the bunk to the sock. | `street_sign`, `bars`, `patrol`, `torch`, `beam`, `sock` |
| 27.57–34.87 s | Rack gaps, ledger counts, receiver pickup, and the manager entering all add a new clue or response. | `clerk`, `gaps`, `tally`, `phone`, `recount` |
| 34.87–42.23 s | The view rises from below the shelf, follows the bar into black stick hands, and moves across the miniature as the passage lights come on. | `dark_rack`, `last_bar`, `catch`, `route` |
| 42.23–48.00 s | A warm return to the bunk, higher street crossing, and the clerk’s downward look lead to one more empty slot beside a surviving bar. | `breakfast`, `dawn`, `one_more`, `empty_slot` |

[Camera, acting cues, prop motion and contact times](../projects/five-more-years/Blender/timeline.py) · [Pose banks and wardrobe](../projects/five-more-years/Blender/cast.mjs) · [Sets and props](../projects/five-more-years/Blender/sets_expanded.py)

## How this production was built

1. Run `python tools/new_project.py <slug>`. Open its shot plan and map the first image, second visual development, distinct locations, changing actions and final image. Keep `"character_palette": "flat"` in `Blender/project.json` for the approved look. The starter’s silent calibration demonstrates a moving prop, a cut to a wider angle and a short reaction.
2. Write the ElevenLabs script with a lively hook and fresh `[excited]` cues at the major turns. Follow the [narration style guide](02_SCRIPT_WRITING.md#direct-the-narration) and wait for the chosen take. Keep the original in `Raw/elevenlabs-narration.<ext>`. To tighten the edit, shorten measured quiet gaps while preserving word tails and natural beats. The approved cut removed 3.7 seconds of silence and kept all 168 words at their original speaking speed. Use the final audio for word alignment, acting, captions and sound.
3. Build the hardest physical interaction first. Keep black stick limbs narrow with round hands. Use the canvas cards for most posing and the shared `stick_arm` / `pose_stick_arm` helpers when a hand moves in depth. Use the same dark ink as the cards, keep the limb connected to the shoulder, and support the prop during pickup, travel or landing. Plan lighting around the sets. The flat palette keeps the approved wardrobe colors and light faces consistent across them.
4. Aim for a first visual change within roughly a second and keep most beats short. Start from the approved cut’s cadence of roughly 1.4 seconds between detected composition changes. Use timed camera keys to take the eye from actor to object, from near detail to new geography, or from impact to reaction. Put something meaningful in each depth layer and keep the action readable under the captions.
5. Run `review` for every shot’s first, middle and last frame. Mark actual grip, landing, release, closest clearance and other contacts in `REVIEW_TIMES`. Use `proxy --frames` around those moments, then play the full proxy with the mix. Inspect the assembled preview at phone size and review any part where the angle repeats, the performance holds too long, or the action starts late. Compare with the approved cut in motion and in stills.
6. Render and encode the final. Run the audit on that exact MP4. Inspect each shot row and the consecutive contact frames, and verify the duration and audio. Use the previous cache after a localized change and repeat the full-export audit. [Renderer and repair commands](09_CINEMATIC_BLENDER.md#render-repair-and-deliver)

```powershell
python tools/study/qa_motion.py projects/my-video/Rendered/my-video.mp4 --reference reference/five-more-years/approved-visual-reference.mp4
python tools/study/audit_cinematic.py projects/my-video projects/my-video/Rendered/my-video.mp4 --verify-delivery
```

The approved master runs **48.000 s at 30 fps**. Its final audit decoded **1,440 frames**, verified **47 caption groups** and covered **33 shots and 15 contact windows**. On the 1080p master, optical flow estimated **1.41 s** between composition changes and **44.3%** mean moving area, compared with **2.58 s** and **11.1%** on the previous cut. Treat these as observations from this edit. A scene earns its movement through what it shows the viewer. Judge the picture as well as the measurements.

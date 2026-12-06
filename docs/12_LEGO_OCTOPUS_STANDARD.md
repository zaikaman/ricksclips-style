# LEGO Octopus staging study

Start new projects with the [Island With One Rule production standard](14_ISLAND_WITH_ONE_RULE_STANDARD.md). Use the approved *The LEGO Octopus Lost for 29 Years* as a secondary reference for scale changes, supported props and character contact. Its 45.267-second cut moves from a tiny object on a beach to a cargo ship tipping in a storm, then returns to the object through a series of smaller discoveries. The [bundled visual reference](../reference/lego-octopus/approved-visual-reference.mp4) keeps the full edit and captions at 720 × 1280 and 30 fps. Use a project's supplied reference when available. The [Japan office cut](11_PUSH_OUT_ROOM_STANDARD.md) is a worked example for handoffs, entrances and held reactions. The [X mine comparison](10_X_VIDEO_QUALITY.md) shows other ways to use set depth and motivated camera moves.

## Choose a story worth animating

For idea research, check the project history, the channel's results when available, current interest, and existing YouTube Shorts on the premise. Find a credible source for the hook and payoff. Say what makes the story timely if a real event or seasonal window supports it. When pitching ideas, show the first frame, how the action escalates, the last image, and the question viewers may want to discuss. A large number in the title can help once there is a sequence worth watching.

- **Start with an event you can see.** A hand pushes a rock aside. A hatch swings open. An object turns up in an impossible place. Show the subject and the contradiction in the opening, then give the viewer a second visual development within roughly two seconds when the story supports it.
- **Make each beat change something.** Track the object, person, or consequence through a chain of actions. A container shifts, scrapes forward, tips, hits water, and spills its contents. A new angle earns its place when it reveals new information, changes the scale, or shows who reacts. Use one readable action as the focus. Let weather, secondary actors and camera movement support it.
- **Vary the scale and the pace.** Put the macro beside a wide, an impact beside a short hold, or a moving reveal beside a reaction. In a longer shot, add a meaningful development inside the shot. If the middle is mainly repeated framing, text, or narration over a static subject, change the staging or the story beat.
- **Show the answer and give it a moment to land.** Resolve the opening question with a physical image. The LEGO cut returns to the piece in Adam's hand and then imagines the display he described. For a story with a real dilemma, a pinned question can invite opinions after the story ends.

## Watch these beats before staging

| Time in the approved cut | What changes on screen | Where to find the implementation |
| --- | --- | --- |
| 0.00–4.10 s | A glove moves a pebble beside the toy. At 1.40 s, the cut jumps from that small movement to the roll of the whole ship. | Timeline shots *hook* and *spill_hook* |
| 7.87–16.00 s | The deck establishes the freight. A swell rolls the hull, the copper container slides through the rail gap, and the camera follows it from the drop to the open container underwater. | *deck*, *wave*, *slides*, *impact*, *submerge* and functions *animate_storm* and *animate_under* |
| 16.00–26.53 s | A flipper, life jacket and octopus rotate into view. A wider shot puts them at different depths. The yellow flipper carries the eye from underwater to the beach as foam retreats. | *little_flippers* through *wash* |
| 26.53–32.93 s | Adam drops a wrapper into the bag. Three short angles let him reach for and lift a flipper, a flower and a broom. | *litter*, *flipper*, *flower*, *broom* and *move_beach* |
| 32.93–40.63 s | Establish Adam's crouch beside the rocks. The stones move, the toy lands, and the camera follows the pinch and lift up to his expression. The toy remains visible through the reaction. | *stones*, *tumble*, *lift*, *eight_arms* and *attached_props* |
| 40.63–45.27 s | The destination label gives way to the octopus mounted against linen. A wider view reveals the whole display. | *destination*, *display_detail*, *display_wide* |

[Shot plan](../projects/lego-octopus-lost-at-sea/shot-plan.md) · [Tagged script](../projects/lego-octopus-lost-at-sea/script.txt) · [Cast and pose banks](../projects/lego-octopus-lost-at-sea/Blender/cast.mjs) · [Sets and lights](../projects/lego-octopus-lost-at-sea/Blender/world.py) · [Props and water meshes](../projects/lego-octopus-lost-at-sea/Blender/props.py) · [Camera, blocking and review markers](../projects/lego-octopus-lost-at-sea/Blender/timeline.py)

## Build and verify the next Short

1. Run `python tools/new_project.py <slug>` and map the story in `shot-plan.md`. For each beat, write what physically changes and what the viewer learns from it. Give the script inline performance tags. Send it to the user and wait for their chosen ElevenLabs take before production timing or rendering. Copy the take into `Raw/elevenlabs-narration.<ext>` and use it at the chosen speed.
2. Build the hardest interaction first. In the LEGO pickup, the toy has a modeled landing surface and the glove is connected to a shoulder anchor. The toy settles before it follows the grip. Mark approach, contact, closest clearance, travel, release and landing where they apply. Check the entire actor against nearby geometry, including feet at ground level and arms against furniture or the set. Use the widest shot and the tightest angle to catch different problems.
3. Block acting and camera from the words. Give a reach, look, reaction or follow-up its own onset. Use timed camera keys to keep the prop visible throughout travel and then widen or tilt to the person reacting. Change the light, depth or point of view when the story takes the audience somewhere new. Stage with an original cast, setting and props.
4. Align the narration with `tools/timing.py`, review the words, and run `tools/prepare_cinematic_audio.py`. Tie Foley to the visible event and use the music or ambience to carry changes in setting. The reference's [caption phrases](../projects/lego-octopus-lost-at-sea/caption-phrases.txt), [sound cues](../projects/lego-octopus-lost-at-sea/sound-cues.json) and [original audio generator](../projects/lego-octopus-lost-at-sea/mix_assets.py) show how the impact, shore, and pickup are mixed.
5. Use `review` for the first, middle and last frame of every shot, interior camera keys and marked contacts. Play hard interactions with `proxy --frames`, then check the full cut at speed with the mix and at phone size. Compare pacing and clarity with the reference. After encoding, run the delivery audit and inspect the shot rows and consecutive contact frames. Repeat the audit after a repair. [Render and repair workflow](09_CINEMATIC_BLENDER.md#render-repair-and-deliver)

```powershell
python tools/study/qa_motion.py projects/my-video/Rendered/my-video.mp4 --reference reference/lego-octopus/approved-visual-reference.mp4
python tools/study/audit_cinematic.py projects/my-video projects/my-video/Rendered/my-video.mp4 --verify-delivery
```

The approved 1080 × 1920 master passed a 1,358-frame decode, 41 caption checks and a mix comparison. Its visual review covered 25 shots and 29 marked contact windows. The motion estimator measured about 1.81 seconds between composition changes and 29% average moving area. Use these as observations about this edit. The timing depends on what the audience needs to see and how long the action takes. The optical-flow report measures picture movement. After upload, compare videos at the same age when analytics are available. Use stayed-to-watch to assess the opening and check the retention curve against the beat map for places where viewers leave or replay. Carry the specific finding into the next pitch or edit.

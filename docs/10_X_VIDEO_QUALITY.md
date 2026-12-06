# The X video quality benchmark

Start new Shorts with the [Island With One Rule production standard](14_ISLAND_WITH_ONE_RULE_STANDARD.md). This study compares the X mine reference with earlier kit projects. It also informed the [Japan office staging study](11_PUSH_OUT_ROOM_STANDARD.md).


The supplied 61.16-second video is Caesar’s gold-mine short. Caesar describes using Claude for scripts and production code, Canvas for pose cards, Three.js for planning, Blender EEVEE for rendering, ElevenLabs and Whisper for narration and timing, and FFmpeg for assembly. The kit in this workspace already credits the same creator and uses the same basic 2.5D architecture. The post establishes the reported process. The MP4 and article leave the original scene files, exact lighting values, and revision history unknown. [Creator’s post](https://x.com/caesarscales/status/2125632809008250970) · [Creator’s workflow article](https://nitter.gq/caesarscales/article/2125199782557991411)

## What makes the reference look finished

| Reference time | What you can see | Where the recent cuts give up quality |
| --- | --- | --- |
| 0–4.0 s | A wide enough setup places the miner, rail, tunnel, and object in one geography. Detail and motion direct the eye toward the physical outcome. Rock, rails, ties and lamps maintain depth as the view changes. | Bank Heist opens on a portrait and cuts to the door and account display. Dulwich’s ranking sign is legible, but the sign and the physical contradiction get separate views before the audience sees how they relate. |
| 4–9.2 s | The reaction stays in the same space as the result. The buddy’s face, shoulders, hands and eye direction change across the exchange. The shot still contains the barrel, lamp and rock face. | Tran has the right pose-card architecture and real card motion. Its dealer close-ups often reuse the felt, wall and centered portrait with less change in gaze, silhouette or depth. |
| 9.2–24.5 s | A blue-sky exterior resets the palette after the warm tunnel. Cart, track, timber openings, cliff face and forest give the camera different depths to work with. The newspaper is held by a character in a two-shot. The arrival makes the beam relevant before the reaction. | ATM Glitch uses several locations and has a clear money reveal. The long front-on ATM and later hotel/cell coverage give less physical geography to those beats. Bank Heist and Boardroom use prolonged readable documents and screens as the main coverage. |
| 24.5–35.7 s | The expert works on the material. The camera changes from actor and wall to a nearby pan, a macro of moving flakes and a magnified piece of evidence. The pan has thickness, specular response, surface variation and a connection to the scene around it. | Tran’s close card work is the nearest equivalent in purpose. Several inserts frame the felt surface so tightly that little foreground or environment remains. Boardroom repeatedly returns to a front-facing assistant monitor as the report changes. |
| 35.7–46.2 s | Distinct actors occupy front and back positions. The shot changes who has the audience’s attention as expressions, hands, eyelines and cash move. Shadows anchor the cards to the tunnel floor. | Sandwich has genuine handoffs and a shared set. It already reaches the reference's average moving area. Several setups reuse the same counter, bottle wall, and face crop. Dulwich has a useful group payoff but relies on repeats of the same laptop during the rise in ranking. |
| 46.2–61.2 s | The finish builds from character to object, tracks through the tunnel, then reveals the final result after a visibility change. The ending puts an actor beside the payoff and leaves time to understand its scale. | The newer cuts often end on a card, portrait or single object as the narrator explains the result. Dulwich’s microwave and Sandwich’s protected plate are already useful physical endings. They could use a clearer progression from action to consequence to a held reaction. |

The big difference is the number of story-relevant choices working together inside each composition. Set geometry gives the camera something to reveal. Practical lights and cast shadows create volume and separation, with detail concentrated where the lens gets close. The prop changes state where the viewer can track it, and the next look or reaction directs attention to the result. Several local cuts have parts of that recipe in isolation. Bright fronts, repeated wall materials, large head crops, and prolonged screen reading make those parts feel separate.

## Measurements across the actual exports

Every file below is 1080 × 1920 at approximately 30 fps. Video bitrate is the average encoded stream rate. The motion tool reports optical cues after estimated camera alignment and detects composition changes from changes in the image. Its cut count is an estimate. It can include bright effects or title changes and miss some edits. The interval is runtime divided by the number of detected composition changes. These metrics help locate disagreements and cannot score performance quality.

| Cut | Runtime | Video Mbps | Moving frames | Mean moving area | Composition interval | Detected hard cuts/min |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| X gold mine | 61.16 s | 6.76 | 94.4% | 34.1% | 1.75 s | 8.8 |
| Dark Sunglasses Bank Heist | 45.20 s | 9.03 | 96.8% | 13.0% | 1.96 s | 27.9 |
| Tran v3 | 50.87 s | 7.15 | 96.6% | 16.1% | 2.31 s | 17.7 |
| Sandwich v2 | 46.47 s | 18.09 | 99.1% | 34.9% | 2.58 s | 10.3 |
| Boardroom Bug v2 | 53.47 s | 9.15 | 100.0% | 13.9% | 2.23 s | 20.2 |
| ATM Glitch v4 | 57.97 s | 10.91 | 100.0% | 27.7% | 2.23 s | 11.4 |
| Dulwich ElevenLabs v4 | 54.30 s | 15.68 | 86.6% | 34.2% | 1.75 s | 10.0 |

The loudness of the reference is −14.1 LUFS with 2.7 LU range and −1.6 dBTP. The six recent cuts measure −14.0 to −14.1 LUFS, 1.8 to 3.2 LU range, and −2.0 to −1.9 dBTP. Resolution, bitrate, edit frequency, and master loudness therefore provide little explanation for why Dulwich looks less polished. Boardroom’s 100% moving-frame score with 13.9% moving area is an example of why movement frequency alone is misleading. In the reference, caption position and scale are already close to this kit’s cinematic preset. Keep the short caption groups and review them against the prop and the eyes.

Use [the full measurements](../reference/x-quality/verified/comparison.json) to audit the comparisons. The source MP4, hero beats and filmstrips are local study media.

## The shortest route to this look

1. Start from `python tools/new_project.py <slug>` and use the generated `shot-plan.md`. Select one reference sequence that matches the new story’s problem. Write its visual progression in verbs, such as reach, lift, see, recoil. Sketch the wide geography and the key insert before designing the entire episode. Time the work to the chosen user-supplied narration.
2. Build the hero beat first. Stage a useful near edge, the actors and hero prop at separate depths, and a background that can still register in a wide. Put modeled details at contact points and supports. Use `practical_lantern` for a visible source, one directional key or local pool, and a weaker or cooler source from another direction. Review the highlights on the material and the shadows on the set. Add `practical_glow()` if a small halo suits the source. When the story gives the air a reason to carry light, the new scaffold includes [a tested spotlight and local haze helper](../blender/cinematic/starter/lighting.py). [Blender render of the haze test](../reference/x-quality/haze-spot.jpg)
3. Give each timed action an approach, contact, result, and reaction. Drive held props from the real contact anchor and mark clearance and release. Give each actor a separate eye trace and reaction time. A longer hold can earn its time by changing what the character knows or who the viewer watches.
4. Stage the camera around the action. Use the shared `camera_keys` in `timeline.py` for a continuous move with intermediate positions and optional `focus_target` for sharpness independent of the framing target. Leave the camera at the same pose across adjacent shots only if the cut is intentional. Start the next coverage with a different angle or scale. Save the largest shift for the biggest new fact. Keep the end of an important move clear of caption and interface overlays.
5. Preview with sound. Mark audio cues on physical events in the same plan used for the camera and gestures. Check one motion range before filling the rest of the project. Review the encoded film at phone size, then inspect every shot sheet and consecutive contact window via `audit_cinematic.py`. Compare to the current reference at natural speed and use metrics to locate drift.

The workflow and new camera syntax are in [the cinematic Blender guide](09_CINEMATIC_BLENDER.md). [Dulwich opening study](../projects/dulwich-opening-study/shot-plan.md) is a runnable reference-first restage using the original narration, timing and mix.

## What the render tests established

The [Dulwich restage](../projects/dulwich-opening-study/Rendered/dulwich-opening-study_v2.mp4) uses the approved opening soundtrack and caption times. Its 305-frame 1080 × 1920 export at 30 fps decoded with the original audio timing. The final audit checked all four shots and six consecutive-frame contact windows. The new opening places the five stars, host, guest and covered dish in one geography. It shows the grip, exposes the plate on the line, and holds the guest’s reaction with the plate still visible. The laptop confirmation follows the visible click. [Matched before/after frames](../projects/dulwich-opening-study/Rendered/before-and-after.jpg) · [Encoded audit record](../projects/dulwich-opening-study/Raw/audit-dulwich-opening-study_v2/audit.json)

In the matched 10.167-second excerpts, estimated moving area rose from 28.0% to 33.5%. Frames with detected movement rose from 80.3% to 100%. The histogram detector found fewer large composition changes in the restage. The mine reference still has greater contrast between its wides and inserts and more pronounced changes in light and visibility. Those are separate from how often something moves.

[The Sandwich transfer test](../projects/sandwich-coverage-study/shot-plan.md) uses the original plate animation and narration on a different set. The 111-frame proxy follows the plate through pickup, travel and landing in a single move. The ending keeps the recipient and the sandwich readable together. [Matched Sandwich frames](../projects/sandwich-coverage-study/Raw/coverage-comparison.jpg)

The calibration, two excerpts and render checks validate the workflow in these cases. Full-length visual parity on a new story remains unverified.

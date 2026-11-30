# Dulwich style study

The supplied reference is 61.16 seconds at 1080 × 1920, approximately 30 fps. Its industry, characters, narration, and specific staging serve as reference material. The Dulwich production uses original story assets and shot designs.

## Reference observations

| Time | What the reference does | Application to Dulwich |
| --- | --- | --- |
| 0–4 s | Starts with a physical action at close range, then follows its effect across the environment. | Open on the ranking display and silver cover. Move down to the empty plate as the host lifts the cover. |
| 4–10 s | Holds the geography of the set while switching between a character's gesture and another character's reaction. | Keep the host and customer oriented across the tasting table. Cut to the label and ketchup only when those objects carry a line. |
| 10–19 s | Breaks up the interior palette with an exterior and a practical-lit insert. Uses foreground objects to establish scale. | Re-establish Dulwich on a brick terrace. Use the writing desk, early listing, and review slips as the proof of the hoax. |
| 19–30 s | Places several characters at different depths, then closes in on a prop that moves within the scene. | Stagger the reviewers across the desk. Let the physical screen and arrival at the shed carry the escalation. |
| 30–43 s | Moves between a close material detail, a reaction, and a wider two-shot. Soft lights still cast distinct shadows. | Show the phone lifting into the hand, the door swinging open, and the DJ deck turning beside the microwave. |
| 43–61 s | Brings the characters back briefly, then caps the twist with a physical reveal and a distinct light change. | Reunite the diners at the lit garden table, then show the microwave finish its timer on the last word. |

Reference measurements across the full clip include 94.44% moving frames, 91.60% with local movement, 34.09% mean moving area, 0.43 s for the longest still stretch, and 1.75 s between detected composition changes. The tool detects 9 hard cuts. These are optical measurements at a reduced analysis resolution. They complement a shot review.

## Fixes carried into the kit

The browser prototype achieved a high motion score but used repeated foreground wipes and evenly lit, untextured scenery. The Blender revision replaces those with scene changes, physical foreground parallax, material roughness, directional practical lights, and closer object coverage. The 25 camera compositions span the full 48-second narration.

The production adds reusable materials and lighting, pose hand coordinates that let actors hold real geometry, shot-level lens and focus settings, and a reference comparison mode for motion review. Portrait footage uses small mixed-case captions timed to the recorded voice. The project's Python set files and the kit's cinematic modules hold the renderable assets.

## Original 48-second picture edit

The exported video is 48.000 seconds, 1080 × 1920, and 30 fps with 1,440 video frames. The full H.264/AAC file passed a decode check. All main compositions and the eight additional prop views were inspected locally.

| Motion check | Final export | Reference |
| --- | ---: | ---: |
| Frames with movement | 99.72% | 94.44% |
| Average moving area | 41.14% | 34.09% |
| Longest detected still stretch | 0.13 s | 0.43 s |
| Average detected time between composition changes | 1.50 s | 1.75 s |
| Detected hard cuts per minute | 7.51 | 8.84 |

The prop moves brought the 3.00-second interval of the first Blender export down to 1.50 seconds. The revised cut has more pull-backs and a higher estimated roll rate than the reference. Optical flow counts changes in projected geometry as well as physical camera roll, so the estimates should be interpreted alongside the footage.

## ElevenLabs delivery

The delivered cut uses the user's ElevenLabs take. Its natural pace sets the 54.300-second runtime. The picture, captions, and score follow 34 speech anchors. The H.264/AAC export decoded cleanly at 1080 × 1920, 30 fps, with 1,629 video frames.

The first ElevenLabs export had 98.65% moving frames, a 0.27-second longest detected still stretch, and an average 1.70 seconds between detected composition changes. The reference averaged 1.75 seconds.

The revised export adds hand contact to the cover lifts, phone pickup, and shed door pull. Foot positions stay planted in the exterior reaction shots. Papers and dinner props have room on their surfaces, and the last cut reveals the microwave on the kitchen counter.

The final cut selects complete Blender frames throughout the retime. Three short dissolves became clean cuts after review showed doubled set elements and lettering. The corrected MP4 passed a full decode, and its AAC packets match the first ElevenLabs export byte for byte.

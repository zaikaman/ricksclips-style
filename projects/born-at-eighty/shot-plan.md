# Born at Eighty

In this fictional reverse-aging world, a man wakes up in a coffin at eighty. He starts out needing help, gains his independence, then loses it again as he becomes a child. The narration follows the life stages in the [Knox Clips reference](https://www.youtube.com/shorts/gG5w_iy3nCo). His career on the railway gives the middle a specific action to follow and sets up the switch from knowing the route to learning how a train works.

## Opening and payoff

At frame zero, a knock from within bumps the coffin lid against its catch. The cut at 0.73 seconds shows the undertaker react. He grabs the handle and lifts, then an overhead angle catches the light crossing an elderly face as his eyes open. At the end a low camera slides past the crib bars to reveal the same reaching gesture, now from a baby's hand. The room settles when he falls asleep.

## Picture and sound beats

The 37 shots and 39 caption groups follow the chosen ElevenLabs take. Eight silence-only cuts remove 0.930 seconds and preserve all 140 words. The picture is 1,195 frames at 30 fps. The [timeline](Blender/timeline.py) gives the exact camera boundaries and contact review points.

The characters meet the lens on the undertaker’s flinch, the first blink in the coffin, the pension reaction, the driver’s wink, the counting payoff, and the moment before the baby falls asleep. Their gaze follows the props and other characters through the actions between those reactions. Give the pension check a readable insert, then cut back to the face for the joke.

| Section | Picture starts |
| --- | --- |
| Funeral home | 0.00 s |
| Intake, birthday, and hospital bed | 6.60 s |
| Wheelchair in the corridor | 12.23 s |
| Pension breakfast | 15.30 s |
| Train cab | 17.57 s |
| Keys at the railway depot | 22.30 s |
| College workshop | 23.90 s |
| Counting in primary school | 25.93 s |
| Light switch in the hallway | 29.53 s |
| Nursery | 32.03 s |

| Narration cue | Action and camera | Sound and continuity |
| --- | --- | --- |
| The knock | Macro on the catch already bouncing. Cut from the shock on the undertaker's face to his palm closing on the lid handle. | Two clipped wood knocks, then the sharper chatter of the brass catch. |
| He lifts the lid | Track alongside the rising edge in the foreground. Reverse high as light reaches the man's white moustache and his eyelids open. | Short hinge creak. His eyes open just before he draws a breath. |
| His first day alive | Hospital intake. A birth-date stamp comes down on today's date as the cuff inflates beside the old man's sleeve. His free hand reaches to touch the dark green edge of his blanket. | Stamp thump and cuff rasp. Keep the label and his face above the captions. |
| Every birthday | A hand slides a one-candle cupcake past the camera. In the reverse angle, he leans in and blows it out from the hospital chair. | Follow the smoke into a soft match cut on the pale bed rail. |
| Two people to get him out of bed | In a lower side angle, his slipper touches down and buckles inward. Match the push from two aides to the wheelchair cushion compressing beneath him. | Slipper drag and a brief wheel-brake click. |
| He’s the one pushing | Match the spinning wheel to the following year. Dolly backward past closer corridor doors as he pushes another patient around the corner. | Same wheel cadence with quicker footfalls. |
| A pension check | An envelope lands on a breakfast plate. Tight reverse across the steaming mug as he pulls the pension check into view and lifts an eyebrow. | Paper taps porcelain. Carry a sharper table sound into the cab. |
| Driving trains | A key turns in a console. Cut as the station roof runs across the cab windscreen and he brings the train to a stop. | Key click, rails, then the doors chime. Keep the moving platform and his profile in separate depth planes. |
| Every stop by heart | In a side view, signs slide past his window. He calls a stop before its sign clears the window pillar and presses the intercom. | Muffled announcement under the voice track and a short switch pop. |
| Hands back his keys | Follow the brass ring as it slides along the depot counter and stops against another driver's hand. Cut to a train passing the window with him waiting on the platform. | Match the key ring's scrape into the passing train. |
| College | Slide low past a cutaway training model. The younger man reaches for the driver's controls. The instructor opens the panel below his fingers and points underneath. Lean in on his reaction. | Panel snap and a motor whir. The upper control resembles the one he has already used. |
| Count to ten | At a primary-school desk, push in across sliding counting blocks. He lifts both hands, loses his place, and opens his last finger again. | Wood blocks clack and the chair beside him scrapes. |
| Reach the light switch | Cut from a finger still up to one just short of the hall switch. Track a chair dragged in, then hold one side angle for his foot planting and the light switching off. | Chair feet scrape. The switch click bridges to the nursery. |
| Forgets how to ask | A nursery lamp comes on. From low inside the crib, the rails pass across a baby reaching up, mouth working, as a caregiver kneels. | Soft cloth shift and a small breath under the narration. |
| Closes his hand | Track past a final rail as the baby's fingers wrap around the caregiver's finger. His grip relaxes and his eyes close. | Let the room tone fall away with the last breath of the line. |

## Coffin lid contact

The hinge is on the far side. A small jolt at the catch starts the story. The undertaker's right palm closes on the brass handle before the larger arc begins, and his palm follows the handle in world space as the lid rises. The man stays supported by the base and lining throughout the lift. The camera needs to see both the palm and the handle clear the edge. Mark first contact, the narrowest finger-to-rim gap, the open stop, and release in `REVIEW_TIMES`. Check the hinge and every part of the lid through the opening arc from both sides of the set.

Keep the protagonist's forest-green wardrobe and eyebrow shape consistent across ages. Saturated clay red and cobalt distinguish the supporting cast. Use the kit's flat light faces, narrow black limbs, and round black hands against textured sets. Keep moving foreground and prop edges clear of the lower caption band.

The [audio edit](prepare_edit.py) uses the word alignment from the original take and the measured quiet gaps. Review each shot's start, middle, and end, then play contact frames around the lid, wheelchair, key exchange, chair step, and final grip before reviewing the full proxy with sound.

The [delivery master](Rendered/born-at-eighty_v4.mp4) is 1080 × 1920 at 30 fps, with a runtime of 39.833 seconds. The final [audit](Raw/audit-born-at-eighty_v4/audit.json) covers all 37 shots and 19 contact windows, verifies all 39 caption groups against the script, and compares the encoded audio with the mix.

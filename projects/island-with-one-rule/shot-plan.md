# The €4,000 Island With One Rule

An animated what-if inspired by a real women-only retreat in Finland. Yle reported a €4,000 week, yoga, four cabins and space for eight guests at SuperShe Island in 2018. Its reporter rode in a boat piloted by the founder. The owner and guests in this production are fictional, as are the breakdowns, the technician’s visit and the departure. Place a readable **“Fiction inspired by a real retreat”** label near the top of the opening shots, clear of the mat and faces. [Yle on the retreat and price](https://yle.fi/a/3-10338046) · [Yle’s visit](https://yle.fi/a/7-1321699) · [Knox Clips reference](https://www.youtube.com/shorts/RnS8S-d2aOI)

## Opening and payoff

The mat whips through frame zero, its coral edge snapping across the blue water. Within about a second the camera slides past a mooring post, revealing a guest on the dock using the mat to flag a service launch in the channel. Cut from the mat unfurling on the dock to a fresh mat unfurling on the yoga deck earlier that week. The last shot glides past a brochure that promises **A WEEK OF PEACE**, then reveals the empty deck and the last wake flattening out.

The kit’s [approved cut](../../docs/13_FIVE_MORE_YEARS_STANDARD.md) sets the pace. Use substantial changes in foreground or composition about as often as its roughly 1.4-second reference interval. Each row is a new view or physical development. Place the cuts and contact checks after narration is aligned.

## Shots

| # | Narration cue | Set and on-screen action | Camera, reaction and sound |
| --- | --- | --- | --- |
| 1 | Imagine waving | The coral mat whips across the foreground with its loose corner trailing behind the grip. | Start tight against the canvas edge. Follow its snap across the pier through a streak of water. |
| 2 | to flag down your ride home | The guest plants a boot, leans toward the channel and waves again. A service launch sits beyond the pilings. | Slide past a close post and rack from the mat to the launch’s cabin light. |
| 3 | Rewind to Monday | Clean coral mat unrolls into the same diagonal on the yoga deck. | Match the direction of the moving edge. Trade cold spray for morning sun. |
| 4 | A private island off Finland | Water-level passage opens up to pines, a red cabin and the end of a jetty. | Track along a bobbing buoy to expose the island beyond it. |
| 5 | a week of peace and quiet | An invoice stamped €4,000 slides beneath the welcome brochure. | Ease down over the counter edge to the stamped price. |
| 6 | The owner has one rule | The owner turns a freestanding board toward the path. | Orbit with the board until WOMEN ONLY faces camera and the guests come into view behind it. |
| 7 | right down to the staff | The owner clips a STAFF badge onto the deckhand’s jacket. The deckhand swings a cabin key toward the first guest. | Keep the badge close, then follow the key arc into depth. |
| 8 | Yoga on the deck | A row of guests lift their arms. The coral-mat guest catches her balance a beat after everyone else. | Slide across layered mats at knee height and rise into her grin. |
| 9 | dinner by the water | A covered serving tray reaches the table. Fingers lift the lid and steam spills into the afternoon light. | Track beside the tray from outdoor kitchen to place settings. |
| 10 | nobody stealing your towel | A guest tucks the loose edge of her towel under a lounger cushion as the wind lifts it. | Stay with the gust and cut on the towel snapping flat. |
| 11 | the air conditioning dies | A vent stops oscillating and its indicator goes blank. | Look up from the top of the bed. Let the motor winding down lead the cut. |
| 12 | By midnight | An occupant kicks off her covers and flips the pillow over. | Low bedside push past a glaring clock and a crumpled blanket. |
| 13 | fanning themselves | Two guests use brochures as fans. A third waves hers faster. | Follow the first brochure past the open door into a single view of the other cabins. |
| 14 | Next morning | The deckhand steps into the launch and braces against its console. | Drop with her planted foot as the hull settles against a rubber fender. |
| 15 | turns the boat key | A thumb and finger twist the key into its stop. | Macro on the key with the console’s dark edge crossing the frame. |
| 16 | It coughs once | The outboard shudders and a single ring spreads behind the hull. The key springs back. | Cut to the stern at water level and follow the ring to the slumped deckhand. |
| 17 | the Wi-Fi drops | The router loses its lights. Focus shifts to a stalled call on the owner’s phone. | Use the router shell in the foreground and carry the phone screen into the next shot. |
| 18 | A guest hikes up the hill | The guest climbs over a root, ducking under a pine branch with her phone held up. | Track alongside boots and rise as she clears the branch. |
| 19 | just to find one bar | The guest lifts the phone higher and one signal bar appears. | Come around the shoulder. Her thumb taps as soon as the bar holds. |
| 20 | The only technician | A technician takes the call from a mainland service launch and snaps shut a tool case. | Start on the case latch. Tilt to show him taking the boat wheel. |
| 21 | The owner looks at the gate | The owner brings a hand up to the gate latch and hesitates. | View the hand through a gap in the rails, with the boat’s light growing behind her. |
| 22 | Her guests look at his boat | The guest points toward the launch’s empty benches. Another guest pulls her suitcase upright in the foreground. | Sweep from the deck to their eyelines, then let the suitcase handle pop into focus. |
| 23 | When he pulls up | The opener returns from the boat’s side. The guest finishes waving the mat as the launch turns in and eases to its fender. | Track the bow across the pilings. Keep the pier edge and hull clearance in view. |
| 24 | nobody asks him to fix the Wi-Fi | The technician starts to lift his tool case. The first guest rolls a suitcase into his eyeline. | Rack focus from the case to the rolling bag. He lets the case drop back to the deck. |
| 25 | room for eight | A suitcase crosses the gap first. The guest pulls it aboard, then the waiting row advances. | Keep both hands and the suitcase handle in profile for the transfer. Reveal the row from behind the technician. |
| 26 | By sunset | The launch pulls away with the guests and the coral mat wedged safely under a seat. | Pick up the stern wash close to the dock, then rise into the empty space it leaves. |
| 27 | Absolute peace and quiet | The brochure flutters beside the empty mat racks. The wake flattens in the distance. | Settle with the brochure readable and leave enough room for the final line and sound to land. |

## Build the suitcase handoff first

- The [jetty and launch stage](Blender/shore.py) includes the fendered landing mark, the suitcase and its grip, two detached arms, and a segmented mat. The dock surface is Y = 0 and the passenger deck is 6 cm lower at the landing mark. Use the [cast banks](Blender/cast.mjs) for the guest and technician’s shoulders and read their palms from the shared suitcase transform during the overlap.
- Make the pier deck the fixed reference and block the launch in its fendered position. Give the deck heights a small believable offset and bring the boat nearly still before weight transfers. Keep the handoff at one side of the mooring post so it stays visible.
- Start with the wheels on the boards. Use one bag transform and a shared handle grip for both 3D stick hands. The boat-side hand closes while the shore hand still bears the load. Let the shore hand release only after the receiving hand has the load. Follow the bag down to its wheels and only then let the receiving hand open.
- From the close side view, verify planted feet, clear arms and bag corners at the gunwale. From the wider angle, verify the same transfer with slight boat motion. Add approach, first grip, handover, closest clearance, release and landing to `REVIEW_TIMES` after alignment.
- For the mat, anchor its near edge to the waving hand and drive the loose edge with a short lag. Check the nearest corner against the face, deckhand and mooring post. For the launch, verify the light, wake, hull and fender all track with its approach.

## Timed edit

The chosen take is in `Raw/elevenlabs-narration.mp3`. The edit removes 4.662 seconds of quiet gaps and tail while retaining all 156 words at their original speed. The picture and stereo mix run 48.667 seconds. [Audio edit](prepare_edit.py) · [Foley and score](prepare_sound.py)

The [production timeline](Blender/timeline.py) expands the outline to 33 camera beats. Separate inserts reveal the cabin light, the invoice, the rule on the sign, the deckhand’s reaction, and the technician looking up. The first change lands at frame 26. The median shot runs 44 frames at 30 fps. The suitcase lift, overlapping grips and landing occupy the same continuous shot. The last two shots follow the launch out of the inlet and return to the brochure on the empty deck.

The final environment pass adds photo-based timber and terrain materials, branch-and-needle pine meshes, wind ripples, a broken propeller wake, and cabin and launch fittings. The flat palette and cast artwork carry through the revision. [Environment assets](credits.md)

The [master](Rendered/island-with-one-rule.mp4) is 1080 × 1920 at 30 fps. The delivery audit decoded all 1,460 frames and verified 53 captions and the soundtrack. The final shot and contact sheets cover all 33 shots and 15 contact windows. The encoded cut measured 1.43 seconds between composition changes and no frozen spans. [Delivery audit](Raw/audit-island-with-one-rule/audit.json) · [Motion comparison](Raw/realistic-master-motion.json)

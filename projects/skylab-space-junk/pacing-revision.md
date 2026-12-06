# Skylab pacing revisions

## 59-second cut

The 59.000-second cut uses the same ElevenLabs take and all 42 shots from the 51.600-second cut. The narration plays at 88% of the prior edit's speed with pitch preserved. Camera movement, performances, captions and sound cues follow the longer timing. The final scrap shot adds another 0.36 seconds beyond that slowdown so the payoff has time to register.

Rebuild the active mix from the retimed word alignment and cues with these commands. The original ElevenLabs download and the prior cut's audio files are kept in `Raw/`.

```powershell
$project = 'projects/skylab-space-junk'
ffmpeg -v error -y -i "$project/Raw/faster-take/narration-tight.wav" -af atempo=0.88 -c:a pcm_s24le "$project/Raw/narration-59s.wav"
python tools/prepare_cinematic_audio.py $project --narration-edit "$project/Raw/narration-59s.wav"
```

## 51.600-second cut

The [revised ElevenLabs script](script-faster.txt) runs at about 3.97 words per second across the 51.600-second cut. The supplied MP3 is 67.082 seconds. The voice edit shortens 20 measured quiet gaps by a total of 4.010 seconds and then uses a 1.229× pitch-preserving tempo change. The original download is preserved at `Raw/elevenlabs-narration.mp3`.

The 49.033-second master contains 150 words. Its alignment has 15 gaps of at least 0.4 seconds, totaling 8.62 seconds between words. Several of the longest gaps are in the first 12 seconds. The press coverage occupies roughly five seconds. The examination and insulation reveal take roughly seven. Give those sequences fewer holds and more changes in what the audience sees.

The new cut has 42 shots, up from 26. A motion comparison of the two proxies measured a 1.32-second interval between composition changes in the recut and 1.81 seconds in the earlier cut. The new framing puts more of the picture in motion as the story changes location or focus.

## Edit and animation

| Beat | What changes in the picture |
| --- | --- |
| Hook | Open on Skylab already rolling into reentry. Jump to the bag tipping over the desk within the first two seconds. Show the release and the first impact, then get to the scale of the debris. |
| Western Australia | Cut from the glow of the falling debris to a grounded oxygen tank with a person beside it for scale. Go from the tank's curve to the shed gutter. Keep the scraps' roof hit, fall and rest visible. Start Stan's reach as his eyes find the fragment and cut on the lift. |
| Prize and packing | Advance the newsprint until the reward is legible. Cut to Stan already guiding a fragment into the bag. Give the deadline one readable clock insert and move straight into the radio station's response. |
| Across the Pacific | Lift the receiver, cut on the movement to Stan crossing the boarding threshold, then use the moving map marker and a change of gate to cover the connections. At arrivals, bring the reporters into the foreground as the first camera rises. Move to the newsroom on the bag entering the editor's reach. |
| Authentication | Let both hands support the bag through the transfer. Use one insert of the evidence heading to Alabama. Start the lab coverage with the tweezers approaching, then show the pinch and clear lift. Use the exposed insulation as the immediate answer to the question about charcoal. |
| Payoff | Let the editor pass the check on the dollar amount. Match the photographer's flash to the front-page reveal and use one close insert of the mayor handing Stan the keys. End on the scraps beside the amount and hold for one readable beat. |

Aim for a change in visible action or framing roughly every 1–1.5 seconds through the middle. Give the reaches, grips and reveals quicker starts. Keep the debris under gravity, keep objects supported through each handoff, and check foot plants and clearances at the new pace. Use the chosen take to set the actual timings. After aligning it, review the revised moving proxies and run the full delivery audit again on the encoded MP4.

NASA documents the oxygen tank recovered from Skylab. Reporting based on the Examiner's archives and an interview with columnist Jeff Jarvis documents the connecting flights, the editor taking the bag to Huntsville, the front-page announcement, and Mayor Dianne Feinstein presenting the keys to the city. The tank's placement and the lab actions will be staged reconstructions. [NASA reentry account](https://www.nasa.gov/history/45-years-ago-skylab-reenters-earths-atmosphere/) · [Examiner archival reporting](https://www.sfgate.com/sfhistory/article/the-skylab-race-to-san-francisco-18074888.php)

The 51.600-second cut used `Raw/faster-take/narration-tight.wav`. Its reviewed alignment, sound cues and mix are archived under `Raw/faster-take/`. The camera cuts, source action ranges and contact markers are in `Blender/faster_shots.py`.


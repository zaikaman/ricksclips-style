# Set builders' brief: "The 11-Day Firing" (60 s Ricks Clips-style short)

Run from the repository root. The project is in `projects/too-big-to-fire/`.
Work ONLY inside `projects/too-big-to-fire/blender/`. Blender: `"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"`. Windows + PowerShell.

## Read first (quickly)
- `RULEBOOK.md` sections D22b, G34–G37 and section 49 (THE SETS ARE THE MAIN ATTRACTION), `docs/08_SET_QUALITY_CELYXI_STUDY.md`.
- Look at 2–3 reference images: `reference/celyxi/detail_frames.jpg`, `reference/ricks-study/sheets/ov_The_Job_Nobody_Wants_in_Japan.jpg`, `reference/ricks-study/sheets/ov_Why_Cashiers_Keep_Winning_The_Lottery.jpg`.
- The Blender library you build with: `blender/parts/a_lib.py` (obj, grp, g_box, g_rbox (in b_props), g_cyl, g_sphere, g_plane, g_circle, g_ring, g_torus, g_cone, g_tube, mat_toon, mat_emit, mat_tex, mat_fade, set_alpha, hexc), `b_props.py` (room, lamp, desk, books, shelf, g_rbox, tire, make_car), `c_fx.py` (FX pools: COINS, BILLS, PUFFS, SWEAT, RINGS, AMB sparks, FLY — all hidden by default; reveal in your ANIM fn), `d0_core.py` (registry + events), `f_drive.py` (driver).

## Coordinates and scale (IMPORTANT)
- Build in **three.js Y-up coordinates** (x right, y up, +z toward the default camera). Everything goes under your set group `grp('set_<name>', (SET_X, 0, 0))`, so inside the group coordinates are LOCAL (0 = set centre).
- `obj(name, bm, mats, loc, rot, parent=G, ink=...)`: `ink` = outline thickness (0.004 tiny props … 0.016 big shapes, 0 for floors/walls/big planes). Planes are XY; floor = `rot=(-P2,0,0)`.
- Character cards are 2D (I place them): a standing adult is **~1.95 m tall, face at y≈1.5 m**, kids ~1.4 m. Doors ≈ 2.4–2.8 m tall, tables 0.76 m, chairs seat 0.48 m. Keep walkable floor areas clear where my anchors say characters stand.
- Video is **9:16 vertical**: the camera sees tall, narrow slices. Detail must exist at character height AND above (walls, signage, ceilings) and in the foreground for parallax.

## Contract with the story (I, the coordinator, write the cameras and characters)
In your file `parts/d<N>_<name>.py` for each set:
```python
SET_X['hq'] = 0; G = grp('set_hq', (0, 0, 0)); SETS['hq'] = G
SET_LOOK['hq'] = ('#bcd8f0', 0.8, 2.6, (1.0, 0.95, 0.88), {'sun_rot': (50, 0, -30), 'fill': 300})
def anim_hq(f): ...          # per-frame life + story events, use ev('name') / prog(f, 'name', dur) / since(f, 'name')
ANIM['hq'] = anim_hq
PREVIEW_CAMS['hq'] = [{'pos': [x, y, z], 'look': [x, y, z], 'fov': 40, 'pf': 0}, ...]   # WORLD coords (add SET_X), 9:16
```
- Story events are frame numbers I export later (`data/events.json`). Until then they are 1e9 (never). Test them with `--ev name=frame` and `--pf frame`.
- Animations must be **deterministic functions of f** (no state carried between frames; frames may render out of order or resume).
- Something must move in every set on every frame (layer F: clouds, birds, water, flames, screens, ticker scroll, fans, flicker...).
- Sign/screen textures: add canvas painters to YOUR texture file `web/tex_<a|b|c>.js` (`TEX.name = () => T(w, h, (g, w, h) => {...})`, font `'Lilita'` is available, e.g. `g.font = '120px Lilita'`). Export with `node export_tex.mjs data` (run from the blender folder). Use `text_mat('name')` (unlit) or `text_mat_alpha('name')` in Blender. Keep texture names prefixed with your set name (`hq_sign`, `board_screen`...) to avoid collisions.
- Ricks look: bright (night = saturated blue, never grey), **≥ 4 hue families per frame**, thick ink outlines on objects, clean toon materials, painted textures (bricks, wood, carpet, tiles) welcome. **No flat 2D stickers for 3D things.** Signs are planes with text (that's fine).
- Performance: RTX 3050 laptop (4 GB). Keep each set under ~400k tris, share meshes (`share='key'`) for repeated items, ≤ 6 point lamps per set and only the sun casts strong shadows.
- Never name anything starting with `NOCEIL` unless it's a ceiling that should be hidden (the driver hides those). If you want a visible ceiling (I need visible ceiling tiles in the boardroom/lobby), name it something else.

## Build + preview loop
```powershell
cd projects\too-big-to-fire\blender
node export_tex.mjs data                                  # after editing your tex file
python build.py scene_<you>.py d<N>_<name>.py              # builds core + only YOUR set files (other builders are working in parallel)
& "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -b -P scene_<you>.py -- --preview --sets <name> --out prev_<name> --scale 0.4 --samples 8 [--pf 30] [--ev crash=0]
```
Then LOOK at the JPGs (read_file on the image) and iterate. Do at least 2 detail passes per set: architecture/trim → clutter in every corner → life/animation → lighting/haze. Compare side by side with the reference images. Only use `--scale 0.4` (GPU is shared with the other builders). Never run a full 1.0 render.

## Deliverable
1. Your part file(s), your tex file, PREVIEW_CAMS that frame the anchors below.
2. A notes file `blender/NOTES_<name>.md` per set: exact WORLD coordinates of every anchor I asked for, which events you implemented and their durations, what's animated, and where the camera can safely go (walls/ceiling bounds; clamp-inside-set rule 51).
3. Reply with a short summary + paths of 2–3 best preview JPGs per set.

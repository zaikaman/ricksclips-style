# Set 6: stage — Vibrant Tech Keynote Arena + Giant Glowing 3D AI Chip
SET_X['stage'] = 400
_G_ST = grp('set_stage', (SET_X['stage'], 0, 0))
SETS['stage'] = _G_ST
SET_LOOK['stage'] = ('#1f3e96', 0.65, 1.3, (1.0, 0.95, 0.88), {'sun_rot': (46, 0, -25), 'fill': 190, 'exposure': 0.28})

def _st_sh(key, fn):
    return None if key in MESHES else fn()

def _st_screen_mat(name, emit_s=0.9, rough=0.35):
    key = ('st_scr', name, emit_s)
    if key in MATS: return MATS[key]
    p = os.path.join(DATA, 'tex', name + '.png')
    if not os.path.exists(p): return mat_emit('#2455c8', 1.2)
    m = bpy.data.materials.new('scr_' + name); m.use_nodes = True; nt = m.node_tree
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = img(p)
    b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rough
    nt.links.new(t.outputs['Color'], b.inputs['Base Color'])
    nt.links.new(t.outputs['Color'], b.inputs['Emission Color'])
    b.inputs['Emission Strength'].default_value = emit_s
    MATS[key] = m; return m

def _st_curved_screen(w_arc, h, z_center, bulge, segs=16):
    bm = bmesh.new(); uv = bm.loops.layers.uv.new()
    cols = []
    for i in range(segs + 1):
        u = i / segs
        x = (u - 0.5) * w_arc
        # Parabolic/cylindrical curve bringing edges forward toward camera
        z = z_center + bulge * ((2 * u - 1) ** 2)
        cols.append((bm.verts.new((x, 0.0, z)), bm.verts.new((x, h, z)), u))
    for i in range(segs):
        v00, v01, u0 = cols[i]
        v10, v11, u1 = cols[i + 1]
        f = bm.faces.new([v00, v10, v11, v01])
        for l, c in zip(f.loops, [(u0, 0), (u1, 0), (u1, 1), (u0, 1)]): l[uv].uv = c
    return bm

def _st_curved_strip(w_arc, thick_y, thick_z, z_center, bulge, segs=16):
    bm = bmesh.new()
    rings = []
    for i in range(segs + 1):
        u = i / segs; x = (u - 0.5) * w_arc; z = z_center + bulge * ((2 * u - 1) ** 2)
        rings.append([
            bm.verts.new((x, -thick_y / 2, z - thick_z / 2)),
            bm.verts.new((x, -thick_y / 2, z + thick_z / 2)),
            bm.verts.new((x,  thick_y / 2, z + thick_z / 2)),
            bm.verts.new((x,  thick_y / 2, z - thick_z / 2)),
        ])
    for i in range(segs):
        A, B = rings[i], rings[i + 1]
        for j in range(4):
            bm.faces.new([A[j], B[j], B[(j + 1) % 4], A[(j + 1) % 4]])
    bm.faces.new(list(reversed(rings[0]))); bm.faces.new(rings[-1])
    return bm

# Materials (>= 5 hue families: royal blue, Nvidia neon green, gold, crisp silver-white, cyan, crimson chairs)
_M_BLUE_WALL = mat_toon('#1c3f96', 0.58, 0.25)
_M_BLUE_RIB  = mat_toon('#2855c4', 0.52, 0.30)
_M_FLOOR     = mat_toon('#192c63', 0.72, 0.15)
_M_DECK      = mat_tex('stage_deck', rep=(4, 2), rough=0.28)
_M_DECK_SIDE = mat_toon('#1e2a45', 0.38, 0.45)
_M_TRUSS     = mat_toon('#e6effa', 0.25, 0.75)
_M_STEEL     = mat_toon('#9db2cc', 0.28, 0.72)
_M_DARKM     = mat_toon('#242c3d', 0.35, 0.55)
_M_NV_EMIT   = mat_emit('#76e018', 2.4)
_M_CYAN_EMIT = mat_emit('#3ef0ff', 2.2)
_M_GOLD_EMIT = mat_emit('#ffd84a', 2.4)
_M_GOLD      = mat_toon('#f5c036', 0.18, 0.90)
_M_CHIP_PCB  = mat_toon('#135424', 0.35, 0.45)
_M_CHIP_DIE  = mat_toon('#3b4e68', 0.16, 0.85)
_M_CHAIR_RED = mat_toon('#d9343e', 0.60, 0.20)
_M_CHAIR_BK  = mat_toon('#1c2438', 0.50, 0.30)
_M_PHONE_SCR = _st_screen_mat('stage_phone', 1.35)

# ---------------- Arena Shell & Vibrant Architecture ----------------
obj('st_floor', g_plane(18.0, 15.0), _M_FLOOR, (0, 0, 1.0), (-P2, 0, 0), _G_ST, ink=0)
obj('st_backwall', g_plane(18.0, 8.5), _M_BLUE_WALL, (0, 4.25, -4.6), (0, 0, 0), _G_ST, ink=0)
for sx in (-1, 1):
    obj(f'st_swall_{sx}', g_plane(15.0, 8.5), _M_BLUE_WALL, (sx * 6.8, 4.25, 1.0), (0, -sx * P2, 0), _G_ST, ink=0)
    # Architectural acoustic ribs & glowing green strips along theater side walls
    for rz in (-3.2, -1.6, 0.0, 1.6, 3.2, 4.6):
        obj(f'st_rib_{sx}_{rz}', _st_sh('st_rib', lambda: g_box(0.28, 7.6, 0.32)), _M_BLUE_RIB,
            (sx * 6.62, 3.8, rz), parent=_G_ST, ink=0.01, share='st_rib')
    obj(f'st_sstrip_{sx}', g_box(0.08, 0.10, 11.0), _M_NV_EMIT, (sx * 6.5, 4.9, 0.5), parent=_G_ST, ink=0, shadow=False)
    obj(f'st_sstrip2_{sx}', g_box(0.08, 0.08, 11.0), _M_CYAN_EMIT, (sx * 6.5, 1.1, 0.5), parent=_G_ST, ink=0, shadow=False)
    # Tall side keynote banners
    obj(f'st_sban_fr_{sx}', g_box(0.10, 3.8, 1.75), _M_DARKM, (sx * 6.45, 3.1, -1.2), parent=_G_ST, ink=0.01)
    obj(f'st_sban_{sx}', g_plane(1.60, 3.60), _st_screen_mat('stage_side_banner', 0.85),
        (sx * 6.38, 3.1, -1.2), (0, -sx * P2, 0), _G_ST, ink=0)
# Ceiling structural deck (high at y=7.6)
obj('st_ceil', g_plane(18.0, 15.0), mat_toon('#142a66'), (0, 7.6, 1.0), (P2, 0, 0), _G_ST, ink=0)
# Glowing floor aisle strips leading up to the stage
for ax in (-2.4, 2.4):
    obj(f'st_aisle_{ax}', g_box(0.08, 0.02, 5.2), _M_CYAN_EMIT, (ax, 0.015, 3.9), parent=_G_ST, ink=0, shadow=False)

# ---------------- Raised Stage Deck (y=0..0.45, z=-3.2..1.4, w=9.5) ----------------
obj('st_deck_base', g_box(9.5, 0.43, 4.6), _M_DECK_SIDE, (0, 0.215, -0.9), parent=_G_ST, ink=0.014)
obj('st_deck_top', g_plane(9.5, 4.6), _M_DECK, (0, 0.452, -0.9), (-P2, 0, 0), _G_ST, ink=0)
# Glowing neon-green edge strips around front & sides of stage
_ST_LED_FRONT = obj('st_led_f', g_box(9.56, 0.075, 0.08), _M_NV_EMIT, (0, 0.42, 1.42), parent=_G_ST, ink=0, shadow=False)
for sx in (-1, 1):
    obj(f'st_led_s_{sx}', g_box(0.08, 0.075, 4.66), _M_NV_EMIT, (sx * 4.77, 0.42, -0.9), parent=_G_ST, ink=0, shadow=False)
    obj(f'st_trim_f_{sx}', g_box(4.75, 0.06, 0.12), _M_STEEL, (sx * 2.375, 0.03, 1.43), parent=_G_ST, ink=0.006)

# Stage side stairs + chrome handrails (left & right of stage deck)
for sx in (-1, 1):
    for st_i in range(3):
        sh = 0.15 * (st_i + 1)
        obj(f'st_step_{sx}_{st_i}', g_box(0.42, sh, 1.5), _M_DECK_SIDE,
            (sx * (5.75 - st_i * 0.40), sh / 2, -0.1), parent=_G_ST, ink=0.008)
        obj(f'st_step_led_{sx}_{st_i}', g_box(0.04, 0.03, 1.48), _M_NV_EMIT,
            (sx * (5.96 - st_i * 0.40), sh - 0.02, -0.1), parent=_G_ST, ink=0, shadow=False)
    # Stair handrail posts + sloped rail
    for sz in (-0.82, 0.62):
        obj(f'st_hr_p1_{sx}_{sz}', g_cyl(0.025, 0.025, 0.95, 10), _M_TRUSS, (sx * 4.82, 0.90, sz), parent=_G_ST, ink=0.004)
        obj(f'st_hr_p2_{sx}_{sz}', g_cyl(0.025, 0.025, 0.95, 10), _M_TRUSS, (sx * 5.90, 0.50, sz), parent=_G_ST, ink=0.004)
        obj(f'st_hr_r_{sx}_{sz}', g_tube([(sx * 4.82, 1.35, sz), (sx * 5.90, 0.95, sz)], 0.026, 8),
            _M_TRUSS, parent=_G_ST, ink=0.004)

# ---------------- Huge Curved LED Backdrop Screen (z=-3.6, y=0.5..5.0) ----------------
obj('st_screen_bezel', _st_curved_screen(9.6, 4.72, -3.68, 0.85, 16), _M_DARKM, (0, 0.46, 0), parent=_G_ST, ink=0.014)
obj('st_screen', _st_curved_screen(9.2, 4.46, -3.58, 0.82, 16), _st_screen_mat('stage_screen', 0.95),
    (0, 0.54, 0), parent=_G_ST, ink=0, shadow=False)
# Glowing neon-green top & bottom curved trim bars on the LED wall
obj('st_scr_top_led', _st_curved_strip(9.5, 0.11, 0.14, -3.55, 0.82, 16), _M_NV_EMIT, (0, 5.10, 0), parent=_G_ST, ink=0, shadow=False)
obj('st_scr_bot_led', _st_curved_strip(9.5, 0.10, 0.14, -3.55, 0.82, 16), _M_NV_EMIT, (0, 0.50, 0), parent=_G_ST, ink=0, shadow=False)

# Vertical PA Line-Array Speaker Towers & Neon Tech Bollards flanking the screen
for sx in (-1, 1):
    # Stacked curved PA speaker column
    for k in range(5):
        obj(f'st_pa_{sx}_{k}', _st_sh('st_pa', lambda: g_rbox(0.68, 0.36, 0.46, 0.04, 2)), _M_DARKM,
            (sx * 4.95, 2.8 + k * 0.40, -2.55), (0.06 * k, -sx * 0.25, 0), _G_ST, ink=0.008, share='st_pa')
        obj(f'st_pa_gr_{sx}_{k}', _st_sh('st_pag', lambda: g_box(0.56, 0.24, 0.03)), _M_STEEL,
            (sx * 4.90, 2.8 + k * 0.40, -2.31), (0.06 * k, -sx * 0.25, 0), _G_ST, ink=0, share='st_pag')
    # Subwoofers stacked on stage corners
    obj(f'st_sub_{sx}', g_rbox(0.85, 0.78, 0.72, 0.05, 2), _M_DARKM, (sx * 4.15, 0.84, -2.45), (0, -sx * 0.25, 0), _G_ST, ink=0.01)
    obj(f'st_sub_ring_{sx}', g_torus(0.24, 0.03, 20, 6), _M_NV_EMIT, (sx * 4.08, 0.84, -2.07), (0, -sx * 0.25, 0), _G_ST, ink=0, shadow=False)
    # Sleek floor teleprompter / stage wedge monitors near front corners (keeping center x=-1.8..1.8 clear!)
    obj(f'st_wedge_{sx}', g_rbox(0.72, 0.28, 0.42, 0.03, 2, top_z=0.55), _M_DARKM,
        (sx * 2.55, 0.59, 0.95), (0.28, -sx * 0.22, 0), _G_ST, ink=0.006)
    obj(f'st_wedge_scr_{sx}', g_plane(0.56, 0.20), _M_CYAN_EMIT,
        (sx * 2.55, 0.71, 0.86), (-0.75, -sx * 0.22, 0), _G_ST, ink=0, shadow=False)
    # Glowing vertical tech bollards on stage flanks
    obj(f'st_bol_{sx}', g_cyl(0.11, 0.14, 1.35, 16), _M_DARKM, (sx * 3.85, 1.12, -0.45), parent=_G_ST, ink=0.008)
    obj(f'st_bol_l_{sx}', g_cyl(0.12, 0.12, 0.22, 16), _M_NV_EMIT, (sx * 3.85, 1.62, -0.45), parent=_G_ST, ink=0, shadow=False)

# ---------------- Overhead Aluminum Truss Rig + Stage Cans + Volumetric Light Cones ----------------
def _build_truss_beam(parent, name, x0, x1, y, z, h=0.42, d=0.42):
    w = x1 - x0; cx = (x0 + x1) / 2
    for dy in (-h / 2, h / 2):
        for dz in (-d / 2, d / 2):
            obj(f'{name}_ch_{dy}_{dz}', g_cyl(0.032, 0.032, w, 8), _M_TRUSS,
                (cx, y + dy, z + dz), (0, 0, P2), parent, ink=0.004)
    # Diagonal lattice struts
    n = max(4, int(w / 0.55))
    for i in range(n):
        xa = x0 + i * (w / n); xb = x0 + (i + 1) * (w / n)
        ya = y - h / 2 if i % 2 == 0 else y + h / 2
        yb = y + h / 2 if i % 2 == 0 else y - h / 2
        obj(f'{name}_df_{i}', g_tube([(xa, ya, z + d / 2), (xb, yb, z + d / 2)], 0.018, 6), _M_TRUSS, parent=parent, ink=0.002)
        obj(f'{name}_db_{i}', g_tube([(xa, ya, z - d / 2), (xb, yb, z - d / 2)], 0.018, 6), _M_TRUSS, parent=parent, ink=0.002)

_build_truss_beam(_G_ST, 'truss_f', -5.4, 5.4, 5.65, 0.85)
_build_truss_beam(_G_ST, 'truss_b', -5.4, 5.4, 5.65, -2.05)
# Vertical aluminum support truss towers on far left & right
for sx in (-1, 1):
    for dx in (-0.18, 0.18):
        for dz in (-0.18, 0.18):
            obj(f'st_tower_{sx}_{dx}_{dz}', g_cyl(0.034, 0.034, 5.6, 8), _M_TRUSS,
                (sx * 5.25 + dx, 2.8, -2.05 + dz), parent=_G_ST, ink=0.004)
    # Side bridge connecting front & back trusses
    for dy in (-0.18, 0.18):
        obj(f'st_sbridge_{sx}_{dy}', g_cyl(0.03, 0.03, 2.9, 8), _M_TRUSS,
            (sx * 5.25, 5.65 + dy, -0.60), (P2, 0, 0), _G_ST, ink=0.004)

# Stage Can Spotlights + Animated Sweeping Volumetric Light Cones
_ST_CONES = []
_SPOT_SPECS = [
    (-3.2, 5.32, 0.72, '#ffd84a', -0.35, 0.25, 0.03),
    (-1.4, 5.32, 0.72, '#76e018', -0.18, 0.10, 0.03),
    ( 0.0, 5.32, 0.72, '#fff0a8', -0.22, 0.00, 0.025),
    ( 1.4, 5.32, 0.72, '#3ef0ff', -0.18, -0.10, 0.03),
    ( 3.2, 5.32, 0.72, '#ffd84a', -0.35, -0.25, 0.03),
    (-2.2, 5.32, -1.95, '#3ef0ff', 0.22, 0.18, 0.025),
    ( 2.2, 5.32, -1.95, '#76e018', 0.22, -0.18, 0.025),
]
for idx, (lx, ly, lz, lcol, rx0, rz0, alpha_v) in enumerate(_SPOT_SPECS):
    pivot = grp(f'st_spot_{idx}', (lx, ly, lz), (rx0, 0, rz0), _G_ST)
    obj(f'st_can_{idx}', _st_sh('st_can', lambda: g_cyl(0.14, 0.18, 0.34, 14)), _M_DARKM, (0, -0.12, 0), parent=pivot, ink=0.006, share='st_can')
    obj(f'st_lens_{idx}', g_circle(0.16, 16), mat_emit(lcol, 4.0), (0, -0.295, 0), (P2, 0, 0), pivot, ink=0, shadow=False)
    cm = mat_fade(lcol, emit=True); set_alpha(cm, alpha_v)
    obj(f'st_cone_{idx}', g_cone(1.05, 4.8, 18, open_end=True), cm, (0, -2.65, 0), (0, 0, 0), pivot, ink=0, shadow=False)
    _ST_CONES.append((pivot, rx0, rz0, idx))

# ---------------- HERO GIANT 3D AI CHIP + Sleek Pedestal at (0, 1.85, -1.6) ----------------
# Tiered cylindrical holographic pedestal (base at y=0.45, top at y=1.12)
obj('st_ped_b1', g_cyl(0.76, 0.88, 0.20, 28), _M_DARKM, (0, 0.55, -1.6), parent=_G_ST, ink=0.012)
obj('st_ped_led1', g_torus(0.78, 0.03, 32, 8), _M_NV_EMIT, (0, 0.65, -1.6), (P2, 0, 0), _G_ST, ink=0, shadow=False)
obj('st_ped_b2', g_cyl(0.54, 0.68, 0.44, 28), _M_BLUE_RIB, (0, 0.86, -1.6), parent=_G_ST, ink=0.01)
obj('st_ped_top', g_cyl(0.60, 0.54, 0.08, 28), _M_TRUSS, (0, 1.11, -1.6), parent=_G_ST, ink=0.008)
obj('st_ped_emit', g_circle(0.46, 28), _M_CYAN_EMIT, (0, 1.155, -1.6), (-P2, 0, 0), _G_ST, ink=0, shadow=False)
# Faint upward holographic beam from pedestal to chip
_M_HOLOBEAM = mat_fade('#3ef0ff', emit=True); set_alpha(_M_HOLOBEAM, 0.18)
obj('st_holobeam', g_cyl(0.68, 0.44, 0.85, 22, caps=False), _M_HOLOBEAM, (0, 1.56, -1.6), parent=_G_ST, ink=0, shadow=False)

# HERO AI CHIP GROUP centered at (0, 1.85, -1.6)
_ST_CHIP = grp('st_hero_chip', (0, 1.85, -1.6), (0.38, 0, 0), _G_ST)
# Chunky beveled silicon substrate package (0.95 x 0.95 x 0.12)
obj('st_chip_pkg', g_rbox(0.95, 0.12, 0.95, 0.03, 3), _M_CHIP_PCB, (0, 0, 0), parent=_ST_CHIP, ink=0.012)
# Green circuit trace top & bottom artwork planes
obj('st_chip_art_t', g_plane(0.90, 0.90), _st_screen_mat('stage_chip', 0.55, 0.25), (0, 0.063, 0), (-P2, 0, 0), _ST_CHIP, ink=0)
obj('st_chip_art_b', g_plane(0.90, 0.90), _st_screen_mat('stage_chip', 0.35, 0.25), (0, -0.063, 0), (P2, 0, 0), _ST_CHIP, ink=0)
# Raised brushed metallic heat-spreader collar + glowing green core frame on top
obj('st_chip_col', g_rbox(0.54, 0.055, 0.54, 0.015, 2), _M_CHIP_DIE, (0, 0.078, 0), parent=_ST_CHIP, ink=0.008)
obj('st_chip_core_f', g_rbox(0.42, 0.025, 0.42, 0.01, 2), _M_NV_EMIT, (0, 0.105, 0), parent=_ST_CHIP, ink=0, shadow=False)
obj('st_chip_core_cap', g_plane(0.36, 0.36), _st_screen_mat('stage_chip', 0.75, 0.2), (0, 0.119, 0), (-P2, 0, 0), _ST_CHIP, ink=0)
# 40 Gleaming Gold Edge Pins (10 per side, shared mesh!)
for side in range(4):
    for p_i in range(10):
        off = -0.38 + p_i * (0.76 / 9)
        if side == 0:   loc, rot = (off, 0.0,  0.525), (0, 0, 0)
        elif side == 1: loc, rot = (off, 0.0, -0.525), (0, 0, 0)
        elif side == 2: loc, rot = ( 0.525, 0.0, off), (0, P2, 0)
        else:           loc, rot = (-0.525, 0.0, off), (0, P2, 0)
        obj(f'st_pin_{side}_{p_i}', _st_sh('st_pin', lambda: g_rbox(0.036, 0.032, 0.14, 0.008, 2)),
            _M_GOLD, loc, rot, _ST_CHIP, ink=0.003, share='st_pin')
# Corner gold mounting brackets
for sx in (-1, 1):
    for sz in (-1, 1):
        obj(f'st_cgold_{sx}_{sz}', _st_sh('st_cgold', lambda: g_cyl(0.055, 0.055, 0.135, 12)),
            _M_GOLD, (sx * 0.42, 0, sz * 0.42), parent=_ST_CHIP, ink=0.004, share='st_cgold')

# Orbiting Glowing Cyan / Green / Gold Data Rings & Data Cubes around the chip
_ST_ORBIT_G = grp('st_chip_orbits', (0, 1.85, -1.6), (0, 0, 0), _G_ST)
_ST_RINGS = []
for r_idx, (rad, col, rot0) in enumerate([
    (0.84, '#3ef0ff', (1.25, 0.2, 0.3)),
    (1.02, '#76e018', (1.85, -0.35, -0.2)),
    (1.18, '#ffd84a', (1.50, 0.45, 0.15)),
]):
    rg = grp(f'st_oring_{r_idx}', (0, 0, 0), rot0, _ST_ORBIT_G)
    obj(f'st_rtor_{r_idx}', g_torus(rad, 0.020, 40, 8), mat_emit(col, 2.8), parent=rg, ink=0, shadow=False)
    # Two glowing data nodes riding each ring
    for n_i in (0, 1):
        ang = n_i * math.pi
        obj(f'st_rnode_{r_idx}_{n_i}', _st_sh('st_rnode', lambda: g_octa(0.065)),
            mat_emit('#ffffff' if n_i == 0 else col, 4.0),
            (rad * math.cos(ang), rad * math.sin(ang), 0), parent=rg, ink=0, share='st_rnode', shadow=False)
    _ST_RINGS.append((rg, rot0, 0.045 * (1 if r_idx % 2 == 0 else -1) * (1.0 + 0.25 * r_idx)))

# ---------------- Foreground Parallax: Two Rows of Audience Chairs + Glowing Phones ----------------
_ST_PHONES = []
# Tiered step for back row (z=3.6)
obj('st_aud_step', g_box(12.5, 0.22, 1.6), mat_toon('#16244f'), (0, 0.11, 3.85), parent=_G_ST, ink=0)

def _build_chair(parent, x, y, z, idx, has_phone=False):
    cg = grp(f'st_ch_{idx}', (x, y, z), (0, -x * 0.045, 0), parent)
    obj(f'st_ch_seat_{idx}', _st_sh('st_cs', lambda: g_rbox(0.56, 0.12, 0.50, 0.03, 2)),
        _M_CHAIR_RED, (0, 0.44, 0), parent=cg, ink=0.008, share='st_cs')
    obj(f'st_ch_back_{idx}', _st_sh('st_cb', lambda: g_rbox(0.56, 0.68, 0.11, 0.04, 2)),
        _M_CHAIR_RED, (0, 0.78, 0.22), (-0.12, 0, 0), cg, ink=0.008, share='st_cb')
    for sx in (-1, 1):
        obj(f'st_ch_arm_{idx}_{sx}', _st_sh('st_ca', lambda: g_rbox(0.08, 0.48, 0.44, 0.02, 2)),
            _M_CHAIR_BK, (sx * 0.30, 0.34, 0.02), parent=cg, ink=0.005, share='st_ca')
    if has_phone:
        # Audience arm/phone held up recording the keynote!
        pg = grp(f'st_ph_{idx}', (0.14 if idx % 2 == 0 else -0.14, 1.32, -0.05), (0.12, 0, 0), cg)
        obj(f'st_ph_b_{idx}', _st_sh('st_pb', lambda: g_rbox(0.14, 0.26, 0.024, 0.01, 2)),
            _M_DARKM, parent=pg, ink=0.004, share='st_pb')
        obj(f'st_ph_s_{idx}', _st_sh('st_ps', lambda: g_plane(0.115, 0.22)),
            _M_PHONE_SCR, (0, 0, 0.014), parent=pg, ink=0, share='st_ps', shadow=False)
        obj(f'st_ph_s2_{idx}', _st_sh('st_ps', lambda: g_plane(0.115, 0.22)),
            _M_PHONE_SCR, (0, 0, -0.014), (0, math.pi, 0), pg, ink=0, share='st_ps', shadow=False)
        _ST_PHONES.append((pg, idx))

# Row 1 at z=2.4 (y=0.0), Row 2 at z=3.6 (y=0.22)
_c_idx = 0
for cx in (-3.6, -2.7, -1.8, -0.9, 0.0, 0.9, 1.8, 2.7, 3.6):
    _build_chair(_G_ST, cx, 0.0, 2.4 + abs(cx) * 0.04, _c_idx, has_phone=(_c_idx in (1, 3, 5, 7)))
    _c_idx += 1
for cx in (-4.0, -3.1, -2.2, -1.3, -0.4, 0.5, 1.4, 2.3, 3.2, 4.1):
    _build_chair(_G_ST, cx, 0.22, 3.6 + abs(cx) * 0.04, _c_idx, has_phone=(_c_idx in (10, 12, 15, 17)))
    _c_idx += 1

# ---------------- Stage Point Lamps (5 lamps, <= 6 budget) ----------------
lamp(_G_ST,  0.0, 4.2,  0.4, energy=260, col=(1.00, 0.92, 0.72), r=0.8)  # Warm golden key over Jensen
lamp(_G_ST,  0.0, 2.4, -1.0, energy=180, col=(0.55, 1.00, 0.35), r=0.5)  # Bright Nvidia green chip hero glow
lamp(_G_ST, -3.8, 3.6, -1.2, energy=160, col=(0.35, 0.80, 1.00), r=0.7)  # Vibrant cyan-blue left rim
lamp(_G_ST,  3.8, 3.6, -1.2, energy=160, col=(0.35, 0.80, 1.00), r=0.7)  # Vibrant cyan-blue right rim
lamp(_G_ST,  0.0, 2.5,  3.0, energy=140, col=(0.65, 0.78, 1.00), r=0.9)  # Audience foreground fill

# ---------------- Per-Frame Deterministic Animation ----------------
def anim_stage(f):
    # Hero AI chip hovers and rotates smoothly
    bob = 0.075 * math.sin(f * 0.085)
    _ST_CHIP.location = (0.0, 1.85 + bob, -1.6)
    _ST_CHIP.rotation_euler = (0.38 + 0.07 * math.sin(f * 0.055), f * 0.032, 0.05 * math.cos(f * 0.06))
    _ST_ORBIT_G.location = (0.0, 1.85 + bob, -1.6)
    for rg, rot0, spd in _ST_RINGS:
        rg.rotation_euler = (rot0[0] + 0.12 * math.sin(f * 0.04), rot0[1] + f * spd, rot0[2] + f * spd * 0.6)
    # Overhead volumetric spotlights sweep gently across the theater
    for pivot, rx0, rz0, idx in _ST_CONES:
        pivot.rotation_euler = (rx0 + 0.08 * math.sin(f * 0.045 + idx * 1.1), 0.0, rz0 + 0.14 * math.sin(f * 0.035 + idx * 1.7))
    # Audience phones gently sway/bob as they record
    for pg, idx in _ST_PHONES:
        pg.location.y = 1.32 + 0.03 * math.sin(f * 0.11 + idx * 1.3)
        pg.rotation_euler.z = 0.08 * math.sin(f * 0.07 + idx * 2.1)
    # Twinkling AMB sparks orbiting around the hero AI chip!
    for i, sp in enumerate(AMB):
        o = sp['o']; o.hide_render = False
        ang = f * 0.04 + i * 0.45
        rad = 0.75 + 0.55 * ((i * 37 % 10) / 10.0)
        hy = 1.25 + ((f * 0.025 + i * 0.27) % 1.45)
        o.location = (rad * math.cos(ang), hy, -1.6 + rad * math.sin(ang) * 0.65)
        sc = 0.022 + 0.024 * (0.5 + 0.5 * math.sin(f * 0.22 + sp['k']))
        o.scale = (sc, sc, sc)

ANIM['stage'] = anim_stage

# Preview cameras (WORLD coords: add SET_X['stage'] = 400)
_SX6 = SET_X['stage']
PREVIEW_CAMS['stage'] = [
    # 0: Wide 9:16 keynote establishing shot (audience phones fg -> Jensen anchor -> Hero chip -> AI KEYNOTE screen -> truss)
    {'pos': [_SX6 + 0.4, 2.0, 5.4], 'look': [_SX6 + 0.0, 2.0, -1.8], 'fov': 48, 'pf': 18},
    # 1: Macro Hero AI Chip close-up (for the macro pull-back reveal!)
    {'pos': [_SX6 + 0.85, 2.25, 0.35], 'look': [_SX6 + 0.0, 1.85, -1.6], 'fov': 38, 'pf': 24},
    # 2: Side-angle speaker shot framing Jensen anchor & side stage
    {'pos': [_SX6 - 2.6, 1.85, 2.9], 'look': [_SX6 + 0.4, 1.65, -1.2], 'fov': 44, 'pf': 36},
]

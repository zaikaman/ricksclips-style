# Set 4: Wall Street / Nvidia Stock Trading Floor (Crash Fire Below $4T + Rocket +30% Through Ceiling!)
SET_X['trading'] = 240
_TG = grp('set_trading', (SET_X['trading'], 0, 0))
SETS['trading'] = _TG
SET_LOOK['trading'] = ('#9cd2f5', 0.9, 2.4, (0.98, 0.98, 1.0), {'sun_rot': (36, 0, -25), 'fill': 400, 'exposure': 0.48})

# Local materials
_T_STEEL = mat_toon('#46586e', 0.35, 0.6)
_T_STEEL_LT = mat_toon('#7d90a6', 0.32, 0.65)
_T_NAVY = mat_toon('#1c2a40', 0.42, 0.35)
_T_WALL = mat_toon('#dce4ee', 0.72, 0.12)
_T_DESK = mat_toon('#2f3948', 0.38, 0.45)
_T_DESK_TOP = mat_toon('#e8edf2', 0.42, 0.35)
_T_GOLD = mat_toon('#f2be32', 0.22, 0.85, '#ffcf48', 0.28)
_T_GOLD_DARK = mat_toon('#9c6e18', 0.3, 0.7)
_T_CHROME = mat_toon('#e6eef6', 0.14, 0.9)
_T_CHAIR = mat_toon('#263242', 0.55, 0.22)
_T_RED_EMIT = mat_emit('#ff2622', 4.2)
_T_GREEN_EMIT = mat_emit('#24ff62', 4.4)
_T_CYAN_EMIT = mat_emit('#2ce6ff', 3.4)
_T_FLAME_OUT = mat_emit('#ff5214', 4.0)
_T_FLAME_IN = mat_emit('#ffe238', 5.2)
_T_ALARM_ON = mat_emit('#ff1c1c', 5.5)
_T_ALARM_OFF = mat_toon('#781c1c', 0.25, 0.6)
_T_LIGHT_PNL = mat_emit('#f2f8ff', 2.4)
_T_SKY_WIN = mat_emit('#8fd2ff', 1.35)
_T_CEIL_GRID = mat_toon('#b5c0cc', 0.35, 0.55)
_T_HOLE_DARK = mat_toon('#121822', 0.9, 0.05)

def _t_mat_screen(name, emit_s=0.95):
    key = ('tscr', name, emit_s)
    if key in MATS: return MATS[key]
    p = os.path.join(DATA, 'tex', name + '.png')
    if not os.path.exists(p): return mat_toon('#1a2b44')
    m = bpy.data.materials.new('ts_' + name); m.use_nodes = True; nt = m.node_tree
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = img(p)
    b = nt.nodes['Principled BSDF']
    nt.links.new(t.outputs['Color'], b.inputs['Base Color'])
    nt.links.new(t.outputs['Color'], b.inputs['Emission Color'])
    b.inputs['Emission Strength'].default_value = emit_s
    b.inputs['Roughness'].default_value = 0.25
    MATS[key] = m
    return m

def _t_plane_uv(w, h, u0=0.0, u1=1.0, v0=0.0, v1=1.0):
    bm = bmesh.new()
    vs = [bm.verts.new(p) for p in [(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)]]
    f = bm.faces.new(vs); uv = bm.loops.layers.uv.new()
    for l, c in zip(f.loops, [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]): l[uv].uv = c
    return bm

def _t_sobj(name, key, bm_fn, mats, loc=(0, 0, 0), rot=(0, 0, 0), parent=_TG, ink=0.008, smooth=False, shadow=True):
    bm = None if key in MESHES else bm_fn()
    return obj(name, bm, mats, loc, rot, parent, ink=ink, share=key, smooth=smooth, shadow=shadow)

# ---- 1. FLOOR, WALLS, INDUSTRIAL COLUMNS & VISIBLE SUSPENDED CEILING GRID (w=13, d=11, h=5.5) ----
_TW, _TD, _TH = 13.0, 11.0, 5.5
obj('t_floor', g_plane(_TW, _TD), mat_tex('trading_floor', rep=(6, 5), rough=0.36), (0, 0, 0), (-P2, 0, 0), _TG, ink=0)
# Back wall & side walls
obj('t_wback', g_plane(_TW, _TH), _T_NAVY, (0, _TH / 2, -_TD / 2), (0, 0, 0), _TG, ink=0)
for sx, ry in ((-1, P2), (1, -P2)):
    wx = sx * (_TW / 2)
    obj(f't_wside_{sx}', g_plane(_TD, _TH), _T_WALL, (wx, _TH / 2, 0), (0, ry, 0), _TG, ink=0)
    # lower navy wainscot stripe + bright yellow Wall St accent rail
    obj(f't_wain_{sx}', g_box(0.08, 1.15, _TD), _T_NAVY, (wx - sx * 0.04, 0.58, 0), parent=_TG, ink=0.005)
    obj(f't_rail_{sx}', g_box(0.10, 0.08, _TD), _T_GOLD, (wx - sx * 0.05, 1.18, 0), parent=_TG, ink=0.004)
    # bright sunny clerestory windows along upper side walls
    for wz in (-2.4, 0.4, 3.0):
        obj(f't_cwin_{sx}_{wz}', g_plane(2.1, 1.15), _T_SKY_WIN, (wx - sx * 0.06, 3.65, wz), (0, ry, 0), _TG, ink=0, shadow=False)
        obj(f't_cwfr_{sx}_{wz}', g_box(0.10, 1.24, 2.20), _T_STEEL, (wx - sx * 0.04, 3.65, wz), parent=_TG, ink=0.005)

# Structural Wall Street Steel Columns
for sx in (-1, 1):
    for cz in (-4.4, -1.2, 2.4):
        _t_sobj(f't_col_{sx}_{cz}', 't_col', lambda: g_box(0.46, _TH, 0.46), _T_STEEL, (sx * 6.18, _TH / 2, cz), parent=_TG, ink=0.01)
        _t_sobj(f't_colb_{sx}_{cz}', 't_colb', lambda: g_box(0.58, 0.35, 0.58), _T_NAVY, (sx * 6.18, 0.18, cz), parent=_TG, ink=0.006)
    # Hero pillars flanking the giant stock chart wall (x=±4.35, z=-3.65)
    obj(f't_hpil_{sx}', g_box(0.52, _TH, 0.52), _T_STEEL, (sx * 4.35, _TH / 2, -3.65), parent=_TG, ink=0.012)
    obj(f't_hpb_{sx}', g_box(0.64, 0.45, 0.64), _T_NAVY, (sx * 4.35, 0.22, -3.65), parent=_TG, ink=0.008)
    obj(f't_hpband_{sx}', g_box(0.56, 0.12, 0.56), _T_GOLD, (sx * 4.35, 1.25, -3.65), parent=_TG, ink=0.004)

# Flashing RED ALARM BEACONS on the hero pillars (x=±4.35, y=4.15, z=-3.32)
_T_ALARMS_ON = []
_T_ALARMS_OFF = []
_T_ALARM_SPIN = []
for sx in (-1, 1):
    ag = grp(f't_alarm_{sx}', (sx * 4.35, 4.18, -3.30), parent=_TG)
    obj(f'ta_base_{sx}', g_cyl(0.11, 0.14, 0.10, 14), _T_NAVY, (0, -0.05, 0), parent=ag, ink=0.005)
    off_d = obj(f'ta_off_{sx}', g_cyl(0.08, 0.10, 0.22, 14), _T_ALARM_OFF, (0, 0.11, 0), parent=ag, ink=0.004)
    on_d = obj(f'ta_on_{sx}', g_cyl(0.09, 0.11, 0.24, 14), _T_ALARM_ON, (0, 0.12, 0), parent=ag, ink=0.004, shadow=False)
    sp_g = grp(f'ta_sp_{sx}', (0, 0.12, 0), parent=ag)
    obj(f'ta_bar_{sx}', g_box(0.85, 0.08, 0.08), _T_ALARM_ON, (0, 0, 0), parent=sp_g, ink=0, shadow=False)
    _T_ALARMS_OFF.append(off_d); _T_ALARMS_ON.append(on_d); _T_ALARM_SPIN.append(sp_g)

# Wrap-around SCROLLING LED TICKER BAND on side walls + upper back corners (y=4.80)
_T_TICK_M = _t_mat_screen('trading_ticker', 1.25)
_T_TICKERS = []
# Left & right side wall recessed ticker housings + sliding LED strips
for sx, ry in ((-1, P2), (1, -P2)):
    wx = sx * (_TW / 2 - 0.14)
    obj(f't_tkh_{sx}', g_box(0.18, 0.56, _TD - 0.6), _T_NAVY, (wx + sx * 0.04, 4.78, 0), parent=_TG, ink=0.007)
    # 2 adjacent strips sliding continuously along Z
    for ti in range(2):
        o = obj(f't_tks_{sx}_{ti}', g_plane(10.0, 0.44), _T_TICK_M, (wx - sx * 0.07, 4.78, -5.0 + ti * 10.0), (0, ry, 0), _TG, ink=0, shadow=False)
        _T_TICKERS.append((o, 'z', sx, ti))
# Back wall upper ticker strip flanking header
obj('t_tkhb', g_box(_TW - 0.6, 0.46, 0.16), _T_NAVY, (0, 5.05, -_TD / 2 + 0.12), parent=_TG, ink=0.006)
for ti in range(2):
    o = obj(f't_tksb_{ti}', g_plane(11.0, 0.36), _T_TICK_M, (-5.5 + ti * 11.0, 5.05, -_TD / 2 + 0.22), (0, 0, 0), _TG, ink=0, shadow=False)
    _T_TICKERS.append((o, 'x', 1, ti))

# VISIBLE SUSPENDED CEILING GRID TILES (NEVER named NOCEIL!) at y=5.32
_T_CEIL_M = mat_tex('trading_ceil_tile', rough=0.68)
# Upper roof dark cavity plane (visible when ceiling tiles explode!) — shadow=False so sunlight illuminates floor!
obj('t_roof_cavity', g_plane(_TW, _TD), _T_HOLE_DARK, (0, 5.95, 0), (P2, 0, 0), _TG, ink=0, shadow=False)
# Outer T-bar grid beams
for gx in (-5.0, -3.0, -1.5, 0.0, 1.5, 3.0, 5.0):
    obj(f't_cgrid_x_{gx}', g_box(0.07, 0.06, _TD), _T_CEIL_GRID, (gx, 5.30, 0), parent=_TG, ink=0.003, shadow=False)
for gz in (-4.5, -3.0, -1.5, 0.0, 1.5, 3.0, 4.5):
    obj(f't_cgrid_z_{gz}', g_box(_TW, 0.06, 0.07), _T_CEIL_GRID, (0, 5.30, gz), parent=_TG, ink=0.003, shadow=False)

# Static outer ceiling tiles & recessed LED light panels (leaving blast zone x=-1.5..+1.5, z=-4.5..-1.5 for breakable tiles!)
_T_STATIC_TILES = []
for ix, cx in enumerate([-5.75, -4.0, -2.25, -0.75, 0.75, 2.25, 4.0, 5.75]):
    tw = 1.45 if abs(cx) < 3.0 else 1.7
    for iz, cz in enumerate([-3.75, -2.25, -0.75, 0.75, 2.25, 3.75]):
        # Skip the center rocket-blast zone: x in [-1.5..+1.5], z in [-4.5..-1.5]
        if abs(cx) < 1.55 and (-4.55 < cz < -1.45):
            continue
        is_light = (ix in (1, 6) and iz in (1, 3)) or (ix in (3, 4) and iz == 4)
        mt = _T_LIGHT_PNL if is_light else _T_CEIL_M
        _t_sobj(f't_ct_{ix}_{iz}', 't_ct_slab' if not is_light else 't_ct_lt', lambda: g_box(1.42, 0.05, 1.42), mt,
                (cx, 5.34, cz), parent=_TG, ink=0.004, shadow=False)

# 8 HERO BREAKABLE 3D CEILING TILE SLABS over center rocket blast zone (x=-1.5..+1.5, z=-4.2..-1.6, y=5.34)
# Divided into 8 chunky 3D slabs that sit seamlessly flush before rocket, then EXPLODE UPWARD & tumble on ev('rocket')!
_T_BLAST_TILES = []
_BLAST_SPECS = [
    (-1.12, -3.75, -1.9, 1.7, 1.2, 2.5, -1.8),
    (-0.38, -3.75, -0.7, 2.5, 1.6, -3.1, 2.2),
    (0.38,  -3.75,  0.8, 2.8, 1.4, 3.4, -2.6),
    (1.12,  -3.75,  2.1, 1.9, 1.1, -2.2, 2.9),
    (-1.12, -2.45, -2.2, 1.5, 2.3, 2.8, 1.7),
    (-0.38, -2.45, -0.9, 2.3, 2.7, -3.5, -2.1),
    (0.38,  -2.45,  0.9, 2.6, 2.5, 2.9, 2.4),
    (1.12,  -2.45,  2.0, 1.8, 2.2, -2.6, -2.8),
]
for bi, (bx, bz, vx, vy, vz, rx, rz) in enumerate(_BLAST_SPECS):
    o = obj(f't_btile_{bi}', g_rbox(0.72, 0.08, 1.26, 0.015, 2), _T_CEIL_M, (bx, 5.34, bz), parent=_TG, ink=0.006, shadow=False)
    _T_BLAST_TILES.append({'o': o, 'x0': bx, 'y0': 5.34, 'z0': bz, 'vx': vx, 'vy': vy, 'vz': vz, 'rx': rx, 'rz': rz})

# Jagged blast rim around ceiling hole (revealed on ev('rocket')!)
_T_HOLE_RIM = grp('t_hole_rim', (0.25, 5.26, -3.15), parent=_TG)
for hi in range(8):
    a = hi / 8.0 * 6.283
    obj(f't_hrim_{hi}', g_rbox(0.65, 0.14, 0.22, 0.02, 2), _T_STEEL, (math.cos(a) * 1.15, 0, math.sin(a) * 0.95), (0.2, -a + P2, 0.15), _T_HOLE_RIM, ink=0.006, shadow=False)

# ---- 2. HERO 3D STOCK CHART WALL (x=0, y=0.8..4.6, z=-3.8, width=7.6m) ----
_CHART_Z = -3.8
# Console base + heavy metallic display frame
obj('t_ch_base', g_rbox(8.1, 0.82, 0.65, 0.04, 2), _T_NAVY, (0, 0.41, _CHART_Z + 0.12), parent=_TG, ink=0.012)
obj('t_ch_toptrim', g_box(8.15, 0.08, 0.70), _T_STEEL_LT, (0, 0.82, _CHART_Z + 0.12), parent=_TG, ink=0.005)
# Blinking console LEDs along base
for li in range(10):
    lcol = _T_GREEN_EMIT if li % 3 == 0 else (_T_CYAN_EMIT if li % 3 == 1 else _T_GOLD)
    _t_sobj(f't_cled_{li}', f't_cled_{li % 3}', lambda: g_box(0.28, 0.08, 0.04), lcol, (-3.15 + li * 0.70, 0.52, _CHART_Z + 0.46), parent=_TG, ink=0, shadow=False)

obj('t_ch_frame', g_rbox(8.0, 4.05, 0.26, 0.05, 2), _T_STEEL, (0, 2.82, _CHART_Z - 0.04), parent=_TG, ink=0.014)
# Glowing digital grid background (`trading_grid`)
obj('t_ch_grid', g_plane(7.55, 3.35), _t_mat_screen('trading_grid', 0.75), (0, 2.52, _CHART_Z + 0.11), (0, 0, 0), _TG, ink=0, shadow=False)
# Glowing LED Header (`trading_header`: NVDA MARKET CAP)
obj('t_ch_hdr_fr', g_box(7.72, 0.64, 0.14), _T_NAVY, (0, 4.50, _CHART_Z + 0.08), parent=_TG, ink=0.008)
obj('t_ch_hdr', g_plane(7.52, 0.54), _t_mat_screen('trading_header', 1.15), (0, 4.50, _CHART_Z + 0.16), (0, 0, 0), _TG, ink=0, shadow=False)

# ---- 3. GLOWING 3D HORIZONTAL GOLD GIRDER BEAM "$4 TRILLION" (2 articulated halves that SNAP on crash!) ----
_T_4T_M = _t_mat_screen('trading_4t', 0.65)
_T_BEAM_L = grp('t_beam_l', (-3.72, 2.30, _CHART_Z + 0.24), parent=_TG)
obj('tb_l_body', g_rbox(3.72, 0.34, 0.18, 0.02, 2), _T_GOLD, (1.86, 0, 0), parent=_T_BEAM_L, ink=0.008)
obj('tb_l_fl1', g_box(3.74, 0.06, 0.26), _T_GOLD_DARK, (1.86, 0.18, 0), parent=_T_BEAM_L, ink=0.004)
obj('tb_l_fl2', g_box(3.74, 0.06, 0.26), _T_GOLD_DARK, (1.86, -0.18, 0), parent=_T_BEAM_L, ink=0.004)
obj('tb_l_lbl', _t_plane_uv(3.70, 0.30, 0.0, 0.5, 0.0, 1.0), _T_4T_M, (1.86, 0, 0.10), (0, 0, 0), _T_BEAM_L, ink=0, shadow=False)

_T_BEAM_R = grp('t_beam_r', (3.72, 2.30, _CHART_Z + 0.24), parent=_TG)
obj('tb_r_body', g_rbox(3.72, 0.34, 0.18, 0.02, 2), _T_GOLD, (-1.86, 0, 0), parent=_T_BEAM_R, ink=0.008)
obj('tb_r_fl1', g_box(3.74, 0.06, 0.26), _T_GOLD_DARK, (-1.86, 0.18, 0), parent=_T_BEAM_R, ink=0.004)
obj('tb_r_fl2', g_box(3.74, 0.06, 0.26), _T_GOLD_DARK, (-1.86, -0.18, 0), parent=_T_BEAM_R, ink=0.004)
obj('tb_r_lbl', _t_plane_uv(3.70, 0.30, 0.5, 1.0, 0.0, 1.0), _T_4T_M, (-1.86, 0, 0.10), (0, 0, 0), _T_BEAM_R, ink=0, shadow=False)

# ---- 4. THICK 3D SEGMENTED STOCK CHART LINES (Normal, Crash+Flames, Rocket+30%) ----
def _build_chart_line(parent, name, pts, mat, r=0.105, arrow=True):
    for i in range(len(pts) - 1):
        p0, p1 = Vector(pts[i]), Vector(pts[i + 1])
        dv = p1 - p0; ln = dv.length; mid = (p0 + p1) * 0.5
        ang = math.atan2(dv.x, dv.y)
        obj(f'{name}_s{i}', g_cyl(r, r, ln, 14), mat, tuple(mid), (0, 0, -ang), parent, ink=0.008, shadow=False)
        obj(f'{name}_j{i}', g_sphere(r * 1.12, 12, 8), mat, tuple(p0), parent=parent, ink=0.006, smooth=True, shadow=False)
    if arrow:
        p0, p1 = Vector(pts[-2]), Vector(pts[-1])
        dv = (p1 - p0).normalized(); ang = math.atan2(dv.x, dv.y)
        obj(f'{name}_arr', g_cone(r * 2.55, r * 4.4, 14), mat, tuple(p1 + dv * (r * 1.2)), (0, 0, -ang), parent, ink=0.010, shadow=False)

_LZ = _CHART_Z + 0.36

# State A: Normal pre-crash live chart line (calmly above $4T)
_T_NORM_G = grp('t_chart_norm', (0, 0, 0), parent=_TG)
_NORM_PTS = [(-3.4, 2.75, _LZ), (-2.1, 3.05, _LZ), (-0.9, 2.92, _LZ), (0.4, 3.32, _LZ), (1.7, 3.18, _LZ), (2.95, 3.52, _LZ)]
_build_chart_line(_T_NORM_G, 'tn', _NORM_PTS, _T_CYAN_EMIT, r=0.095, arrow=True)
_T_NORM_DOT = obj('tn_pulse', g_sphere(0.16, 12, 10), _T_GREEN_EMIT, (3.15, 3.58, _LZ + 0.04), parent=_T_NORM_G, ink=0.005, smooth=True, shadow=False)

# State B: CRASH RED LINE plunging through $4T girder + 14 Multi-Layered Animated 3D Flames!
_T_CRASH_G = grp('t_chart_crash', (0, 0, 0), parent=_TG)
_CRASH_PTS = [(-3.4, 3.55, _LZ), (-2.2, 3.38, _LZ), (-1.1, 3.52, _LZ), (-0.25, 2.95, _LZ), (0.35, 2.12, _LZ), (1.35, 1.55, _LZ), (2.75, 1.10, _LZ)]
_build_chart_line(_T_CRASH_G, 'tc', _CRASH_PTS, _T_RED_EMIT, r=0.115, arrow=True)

_T_FLAMES = []
_FLAME_SPOTS = [
    (-0.55, 3.05), (-0.25, 2.82), (0.05, 2.48), (0.35, 2.15), (0.65, 1.92), (0.95, 1.72), (1.28, 1.55),
    (1.60, 1.44), (1.92, 1.32), (2.24, 1.22), (2.55, 1.15), (2.82, 1.08), (0.18, 2.30), (1.45, 1.48),
]
for fi, (fx, fy) in enumerate(_FLAME_SPOTS):
    fg = grp(f't_flm_{fi}', (fx, fy + 0.06, _LZ + 0.08 + (fi % 2) * 0.05), parent=_T_CRASH_G)
    h_out = 0.48 + (fi * 37 % 10) * 0.045
    r_out = 0.14 + (fi % 3) * 0.025
    _t_sobj(f't_fo_{fi}', 't_flm_out', lambda: g_cone(0.16, 0.62, 10), _T_FLAME_OUT, (0, 0.26, 0), parent=fg, ink=0.005, shadow=False).scale = (r_out / 0.16, h_out / 0.62, r_out / 0.16)
    _t_sobj(f't_fi_{fi}', 't_flm_in', lambda: g_cone(0.095, 0.38, 10), _T_FLAME_IN, (0, 0.17, 0.03), parent=fg, ink=0, shadow=False).scale = (r_out / 0.16, h_out / 0.62, r_out / 0.16)
    _T_FLAMES.append((fg, fx, fy, h_out, fi))

# State C: ROCKET NEON GREEN LINE punching straight up through the 3D ceiling tiles + Giant "+30%" Badge!
_T_ROCKET_G = grp('t_chart_rocket', (0, 0, 0), parent=_TG)
# Left lead-in segments into the launch point (0.15, 1.35)
_ROCKET_BASE = [(-3.4, 3.05, _LZ), (-2.1, 2.55, _LZ), (-0.95, 1.85, _LZ), (0.15, 1.35, _LZ)]
_build_chart_line(_T_ROCKET_G, 'trb', _ROCKET_BASE, _T_GREEN_EMIT, r=0.11, arrow=False)
# Dynamic vertical rocket beam (scales up smoothly from (0.15, 1.35) straight through ceiling y=5.32 to y=6.7!)
_T_ROCKET_SHAFT = grp('t_rocket_shaft', (0.15, 1.35, _LZ + 0.02), (0, 0, -0.05), _T_ROCKET_G)
obj('tr_beam', g_cyl(0.145, 0.135, 5.2, 16), _T_GREEN_EMIT, (0, 2.6, 0), parent=_T_ROCKET_SHAFT, ink=0.011, shadow=False)
obj('tr_tip', g_cone(0.38, 0.72, 14), _T_GREEN_EMIT, (0, 5.45, 0), parent=_T_ROCKET_SHAFT, ink=0.012, shadow=False)
# Giant Glowing 3D "+30%" Badge popping next to the rocket beam!
_T_PLUS30 = grp('t_plus30', (-1.75, 3.65, _LZ + 0.25), (0, 0.08, 0.06), _T_ROCKET_G)
obj('tp30_p', g_plane(2.45, 1.24), text_mat_alpha('trading_plus30'), (0, 0, 0.04), (0, 0, 0), _T_PLUS30, ink=0, shadow=False)
obj('tp30_glow', g_cyl(0.62, 0.62, 0.06, 20), _T_GREEN_EMIT, (0, 0, -0.04), (P2, 0, 0), _T_PLUS30, ink=0, shadow=False)

# ---- 5. FOUR MULTI-MONITOR TRADING DESKS (z=-0.8 & z=1.8) + SWIVEL CHAIRS + CLUTTER ----
_T_SCR_MATS = [_t_mat_screen('trading_screen_1', 1.15), _t_mat_screen('trading_screen_2', 1.15), _t_mat_screen('trading_screen_3', 1.15)]
_T_PHONE_LEDS = []

def _make_trading_desk(idx, loc, ry):
    dg = grp(f't_desk_{idx}', loc, (0, ry, 0), _TG)
    # Sleek steel & light laminate workstation (w=1.85, d=0.92, h=0.76)
    obj(f'td_top_{idx}', g_rbox(1.88, 0.06, 0.92, 0.02, 2), _T_DESK_TOP, (0, 0.75, 0), parent=dg, ink=0.008)
    obj(f'td_mod_{idx}', g_box(1.72, 0.44, 0.05), _T_NAVY, (0, 0.50, -0.36), parent=dg, ink=0.005)
    for sx in (-0.84, 0.84):
        _t_sobj(f'td_leg_{idx}_{sx}', 'td_leg', lambda: g_box(0.08, 0.74, 0.78), _T_STEEL, (sx, 0.37, 0), parent=dg, ink=0.005)
    # 3 curved/angled multi-monitors on steel stands!
    for mi, (mx, mz, mry) in enumerate([(-0.56, -0.22, 0.28), (0.0, -0.28, 0.0), (0.56, -0.22, -0.28)]):
        mg = grp(f'td_m_{idx}_{mi}', (mx, 0.78, mz), (0, mry, 0), dg)
        _t_sobj(f'td_ms_{idx}_{mi}', 'td_mstand', lambda: g_box(0.06, 0.24, 0.05), _T_DESK, (0, 0.12, -0.03), parent=mg, ink=0.003)
        _t_sobj(f'td_mb_{idx}_{mi}', 'td_mbase', lambda: g_box(0.22, 0.025, 0.16), _T_DESK, (0, 0.015, 0), parent=mg, ink=0.002)
        _t_sobj(f'td_mf_{idx}_{mi}', 'td_mframe', lambda: g_rbox(0.54, 0.35, 0.04, 0.015, 2), _T_DESK, (0, 0.36, 0), parent=mg, ink=0.005)
        obj(f'td_msc_{idx}_{mi}', g_plane(0.49, 0.30), _T_SCR_MATS[(idx + mi) % 3], (0, 0.36, 0.025), (0, 0, 0), mg, ink=0, shadow=False)
    # Keyboard & mouse
    _t_sobj(f'td_kb_{idx}', 'td_kb', lambda: g_box(0.44, 0.02, 0.15), _T_DESK, (0, 0.79, 0.14), parent=dg, ink=0.003)
    _t_sobj(f'td_ms_{idx}', 'td_mouse', lambda: g_rbox(0.07, 0.025, 0.11, 0.01, 2), _T_DESK, (0.31, 0.79, 0.14), parent=dg, ink=0.002)
    # Ringing Office Desk Phone with blinking LED
    pg = grp(f'td_ph_{idx}', (-0.68, 0.78, 0.18), (0, 0.25, 0), dg)
    _t_sobj(f'td_phb_{idx}', 'td_phb', lambda: g_rbox(0.22, 0.07, 0.20, 0.015, 2), _T_DESK, (0, 0.035, 0), parent=pg, ink=0.004)
    _t_sobj(f'td_phh_{idx}', 'td_phh', lambda: g_rbox(0.06, 0.05, 0.22, 0.015, 2), mat_toon('#d83232'), (-0.07, 0.08, 0), parent=pg, ink=0.003)
    led = obj(f'td_phl_{idx}', g_sphere(0.02, 8, 6), _T_GREEN_EMIT, (0.06, 0.08, 0.05), parent=pg, ink=0, shadow=False)
    _T_PHONE_LEDS.append((led, pg, idx))
    # Coffee mug + stack of yellow/red trading folders
    mug_cols = ['#e84a3c', '#38a8e8', '#f0b832', '#3cc468']
    _t_sobj(f'td_mug_{idx}', 'td_mug', lambda: g_cyl(0.045, 0.04, 0.11, 12), mat_toon(mug_cols[idx % 4]), (0.64, 0.835, 0.20), parent=dg, ink=0.003)
    for fi in range(3):
        _t_sobj(f'td_fl_{idx}_{fi}', 'td_fld', lambda: g_box(0.28, 0.02, 0.22), mat_toon('#f4d862' if fi % 2 == 0 else '#e85a4a'), (0.66, 0.79 + fi * 0.022, -0.02), (0, fi * 0.12, 0), dg, ink=0.002)
    # Ergonomic Rolling Swivel Chair tucked cleanly at the desk
    cg = grp(f'td_ch_{idx}', (0.05, 0, 0.62), (0, math.pi + (0.25 if idx % 2 else -0.25), 0), dg)
    _t_sobj(f'td_cst_{idx}', 'td_cst', lambda: g_cyl(0.03, 0.035, 0.34, 8), _T_CHROME, (0, 0.20, 0), parent=cg, ink=0.003)
    _t_sobj(f'td_cb_{idx}', 'td_cb', lambda: g_cyl(0.24, 0.24, 0.04, 12), _T_DESK, (0, 0.05, 0), parent=cg, ink=0.003)
    _t_sobj(f'td_cs_{idx}', 'td_cs', lambda: g_rbox(0.48, 0.08, 0.46, 0.03, 2), _T_CHAIR, (0, 0.42, 0), parent=cg, ink=0.005)
    _t_sobj(f'td_cbk_{idx}', 'td_cbk', lambda: g_rbox(0.46, 0.56, 0.08, 0.03, 2), _T_CHAIR, (0, 0.72, -0.20), (-0.08, 0, 0), cg, ink=0.006)
    # Overflowing trash bin beside desk
    _t_sobj(f'td_bin_{idx}', 'td_bin', lambda: g_cyl(0.16, 0.12, 0.36, 12), _T_STEEL_LT, (1.12, 0.18, 0.15), parent=dg, ink=0.005)
    _t_sobj(f'td_crp_{idx}', 'td_crp', lambda: g_sphere(0.075, 8, 6), mat_toon('#fff8dc'), (1.12, 0.38, 0.15), parent=dg, ink=0.003)

# 4 Desks at z=-0.8 and z=1.8 — keeping all 4 trader anchors wide open!
_make_trading_desk(0, (-4.2, 0, -0.8), 0.36)
_make_trading_desk(1, (4.2, 0, -0.8), -0.36)
_make_trading_desk(2, (-3.45, 0, 1.8), 0.48)
_make_trading_desk(3, (3.45, 0, 1.8), -0.48)

# Side wall props: water cooler, red fire extinguisher, potted corner plants
# Water cooler on left wall
_T_COOL = grp('t_cooler', (-5.75, 0, -2.5), (0, P2, 0), _TG)
obj('tc_cab', g_rbox(0.44, 0.92, 0.44, 0.03, 2), mat_toon('#f2f5f8'), (0, 0.46, 0), parent=_T_COOL, ink=0.007)
obj('tc_jug', g_cyl(0.16, 0.16, 0.44, 14), mat_toon('#62c4f8', 0.15, 0.7, '#62c4f8', 0.18), (0, 1.14, 0), parent=_T_COOL, ink=0.006)
# Red fire extinguisher on right wall pillar
obj('t_fext', g_cyl(0.085, 0.085, 0.48, 14), mat_toon('#e62424', 0.25, 0.7), (5.82, 1.25, -1.2), parent=_TG, ink=0.005)
obj('t_fext_n', g_cyl(0.03, 0.05, 0.12, 10), _T_DESK, (5.82, 1.54, -1.2), parent=_TG, ink=0.003)

# 22 Scattered Paper Order Slips on the floor (y=0.012, clear walkable height, flutter in chaos!)
_T_PAPER_M = text_mat('trading_paper')
_T_PAPERS = []
_TR = random.Random(44)
for pi in range(22):
    px = (_TR.random() - 0.5) * 9.8
    pz = -2.6 + _TR.random() * 5.8
    pry = _TR.random() * 6.283
    po = _t_sobj(f't_pap_{pi}', 't_paper', lambda: g_plane(0.24, 0.18), _T_PAPER_M, (px, 0.012 + (pi % 3) * 0.002, pz), (-P2, pry, 0), _TG, ink=0, shadow=False)
    _T_PAPERS.append((po, px, pz, pry, pi))

# ---- 6. BRIGHT TRADING FLOOR LIGHTING (<= 6 point lamps) ----
lamp(_TG, 0.0, 4.4, -1.6, 220, (0.96, 0.98, 1.0), 0.9)
lamp(_TG, -3.8, 4.0, 0.4, 150, (0.95, 0.97, 1.0), 0.8)
lamp(_TG, 3.8, 4.0, 0.4, 150, (0.95, 0.97, 1.0), 0.8)
lamp(_TG, 0.0, 2.4, -2.5, 110, (1.0, 0.94, 0.84), 0.7)
lamp(_TG, 0.0, 3.8, 2.8, 140, (0.94, 0.97, 1.0), 0.85)

# ---- 7. DETERMINISTIC ANIMATION (Continuous ticker + Crash Fire + Rocket Ceiling Blast!) ----
def anim_trading(f):
    # Continuous Layer F motion: scrolling Wall Street LED ticker bands!
    for o, axis, sx, ti in _T_TICKERS:
        if axis == 'z':
            z = (((f * 0.09 + ti * 10.0) % 20.0) - 10.0) * (-sx)
            o.location = (o.location.x, 4.78, z)
        else:
            x = (((f * 0.09 + ti * 11.0) % 22.0) - 11.0)
            o.location = (x, 5.05, o.location.z)

    # Ringing desk phone LED blink / rattle
    for led, pg, idx in _T_PHONE_LEDS:
        on = ((f + idx * 7) % 16) < 8
        led.scale = (1.3, 1.3, 1.3) if on else (0.5, 0.5, 0.5)

    is_rocket = since(f, 'rocket') >= 0
    is_crash = (since(f, 'crash') >= 0) and (not is_rocket)
    is_norm = (not is_crash) and (not is_rocket)

    show(_T_NORM_G, is_norm)
    show(_T_CRASH_G, is_crash)
    show(_T_ROCKET_G, is_rocket)
    show(_T_HOLE_RIM, is_rocket and prog(f, 'rocket', 22) > 0.30)

    # Alarm beacons (blazing red spinning strobes during Crash!)
    for i in range(2):
        _T_ALARMS_OFF[i].hide_render = is_crash
        _T_ALARMS_ON[i].hide_render = not is_crash
        show(_T_ALARM_SPIN[i], is_crash)
        if is_crash:
            cf = since(f, 'crash')
            _T_ALARM_SPIN[i].rotation_euler = (0, cf * 0.45 + i * 1.57, 0)
            s = 0.85 + abs(math.sin(cf * 0.6 + i)) * 0.35
            _T_ALARMS_ON[i].scale = (s, s, s)

    # State A: Normal subtle live pulse
    if is_norm:
        _T_BEAM_L.rotation_euler = (0, 0, 0); _T_BEAM_L.location = (-3.72, 2.30, _CHART_Z + 0.24)
        _T_BEAM_R.rotation_euler = (0, 0, 0); _T_BEAM_R.location = (3.72, 2.30, _CHART_Z + 0.24)
        ps = 0.9 + math.sin(f * 0.22) * 0.22
        _T_NORM_DOT.scale = (ps, ps, ps)
        for bt in _T_BLAST_TILES:
            bt['o'].location = (bt['x0'], bt['y0'], bt['z0']); bt['o'].rotation_euler = (0, 0, 0)

    # State B: CRASH — $4 TRILLION beam snaps in two tilted halves, 14 3D flames roar, smoke rises!
    if is_crash:
        cf = since(f, 'crash')
        snap = smooth01(prog(f, 'crash', 8))
        _T_BEAM_L.rotation_euler = (0, 0, -0.24 * snap)
        _T_BEAM_L.location = (-3.72, 2.30 - 0.08 * snap, _CHART_Z + 0.24)
        _T_BEAM_R.rotation_euler = (0, 0, 0.27 * snap)
        _T_BEAM_R.location = (3.72, 2.30 - 0.10 * snap, _CHART_Z + 0.24)
        # Reset ceiling tiles intact
        for bt in _T_BLAST_TILES:
            bt['o'].location = (bt['x0'], bt['y0'], bt['z0']); bt['o'].rotation_euler = (0, 0, 0)
        # 14 Animated 3D flickering flames along the crashing chart line!
        for fg, fx, fy, h_out, fi in _T_FLAMES:
            flick = 0.78 + abs(math.sin(cf * 0.55 + fi * 1.37)) * 0.55 + math.sin(cf * 1.15 + fi * 2.1) * 0.14
            sway = math.sin(cf * 0.42 + fi * 0.95) * 0.22
            fg.scale = (0.9 + abs(math.cos(cf * 0.5 + fi)) * 0.25, flick, 0.95)
            fg.rotation_euler = (0, cf * 0.12 + fi, sway)
        # Rising 3D smoke puffs (PUFFS[:12]) from burning chart line
        for i, pf in enumerate(PUFFS[:12]):
            o = pf['o']; r = pf['r']; o.hide_render = False
            p = ((cf * (0.032 + r[0] * 0.014) + r[1]) % 1.0)
            sx = -0.3 + (i / 11.0) * 3.1 + math.sin(cf * 0.1 + i) * 0.18
            sy = 1.45 + (1.0 - i / 11.0) * 1.35 + p * 2.45
            o.location = (sx, sy, _LZ + 0.16 + p * 0.25)
            sc = 0.16 + p * 0.46
            o.scale = (sc, sc * 0.9, sc)
            set_alpha(pf['m'], 0.58 * math.sin(p * math.pi))
        # Subtle jitter on floor papers from alarm panic
        for po, px, pz, pry, pi in _T_PAPERS:
            po.location = (px, 0.014 + abs(math.sin(cf * 0.2 + pi)) * 0.015, pz)

    # State C: ROCKET — neon green shoots straight through ceiling tiles, tiles explode, bills/coins rain, +30% pops!
    if is_rocket:
        rf = since(f, 'rocket')
        rt = prog(f, 'rocket', 22)
        # Broken $4T girder stays dramatically blasted open!
        _T_BEAM_L.rotation_euler = (0, 0, -0.34); _T_BEAM_L.location = (-3.72, 2.25, _CHART_Z + 0.24)
        _T_BEAM_R.rotation_euler = (0, 0, 0.36); _T_BEAM_R.location = (3.72, 2.25, _CHART_Z + 0.24)
        # Rocket shaft launches violently upward (punches ceiling at rt ≈ 0.36!)
        launch = smooth01(clamp01(rt / 0.60))
        overshoot = 1.0 + math.sin(clamp01((rt - 0.5) / 0.5) * math.pi) * 0.08 if rt > 0.5 else 1.0
        sy = max(0.06, launch * overshoot)
        _T_ROCKET_SHAFT.scale = (1.0, sy, 1.0)
        # Giant "+30%" badge pops in with elastic bounce after ceiling punch!
        bt = clamp01((rf - 6) / 10.0)
        bs = smooth01(bt) * (1.0 + math.sin(bt * math.pi * 2.0) * (1.0 - bt) * 0.25) if bt > 0 else 0.001
        _T_PLUS30.scale = (bs, bs, bs)
        _T_PLUS30.location = (-1.75, 3.65 + math.sin(rf * 0.16) * 0.07, _LZ + 0.25)
        # 8 Ceiling Tiles EXPLODE UPWARD then tumble/spin down!
        et = max(0.0, (rf - 7) / 14.0)
        for bt_i in _T_BLAST_TILES:
            o = bt_i['o']
            if et <= 0.0:
                o.location = (bt_i['x0'], bt_i['y0'], bt_i['z0']); o.rotation_euler = (0, 0, 0)
            else:
                # Parabolic blast arc: pops UP first, then tumbles down toward floor (clamped above y=0.06)
                nx = bt_i['x0'] + bt_i['vx'] * et * 0.95
                ny = max(0.08, bt_i['y0'] + bt_i['vy'] * et * 1.15 - 2.35 * et * et)
                nz = bt_i['z0'] + bt_i['vz'] * et * 0.85
                o.location = (nx, ny, nz)
                o.rotation_euler = (bt_i['rx'] * et, et * 1.4, bt_i['rz'] * et)
        # Ceiling dust puffs billowing out of blast hole!
        for i, pf in enumerate(PUFFS[:14]):
            o = pf['o']; r = pf['r']; o.hide_render = False
            if rf >= 7:
                p = ((rf - 7) * (0.038 + r[0] * 0.015) + r[1]) % 1.0
                a = i / 14.0 * 6.283
                rad = 0.35 + p * 1.75
                o.location = (0.25 + math.cos(a) * rad, 5.15 - p * 0.95 + math.sin(p * math.pi) * 0.45, -3.1 + math.sin(a) * rad * 0.7)
                sc = 0.24 + p * 0.55
                o.scale = (sc, sc * 0.85, sc)
                set_alpha(pf['m'], 0.65 * (1.0 - p))
            else:
                o.hide_render = True
        # Celebratory Sparks around ceiling punch & +30% badge!
        for i, sp in enumerate(AMB):
            o = sp['o']; o.hide_render = False
            a = rf * 0.14 + i * (6.283 / len(AMB))
            rad = 0.7 + ((rf * 0.06 + i * 0.19) % 1.8)
            o.location = (0.25 + math.cos(a) * rad, 4.9 - ((rf * 0.05 + i * 0.25) % 2.4), -3.1 + math.sin(a) * rad * 0.6)
            ss = 0.06 + abs(math.sin(rf * 0.35 + i)) * 0.05
            o.scale = (ss, ss, ss); o.rotation_euler = (rf * 0.2, a, 0)
        # Raining 3D Dollar Bills + Gold Coins from the ceiling blast!
        for i, b in enumerate(BILLS):
            o = b['o']; r = b['r']; o.hide_render = False
            p = ((rf * (0.018 + r[0] * 0.01) + r[1]) % 1.0)
            o.location = ((r[2] - 0.5) * 6.8 + math.sin(rf * 0.14 + i) * 0.45, 5.2 - p * 4.7, -3.2 + r[3] * 4.4)
            o.rotation_euler = (math.sin(rf * 0.18 + i) * 0.9, rf * 0.12 + i, math.cos(rf * 0.15 + i) * 0.7)
            o.scale = (1.45, 1.45, 1.45)
        for i, c in enumerate(COINS[:42]):
            o = c['o']; r = c['r']; o.hide_render = False
            p = ((rf * (0.022 + r[0] * 0.014) + r[1]) % 1.0)
            o.location = ((r[2] - 0.5) * 7.2, 5.25 - p * 4.95, -3.3 + r[3] * 4.6)
            o.rotation_euler = (rf * 0.22 + r[0] * 6, rf * 0.18 + r[1] * 6, r[2] * 6)
            o.scale = (1.2, 1.2, 1.2)
        # Floor order slips swirl slightly from ceiling blast updraft
        for po, px, pz, pry, pi in _T_PAPERS:
            po.location = (px + math.sin(rf * 0.15 + pi) * 0.06, 0.02 + abs(math.sin(rf * 0.25 + pi)) * 0.08, pz)
            po.rotation_euler = (-P2 + math.sin(rf * 0.2 + pi) * 0.18, pry + rf * 0.02, 0)

ANIM['trading'] = anim_trading

_TX = SET_X['trading']
PREVIEW_CAMS['trading'] = [
    {'pos': [_TX + 0.0, 2.25, 4.4], 'look': [_TX + 0.0, 2.65, -3.5], 'fov': 52},    # wide hero: chart wall, $4T girder, ceiling tiles, desks
    {'pos': [_TX - 2.3, 2.15, 2.4], 'look': [_TX + 0.35, 2.95, -3.4], 'fov': 48},   # angled crash/rocket hero showing ceiling blast & +30%
    {'pos': [_TX + 3.1, 1.95, 2.8], 'look': [_TX - 1.2, 1.55, -1.6], 'fov': 46},    # trading floor desks + monitors + ticker + scattered slips
]

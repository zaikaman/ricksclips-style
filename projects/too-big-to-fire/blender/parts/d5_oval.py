# Set 5: Bright Cartoon Oval Office (President Dialing Directly Into the Boardroom)
SET_X['oval'] = 320
_OG = grp('set_oval', (SET_X['oval'], 0, 0))
SETS['oval'] = _OG
SET_LOOK['oval'] = ('#7ecbff', 1.0, 2.6, (1.0, 0.96, 0.86), {'sun_rot': (38, 0, -26), 'fill': 410, 'exposure': 0.50})

# Local materials (>= 5 hue families: cream, royal blue, gold, mahogany, red, lush emerald green!)
_O_CREAM = mat_toon('#f4ebd4', 0.65, 0.14)
_O_WHITE = mat_toon('#fbf8f0', 0.55, 0.18)
_O_GOLD = mat_toon('#eab93c', 0.22, 0.85)
_O_GOLD_GLOW = mat_toon('#ffd858', 0.2, 0.8, '#ffd44a', 0.35)
_O_DRAPE = mat_toon('#dfa524', 0.72, 0.12)
_O_DRAPE_HI = mat_toon('#f2be3e', 0.68, 0.14)
_O_MAHOG = mat_toon('#4d1e14', 0.26, 0.60)
_O_MAHOG_HI = mat_toon('#63291b', 0.22, 0.68)
_O_LEATHER = mat_toon('#5a1e1c', 0.38, 0.42)
_O_BLOTTER = mat_toon('#1c5a38', 0.62, 0.18)
_O_RED = mat_toon('#e62222', 0.16, 0.85)
_O_BLUE = mat_toon('#1d4696', 0.55, 0.22)
_O_CHROME = mat_toon('#edf3f8', 0.12, 0.92)
_O_MARBLE = mat_toon('#f2eee6', 0.32, 0.45)
_O_GREEN_HEDGE = mat_toon('#2f8e3b', 0.65, 0.15)
_O_GREEN_LT = mat_toon('#4db346', 0.60, 0.18)
_O_GPU_GREEN = mat_toon('#62dc28', 0.18, 0.85, '#5ae022', 0.25)
_O_GPU_DARK = mat_toon('#20242c', 0.32, 0.55)
_O_GLASS = mat_fade('#d2f0ff'); set_alpha(_O_GLASS, 0.20)
_O_WARM_EMIT = mat_emit('#fff2c2', 3.4)
_O_RING_ON = mat_emit('#ff3c28', 5.2)
_O_RING_OFF = mat_toon('#9c2222', 0.28, 0.6)

def _o_sobj(name, key, bm_fn, mats, loc=(0, 0, 0), rot=(0, 0, 0), parent=_OG, ink=0.008, smooth=False, shadow=True):
    bm = None if key in MESHES else bm_fn()
    return obj(name, bm, mats, loc, rot, parent, ink=ink, share=key, smooth=smooth, shadow=shadow)

def _o_plane_uv(w, h, u0=0.0, u1=1.0, v0=0.0, v1=1.0):
    bm = bmesh.new()
    vs = [bm.verts.new(p) for p in [(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)]]
    f = bm.faces.new(vs); uv = bm.loops.layers.uv.new()
    for l, c in zip(f.loops, [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]): l[uv].uv = c
    return bm

# ---- 1. FLOOR, ROYAL BLUE OVAL RUG, CURVED OVAL WALLS & VISIBLE CEILING (w=10.5, d=9.5, h=4.5) ----
_OW, _OD, _OH = 10.5, 9.5, 4.5
_RX, _RZ = 5.25, 4.45
obj('o_floor', g_plane(12.0, 11.0), mat_tex('oval_floor', rep=(5, 5), rough=0.38), (0, 0, 0), (-P2, 0, 0), _OG, ink=0)
# Iconic Royal Blue Oval Rug with golden eagle seal!
_rug_o = obj('o_rug', g_circle(1.0, 48), text_mat_alpha('oval_rug'), (0, 0.015, 0.15), (-P2, 0, 0), _OG, ink=0, shadow=False)
_rug_o.scale = (3.85, 2.95, 1.0)

# Curved Oval Wall built from 14 clean architectural segments around the semi-ellipse (-108° .. +108° around -Z)
# Segments with angles near -24°, 0°, +24° become REAL TALL ARCHED MULLIONED WINDOWS!
_O_WALL_M = mat_tex('oval_wall_panel', rep=(1, 1), rough=0.58)
_WIN_INDICES = {5, 7, 9}  # 3 tall arched back windows along z ≈ -4.2!
_NSEG = 15
for i in range(_NSEG):
    a0 = math.radians(-105 + i * (210.0 / _NSEG))
    a1 = math.radians(-105 + (i + 1) * (210.0 / _NSEG))
    am = 0.5 * (a0 + a1)
    p0 = Vector((math.sin(a0) * _RX, 0, -math.cos(a0) * _RZ))
    p1 = Vector((math.sin(a1) * _RX, 0, -math.cos(a1) * _RZ))
    pm = (p0 + p1) * 0.5
    seg_w = (p1 - p0).length + 0.06
    # Face inward toward center
    inward = -Vector((math.sin(am) / _RX, 0, -math.cos(am) / _RZ)).normalized()
    ry = math.atan2(inward.x, inward.z)
    sg = grp(f'o_wseg_{i}', (pm.x, 0, pm.z), (0, ry, 0), _OG)
    # White colonial baseboard & sculpted crown molding on every curved segment
    obj(f'o_wb_{i}', g_box(seg_w + 0.04, 0.22, 0.14), _O_WHITE, (0, 0.11, 0.05), parent=sg, ink=0.004)
    obj(f'o_wc_{i}', g_box(seg_w + 0.06, 0.24, 0.20), _O_WHITE, (0, _OH - 0.12, 0.06), parent=sg, ink=0.005)
    if i in _WIN_INDICES:
        # REAL OPEN ARCHED WINDOW BAY!
        obj(f'o_wa_low_{i}', g_box(seg_w, 0.68, 0.24), _O_WHITE, (0, 0.34, -0.04), parent=sg, ink=0.006)
        obj(f'o_wa_sill_{i}', g_box(seg_w + 0.08, 0.07, 0.34), _O_WHITE, (0, 0.70, 0.04), parent=sg, ink=0.004)
        obj(f'o_wa_top_{i}', g_box(seg_w, 0.72, 0.24), _O_CREAM, (0, 4.14, -0.04), parent=sg, ink=0.005)
        # White vertical window casing + arched top header
        for sx in (-1, 1):
            obj(f'o_wc_s_{i}_{sx}', g_box(0.14, 3.10, 0.26), _O_WHITE, (sx * (seg_w / 2 - 0.05), 2.25, -0.02), parent=sg, ink=0.004)
        # Fine colonial window mullions (grid + curved fanlight arch!)
        for wy in (1.42, 2.15, 2.88, 3.45):
            obj(f'o_wm_h_{i}_{wy}', g_box(seg_w - 0.18, 0.04, 0.06), _O_WHITE, (0, wy, -0.04), parent=sg, ink=0.002, shadow=False)
        for wx in (-0.34, 0.34):
            obj(f'o_wm_v_{i}_{wx}', g_box(0.04, 2.75, 0.06), _O_WHITE, (wx, 2.08, -0.04), parent=sg, ink=0.002, shadow=False)
        obj(f'o_warch_{i}', g_torus(0.56, 0.045, 20, 6, math.pi), _O_WHITE, (0, 3.22, -0.02), (0, 0, 0), sg, ink=0.003, shadow=False)
        obj(f'o_wgl_{i}', g_plane(seg_w - 0.2, 3.05), _O_GLASS, (0, 2.22, -0.06), (0, 0, 0), sg, ink=0, shadow=False)
        # GOLDEN-YELLOW VELVET DRAPES with sculptural pleats & swagged valance!
        obj(f'o_val_{i}', g_rbox(seg_w + 0.22, 0.34, 0.24, 0.05, 2), _O_DRAPE_HI, (0, 3.84, 0.16), parent=sg, ink=0.007, shadow=False)
        obj(f'o_vtr_{i}', g_box(seg_w + 0.24, 0.06, 0.26), _O_GOLD_GLOW, (0, 3.68, 0.17), parent=sg, ink=0.003, shadow=False)
        for sx in (-1, 1):
            for pl in range(2):
                obj(f'o_drp_{i}_{sx}_{pl}', g_cyl(0.11, 0.13, 3.10, 12), _O_DRAPE if pl == 0 else _O_DRAPE_HI,
                    (sx * (seg_w * 0.44 - pl * 0.09), 2.15, 0.14 + pl * 0.03), (0, 0, sx * 0.04), sg, ink=0.005, shadow=False)
            # golden drape tie-back cord
            obj(f'o_tie_{i}_{sx}', g_torus(0.15, 0.025, 16, 6), _O_GOLD_GLOW, (sx * (seg_w * 0.41), 1.48, 0.15), (P2, 0, 0), sg, ink=0.002)
    else:
        # Cream paneled solid wall bay + colonial chair rail
        obj(f'o_wp_{i}', g_box(seg_w + 0.02, _OH, 0.22), _O_WALL_M, (0, _OH / 2, -0.08), parent=sg, ink=0)
        obj(f'o_wrail_{i}', g_box(seg_w + 0.04, 0.08, 0.10), _O_WHITE, (0, 1.15, 0.04), parent=sg, ink=0.003)

# Visible Oval Office Plaster Ceiling (NEVER named NOCEIL! shadow=False so warm daylight floods the desk!)
obj('o_ceil_slab', g_plane(12.0, 11.0), _O_CREAM, (0, _OH, 0), (P2, 0, 0), _OG, ink=0, shadow=False)
_med = obj('o_cmed', g_torus(1.35, 0.10, 32, 8), _O_WHITE, (0, _OH - 0.05, -0.5), (P2, 0, 0), _OG, ink=0.005, shadow=False)
_med.scale = (1.15, 0.9, 1.0)
obj('o_cmed2', g_torus(0.75, 0.06, 24, 8), _O_GOLD, (0, _OH - 0.06, -0.5), (P2, 0, 0), _OG, ink=0.003, shadow=False)

# Classic Brass & Crystal Oval Office Chandelier hanging at (0, 3.72, -0.5)
_O_CHAND = grp('o_chand', (0, 3.74, -0.5), parent=_OG)
obj('oc_rod', g_cyl(0.03, 0.03, 0.80, 10), _O_GOLD, (0, 0.40, 0), parent=_O_CHAND, ink=0.003, shadow=False)
obj('oc_hub', g_sphere(0.16, 14, 10), _O_GOLD_GLOW, (0, -0.02, 0), parent=_O_CHAND, ink=0.005, smooth=True, shadow=False)
for ai in range(6):
    a = ai / 6.0 * 6.283
    obj(f'oc_arm_{ai}', g_cyl(0.018, 0.018, 0.56, 8), _O_GOLD, (math.cos(a) * 0.28, 0.02, math.sin(a) * 0.28), (0, -a, P2), _O_CHAND, ink=0.002, shadow=False)
    _o_sobj(f'oc_sh_{ai}', 'o_ch_sh', lambda: g_cyl(0.065, 0.095, 0.16, 12), _O_WARM_EMIT, (math.cos(a) * 0.55, 0.12, math.sin(a) * 0.55), parent=_O_CHAND, ink=0.003, shadow=False)

# ---- 2. LUSH SUNNY ROSE GARDEN OUTSIDE THE 3 ARCHED WINDOWS (z = -5.2 .. -15.5) ----
obj('o_lawn', g_plane(26.0, 14.0), _O_GREEN_LT, (0, -0.05, -10.5), (-P2, 0, 0), _OG, ink=0, shadow=False)
obj('o_sky_bg', g_plane(32.0, 14.0), mat_emit('#82ccff', 1.05), (0, 5.2, -16.5), (0, 0, 0), _OG, ink=0, shadow=False)
# Manicured Boxwood Hedges + Colorful 3D Rose Bushes!
for hx in (-4.8, -2.4, 0.0, 2.4, 4.8):
    _o_sobj(f'o_hdg_{hx}', 'o_hedge', lambda: g_rbox(2.35, 1.15, 0.95, 0.22, 3), _O_GREEN_HEDGE, (hx, 0.55, -6.3), parent=_OG, ink=0.012, shadow=False)
# Colorful 3D rose bushes & blossoms peeking right into the windows
_ROSE_COLS = [mat_toon('#e82c48'), mat_toon('#ff6896'), mat_toon('#ffd63a'), mat_toon('#fff2cc')]
for ri, (rx, rz, rs) in enumerate([(-3.4, -5.6, 0.55), (-1.4, -5.5, 0.62), (0.3, -5.7, 0.58), (1.8, -5.5, 0.64), (3.5, -5.6, 0.55)]):
    _o_sobj(f'o_rb_{ri}', 'o_rbush', lambda: g_sphere(1.0, 12, 8), _O_GREEN_LT, (rx, 0.85, rz), parent=_OG, ink=0.009, smooth=True, shadow=False).scale = (rs * 1.2, rs * 0.85, rs)
    for bi in range(4):
        ba = bi * 1.57 + ri * 0.6
        _o_sobj(f'o_rs_{ri}_{bi}', 'o_rose', lambda: g_sphere(0.085, 8, 6), _ROSE_COLS[(ri + bi) % 4],
                (rx + math.cos(ba) * rs * 0.65, 0.92 + (bi % 2) * 0.22, rz + 0.35), parent=_OG, ink=0.003, smooth=True, shadow=False)
# Classic White Stone Rose Garden Colonnade & Distant Sunlit Trees
obj('o_gwall', g_box(16.0, 0.28, 0.45), _O_WHITE, (0, 0.95, -9.2), parent=_OG, ink=0.008, shadow=False)
for cx in (-5.5, -2.75, 0.0, 2.75, 5.5):
    _o_sobj(f'o_gcol_{cx}', 'o_gcol', lambda: g_cyl(0.22, 0.25, 3.2, 12), _O_WHITE, (cx, 1.6, -9.5), parent=_OG, ink=0.01, shadow=False)
obj('o_gbeam', g_box(13.0, 0.42, 0.55), _O_WHITE, (0, 3.35, -9.5), parent=_OG, ink=0.01, shadow=False)
for tx, tz, ts in [(-7.2, -12.0, 1.6), (-3.5, -13.2, 1.9), (3.8, -12.8, 1.8), (7.4, -11.8, 1.5)]:
    obj(f'o_tr_{tx}', g_cyl(0.22, 0.32, 2.6, 8), mat_toon('#6b4226'), (tx, 1.3, tz), parent=_OG, ink=0.01, shadow=False)
    _o_sobj(f'o_tf_{tx}', 'o_tfol', lambda: g_sphere(1.0, 12, 8), _O_GREEN_HEDGE, (tx, 3.2, tz), parent=_OG, ink=0.014, smooth=True, shadow=False).scale = (ts * 1.1, ts * 0.9, ts)

# 4 Drifting 3D Cartoon Clouds outside the Rose Garden windows (Continuous Layer F motion!)
_O_CLOUDS = []
_O_CLOUD_M = mat_toon('#ffffff', 0.85, 0.05, '#fffdf4', 0.25)
for ci, (cx, cy, cz, cs) in enumerate([(-6.0, 4.3, -11.5, 1.05), (-1.2, 4.8, -12.8, 1.15), (3.6, 4.1, -11.8, 0.95), (7.5, 4.7, -13.2, 1.1)]):
    cg = grp(f'o_cloud_{ci}', (cx, cy, cz), parent=_OG)
    for ox, oy, rr in ((-0.75, -0.06, 0.56), (0, 0.16, 0.72), (0.76, -0.06, 0.58)):
        _o_sobj(f'o_cp_{ci}_{ox}', 'o_cld_s', lambda: g_sphere(1.0, 10, 8), _O_CLOUD_M, (ox * cs, oy * cs, 0), parent=cg, ink=0.008, smooth=True, shadow=False).scale = (rr * cs, rr * cs * 0.72, rr * cs * 0.65)
    _O_CLOUDS.append((cg, cx, cy, cz, 0.016 + (ci % 3) * 0.006))

# ---- 3. BUILT-IN BOOKSHELVES, PORTRAITS, MARBLE BUST, GRANDFATHER CLOCK & SIDE SOFAS ----
# Built-in white arched bookcases on left-back & right-back curved wall bays
def _make_oval_bookcase(name, loc, ry):
    bg = grp(name, loc, (0, ry, 0), _OG)
    obj(name + '_fr', g_rbox(1.55, 2.85, 0.42, 0.03, 2), _O_WHITE, (0, 1.42, 0), parent=bg, ink=0.009)
    obj(name + '_bk', g_box(1.36, 2.55, 0.08), _O_CREAM, (0, 1.42, -0.14), parent=bg, ink=0)
    obj(name + '_cr', g_box(1.68, 0.14, 0.50), _O_WHITE, (0, 2.88, 0.02), parent=bg, ink=0.006)
    for r in range(4):
        sy = 0.52 + r * 0.56
        obj(f'{name}_sh{r}', g_box(1.38, 0.05, 0.36), _O_WHITE, (0, sy, 0.02), parent=bg, ink=0.003)
        books(bg, 0, sy + 0.025, 0.03, 9, 1.24)
    # Decorative gold vase on top
    obj(name + '_vs', g_cyl(0.08, 0.12, 0.30, 14), _O_GOLD_GLOW, (0, 3.10, 0), parent=bg, ink=0.004)

_make_oval_bookcase('o_bk_l', (-3.95, 0, -2.45), 0.85)
_make_oval_bookcase('o_bk_r', (3.95, 0, -2.45), -0.85)

# Gold-Framed Presidential Oil Portraits on the curved walls
def _o_portrait(name, tex, loc, ry):
    pg = grp(name, loc, (0, ry, 0), _OG)
    obj('fr', g_rbox(1.06, 1.38, 0.08, 0.02, 2), _O_GOLD, (0, 0, -0.02), parent=pg, ink=0.008)
    obj('pic', g_plane(0.88, 1.20), text_mat(tex), (0, 0, 0.03), (0, 0, 0), pg, ink=0)
    obj('plt', g_cyl(0.025, 0.025, 0.36, 8), _O_GOLD_GLOW, (0, 0.74, 0.10), (0, 0, P2), pg, ink=0.003)

_o_portrait('o_port_1', 'oval_portrait_1', (-4.92, 2.38, -0.65), 1.35)
_o_portrait('o_port_2', 'oval_portrait_2', (4.92, 2.38, -0.65), -1.35)

# Marble Bust on Fluted Pedestal (left side (-3.95, 0, -0.25))
_O_BUST = grp('o_bust', (-4.05, 0, -0.25), (0, 1.15, 0), _OG)
obj('ob_pl', g_rbox(0.50, 0.14, 0.50, 0.02, 2), _O_WHITE, (0, 0.07, 0), parent=_O_BUST, ink=0.006)
obj('ob_col', g_cyl(0.18, 0.20, 1.02, 16), _O_WHITE, (0, 0.65, 0), parent=_O_BUST, ink=0.008)
obj('ob_cap', g_rbox(0.46, 0.10, 0.46, 0.02, 2), _O_WHITE, (0, 1.20, 0), parent=_O_BUST, ink=0.005)
obj('ob_sh', g_rbox(0.40, 0.22, 0.22, 0.06, 3), _O_MARBLE, (0, 1.38, 0), parent=_O_BUST, ink=0.006)
obj('ob_nk', g_cyl(0.06, 0.07, 0.14, 12), _O_MARBLE, (0, 1.54, 0), parent=_O_BUST, ink=0.004)
obj('ob_hd', g_sphere(0.145, 14, 12), _O_MARBLE, (0, 1.69, 0.02), parent=_O_BUST, ink=0.006, smooth=True)
obj('ob_hr', g_sphere(0.14, 12, 10), _O_MARBLE, (0, 1.74, -0.02), parent=_O_BUST, ink=0.004, smooth=True)

# Grandfather Clock with TICKING GOLDEN PENDULUM (right side (4.05, 0, -0.35))
_O_CLOCK = grp('o_clock', (4.05, 0, -0.35), (0, -1.08, 0), _OG)
obj('ock_base', g_rbox(0.68, 0.45, 0.44, 0.03, 2), _O_MAHOG, (0, 0.225, 0), parent=_O_CLOCK, ink=0.008)
obj('ock_trunk', g_rbox(0.52, 1.48, 0.36, 0.02, 2), _O_MAHOG_HI, (0, 1.18, -0.02), parent=_O_CLOCK, ink=0.008)
obj('ock_win', g_box(0.34, 1.15, 0.04), mat_toon('#1c100a'), (0, 1.18, 0.15), parent=_O_CLOCK, ink=0.003)
obj('ock_hood', g_rbox(0.64, 0.66, 0.44, 0.04, 2), _O_MAHOG, (0, 2.24, 0), parent=_O_CLOCK, ink=0.009)
obj('ock_face', g_plane(0.46, 0.46), text_mat('oval_clock_face'), (0, 2.24, 0.23), (0, 0, 0), _O_CLOCK, ink=0)
# Brass decorative finials on top of grandfather clock
for fx, fy in ((-0.24, 2.66), (0.0, 2.74), (0.24, 2.66)):
    obj(f'ock_fn_{fx}', g_sphere(0.055, 10, 8), _O_GOLD_GLOW, (fx, fy, 0), parent=_O_CLOCK, ink=0.003, smooth=True)
# Ticking Golden Pendulum (pivots at y=1.68, animated every frame f!)
_O_PEND = grp('o_pendulum', (0, 1.68, 0.18), parent=_O_CLOCK)
obj('ock_prod', g_cyl(0.012, 0.012, 0.72, 8), _O_GOLD, (0, -0.36, 0), parent=_O_PEND, ink=0.002)
obj('ock_pbob', g_cyl(0.095, 0.095, 0.03, 18), _O_GOLD_GLOW, (0, -0.74, 0), (P2, 0, 0), _O_PEND, ink=0.004)

# Foreground Colonial Armchairs + Side Tables (framing bottom sides for 9:16 depth, keeping center & aides wide open!)
for sx, ry in ((-1, 1.18), (1, -1.18)):
    ag = grp(f'o_armch_{sx}', (sx * 3.75, 0, 2.15), (0, ry, 0), _OG)
    obj(f'oa_st_{sx}', g_rbox(0.95, 0.34, 0.88, 0.06, 3), _O_CREAM, (0, 0.32, 0), parent=ag, ink=0.008)
    obj(f'oa_bk_{sx}', g_rbox(0.92, 0.72, 0.20, 0.06, 3), _O_CREAM, (0, 0.78, -0.34), (-0.12, 0, 0), ag, ink=0.008)
    for ax in (-1, 1):
        obj(f'oa_ar_{sx}_{ax}', g_rbox(0.16, 0.44, 0.78, 0.05, 2), _O_GOLD, (ax * 0.44, 0.50, -0.02), parent=ag, ink=0.005)
    # Royal blue & crimson throw pillow
    obj(f'oa_pil_{sx}', g_rbox(0.36, 0.32, 0.14, 0.05, 2), _O_BLUE if sx < 0 else _O_RED, (0.05, 0.62, -0.18), (-0.25, 0.15, 0.1), ag, ink=0.004)
    # Round mahogany side table + potted plant beside armchair
    tg = grp(f'o_stbl_{sx}', (sx * 4.35, 0, 1.05), parent=_OG)
    obj(f'ost_top_{sx}', g_cyl(0.38, 0.38, 0.05, 20), _O_MAHOG_HI, (0, 0.66, 0), parent=tg, ink=0.006)
    obj(f'ost_leg_{sx}', g_cyl(0.06, 0.16, 0.64, 14), _O_MAHOG, (0, 0.33, 0), parent=tg, ink=0.005)
    obj(f'ost_lp_{sx}', g_cyl(0.09, 0.13, 0.28, 14), _O_GOLD, (0, 0.82, 0), parent=tg, ink=0.004)
    obj(f'ost_sh_{sx}', g_cyl(0.14, 0.22, 0.26, 16), _O_WARM_EMIT, (0, 1.08, 0), parent=tg, ink=0.004, shadow=False)

# ---- 4. HERO RESOLUTE DESK (x=0, y=0..0.82, z=-1.0, w=2.4, d=1.15) + PRESIDENTIAL SEAL + LEATHER CHAIR ----
_O_DESK = grp('o_resolute_desk', (0, 0, -1.0), parent=_OG)
# Twin drawer pedestals + carved center modesty panel
obj('od_plinth', g_rbox(2.38, 0.10, 1.12, 0.02, 2), _O_MAHOG, (0, 0.05, 0), parent=_O_DESK, ink=0.008)
obj('od_body', g_rbox(2.28, 0.68, 1.02, 0.03, 2), _O_MAHOG, (0, 0.44, 0), parent=_O_DESK, ink=0.011)
# Carved front architectural panel moldings & brass drawer handles
for sx in (-0.76, 0.76):
    obj(f'od_fp_{sx}', g_rbox(0.56, 0.52, 0.05, 0.015, 2), _O_MAHOG_HI, (sx, 0.44, 0.51), parent=_O_DESK, ink=0.005)
    for hy in (0.30, 0.56):
        obj(f'od_hn_{sx}_{hy}', g_box(0.16, 0.035, 0.04), _O_GOLD, (sx, hy, 0.55), parent=_O_DESK, ink=0.002)
# Center framed niche + iconic Carved Gold & Navy PRESIDENTIAL SEAL (`oval_seal`)!
obj('od_cniche', g_rbox(0.76, 0.58, 0.05, 0.02, 2), _O_MAHOG_HI, (0, 0.44, 0.51), parent=_O_DESK, ink=0.005)
obj('od_seal_rim', g_cyl(0.255, 0.255, 0.03, 24), _O_GOLD_GLOW, (0, 0.44, 0.535), (P2, 0, 0), _O_DESK, ink=0.005)
obj('od_seal', g_circle(0.24, 28), text_mat_alpha('oval_seal'), (0, 0.44, 0.555), (0, 0, 0), _O_DESK, ink=0)
# Thick beveled overhanging mahogany desktop (y=0.82) + green leather blotter
obj('od_top', g_rbox(2.44, 0.08, 1.18, 0.03, 3), _O_MAHOG_HI, (0, 0.78, 0), parent=_O_DESK, ink=0.011)
obj('od_blotter', g_rbox(1.18, 0.016, 0.64, 0.01, 2), _O_BLOTTER, (0, 0.825, 0.05), parent=_O_DESK, ink=0.003)

# High-Back Tufted Leather Executive Chair behind desk at (0, 0, -2.08) (leaves (0, 0, -1.75) clean for President!)
_O_CHAIR = grp('o_pres_chair', (0, 0, -2.08), parent=_OG)
obj('och_st', g_cyl(0.04, 0.045, 0.36, 12), _O_GOLD, (0, 0.22, 0), parent=_O_CHAIR, ink=0.004)
obj('och_bs', g_cyl(0.32, 0.34, 0.05, 16), _O_MAHOG, (0, 0.05, 0), parent=_O_CHAIR, ink=0.005)
obj('och_seat', g_rbox(0.68, 0.13, 0.62, 0.045, 3), _O_LEATHER, (0, 0.46, 0), parent=_O_CHAIR, ink=0.007)
obj('och_back', g_rbox(0.68, 1.02, 0.15, 0.06, 3), _O_LEATHER, (0, 0.98, -0.26), (-0.08, 0, 0), _O_CHAIR, ink=0.009)
obj('och_crest', g_rbox(0.46, 0.12, 0.12, 0.04, 2), _O_GOLD, (0, 1.50, -0.29), parent=_O_CHAIR, ink=0.005)
for sx in (-1, 1):
    obj(f'och_arm_{sx}', g_rbox(0.09, 0.28, 0.52, 0.03, 2), _O_MAHOG_HI, (sx * 0.35, 0.64, -0.02), parent=_O_CHAIR, ink=0.005)

# ---- 5. HERO DESK PROPS (y=0.82): GIANT RED HOTLINE PHONE, RED BUTTON, TOP SECRET, GOLF TROPHY, GREEN GPU! ----
# A) GIANT RED HOTLINE PHONE on the right (x=0.68, y=0.82, z=-0.80) + pulsing glowing ring light on ev('potus_call')!
_O_PHONE_G = grp('o_red_phone', (0.68, 0.82, -0.80), (0, -0.22, 0), _OG)
# Glowing ring-light collar underneath the hotline phone
_O_RING_LT_OFF = obj('op_rlt_off', g_torus(0.24, 0.025, 24, 8), _O_RING_OFF, (0, 0.025, 0), (P2, 0, 0), _O_PHONE_G, ink=0.003)
_O_RING_LT_ON = obj('op_rlt_on', g_torus(0.26, 0.038, 24, 8), _O_RING_ON, (0, 0.03, 0), (P2, 0, 0), _O_PHONE_G, ink=0, shadow=False)
_O_PH_BODY = grp('o_ph_body', (0, 0.02, 0), parent=_O_PHONE_G)
obj('op_base', g_rbox(0.38, 0.16, 0.32, 0.045, 3, 0.84, 0.84), _O_RED, (0, 0.08, 0), parent=_O_PH_BODY, ink=0.009)
obj('op_deck', g_rbox(0.28, 0.08, 0.20, 0.025, 2), _O_RED, (0, 0.18, -0.02), parent=_O_PH_BODY, ink=0.006)
obj('op_dial', g_cyl(0.075, 0.075, 0.02, 18), _O_WHITE, (0, 0.11, 0.145), (0.68, 0, 0), _O_PH_BODY, ink=0.003)
obj('op_dmid', g_cyl(0.03, 0.03, 0.025, 14), _O_GOLD, (0, 0.115, 0.15), (0.68, 0, 0), _O_PH_BODY, ink=0.002)
for sx in (-1, 1):
    obj(f'op_fk_{sx}', g_box(0.035, 0.09, 0.055), _O_GOLD, (sx * 0.105, 0.24, -0.02), parent=_O_PH_BODY, ink=0.003)
# Coiled red cord
_ocord = [(-0.18 - t * 0.12 + math.sin(t * 22) * 0.02, 0.04 + math.cos(t * 22) * 0.02 + t * 0.18, 0.02) for t in [i / 24.0 for i in range(25)]]
obj('op_cord', g_tube(_ocord, 0.010, 6), _O_RED, (0, 0, 0), parent=_O_PH_BODY, ink=0.002)
# Chunky curved red handset (hops/lifts on ev('potus_call')!)
_O_HANDSET = grp('o_handset', (0, 0.29, -0.02), parent=_O_PH_BODY)
obj('op_hb', g_rbox(0.39, 0.058, 0.065, 0.024, 3), _O_RED, (0, 0.025, 0), parent=_O_HANDSET, ink=0.007)
for sx in (-1, 1):
    obj(f'op_hc_{sx}', g_cyl(0.052, 0.066, 0.075, 14), _O_RED, (sx * 0.19, -0.01, 0), (0, 0, sx * 0.25), _O_HANDSET, ink=0.006)
    obj(f'op_hg_{sx}', g_cyl(0.052, 0.052, 0.018, 14), _O_CHROME, (sx * 0.20, -0.045, 0), (0, 0, sx * 0.25), _O_HANDSET, ink=0.002)

# B) BIG RED NOVELTY BUTTON BOX (x=0.14, y=0.82, z=-0.68)
_O_BTN = grp('o_red_btn', (0.14, 0.82, -0.68), (0, -0.08, 0), _OG)
obj('ob_box', g_rbox(0.24, 0.09, 0.20, 0.02, 2), _O_MAHOG_HI, (0, 0.045, 0), parent=_O_BTN, ink=0.005)
obj('ob_rim', g_cyl(0.072, 0.078, 0.03, 18), _O_GOLD, (0, 0.095, 0), parent=_O_BTN, ink=0.003)
obj('ob_dome', g_sphere(0.062, 14, 10), _O_RED, (0, 0.11, 0), parent=_O_BTN, ink=0.005, smooth=True).scale = (1.0, 0.65, 1.0)

# C) STACK OF STAMPED "TOP SECRET" FOLDERS pushed casually off to left edge (x=-0.92, y=0.82, z=-0.66)
_O_SEC_G = grp('o_top_secret', (-0.92, 0.82, -0.66), (0, 0.28, 0), _OG)
for fi, (dx, dz, ry, col) in enumerate([(0, 0, 0.0, '#dfc07c'), (0.02, 0.03, -0.14, '#e6cb8c'), (-0.03, 0.05, 0.12, '#d8b468'), (0.04, 0.08, -0.06, '#ebd296')]):
    obj(f'os_f_{fi}', g_box(0.36, 0.022, 0.28), mat_toon(col), (dx, 0.012 + fi * 0.024, dz), (0, ry, 0), _O_SEC_G, ink=0.003)
obj('os_top', g_plane(0.35, 0.27), text_mat('oval_secret'), (0.04, 0.102, 0.08), (-P2, -0.06, 0), _O_SEC_G, ink=0)

# D) GOLD GOLF TROPHY (x=-0.96, y=0.82, z=-1.26)
_O_TROP = grp('o_golf_trophy', (-0.96, 0.82, -1.26), parent=_OG)
obj('ot_bs', g_rbox(0.18, 0.10, 0.18, 0.02, 2), _O_MAHOG, (0, 0.05, 0), parent=_O_TROP, ink=0.004)
obj('ot_st', g_cyl(0.028, 0.045, 0.14, 12), _O_GOLD, (0, 0.16, 0), parent=_O_TROP, ink=0.003)
obj('ot_cp', g_cyl(0.095, 0.042, 0.18, 16), _O_GOLD_GLOW, (0, 0.30, 0), parent=_O_TROP, ink=0.004)
obj('ot_bl', g_sphere(0.052, 12, 10), _O_WHITE, (0, 0.42, 0), parent=_O_TROP, ink=0.003, smooth=True)

# E) SHINY GREEN GPU PAPERWEIGHT (x=-0.30, y=0.82, z=-0.72) — glossy Nvidia-green miniature GPU with spinning fans!
_O_GPU = grp('o_gpu_pw', (-0.30, 0.82, -0.72), (0, 0.18, 0), _OG)
obj('og_body', g_rbox(0.34, 0.065, 0.16, 0.015, 2), _O_GPU_GREEN, (0, 0.04, 0), parent=_O_GPU, ink=0.005)
obj('og_shrd', g_rbox(0.28, 0.025, 0.13, 0.01, 2), _O_GPU_DARK, (0, 0.072, 0), parent=_O_GPU, ink=0.003)
obj('og_pcie', g_box(0.18, 0.018, 0.025), _O_GOLD_GLOW, (-0.04, 0.02, 0.088), parent=_O_GPU, ink=0.002)
_O_GPU_FANS = []
for fx in (-0.075, 0.075):
    fg = grp(f'og_fan_{fx}', (fx, 0.086, 0), parent=_O_GPU)
    obj(f'og_fr_{fx}', g_torus(0.048, 0.008, 14, 6), _O_GPU_GREEN, (0, 0, 0), (P2, 0, 0), fg, ink=0.002)
    obj(f'og_fb1_{fx}', g_box(0.08, 0.008, 0.018), _O_CHROME, (0, 0.002, 0), parent=fg, ink=0)
    obj(f'og_fb2_{fx}', g_box(0.018, 0.008, 0.08), _O_CHROME, (0, 0.002, 0), parent=fg, ink=0)
    _O_GPU_FANS.append(fg)

# Classic brass desk lamp & gold pen stand on back-left/back-right of Resolute Desk
obj('od_lbase', g_cyl(0.08, 0.11, 0.04, 14), _O_GOLD, (-0.98, 0.84, -0.96), parent=_OG, ink=0.003)
obj('od_lstem', g_cyl(0.018, 0.022, 0.34, 8), _O_GOLD, (-0.98, 1.02, -0.96), parent=_OG, ink=0.002)
obj('od_lshd', g_rbox(0.26, 0.12, 0.16, 0.035, 2), mat_toon('#207842', 0.2, 0.5, '#38d268', 0.45), (-0.94, 1.20, -0.95), (0, 0.35, 0), _OG, ink=0.004)
obj('od_mug', g_cyl(0.045, 0.04, 0.11, 12), _O_WHITE, (0.98, 0.875, -1.16), parent=_OG, ink=0.003)

# ---- 6. FLANKING AMERICAN FLAG & PRESIDENTIAL FLAG ON GOLD-EAGLE POLES (Gently Waving!) ----
_O_FLAG_STRIPS = []
def _make_flag(name, tex, loc, side_dir):
    fg = grp(name, loc, parent=_OG)
    # Stepped brass base + tall mahogany pole + golden eagle finial!
    obj(name + '_b1', g_cyl(0.24, 0.28, 0.08, 18), _O_GOLD, (0, 0.04, 0), parent=fg, ink=0.005)
    obj(name + '_b2', g_cyl(0.16, 0.20, 0.10, 16), _O_GOLD, (0, 0.12, 0), parent=fg, ink=0.004)
    obj(name + '_pole', g_cyl(0.028, 0.032, 2.85, 12), _O_MAHOG_HI, (0, 1.54, 0), parent=fg, ink=0.005)
    # Golden Eagle Finial at y=3.02
    obj(name + '_eb', g_sphere(0.065, 10, 8), _O_GOLD_GLOW, (0, 3.00, 0), parent=fg, ink=0.004, smooth=True)
    for sx in (-1, 1):
        obj(f'{name}_ew{sx}', g_rbox(0.16, 0.08, 0.035, 0.01, 2), _O_GOLD_GLOW, (sx * 0.11, 3.04, 0), (0, 0, sx * 0.35), fg, ink=0.003)
    # 5 Articulated vertical flag strips for silky smooth cartoon wave animation!
    fm = text_mat(tex)
    n_st = 5
    fw, fh = 1.05, 1.45
    sw = fw / n_st
    for si in range(n_st):
        u0, u1 = si / n_st, (si + 1) / n_st
        # Flag drapes outward & slightly forward from pole
        ox = side_dir * (0.06 + (si + 0.5) * sw * 0.65)
        oz = 0.04 + (si + 0.5) * sw * 0.52
        so = obj(f'{name}_st{si}', _o_plane_uv(sw + 0.02, fh, u0, u1, 0.0, 1.0), fm, (ox, 2.08 - si * 0.04, oz), (0, -side_dir * 0.68, -side_dir * 0.12), fg, ink=0)
        _O_FLAG_STRIPS.append((so, ox, 2.08 - si * 0.04, oz, -side_dir * 0.68, -side_dir * 0.12, si, side_dir))

_make_flag('o_flag_us', 'oval_flag_us', (-1.92, 0, -2.55), 1.0)
_make_flag('o_flag_pres', 'oval_flag_pres', (1.92, 0, -2.55), -1.0)

# ---- 7. BRIGHT WARM DAYLIGHT INTERIOR LIGHTING (<= 6 point lamps) ----
lamp(_OG, 0.0, 3.4, -0.6, 200, (1.0, 0.96, 0.86), 0.85)
lamp(_OG, -3.2, 3.2, -1.2, 130, (1.0, 0.95, 0.84), 0.75)
lamp(_OG, 3.2, 3.2, -1.2, 130, (1.0, 0.95, 0.84), 0.75)
lamp(_OG, 0.0, 2.2, -2.8, 120, (0.95, 0.98, 1.0), 0.8)   # cool sky bounce from arched Rose Garden windows
lamp(_OG, 0.0, 2.9, 2.4, 140, (1.0, 0.96, 0.90), 0.85)

# ---- 8. DETERMINISTIC ANIMATION (Clouds, Ticking Pendulum, Waving Flags, Spinning GPU Fans, POTUS Call!) ----
def anim_oval(f):
    # Drifting cartoon clouds outside Rose Garden windows
    for cg, cx0, cy0, cz0, spd in _O_CLOUDS:
        x = ((cx0 + f * spd + 10.5) % 21.0) - 10.5
        cg.location = (x, cy0 + math.sin(f * 0.04 + cx0) * 0.08, cz0)
    # Ticking Grandfather Clock Pendulum!
    _O_PEND.rotation_euler = (0, 0, math.sin(f * 0.18) * 0.18)
    # Gently Waving American & Presidential Flags!
    for so, ox, oy, oz, ry0, rz0, si, sdir in _O_FLAG_STRIPS:
        amp = (si + 1) * 0.016
        wave = math.sin(f * 0.10 - si * 0.75 + sdir)
        so.location = (ox + wave * amp * 0.5, oy, oz + wave * amp)
        so.rotation_euler = (wave * 0.04 * (si + 1), ry0 + wave * 0.08 * (si + 1), rz0)
    # Tiny Green GPU Paperweight fans spinning smoothly!
    for idx, fg in enumerate(_O_GPU_FANS):
        fg.rotation_euler = (0, f * 0.25 * (1 if idx == 0 else -1), 0)

    # Story event: ev('potus_call') — Giant Red Hotline Phone lights up, pulses 3D rings & handset hops!
    is_call = since(f, 'potus_call') >= 0
    _O_RING_LT_OFF.hide_render = is_call
    _O_RING_LT_ON.hide_render = not is_call
    if is_call:
        cf = since(f, 'potus_call')
        pulse = 1.0 + math.sin(cf * 0.55) * 0.16
        _O_RING_LT_ON.scale = (pulse, pulse, pulse)
        # Excited phone rattle + slight handset lift!
        lift = smooth01(prog(f, 'potus_call', 10))
        _O_PH_BODY.location = (math.sin(cf * 1.9) * 0.008, 0.02 + abs(math.sin(cf * 0.7)) * 0.025, 0)
        _O_PH_BODY.rotation_euler = (0, 0, math.sin(cf * 1.6) * 0.06)
        _O_HANDSET.location = (0, 0.29 + lift * 0.16 + abs(math.sin(cf * 0.9)) * 0.02, -0.02)
        _O_HANDSET.rotation_euler = (lift * 0.25, 0, math.sin(cf * 1.2) * 0.10 - lift * 0.18)
        # 4 glowing pulsing shock rings rising from the President's Red Hotline Phone!
        for i, rg in enumerate(RINGS):
            p = ((cf * 0.07 + i * 0.25) % 1.0)
            o = rg['o']; o.hide_render = False
            o.location = (0.68, 1.04 + p * 0.18, -0.80)
            o.rotation_euler = (0.45, i * 0.5, cf * 0.08 + i * 1.57)
            sc = 0.18 + p * 0.72
            o.scale = (sc, sc, sc)
            set_alpha(rg['m'], (1.0 - p) * 0.90)
    else:
        _O_PH_BODY.location = (0, 0.02, 0); _O_PH_BODY.rotation_euler = (0, 0, 0)
        _O_HANDSET.location = (0, 0.29, -0.02); _O_HANDSET.rotation_euler = (0, 0, 0)

ANIM['oval'] = anim_oval

_OX = SET_X['oval']
PREVIEW_CAMS['oval'] = [
    {'pos': [_OX + 0.0, 1.85, 3.8], 'look': [_OX + 0.0, 1.55, -2.0], 'fov': 48},   # iconic wide Oval Office: rug, Resolute Desk, flags, arched windows, Rose Garden
    {'pos': [_OX + 0.95, 1.55, 0.85], 'look': [_OX + 0.05, 0.92, -0.88], 'fov': 40}, # hero desk close-up: Red Hotline Phone, Button, Green GPU, TOP SECRET, Golf Trophy
    {'pos': [_OX - 2.4, 1.95, 2.2], 'look': [_OX + 0.4, 1.50, -1.6], 'fov': 46},   # angled view showing Grandfather Clock, bookcases, drapes & desk
]

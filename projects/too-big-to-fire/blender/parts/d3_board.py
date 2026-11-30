# Set 3: Opulent Executive Boardroom (Red Phone Call + Finale Leather Jacket Throne)
SET_X['board'] = 160
_BG = grp('set_board', (SET_X['board'], 0, 0))
SETS['board'] = _BG
SET_LOOK['board'] = ('#9cd4ff', 0.95, 2.5, (1.0, 0.95, 0.86), {'sun_rot': (38, 0, -28), 'fill': 380, 'exposure': 0.48})

# Local materials
_B_WALNUT = mat_toon('#5b321b', 0.45, 0.35)
_B_MAHOG = mat_toon('#4c2016', 0.30, 0.55)
_B_MAHOG_TOP = mat_toon('#5f2619', 0.20, 0.70)
_B_CREAM = mat_toon('#f5ecd8', 0.65, 0.15)
_B_GOLD = mat_toon('#e6b63c', 0.22, 0.85)
_B_GOLD_GLOW = mat_toon('#ffd95c', 0.2, 0.8, '#ffcf48', 0.35)
_B_BRASS = mat_toon('#c9942c', 0.25, 0.8)
_B_CRIMSON = mat_toon('#9c1b28', 0.72, 0.12)
_B_CRIMSON_HI = mat_toon('#bf2231', 0.68, 0.15)
_B_RED_PHONE = mat_toon('#e62020', 0.16, 0.85)
_B_CHROME = mat_toon('#eef4fa', 0.10, 0.95)
_B_LEATHER = mat_toon('#232024', 0.34, 0.48)
_B_JACKET = mat_toon('#19191f', 0.22, 0.75)
_B_JACKET_HI = mat_toon('#2a2c36', 0.20, 0.75)
_B_GREEN = mat_toon('#2e8c45', 0.55, 0.2)
_B_GREEN2 = mat_toon('#3fab52', 0.52, 0.2)
_B_TERRA = mat_toon('#b85432', 0.65, 0.2)
_B_GLASS = mat_fade('#cbeeff'); set_alpha(_B_GLASS, 0.22)
_B_WATER = mat_fade('#8ed8ff'); set_alpha(_B_WATER, 0.55)
_B_WARM_EMIT = mat_emit('#fff2c4', 3.4)
_B_GOLD_AURA = mat_fade('#ffe066', emit=True); set_alpha(_B_GOLD_AURA, 0.42)

def _b_sobj(name, key, bm_fn, mats, loc=(0, 0, 0), rot=(0, 0, 0), parent=_BG, ink=0.01, smooth=False, shadow=True):
    bm = None if key in MESHES else bm_fn()
    return obj(name, bm, mats, loc, rot, parent, ink=ink, share=key, smooth=smooth, shadow=shadow)

# ---- 1. FLOOR, RUG, WALLS & VISIBLE COFFERED CEILING (w=11.5, d=10, h=4.6) ----
_BW, _BD, _BH = 11.5, 10.0, 4.6
obj('b_floor', g_plane(_BW, _BD), mat_tex('board_floor', rep=(4, 4), rough=0.38), (0, 0, 0), (-P2, 0, 0), _BG, ink=0)
obj('b_rug', g_plane(7.6, 5.4), mat_tex('board_rug', rough=0.82), (0, 0.012, -0.8), (-P2, 0, 0), _BG, ink=0, shadow=False)

# Side walls with walnut paneling, baseboards, brass chair rails, crown molding & pilasters
_B_WALL_M = mat_tex('board_wall_wood', rep=(3, 2), rough=0.52)
for sx, ry in ((-1, P2), (1, -P2)):
    wx = sx * (_BW / 2)
    obj(f'b_wall_{sx}', g_plane(_BD, _BH), _B_WALL_M, (wx, _BH / 2, 0), (0, ry, 0), _BG, ink=0)
    obj(f'b_base_{sx}', g_box(0.10, 0.24, _BD), _B_MAHOG, (wx - sx * 0.05, 0.12, 0), parent=_BG, ink=0.005)
    obj(f'b_rail_{sx}', g_box(0.08, 0.07, _BD), _B_GOLD, (wx - sx * 0.04, 1.12, 0), parent=_BG, ink=0.004)
    obj(f'b_crown_{sx}', g_box(0.16, 0.22, _BD), _B_WALNUT, (wx - sx * 0.08, _BH - 0.11, 0), parent=_BG, ink=0.006)
    for pz in (-4.4, -1.6, 1.4, 4.2):
        _b_sobj(f'b_pil_{sx}_{pz}', 'b_pilaster', lambda: g_box(0.24, _BH, 0.34), _B_WALNUT,
                (wx - sx * 0.12, _BH / 2, pz), parent=_BG, ink=0.008)
        _b_sobj(f'b_pilcap_{sx}_{pz}', 'b_pilcap', lambda: g_box(0.30, 0.14, 0.40), _B_GOLD,
                (wx - sx * 0.14, _BH - 0.24, pz), parent=_BG, ink=0.004)
    # Warm brass wall sconces
    for sz in (-3.0, 0.0, 2.8):
        sg = grp(f'b_sconce_{sx}_{sz}', (wx - sx * 0.14, 2.45, sz), parent=_BG)
        _b_sobj('sc_bp', 'b_sc_bp', lambda: g_cyl(0.08, 0.08, 0.04, 14), _B_GOLD, (sx * 0.10, 0, 0), (0, 0, P2), sg, ink=0.003)
        _b_sobj('sc_sh', 'b_sc_sh', lambda: g_cyl(0.09, 0.14, 0.22, 14), _B_WARM_EMIT, (-sx * 0.06, 0.12, 0), parent=sg, ink=0.004, shadow=False)

# Panoramic back window wall (z = -4.85) — real openings!
_BZ = -4.85
# Lower walnut apron under windows (y=0..0.72) & upper header (y=3.95..4.6)
obj('b_back_low', g_box(_BW, 0.74, 0.28), _B_WALNUT, (0, 0.37, _BZ), parent=_BG, ink=0.008)
obj('b_back_sill', g_box(_BW, 0.08, 0.38), _B_GOLD, (0, 0.74, _BZ + 0.04), parent=_BG, ink=0.005)
obj('b_back_top', g_box(_BW, 0.68, 0.32), _B_WALNUT, (0, 4.28, _BZ), parent=_BG, ink=0.008)
obj('b_back_trim', g_box(_BW, 0.08, 0.38), _B_GOLD, (0, 3.93, _BZ + 0.04), parent=_BG, ink=0.004)
# Corner piers + window mullions dividing 3 tall panoramic bays
for px, pw in ((-5.15, 1.25), (-1.75, 0.26), (1.75, 0.26), (5.15, 1.25)):
    obj(f'b_bpier_{px}', g_box(pw, 3.25, 0.32), _B_WALNUT, (px, 2.34, _BZ), parent=_BG, ink=0.008)
# Thin dark transom bars across windows + subtle glass panes (shadow=False so sun shines through!)
for wy in (1.75, 2.85):
    obj(f'b_mull_h_{wy}', g_box(9.2, 0.06, 0.08), _B_MAHOG, (0, wy, _BZ), parent=_BG, ink=0.003, shadow=False)
for wx in (-3.45, 0.0, 3.45):
    obj(f'b_mull_v_{wx}', g_box(0.05, 3.2, 0.08), _B_MAHOG, (wx, 2.34, _BZ), parent=_BG, ink=0.003, shadow=False)
obj('b_win_glass', g_plane(9.3, 3.2), _B_GLASS, (0, 2.34, _BZ - 0.02), (0, 0, 0), _BG, ink=0, shadow=False)

# Brass "BOARD OF DIRECTORS" plaque mounted proudly above the center window
obj('b_plaque_fr', g_box(2.72, 0.56, 0.08), _B_MAHOG, (0, 4.26, _BZ + 0.17), parent=_BG, ink=0.006)
obj('b_plaque', g_plane(2.60, 0.46), text_mat('board_plaque'), (0, 4.26, _BZ + 0.22), (0, 0, 0), _BG, ink=0)

# Visible Coffered Ceiling (NEVER named NOCEIL!)
obj('b_ceil_slab', g_plane(_BW, _BD), _B_CREAM, (0, _BH, 0), (P2, 0, 0), _BG, ink=0, shadow=False)
for cx in (-3.8, -1.3, 1.3, 3.8):
    obj(f'b_cbeam_x_{cx}', g_box(0.28, 0.24, _BD), _B_WALNUT, (cx, _BH - 0.12, 0), parent=_BG, ink=0.006, shadow=False)
for cz in (-3.4, -0.8, 1.8):
    obj(f'b_cbeam_z_{cz}', g_box(_BW, 0.24, 0.28), _B_WALNUT, (0, _BH - 0.12, cz), parent=_BG, ink=0.006, shadow=False)
# Recessed warm ceiling downlights in coffers
for lx in (-2.55, 0.0, 2.55):
    for lz in (-2.1, 0.5):
        _b_sobj(f'b_clt_{lx}_{lz}', 'b_clt_rim', lambda: g_cyl(0.18, 0.18, 0.05, 16), _B_GOLD, (lx, _BH - 0.03, lz), parent=_BG, ink=0.003, shadow=False)
        _b_sobj(f'b_cltg_{lx}_{lz}', 'b_clt_gl', lambda: g_cyl(0.13, 0.13, 0.03, 14), _B_WARM_EMIT, (lx, _BH - 0.045, lz), parent=_BG, ink=0, shadow=False)

# Sleek brass-and-glass executive linear chandelier hanging over the conference table
_B_CHAND = grp('b_chandelier', (0, 3.92, -0.8), parent=_BG)
for sx in (-1.3, 1.3):
    obj(f'b_ch_rod_{sx}', g_cyl(0.02, 0.02, 0.72, 8), _B_GOLD, (sx, 0.36, 0), parent=_B_CHAND, ink=0.003, shadow=False)
obj('b_ch_bar', g_rbox(3.3, 0.12, 0.42, 0.03, 2), _B_GOLD, (0, 0, 0), parent=_B_CHAND, ink=0.006, shadow=False)
for bx in (-1.35, -0.68, 0.0, 0.68, 1.35):
    _b_sobj(f'b_ch_b_{bx}', 'b_ch_bulb', lambda: g_sphere(0.11, 12, 10), _B_WARM_EMIT, (bx, -0.10, 0), parent=_B_CHAND, ink=0.003, smooth=True, shadow=False)

# ---- 2. SUNNY CARTOON CITY SKYLINE + DRIFTING CLOUDS OUTSIDE WINDOWS ----
obj('b_sky_bg', g_plane(32, 15), text_mat('board_sky'), (0, 4.5, -18.5), (0, 0, 0), _BG, ink=0, shadow=False)
_SKY_SPECS = [
    (-9.5, 7.5, -11.5, 2.2, 11.0, '#d87a4a', '#fff0b8'),
    (-6.8, 6.2, -10.0, 2.0, 9.2, '#4f96b8', '#d6f4ff'),
    (-4.2, 8.2, -13.0, 2.4, 12.6, '#e0b868', '#fff8d4'),
    (-1.6, 5.8, -11.0, 1.9, 8.8, '#5a7ea6', '#d9efff'),
    (1.2, 7.8, -13.5, 2.3, 12.0, '#c86e58', '#ffe9b8'),
    (3.9, 6.4, -10.5, 2.1, 9.6, '#48a098', '#d8fff4'),
    (6.6, 8.4, -12.5, 2.3, 13.0, '#d9a452', '#fff4cc'),
    (9.4, 6.6, -11.0, 2.2, 9.8, '#6284b0', '#dff0ff'),
]
for idx, (bx, by, bz, bw, bh, bcol, wcol) in enumerate(_SKY_SPECS):
    bm_m = mat_toon(bcol, 0.55, 0.2)
    wm_m = mat_emit(wcol, 0.9)
    obj(f'b_tower_{idx}', g_box(bw, bh, bw * 0.8), bm_m, (bx, bh / 2 - 2.5, bz), parent=_BG, ink=0.015, shadow=False)
    obj(f'b_tcap_{idx}', g_box(bw * 0.65, 0.8, bw * 0.55), bm_m, (bx, bh - 2.1, bz), parent=_BG, ink=0.012, shadow=False)
    if idx % 2 == 0:
        obj(f'b_tant_{idx}', g_cyl(0.03, 0.06, 1.8, 6), _B_CHROME, (bx, bh - 0.9, bz), parent=_BG, ink=0.004, shadow=False)
    # bright cartoon window strips
    for wy in range(3):
        obj(f'b_twin_{idx}_{wy}', g_plane(bw * 0.72, 0.36), wm_m, (bx, 1.6 + wy * 1.15, bz + bw * 0.41), (0, 0, 0), _BG, ink=0, shadow=False)

# 5 Drifting 3D Cartoon Clouds outside the panoramic windows
_B_CLOUDS = []
_B_CLOUD_M = mat_toon('#ffffff', 0.85, 0.05, '#fffdf4', 0.22)
for ci, (cx, cy, cz, cs) in enumerate([(-6.5, 4.4, -9.2, 1.0), (-2.0, 5.1, -10.8, 1.15), (2.8, 4.2, -9.6, 0.92), (7.0, 4.9, -11.2, 1.1), (-0.5, 3.6, -12.0, 0.85)]):
    cg = grp(f'b_cloud_{ci}', (cx, cy, cz), parent=_BG)
    for ox, oy, oz, rr in ((-0.75, -0.08, 0, 0.55), (0, 0.14, 0.05, 0.72), (0.78, -0.06, 0, 0.58), (0.28, -0.18, 0.1, 0.48)):
        _b_sobj(f'b_cp_{ci}_{ox}', 'b_cloud_s', lambda: g_sphere(1.0, 12, 8), _B_CLOUD_M, (ox * cs, oy * cs, oz * cs), parent=cg, ink=0.008, smooth=True, shadow=False).scale = (rr * cs, rr * cs * 0.72, rr * cs * 0.65)
    _B_CLOUDS.append((cg, cx, cy, cz, 0.018 + (ci % 3) * 0.007))

# ---- 3. FRAMED PORTRAITS, CREDENZAS, PLANTS & CORNER CLUTTER ----
def _b_frame_pic(name, tex, w, h, loc, rot):
    fg = grp(name, loc, rot, _BG)
    obj('fr', g_box(w + 0.18, h + 0.18, 0.07), _B_GOLD, (0, 0, -0.02), parent=fg, ink=0.007)
    obj('in', g_box(w + 0.06, h + 0.06, 0.08), _B_MAHOG, (0, 0, -0.015), parent=fg, ink=0.003)
    obj('pic', g_plane(w, h), text_mat(tex), (0, 0, 0.03), (0, 0, 0), fg, ink=0)

_b_frame_pic('b_port1', 'board_portrait_1', 0.92, 1.22, (-5.68, 2.38, -2.9), (0, P2, 0))
_b_frame_pic('b_port2', 'board_portrait_2', 0.92, 1.22, (-5.68, 2.38, -0.1), (0, P2, 0))
_b_frame_pic('b_port3', 'board_portrait_3', 0.92, 1.22, (5.68, 2.38, -2.9), (0, -P2, 0))
_b_frame_pic('b_chart_fr', 'board_chart', 1.32, 0.98, (5.68, 2.38, 0.1), (0, -P2, 0))

# Left Credenza with coffee carafes, mugs, folders, donuts, banker lamp
_LCRED = grp('b_lcred', (-4.95, 0, -1.5), (0, P2, 0), _BG)
obj('lc_body', g_rbox(2.8, 0.84, 0.68, 0.03, 2), _B_MAHOG, (0, 0.44, 0), parent=_LCRED, ink=0.01)
obj('lc_top', g_rbox(2.92, 0.07, 0.74, 0.02, 2), _B_MAHOG_TOP, (0, 0.88, 0), parent=_LCRED, ink=0.006)
for dx in (-0.95, 0.0, 0.95):
    obj(f'lc_dr_{dx}', g_box(0.84, 0.64, 0.04), _B_WALNUT, (dx, 0.44, 0.34), parent=_LCRED, ink=0.004)
    obj(f'lc_hn_{dx}', g_box(0.16, 0.03, 0.05), _B_GOLD, (dx, 0.48, 0.38), parent=_LCRED, ink=0.002)
# Coffee carafes + tray + ceramic mugs
obj('lc_tray', g_rbox(0.75, 0.03, 0.45, 0.01, 2), _B_CHROME, (-0.75, 0.93, 0), parent=_LCRED, ink=0.003)
for cx, col in ((-0.92, '#282c34'), (-0.62, '#d8dde4')):
    obj(f'lc_car_{cx}', g_cyl(0.06, 0.10, 0.28, 14), mat_toon(col, 0.18, 0.8), (cx, 1.08, 0.02), parent=_LCRED, ink=0.004)
    obj(f'lc_lid_{cx}', g_cyl(0.07, 0.07, 0.04, 14), _B_GOLD, (cx, 1.24, 0.02), parent=_LCRED, ink=0.003)
for mx, mz, mcol in ((-0.28, 0.08, '#f5f2ea'), (-0.12, -0.05, '#2a6cb8'), (0.04, 0.10, '#d83a3a')):
    _b_sobj(f'lc_mug_{mx}', 'b_mug', lambda: g_cyl(0.045, 0.04, 0.11, 12), mat_toon(mcol, 0.3), (mx, 0.97, mz), parent=_LCRED, ink=0.003)
# Folder stacks on credenza
for fi, fcol in enumerate(['#e8c468', '#d9483b', '#3a78c4', '#42a85a', '#f2e8cf']):
    obj(f'lc_fld_{fi}', g_box(0.32, 0.025, 0.24), mat_toon(fcol), (0.55 + (fi % 2) * 0.02, 0.93 + fi * 0.026, 0.02), (0, fi * 0.08 - 0.1, 0), _LCRED, ink=0.003)
# Warm banker lamp on credenza
obj('lc_lb', g_cyl(0.09, 0.12, 0.05, 14), _B_GOLD, (1.05, 0.94, -0.08), parent=_LCRED, ink=0.004)
obj('lc_ls', g_cyl(0.02, 0.025, 0.36, 10), _B_GOLD, (1.05, 1.13, -0.08), parent=_LCRED, ink=0.003)
obj('lc_lsh', g_rbox(0.30, 0.13, 0.18, 0.04, 2), mat_toon('#207840', 0.2, 0.5, '#38c868', 0.45), (1.05, 1.32, -0.06), parent=_LCRED, ink=0.004)
# Rising steam puffs above coffee carafe
_B_STEAM = []
for si in range(3):
    sm = mat_fade('#ffffff'); set_alpha(sm, 0.32)
    so = obj(f'b_steam_{si}', g_sphere(0.055, 8, 6), sm, (-4.95, 1.35 + si * 0.14, -2.42), parent=_BG, ink=0, smooth=True, shadow=False)
    _B_STEAM.append((so, sm, si))

# Right Credenza / Bookcase with books, gold trophies, globe
_RCRED = grp('b_rcred', (4.95, 0, -1.5), (0, -P2, 0), _BG)
obj('rc_body', g_rbox(2.8, 0.84, 0.68, 0.03, 2), _B_MAHOG, (0, 0.44, 0), parent=_RCRED, ink=0.01)
obj('rc_top', g_rbox(2.92, 0.07, 0.74, 0.02, 2), _B_MAHOG_TOP, (0, 0.88, 0), parent=_RCRED, ink=0.006)
books(_RCRED, -0.65, 0.92, -0.05, 9, 1.05)
# Brass globe on stand
obj('rc_gb', g_cyl(0.09, 0.12, 0.06, 14), _B_GOLD, (0.35, 0.95, 0), parent=_RCRED, ink=0.004)
obj('rc_gs', g_cyl(0.02, 0.02, 0.22, 8), _B_GOLD, (0.35, 1.06, 0), parent=_RCRED, ink=0.003)
obj('rc_gl', g_sphere(0.18, 16, 12), mat_toon('#3a84b8', 0.35, 0.45), (0.35, 1.24, 0), parent=_RCRED, ink=0.005, smooth=True)
# Corporate gold award trophy
obj('rc_tb', g_box(0.18, 0.08, 0.18), _B_MAHOG, (0.95, 0.96, 0), parent=_RCRED, ink=0.004)
obj('rc_tc', g_cyl(0.11, 0.04, 0.28, 14), _B_GOLD_GLOW, (0.95, 1.14, 0), parent=_RCRED, ink=0.004)

# Sculpted Potted Palms in corners (vibrant green hue family!)
def _b_palm(name, loc, s=1.0):
    pg = grp(name, loc, parent=_BG)
    _b_sobj(name + '_pot', 'b_pot', lambda: g_cyl(0.32, 0.22, 0.52, 16), _B_TERRA, (0, 0.26 * s, 0), parent=pg, ink=0.008).scale = (s, s, s)
    _b_sobj(name + '_rim', 'b_potrim', lambda: g_cyl(0.35, 0.34, 0.08, 16), _B_GOLD, (0, 0.50 * s, 0), parent=pg, ink=0.004).scale = (s, s, s)
    obj(name + '_soil', g_cyl(0.29 * s, 0.29 * s, 0.04, 14), mat_toon('#3c2414'), (0, 0.49 * s, 0), parent=pg, ink=0)
    obj(name + '_trk', g_cyl(0.045 * s, 0.07 * s, 0.95 * s, 10), mat_toon('#6b4426'), (0, 0.94 * s, 0), (0.06, 0, 0.04), pg, ink=0.005)
    for fi in range(7):
        ang = fi / 7.0 * 6.283
        lcol = _B_GREEN if fi % 2 == 0 else _B_GREEN2
        fr = grp(f'{name}_f{fi}', (0, 1.38 * s, 0), (0, ang, 0), pg)
        _b_sobj(f'{name}_fl{fi}', 'b_frond', lambda: g_rbox(0.24, 0.03, 0.88, 0.015, 2, 0.5, 0.8), lcol,
                (0, 0.14 * s, 0.42 * s), (-0.42 - (fi % 2) * 0.18, 0, 0), fr, ink=0.004).scale = (s, s, s)

_b_palm('b_palm_l', (-4.65, 0, -3.95), 1.12)
_b_palm('b_palm_r', (4.65, 0, -3.95), 1.12)
_b_palm('b_palm_fl', (-4.85, 0, 2.65), 0.95)
_b_palm('b_palm_fr', (4.85, 0, 2.65), 0.95)

# ---- 4. LONG POLISHED MAHOGANY CONFERENCE TABLE (x=0, y=0..0.78, z=-0.8, w=4.8, d=1.8) ----
_BT = grp('b_table', (0, 0, -0.8), parent=_BG)
obj('bt_top', g_rbox(4.8, 0.10, 1.8, 0.04, 3), _B_MAHOG_TOP, (0, 0.73, 0), parent=_BT, ink=0.012)
obj('bt_inlay', g_rbox(4.56, 0.02, 1.56, 0.01, 2), _B_GOLD, (0, 0.778, 0), parent=_BT, ink=0, shadow=False)
obj('bt_apron', g_rbox(4.3, 0.10, 1.4, 0.02, 2), _B_MAHOG, (0, 0.64, 0), parent=_BT, ink=0.006)
for px in (-1.45, 1.45):
    obj(f'bt_ped_{px}', g_rbox(0.55, 0.58, 0.85, 0.05, 2), _B_MAHOG, (px, 0.33, 0), parent=_BT, ink=0.009)
    obj(f'bt_foot_{px}', g_rbox(0.76, 0.08, 1.12, 0.03, 2), _B_GOLD, (px, 0.04, 0), parent=_BT, ink=0.006)

# Table props (water pitchers, glasses, folders, legal pads — keeping center clear for Giant Red Phone!)
for px, pz in ((-1.35, -0.25), (1.42, 0.22)):
    _b_sobj(f'bt_pit_{px}', 'b_pitcher', lambda: g_cyl(0.065, 0.095, 0.25, 14), _B_CHROME, (px, 0.905, pz), parent=_BT, ink=0.004)
for gx, gz in ((-1.85, -0.45), (-0.98, -0.52), (1.02, -0.52), (1.88, -0.42), (-1.48, 0.45), (1.48, 0.45)):
    _b_sobj(f'bt_gl_{gx}_{gz}', 'b_glass', lambda: g_cyl(0.036, 0.03, 0.10, 12), _B_WATER, (gx, 0.83, gz), parent=_BT, ink=0.002, shadow=False)
    # yellow legal pad + pen at each seat
    _b_sobj(f'bt_pad_{gx}_{gz}', 'b_pad', lambda: g_box(0.24, 0.015, 0.32), mat_toon('#f8e478'), (gx + 0.18, 0.79, gz), (0, 0.08, 0), _BT, ink=0.003)
    _b_sobj(f'bt_pen_{gx}_{gz}', 'b_pen', lambda: g_cyl(0.008, 0.008, 0.18, 6), _B_GOLD, (gx + 0.22, 0.805, gz), (P2, 0.25, 0), _BT, ink=0.002)

# ---- 5. CHAIRS: 6 NORMAL EXECUTIVE CHAIRS + 6 TINY WOODEN KIDDIE CHAIRS (FINALE SWAP) + GRAND HEAD CHAIR ----
def _make_exec_chair(name, loc, ry):
    cg = grp(name, loc, (0, ry, 0), _BG)
    # chrome 5-star caster base
    _b_sobj(name + '_stem', 'b_ch_stem', lambda: g_cyl(0.035, 0.04, 0.36, 10), _B_CHROME, (0, 0.22, 0), parent=cg, ink=0.003)
    for k in range(5):
        a = k / 5.0 * 6.283
        _b_sobj(f'{name}_lg{k}', 'b_ch_leg', lambda: g_box(0.04, 0.03, 0.32), _B_CHROME, (math.sin(a) * 0.15, 0.05, math.cos(a) * 0.15), (0, a, 0), cg, ink=0.002)
    _b_sobj(name + '_seat', 'b_ch_seat', lambda: g_rbox(0.56, 0.10, 0.52, 0.035, 2), _B_LEATHER, (0, 0.45, 0), parent=cg, ink=0.006)
    _b_sobj(name + '_back', 'b_ch_back', lambda: g_rbox(0.54, 0.68, 0.11, 0.04, 2), _B_LEATHER, (0, 0.82, -0.23), (-0.08, 0, 0), cg, ink=0.007)
    for sx in (-1, 1):
        _b_sobj(f'{name}_arm{sx}', 'b_ch_arm', lambda: g_rbox(0.06, 0.24, 0.40, 0.02, 2), _B_MAHOG, (sx * 0.28, 0.58, -0.04), parent=cg, ink=0.004)
    return cg

def _make_kiddie_chair(name, loc, ry, col):
    kg = grp(name, loc, (0, ry, 0), _BG)
    km = mat_toon(col, 0.52, 0.25)
    kw = mat_toon('#e3b36c', 0.55, 0.2)
    # Built at full human chair proportion then scaled to 0.45 for instant comic tininess!
    for sx in (-1, 1):
        for sz in (-1, 1):
            _b_sobj(f'{name}_kl{sx}{sz}', 'b_kd_leg', lambda: g_cyl(0.032, 0.028, 0.46, 8), kw, (sx * 0.20, 0.23, sz * 0.20), parent=kg, ink=0.004)
    _b_sobj(name + '_ks', 'b_kd_seat', lambda: g_rbox(0.50, 0.07, 0.48, 0.025, 2), km, (0, 0.47, 0), parent=kg, ink=0.006)
    for sx in (-1, 1):
        _b_sobj(f'{name}_kp{sx}', 'b_kd_post', lambda: g_cyl(0.028, 0.03, 0.58, 8), kw, (sx * 0.20, 0.76, -0.20), parent=kg, ink=0.004)
    _b_sobj(name + '_kb', 'b_kd_back', lambda: g_rbox(0.48, 0.24, 0.06, 0.02, 2), km, (0, 0.92, -0.20), parent=kg, ink=0.006)
    kg.scale = (0.45, 0.45, 0.45)
    return kg

# 6 side chair positions (clear of board member anchors while visually seating them!)
_CHAIR_SPOTS = [
    ((-2.35, 0, -1.62), 0.78, '#e85a4f'),
    ((-1.15, 0, -2.28), 0.18, '#f0b83e'),
    ((1.15, 0, -2.28), -0.18, '#4aa3df'),
    ((2.35, 0, -1.62), -0.78, '#55bd62'),
    ((-1.55, 0, 0.54), 3.14 - 0.18, '#e87c38'),
    ((1.55, 0, 0.54), 3.14 + 0.18, '#9a5ce0'),
]
_B_EXEC_CHAIRS = [_make_exec_chair(f'b_ech_{i}', p, ry) for i, (p, ry, _) in enumerate(_CHAIR_SPOTS)]
_B_KID_CHAIRS = [_make_kiddie_chair(f'b_kch_{i}', p, ry, c) for i, (p, ry, c) in enumerate(_CHAIR_SPOTS)]

# Grand Tall Velvet-and-Gold Head Chair at (0, 0, -2.35)
_B_THRONE = grp('b_throne', (0, 0, -2.35), parent=_BG)
for sx in (-1, 1):
    for sz in (-1, 1):
        obj(f'b_tl_{sx}_{sz}', g_cyl(0.045, 0.032, 0.48, 12), _B_GOLD, (sx * 0.34, 0.24, sz * 0.30), parent=_B_THRONE, ink=0.005)
obj('b_tbase', g_rbox(0.84, 0.14, 0.76, 0.04, 2), _B_GOLD, (0, 0.46, 0), parent=_B_THRONE, ink=0.008)
obj('b_tcush', g_rbox(0.76, 0.14, 0.68, 0.05, 3), _B_CRIMSON_HI, (0, 0.56, 0.02), parent=_B_THRONE, ink=0.007)
obj('b_tback_fr', g_rbox(0.88, 1.38, 0.16, 0.06, 3), _B_GOLD, (0, 1.24, -0.32), parent=_B_THRONE, ink=0.010)
obj('b_tback_vl', g_rbox(0.74, 1.24, 0.12, 0.05, 3), _B_CRIMSON, (0, 1.24, -0.26), parent=_B_THRONE, ink=0.007)
# Golden crown finial at top of head chair
obj('b_tcrown_b', g_cyl(0.18, 0.14, 0.14, 16), _B_GOLD_GLOW, (0, 1.98, -0.32), parent=_B_THRONE, ink=0.006)
for cx in (-0.12, 0.0, 0.12):
    obj(f'b_tcr_p_{cx}', g_cone(0.05, 0.16, 8), _B_GOLD_GLOW, (cx, 2.09, -0.32), parent=_B_THRONE, ink=0.004)
# Curved gold armrests with crimson pads
for sx in (-1, 1):
    obj(f'b_tarm_{sx}', g_rbox(0.10, 0.32, 0.66, 0.03, 2), _B_GOLD, (sx * 0.41, 0.68, -0.02), parent=_B_THRONE, ink=0.006)
    obj(f'b_tpad_{sx}', g_rbox(0.12, 0.06, 0.56, 0.025, 2), _B_CRIMSON_HI, (sx * 0.41, 0.85, 0.0), parent=_B_THRONE, ink=0.004)

# ---- 6. GIANT RED HOTLINE PHONE ON CRIMSON VELVET CUSHION + BRASS PEDESTAL (x=0, y=0.78, z=-0.8) ----
_B_PHONE_ROOT = grp('b_phone_root', (0, 0.78, -0.8), parent=_BG)
# Brass pedestal + velvet pillow with gold corner tassels
obj('bp_ped1', g_cyl(0.36, 0.40, 0.05, 24), _B_GOLD, (0, 0.025, 0), parent=_B_PHONE_ROOT, ink=0.006)
obj('bp_ped2', g_cyl(0.31, 0.35, 0.04, 24), _B_BRASS, (0, 0.065, 0), parent=_B_PHONE_ROOT, ink=0.004)
obj('bp_cush', g_rbox(0.62, 0.11, 0.50, 0.05, 3), _B_CRIMSON_HI, (0, 0.125, 0), parent=_B_PHONE_ROOT, ink=0.007)
for sx in (-1, 1):
    for sz in (-1, 1):
        _b_sobj(f'bp_tas_{sx}{sz}', 'b_tassel', lambda: g_sphere(0.038, 10, 8), _B_GOLD_GLOW, (sx * 0.30, 0.11, sz * 0.24), parent=_B_PHONE_ROOT, ink=0.003, smooth=True)

# Phone jumping body (animated on phone_ring!)
_B_PHONE_BODY = grp('b_phone_body', (0, 0.18, 0), parent=_B_PHONE_ROOT)
obj('bp_base', g_rbox(0.46, 0.18, 0.36, 0.05, 3, 0.82, 0.82), _B_RED_PHONE, (0, 0.09, 0), parent=_B_PHONE_BODY, ink=0.011)
obj('bp_deck', g_rbox(0.34, 0.10, 0.24, 0.03, 2, 0.85, 0.85), _B_RED_PHONE, (0, 0.21, -0.02), parent=_B_PHONE_BODY, ink=0.008)
# Classic angled white rotary dial + finger holes + brass finger stop
_B_DIAL = grp('b_dial', (0, 0.13, 0.165), (0.65, 0, 0), _B_PHONE_BODY)
obj('bp_dplate', g_cyl(0.095, 0.095, 0.02, 22), _B_CREAM, (0, 0, 0), parent=_B_DIAL, ink=0.004)
obj('bp_dcenter', g_cyl(0.038, 0.038, 0.026, 16), _B_GOLD, (0, 0.005, 0), parent=_B_DIAL, ink=0.003)
for hi in range(8):
    ha = hi / 10.0 * 5.2 - 0.5
    _b_sobj(f'bp_dh_{hi}', 'b_dhole', lambda: g_cyl(0.014, 0.014, 0.024, 10), _B_LEATHER, (math.cos(ha) * 0.068, 0.004, math.sin(ha) * 0.068), parent=_B_DIAL, ink=0)
# Brass cradle forks
for sx in (-1, 1):
    obj(f'bp_fork_{sx}', g_rbox(0.04, 0.11, 0.07, 0.01, 2), _B_GOLD, (sx * 0.13, 0.28, -0.02), parent=_B_PHONE_BODY, ink=0.004)
# Twin chrome bells + rattle clapper
_B_BELL_L = obj('bp_bell_l', g_sphere(0.078, 14, 10), _B_CHROME, (-0.11, 0.27, 0.09), parent=_B_PHONE_BODY, ink=0.005, smooth=True)
_B_BELL_R = obj('bp_bell_r', g_sphere(0.078, 14, 10), _B_CHROME, (0.11, 0.27, 0.09), parent=_B_PHONE_BODY, ink=0.005, smooth=True)
_B_CLAPPER = obj('bp_clap', g_cyl(0.018, 0.012, 0.10, 8), _B_GOLD, (0, 0.29, 0.09), parent=_B_PHONE_BODY, ink=0.003)
# Coiled helical red phone cord
_cord_pts = [(-0.22 - t * 0.14 + math.sin(t * 24) * 0.025, 0.06 + math.cos(t * 24) * 0.025 + t * 0.20, 0.02 + math.sin(t * 6) * 0.04) for t in [i / 28.0 for i in range(29)]]
obj('bp_cord', g_tube(_cord_pts, 0.012, 7), _B_RED_PHONE, (0, 0, 0), parent=_B_PHONE_BODY, ink=0.003)

# Separate chunky curved HANDSET (lifts off cradle on ev('phone_answer')!)
_B_HANDSET = grp('b_handset', (0, 0.34, -0.02), parent=_B_PHONE_BODY)
obj('bp_hbar', g_rbox(0.46, 0.065, 0.075, 0.028, 3), _B_RED_PHONE, (0, 0.03, 0), parent=_B_HANDSET, ink=0.008)
for sx in (-1, 1):
    obj(f'bp_hcup_{sx}', g_cyl(0.062, 0.078, 0.085, 16), _B_RED_PHONE, (sx * 0.23, -0.01, 0), (0, 0, sx * 0.25), _B_HANDSET, ink=0.007)
    obj(f'bp_hgr_{sx}', g_cyl(0.062, 0.062, 0.02, 16), _B_CHROME, (sx * 0.24, -0.052, 0), (0, 0, sx * 0.25), _B_HANDSET, ink=0.003)

# ---- 7. FINALE TRANSFORMATION OBJECTS (hidden until ev('finale')!) ----
# Sculpted 3D BLACK LEATHER JACKET sitting crowned on the grand head chair at (0, 0.85, -2.35)
_B_FINALE_G = grp('b_finale_g', (0, 0, 0), parent=_BG)
_B_JACKET_G = grp('b_jacket', (0, 0.85, -2.32), parent=_B_FINALE_G)
# Broad muscular padded leather torso + shoulder yoke
obj('bj_torso', g_rbox(0.62, 0.68, 0.28, 0.08, 3, 1.12, 0.92), _B_JACKET, (0, 0.16, 0.04), parent=_B_JACKET_G, ink=0.012)
obj('bj_chest', g_rbox(0.66, 0.26, 0.30, 0.07, 3), _B_JACKET_HI, (0, 0.36, 0.05), parent=_B_JACKET_G, ink=0.009)
# Popped collar + wide folded notched lapels + silver snap studs
obj('bj_collar', g_rbox(0.34, 0.16, 0.26, 0.04, 2), _B_JACKET_HI, (0, 0.54, -0.02), (-0.18, 0, 0), _B_JACKET_G, ink=0.008)
for sx in (-1, 1):
    obj(f'bj_lapel_{sx}', g_rbox(0.18, 0.28, 0.07, 0.025, 2), _B_JACKET_HI, (sx * 0.14, 0.38, 0.19), (0.08, sx * 0.22, -sx * 0.28), _B_JACKET_G, ink=0.006)
    obj(f'bj_snap_{sx}', g_sphere(0.022, 10, 8), _B_CHROME, (sx * 0.20, 0.44, 0.23), parent=_B_JACKET_G, ink=0.002, smooth=True)
    # diagonal silver chest pocket zips
    obj(f'bj_pzip_{sx}', g_box(0.14, 0.018, 0.025), _B_CHROME, (sx * 0.17, 0.22, 0.195), (0, 0, sx * 0.25), _B_JACKET_G, ink=0.002)
# Gleaming central silver zipper stripe + silver-buckled waist belt
obj('bj_zip', g_box(0.045, 0.56, 0.03), _B_CHROME, (0, 0.14, 0.19), parent=_B_JACKET_G, ink=0.003)
obj('bj_zpull', g_box(0.035, 0.065, 0.03), _B_GOLD_GLOW, (0, 0.34, 0.215), parent=_B_JACKET_G, ink=0.002)
obj('bj_belt', g_rbox(0.64, 0.08, 0.30, 0.02, 2), _B_JACKET_HI, (0, -0.13, 0.04), parent=_B_JACKET_G, ink=0.006)
obj('bj_buckle', g_rbox(0.12, 0.10, 0.04, 0.015, 2), _B_CHROME, (0, -0.13, 0.20), parent=_B_JACKET_G, ink=0.003)
# Heroic draped leather sleeves resting over the throne armrests!
for sx in (-1, 1):
    obj(f'bj_sh_{sx}', g_sphere(0.16, 12, 10), _B_JACKET, (sx * 0.35, 0.38, 0.05), parent=_B_JACKET_G, ink=0.009, smooth=True)
    obj(f'bj_ua_{sx}', g_cyl(0.115, 0.105, 0.38, 14), _B_JACKET, (sx * 0.40, 0.19, 0.10), (0.28, 0, sx * 0.22), _B_JACKET_G, ink=0.009)
    obj(f'bj_fa_{sx}', g_cyl(0.10, 0.085, 0.34, 14), _B_JACKET_HI, (sx * 0.42, 0.04, 0.28), (1.35, 0, sx * 0.10), _B_JACKET_G, ink=0.008)
    obj(f'bj_cuff_{sx}', g_cyl(0.09, 0.09, 0.05, 14), _B_CHROME, (sx * 0.43, 0.00, 0.44), (1.35, 0, sx * 0.10), _B_JACKET_G, ink=0.003)

# Golden glowing backlight halo behind the Leather Jacket Throne
_B_HALO = obj('b_finale_halo', g_circle(1.05, 32), _B_GOLD_AURA, (0, 1.38, -2.55), (0, 0, 0), _B_FINALE_G, ink=0, shadow=False)

# Ironic gold-framed "CHAIRMAN OF THE BOARD" banner dropping behind throne on twin gold chains
_B_BANNER = grp('b_finale_banner', (0, 3.15, -3.75), parent=_B_FINALE_G)
obj('bf_bfr', g_rbox(3.45, 1.32, 0.10, 0.04, 2), _B_GOLD_GLOW, (0, 0, -0.02), parent=_B_BANNER, ink=0.012)
obj('bf_bsgn', g_plane(3.26, 1.16), text_mat('board_finale_sign'), (0, 0, 0.045), (0, 0, 0), _B_BANNER, ink=0)
for sx in (-1.25, 1.25):
    obj(f'bf_chn_{sx}', g_cyl(0.025, 0.025, 1.6, 8), _B_GOLD, (sx, 1.35, -0.02), parent=_B_BANNER, ink=0.004)

# Brass Desk Plaque "CEO: ONE JACKET"
_B_NAMEPLATE = grp('b_nameplate', (0, 0.78, -0.78), parent=_B_FINALE_G)
obj('bf_npb', g_rbox(0.88, 0.24, 0.18, 0.03, 2, 0.9, 0.35), _B_MAHOG, (0, 0.12, 0), parent=_B_NAMEPLATE, ink=0.007)
obj('bf_npp', g_plane(0.80, 0.22), text_mat('board_nameplate'), (0, 0.13, 0.095), (-0.28, 0, 0), _B_NAMEPLATE, ink=0)

# ---- 8. WARM INTERIOR LIGHTING (<= 6 point lamps) ----
lamp(_BG, 0.0, 3.55, -0.8, 175, (1.0, 0.92, 0.76), 0.75)
lamp(_BG, -3.4, 3.2, -1.6, 110, (1.0, 0.90, 0.74), 0.65)
lamp(_BG, 3.4, 3.2, -1.6, 110, (1.0, 0.90, 0.74), 0.65)
lamp(_BG, 0.0, 2.5, -2.1, 95, (1.0, 0.93, 0.78), 0.6)
lamp(_BG, 0.0, 3.0, 2.2, 120, (0.94, 0.96, 1.0), 0.8)

# ---- 9. DETERMINISTIC ANIMATION ----
def anim_board(f):
    # Continuous life: drifting cartoon clouds outside windows
    for cg, cx0, cy0, cz0, spd in _B_CLOUDS:
        x = ((cx0 + f * spd + 11.0) % 22.0) - 11.0
        cg.location = (x, cy0 + math.sin(f * 0.04 + cx0) * 0.08, cz0)
    # Gentle coffee carafe steam wisps
    for so, sm, si in _B_STEAM:
        ph = ((f * 0.025 + si / 3.0) % 1.0)
        so.location = (-4.95 + math.sin(f * 0.1 + si) * 0.04, 1.28 + ph * 0.42, -2.42)
        s = 0.7 + ph * 0.9
        so.scale = (s, s, s)
        set_alpha(sm, 0.34 * math.sin(ph * math.pi))

    is_fin = since(f, 'finale') >= 0
    is_ring = (since(f, 'phone_ring') >= 0) and (since(f, 'phone_answer') < 0) and (not is_fin)
    ans_t = smooth01(prog(f, 'phone_answer', 12)) if (since(f, 'phone_answer') >= 0 and not is_fin) else 0.0

    # Chairs swap on finale
    for ch in _B_EXEC_CHAIRS: show(ch, not is_fin)
    for kch in _B_KID_CHAIRS: show(kch, is_fin)
    show(_B_FINALE_G, is_fin)

    # Giant Red Phone position, ringing jump + shock rings, or lifted handset
    if is_fin:
        _B_PHONE_ROOT.location = (1.58, 0.78, -0.82)
        _B_PHONE_ROOT.rotation_euler = (0, -0.35, 0)
        _B_PHONE_BODY.location = (0, 0.18, 0); _B_PHONE_BODY.rotation_euler = (0, 0, 0)
        _B_HANDSET.location = (0, 0.34, -0.02); _B_HANDSET.rotation_euler = (0, 0, 0)
    else:
        _B_PHONE_ROOT.location = (0, 0.78, -0.8)
        _B_PHONE_ROOT.rotation_euler = (0, 0, 0)
        if is_ring:
            rf = since(f, 'phone_ring')
            hop = abs(math.sin(rf * 0.75)) * 0.09
            wob = math.sin(rf * 1.5) * 0.16
            _B_PHONE_BODY.location = (math.sin(rf * 2.1) * 0.02, 0.18 + hop, 0)
            _B_PHONE_BODY.rotation_euler = (math.cos(rf * 1.8) * 0.06, 0, wob)
            _B_HANDSET.location = (0, 0.34 + abs(math.sin(rf * 1.3)) * 0.055, -0.02)
            _B_HANDSET.rotation_euler = (0, 0, math.sin(rf * 1.9) * 0.14)
            _B_CLAPPER.rotation_euler = (0, 0, math.sin(rf * 3.0) * 0.5)
            # 4 glowing cyan/gold shock rings pulsing outward
            for i, rg in enumerate(RINGS):
                p = ((rf * 0.075 + i * 0.25) % 1.0)
                o = rg['o']; o.hide_render = False
                o.location = (0, 1.18 + p * 0.12, -0.8)
                o.rotation_euler = (0.35, i * 0.4, rf * 0.08 + i * 1.57)
                sc = 0.22 + p * 0.85
                o.scale = (sc, sc, sc)
                set_alpha(rg['m'], (1.0 - p) * 0.92)
        else:
            _B_PHONE_BODY.location = (0, 0.18, 0); _B_PHONE_BODY.rotation_euler = (0, 0, 0)
            _B_CLAPPER.rotation_euler = (0, 0, 0)
            # Handset lifts smoothly on ev('phone_answer')
            _B_HANDSET.location = (ans_t * 0.12, 0.34 + ans_t * 0.44, -0.02 - ans_t * 0.22)
            _B_HANDSET.rotation_euler = (ans_t * 0.45, ans_t * 0.35, -ans_t * 0.55)

    # Finale choreography: jacket breathe/glow, banner drop, raining coins & dollar bills, orbiting sparkles!
    if is_fin:
        ff = since(f, 'finale')
        bt = prog(f, 'finale', 14)
        # Elastic drop for "CHAIRMAN OF THE BOARD" banner
        drop = smooth01(bt)
        bounce = math.sin(bt * math.pi * 2.5) * (1.0 - bt) * 0.16 if bt < 1.0 else 0.0
        _B_BANNER.location = (0, 4.9 - drop * 1.78 + bounce, -3.65)
        _B_BANNER.rotation_euler = (math.sin(ff * 0.08) * 0.03, 0, math.sin(ff * 0.05) * 0.02)
        # Heroic leather jacket gentle hover/breathe & glowing golden halo
        _B_JACKET_G.location = (0, 0.85 + math.sin(ff * 0.12) * 0.025, -2.32)
        _B_JACKET_G.rotation_euler = (0, math.sin(ff * 0.07) * 0.06, 0)
        hs = 1.0 + math.sin(ff * 0.16) * 0.08
        _B_HALO.scale = (hs, hs, 1.0)
        set_alpha(_B_GOLD_AURA, 0.16 + math.sin(ff * 0.16) * 0.05)
        # Orbiting golden sparkles around throne
        for i, sp in enumerate(AMB):
            o = sp['o']; o.hide_render = False
            a = ff * 0.06 + i * (6.283 / len(AMB))
            rad = 0.85 + (i % 3) * 0.32
            o.location = (math.cos(a) * rad, 1.05 + ((i * 0.31 + ff * 0.02) % 1.45), -2.32 + math.sin(a) * rad * 0.65)
            ss = 0.045 + abs(math.sin(ff * 0.25 + sp['k'])) * 0.045
            o.scale = (ss, ss, ss); o.rotation_euler = (ff * 0.1, a, 0)
        # Gently raining 3D gold coins around the throne
        for i, c in enumerate(COINS[:34]):
            o = c['o']; r = c['r']; o.hide_render = False
            p = ((ff * (0.016 + r[0] * 0.012) + r[1]) % 1.0)
            cx = (r[2] - 0.5) * 5.2
            cz = -3.1 + r[3] * 3.4
            cy = 4.35 - p * 3.95
            o.location = (cx + math.sin(ff * 0.08 + r[4] * 6) * 0.14, cy, cz)
            o.rotation_euler = (ff * 0.15 + r[0] * 6, ff * 0.12 + r[1] * 6, r[2] * 6)
            o.scale = (1.15, 1.15, 1.15)
        # Fluttering dollar bills around throne
        for i, b in enumerate(BILLS):
            o = b['o']; r = b['r']; o.hide_render = False
            p = ((ff * (0.013 + r[0] * 0.008) + r[1]) % 1.0)
            bx = (r[2] - 0.5) * 4.8 + math.sin(ff * 0.1 + i) * 0.35
            bz = -2.9 + r[3] * 2.8
            by = 4.3 - p * 3.8
            o.location = (bx, by, bz)
            o.rotation_euler = (math.sin(ff * 0.14 + i) * 0.8, ff * 0.08 + i, math.cos(ff * 0.12 + i) * 0.6)
            o.scale = (1.35, 1.35, 1.35)

ANIM['board'] = anim_board

_BX = SET_X['board']
PREVIEW_CAMS['board'] = [
    {'pos': [_BX + 0.0, 1.95, 3.9], 'look': [_BX + 0.0, 1.75, -2.5], 'fov': 48},   # wide establishing: table, throne, plaque, coffered ceiling, skyline
    {'pos': [_BX + 1.55, 1.55, 1.25], 'look': [_BX + 0.0, 1.08, -0.82], 'fov': 38}, # hero close-up: Giant Red Hotline Phone on velvet cushion
    {'pos': [_BX - 2.3, 1.85, 2.1], 'look': [_BX + 0.1, 1.45, -2.35], 'fov': 44},   # angled throne / finale shot (jacket, banner, kiddie chairs)
]

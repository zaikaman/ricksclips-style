# Set 9: playground — Sunny Neighborhood Football Field / Playground + Hero 3D Football (`ball_glow`)
SET_X['playground'] = 640
_G_PL = grp('set_playground', (SET_X['playground'], 0, 0))
SETS['playground'] = _G_PL
SET_LOOK['playground'] = ('#86d6ff', 1.15, 2.55, (1.0, 0.95, 0.85), {'sun_rot': (45, 0, -28), 'fill': 360, 'exposure': 0.48})

def _pl_sh(key, fn):
    return None if key in MESHES else fn()

# Materials (>= 7 hue families: lush green grass, sky blue, sunny yellow slide, cherry-red & royal-blue swings,
# terracotta red brick schoolhouse, pastel houses, warm cedar wood fence/bench, safety orange cones, brown pigskin football, golden glow!)
_M_GRASS_D  = mat_toon('#3e9c35', 0.78, 0.08)
_M_GRASS_L  = mat_toon('#62c94f', 0.75, 0.10)
_M_SLIDE_Y  = mat_toon('#ffd426', 0.25, 0.65)
_M_BLUE_PL  = mat_toon('#286ce0', 0.30, 0.55)
_M_RED_PL   = mat_toon('#e33434', 0.32, 0.50)
_M_WOOD_F   = mat_toon('#a66c3c', 0.72, 0.12)
_M_WOOD_DK  = mat_toon('#754724', 0.75, 0.10)
_M_CONE_O   = mat_toon('#ff6c1a', 0.38, 0.35)
_M_WHITE_P  = mat_toon('#faf9f5', 0.55, 0.20)
_M_DARK_M   = mat_toon('#303642', 0.40, 0.50)
_M_ROOF_G   = mat_toon('#5a6475', 0.68, 0.15)
_M_ROOF_R   = mat_toon('#b54238', 0.65, 0.18)
_M_WIN_B    = mat_toon('#8cd6f5', 0.15, 0.75)
_M_LEATHER  = mat_toon('#8c3d19', 0.45, 0.30)
_M_GOLD_GL  = mat_emit('#ffe042', 3.4)
_M_GOLD_OR  = mat_emit('#ffb81c', 2.8)
_M_CLOUD_P  = mat_toon('#ffffff', 0.85, 0.05, '#ffffff', 0.15)
_M_TRUNK    = mat_toon('#82502c', 0.78, 0.08)
_M_MULCH    = mat_toon('#b88348', 0.85, 0.05)

# ---------------- Grassy Football Field (z=-6..5) + Extended Suburban Meadow ----------------
# Hero painted football field grass (`play_grass` with white chalk yard lines & hash marks!)
obj('pl_field', g_plane(16.0, 12.0), mat_tex('play_grass', rep=(1, 1), rough=0.78),
    (0, 0.002, -0.5), (-P2, 0, 0), _G_PL, ink=0)
# Extended surrounding lawn out to neighborhood houses
obj('pl_meadow', g_plane(54.0, 38.0), _M_GRASS_D, (0, -0.02, -8.0), (-P2, 0, 0), _G_PL, ink=0)
# Dirt/woodchip landing patch under the slide & swing set for rich ground variation
obj('pl_mulch_l', g_cyl(1.45, 1.55, 0.03, 18), _M_MULCH, (-3.9, 0.008, -2.5), parent=_G_PL, ink=0)
obj('pl_mulch_r', g_cyl(1.65, 1.75, 0.03, 18), _M_MULCH, ( 3.8, 0.008, -2.6), parent=_G_PL, ink=0)

# 4 Bright Orange Traffic Cones marking field corners (away from all 5 character anchors!)
for ci, (cx, cz) in enumerate([(-3.3, 1.9), (3.3, 1.9), (-3.4, -3.9), (3.4, -3.9)]):
    cg = grp(f'pl_cone_{ci}', (cx, 0, cz), parent=_G_PL)
    obj(f'pl_cb_{ci}', _pl_sh('pl_cb', lambda: g_rbox(0.36, 0.05, 0.36, 0.015, 2)), _M_CONE_O, (0, 0.025, 0), parent=cg, ink=0.005, share='pl_cb')
    obj(f'pl_cc_{ci}', _pl_sh('pl_cc', lambda: g_cyl(0.04, 0.14, 0.48, 12)), _M_CONE_O, (0, 0.28, 0), parent=cg, ink=0.006, share='pl_cc')
    obj(f'pl_cs_{ci}', _pl_sh('pl_cs', lambda: g_cyl(0.075, 0.098, 0.11, 12)), _M_WHITE_P, (0, 0.32, 0), parent=cg, ink=0, share='pl_cs')

# 3D Grass Tufts & Cheerful Daisies scattered along edges & fence line (keeping center play zone clear!)
_TUFT_PTS = [(-4.8, 1.2), (-4.2, -0.6), (4.6, 0.9), (4.1, -0.9), (-2.8, -4.6), (0.2, -4.7), (2.9, -4.6), (-3.8, 2.8), (3.9, 2.7), (-0.4, -4.4)]
for ti, (tx, tz) in enumerate(_TUFT_PTS):
    for bi in range(3):
        a = bi * 2.1 + ti
        obj(f'pl_gt_{ti}_{bi}', _pl_sh('pl_gt', lambda: g_cone(0.055, 0.24, 5)), _M_GRASS_L if ti % 2 == 0 else _M_GRASS_D,
            (tx + 0.07 * math.cos(a), 0.11, tz + 0.07 * math.sin(a)), (0.22 * math.sin(a), a, 0.22 * math.cos(a)), _G_PL, ink=0.003, share='pl_gt')
    if ti % 2 == 0:
        obj(f'pl_flw_{ti}', _pl_sh('pl_flw', lambda: g_sphere(0.048, 8, 6)), _M_SLIDE_Y if ti % 4 == 0 else _M_WHITE_P,
            (tx + 0.12, 0.14, tz - 0.06), parent=_G_PL, ink=0.002, share='pl_flw')

# ---------------- Yellow Metal Slide on Left (x=-4.0, z=-2.8) ----------------
_SL = grp('pl_slide', (-4.0, 0, -2.8), (0, 0.42, 0), _G_PL)
# Blue ladder uprights + rungs + top safety platform & rails
for sx in (-0.34, 0.34):
    obj(f'sl_lad_{sx}', g_tube([(sx, 0.0, -1.05), (sx, 2.05, -0.35)], 0.045, 8), _M_BLUE_PL, parent=_SL, ink=0.006)
    obj(f'sl_post_{sx}', g_cyl(0.045, 0.045, 2.65, 10), _M_BLUE_PL, (sx, 1.32, 0.0), parent=_SL, ink=0.006)
    obj(f'sl_rail_{sx}', g_tube([(sx, 2.05, -0.35), (sx, 2.62, -0.35), (sx, 2.62, 0.05)], 0.036, 8), _M_BLUE_PL, parent=_SL, ink=0.005)
for ri in range(6):
    t_r = (ri + 0.8) / 6.5
    obj(f'sl_rng_{ri}', g_cyl(0.025, 0.025, 0.68, 8), _M_SLIDE_Y,
        (0, t_r * 2.0, -1.05 + t_r * 0.70), (0, 0, P2), _SL, ink=0.004)
obj('sl_plat', g_rbox(0.76, 0.08, 0.56, 0.02, 2), _M_RED_PL, (0, 2.02, -0.18), parent=_SL, ink=0.007)
# Sleek Yellow Slide Chute + Raised Side Guards + Front Support Leg
obj('sl_chute', g_rbox(0.68, 0.07, 2.85, 0.02, 2), _M_SLIDE_Y, (0, 1.15, 1.25), (0.66, 0, 0), _SL, ink=0.009)
for sx in (-0.33, 0.33):
    obj(f'sl_grd_{sx}', g_rbox(0.06, 0.22, 2.85, 0.02, 2), _M_SLIDE_Y, (sx, 1.24, 1.25), (0.66, 0, 0), _SL, ink=0.006)
obj('sl_fleg', g_cyl(0.04, 0.04, 0.42, 8), _M_BLUE_PL, (0, 0.21, 2.38), parent=_SL, ink=0.005)

# ---------------- Red-and-Blue Swing Set on Right (x=3.8, z=-2.6) — Swings Gently Swaying! ----------------
_SW = grp('pl_swingset', (3.8, 0, -2.6), (0, -0.38, 0), _G_PL)
# Red A-Frame Legs on left & right ends
for sx in (-1.55, 1.55):
    obj(f'sw_la_{sx}', g_tube([(sx, 0, -1.05), (sx, 2.85, 0)], 0.055, 10), _M_RED_PL, parent=_SW, ink=0.008)
    obj(f'sw_lb_{sx}', g_tube([(sx, 0,  1.05), (sx, 2.85, 0)], 0.055, 10), _M_RED_PL, parent=_SW, ink=0.008)
    obj(f'sw_br_{sx}', g_cyl(0.035, 0.035, 1.15, 8), _M_RED_PL, (sx, 1.35, 0), (P2, 0, 0), _SW, ink=0.005)
# Royal-Blue Top Crossbar
obj('sw_top', g_cyl(0.065, 0.065, 3.35, 12), _M_BLUE_PL, (0, 2.85, 0), (0, 0, P2), _SW, ink=0.009)

# 2 Animated Hanging Swings (pivoting from y=2.85!)
_PL_SWINGS = []
for si, sx in enumerate((-0.62, 0.62)):
    piv = grp(f'sw_piv_{si}', (sx, 2.85, 0), (0, 0, 0), _SW)
    for cx_c in (-0.24, 0.24):
        obj(f'sw_ch_{si}_{cx_c}', g_cyl(0.014, 0.014, 2.12, 6), _M_DARK_M, (cx_c, -1.06, 0), parent=piv, ink=0.003)
    obj(f'sw_seat_{si}', g_rbox(0.56, 0.06, 0.26, 0.02, 2), _M_SLIDE_Y, (0, -2.14, 0), parent=piv, ink=0.006)
    _PL_SWINGS.append((piv, si))

# ---------------- Wooden Scoreboard Sign `NO BALL = NO GAME` + Wooden Park Bench + Mini Goal ----------------
# Scoreboard Sign prominently placed behind center-left (-1.25, 0, -4.15) facing +z!
_SG = grp('pl_sign_g', (-1.25, 0, -4.15), (0, 0.08, 0), _G_PL)
for sx in (-1.05, 1.05):
    obj(f'sg_p_{sx}', g_box(0.14, 2.38, 0.14), _M_WOOD_DK, (sx, 1.19, 0), parent=_SG, ink=0.008)
obj('sg_board', g_rbox(2.38, 1.06, 0.10, 0.02, 2), _M_WOOD_DK, (0, 1.72, 0.04), parent=_SG, ink=0.01)
obj('sg_face', g_plane(2.24, 0.94), text_mat('play_sign'), (0, 1.72, 0.095), parent=_SG, ink=0)
# Little angled wood rain-cap roof over the scoreboard
obj('sg_cap', g_rbox(2.58, 0.10, 0.34, 0.02, 2), _M_WOOD_F, (0, 2.32, 0.06), (0.14, 0, 0), _SG, ink=0.007)

# Wooden Park Bench (1.55, 0, -4.05) with kid's blue backpack & water bottle sitting on it!
_BN = grp('pl_bench', (1.55, 0, -4.05), (0, -0.10, 0), _G_PL)
for sx in (-0.68, 0.68):
    obj(f'bn_lg1_{sx}', g_box(0.08, 0.48, 0.52), _M_DARK_M, (sx, 0.24, 0), parent=_BN, ink=0.005)
    obj(f'bn_lg2_{sx}', g_box(0.07, 0.56, 0.07), _M_DARK_M, (sx, 0.68, -0.22), (-0.18, 0, 0), _BN, ink=0.004)
for bz in (-0.14, 0.02, 0.18):
    obj(f'bn_st_{bz}', g_rbox(1.62, 0.05, 0.12, 0.01, 2), _M_WOOD_F, (0, 0.48, bz), parent=_BN, ink=0.005)
for by in (0.68, 0.84):
    obj(f'bn_bk_{by}', g_rbox(1.62, 0.12, 0.05, 0.01, 2), _M_WOOD_F, (0, by, -0.22), (-0.18, 0, 0), _BN, ink=0.005)
# Kid's backpack & red water bottle on the bench
obj('bn_pack', g_rbox(0.32, 0.38, 0.18, 0.05, 2), _M_BLUE_PL, (0.42, 0.69, -0.04), (0.1, -0.2, 0), _BN, ink=0.006)
obj('bn_pack_p', g_rbox(0.24, 0.16, 0.06, 0.02, 2), _M_SLIDE_Y, (0.42, 0.62, 0.06), (0.1, -0.2, 0), _BN, ink=0.004)
obj('bn_wbot', g_cyl(0.04, 0.045, 0.20, 10), _M_RED_PL, (0.14, 0.60, 0.06), parent=_BN, ink=0.004)

# ---------------- Wooden Picket Fence across Back (z=-5.2) ----------------
for fx in range(-12, 13):
    x_p = fx * 0.92
    if fx % 3 == 0:
        obj(f'pl_fpst_{fx}', _pl_sh('pl_fpst', lambda: g_box(0.14, 1.38, 0.14)), _M_WOOD_DK,
            (x_p, 0.69, -5.2), parent=_G_PL, ink=0.007, share='pl_fpst')
    for pk in range(3):
        px = x_p + (pk - 1) * 0.28
        obj(f'pl_fpk_{fx}_{pk}', _pl_sh('pl_fpk', lambda: g_rbox(0.16, 1.24, 0.05, 0.01, 2)), _M_WOOD_F,
            (px, 0.62, -5.14), parent=_G_PL, ink=0.004, share='pl_fpk')
for ry in (0.36, 0.96):
    obj(f'pl_frl_{ry}', g_box(23.5, 0.09, 0.07), _M_WOOD_DK, (0, ry, -5.20), parent=_G_PL, ink=0.005)

# ---------------- Background Architecture: Red-Brick Schoolhouse + Pastel Suburban Houses + Lush Trees ----------------
# 1. Classic Red-Brick Schoolhouse (x=-4.8, z=-10.8)
_SCH = grp('pl_school', (-4.8, 0, -10.8), (0, 0.12, 0), _G_PL)
obj('sch_body', g_box(6.4, 3.8, 4.4), mat_tex('play_brick', rep=(4, 2), rough=0.72), (0, 1.9, 0), parent=_SCH, ink=0.016)
# Pitched Roof (2 sloped planes / wedge prisms)
obj('sch_rf_f', g_box(6.8, 0.24, 3.2), _M_ROOF_G, (0, 4.55, 1.12), (0.56, 0, 0), _SCH, ink=0.012)
obj('sch_rf_b', g_box(6.8, 0.24, 3.2), _M_ROOF_G, (0, 4.55, -1.12), (-0.56, 0, 0), _SCH, ink=0.012)
# White Bell Cupola + Clock Face on Roof
obj('sch_cup_b', g_box(1.3, 1.25, 1.3), _M_WHITE_P, (0, 5.45, 0.1), parent=_SCH, ink=0.01)
obj('sch_cup_r', g_cone(1.05, 1.05, 4), _M_ROOF_R, (0, 6.58, 0.1), (0, math.pi / 4, 0), _SCH, ink=0.01)
obj('sch_clk', g_cyl(0.42, 0.42, 0.08, 18), _M_WHITE_P, (0, 5.50, 0.78), (P2, 0, 0), _SCH, ink=0.006)
obj('sch_clk_h', g_box(0.05, 0.26, 0.03), _M_DARK_M, (0, 5.58, 0.83), parent=_SCH, ink=0)
obj('sch_clk_m', g_box(0.22, 0.05, 0.03), _M_DARK_M, (0.09, 5.50, 0.83), parent=_SCH, ink=0)
# White-trimmed Multi-Pane Windows & Panelled Double Front Door + Steps
for wx in (-2.1, 2.1):
    for wy in (1.45, 2.85):
        obj(f'sch_wf_{wx}_{wy}', _pl_sh('sch_wf', lambda: g_box(1.18, 1.02, 0.12)), _M_WHITE_P, (wx, wy, 2.22), parent=_SCH, ink=0.006, share='sch_wf')
        obj(f'sch_wg_{wx}_{wy}', _pl_sh('sch_wg', lambda: g_box(0.96, 0.82, 0.14)), _M_WIN_B, (wx, wy, 2.23), parent=_SCH, ink=0, share='sch_wg')
        obj(f'sch_wm1_{wx}_{wy}', _pl_sh('sch_wm1', lambda: g_box(0.06, 0.84, 0.16)), _M_WHITE_P, (wx, wy, 2.24), parent=_SCH, ink=0, share='sch_wm1')
        obj(f'sch_wm2_{wx}_{wy}', _pl_sh('sch_wm2', lambda: g_box(0.98, 0.06, 0.16)), _M_WHITE_P, (wx, wy, 2.24), parent=_SCH, ink=0, share='sch_wm2')
obj('sch_door_f', g_box(1.65, 2.25, 0.14), _M_WHITE_P, (0, 1.15, 2.22), parent=_SCH, ink=0.008)
obj('sch_door', g_box(1.38, 2.05, 0.16), _M_WOOD_DK, (0, 1.08, 2.24), parent=_SCH, ink=0.006)
obj('sch_awning', g_rbox(2.15, 0.16, 0.88, 0.03, 2), _M_WHITE_P, (0, 2.38, 2.55), (0.15, 0, 0), _SCH, ink=0.008)

# 2. Cheerful Pastel Neighborhood Houses (Butter-Yellow, Pastel Mint, Soft Coral)
def _build_house(parent, name, x, z, ry, body_col, roof_col, shut_col):
    hg = grp(name, (x, 0, z), (0, ry, 0), parent)
    obj(name + '_b', g_box(4.2, 3.1, 3.6), mat_toon(body_col, 0.68), (0, 1.55, 0), parent=hg, ink=0.014)
    # Pitched Roof + Brick Chimney
    obj(name + '_rf1', g_box(4.6, 0.22, 2.75), mat_toon(roof_col, 0.65), (0, 3.72, 0.92), (0.58, 0, 0), hg, ink=0.01)
    obj(name + '_rf2', g_box(4.6, 0.22, 2.75), mat_toon(roof_col, 0.65), (0, 3.72, -0.92), (-0.58, 0, 0), hg, ink=0.01)
    obj(name + '_chm', g_box(0.55, 1.45, 0.55), _M_ROOF_R, (1.25, 4.15, -0.35), parent=hg, ink=0.008)
    # Front Door + Porch Steps + Windows with Colored Shutters
    obj(name + '_dr', g_box(0.88, 1.75, 0.12), mat_toon(shut_col), (0, 0.88, 1.82), parent=hg, ink=0.006)
    obj(name + '_pr', g_box(1.55, 0.14, 0.85), _M_WHITE_P, (0, 1.92, 2.15), (0.14, 0, 0), hg, ink=0.006)
    for sx in (-1.28, 1.28):
        obj(f'{name}_wf_{sx}', g_box(0.86, 0.86, 0.12), _M_WHITE_P, (sx, 1.95, 1.82), parent=hg, ink=0.005)
        obj(f'{name}_wg_{sx}', g_box(0.68, 0.68, 0.14), _M_WIN_B, (sx, 1.95, 1.83), parent=hg, ink=0)
        for shx in (-0.54, 0.54):
            obj(f'{name}_sh_{sx}_{shx}', g_box(0.22, 0.86, 0.10), mat_toon(shut_col), (sx + shx, 1.95, 1.82), parent=hg, ink=0.004)

_build_house(_G_PL, 'pl_h1',  1.4, -11.4, -0.06, '#ffe58f', '#4b73b8', '#2f5ba8')
_build_house(_G_PL, 'pl_h2',  6.9, -10.5, -0.18, '#a8e6be', '#c95140', '#2b8a5a')
_build_house(_G_PL, 'pl_h3', -10.4, -10.2, 0.22, '#ffc2b8', '#5b6578', '#cf4848')

# 3. Lush Stylized Cartoon Trees framing the park & neighborhood
for ti, (tx, tz, sc) in enumerate([(-7.4, -6.5, 1.2), (-0.8, -6.8, 1.05), (4.6, -6.4, 1.15), (8.6, -6.0, 1.25), (-9.2, -3.5, 1.1)]):
    tg = grp(f'pl_tree_{ti}', (tx, 0, tz), (0, ti * 0.8, 0), _G_PL)
    obj(f'pl_ttr_{ti}', g_cyl(0.22 * sc, 0.30 * sc, 2.2 * sc, 10), _M_TRUNK, (0, 1.1 * sc, 0), parent=tg, ink=0.01)
    for li, (lx, ly, lz, lr, col) in enumerate([
        (0.0, 2.85, 0.0, 1.12, _M_GRASS_L), (-0.68, 2.45, 0.28, 0.82, _M_GRASS_D),
        (0.66, 2.50, -0.22, 0.85, _M_GRASS_L), (0.08, 3.45, -0.15, 0.78, _M_GRASS_L)
    ]):
        obj(f'pl_tlf_{ti}_{li}', _pl_sh(f'ptl_{li}', lambda r=lr: g_sphere(r, 12, 8)), col,
            (lx * sc, ly * sc, lz * sc), parent=tg, ink=0.01, share=f'ptl_{li}', smooth=True)

# 4. Drifting Fluffy White Clouds + Flying Cartoon Bluebird Overhead
_PL_CLOUDS = []
for ci, (cx, cy, cz, sc) in enumerate([
    (-9.0, 8.2, -14.5, 1.3), (-2.0, 9.0, -16.0, 1.5), (4.8, 8.0, -14.0, 1.25), (10.5, 9.2, -15.5, 1.35)
]):
    cg = grp(f'pl_cld_{ci}', (cx, cy, cz), parent=_G_PL)
    for bi, (bx, by, br) in enumerate([(0, 0, 0.95), (-0.9, -0.14, 0.70), (0.9, -0.10, 0.72), (0.3, 0.42, 0.62)]):
        obj(f'pl_cb_{ci}_{bi}', _pl_sh(f'pcl_{bi}', lambda r=br: g_sphere(r, 12, 8)), _M_CLOUD_P,
            (bx * sc, by * sc, 0), parent=cg, ink=0, share=f'pcl_{bi}', smooth=True, shadow=False)
    _PL_CLOUDS.append((cg, cx, cy, cz, 0.03 + (ci % 2) * 0.014))

# Colorful Flying Bluebird circling across the sunny sky
_PL_BIRD = grp('pl_bird', (0, 5.2, -6.0), parent=_G_PL)
_bb = obj('pl_bd_b', g_sphere(0.14, 12, 8), _M_BLUE_PL, parent=_PL_BIRD, ink=0.006, smooth=True)
_bb.scale = (1.35, 0.85, 0.85)
obj('pl_bd_bk', g_cone(0.04, 0.12, 8), _M_SLIDE_Y, (0.20, 0.02, 0), (0, 0, -P2), _PL_BIRD, ink=0.003)
_PL_BWINGS = []
for sz in (-1, 1):
    wg = grp(f'pl_bw_{sz}', (0, 0.03, sz * 0.09), parent=_PL_BIRD)
    obj(f'pl_bwm_{sz}', g_rbox(0.16, 0.035, 0.36, 0.01, 2), mat_toon('#46a8ff'), (0, 0, sz * 0.17), parent=wg, ink=0.004)
    _PL_BWINGS.append((wg, sz))

# ---------------- HERO 3D FOOTBALL at (0.0, 0.65, -0.3) + Golden Aura Rings (`ball_glow`) ----------------
_PL_BALL = grp('pl_hero_ball', (0.0, 0.65, -0.3), (0.18, 0.35, 0.25), _G_PL)
# Sculpted Prolate Spheroid Pigskin Oval (elongated along local X)
_fb_bm = g_sphere(0.18, 22, 14)
for v in _fb_bm.verts:
    # Classic pointed American football taper!
    x = v.co.x / 0.18
    taper = 1.0 - 0.18 * (x * x)
    v.co.x *= 1.52
    v.co.y *= 0.88 * taper
    v.co.z *= 0.88 * taper
obj('pl_fb_body', _fb_bm, _M_LEATHER, parent=_PL_BALL, ink=0.010, smooth=True)
# 2 Raised White End-Stripe Rings fitted around the football taper
for sx in (-0.155, 0.155):
    obj(f'pl_fb_str_{sx}', g_torus(0.124, 0.014, 24, 8), _M_WHITE_P, (sx, 0, 0), (0, P2, 0), _PL_BALL, ink=0.002)
# White Leather Spine Strip + 5 Raised White Cross-Laces on top (+y)
obj('pl_fb_spine', g_rbox(0.18, 0.018, 0.022, 0.006, 2), _M_WHITE_P, (0, 0.154, 0), parent=_PL_BALL, ink=0.002)
for li in range(5):
    lx = -0.072 + li * 0.036
    obj(f'pl_fb_lc_{li}', g_rbox(0.014, 0.020, 0.074, 0.005, 2), _M_WHITE_P, (lx, 0.156, 0), parent=_PL_BALL, ink=0.002)

# Glowing Golden Aura Rings & Orbiting Star-Sparks (revealed smoothly when f >= ev('ball_glow')!)
_PL_AURA = grp('pl_ball_aura', (0.0, 0.65, -0.3), parent=_G_PL)
_PL_AURA_RINGS = []
for ri, (rad, col, rot0) in enumerate([
    (0.36, _M_GOLD_GL, (0.35, 0.2, 0.0)),
    (0.48, _M_GOLD_OR, (1.35, -0.3, 0.4)),
    (0.60, _M_GOLD_GL, (0.85, 0.5, -0.3)),
]):
    ro = obj(f'pl_aring_{ri}', g_torus(rad, 0.020, 32, 8), col, (0, 0, 0), rot0, _PL_AURA, ink=0, shadow=False)
    _PL_AURA_RINGS.append((ro, rot0, 0.08 * (1 if ri % 2 == 0 else -1)))

_PL_SPARKS = []
for si in range(8):
    so = obj(f'pl_aspk_{si}', _pl_sh('pl_aspk', lambda: g_octa(0.055)), _M_GOLD_GL, parent=_PL_AURA, ink=0, share='pl_aspk', shadow=False)
    _PL_SPARKS.append((so, si))

# ---------------- Per-Frame Deterministic Animation + Event `ball_glow` ----------------
def anim_playground(f):
    # Swings gently sway back and forth in the breeze
    for piv, si in _PL_SWINGS:
        piv.rotation_euler = (0.24 * math.sin(f * 0.075 + si * 2.1), 0.0, 0.0)

    # Drifting clouds & circling bluebird
    for cg, cx, cy, cz, spd in _PL_CLOUDS:
        nx = ((cx + f * spd + 20.0) % 40.0) - 20.0
        cg.location = (nx, cy, cz)
    ang_b = f * 0.048
    _PL_BIRD.location = (3.4 * math.cos(ang_b), 5.3 + 0.35 * math.sin(f * 0.11), -6.5 + 1.8 * math.sin(ang_b))
    _PL_BIRD.rotation_euler = (0.0, -ang_b + P2, 0.14 * math.sin(ang_b))
    flap = 0.62 * math.sin(f * 0.45)
    for wg, sz_w in _PL_BWINGS:
        wg.rotation_euler = (sz_w * flap, 0, 0)

    # Hero 3D Football hovering/bouncing cleanly at (0.0, 0.65, -0.3) + Golden Aura on `ball_glow`!
    g_prog = smooth01(prog(f, 'ball_glow', 12))
    glow_on = f >= ev('ball_glow')
    by = 0.65 + 0.055 * abs(math.sin(f * 0.12)) + 0.14 * g_prog
    _PL_BALL.location = (0.0, by, -0.3)
    _PL_BALL.rotation_euler = (0.20 + 0.12 * math.sin(f * 0.07), f * (0.035 + 0.045 * g_prog), 0.24 + 0.08 * math.cos(f * 0.09))

    # Golden aura rings & star-sparks
    _PL_AURA.location = (0.0, by, -0.3)
    show(_PL_AURA, glow_on)
    if glow_on:
        pulse = (0.94 + 0.10 * math.sin(f * 0.24)) * max(0.05, g_prog)
        for ro, rot0, spd in _PL_AURA_RINGS:
            ro.rotation_euler = (rot0[0] + f * spd * 0.5, rot0[1] + f * spd, rot0[2] + f * spd * 0.7)
            ro.scale = (pulse, pulse, pulse)
        for so, si in _PL_SPARKS:
            a = f * 0.09 + si * (math.pi * 2 / 8)
            r = (0.42 + 0.16 * math.sin(f * 0.15 + si)) * max(0.1, g_prog)
            so.location = (r * math.cos(a), 0.22 * math.sin(f * 0.18 + si * 1.4), r * math.sin(a))
            sc = (0.7 + 0.5 * math.sin(f * 0.28 + si * 2.1)) * max(0.1, g_prog)
            so.scale = (sc, sc, sc)

ANIM['playground'] = anim_playground

# Preview cameras (WORLD coords: add SET_X['playground'] = 640)
_SX9 = SET_X['playground']
PREVIEW_CAMS['playground'] = [
    # 0: Wide 9:16 playground establishing shot (hero football + Kid Jensen anchor + waiting kids zone + NO BALL = NO GAME sign + slide/swings + schoolhouse/houses!)
    {'pos': [_SX9 + 0.25, 1.75, 4.65], 'look': [_SX9 + 0.0, 1.35, -2.5], 'fov': 48, 'pf': 14},
    # 1: Closer Hero 3D Football & Kid Jensen shot (great to verify `--ev ball_glow=0 --pf 24`!)
    {'pos': [_SX9 + 0.55, 1.35, 2.25], 'look': [_SX9 + 0.0, 0.85, -0.6], 'fov': 44, 'pf': 24},
    # 2: Angled park shot showcasing yellow slide, swings, bench, red-brick schoolhouse & pastel houses
    {'pos': [_SX9 - 2.4, 2.05, 3.85], 'look': [_SX9 + 0.8, 1.40, -3.5], 'fov': 50, 'pf': 20},
]

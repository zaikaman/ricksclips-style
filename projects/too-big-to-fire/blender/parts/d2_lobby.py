# Set 2: lobby — Nvidia HQ Grand Atrium Lobby (Lockout Barricade, Vending Machine, 11-Day Calendar, Return)
SET_X['lobby'] = 80
_LB = grp('set_lobby', (SET_X['lobby'], 0, 0))
SETS['lobby'] = _LB
SET_LOOK['lobby'] = (
    '#9ad4fa', 0.9, 2.4, (1.0, 0.96, 0.9),
    {'sun_rot': (42, 0, -25), 'fill': 340, 'exposure': 0.45},
)

# ---- Palette materials (>= 5 vivid hue families: white/cream marble, Nvidia green, crimson vending/calendar, teal sofa, gold padlock/GPU, warm oak) ----
_LB_WHITE = mat_toon('#f5f4ef', 0.42, 0.25)
_LB_CREAM = mat_toon('#ebe5d8', 0.55, 0.18)
_LB_SILVER = mat_toon('#cfd8e0', 0.24, 0.72)
_LB_DARK = mat_toon('#20272e', 0.45, 0.35)
_LB_SLATE = mat_toon('#3b4652', 0.52, 0.28)
_LB_OAK = mat_toon('#b87c45', 0.55, 0.18)
_LB_WALNUT = mat_toon('#6e4427', 0.5, 0.22)
_LB_NVG = mat_toon('#76b900', 0.32, 0.38, '#76b900', 0.22)
_LB_NVG_EMIT = mat_emit('#8cf000', 2.6)
_LB_WARM_EMIT = mat_emit('#fff3cc', 2.4)
_LB_SKY_EMIT = mat_emit('#b5e4ff', 1.65)
_LB_TEAL = mat_toon('#246e87', 0.62, 0.16)
_LB_RED = mat_toon('#d62626', 0.3, 0.48)
_LB_CORAL = mat_toon('#e85a48', 0.55, 0.15)
_LB_YELLOW = mat_toon('#f5c42f', 0.4, 0.28)
_LB_GOLD = mat_toon('#ebb936', 0.2, 0.88, '#ffd24d', 0.18)
_LB_STEEL = mat_toon('#77838f', 0.26, 0.82)
_LB_GLASS_D = mat_toon('#82d3f7', 0.08, 0.75, '#9be0ff', 0.22)
_LB_LEAF1 = mat_toon('#3e9941', 0.65, 0.1)
_LB_LEAF2 = mat_toon('#5cb84b', 0.62, 0.1)
_LB_LEAF3 = mat_toon('#2c7838', 0.7, 0.08)
_LB_TRUNK = mat_toon('#6b4528', 0.78, 0.08)
_LB_TERRA = mat_toon('#c96842', 0.55, 0.18)

_LB_FLOOR_M = mat_tex('lobby_floor', rep=(5, 4), rough=0.35)
_LB_WALL_M = mat_tex('lobby_wall_panel', rep=(3, 2), rough=0.58)
_LB_LOGO_M = text_mat('lobby_logo', '#76b900')
_LB_TICK_M = text_mat('lobby_ticker', '#111a20')
_LB_VEND_M = text_mat('lobby_vending', '#d62626')
_LB_NEVER_M = text_mat('lobby_never', '#c48947')
_LB_DAY1_M = text_mat('lobby_day1', '#fdfbf5')
_LB_DAY5_M = text_mat('lobby_day5', '#fdfbf5')
_LB_DAY11_M = text_mat('lobby_day11', '#fff8e3')
_LB_MON_M = text_mat('lobby_monitor', '#0e1d26')
_LB_PLAQ_M = text_mat('lobby_gpu_plaque', '#181c20')
_LB_EXIT_M = text_mat('lobby_exit_sign', '#162126')
_LB_MAG_M = text_mat('hq_magazines', '#e6b822')

# ---- Room Shell (w=13, d=11, h=5.5 — NEVER name ceiling NOCEIL!) ----
# Terrazzo/marble floor + inlaid central entrance runway strip
obj('lb_floor', g_plane(13.0, 11.0), _LB_FLOOR_M, (0, 0, 0), (-P2, 0, 0), _LB, ink=0)
obj('lb_runway', g_box(2.55, 0.012, 8.8), mat_toon('#d7d2c6', 0.42), (0, 0.006, -0.5), parent=_LB, ink=0)
for sx in (-1.34, 1.34):
    obj('lb_rw_g', g_box(0.11, 0.014, 8.8), _LB_NVG, (sx, 0.007, -0.5), parent=_LB, ink=0)
# Entrance doormat right inside doors
obj('lb_mat', g_box(2.35, 0.018, 0.95), _LB_SLATE, (0, 0.009, -4.35), parent=_LB, ink=0.004)

# Left, Right & Front Back-closure Walls (warm architectural stone panels + dark baseboards)
obj('lb_wall_l', g_plane(11.0, 5.5), _LB_WALL_M, (-6.5, 2.75, 0), (0, P2, 0), _LB, ink=0)
obj('lb_wall_r', g_plane(11.0, 5.5), _LB_WALL_M, (6.5, 2.75, 0), (0, -P2, 0), _LB, ink=0)
obj('lb_wall_f', g_plane(13.0, 5.5), _LB_WALL_M, (0, 2.75, 5.5), (0, math.pi, 0), _LB, ink=0)
# Dark baseboards & crown trim along side walls
for sx in (-1, 1):
    obj('lb_bb', g_box(0.08, 0.22, 11.0), _LB_DARK, (sx * 6.46, 0.11, 0), parent=_LB, ink=0.006)
    obj('lb_crn', g_box(0.28, 0.24, 11.0), _LB_WHITE, (sx * 6.36, 5.38, 0), parent=_LB, ink=0.008)
    # Vertical oak acoustic slat bays along side walls for architectural richness
    for z in (-3.6, -3.2, -2.8, 0.6, 1.0, 1.4, 1.8):
        obj('lb_slat', g_box(0.07, 4.9, 0.14), _LB_OAK, (sx * 6.44, 2.6, z), parent=_LB, ink=0.004, share='lb_slat')

# Visible Architectural Coffered Skylight Ceiling (y=5.5..6.25 — NOT named NOCEIL!)
# Perimeter soffit slabs around central skylight opening (x=-4.2..4.2, z=-3.6..3.0)
obj('lb_ceil_l', g_box(2.3, 0.35, 11.0), _LB_WHITE, (-5.35, 5.5, 0), parent=_LB, ink=0.008)
obj('lb_ceil_r', g_box(2.3, 0.35, 11.0), _LB_WHITE, (5.35, 5.5, 0), parent=_LB, ink=0.008)
obj('lb_ceil_b', g_box(8.6, 0.35, 1.9), _LB_WHITE, (0, 5.5, -4.55), parent=_LB, ink=0.008)
obj('lb_ceil_f', g_box(8.6, 0.35, 2.5), _LB_WHITE, (0, 5.5, 4.25), parent=_LB, ink=0.008)
# Glowing skylight glass roof & crisp white structural cross-beams
obj('lb_sky_gl', g_plane(8.6, 6.8), _LB_SKY_EMIT, (0, 6.18, -0.3), (P2, 0, 0), _LB, ink=0, shadow=False)
for bx in (-4.2, -1.4, 1.4, 4.2):
    obj('lb_beam_z', g_box(0.22, 0.56, 6.8), _LB_WHITE, (bx, 5.82, -0.3), parent=_LB, ink=0.008)
for bz in (-3.6, -1.4, 0.8, 3.0):
    obj('lb_beam_x', g_box(8.6, 0.56, 0.22), _LB_WHITE, (0, 5.82, bz), parent=_LB, ink=0.008)
# Recessed warm cove strip lights along skylight perimeter + 4 sleek suspended halo pendant lamps
for sx in (-4.28, 4.28):
    obj('lb_cove', g_box(0.08, 0.08, 6.6), _LB_WARM_EMIT, (sx, 5.34, -0.3), parent=_LB, ink=0)
for px, pz in [(-2.6, -1.8), (2.6, -1.8), (-2.6, 1.2), (2.6, 1.2)]:
    obj('lb_pcab', g_cyl(0.015, 0.015, 1.15, 6), _LB_DARK, (px, 5.18, pz), parent=_LB, ink=0, share='lb_pcab')
    obj('lb_phalo', g_torus(0.42, 0.045, 24, 8), _LB_WARM_EMIT, (px, 4.58, pz), (P2, 0, 0), _LB, ink=0.005, smooth=True, share='lb_phalo')
    obj('lb_ptrim', g_torus(0.45, 0.025, 24, 6), _LB_DARK, (px, 4.62, pz), (P2, 0, 0), _LB, ink=0, smooth=True, share='lb_ptrim')

# ---- Back Atrium Glass Wall (z=-5.2) + Bright Sunlit Exterior World Outside! ----
# Low granite spandrel wall left & right of doorway
for sx in (-1, 1):
    obj('lb_spand', g_box(5.15, 0.42, 0.28), _LB_SLATE, (sx * 3.92, 0.21, -5.2), parent=_LB, ink=0.008)
    # Subtle glass tint left/right atrium windows (let sunlight & trees shine through!)
    obj('lb_win_m1', g_box(0.14, 5.1, 0.24), _LB_WHITE, (sx * 4.55, 2.85, -5.18), parent=_LB, ink=0.006)
    obj('lb_win_h1', g_box(5.15, 0.14, 0.24), _LB_WHITE, (sx * 3.92, 2.95, -5.18), parent=_LB, ink=0.006)
    obj('lb_win_h2', g_box(5.15, 0.14, 0.24), _LB_WHITE, (sx * 3.92, 5.18, -5.18), parent=_LB, ink=0.006)
# Entrance Portal Frame + Transom + Glowing "MAIN ENTRANCE" Sign
for sx in (-1.28, 1.28):
    obj('lb_dpost', g_box(0.18, 5.35, 0.34), _LB_SILVER, (sx, 2.68, -5.06), parent=_LB, ink=0.008)
obj('lb_dhead', g_box(2.74, 0.22, 0.36), _LB_SILVER, (0, 2.91, -5.06), parent=_LB, ink=0.008)
obj('lb_exit_bk', g_rbox(2.15, 0.46, 0.12, 0.03, 2), _LB_DARK, (0, 3.35, -4.96), parent=_LB, ink=0.008)
obj('lb_exit_f', g_plane(2.04, 0.4), _LB_EXIT_M, (0, 3.35, -4.89), parent=_LB, ink=0)
# Crisp white structural pillars flanking doors (Right pillar at x=2.3 mounts the Giant Wall Calendar!)
obj('lb_pil_r', g_box(0.68, 5.5, 0.46), _LB_WHITE, (2.3, 2.75, -4.74), parent=_LB, ink=0.012)
obj('lb_pil_rb', g_box(0.76, 0.22, 0.52), _LB_DARK, (2.3, 0.11, -4.74), parent=_LB, ink=0.006)
obj('lb_pil_l', g_box(0.56, 5.5, 0.46), _LB_WHITE, (-2.12, 2.75, -4.74), parent=_LB, ink=0.012)
obj('lb_pil_lb', g_box(0.64, 0.22, 0.52), _LB_DARK, (-2.12, 0.11, -4.74), parent=_LB, ink=0.006)

# Bright Exterior Plaza, Sunlit Lawn, Distant Building & Trees visible through Atrium Glass!
obj('lb_ext_pl', g_plane(32, 16), mat_toon('#e3dac8', 0.65), (0, -0.04, -12.5), (-P2, 0, 0), _LB, ink=0)
obj('lb_ext_gr', g_plane(40, 14), mat_toon('#5bb34b', 0.78), (0, -0.02, -16.0), (-P2, 0, 0), _LB, ink=0)
# Distant Silicon Valley campus buildings outside glass
for bx, bz, bw, bh, col in [(-7.5, -17.5, 5.0, 9.5, '#eef5fa'), (0.5, -20.0, 6.5, 11.5, '#e2eef7'), (8.2, -17.0, 5.2, 8.8, '#f5ebd8')]:
    obj('lb_ext_b', g_box(bw, bh, 3.0), mat_toon(col, 0.6), (bx, bh / 2 - 0.1, bz), parent=_LB, ink=0.014, shadow=False)
    obj('lb_ext_bw', g_box(bw * 0.85, bh * 0.6, 0.1), mat_toon('#7bc7f0', 0.25, 0.5, '#9ce0ff', 0.2), (bx, bh * 0.55, bz + 1.54), parent=_LB, ink=0, shadow=False)
# Sunlit exterior trees visible outside windows
_LB_TREES = []
def _lb_ext_tree(x, z, s=1.0):
    tg = grp('lb_etree', (x, 0, z), parent=_LB)
    obj('et_tr', g_cyl(0.14 * s, 0.2 * s, 1.9 * s, 10), _LB_TRUNK, (0, 0.95 * s, 0), parent=tg, ink=0.008)
    cr = grp('et_cr', (0, 2.0 * s, 0), parent=tg)
    for ox, oy, oz, r, m in [(0, 0.4, 0, 0.9, _LB_LEAF1), (-0.55, 0.15, 0.2, 0.66, _LB_LEAF3), (0.55, 0.2, -0.15, 0.68, _LB_LEAF2), (0, 0.9, 0, 0.58, _LB_LEAF2)]:
        obj('et_lf', g_sphere(r * s, 10, 8), m, (ox * s, oy * s, oz * s), parent=cr, ink=0.008, smooth=True, shadow=False)
    _LB_TREES.append((cr, x * 0.8 + z))

for ex, ez, es in [(-4.8, -8.8, 1.1), (-1.8, -11.5, 1.0), (2.4, -10.8, 1.05), (5.4, -8.6, 1.15)]:
    _lb_ext_tree(ex, ez, es)

# ---- Animated Double Glass Front Doors (x=0, y=0..2.8, z=-5.0) ----
_LB_DOOR_L = grp('lb_door_l', (-1.2, 0, -5.0), parent=_LB)
_LB_DOOR_R = grp('lb_door_r', (1.2, 0, -5.0), parent=_LB)
for g_d, s in [(_LB_DOOR_L, 1), (_LB_DOOR_R, -1)]:
    cx = s * 0.59
    obj('ld_fo', g_box(0.09, 2.78, 0.09), _LB_SILVER, (s * 0.045, 1.39, 0), parent=g_d, ink=0.006)
    obj('ld_fi', g_box(0.09, 2.78, 0.09), _LB_SILVER, (s * 1.135, 1.39, 0), parent=g_d, ink=0.006)
    obj('ld_ft', g_box(1.18, 0.1, 0.09), _LB_SILVER, (cx, 2.73, 0), parent=g_d, ink=0.006)
    obj('ld_fb', g_box(1.18, 0.24, 0.09), _LB_DARK, (cx, 0.12, 0), parent=g_d, ink=0.006)
    obj('ld_mg', g_box(1.06, 0.08, 0.095), _LB_NVG, (cx, 1.38, 0), parent=g_d, ink=0.004)
    obj('ld_gl', g_box(1.02, 2.44, 0.03), _LB_GLASS_D, (cx, 1.44, 0), parent=g_d, ink=0, shadow=False)
    # Chunky chrome vertical handles on inside (+Z) and outside (-Z)
    for hz in (-0.09, 0.1):
        obj('ld_hdl', g_cyl(0.026, 0.026, 0.68, 10), _LB_SILVER, (s * 0.99, 1.38, hz), parent=g_d, ink=0.005)
        for hy in (1.08, 1.68):
            obj('ld_hbr', g_cyl(0.02, 0.02, 0.09, 8), _LB_DARK, (s * 0.99, hy, hz * 0.52), (P2, 0, 0), g_d, ink=0)

# ---- Left Side: Reception Desk (x=-3.8, z=-1.6) + Glowing NVIDIA Wall Logo ----
_REC = grp('lb_reception', (-3.95, 0, -1.6), (0, 0.12, 0), _LB)
obj('rc_base', g_rbox(1.25, 0.96, 2.85, 0.05, 2), _LB_WHITE, (0, 0.48, 0), parent=_REC, ink=0.012)
obj('rc_led', g_box(1.29, 0.09, 2.78), _LB_NVG_EMIT, (0, 0.12, 0), parent=_REC, ink=0)
obj('rc_top', g_rbox(1.38, 0.08, 2.98, 0.025, 2), _LB_CREAM, (0, 0.99, 0), parent=_REC, ink=0.008)
# Oak slat decorative front facing center (+X)
for k in range(9):
    obj('rc_slat', g_box(0.04, 0.72, 0.16), _LB_OAK, (0.64, 0.54, -1.12 + k * 0.28), parent=_REC, ink=0.004, share='rc_slat')
# Raised privacy riser + Dual Glowing Monitors + Phone + Plant + Mug
obj('rc_riser', g_rbox(0.32, 0.24, 1.45, 0.03, 2), _LB_WHITE, (0.42, 1.14, 0), parent=_REC, ink=0.008)
for mz, mry in [(-0.34, 0.18), (0.34, -0.18)]:
    mg = grp('rc_mon', (-0.06, 1.03, mz), (0, P2 + mry, 0), _REC)
    obj('rm_st', g_cyl(0.03, 0.04, 0.34, 8), _LB_DARK, (0, 0.17, 0), parent=mg, ink=0.004)
    obj('rm_fr', g_rbox(0.58, 0.36, 0.05, 0.02, 2), _LB_DARK, (0, 0.38, 0), parent=mg, ink=0.006)
    obj('rm_sc', g_plane(0.53, 0.31), _LB_MON_M, (0, 0.38, 0.03), parent=mg, ink=0)
# Desk phone, mug, pen cup, small desk plant
obj('rc_ph', g_rbox(0.2, 0.08, 0.22, 0.02, 2), _LB_DARK, (0.1, 1.07, 0.92), parent=_REC, ink=0.005)
obj('rc_hand', g_rbox(0.06, 0.05, 0.24, 0.02, 2), _LB_SLATE, (0.04, 1.13, 0.92), parent=_REC, ink=0.004)
obj('rc_mug', g_cyl(0.045, 0.04, 0.11, 10), _LB_CORAL, (0.16, 1.09, -0.88), parent=_REC, ink=0.004)
obj('rc_pot', g_cyl(0.09, 0.07, 0.14, 10), _LB_TERRA, (0.15, 1.1, -1.18), parent=_REC, ink=0.005)
obj('rc_pl', g_sphere(0.14, 10, 8), _LB_LEAF2, (0.15, 1.25, -1.18), parent=_REC, ink=0.005, smooth=True)
# Receptionist ergonomic chair behind desk
_RCH = grp('rc_chair', (-1.02, 0, -0.1), (0, 0.25, 0), _REC)
obj('ch_base', g_cyl(0.28, 0.3, 0.06, 10), _LB_DARK, (0, 0.05, 0), parent=_RCH, ink=0.005)
obj('ch_stem', g_cyl(0.04, 0.04, 0.44, 8), _LB_SILVER, (0, 0.28, 0), parent=_RCH, ink=0.004)
obj('ch_seat', g_rbox(0.48, 0.09, 0.48, 0.03, 2), _LB_TEAL, (0, 0.5, 0), parent=_RCH, ink=0.006)
obj('ch_back', g_rbox(0.1, 0.58, 0.46, 0.03, 2), _LB_TEAL, (-0.22, 0.82, 0), parent=_RCH, ink=0.006)

# Glowing Green "NVIDIA" Wall Logo behind reception desk (left wall x=-6.35)
_LOGO_G = grp('lb_logo_g', (-6.36, 2.75, -1.6), (0, P2, 0), _LB)
obj('lg_frame', g_rbox(3.45, 1.12, 0.16, 0.04, 2), _LB_DARK, (0, 0, -0.02), parent=_LOGO_G, ink=0.01)
obj('lg_face', g_plane(3.32, 1.02), _LB_LOGO_M, (0, 0, 0.07), parent=_LOGO_G, ink=0)
obj('lg_glow', g_box(3.52, 1.18, 0.05), _LB_NVG_EMIT, (0, 0, -0.07), parent=_LOGO_G, ink=0)

# Espresso / Refreshment bar tucked against far-left wall (x=-5.75, z=1.45)
_BAR = grp('lb_bar', (-5.85, 0, 1.45), (0, P2, 0), _LB)
obj('bar_cab', g_rbox(1.5, 0.88, 0.65, 0.04, 2), _LB_WALNUT, (0, 0.44, 0), parent=_BAR, ink=0.009)
obj('bar_top', g_box(1.56, 0.06, 0.7), _LB_WHITE, (0, 0.91, 0), parent=_BAR, ink=0.006)
obj('bar_mach', g_rbox(0.38, 0.44, 0.34, 0.03, 2), _LB_RED, (-0.36, 1.16, -0.05), parent=_BAR, ink=0.007)
obj('bar_wc', g_cyl(0.16, 0.16, 0.44, 12), _LB_GLASS_D, (0.42, 1.16, -0.04), parent=_BAR, ink=0.006)
for cx in (0.04, 0.16):
    obj('bar_cup', g_cyl(0.04, 0.035, 0.1, 8), _LB_YELLOW, (cx, 0.99, 0.12), parent=_BAR, ink=0.004)

# ---- Right Side: Modern Lounge Sofa + Coffee Table + Rotating Gold/Green GPU Display Pedestal ----
_SOFA = grp('lb_sofa', (5.05, 0, -0.45), (0, -P2 - 0.18, 0), _LB)
obj('sf_base', g_rbox(2.35, 0.36, 0.92, 0.06, 2), _LB_TEAL, (0, 0.32, 0), parent=_SOFA, ink=0.012)
obj('sf_back', g_rbox(2.35, 0.62, 0.26, 0.06, 2), _LB_TEAL, (0, 0.68, -0.34), parent=_SOFA, ink=0.012)
for sx in (-1.06, 1.06):
    obj('sf_arm', g_rbox(0.24, 0.48, 0.92, 0.05, 2), _LB_TEAL, (sx, 0.56, 0), parent=_SOFA, ink=0.01)
for sx in (-1.0, 1.0):
    for sz in (-0.34, 0.34):
        obj('sf_leg', g_cyl(0.035, 0.025, 0.18, 8), _LB_OAK, (sx, 0.09, sz), parent=_SOFA, ink=0.004)
# Colorful throw pillows (yellow & coral — extra hue pops!)
obj('sf_pil1', g_rbox(0.38, 0.36, 0.16, 0.06, 2), _LB_YELLOW, (-0.72, 0.64, -0.14), (0.15, 0.25, 0.12), _SOFA, ink=0.007)
obj('sf_pil2', g_rbox(0.38, 0.36, 0.16, 0.06, 2), _LB_CORAL, (0.72, 0.64, -0.14), (0.15, -0.25, -0.1), _SOFA, ink=0.007)

# Low walnut-and-glass coffee table with mugs & magazines (keeping staff anchors clear!)
_CTAB = grp('lb_ctable', (3.72, 0, -0.22), (0, -0.18, 0), _LB)
obj('ct_top', g_rbox(0.76, 0.06, 1.28, 0.025, 2), _LB_WALNUT, (0, 0.44, 0), parent=_CTAB, ink=0.008)
obj('ct_sh', g_box(0.64, 0.04, 1.12), _LB_OAK, (0, 0.18, 0), parent=_CTAB, ink=0.005)
for sx in (-0.3, 0.3):
    for sz in (-0.52, 0.52):
        obj('ct_leg', g_cyl(0.025, 0.022, 0.44, 8), _LB_DARK, (sx, 0.22, sz), parent=_CTAB, ink=0.004)
obj('ct_mug1', g_cyl(0.046, 0.04, 0.11, 10), _LB_YELLOW, (-0.12, 0.525, 0.28), parent=_CTAB, ink=0.004)
obj('ct_mug2', g_cyl(0.046, 0.04, 0.11, 10), _LB_NVG, (0.14, 0.525, 0.16), parent=_CTAB, ink=0.004)
obj('ct_mag', g_box(0.34, 0.035, 0.26), _LB_WHITE, (0.04, 0.488, -0.26), (0, 0.15, 0), _CTAB, ink=0.004)
obj('ct_magt', g_plane(0.33, 0.25), _LB_MAG_M, (0.04, 0.508, -0.26), (-P2, 0, 0.15), _CTAB, ink=0)

# Glowing Glass GPU Display Pedestal (x=4.15, z=-2.55) with Rotating 3D Gold-and-Green GPU!
_PED = grp('lb_gpu_ped', (4.15, 0, -2.55), (0, -0.42, 0), _LB)
obj('pd_b1', g_rbox(1.08, 0.2, 1.08, 0.03, 2), _LB_DARK, (0, 0.1, 0), parent=_PED, ink=0.01)
obj('pd_b2', g_rbox(0.92, 0.84, 0.92, 0.04, 2), _LB_WHITE, (0, 0.62, 0), parent=_PED, ink=0.01)
obj('pd_ring', g_box(0.96, 0.06, 0.96), _LB_NVG_EMIT, (0, 1.06, 0), parent=_PED, ink=0)
# Engraved GPU brass plaque on pedestal front
obj('pd_plq_b', g_box(0.68, 0.26, 0.05), _LB_GOLD, (0, 0.72, 0.47), (-0.15, 0, 0), _PED, ink=0.005)
obj('pd_plq_f', g_plane(0.62, 0.22), _LB_PLAQ_M, (0, 0.725, 0.5), (-0.15, 0, 0), _PED, ink=0)
# Chrome corner posts & cap of glass showcase vitrine (leaving glass clean/open so GPU gleams!)
for sx in (-0.43, 0.43):
    for sz in (-0.43, 0.43):
        obj('pd_vpost', g_cyl(0.018, 0.018, 1.12, 8), _LB_SILVER, (sx, 1.64, sz), parent=_PED, ink=0.004, share='pd_vpost')
obj('pd_vtop', g_rbox(0.92, 0.06, 0.92, 0.02, 2), _LB_DARK, (0, 2.22, 0), parent=_PED, ink=0.008)
obj('pd_spot', g_cyl(0.18, 0.18, 0.03, 12), _LB_WARM_EMIT, (0, 2.18, 0), parent=_PED, ink=0)

# Hero Rotating 3D Gold-and-Green GPU inside display case!
_LB_GPU = grp('lb_gpu_hero', (0, 1.62, 0), parent=_PED)
obj('gpu_shroud', g_rbox(0.66, 0.28, 0.14, 0.025, 2), _LB_GOLD, (0, 0, 0), parent=_LB_GPU, ink=0.008)
obj('gpu_pcb', g_box(0.68, 0.3, 0.04), _LB_DARK, (0, 0, -0.06), parent=_LB_GPU, ink=0.005)
obj('gpu_led', g_box(0.46, 0.045, 0.15), _LB_NVG_EMIT, (0, 0.145, 0), parent=_LB_GPU, ink=0)
obj('gpu_pins', g_box(0.42, 0.05, 0.03), _LB_GOLD, (-0.06, -0.17, -0.06), parent=_LB_GPU, ink=0.003)
_LB_FANS = []
for fx in (-0.16, 0.16):
    obj('gpu_fring', g_torus(0.1, 0.016, 18, 6), _LB_DARK, (fx, 0, 0.075), parent=_LB_GPU, ink=0.003)
    fg = grp('gpu_fan', (fx, 0, 0.072), parent=_LB_GPU)
    obj('gpu_fhub', g_cyl(0.035, 0.035, 0.02, 10), _LB_NVG_EMIT, (0, 0, 0), (P2, 0, 0), fg, ink=0)
    for b in range(5):
        ang = b * (2 * math.pi / 5)
        obj('gpu_fbl', g_box(0.026, 0.085, 0.01), _LB_DARK, (math.cos(ang) * 0.05, math.sin(ang) * 0.05, 0), (0, 0, ang), fg, ink=0)
    _LB_FANS.append(fg)

# ---- Animated Lobby LED Wall Ticker (upper left & right walls y=4.15) ----
_LB_TICK_DOTS = []
for sx, ry in [(-6.42, P2), (6.42, -P2)]:
    tg = grp('lb_ticker_g', (sx, 4.18, -0.2), (0, ry, 0), _LB)
    obj('tk_fr', g_box(5.6, 0.68, 0.1), _LB_DARK, (0, 0, -0.03), parent=tg, ink=0.008)
    obj('tk_f', g_plane(5.4, 0.56), _LB_TICK_M, (0, 0, 0.03), parent=tg, ink=0)
    # Animated glowing LED bars that sweep across ticker strip every frame
    for k in range(5):
        dot = obj('tk_dot', g_box(0.32, 0.06, 0.04), _LB_NVG_EMIT if k % 2 == 0 else _LB_WARM_EMIT,
                  (-2.0 + k * 1.0, -0.22, 0.04), parent=tg, ink=0)
        _LB_TICK_DOTS.append((dot, k))

# ---- Foreground Parallax: Badge Turnstiles & Swaying Potted Ficus Trees ----
for sx in (-1, 1):
    ts = grp('lb_turnstile', (sx * 3.15, 0, 3.25), parent=_LB)
    obj('ts_b', g_rbox(0.32, 0.98, 1.25, 0.04, 2), _LB_SILVER, (0, 0.49, 0), parent=ts, ink=0.009)
    obj('ts_top', g_rbox(0.34, 0.06, 1.28, 0.02, 2), _LB_DARK, (0, 1.0, 0), parent=ts, ink=0.005)
    obj('ts_pad', g_box(0.18, 0.04, 0.24), _LB_NVG_EMIT, (0, 1.04, 0.42), parent=ts, ink=0)
    # Clear glass swing flap sticking slightly inward (keeping center x=-2.2..2.2 totally clear!)
    obj('ts_gate', g_box(0.55, 0.68, 0.035), _LB_GLASS_D, (-sx * 0.42, 0.62, 0), parent=ts, ink=0.004)

# Potted Ficus Trees (swaying gently in anim_lobby!)
def _lb_ficus(x, z, s=1.0, pot_m=_LB_WHITE):
    fg = grp('lb_ficus', (x, 0, z), parent=_LB)
    obj('fc_pot', g_cyl(0.36 * s, 0.26 * s, 0.62 * s, 14), pot_m, (0, 0.31 * s, 0), parent=fg, ink=0.009)
    obj('fc_rim', g_cyl(0.39 * s, 0.38 * s, 0.08 * s, 14), _LB_DARK, (0, 0.6 * s, 0), parent=fg, ink=0.005)
    obj('fc_tr', g_cyl(0.06 * s, 0.09 * s, 1.25 * s, 8), _LB_TRUNK, (0, 1.12 * s, 0), parent=fg, ink=0.006)
    cr = grp('fc_cr', (0, 1.72 * s, 0), parent=fg)
    for ox, oy, oz, r, m in [(0, 0.32, 0, 0.56, _LB_LEAF1), (-0.32, 0.08, 0.16, 0.4, _LB_LEAF3), (0.34, 0.14, -0.14, 0.42, _LB_LEAF2), (0, 0.68, 0.05, 0.36, _LB_LEAF2)]:
        obj('fc_lf', g_sphere(r * s, 10, 8), m, (ox * s, oy * s, oz * s), parent=cr, ink=0.007, smooth=True)
    _LB_TREES.append((cr, x * 1.1 + z))

_lb_ficus(-5.45, -4.15, 1.05, _LB_TERRA)
_lb_ficus(5.45, -4.15, 1.05, _LB_WHITE)
_lb_ficus(-5.35, 2.85, 0.95, _LB_WHITE)
_lb_ficus(5.35, 2.85, 0.95, _LB_TERRA)

# ---- LOCKOUT BARRICADE PROPS at the Doors (x=0, z=-4.5) ----
# 1. Heavy 3D Steel Chain Links + Giant Gold Padlock
_LB_LOCK = grp('lb_lockout_chain', (0, 1.38, -4.78), parent=_LB)
for i in range(9):
    ang = (i - 4) * 0.14
    lx = (i - 4) * 0.125
    ly = -0.05 * math.cos(ang * 2.2) + 0.06
    obj('ch_lnk', g_torus(0.062, 0.02, 16, 6), _LB_STEEL, (lx, ly, 0.02), (0 if i % 2 == 0 else P2, 0, 0), _LB_LOCK, ink=0.005, smooth=True, share='lb_ch_lnk')
# Second criss-cross chain strand
for i in range(7):
    lx = (i - 3) * 0.13
    ly = -0.12 - abs(i - 3) * 0.025
    obj('ch_lnk2', g_torus(0.058, 0.019, 16, 6), _LB_STEEL, (lx, ly, 0.03), (P2 if i % 2 == 0 else 0, 0.2, 0), _LB_LOCK, ink=0.005, smooth=True, share='lb_ch_lnk2')
# Giant chunky 3D Gold Padlock hanging front and center
_PAD = grp('lb_padlock', (0, -0.24, 0.09), parent=_LB_LOCK)
obj('pad_body', g_rbox(0.36, 0.38, 0.15, 0.04, 2), _LB_GOLD, (0, 0, 0), parent=_PAD, ink=0.01)
obj('pad_shk', g_torus(0.115, 0.032, 20, 8, math.pi), _LB_SILVER, (0, 0.18, 0), (0, 0, 0), _PAD, ink=0.007, smooth=True)
obj('pad_kh1', g_cyl(0.036, 0.036, 0.03, 10), _LB_DARK, (0, 0.02, 0.072), (P2, 0, 0), _PAD, ink=0)
obj('pad_kh2', g_box(0.034, 0.1, 0.03), _LB_DARK, (0, -0.04, 0.072), parent=_PAD, ink=0)

# 2. Slanted Wooden Barricade Plank Sign ("NEVER COME BACK!")
_LB_PLANK = grp('lb_never_plank', (0, 2.02, -4.66), (0, 0, -0.12), _LB)
obj('plk_wood', g_rbox(2.55, 0.48, 0.085, 0.02, 2), _LB_OAK, (0, 0, 0), parent=_LB_PLANK, ink=0.012)
obj('plk_face', g_plane(2.48, 0.44), _LB_NEVER_M, (0, 0, 0.048), parent=_LB_PLANK, ink=0)
for nx in (-1.12, 1.12):
    for ny in (-0.14, 0.14):
        obj('plk_nail', g_cyl(0.034, 0.034, 0.04, 10), _LB_SILVER, (nx, ny, 0.055), (P2, 0, 0), _LB_PLANK, ink=0.004, share='lb_nail')

# 3. Chunky 3D RED VENDING MACHINE (w=1.25, h=2.1, d=0.9) — slides from (-3.2, 0, -4.4) to (0, 0, -4.3)!
_LB_VEND = grp('lb_vending', (-3.2, 0, -4.4), parent=_LB)
# Beveled glossy red cabinet body + feet + recessed dark interior cavity
obj('vm_body', g_rbox(1.25, 2.06, 0.9, 0.05, 3), _LB_RED, (0, 1.08, 0), parent=_LB_VEND, ink=0.015)
for fx in (-0.5, 0.5):
    for fz in (-0.34, 0.34):
        obj('vm_foot', g_cyl(0.05, 0.06, 0.08, 8), _LB_DARK, (fx, 0.04, fz), parent=_LB_VEND, ink=0.004)
# Dark recessed display niche & pickup tray on front (+Z face = +0.45)
obj('vm_cav', g_box(0.84, 1.16, 0.14), _LB_DARK, (-0.12, 1.18, 0.41), parent=_LB_VEND, ink=0.006)
obj('vm_pick', g_rbox(0.86, 0.3, 0.12, 0.03, 2), _LB_DARK, (-0.12, 0.34, 0.42), parent=_LB_VEND, ink=0.007)
obj('vm_flap', g_box(0.76, 0.18, 0.04), _LB_SILVER, (-0.12, 0.37, 0.47), (0.2, 0, 0), _LB_VEND, ink=0.004)
# Illuminated "SNACKS" header marquee at top
obj('vm_hdr_b', g_rbox(1.12, 0.32, 0.08, 0.02, 2), _LB_DARK, (0, 1.92, 0.44), parent=_LB_VEND, ink=0.006)
obj('vm_hdr_f', g_plane(1.06, 0.28), _LB_VEND_M, (0, 1.92, 0.486), parent=_LB_VEND, ink=0)
# Right side glowing keypad + coin slot + dollar bill slot
obj('vm_kpad', g_box(0.22, 0.42, 0.04), _LB_DARK, (0.44, 1.24, 0.46), parent=_LB_VEND, ink=0.005)
obj('vm_kled', g_box(0.16, 0.08, 0.05), _LB_NVG_EMIT, (0.44, 1.38, 0.465), parent=_LB_VEND, ink=0)
for kr in range(3):
    for kc in range(3):
        obj('vm_btn', g_box(0.036, 0.036, 0.045), _LB_SILVER, (0.39 + kc * 0.05, 1.12 + kr * 0.06, 0.465), parent=_LB_VEND, ink=0, share='vm_btn')
obj('vm_coin', g_box(0.14, 0.14, 0.04), _LB_SILVER, (0.44, 0.9, 0.46), parent=_LB_VEND, ink=0.004)
# 4 Interior Shelves stocked with 20 colorful 3D snack bags & soda cans!
_SNACK_COLS = [_LB_YELLOW, _LB_CORAL, _LB_TEAL, _LB_NVG, _LB_RED, mat_toon('#8f4bd6', 0.4)]
for row in range(4):
    sy = 0.72 + row * 0.28
    obj('vm_sh', g_box(0.8, 0.025, 0.12), _LB_SILVER, (-0.12, sy, 0.43), parent=_LB_VEND, ink=0)
    for col_i in range(5):
        sx_ = -0.42 + col_i * 0.15
        sm = _SNACK_COLS[(row * 3 + col_i) % len(_SNACK_COLS)]
        if row < 2:
            # Colorful 3D soda cans on bottom 2 rows
            obj('vm_can', g_cyl(0.042, 0.042, 0.14, 10), sm, (sx_, sy + 0.085, 0.44), parent=_LB_VEND, ink=0.003, share='vm_can')
            obj('vm_ctop', g_cyl(0.04, 0.04, 0.014, 10), _LB_SILVER, (sx_, sy + 0.158, 0.44), parent=_LB_VEND, ink=0, share='vm_ctop')
        else:
            # Chunky 3D snack chip bags on top 2 rows
            obj('vm_bag', g_rbox(0.11, 0.18, 0.06, 0.02, 2), sm, (sx_, sy + 0.105, 0.44), (0, 0, ((col_i % 3) - 1) * 0.06), _LB_VEND, ink=0.004)
# Subtle vertical chrome framing around vending glass window
for gx in (-0.54, 0.3):
    obj('vm_gfr', g_box(0.035, 1.18, 0.04), _LB_SILVER, (gx, 1.18, 0.48), parent=_LB_VEND, ink=0.003)

# ---- GIANT WALL CALENDAR on Right Pillar (x=2.3, y=2.2, z=-4.46) ----
_CAL = grp('lb_calendar', (2.3, 2.2, -4.46), parent=_LB)
# Thick backing pad + dark rim
obj('cal_back', g_rbox(0.98, 1.24, 0.08, 0.02, 2), _LB_DARK, (0, 0, -0.02), parent=_CAL, ink=0.01)
obj('cal_pad', g_box(0.92, 1.18, 0.07), _LB_WHITE, (0, -0.01, 0.01), parent=_CAL, ink=0.006)
# Bold 3D Red/Chrome Spiral Binding Rings across top
for i in range(7):
    rx = -0.36 + i * 0.12
    obj('cal_sp', g_torus(0.055, 0.015, 16, 6), _LB_RED if i % 2 == 0 else _LB_SILVER,
        (rx, 0.6, 0.05), (0, P2, 0), _CAL, ink=0.004, smooth=True, share='cal_sp')
# 3D Flipping Page Panels (hinged at top y=+0.59!)
# Base page: DAY 11 (revealed when DAY 5 flips away)
_CAL_P11 = grp('cal_p11', (0, 0.59, 0.052), parent=_CAL)
obj('cp11_f', g_plane(0.9, 1.16), _LB_DAY11_M, (0, -0.58, 0.0), parent=_CAL_P11, ink=0)
# Middle page: DAY 5 (flips up & tears on ev('day11'))
_CAL_P5 = grp('cal_p5', (0, 0.59, 0.058), parent=_CAL)
obj('cp5_f', g_plane(0.9, 1.16), _LB_DAY5_M, (0, -0.58, 0.0), parent=_CAL_P5, ink=0)
# Top page: DAY 1 (flips up & tears on ev('day5'))
_CAL_P1 = grp('cal_p1', (0, 0.59, 0.064), parent=_CAL)
obj('cp1_f', g_plane(0.9, 1.16), _LB_DAY1_M, (0, -0.58, 0.0), parent=_CAL_P1, ink=0)

# Loose Torn 3D Calendar Pages fluttering downward on day5 & day11!
_CAL_TORN = []
_rnd_lb = random.Random(91)
for i in range(8):
    mat_p = _LB_DAY1_M if i < 4 else _LB_DAY5_M
    tp = obj(f'cal_torn_{i}', g_box(0.46, 0.58, 0.008), mat_p, (2.3, -5, -4.2), parent=_LB, ink=0.004)
    _CAL_TORN.append({
        'o': tp,
        'ev': 'day5' if i < 4 else 'day11',
        'delay': (i % 4) * 3.5,
        'dx': (_rnd_lb.random() - 0.5) * 1.4,
        'dz': 0.35 + _rnd_lb.random() * 1.1,
        'ph': _rnd_lb.random() * 6.28,
    })

# ---- Lobby Point Lamps (<= 5 warm architectural lights for bright readable interior) ----
lamp(_LB, 0.0, 4.4, -1.8, energy=260, col=(1.0, 0.97, 0.9), r=0.8)
lamp(_LB, -3.5, 3.8, -1.2, energy=150, col=(0.95, 1.0, 0.92), r=0.6)
lamp(_LB, 3.8, 3.8, -1.4, energy=160, col=(1.0, 0.94, 0.82), r=0.6)
lamp(_LB, 0.0, 4.0, 2.6, energy=170, col=(0.95, 0.97, 1.0), r=0.8)
lamp(_LB, 4.15, 2.05, -2.55, energy=45, col=(0.72, 1.0, 0.4), r=0.25)


# ---- Deterministic Per-Frame Animation ----
def anim_lobby(f):
    # 1. Layer F: always-alive lobby atmosphere
    # Rotating 3D gold-and-green GPU + spinning cooling fans
    _LB_GPU.location = (0, 1.62 + math.sin(f * 0.07) * 0.045, 0)
    _LB_GPU.rotation_euler = (math.sin(f * 0.04) * 0.14, f * 0.042, math.cos(f * 0.03) * 0.08)
    for fg in _LB_FANS:
        fg.rotation_euler = (0, 0, f * 0.45)

    # Animated glowing LED wall ticker pulses sweeping across left/right strips
    for dot, k in _LB_TICK_DOTS:
        x_t = (((k * 1.05 + f * 0.08) % 5.0) - 2.5)
        dot.location = (x_t, -0.22, 0.04)

    # Gently swaying indoor ficus trees & sunlit exterior trees
    for cr, ph in _LB_TREES:
        cr.rotation_euler = (math.sin(f * 0.045 + ph) * 0.028, 0, math.cos(f * 0.04 + ph) * 0.03)

    # Sunbeam dust sparkles (AMB sparks drifting gently in the atrium light!)
    for i, sp in enumerate(AMB):
        so = sp['o']
        show(so, True)
        px, py, pz = sp['p']
        k = sp['k']
        # Subtle breeze rush through doorway when vending_out opens the doors
        breeze = smooth01((since(f, 'vending_out') - 8) / 20.0) * 1.4 if since(f, 'vending_out') > 8 else 0.0
        so.location = (
            px * 0.9 + math.sin(f * 0.03 + k) * 0.25,
            1.4 + (py % 3.2) + math.sin(f * 0.04 + k) * 0.18,
            -2.8 + ((pz + 4.0 + breeze * 0.5) % 5.4),
        )
        sc = 0.018 + 0.012 * (0.5 + 0.5 * math.sin(f * 0.14 + k))
        so.scale = (sc, sc, sc)
        so.rotation_euler = (f * 0.05, f * 0.07, 0)

    # 2. Lockout Chain + Giant Gold Padlock + "NEVER COME BACK!" Wooden Plank
    dt_lk = since(f, 'lockout')
    dt_ul = since(f, 'unlock')
    locked_vis = dt_lk >= 0 and dt_ul < 14
    if locked_vis:
        show(_LB_LOCK, True)
        show(_LB_PLANK, True)
        if dt_ul >= 0:
            # Drop away smoothly when unlocked!
            u = dt_ul / 14.0
            drop = u * u * 1.65
            _LB_LOCK.location = (0, 1.38 - drop, -4.78 + u * 0.35)
            _LB_LOCK.rotation_euler = (u * 0.8, 0, u * 0.45)
            _LB_PLANK.location = (0, 2.02 - drop * 1.2, -4.66 + u * 0.4)
            _LB_PLANK.rotation_euler = (u * 0.9, 0, -0.12 - u * 0.65)
            _LB_PLANK.scale = (1, 1, 1)
        else:
            # Snappy elastic pop onto doors on lockout
            pop = smooth01(dt_lk / 7.0) + (math.sin(clamp01(dt_lk / 10.0) * math.pi) * 0.18 if dt_lk < 10 else 0.0)
            _LB_LOCK.location = (0, 1.38, -4.78)
            _LB_LOCK.rotation_euler = (0, 0, math.sin(dt_lk * 0.12) * 0.03 if dt_lk < 16 else 0.0)
            _LB_LOCK.scale = (pop, pop, pop)
            _LB_PLANK.location = (0, 2.02, -4.66)
            _LB_PLANK.rotation_euler = (0, 0, -0.12)
            _LB_PLANK.scale = (pop, pop, pop)
    else:
        show(_LB_LOCK, False)
        show(_LB_PLANK, False)

    # 3. Chunky 3D RED VENDING MACHINE: parked (-3.2, 0, -4.4) -> doors (0, 0, -4.3) -> back aside
    dt_vin = since(f, 'vending_in')
    dt_vout = since(f, 'vending_out')
    vx, vz, vrz, vy = -3.2, -4.4, 0.0, 0.0
    if dt_vout >= 0:
        t = smooth01(dt_vout / 24.0)
        vx = -3.2 * t
        vz = -4.3 - 0.1 * t
        vrz = math.sin(t * math.pi * 2.0) * 0.055 * (1.0 - t)
    elif dt_vin >= 0:
        t = smooth01(dt_vin / 18.0)
        vx = -3.2 * (1.0 - t)
        vz = -4.4 + 0.1 * t
        # Energetic scrape-tilt while sliding + settling bounce on arrival!
        vrz = -math.sin(t * math.pi) * 0.085
        if 15 <= dt_vin <= 24:
            bt = (dt_vin - 15) / 9.0
            vy = abs(math.sin(bt * math.pi)) * 0.09 * (1.0 - bt)
            vrz += math.sin(bt * math.pi * 2.0) * 0.04 * (1.0 - bt)
        # Dust puffs under vending machine feet during slide
        if 2 <= dt_vin <= 22:
            for i in range(4):
                pf = PUFFS[i]
                pt = clamp01((dt_vin - 2 - i * 3) / 10.0)
                if 0 < pt < 1:
                    show(pf['o'], True)
                    pf['o'].location = (vx - 0.45 - pt * 0.35, 0.12 + pt * 0.28, -4.15 + (i % 2) * 0.25)
                    rad = 0.12 + math.sin(pt * math.pi) * 0.18
                    pf['o'].scale = (rad, rad * 0.75, rad)
                    set_alpha(pf['m'], (1.0 - pt) * 0.65)
    _LB_VEND.location = (vx, vy, vz)
    _LB_VEND.rotation_euler = (0, 0, vrz)

    # 4. Double Glass Front Doors (firmly shut during lockout; glide smoothly open on vending_out!)
    door_ang = 0.0
    if dt_vout >= 8:
        door_ang = smooth01((dt_vout - 8) / 22.0) * 1.48  # ~85 deg welcoming swing inward/outward
    _LB_DOOR_L.rotation_euler = (0, door_ang, 0)
    _LB_DOOR_R.rotation_euler = (0, -door_ang, 0)

    # 5. Giant Wall Calendar (DAY 1 -> DAY 5 -> DAY 11 + flipping panels & fluttering torn pages!)
    dt_d5 = since(f, 'day5')
    dt_d11 = since(f, 'day11')
    # DAY 1 page flips up & hides after ev('day5') or ev('day11')
    if dt_d5 < 0 and dt_d11 < 0:
        show(_CAL_P1, True)
        _CAL_P1.rotation_euler = (0, 0, 0)
    elif 0 <= dt_d5 < 10 and dt_d11 < 0:
        show(_CAL_P1, True)
        u = smooth01(dt_d5 / 10.0)
        _CAL_P1.rotation_euler = (-u * 2.6, 0, 0)
    else:
        show(_CAL_P1, False)

    # DAY 5 page visible once day5 starts, flips up & hides after ev('day11')
    if dt_d11 < 0:
        show(_CAL_P5, True)
        _CAL_P5.rotation_euler = (0, 0, 0)
    elif dt_d11 < 10:
        show(_CAL_P5, True)
        u = smooth01(dt_d11 / 10.0)
        _CAL_P5.rotation_euler = (-u * 2.6, 0, 0)
    else:
        show(_CAL_P5, False)

    # DAY 11 punch pop when revealed!
    show(_CAL_P11, True)
    if 0 <= dt_d11 <= 14:
        pop11 = 1.0 + math.sin(clamp01(dt_d11 / 12.0) * math.pi) * 0.14
        _CAL.scale = (pop11, pop11, 1.0)
    else:
        _CAL.scale = (1.0, 1.0, 1.0)

    # Loose torn calendar pages fluttering downward
    for td in _CAL_TORN:
        po = td['o']
        dt_t = since(f, td['ev']) - td['delay']
        if dt_t < 0:
            show(po, False)
            continue
        show(po, True)
        y = max(0.03, 2.2 - dt_t * 0.068)
        air = clamp01((y - 0.05) / 1.4)
        x = 2.3 + td['dx'] * (1.0 - air * 0.35) + math.sin(dt_t * 0.16 + td['ph']) * 0.35 * air
        z = -4.3 + td['dz'] * (1.0 - air * 0.4) + math.cos(dt_t * 0.14 + td['ph']) * 0.25 * air
        po.location = (x, y, z)
        if air > 0.04:
            po.rotation_euler = (math.sin(dt_t * 0.24 + td['ph']) * 0.9, dt_t * 0.1 + td['ph'], math.cos(dt_t * 0.2 + td['ph']) * 0.7)
        else:
            po.rotation_euler = (-P2 + 0.03, td['ph'], 0)


ANIM['lobby'] = anim_lobby

_LX = SET_X['lobby']
PREVIEW_CAMS['lobby'] = [
    # 0: Wide hero shot of Grand Atrium Lobby: doors, vending machine, giant calendar, reception, lounge, skylight!
    {'pos': [_LX + 0.2, 2.15, 4.35], 'look': [_LX + 0.0, 2.0, -4.6], 'fov': 50},
    # 1: Left-angled shot framing Reception Desk, NVIDIA Wall Logo, Doors + Barricade/Vending Machine
    {'pos': [_LX + 2.8, 1.85, 2.4], 'look': [_LX - 1.6, 1.75, -3.2], 'fov': 48},
    # 2: Right-angled shot framing Giant Wall Calendar, Rotating Gold GPU Showcase, Lounge Sofa & Skylight
    {'pos': [_LX - 2.6, 1.85, 2.2], 'look': [_LX + 2.6, 1.85, -3.1], 'fov': 48},
]

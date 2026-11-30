# Set 1: hq — Nvidia Futuristic Glass HQ Exterior + Wide Front Stairs + Plaza + Newsstand + Street
SET_X['hq'] = 0
_HQ = grp('set_hq', (SET_X['hq'], 0, 0))
SETS['hq'] = _HQ
SET_LOOK['hq'] = (
    '#8ecdf7', 0.95, 2.85, (1.0, 0.96, 0.88),
    {'sun_rot': (46, 0, -28), 'fill': 360, 'exposure': 0.42},
)

# ---- Palette materials (>= 5 vivid hue families) ----
_HQ_WHITE = mat_toon('#f4f6f9', 0.42, 0.28)
_HQ_SILVER = mat_toon('#cfd8e2', 0.26, 0.65)
_HQ_DARK = mat_toon('#232a32', 0.45, 0.35)
_HQ_SLATE = mat_toon('#3e4a56', 0.55, 0.25)
_HQ_NVG = mat_toon('#76b900', 0.35, 0.35, '#76b900', 0.22)
_HQ_NVG_EMIT = mat_emit('#88e600', 2.4)
_HQ_WARM_EMIT = mat_emit('#fff2c4', 2.2)
_HQ_GLASS = mat_tex('hq_glass_facade', rep=(2, 2), rough=0.14)
_HQ_DOOR_GL = mat_toon('#7ed1f5', 0.08, 0.75, '#92dcff', 0.25)
_HQ_MARBLE = mat_toon('#eee9de', 0.36, 0.32)
_HQ_STEP_R = mat_toon('#cfc7b8', 0.55, 0.18)
_HQ_GRANITE = mat_toon('#626c75', 0.5, 0.25)
_HQ_SOIL = mat_toon('#4d3524', 0.85, 0.05)
_HQ_WOOD = mat_toon('#b5753e', 0.58, 0.15)
_HQ_TEAL = mat_toon('#1e738c', 0.45, 0.25)
_HQ_RED = mat_toon('#d9342b', 0.38, 0.35)
_HQ_YELLOW = mat_toon('#f2c029', 0.36, 0.35)
_HQ_GOLD = mat_toon('#e8b838', 0.22, 0.85, '#ffcf4d', 0.15)
_HQ_LEAF1 = mat_toon('#3f9c42', 0.68, 0.1)
_HQ_LEAF2 = mat_toon('#5bb848', 0.65, 0.1)
_HQ_LEAF3 = mat_toon('#2d7a3a', 0.72, 0.08)
_HQ_TRUNK = mat_toon('#6e482c', 0.8, 0.08)
_HQ_CLOUD = mat_toon('#fbfdff', 0.85, 0.05, '#ffffff', 0.12)
_HQ_PAVER = mat_tex('hq_pavers', rep=(14, 5), rough=0.68)
_HQ_ROAD = mat_tex('hq_road', rep=(7, 1), rough=0.78)
_HQ_SIGN_M = text_mat('hq_sign', '#76b900')
_HQ_AWN_M = mat_tex('hq_awning', rep=(1, 1), rough=0.65)
_HQ_NEWS_SIGN_M = text_mat('hq_news_sign', '#d93829')
_HQ_MAG_M = text_mat('hq_magazines', '#e6b822')
_HQ_BANNER_M = text_mat('hq_plaza_banner', '#76b900')
_HQ_TABLOID_M = text_mat('hq_tabloid', '#f4ebd9')
_HQ_STAMP_M = text_mat('hq_spy_stamp', '#d61f26')

# ---- Ground: Plaza Pavers + Sidewalk Curb + Asphalt Street + Distant Grounds ----
obj('hq_plaza', g_plane(44, 11.0), _HQ_PAVER, (0, 0, -0.8), (-P2, 0, 0), _HQ, ink=0)
# Geometric green-slate & dark marble plaza inlay framing the stairs
obj('hq_inlay_c', g_box(7.2, 0.014, 3.4), mat_toon('#d7d0c0', 0.55), (0, 0.007, 2.2), parent=_HQ, ink=0)
for sx in (-3.7, 3.7):
    obj('hq_inlay_s', g_box(0.28, 0.016, 4.2), mat_toon('#5c7c66', 0.55), (sx, 0.008, 2.1), parent=_HQ, ink=0)
# Sidewalk edge & concrete curb
obj('hq_curb', g_box(44, 0.14, 0.42), _HQ_MARBLE, (0, 0.07, 4.45), parent=_HQ, ink=0.008)
for x in (-9.5, -5.5, 5.5, 9.5):
    obj('hq_curb_y', g_box(2.0, 0.148, 0.43), _HQ_YELLOW, (x, 0.074, 4.45), parent=_HQ, ink=0)
# Asphalt street
obj('hq_street', g_plane(56, 6.2), _HQ_ROAD, (0, -0.01, 7.65), (-P2, 0, 0), _HQ, ink=0)
# Crosswalk stripes left & right of main entrance
for cx in (-8.2, 8.2):
    for i in range(5):
        obj('hq_cw', g_box(0.42, 0.012, 4.8), _HQ_WHITE, (cx + (i - 2) * 0.78, 0.002, 7.65), parent=_HQ, ink=0, share='hq_cw')
# Far sidewalk & green campus lawn beyond street + behind HQ
obj('hq_far_sw', g_box(56, 0.14, 4.5), _HQ_MARBLE, (0, 0.06, 12.8), parent=_HQ, ink=0)
obj('hq_bg_lawn', g_plane(90, 48), mat_toon('#5aa34b', 0.8), (0, -0.04, -22), (-P2, 0, 0), _HQ, ink=0)
obj('hq_bg_lawn2', g_plane(90, 30), mat_toon('#5ca64d', 0.8), (0, -0.04, 24), (-P2, 0, 0), _HQ, ink=0)

# ---- Wide Marble Front Staircase (landing y=0.9, z=-2.8..-1.4 -> plaza y=0, z=0.6) ----
obj('hq_landing', g_box(7.0, 0.9, 1.55), _HQ_MARBLE, (0, 0.45, -2.15), parent=_HQ, ink=0.012)
obj('hq_land_trim', g_box(7.1, 0.08, 1.62), _HQ_GRANITE, (0, 0.88, -2.15), parent=_HQ, ink=0.006)
_N_STEPS = 6
for i in range(_N_STEPS):
    h_top = 0.9 - (i + 1) * (0.9 / _N_STEPS)
    z_front = -1.4 + (i + 1) * (2.0 / _N_STEPS)
    depth = 2.0 / _N_STEPS + 0.08
    w_step = 6.4 + i * 0.14
    obj(f'hq_step_{i}', g_box(w_step, h_top + 0.15, depth), _HQ_STEP_R, (0, (h_top + 0.15) / 2, z_front - depth / 2), parent=_HQ, ink=0.008)
    obj(f'hq_tread_{i}', g_box(w_step + 0.04, 0.035, depth + 0.03), _HQ_MARBLE, (0, h_top + 0.15, z_front - depth / 2), parent=_HQ, ink=0.004)
# Flanking stepped planters + glass-and-chrome handrails (center stairs completely open!)
for sx in (-1, 1):
    # Stepped concrete planter walls flanking stairs
    obj('hq_pl_b', g_box(1.15, 0.56, 2.35), _HQ_WHITE, (sx * 3.95, 0.28, -0.4), parent=_HQ, ink=0.01)
    obj('hq_pl_cap', g_box(1.24, 0.08, 2.44), _HQ_GRANITE, (sx * 3.95, 0.58, -0.4), parent=_HQ, ink=0.006)
    obj('hq_pl_soil', g_box(0.95, 0.06, 2.15), _HQ_SOIL, (sx * 3.95, 0.57, -0.4), parent=_HQ, ink=0)
    # Lush sculpted hedges + colorful flowers inside stair planters
    for k in range(4):
        zf = -1.2 + k * 0.56
        obj('hq_hdg', g_sphere(0.32 + (k % 2) * 0.05, 12, 8), _HQ_LEAF1 if k % 2 == 0 else _HQ_LEAF2,
            (sx * 3.95 + (k % 2 - 0.5) * 0.08, 0.78, zf), parent=_HQ, ink=0.007, smooth=True, share='hq_hdg')
        # Little bright marigold/coral blossom pops
        obj('hq_flw', g_sphere(0.08, 8, 6), _HQ_YELLOW if k % 2 == 0 else _HQ_RED,
            (sx * 3.72, 0.88, zf + 0.12), parent=_HQ, ink=0.003, smooth=True, share='hq_flw')
    # Glass-and-chrome handrail along stair outer edge
    rx = sx * 3.16
    for pz, py in [(-1.35, 0.9), (-0.4, 0.45), (0.55, 0.0)]:
        obj('hq_rpost', g_cyl(0.032, 0.032, 0.95, 10), _HQ_SILVER, (rx, py + 0.48, pz), parent=_HQ, ink=0.004, share='hq_rpost')
    slope_ang = math.atan2(0.9, 2.0)
    rail_len = math.hypot(2.0, 0.9) + 0.15
    obj('hq_rtop', g_cyl(0.036, 0.036, rail_len, 12), _HQ_SILVER, (rx, 1.4, -0.4), (P2 + slope_ang, 0, 0), _HQ, ink=0.005)
    obj('hq_rgl', g_box(0.03, 0.62, rail_len - 0.2), _HQ_DOOR_GL, (rx, 1.04, -0.4), (slope_ang, 0, 0), _HQ, ink=0.004)

# ---- Main Nvidia Futuristic Glass HQ Building (z=-3.5, rising to y=8.8) ----
# Base granite plinth flanking the doors
for sx in (-1, 1):
    obj('hq_plinth', g_box(9.2, 0.95, 1.1), _HQ_GRANITE, (sx * 6.4, 0.475, -3.35), parent=_HQ, ink=0.012)
# Recessed interior rooms behind facade (visible through glass & when doors open!)
obj('hq_int_fl', g_box(20.0, 0.2, 4.2), _HQ_MARBLE, (0, 0.82, -5.0), parent=_HQ, ink=0)
obj('hq_int_bw', g_box(20.0, 7.6, 0.3), mat_toon('#e8eef2', 0.6), (0, 4.6, -6.6), parent=_HQ, ink=0)
# Glowing interior Nvidia logo & warm reception desk silhouette inside vestibule
obj('hq_int_nv', g_box(3.4, 0.85, 0.12), _HQ_NVG_EMIT, (0, 2.55, -6.35), parent=_HQ, ink=0.006)
obj('hq_int_desk', g_rbox(2.8, 0.95, 0.8, 0.04, 2), _HQ_WHITE, (0, 1.38, -5.2), parent=_HQ, ink=0.008)
obj('hq_int_led', g_box(2.6, 0.08, 0.84), _HQ_NVG_EMIT, (0, 1.0, -5.2), parent=_HQ, ink=0)
# Interior upper floor slabs & glowing ceiling light strips
for fy in (3.85, 6.0):
    obj('hq_int_sl', g_box(21.0, 0.24, 3.6), _HQ_WHITE, (0, fy, -5.0), parent=_HQ, ink=0)
    for lx in (-7.2, -3.2, 0.0, 3.2, 7.2):
        obj('hq_int_lt', g_box(2.2, 0.06, 0.32), _HQ_WARM_EMIT, (lx, fy - 0.18, -4.3), parent=_HQ, ink=0, share='hq_int_lt')

# Main Glass Curtain Wall Bays (left wing, right wing, and upper center bay above entrance)
for sx in (-1, 1):
    obj('hq_glass_wing', g_box(9.6, 7.0, 0.12), _HQ_GLASS, (sx * 6.5, 4.4, -3.55), parent=_HQ, ink=0)
obj('hq_glass_up', g_box(3.8, 3.8, 0.12), _HQ_GLASS, (0, 5.95, -3.55), parent=_HQ, ink=0)
# Deep solid white/silver side return walls so building has full 3D volume from angled shots
for sx in (-1, 1):
    obj('hq_side_w', g_box(0.5, 8.2, 4.6), _HQ_WHITE, (sx * 11.3, 4.1, -5.5), parent=_HQ, ink=0.014)
    obj('hq_side_g', g_box(0.56, 7.2, 0.35), _HQ_NVG, (sx * 11.3, 4.1, -3.4), parent=_HQ, ink=0.008)

# Crisp White Aluminum Mullions (vertical + horizontal architectural grid)
for mx in (-10.8, -9.2, -7.6, -5.8, -4.0, -2.0, 2.0, 4.0, 5.8, 7.6, 9.2, 10.8):
    obj('hq_vmul', g_box(0.14, 7.1, 0.28), _HQ_WHITE, (mx, 4.4, -3.48), parent=_HQ, ink=0.005, share='hq_vmul')
for my in (2.3, 3.85, 5.4, 6.85):
    obj('hq_hmul_l', g_box(9.6, 0.14, 0.28), _HQ_WHITE, (-6.5, my, -3.46), parent=_HQ, ink=0.005)
    obj('hq_hmul_r', g_box(9.6, 0.14, 0.28), _HQ_WHITE, (6.5, my, -3.46), parent=_HQ, ink=0.005)
for my in (5.4, 6.85):
    obj('hq_hmul_c', g_box(3.9, 0.14, 0.28), _HQ_WHITE, (0, my, -3.46), parent=_HQ, ink=0.005)

# Iconic Slanted Futuristic V-Columns & Green Architectural Accent Fins
for vx in (-7.4, -3.6, 3.6, 7.4):
    obj('hq_vcol_a', g_box(0.36, 7.3, 0.55), _HQ_WHITE, (vx - 0.35, 4.4, -3.15), (0, 0, -0.09), _HQ, ink=0.012)
    obj('hq_vcol_b', g_box(0.36, 7.3, 0.55), _HQ_WHITE, (vx + 0.35, 4.4, -3.15), (0, 0, 0.09), _HQ, ink=0.012)
    obj('hq_vfin', g_box(0.12, 6.9, 0.65), _HQ_NVG, (vx, 4.4, -3.2), parent=_HQ, ink=0.006)

# Entrance Portal Surround & Cantilevered Canopy
obj('hq_port_l', g_box(0.45, 2.8, 0.85), _HQ_DARK, (-1.45, 2.28, -3.1), parent=_HQ, ink=0.01)
obj('hq_port_r', g_box(0.45, 2.8, 0.85), _HQ_DARK, (1.45, 2.28, -3.1), parent=_HQ, ink=0.01)
obj('hq_port_t', g_box(3.35, 0.34, 0.9), _HQ_DARK, (0, 3.46, -3.1), parent=_HQ, ink=0.01)
# Sleek trapezoidal canopy overhang (y=3.68..3.96, jutting out to z=-1.35)
obj('hq_canopy', g_rbox(7.8, 0.26, 2.4, 0.05, 2, top_x=0.92, top_z=0.9), _HQ_WHITE, (0, 3.82, -2.55), parent=_HQ, ink=0.014)
obj('hq_can_edge', g_box(7.86, 0.08, 2.44), _HQ_NVG_EMIT, (0, 3.74, -2.55), parent=_HQ, ink=0)
# Warm recessed canopy soffit downlights
for cx in (-2.4, -0.8, 0.8, 2.4):
    obj('hq_soff_lt', g_cyl(0.16, 0.16, 0.04, 12), _HQ_WARM_EMIT, (cx, 3.68, -2.1), parent=_HQ, ink=0, share='hq_soff_lt')

# Glowing Green NVIDIA HQ Entrance Sign right above entrance (y=4.45, z=-2.85)
_SIGN_G = grp('hq_sign_g', (0, 4.48, -2.85), parent=_HQ)
obj('hq_sign_box', g_rbox(4.55, 1.14, 0.24, 0.04, 2), _HQ_DARK, (0, 0, -0.02), parent=_SIGN_G, ink=0.012)
obj('hq_sign_face', g_plane(4.4, 1.06), _HQ_SIGN_M, (0, 0, 0.115), parent=_SIGN_G, ink=0)
obj('hq_sign_bar_t', g_box(4.58, 0.06, 0.26), _HQ_NVG_EMIT, (0, 0.59, -0.01), parent=_SIGN_G, ink=0)
obj('hq_sign_bar_b', g_box(4.58, 0.06, 0.26), _HQ_NVG_EMIT, (0, -0.59, -0.01), parent=_SIGN_G, ink=0)
for sx in (-1.7, 1.7):
    obj('hq_sign_st', g_box(0.12, 0.65, 0.14), _HQ_SILVER, (sx, -0.62, -0.08), parent=_SIGN_G, ink=0.005)

# Faceted / Stepped Architectural Roof Crown (y=7.6..9.1)
obj('hq_roof_deck', g_box(23.2, 0.45, 5.2), _HQ_WHITE, (0, 7.95, -4.8), parent=_HQ, ink=0.016)
obj('hq_roof_trim', g_box(23.4, 0.14, 5.3), _HQ_NVG, (0, 7.72, -4.8), parent=_HQ, ink=0.008)
# Stepped triangular-faceted futuristic central skylight crown
obj('hq_crown_1', g_rbox(13.5, 0.65, 3.8, 0.06, 2, top_x=0.82, top_z=0.8), _HQ_WHITE, (0, 8.45, -4.5), parent=_HQ, ink=0.014)
obj('hq_crown_gl', g_rbox(10.6, 0.55, 3.0, 0.05, 2, top_x=0.76, top_z=0.75), _HQ_GLASS, (0, 8.85, -4.5), parent=_HQ, ink=0.01)
for sx in (-1, 1):
    # Faceted cantilevered architectural wing eaves
    obj('hq_wing_eave', g_rbox(5.6, 0.34, 3.4, 0.05, 2, top_x=0.88, top_z=0.85), _HQ_SILVER, (sx * 8.4, 8.32, -4.4), (0, 0, sx * -0.08), _HQ, ink=0.012)
    # Rooftop green garden planters
    obj('hq_roof_grn', g_box(3.8, 0.28, 0.65), _HQ_LEAF2, (sx * 7.8, 8.28, -2.75), parent=_HQ, ink=0.006)
# Rooftop architectural flagpole with animated green pennant
obj('hq_fpole', g_cyl(0.035, 0.05, 2.8, 10), _HQ_SILVER, (5.5, 9.5, -2.8), parent=_HQ, ink=0.005)
obj('hq_fknob', g_sphere(0.08, 10, 8), _HQ_GOLD, (5.5, 10.92, -2.8), parent=_HQ, ink=0.004)
_HQ_FLAG = grp('hq_flag', (5.54, 10.45, -2.8), parent=_HQ)
obj('hq_flag_p', g_box(1.15, 0.52, 0.03), _HQ_NVG, (0.58, 0, 0), parent=_HQ_FLAG, ink=0.006)

# ---- Animated Double Glass Front Doors (hinged at x=±1.2, y=0.9, z=-2.8) ----
_HQ_DOOR_L = grp('hq_door_l', (-1.2, 0.9, -2.8), parent=_HQ)
_HQ_DOOR_R = grp('hq_door_r', (1.2, 0.9, -2.8), parent=_HQ)
for g_d, s in [(_HQ_DOOR_L, 1), (_HQ_DOOR_R, -1)]:
    cx = s * 0.59
    # Outer aluminum stiles & rails
    obj('d_frame_o', g_box(0.09, 2.38, 0.09), _HQ_SILVER, (s * 0.045, 1.19, 0), parent=g_d, ink=0.006)
    obj('d_frame_i', g_box(0.09, 2.38, 0.09), _HQ_SILVER, (s * 1.135, 1.19, 0), parent=g_d, ink=0.006)
    obj('d_frame_t', g_box(1.18, 0.1, 0.09), _HQ_SILVER, (cx, 2.33, 0), parent=g_d, ink=0.006)
    obj('d_frame_b', g_box(1.18, 0.22, 0.09), _HQ_DARK, (cx, 0.11, 0), parent=g_d, ink=0.006)
    obj('d_mid_g', g_box(1.06, 0.08, 0.095), _HQ_NVG, (cx, 1.18, 0), parent=g_d, ink=0.004)
    # Glossy glass pane
    obj('d_glass', g_box(1.02, 2.08, 0.035), _HQ_DOOR_GL, (cx, 1.24, 0), parent=g_d, ink=0)
    # Chunky chrome vertical pull handles on both sides
    for hz in (-0.09, 0.09):
        obj('d_hdl', g_cyl(0.022, 0.022, 0.62, 10), _HQ_SILVER, (s * 1.0, 1.22, hz), parent=g_d, ink=0.004)
        for hy in (0.95, 1.49):
            obj('d_hbr', g_cyl(0.018, 0.018, 0.08, 8), _HQ_DARK, (s * 1.0, hy, hz * 0.55), (P2, 0, 0), g_d, ink=0)

# ---- Newsstand Kiosk (left plaza x=-4.4, z=0.4, angled toward center) ----
_NEWS = grp('hq_newsstand', (-4.4, 0, 0.4), (0, 0.36, 0), _HQ)
# Lower wooden/teal booth body & oak counter
obj('ns_base', g_rbox(2.15, 0.98, 1.35, 0.04, 2), _HQ_TEAL, (0, 0.49, 0), parent=_NEWS, ink=0.012)
obj('ns_trim', g_box(2.22, 0.14, 1.42), _HQ_DARK, (0, 0.07, 0), parent=_NEWS, ink=0.006)
obj('ns_panel', g_box(1.85, 0.66, 0.04), _HQ_MARBLE, (0, 0.52, 0.68), parent=_NEWS, ink=0.006)
obj('ns_cnt', g_rbox(2.38, 0.09, 1.62, 0.025, 2), _HQ_WOOD, (0, 1.02, 0.08), parent=_NEWS, ink=0.009)
# Back wall + interior shelves + corner posts
obj('ns_back', g_box(2.12, 1.35, 0.12), _HQ_TEAL, (0, 1.68, -0.62), parent=_NEWS, ink=0.01)
for sx in (-1.02, 1.02):
    for sz in (-0.6, 0.64):
        obj('ns_post', g_box(0.1, 1.38, 0.1), _HQ_DARK, (sx, 1.72, sz), parent=_NEWS, ink=0.006)
# Red-and-white striped pitched awning with scalloped edge
obj('ns_awn_top', g_box(2.62, 0.09, 1.88), _HQ_AWN_M, (0, 2.48, 0.18), (0.28, 0, 0), _NEWS, ink=0.012)
obj('ns_awn_val', g_box(2.62, 0.24, 0.06), _HQ_AWN_M, (0, 2.12, 1.08), parent=_NEWS, ink=0.008)
# "DAILY TECH" header signboard above awning
obj('ns_sign_bk', g_rbox(2.44, 0.56, 0.14, 0.03, 2), _HQ_DARK, (0, 2.74, 0.72), parent=_NEWS, ink=0.01)
obj('ns_sign_f', g_plane(2.34, 0.5), _HQ_NEWS_SIGN_M, (0, 2.74, 0.8), parent=_NEWS, ink=0)
# Colorful magazine racks inside & on front/side of kiosk
obj('ns_mag1', g_plane(1.75, 0.58), _HQ_MAG_M, (0, 1.66, -0.54), parent=_NEWS, ink=0)
obj('ns_mag2', g_plane(1.65, 0.46), _HQ_MAG_M, (0, 0.56, 0.72), (-0.18, 0, 0), _NEWS, ink=0)
obj('ns_mag3', g_plane(1.05, 0.56), _HQ_MAG_M, (1.12, 1.56, 0.0), (0, P2, 0), _NEWS, ink=0)
# Stacked 3D newspaper bundles on counter & wooden crate beside kiosk
for bx, by, bz, bh in [(-0.68, 1.06, 0.55, 0.22), (-0.28, 1.06, 0.6, 0.15), (0.65, 1.06, 0.52, 0.18)]:
    obj('ns_bun', g_box(0.32, bh, 0.38), _HQ_MARBLE, (bx, by + bh / 2, bz), parent=_NEWS, ink=0.006)
    obj('ns_bun_t', g_plane(0.31, 0.37), _HQ_TABLOID_M, (bx, by + bh + 0.004, bz), (-P2, 0, 0), _NEWS, ink=0)
    obj('ns_twine', g_box(0.33, 0.025, 0.03), _HQ_WOOD, (bx, by + bh * 0.5, bz), parent=_NEWS, ink=0)
# Crate with extra newspaper bundle beside kiosk
obj('ns_crate', g_box(0.56, 0.36, 0.48), _HQ_WOOD, (1.42, 0.18, 0.35), (0, -0.2, 0), _NEWS, ink=0.008)
obj('ns_cr_bun', g_box(0.38, 0.24, 0.34), _HQ_MARBLE, (1.42, 0.48, 0.35), (0, -0.2, 0), _NEWS, ink=0.006)
obj('ns_cr_top', g_plane(0.37, 0.33), _HQ_TABLOID_M, (1.42, 0.605, 0.35), (-P2, 0, -0.2), _NEWS, ink=0)
# Red & silver coffee thermos + paper cups + tip jar on counter
obj('ns_therm', g_cyl(0.06, 0.065, 0.28, 12), _HQ_RED, (0.18, 1.2, 0.35), parent=_NEWS, ink=0.005)
obj('ns_th_cap', g_cyl(0.055, 0.062, 0.07, 12), _HQ_SILVER, (0.18, 1.37, 0.35), parent=_NEWS, ink=0.004)
for cx in (0.34, 0.44):
    obj('ns_cup', g_cyl(0.042, 0.032, 0.11, 10), _HQ_WHITE, (cx, 1.12, 0.42), parent=_NEWS, ink=0.004, share='ns_cup')
# Wooden vendor stool beside newsstand
_STOOL = grp('ns_stool', (-1.45, 0, 0.25), parent=_NEWS)
obj('st_top', g_cyl(0.22, 0.22, 0.06, 14), _HQ_WOOD, (0, 0.58, 0), parent=_STOOL, ink=0.006)
for a in range(4):
    ang = a * P2 + 0.4
    obj('st_leg', g_cyl(0.024, 0.028, 0.58, 8), _HQ_DARK, (math.cos(ang) * 0.15, 0.29, math.sin(ang) * 0.15), parent=_STOOL, ink=0.004)

# ---- Right Plaza Silicon-Chip Monument Sculpture (x=4.2, z=0.2) ----
_MON = grp('hq_monument', (4.2, 0, 0.2), parent=_HQ)
obj('mon_b1', g_cyl(1.12, 1.18, 0.26, 20), _HQ_GRANITE, (0, 0.13, 0), parent=_MON, ink=0.012)
obj('mon_led', g_cyl(1.06, 1.06, 0.06, 20), _HQ_NVG_EMIT, (0, 0.28, 0), parent=_MON, ink=0)
obj('mon_b2', g_cyl(0.84, 0.92, 0.34, 20), _HQ_WHITE, (0, 0.47, 0), parent=_MON, ink=0.01)
obj('mon_crad', g_box(0.32, 0.45, 0.32), _HQ_SILVER, (0, 0.82, 0), parent=_MON, ink=0.007)
# Giant diamond-tilted Silicon Chip / GPU Die
_CHIP = grp('hq_chip_die', (0, 1.62, 0), (0, -0.35, 0), _MON)
obj('chip_sub', g_rbox(1.16, 1.16, 0.15, 0.04, 2), _HQ_DARK, (0, 0, 0), (0, 0, math.pi / 4), _CHIP, ink=0.012)
obj('chip_core', g_rbox(0.58, 0.58, 0.19, 0.03, 2), _HQ_NVG_EMIT, (0, 0, 0), (0, 0, math.pi / 4), _CHIP, ink=0.008)
obj('chip_inner', g_box(0.34, 0.34, 0.21), _HQ_DARK, (0, 0, 0), (0, 0, math.pi / 4), _CHIP, ink=0.005)
# Gold IC pins around all 4 edges of the diamond chip
_PIN_G = grp('hq_chip_pins', (0, 0, 0), (0, 0, math.pi / 4), _CHIP)
for side in (-1, 1):
    for p in range(-2, 3):
        obj('cpin_h', g_box(0.22, 0.055, 0.055), _HQ_GOLD, (side * 0.66, p * 0.2, 0), parent=_PIN_G, ink=0.003, share='cpin_h')
        obj('cpin_v', g_box(0.055, 0.22, 0.055), _HQ_GOLD, (p * 0.2, side * 0.66, 0), parent=_PIN_G, ink=0.003, share='cpin_v')
_MON_RING = obj('mon_ring', g_torus(0.95, 0.032, 32, 8), _HQ_GOLD, (0, 1.62, 0), (0.65, 0, 0), _MON, ink=0.005, smooth=True)

# ---- Plaza Benches, Streetlamps with Campus Banners, Hydrant, Trash Bin, Bollards ----
def _hq_bench(x, z, ry=0.0):
    bg_ = grp('hq_bench', (x, 0, z), (0, ry, 0), _HQ)
    for k in range(3):
        obj('bslat', g_box(1.55, 0.06, 0.14), _HQ_WOOD, (0, 0.46, -0.16 + k * 0.16), parent=bg_, ink=0.006, share='hq_bslat')
    for k in range(2):
        obj('bback', g_box(1.55, 0.12, 0.05), _HQ_WOOD, (0, 0.7 + k * 0.15, -0.26), (-0.15, 0, 0), bg_, ink=0.005, share='hq_bback')
    for sx in (-0.62, 0.62):
        obj('bleg', g_box(0.08, 0.46, 0.46), _HQ_DARK, (sx, 0.23, 0), parent=bg_, ink=0.006, share='hq_bleg')
    return bg_

_b1 = _hq_bench(-5.8, 2.85, 0.35)
obj('b_cup', g_cyl(0.04, 0.032, 0.11, 10), _HQ_WHITE, (0.35, 0.54, 0.04), parent=_b1, ink=0.004)
_b2 = _hq_bench(5.2, 2.75, -0.4)
obj('b_np', g_box(0.32, 0.03, 0.24), _HQ_MARBLE, (-0.3, 0.5, 0.02), (0, 0.2, 0), _b2, ink=0.004)

# Sleek Streetlamps with Hanging Nvidia Campus Banners (keeping crowd zone clear!)
for lx, lz, bside in [(-6.1, 3.85, 1), (-3.5, 3.95, -1), (3.6, 3.95, 1), (6.5, 3.85, -1)]:
    sl = grp('hq_slamp', (lx, 0, lz), parent=_HQ)
    obj('sl_base', g_cyl(0.14, 0.19, 0.45, 12), _HQ_DARK, (0, 0.225, 0), parent=sl, ink=0.007, share='hq_sl_b')
    obj('sl_pole', g_cyl(0.045, 0.065, 4.4, 10), _HQ_DARK, (0, 2.4, 0), parent=sl, ink=0.006, share='hq_sl_p')
    obj('sl_arm', g_box(0.65, 0.06, 0.06), _HQ_DARK, (bside * 0.3, 4.5, 0), parent=sl, ink=0.005)
    obj('sl_gl', g_sphere(0.2, 12, 10), _HQ_WARM_EMIT, (bside * 0.56, 4.38, 0), parent=sl, ink=0.006, smooth=True, share='hq_sl_gl')
    # Campus banner hanging on pole
    obj('sl_bbar', g_box(0.58, 0.04, 0.04), _HQ_SILVER, (bside * 0.32, 3.62, 0), parent=sl, ink=0.003)
    obj('sl_bbar2', g_box(0.58, 0.04, 0.04), _HQ_SILVER, (bside * 0.32, 2.66, 0), parent=sl, ink=0.003)
    obj('sl_ban', g_plane(0.52, 0.94), _HQ_BANNER_M, (bside * 0.32, 3.14, 0.02), parent=sl, ink=0)

# Fire hydrant (bright California yellow/red), modern trash bin, glowing bollards
_HYD = grp('hq_hydrant', (3.95, 0, 4.08), parent=_HQ)
obj('hy_b', g_cyl(0.13, 0.15, 0.62, 12), _HQ_YELLOW, (0, 0.31, 0), parent=_HYD, ink=0.007)
obj('hy_cap', g_sphere(0.14, 10, 8), _HQ_RED, (0, 0.64, 0), parent=_HYD, ink=0.006, smooth=True)
obj('hy_noz', g_cyl(0.055, 0.055, 0.34, 10), _HQ_RED, (0, 0.44, 0), (0, 0, P2), _HYD, ink=0.005)
# Recycling bin near bench
obj('hq_bin', g_cyl(0.24, 0.22, 0.82, 14), _HQ_TEAL, (-5.1, 0.41, 3.72), parent=_HQ, ink=0.008)
obj('hq_bin_t', g_cyl(0.26, 0.26, 0.1, 14), _HQ_SILVER, (-5.1, 0.84, 3.72), parent=_HQ, ink=0.006)
# Low illuminated walkway bollards along curb
for bx in (-4.4, -2.5, 2.8, 4.8):
    obj('hq_bol', g_cyl(0.075, 0.085, 0.72, 10), _HQ_DARK, (bx, 0.36, 4.02), parent=_HQ, ink=0.005, share='hq_bol')
    obj('hq_bol_l', g_cyl(0.078, 0.078, 0.1, 10), _HQ_NVG_EMIT, (bx, 0.62, 4.02), parent=_HQ, ink=0, share='hq_bol_l')

# ---- Lush Multi-Sphere Trees (swaying gently in anim_hq!) ----
_HQ_TREES = []
def _hq_tree(x, z, s=1.0):
    tg = grp('hq_tree', (x, 0, z), parent=_HQ)
    obj('t_grate', g_cyl(0.62 * s, 0.62 * s, 0.03, 12), _HQ_DARK, (0, 0.015, 0), parent=tg, ink=0)
    obj('t_tr', g_cyl(0.14 * s, 0.22 * s, 2.0 * s, 10), _HQ_TRUNK, (0, 1.0 * s, 0), parent=tg, ink=0.009)
    crown = grp('t_crown', (0, 2.15 * s, 0), parent=tg)
    spheres = [
        (0.0, 0.42, 0.0, 0.92, _HQ_LEAF1),
        (-0.56, 0.12, 0.24, 0.68, _HQ_LEAF3),
        (0.58, 0.16, -0.18, 0.7, _HQ_LEAF2),
        (0.05, 0.92, 0.15, 0.62, _HQ_LEAF2),
        (-0.18, 0.2, -0.52, 0.62, _HQ_LEAF1),
    ]
    for ox, oy, oz, r, m in spheres:
        obj('t_lf', g_sphere(r * s, 12, 9), m, (ox * s, oy * s, oz * s), parent=crown, ink=0.009, smooth=True)
    _HQ_TREES.append((crown, x * 0.7 + z))

for tx, tz, ts in [
    (-7.9, 1.1, 1.08), (-6.8, -1.5, 0.95), (6.9, 1.3, 1.05), (7.6, -1.6, 0.98),
    (-9.2, 3.8, 0.95), (8.8, 3.8, 1.0), (-5.5, 11.4, 1.12), (4.8, 11.6, 1.08),
]:
    _hq_tree(tx, tz, ts)

# ---- Cars on Street (parked neon-green sports car + moving yellow Silicon Valley cab!) ----
make_car(_HQ, body='#76b900', roof='#182228', loc=(2.4, 0, 5.75), ry=-P2 * 0.96)
_HQ_TAXI, _HQ_TAXI_W = make_car(_HQ, body='#f2c029', roof='#fff7de', loc=(-8.0, 0, 8.15), ry=P2)
# Little glowing TAXI roof sign
obj('taxi_top', g_rbox(0.56, 0.18, 0.24, 0.03, 2), _HQ_WARM_EMIT, (0, 1.5, -0.25), parent=_HQ_TAXI, ink=0.005)

# ---- Distant Silicon Valley Office Skyline (layered depth!) ----
_BG_BLDGS = [
    (-16.5, -14.0, 5.2, 11.5, 4.5, '#dbe6f0', '#589cc9'),
    (-10.5, -18.5, 6.0, 15.0, 5.0, '#eef3f7', '#67b0d6'),
    (-3.2, -21.0, 5.8, 13.5, 4.8, '#f0e2d0', '#c77d56'),
    (4.6, -19.5, 6.4, 16.5, 5.2, '#e3edf5', '#5ea682'),
    (12.2, -16.5, 5.6, 12.5, 4.8, '#e8eef2', '#4c8bc2'),
    (17.8, -13.5, 5.0, 10.5, 4.4, '#f2e8da', '#76b900'),
]
for bx, bz, bw, bh, bd, col, acc in _BG_BLDGS:
    obj('bg_b', g_box(bw, bh, bd), mat_toon(col, 0.65), (bx, bh / 2 - 0.1, bz), parent=_HQ, ink=0.014)
    obj('bg_a', g_box(bw + 0.12, 0.45, bd + 0.12), mat_toon(acc, 0.5), (bx, bh - 0.8, bz), parent=_HQ, ink=0.008)
    for r in range(3):
        obj('bg_w', g_box(bw * 0.84, 0.9, 0.12), _HQ_GLASS, (bx, 3.0 + r * 2.8, bz + bd / 2 + 0.05), parent=_HQ, ink=0)

# ---- Moving 3D Fluffy Clouds & Flying 3D Birds (Layer F always alive!) ----
_HQ_CLOUDS = []
for i, (cx, cy, cz, cs) in enumerate([
    (-13, 12.2, -15, 1.3), (-4, 13.5, -18, 1.5), (5, 11.8, -14, 1.2),
    (14, 13.0, -17, 1.4), (-9, 11.0, -10, 0.95), (9, 12.6, -11, 1.05),
]):
    cg = grp(f'hq_cloud_{i}', (cx, cy, cz), parent=_HQ)
    for ox, oy, oz, r in [(-0.9, -0.1, 0, 0.72), (0, 0.25, 0.1, 0.96), (0.95, -0.05, 0, 0.76), (0.4, 0.35, -0.2, 0.68)]:
        obj('cl_p', g_sphere(r * cs, 10, 8), _HQ_CLOUD, (ox * cs, oy * cs, oz * cs), parent=cg, ink=0, smooth=True, shadow=False)
    _HQ_CLOUDS.append((cg, cx, cy, cz, 0.018 + (i % 3) * 0.008))

_HQ_BIRDS = []
for i in range(5):
    bg_ = grp(f'hq_bird_{i}', (0, 9.0, -5.0), parent=_HQ)
    obj('bd_body', g_sphere(0.11, 8, 6), _HQ_WHITE, (0, 0, 0), parent=bg_, ink=0.004, shadow=False)
    wl = grp('bd_wl', (-0.06, 0.02, 0), parent=bg_)
    wr = grp('bd_wr', (0.06, 0.02, 0), parent=bg_)
    obj('bd_wlm', g_box(0.42, 0.03, 0.16), _HQ_WHITE, (-0.21, 0, 0), parent=wl, ink=0.004, shadow=False)
    obj('bd_wrm', g_box(0.42, 0.03, 0.16), _HQ_WHITE, (0.21, 0, 0), parent=wr, ink=0.004, shadow=False)
    _HQ_BIRDS.append((bg_, wl, wr, i))

# ---- 3D SCANDAL FX (hidden until ev('scandal')!) ----
def _g_folded_paper(w=0.44, h=0.56, bend=0.065):
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new()
    # 2x3 folded 3D newspaper sheet with natural V-crease & wing curl
    xs = [-w / 2, 0.0, w / 2]
    ys = [-h / 2, 0.0, h / 2]
    grid = []
    for iy, y in enumerate(ys):
        row = []
        for ix, x in enumerate(xs):
            z = bend * (1.0 - abs(ix - 1)) - 0.02 * abs(iy - 1)
            row.append(bm.verts.new((x, y, z)))
        grid.append(row)
    for iy in range(2):
        for ix in range(2):
            f = bm.faces.new([grid[iy][ix], grid[iy][ix + 1], grid[iy + 1][ix + 1], grid[iy + 1][ix]])
            uvs = [(ix * 0.5, iy * 0.5), ((ix + 1) * 0.5, iy * 0.5), ((ix + 1) * 0.5, (iy + 1) * 0.5), (ix * 0.5, (iy + 1) * 0.5)]
            for l, c in zip(f.loops, uvs):
                l[uv].uv = c
    return bm

_HQ_PAPERS = []
_rnd_hq = random.Random(77)
for i in range(16):
    p = obj(f'hq_paper_{i}', _g_folded_paper(), _HQ_TABLOID_M, (0, -5, 0), parent=_HQ, ink=0.005, share='hq_tab_mesh')
    _HQ_PAPERS.append({
        'o': p,
        'x0': -3.4 + (i / 15.0) * 4.8 + (_rnd_hq.random() - 0.5) * 0.6,
        'z0': 0.1 + _rnd_hq.random() * 2.35,
        'y0': 4.6 + _rnd_hq.random() * 2.8,
        'delay': _rnd_hq.random() * 14.0,
        'spd': 0.065 + _rnd_hq.random() * 0.04,
        'ph': _rnd_hq.random() * 6.28,
        'spin': (_rnd_hq.random() - 0.5) * 0.12,
    })

# Giant chunky 3D red wooden rubber-stamp / plaque ("SUSPECTED SPY?")
_HQ_STAMP = grp('hq_spy_stamp_g', (-1.6, 2.2, 0.2), parent=_HQ)
obj('st_block', g_rbox(1.92, 0.98, 0.16, 0.035, 2), _HQ_RED, (0, 0, -0.04), parent=_HQ_STAMP, ink=0.014)
obj('st_rim', g_rbox(1.98, 1.04, 0.05, 0.02, 2), _HQ_DARK, (0, 0, 0.02), parent=_HQ_STAMP, ink=0.006)
obj('st_face', g_plane(1.84, 0.91), _HQ_STAMP_M, (0, 0, 0.052), parent=_HQ_STAMP, ink=0)
# Turned 3D wooden rubber-stamp handle on the back so it reads as a real 3D stamp from every angle
obj('st_hneck', g_cyl(0.11, 0.18, 0.34, 14), _HQ_WOOD, (0, 0, -0.26), (P2, 0, 0), _HQ_STAMP, ink=0.008)
obj('st_hknob', g_sphere(0.22, 14, 10), _HQ_RED, (0, 0, -0.5), parent=_HQ_STAMP, ink=0.01, smooth=True)

# ---- Point Lamps (<= 4 subtle warm architectural accents) ----
lamp(_HQ, 0, 3.35, -2.0, energy=110, col=(1.0, 0.94, 0.8), r=0.5)
lamp(_HQ, -4.4, 2.0, 0.7, energy=70, col=(1.0, 0.9, 0.72), r=0.35)
lamp(_HQ, 4.2, 1.9, 0.3, energy=65, col=(0.72, 1.0, 0.45), r=0.4)


# ---- Deterministic Per-Frame Animation ----
def anim_hq(f):
    # 1. Layer F: always-alive world motion
    for cg, x0, y0, z0, spd in _HQ_CLOUDS:
        x = ((x0 + f * spd + 24.0) % 48.0) - 24.0
        cg.location = (x, y0 + math.sin(f * 0.03 + x0) * 0.12, z0)
    for bg_, wl, wr, i in _HQ_BIRDS:
        ang = f * (0.022 + i * 0.003) + i * 1.3
        bx = math.cos(ang) * (7.5 + i * 1.4)
        bz = -4.5 + math.sin(ang) * 4.2
        by = 7.6 + i * 0.72 + math.sin(f * 0.09 + i) * 0.35
        bg_.location = (bx, by, bz)
        bg_.rotation_euler = (0, -ang, 0)
        flap = math.sin(f * 0.42 + i * 1.7) * 0.58
        wl.rotation_euler = (0, 0, flap)
        wr.rotation_euler = (0, 0, -flap)
    # Rooftop flag wave & gentle tree breeze & monument ring rotation
    _HQ_FLAG.rotation_euler = (0, math.sin(f * 0.18) * 0.24, math.sin(f * 0.11) * 0.06)
    for crown, ph in _HQ_TREES:
        crown.rotation_euler = (math.sin(f * 0.05 + ph) * 0.03, 0, math.cos(f * 0.045 + ph) * 0.035)
    _MON_RING.rotation_euler = (0.65, f * 0.045, math.sin(f * 0.03) * 0.25)
    # Cruising yellow taxi across far street lane
    tx = ((f * 0.16 + 18.0) % 44.0) - 22.0
    _HQ_TAXI.location = (tx, 0, 8.15)
    for w in _HQ_TAXI_W:
        w.rotation_euler = (f * 0.42, 0, 0)

    # 2. Front Double Glass Doors (driven deterministically by boot_door, steps_boot, return_open)
    open_amt = 0.0
    for ev_name, hold in [('boot_door', 28), ('steps_boot', 30)]:
        dt = since(f, ev_name)
        if 0 <= dt < hold + 12:
            if dt < 12:
                t = dt / 12.0
                # Snappy burst open with slight overshoot bounce
                a = smooth01(t) + math.sin(t * math.pi) * 0.16
            elif dt < hold:
                a = 1.0 + math.sin((dt - 12) * 0.35) * 0.03
            else:
                a = 1.0 - smooth01((dt - hold) / 8.0)
            open_amt = max(open_amt, a * 1.72)  # ~98 deg wide outward burst
    dt_ret = since(f, 'return_open')
    if dt_ret >= 0:
        open_amt = max(open_amt, smooth01(dt_ret / 24.0) * 1.55)
    _HQ_DOOR_L.rotation_euler = (0, -open_amt, 0)
    _HQ_DOOR_R.rotation_euler = (0, open_amt, 0)

    # 3. Scandal FX: 16 fluttering 3D tabloids + giant 3D "SUSPECTED SPY?" rubber stamp
    dt_sc = since(f, 'scandal')
    sc_on = dt_sc >= 0
    for i, pd in enumerate(_HQ_PAPERS):
        po = pd['o']
        if not sc_on:
            show(po, False)
            continue
        t = dt_sc - pd['delay']
        if t < 0:
            show(po, False)
            continue
        show(po, True)
        # Flutter down and settle onto plaza steps/ground with gentle paper wobble
        y = max(0.06 + (i % 3) * 0.015, pd['y0'] - t * pd['spd'])
        air = clamp01((y - 0.1) / 1.5)
        x = pd['x0'] + math.sin(t * 0.14 + pd['ph']) * 0.65 * air
        z = pd['z0'] + math.cos(t * 0.11 + pd['ph']) * 0.42 * air
        po.location = (x, y, z)
        if air > 0.05:
            po.rotation_euler = (
                math.sin(t * 0.22 + pd['ph']) * 0.9,
                t * pd['spin'] + pd['ph'],
                math.cos(t * 0.19 + pd['ph']) * 0.85,
            )
        else:
            # Rest flat on plaza with slight flutter edge
            po.rotation_euler = (-P2 + 0.04, pd['ph'] * 1.7, 0)

    # Giant 3D "SUSPECTED SPY?" stamp slams dramatically at ev('scandal') + 15f
    dt_st = dt_sc - 15
    if dt_st >= 0:
        show(_HQ_STAMP, True)
        if dt_st < 7:
            u = dt_st / 7.0
            # Fast slam forward from camera-side / up into place
            z_off = (1.0 - u * u) * 2.8
            sc = 1.65 - 0.65 * (u * u)
        elif dt_st < 15:
            u = (dt_st - 7) / 8.0
            z_off = 0.0
            sc = 1.0 + math.sin(u * math.pi) * 0.14
        else:
            z_off = 0.0
            sc = 1.0 + math.sin((dt_st - 15) * 0.08) * 0.02
        _HQ_STAMP.location = (-1.6, 2.2 + math.sin(dt_st * 0.07) * 0.03, 0.2 + z_off)
        _HQ_STAMP.rotation_euler = (0.04, 0.18, 0.07 + math.sin(dt_st * 0.09) * 0.02)
        _HQ_STAMP.scale = (sc, sc, sc)
        # Stamp impact shock ring (frames 6..18 after stamp start)
        if 6 <= dt_st <= 18:
            rt = (dt_st - 6) / 12.0
            rg = RINGS[0]
            show(rg['o'], True)
            rg['o'].location = (-1.6, 2.2, 0.15)
            rg['o'].rotation_euler = (0, 0.18, rt * 1.4)
            s_r = 0.7 + rt * 1.5
            rg['o'].scale = (s_r, s_r, s_r)
            set_alpha(rg['m'], (1.0 - rt) * 0.85)
    else:
        show(_HQ_STAMP, False)

    # 4. Shock puffs on steps_boot (and door slam on boot_door+34)
    dt_sb = since(f, 'steps_boot')
    if 0 <= dt_sb <= 26:
        for i in range(8):
            pf = PUFFS[i]
            pt = (dt_sb - i * 1.6) / 14.0
            if 0.0 <= pt <= 1.0:
                show(pf['o'], True)
                pz = -1.2 + i * 0.28 + pt * 0.35
                py = max(0.14, 0.95 - i * 0.11 + pt * 0.42)
                px = math.sin(i * 2.3) * (0.45 + pt * 0.4)
                pf['o'].location = (px, py, pz)
                rad = 0.16 + math.sin(pt * math.pi) * 0.28
                pf['o'].scale = (rad, rad * 0.85, rad)
                set_alpha(pf['m'], (1.0 - pt) * 0.78)
    dt_bd_slam = since(f, 'boot_door') - 34
    if 0 <= dt_bd_slam <= 12:
        for i in range(4):
            pf = PUFFS[10 + i]
            pt = dt_bd_slam / 12.0
            show(pf['o'], True)
            pf['o'].location = ((i - 1.5) * 0.55, 1.4 + (i % 2) * 0.7 + pt * 0.2, -2.5 + pt * 0.4)
            rad = 0.14 + math.sin(pt * math.pi) * 0.22
            pf['o'].scale = (rad, rad, rad)
            set_alpha(pf['m'], (1.0 - pt) * 0.7)


ANIM['hq'] = anim_hq

PREVIEW_CAMS['hq'] = [
    # 0: Hero wide establishing shot of Nvidia HQ, stairs, newsstand, chip monument & street
    {'pos': [0.4, 2.3, 9.2], 'look': [0.0, 2.7, -2.5], 'fov': 48},
    # 1: Left angled shot framing Newsstand Kiosk + Scandal/Stamp zone + HQ entrance
    {'pos': [-2.4, 1.85, 5.4], 'look': [-2.1, 1.8, -0.5], 'fov': 46},
    # 2: Right angled shot framing Stairs + Silicon-Chip Monument + Sports Car + Facade
    {'pos': [4.8, 2.0, 5.6], 'look': [0.6, 2.2, -1.6], 'fov': 46},
]

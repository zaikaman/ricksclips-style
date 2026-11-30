# Set 7: gags — Two Side-by-Side Jacket-Gag Rooms (Upscale Dinner at x=-4.5 | Steamy Cartoon Shower at x=+4.5)
SET_X['gags'] = 480
_G_GG = grp('set_gags', (SET_X['gags'], 0, 0))
SETS['gags'] = _G_GG
SET_LOOK['gags'] = ('#b8d4ec', 0.55, 0.9, (1.0, 0.96, 0.90), {'sun_rot': (48, 0, -20), 'fill': 110, 'exposure': 0.22})

def _gg_sh(key, fn):
    return None if key in MESHES else fn()

# Shared divider wall at x=0 (thick solid partition so neither room leaks into the other's camera)
obj('gg_divider', g_box(1.0, 4.4, 7.6), mat_toon('#2c2224'), (0.0, 2.2, 0.0), parent=_G_GG, ink=0)

# ==============================================================================
# LEFT ROOM: UPSCALE DINNER (x=-8.0..-0.5, center x=-4.5, z=-3.5..3.5, h=4.0)
# ==============================================================================
_G_DIN = grp('gg_dinner', (-4.5, 0, 0), parent=_G_GG)  # local x in [-3.5..+4.0], z in [-3.5..+3.5]

_M_BURG     = mat_toon('#7d1828', 0.48, 0.25)
_M_VELVET   = mat_toon('#a31d32', 0.72, 0.12)
_M_GOLD_BR  = mat_toon('#e8b842', 0.20, 0.88)
_M_DARKW    = mat_toon('#4d2618', 0.42, 0.30)
_M_LINEN    = mat_toon('#fbf7ef', 0.70, 0.10)
_M_SILVER   = mat_toon('#e8f0f6', 0.14, 0.95)
_M_WINE_GL  = mat_toon('#d8eef8', 0.10, 0.80)
_M_WINE_RED = mat_toon('#8a0e22', 0.18, 0.65)
_M_BREAD    = mat_toon('#e09b42', 0.68, 0.12)
_M_WICKER   = mat_toon('#b57c3e', 0.72, 0.12)
_M_PLANT    = mat_toon('#2f8f4e', 0.55, 0.15)
_M_FLAME_O  = mat_emit('#ff9a24', 3.6)
_M_FLAME_Y  = mat_emit('#fff394', 5.0)
_M_CANDLE_R = mat_toon('#cc2432', 0.35, 0.30)
_M_CANDLE_W = mat_toon('#fff5dc', 0.42, 0.25)

# Shell: floor, back wall, left wall (local x=-3.5 => set x=-8.0), right wall (local x=+4.0 => set x=-0.5), ceiling y=4.0
# Room width = 7.5 (center offset +0.25 relative to x=-4.5)
obj('din_floor', g_plane(7.5, 7.0), mat_tex('gags_bistro_floor', rep=(4, 4), rough=0.40), (0.25, 0, 0), (-P2, 0, 0), _G_DIN, ink=0)
obj('din_wback', g_plane(7.5, 4.0), mat_tex('gags_bistro_wall', rep=(4, 2), rough=0.65), (0.25, 2.0, -3.5), (0, 0, 0), _G_DIN, ink=0)
obj('din_wleft', g_plane(7.0, 4.0), mat_tex('gags_bistro_wall', rep=(4, 2), rough=0.65), (-3.5, 2.0, 0), (0, P2, 0), _G_DIN, ink=0)
obj('din_wright', g_plane(7.0, 4.0), mat_tex('gags_bistro_wall', rep=(4, 2), rough=0.65), (4.0, 2.0, 0), (0, -P2, 0), _G_DIN, ink=0)
obj('din_ceil', g_plane(7.5, 7.0), mat_toon('#f2e5ce', 0.65), (0.25, 4.0, 0), (P2, 0, 0), _G_DIN, ink=0)

# Coffered ceiling crown molding & decorative gold beams
obj('din_crown_b', g_box(7.5, 0.16, 0.16), _M_GOLD_BR, (0.25, 3.92, -3.42), parent=_G_DIN, ink=0.008)
obj('din_crown_l', g_box(0.16, 0.16, 7.0), _M_GOLD_BR, (-3.42, 3.92, 0), parent=_G_DIN, ink=0.008)
obj('din_crown_r', g_box(0.16, 0.16, 7.0), _M_GOLD_BR, (3.92, 3.92, 0), parent=_G_DIN, ink=0.008)
for bz in (-1.8, 0.6):
    obj(f'din_cbeam_{bz}', g_box(7.4, 0.14, 0.18), _M_BURG, (0.25, 3.93, bz), parent=_G_DIN, ink=0.008)

# Rich Burgundy Wood Wainscoting (y=0..1.15) + Gold Chair Rail + Raised Trim Panels
obj('din_wb_base', g_box(7.5, 1.12, 0.08), _M_BURG, (0.25, 0.56, -3.46), parent=_G_DIN, ink=0.008)
obj('din_wb_rail', g_box(7.5, 0.08, 0.13), _M_GOLD_BR, (0.25, 1.15, -3.44), parent=_G_DIN, ink=0.006)
for wx in (-2.7, -1.5, -0.3, 0.9, 2.1, 3.3):
    obj(f'din_wpan_b_{wx}', _gg_sh('din_wp', lambda: g_box(0.92, 0.72, 0.04)), _M_VELVET,
        (wx, 0.56, -3.41), parent=_G_DIN, ink=0.005, share='din_wp')
for side, sx_w, ry_w in (('l', -3.46, P2), ('r', 3.96, -P2)):
    obj(f'din_ws_base_{side}', g_box(0.08, 1.12, 7.0), _M_BURG, (sx_w, 0.56, 0), parent=_G_DIN, ink=0.008)
    obj(f'din_ws_rail_{side}', g_box(0.13, 0.08, 7.0), _M_GOLD_BR, (sx_w + (0.02 if side == 'l' else -0.02), 1.15, 0), parent=_G_DIN, ink=0.006)
    for wz in (-2.5, -1.2, 0.1, 1.4, 2.6):
        obj(f'din_wpan_{side}_{wz}', _gg_sh('din_wp', lambda: g_box(0.92, 0.72, 0.04)), _M_VELVET,
            (sx_w + (0.05 if side == 'l' else -0.05), 0.56, wz), (0, ry_w, 0), _G_DIN, ink=0.005, share='din_wp')

# Tall Arched Bistro Window on Back-Left (x=-2.15) showing warm Parisian evening glow + Velvet Curtains
obj('din_win_sky', g_plane(1.35, 2.15), mat_emit('#3358a8', 0.95), (-2.15, 2.42, -3.46), parent=_G_DIN, ink=0, shadow=False)
obj('din_win_glow', g_circle(0.42, 18), mat_emit('#ffcf6e', 1.4), (-2.15, 2.25, -3.44), parent=_G_DIN, ink=0, shadow=False)
# White window frame & mullions
for wx_f in (-2.84, -1.46): obj(f'din_wfv_{wx_f}', g_box(0.10, 2.25, 0.12), _M_LINEN, (wx_f, 2.42, -3.42), parent=_G_DIN, ink=0.006)
for wy_f in (1.32, 3.52):   obj(f'din_wfh_{wy_f}', g_box(1.48, 0.10, 0.12), _M_LINEN, (-2.15, wy_f, -3.42), parent=_G_DIN, ink=0.006)
obj('din_wm_v', g_box(0.05, 2.15, 0.08), _M_LINEN, (-2.15, 2.42, -3.41), parent=_G_DIN, ink=0.004)
for wy_m in (2.05, 2.78): obj(f'din_wm_h_{wy_m}', g_box(1.36, 0.05, 0.08), _M_LINEN, (-2.15, wy_m, -3.41), parent=_G_DIN, ink=0.004)

# Velvet Curtains with Gold Rods & Tiebacks flanking back-left window AND back-right wall
for cx_c in (-2.15, 2.35):
    obj(f'din_crod_{cx_c}', g_cyl(0.032, 0.032, 2.05, 10), _M_GOLD_BR, (cx_c, 3.64, -3.32), (0, 0, P2), _G_DIN, ink=0.004)
    for sx in (-1, 1):
        obj(f'din_cfinal_{cx_c}_{sx}', g_sphere(0.06, 10, 8), _M_GOLD_BR, (cx_c + sx * 1.04, 3.64, -3.32), parent=_G_DIN, ink=0.004)
        # Sculpted velvet curtain folds (2 vertical tapered cylinders + gathered tieback)
        for fi, dx in enumerate((-0.08, 0.08)):
            obj(f'din_curt_{cx_c}_{sx}_{fi}', g_cyl(0.15, 0.21, 2.65, 12), _M_VELVET,
                (cx_c + sx * 0.78 + dx, 2.28, -3.32), (0, 0, -sx * 0.05), _G_DIN, ink=0.008)
        obj(f'din_ctie_{cx_c}_{sx}', g_torus(0.17, 0.035, 16, 6), _M_GOLD_BR,
            (cx_c + sx * 0.80, 1.85, -3.30), (P2, 0, 0), _G_DIN, ink=0.004)

# Gold-Framed Paintings & Bistro Menu Plaque
def _framed_art(parent, name, tex_name, loc, rot, w, h):
    fg = grp(name, loc, rot, parent)
    obj(name + '_fr', g_rbox(w + 0.16, h + 0.16, 0.07, 0.015, 2), _M_GOLD_BR, (0, 0, 0), parent=fg, ink=0.008)
    obj(name + '_art', g_plane(w, h), text_mat(tex_name), (0, 0, 0.038), parent=fg, ink=0)
    # Brass picture lamp above frame
    obj(name + '_pl', g_cyl(0.025, 0.025, 0.34, 8), _M_GOLD_BR, (0, h / 2 + 0.16, 0.10), (0, 0, P2), fg, ink=0.003)

_framed_art(_G_DIN, 'din_p1', 'gags_painting1', (0.05, 2.45, -3.44), (0, 0, 0), 0.95, 1.25)
_framed_art(_G_DIN, 'din_p2', 'gags_painting2', (2.35, 2.45, -3.44), (0, 0, 0), 0.85, 1.15)
_framed_art(_G_DIN, 'din_menu_pl', 'gags_menu', (-3.44, 2.25, -1.1), (0, P2, 0), 0.72, 1.08)
_framed_art(_G_DIN, 'din_p3', 'gags_painting1', (3.94, 2.35, -1.0), (0, -P2, 0), 0.88, 1.15)

# Hanging Ornate 3D Brass Chandelier (above hero table at local (0, 3.15, -0.35))
_GG_FLAMES = []
_CHAND = grp('din_chand', (0.0, 3.20, -0.35), parent=_G_DIN)
obj('din_ch_chain', g_cyl(0.025, 0.025, 0.82, 8), _M_GOLD_BR, (0, 0.41, 0), parent=_CHAND, ink=0.004)
obj('din_ch_stem', g_cyl(0.06, 0.12, 0.42, 14), _M_GOLD_BR, (0, -0.10, 0), parent=_CHAND, ink=0.006)
obj('din_ch_orb', g_sphere(0.11, 12, 10), _M_GOLD_BR, (0, -0.34, 0), parent=_CHAND, ink=0.006, smooth=True)
obj('din_ch_ring', g_torus(0.56, 0.024, 28, 6), _M_GOLD_BR, (0, -0.16, 0), (P2, 0, 0), _CHAND, ink=0.005)
for ci in range(6):
    a = ci / 6.0 * math.pi * 2
    ca, sa = math.cos(a), math.sin(a)
    obj(f'din_ch_arm_{ci}', g_tube([(ca * 0.08, -0.22, sa * 0.08), (ca * 0.34, -0.28, sa * 0.34), (ca * 0.56, -0.14, sa * 0.56)], 0.018, 6),
        _M_GOLD_BR, parent=_CHAND, ink=0.003)
    obj(f'din_ch_cup_{ci}', _gg_sh('din_cup', lambda: g_cyl(0.06, 0.03, 0.05, 10)), _M_GOLD_BR,
        (ca * 0.56, -0.12, sa * 0.56), parent=_CHAND, ink=0.003, share='din_cup')
    obj(f'din_ch_cnd_{ci}', _gg_sh('din_cc', lambda: g_cyl(0.024, 0.024, 0.18, 10)), _M_CANDLE_W,
        (ca * 0.56, -0.01, sa * 0.56), parent=_CHAND, ink=0.003, share='din_cc')
    fl = obj(f'din_ch_fl_{ci}', _gg_sh('din_fl', lambda: g_cone(0.024, 0.085, 8)), _M_FLAME_Y,
             (ca * 0.56, 0.125, sa * 0.56), parent=_CHAND, ink=0, share='din_fl', shadow=False)
    _GG_FLAMES.append((fl, 0.125, ci))

# ---------------- Hero Candlelight Dinner Table at local (0, 0, -0.2) => set (-4.5, 0, -0.2) ----------------
_TB = grp('din_hero_table', (0.0, 0.0, -0.2), parent=_G_DIN)
# Sculpted crisp white tablecloth + burgundy runner
obj('din_tb_skirt', g_cyl(0.74, 0.86, 0.72, 24), _M_LINEN, (0, 0.40, 0), parent=_TB, ink=0.012)
obj('din_tb_top', g_cyl(0.76, 0.76, 0.06, 24), _M_LINEN, (0, 0.76, 0), parent=_TB, ink=0.008)
obj('din_tb_run', g_box(0.38, 0.02, 1.54), _M_VELVET, (0, 0.795, 0), parent=_TB, ink=0.004)

# Silver Dome Cloche + Platter
obj('din_platter', g_cyl(0.24, 0.21, 0.025, 20), _M_SILVER, (0.0, 0.81, -0.05), parent=_TB, ink=0.005)
obj('din_cloche', g_sphere(0.19, 18, 12), _M_SILVER, (0.0, 0.82, -0.05), parent=_TB, ink=0.007, smooth=True)
obj('din_cloche_k', g_sphere(0.036, 10, 8), _M_GOLD_BR, (0.0, 1.02, -0.05), parent=_TB, ink=0.004, smooth=True)

# 2 Red Candles in Brass Candlesticks with Animated 3D Flames
for ci, cx_c in enumerate((-0.26, 0.26)):
    obj(f'din_cs_b_{ci}', g_cyl(0.04, 0.075, 0.04, 12), _M_GOLD_BR, (cx_c, 0.81, -0.24), parent=_TB, ink=0.004)
    obj(f'din_cs_s_{ci}', g_cyl(0.018, 0.022, 0.14, 10), _M_GOLD_BR, (cx_c, 0.89, -0.24), parent=_TB, ink=0.003)
    obj(f'din_cnd_r_{ci}', g_cyl(0.022, 0.024, 0.24, 12), _M_CANDLE_R, (cx_c, 1.07, -0.24), parent=_TB, ink=0.004)
    fl_o = obj(f'din_tfl_o_{ci}', g_cone(0.028, 0.095, 10), _M_FLAME_O, (cx_c, 1.23, -0.24), parent=_TB, ink=0, shadow=False)
    fl_i = obj(f'din_tfl_i_{ci}', g_cone(0.016, 0.06, 8), _M_FLAME_Y, (cx_c, 1.22, -0.24), parent=_TB, ink=0, shadow=False)
    _GG_FLAMES.append((fl_o, 1.23, 10 + ci))
    _GG_FLAMES.append((fl_i, 1.22, 12 + ci))

# 2 Stemmed Wine Glasses + Wine Bottle
def _wine_glass(parent, name, x, y, z):
    wg = grp(name, (x, y, z), parent=parent)
    obj(name + '_b', _gg_sh('wg_b', lambda: g_cyl(0.045, 0.045, 0.012, 12)), _M_WINE_GL, (0, 0.006, 0), parent=wg, ink=0.003, share='wg_b')
    obj(name + '_s', _gg_sh('wg_s', lambda: g_cyl(0.009, 0.009, 0.11, 8)), _M_WINE_GL, (0, 0.065, 0), parent=wg, ink=0.002, share='wg_s')
    obj(name + '_c', _gg_sh('wg_c', lambda: g_cyl(0.052, 0.032, 0.11, 14)), _M_WINE_GL, (0, 0.16, 0), parent=wg, ink=0.004, share='wg_c')
    obj(name + '_w', _gg_sh('wg_w', lambda: g_cyl(0.042, 0.026, 0.06, 12)), _M_WINE_RED, (0, 0.14, 0), parent=wg, ink=0, share='wg_w')

_wine_glass(_TB, 'din_wg1', -0.34, 0.79, 0.12)
_wine_glass(_TB, 'din_wg2',  0.34, 0.79, 0.12)
# Tall green wine bottle
obj('din_wb_b', g_cyl(0.048, 0.050, 0.22, 14), mat_toon('#1c5932', 0.2, 0.7), (0.44, 0.90, -0.05), parent=_TB, ink=0.005)
obj('din_wb_n', g_cyl(0.018, 0.046, 0.13, 12), mat_toon('#1c5932', 0.2, 0.7), (0.44, 1.07, -0.05), parent=_TB, ink=0.004)
obj('din_wb_c', g_cyl(0.020, 0.020, 0.05, 10), _M_GOLD_BR, (0.44, 1.15, -0.05), parent=_TB, ink=0.003)

# Wicker Bread Basket with Crusty Golden Bread Rolls
obj('din_bbask', g_cyl(0.15, 0.11, 0.09, 14), _M_WICKER, (-0.36, 0.835, -0.04), parent=_TB, ink=0.005)
for bi, (bx, by, bz, ry) in enumerate([(-0.40, 0.90, -0.06, 0.4), (-0.32, 0.91, -0.02, -0.3), (-0.36, 0.93, -0.09, 0.9)]):
    b_o = obj(f'din_roll_{bi}', g_sphere(0.065, 12, 8), _M_BREAD, (bx, by, bz), (0, ry, 0), _TB, ink=0.004, smooth=True)
    b_o.scale = (1.35, 0.75, 0.85)
# Side plates & flatware
for sx in (-1, 1):
    obj(f'din_plate_{sx}', g_cyl(0.14, 0.11, 0.02, 18), _M_LINEN, (sx * 0.0, 0.80, 0.40 if sx > 0 else -0.46), parent=_TB, ink=0.004)

# Plush Bistro Dining Chairs (hero chair tucked cleanly behind character anchor at z=-1.0 => chair at z=-1.45)
def _bistro_chair(parent, name, x, z, ry):
    cg = grp(name, (x, 0, z), (0, ry, 0), parent)
    obj(name + '_st', _gg_sh('bc_st', lambda: g_rbox(0.48, 0.08, 0.46, 0.03, 2)), _M_VELVET, (0, 0.48, 0), parent=cg, ink=0.006, share='bc_st')
    obj(name + '_bk', _gg_sh('bc_bk', lambda: g_rbox(0.46, 0.54, 0.08, 0.03, 2)), _M_VELVET, (0, 0.86, -0.21), parent=cg, ink=0.007, share='bc_bk')
    obj(name + '_bf', _gg_sh('bc_bf', lambda: g_rbox(0.50, 0.58, 0.05, 0.02, 2)), _M_GOLD_BR, (0, 0.86, -0.24), parent=cg, ink=0.005, share='bc_bf')
    for sx in (-1, 1):
        for sz in (-1, 1):
            obj(f'{name}_lg_{sx}_{sz}', _gg_sh('bc_lg', lambda: g_cyl(0.022, 0.018, 0.48, 8)), _M_DARKW,
                (sx * 0.20, 0.24, sz * 0.19), parent=cg, ink=0.003, share='bc_lg')

_bistro_chair(_G_DIN, 'din_ch_hero', 0.0, -1.45, 0.0)

# Side Tables with Chairs + Potted Palms + Wine Sideboard (rich clutter in every corner!)
for si, (tx, tz) in enumerate([(-2.35, -1.25), (2.35, -1.15)]):
    st = grp(f'din_side_t_{si}', (tx, 0, tz), parent=_G_DIN)
    obj(f'din_st_sk_{si}', _gg_sh('dst_sk', lambda: g_cyl(0.54, 0.62, 0.72, 18)), _M_LINEN, (0, 0.38, 0), parent=st, ink=0.01, share='dst_sk')
    obj(f'din_st_tp_{si}', _gg_sh('dst_tp', lambda: g_cyl(0.55, 0.55, 0.05, 18)), _M_LINEN, (0, 0.75, 0), parent=st, ink=0.006, share='dst_tp')
    obj(f'din_st_vt_{si}', g_cyl(0.035, 0.035, 0.10, 10), _M_CANDLE_R, (0, 0.82, 0), parent=st, ink=0.003)
    fl = obj(f'din_st_fl_{si}', g_cone(0.022, 0.07, 8), _M_FLAME_Y, (0, 0.90, 0), parent=st, ink=0, shadow=False)
    _GG_FLAMES.append((fl, 0.90, 20 + si))
    _wine_glass(st, f'din_swg_{si}', 0.18, 0.77, 0.12)
    _bistro_chair(_G_DIN, f'din_sch_{si}a', tx - 0.70, tz, P2)
    _bistro_chair(_G_DIN, f'din_sch_{si}b', tx + 0.70, tz, -P2)

# Wine Sideboard at back-right (x=2.3, z=-3.0)
obj('din_sb_body', g_rbox(1.55, 0.95, 0.56, 0.03, 2), _M_DARKW, (2.3, 0.48, -3.05), parent=_G_DIN, ink=0.01)
obj('din_sb_top', g_box(1.62, 0.06, 0.62), _M_GOLD_BR, (2.3, 0.97, -3.05), parent=_G_DIN, ink=0.006)
for bi in range(4):
    obj(f'din_sb_bot_{bi}', _gg_sh('din_bot', lambda: g_cyl(0.038, 0.042, 0.28, 10)),
        mat_toon('#1c5932'), (1.75 + bi * 0.15, 1.14, -3.05), parent=_G_DIN, ink=0.004, share='din_bot')
obj('din_ice_bkt', g_cyl(0.14, 0.10, 0.24, 14), _M_SILVER, (2.72, 1.12, -3.05), parent=_G_DIN, ink=0.005)

# Potted Lush Indoor Plants in back corners + foreground side framing
for pi, (px, pz) in enumerate([(-2.85, -2.85), (3.35, -2.85), (-2.85, 1.65), (3.15, 1.75)]):
    pg = grp(f'din_plt_{pi}', (px, 0, pz), parent=_G_DIN)
    obj(f'din_pot_{pi}', _gg_sh('din_pot', lambda: g_cyl(0.24, 0.17, 0.42, 14)), _M_GOLD_BR, (0, 0.21, 0), parent=pg, ink=0.008, share='din_pot')
    obj(f'din_stem_{pi}', g_cyl(0.04, 0.05, 0.95, 8), _M_DARKW, (0, 0.78, 0), parent=pg, ink=0.005)
    for fi, (fx, fy, fz, fr) in enumerate([(0, 1.48, 0, 0.34), (-0.22, 1.28, 0.12, 0.26), (0.24, 1.24, -0.10, 0.27), (0.05, 1.22, 0.22, 0.24)]):
        obj(f'din_lf_{pi}_{fi}', _gg_sh(f'dlf_{fi}', lambda r=fr: g_sphere(r, 12, 8)), _M_PLANT, (fx, fy, fz), parent=pg, ink=0.007, share=f'dlf_{fi}', smooth=True)


# ==============================================================================
# RIGHT ROOM: STEAMY CARTOON SHOWER (x=0.5..8.0, center x=+4.5, z=-3.5..3.5, h=3.8)
# ==============================================================================
_G_SHW = grp('gg_shower', (4.5, 0, 0), parent=_G_GG)   # local x in [-4.0..+3.5], z in [-3.5..+3.5]

_M_CHROME   = mat_toon('#eef6fc', 0.10, 0.95)
_M_PORC     = mat_toon('#fafdff', 0.22, 0.65)
_M_DUCK_Y   = mat_toon('#ffd929', 0.32, 0.35)
_M_DUCK_O   = mat_toon('#ff7724', 0.40, 0.25)
_M_PINK_TWL = mat_toon('#ff6ca0', 0.78, 0.08)
_M_AQUA_TWL = mat_toon('#4fd9e3', 0.78, 0.08)
_M_DROP     = mat_toon('#3ce6ff', 0.12, 0.85, '#3ce6ff', 0.35)
_M_GLASS    = mat_fade('#b8f2ff', emit=False); set_alpha(_M_GLASS, 0.24)
_M_TRIM_T   = mat_toon('#1ea8b8', 0.30, 0.45)

# Shell: floor, back wall, left divider wall (local x=-4.0 => set x=+0.5), right wall (local x=+3.5 => set x=+8.0), ceiling y=3.8
# Room width = 7.5 (center offset -0.25 relative to x=+4.5)
obj('shw_floor', g_plane(7.5, 7.0), mat_tex('gags_bath_floor', rep=(5, 5), rough=0.30), (-0.25, 0, 0), (-P2, 0, 0), _G_SHW, ink=0)
obj('shw_wback', g_plane(7.5, 3.8), mat_tex('gags_tile', rep=(6, 3), rough=0.28), (-0.25, 1.9, -3.5), (0, 0, 0), _G_SHW, ink=0)
obj('shw_wleft', g_plane(7.0, 3.8), mat_tex('gags_tile', rep=(6, 3), rough=0.28), (-4.0, 1.9, 0), (0, P2, 0), _G_SHW, ink=0)
obj('shw_wright', g_plane(7.0, 3.8), mat_tex('gags_tile', rep=(6, 3), rough=0.28), (3.5, 1.9, 0), (0, -P2, 0), _G_SHW, ink=0)
obj('shw_ceil', g_plane(7.5, 7.0), mat_toon('#eef9fc', 0.50), (-0.25, 3.8, 0), (P2, 0, 0), _G_SHW, ink=0)
# White porcelain baseboard & turquoise dado trim along back wall
obj('shw_bb', g_box(7.5, 0.14, 0.06), _M_PORC, (-0.25, 0.07, -3.47), parent=_G_SHW, ink=0.005)
obj('shw_dado', g_box(7.5, 0.09, 0.06), _M_TRIM_T, (-0.25, 1.80, -3.47), parent=_G_SHW, ink=0.005)
# Ceiling warm dome lamp
obj('shw_clmp', g_sphere(0.28, 16, 10), mat_emit('#fff8e6', 2.2), (0, 3.74, -0.5), parent=_G_SHW, ink=0.006, shadow=False)

# ---------------- Glass-Framed Shower Stall centered at local (0, 0, -1.2) => set (4.5, 0, -1.2) ----------------
# Tiled back partition alcove wall right behind shower at z=-2.20 so shower plumbing + funny sign sit close & crisp!
obj('shw_alcove_w', g_box(2.34, 3.78, 0.14), mat_tex('gags_tile', rep=(2, 3), rough=0.28), (0.0, 1.89, -2.22), parent=_G_SHW, ink=0.008)
obj('shw_alcove_top', g_box(2.42, 0.08, 0.22), _M_TRIM_T, (0.0, 3.76, -2.22), parent=_G_SHW, ink=0.005)
# Raised white porcelain shower curb rim (floor inside stays at y=0.015 so anchor y=0 never sinks!)
obj('shw_pan_fl', g_plane(2.04, 1.84), _M_PORC, (0.0, 0.015, -1.2), (-P2, 0, 0), _G_SHW, ink=0)
obj('shw_drain', g_circle(0.11, 16), _M_CHROME, (0.0, 0.022, -1.1), (-P2, 0, 0), _G_SHW, ink=0)
obj('shw_curb_f', g_rbox(2.22, 0.11, 0.12, 0.02, 2), _M_PORC, (0.0, 0.055, -0.25), parent=_G_SHW, ink=0.006)
for sx in (-1, 1):
    obj(f'shw_curb_s_{sx}', g_rbox(0.12, 0.11, 1.98, 0.02, 2), _M_PORC, (sx * 1.06, 0.055, -1.2), parent=_G_SHW, ink=0.006)
    # Chrome frame vertical posts + top horizontal rail + glass side panels
    obj(f'shw_post_f_{sx}', g_cyl(0.032, 0.032, 2.38, 12), _M_CHROME, (sx * 1.06, 1.24, -0.26), parent=_G_SHW, ink=0.005)
    obj(f'shw_post_b_{sx}', g_cyl(0.032, 0.032, 2.38, 12), _M_CHROME, (sx * 1.06, 1.24, -2.14), parent=_G_SHW, ink=0.005)
    obj(f'shw_rail_s_{sx}', g_cyl(0.028, 0.028, 1.92, 10), _M_CHROME, (sx * 1.06, 2.42, -1.20), (P2, 0, 0), _G_SHW, ink=0.004)
    obj(f'shw_glass_s_{sx}', g_plane(1.84, 2.28), _M_GLASS, (sx * 1.06, 1.24, -1.20), (0, -sx * P2, 0), _G_SHW, ink=0, shadow=False)
# Top front chrome bar
obj('shw_rail_f', g_cyl(0.028, 0.028, 2.16, 10), _M_CHROME, (0.0, 2.42, -0.26), (0, 0, P2), _G_SHW, ink=0.004)
# Open glass shower door swung outward on the right (keeps center sightline wide open!)
_DOOR_G = grp('shw_door', (1.06, 1.24, -0.26), (0, -0.95, 0), _G_SHW)
obj('shw_door_gl', g_plane(0.88, 2.24), _M_GLASS, (-0.46, 0, 0), parent=_DOOR_G, ink=0, shadow=False)
obj('shw_door_fr', g_box(0.04, 2.26, 0.04), _M_CHROME, (-0.90, 0, 0), parent=_DOOR_G, ink=0.004)
obj('shw_door_hdl', g_cyl(0.022, 0.022, 0.34, 10), _M_CHROME, (-0.78, -0.10, 0.06), parent=_DOOR_G, ink=0.004)

# Curved Chrome Shower Pipe + Oversized Showerhead Overhead at local (0, 2.75, -1.1) => set (4.5, 2.75, -1.1)
obj('shw_pipe', g_tube([(0, 2.38, -2.14), (0, 2.76, -2.02), (0, 2.94, -1.62), (0, 2.86, -1.22), (0, 2.76, -1.10)], 0.036, 12),
    _M_CHROME, parent=_G_SHW, ink=0.006)
obj('shw_flange', g_cyl(0.09, 0.09, 0.04, 16), _M_CHROME, (0, 2.38, -2.13), (P2, 0, 0), _G_SHW, ink=0.004)
obj('shw_head', g_cyl(0.06, 0.21, 0.16, 20), _M_CHROME, (0, 2.71, -1.10), (0.06, 0, 0), _G_SHW, ink=0.008)
obj('shw_head_face', g_circle(0.195, 20), mat_toon('#7eb8cc', 0.3), (0, 2.625, -1.10), (P2 + 0.06, 0, 0), _G_SHW, ink=0)
# Chrome hot/cold mixer valve knobs on back shower wall
obj('shw_valve_pl', g_rbox(0.46, 0.18, 0.05, 0.03, 2), _M_CHROME, (0, 1.25, -2.13), parent=_G_SHW, ink=0.005)
for vx, vcol in ((-0.15, '#e63232'), (0.15, '#2b7de8')):
    obj(f'shw_vk_{vx}', g_cyl(0.045, 0.045, 0.08, 12), _M_CHROME, (vx, 1.25, -2.08), (P2, 0, 0), _G_SHW, ink=0.004)
    obj(f'shw_vc_{vx}', g_sphere(0.026, 10, 8), mat_toon(vcol), (vx, 1.25, -2.03), parent=_G_SHW, ink=0.002)

# FUNNY SIGN: "NO LEATHER IN SHOWER" prominently mounted right above the shower wall (clearly legible in 9:16!)
obj('shw_sign_bg', g_rbox(1.52, 0.76, 0.06, 0.02, 2), mat_toon('#221c1a'), (0.0, 3.24, -2.14), parent=_G_SHW, ink=0.008)
obj('shw_sign', g_plane(1.44, 0.68), text_mat('gags_shower_sign'), (0.0, 3.24, -2.10), parent=_G_SHW, ink=0)

# Corner Soap Shelves + Cute 3D Yellow Rubber Ducky + Colorful Shampoo Bottles
obj('shw_shelf_l', g_rbox(0.54, 0.045, 0.26, 0.015, 2), _M_PORC, (-0.72, 1.38, -2.01), parent=_G_SHW, ink=0.005)
obj('shw_shelf_r', g_rbox(0.54, 0.045, 0.26, 0.015, 2), _M_PORC, ( 0.72, 1.28, -2.01), parent=_G_SHW, ink=0.005)

# CUTE 3D YELLOW RUBBER DUCKY on left soap shelf!
_SHW_DUCK = grp('shw_duck', (-0.72, 1.48, -1.98), (0, 0.45, 0), _G_SHW)
_dk_b = obj('shw_dk_b', g_sphere(0.095, 14, 10), _M_DUCK_Y, (0, 0, 0), parent=_SHW_DUCK, ink=0.005, smooth=True)
_dk_b.scale = (1.28, 0.85, 0.92)
obj('shw_dk_h', g_sphere(0.068, 14, 10), _M_DUCK_Y, (0.075, 0.095, 0), parent=_SHW_DUCK, ink=0.005, smooth=True)
_dk_bk = obj('shw_dk_bk', g_sphere(0.042, 12, 8), _M_DUCK_O, (0.145, 0.088, 0), parent=_SHW_DUCK, ink=0.003, smooth=True)
_dk_bk.scale = (1.25, 0.48, 0.85)
obj('shw_dk_tl', g_cone(0.042, 0.085, 8), _M_DUCK_Y, (-0.125, 0.045, 0), (0, 0, 0.85), _SHW_DUCK, ink=0.003)
for sz in (-1, 1):
    obj(f'shw_dk_ey_{sz}', g_sphere(0.014, 8, 6), mat_toon('#141418'), (0.12, 0.115, sz * 0.042), parent=_SHW_DUCK, ink=0)
    _dk_w = obj(f'shw_dk_wg_{sz}', g_sphere(0.055, 10, 8), _M_DUCK_Y, (-0.01, 0.01, sz * 0.078), parent=_SHW_DUCK, ink=0.003, smooth=True)
    _dk_w.scale = (1.2, 0.72, 0.42)

# Colorful 3D Shampoo Bottles & Pink Soap Bar on right soap shelf
for bi, (bx, hgt, col) in enumerate([(0.54, 0.24, '#ff684a'), (0.71, 0.28, '#7ad638'), (0.87, 0.21, '#9f63f5')]):
    obj(f'shw_bot_{bi}', g_cyl(0.045, 0.052, hgt, 12), mat_toon(col, 0.28), (bx, 1.30 + hgt / 2, -2.01), parent=_G_SHW, ink=0.004)
    obj(f'shw_cap_{bi}', g_cyl(0.024, 0.024, 0.05, 10), _M_PORC, (bx, 1.32 + hgt, -2.01), parent=_G_SHW, ink=0.003)
obj('shw_soap', g_rbox(0.11, 0.04, 0.075, 0.016, 2), _M_PINK_TWL, (-0.54, 1.425, -2.00), (0, 0.2, 0), _G_SHW, ink=0.003)

# 18 ANIMATED FALLING 3D CYAN WATER DROPLETS (sculpted teardrops!) + 4 Splash Rings on floor
_SHW_DROPS = []
for di in range(18):
    dg = grp(f'shw_drop_{di}', (0, 1.5, -1.1), parent=_G_SHW)
    obj(f'shw_ds_{di}', _gg_sh('shw_ds', lambda: g_sphere(0.032, 10, 8)), _M_DROP, (0, 0, 0), parent=dg, ink=0.004, share='shw_ds', smooth=True)
    obj(f'shw_dc_{di}', _gg_sh('shw_dc', lambda: g_cone(0.030, 0.072, 10)), _M_DROP, (0, 0.046, 0), parent=dg, ink=0.004, share='shw_dc')
    ang = (di / 18.0) * math.pi * 2 + (di % 3) * 0.4
    rad = 0.07 + 0.31 * ((di * 7 % 11) / 11.0)
    phase = (di / 18.0)
    _SHW_DROPS.append((dg, rad * math.cos(ang), -1.1 + rad * math.sin(ang), phase))

_SHW_SPLASH = []
for si in range(4):
    sm = mat_fade('#7ef2ff', emit=True); set_alpha(sm, 0.65)
    so = obj(f'shw_spl_{si}', g_torus(0.24, 0.018, 22, 6), sm, (0, 0.035, -1.1), (P2, 0, 0), _G_SHW, ink=0, shadow=False)
    _SHW_SPLASH.append((so, sm, si * 0.25))

# 16 BILLOWING ANIMATED 3D WHITE STEAM PUFFS rising around the shower base & drifting overhead
_SHW_PUFFS = []
_PUFF_BASE = [
    (-0.85, 0.28, -0.35, 0.28), (-0.42, 0.24, -0.20, 0.26), ( 0.45, 0.25, -0.22, 0.27), ( 0.88, 0.30, -0.38, 0.30),
    (-0.98, 0.36, -0.95, 0.32), ( 0.96, 0.34, -0.98, 0.31), (-0.75, 0.26, -1.78, 0.28), ( 0.78, 0.28, -1.80, 0.29),
    (-0.22, 0.22, -0.15, 0.23), ( 0.22, 0.22, -0.14, 0.24), (-0.88, 2.35, -0.55, 0.34), ( 0.86, 2.42, -0.52, 0.33),
    (-0.35, 2.58, -0.30, 0.30), ( 0.38, 2.64, -0.34, 0.32), (-0.65, 2.52, -1.55, 0.34), ( 0.68, 2.56, -1.52, 0.33),
]
for pi, (px, py, pz, pr) in enumerate(_PUFF_BASE):
    pm = mat_fade('#ffffff', emit=False); set_alpha(pm, 0.88)
    po = obj(f'shw_puff_{pi}', _gg_sh('shw_pf', lambda: g_sphere(1.0, 14, 10)), pm,
             (px, py, pz), parent=_G_SHW, ink=0.0, share='shw_pf', smooth=True, shadow=False)
    _SHW_PUFFS.append((po, pm, px, py, pz, pr, pi))

# ---------------- Bathroom Surrounding Clutter (Left Vanity + Fogged Mirror | Right Pink Towel Rack + Toilet + Bathmat) ----------------
# Fluffy Pink Oval Bathmat right outside shower curb (z=0.35)
_bm_o = obj('shw_mat', g_rbox(1.15, 0.045, 0.68, 0.02, 2), _M_PINK_TWL, (0.0, 0.022, 0.38), parent=_G_SHW, ink=0.006)
obj('shw_mat_in', g_rbox(0.92, 0.052, 0.48, 0.018, 2), mat_toon('#ff96bc', 0.8), (0.0, 0.024, 0.38), parent=_G_SHW, ink=0)

# Left Side: Porcelain Vanity Sink + Fogged Vanity Mirror (`gags_mirror`) + Toothbrush Cup + Sconces
obj('shw_van_cab', g_rbox(1.18, 0.82, 0.58, 0.03, 2), mat_toon('#e6f7fa'), (-2.25, 0.41, -2.95), parent=_G_SHW, ink=0.01)
obj('shw_van_top', g_rbox(1.26, 0.07, 0.64, 0.02, 2), _M_PORC, (-2.25, 0.85, -2.95), parent=_G_SHW, ink=0.007)
obj('shw_sink_bs', g_cyl(0.24, 0.16, 0.14, 16), _M_PORC, (-2.25, 0.92, -2.92), parent=_G_SHW, ink=0.005)
obj('shw_faucet', g_tube([(-2.25, 0.88, -3.14), (-2.25, 1.08, -3.10), (-2.25, 1.06, -2.96)], 0.02, 8), _M_CHROME, parent=_G_SHW, ink=0.004)
# Toothbrush mug
obj('shw_mug', g_cyl(0.055, 0.048, 0.12, 12), _M_DUCK_Y, (-1.82, 0.95, -2.94), parent=_G_SHW, ink=0.004)
for ti, (tx, tcol) in enumerate([(-1.84, '#ff4d6d'), (-1.80, '#2fa3ff')]):
    obj(f'shw_tb_{ti}', g_cyl(0.009, 0.009, 0.18, 6), mat_toon(tcol), (tx, 1.04, -2.94), (0, 0, 0.18 * (1 if ti == 0 else -1)), _G_SHW, ink=0.002)

# Fogged Vanity Mirror on back-left wall (-2.25, 1.98, -3.44)
obj('shw_mir_fr', g_rbox(1.06, 1.36, 0.08, 0.02, 2), _M_CHROME, (-2.25, 1.98, -3.44), parent=_G_SHW, ink=0.009)
obj('shw_mir', g_plane(0.92, 1.22), text_mat('gags_mirror'), (-2.25, 1.98, -3.39), parent=_G_SHW, ink=0)
for sx in (-1, 1):
    obj(f'shw_sconce_{sx}', g_sphere(0.09, 12, 8), mat_emit('#fff4d4', 2.8), (-2.25 + sx * 0.66, 2.05, -3.35), parent=_G_SHW, ink=0.004, shadow=False)

# Right Side: Chrome Towel Rack + Fluffy Pink Bath Towel + Laundry Hamper + Toilet + Foreground Bath Stool
obj('shw_trk_bar', g_cyl(0.024, 0.024, 0.86, 10), _M_CHROME, (1.88, 1.48, -2.06), (0, 0, P2), _G_SHW, ink=0.004)
for sx in (-1, 1):
    obj(f'shw_trk_m_{sx}', g_cyl(0.02, 0.02, 0.12, 8), _M_CHROME, (1.88 + sx * 0.38, 1.48, -2.12), (P2, 0, 0), _G_SHW, ink=0.003)
# Fluffy Folded Pink Bath Towel hanging over the chrome rack
obj('shw_towel_top', g_cyl(0.06, 0.06, 0.62, 12), _M_PINK_TWL, (1.88, 1.49, -2.04), (0, 0, P2), _G_SHW, ink=0.006)
obj('shw_towel_f', g_rbox(0.62, 0.72, 0.06, 0.02, 2), _M_PINK_TWL, (1.88, 1.14, -2.00), parent=_G_SHW, ink=0.007)
obj('shw_towel_b', g_rbox(0.60, 0.66, 0.05, 0.02, 2), mat_toon('#e65288', 0.8), (1.88, 1.16, -2.08), parent=_G_SHW, ink=0.005)
obj('shw_towel_str', g_box(0.63, 0.06, 0.07), _M_PORC, (1.88, 0.90, -2.00), parent=_G_SHW, ink=0)

# Cartoon White Porcelain Toilet on far right (2.68, 0, -2.85)
obj('shw_toi_b', g_cyl(0.24, 0.18, 0.42, 16), _M_PORC, (2.68, 0.21, -2.75), parent=_G_SHW, ink=0.008)
obj('shw_toi_l', g_rbox(0.44, 0.06, 0.50, 0.03, 2), _M_PORC, (2.68, 0.44, -2.72), parent=_G_SHW, ink=0.006)
obj('shw_toi_t', g_rbox(0.46, 0.52, 0.24, 0.04, 2), _M_PORC, (2.68, 0.72, -3.08), parent=_G_SHW, ink=0.008)
obj('shw_toi_h', g_box(0.08, 0.025, 0.025), _M_CHROME, (2.42, 0.86, -3.02), parent=_G_SHW, ink=0.003)

# Woven Laundry Basket + Foreground Bath Stool with Rolled Towels + Potted Fern
obj('shw_hamp', g_cyl(0.28, 0.22, 0.62, 14), _M_WICKER, (2.45, 0.31, -1.25), parent=_G_SHW, ink=0.008)
obj('shw_hamp_t1', g_sphere(0.18, 12, 8), _M_AQUA_TWL, (2.42, 0.65, -1.22), parent=_G_SHW, ink=0.005, smooth=True)
obj('shw_hamp_t2', g_sphere(0.15, 12, 8), _M_PINK_TWL, (2.52, 0.68, -1.30), parent=_G_SHW, ink=0.005, smooth=True)
# Foreground wooden bath stool (right-front) & potted fern (left-front)
obj('shw_stool_t', g_cyl(0.24, 0.24, 0.06, 16), mat_toon('#d6a870'), (2.05, 0.46, 0.85), parent=_G_SHW, ink=0.006)
for sa in (0.4, 2.5, 4.6):
    obj(f'shw_stlg_{sa}', g_cyl(0.024, 0.022, 0.46, 8), mat_toon('#b8864e'),
        (2.05 + 0.16 * math.cos(sa), 0.23, 0.85 + 0.16 * math.sin(sa)), parent=_G_SHW, ink=0.004)
obj('shw_rtwl', g_cyl(0.075, 0.075, 0.34, 12), _M_AQUA_TWL, (2.05, 0.56, 0.85), (0, 0.3, P2), _G_SHW, ink=0.005)
obj('shw_fpot', g_cyl(0.20, 0.15, 0.32, 14), _M_DUCK_Y, (-2.35, 0.16, 0.55), parent=_G_SHW, ink=0.007)
for fi, (fx, fy, fz) in enumerate([(-2.35, 0.54, 0.55), (-2.50, 0.48, 0.48), (-2.22, 0.48, 0.62)]):
    obj(f'shw_flf_{fi}', g_sphere(0.18, 12, 8), _M_PLANT, (fx, fy, fz), parent=_G_SHW, ink=0.006, smooth=True)

# ---------------- Point Lamps (6 total: 3 warm dinner + 3 crisp bright shower) ----------------
lamp(_G_DIN,  0.0, 2.75, -0.2, energy=160, col=(1.00, 0.86, 0.58), r=0.6)  # Warm chandelier glow
lamp(_G_DIN, -2.0, 2.40,  1.2, energy=85,  col=(1.00, 0.90, 0.72), r=0.8)  # Bistro front-left fill
lamp(_G_DIN,  2.0, 2.40, -1.6, energy=75,  col=(1.00, 0.84, 0.60), r=0.7)  # Bistro back-right warmth
lamp(_G_SHW,  0.0, 3.30, -0.7, energy=45,  col=(0.86, 0.96, 1.00), r=0.7)  # Crisp shower overhead
lamp(_G_SHW, -2.2, 2.30, -1.5, energy=25,  col=(1.00, 0.96, 0.88), r=0.6)  # Vanity mirror light
lamp(_G_SHW,  1.6, 2.40,  1.2, energy=25,  col=(0.82, 0.95, 1.00), r=0.8)  # Front-right shower fill

# ---------------- Per-Frame Deterministic Animation ----------------
def anim_gags(f):
    # Left room: flickering candle flames (chandelier + table + side tables)
    for fl, y0, idx in _GG_FLAMES:
        s_y = 0.88 + 0.24 * math.sin(f * 0.42 + idx * 1.9) * math.cos(f * 0.27 + idx)
        s_xz = 0.92 + 0.14 * math.cos(f * 0.35 + idx * 1.3)
        fl.scale = (s_xz, s_y, s_xz)
        fl.location.y = y0 + (s_y - 1.0) * 0.03
        fl.rotation_euler = (0.10 * math.sin(f * 0.31 + idx), 0.0, 0.12 * math.cos(f * 0.29 + idx * 1.7))

    # Right room: 18 falling 3D cyan water droplets from y=2.62 down to y=0.06
    for dg, dx, dz, ph in _SHW_DROPS:
        t = (ph + f * 0.075) % 1.0
        # Slight outward conical spray spread as droplets fall
        spread = 0.65 + 0.65 * t
        y = 2.62 - 2.54 * (t * t * 0.45 + t * 0.55)
        dg.location = (dx * spread, y, -1.1 + (dz + 1.1) * spread)
        dg.scale = (1.0, 1.0 + 0.35 * t, 1.0)

    # Shower floor splash rings pulsing
    for so, sm, ph in _SHW_SPLASH:
        t = (ph + f * 0.08) % 1.0
        sc = 0.35 + 1.35 * t
        so.scale = (sc, sc, 1.0)
        set_alpha(sm, 0.72 * (1.0 - t))

    # 16 billowing 3D white steam puffs rising & gently expanding
    for po, pm, px, py, pz, pr, pi in _SHW_PUFFS:
        cyc = (f * 0.022 + pi * 0.17) % 1.0
        po.location = (px + 0.09 * math.sin(f * 0.07 + pi * 1.3),
                       py + cyc * 0.42,
                       pz + 0.07 * math.cos(f * 0.06 + pi * 1.1))
        sc = pr * (0.82 + 0.34 * math.sin(cyc * math.pi))
        po.scale = (sc * 1.15, sc * 0.92, sc * 1.05)
        set_alpha(pm, 0.78 * (0.35 + 0.65 * math.sin(cyc * math.pi)))

    # Cute rubber ducky cheerful tiny bob
    _SHW_DUCK.location.y = 1.48 + 0.014 * abs(math.sin(f * 0.18))
    _SHW_DUCK.rotation_euler.z = 0.08 * math.sin(f * 0.18)

ANIM['gags'] = anim_gags

# Preview cameras (WORLD coords: add SET_X['gags'] = 480)
_SX7 = SET_X['gags']
PREVIEW_CAMS['gags'] = [
    # 0: Left Room — Upscale Dinner hero shot (table foreground, anchor at -4.5, chandelier & paintings above)
    {'pos': [_SX7 - 4.5 + 0.45, 1.55, 2.75], 'look': [_SX7 - 4.5, 1.45, -1.2], 'fov': 46, 'pf': 15},
    # 1: Left Room — Wider romantic bistro corner angle showing window, curtains, side tables
    {'pos': [_SX7 - 4.5 + 2.35, 1.75, 2.45], 'look': [_SX7 - 4.5 - 0.6, 1.50, -1.4], 'fov': 48, 'pf': 25},
    # 2: Right Room — Steamy Cartoon Shower hero shot (showerhead + droplets + steam + NO LEATHER sign + ducky!)
    {'pos': [_SX7 + 4.5 - 0.15, 1.65, 2.85], 'look': [_SX7 + 4.5, 1.65, -1.3], 'fov': 48, 'pf': 18},
    # 3: Right Room — Wider bathroom angle showing fogged vanity mirror, pink towel rack & shower stall
    {'pos': [_SX7 + 4.5 - 1.55, 1.70, 2.70], 'look': [_SX7 + 4.5 + 0.35, 1.55, -1.6], 'fov': 50, 'pf': 30},
]

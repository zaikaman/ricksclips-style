# Set 8: marina — Sunny Luxury Marina (Mega-Yacht FOR SALE -> Comically Tiny S.S. DIP Mini-Yacht)
SET_X['marina'] = 560
_G_MR = grp('set_marina', (SET_X['marina'], 0, 0))
SETS['marina'] = _G_MR
SET_LOOK['marina'] = ('#74ccff', 1.15, 2.55, (1.0, 0.96, 0.86), {'sun_rot': (42, 0, -32), 'fill': 380, 'exposure': 0.48})

def _mr_sh(key, fn):
    return None if key in MESHES else fn()

def _mr_hull_bm(L, H, W, bow_len=1.1):
    """Sculpted tapered boat hull along X (bow pointing +X), height H centered at 0."""
    bm = bmesh.new()
    # Cross sections along X: stern -> mid -> bow shoulder -> bow tip
    xs = [-L * 0.50, -L * 0.10, L * 0.28, L * 0.50]
    w_top = [W * 0.44, W * 0.50, W * 0.36, 0.03]
    w_bot = [W * 0.32, W * 0.38, W * 0.22, 0.02]
    y_top = [H * 0.46, H * 0.48, H * 0.56, H * 0.64]
    y_bot = [-H * 0.48, -H * 0.50, -H * 0.44, -H * 0.10]
    rings = []
    for i in range(4):
        rings.append([
            bm.verts.new((xs[i], y_bot[i], -w_bot[i])),
            bm.verts.new((xs[i], y_bot[i],  w_bot[i])),
            bm.verts.new((xs[i], y_top[i],  w_top[i])),
            bm.verts.new((xs[i], y_top[i], -w_top[i])),
        ])
    for i in range(3):
        A, B = rings[i], rings[i + 1]
        for j in range(4):
            bm.faces.new([A[j], B[j], B[(j + 1) % 4], A[(j + 1) % 4]])
    bm.faces.new(list(reversed(rings[0])))
    bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm

# Materials (>= 6 hue families: azure sky, turquoise ocean, weathered warm wood, crisp white yachts, navy, crimson red, sunny yellow, palm green)
_M_WHITE_Y  = mat_toon('#fbfdff', 0.22, 0.55)
_M_NAVY     = mat_toon('#16346b', 0.30, 0.45)
_M_TEAL_TR  = mat_toon('#1db8c4', 0.28, 0.45)
_M_WIN_CYN  = mat_toon('#4fd4f0', 0.10, 0.85, '#38c8eb', 0.22)
_M_GOLD_MR  = mat_toon('#f2c037', 0.22, 0.85)
_M_RED_MR   = mat_toon('#e32732', 0.42, 0.25)
_M_YEL_MR   = mat_toon('#ffd929', 0.35, 0.30)
_M_ORG_MR   = mat_toon('#ff7c24', 0.40, 0.25)
_M_WOOD_DK  = mat_toon('#8a582e', 0.72, 0.12)
_M_WOOD_MD  = mat_toon('#b57d47', 0.68, 0.14)
_M_ROPE     = mat_toon('#d9b677', 0.82, 0.08)
_M_CHROME_M = mat_toon('#edf4fa', 0.12, 0.95)
_M_WAVE_T   = mat_toon('#24cce0', 0.22, 0.65)
_M_FOAM     = mat_toon('#f4fdff', 0.45, 0.20)
_M_SAND     = mat_toon('#f5d689', 0.78, 0.10)
_M_PALM_TR  = mat_toon('#9c6334', 0.75, 0.10)
_M_PALM_LF  = mat_toon('#2fa84a', 0.52, 0.18)
_M_ROCK     = mat_toon('#7d8794', 0.78, 0.10)
_M_CLOUD    = mat_toon('#ffffff', 0.85, 0.05, '#ffffff', 0.15)

# ---------------- Animated Rippling 3D Turquoise Ocean (z=-26..2) ----------------
obj('mr_ocean_base', g_plane(64.0, 32.0), mat_tex('marina_water', rep=(14, 8), rough=0.18),
    (0, -0.04, -12.0), (-P2, 0, 0), _G_MR, ink=0)

# 14 Animated 3D Wave Ridges + White Foam Crests across the water
_MR_WAVES = []
for wi in range(14):
    wz = -1.1 - wi * 1.15
    wx0 = ((wi * 37) % 7 - 3) * 1.1
    wlen = 8.5 + (wi % 3) * 3.5
    wg = grp(f'mr_wave_{wi}', (wx0, 0.0, wz), parent=_G_MR)
    obj(f'mr_wv_b_{wi}', _mr_sh(f'wv_{wi % 3}', lambda l=wlen: g_rbox(l, 0.14, 0.42, 0.06, 2)),
        _M_WAVE_T, (0, 0.0, 0), parent=wg, ink=0, share=f'wv_{wi % 3}', shadow=False)
    obj(f'mr_wv_f_{wi}', _mr_sh(f'wvf_{wi % 3}', lambda l=wlen: g_rbox(l * 0.62, 0.05, 0.14, 0.02, 2)),
        _M_FOAM, (0.4, 0.075, 0.08), parent=wg, ink=0, share=f'wvf_{wi % 3}', shadow=False)
    _MR_WAVES.append((wg, wx0, wz, wi))

# ---------------- Sturdy Weathered Wooden Pier / Dock (z=-0.6..3.6, y=0.25, w=12.0) ----------------
obj('mr_pier_top', g_plane(12.0, 4.2), mat_tex('marina_wood', rep=(5, 2), rough=0.68),
    (0, 0.252, 1.5), (-P2, 0, 0), _G_MR, ink=0)
obj('mr_pier_deck', g_box(12.0, 0.24, 4.2), _M_WOOD_MD, (0, 0.13, 1.5), parent=_G_MR, ink=0.012)
# Chunky timber curb edge along the waterfront (z=-0.6) & wooden under-beams
obj('mr_pier_curb', g_rbox(12.1, 0.14, 0.20, 0.02, 2), _M_WOOD_DK, (0, 0.29, -0.56), parent=_G_MR, ink=0.008)
for sx in (-4.8, -3.2, -1.6, 0.0, 1.6, 3.2, 4.8):
    obj(f'mr_pbeam_{sx}', _mr_sh('mr_pb', lambda: g_box(0.18, 0.32, 4.3)), _M_WOOD_DK,
        (sx, -0.05, 1.5), parent=_G_MR, ink=0.006, share='mr_pb')

# Heavy Cylindrical Wooden Pilings along waterfront edge with rope wraps & iron cleats
for pi, (px, ph) in enumerate([(-4.6, 1.25), (-2.5, 1.38), (-0.75, 1.10), (1.75, 1.15), (3.55, 1.35), (5.0, 1.25)]):
    obj(f'mr_pile_{pi}', _mr_sh('mr_pile', lambda: g_cyl(0.17, 0.19, 1.8, 14)), _M_WOOD_DK,
        (px, ph - 0.90, -0.68), parent=_G_MR, ink=0.01, share='mr_pile')
    # Dark wet waterline band near ocean surface
    obj(f'mr_pwet_{pi}', _mr_sh('mr_pwet', lambda: g_cyl(0.195, 0.20, 0.28, 14)), mat_toon('#4d321c'),
        (px, 0.04, -0.68), parent=_G_MR, ink=0, share='mr_pwet')
    # Wrapped mooring rope coils around piling
    for ri in range(3):
        obj(f'mr_prp_{pi}_{ri}', _mr_sh('mr_prp', lambda: g_torus(0.195, 0.032, 18, 6)), _M_ROPE,
            (px, ph - 0.30 - ri * 0.06, -0.68), (P2, 0, 0), _G_MR, ink=0.004, share='mr_prp')

# Mooring Cleats + Coiled Rope on Pier + Red-and-White Life Preserver + Harbor Sign + Wooden Crates
for ci, cx in enumerate((-1.8, 0.9, 2.7)):
    obj(f'mr_cleat_b_{ci}', _mr_sh('mr_cb', lambda: g_rbox(0.26, 0.06, 0.11, 0.01, 2)), mat_toon('#343c47'),
        (cx, 0.38, -0.56), parent=_G_MR, ink=0.004, share='mr_cb')
    obj(f'mr_cleat_t_{ci}', _mr_sh('mr_ct', lambda: g_rbox(0.36, 0.04, 0.07, 0.01, 2)), mat_toon('#343c47'),
        (cx, 0.43, -0.56), parent=_G_MR, ink=0.004, share='mr_ct')

# Coiled rope pile on dock left-front (-2.4, 0.25, 0.25)
for ri in range(3):
    obj(f'mr_coil_{ri}', g_torus(0.24 - ri * 0.035, 0.042, 22, 8), _M_ROPE,
        (-2.4, 0.29 + ri * 0.065, 0.22), (P2, 0, 0), _G_MR, ink=0.005)

# Red-and-White Life Preserver mounted on wooden harbor post + YACHT CLUB sign at right side (2.45, 0.25, 0.15)
obj('mr_lpost', g_box(0.14, 1.85, 0.14), _M_WOOD_DK, (2.55, 1.15, 0.15), parent=_G_MR, ink=0.008)
_LP_G = grp('mr_lifering', (2.55, 1.12, 0.27), (0, -0.25, 0), _G_MR)
obj('mr_lr_w', g_torus(0.28, 0.075, 24, 10), _M_WHITE_Y, parent=_LP_G, ink=0.007, smooth=True)
for a_i in range(4):
    ang = a_i * P2
    obj(f'mr_lr_r_{a_i}', g_rbox(0.16, 0.17, 0.17, 0.02, 2), _M_RED_MR,
        (0.28 * math.cos(ang), 0.28 * math.sin(ang), 0), (0, 0, ang), _LP_G, ink=0.003)
# Harbor Sign atop the post
obj('mr_sign_bg', g_rbox(1.18, 0.62, 0.06, 0.02, 2), _M_WOOD_DK, (2.55, 1.98, 0.16), (0, -0.25, 0), _G_MR, ink=0.007)
obj('mr_sign', g_plane(1.08, 0.54), text_mat('marina_pier_sign'), (2.53, 1.98, 0.20), (0, -0.25, 0), _G_MR, ink=0)

# Wooden Cargo Crates + Yellow Harbor Buoy on pier corners (keeping center anchors (0.4, 0.25, 0.9) & (-1.3, 0.25, 1.1) WIDE OPEN!)
for ci, (cx, cy, cz, cs, ry) in enumerate([
    (-3.35, 0.58, 0.65, 0.66, 0.20),
    (-3.95, 0.50, 1.35, 0.50, -0.35),
    (-3.35, 1.14, 0.65, 0.46, 0.55),
    ( 3.25, 0.56, 1.25, 0.62, -0.25),
]):
    cg = grp(f'mr_crate_{ci}', (cx, cy, cz), (0, ry, 0), _G_MR)
    obj(f'mr_cr_b_{ci}', g_box(cs, cs, cs), _M_WOOD_MD, parent=cg, ink=0.008)
    obj(f'mr_cr_f_{ci}', g_box(cs + 0.03, cs * 0.16, cs + 0.03), _M_WOOD_DK, (0, cs * 0.36, 0), parent=cg, ink=0.004)
    obj(f'mr_cr_f2_{ci}', g_box(cs + 0.03, cs * 0.16, cs + 0.03), _M_WOOD_DK, (0, -cs * 0.36, 0), parent=cg, ink=0.004)

# Bright Yellow Floating Harbor Buoy tied near right piling
obj('mr_buoy_b', g_sphere(0.24, 14, 10), _M_YEL_MR, (3.15, 0.48, 0.35), parent=_G_MR, ink=0.006, smooth=True)
obj('mr_buoy_s', g_torus(0.23, 0.032, 18, 6), _M_RED_MR, (3.15, 0.48, 0.35), (P2, 0, 0), _G_MR, ink=0)

# ---------------- HERO 1: HUGE LUXURY MEGA-YACHT (x=-1.8, y=0.10, z=-4.4, ~7.2m long) ----------------
_MR_MEGA = grp('mr_mega_yacht', (-1.8, 0.10, -4.4), (0, 0.08, 0), _G_MR)
# Sleek stepped 7.2m white hull with navy waterline & gold accent stripe
obj('my_hull', _mr_hull_bm(7.2, 1.08, 2.25), _M_WHITE_Y, (0, 0.52, 0), parent=_MR_MEGA, ink=0.016)
obj('my_wline', _mr_hull_bm(7.05, 0.26, 2.28), _M_NAVY, (0, 0.12, 0), parent=_MR_MEGA, ink=0.006)
obj('my_gstr', g_box(5.6, 0.07, 2.15), _M_GOLD_MR, (-0.3, 0.88, 0), parent=_MR_MEGA, ink=0)
# 5 Glowing Cyan Portholes along starboard side
for pi in range(5):
    obj(f'my_ph_{pi}', _mr_sh('my_ph', lambda: g_cyl(0.11, 0.11, 0.06, 14)), _M_WIN_CYN,
        (-2.2 + pi * 0.95, 0.62, 1.04), (P2, 0, 0), _MR_MEGA, ink=0.004, share='my_ph')
# Deck 1: Main Luxury Salon Cabin + Tinted Panoramic Windows
obj('my_d1', g_rbox(4.8, 0.78, 1.88, 0.08, 2, top_x=0.92), _M_WHITE_Y, (-0.55, 1.36, 0), parent=_MR_MEGA, ink=0.012)
obj('my_d1_win', g_rbox(4.2, 0.42, 1.94, 0.04, 2), _M_WIN_CYN, (-0.45, 1.42, 0), parent=_MR_MEGA, ink=0.006)
# Deck 2: Upper Bridge Deck + Wrap-Around Bridge Windows + White Overhang Roof
obj('my_d2', g_rbox(3.3, 0.68, 1.56, 0.08, 2, top_x=0.88), _M_WHITE_Y, (-0.45, 2.06, 0), parent=_MR_MEGA, ink=0.011)
obj('my_d2_win', g_rbox(2.7, 0.36, 1.62, 0.04, 2), _M_WIN_CYN, (-0.30, 2.12, 0), parent=_MR_MEGA, ink=0.006)
obj('my_d2_roof', g_rbox(3.6, 0.11, 1.72, 0.04, 2), _M_WHITE_Y, (-0.55, 2.45, 0), parent=_MR_MEGA, ink=0.008)
# Deck 3: Flybridge + Striped Red-and-White Sun Awning + Radar Mast + Satellite Dome + Tiny Deck Chairs
obj('my_arch', g_rbox(0.55, 0.95, 1.45, 0.06, 2, top_x=0.65), _M_WHITE_Y, (-0.85, 2.92, 0), (0, 0, 0.25), _MR_MEGA, ink=0.009)
obj('my_sat', g_sphere(0.24, 14, 10), _M_WHITE_Y, (-0.70, 3.55, 0), parent=_MR_MEGA, ink=0.006, smooth=True)
obj('my_mast', g_cyl(0.03, 0.05, 1.1, 10), _M_CHROME_M, (-0.85, 3.85, 0), (0, 0, 0.18), _MR_MEGA, ink=0.004)
obj('my_radar', g_rbox(0.75, 0.09, 0.14, 0.02, 2), _M_NAVY, (-0.75, 4.18, 0), parent=_MR_MEGA, ink=0.004)
# Red-and-White Striped Sun Awning over aft sun deck
for ai in range(6):
    obj(f'my_awn_{ai}', g_box(0.24, 0.05, 1.38), _M_RED_MR if ai % 2 == 0 else _M_WHITE_Y,
        (-2.50 + ai * 0.24, 2.38, 0), (0, 0, -0.06), _MR_MEGA, ink=0.003)
for ax in (-2.56, -1.26):
    for az in (-0.64, 0.64):
        obj(f'my_ap_{ax}_{az}', g_cyl(0.02, 0.02, 0.62, 6), _M_CHROME_M, (ax, 2.08, az), parent=_MR_MEGA, ink=0.002)
# Tiny Sun Lounger Chairs on upper deck + Bow Railings
for lx in (-2.25, -1.70):
    obj(f'my_chr_{lx}', g_rbox(0.32, 0.10, 0.55, 0.02, 2), _M_TEAL_TR, (lx, 1.82, 0.2), parent=_MR_MEGA, ink=0.004)
    obj(f'my_chrb_{lx}', g_rbox(0.32, 0.26, 0.08, 0.02, 2), _M_TEAL_TR, (lx, 1.94, -0.05), (-0.45, 0, 0), _MR_MEGA, ink=0.004)
obj('my_rail_f', g_tube([(1.8, 1.25, 0.92), (3.4, 1.38, 0.10), (1.8, 1.25, -0.92)], 0.022, 8), _M_CHROME_M, parent=_MR_MEGA, ink=0.003)

# GIANT RED "FOR SALE - 50% OFF" BANNER strapped across the mega-yacht's starboard side!
obj('my_banner_bk', g_rbox(4.15, 1.28, 0.05, 0.02, 2), _M_RED_MR, (-0.30, 1.15, 1.16), (0.04, 0, 0), _MR_MEGA, ink=0.01)
obj('my_banner', g_plane(4.05, 1.20), text_mat('marina_forsale'), (-0.30, 1.15, 1.195), (0.04, 0, 0), _MR_MEGA, ink=0)

# ---------------- HERO 2: COMICALLY TINY MINI-YACHT (x=2.2, y=0.08, z=-2.2, ~1.6m long) + S.S. DIP + RUBBER DUCKY ----------------
_MR_MINI = grp('mr_mini_yacht', (2.2, 0.08, -2.2), (0, -0.22, 0), _G_MR)
obj('sm_hull', _mr_hull_bm(1.62, 0.40, 0.76), _M_WHITE_Y, (0, 0.18, 0), parent=_MR_MINI, ink=0.010)
obj('sm_stripe', _mr_hull_bm(1.58, 0.11, 0.78), _M_TEAL_TR, (0, 0.04, 0), parent=_MR_MINI, ink=0.004)
obj('sm_cab', g_rbox(0.76, 0.36, 0.56, 0.05, 2, top_x=0.86), _M_WHITE_Y, (-0.12, 0.52, 0), parent=_MR_MINI, ink=0.008)
obj('sm_win', g_rbox(0.56, 0.19, 0.59, 0.02, 2), _M_WIN_CYN, (-0.06, 0.55, 0), parent=_MR_MINI, ink=0.004)
obj('sm_roof', g_rbox(0.82, 0.05, 0.62, 0.02, 2), _M_NAVY, (-0.12, 0.72, 0), parent=_MR_MINI, ink=0.005)
obj('sm_horn', g_cyl(0.03, 0.015, 0.14, 8), _M_GOLD_MR, (0.12, 0.79, 0), (0, 0, -P2), _MR_MINI, ink=0.003)
# Tiny red life ring on mini-yacht stern
obj('sm_ring', g_torus(0.11, 0.03, 16, 6), _M_RED_MR, (-0.82, 0.34, 0.0), (0, P2, 0), _MR_MINI, ink=0.003)
# Tall Comical Flagpole + "S.S. DIP" Flag!
obj('sm_pole', g_cyl(0.020, 0.024, 1.38, 10), _M_CHROME_M, (-0.62, 0.98, 0), parent=_MR_MINI, ink=0.004)
obj('sm_finial', g_sphere(0.042, 10, 8), _M_GOLD_MR, (-0.62, 1.69, 0), parent=_MR_MINI, ink=0.003)
_MR_FLAG = grp('sm_flag_g', (-0.62, 1.42, 0), (0, 0, 0), _MR_MINI)
obj('sm_flag_f', g_plane(0.86, 0.44), text_mat('marina_ssdip'), (-0.44, 0, 0.006), parent=_MR_FLAG, ink=0.004)
obj('sm_flag_b', g_plane(0.86, 0.44), text_mat('marina_ssdip'), (-0.44, 0, -0.006), (0, math.pi, 0), _MR_FLAG, ink=0)

# CUTE YELLOW 3D RUBBER DUCKY bobbing right next to the tiny mini-yacht!
_MR_DUCK = grp('mr_duck', (3.15, 0.10, -1.85), (0, -0.55, 0), _G_MR)
_md_b = obj('md_b', g_sphere(0.19, 14, 10), _M_YEL_MR, (0, 0.08, 0), parent=_MR_DUCK, ink=0.007, smooth=True)
_md_b.scale = (1.30, 0.85, 0.95)
obj('md_h', g_sphere(0.13, 14, 10), _M_YEL_MR, (0.14, 0.26, 0), parent=_MR_DUCK, ink=0.006, smooth=True)
_md_bk = obj('md_bk', g_sphere(0.08, 12, 8), _M_ORG_MR, (0.27, 0.25, 0), parent=_MR_DUCK, ink=0.004, smooth=True)
_md_bk.scale = (1.28, 0.46, 0.86)
obj('md_tl', g_cone(0.08, 0.16, 8), _M_YEL_MR, (-0.24, 0.16, 0), (0, 0, 0.85), _MR_DUCK, ink=0.004)
for sz in (-1, 1):
    obj(f'md_ey_{sz}', g_sphere(0.025, 8, 6), mat_toon('#141418'), (0.23, 0.30, sz * 0.082), parent=_MR_DUCK, ink=0)

# ---------------- Living Wildlife: Perched Seagull + 2 Flying Seagulls ----------------
def _build_seagull(parent, name, loc, rot, flying=False):
    sg = grp(name, loc, rot, parent)
    bd = obj(name + '_b', g_sphere(0.14, 12, 8), _M_WHITE_Y, (0, 0.14, 0), parent=sg, ink=0.006, smooth=True)
    bd.scale = (1.35, 0.85, 0.82)
    hd = grp(name + '_hd', (0.14, 0.28, 0), parent=sg)
    obj(name + '_hs', g_sphere(0.085, 12, 8), _M_WHITE_Y, parent=hd, ink=0.005, smooth=True)
    obj(name + '_bk', g_cone(0.032, 0.12, 8), _M_YEL_MR, (0.11, -0.01, 0), (0, 0, -P2), hd, ink=0.003)
    for sz in (-1, 1):
        obj(f'{name}_ey_{sz}', g_sphere(0.016, 8, 6), mat_toon('#141418'), (0.06, 0.02, sz * 0.055), parent=hd, ink=0)
    wings = []
    if flying:
        for sz in (-1, 1):
            wg = grp(f'{name}_w_{sz}', (0, 0.16, sz * 0.09), parent=sg)
            obj(f'{name}_wm_{sz}', g_rbox(0.18, 0.035, 0.42, 0.01, 2), mat_toon('#b8c6d4'), (0, 0, sz * 0.20), parent=wg, ink=0.004)
            wings.append((wg, sz))
    else:
        for sz in (-1, 1):
            obj(f'{name}_fw_{sz}', g_rbox(0.24, 0.11, 0.05, 0.02, 2), mat_toon('#a8b8c8'), (-0.02, 0.15, sz * 0.11), parent=sg, ink=0.004)
            obj(f'{name}_lg_{sz}', g_cyl(0.012, 0.012, 0.14, 6), _M_ORG_MR, (0.0, 0.02, sz * 0.045), parent=sg, ink=0.002)
    return sg, hd, wings

_MR_PERCH_GULL, _MR_PG_HEAD, _ = _build_seagull(_G_MR, 'mr_gull_p', (-2.5, 1.38, -0.68), (0, 0.5, 0), flying=False)
_MR_FLY_GULLS = [
    (_build_seagull(_G_MR, 'mr_gull_f1', (-2.0, 4.4, -5.5), (0, 0, 0), flying=True), -1.8, 4.4, -5.8, 2.8, 0.045, 0.0),
    (_build_seagull(_G_MR, 'mr_gull_f2', ( 2.5, 5.1, -7.2), (0, 0, 0), flying=True),  2.2, 5.2, -7.4, 3.4, 0.038, 2.2),
]

# ---------------- Sunny Mediterranean Background: Striped Lighthouse + Tropical Palm Island + Drifting Clouds ----------------
# Striped Red-and-White Lighthouse on left rocks (x=-9.2, z=-15.5)
_LH = grp('mr_lighthouse', (-9.2, -0.1, -15.5), parent=_G_MR)
obj('lh_rock1', g_sphere(2.4, 14, 10), _M_ROCK, (0, -0.4, 0), parent=_LH, ink=0.014, smooth=True)
obj('lh_rock2', g_sphere(1.6, 12, 8), _M_ROCK, (1.8, -0.6, 0.8), parent=_LH, ink=0.012, smooth=True)
for si in range(5):
    rt = 0.88 - si * 0.09; rb = 0.97 - si * 0.09
    obj(f'lh_seg_{si}', g_cyl(rt, rb, 1.15, 18), _M_RED_MR if si % 2 == 0 else _M_WHITE_Y,
        (0, 1.45 + si * 1.12, 0), parent=_LH, ink=0.012)
obj('lh_balc', g_cyl(0.86, 0.82, 0.16, 18), _M_NAVY, (0, 6.62, 0), parent=_LH, ink=0.008)
obj('lh_lamp', g_cyl(0.48, 0.50, 0.72, 16), mat_emit('#fff3a8', 3.0), (0, 7.05, 0), parent=_LH, ink=0.006, shadow=False)
obj('lh_roof', g_cone(0.76, 0.95, 16), _M_RED_MR, (0, 7.86, 0), parent=_LH, ink=0.01)

# Tropical Palm Island on right distance (x=8.8, z=-14.8)
_ISL = grp('mr_island', (8.8, -0.15, -14.8), parent=_G_MR)
_is_b = obj('isl_sand', g_sphere(3.6, 16, 10), _M_SAND, (0, -0.4, 0), parent=_ISL, ink=0.014, smooth=True)
_is_b.scale = (1.55, 0.42, 1.0)
for ti, (tx, tz, th, lean) in enumerate([(-1.4, 0.2, 4.2, -0.22), (0.6, -0.4, 4.9, 0.18), (2.2, 0.5, 3.6, 0.28)]):
    pts = [(tx + lean * (k / 5.0) ** 1.6 * 2.2, 0.8 + k * (th / 5.0), tz) for k in range(6)]
    obj(f'palm_tr_{ti}', g_tube(pts, 0.22 - ti * 0.02, 8), _M_PALM_TR, parent=_ISL, ink=0.01)
    top = pts[-1]
    for fi in range(6):
        fa = fi / 6.0 * math.pi * 2 + ti * 0.5
        fpts = [top,
                (top[0] + math.cos(fa) * 1.1, top[1] + 0.45, top[2] + math.sin(fa) * 1.1),
                (top[0] + math.cos(fa) * 2.1, top[1] - 0.15, top[2] + math.sin(fa) * 2.1)]
        obj(f'palm_fr_{ti}_{fi}', g_tube(fpts, 0.16, 6), _M_PALM_LF, parent=_ISL, ink=0.007)

# Fluffy 3D Drifting Cartoon Clouds in the Sunny Sky
_MR_CLOUDS = []
for ci, (cx, cy, cz, sc) in enumerate([
    (-8.5, 7.6, -15.0, 1.3), (-1.5, 8.8, -17.0, 1.5), (5.5, 7.8, -14.5, 1.25),
    (11.5, 9.2, -16.5, 1.4), (-14.0, 8.4, -16.0, 1.35)
]):
    cg = grp(f'mr_cld_{ci}', (cx, cy, cz), parent=_G_MR)
    for bi, (bx, by, br) in enumerate([(0, 0, 1.0), (-0.95, -0.15, 0.72), (0.95, -0.12, 0.76), (0.35, 0.45, 0.65)]):
        obj(f'mr_cb_{ci}_{bi}', _mr_sh(f'cl_{bi}', lambda r=br: g_sphere(r, 12, 8)), _M_CLOUD,
            (bx * sc, by * sc, 0), parent=cg, ink=0, share=f'cl_{bi}', smooth=True, shadow=False)
    _MR_CLOUDS.append((cg, cx, cy, cz, 0.035 + (ci % 3) * 0.012))

# ---------------- Per-Frame Deterministic Animation + Event `yacht_swap` (dur 24f) ----------------
def anim_marina(f):
    # Ocean wave ridges undulate & drift continuously
    for wg, wx0, wz, wi in _MR_WAVES:
        wg.location = (wx0 + 0.65 * math.sin(f * 0.05 + wi * 0.9),
                       -0.01 + 0.055 * math.sin(f * 0.12 + wi * 1.1),
                       wz + 0.18 * math.cos(f * 0.08 + wi * 0.7))

    # Event `yacht_swap` (dur 24f): Mega-yacht sails left (-1.8 -> -9.5), Tiny mini-yacht zips to center (2.2 -> 0.0, z=-2.2 -> -2.4)
    t_sw = smooth01(prog(f, 'yacht_swap', 24))
    mx = -1.8 + (-9.5 - (-1.8)) * t_sw
    my_bob = 0.09 * math.sin(f * 0.09) + 0.06 * math.sin(t_sw * math.pi)
    _MR_MEGA.location = (mx, 0.10 + my_bob, -4.4)
    _MR_MEGA.rotation_euler = (0.035 * math.sin(f * 0.08), 0.08 + 0.04 * t_sw, 0.045 * math.cos(f * 0.07))

    sx = 2.2 + (0.0 - 2.2) * t_sw
    sz = -2.2 + (-2.4 - (-2.2)) * t_sw
    sy_bob = 0.07 * math.sin(f * 0.15 + 1.2) + 0.08 * math.sin(t_sw * math.pi)
    _MR_MINI.location = (sx, 0.08 + sy_bob, sz)
    _MR_MINI.rotation_euler = (0.06 * math.sin(f * 0.14), -0.22 + 0.28 * t_sw, 0.08 * math.cos(f * 0.13) + 0.10 * math.sin(t_sw * math.pi))
    # S.S. DIP flag flutters briskly in the sea breeze
    _MR_FLAG.rotation_euler = (0.0, 0.22 * math.sin(f * 0.30), 0.04 * math.cos(f * 0.24))

    # Cute yellow rubber ducky happily bobs right alongside the tiny mini-yacht!
    _MR_DUCK.location = (sx + 0.98, 0.08 + 0.08 * math.sin(f * 0.17 + 0.5), sz + 0.36)
    _MR_DUCK.rotation_euler = (0.07 * math.cos(f * 0.16), -0.55 + 0.35 * t_sw, 0.11 * math.sin(f * 0.18))

    # Perched seagull looks around curiously; 2 flying seagulls circle & flap overhead
    _MR_PG_HEAD.rotation_euler = (0.0, 0.45 * math.sin(f * 0.07), 0.08 * math.sin(f * 0.14))
    for (sg, _hd, wings), cx, cy, cz, rad, spd, ph in _MR_FLY_GULLS:
        ang = f * spd + ph
        sg.location = (cx + rad * math.cos(ang), cy + 0.35 * math.sin(f * 0.09 + ph), cz + rad * 0.55 * math.sin(ang))
        sg.rotation_euler = (0.0, -ang + P2, 0.15 * math.sin(ang))
        flap = 0.55 * math.sin(f * 0.42 + ph * 2.0)
        for wg, sz_w in wings:
            wg.rotation_euler = (sz_w * flap, 0, 0)

    # Drifting clouds
    for cg, cx, cy, cz, spd in _MR_CLOUDS:
        nx = ((cx + f * spd + 20.0) % 40.0) - 20.0
        cg.location = (nx, cy, cz)

ANIM['marina'] = anim_marina

# Preview cameras (WORLD coords: add SET_X['marina'] = 560)
_SX8 = SET_X['marina']
PREVIEW_CAMS['marina'] = [
    # 0: Wide 9:16 marina establishing shot (wooden pier fg + investor/friend anchors + Mega-Yacht FOR SALE + Mini-Yacht S.S. DIP!)
    {'pos': [_SX8 + 0.3, 1.95, 4.35], 'look': [_SX8 - 0.1, 1.35, -3.5], 'fov': 48, 'pf': 10},
    # 1: Closer angle framing the pier anchors & yachts (great to inspect BOTH before and after `--ev yacht_swap=0 --pf 30`!)
    {'pos': [_SX8 + 0.8, 1.75, 3.25], 'look': [_SX8 - 0.2, 1.25, -3.2], 'fov': 46, 'pf': 30},
    # 2: Side waterfront shot showcasing pier details (perched seagull, life preserver, crates, tiny mini-yacht + rubber ducky!)
    {'pos': [_SX8 - 2.6, 1.80, 3.40], 'look': [_SX8 + 1.2, 1.05, -2.2], 'fov': 46, 'pf': 16},
]

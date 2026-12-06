"""World geometry, inked 3D sets, textures, and practical lighting for cashier-lottery-sting."""
from pathlib import Path
import math

performance = Path('Blender/performance.py')
exec(compile(performance.read_text(encoding='utf-8-sig'), str(performance), 'exec'))

# Register all 9 distinct sets
store = grp('Bait and lottery convenience store')
yacht = grp('Midnight dream yacht and mansion')
bedroom = grp('Kyle bedroom')
highway = grp('Morning drive highway')
claims = grp('State Lottery Prize Claims counter')
waiting = grp('Our Winners waiting room')
corkboard = grp('Investigation corkboard')
desk = grp('Lottery headquarters printing desk')
exterior = grp('Bait and Gas night exterior')

SETS = {
    'store': store,
    'yacht': yacht,
    'bedroom': bedroom,
    'highway': highway,
    'claims': claims,
    'waiting': waiting,
    'corkboard': corkboard,
    'desk': desk,
    'exterior': exterior,
}

SET_LIGHT = {
    'store': ('#c4d4de', .42),
    'yacht': ('#5b328a', .52),
    'bedroom': ('#3a528a', .48),
    'highway': ('#f7b897', .78),
    'claims': ('#52b8c4', .48),
    'waiting': ('#fae27c', .66),
    'corkboard': ('#6f96d6', .65),
    'desk': ('#d4b88c', .52),
    'exterior': ('#253d73', .50),
}

MOVING_OBJECTS = []

# Shared stylized materials
oak = surface('Warm oak', '#7a4b25', '#b87b44', grain=(18, .4, 14), rough=.52, bump=.08)
dark_wood = surface('Dark trim wood', '#472c18', '#6b4527', grain=(16, .4, 12), rough=.55, bump=.08)
plaster_cream = matte('Cream wall', '#efe7d4', .72)
ceiling_tile = surface('Drop ceiling', '#dde2e8', '#eff2f5', grain=(6, 6, 6), rough=.80, bump=.04)
metal_grey = matte('Painted steel', '#6b7582', .40, .55)
dark_metal = matte('Gunmetal ink', '#2d333d', .38, .65)
matte_black = matte('Rubber black', '#24272d', .78)
bright_yellow = matte('Safety yellow', '#f5cc38', .48)
red_paint = matte('Vibrant red', '#de362c', .42, .05, .25)
teal_paint = matte('Vibrant teal', '#289ba6', .52)
navy_paint = matte('Deep navy', '#223861', .50)
brown_leather = matte('Wallet leather', '#734424', .58)
glass_pane = bpy.data.materials.new('Clear glass')
glass_pane.use_nodes = True
glass_pane.surface_render_method = 'BLENDED'
glass_pane.use_backface_culling = False
_gn, _gl = glass_pane.node_tree.nodes, glass_pane.node_tree.links
_gn.clear()
_go = _gn.new('ShaderNodeOutputMaterial')
_gt = _gn.new('ShaderNodeBsdfTransparent')
_ge = _gn.new('ShaderNodeEmission')
_ge.inputs[0].default_value = hexc('#e6f8ff')
_ge.inputs[1].default_value = 1.2
_gm = _gn.new('ShaderNodeMixShader')
_gm.inputs[0].default_value = 0.07
_gl.new(_gt.outputs[0], _gm.inputs[1])
_gl.new(_ge.outputs[0], _gm.inputs[2])
_gl.new(_gm.outputs[0], _go.inputs[0])
practical_glow(threshold=1.8, strength=.15, size=.25)


def box(parent, name, at, size, material, *, bevel=.012, turn=(0, 0, 0), ink=.0035):
    return solid(parent, name, at, size, material, bevel=bevel, turn=turn, ink=ink)


def framed_art(parent, name, loc, size, tex, *, turn=(0, 0, 0), frame_mat=oak, depth=.032, ink=.003, emit=0., alpha=False):
    return decal_plane(parent, name, loc, size, tex, turn=turn, emit=emit, alpha=alpha,
                       ink=ink, frame_depth=depth, frame_mat=frame_mat)


def add_room_lights(parent, warm_loc, warm_power, cool_loc, cool_power, front_power=180):
    light(parent, 'Warm key', 'AREA', warm_loc, warm_power, (1.0, .92, .80), size=3.0, aim=(0, 1.0, 0))
    light(parent, 'Cool fill', 'AREA', cool_loc, cool_power, (.78, .88, 1.0), size=3.2, aim=(0, 1.0, 0), shadow=False)
    light(parent, 'Front lift', 'AREA', (0, 2.2, 3.2), front_power, (1.0, .96, .92), size=3.4, aim=(0, 1.0, 0), shadow=False)


# ==============================================================================
# SET 1: CONVENIENCE / BAIT & LOTTERY STORE ('store')
# ==============================================================================
floor_mat = image_surface('Store checker floor', 'textures/floor_checker.png', repeat=(7, 7), rough=.46, bump=.02)
box(store, 'Store floor slab', (0, -.04, .6), (7.2, .08, 6.2), floor_mat, bevel=0, ink=0)

# Anti-fatigue mat behind counter
box(store, 'Floor mat yellow trim', (0, .005, -.92), (2.56, .010, 1.04), bright_yellow, bevel=.003, ink=.0025)
box(store, 'Floor mat black core', (0, .008, -.92), (2.44, .012, .92), matte_black, bevel=.003, ink=0)

# Ceiling grid & pendant light
box(store, 'Store ceiling', (0, 3.28, .6), (7.2, .08, 6.2), ceiling_tile, bevel=0, ink=0)
for gx in (-2.4, -1.2, 0.0, 1.2, 2.4):
    box(store, 'Ceiling rail X', (gx, 3.23, .6), (.035, .02, 6.0), metal_grey, bevel=0, ink=.0015)
for gz in (-1.6, -.6, .4, 1.4, 2.4):
    box(store, 'Ceiling rail Z', (0, 3.23, gz), (7.0, .02, .035), metal_grey, bevel=0, ink=.0015)
for lx in (-1.4, 1.4):
    box(store, 'Ceiling troffer', (lx, 3.22, .3), (.95, .03, .55), mat_emit('#fffcf0', 2.4), bevel=.004, ink=.002)

# Pendant lamp over counter
lamp_grp = grp('Store pendant lamp', (0, 2.42, -.02), parent=store)
rod(lamp_grp, 'Lamp cord', (0, .06, 0), (0, .82, 0), .012, dark_metal)
round_prop(lamp_grp, 'Lamp shade', (0, 0, 0), .12, .34, .18, teal_paint, ink=.0035)
ellipsoid(lamp_grp, 'Lamp bulb', (0, -.06, 0), (.075, .065, .075), mat_emit('#fff3c4', 4.5))
light(lamp_grp, 'Lamp point', 'POINT', (0, -.16, 0), 70, (1.0, .90, .72), size=.18)

# Back wall (z=-2.05) + wainscoting
bead_mat = image_surface('Store beadboard', 'textures/wall_beadboard.png', repeat=(8, 2.5), rough=.68, bump=.04)
box(store, 'Back upper wall', (0, 2.18, -2.08), (7.2, 2.25, .12), bead_mat, bevel=0, ink=0)
box(store, 'Back lower wainscot', (0, .55, -2.04), (7.2, 1.10, .14), oak, bevel=.006, ink=.002)
box(store, 'Back chair rail', (0, 1.12, -1.97), (7.2, .07, .06), dark_wood, bevel=.006, ink=.003)

# Left & right side walls
box(store, 'Left wall', (-3.45, 1.65, .6), (.14, 3.35, 6.2), bead_mat, bevel=0, ink=0)
box(store, 'Right wall', (3.25, 1.65, .6), (.14, 3.35, 6.2), bead_mat, bevel=0, ink=0)

# Back wall detailed signs & boards
framed_art(store, 'Lottery header', (-1.28, 2.48, -1.97), (1.18, .38), 'textures/sign_lottery.png')
framed_art(store, 'Scratch grid board', (-1.28, 1.72, -1.97), (1.14, .88), 'textures/scratch_grid.png')
decal_plane(store, 'We card sticker', (-.56, 1.68, -1.99), (.24, .24), 'textures/sticker_we_card.png', ink=.002)
framed_art(store, 'Kyle EOTM poster', (.42, 2.16, -1.97), (.36, .45), 'textures/poster_emp_kyle.png', frame_mat=bright_yellow)
framed_art(store, 'Lures sign', (1.42, 2.48, -1.97), (.94, .32), 'textures/sign_lures.png')
framed_art(store, 'Pegboard lures', (1.42, 1.72, -1.97), (1.18, .94), 'textures/pegboard_lures.png')

# Right side colorful snack shelving
shelf_unit = grp('Snack shelves', (2.68, 0, -.35), (0, -math.pi / 2, 0), parent=store)
box(shelf_unit, 'Shelf back', (0, 1.15, -.22), (2.2, 2.3, .06), dark_wood, ink=.003)
candy_cols = [red_paint, bright_yellow, teal_paint, navy_paint, matte('Candy purple', '#9b4dca', .45)]
for si, sy in enumerate((.38, .82, 1.26, 1.70)):
    box(shelf_unit, f'Shelf plank {si}', (0, sy, 0), (2.2, .05, .44), oak, ink=.0025)
    for bi in range(8):
        bx = -.92 + bi * .26
        box(shelf_unit, f'Box {si}_{bi}', (bx, sy + .14, .03), (.18, .22, .14),
            candy_cols[(si + bi) % len(candy_cols)], bevel=.008, ink=.0025)

# Front storefront wall (z=3.45) with dusk window + hinged glass door
box(store, 'Front wall left', (-2.1, 1.65, 3.45), (2.7, 3.3, .14), bead_mat, bevel=0, ink=0)
box(store, 'Front wall pillar', (-.12, 1.65, 3.45), (.38, 3.3, .14), bead_mat, bevel=0, ink=0)
box(store, 'Front wall right', (2.15, 1.65, 3.45), (2.3, 3.3, .14), bead_mat, bevel=0, ink=0)
box(store, 'Front wall door header', (.55, 2.75, 3.45), (1.08, 1.1, .14), bead_mat, bevel=0, ink=0)
box(store, 'Front wall window sill', (-1.05, .52, 3.45), (1.58, 1.04, .14), oak, bevel=.006, ink=.0025)
box(store, 'Front wall window head', (-1.05, 2.78, 3.45), (1.58, 1.04, .14), bead_mat, bevel=0, ink=0)

# Exterior dusk backdrop behind front glass & doorway
decal_plane(store, 'Storefront dusk outside', (0.0, 1.65, 4.45), (5.8, 3.4), 'textures/window_dusk.png',
            turn=(0, math.pi, 0), emit=.95, ink=0)
# Storefront window mullions
for mx in (-1.80, -1.05, -.30):
    box(store, 'Window mullion', (mx, 1.65, 3.42), (.05, 1.24, .10), metal_grey, ink=.002)
for my in (1.05, 2.25):
    box(store, 'Window transom', (-1.05, my, 3.42), (1.56, .05, .10), metal_grey, ink=.002)

# Hinged Store Exit Door (hinge at x=0.06, z=3.40)
store_door = grp('Store hinged door', (.06, 0, 3.40), parent=store)
MOVING_OBJECTS.append(store_door)
box(store_door, 'Door frame left', (.03, 1.10, 0), (.06, 2.20, .09), metal_grey, ink=.0025)
box(store_door, 'Door frame right', (.93, 1.10, 0), (.06, 2.20, .09), metal_grey, ink=.0025)
box(store_door, 'Door rail top', (.48, 2.12, 0), (.92, .14, .08), metal_grey, ink=.0025)
box(store_door, 'Door rail bot', (.48, .22, 0), (.92, .44, .08), metal_grey, ink=.0025)
box(store_door, 'Door push bar', (.48, 1.04, -.06), (.72, .05, .04), dark_metal, ink=.002)
obj('Door glass', g_box(.82, 1.62, .02), glass_pane, (.48, 1.26, 0), (0, 0, 0), store_door, ink=0, shadow=False)
framed_art(store_door, 'Open door sign', (.48, 1.48, -.05), (.28, .18), 'textures/sticker_we_card.png',
           turn=(0, math.pi, 0), frame_mat=dark_metal, depth=.015, ink=.002)

# Hero Store Counter (top at y=0.94)
formica = image_surface('Counter formica', 'textures/counter_formica.png', repeat=(4, 1), rough=.38, bump=.01)
box(store, 'Counter body', (0, .44, 0), (3.44, .88, .82), oak, bevel=.012, ink=.004)
box(store, 'Counter top', (0, .91, 0), (3.54, .06, .92), formica, bevel=.012, ink=.004)
decal_plane(store, 'Live bait banner', (0, .46, .42), (1.75, .52), 'textures/sign_live_bait.png', ink=.0025)
decal_plane(store, 'Thank you mat', (.56, .943, .12), (.38, .26), 'textures/mat_thank_you.png',
            turn=(-math.pi / 2, 0, 0), ink=.002)

# Cash register (right side of counter)
reg = grp('Cash register', (1.06, .94, .06), (0, -.22, 0), parent=store)
reg_col = matte('Register beige', '#ddd1b4', .48)
box(reg, 'Register drawer', (0, .06, 0), (.42, .12, .38), reg_col, bevel=.008, ink=.003)
box(reg, 'Register upper', (0, .18, -.05), (.38, .14, .26), reg_col, bevel=.008, ink=.003)
box(reg, 'Register display', (.06, .31, -.11), (.18, .09, .06), dark_metal, bevel=.005, ink=.0025)
box(reg, 'Register LED', (.06, .31, -.075), (.13, .045, .01), mat_emit('#4fffa8', 1.8), bevel=0, ink=0)

# LED Scanner Monitor (left side of counter, facing Kyle / +Z)
mon = grp('Lottery terminal', (-.52, .94, .12), (0, .28, 0), parent=store)
round_prop(mon, 'Monitor stand', (0, .08, 0), .035, .075, .16, dark_metal, ink=.0025)
box(mon, 'Monitor bezel', (0, .24, 0), (.42, .24, .07), dark_metal, bevel=.01, ink=.003)
screen_ready = decal_plane(mon, 'Screen READY', (0, .24, .038), (.36, .18), 'textures/screen_ready.png', emit=1.5, ink=0)
screen_million = decal_plane(mon, 'Screen MILLION', (0, .24, .039), (.36, .18), 'textures/screen_million.png', emit=2.2, ink=0)
MOVING_OBJECTS.extend([screen_ready, screen_million])

# Hero Ticket (animated on counter, into trash, back out, into wallet)
hero_ticket = grp('Hero lottery ticket', (.02, .946, .10), parent=store)
MOVING_OBJECTS.append(hero_ticket)
decal_plane(hero_ticket, 'Hero ticket face', (0, .003, 0), (.15, .225), 'textures/ticket_reel_big_cash.png',
            turn=(-math.pi / 2, 0, 0), ink=.0018)
box(hero_ticket, 'Hero ticket card', (0, 0, 0), (.15, .004, .225), matte('Ticket backing', '#f2e8cc', .65),
    bevel=.001, ink=.0018)

# Handheld Barcode Scanner + Glowing Red Laser Cone
scanner_prop = grp('Handheld scanner', (.24, 1.18, -.16), parent=store)
MOVING_OBJECTS.append(scanner_prop)
box(scanner_prop, 'Scanner handle', (0, -.05, .04), (.048, .12, .052), dark_metal, bevel=.008, turn=(.35, 0, 0), ink=.0025)
box(scanner_prop, 'Scanner head', (0, .02, -.02), (.068, .058, .14), dark_metal, bevel=.008, turn=(-.15, 0, 0), ink=.0025)
box(scanner_prop, 'Scanner orange tip', (0, .01, -.092), (.074, .064, .022), matte('Scanner orange', '#f27c22', .4),
    bevel=.005, turn=(-.15, 0, 0), ink=.002)
laser_beam = grp('Scanner laser', (0, .005, -.105), parent=scanner_prop)
MOVING_OBJECTS.append(laser_beam)
beam_mat = mat_fade('#ff2a1f', emit=True)
set_alpha(beam_mat, .42)
obj('Laser cone', g_cone(.085, .24, seg=12, open_end=True), beam_mat, (0, -.08, -.08), (1.05, 0, 0), laser_beam, ink=0, shadow=False)

# Open Wallet + Kyle Driver License (for Shot 8)
wallet_prop = grp('Kyle wallet', (.05, .952, .12), parent=store)
MOVING_OBJECTS.append(wallet_prop)
box(wallet_prop, 'Wallet left flap', (-.13, .006, 0), (.24, .012, .16), brown_leather, bevel=.004, ink=.0025)
box(wallet_prop, 'Wallet right flap', (.13, .006, 0), (.24, .012, .16), brown_leather, bevel=.004, ink=.0025)
box(wallet_prop, 'Wallet spine', (0, .006, 0), (.03, .014, .16), dark_wood, bevel=.003, ink=.002)
decal_plane(wallet_prop, 'Kyle ID card', (-.13, .015, 0), (.18, .115), 'textures/driver_license_kyle.png',
            turn=(-math.pi / 2, 0, 0), ink=.0015)

# Hollow Open-Top Trash Bin (behind counter at x=-0.92, z=-0.86) so camera can sit INSIDE it!
trash_bin = grp('Store trash bin', (-.92, 0, -.86), parent=store)
MOVING_OBJECTS.append(trash_bin)
trash_wall_mat = matte('Trash bin steel', '#7d8794', .42, .55)
trash_inner_mat = matte('Trash bin inner', '#20242c', .75)
n_staves = 16
for i in range(n_staves):
    ang = i * 2 * math.pi / n_staves
    r_mid = .235
    sx = math.cos(ang) * r_mid
    sz = math.sin(ang) * r_mid
    box(trash_bin, f'Bin stave {i}', (sx, .30, sz), (.098, .60, .022), trash_wall_mat,
        bevel=.002, turn=(0, -ang + math.pi / 2, .06), ink=.002)
round_prop(trash_bin, 'Bin bottom', (0, .012, 0), .20, .20, .024, trash_inner_mat, ink=.002)
obj('Bin rim', g_torus(.252, .018, 28, 8), dark_metal, (0, .60, 0), (-math.pi / 2, 0, 0), trash_bin, ink=.0025)

trash_papers = grp('Trash paper clutter', (-.92, 0, -.86), parent=store)
MOVING_OBJECTS.append(trash_papers)
for px, py, pz, r in [(-.10, .06, .08, .055), (.09, .05, -.05, .048), (.02, .07, .11, .052),
                      (-.06, .04, -.10, .044), (.42, .04, -.04, .045), (-.36, .04, .18, .042)]:
    ellipsoid(trash_papers, 'Crumpled paper', (px, py, pz), (r, r * .82, r * 1.05), plaster_cream, ink=.002)

# Reaching stick arms for Store
kyle_arm = stick_arm(store, 'Kyle reach arm')
trainee_arm = stick_arm(store, 'Trainee reach arm')
MOVING_OBJECTS.extend([kyle_arm[0], trainee_arm[0]])

add_room_lights(store, (-1.2, 2.8, 1.4), 310, (1.8, 2.6, -.6), 190, front_power=140)

# Load remaining 8 sets cleanly
sets_scenes = Path('Blender/sets_scenes.py')
exec(compile(sets_scenes.read_text(encoding='utf-8-sig'), str(sets_scenes), 'exec'))

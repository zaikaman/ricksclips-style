"""Sets 2-9 for cashier-lottery-sting: yacht, bedroom, highway, claims, waiting, corkboard, desk, exterior."""

# ==============================================================================
# SET 2: MIDNIGHT DREAM YACHT & MANSION ('yacht')
# ==============================================================================
water_mat = surface('Night lagoon', '#131d47', '#26448a', grain=(8, 8, 8), scale=2.2, rough=.18, bump=.07)
box(yacht, 'Lagoon water', (0, -.05, -6), (54, .10, 54), water_mat, bevel=0, ink=0)

# Sunset-purple sky cyclorama + giant cream moon
sky_mat = mat_emit('#6b2a82', 1.15)
box(yacht, 'Sky backdrop', (0, 8, -26), (54, 24, .2), sky_mat, bevel=0, ink=0)
ellipsoid(yacht, 'Giant moon', (-.3, 6.2, -19.5), (3.6, 3.6, 1.2), mat_emit('#fff2cf', 2.4))

# Lily pads & lotus blossoms on water
pad_mat = matte('Lily pad', '#399e56', .55)
lotus_mat = matte('Lotus pink', '#f071a8', .48)
for lx, lz, r in [(-2.4, 2.2, .32), (-1.4, 2.9, .26), (1.8, 2.6, .34), (2.7, 1.8, .25),
                  (-3.1, -.4, .30), (3.0, -.8, .32), (-1.9, -2.5, .28), (2.1, -2.9, .30)]:
    round_prop(yacht, 'Lily pad', (lx, .01, lz), r, r, .02, pad_mat, ink=.003)
    ellipsoid(yacht, 'Lotus bloom', (lx + .04, .05, lz), (.07, .05, .07), lotus_mat, ink=.002)

# Rocky island + illuminated Gothic mansion in right background
cliff_mat = surface('Island cliff', '#2e2b45', '#4c4669', rough=.88, bump=.14)
box(yacht, 'Mansion cliff', (4.8, 1.1, -11.5), (4.6, 2.4, 3.6), cliff_mat, bevel=.18, ink=.006)
castle_mat = matte('Mansion stone', '#453e63', .72)
roof_mat = matte('Mansion roof', '#26213d', .62)
win_glow = mat_emit('#ffe26a', 3.2)
mansion = grp('Island mansion', (4.6, 2.2, -11.5), (0, -.28, 0), parent=yacht)
box(mansion, 'Mansion keep', (0, .9, 0), (2.4, 1.8, 1.6), castle_mat, ink=.005)
for tx in (-1.1, 1.1):
    round_prop(mansion, 'Mansion turret', (tx, 1.35, .4), .42, .46, 2.7, castle_mat, ink=.005)
    obj('Turret spire', g_cone(.54, 1.1, seg=12), roof_mat, (tx, 3.25, .4), (0, 0, 0), mansion, ink=.005)
for wx in (-.65, 0, .65):
    for wy in (.55, 1.25):
        box(mansion, 'Mansion window', (wx, wy, .82), (.26, .36, .04), win_glow, bevel=.004, ink=.002)

# Hero Yacht Group (animated bobbing)
yacht_grp = grp('Finders Keepers Yacht', (0, .18, .2), parent=yacht)
MOVING_OBJECTS.append(yacht_grp)
hull_white = matte('Yacht white', '#f2efe8', .32, .08, .35)
hull_navy = matte('Yacht navy', '#1f3e6e', .38)
teak = surface('Yacht teak', '#875126', '#ba793d', grain=(16, .3, 14), rough=.48)
box(yacht_grp, 'Hull lower', (0, .28, 0), (2.2, .62, 4.8), hull_navy, bevel=.16, ink=.006)
box(yacht_grp, 'Hull upper', (0, .72, -.05), (2.34, .44, 4.9), hull_white, bevel=.14, ink=.006)
box(yacht_grp, 'Teak deck', (0, .95, -.05), (2.06, .04, 4.5), teak, bevel=.01, ink=.003)
# Bow pointed prow
obj('Yacht prow', g_cone(1.08, 1.25, seg=4), hull_white, (0, .42, 2.75), (math.pi / 2, math.pi / 4, 0), yacht_grp, ink=.006)
# Bridge cabin + helm
box(yacht_grp, 'Bridge cabin', (0, 1.22, -.85), (1.72, .56, 1.65), hull_white, bevel=.08, ink=.005)
box(yacht_grp, 'Helm stand', (0, 1.66, -.45), (.78, .38, .48), hull_navy, bevel=.03, ink=.004)
obj('Helm wheel', g_torus(.18, .022, 18, 8), dark_metal, (0, 1.82, -.16), (0, 0, 0), yacht_grp, ink=.003)
decal_plane(yacht_grp, 'Yacht side banner', (-1.19, .62, .15), (2.6, .58), 'textures/banner_finders_keepers.png',
            turn=(0, -math.pi / 2, 0), ink=.003)
decal_plane(yacht_grp, 'Yacht bow banner', (0, .74, 2.42), (1.95, .44), 'textures/banner_finders_keepers.png', ink=.003)
# Hot tub at bow
box(yacht_grp, 'Hot tub rim', (0, .98, 1.05), (1.42, .16, 1.22), hull_white, bevel=.06, ink=.005)
box(yacht_grp, 'Hot tub water', (0, 1.05, 1.05), (1.20, .05, 1.00), mat_emit('#42e3f5', 1.3), bevel=.03, ink=0)
# String lights along bow & rails
bulb_glow = mat_emit('#ffea8a', 4.0)
for si in range(-5, 6):
    sx = si * .20
    sz = 2.25 - abs(si) * .22
    rod(yacht_grp, f'Rail post {si}', (sx, .96, sz), (sx, 1.36, sz), .015, metal_grey)
    ellipsoid(yacht_grp, f'String bulb {si}', (sx, 1.38, sz), (.045, .045, .045), bulb_glow)

# Animated Fireworks over mansion/moon
fireworks = grp('Yacht fireworks', (3.6, 5.8, -11.0), parent=yacht)
MOVING_OBJECTS.append(fireworks)
fw_cols = [mat_emit('#ffe44d', 4.5), mat_emit('#ff5992', 4.5), mat_emit('#5ce8ff', 4.5)]
for bi, (bx, by, bz) in enumerate([(0, 0, 0), (-2.2, .9, 1.0), (1.8, 1.2, -.8)]):
    burst = grp(f'Burst {bi}', (bx, by, bz), parent=fireworks)
    for k in range(10):
        ang = k * 2 * math.pi / 10
        ellipsoid(burst, f'Spark {bi}_{k}', (math.cos(ang) * .65, math.sin(ang) * .65, 0), (.07, .07, .07), fw_cols[bi])

light(yacht, 'Moon rim', 'AREA', (-1.5, 6.5, -10.0), 420, (.88, .76, 1.0), size=5.0, aim=(0, 1.2, 0))
light(yacht, 'Deck warm', 'AREA', (.4, 3.2, 3.6), 420, (1.0, .86, .68), size=3.4, aim=(0, 1.2, 0), shadow=False)


# ==============================================================================
# SET 3: KYLE BEDROOM ('bedroom')
# ==============================================================================
bed_floor = surface('Bedroom wood floor', '#4e3c36', '#755c50', grain=(16, .3, 14), rough=.65, bump=.06)
bed_wall = matte('Bedroom wall', '#5a668a', .78)
box(bedroom, 'Bedroom floor', (0, -.04, 0), (5.6, .08, 5.2), bed_floor, bevel=0, ink=0)
box(bedroom, 'Bedroom back wall', (0, 1.65, -1.95), (5.6, 3.4, .12), bed_wall, bevel=0, ink=0)
box(bedroom, 'Bedroom left wall', (-2.45, 1.65, .2), (.12, 3.4, 4.6), bed_wall, bevel=0, ink=0)
box(bedroom, 'Bedroom right wall', (2.45, 1.65, .2), (.12, 3.4, 4.6), bed_wall, bevel=0, ink=0)
box(bedroom, 'Bedroom ceiling', (0, 3.35, .2), (5.6, .10, 4.6), bed_wall, bevel=0, ink=0)

# Floor mattress + pillow + blanket
mattress_mat = matte('Mattress', '#e8e4d8', .85)
blanket_mat = matte('Blanket blue', '#4f6d9e', .82)
box(bedroom, 'Mattress', (.38, .12, -.35), (1.35, .24, 1.95), mattress_mat, bevel=.06, ink=.004)
box(bedroom, 'Blanket fold', (.38, .25, -.05), (1.32, .08, 1.15), blanket_mat, bevel=.04, ink=.0035)
ellipsoid(bedroom, 'Pillow', (.38, .28, -1.08), (.36, .10, .24), plaster_cream, ink=.003)

# Milk crate nightstand + glowing fishbowl + orange fish + dangling bulb
crate_mat = matte('Milk crate', '#3b598a', .62)
box(bedroom, 'Milk crate', (-.92, .22, -.85), (.44, .44, .44), crate_mat, bevel=.02, ink=.004)
ellipsoid(bedroom, 'Fishbowl glass', (-.92, .62, -.85), (.21, .19, .21), mat_emit('#78d4ff', 1.4), ink=.003)
ellipsoid(bedroom, 'Orange goldfish', (-.90, .62, -.82), (.055, .035, .03), matte('Goldfish', '#ff7a1f', .35), ink=.002)
rod(bedroom, 'Bulb cord', (-.92, 1.32, -.85), (-.92, 3.25, -.85), .010, dark_metal)
ellipsoid(bedroom, 'Dangling bulb', (-.92, 1.28, -.85), (.055, .07, .055), mat_emit('#ffdf7a', 4.0))

# Posters & floor clutter
decal_plane(bedroom, 'Soon poster', (.25, 1.55, -1.87), (.68, .50), 'textures/poster_soon.png',
            turn=(0, 0, -.08), ink=.003)
box(bedroom, 'Pizza box', (-.72, .035, .25), (.48, .07, .48), matte('Cardboard', '#e6dac3', .72),
    turn=(0, .35, 0), ink=.003)
decal_plane(bedroom, 'Pizza top', (-.72, .073, .25), (.46, .46), 'textures/pizza_box.png',
            turn=(-math.pi / 2, 0, .35), ink=0)

bed_night_light = light(bedroom, 'Night fishbowl glow', 'AREA', (-1.0, 1.4, -.5), 140, (.42, .62, 1.0), size=2.4, aim=(.2, .3, -.3))
bed_morning_light = light(bedroom, 'Morning sun beam', 'AREA', (1.9, 2.3, .8), 10, (1.0, .82, .52), size=2.2, aim=(0, .3, -.4))
MOVING_OBJECTS.extend([bed_night_light, bed_morning_light])


# ==============================================================================
# SET 4: MORNING DRIVE HIGHWAY ('highway')
# ==============================================================================
hw_sky = mat_emit('#f5ae87', 1.05)
box(highway, 'Sunrise sky', (0, 6.5, -24), (60, 22, .2), hw_sky, bevel=0, ink=0)
box(highway, 'Grass verge', (0, -.09, -6), (54, .10, 48), matte('Meadow green', '#6ea858', .78), bevel=0, ink=0)
box(highway, 'Distant hills', (0, .85, -18), (46, 1.9, 6), matte('Hill green', '#5d9649', .80), bevel=.45, ink=0)
box(highway, 'Asphalt road', (0, -.03, 0), (4.6, .08, 42), matte('Asphalt', '#3b3f4a', .78), bevel=0, ink=.003)
for dz in range(-18, 19, 3):
    box(highway, f'Dash line {dz}', (0, .015, dz), (.16, .01, 1.5), bright_yellow, bevel=0, ink=0)

# Scrolling fence posts along roadside
fence_posts = grp('Roadside fence', (0, 0, 0), parent=highway)
MOVING_OBJECTS.append(fence_posts)
for fi in range(12):
    fz = -18 + fi * 3.2
    for fx in (-2.75, 2.75):
        box(fence_posts, f'Fence post {fi}_{fx}', (fx, .45, fz), (.12, .92, .12), oak, ink=.004)
        box(fence_posts, f'Fence rail {fi}_{fx}', (fx, .68, fz), (.07, .10, 3.2), oak, ink=.003)

# Hero Red Jeep/SUV (car_grp)
car_grp = grp('Kyle red Jeep', (0, 0, 0), parent=highway)
MOVING_OBJECTS.append(car_grp)
box(car_grp, 'Jeep lower tub', (0, .58, 0), (1.72, .54, 3.25), red_paint, bevel=.06, ink=.005)
box(car_grp, 'Jeep hood', (0, .86, 1.05), (1.64, .34, 1.15), red_paint, bevel=.05, ink=.005)
box(car_grp, 'Jeep grille', (0, .74, 1.64), (1.42, .42, .08), dark_metal, bevel=.02, ink=.004)
for hx in (-.52, .52):
    round_prop(car_grp, f'Headlight {hx}', (hx, .80, 1.67), .14, .14, .06, mat_emit('#fff7cc', 2.8),
               turn=(math.pi / 2, 0, 0), ink=.003)
box(car_grp, 'Front bumper', (0, .38, 1.72), (1.76, .18, .18), dark_metal, bevel=.02, ink=.004)
decal_plane(car_grp, 'Lucky 7 plate', (0, .38, 1.82), (.46, .23), 'textures/plate_lucky7.png', ink=.0025)
# Roll cage pillars & roof frame (open side/front so Kyle is completely visible)
for px in (-.78, .78):
    for pz in (.42, -.95):
        rod(car_grp, f'Cage pillar {px}_{pz}', (px, .84, pz), (px, 1.68, pz), .045, red_paint)
box(car_grp, 'Roof frame', (0, 1.68, -.26), (1.64, .09, 1.48), red_paint, bevel=.02, ink=.004)
obj('Windshield glass', g_box(1.56, .72, .02), glass_pane, (0, 1.28, .45), (0, 0, 0), car_grp, ink=0, shadow=False)
# Dashboard & steering wheel
box(car_grp, 'Dashboard', (0, .92, .22), (1.54, .24, .38), dark_metal, bevel=.02, ink=.004)
obj('Steering wheel', g_torus(.17, .022, 18, 8), matte_black, (-.32, 1.08, .02), (.35, 0, 0), car_grp, ink=.003)
decal_plane(car_grp, 'Dash ticket', (.18, 1.05, .24), (.14, .20), 'textures/ticket_reel_big_cash.png',
            turn=(-math.pi / 2, 0, .2), ink=.0015)
# 4 chunky wheels
for wx in (-.90, .90):
    for wz in (-1.05, 1.05):
        round_prop(car_grp, f'Tire {wx}_{wz}', (wx, .38, wz), .38, .38, .28, matte_black,
                   turn=(0, 0, math.pi / 2), ink=.005)
        round_prop(car_grp, f'Hub {wx}_{wz}', (wx * 1.02, .38, wz), .18, .18, .30, metal_grey,
                   turn=(0, 0, math.pi / 2), ink=.003)

light(highway, 'Morning sun', 'AREA', (-3.5, 4.5, 5.5), 750, (1.0, .86, .70), size=4.0, aim=(0, .9, 0))
light(highway, 'Sky fill', 'AREA', (2.5, 3.8, 3.0), 340, (.82, .88, 1.0), size=3.5, aim=(0, .9, 0), shadow=False)


# ==============================================================================
# SET 5: STATE LOTTERY PRIZE CLAIMS COUNTER ('claims')
# ==============================================================================
claims_wall = matte('Claims teal wall', '#44b8c4', .68)
claims_floor = image_surface('Claims floor', 'textures/floor_terrazzo.png', repeat=(5, 5), rough=.45)
box(claims, 'Claims floor', (0, -.04, .4), (6.4, .08, 5.8), claims_floor, bevel=0, ink=0)
box(claims, 'Claims back wall', (0, 1.75, -1.95), (6.4, 3.5, .12), claims_wall, bevel=0, ink=0)
box(claims, 'Claims left wall', (-3.1, 1.75, .4), (.12, 3.5, 5.8), claims_wall, bevel=0, ink=0)
box(claims, 'Claims right wall', (3.1, 1.75, .4), (.12, 3.5, 5.8), claims_wall, bevel=0, ink=0)
box(claims, 'Claims ceiling', (0, 3.45, .4), (6.4, .10, 5.8), ceiling_tile, bevel=0, ink=0)

# Employee of the Month wall board (12 identical portraits!)
framed_art(claims, 'EOTM 12x board', (-.65, 2.02, -1.87), (.96, .96), 'textures/board_emp_month.png')
# Teal filing cabinets behind clerk
box(claims, 'File cabinet', (1.15, .68, -1.55), (.62, 1.36, .58), teal_paint, ink=.004)
# Overhead header banner above partition
decal_plane(claims, 'Prize Claims header', (0, 2.66, .04), (1.92, .62), 'textures/sign_prize_claims.png',
            emit=.35, alpha=True, ink=0)

# Counter & glass security partition with pass-through slot
box(claims, 'Claims counter body', (0, .44, 0), (3.4, .88, .86), teal_paint, bevel=.012, ink=.004)
box(claims, 'Claims counter top', (0, .91, 0), (3.5, .06, .96), plaster_cream, bevel=.01, ink=.004)
box(claims, 'Counter gold trim', (0, .945, .06), (3.46, .025, .04), bright_yellow, bevel=.004, ink=.0025)
# Glass partition above slot (y=1.10..2.22, z=0.04)
obj('Glass partition', g_box(3.3, 1.12, .016), glass_pane, (0, 1.66, .04), (0, 0, 0), claims, ink=0, shadow=False)
sheen_mat = bpy.data.materials.new('Glass sheen')
sheen_mat.use_nodes = True
sheen_mat.surface_render_method = 'BLENDED'
_sn, _sl = sheen_mat.node_tree.nodes, sheen_mat.node_tree.links
_sn.clear()
_so = _sn.new('ShaderNodeOutputMaterial')
_st = _sn.new('ShaderNodeBsdfTransparent')
_se = _sn.new('ShaderNodeEmission')
_se.inputs[0].default_value = hexc('#ffffff')
_se.inputs[1].default_value = 1.4
_sm = _sn.new('ShaderNodeMixShader')
_sm.inputs[0].default_value = 0.11
_sl.new(_st.outputs[0], _sm.inputs[1])
_sl.new(_se.outputs[0], _sm.inputs[2])
_sl.new(_sm.outputs[0], _so.inputs[0])
for sx, sw in ((-.55, .14), (.65, .08)):
    obj(f'Glass sheen {sx}', g_box(sw, 1.32, .005), sheen_mat, (sx, 1.66, .052), (0, 0, .42), claims, ink=0, shadow=False)
for sx in (-1.55, 1.55):
    box(claims, f'Glass mullion {sx}', (sx, 1.66, .04), (.045, 1.16, .045), dark_metal, ink=.002)
# Speaker grille on glass
round_prop(claims, 'Speaker grille', (.56, 1.40, .05), .105, .105, .025, bright_yellow,
           turn=(math.pi / 2, 0, 0), ink=.003)

# Countertop storytelling props
decal_plane(claims, 'Place ticket plaque', (-.36, .96, .16), (.42, .11), 'textures/sign_place_ticket.png',
            turn=(-.35, 0, 0), ink=.0025)
box(claims, 'Claim form board', (-.46, .946, .34), (.26, .012, .34), dark_metal, turn=(0, .14, 0), ink=.0025)
decal_plane(claims, 'Claim form sheet', (-.46, .954, .34), (.24, .32), 'textures/form_prize_claim.png',
            turn=(-math.pi / 2, 0, .14), ink=0)
box(claims, 'Inbox tray', (-.86, 1.06, -.10), (.32, .24, .28), plaster_cream, ink=.003)
decal_plane(claims, 'Smile sticky', (-.86, 1.08, .045), (.09, .09), 'textures/sticky_smile.png', ink=.0015)

# Animated Claims Ticket + Security Alarm Button + Lady Stick Arm
claims_ticket = grp('Claims ticket', (.04, .948, .28), parent=claims)
MOVING_OBJECTS.append(claims_ticket)
decal_plane(claims_ticket, 'Claims ticket face', (0, .003, 0), (.15, .225), 'textures/ticket_reel_big_cash.png',
            turn=(-math.pi / 2, 0, 0), ink=.0018)
box(claims_ticket, 'Claims ticket base', (0, 0, 0), (.15, .004, .225), plaster_cream, ink=.0018)

alarm_housing = grp('Security alarm box', (.36, .94, -.22), parent=claims)
box(alarm_housing, 'Alarm body', (0, .055, 0), (.24, .11, .20), metal_grey, bevel=.008, ink=.003)
decal_plane(alarm_housing, 'Security label', (0, .055, .103), (.20, .10), 'textures/label_security.png', ink=.0015)
alarm_cap = round_prop(claims, 'Alarm red button', (.36, 1.068, -.22), .048, .054, .044, red_paint, ink=.0025)
MOVING_OBJECTS.append(alarm_cap)

lady_arm = stick_arm(claims, 'Claim lady press arm')
MOVING_OBJECTS.append(lady_arm[0])

add_room_lights(claims, (-1.0, 2.9, 1.6), 320, (1.6, 2.7, -1.0), 200, front_power=150)


# ==============================================================================
# SET 6: OUR WINNERS WAITING ROOM ('waiting')
# ==============================================================================
wait_upper = matte('Waiting room yellow', '#f2cb38', .68)
wait_lower = matte('Waiting room cream', '#f5eed8', .66)
wait_floor = image_surface('Waiting terrazzo', 'textures/floor_terrazzo.png', repeat=(5, 5), rough=.42)
box(waiting, 'Waiting floor', (0, -.04, .4), (6.4, .08, 6.2), wait_floor, bevel=0, ink=0)
decal_plane(waiting, 'Star rug', (0, .004, -.72), (1.35, 1.35), 'textures/star_rug.png',
            turn=(-math.pi / 2, 0, 0), alpha=True, ink=0)
box(waiting, 'Waiting ceiling', (0, 3.45, .4), (6.4, .10, 6.2), ceiling_tile, bevel=0, ink=0)
box(waiting, 'Waiting left wall', (-3.1, 1.75, .4), (.12, 3.5, 6.2), wait_upper, bevel=0, ink=0)
box(waiting, 'Waiting right wall', (3.1, 1.75, .4), (.12, 3.5, 6.2), wait_upper, bevel=0, ink=0)

# Back wall with central doorway opening (x in [-0.54, 0.54], y in [0, 2.18])
for wx, wy, ww, wh in [(-1.82, 1.75, 2.56, 3.5), (1.82, 1.75, 2.56, 3.5), (0, 2.84, 1.12, 1.32)]:
    box(waiting, 'Wait back upper', (wx, wy, -1.90), (ww, wh, .12), wait_upper, bevel=0, ink=0)
for wx in (-1.82, 1.82):
    box(waiting, 'Wait back lower', (wx, .52, -1.86), (2.56, 1.04, .12), wait_lower, bevel=.004, ink=.002)
    box(waiting, 'Wait teal trim', (wx, 1.06, -1.82), (2.56, .06, .04), teal_paint, ink=.002)

# Door frame & glowing white backlit hallway alcove behind door
box(waiting, 'Door jamb L', (-.56, 1.10, -1.86), (.08, 2.22, .16), dark_metal, ink=.003)
box(waiting, 'Door jamb R', (.56, 1.10, -1.86), (.08, 2.22, .16), dark_metal, ink=.003)
box(waiting, 'Door lintel', (0, 2.22, -1.86), (1.20, .09, .16), dark_metal, ink=.003)
box(waiting, 'Hallway white back', (0, 1.6, -3.55), (3.4, 3.6, .12), mat_emit('#ffffff', 4.6), bevel=0, ink=0)
box(waiting, 'Hallway floor', (0, -.04, -2.75), (3.4, .08, 1.8), mat_emit('#eef4fa', 2.4), bevel=0, ink=0)
light(waiting, 'Doorway dramatic backlight', 'AREA', (0, 1.5, -2.85), 950, (1.0, .99, .97), size=1.4, aim=(0, 1.1, .6))

# Hinged swinging door (hinge at x=-0.52, z=-1.82)
waiting_door = grp('Waiting staff door', (-.52, 0, -1.82), parent=waiting)
MOVING_OBJECTS.append(waiting_door)
box(waiting_door, 'Staff door slab', (.52, 1.08, 0), (1.02, 2.14, .06), matte('Door blue-grey', '#4d658a', .55), ink=.004)
box(waiting_door, 'Door window', (.52, 1.56, 0), (.48, .54, .08), mat_emit('#ffffff', 3.4), bevel=.005, ink=.003)
decal_plane(waiting_door, 'Staff only sign', (.52, 1.12, .036), (.38, .17), 'textures/sign_staff_only.png', ink=.002)
ellipsoid(waiting_door, 'Door knob', (.92, 1.02, .06), (.035, .035, .035), bright_yellow, ink=.002)

# OUR WINNERS banner + 5 winner portraits
decal_plane(waiting, 'Our Winners header', (0, 2.66, -1.82), (2.25, .48), 'textures/sign_our_winners.png', alpha=True, ink=0)
for px, tex in [(-1.95, 'textures/winner_mavis.png'), (-1.18, 'textures/winner_dwayne.png'),
                 (1.06, 'textures/winner_trish.png'), (1.68, 'textures/winner_ray.png'), (2.30, 'textures/winner_bev.png')]:
    framed_art(waiting, f'Portrait {px}', (px, 1.65, -1.82), (.42, .54), tex, frame_mat=dark_metal, depth=.025)

# Globe pendant lamps
for gx in (-1.25, 1.25):
    rod(waiting, f'Globe rod {gx}', (gx, 2.55, .1), (gx, 3.40, .1), .016, dark_metal)
    ellipsoid(waiting, f'Globe lamp {gx}', (gx, 2.46, .1), (.18, .18, .18), mat_emit('#fffef0', 3.4), ink=.003)

# 3-seat bolted waiting room bench (z=0.58; right seat x=0.48 is Kyle's seat)
bench = grp('Waiting bench', (0, 0, .58), parent=waiting)
box(bench, 'Bench beam', (0, .34, 0), (1.76, .06, .08), dark_metal, ink=.003)
for lx in (-.68, .68):
    box(bench, f'Bench leg {lx}', (lx, .18, 0), (.06, .36, .42), dark_metal, ink=.003)
for sx, col in [(-.52, red_paint), (0.0, teal_paint), (.52, red_paint)]:
    box(bench, f'Seat pan {sx}', (sx, .40, .04), (.46, .06, .44), col, bevel=.02, ink=.0035)
    box(bench, f'Seat back {sx}', (sx, .66, -.15), (.46, .48, .06), col, bevel=.02, turn=(-.14, 0, 0), ink=.0035)

# Glowing aquarium on right side
tank = grp('Waiting aquarium', (1.58, 0, -.52), (0, -.32, 0), parent=waiting)
box(tank, 'Tank cabinet', (0, .44, 0), (.78, .88, .44), dark_metal, ink=.004)
box(tank, 'Tank water', (0, 1.15, 0), (.74, .52, .40), mat_emit('#33c8eb', 1.45), bevel=.01, ink=.0035)
ellipsoid(tank, 'Tank fish', (.08, 1.18, .06), (.06, .035, .025), bright_yellow, ink=.002)

add_room_lights(waiting, (-1.1, 2.9, 1.8), 460, (1.4, 2.8, .4), 320, front_power=320)


# ==============================================================================
# SET 7: INVESTIGATION CORKBOARD ('corkboard')
# ==============================================================================
wall_blue = masonry('Corkboard blue brick', '#4a70b5', '#5881c9', '#365694', width=.38, height=.16)
cork_tex = image_surface('Cork surface', 'textures/cork_board.png', repeat=(4, 3), rough=.85, bump=.05)
box(corkboard, 'Blue brick wall', (0, 2.0, -.12), (6.0, 5.2, .14), wall_blue, bevel=0, ink=0)
box(corkboard, 'Corkboard frame', (0, 1.38, -.03), (2.72, 1.92, .06), oak, bevel=.012, ink=.005)
box(corkboard, 'Corkboard mat', (0, 1.38, .005), (2.54, 1.74, .03), cork_tex, bevel=0, ink=.002)

# Left tower: CLERKS label + 2 stacked tall Polaroid columns rising onto blue wall
decal_plane(corkboard, 'CLERKS label', (-.52, .56, .032), (.56, .18), 'textures/label_clerks.png', ink=.0025)
decal_plane(corkboard, 'Clerks tower lower', (-.52, 1.42, .032), (.36, 1.54), 'textures/polaroid_clerks_col.png', alpha=True, ink=0)
decal_plane(corkboard, 'Clerks tower upper', (-.52, 2.92, .032), (.36, 1.54), 'textures/polaroid_clerks_col.png', alpha=True, ink=0)

# Right side: EVERYONE ELSE label + single lonely Polaroid
decal_plane(corkboard, 'EVERYONE ELSE label', (.62, .56, .032), (.82, .18), 'textures/label_everyone_else.png', ink=.0025)
decal_plane(corkboard, 'Gary Polaroid', (.62, .92, .032), (.34, .41), 'textures/polaroid_gary.png', ink=.0025)

# Animated Kyle Polaroid + pinning arm
kyle_polaroid = decal_plane(corkboard, 'Kyle Polaroid', (.04, 1.36, .048), (.42, .50), 'textures/polaroid_kyle.png', ink=.003)
MOVING_OBJECTS.append(kyle_polaroid)
pin_arm = stick_arm(corkboard, 'Investigator pin arm')
MOVING_OBJECTS.append(pin_arm[0])

# Venetian blind shadow caster + warm directional key light
slat_grp = grp('Blind shadow slats', (1.9, 2.3, 1.6), (0, -.55, .25), parent=corkboard)
for si in range(9):
    box(slat_grp, f'Slat {si}', (0, si * .22 - .8, 0), (1.8, .09, .02), dark_metal, bevel=0, ink=0)
light(corkboard, 'Warm blind sun', 'AREA', (3.1, 2.9, 2.5), 1150, (1.0, .86, .66), size=.35, aim=(0, 1.5, 0))
light(corkboard, 'Cool wall fill', 'AREA', (-1.8, 2.2, 2.8), 320, (.72, .85, 1.0), size=3.4, aim=(0, 1.6, 0), shadow=False)


# ==============================================================================
# SET 8: LOTTERY HEADQUARTERS PRINTING DESK ('desk')
# ==============================================================================
desk_wood = surface('Headquarters desk', '#854e24', '#b8763e', grain=(22, .4, 16), rough=.46, bump=.06)
box(desk, 'Desk surface', (0, -.04, 0), (4.2, .08, 3.6), desk_wood, bevel=0, ink=0)

# Desktop lottery ticket printer at top (z=-0.68)
printer = grp('Ticket printer', (0, 0, -.72), parent=desk)
printer_col = matte('Printer beige', '#dcd1b6', .46)
box(printer, 'Printer body', (0, .11, 0), (.62, .22, .42), printer_col, bevel=.02, ink=.004)
box(printer, 'Printer top tray', (0, .24, -.04), (.44, .06, .28), dark_metal, bevel=.01, ink=.003)
box(printer, 'Printer slot', (0, .06, .21), (.38, .035, .03), matte_black, bevel=0, ink=.002)

# Animated printed decoy tickets emerging from printer
printed_ticket_1 = grp('Printed decoy 1', (0, .012, -.52), parent=desk)
printed_ticket_2 = grp('Printed decoy 2', (0, .010, -.58), parent=desk)
for tk in (printed_ticket_1, printed_ticket_2):
    decal_plane(tk, 'Decoy face', (0, .003, 0), (.18, .27), 'textures/ticket_reel_big_cash.png',
                turn=(-math.pi / 2, 0, 0), ink=.002)
MOVING_OBJECTS.extend([printed_ticket_1, printed_ticket_2])

# Dark-green metal briefcase in center (z=0.14) packed with 3x4 decoy tickets + hinged lids
case_grp = grp('Agent decoy briefcase', (0, 0, .14), parent=desk)
case_green = matte('Case green', '#276b49', .45, .35)
box(case_grp, 'Case floor', (0, .025, 0), (.82, .05, .54), case_green, bevel=.01, ink=.004)
box(case_grp, 'Case wall N', (0, .08, -.25), (.82, .14, .04), case_green, bevel=.006, ink=.0035)
box(case_grp, 'Case wall S', (0, .08, .25), (.82, .14, .04), case_green, bevel=.006, ink=.0035)
box(case_grp, 'Case wall W', (-.39, .08, 0), (.04, .14, .54), case_green, bevel=.006, ink=.0035)
box(case_grp, 'Case wall E', (.39, .08, 0), (.04, .14, .54), case_green, bevel=.006, ink=.0035)
box(case_grp, 'Case handle', (0, .08, .31), (.20, .04, .08), dark_metal, bevel=.008, ink=.003)

# 3x4 grid of decoy tickets neatly stacked inside case
for r in range(2):
    for c in range(4):
        tx = -.26 + c * .175
        tz = -.11 + r * .22
        decal_plane(case_grp, f'Inside decoy {r}_{c}', (tx, .058, tz), (.14, .20),
                    'textures/ticket_reel_big_cash.png', turn=(-math.pi / 2, 0, 0), ink=.0015)

# Two hinged top doors (pivot on x=-0.39 and x=+0.39)
briefcase_lid_L = grp('Case lid L', (-.39, .15, 0), parent=case_grp)
briefcase_lid_R = grp('Case lid R', (.39, .15, 0), parent=case_grp)
box(briefcase_lid_L, 'Lid L slab', (.195, 0, 0), (.39, .025, .50), case_green, bevel=.006, ink=.0035)
box(briefcase_lid_R, 'Lid R slab', (-.195, 0, 0), (.39, .025, .50), case_green, bevel=.006, ink=.0035)
decal_plane(briefcase_lid_L, 'Gone fishin sticker', (.19, .016, .10), (.24, .09),
            'textures/sticker_gone_fishin.png', turn=(-math.pi / 2, 0, 0), alpha=True, ink=0)
MOVING_OBJECTS.extend([briefcase_lid_L, briefcase_lid_R])

light(desk, 'Desk overhead warm', 'AREA', (-.8, 2.4, .5), 320, (1.0, .93, .82), size=2.4, aim=(0, 0, 0))
light(desk, 'Desk cool rim', 'AREA', (1.2, 2.2, -.8), 160, (.80, .90, 1.0), size=2.4, aim=(0, 0, 0), shadow=False)


# ==============================================================================
# SET 9: NIGHT EXTERIOR BAIT • GAS ('exterior')
# ==============================================================================
ext_siding = matte('Store siding blue', '#243e75', .68)
ext_pave = surface('Sidewalk concrete', '#586275', '#7e8ba3', grain=(10, 10, 10), rough=.85, bump=.05)
box(exterior, 'Night sky', (0, 4.5, -10), (24, 14, .2), mat_emit('#162447', .9), bevel=0, ink=0)
box(exterior, 'Sidewalk', (0, -.04, 1.4), (10, .08, 5.2), ext_pave, bevel=0, ink=0)
box(exterior, 'Store wall left', (-2.4, 1.65, -1.2), (2.4, 3.3, .20), ext_siding, ink=.004)
box(exterior, 'Store wall right', (2.4, 1.65, -1.2), (2.4, 3.3, .20), ext_siding, ink=.004)
box(exterior, 'Store fascia', (0, 2.82, -1.12), (7.2, .95, .28), navy_paint, ink=.005)
decal_plane(exterior, 'Bait Gas sign', (0, 2.82, -.97), (2.8, .78), 'textures/sign_bait_gas.png', emit=.85, ink=.004)

# Glowing storefront windows left and right
for wx in (-1.65, 1.65):
    box(exterior, f'Window glow {wx}', (wx, 1.38, -1.12), (1.32, 1.36, .08), mat_emit('#ffdf94', 1.8), ink=.004)
decal_plane(exterior, 'Window interior bait sign', (1.65, 1.45, -1.07), (1.05, .32), 'textures/sign_live_bait.png', emit=.65, ink=.002)

# Exterior door cutout + hinged glowing glass door
box(exterior, 'Door header', (0, 2.25, -1.2), (1.2, .45, .20), ext_siding, ink=.003)
box(exterior, 'Interior glow behind door', (0, 1.15, -2.4), (3.2, 2.8, .12), mat_emit('#ffeaad', 2.4), bevel=0, ink=0)
ext_door = grp('Exterior glass door', (-.48, 0, -1.12), parent=exterior)
MOVING_OBJECTS.append(ext_door)
box(ext_door, 'Ext door stile L', (.05, 1.05, 0), (.10, 2.10, .06), metal_grey, ink=.0035)
box(ext_door, 'Ext door stile R', (.91, 1.05, 0), (.10, 2.10, .06), metal_grey, ink=.0035)
box(ext_door, 'Ext door rail T', (.48, 2.04, 0), (.96, .12, .06), metal_grey, ink=.0035)
box(ext_door, 'Ext door kickplate', (.48, .18, 0), (.96, .36, .06), metal_grey, ink=.0035)
box(ext_door, 'Ext door glass', (.48, 1.17, 0), (.76, 1.62, .02), mat_emit('#ffe8a6', 1.45), bevel=0, ink=0)

light(exterior, 'Canopy warm', 'AREA', (0, 2.4, .4), 380, (1.0, .86, .62), size=2.4, aim=(0, .8, -.6))
light(exterior, 'Night blue fill', 'AREA', (-1.8, 3.0, 3.2), 280, (.48, .66, 1.0), size=3.5, aim=(0, 1.0, -.8), shadow=False)

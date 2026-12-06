from pathlib import Path

performance = Path('Blender/performance.py')
exec(compile(performance.read_text(encoding='utf-8-sig'), str(performance), 'exec'))

court = grp('County courthouse')
cell = grp('Cell and service lane')
vault = grp('Bank vault')
section = grp('Miniature of the block')
SETS = {'court': court, 'cell': cell, 'vault': vault, 'section': section}
SET_LIGHT = {'court': ('#a7b9c5', .34), 'cell': ('#3f6887', .25),
             'vault': ('#607275', .30), 'section': ('#415872', .31)}

oak = surface('Oiled walnut', '#50302a', '#a2724a', grain=(.45, 17, 21), bump=.20)
boards = surface('Floorboards', '#503832', '#a38168', grain=(18, .38, 14), bump=.13)
plaster = surface('Painted plaster', '#938477', '#c9b497', rough=.79, bump=.22)
brick = masonry('Prison brick', '#485563', '#748485', '#32373e')
bank_brick = masonry('Bank stone', '#867665', '#b9a284', '#645747')
black = matte('Gunmetal', '#27313a', .43, .60)
iron = surface('Brushed blue steel', '#455364', '#8a9f9e', grain=(.5, 22, 21), rough=.32, metal=.64)
concrete = surface('Floated concrete', '#59636b', '#9caaa7', grain=(13, 13, 13), bump=.23)
mint = surface('Baked green enamel', '#304e4a', '#558478', rough=.42, bump=.10)
cotton = surface('Woven ticking', '#536d80', '#8b9da0', grain=(13, 32, 13), rough=.92, bump=.20)
ivory = matte('Paper ivory', '#efe2c5', .75)
burgundy = matte('Oxblood upholstery', '#713e44', .74)
gold = surface('Stamped bullion', '#a05e13', '#f4cb59', grain=(.43, 22, 22), rough=.29, metal=.68)
dull_gold = matte('Dark gold stamps', '#8e5518', .36, .56)
lamp_glass = mat_emit('#ffe1a4', 2.6)
neon = mat_emit('#81dfba', 2.2)
neon_dim = matte('Unlit jade letters', '#395651', .34)
white_light = mat_emit('#f3e9c9', 2.8)

def box(parent, name, at, size, material, bevel=.014):
    return solid(parent, name, at, size, material, bevel=bevel)


def layer_lights(parent, warm, cool, *, key=380):
    main = light(parent, 'Broad practical bounce', 'AREA', (-1.55, 3.15, 2.55),
                 key, warm, size=2.7, aim=(0, .9, .1))
    rim = light(parent, 'Side light', 'AREA', (1.92, 2.15, -.15),
                225, cool, size=1.35, aim=(0, .95, .55))
    light(parent, 'Soft front lift', 'AREA', (.3, 2.5, 4.0), 105,
          (1, .83, .68), size=3, aim=(0, .8, 0), shadow=False)
    return main, rim


def table(parent, name, x, z, width, depth, top, material):
    box(parent, name + ' worktop', (x, top - .05, z), (width, .10, depth), material)
    for dx in (-width*.41, width*.41):
        for dz in (-depth*.34, depth*.34):
            box(parent, name + ' leg', (x+dx, (top-.10)/2, z+dz),
                (.085, top-.10, .09), material)
    box(parent, name + ' apron', (x, top-.14, z+depth*.42),
        (width*.95, .10, .047), material)


def page(parent, name, x, y, z, width=.32, depth=.23):
    paper = grp(name, (x, y, z), parent=parent)
    box(paper, 'Paper edge', (0, 0, 0), (width, .008, depth), ivory, .003)
    return paper


def bar(parent, name, x, y, z):
    ingot = grp(name, (x, y, z), parent=parent)
    box(ingot, 'Bullion', (0, 0, 0), (.19, .075, .255), gold, .020)
    for side in (-1, 1):
        box(ingot, 'Stamp', (side*.027, .037, -.012), (.029, .003, .048),
            dull_gold, .002)
    return ingot


# Courtroom. The judge and clerk sit on different sides of the same rail.
box(court, 'High plaster wall', (0, 1.75, -1.43), (8, 3.5, .17), plaster)
for i in range(28):
    box(court, 'Staggered floorboard', ((i-13.5)*.273, -.052, 1.2),
        (.270, .104, 6.8), boards, .006)
for i in range(23):
    box(court, 'Walnut panel', ((i-11)*.34, .54, -1.31), (.329, 1.06, .085), oak)
box(court, 'Wall cornice', (0, 1.13, -1.22), (8, .13, .13), oak)
box(court, 'Dais', (0, .12, -.74), (3.74, .24, 1.26), oak)
box(court, 'Judge bench', (0, .72, -.38), (2.34, .97, .56), oak)
for x in (-.91, 0, .91):
    box(court, 'Raised bench panel', (x, .74, -.075), (.43, .46, .075), oak)
box(court, 'Judge bench cap', (0, 1.21, -.38), (2.42, .095, .70), oak)
box(court, 'Clerk rail', (-.05, .60, 1.86), (3.94, .105, .075), oak)
for x in (-1.82, -.94, .94, 1.78):
    box(court, 'Rail support', (x, .295, 1.86), (.082, .59, .086), oak)
table(court, 'Hearing table', -.16, .80, 1.56, .65, .82, oak)
release = page(court, 'Release order', .08, .825, .94)
typography(release, 'Order heading', 'EARLY RELEASE', (0, .006, -.066), .26, .038,
           black, turn=(-math.pi/2, 0, 0))
for z in (-.030, .007, .043):
    box(release, 'Print rule', (-.011, .005, z), (.214, .002, .003), black, .001)
case = grp('Lawyer briefcase', (-.62, .824, .77), parent=court)
box(case, 'Briefcase body', (0, .051, 0), (.30, .102, .20), burgundy)
for dx in (-.092, .092):
    box(case, 'Brass latch', (dx, .057, .107), (.027, .043, .013), gold, .003)
for x in (-1.66, 1.66):
    box(court, 'Tall glass panel', (x, 2.34, -1.28), (.52, 1.24, .057),
        mat_emit('#a6bccc', .68))
    for dx in (-.28, 0, .28):
        box(court, 'Window leading', (x+dx, 2.34, -1.21), (.035, 1.32, .069), oak)
    for y in (1.70, 2.34, 2.98):
        box(court, 'Transom', (x, y, -1.20), (.62, .043, .071), oak)
round_prop(court, 'County medallion', (0, 2.37, -1.31), .26, .26, .045,
           dull_gold, turn=(math.pi/2, 0, 0))
typography(court, 'Seal lettering', 'COUNTY', (0, 2.37, -1.275), .44, .082, ivory)
layer_lights(court, (1, .78, .57), (.61, .76, 1), key=465)


# The window is a hole in the wall, with an actual lit facade beyond it.
box(cell, 'Cell floor', (0, -.06, 1.19), (4.8, .12, 4.98), concrete)
box(cell, 'Left wall', (-2.28, 1.48, .7), (.17, 3, 4.07), brick)
box(cell, 'Right wall', (2.23, 1.48, .70), (.17, 3, 4.07), brick)
window_x = .53
for x, y, width, height in ((-1.20, 1.51, 2.22, 3.02), (1.82, 1.51, .91, 3.02),
                             (window_x, .65, 1.25, 1.30), (window_x, 2.66, 1.25, .72)):
    box(cell, 'Cell wall section', (x, y, -.88), (width, height, .19), brick)
box(cell, 'Window sill', (window_x, 1.31, -.82), (1.34, .12, .34), concrete)
for i in range(6):
    x = window_x + (i-2.5)*.205
    rod(cell, 'Window bar', (x, 1.31, -.72), (x, 2.32, -.72), .019, black)
for x in (-1.91, -1.68, -1.45, 1.45, 1.68, 1.91):
    rod(cell, 'Foreground cell rail', (x, 0, 1.94), (x, 2.95, 1.94), .027, black)
for y in (.20, 2.76):
    box(cell, 'Grille cross rail', (0, y, 1.94), (4.11, .08, .055), iron)
for x in (-1.15, -.20):
    for z in (-.31, .45):
        box(cell, 'Bunk leg', (x, .263, z), (.063, .526, .067), iron)
box(cell, 'Bunk spring rail', (-.69, .52, .07), (1.22, .09, .89), iron)
box(cell, 'Striped mattress', (-.69, .61, .07), (1.19, .15, .85), cotton, .047)
box(cell, 'Blanket fold', (-.87, .69, .18), (.71, .055, .66), mint, .022)
box(cell, 'Cot pillow', (-1.08, .708, -.24), (.34, .142, .27), ivory, .055)
ellipsoid(cell, 'Sock foot', (-.48, .050, .35), (.12, .035, .039), burgundy, turn=(0, .20, 0))
ellipsoid(cell, 'Sock heel', (-.57, .045, .32), (.060, .037, .065), burgundy)
round_prop(cell, 'Rolled sock cuff', (-.565,.058,.309), .040,.036,.072, burgundy,
           turn=(math.pi/2+.28,0,.06))
round_prop(cell, 'Opening in the folded sock', (-.565,.041,.271), .026,.026,.009, black,
           turn=(math.pi/2+.28,0,.06))
for z in (.294,.313,.329):
    round_prop(cell, 'Rib in sock cuff', (-.565,.051,z), .041,.041,.005, burgundy,
               turn=(math.pi/2+.28,0,.06))
cup = grp('Tin cup', (-.40, .75, .45), parent=cell)
round_prop(cup, 'Tin wall', (0, 0, 0), .063, .047, .103, iron)
round_prop(cup, 'Cup dark interior', (0, .054, 0), .048, .048, .007, black)
box(cell, 'Bank across the service lane', (1.64, 1.48, -4.0), (7.8, 3.3, .16), bank_brick)
for x in (-.82, .10, 1.02, 1.94, 2.86):
    box(cell, 'Far brass window', (x, 1.62, -3.89), (.60, 1.05, .046), black)
    for y in (1.16, 1.62, 2.08):
        box(cell, 'Far sill', (x, y, -3.83), (.64, .046, .066), mint)
box(cell, 'Green tile bank awning', (.80, 2.16, -3.76), (3.21, .13, .31), mint)
box(cell, 'Bank sign backing', (.80, 2.48, -3.84), (1.48, .36, .095), black)
bank_letters = typography(cell, 'Bank sign', 'BANK', (.80, 2.49, -3.78), 1.26, .32,
                          neon_dim, extrusion=.004)
rod(cell, 'Far water pipe', (2.21, .06, -3.82), (2.21, 2.94, -3.82), .038, iron)
cell_key, cell_rim = layer_lights(cell, (.65, .80, 1), (.52, .69, 1), key=270)
cell_window = light(cell, 'Window spill', 'AREA', (.62, 2.20, -1.58), 183,
                    (.45, .68, 1), size=.85, aim=(-.22, .64, .33))
flash = grp('Flashlight assembly', (0, 0, 0), parent=cell)
round_prop(flash, 'Torch grip', (0, 0, 0), .053, .047, .19, black,
           turn=(math.pi/2, 0, 0))
round_prop(flash, 'Torch head', (0, 0, .10), .070, .052, .073, iron,
           turn=(math.pi/2, 0, 0))
round_prop(flash, 'Torch reflector', (0, 0, .139), .058, .058, .007, white_light,
           turn=(math.pi/2, 0, 0))
spot = light(cell, 'Traveling flashlight pool', 'SPOT', (.30, .85, 1.18),
             74, (1, .81, .53), size=.048, aim=(-.45, .037, .35))
spot.data.spot_size = math.radians(35)
spot.data.spot_blend = .52


# The rack has room below the front lip for the falling bar and the actor's arms.
box(vault, 'Vault floor', (0, -.057, .45), (5.6, .11, 5.8), concrete)
for x in (-2.56, 2.56):
    box(vault, 'Vault side wall', (x, 1.56, .25), (.16, 3.12, 5.44), iron)
for x, y, width, height in ((-1.54, 1.55, 2.08, 3.11), (1.64, 1.55, 1.84, 3.11),
                             (.10, 2.07, 1.27, 2.07)):
    box(vault, 'Vault rear cladding', (x, y, -.95), (width, height, .18), iron)
access_back = box(vault, 'Dark access opening', (.14, .53, -1.91), (1.27, 1.12, .13), black)
box(vault, 'Lower jamb', (.10, .064, -.91), (1.29, .13, .22), iron)
access_cover = box(vault, 'Removable access surround', (.10, .55, -.84), (1.17, .94, .11), iron, .006)
for x in (-.53, .73):
    box(vault, 'Access jamb', (x, .52, -.90), (.075, .98, .22), iron)
for x in (-2.09, -1.72, 1.38, 1.76, 2.13):
    for i in range(5):
        y = .52 + i*.39
        box(vault, 'Deposit door', (x, y, -.82), (.345, .335, .070), iron, .007)
        box(vault, 'Deposit pull', (x, y-.045, -.764), (.116, .027, .043), black, .007)
for x in (-.99, .74):
    for z in (-.34, .21):
        box(vault, 'Rack upright', (x, .68, z), (.067, 1.36, .067), iron)
for y in (.40, 1.19):
    box(vault, 'Bullion shelf', (-.125, y, -.074), (1.72, .065, .59), mint, .008)
    for x in (-.88, -.59, -.30, -.01, .28, .57):
        box(vault, 'Rack divider', (x, y+.047, -.11), (.028, .036, .36), iron, .004)
for i, x in enumerate((-.737, -.447, -.157, .133, .423)):
    if i in (1, 3):
        continue
    bar(vault, 'Lower bullion', x, .475, -.09)
    if i != 4:
        bar(vault, 'Upper bullion', x, 1.265, -.09)
bar(vault, 'Neighboring upper bar', .133, 1.260, -.076)
hero_bar = bar(vault, 'Missing gold', .423, 1.260, -.045)
for x in (-1.49, 1.55):
    box(vault, 'Fluorescent housing', (x, 2.77, -.26), (.25, .088, 1.05), iron)
    box(vault, 'Fluorescent diffuser', (x, 2.71, -.26), (.208, .044, .97), lamp_glass)
vault_key, vault_rim = layer_lights(vault, (1, .89, .68), (.54, .80, .93), key=430)
vault_lamp = light(vault, 'Pool over gold', 'AREA', (-.04, 2.65, .74), 131,
                   (1, .77, .42), size=.53, aim=(.1, .92, .1))
catch_rig = grp('Catch stick arms', (0, 0, 0), parent=vault)
catch_arms = [stick_arm(catch_rig, side + ' catch arm') for side in ('Left', 'Right')]


# Miniature geography used only after the catch.
earth = surface('Cut earth', '#49362c', '#967359', grain=(10, 16, 13), bump=.24)
box(section, 'City block slab', (0, .03, -.10), (5.68, .19, 1.92), concrete)
box(section, 'Exposed earth', (0, -.79, -.25), (5.68, 1.49, 1.56), earth)
for x, name, masonry_mat in ((-1.59, 'CELL BLOCK', brick), (1.61, 'BANK', bank_brick)):
    box(section, name+' building', (x, .77, -.38), (1.89, 1.35, 1.03), masonry_mat)
    for y in (.19, 1.39, 1.50):
        box(section, name+' trim', (x, y, -.31), (1.98, .083, 1.15), black)
    for dx in (-.55, 0, .55):
        box(section, name+' window', (x+dx, 1.01, .15), (.26, .42, .05), mint)
        box(section, name+' warm glass', (x+dx, 1.01, .18), (.17, .33, .045), lamp_glass)
    box(section, name+' plaque', (x, .52, .19), (1.13, .25, .07), black)
    typography(section, name+' name', name, (x, .52, .229), 1.05, .173, ivory)
for x in (-1.60, 1.60):
    box(section, 'Passage shaft silhouette', (x, -.35, .55), (.32, .73, .047), black)
box(section, 'Passage silhouette', (0, -.71, .55), (3.51, .27, .047), black)
route_lights = [ellipsoid(section, 'Small amber passage light', (x, -.71, .579),
                          (.044, .038, .018), lamp_glass)
                for x in (-1.35, -.9, -.45, 0, .45, .9, 1.35)]
layer_lights(section, (.95, .75, .59), (.51, .70, 1), key=425)
MOVING_OBJECTS = [release, flash, spot, hero_bar, catch_rig,
                  cell_key, cell_rim, cell_window, bank_letters, vault_key, vault_rim, vault_lamp]

court_arm = grp('Paper push stick arm', (0, 0, 0), parent=court)
court_reach = stick_arm(court_arm, 'Paper push')
pencil = grp('Clerk pencil', (.63, 1.11, .51), parent=vault)
rod(pencil, 'Yellow pencil shaft', (0, 0, -.066), (0, 0, .060), .009, gold)
rod(pencil, 'Pencil point', (0, 0, -.081), (0, 0, -.066), .006, black)
MOVING_OBJECTS += [court_arm, cup, pencil, access_cover, *route_lights]





expanded_sets = Path('Blender/sets_expanded.py')
exec(compile(expanded_sets.read_text(encoding='utf-8-sig'), str(expanded_sets), 'exec'))

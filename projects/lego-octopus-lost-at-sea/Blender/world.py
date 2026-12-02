from pathlib import Path
import random

assets = Path('Blender/props.py')
exec(compile(assets.read_text(encoding='utf-8'), str(assets), 'exec'))
performance = Path('Blender/performance.py')
exec(compile(performance.read_text(encoding='utf-8'), str(performance), 'exec'))

beach = grp('Portinfer shingle')
storm = grp('Tokio Express at sea')
under = grp('Below the Atlantic surface')
display = grp('Framed beach finds')
SETS = {'beach': beach, 'storm': storm, 'under': under, 'display': display}
SET_LIGHT = {'beach': ('#9db3bb', .46), 'storm': ('#253958', .26),
             'under': ('#174758', .41), 'display': ('#373336', .35)}

sand = surface('Pebble beach', '#4c5557', '#9c9684', scale=16, bump=.31, rough=.82)
stone_mats = [surface('Waterworn ' + name, low, high, scale=4.8, bump=.22, rough=rough)
              for name, low, high, rough in [
                  ('slate', '#293940', '#717d78', .43),
                  (' ochre granite', '#534948', '#9c8470', .55),
                  ('gray quartz', '#545951', '#c2b39d', .52),
                  ('dark green granite', '#283e41', '#778473', .44)]]
tide_mat = surface('Shore water', '#456c7c', '#7ea9a7', grain=(1.5, 1, 7), scale=.62, bump=.12,
                   rough=.23, metal=.12)
sea_mat = surface('Deep storm water', '#193652', '#517589', grain=(1, 1, 6), scale=.38, bump=.16,
                  rough=.24, metal=.18)
foam_mat = matte('Sea foam', '#c4e0d8', .66)
foam_glint = matte('Breaking foam', '#dce9df', .48)
cliff_mat = surface('Headland granite', '#3b5155', '#7b8476', grain=(2, 7, 1), scale=.9, bump=.21,
                    rough=.86, detail=3.8)
grass_mat = matte('Salt grass', '#839176', .88)
ship_hull = surface('Scarred hull paint', '#283c51', '#4b6270', grain=(2, 7, 5), scale=2.7, bump=.15,
                    rough=.56, metal=.36)
ship_red = surface('Oxide red hull', '#753f3c', '#ad6150', grain=(2, 12, 3), scale=2.2, bump=.16,
                   rough=.62, metal=.16)
deck_mat = surface('Deck plates', '#474d50', '#89877d', grain=(3, 14, 2), scale=4, bump=.25,
                   rough=.66, metal=.24)
steel = matte('Galvanized trim', '#9fa9a4', .40, .43)
ivory = matte('Ship ivory', '#ddd4b8', .54)
hatch = matte('Hatch shadow', '#25343b', .65)
window = mat_emit('#ffd88b', .88)
warning = matte('Deck hardware yellow', '#d9a74a', .49)
toy_rust = matte('Toy flower vermilion', '#ee7c4b', .31, coat=.48)
toy_yellow = matte('Toy plastic yellow', '#f2ca53', .33, coat=.46)
toy_green = matte('Toy plastic turquoise', '#4cafa0', .30, coat=.54)
toy_orange = matte('Toy vest orange', '#ec8757', .31, coat=.44)
toy_black = surface('Wet black molded plastic', '#202128', '#464651', scale=10, bump=.07,
                    rough=.28, object_space=True)
toy_black.node_tree.nodes.get('Principled BSDF').inputs['Coat Weight'].default_value = .46
toy_graphite = matte('Molded underside', '#343341', .31, coat=.32)
wood = surface('Display frame walnut', '#46312a', '#986e51', grain=(7, .44, 12), bump=.16, rough=.47)
linen = surface('Display mat linen', '#a89e83', '#d9cbb0', grain=(28, 24, 16), scale=5, bump=.32)
wall_mat = surface('Warm plaster', '#7e7562', '#c1ad85', grain=(7, 7, 9), scale=1.3, bump=.13)

# Keep the character's standing and crouching marks clear of foreground geometry.
solid(beach, 'Broad shingle floor', (0, -.106, .57), (14, .20, 9.4), sand, bevel=.026)
rng = random.Random(1397)
for i in range(255):
    x, z = rng.uniform(-6, 6), rng.uniform(-2.9, 4.2)
    if (-1.25 < x < .93 and -.22 < z < 1.20) or (.73 < x < 1.55 and -.45 < z < .92):
        continue
    radius = rng.uniform(.035, .20)
    rock(beach, 'Background shingle', (x, -.008, z), (radius, radius*rng.uniform(.43,.70), radius*.82),
         stone_mats[i % len(stone_mats)], i, rng.uniform(-math.pi, math.pi))
for x, y, z, width, height, deep in (
        (-6.9, .12, -3.58, 2.5, 1.7, 1.2), (-5.15, .20, -3.61, 2, 1.3, 1.0),
        (-3.98, .1, -3.88, 1.43, .91, .87), (-2.8, .02, -4.12, 1.0, .77, .55)):
    rock(beach, 'Guernsey granite headland', (x,y,z), (width,height,deep), cliff_mat, int(-x*10), .12)
for i in range(33):
    x = rng.uniform(-6.2,-1.6)
    z = rng.uniform(-2.9,-1.56)
    h = rng.uniform(.13,.56)
    for j in range(3):
        rod(beach,'Salt grass', (x-.019*j,0,z), (x+rng.uniform(-.22,.20),h*rng.uniform(.57,1),z+.02*j),
            rng.uniform(.009,.018), grass_mat, 5)

# Sloping, pale stones frame the hero pocket without occupying the actor's stance.
for i,(x,z,rx,ry,rz) in enumerate([
        (.62,.75,.16,.135,.15), (.66,.53,.14,.086,.14), (.52,.37,.135,.082,.15),
        (.38,.39,.10,.082,.11), (.20,.44,.09,.06,.088), (.33,.55,.099,.069,.083),
        (.58,.89,.10,.07,.084), (.53,1.02,.12,.06,.11), (.12,.96,.055,.038,.066),
        (.03,.88,.07,.045,.067), (.42,.69,.086,.107,.085), (.04,.52,.07,.051,.064),
        (-.17,1.02,.072,.043,.075), (.27,1.10,.075,.049,.070),
        (.08,1.19,.055,.032,.062), (.86,1.18,.17,.098,.18), (-.72,1.42,.18,.11,.16),
        (1.02,.82,.27,.14,.21), (-1.12,1.55,.22,.13,.17)]):
    rock(beach, 'Pocket shingle', (x,-.006,z), (rx,ry,rz), stone_mats[i%4], i+202, .17*i)

support = rock(beach, 'Flat landing stone', (.214,-.006,.705), (.150,.119,.164), stone_mats[2], 102, -.15)
rest_shelf = rock(beach, 'Raised slate, supporting the lost toy', (.291,.026,.682),
                  (.093,.109,.083),stone_mats[2],239,-.11)
rock(beach,'Support under upper pebble',(.368,-.006,.625),(.074,.082,.074),stone_mats[0],151,.33)
landed = Vector((.203,.112,.735))
buried = Vector((.288,.134,.687))
cover_rest = Vector((.357,.072,.638))
cover = rock(beach, 'Upper pebble that Adam shifts', cover_rest, (.063,.089,.070), stone_mats[1], 800, .36)
second_rest = Vector((.133,.079,.644))
second_pebble = rock(beach, 'Lower pebble that rolls away', second_rest, (.053,.060,.051), stone_mats[0], 801, -.49)
hero = octopus(beach, 'Adam’s small black octopus')

grip_rig = reaching_arm(beach)
grip_root, grip_spline, grip_palm = grip_rig
sleeve = next(child for child in grip_root.children if child.type=='CURVE')
sleeve.data.bevel_depth=.014
sleeve.data.materials[0]=matte('Rust orange rain jacket sleeve','#9e5b37',.61)
for point,radius in zip(grip_spline.bezier_points,(1.19,1,.67)):
    point.radius=radius
glove = matte('Graphite glove', '#393039', .48)
glove_light = matte('Glove seam', '#5c4b52', .48)
pinch = grp('Index and thumb', parent=beach)
ellipsoid(pinch, 'Index fingertip', (-.017,.006,.001), (.008,.013,.011), glove, turn=(0,0,.22))
ellipsoid(pinch, 'Thumb fingertip', (.015,.003,.002), (.008,.011,.012), glove, turn=(.17,0,-.40))
ellipsoid(pinch, 'Palm and knuckles', (-.025,.017,.018), (.020,.014,.020), glove)
molded_curve(pinch,'Glove index joins palm',
             [(-.025,.018,.018,1),(-.022,.012,.011,.95),(-.017,.006,.003,.88)],glove,.008)
molded_curve(pinch,'Glove thumb joins palm',
             [(-.023,.019,.022,1),(-.007,.023,.029,1),(.008,.020,.025,.94),
              (.016,.014,.016,.90),(.016,.004,.004,.82)],glove,.008)
ellipsoid(pinch, 'Wet glove edge', (-.022,.027,.017), (.012,.003,.012), glove_light)

find_data = {
    'flipper': ((-.15,-.001,.72), flipper(beach, 'First flipper picked up', toy_yellow)),
    'flower': ((-.13,-.004,.74), flower(beach, 'Small flower picked up')),
    'broom': ((-.14,-.005,.73), broom(beach, 'Small broom picked up')),
    'washed': ((1.03,.026,.21), flipper(beach, 'Flipper left by a wave', toy_yellow)),
    'litter': ((-.14,.006,.69), grp('Folded wrapper picked up', parent=beach)),
}
wrapper = find_data['litter'][1]
solid(wrapper, 'Wet scrap of paper', (0,0,0), (.11,.008,.064), ivory, bevel=.004, turn=(0,.35,.10))
solid(wrapper, 'Blue wrapper band', (.011,.005,0), (.033,.003,.054), toy_green, bevel=.002)
bag = grp('Adam’s litter bag on the shingle', (.24,0,.235), parent=beach)
bag_mat = surface('Waxed litter bag', '#3e645f', '#668778', grain=(9,14,9), scale=5, bump=.13, rough=.64)
ellipsoid(bag, 'Crumpled bag', (0,.145,0), (.135,.145,.098), bag_mat, resolution=(16,10))
round_prop(bag, 'Bag opening', (0,.272,0), .089,.084,.028,hatch)
for direction in (-1,1):
    rod(bag,'Bag handle', (direction*.062,.24,.02), (direction*.085,.337,-.014), .013, bag_mat)

coast_grid = water_mesh(beach, 'Coastal tide', (-10,10,-24,-2.2), 50, 32, tide_mat)
shore_foam = foam_strip(beach,'Thin foam runoff', foam_mat, 36)
wash_water=water_mesh(beach,'Surf to the flipper',(-11,11,-26,.62),85,82,tide_mat,depth_distribution=3)
wash_foam=foam_strip(beach,'Foam around the beached toy',foam_glint,58)
for i in range(160):
    x,z=rng.uniform(-4.0,4.0),rng.uniform(-2.52,2.40)
    if -1.12<x<1.65 and -.62<z<1.20:
        continue
    size=rng.uniform(.017,.057)
    rock(beach,'Small shingle gravel',(x,-.004,z),(size,size*.43,size*.81),stone_mats[i%4],500+i,.3*i)
for loc,power,tint,size,aim in [
        ((-3.1,5.5,3.5),650,(.91,.94,1),5,(0,0,0)),
        ((1.7,3.1,-2),510,(.63,.86,1),3,(.15,.37,.55)),
        ((.1,1.8,2.5),74,(1,.78,.58),1,(.25,.12,.71))]:
    light(beach,'Guernsey coastal light','AREA',loc,power,tint,size=size,aim=aim)

# The vessel rolls as one body, with separately moving cargo above its deck.
clouds=surface('Sky with horizontal storm layers','#25384f','#566482',
               grain=(.32,2.8,.78),scale=.84,bump=0,rough=.97)
cloud_shader=clouds.node_tree.nodes.get('Principled BSDF')
clouds.node_tree.links.new(cloud_shader.inputs['Base Color'].links[0].from_socket,
                          cloud_shader.inputs['Emission Color'])
cloud_shader.inputs['Emission Strength'].default_value = .64
solid(storm,'Far rain clouds', (0,10,-19), (112,44,.08),clouds,bevel=0)
ship = grp('Tokio Express hull pivot', parent=storm)
hull_sections = [
    (-5.7,.06,1.44), (-5.16,.72,1.20), (-4.37,1.33,1.06), (-2.4,1.52,1.04),
    (2.72,1.49,1.05), (4.30,1.33,1.19), (4.98,.77,1.30), (5.16,.55,1.26)]
ship_mesh(ship, hull_sections)
solid(ship, 'Fitted freight deck', (.06,1.075,0), (8.32,.13,2.55), deck_mat, bevel=.062)
for x in (-3.8,-3.3,-2.7,-2.05,-1.43,-.98,.52,1.12,1.72,2.3,2.84):
    solid(ship, 'Deck seam', (x,1.146,0), (.012,.006,2.34), hatch, bevel=.002)
for index, z in enumerate((-1.38,1.38)):
    spans = [(-4.4,4.05)] if index == 0 else [(-4.37,-1.64),(.86,4.05)]
    for start,end in spans:
        for x in [start+(end-start)*i/8 for i in range(9)]:
            rod(ship,'Guardrail stanchion',(x,1.10,z),(x,1.47,z),.019,steel)
        for height in (1.31,1.46):
            rod(ship,'Salt-stained guardrail',(start,height,z),(end,height,z),.017,steel)
for x in (-4.35,3.32,3.91):
    round_prop(ship, 'Deck bollard', (x,1.24,1.15), .063,.062,.20, warning)
solid(ship, 'Bridge base', (3.06,1.53,-.06), (1.51,.91,2.09), ivory, bevel=.046)
solid(ship, 'Navigation bridge', (3.02,2.12,-.06), (1.51,.42,2.36), ivory, bevel=.044)
solid(ship, 'Bridge dark window band', (3.02,2.14,1.131), (1.21,.196,.034), hatch, bevel=.014)
for i in range(5):
    solid(ship,'Lit bridge pane',(2.54+.24*i,2.15,1.148),(.165,.101,.013),window,bevel=.008)
solid(ship, 'Wheelhouse roof', (3.05,2.37,-.06), (1.65,.12,2.44), deck_mat, bevel=.028)
round_prop(ship,'Short exhaust stack',(3.5,2.71,-.49),.15,.19,.62,ship_red)
round_prop(ship,'Exhaust hood',(3.5,3.018,-.49),.173,.173,.078,hatch)
rod(ship,'Navigation mast',(2.63,2.39,.10),(2.63,3.70,.10),.036,steel)
rod(ship,'Radar arm',(2.15,3.41,.10),(3.01,3.41,.10),.037,ivory)
ellipsoid(ship,'Mast navigation lamp',(2.63,3.71,.10),(.045,.052,.045),window)
typography(ship,'Name on bow','TOKIO EXPRESS',(-3.55,.79,1.37),1.33,.131,ivory)
for loc in ((-3.96,1.40,1.17),(2.34,2.33,1.19),(3.66,1.75,1.21)):
    ellipsoid(ship,'Warm deck lamp',loc,(.069,.084,.052),mat_emit('#f5bc70',3.4))
for loc,power,tint,size,aim in [
        ((-3,7,4),1450,(.56,.73,1),7,(0,1,0)),
        ((1,4,-4),980,(.53,.78,1),4,(0,1.8,0)),
        ((2.6,3.8,4.2),440,(1,.71,.42),3,(0,1.6,0))]:
    light(storm,'Storm contrast','AREA',loc,power,tint,size=size,aim=aim)
copper = surface('Rust-orange container', '#a85d35', '#ce905a', grain=(3,15,11), scale=4, bump=.16,
                 rough=.50, metal=.36)
container_colors = [surface('Container paint '+name, low, high, grain=(3,14,11), scale=4,
                            bump=.13, rough=.61, metal=.22)
                    for name,low,high in [('red','#773c40','#a75e55'),
                                           ('green','#41675e','#739582'),
                                           ('blue','#354d67','#698292'),
                                           ('gold','#825c44','#b19063')]]
for col,x in enumerate((-2.63,-.45,1.49)):
    for row,z in enumerate((-.68,.62)):
        container(ship,'Freight on deck',(x,1.49,z),container_colors[(col+row)%4])
        if row == 0 or x == 1.49:
            container(ship,'Fixed top freight',(x,2.17,z),container_colors[(col+row+1)%4])
hero_container = container(ship,'Copper LEGO container',(-.45,2.17,.62),copper, hero=True)
second_container = container(ship,'Neighboring sliding freight',(-2.63,2.17,.62),container_colors[2])
ship_grid = water_mesh(storm, 'Open Atlantic', (-20,20,-16,19), 75, 58, sea_mat)
storm_foam = foam_strip(storm,'Long breaking crest',foam_glint,65)
far_foam = foam_strip(storm,'Broken foam past the hull',foam_mat,51)
spray = []
for i in range(116):
    radius=rng.uniform(.006,.019)
    angle=rng.uniform(0,math.tau)
    spread=rng.uniform(.22,2.40)
    velocity=(spread*math.cos(angle),rng.uniform(.48,3.04),spread*math.sin(angle))
    drop=ellipsoid(storm,'Water thrown up at the impact',(0,0,0),(radius,radius*2.46,radius),foam_glint,
                   resolution=(8,5))
    spray.append((drop,velocity,rng.uniform(0,.24)))

# Underwater coverage takes place at toy scale. Far pieces give every shot parallax.
under_back = surface('Deep Atlantic haze', '#174451', '#297782', grain=(4, 1, 3), scale=.72,
                     bump=.03, rough=.82)
solid(under,'Deep blue distant water',(0,.82,-3.8),(11,7,.12),under_back,bevel=.0)
for i in range(6):
    x=-3.8+i*1.62
    rock(under,'Soft seabed in the distance',(x,-1.2,-2.15+.13*(i%3)),(1.35,.36,.57),under_back,i+30,.3)
solid(under,'Atlantic seabed', (0,-1.24,-.7), (10,.10,8), under_back, bevel=.02)
under_box=container(under,'Same copper container below water',(-1.0,1.7,-1.5),copper,hero=True,opened=True)
under_box.scale=(1.38,1.38,1.38)
under_props = {
    'flipper': flipper(under,'Yellow flipper in water',toy_yellow),
    'vest': vest(under,'Orange life jacket in water'),
    'octopus': octopus(under,'Black toy silhouetted against water'),
}
particles=[]
for i in range(46):
    size=rng.uniform(.008,.035)
    coord=(rng.uniform(-2.6,2.6),rng.uniform(-.72,2.77),rng.uniform(-2,1.22))
    particle=ellipsoid(under,'Floating air bubble',coord,(size,size*.97,size),matte('Clear small bubbles','#95c6c2',.24,coat=.32),
                        resolution=(8,5))
    particles.append((particle,coord,rng.uniform(.18,.49)))
drifting_toys=[]
for i in range(16):
    x,y,z=rng.uniform(-2.4,2.4),rng.uniform(-.5,2.38),rng.uniform(-2.1,-.11)
    ob=flipper(under,'Distant cargo piece', [toy_green,toy_yellow,toy_orange][i%3]) if i%3 else vest(under,'Distant vest')
    drift=rng.uniform(.10,.25)
    ob.scale=(3.2,)*3
    drifting_toys.append((ob, (x,y,z),drift))
for loc,power,tint,size,aim in [
        ((-1.3,4.2,1.3),530,(.58,.87,1),2,(0,0,0)),
        ((1.2,3,-1.2),790,(.35,.82,.94),3,(0,.7,.2)),
        ((.8,.2,2.6),140,(.82,.93,.89),1.6,(0,.8,0))]:
    light(under,'Shifting light from surface','AREA',loc,power,tint,size=size,aim=aim)

# The wall is a visual reconstruction of the display Adam told reporters he would make.
solid(display, 'Plaster wall', (0,1.66,-.20), (5,3.5,.18), wall_mat, bevel=.008)
solid(display, 'Dado below display', (0,.80,-.07), (5,.080,.09), wood, bevel=.011)
shown=grp('Walnut shadowbox', (0,1.40,.027), parent=display)
solid(shown,'Display backing',(0,0,0),(.72,.86,.045),wood,bevel=.031)
solid(shown,'Linen behind toy finds',(0,0,.028),(.62,.76,.012),linen,bevel=.010)
for side in (-1,1):
    solid(shown,'Walnut side rail',(side*.345,0,.064),(.069,.86,.079),wood,bevel=.014)
    solid(shown,'Walnut mitered top and bottom',(0,side*.399,.064),(.65,.071,.079),wood,bevel=.012)
    solid(shown,'Gold inner edge',(side*.303,0,.081),(.007,.744,.012),matte('Aged gilt','#b79b64',.43,.39),bevel=.002)
for design,loc in ((octopus(shown,'Octopus mounted in frame'),(0,.151,.044)),
                   (flipper(shown,'Yellow flipper mounted in frame',toy_yellow),(-.177,-.037,.052)),
                   (flower(shown,'Flower mounted in frame'),(.172,-.037,.052)),
                   (broom(shown,'Broom mounted in frame'),(.006,-.177,.049))):
    design.location=loc
    design.rotation_euler.x=math.pi/2
    design.scale=(2.04,)*3
typography(shown,'Small collection card','PORTINFER  /  2026',(0,-.284,.040),.34,.031,wood)
practical_lantern(display,(-.75,1.88,.22),tint='#ffd098',power=39,scale=.8)
light(display,'From a nearby window','AREA', (1.3,2.32,1.6),140,(1,.81,.59),size=1.22,aim=(0,1.5,.10))
light(display,'Soft wall spill','AREA',(-.8,2.14,1.2),63,(.74,.83,1),size=1.7,aim=(0,1.4,.10))
practical_glow(strength=.16)

MOVING_OBJECTS = [cover, second_pebble, hero, grip_root, pinch, coast_grid, shore_foam,
                  ship, ship_grid, storm_foam, far_foam, under_box, shown, support, rest_shelf, wash_water,
                  wash_foam, *(drop for drop, _, _ in spray), *under_props.values(),
                  *(item[1] for item in find_data.values()), *(item[0] for item in particles),
                  *(item[0] for item in drifting_toys)]

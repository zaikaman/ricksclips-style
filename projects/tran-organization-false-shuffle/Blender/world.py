"""Original casino and tabletop assets for the Tran Organization reenactment."""
from math import cos, pi, radians, sin
from pathlib import Path


ASSETS = Path('Blender').resolve()
exec(compile((ASSETS / 'card_shoe.py').read_text(encoding='utf-8-sig'),
             str(ASSETS / 'card_shoe.py'), 'exec'))

SETS = {}
SET_LIGHT = {}
MOVING_OBJECTS = []
FELT_Y = .94
SHOE_X = .052
SHOE_Z = .504
HEADING = radians(-12)
CARD_ART = ASSETS / 'card-art'
SANS = 'C:/Windows/Fonts/arialbd.ttf'
SERIF = 'C:/Windows/Fonts/georgiab.ttf'
oak = surface('Dark lacquered walnut', '#352019', '#75442f', grain=(.4, 15, 16),
              rough=.38, bump=.14)
felt = surface('Green wool gaming baize', '#173932', '#2e6652', grain=(13, 13, 13),
               scale=12.0, rough=.91, bump=.10)
wood_floor = surface('Wine-stained floorboards', '#271c22', '#514047', grain=(13,.4,16),
                    rough=.54, bump=.13)
velvet = surface('Oxblood acoustic panels', '#301c29', '#72384a', grain=(16,21,.47),
                 rough=.83, bump=.12)
plaster = surface('Coal-tinted plaster', '#201d22', '#42353f', rough=.76, bump=.10)
leather = matte('Leather rail', '#372229', .46, 0, .18)
gold = matte('Burnished brass', '#c69a5c', .37, .68)
chalk = matte('Faded table lettering', '#c5ab71', .85)
ivory = matte('Aged ivory', '#eadbc0', .69)
red = matte('Red clay chips', '#a44947', .51)
blue = matte('Blue clay chips', '#366670', .58)
clay_black = matte('Charcoal clay chips', '#31292e', .65)
dark = matte('Soft charcoal', '#262124', .63)
warm_line = mat_emit('#ffc281', 2.3)
soft_blue = mat_emit('#9bd4d7', 1.2)


def set_room(key, sky, level):
    set_root = grp(key)
    SETS[key] = set_root
    SET_LIGHT[key] = (sky, level)
    return set_root


def sign(parent, label, value, position, width, size, material=chalk, font=SANS,
         turn=(0, 0, 0)):
    return typography(parent, label, value, position, width, size, material,
                      font=font, turn=turn)


def table_oval(parent, name, height, depth, radii, material):
    bm = bmesh.new()
    lower, upper = [], []
    for i in range(80):
        angle = 2*pi*i/80
        x, z = radii[0]*cos(angle), .62 + radii[1]*sin(angle)
        lower.append(bm.verts.new((x, height-depth, z)))
        upper.append(bm.verts.new((x, height, z)))
    bm.faces.new(lower)
    bm.faces.new(list(reversed(upper)))
    for i in range(80):
        j = (i+1) % 80
        bm.faces.new((lower[i], lower[j], upper[j], upper[i]))
    bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
    return obj(name, bm, material, parent=parent, ink=0)


def table_outline(parent, name, rx, rz, y, material):
    path = bpy.data.curves.new(name, 'CURVE')
    path.dimensions = '3D'
    path.bevel_depth = .0016
    path.bevel_resolution = 2
    poly = path.splines.new('POLY')
    poly.points.add(79)
    poly.use_cyclic_u = True
    for i, point in enumerate(poly.points):
        angle = 2*pi*i/80
        point.co = (rx*cos(angle), y, .62 + rz*sin(angle), 1)
    rim = bpy.data.objects.new(name, path)
    S.collection.objects.link(rim)
    rim.parent = parent
    path.materials.append(material)
    return rim


def chip(parent, name, position, color):
    disk = grp(name, position, parent=parent)
    round_prop(disk, 'Clay body', (0, .00175, 0), .020, .020, .0035, color, segments=40)
    round_prop(disk, 'Printed center', (0, .00357, 0), .012, .012, .00016, ivory, segments=32)
    for i in range(8):
        angle = i*pi/4
        solid(disk, 'Pale inlaid stripe', (.0188*sin(angle), .002, .0188*cos(angle)),
              (.0041, .0037, .0021), ivory, bevel=.00055, turn=(0, angle, 0))
    return disk


def stack(parent, name, position, colors):
    assembly = grp(name, position, parent=parent)
    for i, color in enumerate(colors):
        item = chip(assembly, 'Casino chip', (0, i*.00375, 0), color)
        item.rotation_euler.y = i*.22
    return assembly


def casino_interior(parent):
    solid(parent, 'Casino floor', (0,-.055,1.04), (7.8,.11,5.0), wood_floor, bevel=.01)
    solid(parent, 'Back wall', (0,1.83,-1.08), (7.8,3.66,.14), plaster)
    for i in range(-5,6):
        x = i*.70
        solid(parent, 'Upholstered wall panel', (x,1.57,-.983), (.663,2.75,.092), velvet,
              bevel=.028)
        solid(parent, 'Brass divider', (x+.347,1.64,-.924), (.014,2.85,.018), gold,
              bevel=.004)
    solid(parent, 'Black walnut rail', (0,.84,-.877), (8,.081,.11), oak)
    for x in (-1.82, 0, 1.82):
        solid(parent, 'Art Deco wall sconce', (x,1.99,-.859), (.112,.35,.065), gold)
        solid(parent, 'Lighting blade', (x,2.014,-.810), (.028,.21,.051), warm_line,
              bevel=.008)
        light(parent,'Warm sconce spill','POINT',(x,2.01,-.71),22,(1,.54,.27),size=.16)
    for x in (-1.63,1.65):
        round_prop(parent,'Brass rope post',(x,.49,-.27),.024,.024,.91,gold)
        round_prop(parent,'Post foot',(x,.021,-.27),.104,.12,.041,dark)
        ellipsoid(parent,'Finial',(x,.957,-.27),(.045,.046,.045),gold)
    solid(parent, 'VIP sign frame', (-1.20,2.56,-.87), (1.03,.30,.055), gold, bevel=.025)
    solid(parent, 'VIP sign backing', (-1.20,2.56,-.836), (.99,.258,.029), dark, bevel=.014)
    sign(parent,'Casino room','TABLE GAMES',(-1.20,2.58,-.817),.86,.102,warm_line,SERIF)
    light(parent,'Amber table key','AREA',(-.98,2.77,1.25),265,(1,.71,.41),
          size=1.45,aim=(.06,.94,.57))
    light(parent,'Soft player fill','AREA',(1.8,2.05,2.20),102,(.57,.75,1),
          size=2.15,aim=(0,1.02,.58))
    light(parent,'Wall bounce','AREA',(-.56,2.75,-.29),98,(1,.47,.31),
          size=2.25,aim=(0,1.81,-.91),shadow=False)


def gaming_table(parent):
    for x in (-.59,.59):
        solid(parent,'Table pedestal',(x,.423,.64),(.25,.846,.42),oak,bevel=.038)
        solid(parent,'Brass pedestal foot',(x,.056,.64),(.43,.112,.64),gold,bevel=.021)
    table_oval(parent,'Wooden table body',.912,.145,(1.28,.667),oak)
    table_oval(parent,'Leather-capped rail',.935,.041,(1.32,.69),leather)
    table_oval(parent,'Level felt',FELT_Y,.006,(1.245,.615),felt)
    table_outline(parent,'Boundary stitching',1.098,.529,FELT_Y+.0017,chalk)
    for x in (-.58,0,.58):
        for i in range(32):
            angle = i*pi/16
            round_prop(parent, 'Table betting ring stitch',
                       (x+.103*cos(angle),FELT_Y+.0003,.919+.053*sin(angle)),
                       .0013,.0013,.0006,chalk,segments=8)
    sign(parent,'Table game lettering','BLACKJACK',(0,FELT_Y+.0007,.776),
         .40,.044,chalk,SERIF,turn=(-pi/2,0,0))


casino = set_room('casino','#29202a',.31)
casino_interior(casino)
gaming_table(casino)
shoe, old_lead = manual_shoe(casino,(SHOE_X,FELT_Y,SHOE_Z))
old_lead.hide_render = False
shoe.rotation_euler.y = 0
house_chips = [stack(casino,'House rack',(.49+i*.048,FELT_Y,.30),color*count)
               for i,(color,count) in enumerate([([red],6),([blue],8),([clay_black],7)])]
bet_stack = stack(casino,'Crew wager',(.754,FELT_Y,1.07), [blue,red,red,red,blue,red])
MOVING_OBJECTS.append(bet_stack)
bet_arm = reaching_arm(casino)
MOVING_OBJECTS.append(bet_arm[0])

# Load the same production card art for the overhead, shoe and payoff inserts.
exec(compile((ASSETS / 'deal.py').read_text(encoding='utf-8-sig'),
             str(ASSETS / 'deal.py'), 'exec'))


exec(compile((ASSETS / 'secondary.py').read_text(encoding='utf-8-sig'),
             str(ASSETS / 'secondary.py'), 'exec'))

exec(compile((ASSETS / 'performance.py').read_text(encoding='utf-8-sig'),
             str(ASSETS / 'performance.py'), 'exec'))

# Blender scene in Y-up meters. +Z faces the camera.
from pathlib import Path

performance = Path('Blender/performance.py')
exec(compile(performance.read_text(encoding='utf-8-sig'), str(performance), 'exec'))
room=grp('Calibration workspace')
SETS={'workspace':room}
SET_LIGHT={'workspace':('#73828c',.35)}

oak=surface('Oak', '#593823', '#a1764e', grain=(.43,13,14), bump=.16)
floor=surface('Worn floor', '#443124', '#8a714f', grain=(16,.34,13), bump=.16)
brick=masonry('Warm brick', '#735545', '#a87a59', '#514742')
teal=surface('Teal cabinetry', '#294d4d', '#619283', grain=(12,14,.56), bump=.12)
metal=surface('Brushed metal', '#50595e', '#b2b8b8', grain=(.43,25,22), rough=.27, metal=.72)
brass=matte('Brass', '#ba8841', .32, .63)
ivory=matte('Ivory', '#e1cbb1', .43)
steel=matte('Dark steel', '#34363b', .40, .50)

solid(room,'Brick wall',(0,1.56,-.95),(6.0,3.12,.13),brick)
for i in range(25):
    solid(room,'Floor plank',((i-12)*.235,-.053,1.48),(.231,.104,5.40),floor,bevel=.008)
solid(room,'Dado rail',(0,1.05,-.83),(6.0,.078,.11),oak)
for i in range(18):
    solid(room,'Wainscot',((i-8.5)*.33,.49,-.86),(.325,.97,.068),teal,bevel=.007)
side=grp('Four-pane window',(-.83,1.95,-.82),parent=room)
solid(side,'Cool window glass',(0,0,0),(1.30,1.03,.053),mat_emit('#6c91ad',.72))
for x in (-.65,0,.65):
    solid(side,'Window mullion',(x,0,.05),(.055,1.07,.093),ivory)
for y in (-.52,0,.52):
    solid(side,'Sash rail',(0,y,.05),(1.36,.056,.094),ivory)
solid(side,'Window sill',(0,-.56,.11),(1.47,.073,.22),oak)

for x in (-1,1):
    for z in (-1,1):
        solid(room,'Desk leg',(x*.61,.42,.87+z*.33),(.086,.84,.09),oak)
solid(room,'Desk apron',(0,.77,1.20),(1.43,.14,.084),oak)
desk_top=.86+.081/2
for i in range(5):
    solid(room,'Desk plank',(0,.86,.50+.18*i),(1.52,.081,.177),oak)
for i in range(5):
    solid(room,'Cabinet rail',(1.26,1.08+i*.16,-.67),(.89,.043,.12),oak)
    c=ivory if i%2 else teal
    solid(room,'Tool case',(1.15,1.14+i*.16,-.65),(.30,.098,.115),c)

dial=grp('Meter pivot',(.38,desk_top,1.11),parent=room)
base=solid(dial,'Meter case',(0,.081,0),(.434,.162,.31),metal,bevel=.039)
round_prop(dial,'Gauge bezel',(0,.1,.163),.073,.078,.035,steel,turn=(math.pi/2,0,0))
round_prop(dial,'Ivory dial face',(0,.1,.186),.063,.063,.013,ivory,turn=(math.pi/2,0,0))
needle=solid(dial,'Gauge needle',(0,.1,.195),(.09,.012,.008),brass,bevel=.003)
knob=round_prop(dial,'Knob',(.14,.085,.178),.031,.031,.052,steel,turn=(math.pi/2,0,0))

rod(room,'Practical lamp arm',(-.66,.90,.69),(-.58,1.78,.67),.026,brass)
round_prop(room,'Lamp shade',(-.57,1.78,.70),.057,.167,.142,teal)
ellipsoid(room,'Lamp diffuser',(-.57,1.707,.70),(.111,.014,.110),mat_emit('#ffad62',4.2))
light(room,'Desk pool','POINT',(-.57,1.66,.70),46,(1,.57,.30),size=.16)
light(room,'Warm key','AREA',(-2.0,3.5,3.1),520,(1,.76,.54),size=2.2,aim=(0,1,.79))
light(room,'Cool window fill','AREA',(-.82,2.58,-.60),280,(.47,.64,1),size=1.45,aim=(.15,1,1.0))
light(room,'Front bounce','AREA',(1.7,2.8,3.1),90,(1,.82,.67),size=3.2,aim=(0,1,1),shadow=False)

MOVING_OBJECTS=[needle]

# Funeral home. The lid and its handle share a pivot along the far rim.
funeral_home = grp('Funeral home')
SETS['funeral_home'] = funeral_home
SET_LIGHT['funeral_home'] = ('#7b939b', .30)

plaster = surface('Funeral home plaster', '#526264', '#85908b', bump=.08)
terrazzo = surface('Funeral home terrazzo', '#424948', '#87918b', scale=12, bump=.13)
walnut = surface('Coffin walnut', '#301f1c', '#80503b', grain=(.38, 15, 16), bump=.14)
lining = surface('Coffin lining', '#9c8e79', '#ede2c6', scale=8, bump=.13)

solid(funeral_home, 'Floor', (0, -.08, 1.40), (6.4, .16, 5.40), terrazzo)
solid(funeral_home, 'Preparation room wall', (0, 1.56, -1.16), (6.4, 3.12, .16), plaster)
solid(funeral_home, 'Side wall', (3.14, 1.56, 1.44), (.13, 3.12, 5.14), plaster)
solid(funeral_home, 'Baseboard', (0, .09, -1.06), (6.4, .18, .07), teal)
solid(funeral_home, 'Supply cabinet', (-1.95, .68, -.76), (.91, 1.36, .48), teal)
for y in (.31, .69, 1.08):
    solid(funeral_home, 'Cabinet drawer', (-1.95, y, -.501), (.84, .34, .055), teal)
    solid(funeral_home, 'Drawer pull', (-1.95, y, -.457), (.21, .035, .047), brass)

transom = grp('Frosted transom', (1.43, 2.40, -1.061), parent=funeral_home)
solid(transom, 'Dawn glass', (0, 0, 0), (1.62, .46, .06), mat_emit('#9bbbd2', .82))
for x in (-.81, -.27, .27, .81):
    solid(transom, 'Vertical muntin', (x, 0, .025), (.046, .49, .07), steel)
for y in (-.23, .23):
    solid(transom, 'Transom rail', (0, y, .025), (1.69, .044, .07), steel)

coffin = grp('Coffin and bier', (0, 0, .70), parent=funeral_home)
for x in (-.84, .84):
    for z in (-.29, .29):
        solid(coffin, 'Bier leg', (x, .39, z), (.055, .78, .055), steel)
    solid(coffin, 'Bier crossbar', (x, .76, 0), (.11, .075, .66), steel)
solid(coffin, 'Coffin base', (0, .8175, 0), (2.10, .07, .72), walnut)
solid(coffin, 'Lining floor', (0, .88, 0), (1.95, .055, .57), lining)
for z in (-.33, .33):
    solid(coffin, 'Long coffin wall', (0, 1.01, z), (2.10, .315, .06), walnut)
for x in (-1.02, 1.02):
    solid(coffin, 'Coffin end wall', (x, 1.01, 0), (.06, .315, .60), walnut)
solid(coffin, 'Head cushion', (-.65, .946, 0), (.48, .10, .55), lining, bevel=.043)

coffin_lid = grp('Coffin hinge pivot', (0, 1.174, -.36), parent=coffin)
solid(coffin_lid, 'Coffin lid', (0, .038, .36), (2.14, .076, .72), walnut, bevel=.016)
solid(coffin_lid, 'Raised lid panel', (0, .085, .36), (1.99, .031, .57), walnut)
for x in (-.19, .19):
    solid(coffin_lid, 'Handle mount', (x, .039, .74), (.045, .041, .063), brass)
coffin_lid_handle = rod(coffin_lid, 'Brass lid handle', (-.19, .039, .783),
                        (.19, .039, .783), .015, brass)
coffin_catch = grp('Catch pivot', (.56, 1.13, .387), parent=coffin)
solid(coffin_catch, 'Catch plate', (0, 0, 0), (.10, .081, .023), brass)
solid(coffin_lid, 'Lid strike', (.56, .025, .724), (.10, .036, .014), brass)
for x in (-.65, .65):
    rod(coffin, 'Hinge pin', (x - .08, 1.174, -.36), (x + .08, 1.174, -.36), .022, brass)

solid(funeral_home, 'Overhead fixture', (-.60, 2.88, .41), (.78, .093, .25), steel)
solid(funeral_home, 'Overhead diffuser', (-.60, 2.823, .41), (.70, .029, .20),
      mat_emit('#ffd5a5', 3.0))
light(funeral_home, 'Overhead pool', 'AREA', (-.60, 2.78, .41), 175, (1, .69, .42),
      size=.72, aim=(-.36, 0, .70))
light(funeral_home, 'Dawn rim', 'AREA', (1.44, 2.37, -.99), 245, (.50, .71, 1),
      size=1.40, aim=(0, .95, .80))
light(funeral_home, 'Soft front fill', 'AREA', (0, 2.35, 3.2), 95, (.76, .88, 1),
      size=2.0, aim=(0, 1.05, .70), shadow=False)

undertaker_arm = stick_arm(funeral_home, 'Undertaker lifting arm')
MOVING_OBJECTS.extend((coffin_lid, coffin_catch, undertaker_arm[0]))

paper = matte('Cream laid paper', '#eee2c5', .77)
ink = matte('Lettering ink', '#213036', .63)
cream_text = matte('Porcelain lettering', '#f4edda', .65)
blue = matte('Railway blue', '#234652', .37)
red = matte('Signal red', '#ae3f38', .43)
yellow = matte('Ochre enamel', '#e3a737', .43)
mint = matte('Celadon enamel', '#77968a', .36)
linen = surface('Woven bed linen', '#647e77', '#a6b8a1', scale=12, bump=.13)
oak_floor = surface('Herringbone oak', '#6e4e38', '#b3875e', grain=(16,.35,10), bump=.16)
night_fill = matte('Midnight nursery blue', '#2c4057', .76)


def interior(key, name, wall_color, flooring, *, trim=teal, cool=.36, tint=(1,.76,.54)):
    room = grp(name)
    SETS[key] = room
    SET_LIGHT[key] = (wall_color, cool)
    paint = surface(name + ' wall finish', wall_color, '#a8ada0', scale=4, bump=.075)
    solid(room, 'Floor', (0,-.062,1.33), (5.9,.124,5.4), flooring)
    solid(room, 'Back wall', (0,1.65,-1.16), (5.90,3.3,.16), paint)
    solid(room, 'Right return', (2.88,1.65,1.35), (.125,3.3,5.0), paint)
    solid(room, 'Base trim', (0,.087,-1.056), (5.8,.17,.07), trim)
    solid(room, 'Ceiling light housing', (-.66,2.90,.30), (.82,.09,.30), steel)
    solid(room, 'Ceiling light panel', (-.66,2.841,.30), (.74,.035,.24), mat_emit('#ffe8c4',2.2))
    light(room, 'Ceiling practical', 'AREA', (-.65,2.77,.30), 220, tint, size=.95, aim=(-.10,.6,.85))
    light(room, 'Soft front bounce', 'AREA', (1.65,2.40,3.28), 145, (.71,.84,1),
          size=2.15, aim=(0,.80,.65), shadow=False)
    return room


def sign(parent, title, location, width, height, *, paint=blue, lettering=cream_text):
    solid(parent, title + ' plaque', location, (width,height,.043), paint)
    x,y,z = location
    typography(parent, title, title, (x,y,z+.026), width-.073, height*.43, lettering)


def window(parent, name, location, width, height, color):
    unit = grp(name, location, parent=parent)
    solid(unit, name + ' light', (0,0,0), (width,height,.047), mat_emit(color, .66))
    for x in (-width/2,0,width/2):
        solid(unit, 'Mullion', (x,0,.032), (.048,height+.04,.083), ivory)
    for y in (-height/2,height/2):
        solid(unit, 'Window frame', (0,y,.032), (width+.06,.053,.083), ivory)
    solid(unit, 'Deep sill', (0,-height/2-.041,.092), (width+.14,.071,.19), oak)
    return unit


def table(parent, name, location, width, depth, top, *, height=.80):
    unit = grp(name, location, parent=parent)
    solid(unit, name + ' top', (0,height-.047,0), (width,.094,depth), top, bevel=.026)
    for x in (-width*.40,width*.40):
        for z in (-depth*.35,depth*.35):
            solid(unit, name + ' leg', (x,height*.47,z), (.065,height*.94,.065), steel)
    return unit


# Recovery ward and corridor.
ward = interior('ward', 'Recovery ward', '#58848a', terrazzo, tint=(.86,.94,1))
ward_arms = (stick_arm(ward, 'Left aide supporting arm'), stick_arm(ward, 'Right aide supporting arm'))
window(ward, 'Ward window', (-.72,2.04,-1.047), 1.66, 1.18, '#98b9c8')
sign(ward, 'RECOVERY', (.93,2.10,-1.056), .95, .24)
for x in (-2.3,-1.98,1.69,2.01,2.33):
    solid(ward, 'Privacy curtain fold', (x,1.48,-.76), (.34,2.5,.13), linen, bevel=.06)
bed = grp('Hospital bed', (-.43,0,.53), parent=ward)
solid(bed, 'Bed chassis', (0,.62,0), (1.77,.079,.70), steel)
solid(bed, 'Mattress', (0,.71,0), (1.72,.205,.68), ivory, bevel=.065)
solid(bed, 'Fitted blanket', (.16,.817,.015), (1.31,.095,.69), linen, bevel=.042)
solid(bed, 'Pillow', (-.60,.854,0), (.42,.115,.56), paper, bevel=.055)
for x in (-.81,.81):
    solid(bed, 'Bed end', (x,.77,0), (.066,.65,.72), mint, bevel=.045)
    for z in (-.255,.255):
        rod(bed, 'Caster post', (x,.13,z), (x,.62,z), .035, metal)
        round_prop(bed, 'Bed caster', (x,.089,z), .087,.087,.057, steel, turn=(math.pi/2,0,0))
monitor = grp('Ward monitor', (-1.35,1.10,.17), parent=ward)
rod(monitor, 'Monitor stand', (0,-1.08,0), (0,.3,0), .037, metal)
solid(monitor, 'Monitor cabinet', (0,.37,0), (.52,.36,.115), blue, bevel=.028)
solid(monitor, 'Monitor screen', (0,.394,.061), (.435,.275,.011), mat_emit('#233c3a', .8))
for (x1,y1),(x2,y2) in zip([(-.19,0),(-.077,0),(-.026,.073),(0,-.060),(.041,0)],
                          [(-.077,0),(-.026,.073),(0,-.060),(.041,0),(.182,0)]):
    rod(monitor, 'Pulse trace', (x1,.39+y1,.070), (x2,.39+y2,.070), .006, mat_emit('#95ffd2',2.8))
tray = table(ward, 'Intake tray', (.83,0,1.13), .64,.43,metal, height=.83)
solid(tray, 'Admission card', (0,.843,0), (.41,.025,.23), paper)
typography(tray, 'First birthday record', 'DATE OF BIRTH', (0,.859,.027), .35,.038, ink, turn=(-math.pi/2,0,0))
typography(tray, 'Today stamped', 'TODAY', (0,.859,-.054), .21,.062, red, turn=(-math.pi/2,0,0))
stamp = grp('Intake stamp', (0,.96,0), parent=tray)
solid(stamp, 'Stamp foot', (0,.016,0), (.24,.035,.087), steel)
ellipsoid(stamp, 'Stamp grip', (0,.107,0), (.062,.065,.057), walnut)
rod(stamp, 'Stamp stem', (0,.015,0), (0,.106,0), .028, walnut)
cupcake = grp('Birthday cupcake', (-.205,.841,.092), parent=tray)
round_prop(cupcake, 'Fluted paper cup', (0,.039,0), .082,.059,.078, red, segments=16)
ellipsoid(cupcake, 'Cake frosting', (0,.09,0), (.090,.055,.088), ivory)
for z in (-.049,.02,.058):
    ellipsoid(cupcake, 'Sprinkle', (.035,.127,z), (.020,.011,.012), red)
rod(cupcake, 'Single candle', (0,.13,0), (0,.224,0), .013, yellow)
flame = ellipsoid(cupcake, 'Candle flame', (0,.244,0), (.016,.023,.014), mat_emit('#ffba59', 5.0))

corridor = interior('corridor', 'Hospital corridor', '#6e8c91', terrazzo, tint=(.87,.95,1))
for x in (-1.84,-.15,1.54):
    solid(corridor, 'Door jamb', (x,1.11,-1.029), (1.08,2.22,.13), steel)
    solid(corridor, 'Ward door', (x,1.07,-.952), (.95,2.14,.088), mint)
    solid(corridor, 'Door glass', (x-.07,1.59,-.902), (.37,.48,.026), mat_emit('#90afb3',.57))
    solid(corridor, 'Door handle', (x+.31,1.01,-.868), (.13,.032,.069), brass)
sign(corridor, 'PHYSIOTHERAPY', (-.17,2.44,-1.047), 1.25,.21)
solid(corridor, 'Handrail', (0,.90,-.824), (5.38,.061,.10), walnut)
chair = grp('Wheelchair', (0,0,.83), parent=corridor)
solid(chair, 'Seat', (0,.48,0), (.49,.085,.43), steel, bevel=.035)
solid(chair, 'Backrest', (-.20,.66,0), (.067,.41,.43), blue, bevel=.030)
for z in (-.235,.235):
    rod(chair, 'Arm rest post', (.17,.48,z), (.17,.66,z), .020, metal)
    rod(chair, 'Arm rest', (-.16,.66,z), (.19,.66,z), .027, steel)
    rod(chair, 'Back tube', (-.24,.27,z), (-.25,.92,z), .026, metal)
    rod(chair, 'Push handle', (-.44,.92,z), (-.23,.92,z), .032, steel)
    rod(chair, 'Foot rest stem', (.15,.47,z), (.31,.218,z), .018, metal)
    solid(chair, 'Foot plate', (.28,.223,z), (.208,.03,.16), steel)
chair_wheels = []
for side in (-1,1):
    z = side*.268
    wheel = grp('Wheelchair drive wheel', (-.13,.288,z), parent=chair)
    chair_wheels.append(wheel)
    round_prop(wheel, 'Black tire', (0,0,0), .288,.288,.070, steel, turn=(math.pi/2,0,0))
    round_prop(wheel, 'Wheel hub', (0,0,side*.039), .059,.059,.024, metal, turn=(math.pi/2,0,0))
    for spoke in range(8):
        theta = spoke*math.tau/8
        rod(wheel, 'Wheel spoke', (0,0,side*.038), (.234*math.cos(theta),.234*math.sin(theta),side*.038), .008, metal)
    round_prop(chair, 'Front caster', (.255,.092,z), .091,.091,.055, steel, turn=(math.pi/2,0,0))
push_arm = stick_arm(corridor, 'Wheelchair pusher arm')

# Pension breakfast and railway depot.
kitchen = interior('kitchen', 'Pension breakfast', '#ab845d', oak_floor, tint=(1,.69,.43))
window(kitchen, 'Kitchen daylight', (-.47,1.98,-1.046), 1.86,1.06,'#a6c4cc')
for x in (-1.97,1.59):
    solid(kitchen, 'Cupboard carcass', (x,.53,-.79), (.78,1.05,.47), mint)
    solid(kitchen, 'Cupboard inset', (x,.59,-.535), (.66,.72,.07), mint, bevel=.013)
    solid(kitchen, 'Cupboard counter', (x,1.08,-.78), (.90,.076,.60), walnut)
breakfast = table(kitchen, 'Kitchen table', (.12,0,.98), 1.48,.77,oak)
round_prop(breakfast, 'Breakfast saucer', (.31,.824,.02), .16,.117,.036, ivory)
round_prop(breakfast, 'Coffee mug', (.31,.913,.02), .069,.055,.147, yellow)
round_prop(breakfast, 'Coffee', (.31,.984,.02), .053,.053,.007, walnut)
envelope = grp('Pension envelope', (-.28,.823,.12), parent=breakfast)
solid(envelope, 'Envelope', (0,0,0), (.49,.021,.286), paper)
for side in (-1,1):
    rod(envelope, 'Envelope seam', (side*.22,.014,-.11), (0,.014,.067), .003, brass)
pension = grp('Pension check', (0,.016,0), parent=envelope)
solid(pension, 'Green check stock', (0,0,0), (.372,.010,.167), linen)
typography(pension, 'Pension heading', 'PENSION CHECK', (0,.008,-.038), .332,.045, ink, turn=(-math.pi/2,0,0))
rod(pension, 'Check line', (-.126,.009,.034), (.126,.009,.034), .003, ink)

depot = interior('depot', 'Railway depot office', '#4e6d77', oak_floor)
depot_arm = stick_arm(depot, 'Key handoff arm')
window(depot, 'Depot window', (-.54,1.93,-1.049),1.52,.99,'#a0bdc7')
sign(depot, 'RAIL OPERATIONS', (.63,2.28,-1.053), 1.20,.23)
counter = table(depot, 'Handover counter', (-.05,0,.94), 1.55,.57,walnut, height=.89)
solid(depot, 'Counter frontage', (-.05,.455,1.195), (1.5,.845,.059), teal)
keys = grp('Cab keys', (.55,.915,1.04), parent=depot)
for angle in range(16):
    a = angle*math.tau/16
    b = a + math.tau/16
    rod(keys, 'Key ring', (.060*math.cos(a),0,.060*math.sin(a)),
        (.060*math.cos(b),0,.060*math.sin(b)), .007, brass)
for x in (-.038,.031):
    solid(keys, 'Key blade', (x,.004,-.096), (.031,.014,.123), brass, bevel=.006)
    solid(keys, 'Key tooth', (x+.025,.004,-.143), (.035,.014,.029), brass, bevel=.003)

# Train cab with passing scenery visible through the rear opening.
cab = grp('Moving train cab')
cab_arm = stick_arm(cab, 'Driver brake arm')
SETS['cab'] = cab
SET_LIGHT['cab'] = ('#8aafb9',.43)
solid(cab, 'Cab floor', (0,-.07,1.05), (4.7,.14,4.1), steel)
solid(cab, 'Window sill', (0,.60,-.68), (4.6,1.20,.16), blue)
solid(cab, 'Roof header', (0,2.77,-.68), (4.6,.40,.16), blue)
for x in (-2.24,-.81,.81,2.24):
    solid(cab, 'Cab window pillar', (x,1.88,-.68), (.15,1.36,.16), blue, bevel=.028)
solid(cab, 'Cab side wall', (2.32,1.44,1.32), (.13,2.92,4.2), mint)
solid(cab, 'Instrument cabinet', (.11,.48,.83), (1.62,.96,.57), blue, bevel=.073)
solid(cab, 'Control surface', (.11,.968,.827), (1.68,.119,.64), metal, bevel=.045)
for x in (-.41,-.20,.04,.59):
    round_prop(cab, 'Backlit instrument rim', (x,1.041,.625), .085,.079,.013, steel)
    round_prop(cab, 'Backlit instrument', (x,1.051,.625), .068,.068,.012, mat_emit('#94d8bc',.8))
brake = grp('Drive lever', (.33,1.039,.90), parent=cab)
rod(brake, 'Lever', (0,0,0), (0,.205,0), .022, steel)
ellipsoid(brake, 'Bakelite grip', (0,.217,0), (.063,.036,.037), red)
round_prop(cab, 'Intercom button', (-.40,1.039,.91), .038,.046,.023, yellow)
typography(cab, 'Cab ID', 'CAB 04', (.43,.86,1.124), .47,.10, cream_text)
light(cab, 'Moving cab daylight', 'AREA', (-.66,2.75,-.42), 315, (.68,.87,1), size=1.7, aim=(0,.65,.93))
light(cab, 'Instrument bounce', 'AREA', (1.4,2.49,3.28), 150, (1,.79,.55), size=2, aim=(0,.76,.83))
passing_platform = grp('Sliding station platform', (0,0,-3.65), parent=cab)
solid(passing_platform, 'Platform curb', (0,.23,0), (23,.46,1.1), terrazzo)
solid(passing_platform, 'Station wall', (0,1.73,-.70), (24,3.38,.15), plaster)
solid(passing_platform, 'Platform yellow edge', (0,.466,.52), (23,.026,.10), yellow)
for i, x in enumerate(range(-10,11,2)):
    solid(passing_platform, 'Station pier', (x,1.55,-.17), (.18,2.91,.19), ivory)
    if i % 2 == 0:
        sign(passing_platform, ('NORTH END','LINDEN','RIVER GATE')[i % 3], (x+.79,1.86,-.55), 1.44,.33)

# Railway college workshop and primary classroom.
college = interior('college', 'Rail workshop classroom', '#a78a61', oak_floor)
window(college, 'College tall window', (-1.62,1.91,-1.05), 1.19,1.49,'#bdd0ca')
sign(college, 'RAILWAY COLLEGE', (.32,2.15,-1.05), 1.59,.28)
solid(college, 'Workshop chalkboard', (.52,1.49,-1.03), (1.64,.77,.10), teal)
for x in (.02,.44,.90):
    rod(college, 'Board diagram', (x,1.3,-.969), (x+.18,1.68,-.969), .013, ivory)
bench = table(college, 'Demonstration bench', (.11,0,.98),1.62,.64,oak)
model = grp('Training locomotive', (.03,.85,.06), parent=bench)
for z in (-.077,.077):
    rod(model, 'Training track rail', (-.56,-.028,z), (.56,-.028,z), .017, metal)
for x in (-.30,-.12,.12,.30):
    for z in (-.10,.10):
        round_prop(model, 'Model wheel', (x,.039,z), .061,.061,.038, steel, turn=(math.pi/2,0,0))
solid(model, 'Model chassis', (0,.103,0), (.70,.05,.256), metal)
solid(model, 'Model cab', (-.235,.208,0), (.192,.22,.23), mint, bevel=.028)
solid(model, 'Cab window', (-.235,.249,.118), (.118,.089,.021), blue)
ellipsoid(model, 'Exposed motor coil', (.108,.174,0), (.153,.079,.095), brass)
model_panel = grp('Cutaway hood hinge', (.325,.243,-.122), parent=model)
solid(model_panel, 'Cutaway top', (-.225,0,.117), (.47,.052,.257), yellow)
solid(model_panel, 'Cutaway cover', (-.225,-.075,.232), (.47,.165,.03), yellow)

school = interior('school', 'Primary classroom', '#a18d6d', oak_floor, trim=red)
window(school, 'School window', (-1.74,1.99,-1.052), 1.1,1.16,'#bdd1c9')
solid(school, 'Classroom board frame', (.34,1.72,-1.04), (1.88,.84,.09), walnut)
solid(school, 'Green chalkboard', (.34,1.72,-.989), (1.76,.71,.027), teal)
typography(school, 'Chalk counting', '1   2   3   4   5', (.34,1.75,-.970),1.55,.145,cream_text)
desk = table(school, 'Counting desk', (-.04,0,1.05),1.05,.53,oak, height=.61)
count_blocks = []
for k in range(10):
    material = (red,mint,yellow,blue)[k%4]
    count_blocks.append(solid(desk, 'Counting block', ((k%5-2)*.14,.655,.11 - .17*(k//5)),
                              (.094,.092,.086), material, bevel=.012))
for x in (-1.54,1.37):
    table(school, 'Neighbor desk', (x,0,.39),.88,.43,oak, height=.62)

# Hall switch and the nursery past it.
hall = interior('hall', 'Upstairs hall', '#87786a', oak_floor, trim=walnut)
switch_arm = stick_arm(hall, 'Child reaching for switch')
solid(hall, 'Door frame', (-.69,1.12,-1.02), (1.01,2.24,.15), walnut)
solid(hall, 'Paneled door', (-.69,1.09,-.926), (.89,2.13,.10), oak)
for y in (.58,1.55):
    solid(hall, 'Recessed door panel', (-.69,y,-.866), (.66,.76,.02), walnut)
round_prop(hall, 'Doorknob', (-.37,.99,-.817), .048,.048,.058, brass, turn=(math.pi/2,0,0))
solid(hall, 'Switch plate', (.42,1.36,-1.045), (.138,.198,.037), ivory)
switch = solid(hall, 'Toggle', (.42,1.36,-1.013), (.035,.065,.065), paper, turn=(-.28,0,0))
hall_pool = light(hall, 'Hall practical pool', 'POINT', (.24,2.35,.26), 69, (1,.64,.37), size=.24)
hall_lighting = [(fixture.data,fixture.data.energy) for fixture in hall.children if fixture.type == 'LIGHT']
step_chair = table(hall, 'Pulled-up chair', (.34,0,-.21), .47,.49,walnut, height=.46)
for x in (-.17,.17):
    rod(step_chair, 'Chair back spindle', (x,.43,-.19), (x,.90,-.19), .025, walnut)
solid(step_chair, 'Chair top rail', (0,.88,-.19), (.42,.114,.056), walnut)

nursery = interior('nursery', 'Night nursery', '#3a5670', oak_floor, trim=night_fill, cool=.24, tint=(.76,.84,1))
window(nursery, 'Night window', (-1.24,1.9,-1.047),1.19,1.10,'#395476')
solid(nursery, 'Woven nursery rug', (0,.018,.81), (2.46,.028,1.66), linen, bevel=.016)
nightstand = table(nursery, 'Lamp table', (1.27,0,.08), .52,.48, oak, height=.85)
rod(nightstand, 'Lamp stem', (0,.855,0), (0,1.26,0), .038, brass)
round_prop(nightstand, 'Lamp shade', (0,1.26,0), .106,.213,.24, mat_emit('#d7a267',1.3))
light(nightstand, 'Bedside lamp glow', 'POINT', (0,1.15,0), 63, (1,.65,.28), size=.22)
crib = grp('Nursery crib', (-.17,0,.70), parent=nursery)
for x in (-.68,.68):
    for z in (-.365,.365):
        rod(crib, 'Crib post', (x,.018,z), (x,1.10,z), .046, ivory)
        ellipsoid(crib, 'Rounded post cap', (x,1.11,z), (.058,.053,.058), ivory)
for z in (-.365,.365):
    for y in (.45,1.02):
        solid(crib, 'Crib rail', (0,y,z), (1.40,.072,.065), ivory)
    for x in (-.54,-.36,-.18,0,.18,.36,.54):
        rod(crib, 'Crib slat', (x,.47,z), (x,1.0,z), .020, ivory)
for x in (-.68,.68):
    for z in (-.185,0,.185):
        rod(crib, 'Crib end slat', (x,.44,z), (x,1.0,z), .024, ivory)
    solid(crib, 'Crib end rail', (x,1.02,0), (.063,.070,.77), ivory)
solid(crib, 'Crib mattress', (0,.464,0), (1.24,.144,.65), linen, bevel=.049)
solid(crib, 'Crib quilt', (-.06,.544,-.075), (1.08,.032,.42), teal, bevel=.015)
baby_arm = stick_arm(nursery, 'Baby reaching arm')
baby_arm[2].scale *= .73
comfort_arm = stick_arm(nursery, 'Caregiver arm')
comfort_finger = ellipsoid(nursery, 'Caregiver index finger', (0,0,0), (.014,.057,.014),
                          matte('Caregiver finger edge', '#594337',.68))

MOVING_OBJECTS.extend((stamp, cupcake, flame, chair, push_arm[0], envelope, pension,
                       keys, brake, passing_platform, model_panel, *count_blocks,
                       switch, hall_pool, step_chair, baby_arm[0], comfort_arm[0], comfort_finger,
                       ward_arms[0][0], ward_arms[1][0], cab_arm[0], depot_arm[0], switch_arm[0]))

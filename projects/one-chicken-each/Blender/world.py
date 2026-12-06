"""Original street, coop and miniature farm for One Chicken Each."""

import runpy

bird_paths = runpy.run_path('Blender/bird_paths.py')
FARM_ROWS = bird_paths['FARM_ROWS']
FARM_BIRD_PATHS = bird_paths['FARM_BIRD_PATHS']
PORCH_PATHS = bird_paths['PORCH_PATHS']
SETS = {}
SET_LIGHT = {}
MOVING_OBJECTS = []
rng = random.Random(318)

sand = surface('Dry earth', '#ab7855', '#d7a777', grain=(3, 3, 3), bump=.13)
cobbles = surface('Street foundation', '#9a8d7c', '#c4b19a', grain=(4,4,4), bump=.12)
gray = surface('Barren ground', '#728087', '#9ba3a4', grain=(3,3,3), bump=.14)
stones = [matte('Paver '+str(i), color) for i,color in enumerate(('#aca497','#c7b7a1','#bbb2a6','#927f71'))]
wood = surface('Cedar end grain', '#673b28', '#b57c48', grain=(5, .48, 7), bump=.12, object_space=True)
trim = matte('Weathered pine', '#e1b178')
rim = matte('Forged iron', '#454953', .47, .25)
cream = matte('Eggshell', '#fff3cf', .64)
white = matte('Ivory feathers', '#f6e6c4')
white_shade = matte('Sand feathers', '#dcb78e')
rust = matte('Copper plumage', '#bf613a')
black = matte('Green black feathers', '#284346')
yellow = matte('Beak and feet', '#eeb144')
chick_yellow = matte('Down', '#ffcf59')
red = matte('Comb', '#be413c')
ink = matte('Brown black', '#2d2629')
gold = matte('Struck brass', '#dfa332', .28, .49)
gold_edge = matte('Bright gold', '#ffc759', .29, .44)
grass = surface('Farm grass', '#5c7847', '#87a05a', bump=.10)
soil = surface('Turned soil', '#663c2d', '#a06b43', grain=(20,2,3), bump=.14)
brick = masonry('Terracotta shop', '#a85643', '#d38261', '#7d594e')
blue = matte('Cerulean shop', '#518082')
peach = matte('Peach stucco', '#d69b78')
yellow_wall = matte('Ochre plaster', '#cd9b5a')
plaster = matte('Chalk plaster', '#e4ccab')
glass = matte('Dark turquoise glass', '#395867', .42, .25)
roof = matte('Plum shingles', '#633e49')
tile = matte('Red roof tile', '#a45c4c')
straw = matte('Nest straw', '#c89549')
straw_light = matte('Dry nest fibers', '#e8b661')
char = matte('Charred wood', '#3e2c32')
skin = matte('Celestial hand', '#e6b98a', .55)
sleeve = matte('Cloud sleeve', '#e6e3ef')
chalk = mat_emit('#fff0cf', .98)
chalk_green = mat_emit('#dcf397', 1.12)
chalk_pink = mat_emit('#ffb68f', 1.10)
board_face = matte('Chalkboard green', '#2f5150')
cloud = mat_emit('#f6e5d7', .75)
street_sky = '#80bad8'


def set_root(key, sky=street_sky, ambient=.36, sun=2.35):
    root = grp(key)
    SETS[key] = root
    SET_LIGHT[key] = (sky, ambient)
    if sun:
        light(root, key+' sunlight', 'SUN', (-5,8,5), sun, (1,.86,.72), size=.22, aim=(0,0,-1))
    light(root, key+' sky fill', 'AREA', (2.5,6,5), 420 if sun else 135, (.57,.73,1),
          size=8, aim=(0,.8,0), shadow=False)
    return root


def moving(root, name, loc=(0,0,0)):
    group = grp(name, loc, parent=root)
    MOVING_OBJECTS.append(group)
    return group


def slab(root, material, size=(22,26), center=(0,-3)):
    solid(root, 'Terrain', (center[0],-.115,center[1]), (size[0],.22,size[1]), material, bevel=0)


def pavers(root, tones=stones, *, rows=26, width=8, start=4.0, reverse=False):
    for j in range(rows):
        z = start-j*.43
        for i in range(width):
            x = (i-(width-1)/2)*.46 + (.22 if j%2 else 0)
            solid(root, 'Cut limestone', (x,-.015,z), (.441,.095,.408),
                  rng.choice(tones), bevel=.026, turn=(0,rng.uniform(-.031,.031),0))


def sky_shapes(parent):
    for x,y,z,s in ((-4,5,-9,.85),(4,6,-15,1.2),(.9,4.5,-16,.7),(-7,4,-18,1.)):
        for dx,dy,r in ((-.40,0,.62),(.12,.13,.68),(.65,-.02,.4)):
            ellipsoid(parent,'Soft sky cloud',(x+dx*s,y+dy*s,z),(r*s,.24*s,.30*s),cloud)


def window(root, x,y,z, w=.50,h=.70, shutters=True):
    solid(root,'Window frame',(x,y,z),(w+.12,h+.12,.081),plaster)
    solid(root,'Blue glass',(x,y,z+.049),(w,h,.046),glass)
    for off in (-1,1):
        if shutters:
            solid(root,'Painted shutter',(x+off*(w*.68+.045),y,z+.049),(w*.30,h+.09,.070),blue)
    solid(root,'Muntin',(x,y,z+.083),(.025,h,.035),trim)
    solid(root,'Crossbar',(x,y,z+.083),(w,.027,.035),trim)
    solid(root,'Stone sill',(x,y-h/2-.058,z+.083),(w+.23,.06,.19),plaster)


def house(parent, name, loc, mat, *, size=1., floors=2, turn=0, porch=False):
    root = grp(name, loc, parent=parent)
    root.scale = (size,)*3
    root.rotation_euler.y = turn
    w,d,h = 2.50,2.15,1.30 + floors*1.08
    solid(root,'Stone foundation',(0,.12,0),(w+.10,.24,d+.15),plaster)
    solid(root,'House walls',(0,h/2,0),(w,h,d),mat,bevel=.035)
    for level in range(floors):
        y = 1.55 + 1.03*level
        for x in (-.67,.67):
            window(root,x,y,d/2,.50,.64)
        solid(root,'Stringcourse',(0,y-.51,d/2+.045),(w+.04,.081,.14),plaster)
    solid(root,'Door arch base',(0,.62,d/2),(.62,1.26,.13),plaster)
    solid(root,'Timber door',(0,.59,d/2+.082),(.46,1.14,.087),wood,bevel=.025)
    ellipsoid(root,'Knob',(.155,.57,d/2+.135),(.037,.037,.030),gold)
    for side in (-1,1):
        solid(root,'Pitched roof',(side*.70,h+.30,0),(1.66,.17,d+.34),
              roof if floors > 1 else tile,turn=(0,0,-side*.38))
    solid(root,'Ridge cap',(0,h+.64,0),(.22,.16,d+.38),tile)
    solid(root,'Chimney',(.83,h+.48,-.49),(.36,.88,.41),brick)
    solid(root,'Chimney cap',(.83,h+.92,-.49),(.44,.10,.49),tile)
    if porch:
        solid(root,'Porch platform',(0,.24,1.58),(2.73,.21,1.15),wood)
        for i in range(3):
            solid(root,'Front step',(0,.06+i*.067,2.44-i*.15),(1.10,.13,.24),trim)
        for x in (-1.24,1.24):
            solid(root,'Porch column',(x,1.25,2.08),(.10,1.90,.12),plaster)
            solid(root,'Porch rail',(x*.73,.88,2.10),(.79,.075,.091),trim)
            for dx in (-.29,-.10,.10,.29):
                solid(root,'Spindle',(x*.73+dx,.59,2.1),(.036,.50,.055),plaster)
        solid(root,'Porch awning',(0,2.17,1.67),(2.81,.15,1.37),tile,turn=(.16,0,0))
    return root


def crock(parent, x,z, material=wood):
    root=grp('Open barrel',(x,0,z),parent=parent)
    count=16
    for i in range(count):
        theta=2*math.pi*i/count
        solid(root,'Barrel stave',(.35*math.sin(theta),.40,.35*math.cos(theta)),
              (.137,.80,.082),material,turn=(0,theta,0),bevel=.012)
    for y in (.13,.65,.795):
        key=('barrel hoop',rim.name)
        bm = None if key in MESHES else g_torus(.377,.024,24,6)
        obj('Barrel hoop',bm,rim,(0,y,0),(-math.pi/2,0,0),root,ink=0,share=key,smooth=True)
    return root


def perch(parent, x, z):
    root=moving(parent,'Perch fixed to barrel', (x,0,z))
    solid(root,'Bird support deck',(0,.80,.30),(.57,.064,.29),trim)
    for side in (-1,1):
        rod(root,'Deck bracket',(side*.21,.60,.285),(side*.21,.774,.405),.023,wood)
    return root


def bird(parent, name, loc, plumage=white, *, scale=1., angle=.13, rooster=False, growing=False):
    root = moving(parent,name,loc)
    root.rotation_euler.y = angle
    root.scale = (scale,)*3
    body = grp('Feather mass', parent=root)
    ellipsoid(body,'Body',(0,.29,0),(.24,.171,.155),plumage)
    ellipsoid(body,'Chest',(.126,.301,0),(.121,.158,.134),plumage)
    detail = black if rooster else white_shade if plumage == white else plumage
    for i in range(3):
        ellipsoid(body,'Tail feather',(-.171-i*.025,.357+i*.036,(i-1)*.045),
                  (.147,.041,.040),detail,turn=(0,(i-1)*.3,-.62-i*.2))
    head = grp('Pecking neck',(.155,.334,0),parent=body)
    ellipsoid(head,'Neck',(.01,.07,0),(.093,.139,.091),plumage)
    ellipsoid(head,'Head',(.074,.169,0),(.104,.092,.091),plumage)
    round_prop(head,'Beak',(.174,.153,0),.006,.066,.135,yellow,turn=(0,0,-math.pi/2),segments=6)
    for side in (-1,1):
        ellipsoid(head,'Eye',(.108,.185,side*.075),(.022,.023,.017),ink)
        ellipsoid(head,'Catchlight',(.115,.193,side*.088),(.006,.006,.004),cream)
    if not growing:
        for i in range(3):
            ellipsoid(head,'Comb',(.021+i*.038,.243+i*.013,0),(.031,.048 if rooster else .032,.027),red)
        ellipsoid(head,'Wattle',(.134,.085,0),(.034,.059,.033),red)
    wings=[]
    legs=[]
    for side in (-1,1):
        wing=grp('Wing hinge',(.01,.30,side*.12),parent=body)
        ellipsoid(wing,'Folded wing',(-.067,-.013,side*.022),(.144,.096,.050),detail,turn=(0,0,.16))
        wings.append(wing)
        hip=(.018,.185,side*.064)
        sole=(.023,.012,side*.064)
        foot=grp('Foot and toes',sole,parent=root)
        shin=round_prop(root,'Shank',(0,0,0),.014,.015,1.,yellow,segments=9)
        for split in (-1,0,1):
            rod(foot,'Toe',(0,.010,0),(.071,0,split*.039),.011,yellow)
        legs.append((foot,shin,hip,sole))
    return root,body,head,wings,legs,angle


def egg(parent, name, loc, scale=1.):
    return ellipsoid(parent,name,loc,(.071*scale,.095*scale,.070*scale),cream)


def coop(parent, loc, scale=1., color=rust):
    root=grp('Raised chicken house',loc,parent=parent)
    root.scale=(scale,)*3
    for x in (-.53,.53):
        for z in (-.40,.40):
            solid(root,'Raised coop post',(x,.27,z),(.10,.54,.10),wood)
    solid(root,'Raised floor',(0,.51,0),(1.34,.11,1.09),trim)
    solid(root,'Side wall',(0,.90,0),(1.25,.78,.91),color)
    solid(root,'Pop hole',(.20,.77,.464),(.33,.51,.028),ink,bevel=.025)
    for x in (-.61,.61):
        solid(root,'Coop corner',(x,.90,.466),(.074,.80,.061),trim)
    for y in (.56,.92,1.27):
        solid(root,'Stave edge',(-.24,y,.464),(.64,.033,.045),wood)
    for s in (-1,1):
        solid(root,'Coop roof',(s*.36,1.40,0),(.80,.118,1.24),roof,turn=(0,0,-s*.34))
    solid(root,'Roof ridge',(0,1.554,0),(.14,.095,1.27),tile)
    solid(root,'Walking ramp',(.21,.262,.785),(.31,.071,.74),trim,turn=(.57,0,0))
    for j in range(5):
        solid(root,'Ramp rung',(.21,.44-j*.076,.54+j*.116),(.29,.032,.062),wood)
    return root


def fence(root, a,b, count):
    for i in range(count+1):
        p=Vector(a).lerp(Vector(b),i/count)
        solid(root,'Fence picket',(p.x,.27,p.z),(.082,.55,.076),trim,turn=(0,.10*(i%3-1),0))
    for y in (.20,.41):
        rod(root,'Fence rail',(a[0],y,a[2]),(b[0],y,b[2]),.031,wood)


def bale(root,x,z):
    solid(root,'Straw bale',(x,.23,z),(.63,.46,.46),straw,bevel=.060)
    for nx in (-.19,.19):
        solid(root,'Twine',(x+nx,.465,z),(.020,.021,.46),wood)


town = set_root('town')
town_sun = next(ob for ob in town.children if ob.type=='LIGHT' and ob.data.type=='SUN')
slab(town,cobbles)
pavers(town,rows=37,width=11)
sky_shapes(town)
buildings=moving(town,'Taken buildings')
for side in (-1,1):
    for i in range(5):
        house(buildings,'Street townhouse',(side*(3.13+(i%2)*.18),0,-i*2.57-1.0),
              (yellow_wall,brick,peach,blue,plaster)[(i+(side+1)//2)%5],
              size=.85+(i%3)*.13,floors=2+i%2,turn=-side*.97)
    solid(town,'Stone curb',(side*2.48,.046,-3.93),(.16,.16,13.95),plaster)
fields=moving(town,'Taken furrows',(0,0,-8.0))
for i in range(6):
    solid(fields,'Strip field',(-6+i*2.1,.008,-4.2),(1.95,.10,8),grass if i%2 else soil)
    for j in range(5):
        solid(fields,'Field seam',(-6+i*2.1+(j-2)*.32,.077,-4.2),(.12,.045,7.75),trim if i%2 else grass)
heap=moving(town,'Gold fortune',(0,0,1.10))
for i in range(360):
    a=rng.uniform(0,2*math.pi)
    r=math.sqrt(rng.random())*1.28
    y=max(.045,.67*(1-(r/1.36)**1.24)+rng.uniform(-.112,.025))
    round_prop(heap,'Gold coin',(r*math.cos(a),y,r*math.sin(a)*.69),.099,.099,.025,
               gold if i%4 else gold_edge,turn=(rng.uniform(-.34,.34),0,rng.uniform(-.38,.38)),segments=12)
for i in range(17):
    a=2*math.pi*i/17
    r=.7+(.24 if i%2 else 0)
    round_prop(heap,'Gold in the slope',(r*math.cos(a),.19,r*math.sin(a)*.66),.119,.119,.041,gold_edge,
               turn=(rng.uniform(-.55,.45),.18,.31),segments=16)
ellipsoid(heap,'Packed underside',(0,.026,0),(.99,.11,.59),gold)
solid(heap,'Settled peak under the merchant',(0,.483,-.055),(.32,.048,.22),gold,bevel=.018)
loose=[]
for k in range(9):
    loose.append(round_prop(heap,'Sliding coin',(0,0,0),.096,.096,.027,gold_edge,segments=16))
mesh_batches(heap,set(loose))
coin_hand=round_prop(town,'Last coin',(0,0,0),.086,.086,.024,gold_edge,turn=(math.pi/2,0,0),segments=20)
MOVING_OBJECTS.append(coin_hand)
town_bird=bird(town,'Chicken enters the street',(-.72,0,2.16),scale=1.14)
hand=moving(town,'Hand from the sky',(0,3.5,-1.5))
ellipsoid(hand,'Palm',(0,.08,0),(.49,.61,.27),skin)
ellipsoid(hand,'Wrist',(0,.53,.008),(.355,.49,.235),skin)
round_prop(hand,'Sleeve cuff',(0,.78,0),.44,.40,.21,gold_edge)
round_prop(hand,'Sleeve',(0,1.66,0),.53,.43,1.61,sleeve)
for x,length,tilt in ((-.36,.80,-.14),(-.135,1.01,-.06),(.098,.95,.048),(.30,.76,.18)):
    ellipsoid(hand,'Finger',(x,-length*.59,.02),(.105,length*.57,.118),skin,turn=(0,0,tilt))
ellipsoid(hand,'Thumb',(.469,-.08,.008),(.16,.374,.15),skin,turn=(0,0,.53))

square=set_root('square','#9cb5be',.4)
slab(square,gray,size=(65,65),center=(0,-21))
pavers(square,rows=28,width=13)
sky_shapes(square)
barrel_spots=((-1.0,.62),(0,1.03),(.98,.57),(-1.32,-.85),(0,-1.08),(1.28,-.85),
              (-1.65,-2.14),(-.42,-2.38),(1.10,-2.28))
gift_perches=[]
for x,z in barrel_spots:
    crock(square,x,z)
    gift_perches.append(perch(square,x,z))
gift_birds=[bird(square,'Gift chicken',(x,.821,z+.33),plumage=rust if i%3==1 else white,
                 scale=.73+i%3*.035,angle=.38 if i%2 else 2.9)
            for i,(x,z) in enumerate(barrel_spots)]
gift_arm=stick_arm(square,'Hand steadies the landing chicken')
MOVING_OBJECTS.append(gift_arm[0])
squaresweep=moving(square,'Low cloud behind the square')
for k in range(9):
    ellipsoid(squaresweep,'Cloud bank',(k*.62-2.5,2.6,-9),(.64,.31,.36),cloud)
for x,z in ((-2.32,-.40),(2.32,-.4)):
    solid(square,'Forgotten post',(x,.32,z),(.11,.67,.10),wood)


def board_set(root):
    board=grp('Outdoor slate',(0,.15,-.22),parent=root)
    solid(board,'Slate',(0,1.44,0),(1.65,1.45,.09),board_face)
    for x in (-.88,.88):
        solid(board,'Frame upright',(x,1.43,.03),(.105,1.67,.14),trim)
    for y in (.68,2.20):
        solid(board,'Frame rail',(0,y,.034),(1.75,.088,.14),trim)
    for x in (-.68,.68):
        rod(board,'Easel leg',(x,.02,.13),(x,2.12,-.04),.045,wood)
        rod(board,'Easel rear foot',(x,.02,-.57),(x,1.45,-.03),.039,wood)
    solid(board,'Chalk tray',(0,.67,.12),(1.58,.048,.22),wood)
    return board


def line_marks(parent, points, material):
    for a,b in zip(points,points[1:]):
        rod(parent,'Chalk stroke',(a[0],a[1],.069),(b[0],b[1],.069),.016,material,segments=8)


def board_type(parent, text, x, y, width, size, material=chalk):
    typography(parent,text,text,(x,y,.075),width,size,material,font='C:/Windows/Fonts/segoeprb.ttf')


slate=set_root('slate')
slab(slate,cobbles)
pavers(slate,rows=18)
sky_shapes(slate)
chalkboard=board_set(slate)
opening_graph=moving(chalkboard,'The rich and the poor graph')
board_type(opening_graph,'WHY?',0,1.995,1.35,.24)
board_type(opening_graph,'RICH',-.45,1.714,.53,.16,chalk_green)
board_type(opening_graph,'POOR',.38,.91,.56,.16,chalk_pink)
line_marks(opening_graph,[(-.61,1.34),(-.08,1.47),(.13,1.65),(.62,1.80),(.48,1.82)],chalk_green)
line_marks(opening_graph,[(-.61,1.30),(-.18,1.20),(.19,1.025),(.57,1.04),(.46,1.14)],chalk_pink)
deal_graph=moving(chalkboard,'What each group wants')
board_type(deal_graph,'THE DEAL',0,1.985,1.4,.20)
board_type(deal_graph,'2',-.60,1.56,.24,.21,chalk_green)
board_type(deal_graph,'3',-.60,1.05,.24,.21,chalk_green)
line_marks(deal_graph,[(-.41,1.39),(.66,1.39)],chalk)
egg_mark=moving(deal_graph,'Egg drawn')
line_marks(egg_mark,[(.07+.115*math.cos(i*math.tau/20),1.59+.16*math.sin(i*math.tau/20))
                     for i in range(21)],chalk_green)
flock_marks=[]
for i in range(6):
    x=.01+(i%3)*.22
    y=1.12-(i//3)*.17
    mark=moving(deal_graph,'Chalk chicken',(x,y,0))
    line_marks(mark,[(-.075,.036),(-.047,-.044),(.035,-.045),(.067,.026),(.09,.040)],chalk_green)
    flock_marks.append(mark)
presenter=bird(slate,'Chalkboard chicken',(-.47,0,.70),scale=1.63,angle=-.48)

fire_set=set_root('fire','#263758',.28,.0)
slab(fire_set,soil)
pavers(fire_set,tones=stones[:2],rows=12,width=10)
for x,z in barrel_spots[:3]:
    crock(fire_set,x,z)
moon=mat_emit('#ffdfad',1.28)
ellipsoid(fire_set,'Moon',(-1.42,3.9,-7),(.34,.34,.067),moon)
for i in range(34):
    s=rng.uniform(.010,.022)
    ellipsoid(fire_set,'Night star',(rng.uniform(-6,6),rng.uniform(1.0,5.5),-8),(s,s,.015),moon)
for i in range(10):
    a=i*math.tau/10
    ellipsoid(fire_set,'Fire ring',(.47*math.cos(a),.069,1.86+.41*math.sin(a)),(.136,.079,.11),stones[i%4])
for i in range(5):
    solid(fire_set,'Firewood',(0,.12+i*.025,1.86),(.55,.084,.104),char,turn=(0,i*.69,0))
flames=[]
for i,(c,s) in enumerate((('#ff7d3e',3.2),('#ffab49',4.0),('#ffe5a3',5.1))):
    flame=ellipsoid(fire_set,'Fire tongue',(i*.102-.1,.28,1.86-i*.035),(.13,.30,.12),mat_emit(c,s),
                    turn=(0,0,i*.23-.22))
    MOVING_OBJECTS.append(flame)
    flames.append(flame)
firelight=light(fire_set,'Campfire light','POINT',(0,.57,1.87),108,(1,.37,.14),size=.38)
light(fire_set,'Moon fill','AREA',(-1.4,3.5,-1.5),205,(.53,.67,1),size=4,aim=(0,.7,.8))
drumstick=moving(fire_set,'Cooked drumstick')
ellipsoid(drumstick,'Roasted joint',(.043,.10,0),(.105,.120,.083),rust,turn=(0,0,-.31))
rod(drumstick,'Drumstick bone',(0,-.08,0),(.05,.10,0),.033,cream)
ellipsoid(drumstick,'Bone knuckle',(-.018,-.085,.010),(.044,.028,.037),cream)

bare=set_root('bare','#aeb8b9',.51,1.7)
slab(bare,gray,size=(65,65),center=(0,-21))
pavers(bare,tones=stones[1:3],rows=21,width=11)
for x,z in barrel_spots[:3]:
    crock(bare,x,z)
bones=moving(bare,'Remains of the meal',(.05,0,1.79))
for i in range(8):
    x,z=rng.uniform(-.22,.23),rng.uniform(-.15,.14)
    dy,dz=rng.uniform(.06,.15),rng.uniform(.045,.15)
    rod(bones,'Picked bone',(x,.063,z),(x+dy,.075,z+dz),.020,cream)
    for p in ((x,.063,z),(x+dy,.075,z+dz)):
        ellipsoid(bones,'Round end',p,(.030,.024,.032),cream)
sign=moving(bare,'Complaint sign',(-1.12,0,.59))
rod(sign,'Sign pole',(0,.06,0),(0,2.47,0),.028,wood)
solid(sign,'Sign board',(0,2.34,.0),(.68,.36,.09),plaster,turn=(0,0,.08))
board_type(sign,'UNFAIR!',0,2.36,.59,.125,ink)
payment=moving(bare,'Egg offered as pay')
egg(payment,'Payment egg',(0,.078,0),1.15)
pay_giver=stick_arm(bare,'Employer’s left arm')
pay_receiver=stick_arm(bare,'Worker’s right arm')
MOVING_OBJECTS.extend((pay_giver[0],pay_receiver[0]))

yard=set_root('yard')
slab(yard,sand)
pavers(yard,rows=17,width=7,start=4.45)
solid(yard,'Grass verge',(-4.2,.015,-.1),(4.8,.06,10.2),grass)
solid(yard,'Grass verge',(4.2,.015,-.1),(4.8,.06,10.2),grass)
sky_shapes(yard)
coop(yard,(0,0,-1.86),1.48)
fence(yard,(-3.4,0,-2.3),(-1.27,0,-2.3),8)
fence(yard,(1.26,0,-2.3),(3.4,0,-2.3),8)
bale(yard,-1.36,-1.25)
bale(yard,1.63,-1.31)
yard_barrels=[crock(yard,x,z) for x,z in barrel_spots[:6]]
MOVING_OBJECTS.extend(yard_barrels[:3])
yard_perches=[perch(yard,x,z) for x,z in barrel_spots[:3]]
yard_hen=bird(yard,'Egg layer',(.06,.820,1.36),scale=.82,angle=.28)
yard_rooster=bird(yard,'Copper rooster',(-.95,.820,.95),rust,scale=.91,angle=.45,rooster=True)
yard_white=bird(yard,'Bird kept alive',(1.02,.820,.90),scale=.79,angle=2.8)
yard_eggs=moving(yard,'Egg share',(.02,.69,1.41))
for i in range(5):
    egg(yard_eggs,'Fresh egg',((i%3-1)*.145,.087,(i//3-.4)*.14),1.0)
solid(yard_eggs,'Wooden egg basket',(0,.043,0),(.48,.091,.30),wood,bevel=.034)
egg_stand=moving(yard,'Low stand for the egg basket',(-.33,0,1.72))
solid(egg_stand,'Stand top',(0,.545,0),(.54,.055,.37),trim)
for x in (-.22,.22):
    for z in (-.135,.135):
        solid(egg_stand,'Stand leg',(x,.286,z),(.066,.514,.061),wood)
basket_giver=stick_arm(yard,'Breeder’s left arm')
basket_receiver=stick_arm(yard,'Keeper’s right arm')
MOVING_OBJECTS.extend((basket_giver[0],basket_receiver[0]))
bulb=moving(yard,'Idea bulb')
ellipsoid(bulb,'Bulb',(0,.08,0),(.106,.124,.084),mat_emit('#ffe0a0',2.0))
round_prop(bulb,'Brass base',(0,-.03,0),.055,.048,.059,gold)
for i in range(7):
    a=i*math.tau/7
    rod(bulb,'Idea ray',(.148*math.cos(a),.085+.16*math.sin(a),.003),
        (.213*math.cos(a),.085+.225*math.sin(a),.003),.012,gold_edge)
heart=moving(yard,'Pairing heart')
for x in (-.052,.052):
    ellipsoid(heart,'Heart lobe',(x,.051,0),(.075,.070,.041),red)
solid(heart,'Heart point',(0,-.010,0),(.127,.127,.061),red,bevel=.021,turn=(0,0,.785))

nest=set_root('nest','#645045',.29,.0)
slab(nest,wood,size=(8,8),center=(0,0))
for i in range(12):
    solid(nest,'Coop back boards',((i-5.5)*.39,1.20,-.80),(.384,2.55,.16),wood)
for i in range(6):
    solid(nest,'Rough shelf',((i-2.5)*.44,.23,.30),(.438,.135,1.66),trim)
for side in (-1,1):
    solid(nest,'Side board',(side*1.29,.48,.29),(.084,.45,1.68),wood)
solid(nest,'Trough front',(0,.352,1.02),(2.56,.25,.103),wood)
ellipsoid(nest,'Nest bedding',(0,.32,.31),(1.16,.13,.58),straw)
for i in range(92):
    x,z=rng.uniform(-1.14,1.14),rng.uniform(-.18,.82)
    rod(nest,'Loose straw',(x,.42,z),(x+rng.uniform(-.12,.15),.447,z+.09),.009,
        straw_light if i%3 else trim,segments=5)
light(nest,'Sun through the coop door','AREA',(1.68,2.52,2.50),455,(1,.69,.38),size=1.8,aim=(0,.44,.4))
light(nest,'Cool outbuilding bounce','AREA',(-1.87,1.75,1.56),95,(.61,.73,1),size=1.6,aim=(0,.5,.7))
shells=[]
hatchlings=[]
grown=[]


def shell_half(parent, upper):
    mesh=bmesh.new()
    sides=24
    radius=(.157,.174,.139)
    sign=1 if upper else -1
    points=[]
    for ring in range(7):
        row=[]
        for i in range(sides):
            az=i*math.tau/sides
            seam=math.radians(9 if i%2==0 else -7)+.025*math.sin(az*3)
            tilt=seam+(sign*math.pi*.49-seam)*ring/6
            row.append(mesh.verts.new((radius[0]*math.cos(tilt)*math.cos(az),
                                      radius[1]*math.sin(tilt),
                                      radius[2]*math.cos(tilt)*math.sin(az))))
        points.append(row)
    for a,b in zip(points,points[1:]):
        for i in range(sides):
            nxt=(i+1)%sides
            mesh.faces.new((a[i],a[nxt],b[nxt],b[i]))
    mesh.faces.new(points[-1])
    bmesh.ops.recalc_face_normals(mesh,faces=list(mesh.faces))
    o=obj('Upper shell' if upper else 'Lower shell',mesh,cream,parent=parent,ink=0,smooth=True)
    shell_thickness=o.modifiers.new('Thin shell wall','SOLIDIFY')
    shell_thickness.thickness=.012


for i,x in enumerate((-.63,-.03,.55)):
    z=.39+(.12 if i%2 else 0)
    whole=moving(nest,'Unbroken egg',(x,.573,z))
    ellipsoid(whole,'Hatching egg',(0,0,0),(.156,.174,.139),cream)
    base=moving(nest,'Lower shell left in nest',(x,.573,z))
    cap=moving(nest,'Lifted shell cap',(x,.573,z))
    shell_half(base,False)
    shell_half(cap,True)
    shells.append((whole,base,cap,x,z))
    hatchlings.append(bird(nest,'New chick',(x,.44,z),chick_yellow,scale=.40,angle=-1.12,growing=True))
    grown.append(bird(nest,'Grown hen',(x,.45,z-.14),white if i%2 else rust,scale=.92,
                      angle=.3-i*.42))
fresh_eggs=moving(nest,'Next generation eggs')
for x,z in ((-.73,.80),(-.17,.83),(.24,.77),(.73,.71)):
    egg(fresh_eggs,'Egg resting in straw',(x,.545,z),1.10)
new_egg=egg(nest,'Egg rolling out from the nest',(-.30,.545,.57),1.13)
MOVING_OBJECTS.append(new_egg)

porch=set_root('porch','#93c5da',.43)
slab(porch,sand)
solid(porch,'Garden patch',(-1.9,.02,1.55),(2.35,.05,4.1),grass)
house(porch,'Keepers’ cottage',(0,0,-1.30),yellow_wall,size=1.38,floors=1,porch=True)
fence(porch,(-2.8,0,2.94),(-.88,0,2.94),8)
fence(porch,(1.12,0,2.94),(2.8,0,2.94),8)
porch_birds=[bird(porch,'Yard hen',(x,0,z),white if i!=1 else rust,scale=s,angle=a)
    for i,(x,z,s,a,_) in enumerate(PORCH_PATHS)]
porch_basket=moving(porch,'Basket for the keepers')
solid(porch_basket,'Basket bottom',(0,.025,0),(.48,.087,.30),wood,bevel=.030)
for i in range(5):
    egg(porch_basket,'Breakfast egg',((i%3-1)*.134,.09,(i//3-.4)*.15),.83)

farm=set_root('farm','#9fc7d1',.43)
slab(farm,grass,size=(32,34),center=(0,-4))
solid(farm,'Farm aisle',(0,.012,-2.8),(2.15,.05,20.0),sand)
for i,(x,z,scale) in enumerate(FARM_ROWS):
    coop(farm,(x,0,z),scale,rust if i//4%2 else yellow_wall)
    bale(farm,x+.72,z-.47)
fence(farm,(-5.85,0,-10),(-5.85,0,3),22)
fence(farm,(5.85,0,-10),(5.85,0,3),22)
house(farm,'Flock owner house',(0,0,-12.5),brick,size=1.55,floors=2)
sky_shapes(farm)
farm_birds=[bird(farm,'Flock chicken',(x,0,z),white if i%3 else rust,scale=scale,angle=angle)
            for i,(x,z,scale,angle,_) in enumerate(FARM_BIRD_PATHS)]

map_set=set_root('map','#e9ba98',.46,2.8)
slab(map_set,sand,size=(24,25),center=(0,-3.4))
plots=((0,2.55,4.9,2.6),(0,-.65,4.9,3.1),(0,-5.45,6.1,5.4))
for i,(x,z,w,d) in enumerate(plots):
    solid(map_set,'Land parcel',(x,.022,z),(w,.09,d),gray if i==0 else grass,bevel=.021)
    for side in (-1,1):
        solid(map_set,'Boundary curb',(x+side*w/2,.082,z),(.061,.052,d),plaster)
        solid(map_set,'Boundary curb',(x,.082,z+side*d/2),(w,.052,.061),plaster)
solid(map_set,'Road between the households',(-3.62,.026,-2.1),(.78,.045,14),cobbles,bevel=.015)
crock(map_set,-.40,2.48)
crock(map_set,.56,2.72)
house(map_set,'Cottage on the map',(0,0,-.55),yellow_wall,size=.80,floors=1,porch=True)
house(map_set,'Farm house on the map',(0,0,-7.43),brick,size=1.15,floors=2)
for z in (-3.59,-4.87,-6.13):
    for x in (-1.93,-.64,.66,1.93):
        coop(map_set,(x,0,z),.55)
for row,z in enumerate((-2.92,-4.06,-5.34,-6.69)):
    for i,x in enumerate((-2.7,-1.30,0,1.32,2.67)):
        ellipsoid(map_set,'Chickens on the map',(x+.06*((row+i)%3-1),.135,z),(.075,.077,.050),cream)

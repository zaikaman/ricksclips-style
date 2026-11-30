"""Dulwich opening restage. All placements are in Y-up meters."""
from random import Random

performance = Path('Blender/performance.py')
exec(compile(performance.read_text(encoding='utf-8-sig'), str(performance), 'exec'))

room = grp('Garden tasting terrace')
workshop = grp('Interior / publishing desk')
SETS = {'terrace': room, 'workshop': workshop}
SET_LIGHT = {'terrace': ('#456281', .13), 'workshop': ('#456281', .16)}
practical_glow()

oak = surface('Deep oiled oak', '#352016', '#a16c40', grain=(.43,15,16), bump=.22)
cedar = surface('Worn cedar', '#342917', '#a16a3d', grain=(.48,15,18), bump=.28)
paint = surface('Petrol blue door', '#153335', '#3c726c', grain=(16,.54,17), bump=.07)
stone = surface('Garden flagstone', '#464647', '#827b70', grain=(7,10,8), bump=.30)
brick = masonry('Terrace brick', '#5e3f38', '#a3765d', '#535757')
iron = matte('Dark fittings', '#222631', .32, .65)
brass = matte('Soft aged brass', '#ba8a45', .32, .62)
silver = surface('Brushed silver', '#616673', '#d4e2e9', grain=(16,3,32), rough=.32, bump=.028, metal=.78)
linen = surface('Unbleached linen', '#7b5b50', '#b89c78', grain=(23,54,22), bump=.07)
ceramic = matte('White ceramic', '#e7dece', .22, coat=.27)
paper = surface('Warm cardstock', '#c7a980', '#f5ddaf', grain=(10,9,12), bump=.07)
cream = matte('Lettering warm white', '#f1dfbf')
greenery = [matte(f'Ivy {i}', col, .4) for i,col in enumerate(('#2c4235','#4d623f','#69814f'))]
roof_tile = surface('Handsplit roof shingles','#32343d','#676161',grain=(12,23,1.8),bump=.15)
rng = Random(7)


def planks(g, prefix, x0, y, z, count, width, height, material):
    for i in range(count):
        solid(g, prefix, (x0+i*width,y,z), (width-.006,height,.085), material, bevel=.009)


def saucer(g, x, y, z):
    round_prop(g, 'Foot ring', (x,y+.009,z), .16, .145, .018, ceramic)
    round_prop(g, 'Concave plate bed', (x,y+.026,z), .238, .20, .028, ceramic)
    obj('Raised ceramic rim', g_torus(.228,.017,48,12), ceramic, (x,y+.036,z), (-math.pi/2,0,0), g, ink=0, smooth=True)


def cloche(g, x, y, z):
    lid = grp('Serving cover', (x,y,z), parent=g)
    profile = ((.255,0),(.254,.021),(.245,.064),(.224,.113),(.179,.160),
               (.118,.193),(.059,.211),(.019,.216))
    mesh = bmesh.new()
    rings = [[mesh.verts.new((r*math.cos(i*math.tau/48),h,r*math.sin(i*math.tau/48)))
              for i in range(48)] for r,h in profile]
    for a,b in zip(rings,rings[1:]):
        for i in range(48):
            j=(i+1)%48
            mesh.faces.new((a[i],a[j],b[j],b[i]))
    mesh.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(mesh,faces=list(mesh.faces))
    obj('Spun metal shell', mesh, silver, parent=lid, ink=0, smooth=True)
    obj('Rolled metal edge', g_torus(.253,.011,48,10), silver, (0,0,0), (-math.pi/2,0,0), lid, ink=0, smooth=True)
    round_prop(lid, 'Knob stem', (0,.227,0), .025,.029,.024, iron)
    ellipsoid(lid, 'Knob top',(0,.247,0),(.049,.024,.041),brass)
    return lid


# Terrace. The fence, garden wall, open doorway, table, and near pillars occupy separate depths.
solid(room,'Ground bed',(0,-.098,.3),(13,.17,16),stone,bevel=0)
for row in range(11):
    for col in range(12):
        x=(col-5.5)*.47 + (row%2)*.23
        z=-1.75+row*.54
        solid(room,'Offset garden paver',(x,-.025+rng.uniform(-.004,.003),z),(.45,.055,.515),stone,bevel=.016)
solid(room,'Garden boundary',(.9,.46,-2.62),(8,.91,.25),brick)
planks(room,'Cedar shed boards',-2.65,1.24,-1.34,12,.18,2.48,cedar)
planks(room,'Cedar shed boards',.53,1.24,-1.34,13,.18,2.48,cedar)
solid(room,'Dark interior recess',(-.08,1.10,-1.89),(1.32,2.21,.06),iron)
solid(room,'Header',(-.04,2.16,-1.17),(1.14,.18,.15),oak,ink=.0014)
solid(room,'Cedar transom infill',(-.05,2.36,-1.25),(1.12,.30,.12),cedar,bevel=.011)
for x in (-.63,.54):
    solid(room,'Door stile',(x,1.06,-1.19),(.111,2.18,.15),oak,ink=.0015)
door = grp('Open half-glazed door',(-.58,0,-1.20),(0,-.72,0),room)
planks(door,'Painted panels',.08,.54,.03,6,.12,1.02,paint)
for x in (.01,.73):
    solid(door,'Door frame',(x,1.06,.03),(.065,2.12,.113),paint,ink=.0014)
for y in (1.11,1.62,2.08):
    solid(door,'Door cross rail',(.37,y,.031),(.75,.064,.115),paint,ink=.0014)
round_prop(door,'Brass handle',(.62,1.00,.115),.026,.028,.033,brass,turn=(math.pi/2,0,0))
solid(room,'Shed roof fascia',(0,2.48,-1.05),(6.1,.15,.13),oak)
for i in range(24):
    solid(room,'Shingled overhang',((i-11.5)*.26,2.60+rng.uniform(-.013,.013),-1.54),
          (.263,.071,1.30),roof_tile,bevel=.009,turn=(.18,0,0))
for x in (-1.82,1.87):
    solid(room,'Near timber support',(x,1.36,2.15),(.125,2.72,.146),oak,ink=.001)
solid(room,'Near crossbeam',(0,2.71,2.13),(4.1,.145,.17),oak)
for x in (-1.82,1.87):
    rod(room,'Bracket above dining area',(x,2.32,2.15),(x*.81,2.66,2.15),.027,oak)
solid(room,'Bench against shed',(-.95,.556,-.89),(.75,.10,.33),oak)
for x in (-1.19,-.72):
    solid(room,'Bench support',(x,.28,-.91),(.07,.54,.20),iron)
practical_lantern(room,(.93,2.15,-1.03),power=110)
practical_lantern(room,(-1.67,1.70,1.65),power=39,scale=.83)
light(room,'Warm light from dining side','AREA',(-1.58,2.3,2.48),215,(1,.65,.39),size=1.08,aim=(.04,1.05,.8))
light(room,'Cool dusk from garden','AREA',(1.95,3.6,-.52),265,(.44,.65,1),size=2.35,aim=(0,1,.62))
light(room,'Shed interior strip','AREA',(-.12,1.91,-1.62),55,(1,.55,.29),size=.66,aim=(.23,.83,-.94))

for side in (-1,1):
    planter=grp('Terracotta pot',(side*1.72,0,-.72+side*.28),parent=room)
    clay=matte('Old terracotta','#884f3b',.67)
    round_prop(planter,'Pot body',(0,.18,0),.21,.14,.36,clay)
    round_prop(planter,'Pot lip',(0,.355,0),.225,.222,.065,clay)
    for i in range(28):
        x,z=rng.uniform(-.32,.32),rng.uniform(-.25,.25)
        y=.38+rng.uniform(.04,.58)
        rod(planter,'Leaf stem',(0,.36,0),(x,y,z),.006,greenery[0])
        ellipsoid(planter,'Leaf',(x,y,z),(.091,.026,.048),greenery[i%3],turn=(.2,rng.uniform(-2,2),rng.uniform(-1,1)))

for i in range(39):
    y=.47+i*.050
    x=1.70+math.sin(i*.37)*.21+rng.uniform(-.19,.20)
    ellipsoid(room,'Climbing ivy',(x,y,-1.15+rng.uniform(0,.13)),(.096,.023,.053),greenery[i%3],
              turn=(rng.uniform(-.9,.9),rng.uniform(-1,1),rng.uniform(-2,2)))

solid(workshop,'Side wall',(-2.25,1.28,.48),(.13,2.56,3.7),paint)

for x in (-.55,.55):
    for z in (-.37,.37):
        solid(room,'Table leg',(x,.42,1.07+z),(.08,.84,.08),oak,ink=.0011)
solid(room,'Deep table apron',(0,.764,1.43),(1.34,.15,.065),oak)
for i in range(6):
    solid(room,'Table plank',(0,.865,.58+i*.191),(1.39,.074,.186),oak,bevel=.009)
solid(room,'Linen runner',(.08,.907,1.13),(.77,.010,1.13),linen,bevel=.004)
saucer(room,.07,.912,1.09)
lid = cloche(room,.07,.962,1.09)
arm = reaching_arm(room)
award = grp('Review card',(-.39,.931,1.26),(0,.10,-.06),room)
solid(award,'Wood review card block',(0,.112,0),(.44,.225,.036),oak,bevel=.012,ink=.0015)
solid(award,'Paper face',(0,.112,.031),(.407,.197,.007),paper,bevel=.004)
typography(award,'Review rank','LONDON  /  Nº 1',(0,.089,.036),.359,.039,iron)
star_shape = [(math.sin(i*math.pi/5)*(.024 if i%2==0 else .010),
               math.cos(i*math.pi/5)*(.024 if i%2==0 else .010),0) for i in range(10)]
for i in range(5):
    mesh=bmesh.new()
    vertices=[mesh.verts.new(p) for p in star_shape]
    bmesh.ops.triangulate(mesh,faces=[mesh.faces.new(vertices)])
    obj('Brass review star',mesh,brass,((i-2)*.061,.158,.037),parent=award,ink=0)
for x,z in ((.58,1.04),(-.57,.97)):
    round_prop(room,'Stoneware cup',(x,.968,z),.049,.034,.113,paint)
    round_prop(room,'Dark cup opening',(x,1.027,z),.043,.038,.005,iron)
    obj('Cup handle',g_torus(.021,.006,20,8),paint,(x+.053,.968,z),parent=room,ink=0)
solid(room,'Near chair back',(.91,.72,1.95),(.44,.09,.09),oak,turn=(0,-.53,0))


# The listing is staged from behind the window jamb, with context behind the laptop.
solid(workshop,'Desk room floor',(0,-.07,.6),(8,.14,7),stone,bevel=0)
solid(workshop,'Painted brickwork',(0,1.45,-1.26),(7,2.9,.14),brick)
planks(workshop,'Low wood lining',-2.8,.43,-1.12,33,.18,.86,paint)
for x in (-1.35,1.47):
    solid(workshop,'Near workshop mullion',(x,1.51,1.94),(.11,2.72,.14),oak)
for x in (-.64,.64):
    for z in (-.42,.42):
        solid(workshop,'Desk legs',(x,.445,.72+z),(.09,.89,.09),oak)
solid(workshop,'Desktop',(0,.901,.75),(1.54,.074,1.06),oak,ink=.0012)
for i in range(2):
    solid(workshop,'Shelf',(.68,1.54+i*.49,-.98),(1.17,.059,.30),oak)
    for j in range(5):
        w=.07+rng.random()*.05
        solid(workshop,'Spare notebooks',(.23+j*.18,1.67+i*.49,-.96),(w,.20,.19),linen if j%2 else paint,
              bevel=.009,turn=(0,.02*(-1)**j,.07*(-1)**j))
practical_lantern(workshop,(-.83,1.52,.88),power=52)
light(workshop,'Late sky through window','AREA',(1.2,2.58,1.32),225,(.53,.69,1),size=1.32,aim=(.04,1.03,.34))
light(workshop,'Warm kick on desk','AREA',(-1.56,2.24,1.78),110,(1,.67,.43),size=1.08,aim=(.04,.97,.72))
laptop=grp('Listing laptop',(.18,.944,.78),(0,-.08,0),workshop)
solid(laptop,'Keyboard case',(0,.018,.09),(.60,.032,.43),silver,bevel=.014,ink=.0013)
for row in range(4):
    for col in range(10):
        solid(laptop,'Keyboard key',((col-4.5)*.043,.037,-.008+row*.040),(.037,.006,.033),iron,bevel=.002)
display=grp('Tilted listing display',(0,.050,-.12),(-.20,0,0),laptop)
solid(display,'Display housing',(0,.195,0),(.60,.405,.022),iron,ink=.0014)
solid(display,'Site field',(0,.195,.016),(.558,.356,.004),mat_emit('#ddd2a8',.82),bevel=.004)
solid(display,'Listing photo block',(-.136,.203,.020),(.220,.154,.002),paint,bevel=.002)
solid(display,'Shed photo',(-.132,.192,.023),(.126,.081,.004),oak,bevel=.002)
solid(display,'Shed photo roof',(-.132,.242,.025),(.154,.022,.005),iron,bevel=.002)
typography(display,'Site','TripAdvisor',(0,.326,.025),.47,.061,iron)
typography(display,'Title','The Shed',(.131,.226,.024),.209,.044,iron)
status=grp('Listing status',(.122,.154,.028),parent=display)
solid(status,'Confirmation button',(0,0,0),(.193,.063,.006),mat_emit('#314d38',.82),bevel=.012)
typography(status,'Live status','LISTED',(0,0,.006),.151,.037,cream)
solid(workshop,'Guest book',(-.43,.952,.97),(.26,.026,.34),paper,turn=(0,-.22,0))
mouse = ellipsoid(workshop,'Mouse beside the computer',(-.25,.956,.80),(.044,.019,.065),iron)
rod(workshop,'Mouse lead',(-.25,.953,.74),(-.12,.953,.62),.004,iron)
click_arm = reaching_arm(workshop)

MOVING_OBJECTS = [lid, arm[0], status, click_arm[0], mouse]

# Y up, in meters. Service surfaces and grip origins share the same dimensions.
from math import cos, sin, pi

RNG = random.Random(1896)
FONT = 'C:/Windows/Fonts/georgiab.ttf'
SETS, SET_LIGHT = {}, {}

boards = surface('Waxed quarter-sawn oak', '#4e2c24', '#9c6341', grain=(.38,14,16), bump=.17)
planks = surface('Scuffed floor oak', '#553633', '#997557', grain=(15,.55,16), bump=.18)
paint = surface('Dark petrol milk paint', '#133932', '#4c7664', grain=(12,17,.61), bump=.12)
brick = masonry('Pressed terracotta', '#76463b', '#ad7052', '#614638', width=.31,height=.12)
plaster = surface('Honey distemper', '#907052', '#d4ad78', grain=(6,6,6), bump=.14)
paper = surface('Letterpress rag paper', '#bca485', '#f7dfad', grain=(7,7,7), bump=.09)
brass = matte('Patinated brass', '#bc8a41', .30,.68)
dark = matte('Japan-black iron', '#2b2526', .46,.35)
ruby = matte('Claret velvet', '#743834', .93)
navy = matte('Slate blue', '#374a65', .64)
ivory = matte('Ivory lettering', '#f4deb1', .55)
china = matte('Blue-white hotel china', '#e1ddc7', .24,0,.28)
rim = matte('Cobalt underglaze', '#305681', .26)
ink = matte('Letterpress ink', '#3d2924', .81)
crust = surface('Baked bread crust', '#91603c', '#cd9654', grain=(19,27,24), scale=7,bump=.19)
crumb = surface('Stale bread crumb', '#b79764', '#ebcd96', grain=(13,22,18), scale=7,bump=.24)
mold = matte('Sage flecks on crust', '#87916a', .94)
stamp = matte('Fired brick maker mark', '#884a3a', .92)
ham = surface('Dried ham', '#6e443b', '#ae6652', grain=(7,17,12), bump=.13)
firebrick = surface('Pitted salmon firebrick', '#7c3e32', '#ba684e', grain=(8,9,8), scale=6,bump=.28)
amber = matte('Amber beer', '#c17928', .28,0,.34)
foam = matte('Fresh beer foam', '#f8dfb6', .55)
gas = mat_emit('#ffc078',4.7)
window_glow = mat_emit('#9bc8e7',.85)

TABLE_TOP = .82
PLATE_RADIUS = .179
PLATE_WELL = .029
PLATE_LEFT = (-.75,TABLE_TOP,1.38)
PLATE_RIGHT = (.75,TABLE_TOP,1.38)
BEER_BASE = (.99,TABLE_TOP,1.68)
FIGHT_BASE = (.65,TABLE_TOP+PLATE_WELL,1.36)
GLASS_RADIUS = .071
BREAD_HALF_WIDTH = .088
BREAD_HALF_DEPTH = .091
BREAD_Y = .027


def set_root(name, sky='#778aa0', environment=.41):
    root = grp(name)
    SETS[name], SET_LIGHT[name] = root, (sky,environment)
    return root


def revolved(parent, name, profile, mat, segments=36):
    mesh = bmesh.new()
    rings = [[mesh.verts.new((r*cos(i*2*pi/segments), y, r*sin(i*2*pi/segments)))
              for i in range(segments)] for r,y in profile]
    for a,b in zip(rings,rings[1:]):
        for i in range(segments):
            j = (i+1) % segments
            mesh.faces.new((a[i],b[i],b[j],a[j]))
    bmesh.ops.recalc_face_normals(mesh, faces=list(mesh.faces))
    return obj(name,mesh,mat,(0,0,0),parent=parent,ink=0,smooth=True)


def panel(parent, name, text, position, width, height, fill=paint, letters=ivory):
    group = grp(name,position,parent=parent)
    solid(group,'Beveled backing',(0,0,0),(width,height,.045),boards)
    solid(group,'Inset field',(0,0,.026),(width-.044,height-.038,.014),fill,bevel=.008)
    typography(group,'Lettering',text,(0,0,.035),width-.083,height*.62,letters,font=FONT,extrusion=.0006)
    return group


def sash(parent, x, y, w, h, z=-.79):
    root = grp('Counterweighted sash',(x,y,z),parent=parent)
    solid(root,'Daylight outside',(0,0,-.022),(w,h,.026),window_glow,bevel=.003)
    for xx in (-w/2,0,w/2):
        solid(root,'Sash stile',(xx,0,.018),(.045,h+.045,.065),paint,bevel=.006)
    for yy in (-h/2,0,h/2):
        solid(root,'Sash rail',(0,yy,.020),(w+.045,.045,.066),paint,bevel=.006)
    solid(root,'Projecting sill',(0,-h/2-.037,.056),(w+.18,.052,.177),boards)
    return root


def burner(parent, name, x, y, z, power):
    base = grp(name,(x,y,z),parent=parent)
    round_prop(base,'Gas fitting',(0,-.036,0),.033,.063,.075,brass)
    revolved(base,'Milk glass shade',[(.033,-.023),(.104,-.018),(.116,.008),(.086,.095),(.043,.127),(.031,.13)],china,28)
    flame = ellipsoid(base,'Gas flame',(0,.049,0),(.027,.050,.028),gas)
    light(base,'Gaslight pool','POINT',(0,.012,.015),power,(1,.60,.34),size=.12)
    return flame


def stage_lights(parent, center, warm=590, cool=375):
    x,y,z = center
    light(parent,'Soft daylight key','AREA',(x-2.2,y+2.4,z+2.4),warm,(1,.86,.69),size=2.5,aim=center)
    light(parent,'Cool window edge','AREA',(x+2.04,y+1.6,z-1.65),cool,(.51,.74,1),size=1.4,aim=center)
    light(parent,'Neutral bounce','AREA',(x+.9,y+1.5,z+2.85),95,(.88,.95,1),size=3.0,aim=center,shadow=False)


def table(parent, name, x, z):
    base = grp(name,(x,0,z),parent=parent)
    for index in range(5):
        solid(base,'Seamed top',(0,TABLE_TOP-.033,(index-2)*.202),(1.25,.066,.200),boards,bevel=.009)
    for xx in (-.521,.521):
        for zz in (-.387,.387):
            round_prop(base,'Turned oak leg',(xx,.388,zz),.044,.036,.776,boards)
            round_prop(base,'Brass foot ring',(xx,.07,zz),.043,.043,.025,brass)
        solid(base,'End apron',(xx,.735,0),(.055,.111,.812),paint)
    for zz in (-.421,.421):
        solid(base,'Long apron',(0,.735,zz),(1.155,.111,.051),paint)
    return base


def china_plate(parent, name, loc):
    base = grp(name,loc,parent=parent)
    round_prop(base,'Unglazed support foot',(0,.009,0),.101,.098,.018,china,segments=42)
    r = PLATE_RADIUS
    revolved(base,'Shallow porcelain well',[
        (.0002,PLATE_WELL),(.128,PLATE_WELL),(.159,.045),(r,.049),
        (r,.038),(.154,.030),(.118,.017),(.0002,.017)],china,50)
    revolved(base,'Blue double-fired stripe',[(r-.007,.0487),(r-.0048,.0492),(r-.002,.0494)],rim,50)
    return base


def bread_shape(parent, name, position, thick):
    # The top crown and squared crumb give the prop a recognizable silhouette in profile.
    outline = [(-.079,-.090),(.078,-.090),(.086,-.079),(.082,.022),(.090,.040),
               (.087,.059),(.068,.077),(.040,.091),(-.036,.091),(-.067,.080),
               (-.089,.061),(-.090,.039),(-.082,.023),(-.087,-.079)]
    mesh = bmesh.new()
    sides = [[mesh.verts.new((x,y,z)) for x,z in outline] for y in (0,thick)]
    mesh.faces.new(sides[0])
    mesh.faces.new(sides[1])
    for i in range(len(outline)):
        j = (i+1) % len(outline)
        mesh.faces.new((sides[0][i],sides[0][j],sides[1][j],sides[1][i]))
    edges = list(mesh.edges)
    bmesh.ops.bevel(mesh,geom=edges,offset=.004,segments=2,affect='EDGES')
    bmesh.ops.recalc_face_normals(mesh,faces=list(mesh.faces))
    baked = obj(name,mesh,crust,position,parent=parent,ink=0)
    baked.data.materials.append(crumb)
    for face in baked.data.polygons:
        if abs(face.normal.y) > .95:
            face.material_index = 1
    return baked


def sandwich(parent, name, position, masonry_filling=False, old=False):
    root = grp(name,position,parent=parent)
    brick_height = .053 if masonry_filling else .009
    bread_shape(root,'Heel slice',(0,0,0),BREAD_Y)
    filling_y = BREAD_Y
    if masonry_filling:
        solid(root,'Literal solid clay brick',(0,filling_y+brick_height/2,0),
              (.155,brick_height,.144),firebrick,bevel=.005)
        typography(root,'Pressed kiln mark','N.Y.',(0,filling_y+brick_height*.47,.0724),
                   .069,.019,stamp,font=FONT,extrusion=.0004)
    else:
        solid(root,'Pressed ham',(0,filling_y+brick_height/2,0),
              (.158,brick_height,.156),ham,bevel=.004)
    crown_y = filling_y+brick_height
    crown = bread_shape(root,'Crown slice',(0,crown_y,0),BREAD_Y)
    for index in range(23):
        x,z = RNG.uniform(-.064,.063), RNG.uniform(-.064,.062)
        size = RNG.uniform(.0014,.0042)
        ellipsoid(root,'Open crumb grain',(x,crown_y+BREAD_Y-.0005,z),
                  (size,.001,size*.7),mold if old and index%4==0 else crust,
                  resolution=(8,5))
    if old:
        for dx,dz,s in [(.042,-.042,.011),(.051,-.038,.007),(.039,-.031,.006),(-.051,.023,.007)]:
            ellipsoid(root,'Stale crust mark',(dx,crown_y+BREAD_Y,dz),(s,.0017,s*.68),mold)
    return root,crown


def pint(parent):
    root = grp('Dimpled pint with a solid amber body',BEER_BASE,parent=parent)
    round_prop(root,'Pressed foot',(0,.008,0),.066,.063,.016,china)
    round_prop(root,'Beer and tinted glass',(0,.086,0),GLASS_RADIUS,.061,.143,amber,segments=40)
    round_prop(root,'Cream foam',(0,.161,0),.070,.067,.018,foam,segments=40)
    for i in range(19):
        angle = 2*pi*i/19
        ellipsoid(root,'Raised glass flute',(.065*cos(angle),.083,.065*sin(angle)),(.008,.06,.008),amber)
    for i in range(15):
        angle = 2*pi*i/15
        ellipsoid(root,'Foam bead',(.054*cos(angle),.170,.054*sin(angle)),(.014,.007,.014),foam)
    for i in range(14):
        angle = (-1.35+2.70*i/13)
        ellipsoid(root,'Heavy glass loop',(.076+.048*cos(angle),.088+.061*sin(angle),0),
                  (.012,.013,.012),amber)
    return root


def bottle(parent, position, mat, size):
    root = grp('Corked bottle',position,parent=parent)
    root.scale = (size,size,size)
    revolved(root,'Molded bottle',[(.036,0),(.041,.012),(.041,.132),(.020,.168),(.015,.179),
             (.015,.222),(.020,.224),(.020,.237),(.014,.238)],mat,16)
    round_prop(root,'Cork',(0,.238,0),.013,.014,.021,boards)
    solid(root,'Paper label',(0,.083,.037),(.045,.066,.009),paper,bevel=.005)


saloon = set_root('saloon')
solid(saloon,'Plaster back wall',(0,1.73,-.95),(7.4,3.46,.17),plaster)
for x in (-3.69,3.69):
    solid(saloon,'Side wall',(x,1.73,1.3),(.14,3.46,4.7),brick)
solid(saloon,'Ceiling',(0,3.44,1.9),(7.4,.10,6.1),boards)
for i in range(38):
    solid(saloon,'Planed plank',((i-18.5)*.193,-.045,1.52),(.190,.09,5.5),planks,bevel=.003)
for i in range(26):
    solid(saloon,'Beaded wainscot',((i-12.5)*.281,.51,-.837),(.275,1.017,.08),paint,bevel=.004)
solid(saloon,'Chair rail',(0,1.051,-.79),(7.30,.09,.14),boards)
solid(saloon,'Crown rail',(0,3.24,-.81),(7.30,.13,.17),boards)
for x in (-2.48,2.39):
    sash(saloon,x,1.95,.92,1.12)
    for xx in (x-.52,x+.52):
        for i in range(4):
            solid(saloon,'Pleated claret drape',(xx+.029*(i-1.5),1.98,-.736),(.043,1.31,.074),ruby)
    rod(saloon,'Curtain rod',(x-.64,2.67,-.70),(x+.64,2.67,-.70),.023,brass)

solid(saloon,'Back-bar counter',(0,1.023,-.28),(3.62,.119,.63),boards)
solid(saloon,'Paneled cabinet',(0,.522,-.42),(3.51,1.00,.39),paint)
for x in (-1.65,-1.10,-.55,0,.55,1.10,1.65):
    solid(saloon,'Cabinet reeded stile',(x,.51,-.188),(.077,.88,.083),boards)
for y in (1.26,1.68,2.09):
    solid(saloon,'Bottle shelf',(0,y,-.64),(2.80,.054,.33),boards)
    for i in range(11):
        bottle(saloon,((i-5)*.24+RNG.uniform(-.039,.039),y+.027,-.60),
               (amber,navy,paint,ruby)[RNG.randrange(4)],RNG.uniform(.70,1.36))
panel(saloon,'Main saloon notice','SUNDAY TABLE SERVICE',(0,2.52,-.72),1.75,.24)
panel(saloon,'Guesthouse direction','ROOMS UPSTAIRS',(1.98,2.71,-.72),1.38,.22)
clock = grp('Pendulum clock',(0,2.94,-.778),parent=saloon)
round_prop(clock,'Brass bezel',(0,0,0),.135,.135,.044,brass,turn=(pi/2,0,0),segments=42)
round_prop(clock,'Enamel face',(0,0,.026),.115,.115,.019,china,turn=(pi/2,0,0),segments=42)
for i in range(12):
    solid(clock,'Hour tick',(.088*sin(i*pi/6),.088*cos(i*pi/6),.038),(.006,.014,.004),ink,
          turn=(0,0,-i*pi/6),bevel=.001)
clock_hand = solid(clock,'Minute hand',(0,.027,.042),(.008,.067,.007),ink,bevel=.002)
lamps = []
for x in (-1.8,1.8):
    rod(saloon,'Pendant stem',(x,2.75,1.37),(x,3.43,1.37),.019,brass)
    lamps.append(burner(saloon,'Pendant gas flame',x,2.66,1.37,54))
stage_lights(saloon,(0,1.16,1.35))
for i,x in enumerate((-.76,.76),1):
    table(saloon,f'Saloon table {i}',x,1.56)
    panel(saloon,'Table number',str(i),(x,.742,2.006),.182,.112,navy)

service_plate = china_plate(saloon,'Traveling plate',PLATE_LEFT)
rounds_sandwich,_ = sandwich(service_plate,'Stale traveling sandwich',(0,PLATE_WELL,0),old=True)
brick_plate = china_plate(saloon,'Show brick plate',PLATE_RIGHT)
brick_sandwich,brick_crown = sandwich(brick_plate,'Brick showpiece',(0,PLATE_WELL,0),masonry_filling=True)
fight_plate = china_plate(saloon,'Brooklyn table plate',(FIGHT_BASE[0],TABLE_TOP,FIGHT_BASE[2]))
fight_sandwich,_ = sandwich(saloon,'Brooklyn customer sandwich',FIGHT_BASE)
beer = pint(saloon)
other_beer = grp('Second customer beer',parent=saloon)
round_prop(other_beer,'Amber half-pint',(-1.014,TABLE_TOP+.072,1.77),.060,.060,.144,amber)
round_prop(other_beer,'Half-pint head',(-1.014,TABLE_TOP+.147,1.77),.058,.058,.021,foam)
bartender_arm, customer_arm, officer_arm = (reaching_arm(saloon) for _ in range(3))

# A quiet upstairs insert replaces the saloon's horizontal lines with a tall lodging room.
lodging = set_root('lodging', '#6b819b',.46)
solid(lodging,'Wallpapered wall',(0,1.60,-.82),(6.20,3.2,.15),plaster)
for index in range(25):
    solid(lodging,'Wallpaper narrow stripe',((index-12)*.24,1.78,-.741),(.032,2.76,.012),ruby,bevel=.002)
solid(lodging,'Floor',(0,-.09,1.5),(6.2,.18,6.0),planks)
solid(lodging,'Dado',(0,.21,-.70),(6.2,.41,.13),paint)
sash(lodging,-.95,1.98,.95,1.14,-.733)
for i,x in enumerate((-.86,.83)):
    base = grp('Narrow furnished bed',(x,0,1.03+i*.11),parent=lodging)
    solid(base,'Mattress',(0,.43,.0),(.69,.21,1.68),paper)
    solid(base,'Wool counterpane',(0,.55,.22),(.70,.07,1.22),ruby if i==0 else navy)
    solid(base,'Pillow',(0,.57,-.58),(.60,.105,.33),china,bevel=.047)
    for xx in (-.378,.378):
        for zz in (-.90,.90):
            round_prop(base,'Brass bed post',(xx,.43,zz),.034,.034,.86,brass)
            ellipsoid(base,'Bed finial',(xx,.883,zz),(.046,.046,.046),brass)
    for zz in (-.90,.90):
        rod(base,'Bed rail',(-.378,.71,zz),(.378,.71,zz),.023,brass)
panel(lodging,'Room plate','GUEST ROOM No. 10',(.67,2.09,-.70),1.13,.22,navy)
stage_lights(lodging,(0,.98,1.0),warm=509,cool=420)

street = set_root('street','#799eba',.58)
solid(street,'Brownstone frontage',(0,1.83,-.88),(7.4,3.66,.21),brick)
solid(street,'Pavement',(0,-.076,1.75),(7.5,.15,7.2),plaster)
for i in range(12):
    for j in range(3):
        solid(street,'Paving flag',((i-5.5)*.60,-.021,j*.56-.085),(.59,.043,.55),
              (plaster,navy,planks)[(i+j)%3],bevel=.007)
for x in (-1.75,1.78):
    sash(street,x,1.47,.92,1.33,-.756)
solid(street,'Painted entry lining',(0,1.06,-.731),(1.10,2.11,.072),paint)
solid(street,'Recessed entry door',(0,1.05,-.671),(.86,1.98,.039),boards)
for x in (-.54,.54):
    solid(street,'Cast-iron door post',(x,1.06,-.615),(.09,2.15,.13),dark)
for y in (.44,1.42):
    solid(street,'Door raised panel',(0,y,-.636),(.66,.61,.025),paint)
round_prop(street,'Brass door knob',(.30,1.01,-.606),.034,.034,.043,brass,turn=(pi/2,0,0))
street_sign = panel(street,'Swappable trade sign','SALOON',(0,2.47,-.653),2.03,.33,paint)
street_hotel = panel(street,'Hotel trade sign','HOTEL',(0,2.47,-.653),2.03,.33,navy)
street_police = panel(street,'Police sign','POLICE STATION',(0,2.47,-.653),2.03,.33,navy)
street_law = grp('Sunday notice',(0,0,0),parent=street)
panel(street_law,'Sunday sale notice','NO SUNDAY SALES',(0,1.43,-.565),1.07,.240,paper,ink)
panel(street_law,'Law heading','RAINES LAW · 1896',(0,1.68,-.564),.98,.20,ruby)
stage_lights(street,(0,1.1,.55),warm=725,cool=290)

MOVING_OBJECTS = [service_plate,brick_plate,fight_plate,fight_sandwich,beer,other_beer,clock_hand,
                  street_sign,street_hotel,street_police,street_law,*lamps,
                  bartender_arm[0],customer_arm[0],officer_arm[0]]

# The full-cut look pass. Keep the original contact geometry and replace the staging around it.
from pathlib import Path
lighting = Path('Blender/lighting.py')
exec(compile(lighting.read_text(encoding='utf-8'), str(lighting), 'exec'))

dark_oak = surface('Smoked oak', '#21150f', '#523122', grain=(.38,14,20), bump=.10)
black_iron = matte('Graphite iron', '#242733', .36, .54)
soft_stone = surface('Worn brownstone step','#4a403f','#a5846a',grain=(7,11,6),bump=.15)
blue_brick = masonry('Old blue-black precinct brick','#334057','#655b63','#39455b',width=.31,height=.116)
blue_stone = surface('Blue wet paving','#283347','#626572',grain=(4,11,4),bump=.12,rough=.43)
warm_glass = mat_emit('#ffd997',4.2)
cold_glass = mat_emit('#7398b4',.62)

def light_pass(parent, levels):
    for lamp in parent.children:
        if lamp.type=='LIGHT':
            for prefix,energy,size in levels:
                if lamp.name.startswith(prefix):
                    lamp.data.energy = energy
                    if lamp.data.type=='AREA':
                        lamp.data.size = size

light_pass(saloon,[('Soft daylight',228,1.43),('Cool window',285,1.12),('Neutral bounce',27,2.5)])
light_pass(lodging,[('Soft daylight',101,1.50),('Cool window',69,1.15),('Neutral bounce',33,2.5)])
light_pass(street,[('Soft daylight',264,3.1),('Cool window',186,1.8),('Neutral bounce',45,3.)])
SET_LIGHT.update(saloon=('#667c9d',.17),lodging=('#6b819b',.19),street=('#719fc5',.27))

# Deep frames interrupt the back wall. Near timber sits beyond the ends of both tables.
for x in (-1.73,1.62):
    solid(saloon,'Chamfered back-bar post',(x,1.61,-.42),(.14,3.2,.22),dark_oak,ink=.00125)
    solid(saloon,'Carved post collar',(x,2.38,-.40),(.21,.11,.25),dark_oak)
    solid(saloon,'Brass foot guard',(x,.24,-.32),(.161,.39,.03),brass,bevel=.005)
for x in (-1.68,1.80):
    solid(saloon,'Near booth spine',(x,1.08,2.39),(.09,2.14,.13),dark_oak,ink=.00125)
    solid(saloon,'Near booth cap',(x,1.05,2.37),(.16,.08,.18),boards)
for y in (1.09,1.57,2.00):
    solid(saloon,'Back counter brass line',(0,y,-.43),(3.38,.019,.025),brass,bevel=.004)
for x in (-.95,.95):
    solid(saloon,'Back-bar pedestal',(x,.38,-.095),(.23,.64,.13),dark_oak,bevel=.02)
light(saloon,'Warm pool across first table','AREA',(-1.32,2.73,1.72),140,(1,.60,.30),size=.83,aim=(-.43,.89,1.37))
light(saloon,'Warm pool across second table','AREA',(1.97,2.83,2.17),121,(1,.75,.46),size=.99,aim=(.82,1.02,1.23))
light(saloon,'Blue side through a sash','AREA',(-2.58,2.26,-.44),239,(.40,.69,1),size=.85,aim=(-.71,1.05,1.16))
light(saloon,'Amber shelf wash','AREA',(1.67,2.13,-.29),49,(1,.55,.23),size=.77,aim=(.39,1.62,-.61))
practical_lantern(saloon,(-1.63,1.69,.12),power=29,scale=.9)
rod(saloon,'High pendant stem',(-.56,2.72,.63),(-.56,3.44,.63),.018,brass)
round_prop(saloon,'Wide copper pendant',(-.56,2.65,.63),.064,.155,.135,brass,ink=.001)
ellipsoid(saloon,'Lit underside of pendant',(-.56,2.572,.63),(.133,.017,.133),warm_glass)
beam,dining_haze = haze_spot(saloon,'Dining pendant beam',(-.56,2.55,.63),(-.17,.58,1.07),
          fog_center=(-.45,1.30,1.03),fog_size=(4.2,2.72,3.4),power=71,angle=41,density=.021)

# Lodging depth with a raked stair rail and a window palette distinct from the saloon.
for x in (-1.85,1.85):
    solid(lodging,'Corner return',(x,1.6,.40),(.10,3.2,2.4),plaster,bevel=.018)
    solid(lodging,'Dark corner stile',(x,1.53,-.63),(.11,3.16,.11),dark_oak,bevel=.012)
front_rail = grp('Edge of stairs',(-1.31,0,2.38),parent=lodging)
rod(front_rail,'Slanted rail',(-.31,.75,0),(.25,1.29,0),.046,dark_oak)
for i in range(6):
    x=-.28+i*.10
    rod(front_rail,'Turned stair baluster',(x,.14,0),(x,.78+i*.083,0),.018,brass)
solid(lodging,'Bedside table',(.04,.32,.29),(.38,.64,.40),dark_oak)
solid(lodging,'Bedside drawer',(.04,.55,.505),(.29,.14,.035),boards)
round_prop(lodging,'Drawer pull',(.04,.56,.527),.02,.016,.026,brass,turn=(pi/2,0,0))
practical_lantern(lodging,(.04,.78,.29),power=48,scale=.91)
light(lodging,'Cool window wash','AREA',(-.93,2.11,-.42),196,(.51,.72,1),size=.89,aim=(.53,.64,1.04))
light(lodging,'Warm sill edge','AREA',(1.15,2.42,1.55),46,(1,.57,.33),size=.9,aim=(.27,1.12,.03))
solid(lodging,'Room door casing',(.84,1.27,-.71),(1.07,2.39,.15),dark_oak,bevel=.019)
solid(lodging,'Room door',(.84,1.20,-.61),(.87,2.17,.067),paint,bevel=.014)
for y in (.64,1.55):
    solid(lodging,'Room door panel',(.84,y,-.561),(.66,.63,.034),paint,bevel=.018)
round_prop(lodging,'Room knob',(1.15,1.03,-.54),.035,.03,.036,brass,turn=(pi/2,0,0))
for obj_ in lodging.children:
    if obj_.name.startswith('Room plate'):
        obj_.location.y = 1.96
        obj_.location.z = -.524

# Storefront next door. The law notice hangs on a real rail.
solid(street,'Storefront extension',(3.69,1.84,-.89),(2.78,3.70,.22),brick)
for x in (-2.79,-1.23,1.18,2.22,3.55):
    solid(street,'Projected limestone pilaster',(x,1.64,-.61),(.16,3.28,.19),soft_stone,bevel=.013)
    solid(street,'Pilaster foot',(x,.23,-.57),(.26,.46,.26),soft_stone)
solid(street,'Stone string course',(.69,2.94,-.59),(8.5,.12,.34),soft_stone,bevel=.015)
solid(street,'Hotel architrave',(2.86,1.04,-.69),(1.18,2.20,.12),dark_oak,bevel=.015)
solid(street,'Hotel door',(2.86,1.08,-.596),(.96,2.12,.058),paint)
for x in (2.64,3.08):
    solid(street,'Hotel raised door panel',(x,1.12,-.555),(.39,1.73,.047),navy,bevel=.024)
round_prop(street,'Hotel brass escutcheon',(2.57,1.04,-.51),.039,.032,.032,brass,turn=(pi/2,0,0))
street_hotel.location.x = 2.87
street_hotel.location.y = 2.49
solid(street,'Hotel step',(2.86,.082,-.38),(1.31,.165,.53),soft_stone,bevel=.017)
solid(street,'Saloon step',(0,.072,-.37),(1.35,.145,.52),soft_stone,bevel=.017)
solid(street,'Stone curb',(0,.065,1.67),(9.2,.132,.18),soft_stone,bevel=.017)
for x in (-1.59,1.39,3.59):
    round_prop(street,'Curb bollard',(x,.302,1.47),.055,.077,.60,black_iron,ink=.001)
    ellipsoid(street,'Ball cap',(x,.62,1.47),(.067,.071,.067),black_iron)
panel(street,'Street name','BROOKLYN',(-.50,2.82,-.589),.92,.18,navy)
rod(street,'Notice pivot stem',(-.55,1.82,-.543),(.55,1.82,-.543),.016,black_iron)
street_law.location = (0,1.82,-.536)
for child in street_law.children:
    child.location -= Vector(street_law.location)
light(street,'Street sun','SUN',(-3,5,3),2.05,(1,.81,.57),size=.035,aim=(1,1,-.4))

# The messenger crosses a different facade at dusk.
precinct = set_root('precinct','#45617e',.22)
solid(precinct,'Precinct foundation',(0,-.094,1.50),(7.5,.19,7.7),blue_stone)
solid(precinct,'Deep brick wall',(0,1.79,-.95),(7.0,3.58,.22),blue_brick)
solid(precinct,'Stone base course',(0,.30,-.72),(7.0,.55,.25),blue_stone,bevel=.02)
solid(precinct,'Precinct surround',(.40,1.22,-.70),(1.53,2.39,.21),blue_stone,bevel=.028)
solid(precinct,'Lintel',(.40,2.40,-.57),(1.64,.21,.28),soft_stone)
solid(precinct,'Recessed blue door',(.40,1.18,-.548),(1.13,2.18,.09),navy)
for x in (.14,.66):
    solid(precinct,'Tall door inset',(x,1.24,-.483),(.42,1.65,.067),dark_oak,bevel=.017)
    solid(precinct,'Amber door glass',(x,1.53,-.444),(.32,.66,.027),mat_emit('#ba7b3b',1.15))
for y in (1.45,1.65):
    solid(precinct,'Grille across glass',(.40,y,-.412),(1.04,.033,.031),black_iron,bevel=.002)
for i in range(3):
    solid(precinct,'Worn step',(.40,.041+i*.054,-.23-i*.10),(1.53-i*.09,.085,.81-i*.17),blue_stone)
panel(precinct,'Precinct lintel lettering','POLICE STATION',(.40,2.63,-.56),1.86,.25,navy)
for x in (-2.12,2.01):
    solid(precinct,'Sunk window surround',(x,1.66,-.675),(.85,1.20,.30),blue_stone)
    solid(precinct,'Window reflective glass',(x,1.67,-.505),(.64,.95,.025),cold_glass)
    for xx in (x-.18,x,x+.18):
        solid(precinct,'Iron window bar',(xx,1.67,-.457),(.023,.99,.029),black_iron)
    solid(precinct,'Corbel below window',(x,1.10,-.47),(.94,.125,.32),soft_stone)
practical_lantern(precinct,(1.34,1.89,-.45),power=95,scale=1.14)
for row in range(5):
    for col in range(10):
        solid(precinct,'Offset wet paving',((col-4.5)*.51+.23*(row%2),-.026,.11+row*.39),
              (.504,.052,.382),blue_stone,bevel=.006)
light(precinct,'Blue dusk key','AREA',(-2.7,3.37,2.70),324,(.46,.66,1),size=1.93,aim=(.03,1.1,.65))
light(precinct,'Amber glass spill','AREA',(1.1,1.87,-.18),104,(1,.59,.29),size=.86,aim=(.42,.76,.62))
practical_glow(threshold=2.1,strength=.16,size=.24)

MOVING_OBJECTS += [dining_haze]

# Original Dulwich sets built in the kit's Y-up coordinate space.
from math import cos, sin, pi, sqrt

SETS = {}
ACTORS = {}
PROPS = {}
SET_LIGHT = {}
FONT = 'C:/Windows/Fonts/georgiab.ttf'
SANS = 'C:/Windows/Fonts/arialbd.ttf'
RNG = random.Random(216)

timber = surface('Honey cedar, long grain', '#5e3821', '#9b6742', grain=(.47, 13, 12), bump=.16)
upright = surface('Weathered upright cedar', '#47301e', '#a17345', grain=(15, 17, .22), bump=.26)
endwood = surface('Squared old oak', '#3a221a', '#795036', grain=(.26, 16, 15), bump=.19)
pine = surface('Cut pine', '#735137', '#aa805c', grain=(.43, 12, 14), bump=.12)
floorwood = surface('Warm pine floorboards', '#68482f', '#99754c', grain=(17, .26, 14), bump=.22)
teal = surface('Oxidized sage paint', '#263f35', '#587866', grain=(13, 19, .5), bump=.17)
cream = surface('Aged white enamel', '#9b8b72', '#e2d0ab', grain=(4, 4, 4), bump=.06, rough=.38)
slate = surface('Blue slate', '#2f343b', '#575e67', grain=(5, 5, 5), bump=.15)
stone = surface('Old garden flags', '#584c3d', '#998c73', grain=(6, 6, 7), bump=.27)
dirt = surface('Dark wet garden soil', '#342b20', '#6d5740', grain=(6, 6, 5), scale=5, bump=.35, rough=.94)
grass = surface('Dulwich summer grass', '#2f4627', '#73814a', grain=(7, 8, 2), scale=4.1, bump=.28, rough=.96)
terra = surface('Terracotta clay', '#713924', '#b1694c', grain=(8, 8, 8), bump=.15)
paper = surface('Uncoated cream paper', '#b8a78a', '#eadab6', grain=(8, 8, 8), scale=8, bump=.065, rough=.88)
plaster = surface('Rough cream plaster', '#765d45', '#b39b78', grain=(4, 4, 4), scale=6, bump=.27, rough=.88)
brick = masonry('Dulwich stock brick', '#826349', '#a67c58', '#615443')
tile = masonry('Glazed subway tile', '#4f7067', '#7d9b85', '#574d3f', width=.28, height=.137, rough=.35)
iron = matte('Blackened steel', '#322a27', .38, .52)
steel = surface('Brushed stainless steel', '#8f969a', '#bcb9ad', grain=(.23, 30, 25), bump=.06, rough=.27, metal=.76)
brass = matte('Old brass', '#b48135', .30, .67)
ceramic = matte('Ivory china', '#ded1b5', .27, 0, .22)
maroon = matte('Burgundy cloth', '#683b35', .84)
coal = matte('Charcoal black', '#281f1c', .55)
green = matte('Ink green', '#335145', .52)
red = matte('Paprika red', '#a35038', .52)
gold = matte('Warm gold', '#c98e3a', .30, .58)
bulb = mat_emit('#ffac53', 4.8)
screen = mat_emit('#9fc8a9', .83)
ink = matte('Letterpress umber', '#382e25', .8)


def new_set(key, sky, environment):
    parent = grp(key)
    SETS[key] = parent
    SET_LIGHT[key] = (sky, environment)
    return parent


def plate3(parent, name, x, y, z, radius=.25):
    p = grp(name, (x,y,z), parent=parent)
    round_prop(p, 'Glazed foot', (0,.012,0), radius*.58, radius*.57, .024, ceramic, segments=40)
    rings = [(0,.030),(.60,.031),(.77,.048),(.94,.065),(1,.064),(1.01,.052),(.93,.033),(.71,.023),(0,.021)]
    lathe(p,'Raised china rim', (0,0,0), [(rr*radius,h) for rr,h in rings], ceramic, 56)
    return p


def lathe(parent, name, loc, profile, mat, count=48):
    bm = bmesh.new()
    rings = [[bm.verts.new((max(.001, r) * cos(i*2*pi/count), h,
                           max(.001, r) * sin(i*2*pi/count))) for i in range(count)] for r,h in profile]
    for a,b in zip(rings,rings[1:]):
        for i in range(count):
            j=(i+1)%count
            bm.faces.new((a[i],b[i],b[j],a[j]))
    bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
    return obj(name,bm,mat,loc,parent=parent,ink=0,smooth=True)


def silver_cover(parent, x, y, z, radius=.29):
    g=grp('Serving cover pivot', (x,y,z), parent=parent)
    shell=[(radius*sqrt(max(0,1-(i/16)**2)),.018+i*.0115) for i in range(17)]
    lathe(g,'Spun stainless dome',(0,0,0),[(radius,.0),*shell],steel,56)
    round_prop(g,'Polished rim',(0,.011,0),radius*1.02,radius*1.02,.019,brass,segments=52)
    round_prop(g,'Lid knob',(0,.213,0),.057,.045,.027,brass)
    ellipsoid(g,'Top handle',(0,.237,0),(.056,.024,.056),iron)
    return g


def table3(parent, name, x, z, width, depth, top=.85, mat=pine):
    g=grp(name,(x,0,z),parent=parent)
    for i in range(6):
        solid(g,'Tongue and groove tabletop',(0,top,(i-2.5)*depth/6),
              (width,.067,depth/6-.0028),mat,bevel=.011)
    for sx in (-1,1):
        for sz in (-1,1):
            p=(sx*(width*.5-.105), (top-.04)/2, sz*(depth*.5-.105))
            solid(g,'Tapered stained leg',p,(.075,top-.04,.075),endwood)
            solid(g,'Worn brass shoe',(p[0],.043,p[2]),(.084,.07,.084),brass,bevel=.008)
        solid(g,'Apron cross rail',(sx*(width*.5-.10),top-.099,0),(.07,.114,depth-.16),endwood)
    for sz in (-1,1):
        solid(g,'Apron face',(0,top-.107,sz*(depth*.5-.085)),(width-.16,.138,.068),endwood)
    return g


def seat(parent,x,z,turn=0):
    g=grp('Folding bistro chair',(x,0,z),(0,turn,0),parent)
    for xx in (-.17,.17):
        rod(g,'Folded steel stile',(xx,.03,-.15),(xx,.87,.21),.017,iron)
        rod(g,'Crossed steel legs',(xx,.03,.18),(xx,.45,-.16),.016,iron)
    for y in (.73,.82):
        solid(g,'Steam bent chair back',(0,y,.18),(.38,.064,.033),teal,bevel=.011)
    for i in range(4):
        solid(g,'Seat slat',(0,.46,i*.071-.115),(.37,.041,.067),teal,bevel=.012)
    return g


def pot(parent, loc, r=.21, flowers=True):
    x,y,z=loc
    g=grp('Potted nasturtium',loc,parent=parent)
    round_prop(g,'Tapered terracotta',(0,r*.56,0),r,r*.74,r*1.05,terra)
    round_prop(g,'Rim lip',(0,r*1.10,0),r*1.09,r*1.09,r*.20,terra)
    round_prop(g,'Compost',(0,r*1.21,0),r*.88,r*.88,.017,dirt)
    greens=[matte('Garden leaf '+str(i),col,.75) for i,col in enumerate(('#3b5429','#58753b','#657246','#475d32'))]
    colors=[matte('Flower '+str(i),col,.62) for i,col in enumerate(('#e2a441','#c96730','#bd702d'))]
    for i in range(12):
        a=i*2.39996
        xx,zz=(.25+r)*cos(a)*(i%3+2)*.17,(.25+r)*sin(a)*(i%3+2)*.17
        h=r*1.5+RNG.uniform(.08,.27)
        rod(g,'Leaf stalk',(0,r*1.18,0),(xx,h,zz),.004,greens[i%4],5)
        ellipsoid(g,'Round nasturtium leaf',(xx,h,zz),(.073,.013,.053),greens[i%4],turn=(cos(a)*.5,a,sin(a)*.42))
        if i%3==0 and flowers:
            for j in range(5):
                q=j*pi*.4
                ellipsoid(g,'Petal',(xx+.043*cos(q),h+.065,zz+.043*sin(q)),(.034,.012,.024),colors[i%3],turn=(0,q,0))
            ellipsoid(g,'Flower center',(xx,h+.077,zz),(.020,.013,.020),matte('Pollen','#e9b954'))
    return g


def shot_light(p, label, center, day=True):
    x,y,z=center
    light(p,label+' key','AREA',(x-2.9,y+4.2,z+2.6),730 if day else 160,
          (1,.76,.53),size=2.8,aim=(x,y,z))
    light(p,label+' rim','AREA',(x+3.9,y+3.4,z-2.3),520 if day else 350,
          (.46,.63,1),size=3.1,aim=(x,y,z))
    light(p,label+' bounce','AREA',(x+1.4,y+1.4,z+4.0),100 if day else 85,
          (1,.76,.55),size=4.8,aim=(x,y,z),shadow=False)


def window(parent,name,x,y,z,w,h,day=True):
    surround=grp(name,(x,y,z),parent=parent)
    glass=matte('Blue window panes' if day else 'Evening window panes','#68899e' if day else '#304155',.23,0,.36)
    sky=mat_emit('#b3c5c5' if day else '#344e70', .54 if day else .46)
    solid(surround,'Distant sky',(0,0,-.09),(w,h,.032),sky,bevel=0)
    for i in range(8):
        xx=(i-3.5)*w/8
        hh=h*(.24+ .14*(i%3))
        solid(surround,'Distant roof silhouette',(xx,-h/2+hh/2,-.061),(w*.12,hh,.016),
              mat_emit('#879292' if day else '#364254',.44),bevel=0)
        for j in range(2):
            solid(surround,'Distant lit room',(xx+(-.5+j)*.071,-h*.36+j*.09,-.048),(.038,.062,.005),
                  mat_emit('#e1c99f',1.15),bevel=0)
    for sy in (-1,1):
        solid(surround,'Window horizontal rail',(0,sy*h*.5,.05),(w+.13,.103,.118),cream)
    for sx in (-1,0,1):
        solid(surround,'Window mullion',(sx*w*.5,0,.055),(.079,h,.12),cream)
    solid(surround,'Sash rail',(0,-.04,.07),(w,.071,.09),cream)
    solid(surround,'Sloped sill',(0,-h*.5-.06,.135),(w+.20,.085,.29),cream)
    for side in (-1,1):
        rising=.15 if side<0 else -.05
        solid(surround,'Soft glass reflection',(side*w*.28,rising,-.029),(w*.21,.018,.009),glass,
              bevel=.003,turn=(0,0,.30))
    return surround


def lamp3(parent,x,y,z,energy=37):
    g=grp('Caged brass lantern',(x,y,z),parent=parent)
    solid(g,'Lantern mount',(0,.05,-.12),(.19,.29,.11),endwood)
    round_prop(g,'Brass lantern cap',(0,.18,0),.065,.12,.071,brass)
    round_prop(g,'Brass lantern base',(0,-.14,0),.095,.083,.043,brass)
    ellipsoid(g,'Practical filament',(0,.007,.005),(.053,.092,.055),bulb)
    for i in range(5):
        a=i*2*pi/5
        rod(g,'Glass cage rib',(.09*cos(a),-.135,.09*sin(a)),(.104*cos(a),.15,.104*sin(a)),.006,iron)
    lamp=light(g,'Lantern glow','POINT',(0,.01,.11),energy,(1,.52,.24),size=.21)
    return lamp


def bark_tree(p,x,z,height,index):
    bark=surface('Bark with grooves','#393428','#61553b',grain=(19,18,.23),scale=4,bump=.29)
    palettes=['#4c6340','#5b6d3d','#687c4c','#77754a','#547143'] if index%3 else ['#977143','#a87544','#7e7747','#8d6141']
    leaf=[surface('Canopy '+c,'#363f2a',c,grain=(12,12,12),scale=4,bump=.25) for c in palettes]
    top=(x+.18,height*.85,z)
    rod(p,'Split trunk',(x,0,z),top,height*.037,bark,11)
    for side in (-1,1):
        rod(p,'Branch',(x,height*.43,z),(x+side*height*.23,height*.86,z+.13),height*.018,bark,9)
    for j in range(24):
        u=RNG.uniform(-1,1)
        a=j*2.39996
        r=.44*sqrt(max(0,1-u*u))*height
        ellipsoid(p,'Canopy cluster',(x+.17+r*cos(a),height*(.86+.32*u),z+r*sin(a)*.67),
                  (height*.16,height*.14,height*.16),leaf[j%len(leaf)])


def row_house(p, x, z, width, depth, tall, index):
    group=grp('Brick terraced house',(x,0,z),parent=p)
    solid(group,'Brick shell',(0,tall/2,0),(width,tall,depth),brick,bevel=.022)
    rise=.90+index%3*.15
    roof_half=depth*.52
    length=sqrt(roof_half**2+rise**2)
    for side in (-1,1):
        solid(group,'Slated roof',(0,tall+rise*.50,side*depth*.25),
              (width+.21,.087,length+.08),slate,bevel=.015,turn=(side*math.atan2(rise,roof_half),0,0))
    for side in (-1,1):
        xx=side*width*.27
        solid(group,'Chimney stack',(xx,tall+rise*.73,-.1),(.35,rise*1.64,.30),brick)
        solid(group,'Chimney cap',(xx,tall+rise*1.55,-.1),(.42,.12,.40),slate)
        for yy in (1.28,2.73,4.06):
            if yy<tall-.32:
                window(group,'Sash window',xx,yy,depth*.5+.04,.53,.89,index%2==0)
    solid(group,'Yorkstone stringer',(0,3.32,depth*.5+.055),(width,.08,.12),stone)


def make_shed(p, z=0, evening=False):
    g=grp('Cedar garden shed',(0,0,z),parent=p)
    solid(g,'Raised stone plinth',(0,.075,-.08),(3.9,.15,2.76),stone,bevel=.04)
    solid(g,'Dark inner shell',(0,1.14,-.07),(3.69,2.10,2.63),endwood,bevel=.02)
    for i in range(14):
        yy=.165+i*.155
        solid(g,'Overlap cedar board',(0,yy,1.273),(3.72,.147,.044),timber,
              bevel=.009,turn=(.064,0,0))
        for side in (-1,1):
            solid(g,'Side cedar board',(side*1.86,yy,-.06),(.042,.147,2.64),timber,
                  bevel=.008,turn=(0,0,side*.064))
        for xx in (-1.73,1.72):
            ellipsoid(g,'Oxidized nailhead',(xx,yy-.022,1.303),(.008,.008,.004),iron)
    for xx in (-1.83,1.83):
        solid(g,'Chipped front corner post',(xx,1.16,1.30),(.111,2.24,.13),upright)
    for end in (-1,1):
        bm=bmesh.new()
        verts=[bm.verts.new(co) for co in [(-1.86,2.24,end*1.29),(1.86,2.24,end*1.29),(0,3.12,end*1.29)]]
        bm.faces.new(verts)
        obj('Gable infill',bm,upright,parent=g,ink=0)
    for side in (-1,1):
        edge=grp('Roof slope',(0,3.15,0),(0,0,side*-.435),g)
        solid(edge,'Roof underlay',(side*1.09,0,0),(2.25,.115,3.11),slate)
        for i in range(8):
            for j in range(7):
                zz=(j-3)*.425+(.11 if i%2 else 0)
                solid(edge,'Slate shingle',(side*(.13+i*.273),.076-i*.001,zz),
                      (.29,.043,.427),slate,bevel=.012)
        solid(edge,'Old rake board',(side*1.08,-.028,1.565),(2.25,.164,.079),pine)
        solid(edge,'Copper gutter',(side*2.20,-.058,0),(.089,.115,3.19),iron)
    solid(g,'Ridge cap',(0,3.205,0),(.18,.102,3.20),slate)
    door=grp('Door hinge pivot',(-1.51,.15,1.35),parent=g)
    solid(g,'Recess shadow',(-.945,1.164,1.306),(1.18,1.98,.057),coal,bevel=.014)
    for x in [-1.55,-.338]:
        solid(g,'Door casing',(x,1.193,1.358),(.091,2.07,.102),upright)
    solid(g,'Door lintel',(-.945,2.238,1.358),(1.315,.119,.091),pine)
    for i in range(7):
        solid(door,'Door board',(.083+i*.162,1.014,.012),(.154,1.996,.078),teal,bevel=.011)
    for y in (.32,1.61):
        solid(door,'Door brace',(.56,y,.062),(1.15,.095,.049),teal)
        solid(door,'Black iron hinge',(.03,y,.092),(.29,.044,.044),iron,bevel=.006)
    solid(door,'Diagonal door brace',(.58,.96,.069),(.083,1.53,.052),teal,turn=(0,0,-.58))
    ellipsoid(door,'Brass knob',(.96,1.02,.12),(.055,.051,.061),brass)
    window(g,'Shed four-pane window',.81,1.32,1.344,1.03,.83,not evening)
    lamp3(g,1.57,1.99,1.46,23 if evening else 5)
    sign=solid(g,'Oval edge sign base',(.37,2.035,1.38),(1.66,.28,.10),endwood,bevel=.035)
    typography(g,'Painted shed sign','THE SHED AT DULWICH',(.39,2.035,1.436),1.50,.139,paper,font=FONT)
    pot(g,(1.55,0,1.62),.25)
    pot(g,(2.17,0,1.36),.18)
    return g,door


def ground_detail(p):
    solid(p,'Garden bed',(0,-.105,-2),(24,.21,28),grass,bevel=0)
    for i in range(19):
        zz=1.50+i*.38
        xx=-.80+.30*sin(i*.32)
        block=solid(p,'Irregular flagstone path',(xx,.018,zz),(.76+RNG.uniform(-.09,.14),.046,.30),
                    stone,bevel=.031,turn=(0,RNG.uniform(-.14,.14),0))
    soil_patch=ellipsoid(p,'Bare soil beside the shed',(-2.40,-.016,1.2),(1.18,.029,2.36),dirt)
    for i in range(115):
        x,z=RNG.uniform(-5.9,5.9),RNG.uniform(1.46,7.2)
        if abs(x+.76)<.45:
            continue
        r=RNG.uniform(.010,.054)
        if i%3==0:
            ellipsoid(p,'Rough flint chip',(x,r*.32,z),(r,.42*r,.83*r),stone,turn=(0,RNG.random()*pi,0),resolution=(7,4))
            continue
        for k in range(3):
            grass_blade=ellipsoid(p,'Tuft', (x+k*.018,.035+k*.009,z+k*.014),(.012,.058+k*.014,.008),
                                  matte('Tuft green','#617443'),turn=(0,.31*k,(k-1)*.24),resolution=(6,4))
    for i in range(28):
        zz=RNG.uniform(1.3,7.2)
        xx=RNG.uniform(-4,4)
        ellipsoid(p,'Dry fallen leaf',(xx,.028,zz),(.041,.008,.022),red if i%3 else gold,
                  turn=(0,RNG.random()*pi,0),resolution=(8,4))


def garden_set(key, evening=False):
    p=new_set(key,'#273951' if evening else '#8eb0c0',.46 if evening else .58)
    ground_detail(p)
    for i in range(6):
        row_house(p,(i-2.5)*3.5,-6.50-(i%3)*.52,3.47,2.86,3.96+(i%3)*.38,i)
    for i in range(6):
        bark_tree(p,(i-2.5)*2.85,-3.87-(i%2)*1.03,3.3+i%3*.41,i)
    for i in range(54):
        xx=(i-26.5)*.235
        solid(p,'Weathered fence picket',(xx,.80,-2.36),(.220,1.58+i%3*.025,.065),upright,bevel=.008)
    for y in (.313,1.21):
        solid(p,'Fence rail',(0,y,-2.299),(12.70,.095,.074),endwood)
    for x in [-5.2,-2.8,2.89,5.15]:
        solid(p,'Capped fence post',(x,.84,-2.275),(.16,1.68,.17),endwood)
        solid(p,'Fence cap',(x,1.71,-2.275),(.206,.073,.216),pine)
    shed,door=make_shed(p,evening=evening)
    for x,z,r in [(-2.15,1.6,.29),(-2.90,2.5,.22),(2.58,2.54,.30),(-3.31,4.15,.39),
                  (3.61,4.47,.35),(3.03,5.55,.29),(-1.93,4.56,.20)]:
        pot(p,(x,0,z),r,True)
    solid(p,'Far garden boundary wall',(-3.93,.42,2.55),(.19,.85,8.7),brick,bevel=.025)
    for i in range(18):
        solid(p,'Coping stone',(-3.93,.88,i*.48-1.58),(.27,.11,.471),stone,bevel=.015)
    for x in (-2.95,2.91):
        rod(p,'Festoon post',(x,0,1.93),(x,3.06,1.93),.040,iron)
        round_prop(p,'Festoon post cap',(x,3.07,1.93),.066,.066,.06,brass)
    points=[(-2.95+i*5.86/22,3.06-.42*sin(i*pi/22),1.93+.09*sin(i*pi/22)) for i in range(23)]
    obj('Sagging festoon wire',g_tube(points,.009,6),iron,parent=p,ink=0)
    bulbs=[]
    for i,(x,y,z) in enumerate(points):
        round_prop(p,'Lamp socket',(x,y-.04,z),.026,.029,.071,iron,segments=12)
        bulbs.append(ellipsoid(p,'Lit Edison globe',(x,y-.113,z),(.038,.056,.037),bulb if evening else ceramic))
    shot_light(p,'Garden', (0,1.2,1.4), not evening)
    sun=light(p,'Low sun','SUN',(-4,7,4),1.65 if not evening else .29,(1,.79,.57) if not evening else (.58,.69,1),
              size=.12,aim=(0,1,0))
    if evening:
        light(p,'Golden patio pool','AREA',(0,3.05,2.03),127,(1,.53,.23),size=1.0,aim=(0,0,3.2))
    PROPS[key]={'door':door,'lights':bulbs}
    return p


def checkered_cloth(parent, name, loc, dimensions, base, line):
    key=name+' cotton'
    if key not in _surface_cache:
        m=matte(key,base,.91)
        nd, links=m.node_tree.nodes,m.node_tree.links
        xyz=nd.new('ShaderNodeTexCoord')
        check=nd.new('ShaderNodeTexChecker')
        check.inputs['Scale'].default_value=22
        check.inputs['Color1'].default_value=hexc(base)
        check.inputs['Color2'].default_value=hexc(line)
        links.new(xyz.outputs['Generated'],check.inputs['Vector'])
        links.new(check.outputs['Color'],nd.get('Principled BSDF').inputs['Base Color'])
    else:
        m=_surface_cache[key]
    return solid(parent,name,loc,dimensions,m,bevel=.018)


def mic3(parent,x,y,z):
    g=grp('Vintage microwave',(x,y,z),parent=parent)
    enamel=surface('Warm microwave enamel','#968878','#d1c6a9',grain=(12,12,12),scale=6,bump=.045,rough=.49)
    black=matte('Glassy oven door','#28272b',.25,0,.45)
    for y in (.023,.410):
        solid(g,'Oven shell',(0,y,0),(.91,.044,.66),enamel,bevel=.012)
    solid(g,'Hinge-side wall',(-.434,.218,0),(.042,.357,.66),enamel)
    solid(g,'Control housing',(.335,.218,0),(.24,.357,.66),enamel)
    solid(g,'Oven back',(-.10,.218,-.307),(.63,.358,.046),iron)
    solid(g,'Cavity floor',(-.10,.059,-.003),(.63,.029,.63),steel,bevel=.008)
    round_prop(g,'Glass carousel',(-.10,.081,.025),.23,.23,.014,ceramic,segments=40)
    d=grp('Door hinge',(-.450,.224,.347),parent=g)
    solid(d,'Door body',(.337,0,0),(.659,.352,.058),steel,bevel=.027)
    solid(d,'Smoked glass inset',(.311,.009,.032),(.525,.246,.019),black,bevel=.022)
    for i in range(4):
        s=solid(d,'Glass highlight',(.24+i*.027,.014,.044),(.007,.212,.006),
                matte('Tinted reflection','#655d60',.29),bevel=.003,turn=(0,0,-.31))
    solid(d,'Polished door pull',(.611,0,.078),(.047,.26,.067),steel,bevel=.015)
    solid(g,'Timer control panel',(.334,.215,.346),(.17,.34,.028),coal,bevel=.009)
    solid(g,'Green LED',( .333,.316,.364),(.141,.069,.012),screen,bevel=.004)
    digits=typography(g,'Microwave LED digits','0:01',(.332,.316,.372),.121,.055,green,font=SANS)
    round_prop(g,'Timer knob',(.336,.168,.376),.048,.046,.06,cream,turn=(pi/2,0,0))
    for xx in (.305,.367):
        solid(g,'Button',(xx,.108,.367),(.041,.028,.018),cream,bevel=.005)
    for i in range(5):
        solid(g,'Vent grille',(.44,.265-i*.038,-.15),(.013,.016,.213),iron,bevel=.005)
    return g,d,digits


def ready_meal(parent,x,y,z,amount=1.):
    g=plate3(parent,'Stoneware dinner plate',x,y,z,.283*amount)
    rig=grp('Macaroni main',(0,.032,0),parent=g)
    sauce=matte('Macaroni sauce','#d49a46',.49)
    ellipsoid(rig,'Cheese sauce beneath the pasta',(0,.010,0),(.166*amount,.014,.165*amount),sauce)
    for i in range(42):
        a=i*2.39996; r=.156*amount*sqrt((i+.5)/42)
        j=.028
        color=['#d49a46','#e7b752','#a76328','#cf923c'][i%4]
        prop=obj('Elbow macaroni',g_torus(.0135*amount,.0065*amount,9,7,pi*1.34),matte('Pasta '+color,color,.47),
                 (r*cos(a),j,r*sin(a)),(pi/2,a,0),rig,ink=0,smooth=True)
    for i in range(5):
        theta=i*2.4
        ellipsoid(rig,'Flat leaf parsley',(.028*cos(theta),.038,.024*sin(theta)),
                  (.035,.007,.023),matte('Parsley green','#537137'), turn=(.35,theta,0))
    return g


def manuscript(parent,x,y,z,title,subtitle):
    g=grp(title,(x,y,z),parent=parent)
    solid(g,'Separated deckled pages',(0,0,0),(.68,.020,.48),paper,bevel=.012)
    typography(g,'Document heading',title,(0,.016,-.121),.62,.057,ink,font=FONT,turn=(-pi/2,0,0))
    typography(g,'Document subtitle',subtitle,(0,.017,-.049),.57,.031,green,font=SANS,turn=(-pi/2,0,0))
    for i in range(4):
        solid(g,'Printed rule',(0,.013,i*.046+.013),(.49-i*.044,.005,.006),ink,bevel=.001)
    return g


def inside(key,kitchen=False):
    p=new_set(key,'#536b74' if kitchen else '#6b6863',.26)
    for i in range(38):
        xx=(i-18.5)*.176
        for j in range(4):
            solid(p,'Well worn floor board',(xx,-.052,(j-1)*2.03+(i%3)*.46),(.172,.102,2.018),
                  floorwood,bevel=.009)
    wallmat=tile if kitchen else plaster
    solid(p,'Window wall',(0,1.78,-1.58),(6.9,3.56,.15),wallmat,bevel=.012)
    solid(p,'Left return wall',(-3.45,1.78,1.46),(.17,3.56,6.14),plaster)
    solid(p,'Ceiling',(0,3.56,1.34),(7.03,.115,6.30),endwood)
    for i in range(8):
        solid(p,'Hand hewn rafter',(i*.90-3.16,3.43,1.35),(.106,.18,6.17),endwood,bevel=.035)
    solid(p,'Wall plate',(0,3.37,-1.45),(6.9,.14,.22),endwood,bevel=.020)
    for zz in (-1.39,):
        solid(p,'Wood skirting',(0,.12,zz),(6.89,.233,.105),teal)
    x=-1.24 if kitchen else -.77
    window(p,'Street-facing sash',x,2.25,-1.45,1.46,.95,not kitchen)
    for sx in [-1,1]:
        for i in range(8):
            solid(p,'Curtain pleat',(x+sx*(.74+i*.045),2.28,-1.32+.027*sin(i*1.2)),
                  (.049,.995+(i%3)*.017,.056),maroon if not kitchen else paper,bevel=.015)
    rod(p,'Brass curtain rail',(x-1.12,2.80,-1.30),(x+1.12,2.80,-1.30),.021,brass)
    lamp3(p,1.79,2.70,-1.39,45)
    for shelf_y in [1.55,2.04,2.54]:
        solid(p,'Solid pine shelf',(1.76,shelf_y,-1.15),(1.36,.071,.52),pine)
        for side in [-1,1]:
            rod(p,'Shelf bracket',(1.76+side*.51,shelf_y-.22,-1.40),
                (1.76+side*.51,shelf_y-.039,-.97),.027,endwood)
        for i in range(9):
            xx=1.153+i*.15
            hh=.14+RNG.random()*.18
            c=['#507267','#91664a','#83734b','#974f40','#575c67'][i%5]
            if kitchen:
                round_prop(p,'Spice tin',(xx,shelf_y+.045+hh/2,-1.125),.050,.046,hh,matte('Tin '+c,c,.54))
                round_prop(p,'Tin cap',(xx,shelf_y+.045+hh,-1.125),.054,.054,.024,brass)
                solid(p,'Cream tin label',(xx,shelf_y+.04+hh*.52,-1.073),(.072,hh*.41,.008),paper,bevel=.003)
            else:
                book=solid(p,'Dusty book spine',(xx,shelf_y+.04+hh/2,-1.14),(.096,hh,.228),
                           matte('Book '+c,c,.73),bevel=.012,turn=(0,0,(-1)**i*.04))
                solid(p,'Spine gilt rule',(xx,shelf_y+.045+hh*.33,-1.023),(.082,.013,.008),brass,bevel=.001)
    if kitchen:
        solid(p,'Back counter',(0,.89,-.96),(6.82,.115,.89),pine)
        solid(p,'Lower cabinet carcass',(0,.445,-1.05),(6.89,.81,.80),teal)
        for i in range(12):
            xx=(i-5.5)*.565
            solid(p,'Shaker cabinet panel',(xx,.445,-.625),(.545,.74,.050),teal)
            solid(p,'Recessed cabinet panel',(xx,.42,-.595),(.431,.557,.031),teal)
            rod(p,'Cabinet cup pull',(xx-.055,.70,-.55),(xx+.055,.70,-.55),.013,brass)
    else:
        solid(p,'Wainscot',(0,.599,-1.47),(6.9,1.13,.13),teal)
        for i in range(30):
            solid(p,'Wainscot stile',((i-14.5)*.225,.61,-1.39),(.033,1.14,.025),teal,bevel=.008)
        solid(p,'Dado rail',(0,1.20,-1.37),(6.91,.109,.11),pine)
        pot(p,(-2.52,0,.42),.34,False)
    shot_light(p,'Room',(.12,1.1,.36),True)
    light(p,'Window side spill','AREA',(x,2.64,-.82),375,(.42,.62,1),size=1.4,aim=(.3,1.3,1.1))
    light(p,'Practical ceiling pool','AREA',(-.45,3.25,.87),227,(1,.52,.24),size=1.0,aim=(.2,0,.83))
    for xx in [-1.53,1.04]:
        rod(p,'Lamp flex',(xx,3.51,.69),(xx,2.98,.69),.015,coal)
        round_prop(p,'Enamel lamp shade',(xx,2.87,.69),.083,.235,.214,red if not kitchen else cream)
        ellipsoid(p,'Lamp diffuser',(xx,2.77,.69),(.117,.021,.115),bulb)
    return p


def phone3(p, x, y, z):
    g=grp('Black reservation phone',(x,y,z),parent=p)
    solid(g,'Soft grip phone housing',(0,0,0),(.30,.54,.070),coal,bevel=.034)
    solid(g,'Polished phone bezel',(0,0,.040),(.275,.501,.017),iron,bevel=.025)
    solid(g,'Backlit glass',(0,.015,.050),(.234,.414,.009),screen,bevel=.012)
    solid(g,'Receiver slit',(0,.240,.047),(.077,.011,.018),coal,bevel=.003)
    round_prop(g,'Home button',(0,-.237,.049),.019,.019,.008,brass,turn=(pi/2,0,0),segments=16)
    typography(g,'Caller ID','CALLING',(0,.067,.059),.210,.035,green,font=SANS)
    typography(g,'Phone sublabel','THE SHED',(0,.012,.059),.187,.025,green,font=SANS)
    solid(g,'Pick up bar',(0,-.128,.057),(.166,.046,.007),green,bevel=.018)
    return g


def laptop3(p,x,y,z):
    g=grp('Listing laptop',(x,y,z),parent=p)
    alloy=matte('Dark aluminium','#62605d',.34,.64)
    solid(g,'Laptop base',(0,.025,0),(.67,.050,.50),alloy,bevel=.024)
    solid(g,'Inset keyboard',(0,.052,-.065),(.565,.012,.26),coal,bevel=.009)
    for i in range(4):
        for j in range(11):
            solid(g,'Laptop key',((j-5)*.048,.062,-.153+i*.054),(.040,.009,.044),iron,bevel=.005)
    solid(g,'Trackpad',(0,.052,.137),(.221,.013,.119),alloy,bevel=.011)
    display=grp('Laptop lid hinge',(0,.054,-.225),(-.14,0,0),g)
    solid(display,'Laptop lid',(0,.213,0),(.680,.425,.033),alloy,bevel=.023)
    solid(display,'Screen edge',(0,.220,.022),(.627,.374,.013),coal,bevel=.009)
    solid(display,'Pale web interface',(0,.220,.032),(.589,.332,.008),
          mat_emit('#dce1c4',.78),bevel=.004)
    solid(display,'Green site stripe',(0,.336,.038),(.585,.082,.006),mat_emit('#3f705f',1.0),bevel=0)
    typography(display,'Review site title','TripAdvisor',(0,.341,.043),.535,.063,paper,font=SANS)
    typography(display,'Listing title','THE SHED AT DULWICH',(0,.259,.043),.548,.036,ink,font=SANS)
    rank=typography(display,'Live rank','#18,149',(0,.162,.043),.550,.125,green,font=SANS)
    for i in range(5):
        for j in range(2):
            xx=-.21+i*.106
            solid(display,'Faint page rule',(xx,.112-j*.019,.040),(.084,.005,.005),green,bevel=0)
    return g,display,rank


def foam_photo(p):
    tr=table3(p,'Food photography worktop',0,1.03,1.98,1.12,.86,teal)
    g=grp('Shaving foam dish',(-.35,.917,1.24),parent=p)
    plate3(g,'Plated sponge',0,0,0,.258)
    solid(g,'Orange kitchen sponge',(-.028,.092,.025),(.18,.059,.13),
          surface('Sponge pores','#9b602e','#d49e5b',grain=(17,17,17),scale=7,bump=.85),bevel=.014)
    for i in range(18):
        a=i*2.4; r=.075+.015*(i%6)
        ellipsoid(g,'Whipped foam',(r*cos(a),.084+i%3*.015,r*sin(a)),(.034,.024,.029),ceramic)
    can=grp('Shaving foam tin',(-.76,.917,1.19),parent=p)
    round_prop(can,'Aluminum cylinder',(0,.132,0),.061,.061,.266,steel)
    round_prop(can,'Foam cap',(0,.273,0),.060,.063,.058,green)
    round_prop(can,'Cream label',(0,.148,0),.062,.062,.150,paper)
    typography(can,'Foam label','FOAM',(0,.157,.062),.106,.042,green,font=SANS)
    ready=grp('Egg on a foot',(.39,.916,1.15),parent=p)
    plate3(ready,'Foot photo plate',0,0,0,.271)
    skin=matte('Warm peach foot','#b57959',.55)
    ellipsoid(ready,'Foot arch',(-.022,.090,-.04),(.094,.042,.154),skin,turn=(0,.38,0))
    for i in range(5):
        ellipsoid(ready,'Toe',(i*.032-.046,.10,.124+.019*cos(i*.65)),(.026-i*.0027,.020-i*.0013,.049-i*.005),skin)
    ellipsoid(ready,'Egg white',(-.025,.13,-.014),(.108,.023,.091),ceramic)
    ellipsoid(ready,'Golden yolk',(-.025,.149,-.015),(.047,.029,.046),matte('Yolk','#e2a237',.35,0,.23))
    cam=grp('Mirrorless prop camera',(.70,.974,1.43),(0,.54,0),p)
    solid(cam,'Rubber wrapped camera', (0,0,0),(.27,.161,.093),coal,bevel=.023)
    round_prop(cam,'Focus lens barrel',(0,-.003,-.098),.063,.074,.140,iron,turn=(pi/2,0,0))
    round_prop(cam,'Coated lens glass',(0,-.003,-.175),.054,.054,.012,matte('Lens glass','#324850',.17,.18,.41),turn=(pi/2,0,0))
    solid(cam,'Camera monitor',(0,0,.050),(.180,.098,.010),screen,bevel=.010)
    return tr,g,can,ready,cam


def resonant_deck(p,x,y,z):
    g=grp('DJ deck',(x,y,z),parent=p)
    solid(g,'Deck flight case',(0,.056,0),(.94,.120,.62),coal,bevel=.033)
    for xx in [-.39,.39]:
        solid(g,'Case metal handle',(xx,.086,.312),(.081,.043,.049),steel,bevel=.012)
    discs=[]
    for xx in [-.23,.23]:
        turn=grp('Rotating vinyl platter',(xx,.131,0),parent=g)
        round_prop(turn,'Rubber edged platter',(0,0,0),.187,.187,.025,iron,segments=48)
        round_prop(turn,'Vinyl record',(0,.016,0),.165,.165,.012,coal,segments=56)
        for r in [.09,.12,.15]:
            obj('Groove highlights',g_torus(r,.0011,34,6),slate,(0,.022,0),(-pi/2,0,0),turn,ink=0)
        round_prop(turn,'Record label',(0,.024,0),.046,.046,.007,red if xx>0 else gold)
        solid(turn,'Printed title strip',(0,.030,.020),(.045,.010,.011),paper,bevel=.003)
        discs.append(turn)
    for i in range(6):
        round_prop(g,'Mixer pot',((i-2.5)*.066,.136,.233),.016,.017,.032,cream,segments=12)
    return discs


def kitchen_story():
    p=inside('kitchen',True)
    tr,foam,can,foot,camera=foam_photo(p)
    booth=table3(p,'DJ and oven bench',0,.91,2.54,1.19,.85,teal)
    mic,door,digits=mic3(p,.45,.884,1.12)
    discs=resonant_deck(p,-.65,.884,1.09)
    side=table3(p,'Plating bench',0,1.09,1.80,1.03,.85,pine)
    meal=ready_meal(p,.30,.884,1.29)
    lid=silver_cover(p,.30,.947,1.29,.280)
    pack=grp('Grocery ready meal carton',(-.40,.964,1.17),parent=p)
    solid(pack,'Fibreboard pack',(0,0,0),(.43,.161,.33),paper,bevel=.018)
    solid(pack,'Sage printed wrapper',(0,.015,.167),(.394,.096,.011),green,bevel=.008)
    typography(pack,'Pack name','MACARONI CHEESE',(0,.018,.175),.371,.044,paper,font=SANS)
    typography(pack,'Ready meal price','£1',(0,.088,.034),.299,.104,red,font=FONT,turn=(-pi/2,0,0))
    for i in range(4):
        solid(pack,'Ribbed sealed edge',(.200,.044,i*.07-.10),(.020,.019,.058),cream,bevel=.004)
    photo=[tr,foam,can,foot,camera]
    music=[booth,mic]
    plating=[side,meal,lid,pack]
    PROPS['kitchen']={'photo':photo,'music':music,'plating':plating,'photo_camera':camera,
                      'foot':foot,'mic':mic,'door':door,'digits':digits,'discs':discs,'lid':lid,'pack':pack}


def study_story():
    p=inside('study')
    table=table3(p,'Writing desk',-.05,.98,1.83,1.10,.82,pine)
    computer,display,rank=laptop3(p,.09,.854,1.07)
    receipt=manuscript(p,-.58,.860,1.16,'THE SHED','DULWICH • APRIL 2017')
    receipt.scale=(.73,)*3
    receipt.rotation_euler.y=.30
    prop=manuscript(p,.62,.860,.90,'RESERVATIONS','APPOINTMENT ONLY')
    prop.scale=(.70,)*3
    prop.rotation_euler.y=-.24
    wood=matte('Black pencil','#363331',.52)
    rod(p,'Writing pencil',(-.72,.862,1.38),(-.54,.862,1.33),.008,wood,9)
    round_prop(p,'Brass lamp foot',(-.74,.878,.57),.115,.13,.049,brass)
    rod(p,'Brass lamp stem',(-.74,.90,.57),(-.68,1.33,.54),.024,brass)
    shade=round_prop(p,'Green brass lamp shade',(-.68,1.36,.55),.06,.178,.16,teal)
    lamp=light(p,'Desk lamp light','POINT',(-.68,1.24,.55),29,(1,.63,.33),size=.12)
    phone=phone3(p,-.14,.879,1.20)
    phone.scale=(.72,)*3
    cards=[]
    for i in range(3):
        g=manuscript(p,-.59+i*.46,.862,1.39,'GUEST REVIEW','★★★★★')
        g.scale=(.50,)*3
        g.rotation_euler.y=(i-1)*.06
        cards.append(g)
    PROPS['study']={'laptop':computer,'display':display,'rank':rank,'receipt':receipt,'booking':prop,
                    'phone':phone,'reviews':cards}


def dinner_table(p,x,z,dinner=False):
    g=table3(p,'Garden dinner table',x,z,1.35,.85,.775,endwood)
    checkered_cloth(g,'Gingham dinner cloth',(0,.817,0),(1.31,.019,.84),'#ba9e7b','#975741')
    for side in (-1,1):
        solid(g,'Overhanging fabric hem',(0,.729,side*.420),(1.31,.176,.023),maroon,bevel=.009)
        for i in range(11):
            solid(g,'Fabric pleat',(-.607+i*.122,.731,side*.435),(.027,.169,.015),maroon,bevel=.006)
    for x0 in (-.39,.39):
        if dinner:
            plate=ready_meal(g,x0,.827,.08,.78)
        else:
            plate=plate3(g,'Empty white plate',x0,.827,.08,.208)
        for side in (-1,1):
            xx=x0+side*.236
            rod(g,'Stainless handle',(xx,.845,.217),(xx,.845,.005),.010,steel,9)
            ellipsoid(g,'Cutlery head',(xx,.846,-.004),(.018,.008,.038),steel)
        cylinder=round_prop(g,'Wine tumbler',(x0+.19,.899,-.23),.049,.032,.143,
                            matte('Tinted tumbler','#79626c',.19,.08,.50),segments=20)
    lamp3(g,0,.986,-.18,21)
    return g


def garden_hen(parent):
    feathers=surface('Chestnut feathers','#4b2b1d','#a3653d',grain=(14,15,12),scale=8,bump=.19)
    wing_mat=surface('Striped wing','#6d4028','#bb774a',grain=(11,20,25),scale=6,bump=.21)
    bird=grp('Garden hen',(1.18,0,1.72),(0,-.64,0),parent)
    ellipsoid(bird,'Chicken body',(0,.28,0),(.128,.146,.222),feathers)
    for side in (-1,1):
        ellipsoid(bird,'Folded wing',(side*.101,.293,-.031),(.038,.087,.146),wing_mat,turn=(.13,0,0))
        rod(bird,'Scaly leg',(side*.043,.159,.02),(side*.058,.036,.06),.011,gold,7)
        for toe in (-1,1):
            rod(bird,'Bird toe',(side*.058,.036,.06),(side*.058+.021*toe,.018,.122),.006,gold,6)
    for i in range(5):
        ellipsoid(bird,'Upright tail feather',((i-2)*.028,.374,-.179),(.022,.115,.043),endwood,
                  turn=(-.65,0,(i-2)*.12))
    head=grp('Hen head swivel',(0,.325,.144),parent=bird)
    ellipsoid(head,'Neck',(0,.042,.009),(.069,.105,.072),feathers)
    ellipsoid(head,'Head',(0,.115,.033),(.060,.064,.061),feathers)
    for i in range(3):
        ellipsoid(head,'Red comb',(0,.173+i*.008,.011+i*.019),(.013,.024,.014),red)
    ellipsoid(head,'Wattle',(0,.066,.070),(.020,.028,.020),red)
    beak=round_prop(head,'Golden beak',(0,.115,.104),.008,.036,.056,gold,turn=(pi/2,0,0),segments=12)
    for side in (-1,1):
        ellipsoid(head,'Bird eye',(side*.048,.123,.057),(.018,.019,.018),coal)
        ellipsoid(head,'Eye catchlight',(side*.060,.130,.066),(.006,.006,.006),paper)
    return bird,head


def garden_story():
    p=garden_set('garden')
    tr=table3(p,'Shed tasting display',0,2.67,1.38,.89,.87,endwood)
    plate=plate3(p,'Empty place setting',0,.904,2.72,.305)
    lid=silver_cover(p,0,.965,2.72,.294)
    ribbon=grp('Rank announcement easel',(.55,.004,2.02),parent=p)
    ribbon.scale=(.95,.95,.95)
    for x in (-.37,.37):
        rod(ribbon,'Easel leg',(x,0,0),(x,1.37,0),.026,iron)
        rod(ribbon,'Easel brace',(x,0,-.21),(x,1.09,-.075),.019,iron)
    solid(ribbon,'Enamel menu board',(0,1.238,.014),(.91,.54,.068),endwood,bevel=.024)
    solid(ribbon,'Navy chalkboard',(0,1.238,.055),(.83,.463,.018),coal,bevel=.012)
    typography(ribbon,'Rank announcement','LONDON’S #1',(0,1.299,.069),.771,.109,paper,font=FONT)
    typography(ribbon,'Ranking context','ON TRIPADVISOR',(0,1.146,.069),.743,.063,gold,font=SANS)
    props=PROPS['garden']
    props.update({'table':tr,'plate':plate,'lid':lid,'board':ribbon})

    p=garden_set('night',True)
    tr=dinner_table(p,.03,2.77,True)
    back=dinner_table(p,1.83,1.97,False)
    chairs=[seat(p,-.69,2.18,pi-.19),seat(p,.73,2.18,pi+.19),seat(p,1.80,1.38,pi)]
    open_sign=grp('Door breakfast sign',(-.945,2.235,1.420),parent=p)
    solid(open_sign,'Painted door sign',(0,0,0),(.47,.169,.028),green,bevel=.018)
    typography(open_sign,'Door lettering','OPEN',(0,0,.019),.424,.112,paper,font=FONT)
    counter=solid(p,'Booking chalkboard',(1.71,1.043,1.57),(.63,.412,.067),coal,bevel=.018,turn=(0,-.07,0))
    book=typography(p,'Chalkboard booking label','FULLY BOOKED',(1.71,1.04,1.609),.564,.109,paper,font=SANS)
    stand=solid(p,'Booking chalkboard post',(1.71,.52,1.57),(.066,1.04,.08),endwood)
    note=manuscript(p,.025,.830,3.005,'BOOK AGAIN?','SECOND VISIT')
    note.scale=(.37,.37,.37)
    chicken,head=garden_hen(p)
    props=PROPS['night']
    props.update({'table':tr,'back':back,'chairs':chairs,'open':open_sign,'book':book,'board':counter,
                  'stand':stand,'note':note,'hen':chicken,'hen_head':head})


def dulwich_street():
    p=new_set('street','#83a6ba',.58)
    blue_brick=masonry('Street capping brick','#3f4a4e','#6a7473','#565958')
    pavement=surface('Rain darkened paving','#575959','#7a7e74',grain=(8,8,7),bump=.19,rough=.78)
    road=surface('Damp tarmac','#373d40','#575b5c',grain=(12,12,12),scale=3,bump=.2,rough=.88)
    solid(p,'Roadway',(0,-.085,2.2),(26,.17,16),road,bevel=0)
    for y in range(4):
        for x in range(27):
            solid(p,'Weathered pavement flag',((x-13)*.70+(y%2)*.35,.058,y*.47-.80),(.693,.110,.463),pavement,
                  bevel=.020)
    for x in range(21):
        solid(p,'Granite kerb',((x-10)*.83,.056,1.05),(.819,.116,.183),stone,bevel=.018)
    for i in range(7):
        row_house(p,(i-3)*3.68,-3.90-(i%2)*.34,3.65,2.91,4.38+(i%3)*.33,i)
    for x in (-3.81,3.64):
        bark_tree(p,x,-1.52,4.31,1)
    solid(p,'Brick front garden wall',(0,.53,-1.46),(12.63,1.06,.18),brick,bevel=.018)
    for i in range(34):
        solid(p,'Blue brick coping',((i-16.5)*.373,1.096,-1.46),(.369,.121,.262),blue_brick,bevel=.012)
    gate=grp('Dulwich garden access',(-.31,0,-1.30),parent=p)
    for sx in (-1,1):
        solid(gate,'Stone gate pillar',(sx*.53,.74,0),(.16,1.48,.24),stone)
        solid(gate,'Pillar cap',(sx*.53,1.52,0),(.25,.125,.29),stone,bevel=.032)
    for i in range(8):
        solid(gate,'Gate board',((i-3.5)*.111,.663,.166),(.105,1.27,.064),teal,bevel=.008)
    solid(gate,'Transom',(0,1.07,.213),(.92,.084,.07),teal)
    solid(gate,'Toe rail',(0,.238,.213),(.92,.084,.07),teal)
    ellipsoid(gate,'Garden latch',(.268,.78,.253),(.059,.024,.024),iron)
    solid(p,'Street plaque',(-1.87,1.002,-1.32),(1.13,.226,.035),cream,bevel=.021)
    typography(p,'Street name','DULWICH',(-1.87,1.000,-1.294),1.03,.134,ink,font=FONT)
    post=grp('Red pillar box',(.99,0,-.21),parent=p)
    round_prop(post,'Iron pedestal',(0,.115,0),.181,.201,.23,coal,segments=32)
    round_prop(post,'Painted pillar',(0,.678,0),.171,.177,1.07,red,segments=40)
    round_prop(post,'Rounded pillar cap',(0,1.237,0),.201,.194,.117,red,segments=36)
    solid(post,'Mail slot',(0,1.054,.168),(.157,.038,.027),coal,bevel=.011)
    solid(post,'Collection panel',(0,.914,.176),(.103,.112,.013),cream,bevel=.007)
    for ii in range(38):
        xx=RNG.uniform(-3.6,3.6)
        zz=RNG.uniform(-1.12,.94)
        ellipsoid(p,'Street leaf',(xx,.12,zz),(.036,.005,.020),red if ii%4 else gold,
                  turn=(0,RNG.random()*pi,0),resolution=(7,4))
    light(p,'Late spring sun','SUN',(-8,7,3.5),2.04,(1,.83,.66),size=.10,aim=(0,.6,0))
    light(p,'Pavement bounce','AREA',(3,3,2.6),320,(.62,.76,1),size=4.2,aim=(0,1,0))
    PROPS['street']={}


def tasting_set():
    p=new_set('tasting','#493733',.21)
    wine=surface('Mulberry dining wall','#4f2d32','#975955',grain=(4,4,4),bump=.18)
    damask=surface('Red velvet booth','#603136','#955151',grain=(8,8,6),rough=.94,bump=.07)
    fabric=surface('Cream linen cloth','#90795d','#daccad',grain=(16,17,16),scale=8,bump=.12,rough=.94)
    solid(p,'Dining room floor',(0,-.085,.98),(8,.16,7.5),floorwood)
    solid(p,'Dining wall',(0,1.78,-1.45),(7,3.55,.17),wine)
    solid(p,'Dark crown molding',(0,3.27,-1.32),(7.03,.25,.18),endwood)
    solid(p,'Shadowed velvet booth',(0,.86,-.91),(5.0,1.40,.47),damask,bevel=.143)
    for i in range(31):
        x=(i-15)*.147
        ridge=solid(p,'Button tuft', (x,.883,-.635),(.139,1.39,.10),damask,bevel=.054)
        ellipsoid(p,'Upholstery button',(x,.997,-.551),(.018,.022,.012),maroon)
    solid(p,'Brass gallery rail',(0,1.61,-1.32),(6.91,.037,.055),brass,bevel=.009)
    for x in (-1.81,1.81):
        lamp3(p,x,2.31,-1.28,46)
    frame=solid(p,'Dining wall picture frame',(0,2.268,-1.341),(1.20,1.04,.091),brass,bevel=.041)
    solid(p,'Etched linen painting',(0,2.263,-1.291),(1.09,.923,.035),endwood,bevel=.013)
    for i in range(3):
        rod(p,'Inlay decorative flourish',(-.37,1.99+i*.22,-1.263),(.37,1.99+i*.22,-1.263),.006,brass)
    tr=table3(p,'Fine dining presentation table',0,1.02,1.55,.95,.82,endwood)
    solid(tr,'Fine linen table top',(0,.865,0),(1.57,.038,.96),fabric,bevel=.018)
    solid(tr,'Fine linen table drape',(0,.673,.475),(1.57,.379,.031),fabric,bevel=.019)
    for i in range(13):
        solid(tr,'Soft pleat',((i-6)*.116,.671,.493),(.034,.366,.018),fabric,bevel=.017)
    menu=grp('Leather menu on linen',(-.03,.887,1.17),parent=p)
    solid(menu,'Burgundy leather folio',(0,0,0),(.637,.042,.44),maroon,bevel=.022)
    manuscript(menu,0,.033,0,'THE MOOD MENU','LUST  •  EMPATHY  •  COMFORT')
    for n in range(2):
        x=-.34+n*.67
        round_prop(tr,'Crystal glass base',(x,.899,-.26),.047,.047,.016,steel,segments=24)
        rod(tr,'Crystal glass stem',(x,.907,-.26),(x,.982,-.26),.011,steel,12)
        ellipsoid(tr,'Green stained wine glass',(x,1.030,-.26),(.049,.075,.050),matte('Bottle glass','#70694e',.20,.17,.30))
    relish=grp('Ketchup bottle',(.52,.884,1.20),parent=p)
    round_prop(relish,'Red bottle',(0,.147,0),.068,.073,.275,red)
    round_prop(relish,'Bottle neck',(0,.290,0),.039,.068,.043,red)
    round_prop(relish,'Ridged cap',(0,.326,0),.036,.036,.048,cream,segments=14)
    solid(relish,'Ketchup label',(0,.134,.063),(.089,.131,.012),paper,bevel=.009)
    typography(relish,'Ketchup name','KETCHUP',(0,.132,.071),.081,.019,red,font=SANS)
    shot_light(p,'Warm dining',(0,1.05,.75),False)
    light(p,'Table pendant','AREA',(-.16,2.75,.87),168,(1,.62,.34),size=.86,aim=(0,.82,1.17))
    round_prop(p,'Black pendant shade',(-.16,2.71,.87),.087,.245,.228,iron,segments=30)
    ellipsoid(p,'Diffused pendant',(-.16,2.59,.87),(.124,.018,.124),bulb)
    PROPS['tasting']={'menu':menu,'ketchup':relish}


garden_story()
study_story()
kitchen_story()
dulwich_street()
tasting_set()

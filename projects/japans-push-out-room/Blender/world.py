"""Office and spare room geometry. Y is up. The corridor is on the positive-Z side."""

OFFICE = grp('Office floor and staff development room')
SETS = {'office': OFFICE}
SET_LIGHT = {'office': ('#233c64', .13)}

plaster = surface('Ivory painted plaster','#77736e','#c8b8a4',grain=(9,13,10),bump=.018)
tiles = masonry('Sea green glazed wall tile','#367e77','#5e9e93','#425a5a',
                width=.26,height=.12,rough=.32)
return_tiles = masonry('Sea green tiles on the return','#367e77','#5e9e93','#425a5a',
                       width=.26,height=.12,rough=.32,across='Y')
lino = surface('Deep speckled linoleum','#394f56','#6c8283',grain=(42,35,42),bump=.036,rough=.53)
carpet = surface('Midnight blue carpet','#152744','#384f75',grain=(32,13,38),bump=.076)
door_paint = surface('Petrol enamel door','#244761','#3e6680',grain=(9,.72,10),bump=.022,rough=.31)
walnut = surface('Honey walnut','#593223','#bc8250',grain=(.64,19,14),bump=.052,rough=.39)
metal = matte('Satin grey steel','#727e85',.36,.61)
rubber = matte('Dark seat and rubber edge','#30424c',.58)
paper = matte('Warm copy paper','#d7cfb0',.71)
badge = matte('Cream badges','#ebe5d0',.52)
ink = matte('Dark sign lettering','#243844',.65)
clock_facing = matte('Ivory clock face','#e8e2ca',.36)
clock_red = matte('Oxblood baked enamel','#b44840',.35,.18,.18)
black_trim = matte('Anodized black trim','#202935',.32,.5)
brass = matte('Satin antique brass','#d09856',.29,.71)
plastic_cream = matte('Warm switch plastic','#daccb4',.43)
hazard_orange = matte('Burnt orange dividers','#aa5944',.48)
window_blue = mat_emit('#2c6081',.41)
white_tube = mat_emit('#e0ebf7',2.55)

solid(OFFICE,'Corridor subfloor',(0,-.065,1.83),(8,.13,3.58),carpet,bevel=.012)
solid(OFFICE,'Office linoleum subfloor',(0,-.065,-2.06),(8,.13,4.15),lino,bevel=.012)
for i in range(13):
    for j in range(6):
        solid(OFFICE,'Spare room vinyl joint',((i-6)*.60,.001,-.37-j*.61),
              (.586,.012,.596),lino,bevel=.002)

# A real opening between the two sides, with the slab hinged to its left jamb.
for x,width in ((-2.28,3.35),(2.27,3.34)):
    solid(OFFICE,'Corridor wall beside door',(x,1.52,.007),(width,3.04,.16),plaster)
solid(OFFICE,'Fascia over doorway',(0,2.64,.008),(1.22,.79,.16),plaster)
for x in (-.60,.60):
    solid(OFFICE,'Steel jamb',(x,1.13,.009),(.062,2.26,.22),metal,bevel=.007)
solid(OFFICE,'Steel header',(0,2.261,.009),(1.25,.064,.22),metal,bevel=.006)
solid(OFFICE,'Aluminum threshold',(0,.014,.021),(1.14,.028,.19),metal,bevel=.006)
for x in (-1,1):
    solid(OFFICE,'Spare room side wall',(x*2.43,1.49,-1.90),(.14,2.98,3.81),return_tiles,bevel=.005)
solid(OFFICE,'Spare room back wall',(0,1.49,-3.82),(5,2.98,.16),tiles,bevel=.008)
for x in (-1,1):
    solid(OFFICE,'Spare room skirting',(x*2.335,.078,-1.9),(.07,.156,3.81),door_paint)

DOOR_HINGE = (-.544,.04,-.024)
DOOR = grp('Push-out room door hinge', DOOR_HINGE, parent=OFFICE)
door_width = 1.08
solid(DOOR,'Steel-faced door slab',(door_width/2,1.08,0),(door_width,2.16,.082),
      door_paint,bevel=.012,ink=.001)
for ix in (.07,1.01):
    solid(DOOR,'Door panel vertical bead',(ix,1.105,.046),(.018,1.925,.012),black_trim,bevel=.004)
for sy in (.16,2.054):
    solid(DOOR,'Door panel cross bead',(.54,sy,.046),(.954,.019,.012),black_trim,bevel=.004)
solid(DOOR,'Inset brushed kick plate',(door_width/2,.154,.047),(1.013,.282,.014),metal,bevel=.006)
nameplate = grp('Department nameplate',(.55,1.606,.051),parent=DOOR)
solid(nameplate,'Ivory door sign',(0,0,0),(.66,.164,.018),badge,bevel=.011)
typography(nameplate,'Staff Development','STAFF DEVELOPMENT',(0,0,.011),.598,.068,ink)
for height in (.224,1.851):
    round_prop(OFFICE,'Jamb hinge pin',(DOOR_HINGE[0],height,DOOR_HINGE[2]),.019,.019,.067,metal)
HANDLE_LOCAL = (.896,.994,.110)
for side in (-1,1):
    solid(DOOR,'Handle escutcheon',(.934,.997,side*.048),(.052,.107,.018),metal,bevel=.007)
    rod(DOOR,'Handle spindle',(.934,.994,side*.049),(.934,.994,side*.110),.014,metal)
    rod(DOOR,'Horizontal lever grip',(.934,.994,side*.110),(.852,.994,side*.110),.015,metal)
    for y in (.958,1.034):
        round_prop(DOOR,'Escutcheon screw',(.934,y,side*.058),.0048,.0048,.003,brass,
                   turn=(math.pi/2,0,0),segments=12)

CLOCK = grp('Clock mounting',(0,2.088,-3.711),parent=OFFICE)
round_prop(CLOCK,'Red clock rim',(0,0,0),.192,.193,.048,clock_red,turn=(math.pi/2,0,0),segments=48)
round_prop(CLOCK,'Ivory clock dial',(0,0,.03),.166,.167,.013,clock_facing,turn=(math.pi/2,0,0),segments=48)
for i in range(60):
    angle = math.tau*i/60
    tick = i%5==0
    solid(CLOCK,'Minute mark',(.151*math.sin(angle),.151*math.cos(angle),.04),
          (.009 if tick else .003,.018 if tick else .009,.004),ink,
          bevel=.001,turn=(0,0,-angle))
HANDS=[]
for i,(length,width,material) in enumerate(((.089,.012,ink),(.128,.009,ink),(.150,.004,clock_red))):
    hand = grp('Clock hand pivot',(0,0,.050+i*.007),parent=CLOCK)
    solid(hand,'Clock pointer',(0,length/2,0),(width,length,.005),material,bevel=.001)
    HANDS.append(hand)

# Keep the first meter behind the doorway free for the door and handler.
CHAIRS=[]
for x in (-.86,.81):
    chair=grp('Spare room chair',parent=OFFICE)
    CHAIRS.append(chair)
    solid(OFFICE,'Bare desktop', (x,.776,-1.70), (1.14,.051,.65),walnut,bevel=.02)
    solid(OFFICE,'Brushed edge of desk top',(x,.755,-1.373),
          (1.086,.012,.011),brass,bevel=.003)
    solid(OFFICE,'Rear frame brace',(x,.463,-1.93),
          (.95,.052,.062),black_trim,bevel=.008)
    for side in (-1,1):
        solid(OFFICE,'Steel desk leg',(x+side*.46,.374,-1.69),(.046,.747,.56),metal,bevel=.009)
    solid(chair,'Chair seat',(x,.467,-2.24),(.46,.052,.49),rubber,bevel=.024)
    solid(chair,'Chair back',(x,.70,-2.46),(.45,.37,.059),rubber,bevel=.026)
    for dx in (-.167,.167):
        for dz in (-.165,.166):
            rod(chair,'Angled chair leg',(x+dx,.429,-2.24+dz),
                (x+dx*1.19,.018,-2.24+dz*1.14),.015,metal)
dry_tea = matte('Dry mug ring','#9c7859',.86)
MUG_RING = obj('Pale ring where mug stood',g_torus(.056,.0021,36,7),dry_tea,
               (.77,.805,-1.48),(-math.pi/2,0,0),OFFICE,ink=0)

room_tube = mat_emit('#dcf6ff',2.77)
ROOM_TUBE_GAIN = next(n for n in room_tube.node_tree.nodes if n.type=='EMISSION').inputs['Strength']
for z in (-2.37,.89,2.80):
    solid(OFFICE,'Fluorescent housing',(0,2.86,z),(1.55,.077,.24),metal,bevel=.015)
    solid(OFFICE,'Fluorescent diffuser',(0,2.811,z),(1.43,.028,.158),room_tube if z < 0 else white_tube,bevel=.009)
light(OFFICE,'Blue corridor practical','AREA',(-1.1,2.79,1.38),271,(.65,.79,1),size=1.45,
      aim=(0,1.22,.47))
light(OFFICE,'Quiet spare room practical','AREA',(0,2.78,-2.22),162,(.76,.86,1),size=1.18,
      aim=(0,.83,-2.61))
light(OFFICE,'Afternoon office spill','AREA',(1.82,2.13,2.87),202,(1,.70,.44),size=1.24,
      aim=(.12,1.17,.50))
light(OFFICE,'Cool back reflection','AREA',(-1.49,1.72,-2.91),81,(.56,.80,1),size=1.06,
      aim=(.8,1.14,-2.30))
practical_glow(threshold=2.1,strength=.14,size=.24)

MOVING_OBJECTS = [DOOR,*HANDS]

# Assets shared by the wide, detail and return angles.
ARM = reaching_arm(OFFICE)
cream_ceramic = matte('Tea ceramic','#d6cab2',.27)
orange_ceramic = matte('Orange mug glaze','#b36d49',.37)
tea = matte('Tea surface','#5d4032',.24)
ticket = matte('Muted pink transfer folder','#b77557',.71)
slate = matte('Device frame','#293b51',.47,.12)
screen = mat_emit('#78a5ae',1.05)
screen_idle = mat_emit('#426070',.59)
indicator = mat_emit('#eaa141',2.3)
coral = matte('Snack packet red','#ad493a',.54)

def mug(parent,name,loc,body):
    m=grp(name,loc,parent=parent)
    round_prop(m,'Mug body',(0,.061,0),.058,.049,.12,body,segments=40)
    obj('Lip ring',g_torus(.053,.006,40,8),body,(0,.121,0),(-math.pi/2,0,0),m,ink=0)
    round_prop(m,'Visible tea',(0,.116,0),.048,.047,.002,tea,segments=36)
    obj('Loop handle',g_torus(.032,.007,28,8),body,(.068,.060,0),parent=m,ink=0)
    return m

MUG_LEFT = mug(OFFICE,'First worker mug',(-.68,.803,-1.51),cream_ceramic)
MUG_RIGHT = mug(OFFICE,'Neighbor mug',(.77,.803,-1.48),orange_ceramic)
for i,(x,y,text_) in enumerate(((0,.119,'12'),(.123,0,'3'),(0,-.122,'6'),(-.125,0,'9'))):
    typography(CLOCK,'Clock numeral',text_,(x,y,.045),.031,.034,ink)
solid(OFFICE,'Vent body',(.94,2.67,-3.698),(1.06,.227,.174),plastic_cream,bevel=.028)
for x in (.47,.51,.56):
    solid(OFFICE,'Vent status lens',(x,2.704,-3.607),(.027,.010,.007),window_blue,bevel=.003)
for i in range(5):
    solid(OFFICE,'Angled circulation grille',(.98,2.614+i*.021,-3.606),
          (.82,.011,.016),black_trim,bevel=.002,turn=(-.23,0,0))
solid(OFFICE,'Spare room sill',(-1.47,1.49,-3.725),(1.08,.072,.21),walnut)
solid(OFFICE,'Frosted window',(-1.47,1.92,-3.709),(.96,.83,.024),window_blue)
for n in range(12):
    y=1.55+n*.064
    solid(OFFICE,'Lit edge of venetian blind',(-1.47,y,-3.673),
          (.916,.029,.024),metal,bevel=.002,turn=(.32,0,0))
for x in (-1.77,-1.18):
    solid(OFFICE,'Blind ladder tape',(x,1.92,-3.647),(.009,.78,.005),plastic_cream,bevel=.001)
pull = grp('Blind pull and weight',(-1.01,1.53,-3.61),parent=OFFICE)
rod(pull,'Hanging nylon pull',(0,0,0),(0,.746,0),.0038,plastic_cream)
ellipsoid(pull,'Blind pull cap',(0,-.026,0),(.011,.027,.010),plastic_cream)
for x in (-1.965,-1.475,-.975):
    solid(OFFICE,'Window mullion',(x,1.92,-3.679),(.035,.89,.038),metal,bevel=.006)
for y in (1.49,2.35):
    solid(OFFICE,'Window rail',(-1.47,y,-3.679),(1.02,.032,.038),metal,bevel=.005)
solid(OFFICE,'Corridor display frame',(1.12,1.79,.118),(.63,.45,.070),walnut)
solid(OFFICE,'Corridor display backing',(1.12,1.79,.156),(.55,.37,.018),badge,bevel=.005)
typography(OFFICE,'Corridor floor mark','LEVEL  04',(1.12,1.8,.169),.45,.096,ink)
for x in (-2.26,2.19):
    solid(OFFICE,'Hall return pier',(x,1.51,1.82),(.12,3.02,3.62),plaster)
    solid(OFFICE,'Hall return skirting',(x-math.copysign(.08,x),.075,1.82),
          (.046,.15,3.55),black_trim,bevel=.004)
    for z in (1.05,2.33):
        solid(OFFICE,'Hall return sound panel',(x-math.copysign(.071,x),1.55,z),
              (.042,.78,.76),door_paint,bevel=.023)
solid(OFFICE,'Corridor transverse wall',(0,1.50,3.58),(4.52,3.00,.13),plaster)
for x in (-1.24,.04,1.32):
    solid(OFFICE,'Far notice frame',(x,1.52,3.485),(.84,.56,.066),door_paint)
    solid(OFFICE,'Far frosted divider',(x,1.55,3.446),(.72,.409,.025),
          mat_emit('#a8bdcd',.70),bevel=.006)
solid(OFFICE,'Corridor wall bench',(-1.8,.476,1.36),(.61,.087,1.05),walnut)
solid(OFFICE,'Bench back',(-2.07,.66,1.36),(.08,.27,1.05),walnut)
for z in (.96,1.76):
    rod(OFFICE,'Bench bracket',(-1.98,.45,z),(-1.68,.31,z),.026,black_trim)
    rod(OFFICE,'Bench foot',(-1.85,.44,z),(-1.85,.018,z),.026,black_trim)
for x in (-1.48,1.51):
    solid(OFFICE,'Corridor oak wainscot',(x,.49,.107),(1.67,.94,.093),walnut)
    solid(OFFICE,'Wall guard rail',(x,.95,.192),(1.67,.07,.089),black_trim,bevel=.009)
    for i in range(4):
        solid(OFFICE,'Wainscot seam',(x+(i-1.5)*.39,.49,.16),
              (.012,.87,.012),brass,bevel=.002)
solid(OFFICE,'Emergency call plate',(1.57,1.25,.145),(.165,.278,.073),black_trim,bevel=.017)
solid(OFFICE,'Emergency switch insert',(1.57,1.27,.185),(.126,.166,.012),clock_red,bevel=.007)
solid(OFFICE,'Ready light',(1.57,1.37,.193),(.058,.015,.01),indicator,bevel=.004)
typography(OFFICE,'Access button label','CALL',(1.57,1.242,.196),.105,.032,badge)
for x in (-1.4,-1.18):
    solid(OFFICE,'Corridor recessed light recess',(x- .09,2.78,2.47),
          (.146,.07,.48),black_trim)
    solid(OFFICE,'Corridor amber light bar',(x-.09,2.737,2.47),
          (.06,.028,.42),mat_emit('#ffc777',3.4),bevel=.007)
light(OFFICE,'Amber light in the outer hall','AREA',(-1.4,2.68,2.36),
      204,(1.,.63,.33),size=.41,aim=(-.57,1.04,.22))
light(OFFICE,'Turquoise rim from the inner room','AREA',(.64,2.24,-3.37),
      106,(.26,.81,1.),size=.59,aim=(-.81,1.12,-1.68))

def folder(parent,name,loc,value):
    group = grp(name,loc,parent=parent)
    solid(group,'Card folder',(0,.012,0),(.408,.023,.326),ticket,bevel=.012)
    solid(group,'Paper stack',(0,.029,-.014),(.347,.014,.27),paper,bevel=.004)
    typography(group,'Print on top sheet',value,(0,.037,-.032),.325,.037,ink,turn=(-math.pi/2,0,0))
    for i,(width,z) in enumerate(((.219,.016),(.252,.051),(.178,.087))):
        solid(group,'Printed rule',(0,.038,z),(width,.001,.0032),ink,bevel=0)
    return group

def phone(parent,name):
    p=grp(name,parent=parent)
    solid(p,'Phone frame',(0,0,0),(.108,.191,.018),slate,bevel=.009,ink=.001)
    solid(p,'Phone display',(0,0,.011),(.093,.165,.004),screen_idle,bevel=.008)
    for i,w in enumerate((.06,.046,.055)):
        solid(p,'Conversation line',(-.013,.045-i*.032,.014),(w,.012,.002),screen,bevel=.003)
    return p

PHONE = phone(OFFICE,'Neighbor handset')
SNACK = grp('Crinkle snack packet',(-1.05,.803,-1.63),parent=OFFICE)
solid(SNACK,'Red snack packet',(0,.017,0),(.16,.033,.204),coral,bevel=.014)
solid(SNACK,'Yellow packet label',(0,.035,0),(.105,.002,.087),clock_facing,
      bevel=.006)

ACTIVE = grp('Main office')
SETS['active']=ACTIVE
SET_LIGHT['active']=('#557db1',.20)
solid(ACTIVE,'Office floor',(0,-.067,-.11),(8.4,.134,6.2),carpet)
for center,height in ((.525,1.05),(2.80,.39)):
    solid(ACTIVE,'End wall around window bank',(0,center,-3.06),(8.4,height,.18),plaster)
for x in (-3.85,-1.70,0,1.70,3.85):
    solid(ACTIVE,'Deep window reveal',(x,1.812,-3.03),(.21,1.55,.38),black_trim)
solid(ACTIVE,'Continuous dark window sill',(0,1.065,-2.92),(8.12,.093,.45),black_trim,bevel=.011)
solid(ACTIVE,'Sky panel beyond real skyline',(0,2.41,-8.70),(15,6,.09),mat_emit('#527dae',.66))
for k in range(23):
    x=(k-11)*.51
    depth=-5.38-(k%4)*.66
    height=.65+((k*37)%14)*.094
    tower=(black_trim,door_paint,window_blue)[k%3]
    solid(ACTIVE,'Distant building with depth',(x,height*.5+.11,depth),
          (.38,height,.39),tower,bevel=.004)
    for l in range(int(height/.19)):
        if (k*3+l)%5 != 0:
            solid(ACTIVE,'Lit city office',(x,height-.02-l*.158,depth+.203),
                  (.17,.054,.005),mat_emit('#f9c988',.89),bevel=.001)
solid(ACTIVE,'Window wall',(-3.59,1.42,-.32),(.18,2.84,5.3),plaster)
for i in range(4):
    x=(i-1.5)*1.69
    for dx in (-.72,0,.72):
        solid(ACTIVE,'Glazed grid mullion',(x+dx,1.83,-2.926),(.041,1.58,.041),metal)
    for y in (1.10,1.72,2.60):
        solid(ACTIVE,'Glazed grid rail',(x,y,-2.926),(1.49,.051,.049),metal)
    solid(ACTIVE,'Upper blind valance',(x,2.53,-2.896),(1.45,.112,.11),black_trim,bevel=.006)
    for row in range(3+i%2):
        solid(ACTIVE,'Blue aluminum blind slat',(x,2.42-row*.084,-2.866),
              (1.433,.032,.073),metal,bevel=.003,turn=(.23,0,0))
for z in (-.9,1.05):
    solid(ACTIVE,'Light trough',(0,2.89,z),(3.4,.065,.25),metal)
    solid(ACTIVE,'Light diffuser',(0,2.85,z),(3.27,.024,.182),white_tube,bevel=.007)

desk_y=.805
for x,z in ((-1.6,-1.59),(.1,-1.50),(1.81,-1.57),(-2.43,.71),(2.41,.66)):
    solid(ACTIVE,'Office worktop',(x,desk_y-.026,z),(1.39,.054,.70),walnut,bevel=.016)
    for spacing in (-.565,.565):
        solid(ACTIVE,'Office side pedestal',(x+spacing,.395,z),(.12,.79,.55),door_paint)
    solid(ACTIVE,'Upholstered desk divider',(x,.96,z-.357),(1.38,.31,.052),
          hazard_orange if z < -.9 else black_trim,bevel=.018)
    solid(ACTIVE,'Divider aluminum cap',(x,1.117,z-.357),(1.398,.022,.064),
          metal,bevel=.005)
    solid(ACTIVE,'Desk drawer inset',(x-.54,.557,z+.287),(.12,.307,.038),black_trim,bevel=.009)
    for y in (.51,.615):
        solid(ACTIVE,'Drawer pull',(x-.54,y,z+.311),(.076,.014,.018),metal,bevel=.005)
    solid(ACTIVE,'Monitor foot',(x,.823,z-.15),(.211,.024,.182),rubber)
    solid(ACTIVE,'Monitor riser',(x,.913,z-.18),(.055,.162,.043),metal)
    solid(ACTIVE,'Monitor housing',(x,1.124,z-.19),(.426,.288,.050),slate,bevel=.021)
    solid(ACTIVE,'Monitor glass',(x,1.124,z-.159),(.38,.243,.014),screen_idle,bevel=.010)
    solid(ACTIVE,'Monitor side menu',(x-.152,1.131,z-.148),(.051,.188,.004),slate,bevel=.003)
    for row,w in enumerate((.17,.116,.19)):
        solid(ACTIVE,'Status line',(x+.029,1.19-.052*row,z-.148),(w,.012,.004),screen,bevel=.003)
    solid(ACTIVE,'Monitor power diode',(x+.171,1.002,z-.158),(.012,.005,.004),indicator,bevel=.002)
    ellipsoid(ACTIVE,'Mouse',(x+.30,.832,z+.146),(.038,.023,.066),black_trim)
    for i in range(3):
        solid(ACTIVE,'Standing folder',(x+.46+i*.035,.943,z-.244),
              (.024,.277-i*.014,.188),(hazard_orange,door_paint,clock_red)[i],bevel=.003)
    if x>0:
        solid(ACTIVE,'Desk blotter',(x+.30,.809,z-.021),(.25,.009,.23),black_trim,bevel=.013)
    for row in range(3):
        for col in range(9):
            solid(ACTIVE,'Individual keyboard key',(x+(col-4)*.034,.827,z+.14+(row-1)*.03),
                  (.027,.014,.024),badge,bevel=.004)

for x in (-2.43,2.41):
    rod(ACTIVE,'Desk lamp upright',(x,.805,.63),(x,1.22,.63),.015,brass)
    rod(ACTIVE,'Desk lamp elbow',(x,1.22,.63),(x+.21,1.40,.46),.018,brass)
    round_prop(ACTIVE,'Domed task lamp shade',(x+.21,1.395,.46),.059,.135,.103,
               black_trim,ink=.001)
    round_prop(ACTIVE,'Task lamp diffuser',(x+.21,1.337,.46),.098,.095,.010,
               mat_emit('#ffc381',3.1))
    light(ACTIVE,'Amber desk pool','AREA',(x+.21,1.325,.46),31,(1,.61,.34),size=.17,aim=(x,.80,.53))

tray = grp('In tray on the familiar desk',(-.36,desk_y,-1.39),parent=ACTIVE)
solid(tray,'Walnut tray',(0,.023,0),(.51,.046,.54),walnut,bevel=.018)
for x in (-.238,.238):
    solid(tray,'Tray lip',(x,.049,0),(.027,.044,.54),walnut,bevel=.007)
TRANSFER = folder(ACTIVE,'Reassignment folder',(-.36,desk_y+.046,-1.48),'NEW ASSIGNMENT')
TRANSFER_ARM = reaching_arm(ACTIVE)
BADGE_MARKER = grp('Staff badge',(.21,.86,-1.21),parent=ACTIVE)
solid(BADGE_MARKER,'Badge card',(0,0,0),(.094,.138,.013),badge,bevel=.007)
solid(BADGE_MARKER,'Badge stripe',(0,.044,.008),(.081,.022,.002),metal,bevel=.003)
typography(BADGE_MARKER,'Active status','ACTIVE',(0,-.021,.009),.079,.023,ink)
REPLACEMENT_PHOTO = grp('New personal frame',(.428,.807,-1.38),parent=ACTIVE)
solid(REPLACEMENT_PHOTO,'Photo frame stand',(0,.069,0),(.109,.150,.027),walnut,
      bevel=.01,turn=(-.12,0,0))
solid(REPLACEMENT_PHOTO,'Photo print',(0,.074,.021),(.086,.125,.008),clock_facing,bevel=.004)
solid(REPLACEMENT_PHOTO,'Colored photo detail',(0,.077,.026),(.038,.061,.003),coral,bevel=.003)
light(ACTIVE,'Warm open office key','AREA',(-2.3,2.67,1.71),295,(1,.76,.50),size=.94,aim=(0,1.22,-1.04))
light(ACTIVE,'Blue office window bounce','AREA',(2.01,2.21,-2.3),255,(.41,.68,1),size=1.42,
      aim=(-.12,1.09,-.41))
light(ACTIVE,'Office ceiling pool','AREA',(.10,2.82,-.15),109,(.78,.88,1),size=1.32,aim=(0,.92,-1.44))

VEND = grp('Vending alcove')
SETS['vending']=VEND
SET_LIGHT['vending']=('#506f88',.25)
solid(VEND,'Alcove vinyl',(0,-.063,.4),(5.2,.126,4.8),lino)
solid(VEND,'Green tile wall',(0,1.49,-1.15),(5.4,2.98,.14),tiles)
solid(VEND,'Vending body',(.36,.99,-.58),(1.07,1.98,.68),slate,bevel=.045,ink=.001)
solid(VEND,'Display inset',(.21,1.24,-.224),(.67,.95,.025),rubber,bevel=.025)
for x in (-.095,.512):
    solid(VEND,'Recessed cyan light strip',(x,1.236,-.148),(.012,.91,.008),
          mat_emit('#70ddff',2.3),bevel=.003)
solid(VEND,'Vending selection display',(.734,1.386,-.196),(.103,.098,.012),screen_idle,bevel=.005)
typography(VEND,'Stock price','150',(.733,1.393,-.186),.084,.051,badge)
can_colors = (
    matte('Yuzu yellow soda foil','#d1a33f',.28,.37,.19),
    matte('Red plum soda foil','#a23956',.27,.42,.15),
    matte('Aqua ramune soda foil','#349c93',.28,.37,.19),
)

def soda_can(parent,name,position,color):
    can=grp(name,position,parent=parent)
    round_prop(can,'Printed curved aluminum can',(0,0,0),.032,.034,.122,color,segments=32)
    for y in (-.061,.061):
        round_prop(can,'Rolled silver can rim',(0,y,0),.0328,.0328,.010,metal,segments=32)
    solid(can,'Pull tab',(0,.067,.006),(.015,.004,.024),brass,bevel=.004)
    solid(can,'Paper label',(.000,.004,.034),(.036,.054,.004),plastic_cream,bevel=.007)
    typography(can,'Soda label','SODA',(0,.003,.037),.031,.011,ink)
    return can

for y in (.96,1.24,1.51):
    solid(VEND,'Display shelf',(.21,y,-.196),(.615,.033,.065),metal)
    for j in range(5):
        x=-.026+.119*j
        soda_can(VEND,'Stocked soda can',(x,y+.0825,-.184),can_colors[j%3])
        solid(VEND,'Selection number lamp',(x,y-.025,-.158),(.070,.015,.012),indicator,bevel=.004)
solid(VEND,'Payment strip',(.735,1.07,-.22),(.131,.54,.028),rubber)
solid(VEND,'Coin slot',(.735,1.23,-.198),(.046,.096,.010),metal)
pickup_shadow = matte('Unlit pickup recess','#101b26',.76)
solid(VEND,'Collection recess back',(.285,.354,-.230),(.60,.206,.016),pickup_shadow)
solid(VEND,'Collection floor',(.285,.245,-.160),(.60,.025,.155),rubber,bevel=.005)
solid(VEND,'Collection hood',(.285,.458,-.160),(.60,.029,.155),slate,bevel=.005)
for side in (-1,1):
    solid(VEND,'Collection side rail',(.285+side*.292,.350,-.160),
          (.028,.193,.155),slate,bevel=.004)
solid(VEND,'Collection lip',(.285,.261,-.084),(.60,.022,.018),metal,bevel=.003)
VEND_CAN = soda_can(VEND,'Can in delivery slot',(.36,.2915,-.162),can_colors[1])
VEND_CAN.rotation_euler.z=math.pi/2
typography(VEND,'Stock mark','RESTOCK',(.29,1.85,-.215),.54,.083,badge)
light(VEND,'Vending recess glow','AREA',(-.33,1.51,.67),98,(.45,.72,1),size=.8,aim=(.30,1.36,-.21))
light(VEND,'Warm hall edge','AREA',(1.36,1.93,1.84),74,(1,.71,.48),size=.88,aim=(.12,1.04,-.37))

PAPERWORK = grp('Reassignment paperwork')
SETS['paperwork']=PAPERWORK
SET_LIGHT['paperwork']=('#677d9d',.19)
solid(PAPERWORK,'Document desk',(0,.741,0),(3.8,.112,2.9),walnut,bevel=.014)
for i in range(5):
    solid(PAPERWORK,'Paper in legal pad',(0,.806+i*.005,-.05),(.633,.005,.505),paper,
          bevel=.004,turn=(0,i*.023,0))
def sheet_heading(parent,heading,y,z,width,color=ink):
    typography(parent,'Document printing',heading,(0,y,z),width,.039,color,turn=(-math.pi/2,0,0))
sheet_heading(PAPERWORK,'LABOR CONTRACT ACT',.83,-.222,.58)
sheet_heading(PAPERWORK,'ARTICLE 16',.83,-.135,.35)
for i in range(4):
    solid(PAPERWORK,'Printed rules',(0,.834,-.086+i*.048),(.414-i*.029,.001,.006),ink,bevel=0)
RESIGN = folder(PAPERWORK,'Blank resignation folder',(.68,.803,.42),'RESIGNATION')
PAPER_ARM = reaching_arm(PAPERWORK)
PAPER_CUFF = grp('Midnight jacket cuff',parent=PAPER_ARM[0])
round_prop(PAPER_CUFF,'Folded wool sleeve',(0,.016,0),.042,.033,.072,black_trim,segments=24)
round_prop(PAPER_CUFF,'White shirt cuff',(0,-.022,0),.033,.030,.016,plastic_cream,segments=24)
ellipsoid(PAPER_CUFF,'Cuff button',(.023,-.024,.024),(.006,.008,.005),brass)
pad = matte('Desk pad leather','#52444a',.78)
solid(PAPERWORK,'Ink blotter',(0,.799,-.03),(1.67,.007,.97),pad,bevel=.035)
for y in (.813,.825):
    solid(PAPERWORK,'Brass paper fastener',(-.265,y,-.254),(.075,.007,.019),brass,bevel=.003)
for x,z in ((-.71,-.34),(.72,-.46)):
    holder=grp('Ink pen', (x,.815,z),parent=PAPERWORK)
    holder.rotation_euler.y=.34
    rod(holder,'Lacquered fountain pen',(0,0,-.086),(0,0,.071),.0106,black_trim,segments=16)
    rod(holder,'Brass pen clip',(0,.012,.02),(0,.012,.072),.0036,brass,segments=8)
    rod(holder,'Pen cap band',(0,0,.016),(0,0,.024),.012,brass,segments=24)
light(PAPERWORK,'Raked document light','AREA',(-1,1.86,.75),216,(1,.75,.50),size=.67,aim=(0,.82,-.16))
light(PAPERWORK,'Cool edge along paper','AREA',(.95,1.21,-.81),83,(.48,.73,1),size=.74,aim=(0,.82,0))

MOVING_OBJECTS.extend([ARM[0],*CHAIRS,MUG_LEFT,MUG_RIGHT,MUG_RING,PHONE,SNACK,TRANSFER,
                       BADGE_MARKER,REPLACEMENT_PHOTO,VEND_CAN,RESIGN,TRANSFER_ARM[0],PAPER_ARM[0]])

TEAM_PHONE = phone(OFFICE,'Quiet team chat')
TEAM_PHONE.location=(-.98,.882,-1.53)
TEAM_PHONE.rotation_euler.x=-.73
TEAM_STATUS=grp('Team status dimmed',parent=TEAM_PHONE)
solid(TEAM_STATUS,'Empty chat overlay',(0,-.012,.017),(.087,.086,.004),rubber,bevel=.005)
typography(TEAM_STATUS,'Inbox status','NO NEW',(0,.001,.021),.080,.018,badge)
typography(TEAM_STATUS,'Inbox label','MESSAGES',(0,-.024,.021),.080,.015,badge)
FRIDAY = grp('Friday desk calendar',(1.10,1.32,.112),parent=OFFICE)
solid(FRIDAY,'Calendar backing',(0,0,0),(.333,.282,.026),paper,bevel=.008)
solid(FRIDAY,'Calendar header',(0,.106,.019),(.333,.061,.007),clock_red,bevel=.003)
typography(FRIDAY,'Weekday title','FRIDAY',(0,.105,.025),.239,.043,badge)
FRIDAYS=[]
for index,date in enumerate(('08','15','22')):
    page=grp('Friday date page',parent=FRIDAY)
    typography(page,'Calendar number',date,(0,-.031,.023),.218,.142,ink)
    FRIDAYS.append(page)
OUTSIDE_KEY=next(l for l in OFFICE.children if l.type=='LIGHT' and l.name.startswith('Afternoon office spill'))
INSIDE_KEY=next(l for l in OFFICE.children if l.type=='LIGHT' and l.name.startswith('Quiet spare room practical'))
MOVING_OBJECTS.extend([TEAM_PHONE,FRIDAY])

performance=Path('Blender/performance.py')
exec(compile(performance.read_text(encoding='utf-8'),str(performance),'exec'))

WINDOW_KEY = light(OFFICE,'Evening light spilling from frosted glass','SPOT',
                   (-1.53,2.24,-3.45),110,(1,.70,.36),size=.24,aim=(.67,1.01,-2.38))
WINDOW_KEY.data.spot_size = math.radians(51)
WINDOW_KEY.data.spot_blend = .43

# The fluorescent fixtures hang under actual tiled ceilings.
ceiling = matte('Warm grey acoustic ceiling','#a6aba4',.84)
for ix in range(8):
    x=(ix-3.5)*.593
    for iz in range(13):
        z=(iz-6)*.571
        solid(OFFICE,'Acoustic ceiling panel',(x,2.992,z),(.584,.042,.562),ceiling,bevel=.003)
for ix in range(14):
    x=(ix-6.5)*.56
    for iz in range(10):
        z=(iz-4.5)*.60
        solid(ACTIVE,'Open office acoustic panel',(x,2.992,z),(.550,.044,.590),ceiling,bevel=.003)

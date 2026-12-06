"""Reentry, Esperance, press, terminal, radio booth, and NASA lab."""

space = location('orbit','Skylab on its final orbit','#08112d',.29)
# Light the distant Earth independently so the nearby model cannot cast a scaled-up shadow on it.
ocean_mat = mat_emit('#253e71', .91)
ocean_nodes = ocean_mat.node_tree
ocean_normal = ocean_nodes.nodes.new('ShaderNodeNewGeometry')
ocean_light = ocean_nodes.nodes.new('ShaderNodeVectorMath')
ocean_light.operation = 'DOT_PRODUCT'
ocean_light.inputs[1].default_value = (-.43,-.46,.77)
ocean_ramp = ocean_nodes.nodes.new('ShaderNodeValToRGB')
ocean_ramp.color_ramp.elements[0].color = hexc('#14264c')
ocean_ramp.color_ramp.elements[1].color = hexc('#456d9e')
ocean_nodes.links.new(ocean_normal.outputs['Normal'],ocean_light.inputs[0])
ocean_nodes.links.new(ocean_light.outputs['Value'],ocean_ramp.inputs['Fac'])
ocean_nodes.links.new(ocean_ramp.outputs['Color'],ocean_nodes.nodes['Emission'].inputs['Color'])
airglow = mat_emit('#466bac', .55)
planet = ellipsoid(space,'Earth limb over the Indian Ocean',(0,-22,-25),(30,18,18),
                   ocean_mat,resolution=(72,36))
ellipsoid(space,'Far edge of the atmosphere',(0,-22.6,-25.32),(30.2,18,18),airglow,
          resolution=(72,30))
faint_star = mat_emit('#aebcd7',1.2)
bright_star = mat_emit('#cee8ff',2.6)
sky_rng = random.Random(411)
for i in range(146):
    distance = sky_rng.uniform(.018,.065)
    ellipsoid(space,'Background star',(sky_rng.uniform(-36,36), sky_rng.uniform(-11,32), -52),
              (distance,distance,distance),bright_star if i%9==0 else faint_star,resolution=(6,4))
light(space,'Sun on the workshop','SUN',(-6,7,7),2.35,(1,.79,.58),size=.08,aim=(0,0,0))
light(space,'Blue Earth bounce','AREA',(0,-3,4),240,(.42,.61,1),size=5,aim=(0,0,0))
light(space,'Superheated wake','POINT',(-2.8,-.56,1.1),36,(1,.30,.07),size=1.15)

station = grp('Skylab', parent=space)
workshop = grp('Orbital workshop and docking adapter',parent=station)
gold = surface('Wrinkled solar umbrella', '#824c2a', '#d9a95a', grain=(13,43,33), scale=8, bump=.20,rough=.49)
panel = surface('Blue photovoltaic cells', '#162237', '#426eab', grain=(8,23,4),scale=9,bump=.13,rough=.35)
axial = (0,0,-math.pi/2)
round_prop(workshop,'Workshop cylinder',(-.59,0,0),.71,.71,2.86,metal,turn=axial,segments=56)
for x,r,l,m in ((-2.07,.72,.17,cream),(-1.87,.728,.083,steel),(-1.27,.723,.052,cream),
               (-.45,.726,.07,steel),(.47,.719,.073,cream),(.86,.71,.19,metal)):
    round_prop(workshop,'Circumferential band',(x,0,0),r,r,l,m,turn=axial,segments=48)
for j in range(18):
    angle = j*math.tau/18
    y,z = math.cos(angle)*.713, math.sin(angle)*.713
    rod(workshop,'Workshop rib',(-1.93,y,z),(.59,y,z),.020,cream,segments=8)
solid(workshop,'Gold sunshade at the workshop',(-.57,.02,.718),(1.81,1.04,.08),gold,bevel=.052)
for i in range(7):
    rod(workshop,'Gold foil stitch',(-1.43+i*.27,-.48,.768),(-1.39+i*.27,.50,.765),.009,brass,segments=6)
for x,r,l,m in ((1.085,.52,.29,metal),(1.40,.45,.40,cream),(1.80,.36,.44,metal),(2.09,.24,.19,steel)):
    round_prop(workshop,'Forward modules',(x,0,0),r,r,l,m,turn=axial,segments=32)
round_prop(workshop,'Dark docking port',(2.194,0,0),.169,.169,.016,steel,turn=axial)
for x in (-2.11,-1.70,.77,1.23):
    for y in (-.23,.23):
        solid(workshop,'Service plate',(x,y,.75),(.063,.11,.028),steel,bevel=.009)
rod(workshop,'Radio mast',(1.58,.43,.06),(2.18,1.19,.06),.026,metal)
rod(workshop,'Antenna crosspiece',(2.07,1.05,-.28),(2.07,1.05,.40),.018,metal)

workshop_wing = grp('Single surviving workshop solar wing',(-.48,-.50,-.23),parent=station)
rod(workshop_wing,'Wing root', (0,0,0),(0,-.67,.08),.10,metal)
for py in (-1.08,-1.69,-2.30):
    solid(workshop_wing,'Wing aluminum chassis',(0,py,.08),(1.28,.59,.066),metal,bevel=.018)
    solid(workshop_wing,'Wing blue cells',(0,py,.129),(1.21,.55,.036),panel,bevel=.010)
    for ix in range(1,8):
        x = .151*(ix-4)
        solid(workshop_wing,'Cell stripes',(x,py,.153),(.010,.538,.008),cream,bevel=0)
    for iy in (-.16,0,.16):
        solid(workshop_wing,'Cell horizontal buses',(0,py+iy,.153),(1.18,.010,.008),steel,bevel=0)

telescope = grp('Apollo Telescope Mount', (1.10,.59,-.1),parent=station)
round_prop(telescope,'Telescope barrel',(0,.46,0),.39,.46,1.0,cream,segments=32)
round_prop(telescope,'Telescope face',(0,.982,0),.32,.32,.055,steel)
for j in range(4):
    arm = grp('ATM solar petal',parent=telescope)
    arm.rotation_euler.y = j*math.pi/2 + .31
    rod(arm,'Cell arm',(.30,.54,0),(1.13,.54,0),.039,metal)
    for x in (.76,1.15):
        solid(arm,'Telescope petal frame',(x,.54,0),(.40,.048,.53),metal,bevel=.009)
        solid(arm,'Telescope petal cells',(x,.572,0),(.365,.019,.48),panel,bevel=.005)
        for z in (-.14,-.04,.06,.16):
            solid(arm,'Small cell buses',(x,.585,z),(.35,.009,.006),cream,bevel=0)

sparks = (mat_emit('#ff8d39',2.5),mat_emit('#ffd79b',4.7),mat_emit('#da6036',1.35))
orbit_shards = [grp(f'Reentry fragment {j+1}',parent=space) for j in range(10)]
for j, shard in enumerate(orbit_shards):
    solid(shard,'Separated plating',(0,0,0),(.15+.04*(j%4),.10+.03*(j%3),.084),metal,
          bevel=.011,turn=(.34*j,.55,.36))
    ellipsoid(shard,'Incandescent fragments',(-.10,0,0),(.25,.065,.077),sparks[j%3])
    ellipsoid(shard,'Slender plasma trail',(-.52-j*.03,.018,0),(.46+.06*j,.019,.024),sparks[(j+2)%3])
MOVING_OBJECTS.extend([station,*orbit_shards])

mission = location('mission','Skylab coordination console','#384865',.35)
room_shell(mission,matte('Operations floor','#505864',.68),matte('Operations blue block','#64768a',.72))
wall_label(mission,'Mission Control panel','HOUSTON  /  MISSION CONTROL',(0,2.50,-2.41),
           (2.36,.30),blue)
wall_label(mission,'Displayed calendar','JULY 1979',(-.82,1.73,-2.40),(.91,.254),rust)
desk(mission,'Mission console stand',0,.78,2.60,.86,.87)
solid(mission,'Slanted console shell',(0,.97,.86),(2.34,.19,.67),steel,bevel=.053,turn=(.11,0,0))
for x in (-.75,-.43,-.11,.21,.53,.85):
    for row in range(3):
        solid(mission,'Translucent indicator',(x,1.068+row*.010,.99-.10*row),(.098,.022,.049),
              rust if row==0 else brass if row==1 else teal,bevel=.006)
tracking_screen = grp('Cathode ray tracking display',(.64,1.34,.52),parent=mission)
solid(tracking_screen,'Radar CRT case',(0,0,0),(.83,.56,.23),steel,bevel=.06)
solid(tracking_screen,'Glowing glass CRT',(0,0,.126),(.70,.43,.035),mat_emit('#263f42',.85),bevel=.048)
for x in (-.21,-.11,0,.11,.21):
    solid(tracking_screen,'CRT calibration vertical',(x,0,.144),(.004,.38,.003),green,bevel=0)
for y in (-.12,0,.12):
    solid(tracking_screen,'CRT calibration horizontal',(0,y,.145),(.60,.004,.003),green,bevel=0)
for i in range(12):
    phase = i/11
    ellipsoid(tracking_screen,'Orbital solution projected dot',(-.286+.57*phase,.13-.25*phase,.154),
              (.009,.008,.006),mat_emit('#8eb284',.75))
tracking_dot = ellipsoid(tracking_screen,'Skylab radar return',(-.282,.134,.157),(.021,.020,.006),
                         mat_emit('#c3eeb5',2.65))
mission_toggle = grp('Tracking mode switch',(-.08,1.078,1.015),parent=mission)
rod(mission_toggle,'Tracking switch stem',(0,0,0),(0,.052,0),.009,metal)
ellipsoid(mission_toggle,'Red switch grip',(0,.056,0),(.021,.013,.016),rust)
mission_arm = reaching_arm(mission)
light(mission,'Late night warm console key','AREA',(-1.52,2.94,2.83),467,(1,.74,.50),size=2.61,
      aim=(-.07,1.11,.62))
light(mission,'Cool office spill','AREA',(1.67,2.31,2.57),187,(.58,.82,1),size=1.82,
      aim=(.3,1.14,.62))
MOVING_OBJECTS += [tracking_dot,mission_toggle,mission_arm[0]]


yard = location('yard','Esperance backyard, July 1979','#223854',.41)
yard_ground = surface('Esperance sandy lawn', '#303a39', '#596552', grain=(18,1,16),scale=7,bump=.29)
shed_wood = surface('Weathered green painted boards', '#293f42', '#547371', grain=(18,.62,14),
                    scale=4,bump=.28)
roof_metal = surface('Weathered galvanized roof', '#495467', '#7b858c', grain=(24,9,2),
                     scale=8,metal=.43,bump=.17)
fence = surface('Garden pickets', '#4b4148', '#7d6c69', grain=(14,.55,17),bump=.17)
solid(yard,'Ground', (0,-.086,-.94),(16,.172,15),yard_ground,bevel=0)
for i in range(53):
    x = -6.5+.25*i
    solid(yard,'Fence picket',(x,.69,-1.82),(.223,1.38,.076),fence,bevel=.007)
for y in (.34,1.0):
    solid(yard,'Fence rail',(0,y,-1.755),(13.2,.091,.103),wood_dark)
for x in (-4.2,-3.2,2.33,3.14,4.16):
    rod(yard,'Garden tree trunk',(x,0,-2.35),(x-.15,2.6,-2.53),.113,wood_dark)
    for i in range(3):
        ellipsoid(yard,'Tree canopy',(x+.29*(i-1),2.28+.34*i,-2.50),(.79,.58,.57),green)
for i in range(17):
    x,z = sky_rng.uniform(-5.7,5.7),sky_rng.uniform(-.4,3.8)
    if abs(x-.42) < .75 and z < 1.62:
        continue
    ellipsoid(yard,'Ground scatter',(x,.014,z),(.13,.019,.073),clay,turn=(0,i*.71,0))
for x in (-1.85,.23):
    for z in (-1.04,.45):
        solid(yard,'Shed corner post',(x,.87,z),(.116,1.74,.11),teal)
for i in range(16):
    solid(yard,'Front shed board',(-1.76+i*.127,.833,.405),(.123,1.667,.085),shed_wood,bevel=.004)
    solid(yard,'Back shed board',(-1.76+i*.127,.833,-1.06),(.123,1.667,.085),shed_wood,bevel=.004)
for x in (-1.86,.23):
    for i in range(12):
        solid(yard,'Shed side board',(x,.846,-.973+i*.117),(.082,1.691,.112),shed_wood,bevel=.004)
wall_label(yard,'Garden shed plaque','ESPERANCE',(-1.21,1.50,.463),(.59,.12),wood_dark)
solid(yard,'Garden shed door',(-.74,.765,.47),(.71,1.53,.078),teal)
for y in (.27,1.25):
    solid(yard,'Shed door brace',(-.74,y,.516),(.61,.080,.055),shed_wood)
round_prop(yard,'Shed door knob',(-.52,.84,.543),.032,.035,.041,brass,turn=(math.pi/2,0,0))
shed_ridge_y = 1.928
shed_ridge_z = -.34
shed_slope = .288
shed_eave_z = .552

def roof_surface(z):
    return shed_ridge_y - shed_slope*abs(z - shed_ridge_z)

for side in (-1,1):
    z = shed_ridge_z+side*.441
    tilt = side*math.atan(shed_slope)
    solid(yard,'Sloped sheet metal',(-.81,roof_surface(z)-.021,z),
          (2.28,.042,.931),roof_metal,bevel=.005,turn=(tilt,0,0))
    for i in range(30):
        x = -1.896+i*.075
        rod(yard,'Corrugation crest',(x,shed_ridge_y-.007,shed_ridge_z),
            (x,roof_surface(shed_eave_z),shed_ridge_z+side*.887),.007,roof_metal,segments=6)
rod(yard,'Roof ridge cap',(-1.98,shed_ridge_y+.018,shed_ridge_z),
    (.35,shed_ridge_y+.018,shed_ridge_z),.026,metal)
rod(yard,'Near gutter',(-2.0,roof_surface(shed_eave_z)-.051,shed_eave_z+.021),
    (.37,roof_surface(shed_eave_z)-.051,shed_eave_z+.021),.022,steel)
practical_lantern(yard,(.34,1.34,.49),power=36)
light(yard,'Blue Southern sky','AREA',(-2.91,5.05,2.17),574,(.49,.66,1),size=4.9,aim=(-.42,.61,.33))
light(yard,'Yard warm bounce','AREA',(1.74,2.76,2.88),160,(1,.74,.51),size=2.2,aim=(.30,.59,.57))
grass = matte('Grass clumps', '#526c53', .82)
for i in range(78):
    x,z = sky_rng.uniform(-4.5,4.5),sky_rng.uniform(-.25,2.80)
    if -.10 < x < 1.50 and z < 1.65:
        continue
    rod(yard,'Yard grass blade',(x,0,z),(x+.013,.037+sky_rng.random()*.085,z-.017),.009,grass,segments=5)
yard_chips = [fragment(yard,f'Shed fragment {j+1}',dims,71+j)
              for j,dims in enumerate(((.018,.010,.011),(.014,.008,.009),(.013,.006,.009)))]
yard_air = [ellipsoid(yard,'High atmospheric streak',(0,0,0),(.62+.11*i,.017,.023),
                      sparks[i%3],turn=(0,0,-.22),resolution=(12,6)) for i in range(8)]
yard_bag = bag_model(yard,'Open bag in Esperance')
yard_arm = reaching_arm(yard)
MOVING_OBJECTS += [*yard_chips,*yard_air,yard_bag,yard_arm[0]]

press = location('press','Letterpress room','#474b59',.32)
room_shell(press, surface('Blue industrial floor', '#42464e', '#6a6a70', scale=11),
           masonry('Press room brick', '#806a65', '#9e8e83', '#5c4f53'))
for x in (-2.3,1.7):
    ceiling_fixture(press,x,-.96)
    light(press,'Warm factory fixture','AREA',(x,2.87,-.22),230,(1,.71,.45),size=1.35,aim=(0,1,.63))
light(press,'Press paper fill','AREA',(.37,2.73,2.73),415,(.68,.82,1),size=2.5,aim=(0,1,.4))
for x in (-.91,.91):
    solid(press,'Cast iron press upright',(x,.83,.18),(.17,1.65,1.59),steel,bevel=.063)
    for y in (.45,1.20):
        for z in (-.45,.73):
            round_prop(press,'Press fastener',(x+.09,y,z),.039,.039,.027,brass,turn=axial,segments=6)
solid(press,'Cast iron press crossbar',(0,1.58,.13),(1.70,.17,.39),rust,bevel=.041)
for y in (.95,1.273):
    round_prop(press,'Press feed roller',(0,y,.38),.142,.142,1.73,steel,turn=axial,segments=44)
    round_prop(press,'Roller shaft',(0,y,.38),.052,.052,2.02,metal,turn=axial)
solid(press,'Paper feed table',(0,1.102,.95),(1.63,.075,.91),steel)
flywheel = grp('Press drive wheel',(1.14,.97,.38),parent=press)
round_prop(flywheel,'Flywheel rim',(0,0,0),.333,.333,.045,brass,turn=axial,segments=48)
round_prop(flywheel,'Spoked wheel inset',(.025,0,0),.296,.296,.014,wood_dark,turn=axial,segments=48)
round_prop(flywheel,'Drive shaft',(.066,0,0),.080,.080,.084,metal,turn=axial)
for i in range(7):
    angle = i*math.tau/7
    rod(flywheel,'Raised flywheel spoke',(.05,0,0),(.05,.29*math.cos(angle),.29*math.sin(angle)),.026,brass)
for x in (-.66,.66):
    rod(press,'Paper guide rail',(x,1.155,.42),(x,1.155,1.32),.018,metal)
news_sheet = grp('Moving Examiner prize notice',parent=press)
paper(news_sheet,'Moving web of newsprint',(0,0,0),(1.20,.87),ivory)
flat = (-math.pi/2,0,0)
typography(news_sheet,'Paper masthead','THE EXAMINER',(0,.003,-.324),.93,.108,ink,font=BOLD,turn=flat)
typography(news_sheet,'Prize notice headline','$10,000 REWARD',(0,.003,-.12),1.08,.113,ink,font=BOLD,turn=flat)
typography(news_sheet,'Prize notice second line','BRING US A PIECE OF SKYLAB',(0,.003,.058),1.04,.061,ink,font=BOLD,turn=flat)
for i in range(5):
    for x in (-.38,0,.38):
        solid(news_sheet,'Typeset news column',(x,.0026,.16+i*.034),(.32,.002,.007),ink,bevel=0)
# On the editorial wall, separate the deadline's clock from the moving press.
clock_face = matte('Ivory clock face', '#e4dbc6', .51)
def clock(parent, loc, radius):
    holder = grp('Period clock',loc,parent=parent)
    round_prop(holder,'Clock frame',(0,0,0),radius,radius,.054,steel,turn=(math.pi/2,0,0),segments=48)
    round_prop(holder,'Clock face',(0,0,.030),.90*radius,.90*radius,.008,clock_face,turn=(math.pi/2,0,0),segments=48)
    for j in range(12):
        angle = j*math.tau/12
        solid(holder,'Hour hash',(math.sin(angle)*radius*.77,math.cos(angle)*radius*.77,.037),
              (.013,radius*.126,.007),steel,bevel=.002,turn=(0,0,-angle))
    hands = grp('Minute and second hands',(0,0,.048),parent=holder)
    solid(hands,'Second hand',(0,.36*radius,0),(.010,.73*radius,.005),rust,bevel=0)
    solid(holder,'Minute hand',(-.25*radius,.12*radius,.046),(.58*radius,.029,.008),steel,
          turn=(0,0,-.37),bevel=.005)
    return hands

press_clock = clock(press,(-1.79,2.07,-2.40),.32)
MOVING_OBJECTS += [news_sheet,press_clock,flywheel]


radio = location('radio','Australian radio studio','#433a59',.34)
room_shell(radio, surface('Carpeted studio floor','#453d4d','#76617b',grain=(11,3,12),scale=14),
           matte('Burgundy studio wall','#63485a',.80))
for x in (-2.23,-.64,.95,2.54):
    solid(radio,'Acoustic panel frame',(x,1.68,-2.467),(1.37,1.53,.15),wood_dark,bevel=.017)
    for j in range(15):
        solid(radio,'Studio acoustic slat',(x-.63+.09*j,1.68,-2.373),(.036,1.43,.07),wood,bevel=.006)
wall_label(radio,'Live broadcast sign','ON AIR',(-.09,2.41,-2.348),(.77,.23),rust,color=cream)
studio_height = .87
desk(radio,'Radio desk',0,.65,2.41,.91,studio_height)
solid(radio,'Analog console',(-.14,.955,.69),(1.18,.157,.42),steel,bevel=.038,turn=(.072,0,0))
for column in range(10):
    x = -.65+.111*column
    solid(radio,'Fader track',(x,1.035,.707),(.015,.011,.230),metal,bevel=.002)
    solid(radio,'Fader cap',(x,1.051,.64+.019*(column%5)),(.041,.022,.058),
          cream if column%3 else rust,bevel=.006)
    round_prop(radio,'Console adjustment knob',(x,1.05,.887),.020,.022,.030,brass)
rod(radio,'Microphone boom',(-.83,.91,.58),(-.77,1.66,.59),.026,steel)
rod(radio,'Microphone arm',(-.77,1.66,.59),(-.27,1.57,.70),.019,metal)
round_prop(radio,'Microphone capsule',(-.25,1.55,.71),.072,.067,.141,steel,
           turn=(.60,0,-.86),segments=28)
for i in range(8):
    rod(radio,'Microphone grille',(-.29+i*.01,1.50,.755),(-.24+i*.01,1.57,.760),.005,metal,segments=6)
telephone = grp('Receiver',parent=radio)
solid(telephone,'Molded hand grip',(0,0,0),(.215,.052,.045),rust,bevel=.024)
for x in (-.089,.089):
    ellipsoid(telephone,'Receiver ear caps',(x,-.015,0),(.041,.043,.032),rust)
solid(radio,'Rotary phone chassis',(.68,.934,.80),(.36,.128,.30),wood_dark,bevel=.040)
round_prop(radio,'Rotary number dial',(.68,1.001,.82),.092,.098,.024,brass,segments=32)
studio_arm = reaching_arm(radio)
light(radio,'Studio orange key','AREA',(-1.66,2.77,2.06),435,(1,.66,.42),size=2.55,aim=(-.05,1.18,.37))
light(radio,'Studio blue fill','AREA',(1.81,2.23,2.44),180,(.62,.72,1),size=1.56,aim=(0,1.22,.59))
MOVING_OBJECTS += [telephone,studio_arm[0]]

def airliner(parent, name, livery, *, scale=1.0):
    plane = grp(name,parent=parent)
    plane.scale = (scale,)*3
    ellipsoid(plane,'Airliner aluminum fuselage',(0,0,0),(2.43,.287,.266),cream,
              resolution=(36,18))
    ellipsoid(plane,'Forward nose',(2.02,-.019,0),(.58,.260,.243),cream,
              resolution=(24,12))
    for sign in (-1,1):
        solid(plane,'Period livery stripe',(.03,-.058,sign*.237),(3.86,.057,.027),livery,bevel=.012)
        for i in range(13):
            ellipsoid(plane,'Cabin window',(-1.59+i*.23,.071,sign*.263),(.043,.037,.012),steel,
                      resolution=(10,6))
        wing_vertices = ((.66,0,.14*sign),(-.54,0,.14*sign),(-1.31,0,2.10*sign),
                         (-.64,0,1.99*sign),(.40,0,.57*sign))
        wing = mesh_asset(plane,'Swept wing',wing_vertices,[(0,1,2,3,4)],metal)
        thickness = wing.modifiers.new('Wing thickness','SOLIDIFY')
        thickness.thickness = .058
        ellipsoid(plane,'Engine nacelle',(-.18,-.215,sign*.78),(.44,.176,.174),metal,resolution=(20,10))
        round_prop(plane,'Engine intake',(.166,-.214,sign*.78),.133,.133,.013,steel,turn=axial,segments=24)
    fin_vertices = ((-1.30,.08,0),(-2.36,.11,0),(-2.12,1.08,0),
                    (-1.83,1.10,0),(-1.67,.62,0))
    fin = mesh_asset(plane,'Tail fin',fin_vertices,[(0,1,2,3,4)],livery)
    thickness = fin.modifiers.new('Tail thickness','SOLIDIFY')
    thickness.thickness = .057
    return plane


routes = location('route','Travel desk and Pacific crossing map','#233454',.34)
room_shell(routes,matte('Travel desk floor','#57434b',.69),matte('Travel desk painted wall','#596977',.74))
map_board = matte('Map ocean blue','#396578',.62)
continent = matte('Map coastline paper','#b9ac89',.66)
map_paper = grp('Illustrated Pacific map',(0,1.35,.57),parent=routes)
for x in (-1.08,1.08):
    solid(routes,'Map display stand',(x,.38,.52),(.073,.76,.076),wood_dark)
    solid(routes,'Map stand foot',(x,.037,.52),(.24,.074,.48),wood_dark)
solid(map_paper,'Pacific wall map board',(0,0,0),(2.75,1.88,.080),wood_dark,bevel=.026)
solid(map_paper,'Pacific printed map',(0,0,.045),(2.60,1.73,.013),map_board,bevel=.008)
for x in (-1,-.66,-.33,0,.33,.66,1):
    solid(map_paper,'Longitude lines',(x,0,.056),(.007,1.55,.006),blue,bevel=0)
for y in (-.61,-.31,0,.31,.61):
    solid(map_paper,'Latitude lines',(0,y,.056),(2.50,.007,.006),blue,bevel=0)
mesh_asset(map_paper,'Australia coastline',[
    (-1.15,-.54,.064),(-1.00,-.26,.064),(-.76,-.25,.064),(-.69,-.16,.064),
    (-.59,-.40,.064),(-.50,-.52,.064),(-.72,-.62,.064),(-.91,-.48,.064)],
    [(0,1,2,3,4,5,6,7)],continent)
mesh_asset(map_paper,'Western North America coastline',[
    (.42,.74,.064),(1.23,.74,.064),(1.23,-.21,.064),(.97,-.13,.064),
    (.89,.05,.064),(.71,.15,.064),(.64,.39,.064),(.53,.43,.064)],
    [(0,1,2,3,4,5,6,7)],continent)
typography(map_paper,'Pacific route title','PACIFIC OCEAN',(0,.63,.072),1.18,.112,cream,font=MONO)
typography(map_paper,'Western Australia pin','ESPERANCE',(-.86,-.70,.077),.68,.072,cream,font=BOLD)
typography(map_paper,'California pin','SAN FRANCISCO',(.84,.02,.076),.83,.071,cream,font=BOLD)
map_start = Vector((-.98,-.51,.082))
map_end = Vector((.71,.19,.082))
path_line = []
for i in range(22):
    q = i/21
    pt = map_start.lerp(map_end,q) + Vector((0,math.sin(math.pi*q)*.33,0))
    path_line.append(ellipsoid(map_paper,'Air route mark',pt,(.023,.022,.010),brass,resolution=(10,6)))
route_airliner = airliner(map_paper,'Air route marker',rust,scale=.102)
solid(routes,'Travel clock display post',(1.72,.94,.52),(.093,1.88,.081),wood_dark)
solid(routes,'Travel clock display backing',(1.72,1.90,.55),(.43,.45,.10),blue)
route_clock = clock(routes,(1.72,1.90,.647),.253)
light(routes,'Travel office key','AREA',(-1.96,2.97,3.14),471,(1,.79,.55),size=2.57,aim=(0,1,0))
light(routes,'Travel office fill','AREA',(2.1,2.36,2.6),212,(.57,.77,1),size=1.60,aim=(0,1.31,.48))
MOVING_OBJECTS += [*path_line, route_airliner, route_clock]


terminal = location('terminal','Late seventies airport arrival hall','#51768d',.41)
terminal_floor = surface('Airport pale terrazzo','#67737c','#aab6bb',grain=(16,1,18),scale=7,bump=.13,rough=.35)
solid(terminal,'Airport floor', (0,-.076,-2.4),(16,.152,14),terminal_floor,bevel=0)
for x in range(-6,7):
    solid(terminal,'Terrazzo expansion strip',(x*.92,.001,-1.83),(.019,.002,8.9),steel,bevel=0)
for z in (-1.98,-.80,.38,1.56):
    solid(terminal,'Cross-floor seam',(0,.001,z),(11.88,.002,.014),steel,bevel=0)
solid(terminal,'Terminal glazing sill',(0,.40,-2.60),(12.65,.80,.18),teal)
solid(terminal,'Terminal glazing header',(0,2.98,-2.60),(12.65,.31,.22),cream)
for x in (-6,-4.5,-3,-1.5,0,1.5,3,4.5,6):
    solid(terminal,'Terminal curtain wall mullion',(x,1.91,-2.60),(.08,2.22,.17),metal,bevel=.010)
for y in (1.31,2.08):
    solid(terminal,'Terminal window crossbar',(0,y,-2.60),(12.4,.041,.07),metal)
solid(terminal,'Airfield tarmac',(0,-.035,-7.0),(22,.07,9),clay,bevel=0)
solid(terminal,'Exterior terminal facade',(0,1.0,-10.0),(24,2.0,.31),blue)
for x in (-4.0,-1.71,2.47,4.17):
    solid(terminal,'Terminal concourse bench seat',(x,.48,-1.63),(1.37,.10,.33),teal,bevel=.046)
    solid(terminal,'Concourse bench back',(x,.70,-1.78),(1.38,.31,.067),teal,bevel=.039)
    for dx in (-.53,.53):
        solid(terminal,'Bench feet',(x+dx,.232,-1.63),(.071,.464,.113),steel,bevel=.014)
airport_plane = airliner(terminal,'Airliner seen through the glass',rust,scale=1.10)
airport_plane.location = (-2.49,.62,-6.45)
airport_plane.rotation_euler.y = -.31
for x in (-.45,.44):
    rod(airport_plane,'Landing strut',(x,-.15,.32),(x,-.53,.39),.034,steel)
    round_prop(airport_plane,'Landing wheel',(x,-.52,.42),.096,.096,.082,steel,
               turn=(math.pi/2,0,0))
arrivals_label = grp('Arrivals wayfinding',parent=terminal)
departures_label = grp('Departure wayfinding',parent=terminal)
wall_label(arrivals_label,'Airport sign','SAN FRANCISCO  /  ARRIVALS',(.25,2.66,-2.40),(2.85,.339),blue)
wall_label(departures_label,'Airport sign','AUSTRALIA  /  DEPARTURES',(-.92,2.66,-2.40),(2.52,.339),teal)
wall_label(terminal,'Gate plaque','GATE  8',(-1.83,2.20,-2.42),(.83,.23),teal)
wall_label(terminal,'Press rail placard','PRESS',(.77,1.09,1.29),(.54,.15),blue)
for x in (-2.62,-1.81,.23,1.17):
    round_prop(terminal,'Queue post base',(x,.043,1.22),.074,.118,.086,steel)
    rod(terminal,'Queue post',(x,.070,1.22),(x,.89,1.22),.026,brass)
    ellipsoid(terminal,'Queue post ball',(x,.91,1.22),(.046,.046,.046),metal)
for left,right in ((-2.62,-1.81),(.23,1.17)):
    for j in range(6):
        a,b = j/6,(j+1)/6
        rod(terminal,'Velvet queue line',(lerp_value(left,right,a),.848-.095*math.sin(math.pi*a),1.22),
            (lerp_value(left,right,b),.848-.095*math.sin(math.pi*b),1.22),.021,rust)
terminal_bag = bag_model(terminal,'Evidence Stan carries through terminal')
terminal_chips = [fragment(terminal,f'Hand baggage fragment {i+1}',(.013,.009,.007),71+i) for i in range(3)]
press_cameras = [grp('Journalist film camera',parent=terminal) for _ in range(3)]
for camera in press_cameras:
    solid(camera,'Camera body',(0,0,0),(.157,.093,.07),steel,bevel=.014)
    solid(camera,'Camera metal deck',(0,.054,.004),(.146,.027,.057),metal,bevel=.008)
    round_prop(camera,'Camera lens collar',(0,.004,.056),.037,.037,.060,steel,turn=(math.pi/2,0,0))
    round_prop(camera,'Camera front glass',(0,.004,.091),.026,.026,.008,teal,turn=(math.pi/2,0,0))
    solid(camera,'Flash reflector',(.037,.103,0),(.077,.049,.045),metal,bevel=.009)
    solid(camera,'Flash panel',(.037,.105,.026),(.064,.031,.011),cream,bevel=.009)
terminal_flash = light(terminal,'Photographer flash','AREA',(1.0,1.87,1.67),
                       0,(.77,.92,1),size=.35,aim=(.11,1.53,.29))
light(terminal,'Bright runway through panes','AREA',(-2.90,3.13,-2.31),550,(.56,.79,1),
      size=5.5,aim=(0,.5,1))
light(terminal,'Concourse bounced daylight','AREA',(1.06,3.36,3.54),418,(1,.86,.69),
      size=4.5,aim=(0,1.1,.31))
MOVING_OBJECTS += [terminal_bag,*terminal_chips,*press_cameras,arrivals_label,departures_label]


lab = location('lab','NASA materials lab, Huntsville','#385a68',.34)
room_shell(lab,surface('Industrial gray vinyl','#4e656c','#77919a',grain=(13,2,15),scale=12),
           matte('Green-gray laboratory paint','#718b8d',.75))
for x in (-2.85,-1.74,1.55,2.66):
    solid(lab,'Steel lab cabinet',(x,.64,-2.02),(1.03,1.28,.69),teal,bevel=.033)
    for y in (.33,.73,1.03):
        solid(lab,'Drawer front',(x,y,-1.657),(.96,.25,.036),metal,bevel=.012)
        rod(lab,'Drawer pull',(x-.11,y,-1.60),(x+.11,y,-1.60),.017,steel)
wall_label(lab,'Lab wall sign','NASA  /  MATERIALS LAB',(0,2.19,-2.42),(2.20,.32),blue)
for x in (-.62,0,.62):
    ceiling_fixture(lab,x,-.31)
lab_height = .94
desk(lab,'Lab bench',0,.75,2.58,.95,lab_height-.058)
solid(lab,'Laboratory resin worktop',(0,lab_height-.030,.75),(2.59,.060,.96),teal,bevel=.023)
sample_tray_z = .99
sample_floor = lab_height+.013
solid(lab,'Brushed specimen tray',(0,lab_height+.0065,sample_tray_z),(.46,.013,.29),metal,bevel=.006)
for x in (-.223,.223):
    solid(lab,'Tray raised edge',(x,lab_height+.024,sample_tray_z),(.014,.037,.29),steel,bevel=.005)
for z in (sample_tray_z-.139,sample_tray_z+.139):
    solid(lab,'Tray rim',(0,lab_height+.024,z),(.46,.037,.013),steel,bevel=.005)
lab_magnifier = grp('Bench magnifying lamp',(.61,lab_height,.57),parent=lab)
round_prop(lab_magnifier,'Lamp base',(0,.022,0),.115,.134,.044,steel)
rod(lab_magnifier,'Magnifier lower support',(0,.044,0),(.10,.32,.018),.023,metal)
rod(lab_magnifier,'Magnifier head support',(.10,.32,.018),(-.20,.50,.188),.021,metal)
round_prop(lab_magnifier,'Magnifier rim',(-.25,.51,.216),.086,.098,.051,steel,
           turn=(.45,0,-.10))
round_prop(lab_magnifier,'Cool magnifier panel',(-.255,.487,.215),.080,.080,.019,
           mat_emit('#bce9fc',2.2),turn=(.45,0,-.10))
light(lab,'Sample lamp','POINT',(.32,1.37,.81),12,(.69,.88,1),size=.084)
light(lab,'Laboratory fill','AREA',(-1.94,2.92,2.17),458,(.67,.86,1),size=2.7,aim=(0,1,.85))
light(lab,'Laboratory warmer bounce','AREA',(1.47,2.41,2.92),166,(1,.79,.60),size=1.71,aim=(0,1,.96))
lab_chip = fragment(lab,'Skylab insulation under examination',(.018,.010,.011),71)
lab_extras = [fragment(lab,f'Tray fragment {i+2}',(.013,.007,.009),72+i) for i in range(2)]
for item,loc in zip(lab_extras, ((-.115,sample_floor,1.014),(.137,sample_floor,.952))):
    item.location = loc
tweezers = grp('Spring tweezers',parent=lab)
for z in (-.013,.013):
    rod(tweezers,'Angled steel tweezer tip',(0,0,z*.42),(.047,.009,z),.0031,metal)
    rod(tweezers,'Tweezer shaft',(.047,.009,z),(.161,.026,z*.66),.0053,metal)
rod(tweezers,'Tweezer hinge',(.157,.026,-.011),(.157,.026,.011),.0063,steel)
lab_arm = reaching_arm(lab)
cross_section = grp('Insulated Skylab panel cross section',(-.67,lab_height,.649),parent=lab)
solid(cross_section,'Lower aluminum panel',(0,.018,0),(.59,.036,.36),metal,bevel=.006)
insulation = surface('Balsa insulation end grain','#986c41','#e5bd7a',grain=(1,13,18),scale=17,bump=.24)
solid(cross_section,'Exposed insulation core',(0,.055,0),(.588,.043,.359),insulation,bevel=.004)
solid(cross_section,'Upper aluminum panel',(-.10,.088,0),(.39,.021,.36),metal,bevel=.004)
for z in (-.13,-.04,.055,.143):
    solid(cross_section,'Machined rib',(-.10,.103,z),(.37,.015,.018),steel,bevel=.002)
typography(lab,'Specimen tray evidence label','SKYLAB  /  INSULATION',(-.62,lab_height+.005,1.02),
           .50,.054,cream,font=MONO,turn=flat)
MOVING_OBJECTS += [lab_chip,tweezers,lab_arm[0]]



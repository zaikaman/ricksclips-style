
"""Additional staging for the faster read."""

recovery = location('recovery','Western Australian debris site','#5f7894',.41)
sand = surface('Coarse Western Australian earth','#5f4840','#b48c6f',
               grain=(18,1,17),scale=9,bump=.28,rough=.85)
solid(recovery,'Ground beneath recovered tank',(0,-.11,-.2),(14,.22,14),sand,bevel=0)
for i in range(25):
    x,z = sky_rng.uniform(-4.7,4.7),sky_rng.uniform(-2.3,3.5)
    if abs(x)<1.50 and abs(z-.24)<.64:
        continue
    ellipsoid(recovery,'Stony ground scatter',(x,.016,z),(.083,.035,.057),clay,turn=(0,i*.471,0))
for i in range(7):
    ellipsoid(recovery,'Distant sandstone rise',(-5+i*1.38,.034,-3.4-i*.16),
              (1.27,.22+.06*(i%3),.78),sand)
tank = grp('Recovered Skylab oxygen tank',(0,.444,.47),parent=recovery)
tank.rotation_euler.y = .19
oxide = surface('Scorched oxygen tank metal','#3b3436','#8d7966',
                grain=(2.3,14,18),scale=5,metal=.52,bump=.14)
scorched_end = surface('Soot on the oxygen tank end','#221d24','#5d554b',
                       grain=(7,9,8),scale=8,metal=.41,bump=.22,rough=.64)
tank_wrap = matte('Heat-damaged tank wrapping','#8b7460',.62)
round_prop(tank,'Charred oxygen tank barrel',(0,0,0),.425,.425,1.53,oxide,turn=axial,segments=50)
for x in (-.765,.765):
    ellipsoid(tank,'Domed tank cap',(x,0,0),(.184,.422,.417),
              scorched_end if x<0 else oxide,resolution=(36,20))
for x in (-.639,.583):
    round_prop(tank,'Surviving structural collar',(x,0,0),.444,.444,.084,tank_wrap,turn=axial,segments=50)
round_prop(tank,'Threaded valve neck',(.949,.024,.025),.106,.113,.103,brass,turn=axial,segments=36)
round_prop(tank,'Open valve seat',(1.005,.024,.025),.068,.068,.015,steel,turn=axial)
for i in range(19):
    a = i*math.tau/19
    y,z = math.cos(a)*.426,math.sin(a)*.426
    solid(tank,'Scored tank flank',(-.11+i*.011,y,z),(.37,.007,.014),steel,
          bevel=.002,turn=(a,.043*i,0))
light(recovery,'Western Australian sunrise','AREA',(-3.54,4.68,2.28),830,(1,.76,.56),size=3.3,
      aim=(0,.4,.48))
light(recovery,'Pale sky bounce','AREA',(3.46,3.38,-1.07),335,(.56,.76,1),size=4.2,
      aim=(0,.38,.58))

runway = location('runway','Route across the Pacific and onward to Huntsville','#627c8e',.37)
tarmac = surface('Runway asphalt','#45464f','#747785',grain=(20,1,20),scale=8,bump=.16)
solid(runway,'Runway deck',(0,-.10,-.1),(19,.20,10),tarmac,bevel=0)
for x in range(-8,9,2):
    solid(runway,'Runway centerline',(x,.001,.95),(1.15,.002,.081),cream,bevel=0)
for i in range(11):
    x = i-5
    solid(runway,'Terminal in the distance',(x,.50+(i%3)*.08,-3.5),(1.0,1.0+(i%3)*.16,.72),teal)
    solid(runway,'Terminal glass band',(x,.71,-3.116),(.88,.215,.053),mat_emit('#8ea3ae',.78))
runway_plane = airliner(runway,'Period passenger jet',rust)
for x,z in ((-.6,-.41),(-.6,.41),(1.52,.04)):
    rod(runway_plane,'Retractable gear leg',(x,-.15,z),(x,-.497,z),.021,metal)
    round_prop(runway_plane,'Rubber landing wheel',(x,-.51,z),.093,.093,.071,steel,
               turn=(math.pi/2,0,0))
runway_signs = {}
for name, label in (('runway_sydney','SYDNEY'), ('runway_alabama','HUNTSVILLE  /  ALABAMA')):
    holder = grp(label+' runway sign',(.35,.204,1.4),parent=runway)
    wall_label(holder,'Runway location',label,(0,.065,0),(1.43,.185),blue)
    for x in (-.49,.49):
        rod(holder,'Sign leg',(x,-.204,0),(x,.016,0),.019,metal)
    runway_signs[name] = holder
light(runway,'Early flight window light','AREA',(-3.7,4.33,3.55),891,(1,.77,.63),size=4.8,aim=(0,.8,.3))
light(runway,'Cool ramp light','AREA',(3.0,3.78,-1.85),342,(.55,.75,1),size=4.4,aim=(0,.9,.67))
MOVING_OBJECTS += [runway_plane,*runway_signs.values()]

recut_airport_signs = {}
for name, label, x in (('transfer_melbourne','MELBOURNE  /  TRANSFERS',-1.34),
                       ('transfer_bag','HONOLULU  /  CONNECTIONS',-.81),
                       ('alabama_carry','SAN FRANCISCO  /  DEPARTURES',-1.01)):
    holder = grp(label,parent=terminal)
    wall_label(holder,'Connection sign',label,(x,2.55,-2.40),(2.36,.32),blue)
    recut_airport_signs[name] = holder
MOVING_OBJECTS.extend(recut_airport_signs.values())
for text, loc in (('MELBOURNE',(-.75,-.385,.077)),('SYDNEY',(-.54,-.29,.077)),
                  ('HONOLULU',(.12,.10,.077))):
    typography(map_paper,'Crossing stop label',text,loc,.58,.064,cream,font=BOLD)

headline = grp('Stan makes the Examiner front page',parent=news)
paper(headline,'Newspaper front sheet',(0,0,0),(.53,.64),ivory)
typography(headline,'Front page publication','THE EXAMINER',(0,.003,-.24),.47,.068,ink,font=BOLD,turn=flat)
typography(headline,'Front page headline','SKYLAB WINNER',(0,.003,-.123),.455,.071,ink,font=BOLD,turn=flat)
typography(headline,'Printed photo caption','STAN THORNTON',(.012,.003,.169),.31,.033,ink,font=BOLD,turn=flat)
solid(headline,'Printed photo background',(.011,.003,.039),(.29,.002,.187),teal,bevel=0)
ellipsoid(headline,'Printed portrait head',(.009,.007,.013),(.052,.001,.058),cream)
ellipsoid(headline,'Printed portrait hair',(.005,.008,-.025),(.045,.001,.025),ink)
ellipsoid(headline,'Printed portrait shirt',(.015,.007,.098),(.040,.001,.027),rust)
for x in (-.011,.029):
    ellipsoid(headline,'Printed portrait eye',(x,.009,.010),(.005,.001,.007),steel)
for row in range(4):
    for x in (-.094,.094):
        solid(headline,'Small print lines',(x,.002,.201+row*.022),(.145,.001,.0035),steel,bevel=0)
verdict = grp('NASA examination memo illustration',parent=news)
paper(verdict,'Laboratory report sheet',(0,0,0),(.38,.48),cream)
typography(verdict,'Memo laboratory','NASA  /  MATERIALS LAB',(0,.003,-.128),.34,.034,teal,font=BOLD,turn=flat)
typography(verdict,'Memo result label','SPECIMEN VERIFIED',(0,.003,-.011),.32,.045,ink,font=BOLD,turn=flat)
for row in range(5):
    solid(verdict,'Report typescript rule',(0,.002,.054+row*.021),(.28,.001,.0035),steel,bevel=0)
MOVING_OBJECTS += [headline,verdict]

city = location('city','San Francisco ceremonial key handover','#54698a',.43)
room_shell(city,matte('Civic room terrazzo','#48576c',.54),matte('Civic room blue wall','#637d95',.73))
for x in (-2.48,-1.29,1.26,2.45):
    solid(city,'Civic wall pilaster',(x,1.75,-2.42),(.24,3.5,.24),cream,bevel=.022)
    solid(city,'Civic wall pilaster plinth',(x,.25,-2.37),(.29,.50,.32),ivory,bevel=.015)
wall_label(city,'Civic banner','SAN FRANCISCO',(0,2.43,-2.44),(2.32,.35),blue)
city_key = grp('Ceremonial key',parent=city)
round_prop(city_key,'Key bow',(-.168,0,0),.084,.084,.025,brass,turn=(math.pi/2,0,0),segments=36)
round_prop(city_key,'Key bow inset',(-.168,0,.016),.052,.052,.011,wood_dark,turn=(math.pi/2,0,0),segments=32)
solid(city_key,'Key shaft',(.037,0,0),(.31,.033,.025),brass,bevel=.008)
for x,y in ((.146,-.035),(.19,-.044)):
    solid(city_key,'Key tooth',(x,y,0),(.042,.067,.025),brass,bevel=.006)
key_hands = (reaching_arm(city),reaching_arm(city))
light(city,'Warm civic hall key','AREA',(-2.22,3.33,2.69),550,(1,.81,.60),size=3.1,aim=(0,1.21,.87))
light(city,'Civic hall fill','AREA',(2.03,2.87,2.32),218,(.61,.76,1),size=2.08,aim=(0,1.10,.77))
MOVING_OBJECTS += [city_key,*(arm[0] for arm in key_hands)]


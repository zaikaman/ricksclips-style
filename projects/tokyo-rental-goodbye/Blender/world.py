"""Original rail set for the Tokyo farewell. Coordinates are Blender kit Y-up meters."""

from pathlib import Path

STATION = grp('Tokyo departure platform')
SETS = {'station': STATION}
SET_LIGHT = {'station': ('#8196bc', .24)}

concrete = surface('Blue grey platform aggregate','#555756','#aaa49a',grain=(7,15,9),bump=.12)
pavers = surface('Dark border pavers','#3d474b','#778288',grain=(7,12,8),bump=.12)
warning = matte('Warm yellow tactile blocks','#d7a228',.51)
steel_blue = matte('Rail canopy paint','#475867',.34,.33)
rail = matte('Worn polished rail','#87909a',.28,.83)
gravel = surface('Dark railway ballast','#282b30','#535960',grain=(14,9,15),bump=.25)
timber = surface('Weathered sleeper','#493a32','#807063',grain=(.65,14,11),bump=.18)
rubber = matte('Window gasket','#222a31',.49)
train_white = surface('Warm pearl train enamel','#aeb9c1','#eeeae0',grain=(1,18,22),
                      scale=.7,bump=.009,rough=.27,metal=.15)
train_blue = matte('Indigo carriage stripe','#345c7b',.35,.35)
trim = matte('Brushed aluminum trim','#aeafb3',.31,.68)
seat = surface('Blue woven seat','#214966','#548099',grain=(34,29,37),bump=.13)
amber = mat_emit('#ffd99c',2.65)
cool = mat_emit('#d9e5fb',2.02)
sign_white = mat_emit('#fff3d8',1.0)

# The platform edge is behind the tactile lane. Both lead the eye with the train.
solid(STATION,'Platform substructure',(0,-.30,2.55),(34,.60,5.72),concrete,bevel=.014)
for i in range(34):
    x=i-16.5
    for j in range(5):
        solid(STATION,'Expansion joint paving',(x,.006,.56+j*.97),(.986,.012,.955),concrete,bevel=.003)
    solid(STATION,'Platform coping',(x,.011,-.154),(.986,.09,.297),pavers,bevel=.007)
    for n in range(3):
        tx=x+(n-1)*.329
        solid(STATION,'Tactile tile',(tx,.026,.185),(.324,.024,.32),warning,bevel=.004)
        for a in (-.087,0,.087):
            for b in (-.087,0,.087):
                round_prop(STATION,'Rounded tactile stud',(tx+a,.041,.185+b),.020,.022,.011,
                           warning,segments=8)
solid(STATION,'Ballast bed',(0,-.79,-1.65),(34,.38,3.10),gravel)
for i in range(56):
    solid(STATION,'Track sleeper',((i-27.5)*.586,-.48,-1.65),(.24,.13,1.91),timber)
for z in (-1.00,-2.36):
    for y,dy,dz in ((-.416,.018,.135),(-.380,.067,.045),(-.338,.028,.075)):
        solid(STATION,'Stepped rail profile',(0,y,z),(34,dy,dz),rail,bevel=.006)

# Structural frames, light in the canopy, and platform number on both sides.
solid(STATION,'Canopy skin',(0,3.83,.96),(34,.14,4.55),steel_blue)
for x in (-10.5,-5.7,-1.2,3.3,8.1,13.1):
    for z in (.66,3.38):
        solid(STATION,'Canopy post',(x,1.95,z),(.165,3.84,.165),steel_blue,bevel=.012,ink=.001)
        solid(STATION,'Post base',(x,.11,z),(.323,.22,.323),pavers)
    solid(STATION,'Canopy crossbar',(x,3.66,1.49),(.18,.23,5.1),steel_blue)
    rod(STATION,'Diagonal canopy brace',(x,3.2,.66),(x,3.62,1.20),.04,steel_blue)
    solid(STATION,'Fluorescent channel',(x+.33,3.55,1.07),(1.49,.050,.13),trim)
    solid(STATION,'Ceiling light diffuser',(x+.33,3.515,1.07),(1.36,.023,.091),cool,bevel=.007)

for x in (-4.8,2.1,7.7):
    bank=grp('Hanging destination board',(x,2.63,1.70),parent=STATION)
    for leg in (-.37,.37):
        rod(bank,'Board hanger',(leg,.12,0),(leg,.92,0),.023,steel_blue)
    solid(bank,'Board housing',(0,0,0),(1.35,.39,.075),rubber,bevel=.026,ink=.001)
    for direction in (-1,1):
        turn=(0,0 if direction==1 else math.pi,0)
        typography(bank,'Platform number','14',(-.50*direction,.01,.045*direction),.19,.14,
                   sign_white,turn=turn)
        typography(bank,'Route label','TOKYO  /  OSAKA',(.11*direction,.035,.045*direction),
                   .92,.105,sign_white,turn=turn)
        typography(bank,'Service label','DEPARTURES',(.11*direction,-.09,.045*direction),
                   .68,.059,sign_white,turn=turn)

for x,y,z in ((-15,3.7,-8),(-10,4.2,-9),(-5.3,3.2,-8),(0,5.5,-11),(6,3.8,-10),(11,5,-11)):
    solid(STATION,'Soft skyline mass',(x,y*.5,z),(3.53,y,.85),steel_blue,bevel=.037)
    for row in range(1,int(y/.6)):
        for col in range(3):
            if (row+col+int(x))%4:
                solid(STATION,'Distant lit office',(x+(col-1)*.64,row*.59,z+.44),
                      (.22,.22,.016),amber,bevel=0)

CAR = grp('Departing train carriage',(0,0,-1.64),parent=STATION)
WINDOW_X = (-5.02,-3.20,-1.38,.44,2.98,4.80)
WINDOW_FRONT = .85
DOOR_X = 1.71
solid(CAR,'Underframe',(0,-.037,0),(13.60,.26,1.68),rubber,bevel=.06)
solid(CAR,'Passenger floor',(0,.123,0),(13.70,.16,1.63),pavers)
solid(CAR,'Outer roof',(0,2.54,0),(13.70,.29,1.74),train_white,bevel=.14)
solid(CAR,'Ceiling lining',(0,2.38,0),(13.68,.07,1.63),pavers)
for side in (-1,1):
    z=side*WINDOW_FRONT
    solid(CAR,'Lower enamel body',(0,.67,z),(13.70,.93,.104),train_white,bevel=.038)
    solid(CAR,'Blue belt stripe',(0,.90,z+.061*side),(13.70,.166,.028),train_blue,bevel=.012)
    solid(CAR,'Upper enamel body',(0,2.224,z),(13.70,.40,.105),train_white,bevel=.026)
    openings = sorted([(x,.695) for x in WINDOW_X] + [(DOOR_X,.38)])
    edge=-6.85
    for x,half in openings:
        left=x-half
        solid(CAR,'Car panel between apertures',((edge+left)/2,1.58,z),(left-edge,.908,.105),
              train_white,bevel=.018)
        edge=x+half
        for sign in (-1,1):
            solid(CAR,'Dark vertical window surround',(x+sign*(half+.015),1.58,z),
                  (.065,.958,.121),rubber,bevel=.018)
        for y in (1.148,2.012):
            solid(CAR,'Aluminum sill and header',(x,y,z),(half*2,.061,.129),trim,bevel=.018)
    solid(CAR,'Coach end wall piece',((edge+6.85)/2,1.58,z),(6.85-edge,.908,.105),
          train_white,bevel=.018)
    door=grp('Exterior train door',(DOOR_X,0,z+.005*side),parent=CAR)
    solid(door,'Split at meeting edge',(0,1.56,.056*side),(.037,.898,.019),rubber)
    for half in (-1,1):
        solid(door,'Door lower recessed enamel',(half*.195,1.357,0),(.366,.40,.083),
              train_white,bevel=.016)
        solid(door,'Door top recessed enamel',(half*.195,1.904,0),(.366,.219,.083),
              train_white,bevel=.015)
        for side_edge in (-1,1):
            solid(door,'Door light stile',(half*.195+side_edge*.149,1.70,0),(.062,.50,.083),
                  train_white,bevel=.011)

for x in WINDOW_X:
    for z in (-.54,.49):
        if x == -1.38 and z == .49:
            continue
        solid(CAR,'Interior seat plinth',(x,.29,z),(.57,.23,.35),rubber)
        solid(CAR,'Woven seat cushion',(x,.46,z),(.62,.13,.42),seat,bevel=.048)
        solid(CAR,'Woven seatback',(x-.225,.92,z),(.154,.90,.41),seat,bevel=.067,
              turn=(0,0,.12))
        rod(CAR,'Seat grab handle',(x-.235,1.34,z-.11),(x-.235,1.34,z+.10),.021,trim)
for x in (-5.9,-2.75,.37,3.50,6.16):
    solid(CAR,'Cabin warm ceiling strip',(x,2.34,.07),(2.22,.019,.084),amber,bevel=.006)
for x in (-4.20,-3.71,3.56,4.06):
    for z in (-.68,.68):
        round_prop(CAR,'Bogie wheel',(x,-.24,z),.218,.218,.10,rubber,
                   turn=(math.pi/2,0,0),segments=32)
        round_prop(CAR,'Bogie wheel hub',(x,-.24,z+.065),.093,.093,.045,rail,
                   turn=(math.pi/2,0,0),segments=24)

light(CAR,'Warm cabin practical',(-1.31,2.29,.01),56,(1,.70,.42),size=.88,aim=(-1.40,1.29,.27))
light(CAR,'Cabin bounced fill',(2.0,2.31,.07),29,(.72,.78,1),size=1.20,aim=(1.3,1.15,.27))
light(STATION,'Late light through canopy',(-3.65,3.17,3.46),425,(1,.72,.48),
      size=2.09,aim=(-1.04,1.10,.58))
light(STATION,'Blue trackside bounce',(1.8,2.93,-1.15),255,(.43,.66,1.0),
      size=2.30,aim=(-.71,1.18,.99))
light(STATION,'White platform practical',(-4.11,3.49,1.08),103,(.72,.86,1),
      size=1.16,aim=(-3.02,.78,.77))
practical_glow(threshold=2.1,strength=.16,size=.23)

# The departure timeline moves this whole object, including the cabin lights.
MOVING_OBJECTS = [CAR]

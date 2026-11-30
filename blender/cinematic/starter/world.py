# Blender scene in Y-up meters. +Z faces the camera. Replace this calibration set for the story.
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

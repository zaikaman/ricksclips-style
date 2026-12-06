# Blender scene in Y-up meters. +Z faces the camera. Replace this calibration set for the story.
room=grp('Calibration workspace')
SETS={'workspace':room}
SET_LIGHT={'workspace':('#73828c',.35)}

maps=Path('Blender/assets')
oak=photo_surface('Worn honey pine', maps/'interior', scale=1.14, tint=('#9e6b48', .16))
floor=photo_surface('Weathered grey boards', maps/'jetty', scale=.91,
                    turn=math.pi/2, tint=('#a38a72', .28), relief=.033)
brick=masonry('Warm brick', '#735545', '#a87a59', '#514742')
teal=surface('Teal cabinetry', '#294d4d', '#619283', grain=(12,14,.56), bump=.12)
metal=surface('Brushed metal', '#6a7375', '#92999a', grain=(.43,19,24), bump=.08, rough=.39, metal=.60)
brass=matte('Brass', '#ba8841', .32, .63)
ivory=matte('Ivory', '#e1cbb1', .43)
steel=matte('Dark steel', '#34363b', .40, .50)
aged_paper=surface('Cotton rag paper', '#af956d', '#e5d2a9', scale=8, bump=.12, rough=.91)
painted_steel=surface('Worn enamel', '#2b3a35', '#547965', scale=15, bump=.09, rough=.51)

solid(room,'Brick wall',(0,1.56,-.95),(6.0,3.12,.13),brick)
for i in range(25):
    solid(room,'Floor plank',((i-12)*.235,-.053,1.48),(.231,.104,5.40),floor,bevel=.008)
    for z in (.04, 2.43):
        round_prop(room,'Recessed floor nail',((i-12)*.235,-.0003,z),.005,.005,.0018,steel,segments=8)
solid(room,'Dado rail',(0,1.05,-.83),(6.0,.078,.11),oak)
for i in range(18):
    solid(room,'Wainscot',((i-8.5)*.33,.49,-.86),(.325,.97,.068),teal,bevel=.007)
side=grp('Four-pane window',(-.83,1.95,-.82),parent=room)
solid(side,'Deep window recess',(0,0,0),(1.31,1.06,.05),steel)
solid(side,'Overcast sky beyond the panes',(0,.05,.03),(1.22,.93,.012),mat_emit('#9ab0bc',.70))
for x,height in ((-.48,.36),(-.20,.49),(.03,.31),(.27,.58),(.48,.42)):
    solid(side,'Distant roof silhouette',(x,-.438+height/2,.048),(.213,height,.005),
          mat_emit('#798d91',.48),bevel=.001)
for x in (-.65,0,.65):
    solid(side,'Window mullion',(x,0,.05),(.055,1.07,.093),ivory)
for y in (-.52,0,.52):
    solid(side,'Sash rail',(0,y,.05),(1.36,.056,.094),ivory)
solid(side,'Window sill',(0,-.56,.11),(1.47,.073,.22),oak)
round_prop(side,'Brass latch',(.035,.025,.115),.024,.023,.030,brass,turn=(math.pi/2,0,0))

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
    solid(room,'Shelf tag',(1.15,1.14+i*.16,-.585),(.113,.039,.008),aged_paper,bevel=.002)
for x in (.71, 1.78):
    solid(room,'Cabinet upright',(x,1.40,-.62),(.068,.95,.31),oak)
solid(room,'Cabinet cap',(1.25,1.91,-.62),(1.18,.076,.35),oak)

# Midground tools and foreground objects give the wide camera space to move through.
for z, x, angle in ((.79,-.50,-.07),(.80,-.49,.05),(.81,-.47,-.10)):
    solid(room,'Folded service papers',(x,desk_top+.004+(z-.79)*.48,z),(.21,.004,.27),
          aged_paper,bevel=.002,turn=(0,angle,0))
rod(room,'Pencil on the bench',(-.52,desk_top+.010,1.034),(-.39,desk_top+.010,1.089),.007,brass)
for x in (.717,-.714):
    round_prop(room,'Desk top fastener',(x,desk_top,1.16),.009,.009,.003,steel,segments=9)
solid(room,'Painted parts tray',(.68,desk_top+.031,1.22),(.206,.061,.178),painted_steel,bevel=.014)
for x,z in ((.63,1.20),(.68,1.17),(.71,1.22)):
    round_prop(room,'Loose steel washer',(x,desk_top+.066,z),.020,.020,.006,steel,segments=12)

dial=grp('Meter pivot',(.38,desk_top,1.11),parent=room)
base=solid(dial,'Meter case',(0,.081,0),(.434,.162,.31),metal,bevel=.039)
bezel=round_prop(dial,'Gauge bezel',(0,.1,.163),.073,.078,.035,steel,turn=(math.pi/2,0,0),segments=64)
for face in bezel.data.polygons:
    face.use_smooth=len(face.vertices)==4
round_prop(dial,'Ivory dial face',(0,.1,.186),.063,.063,.013,ivory,turn=(math.pi/2,0,0),segments=64)
for index in range(13):
    angle=math.radians(15+index*12.5)
    x,y=.053*math.cos(angle),.10+.053*math.sin(angle)
    solid(dial,'Engraved dial tick',(x,y,.193),(.009 if index%3==0 else .006,.0018,.002),
          steel,bevel=0,turn=(0,0,angle))
needle=solid(dial,'Gauge needle',(0,.1,.198),(.09,.010,.007),brass,bevel=.003)
round_prop(dial,'Needle pin',(0,.1,.202),.008,.008,.008,steel,turn=(math.pi/2,0,0),segments=12)
knob=round_prop(dial,'Knob',(.14,.085,.178),.031,.031,.052,steel,turn=(math.pi/2,0,0))
for i in range(6):
    solid(dial,'Meter cooling slot',((i-2.5)*.027,.161,-.077),(.016,.002,.053),steel,bevel=.001)

rod(room,'Practical lamp arm',(-.66,.90,.69),(-.58,1.78,.67),.026,brass)
round_prop(room,'Lamp shade',(-.57,1.78,.70),.057,.167,.142,teal)
ellipsoid(room,'Lamp diffuser',(-.57,1.707,.70),(.111,.014,.110),mat_emit('#ffad62',4.2))
light(room,'Desk pool','POINT',(-.57,1.66,.70),46,(1,.57,.30),size=.16)
light(room,'Warm key','AREA',(-2.0,3.5,3.1),520,(1,.76,.54),size=2.2,aim=(0,1,.79))
light(room,'Cool window fill','AREA',(-.82,2.58,-.60),280,(.47,.64,1),size=1.45,aim=(.15,1,1.0))
light(room,'Front bounce','AREA',(1.7,2.8,3.1),90,(1,.82,.67),size=3.2,aim=(0,1,1),shadow=False)

MOVING_OBJECTS=[needle]

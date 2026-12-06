"""Original stylized 1979 sets in the kit's Y-up space."""

from mathutils import Euler

for source_name in ('evidence.py', 'performance.py', 'lighting.py'):
    source_path = Path('Blender') / source_name
    exec(compile(source_path.read_text(encoding='utf-8-sig'), str(source_path), 'exec'))

BOLD = 'C:/Windows/Fonts/arialbd.ttf'
MONO = 'C:/Windows/Fonts/consola.ttf'
SETS = {}
SET_LIGHT = {}
MOVING_OBJECTS = []


def location(name, label, sky, bounce):
    parent = grp(label)
    SETS[name] = parent
    SET_LIGHT[name] = (sky, bounce)
    return parent


wood = surface('Oiled walnut', '#4c271e', '#a56c46', grain=(.45, 8, 16), rough=.39, bump=.17)
wood_dark = surface('Worn mahogany', '#261d25', '#59403a', grain=(.45, 8, 17), rough=.52)
brass = matte('Brushed brass', '#c9954c', .30, .62)
steel = matte('Machine graphite', '#333944', .38, .57)
metal = matte('Dull aluminum', '#aeb8c0', .31, .58)
ivory = matte('Warm paper', '#e3ca9b', .72)
cream = matte('Pale upholstery', '#e7d8bf', .61)
ink = matte('Letterpress ink', '#373745', .64)
rust = matte('Burnt red enamel', '#9c4e39', .42)
teal = matte('Petrol blue enamel', '#326475', .42)
green = matte('Green lamp shade', '#567955', .33)
blue = matte('Blue sign enamel', '#3c5a84', .52)
clay = surface('Exterior clay and sand', '#5c4143', '#b18470', grain=(11,2,11), bump=.23)
wall = surface('Painted plaster', '#746363', '#b9a59b', grain=(4,4,4), bump=.11)
desk_height = .91


def room_shell(parent, floor, backing, *, width=9, front=4.6):
    solid(parent, 'Ground plane', (0,-.082,(front-2.6)/2), (width,.164,front+2.6), floor)
    solid(parent, 'Back wall', (0,1.9,-2.6), (width,3.8,.18), backing)
    solid(parent, 'Baseboard', (0,.097,-2.48), (width,.167,.075), wood_dark)
    solid(parent, 'Left return', (-width/2,1.90,(front-2.6)/2), (.14,3.8,front+2.6), backing)


def desk(parent, name, x, z, width, depth, height):
    solid(parent, name + ' top', (x,height-.045,z), (width,.09,depth), wood, bevel=.019)
    solid(parent, name + ' apron', (x,height-.144,z), (width-.074,.12,depth-.065), wood_dark)
    for sx in (-1,1):
        for sz in (-1,1):
            solid(parent, name + ' leg', (x+sx*(width/2-.10),(height-.20)/2,z+sz*(depth/2-.084)),
                  (.105,height-.20,.102), wood_dark, bevel=.011)


def paper(parent, label, loc, dimensions, color, *, rotation=0):
    return solid(parent, label, loc, (dimensions[0],.003,dimensions[1]), color,
                 bevel=.001, turn=(0,rotation,0))


def wall_label(parent, name, label, loc, size, background, *, color=ivory):
    solid(parent, name + ' panel', loc, (size[0],size[1],.033), background, bevel=.014)
    return typography(parent, name + ' lettering', label, (loc[0],loc[1],loc[2]+.021),
                      size[0]-.07, size[1]*.59, color, font=BOLD)


def ceiling_fixture(parent, x, z, y=3.03):
    solid(parent, 'Fluorescent housing', (x,y,z), (1.15,.093,.25), metal, bevel=.018)
    solid(parent, 'Lit fluorescent diffuser', (x,y-.052,z), (1.11,.014,.19),
          mat_emit('#f5dec5', 2.4), bevel=.006)


news = location('news', 'San Francisco Examiner newsroom', '#435570', .36)
room_shell(news, surface('Newsroom linoleum', '#564542', '#8c7361', scale=18, bump=.15),
           masonry('Newsroom painted brick', '#9b7a70', '#bd9e88', '#73646a'))
for x in (-3.20,-1.66,1.06,2.63):
    solid(news, 'Newsroom window frame', (x,2.02,-2.458), (1.30,1.56,.10), wood_dark, bevel=.019)
    solid(news, 'Blue window glass', (x,2.02,-2.40), (1.16,1.43,.035), mat_emit('#7d9dac', .63))
    for dx in (-.39,0,.39):
        solid(news, 'Window mullion', (x+dx,2.02,-2.375), (.057,1.44,.073), wood_dark)
    solid(news, 'Window meeting rail', (x,1.98,-2.367), (1.20,.062,.073), wood_dark)
    solid(news, 'Window sill', (x,1.275,-2.32), (1.41,.080,.208), wood)
wall_label(news, 'Examiner masthead', 'THE EXAMINER', (-.27,2.67,-2.355), (2.11,.33), blue)
for x in (-2.87,2.99):
    desk(news, 'Copy desk', x,-1.34,1.25,.67,.83)
    for offset in (-.26,.24):
        solid(news, 'Stacked newsprint', (x+offset,.847,-1.30), (.29,.031,.25), ivory,bevel=.003)
    ceiling_fixture(news,x,-1.40)
desk(news, 'City desk', 0,.92,2.55,.88,desk_height)
for index in range(8):
    paper(news, 'Copy paper', (.69+.003*index,desk_height+.0015+.003*index,1.15),
          (.333,.227), ivory,rotation=.09+.021*index)
for index in range(3):
    paper(news, 'Newsprint at the front edge', (-.87-.019*index,desk_height+.0015+.003*index,1.29),
          (.27,.139), cream,rotation=-.29+.11*index)
for index in range(5):
    solid(news, 'Pencil', (.70+.038*index,desk_height+.006,1.35), (.009,.012,.107), brass,
          bevel=.003, turn=(0,.47-.09*index,0))
rod(news, 'Banker lamp stem', (-.98,desk_height,.78), (-1.01,1.34,.78), .023, brass)
round_prop(news, 'Banker lamp base', (-.98,desk_height+.026,.78), .095,.118,.052,brass)
solid(news, 'Green banker shade', (-1.01,1.34,.82), (.34,.121,.15), green, bevel=.048)
solid(news, 'Banker lamp diffuser', (-1.01,1.285,.83), (.296,.013,.111),mat_emit('#ffca78',3),bevel=.005)
light(news, 'Desk warm pool', 'POINT', (-1.01,1.24,.83), 17, (1,.62,.34), size=.11)
light(news, 'Window escape', 'AREA', (1.6,3.15,-2.0), 390, (.57,.76,1), size=2.42, aim=(0,1,.65))
light(news, 'Newsroom soft key', 'AREA', (-2.0,3.35,2.78), 624, (1,.81,.61), size=3.0, aim=(0,.95,.69))
light(news, 'Cool desk fill', 'AREA', (2.26,2.0,3.05), 151, (.67,.84,1), size=2.4, aim=(0,1,.90))
news_bag = bag_model(news,'Evidence bag')
news_chips = [
    fragment(news,'City desk insulation '+str(i+1),size,71+i)
    for i,size in enumerate(((.018,.010,.011),(.014,.008,.009),(.013,.006,.009),(.011,.007,.009)))
]
prize = grp('Prize presentation check',parent=news)
solid(prize, 'Off-white presentation check', (0,0,0), (.45,.199,.007),
      ivory, bevel=.004)
solid(prize, 'Check blue heading line', (0,.064,.005), (.42,.029,.002), blue, bevel=.001)
typography(prize, 'Check issuer', 'SAN FRANCISCO EXAMINER', (0,.063,.007), .39,.020,cream,font=BOLD)
typography(prize, 'Check amount', '$10,000', (.072,.003,.006), .231,.066,ink,font=BOLD)
typography(prize, 'Check payee', 'Stan Thornton', (-.084,-.050,.006), .245,.031,ink,font=MONO)
for x in (-.12,.115):
    solid(prize,'Check signature rule',(x,-.076,.005),(.168,.002,.002),steel,bevel=0)
news_hands = [reaching_arm(news), reaching_arm(news)]
award_flash = light(news, 'Press flash', 'AREA', (.68,2.06,2.55), 0, (.84,.91,1), size=.22, aim=(0,1.2,.7))
MOVING_OBJECTS += [news_bag, *news_chips, prize, *(arm[0] for arm in news_hands)]

locations_path = Path('Blender/locations.py')
exec(compile(locations_path.read_text(encoding='utf-8-sig'), str(locations_path), 'exec'))
faster_locations_path = Path('Blender/faster_locations.py')
exec(compile(faster_locations_path.read_text(encoding='utf-8-sig'), str(faster_locations_path), 'exec'))


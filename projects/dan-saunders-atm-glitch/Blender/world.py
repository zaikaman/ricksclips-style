# Set coordinates are X across, Y up, Z toward the camera.
SETS = {}
SET_LIGHT = {}
MOVING_OBJECTS = []
font = 'C:/Windows/Fonts/arialbd.ttf'

brick = masonry('Night brick', '#574052', '#926155', '#3e3c50')
tile = masonry('Metro tile', '#345361', '#78969a', '#27404d', width=.38, height=.17)
wood = surface('Walnut', '#4b281e', '#a97143', grain=(.5,16,12), rough=.51)
floorwood = surface('Floor oak', '#43332c', '#866452', grain=(13,7,.48))
asphalt = surface('Wet asphalt', '#182438', '#435874', grain=(7,7,7), rough=.61)
stone = surface('Pavement', '#465169', '#748093', grain=(10,12,10))
plaster = surface('Painted plaster', '#284258', '#657c8e', grain=(5,5,5), bump=.06)
rug = surface('Wine carpet', '#432d47', '#873f56', grain=(28,34,28), bump=.08)
metal = surface('Brushed nickel', '#544e5a', '#b5b9c1', grain=(31,.4,20), metal=.55, rough=.33)
dark = matte('Powder-coated charcoal', '#222634', .49, .3)
black = matte('Black rubber', '#171926', .7)
cream = matte('Porcelain', '#e8dac0', .34)
paper = matte('Receipt paper', '#f3ebd0', .78)
teal = matte('Petrol blue', '#396d73', .38)
copper = matte('Burnished brass', '#b87c35', .31, .57)
red = matte('Wine vinyl', '#8c354f', .51)
blue = matte('Deep blue enamel', '#1f4170', .43)
cash_green = surface('Banknote green', '#388264', '#86c28a', grain=(8,12,9), bump=.06)
glow = mat_emit('#9cf5db', 1.7)
ice = mat_emit('#a8d9ff', 1.55)
warm = mat_emit('#ffbd63', 2.65)
pink = mat_emit('#ff6680', 1.55)
display = mat_emit('#133443', .85)
snow = matte('Cotton', '#eee4d3', .84)

def make_set(key, label, sky, env=.3):
    parent = grp(label)
    SETS[key] = parent
    SET_LIGHT[key] = (sky, env)
    return parent

def sign(parent, value, x, y, z, width, size, mat=cream):
    return typography(parent, value, value, (x,y,z), width, size, mat, font=font, extrusion=.0007)

def b(parent, name, x, y, z, w, h, d, mat, bevel=.012, turn=(0,0,0)):
    return solid(parent,name,(x,y,z),(w,h,d),mat,bevel=bevel,turn=turn)

def panel(parent,x,y,z,w,h,mat,lines):
    b(parent,'Sign frame',x,y,z,w+.09,h+.09,.065,dark,.019)
    b(parent,'Sign face',x,y,z+.04,w,h,.024,mat,.008)
    for value, offset, size, color in lines:
        sign(parent,value,x,y+offset,z+.056,w*.91,size,color)

def strip(parent,name,x,y,z,w,mat=warm):
    b(parent,name,x,y,z,w,.028,.022,mat,.008)

def practical(parent,x,y,z,color=(1,.64,.39),power=54):
    b(parent,'Sconce mount',x,y+.07,z-.06,.12,.22,.05,copper)
    round_prop(parent,'Sconce shade',(x,y,z),.09,.15,.18,copper)
    round_prop(parent,'Lit glass',(x,y-.084,z),.13,.13,.03,warm)
    light(parent,'Sconce pool','POINT',(x,y-.18,z+.08),power,color,size=.16)

def studio_light(parent, key=(1,.78,.6), fill=(.46,.68,1), power=430):
    light(parent,'Directional key','AREA',(-2.5,3.7,3),power,key,size=2.4,aim=(0,1,.45))
    light(parent,'Cool fill','AREA',(2.2,2.8,2.1),power*.58,fill,size=2.35,aim=(0,1,.0),shadow=False)
    light(parent,'Top rim','AREA',(.9,3.7,-.1),power*.29,fill,size=1.2,aim=(0,1,.7))

def note(parent,name,loc):
    x,y,z = loc
    root = grp(name,(x,y,z),parent=parent)
    b(root,'Printed polymer',0,0,0,.255,.117,.006,cash_green,.006)
    b(root,'Security stripe',-.065,0,.004,.027,.100,.002,cream,.002)
    for i in range(3):
        b(root,'Fine printed rule',.028,-.033+i*.014,.004,.079,.002,.002,teal,.001)
    return root

# ATM and bar frontage. Its dispenser stays fixed, and the banknote follows the 3D grip.
street = make_set('street','Wangaratta after hours','#202e56',.3)
b(street,'Road',0,-.14,3.4,14,.18,12,asphalt)
b(street,'Brick pub facade',0,1.9,-.81,9.8,3.8,.24,brick)
b(street,'Pavement',0,-.062,.82,9.8,.124,3.04,stone)
b(street,'Stone curb',0,-.04,2.34,9.8,.13,.16,metal)
for i in range(13):
    b(street,'Sidewalk seam',(i-6)*.78,.001,.82,.013,.006,2.99,asphalt,.001)
b(street,'Frieze',0,2.95,-.635,9.8,.17,.22,wood)
b(street,'Blue shop fascia',-.73,2.68,-.638,5.1,.36,.15,teal)
panel(street,-1.45,2.60,-.46,2.75,.28,teal,[('THE LAST ROUND',0,.205,warm)])
panel(street,1.10,2.48,-.54,1.32,.32,blue,[('WANGARATTA',0,.15,ice)])
for x in (-3.4,-1.67,2.69,4.05):
    b(street,'Oak window frame',x,1.50,-.63,1.22,1.50,.16,wood,.027)
    b(street,'Honey window glass',x,1.50,-.532,1.04,1.32,.03,mat_emit('#aa5a38',1.05))
    for dx in (-.35,0,.35):
        b(street,'Window mullion',x+dx,1.50,-.50,.04,1.40,.07,wood)
    b(street,'Sash rail',x,1.53,-.49,1.10,.055,.075,wood)
    b(street,'Window sill',x,.79,-.47,1.28,.067,.23,stone)
for x in (-2.58,2.0):
    practical(street,x,2.09,-.47)
for x in (-4.15,3.08):
    b(street,'Planter',x,.20,.64,.54,.41,.49,teal,.045)
    for i in range(8):
        ellipsoid(street,'Glossy shrub leaf',(x+.22*math.sin(i*2.4),.47+.10*(i%3),.65+.18*math.cos(i*2.4)),(.10,.18,.085),teal,turn=(0,i,.4))
for x in (-2.91,3.83):
    round_prop(street,'Cast iron bollard',(x,.33,1.99),.065,.08,.66,dark)
    round_prop(street,'Bollard reflector',(x,.54,1.99),.069,.069,.061,copper)
atm = grp('Cash machine',(.38,0,-.02),parent=street)
b(atm,'ATM enamel cabinet',0,.88,-.26,.86,1.76,.64,blue,.083)
b(atm,'Curved silver face',0,1.08,.077,.78,1.16,.12,metal,.05)
b(atm,'Blue illuminated canopy',0,1.83,.01,.89,.25,.51,blue,.062)
sign(atm,'ATM',0,1.83,.278,.65,.203,ice)
strip(atm,'Screen task light',0,1.697,.21,.65,ice)
b(atm,'Black screen bezel',0,1.425,.150,.65,.39,.065,dark,.033)
b(atm,'LCD panel',0,1.425,.186,.563,.305,.018,display,.018)
atm_ready = grp('Idle LCD animation',parent=atm)
atm_error = grp('Cancelled LCD animation',parent=atm)
sign(atm_ready,'WELCOME',0,1.46,.199,.495,.099,glow)
sign(atm_ready,'24 HR CASH',0,1.366,.199,.46,.050,ice)
sign(atm_error,'TRANSACTION',0,1.474,.199,.49,.073,pink)
sign(atm_error,'CANCELLED',0,1.374,.199,.49,.084,pink)
for x in (-.311,.311):
    for i in range(3):
        b(atm,'Selection key',x,1.34+i*.07,.205,.045,.032,.03,cream,.007)
b(atm,'Keypad deck',0,1.115,.166,.50,.115,.25,dark,.022)
for col in range(4):
    for row in range(3):
        b(atm,'Tactile key',(col-1.5)*.073,1.177,.105+row*.049,.054,.009,.035,copper if col==3 else metal,.006)
b(atm,'Card reader',.260,1.00,.151,.158,.092,.113,dark,.014)
strip(atm,'Reader LED',.262,1.007,.219,.097,glow)
b(atm,'Cash mouth',-.045,.848,.155,.55,.088,.059,black,.017)
b(atm,'Cash outlet lip',-.045,.801,.188,.59,.028,.14,metal)
note_atm = note(street,'Dispensed banknote',(.30,.85,.185))
arm_atm = reaching_arm(street)
rain = []
for i in range(40):
    x = ((i*103)%101)/101*7-3.5
    z = .41 + ((i*83)%137)/137*2.7
    drop = b(street,'Rain catching blue light',x,1.0,z,.006,.124,.006,ice,.002,turn=(0,0,.16))
    rain.append(drop)
studio_light(street,(.67,.72,1),(.32,.56,1),372)
light(atm,'LCD glow','POINT',(-.15,1.44,.45),9,(.27,.91,.81),size=.19)
MOVING_OBJECTS += [atm_ready,atm_error,note_atm,arm_atm[0],*rain]
walk_legs = grp('Planted walk legs',parent=street)
walk_limb = mat_emit('#2b1f1c',.98)
walk_contact = soft_contact('Wet pavement shoe contact',opacity=.42)
walk_feet = []
for side in (-1,1):
    thigh = rod(walk_legs,'Moving thigh',(0,0,0),(0,1,0),.018,walk_limb)
    shin = rod(walk_legs,'Moving shin',(0,0,0),(0,1,0),.015,walk_limb)
    shoe = ellipsoid(walk_legs,'Walking shoe',(0,.019,0),(.083,.019,.041),walk_limb)
    shadow = obj('Walking shoe contact',g_plane(.24,.14),walk_contact,(0,.012,0),
                 (-math.pi/2,0,0),parent=walk_legs,ink=0,shadow=False)
    walk_feet.append((thigh,shin,shoe,shadow))
MOVING_OBJECTS.append(walk_legs)

# The bar uses the same timber and copper trim as the shopfront.
pub = make_set('pub','The Last Round interior','#293244',.34)
b(pub,'Floor',0,-.076,1.7,8,.15,7,floorwood)
b(pub,'Brick behind bar',0,1.83,-1.22,8,3.66,.18,brick)
b(pub,'Teal wall cladding',0,.54,-1.08,8,1.08,.10,teal)
for y in (1.45,1.81,2.17):
    b(pub,'Walnut bottle shelf',0,y,-.92,5.2,.07,.44,wood)
    for i in range(18):
        x = (i-8.5)*.27
        h = .16+.045*((i+int(y*10))%4)
        mat = [teal,red,blue,copper][(i*3+int(y*100))%4]
        round_prop(pub,'Bottle',(x,y+.035+h*.39,-.86),.040,.048,h*.78,mat,segments=12)
        round_prop(pub,'Bottle neck',(x,y+.035+h*.90,-.86),.021,.023,h*.30,mat,segments=12)
        b(pub,'Paper label',x,y+.09,-.816,.053,.052,.011,paper)
b(pub,'Bar frame',0,.54,.05,4.50,1.08,.71,wood,.036)
for i in range(21):
    b(pub,'Bar face batten',(i-10)*.21,.53,.42,.14,.91,.046,teal,.008)
b(pub,'Bar top',0,1.08,.08,4.68,.099,.87,wood,.027)
rod(pub,'Foot rail',(-2.19,.23,.53),(2.19,.23,.53),.025,copper)
panel(pub,0,2.77,-1.04,2.18,.38,teal,[('LAST ROUND',0,.242,warm)])
for x in (-1.95,1.9):
    practical(pub,x,2.39,-.65)
for x in (-1.4,.85,1.58):
    round_prop(pub,'Barstool column',(x,.31,1.02),.043,.049,.62,metal)
    round_prop(pub,'Barstool foot',(x,.042,1.02),.145,.19,.08,dark)
    round_prop(pub,'Barstool seat',(x,.65,1.02),.188,.176,.082,red)
for x in (-.66,.05,1.1):
    round_prop(pub,'Pint glass',(x,1.2295,.31),.07,.055,.20,copper)
    round_prop(pub,'Foam head',(x,1.338,.31),.066,.068,.031,cream)
studio_light(pub,power=430)
bar_cash = [note(pub,'Cash on bar',(0,0,0)) for _ in range(3)]
MOVING_OBJECTS += bar_cash

# A private jet in flight, modelled as 3D surfaces against layered tropical islands.
air = make_set('air','Island approach','#71aac8',.42)
ocean = surface('Ocean', '#17616f', '#60abb1', grain=(.5,2,.8), bump=.085, rough=.61)
sand = matte('Coral sand','#e7be86')
forest = surface('Rainforest','#23635c','#75915c',grain=(9,8,11),bump=.25)
b(air,'Pacific ocean',0,-.19,-3.8,50,.26,50,ocean,.01)
for i,(x,z,scale) in enumerate([(-4,-2,1.2),(3,-3,1.5),(-.6,-7,.92),(5,-9,1.8),(-6,-11,2.2)]):
    ellipsoid(air,'Sand fringe',(x,.015,z),(1.43*scale,.12,.82*scale),sand)
    for j in range(8):
        ellipsoid(air,'Coastal canopy',(x+math.sin(j*2.4)*scale*.88,.08+(j%3)*.08,z+math.cos(j*1.9)*scale*.48),(.48*scale,.19+(j%4)*.12,.45*scale),forest)
jet = grp('Private jet flight rig',(0,1.27,.22),parent=air)
ellipsoid(jet,'Swept ivory fuselage',(0,0,0),(1.66,.255,.274),cream)
ellipsoid(jet,'Glazed cockpit',(.956,.128,.016),(.40,.121,.218),blue,turn=(0,0,-.10))
ellipsoid(jet,'Main wing',(-.31,-.063,0),(.61,.045,.95),cream,turn=(0,-.40,.03))
ellipsoid(jet,'Tailplane',(-1.20,.29,0),(.34,.038,.49),cream,turn=(0,-.24,.015))
ellipsoid(jet,'Tail fin',(-1.29,.26,0),(.29,.43,.044),teal,turn=(0,0,.39))
for z in (-.262,.262):
    ellipsoid(jet,'Turbofan nacelle',(-.91,-.044,z*1.76),(.40,.122,.127),metal)
    round_prop(jet,'Engine intake',(-.59,-.046,z*1.76),.085,.085,.04,dark,turn=(0,0,math.pi/2))
    for i in range(6):
        ellipsoid(jet,'Cabin glass',(-.53+i*.179,.052,z*.965),(.042,.052,.023),blue)
    ellipsoid(jet,'Livery stripe',(.035,-.079,z*.907),(1.225,.021,.046),teal)
studio_light(air,(1,.89,.68),(.54,.83,1),740)
light(air,'Tropical sunlight','SUN',(-3,8,3),2.15,(1,.86,.66),size=.18,aim=(0,0,-2))
MOVING_OBJECTS.append(jet)
# Jet cabin and the trail of expenses.
cabin = make_set('cabin','Private cabin','#536b94',.47)
b(cabin,'Cabin shell',0,1.51,-.94,6.7,3.03,.23,cream,.10)
b(cabin,'Cabin floor',0,-.085,.68,6.7,.17,4.7,rug)
b(cabin,'Walnut trim',0,.75,-.78,6.6,.37,.13,wood)
b(cabin,'Satin beltline',0,.97,-.71,6.6,.039,.045,copper)
b(cabin,'Cabin ceiling',0,3.11,.83,6.7,.16,4.6,cream,.045)
b(cabin,'Rounded overhead cabinet',0,2.80,-.58,6.4,.23,.53,cream,.085)
strip(cabin,'Cabin ceiling light',0,2.68,-.347,6.4,ice)
for x in (-2.4,-1.20,0,1.20,2.4):
    b(cabin,'Window gasket',x,1.71,-.78,.69,.85,.15,metal,.20)
    b(cabin,'Curved glass',x,1.71,-.685,.55,.69,.045,display,.175)
    for i in range(3):
        ellipsoid(cabin,'Sunlit cloud',(x-.126+i*.09,1.66+.07*math.sin(i*2),-.654),(.13,.08,.012),ice)
    b(cabin,'Window casing bottom',x,1.31,-.62,.59,.055,.08,cream,.015)
def seated_legs(parent,name,x,support,hip_z,knee_z,ankle_z,shoe_z,contact_name):
    legs = grp(name,parent=parent)
    ink = mat_emit('#2b1f1c',.98)
    contact = soft_contact(contact_name,opacity=.46)
    for side in (-1,1):
        hip = (x+side*.071,support+.051,hip_z+.002)
        knee = (x+side*.107,support-.013,knee_z)
        ankle = (x+side*.113,.038,ankle_z)
        rod(legs,'Thigh',hip,knee,.020,ink)
        ellipsoid(legs,'Knee',knee,(.020,.020,.021),ink)
        rod(legs,'Shin',knee,ankle,.017,ink)
        shoe_x = x+side*.128
        ellipsoid(legs,'Shoe',(shoe_x,.021,shoe_z),(.049,.021,.086),ink)
        obj('Shoe contact shadow',g_plane(.22,.28),contact,(shoe_x,.003,shoe_z),
            (-math.pi/2,0,0),parent=legs,ink=0,shadow=False)
    MOVING_OBJECTS.append(legs)
    return legs

cabin_seats = (-.95,.95)
cabin_seat_top = .515
cabin_hip_depth = .315
for x in cabin_seats:
    seated_legs(cabin,'Cabin passenger legs',x,cabin_seat_top,cabin_hip_depth,
                .615,.642,.687,'Shoe contact on cabin carpet')
    b(cabin,'Club chair back',x,.88,-.19,.79,1.33,.30,red,.13)
    b(cabin,'Club chair seat',x,.39,.11,.78,.25,.66,red,.095)
    for dx in (-.42,.42):
        b(cabin,'Chair armrest',x+dx,.64,.13,.16,.20,.70,wood,.053)
    b(cabin,'Chrome seat pedestal',x,.15,.12,.44,.30,.43,metal,.025)
cabin_table_top = .855
b(cabin,'Cocktail table',0,cabin_table_top-.045,.80,1.49,.09,.86,wood,.043)
for x in (-.57,.57):
    rod(cabin,'Table leg',(x,.05,.80),(x,.81,.80),.045,copper)
# Receipts occupy independent X positions. Glasses stand behind their sweep.
cabin_card_depth = .93
cabin_invoice_depth = .59
cabin_bill_size = (.410,.288,.018)
cabin_bill_x = (-.482,0,.482)
cabin_invoice_size = (.635,.343,.022)
flight_cost = grp('Charter invoice',parent=cabin)
b(flight_cost,'Invoice pad',0,0,0,*cabin_invoice_size,paper,.009)
sign(flight_cost,'CHARTER',0,.094,.013,.56,.068,dark)
sign(flight_cost,'$90,000',0,-.053,.013,.56,.158,teal)
cabin_glass_centers = ((-.640,.48),(-.470,.48))
cabin_glass_radius = .052
# Geometric sweep checks include maximum depth during the paper's tilt.
bill_back = cabin_card_depth-.5*math.hypot(*cabin_bill_size[1:])
invoice_front = cabin_invoice_depth+.5*math.hypot(*cabin_invoice_size[1:])
if any(right-left<=cabin_bill_size[0] for left,right in zip(cabin_bill_x,cabin_bill_x[1:])):
    raise ValueError('Cabin receipt lanes overlap.')
if bill_back<=invoice_front or any(z+cabin_glass_radius>=bill_back for _,z in cabin_glass_centers):
    raise ValueError('Cabin receipt sweep intersects the invoice or a glass.')
if any(abs(x)<=cabin_invoice_size[0]*.5+cabin_glass_radius for x,_ in cabin_glass_centers):
    raise ValueError('The charter invoice can hit a glass.')
for x,z in cabin_glass_centers:
    round_prop(cabin,'Crystal stem base',(x,cabin_table_top+.008,z),.047,.047,.016,metal)
    round_prop(cabin,'Crystal stem',(x,cabin_table_top+.058,z),.010,.011,.091,metal)
    round_prop(cabin,'Gold cocktail',(x,cabin_table_top+.152,z),cabin_glass_radius,.029,.102,copper)
bills = []
for heading in ('RENT','CAR KEYS','UNIVERSITY FEES'):
    item = grp(heading,parent=cabin)
    b(item,'Folded envelope',0,0,0,*cabin_bill_size,paper,.006)
    strip(item,'Printed rule',0,.042,.010,.362,teal)
    sign(item,heading,0,.092,.011,.364,.053,dark)
    sign(item,'PAID',0,-.018,.011,.362,.101,teal)
    bills.append(item)
key_tag = bills[1]
rod(key_tag,'Car key blade',(.003,-.103,.020),(.122,-.103,.020),.010,metal)
b(key_tag,'Car key fob',-.030,-.103,.026,.095,.047,.034,dark,.012)
b(key_tag,'Key retaining band',.070,-.103,.026,.020,.053,.023,teal,.005)
studio_light(cabin,(1,.86,.73),(.58,.76,1),380)
MOVING_OBJECTS += [flight_cost,*bills]

# The hotel is shown from the room and corridor, with its own consistent door design.
room = make_set('room','Hotel room at night','#222748',.30)
hall = make_set('hall','Hotel floor corridor','#262e4a',.32)
def hotel_shell(parent, wallpaper, z):
    b(parent,'Hotel carpet',0,-.083,1.24,9,.166,6,rug)
    b(parent,'Textured hotel wall',0,1.68,z,9,3.36,.17,wallpaper)
    b(parent,'Wood skirting',0,.11,z+.11,9,.19,.08,wood)
    for x in (-3.8,-2.5,-1.2,.1,1.4,2.7,4):
        b(parent,'Wall trim',x,1.60,z+.103,.033,3.03,.037,wood)
    b(parent,'Ceiling cornice',0,3.20,z+.12,9,.15,.24,wood)
hotel_shell(room,plaster,-.94)
hotel_shell(hall,rug,-.84)
def guest_door(parent,x,z,number=True):
    b(parent,'Mahogany door frame',x,1.09,z,1.11,2.18,.13,wood,.027)
    b(parent,'Door leaf',x,1.05,z+.079,.93,2.10,.064,teal,.029)
    b(parent,'Upper inset',x,1.47,z+.121,.72,.70,.024,wood,.011)
    b(parent,'Lower inset',x,.52,z+.121,.72,.75,.024,wood,.011)
    round_prop(parent,'Door rosette',(x-.35,1.00,z+.158),.050,.050,.038,copper,turn=(math.pi/2,0,0))
    b(parent,'Door lever',x-.303,1.00,z+.182,.108,.024,.029,copper)
    if number:
        panel(parent,x,1.65,z+.154,.27,.103,copper,[('807',0,.074,cream)])
    b(parent,'Bell plate',x+.64,1.04,z+.075,.13,.19,.075,copper)
    return b(parent,'Doorbell',x+.64,1.04,z+.117,.062,.049,.03,warm,.011)
guest_door(room,.88,-.68,False)
bell = guest_door(hall,-.13,-.60)
guest_door(hall,2.1,-.62)
guest_door(hall,-2.46,-.62)
for x in (-1.5,1.39):
    practical(hall,x,2.30,-.56,power=63)
for i in range(7):
    b(hall,'Runner pinstripe',0,.007,i*.48+.40,8,.01,.024,copper,.003)
light(hall,'Corridor blue spill','AREA',(-2,2.3,1.7),260,(.44,.54,1),size=1.5,aim=(-.8,1.2,-.45),shadow=True)
studio_light(hall,(1,.61,.48),(.41,.51,1),224)
b(room,'Tufted bed headboard',-1.18,.92,-.65,1.54,1.68,.25,wood,.05)
for i in range(5):
    b(room,'Padded channel',-1.77+i*.295,1.03,-.492,.265,1.18,.12,teal,.07)
# The foot edge supports Dan's seated pose. The footboard, mattress and quilt
# end behind the plane of his shins so they stay in front of the bed.
bed_x = -1.18
bed_quilt_top = .467
bed_quilt_front = 1.22
bed_hip_depth = bed_quilt_front-.146
b(room,'Bed frame',bed_x,.116,.28,1.57,.232,1.81,wood,.040)
b(room,'Mattress',bed_x,.333,.293,1.48,.214,1.78,cream,.033)
b(room,'Bedspread',bed_x,bed_quilt_top-.024,bed_quilt_front-.65,1.51,.048,1.30,red,.014)
for x in (-1.55,-.84):
    b(room,'Pillow',x,.524,-.19,.57,.14,.38,snow,.069,turn=(-.13,0,0))
for i in range(3):
    b(room,'Woven quilt seam',bed_x,bed_quilt_top+.001,.44+i*.23,1.43,.009,.014,copper,.003)
# The seated card supplies the torso. The thighs extend over the foot edge;
# the shins and soles remain outside the footboard throughout the reaction.
bed_legs = seated_legs(room,'Dan seated legs',bed_x,bed_quilt_top,bed_hip_depth,
                       1.398,1.424,1.469,'Shoe contact on hotel carpet')
nightstand_top = .70
b(room,'Nightstand',-.11,nightstand_top*.5,.78,.49,nightstand_top,.48,wood,.032)
for y in (.38,.59):
    b(room,'Drawer front',-.11,y,1.03,.40,.16,.043,teal)
    b(room,'Drawer pull',-.11,y,1.063,.15,.022,.04,copper)
practical(room,-.19,1.94,-.66,power=74)
panel(room,-2.36,1.80,-.70,.57,.64,blue,[('807',0,.164,ice)])
studio_light(room,(1,.69,.52),(.37,.51,1),275)
towels = grp('Fresh folded towels',parent=hall)
for i in range(3):
    b(towels,'Folded cotton',0,i*.064,0,.46-i*.034,.058,.31,snow,.024)
    b(towels,'Hem stitching',0,i*.064+.003,.155,.41-i*.034,.008,.008,cream,.002)
phone = grp('Mobile phone',parent=room)
b(phone,'Phone body',0,0,0,.102,.185,.024,dark,.015)
b(phone,'Phone screen',0,.007,.014,.087,.151,.006,display,.009)
sign(phone,'BANK',0,.021,.019,.078,.029,ice)
round_prop(phone,'Home key',(0,-.075,.014),.010,.010,.003,metal,turn=(math.pi/2,0,0))
calendar = grp('Calendar on nightstand',parent=room)
calendar_half_height = .1325
b(calendar,'Calendar board',0,0,0,.385,2*calendar_half_height,.043,wood)
b(calendar,'Calendar page',0,0,.025,.349,.232,.01,paper)
sign(calendar,'YEARS PASS',0,.043,.033,.32,.056,dark)
sign(calendar,'2011 - 2015',0,-.040,.033,.33,.077,teal)
arm_bell = reaching_arm(hall)
MOVING_OBJECTS += [bell,towels,phone,calendar,arm_bell[0]]

# National television, framed by the studio monitor and the interview camera.
tv = make_set('tv','Television studio','#171d39',.35)
b(tv,'Studio floor',0,-.084,1.3,8,.16,7,asphalt)
b(tv,'Blue set wall',0,1.68,-.95,8,3.36,.15,blue)
for i in range(23):
    x = (i-11)*.28
    b(tv,'Acoustic fin',x,1.56,-.83,.084,3.13,.15,teal,.008)
    if i%4==2:
        b(tv,'Vertical stage light',x,1.61,-.73,.027,2.85,.041,ice)
panel(tv,.35,2.23,-.62,2.60,.56,blue,[('NATIONAL NEWS',0,.245,ice)])
b(tv,'Stage platform',.24,.059,.04,3.3,.12,1.69,metal,.032)
b(tv,'News table pedestal',.47,.44,.56,1.56,.76,.57,blue,.055)
b(tv,'News table top',.47,.87,.56,2.17,.107,.72,wood,.035)
strip(tv,'Desk accent',.47,.70,.86,1.44,ice)
panel(tv,.47,.54,.861,1.08,.149,blue,[('ON AIR',0,.104,pink)])
for x in (.17,1.07):
    rod(tv,'Microphone stem',(x,.92,.63),(x,.994,.52),.015,black)
    ellipsoid(tv,'Foam microphone head',(x,1.0,.513),(.032,.035,.049),dark)
camera_rig = grp('Broadcast camera',(-1.32,0,1.18),parent=tv)
for x,z in ((-.28,.20),(.28,.20),(0,-.26)):
    rod(camera_rig,'Tripod',(0,1.14,0),(x,.05,z),.032,metal)
b(camera_rig,'Broadcast camera chassis',0,1.27,0,.36,.29,.45,black,.039)
round_prop(camera_rig,'Lens shroud',(.02,1.27,-.275),.135,.135,.20,dark,turn=(math.pi/2,0,0))
b(camera_rig,'Viewfinder',.182,1.26,.108,.075,.104,.143,metal)
tally = b(camera_rig,'Tally light',-.10,1.43,.065,.09,.032,.073,pink)
studio_light(tv,(.83,.92,1),(.44,.53,1),520)
light(tv,'Studio edge key','AREA',(2.5,2.67,-.5),172,(1,.47,.40),size=1.8,aim=(.36,1.3,.52))
MOVING_OBJECTS += [camera_rig]

# A sliding barred door ends on a physical metal stop.
cell = make_set('cell','Prison corridor','#34394c',.36)
b(cell,'Concrete floor',0,-.079,1.27,9,.158,7,stone)
b(cell,'Rear block wall',0,1.74,-1.62,9,3.49,.18,tile)
b(cell,'Cell side wall',1.73,1.57,-.60,.25,3.13,2.05,plaster,.027)
b(cell,'Steel bench',.70,.47,-.98,1.5,.11,.61,metal,.028)
for x in (.11,1.29):
    b(cell,'Bench bracket',x,.22,-.96,.11,.45,.38,dark,.015)
b(cell,'Door left jamb',-.90,1.31,.20,.14,2.62,.24,dark,.018)
b(cell,'Door right jamb',.92,1.31,.20,.14,2.62,.24,dark,.018)
# The gate rides outside both jamb faces. The near-side receiver ends its travel.
gate_track_z = .437
gate_closed_x = .019
gate_open_x = 1.841
b(cell,'Guide rail top',.99,2.54,gate_track_z,4.0,.06,.23,metal)
for side in (-1,1):
    b(cell,'Guide rail flange',.99,2.466,gate_track_z+side*.078,4.0,.12,.034,metal)
b(cell,'Guide rail mounting strap',.92,2.50,.29,.15,.10,.26,dark)
b(cell,'Steel threshold',0,.028,.28,1.97,.055,.52,metal,.012)
b(cell,'Bottom gate track',.98,.061,gate_track_z,3.89,.034,.104,metal,.007)
b(cell,'Gate stop',-.949,1.15,gate_track_z,.15,.21,.103,dark,.012)
gate = grp('Sliding cell gate',parent=cell)
for i in range(9):
    round_prop(gate,'Vertical steel bar',(-.827+i*.207,1.25,gate_track_z),.027,.030,2.34,metal,segments=12)
for y in (.118,1.15,2.39):
    b(gate,'Horizontal gate channel',0,y,gate_track_z,1.786,.080,.081,dark,.010)
for x in (-.63,.63):
    b(gate,'Roller bracket',x,2.448,gate_track_z,.064,.043,.066,dark,.006)
    round_prop(gate,'Overhead roller',(x,2.476,gate_track_z),.033,.033,.078,copper,turn=(math.pi/2,0,0))
b(gate,'Solid lock plate',-.70,1.12,gate_track_z+.043,.25,.32,.079,dark,.018)
round_prop(gate,'Key cylinder',(-.70,1.14,gate_track_z+.094),.027,.027,.022,copper,turn=(math.pi/2,0,0))
panel(cell,.20,2.86,-1.50,1.05,.25,blue,[('CELL 07',0,.164,ice)])
strip(cell,'Practical fluorescent',.03,2.92,.14,1.50,ice)
light(cell,'Practical top light','AREA',(.03,2.88,.21),270,(.57,.78,1),size=1.4,aim=(0,0,-.15))
studio_light(cell,(.64,.82,1),(.42,.58,1),340)
MOVING_OBJECTS.append(gate)


atm_count = grp('ATM cash total', parent=atm)
sign(atm_count,'TOTAL CASH',0,1.496,.201,.49,.061,glow)
sign(atm_count,'$1.6M',0,1.394,.201,.49,.166,warm)
MOVING_OBJECTS.append(atm_count)

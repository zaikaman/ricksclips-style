"""Original bank, account holder's room, and props in the kit's Y-up meters."""

SETS = {}
SET_LIGHT = {}
MOVING_OBJECTS = []

walnut = surface('Bank walnut', '#442921', '#7d5140', grain=(.38, 15, 15), bump=.13)
green_stone = surface('Counter serpentine', '#283d36', '#6c8070', grain=(5, 8, 7), rough=.34, bump=.09)
limestone = surface('Cream limestone', '#989087', '#c7bb9d', grain=(7, 6, 7), bump=.14)
floor_stone = surface('Honed bank tile', '#555d58', '#a0a394', grain=(5, 6, 5), rough=.52, bump=.12)
paint = surface('Muted green paneling', '#334c49', '#5b7066', grain=(16, 18, .62), bump=.12)
plaster = surface('Blue-grey plaster', '#495660', '#7b8c8d', grain=(6, 6, 7), bump=.12)
brass = matte('Satin bank brass', '#ab8750', rough=.33, metal=.62)
black = matte('Carbon black', '#252528', rough=.47)
white = matte('Cane enamel', '#ddd9ca', rough=.32)
red = matte('Cane tip marker', '#9f3630', rough=.42)
paper = surface('Cotton form stock', '#b4a688', '#e3d8b8', grain=(11, 9, 9), rough=.84, bump=.05)
card = matte('Neutral ID stock', '#a2b7b2', rough=.44)
ink = matte('Form ink', '#2f3937', rough=.73)
linen = surface('Kraft cash envelope', '#9b744b', '#c9a16d', grain=(12, 9, 11), rough=.82, bump=.08)


def register_bank_set(name, sky, ambient):
    group = grp(name)
    SETS[name] = group
    SET_LIGHT[name] = (sky, ambient)
    return group


def bank_lobby():
    lobby = register_bank_set('lobby', '#94a8b3', .31)
    solid(lobby, 'Mortar bed', (0, -.088, 1.15), (5.5, .10, 6.1), black)
    for i in range(-5, 6):
        for j in range(-4, 9):
            solid(lobby, 'Square limestone floor tile', (i * .49, -.032, j * .46),
                  (.485, .064, .455), floor_stone, bevel=.004)

    solid(lobby, 'Rear wall', (0, 1.75, -1.98), (5.55, 3.5, .19), limestone)
    solid(lobby, 'Upper rear wall', (0, 4.66, -1.98), (5.55, 2.32, .19), limestone)
    solid(lobby, 'Upper crown molding', (0, 3.33, -1.77), (5.55, .14, .30), walnut)
    solid(lobby, 'Rear walnut dado', (0, .54, -1.84), (5.54, 1.08, .11), walnut)
    solid(lobby, 'Rear dado cap', (0, 1.095, -1.76), (5.56, .052, .22), brass)
    for x in (-2.38, 0, 2.38):
        solid(lobby, 'Stone pilaster', (x, 1.76, -1.71), (.24, 3.52, .28), limestone)
        solid(lobby, 'Pilaster base', (x, .13, -1.64), (.33, .26, .38), green_stone)

    for x in (-1.23, 1.23):
        window = grp('Tall bank window', (x, 2.23, -1.83), parent=lobby)
        solid(window, 'Frosted daytime glazing', (0, 0, 0), (1.52, 1.65, .038),
              mat_emit('#9bbdce', .82), bevel=.008)
        for dx in (-.77, 0, .77):
            solid(window, 'Vertical mullion', (dx, 0, .036), (.041, 1.73, .071), brass)
        for dy in (-.85, -.27, .29, .85):
            solid(window, 'Horizontal window rail', (0, dy, .038), (1.58, .039, .069), brass)

    solid(lobby, 'Teller counter carcass', (0, .476, 0), (2.72, .952, .64), walnut, bevel=.025)
    for x in (-.87, 0, .87):
        solid(lobby, 'Recessed teller panel', (x, .46, .326), (.78, .68, .026), paint, bevel=.021)
    solid(lobby, 'Counter kick plate', (0, .061, .335), (2.74, .122, .03), brass)
    solid(lobby, 'Stone countertop slab', (0, .996, 0), (2.86, .072, .72), green_stone, bevel=.018)
    solid(lobby, 'Teller plaque', (-1.04, 1.133, -.093), (.32, .162, .022), walnut, bevel=.012)
    solid(lobby, 'Plaque stand', (-1.04, 1.045, -.093), (.34, .026, .089), brass)
    typography(lobby, 'Teller plaque lettering', 'TELLER', (-1.04, 1.133, -.081), .26, .052, brass)

    for x in (-1.07, 1.07):
        rod(lobby, 'Pendant drop', (x, 3.58, .21), (x, 2.76, .21), .012, brass)
        round_prop(lobby, 'Spun brass shade', (x, 2.73, .21), .095, .244, .23, brass, segments=40)
        ellipsoid(lobby, 'Pendant diffuser', (x, 2.617, .21), (.212, .019, .212), mat_emit('#ffd3a1', 2.5))
        light(lobby, 'Counter pendant pool', 'POINT', (x, 2.55, .21), 52,
              (1, .77, .55), size=.22)
    light(lobby, 'Lobby soft key', 'AREA', (-2.1, 3.31, 2.0), 410, (1, .85, .71),
          size=2.7, aim=(0, 1.14, 0))
    light(lobby, 'Window fill', 'AREA', (1.33, 2.54, -1.62), 260, (.59, .74, 1),
          size=1.65, aim=(0, 1.04, .60))
    return lobby


def account_room():
    room = register_bank_set('account-room', '#7a8c9a', .25)
    solid(room, 'Apartment floor', (0, -.05, .7), (4, .10, 4.2), walnut)
    solid(room, 'Apartment wall', (0, 1.52, -1.17), (4, 3.04, .16), plaster)
    solid(room, 'Apartment skirting', (0, .09, -1.064), (4, .18, .052), paint)
    for x in (-.76, .30):
        for z in (.16, .64):
            solid(room, 'Table leg', (x, .345, z), (.073, .69, .073), walnut)
    solid(room, 'Tabletop', (-.23, .721, .40), (1.25, .062, .64), walnut, bevel=.019)

    lamp_x, lamp_z = -.68, .23
    round_prop(room, 'Lamp base', (lamp_x, .77, lamp_z), .107, .116, .036, black)
    rod(room, 'Lamp stem', (lamp_x, .78, lamp_z), (lamp_x, 1.26, lamp_z), .015, brass)
    round_prop(room, 'Lamp shade', (lamp_x, 1.24, lamp_z), .104, .165, .195, paper, segments=40)
    ellipsoid(room, 'Lamp diffuser', (lamp_x, 1.141, lamp_z), (.132, .015, .132), mat_emit('#ffbf80', 2.9))
    light(room, 'Lamp pool', 'POINT', (lamp_x, 1.105, lamp_z), 20, (1, .59, .34), size=.16)
    light(room, 'Living room side fill', 'AREA', (1.54, 2.51, .68), 205, (.56, .72, 1),
          size=1.55, aim=(0, 1.0, .1))
    light(room, 'Living room face bounce', 'AREA', (-.80, 1.90, 2.4), 110, (1, .81, .62),
          size=2.2, aim=(0, 1.28, .1))
    return room


# The envelope rests flush on the counter. The grip is measured from its root.
COUNTER_TOP = 1.032
ENVELOPE_REST = (.39, COUNTER_TOP, .234)
ENVELOPE_GRIP = (.100, .033, -.018)
LOBBY = bank_lobby()
ACCOUNT_ROOM = account_room()

CASH_ENVELOPE = grp('Kraft cash envelope', ENVELOPE_REST, parent=LOBBY)
solid(CASH_ENVELOPE, 'Envelope body', (0, .012, 0), (.194, .024, .099), linen, bevel=.006)
flap = matte('Envelope crease', '#775b3e', rough=.78)
rod(CASH_ENVELOPE, 'Envelope flap line', (-.089,.0245,-.040), (0,.0245,.021), .0013, flap)
rod(CASH_ENVELOPE, 'Envelope flap line', (0,.0245,.021), (.089,.0245,-.040), .0013, flap)

# With the root at ground level, the cane's lower face is at Y=0.
CANE_HANDLE = (0, 1.020, 0)
CANE = grp('White mobility cane', (-.58, 0, .72), parent=LOBBY)
round_prop(CANE, 'Rubber ground tip', (0, .018, 0), .011, .013, .036, black, segments=20)
rod(CANE, 'Red lower shaft', (0, .032, 0), (0, .245, 0), .007, red)
rod(CANE, 'White cane shaft', (0, .245, 0), CANE_HANDLE, .007, white)
round_prop(CANE, 'Cane grip', CANE_HANDLE, .012, .011, .126, black, segments=20)

PHONE = grp('Account holder phone', (.051, .752, .48), parent=ACCOUNT_ROOM)
solid(PHONE, 'Phone body', (0, .006, 0), (.071, .012, .149), black, bevel=.005)
solid(PHONE, 'Phone display', (0, .0121, 0), (.062, .001, .134), card, bevel=0)

WITHDRAWAL_SLIP = grp('Withdrawal slip', (.78, COUNTER_TOP, -.055), parent=LOBBY)
solid(WITHDRAWAL_SLIP, 'Paper', (0, .00065, 0), (.202, .0013, .120), paper, bevel=0)
face_up = (-math.pi / 2, 0, 0)
for label, lettering, z, size in (
    ('Slip heading', 'WITHDRAWAL', -.036, .018),
    ('Withdrawal amount', '$17,000', -.005, .032),
    ('Customer notation', 'Customer is legally blind', .028, .011),
):
    typography(WITHDRAWAL_SLIP, label, lettering, (0, .00145, z), .185, size, ink, turn=face_up)

CUSTOMER_ID = grp('Unbranded customer ID', (.79, COUNTER_TOP, .115), parent=LOBBY)
solid(CUSTOMER_ID, 'Plastic card', (0, .00050, 0), (.0856, .001, .054), card, bevel=0)
solid(CUSTOMER_ID, 'Portrait box', (-.025, .00110, .001), (.021, .00015, .028), paint, bevel=0)
ellipsoid(CUSTOMER_ID, 'Portrait head', (-.025,.00124,-.003), (.0048,.00013,.0054), card)
ellipsoid(CUSTOMER_ID, 'Portrait shoulders', (-.025,.00124,.007), (.0077,.00013,.0041), card)
for z, width in ((-.007, .034), (0, .038), (.007, .027)):
    solid(CUSTOMER_ID, 'Abstract card markings', (.013, .00110, z), (width, .00015, .0015), ink, bevel=0)

MOVING_OBJECTS.extend((CASH_ENVELOPE, CANE, PHONE, WITHDRAWAL_SLIP, CUSTOMER_ID))

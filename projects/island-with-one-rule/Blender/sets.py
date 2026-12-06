"""Wellness deck, cabin and high ground for the three outages."""

deck = grp('Open-air wellness deck')
cabin = grp('Pine-lined guest cabin')
hill = grp('Pine lookout path')
dispatch = grp('Mainland service shed')
SETS.update(deck=deck, cabin=cabin, hill=hill, dispatch=dispatch)
SET_LIGHT.update(deck=('#a8c8cd', .43), cabin=('#3b4961', .26),
                 hill=('#93aab9', .38), dispatch=('#677788', .31))

cream = matte('Warmed paper cream', '#f3dbac', .81)
ink_blue = matte('Printed dark blue', '#223947', .81)
teal_paint = matte('Island teal cabinetry', '#387771', .58)
lamp_glass = mat_emit('#ffba73', 2.55)
clay = matte('Terracotta glazed ceramic', '#c36f4a', .36, coat=.33)
cotton = surface('Unbleached woven linen', '#a7abb0', '#e3dbcc',
                 grain=(19, 20, 14), scale=6, bump=.18, rough=.89)
plaster = painted_surface('Cabin wall honey pine', 'interior', scale=.79, bump=.18,
                          tint=('#d0b18d', .36))
floor_pine = painted_surface('Worn pine cabin floor', 'interior', scale=.69, bump=.27,
                             tint=('#ab9076', .23))
canvas_drape = surface('Woven linen curtain', '#766e5e', '#c7b99d',
                       grain=(34, 11, 29), scale=4.2, bump=.28, rough=.94)
blue_glass = mat_emit('#475b81', .94)
phone_black = matte('Phone edge', '#1b272e', .36)
signal_green = mat_emit('#9eeaad', 1.6)
screen_grey = mat_emit('#343e56', 1.03)
steel = matte('Brushed serving steel', '#b3b7ad', .26, metal=.58)


def planks(parent, width, count, back, material=dock_timber):
    for z in range(count):
        solid(parent, 'Pine floorboard', (0, -.065, back + z * .17),
              (width, .13, .166), material, bevel=.004)


def table(parent, at, size, material):
    x, y, z = at
    width, depth = size
    solid(parent, 'Bevelled worktop', (x, y - .047, z), (width, .094, depth), material)
    for dx in (-.42, .42):
        for dz in (-.39, .39):
            solid(parent, 'Trestle leg', (x + width * dx, (y - .094) / 2, z + depth * dz),
                  (.078, y - .094, .078), material)


def leaflet(parent, name, at, title=None, *, details=True):
    sheet = grp(name, at, parent=parent)
    solid(sheet, 'Printed card', (0, 0, 0), (.29, .006, .36), cream, bevel=.002)
    solid(sheet, 'Teal header band', (0, .004, -.110), (.267, .002, .078), hull_paint, bevel=.001)
    if title:
        typography(sheet, 'Brochure title', title, (0, .006, -.111), .245, .034, cream,
                   font='C:/Windows/Fonts/arialbd.ttf', turn=(-math.pi / 2, 0, 0))
    if details:
        for z in (-.02, .018, .050):
            solid(sheet, 'Printed rule', (-.013, .004, z), (.195, .002, .009), ink_blue, bevel=.001)
        solid(sheet, 'Coastal photograph', (.040, .004, .110), (.136, .002, .066), teal_paint, bevel=.002)
    return sheet


def phone(parent, name, at):
    body = grp(name, at, parent=parent)
    solid(body, 'Phone chassis', (0, 0, 0), (.16, .287, .022), phone_black, bevel=.020)
    solid(body, 'Phone display', (0, 0, .013), (.143, .262, .007), screen_grey, bevel=.015)
    return body


solid(deck, 'Sea beyond terrace', (0, -.49, -10), (92, .07, 64), bay_water, bevel=0)
planks(deck, 6.10, 31, -2.18)
solid(deck, 'Retaining beam', (0, -.22, -2.21), (6.2, .30, .18), dock_end)
for x in (-2.93, -.99, .99, 2.93):
    round_prop(deck, 'Terrace rail post', (x, .47, -2.12), .047, .055, .94, dock_end)
    round_prop(deck, 'Terrace rail cap', (x, .95, -2.12), .065, .065, .050, cream)
for y in (.28, .53, .77):
    rod(deck, 'Taut terrace cable', (-2.93, y, -2.12), (2.93, y, -2.12), .010, steel)
for x, z, span in ((-8.1, -20, 4.3), (1.4, -22, 2.8), (8.4, -26, 6.4)):
    eroded_rock(deck, 'Weathered granite skerry', (x, -.59, z), (span, .67, 1.6), granite, int(x * 97))
    for i, offset in enumerate((-1.34, -.64, .31, 1.06, 1.69)):
        scots_pine(deck, (x + offset, -.18, z - .09 * i), 1.55 + .42 * math.sin(1.7 * i + x), i + int(x * 3))

deck_sun = light(deck, 'Morning sun on terrace', 'SUN', (-5.5, 7.5, 4), 2.65,
                 (1, .87, .72), size=.13, aim=(0, 0, 0))
light(deck, 'Fill from the sea', 'AREA', (2.1, 2.8, -1.71), 330, (.60, .78, 1),
      size=4, aim=(0, .6, 0), shadow=False)
mat_colors = (mat_foam, matte('Mustard yoga mat', '#c98b37', .78),
              matte('Green yoga mat', '#487e71', .81), matte('Blue yoga mat', '#5282a4', .81))
mat_marks = ((-.55, .65), (.56, .30), (-.61, -.73), (.52, -1.07))
red_mat = None
for (x, z), material in zip(mat_marks, mat_colors):
    mat = grp('Terrace yoga mat', (x, .014, z), parent=deck)
    solid(mat, 'Textured face', (0, 0, 0), (.58, .028, 1.26), material, bevel=.012)
    for dx in (-.270, .270):
        solid(mat, 'Printed mat edge', (dx, .016, 0), (.008, .002, 1.21), cream, bevel=.001)
    if material == mat_foam:
        red_mat = mat
unroll = grp('Coiled morning mat', (-.55, .06, .65), parent=deck)
round_prop(unroll, 'Roll of foam', (0, 0, 0), .058, .058, .57, mat_foam,
           turn=(0, 0, math.pi / 2))
round_prop(unroll, 'Coil shadow', (.288, 0, 0), .031, .031, .006, mat_trim,
           turn=(0, 0, math.pi / 2))

table(deck, (1.79, .91, 1.02), (1.12, .74), teal_paint)
receipt = leaflet(deck, 'Booking invoice', (1.83, .923, 1.03), 'ONE WEEK', details=False)
typography(receipt, 'Invoice total', '€4,000', (0, .008, .024), .24, .094, ink_blue,
           turn=(-math.pi / 2, 0, 0), font='C:/Windows/Fonts/arialbd.ttf')
cover_brochure = leaflet(deck, 'Main brochure', (1.62, .925, 1.24), 'A WEEK OF PEACE')
final_brochure = leaflet(deck, 'Brochure beside empty deck', (-1.99, .916, -.85), 'A WEEK OF PEACE')
table(deck, (-1.94, .91, -.93), (.72, .52), teal_paint)

dining = (-1.68, .80, .54)
table(deck, dining, (1.31, .78), dock_end)
for x in (-2.13, -1.21):
    round_prop(deck, 'Side plate', (x, .814, .70), .135, .11, .028, cream)
    round_prop(deck, 'Drinking tumbler', (x + .03, .874, .395), .047, .038, .125, clay)
    solid(deck, 'Folded linen napkin', (x - .13, .807, .68), (.095, .014, .186), cotton,
          bevel=.009, turn=(0, .21, 0))
    rod(deck, 'Brushed cutlery handle', (x + .172, .809, .60), (x + .172, .809, .775), .010, steel)
    ellipsoid(deck, 'Spoon bowl', (x + .172, .808, .788), (.021, .013, .036), steel)
round_prop(deck, 'Dark glass mineral water bottle', (-1.29, .94, .289), .042, .038, .28,
           matte('Olive bottle glass', '#435a4b', .22, .13, .35))
round_prop(deck, 'Bottle neck', (-1.29, 1.080, .289), .020, .036, .046, window_glass)
tray = grp('Serving platter', (-1.74, .822, .46), parent=deck)
round_prop(tray, 'Tray rim', (0, 0, 0), .222, .193, .033, steel)
for x, z in ((-.09, .05), (.03, -.072), (.10, .058)):
    ellipsoid(tray, 'Dinner roll', (x, .042, z), (.051, .035, .039), clay)
lid = grp('Lifted serving dome', (0, .016, 0), parent=tray)
ellipsoid(lid, 'Cloche', (0, .032, 0), (.204, .086, .204), steel)
ellipsoid(lid, 'Cloche knob', (0, .128, 0), (.030, .033, .030), fender_rubber)
serve_arm = stick_arm(deck, 'Hand lifting the cloche')

solid(deck, 'Lounger base', (-1.76, .20, 1.73), (.61, .22, 1.12), dock_end)
solid(deck, 'Lounger cushion', (-1.76, .36, 1.73), (.59, .12, 1.10), cotton)
towel = solid(deck, 'Windblown striped towel', (-1.76, .43, 1.80), (.52, .018, .68), mat_trim)
for side in (-1, 1):
    solid(towel, 'Cream towel stripe', (side * .19, .010, 0), (.032, .002, .66), cream, bevel=.001)

planks(cabin, 5.85, 28, -1.50, floor_pine)
for index in range(21):
    solid(cabin, 'Pine-clad cabin wall', ((index - 10) * .28, 1.60, -1.45),
          (.279, 3.20, .13), plaster, bevel=.002)
solid(cabin, 'Side wall', (-2.86, 1.60, .30), (.13, 3.20, 3.7), plaster)
solid(cabin, 'Cabin ceiling', (0, 3.22, .22), (5.88, .10, 3.38), plaster, bevel=.007)
solid(cabin, 'Ceiling timber', (0, 2.998, -.98), (5.85, .16, .15), dock_end, bevel=.006)
solid(cabin, 'Cabin skirting', (0, .13, -1.35), (5.84, .14, .059), dock_end)
solid(cabin, 'Night window', (-1.79, 1.81, -1.364), (.95, .84, .035), blue_glass)
for x in (-2.29, -1.79, -1.29):
    solid(cabin, 'Window stile', (x, 1.81, -1.30), (.047, .90, .081), cream)
for y in (1.38, 1.81, 2.24):
    solid(cabin, 'Window rail', (-1.79, y, -1.30), (1.05, .052, .077), cream)
solid(cabin, 'Window sill', (-1.79, 1.351, -1.21), (1.21, .059, .21), plaster, bevel=.004)
rod(cabin, 'Curtain rod', (-2.44, 2.34, -1.218), (-1.13, 2.34, -1.218), .015, steel_fit)
for x in (-2.27, -1.31):
    mesh = bmesh.new()
    rows = []
    for j in range(17):
        across = (j / 16 - .5) * .235
        depth = -.05 + .026 * math.sin(j * 1.8)
        rows.append([mesh.verts.new((across * spread, height, depth * spread))
                     for height, spread in ((0, 1.0), (-.36, .79), (-.74, .95), (-1.065, .86))])
    for left, right in zip(rows, rows[1:]):
        for i in range(3):
            mesh.faces.new((left[i], right[i], right[i + 1], left[i + 1]))
    obj('Pleated linen curtain', mesh, canvas_drape, (x, 2.315, -1.186), parent=cabin, ink=0, smooth=True)
solid(cabin, 'Bed base', (-1.34, .23, .62), (1.43, .46, 1.88), dock_end)
solid(cabin, 'Mattress', (-1.34, .497, .62), (1.39, .141, 1.81), cotton, bevel=.056)
solid(cabin, 'Bed headboard', (-1.34, .49, -.36), (1.46, .97, .083), teal_paint)
pillow = solid(cabin, 'Flipped pillow', (-1.35, .629, -.008), (.71, .121, .39), cream, bevel=.059)
duvet = solid(cabin, 'Discarded coverlet', (-1.34, .60, 1.06), (1.31, .045, .84), mat_colors[2], bevel=.021)
table(cabin, (-.10, .70, -.07), (.62, .61), dock_end)
clock = grp('Bedside clock', (-.10, .762, -.05), parent=cabin)
solid(clock, 'Alarm clock body', (0, 0, 0), (.21, .12, .11), phone_black, bevel=.018)
typography(clock, 'Midnight digits', '00:00', (0, .004, .058), .17, .056, mat_emit('#ff8877', 2.15),
           font='C:/Windows/Fonts/arialbd.ttf')
practical_lantern(cabin, (.25, 1.29, -.57), power=26, scale=.77)
air_unit = grp('Air conditioner', (.55, 2.29, -1.23), parent=cabin)
solid(air_unit, 'Air conditioner shell', (0, 0, 0), (.88, .24, .31), cotton, bevel=.041)
solid(air_unit, 'Air vent slot', (0, -.057, .158), (.76, .067, .015), phone_black, bevel=.008)
air_louver = solid(air_unit, 'Fan louver', (0, -.057, .177), (.74, .023, .053), cream, bevel=.006)
air_led = ellipsoid(air_unit, 'Air indicator', (.325, .051, .155), (.012, .012, .008), signal_green)
for offset in range(16):
    solid(air_unit, 'Air return grille slot', ((offset - 7.5) * .033, .055, .155),
          (.023, .011, .0028), fender_rubber, bevel=.001)
cabin_fan = leaflet(cabin, 'Brochure used as a fan', (.08, 1.0, .68), 'A WEEK OF PEACE')
cabin_arm = stick_arm(cabin, 'Guest fans with the brochure')

table(cabin, (1.39, .92, -.55), (1.23, .69), teal_paint)
router = grp('Wi-Fi router', (1.21, .97, -.34), parent=cabin)
solid(router, 'Milk-white router', (0, 0, 0), (.44, .082, .242), cabin_paint, bevel=.036)
for x in (-.171, .171):
    rod(router, 'Wi-Fi antenna', (x, .015, -.095), (x * 1.20, .255, -.099), .015, phone_black)
router_lights = []
for x in (-.125, -.059, .010, .082):
    ellipsoid(router, 'Unlit LED cavity', (x, .005, .115), (.012, .010, .007), phone_black)
    router_lights.append(ellipsoid(router, 'Green router indicator', (x, .005, .123),
                                   (.009, .008, .006), signal_green))
stalled_phone = phone(cabin, 'Phone losing Wi-Fi', (1.66, .943, -.42))
stalled_phone.rotation_euler.x = -math.pi / 2
typography(stalled_phone, 'Connection message', 'OFFLINE', (0, -.035, .018), .122, .029,
           lamp_glass, font='C:/Windows/Fonts/arialbd.ttf')
light(cabin, 'Blue night through window', 'AREA', (-1.65, 2.31, -1.04), 115,
      (.34, .55, 1), size=1.85, aim=(-.3, .5, .76))
light(cabin, 'Warm reading lamp bounce', 'AREA', (1.84, 2.29, .43), 142,
      (1, .68, .43), size=1.53, aim=(.79, .97, -.44))
light(cabin, 'Soft side of room', 'AREA', (-1.29, 1.46, 2.43), 33,
      (.68, .75, 1), size=2.1, aim=(0, .49, 0), shadow=False)

solid(hill, 'Weathered forest track', (0, -.15, -.19), (8.2, .30, 6.5), forest_soil, bevel=.04)
for i in range(15):
    x = rng.uniform(-4, 4)
    z = rng.uniform(-2.6, 2.5)
    if abs(x) < 1.13 and abs(z) < 1.35:
        continue
    eroded_rock(hill, 'Mossy standing rock', (x, -.08, z), (.58, .35, .49), granite, i)
for x, z in ((-2.7, -.40), (-1.25, -1.37), (.92, -.91), (1.91, -2.11), (2.25, 1.45), (-1.65, 1.75)):
    scots_pine(hill, (x, -.015, z), rng.uniform(4.2, 6.4), int(x * z * 219))
    for angle in (-.75, .42, 1.43):
        root = ((x, .086, z), (x + .23 * math.cos(angle), .031, z + .25 * math.sin(angle)),
                (x + .52 * math.cos(angle), -.026, z + .53 * math.sin(angle)))
        obj('Eroded pine root', g_tube(root, .055, seg=7), pine_bark, parent=hill, ink=0)
root_path = ((-1.26, .050, .79), (-.82, .033, .52), (-.40, .024, .49),
             (.02, .029, .40), (.34, .028, .23), (.88, .012, .07))
obj('Root crossing trail', g_tube(root_path, .055, seg=9), pine_bark, parent=hill, ink=0)
rod(hill, 'Low branch close to the phone', (.92, 1.52, -.91), (.18, 1.73, -.44), .032, pine_bark)
for i in range(28):
    x, z = rng.uniform(-3.8, 3.8), rng.uniform(-2.9, 2.0)
    radius = rng.uniform(.025, .087)
    eroded_rock(hill, 'Trail grit and fallen stone', (x, -.008, z), (radius, radius * .51, radius), granite, 30 + i)
grass = bmesh.new()
for i in range(92):
    x, z = rng.uniform(-3.6, 3.6), rng.uniform(-2.7, 2.0)
    if -.86 < x < .79 and -.52 < z < .88:
        continue
    for _ in range(rng.randint(3, 7)):
        h = rng.uniform(.10, .25)
        dx, dz = rng.uniform(-.15, .15), rng.uniform(-.15, .15)
        points = ((x - .012, -.006, z), (x + .015, -.006, z),
                  (x + .60 * dx, .56 * h, z + .61 * dz), (x + dx, h, z + dz))
        grass.faces.new([grass.verts.new(point) for point in points])
obj('Scrubby grass and sedges', grass, matte('Olive sedge leaves', '#686846', .89), parent=hill, ink=0)
signal_phone = phone(hill, 'Phone held up for one bar', (.27, 1.29, .74))
search_status = typography(signal_phone, 'Signal search text', 'SEARCHING', (0, .002, .018), .115, .020, cream,
                           font='C:/Windows/Fonts/arialbd.ttf')
connected_status = typography(signal_phone, 'Connected text', 'CONNECTED', (0, .002, .018), .115, .020, signal_green,
                              font='C:/Windows/Fonts/arialbd.ttf')
for i in range(4):
    solid(signal_phone, 'Dim signal notch', (-.034 + .022 * i, .060 + .008 * i, .018),
          (.015, .018 + .015 * i, .003), window_glass, bevel=.002)
signal_bar = solid(signal_phone, 'One bar of service', (-.034, .060, .022),
                   (.015, .018, .004), signal_green, bevel=.003)
hill_arm = stick_arm(hill, 'Arm reaching for phone signal')
light(hill, 'Backlight through pines', 'SUN', (-3, 4, -3), 2.45, (1, .81, .63), size=.14,
      aim=(0, .5, 0))
light(hill, 'Cool light on boulders', 'AREA', (.9, 3.8, 2.8), 370, (.69, .79, 1), size=3.4,
      aim=(0, .4, .46), shadow=False)

planks(dispatch, 5.3, 24, -1.36, floor_pine)
shed_wood = painted_surface('Mottled green-painted shed boards', 'siding', scale=.93, bump=.21,
                            tint=('#5b776c', .58))
solid(dispatch, 'Deep green shed wall', (0, 1.34, -1.38), (5.3, 2.68, .13), shed_wood)
for z in (-.04, .31, .65, .99):
    round_prop(dispatch, 'Foreground workbench vise bolts', (-.78, .90, z), .023, .023, .019, steel)
for x in (-1.67, -.84, -.01, .82, 1.65):
    solid(dispatch, 'Shed wall batten', (x, 1.32, -1.26), (.05, 2.61, .10), dock_end)
table(dispatch, (-.18, .89, .40), (1.70, .97), dock_end)
tool_case = grp('Dispatch tool case', (.07, .898, .47), parent=dispatch)
solid(tool_case, 'Tool case body', (0, .063, 0), (.47, .126, .32), hull_paint, bevel=.026)
case_lid = grp('Tool case hinge', (0, .126, -.16), parent=tool_case)
dispatch_arm = stick_arm(dispatch, 'Technician closes the case')
solid(case_lid, 'Tool case lid', (0, .029, .16), (.47, .058, .32), hull_paint, bevel=.018)
for x in (-.123, .123):
    solid(case_lid, 'Metal case latch', (x, .015, .330), (.050, .067, .020), steel, bevel=.005)
solid(dispatch, 'Service radio', (-.72, 1.02, .21), (.23, .25, .26), phone_black, bevel=.022)
rod(dispatch, 'Service radio aerial', (-.77, 1.14, .12), (-.78, 1.39, .11), .008, steel)
for i in range(7):
    solid(dispatch, 'Speaker grille', (-.72, .973 + i * .013, .342), (.11, .0031, .004),
          steel_fit, bevel=.001)
for loc, angle in (((-.63, .900, .69), .24), ((-.45, .900, .77), -.29)):
    solid(dispatch, 'Loose spanner', loc, (.045, .020, .18), steel, bevel=.009, turn=(0, angle, 0))
light(dispatch, 'Overhead workshop practical', 'AREA', (-.22, 2.67, 1.27), 545,
      (1, .74, .47), size=1.32, aim=(0, .91, .40))
light(dispatch, 'Doorway fill', 'AREA', (-2.32, 2.01, 1.52), 230,
      (.58, .76, 1), size=1.81, aim=(0, 1.0, .40), shadow=False)

MOVING_OBJECTS.extend((unroll, red_mat, receipt, cover_brochure, final_brochure, tray, serve_arm[0], towel,
                       pillow, duvet, air_louver, air_led, cabin_fan, cabin_arm[0], *router_lights,
                       signal_phone, hill_arm[0], case_lid, dispatch_arm[0]))

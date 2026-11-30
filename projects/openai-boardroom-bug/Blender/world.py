# Original set in kit coordinates. The TV faces +Z and the reveal camera can
# look through the gap behind it from stage right.
boardroom = grp('Executive meeting room')
SETS = {'boardroom': boardroom}
SET_LIGHT = {'boardroom': ('#596d85', .28)}

walnut = surface('Boardroom walnut', '#3b2b31', '#8a5e46',
                 grain=(12, 12, .32), rough=.48, bump=.045)
panel = surface('Blue-gray acoustic felt', '#273641', '#52606a',
                grain=(8, 13, 9), rough=.91, bump=.13)
stone = surface('Honed graphite terrazzo', '#2c363d', '#5a6669',
                grain=(5, 8, 5), rough=.54, bump=.09)
leather = surface('Oxblood leather', '#39252a', '#6c4247',
                  grain=(12, 15, 11), rough=.62, bump=.10)
metal = matte('Black powder-coated alloy', '#242a31', .43, .48)
brass = matte('Satin brass', '#aa834d', .34, .69)
tv_glass = matte('Smoky display glass', '#18252d', .28, .19, .32)
tissue = surface('Uncoated white tissue', '#c9c5b8', '#f5efe2',
                 grain=(20, 25, 21), scale=7, rough=.91, bump=.07, object_space=True)
paper = matte('Warm white meeting paper', '#ddd7c5', .84)
dusk = mat_emit('#7494bb', .75)
warm_strip = mat_emit('#ffd4a5', 3.4)

solid(boardroom, 'Terrazzo floor', (0, -.055, 3.03), (7.10, .11, 6.60), stone, bevel=0)
solid(boardroom, 'Display backing wall', (0, 1.65, -.27), (7.10, 3.30, .19), panel, bevel=0)
for column in range(-8, 9):
    solid(boardroom, 'Acoustic panel', (column * .41, 1.68, -.164),
          (.398, 3.20, .048), panel, bevel=.007)
solid(boardroom, 'Wall base trim', (0, .072, -.118), (7.12, .144, .067), metal)
for index in range(11):
    solid(boardroom, 'Walnut return slat', (-2.86 + index * .085, 1.66, -.093),
          (.065, 3.25, .093), walnut, bevel=.007)

for index in range(3):
    depth = .71 + index * 1.86
    solid(boardroom, 'Evening window pane', (-3.52, 1.88, depth),
          (.06, 2.13, 1.81), dusk, bevel=0)
    solid(boardroom, 'Bronze window mullion', (-3.46, 1.88, depth - .925),
          (.10, 2.21, .052), brass, bevel=.006)
    for offset, height in ((-.63, .61), (-.22, .94), (.28, .50), (.69, .76)):
        solid(boardroom, 'Distant building silhouette',
              (-3.484, .835 + .5 * height, depth + offset),
              (.012, height, .28), panel, bevel=.003)
for height in (.802, 2.96):
    solid(boardroom, 'Window sill and head', (-3.45, height, 2.58),
          (.155, .078, 5.62), metal, bevel=.008)

for offset in (-.36, .36):
    solid(boardroom, 'Monitor mount wall plate', (offset, 1.74, -.093),
          (.14, .43, .115), metal, bevel=.009)
    solid(boardroom, 'Monitor mount arm', (offset, 1.74, .077),
          (.082, .105, .36), metal, bevel=.009)
    solid(boardroom, 'Monitor mount bracket', (offset, 1.74, .237),
          (.119, .34, .07), metal, bevel=.009)

tv_back = .272
solid(boardroom, 'Display case', (0, 1.74, tv_back + .052),
      (1.96, 1.12, .104), metal, bevel=.023)
solid(boardroom, 'Display glass', (0, 1.74, .380), (1.91, 1.064, .020), tv_glass, bevel=.015)
solid(boardroom, 'Display standby light', (.88, 1.194, .380),
      (.013, .007, .004), warm_strip, bevel=.002)

# The origin stays on the TV's rear plane when parked. The tissue extends
# backwards into clear space so an attached arm can pull the whole prop free.
recorder_seat = (.75, 1.53, tv_back)
recorder_grip = Vector((.042, -.031, -.076))
recorder = grp('Wrapped recorder', recorder_seat, parent=boardroom)
solid(recorder, 'Opaque recorder housing', (0, 0, -.048),
      (.047, .032, .096), metal, bevel=.006)

wrap_mesh = bmesh.new()
wrap_rings = []
wrap_profile = ((-.108, .014), (-.101, .030), (-.091, .038), (-.077, .036),
                (-.064, .039), (-.051, .035), (-.037, .033), (-.028, .025))
for row, (depth, radius) in enumerate(wrap_profile):
    ring = []
    for section in range(40):
        angle = math.tau * section / 40
        crease = 1 + .14 * math.cos(5 * angle + .51 * row) + .09 * math.sin(9 * angle - .8 * row)
        ring.append(wrap_mesh.verts.new((
            radius * math.cos(angle) * crease + .004 * math.sin(row * .6),
            .81 * radius * math.sin(angle) * crease,
            depth + .003 * math.cos(3 * angle - .42 * row))))
    wrap_rings.append(ring)
for current, following in zip(wrap_rings, wrap_rings[1:]):
    for section in range(40):
        next_section = (section + 1) % 40
        wrap_mesh.faces.new((current[section], current[next_section],
                            following[next_section], following[section]))
wrap_mesh.faces.new(tuple(reversed(wrap_rings[0])))
wrap_mesh.faces.new(wrap_rings[-1])
bmesh.ops.recalc_face_normals(wrap_mesh, faces=list(wrap_mesh.faces))
obj('Crumpled tissue around recorder', wrap_mesh, tissue, parent=recorder, ink=0, smooth=True)

meeting_table = grp('Walnut conference table', (0, 0, 3.16), parent=boardroom)
table_height = .77
solid(meeting_table, 'Rounded walnut top', (0, table_height - .04, 0),
      (1.55, .08, 2.70), walnut, bevel=.035)
for depth in (-.80, .80):
    solid(meeting_table, 'Inset pedestal', (0, .347, depth), (.63, .694, .28), metal, bevel=.026)
    solid(meeting_table, 'Pedestal foot', (0, .029, depth),
          (.82, .058, .43), metal, bevel=.022)
solid(meeting_table, 'Paper meeting agenda', (.38, table_height + .0015, -.78),
      (.23, .003, .29), paper, bevel=.0007, turn=(0, -.18, 0))

for side in (-1, 1):
    for depth in (2.12, 3.12, 4.12):
        chair = grp('Leather conference chair', (side * 1.17, 0, depth),
                    (0, side * math.pi / 2, 0), parent=boardroom)
        solid(chair, 'Upholstered seat', (0, .46, 0), (.50, .105, .47), leather, bevel=.04)
        solid(chair, 'Upholstered back', (0, .77, .221), (.49, .51, .075), leather,
              bevel=.034, turn=(.09, 0, 0))
        for x in (-.177, .177):
            rod(chair, 'Back support', (x, .42, .18), (x, .84, .23), .023, metal)
            for z in (-.158, .158):
                round_prop(chair, 'Leveling foot', (x * 1.26, .011, z * 1.28),
                           .022, .024, .022, metal)
                rod(chair, 'Splayed steel leg', (x * 1.26, .019, z * 1.28),
                    (x, .446, z), .019, metal)

for depth in (2.10, 3.45, 4.80):
    solid(boardroom, 'Recessed linear ceiling light', (0, 3.10, depth),
          (1.60, .045, .064), warm_strip, bevel=.015)
light(boardroom, 'Warm table key', 'AREA', (-.53, 3.02, 3.40), 310,
      (1, .79, .62), size=1.9, aim=(0, .76, 2.83))
light(boardroom, 'Evening window fill', 'AREA', (-3.22, 2.35, 1.85), 370,
      (.51, .68, 1), size=3.3, aim=(.18, 1.35, 2.02))
light(boardroom, 'Screen edge light', 'AREA', (2.40, 2.49, 1.22), 140,
      (.74, .86, 1), size=1.25, aim=(.74, 1.58, .21))
light(boardroom, 'Warm light in the display gap', 'POINT', (1.16, 1.84, .068), 8,
      (1, .72, .43), size=.08)

room_heading = mat_emit('#d3e5ea', .68)
room_label = mat_emit('#86aeba', .60)
typography(boardroom, 'Executive signage', 'EXECUTIVE', (0, 1.82, .393),
           1.43, .17, room_heading)
typography(boardroom, 'Conference room signage', 'C O N F E R E N C E   R O O M', (0, 1.64, .393),
           1.18, .061, room_label)
typography(boardroom, 'Reenactment label', 'REENACTMENT', (0, 1.40, .393),
           .54, .048, room_label)

security_arm = reaching_arm(boardroom)
next(child for child in security_arm[0].children if child.type == 'CURVE').data.materials[0] = mat_emit('#45636a', .82)
security_arm[2].material_slots[0].link = 'OBJECT'
security_arm[2].material_slots[0].material = mat_emit('#91a8a0', .83)
security_arm[2].scale *= .86
MOVING_OBJECTS = [recorder, security_arm[0]]

def new_set(name, sky, ambient):
    root = grp(name.title())
    SETS[name] = root
    SET_LIGHT[name] = (sky, ambient)
    return root


def counter(parent, center, height, width, depth, finish):
    x, z = center
    solid(parent, 'Countertop', (x, height - .035, z),
          (width, .07, depth), finish, bevel=.024)
    for side in (-1, 1):
        solid(parent, 'Counter support', (x + side * (width / 2 - .14), (height - .07) / 2, z),
              (.092, height - .07, depth - .13), metal, bevel=.018)


ink = matte('Printed charcoal ink', '#28242c', .83)
warm_type = mat_emit('#f1d2a0', .69)
cyan_type = mat_emit('#85e6df', .78)
screen_base = mat_emit('#143341', .72)
screen_card = mat_emit('#24576a', .69)
screen_line = mat_emit('#45a4a7', .83)
plum = surface('Smoked plum paint', '#342433', '#6c4958', grain=(3, 9, 7), rough=.81, bump=.05)
rubber = matte('Warm dark molded rubber', '#402f3a', .66)

office = new_set('office', '#324960', .28)
solid(office, 'Office floor', (0, -.05, 1.80), (7, .10, 5.10), stone, bevel=0)
solid(office, 'Plum painted wall', (0, 1.62, -.44), (6.8, 3.24, .12), plum, bevel=0)
for x in (-2.24, -1.46, 1.46, 2.24):
    solid(office, 'Tall interior window', (x, 1.90, -.355), (.69, 1.58, .045), dusk, bevel=.009)
    for y in (1.10, 1.90, 2.70):
        solid(office, 'Window crossbar', (x, y, -.325), (.75, .033, .049), metal, bevel=.008)
counter(office, (0, 1.28), .84, 2.66, .88, walnut)

display = grp('Workstation display', (.17, 1.47, 1.01), parent=office)
solid(display, 'Monitor foot', (0, -.605, .055), (.46, .050, .29), metal, bevel=.021)
solid(display, 'Monitor neck', (0, -.44, -.015), (.092, .33, .076), metal, bevel=.018)
solid(display, 'Monitor surround', (0, 0, 0), (1.15, .737, .104), metal, bevel=.034)
solid(display, 'Monitor pixels', (0, 0, .054), (1.077, .665, .011), screen_base, bevel=.012)
solid(display, 'Activity bar', (0, .252, .062), (1.00, .074, .007), screen_card, bevel=.017)
typography(display, 'Assistant title', 'AI ASSISTANT', (0, .252, .067),
           .64, .068, cyan_type)

prompt_views = {}
prompt_cursors = {}
for key, subtitle, detail, cue in (
    ('query', 'RECORDER RESEARCH', 'Chat history', '1'),
    ('account', 'ACCOUNT LINK', 'Linked to his wife', '2'),
    ('trace', 'DEVICE TRACE', 'Internal AI analysis', '3'),
    ('identity', 'EMPLOYEE IDENTIFIED', 'OpenAI security review', '4'),
    ('files', 'HUNDREDS OF AUDIO FILES', 'Prosecutors say', '5'),
    ('meetings', 'DOZENS OF RECORDINGS', 'From inside OpenAI', '6'),
):
    view = grp(subtitle, parent=display)
    prompt_views[key] = view
    solid(view, 'Raised activity card', (0, .038, .064), (1.00, .253, .010), screen_card, bevel=.018)
    typography(view, 'Activity heading', subtitle, (0, .087, .072), .665, .062, room_heading)
    typography(view, 'Activity description', detail, (0, -.026, .073), .84, .049, cyan_type)
    solid(view, 'Activity write line', (0, -.197, .064), (1.00, .078, .011), screen_card, bevel=.018)
    for i in range(19):
        tone = int(cue)
        height = .016 + .043 * abs(math.sin((i + 1) * (.58 + .042 * tone)) * math.cos(.35 * i))
        solid(view, 'Audio trace bar', ((i - 9) * .043, -.196, .074), (.021, height, .007),
              screen_line, bevel=.003)
    prompt_cursors[key] = solid(view, 'Highlighted playhead', (-.408, -.196, .084),
                                (.014, .064, .006), cyan_type, bevel=.003)
MOVING_OBJECTS.extend(prompt_views.values())

keyboard = grp('Keyboard', (-.93, .84, 1.40), parent=office)
solid(keyboard, 'Keyboard base', (0, .017, 0), (.74, .034, .25), metal, bevel=.013)
for row in range(4):
    for key in range(12):
        cap = solid(keyboard, 'Keyboard key', ((key - 5.5) * .055, .041, (row - 1.5) * .051),
                    (.047, .014, .041), rubber if (row + key) % 8 else brass, bevel=.004)
        if (row, key) == (3, 1):
            action_key = cap
            action_key.location.y = .045
typing_arm = reaching_arm(office)
typing_arm[2].scale *= .82
MOVING_OBJECTS.extend((typing_arm[0], keyboard))
solid(office, 'Low backless typing seat', (-.80, .445, 1.21), (.53, .095, .43), leather, bevel=.035)
for x in (-1.0, -.59):
    for z in (1.05, 1.38):
        solid(office, 'Stool leg', (x, .204, z), (.048, .408, .049), metal, bevel=.007)
light(office, 'Warm desktop practical', 'AREA', (1.15, 2.68, 2.14), 290, (1, .70, .47),
      size=1.25, aim=(0, 1.06, 1.15))
light(office, 'Monitor glow on face', 'AREA', (.28, 1.72, 1.21), 18, (.31, .88, .92),
      size=.68, aim=(-.59, 1.32, 1.34), shadow=False)
light(office, 'Cool window rim', 'AREA', (-1.40, 2.50, -.19), 165, (.50, .69, 1),
      size=1.92, aim=(-.20, 1.15, 1.39))

evidence = new_set('evidence', '#596878', .30)
putty = surface('Evidence bench linoleum', '#4b5b57', '#8f9a81',
               grain=(13, 11, 14), rough=.65, bump=.08)
canvas = surface('Canvas bag', '#473d36', '#8e6a48',
                grain=(22, 16, 24), rough=.94, bump=.14)
gold_paper = matte('Evidence card ivory', '#edc88d', .78)
cobalt = matte('Evidence folder slate', '#486276', .80)
solid(evidence, 'Evidence room floor', (0, -.055, 2.12), (7, .11, 5.60), stone, bevel=0)
solid(evidence, 'Evidence room rear wall', (0, 1.60, -.37), (7, 3.20, .155), panel, bevel=0)
for index in range(-6, 7):
    solid(evidence, 'Evidence board slat', (index * .45, 2.14, -.265),
          (.434, 1.20, .071), putty, bevel=.012)
counter(evidence, (0, 1.17), .94, 3.31, 1.16, putty)

bag = grp('Open canvas bag', (-.47, .94, 1.35), (0, -.13, 0), parent=evidence)
solid(bag, 'Bag base', (0, .029, 0), (.68, .058, .46), canvas, bevel=.020)
for x in (-.328, .328):
    solid(bag, 'Bag end', (x, .208, 0), (.055, .36, .46), canvas, bevel=.023)
solid(bag, 'Bag rear panel', (0, .257, -.213), (.63, .457, .029), canvas, bevel=.013,
      turn=(-.12, 0, 0))
solid(bag, 'Deformed front lip', (0, .108, .211), (.63, .177, .035), canvas, bevel=.015,
      turn=(.12, 0, 0))
for location in (-.193, .193):
    solid(bag, 'Front strap', (location, .105, .232), (.036, .164, .012), rubber, bevel=.004)
    solid(bag, 'Strap buckle', (location, .137, .243), (.044, .035, .021), brass, bevel=.004)
rod(bag, 'Bag handle', (-.17, .46, -.234), (.17, .46, -.234), .030, rubber)

solid(bag, 'Foam interior lining', (0, .067, 0), (.59, .018, .38), rubber, bevel=.009)
bag_recorder = grp('Second recorder', (-.186, .100, -.012), (0, -.25, 0), parent=bag)
solid(bag_recorder, 'Recorder casing', (0, 0, 0), (.100, .048, .138), metal, bevel=.010)
typography(bag_recorder, 'Recorder identification', 'REC', (0, .025, 0),
           .042, .019, room_heading, turn=(-math.pi / 2, 0, 0))
solid(bag, 'Closed leather wallet', (.006, .094, -.075), (.148, .036, .135), leather, bevel=.013,
      turn=(0, .06, 0))
badge = grp('Generic employee card', (.162, .084, .027), (0, -.29, 0), parent=bag)
solid(badge, 'Blank ID', (0, 0, 0), (.172, .016, .114), paper, bevel=.005)
solid(badge, 'Portrait field', (-.050, .009, .002), (.055, .003, .077), cobalt, bevel=.004)
typography(badge, 'Badge note', 'ID', (.035, .010, -.017), .066, .044, ink,
           turn=(-math.pi / 2, 0, 0))

caseboard = grp('Case timeline on bench', (.84, .94, 1.27), (0, .11, 0), parent=evidence)
solid(caseboard, 'Case board base', (0, .023, .063), (.85, .046, .387), walnut, bevel=.02)
caselabel = grp('Slanted case card', (0, .261, -.009), (math.radians(-14), 0, 0), parent=caseboard)
solid(caselabel, 'Case card thickness', (0, 0, 0), (.83, .49, .046), gold_paper, bevel=.020)
solid(caselabel, 'Case card bottom rule', (0, -.16, .026), (.66, .004, .003), ink, bevel=.001)
case_views = {}
for key, heading, line in (
    ('charge', 'FEDERAL CASE', 'Wiretapping charge'),
    ('two_days', 'TWO DAYS', 'Sep 28 to Sep 30, 2026'),
    ('november', 'NOVEMBER', 'Prosecutors report new evidence'),
    ('plea', 'NOT GUILTY', 'Plea entered Nov 6, 2026'),
):
    face = grp(heading, parent=caselabel)
    case_views[key] = face
    typography(face, 'Case card headline', heading, (0, .062, .027), .50, .116, ink)
    typography(face, 'Case card note', line, (0, -.054, .027), .49, .042, ink)
MOVING_OBJECTS.extend(case_views.values())

minute_folder = grp('Case paperwork', (.23, .94, 1.58), (0, -.22, 0), parent=evidence)
solid(minute_folder, 'Document folder', (0, .010, 0), (.42, .02, .29), cobalt, bevel=.008)
solid(minute_folder, 'Charge document', (.013, .023, .012), (.39, .006, .24), paper, bevel=.002)
typography(minute_folder, 'Document title', 'WIRETAPPING CHARGE', (0, .0264, -.060),
           .32, .032, ink, turn=(-math.pi / 2, 0, 0))
for index in range(4):
    solid(minute_folder, 'Typeset rule', (-.014, .0263, -.012 + index * .025),
          (.31 - index * .027, .0005, .003), ink, bevel=0)

light(evidence, 'Evidence bench overhead', 'AREA', (.14, 2.88, 1.46), 245, (1, .86, .71),
      size=1.25, aim=(0, .96, 1.40))
light(evidence, 'Evidence cool side light', 'AREA', (1.91, 1.83, 2.21), 105, (.56, .74, 1),
      size=1.10, aim=(-.2, 1.04, 1.33))
light(evidence, 'Evidence shelf bounce', 'AREA', (-1.9, 2.13, 1.42), 75, (.75, .90, 1),
      size=1.25, aim=(0, 1.15, 1.40), shadow=False)

aisle = new_set('aisle', '#706c75', .37)
tile = masonry('Sea glass shop tile', '#34696c', '#65998a', '#a7a18f',
               width=.23, height=.12, rough=.42)
carton = matte('Pale terracotta packaging', '#bb684e', .77)
core = matte('Unbleached cardboard tube', '#916e49', .92)
solid(aisle, 'Shop floor', (0, -.055, 1.59), (6.0, .11, 4.0), stone, bevel=0)
solid(aisle, 'Tiled shop wall', (0, 1.51, -.31), (6, 3.02, .170), tile, bevel=0)
for y in (.55, 1.04, 1.52):
    solid(aisle, 'Solid stock shelf', (0, y-.026, .19),
          (4.48, .052, .75), walnut, bevel=.013)
    solid(aisle, 'Shelf lip', (0, y-.033, .575), (4.48, .060, .029), brass, bevel=.008)
for x in (-2.19, 2.19):
    solid(aisle, 'Shelf upright', (x, .88, .19), (.085, 1.76, .78), walnut, bevel=.012)


def tissue_roll(parent, name, position, *, upright=False, radius=.115):
    holder = grp(name, position, (0, 0, 0) if upright else (math.pi / 2, 0, 0), parent)
    length = radius * 1.59
    section_count = 48
    shape = bmesh.new()
    rings = [
        [shape.verts.new((r * math.cos(math.tau * i / section_count), y,
                          r * math.sin(math.tau * i / section_count)))
         for i in range(section_count)]
        for r, y in ((.36 * radius, -length/2), (radius, -length/2), (radius, length/2),
                     (.36 * radius, length/2))
    ]
    for v, w in zip(rings, rings[1:] + rings[:1]):
        for i in range(section_count):
            k = (i + 1) % section_count
            shape.faces.new((v[i], v[k], w[k], w[i]))
    bmesh.ops.recalc_face_normals(shape, faces=list(shape.faces))
    for polygon in shape.faces:
        polygon.material_index = 1 if all(vertex in rings[0] or vertex in rings[-1] for vertex in polygon.verts) else 0
    obj('Paper roll with hollow core', shape, [tissue, core], parent=holder, ink=0, smooth=True)
    return holder


for level in (.55, 1.04, 1.52):
    for i in (-6, -5, -4, -3, 3, 4, 5, 6):
        tissue_roll(aisle, 'Shelf roll', (.261 * i, level + .115, .22))
    for i in (-2, 2):
        solid(aisle, 'Muted paper carton', (.285*i, level + .123, .208),
              (.22, .246, .36), carton, bevel=.015)
hero_roll = tissue_roll(aisle, 'Hero roll', (0, 1.665, .27), radius=.145)
MOVING_OBJECTS.append(hero_roll)
solid(aisle, 'Aisle sign board', (0, 2.09, -.203), (1.13, .171, .044), metal, bevel=.022)
typography(aisle, 'Aisle label', 'BATHROOM AISLE', (0, 2.09, -.176), 1.00, .10, warm_type)
typography(aisle, 'Hero shelf ticket', 'TOILET PAPER', (.10, 1.489, .593), .27, .032, ink)
light(aisle, 'Store shelf key', 'AREA', (-.76, 2.68, 2.13), 320, (1, .82, .57),
      size=1.70, aim=(0, 1.48, .25))
light(aisle, 'Store shelf fill', 'AREA', (1.39, 2.14, 1.38), 175, (.66, .87, 1),
      size=1.23, aim=(0, 1.44, .29))

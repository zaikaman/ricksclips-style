"""Jetty and service launch for the opening and the suitcase handoff."""

dock = grp('Baltic island landing')
SETS['dock'] = dock
SET_LIGHT['dock'] = ('#94b8c8', .42)

dock_timber = painted_surface('Silvered larch decking', 'jetty', scale=.87, bump=.27, turn=math.pi / 2,
                              tint=('#9e9584', .24))
dock_end = painted_surface('Wet timber supports', 'siding', scale=1.53, bump=.32,
                           tint=('#443829', .67))
bay_water, bay_ripple, bay_swell = coastal_water()
granite = painted_surface('Lichen on coastal bedrock', 'shore', scale=.82, bump=.30, relief=.071)
forest_soil = painted_surface('Pine duff and gravel', 'forest', scale=1.14, bump=.32, relief=.062)
fender_rubber = surface('Salt-stained dock rubber', '#18191c', '#454744', scale=34, bump=.072, rough=.73)
hull_paint = surface('Scuffed blue hull enamel', '#314b56', '#587580', grain=(1, 4, 8),
                     scale=6.2, bump=.055, rough=.36, metal=.11)
deck_paint = surface('Aluminum non-slip floor', '#696c65', '#a1a094', scale=89, bump=.21,
                     rough=.59, metal=.28)
cabin_paint = surface('Warm white gelcoat', '#9a9a8c', '#d8d4bb', scale=9.3, bump=.039, rough=.40)
window_glass = matte('Blue-grey glazing', '#3b4c54', .20, .27, .36)
windscreen = matte('Tinted windshield', '#55717b', .19, .15, .38)
windscreen.surface_render_method = 'DITHERED'
windscreen.node_tree.nodes.get('Principled BSDF').inputs['Alpha'].default_value = .55
steel_fit = matte('Galvanized hardware', '#70796e', .36, .68)
rope_fiber = surface('Weathered braided mooring line', '#584c3c', '#9d9275', scale=35, bump=.14, rough=.88)
case_shell = surface('Coral luggage shell', '#a54031', '#ed7659',
                     grain=(6, .65, 10), scale=4, bump=.04, rough=.36, object_space=True)
mat_foam = surface('Coral mat foam', '#b9463b', '#f47d6c',
                   grain=(12, 14, 12), scale=6, bump=.09, rough=.84, object_space=True)
mat_trim = matte('Dark coral mat edge', '#b95149', .79)

solid(dock, 'Inlet', (0, -.49, -5), (110, .07, 86), bay_water, bevel=0)
for index in range(45):
    z = 2.4 - index * .144
    solid(dock, 'Transverse dock board', (0, -.061, z),
          (2.30, .122, .141), dock_timber, bevel=.003)
    for x in (-.962, .961):
        round_prop(dock, 'Recessed dock screw', (x, .001, z), .007, .007, .0032, steel_fit, segments=8)
for x in (-1.03, 1.03):
    solid(dock, 'Pier joist', (x, -.18, -.75), (.17, .16, 6.49), dock_end)
    for z in (-3.46, -.85, 1.53):
        round_prop(dock, 'Pier pile', (x, -.42, z), .09, .11, 1.48, dock_end)
solid(dock, 'Fender at the boarding point', (1.18, -.13, .32),
      (.16, .34, .52), fender_rubber, bevel=.075)
round_prop(dock, 'Foreground mooring post', (1.01, .25, 1.53), .096, .10, .50, dock_end)
round_prop(dock, 'Galvanized post cap', (1.01, .503, 1.53), .10, .10, .034, steel_fit)
for y in (.290, .323):
    obj('Rope wound around the mooring bollard', g_torus(.103, .013, 29, 6), rope_fiber,
        (1.01, y, 1.53), (-math.pi / 2, 0, 0), dock, ink=0)
rope_points = []
for i in range(76):
    phase = .23 * i
    radius = .105 + .0021 * i
    rope_points.append((-.84 + radius * math.cos(phase), .016 + i * .00034,
                        .60 + radius * math.sin(phase)))
obj('Coiled mooring rope on the deck', g_tube(rope_points, .014, seg=7), rope_fiber, parent=dock, ink=0)

rng = random.Random(842)
shore_bank(dock, forest_soil)
for index in range(42):
    x = rng.uniform(-12, 11)
    z = -5.32 + .74 * math.sin(x * .43) + rng.uniform(-1.24, .12)
    if abs(x) < 1.1:
        continue
    size = rng.uniform(.24, 1.09)
    eroded_rock(dock, 'Irregular shoreline boulder', (x, -.44 + .24 * size, z),
                (size, .64 * size, rng.uniform(.77, 1.40) * size), granite, index)
for row, depth in enumerate((-7.7, -11.4, -15.0)):
    for i in range(12):
        x = -13.2 + i * 2.42 + rng.uniform(-.56, .64)
        if row == 0 and -3.85 < x < -.8:
            continue
        z = depth + rng.uniform(-.88, .17)
        scots_pine(dock, (x, -.12 + .21 * row, z), rng.uniform(3.38, 6.26), i + 11 * row)

# At the landing mark the deck is 6 cm below the jetty and the hull meets the fender.
service_launch = grp('Service launch at boarding mark', (1.89, -.06, .04), parent=dock)
stations = ((-2.45, .50), (-2.05, .585), (-1.40, .62), (.40, .619), (1.33, .61),
            (1.78, .551), (2.16, .46), (2.50, .30), (2.75, .14), (2.88, .035))
hull = bmesh.new()
for side in (-1, 1):
    chines = [hull.verts.new((side * width * .74, -.48, z)) for z, width in stations]
    rails = [hull.verts.new((side * width, .30 + .09 * max(0, z - 1.4), z))
             for z, width in stations]
    for index in range(len(stations) - 1):
        hull.faces.new((chines[index], chines[index + 1], rails[index + 1], rails[index]))
    if side == -1:
        port_chines, port_rails = chines, rails
for index in range(len(stations) - 1):
    hull.faces.new((port_chines[index], chines[index], chines[index + 1], port_chines[index + 1]))
for index in (0, -1):
    hull.faces.new((port_chines[index], chines[index], rails[index], port_rails[index]))
bmesh.ops.recalc_face_normals(hull, faces=list(hull.faces))
obj('Service launch hull', hull, hull_paint, parent=service_launch, ink=0)
for side in (-1, 1):
    points = [(side * width, .30 + .09 * max(0, z - 1.4), z) for z, width in stations]
    for start, end in zip(points, points[1:]):
        rod(service_launch, 'Rubber gunwale', start, end, .033, fender_rubber)
        low_start = (start[0] * .955, start[1] - .092, start[2])
        low_end = (end[0] * .955, end[1] - .092, end[2])
        rod(service_launch, 'Faded ivory hull pinstripe', low_start, low_end, .008, cabin_paint, segments=8)
    for z in (-1.68, -.85, -.06, .94, 1.50):
        round_prop(service_launch, 'Gunwale fastener', (side * (.614 if z < 1.5 else .588), .310, z),
                   .013, .013, .006, steel_fit, segments=8)
deck_mesh = bmesh.new()
deck_ring = [(-width * .87, 0, z) for z, width in stations]
deck_ring.extend((width * .87, 0, z) for z, width in reversed(stations))
deck_mesh.faces.new([deck_mesh.verts.new(point) for point in deck_ring])
obj('Passenger deck', deck_mesh, deck_paint, parent=service_launch, ink=0)
solid(service_launch, 'Bow deck', (0, .21, 1.75), (.65, .08, .63), cabin_paint)
for z in (-1.95, -1.26, -.60, .08):
    solid(service_launch, 'Passenger bench pedestal', (0, .18, z),
          (.12, .36, .23), hull_paint)
    solid(service_launch, 'Two-seat bench', (0, .375, z), (.92, .074, .31), cabin_paint)
solid(service_launch, 'Helm console', (.21, .45, 1.09), (.45, .90, .54), cabin_paint)
solid(service_launch, 'Helm windscreen', (.21, 1.03, 1.27),
      (.47, .34, .023), windscreen, turn=(.18, 0, 0))
for x in (-.023, .441):
    rod(service_launch, 'Stainless windshield trim', (x, .86, 1.30), (x, 1.20, 1.24), .011, steel_fit)
rod(service_launch, 'Windshield top edge', (-.023, 1.20, 1.24), (.441, 1.20, 1.24), .011, steel_fit)
solid(service_launch, 'Instrument panel', (.21, .885, .97), (.35, .032, .19), fender_rubber, bevel=.013)
for x in (.125, .208, .294):
    round_prop(service_launch, 'Recessed instrument bezel', (x, .902, .97), .036, .036, .008, steel_fit)
    round_prop(service_launch, 'Dial glazing', (x, .909, .97), .028, .028, .006, window_glass)
solid(service_launch, 'Outboard shroud', (0, .16, -2.60),
      (.42, .40, .30), fender_rubber, bevel=.045)
round_prop(service_launch, 'Cabin light', (.21, 1.21, 1.31), .036, .036, .046,
           mat_emit('#ffd28a', 2.1))

carry_on = grp('Coral suitcase with extended handle', (.77, 0, .52), parent=dock)
solid(carry_on, 'Moulded luggage', (0, .228, 0), (.302, .375, .155), case_shell, bevel=.032)
for x in (-.105, .105):
    round_prop(carry_on, 'Suitcase wheel', (x, .041, .037), .041, .041, .036,
               fender_rubber, turn=(0, 0, math.pi / 2))
for x in (-.052, .052):
    rod(carry_on, 'Telescoping handle rail', (x, .393, -.052), (x, .610, -.052), .008, deck_paint)
rod(carry_on, 'Shared handle grip', (-.057, .614, -.052), (.057, .614, -.052), .015, fender_rubber)
suitcase_grip = Vector((0, .614, -.052))
suitcase_shore_arm = stick_arm(dock, 'Guest carries the shore side of the handle')
suitcase_boat_arm = stick_arm(dock, 'Technician receives the handle')
for arm_root, _, _ in (suitcase_shore_arm, suitcase_boat_arm):
    arm_root.location.y = -5

# Sections have parent-local pivots for the wave's lag from the hand to the free end.
signal_mat = grp('Signal mat at grip edge', (-.42, .04, 1.06), parent=dock)
mat_sections = []
for index in range(12):
    parent = mat_sections[-1] if mat_sections else signal_mat
    hinge = grp('Mat bend section', (0, 0, .127 if index else 0), parent=parent)
    solid(hinge, 'Foam mat section', (0, 0, .0635), (.52, .012, .127), mat_foam, bevel=.002)
    for x in (-.258, .258):
        solid(hinge, 'Mat binding', (x, 0, .0635), (.005, .014, .127), mat_trim, bevel=.001)
    mat_sections.append(hinge)

dock_sun = light(dock, 'Bay daylight', 'SUN', (-7, 13, 7), 2.45, (1, .83, .69), size=.10,
                 aim=(0, 0, 0))
light(dock, 'Water bounce', 'AREA', (2.9, 2.5, 4.2), 225, (.57, .79, 1),
      size=4.2, aim=(.8, .3, .2), shadow=False)
MOVING_OBJECTS.extend((service_launch, carry_on, suitcase_shore_arm[0], suitcase_boat_arm[0], signal_mat))

wave_arm = stick_arm(dock, 'Guest waves the mat')
waterline = -.451
wake = grp('Launch wake', (0, waterline, 0), parent=dock)
foam = matte('Pale foam and reflected sky', '#9eada2', .71)
wake_color = mat_fade('#a6beb1')
foam_nodes, foam_links = wake_color.node_tree.nodes, wake_color.node_tree.links
foam_shader = foam_nodes.get('Principled BSDF')
foam_uv = foam_nodes.new('ShaderNodeTexCoord')
foam_noise = foam_nodes.new('ShaderNodeTexNoise')
foam_noise.inputs['Scale'].default_value = 13
foam_noise.inputs['Detail'].default_value = 3.8
foam_links.new(foam_uv.outputs['Generated'], foam_noise.inputs['Vector'])
foam_range = foam_nodes.new('ShaderNodeMapRange')
foam_range.inputs['From Min'].default_value = .40
foam_range.inputs['From Max'].default_value = .72
foam_range.inputs['To Max'].default_value = .57
foam_links.new(foam_noise.outputs['Fac'], foam_range.inputs['Value'])
foam_links.new(foam_range.outputs['Result'], foam_shader.inputs['Alpha'])
foam_rng = random.Random(1128)
foam_mesh = bmesh.new()
for side in (-1, 1):
    for row in range(41):
        distance = row / 40
        z = -.15 - 3.0 * distance
        x = side * (.18 + distance * .77)
        for _ in range(3):
            xx = x + foam_rng.uniform(-.11, .11) * (.4 + distance)
            zz = z + foam_rng.uniform(-.08, .08)
            radius = foam_rng.uniform(.013, .041) * (1.25 - .65 * distance)
            verts = [foam_mesh.verts.new((xx + math.cos(i * math.tau / 6) * radius, .003,
                                          zz - math.sin(i * math.tau / 6) * radius * 2.7)) for i in range(6)]
            foam_mesh.faces.new(verts)
obj('Broken streaks in the wake', foam_mesh, wake_color, parent=wake, ink=0, shadow=False)
engine_cowl = next(item for item in service_launch.children if item.name == 'Outboard shroud')
solid(engine_cowl, 'Reflective stripe on engine', (0, .054, -.151), (.31, .028, .003), deck_paint, bevel=.001)
engine_ripple = grp('Ripple from the stalled outboard', (1.90, waterline + .006, -2.83), parent=dock)
for radius in (.22, .34, .52):
    obj('Ring of disturbed water', g_ring(radius - .006, radius, 38), foam,
        rot=(-math.pi / 2, 0, 0), parent=engine_ripple, ink=0)
wheel = obj('Helm steering wheel', g_torus(.104, .011, 26, 8), fender_rubber,
            (.13, .86, .829), (.59, 0, 0), service_launch, ink=0)
boat_key = grp('Ignition key', (.36, .70, .816), parent=service_launch)
key_metal = matte('Ignition steel', '#8d9999', .34, .58)
round_prop(service_launch, 'Ignition bezel', (.36, .70, .815), .053, .053, .018,
           key_metal, turn=(math.pi / 2, 0, 0))
rod(boat_key, 'Key blade', (0, 0, -.002), (0, 0, -.074), .010, key_metal)
solid(boat_key, 'Key bow', (0, 0, -.079), (.073, .051, .016), fender_rubber, bevel=.012)
ignition_arm = stick_arm(dock, 'Deckhand turns the ignition key')
cabin_red = painted_surface('Red oxide cabin cladding', 'siding', scale=1.42, bump=.28,
                            tint=('#8b402c', .68))
roof_slate = surface('Aged galvanized roof', '#2d3637', '#4d5557', grain=(14, 1.2, 8),
                     scale=4, bump=.085, rough=.47, metal=.45)
eroded_rock(dock, 'Granite apron below cabin', (-2.66, -.27, -6.34), (2.55, .50, 2.19), granite, 28)
shore_cabin = grp('Far cabin', (-2.65, 0, -6.04), parent=dock)
solid(shore_cabin, 'Red cabin', (0, 1.10, 0), (2.38, 2.20, 1.9), cabin_red)
for side in (-1, 1):
    solid(shore_cabin, 'Pitched roof', (side * .62, 2.24, 0), (1.52, .12, 2.18), roof_slate,
          turn=(0, 0, -side * .28))
    roof_face = grp('Steel roof seam frame', (side * .62, 2.24, 0),
                    rot=(0, 0, -side * .28), parent=shore_cabin)
    for z in (-.91, -.60, -.29, .02, .33, .64, .95):
        solid(roof_face, 'Standing steel roof seam', (0, .069, z), (1.49, .026, .027), roof_slate, bevel=.003)
    solid(shore_cabin, 'Weathered corner trim', (side * 1.16, 1.05, .967),
          (.11, 2.10, .062), cabin_paint, bevel=.007)
solid(shore_cabin, 'Cabin front door', (0, .77, .968), (.57, 1.54, .035), dock_end)
for x in (-.329, .329):
    solid(shore_cabin, 'Painted door jamb', (x, .83, .985), (.077, 1.66, .055), cabin_paint, bevel=.004)
solid(shore_cabin, 'Door lintel', (0, 1.64, .985), (.73, .076, .053), cabin_paint, bevel=.004)
round_prop(shore_cabin, 'Door handle', (.19, .79, 1.001), .023, .023, .022, steel_fit,
           turn=(math.pi / 2, 0, 0))
for x in (-.72, .72):
    solid(shore_cabin, 'Dark glass with warm interior', (x, 1.26, .961),
          (.43, .57, .028), mat_toon('#65726e', .30, .32, '#e2a55b', .19))
    for offset in (-.215, 0, .215):
        solid(shore_cabin, 'Facade window muntin', (x + offset, 1.26, .984),
              (.032, .60, .037), cabin_paint, bevel=.003)
    for offset in (-.289, .035, .289):
        solid(shore_cabin, 'Window horizontal sash', (x, 1.26 + offset, .988),
              (.48, .036, .042), cabin_paint, bevel=.003)
    solid(shore_cabin, 'Sill flashing', (x, .942, 1.002), (.54, .037, .121), roof_slate, bevel=.003)

gate = grp('Jetty entrance gate', (-1.06, 0, -2.16), parent=dock)
round_prop(gate, 'Hinge post', (0, .61, 0), .073, .08, 1.22, dock_end)
gate_leaf = grp('Hinged gate leaf', (0, 0, 0), parent=gate)
for x in (.16, .34, .52, .70, .88):
    solid(gate_leaf, 'Gate slat', (x, .56, 0), (.076, .94, .061), dock_timber, bevel=.006)
for y in (.34, .79):
    solid(gate_leaf, 'Gate rail', (.50, y, .038), (1.00, .068, .065), dock_end)
solid(gate_leaf, 'Gate catch', (.97, .79, .079), (.092, .069, .046), fender_rubber, bevel=.007)
sign_board = grp('Turning reception sign', (-.68, 0, -1.27), parent=dock)
solid(sign_board, 'Sandstone sign footing', (0, .07, 0), (.47, .14, .36), granite)
sign_face = grp('Rotating sign', (0, .14, 0), parent=sign_board)
solid(sign_face, 'Sign post', (0, .45, 0), (.10, .9, .10), dock_end)
solid(sign_face, 'Teal enamel plaque', (0, .86, .071), (.74, .33, .053), hull_paint)
typography(sign_face, 'Entrance rule', 'WOMEN ONLY', (0, .86, .104), .65, .106, cabin_paint, font='C:/Windows/Fonts/arialbd.ttf')
buoy = grp('Mooring buoy', (2.9, -.39, -1.77), parent=dock)
ellipsoid(buoy, 'Orange buoy float', (0, 0, 0), (.16, .138, .16), case_shell)
round_prop(buoy, 'Buoy cap', (0, .142, 0), .033, .05, .030, cabin_paint)
MOVING_OBJECTS.extend((wave_arm[0], wake, engine_cowl, engine_ripple, wheel, boat_key,
                       ignition_arm[0], gate_leaf, sign_face, buoy))

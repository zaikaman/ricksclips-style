"""Card art, deformable paper, and the dealer's thumb-and-finger grip."""
from math import asin, cos, pi, radians, sin


CARD_LAY = FELT_Y + CARD_THICKNESS / 2 + .00013
FEED_TOP = FELT_Y + SHOE_TONGUE_TOP + CARD_THICKNESS / 2 + .00010
STRIP_STEPS = 32
ARM_RIGS = {}
CARD_RANKS = ('eight', 'four', 'king')
CARD_PORTRAIT_ANGLE = pi/2


def printed_material(key):
    name = 'Original card printing: ' + key
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    material = bpy.data.materials.new(name)
    material.use_nodes = True
    shader = material.node_tree.nodes.get('Principled BSDF')
    shader.inputs['Roughness'].default_value = .61
    image = material.node_tree.nodes.new('ShaderNodeTexImage')
    image.image = bpy.data.images.load(str(CARD_ART / (key + '.png')), check_existing=True)
    image.extension = 'EXTEND'
    material.node_tree.links.new(image.outputs['Color'], shader.inputs['Base Color'])
    return material


def paper_card(parent, rank):
    # Four corners per strip row. The two paper faces keep independent print UVs.
    row_count = STRIP_STEPS + 1
    vertices = [(x, level, z) for z in range(row_count) for level in (-1, 1)
                for x in (-1, 1)]
    polygons, labels = [], []
    for row in range(STRIP_STEPS):
        a, b = 4*row, 4*(row+1)
        polygons.extend(((a+2,b+2,b+3,a+3), (a,a+1,b+1,b),
                         (a,b,b+2,a+2), (a+1,a+3,b+3,b+1)))
        labels.extend((0,1,2,2))
    end = 4*STRIP_STEPS
    polygons.extend(((0,2,3,1), (end,end+1,end+3,end+2)))
    labels.extend((2,2))
    mesh = bpy.data.meshes.new('Flexible playing card')
    mesh.from_pydata(vertices, [], polygons)
    mesh.update()
    for material in (printed_material('back'), printed_material(rank), ivory):
        mesh.materials.append(material)
    uv = mesh.uv_layers.new(name='Card print')
    for polygon, material_index in zip(mesh.polygons, labels):
        polygon.material_index = material_index
        for loop_index in polygon.loop_indices:
            index = mesh.loops[loop_index].vertex_index
            u = (index % 2) if material_index == 0 else 1-(index % 2)
            uv.data[loop_index].uv = (u, (index//4)/STRIP_STEPS)
    card = bpy.data.objects.new('Printed playing card', mesh)
    S.collection.objects.link(card)
    card.parent = parent
    return card


def write_paper(card, samples):
    for row, (center, lateral, normal) in enumerate(samples):
        inset = .0018 if row in (0, STRIP_STEPS) else 0
        half_span = CARD_LONG_EDGE/2 - inset
        for side in (-1,1):
            for edge in (-1,1):
                index = row*4+(side+1)+(edge+1)//2
                card.data.vertices[index].co = (
                    center + edge*half_span*lateral + side*CARD_THICKNESS/2*normal)
    card.data.update()


def laid_card(card, x, z, face_up=True, angle=0, lift=0):
    lateral = Vector((cos(angle),0,-sin(angle)))
    length = Vector((sin(angle),0,cos(angle)))
    normal = Vector((0,1,0))
    if face_up:
        normal = -normal
        lateral = -lateral
    base = Vector((x,CARD_LAY+lift,z))
    write_paper(card, ((base+(i/STRIP_STEPS-.5)*CARD_SHORT_EDGE*length, lateral, normal)
                        for i in range(STRIP_STEPS+1)))


def feed_position(distance):
    """Arc-length parametrization of the curve from the stack to the flat tongue."""
    bend_radius = .024
    max_turn = pi/2-SHOE_CARD_TILT
    bend_start = -bend_radius*max_turn
    if distance >= 0:
        return (FEED_TOP, SHOE_Z+distance, 0)
    theta = max(-max_turn, distance/bend_radius)
    tangent_shift = min(0, distance-bend_start)
    return (FEED_TOP+bend_radius*(1-cos(theta))+tangent_shift*sin(theta),
            SHOE_Z+bend_radius*sin(theta)+tangent_shift*cos(theta), theta)


def shoe_pose(progress):
    """Return card samples, grip location, and roll for a normalized draw."""
    opening = .013
    nose_clear = CARD_SHORT_EDGE + .0325
    slide = gradual((progress-DEAL_PHASES['touch'])/(DEAL_PHASES['clear']-DEAL_PHASES['touch']))
    leading = lerp_value(opening,nose_clear,slide)
    if progress < DEAL_PHASES['clear']:
        axis = Vector((1,0,0))
        rows = []
        for row in range(STRIP_STEPS+1):
            y,z,theta = feed_position(leading-(1-row/STRIP_STEPS)*CARD_SHORT_EDGE)
            rows.append((Vector((SHOE_X,y,z)),axis,Vector((0,cos(theta),-sin(theta)))))
        center, axis, normal = rows[-1]
        return rows, center+axis*(CARD_LONG_EDGE/2-.0006), axis, normal

    carry = gradual((progress-DEAL_PHASES['clear'])/(.85-DEAL_PHASES['clear']))
    lifted = .009*sin(pi*carry)
    air_gap = lerp_value(FEED_TOP-CARD_LAY,.014,carry)
    if progress>=.85:
        drop = clamp01((progress-.85)/(DEAL_PHASES['land']-.85))
        air_gap = .014*(1-drop*drop)
    spin = pi*gradual((progress-.59)/(.85-.59))
    axis = Vector((cos(spin),sin(spin),0))
    normal = Vector((-sin(spin),cos(spin),0))
    # The shoe feeds along the long edge. Turn the cleared card on its way
    # to the felt so its short edge faces the player at the landing.
    heading = CARD_PORTRAIT_ANGLE * gradual((progress-.62)/(.85-.62))
    yaw = Matrix.Rotation(heading,3,'Y')
    axis = yaw @ axis
    normal = yaw @ normal
    length = yaw @ Vector((0,0,1))
    center_x = lerp_value(SHOE_X,-.022,carry)
    center_z = lerp_value(SHOE_Z+nose_clear-CARD_SHORT_EDGE/2,.642,carry)
    # Corner support keeps the entire paper above felt throughout the turn.
    center_y = CARD_LAY+air_gap+lifted+abs(axis.y)*CARD_LONG_EDGE/2
    base = Vector((center_x,center_y,center_z))
    rows = [(base+length*((i/STRIP_STEPS-.5)*CARD_SHORT_EDGE),axis,normal)
            for i in range(STRIP_STEPS+1)]
    return rows, rows[-1][0]+axis*(CARD_LONG_EDGE/2-.0006), axis, normal


def make_dealer_hand(parent):
    hand = grp('Dealer’s drawing hand', parent=parent)
    tone = matte('Drawn dealer hands', '#372c2e', .75)
    cuff = surface('Wine dealer sleeve', '#33202e', '#6d4455', rough=.72, bump=.11)
    ellipsoid(hand,'Index pad',(-.0001,.0049,-.006),(.006,.0047,.012),tone)
    ellipsoid(hand,'Thumb pad',(.0031,-.0032,-.004),(.0044,.0030,.0075),tone)
    ellipsoid(hand,'Curved middle finger',(.0100,.0055,-.008),(.0042,.0045,.0105),tone)
    ellipsoid(hand,'Curved ring finger',(.0163,.0071,-.006),(.0042,.0047,.0090),tone)
    ellipsoid(hand,'Palm',(.021,.010,.004),(.021,.010,.014),tone,
              turn=(0,-.51,0))
    ellipsoid(hand,'Wrist',(.039,.016,.010),(.022,.013,.013),tone,
              turn=(0,-.41,0))
    cuff_end = Vector((.046,.018,.012))
    sleeve = bpy.data.curves.new('Continuous sleeve','CURVE')
    sleeve.dimensions = '3D'
    sleeve.bevel_depth = .018
    sleeve.bevel_resolution = 4
    sleeve.use_fill_caps = True
    spline = sleeve.splines.new('BEZIER')
    spline.bezier_points.add(2)
    for point in spline.bezier_points:
        point.handle_left_type = point.handle_right_type = 'AUTO'
    arm = bpy.data.objects.new('Sleeve from offscreen performer',sleeve)
    S.collection.objects.link(arm)
    arm.parent = hand
    sleeve.materials.append(cuff)
    collar = round_prop(hand,'Shirt cuff',cuff_end,.021,.019,.017,ivory,segments=24)
    ARM_RIGS[hand] = (spline,collar,cuff_end)
    return hand


def place_dealer_hand(hand, grip, axis, normal, progress):
    start = 1-gradual((progress-DEAL_PHASES['approach'])/
                     (DEAL_PHASES['touch']-DEAL_PHASES['approach']))
    withdrawal = gradual((progress-.84)/.08)
    clear_frame = gradual((progress-.89)/.095)
    hand.location = (grip + Vector((.072*start+.095*withdrawal,
                                   .046*start+.058*withdrawal+.184*clear_frame,
                                   .035*withdrawal-.146*clear_frame))
                     + axis*(.10*withdrawal))
    direction = axis.cross(normal).normalized()
    hand.rotation_euler = Matrix((axis,normal,direction)).transposed().to_euler()
    trail_sleeve(hand,(.410,1.12,.311),(.060,.051,-.122))


def trail_sleeve(hand, shoulder, elbow_offset):
    spline,collar,wrist = ARM_RIGS[hand]
    matrix = hand.rotation_euler.to_matrix()
    inverse = matrix.transposed()
    bend = wrist+inverse @ Vector(elbow_offset)
    outside = inverse @ (Vector(shoulder)-hand.location)
    for point,position in zip(spline.bezier_points,(wrist,bend,outside)):
        point.co = position
    collar.rotation_mode = 'QUATERNION'
    collar.rotation_quaternion = (bend-wrist).to_track_quat('Y','Z')


def show_set_object(item, show):
    hide_group(item, show)


deal_card = paper_card(casino, 'eight')
deal_hand = make_dealer_hand(casino)
mask = old_lead.parent
# The reference shoe's leading card is replaced with flexible stock for the draw.
for card_piece in list(old_lead.children_recursive):
    bpy.data.objects.remove(card_piece, do_unlink=True)
bpy.data.objects.remove(old_lead, do_unlink=True)
MOVING_OBJECTS.extend((deal_card,deal_hand))

# Keep the next card's patterned back visible through the outlet as the lead
# card clears. Its print sits on the front face of the existing paper stock.
visible_stock = max((item for item in mask.children if item.name.startswith('Supported card edge')),
                    key=lambda item: item.location.z)
rigid_back = paper_card(mask,'eight')
local_x,local_y,local_z = visible_stock.location
print_plane = local_z+CARD_THICKNESS+.00002
write_paper(rigid_back, ((Vector((local_x,local_y+(.5-i/STRIP_STEPS)*CARD_SHORT_EDGE,print_plane)),
                          Vector((1,0,0)),Vector((0,0,1))) for i in range(STRIP_STEPS+1)))
MOVING_OBJECTS.append(rigid_back)

table_cards = [paper_card(casino, rank) for rank in CARD_RANKS]
MOVING_OBJECTS.extend(table_cards)


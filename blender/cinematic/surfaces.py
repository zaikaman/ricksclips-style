# Composed after a_lib.py and b_props.py. Coordinates are in the kit's Y-up space.
from pathlib import Path

_surface_cache = {}


def surface(name, dark, light, *, grain=(4, 4, 4), scale=3.2, bump=.10,
            rough=.64, metal=0., detail=3., object_space=False):
    """A world-scale material. Stretch grain along an axis for timber or cotton."""
    if name in _surface_cache:
        return _surface_cache[name]
    m = bpy.data.materials.new(name)
    m.diffuse_color = hexc(light)
    m.use_nodes = True
    n, links = m.node_tree.nodes, m.node_tree.links
    bsdf = n.get('Principled BSDF')
    bsdf.inputs['Roughness'].default_value = rough
    bsdf.inputs['Metallic'].default_value = metal
    tc = n.new('ShaderNodeTexCoord')
    axis = n.new('ShaderNodeVectorMath')
    axis.operation = 'MULTIPLY'
    axis.inputs[1].default_value = grain
    if object_space:
        links.new(tc.outputs['Object'], axis.inputs[0])
    else:
        position = n.new('ShaderNodeNewGeometry')
        links.new(position.outputs['Position'], axis.inputs[0])
    noise = n.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = scale
    noise.inputs['Detail'].default_value = detail
    noise.inputs['Roughness'].default_value = .70
    links.new(axis.outputs[0], noise.inputs['Vector'])
    ramp = n.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].position = .23
    ramp.color_ramp.elements[0].color = hexc(dark)
    ramp.color_ramp.elements[1].position = .78
    ramp.color_ramp.elements[1].color = hexc(light)
    links.new(noise.outputs['Fac'], ramp.inputs[0])
    links.new(ramp.outputs[0], bsdf.inputs['Base Color'])
    if bump:
        height = n.new('ShaderNodeBump')
        height.inputs['Strength'].default_value = bump
        height.inputs['Distance'].default_value = .043
        links.new(noise.outputs['Fac'], height.inputs['Height'])
        links.new(height.outputs['Normal'], bsdf.inputs['Normal'])
    _surface_cache[name] = m
    return m


def masonry(name, brick1, brick2, mortar, width=.25, height=.078, rough=.79, *, across="X"):
    """Staggered masonry with meter-scaled mortar, chipped edges and fine aggregate."""
    if name in _surface_cache:
        return _surface_cache[name]
    m = bpy.data.materials.new(name)
    m.diffuse_color = hexc(brick1)
    m.use_nodes = True
    n, links = m.node_tree.nodes, m.node_tree.links
    bsdf = n.get('Principled BSDF')
    bsdf.inputs['Roughness'].default_value = rough
    coord = n.new('ShaderNodeNewGeometry')
    split = n.new('ShaderNodeSeparateXYZ')
    vector = n.new('ShaderNodeCombineXYZ')
    links.new(coord.outputs['Position'], split.inputs[0])
    # Blender world Z is vertical, so route it through the brick texture's Y.
    if across not in {"X", "Y"}:
        raise ValueError("Masonry horizontal axis must be X or Y")
    links.new(split.outputs[across], vector.inputs['X'])
    links.new(split.outputs['Z'], vector.inputs['Y'])
    links.new(split.outputs['Y' if across == 'X' else 'X'], vector.inputs['Z'])
    tex = n.new('ShaderNodeTexBrick')
    tex.inputs['Scale'].default_value = 1
    tex.inputs['Brick Width'].default_value = width
    tex.inputs['Row Height'].default_value = height
    tex.inputs['Mortar Size'].default_value = min(width, height) * .062
    tex.inputs['Mortar Smooth'].default_value = .009
    for label, color in [('Color1', brick1), ('Color2', brick2), ('Mortar', mortar)]:
        tex.inputs[label].default_value = hexc(color)
    links.new(vector.outputs[0], tex.inputs['Vector'])
    sand = n.new('ShaderNodeTexNoise')
    sand.inputs['Scale'].default_value = 64
    sand.inputs['Detail'].default_value = 2
    links.new(coord.outputs['Position'], sand.inputs['Vector'])
    mix = n.new('ShaderNodeMixRGB')
    mix.blend_type = 'MULTIPLY'
    mix.inputs[0].default_value = .32
    links.new(tex.outputs['Color'], mix.inputs[1])
    links.new(sand.outputs['Fac'], mix.inputs[2])
    links.new(mix.outputs[0], bsdf.inputs['Base Color'])
    grain = n.new('ShaderNodeBump')
    grain.inputs['Strength'].default_value = .23
    grain.inputs['Distance'].default_value = .021
    links.new(sand.outputs['Fac'], grain.inputs['Height'])
    relief = n.new('ShaderNodeBump')
    relief.invert = True
    relief.inputs['Strength'].default_value = .44
    relief.inputs['Distance'].default_value = .026
    links.new(grain.outputs['Normal'], relief.inputs['Normal'])
    links.new(tex.outputs['Fac'], relief.inputs['Height'])
    links.new(relief.outputs['Normal'], bsdf.inputs['Normal'])
    _surface_cache[name] = m
    return m


def matte(name, color, rough=.58, metal=0., coat=0.):
    if name in _surface_cache:
        return _surface_cache[name]
    m = bpy.data.materials.new(name)
    m.diffuse_color = hexc(color)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get('Principled BSDF')
    for key, value in [('Base Color', hexc(color)), ('Roughness', rough),
                       ('Metallic', metal), ('Coat Weight', coat)]:
        bsdf.inputs[key].default_value = value
    _surface_cache[name] = m
    return m


def photo_surface(name, prefix, *, scale=1., turn=0., tint=None, bump=.22, relief=.025):
    """Project local diffuse, roughness and height maps at a consistent set scale."""
    prefix = Path(prefix).resolve()
    key = ('photo_surface', name, prefix, scale, turn, tint, bump, relief)
    if key in _surface_cache:
        return _surface_cache[key]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nodes, links = m.node_tree.nodes, m.node_tree.links
    shader = nodes.get('Principled BSDF')
    coordinates = nodes.new('ShaderNodeTexCoord')
    coordinates.object = ROOT
    mapping = nodes.new('ShaderNodeMapping')
    mapping.inputs['Scale'].default_value = (scale,) * 3
    mapping.inputs['Rotation'].default_value[1] = turn  # The stage uses Y as vertical.
    links.new(coordinates.outputs['Object'], mapping.inputs['Vector'])

    def texture(suffix, *, data=False):
        node = nodes.new('ShaderNodeTexImage')
        path = prefix.with_name(f'{prefix.name}-{suffix}.jpg')
        node.image = bpy.data.images.load(str(path), check_existing=True)
        if data:
            node.image.colorspace_settings.name = 'Non-Color'
        node.projection = 'BOX'
        node.projection_blend = .18
        links.new(mapping.outputs['Vector'], node.inputs['Vector'])
        return node.outputs['Color']

    color = texture('diffuse')
    if tint:
        color_mix = nodes.new('ShaderNodeMixRGB')
        color_mix.inputs[0].default_value = tint[1]
        color_mix.inputs[2].default_value = hexc(tint[0])
        links.new(color, color_mix.inputs[1])
        color = color_mix.outputs[0]
    links.new(color, shader.inputs['Base Color'])
    links.new(texture('rough', data=True), shader.inputs['Roughness'])
    grain = nodes.new('ShaderNodeBump')
    grain.inputs['Strength'].default_value = bump
    grain.inputs['Distance'].default_value = relief
    links.new(texture('displacement', data=True), grain.inputs['Height'])
    links.new(grain.outputs['Normal'], shader.inputs['Normal'])
    _surface_cache[key] = m
    return m


def solid(parent, name, loc, size, mat, *, bevel=.016, turn=(0, 0, 0), ink=0.):
    key = ('solid', size, mat.name, bevel, ink)
    bm = None if key in MESHES else g_rbox(*size, r=bevel, seg=2) if bevel else g_box(*size)
    return obj(name, bm, mat, loc, turn, parent, ink=ink, share=key)


def round_prop(parent, name, loc, top, bottom, height, mat, *, turn=(0, 0, 0), segments=24, ink=0.):
    key = ('cylinder', top, bottom, height, mat.name, segments, ink)
    bm = None if key in MESHES else g_cyl(top, bottom, height, segments)
    return obj(name, bm, mat, loc, turn, parent, ink=ink, share=key)


def ellipsoid(parent, name, loc, radii, mat, *, turn=(0, 0, 0), resolution=(12, 8), ink=0.):
    key = ('ellipsoid', mat.name, resolution, ink)
    bm = None if key in MESHES else g_sphere(1, *resolution)
    o = obj(name, bm, mat, loc, turn, parent, ink=ink, share=key, smooth=True)
    o.scale = radii
    return o


def rod(parent, name, start, end, radius, mat, segments=10):
    a, b = Vector(start), Vector(end)
    direction = b - a
    mesh = round_prop(parent, name, (a + b) * .5, radius, radius, direction.length, mat, segments=segments)
    mesh.rotation_mode = 'QUATERNION'
    mesh.rotation_quaternion = direction.to_track_quat('Y', 'Z')
    return mesh


def stick_arm(parent, name):
    """Build the Five More Years ink limb and hand for a detached pose-card shoulder."""
    root = grp(name, parent=parent)
    stroke = bpy.data.curves.new(name, 'CURVE')
    stroke.dimensions = '3D'
    stroke.bevel_depth = .019
    stroke.bevel_resolution = 3
    stroke.use_fill_caps = True
    points = stroke.splines.new('POLY').points
    points.add(12)
    for index, point in enumerate(points):
        point.co = (0, index / 12, 0, 1)
        point.radius = 1 - .1 * index / 12
    stroke.materials.append(mat_emit('#2e211d', .98))
    arm = bpy.data.objects.new(name + ' stroke', stroke)
    S.collection.objects.link(arm)
    arm.parent = root
    hand = ellipsoid(root, name + ' hand', (0, 0, 0), (.035, .028, .035),
                     mat_emit('#2b1f1c', .98))
    return root, points, hand


def pose_stick_arm(rig, shoulder, palm, elbow_offset):
    """Bend the line through depth while preserving shoulder and palm contact."""
    _, points, hand = rig
    control = shoulder.lerp(palm, .48) + 2 * Vector(elbow_offset)
    for index, point in enumerate(points):
        amount = index / (len(points) - 1)
        position = shoulder.lerp(control, amount).lerp(control.lerp(palm, amount), amount)
        point.co = (*position, 1)
    hand.location = palm



def typography(parent, name, value, loc, max_width, size, mat, *, font=None,
               align='CENTER', turn=(0, 0, 0), extrusion=0.):
    curve = bpy.data.curves.new(name, 'FONT')
    curve.body = value
    curve.align_x = align
    curve.align_y = 'CENTER'
    curve.size = size
    curve.extrude = extrusion
    curve.resolution_u = 6
    if font and Path(font).is_file():
        curve.font = bpy.data.fonts.load(str(font), check_existing=True)
    curve.materials.append(mat)
    text = bpy.data.objects.new(name, curve)
    S.collection.objects.link(text)
    text.parent = parent
    text.location = loc
    text.rotation_euler = turn
    bpy.context.view_layer.update()
    if text.dimensions.x > max_width > 0:
        text.scale *= max_width / text.dimensions.x
    return text


def light(parent, name, kind, loc, power, tint, *, size=.5, aim=None, shadow=True):
    data = bpy.data.lights.new(name, kind)
    data.energy = power
    data.color = tint
    data.use_shadow = shadow
    if kind == 'AREA':
        data.shape = 'DISK'
        data.size = size
    elif kind == 'SUN':
        data.angle = size
    else:
        data.shadow_soft_size = size
    o = bpy.data.objects.new(name, data)
    S.collection.objects.link(o)
    o.parent = parent
    o.location = loc
    if aim is not None:
        o.rotation_mode = 'QUATERNION'
        o.rotation_quaternion = (Vector(aim) - Vector(loc)).to_track_quat('-Z', 'Y')
    return o


def practical_lantern(parent, loc, *, tint='#ffbb72', power=54, scale=1.):
    """A visible warm source with a nearby local light. Add fill from the set separately."""
    fixture = grp('Practical lantern', loc, parent=parent)
    iron = matte('Lantern cast iron', '#272c2d', .38, .46)
    glass = mat_emit(tint, 5.)
    round_prop(fixture, 'Lantern bottom', (0,-.111,0), .084, .074, .023, iron, ink=.0012)
    round_prop(fixture, 'Lantern glass', (0,-.016,0), .062, .069, .175, glass)
    round_prop(fixture, 'Lantern cap', (0,.087,0), .056, .092, .047, iron, ink=.0012)
    for x,z in ((-.068,-.035),(.068,-.035),(-.068,.035),(.068,.035)):
        rod(fixture, 'Lantern cage', (x,-.105,z), (x,.072,z), .006, iron)
    fixture.scale = (scale,)*3
    # Keep the light under the housing so it throws actual shadows across the set.
    light(fixture, 'Lantern pool', 'POINT', (0,-.20,.07), power, hexc(tint)[:3], size=.10*scale)
    return fixture


def practical_glow(*, threshold=2., strength=.18, size=.27):
    """Add a restrained halo to emissive practicals in the scene's linear image."""
    tree = bpy.data.node_groups.new('Practical glow', 'CompositorNodeTree')
    S.compositing_node_group = tree
    tree.interface.new_socket(name='Image', in_out='OUTPUT', socket_type='NodeSocketColor')
    image = tree.nodes.new('CompositorNodeRLayers')
    glare = tree.nodes.new('CompositorNodeGlare')
    glare.inputs['Type'].default_value = 'Fog Glow'
    for name,value in (('Threshold',threshold),('Strength',strength),('Size',size)):
        glare.inputs[name].default_value = value
    output = tree.nodes.new('NodeGroupOutput')
    tree.links.new(image.outputs['Image'],glare.inputs['Image'])
    tree.links.new(glare.outputs['Image'],output.inputs['Image'])


def soft_contact(name='Character contact shadow', opacity=.42):
    """A soft foot-area decal supplements the card's projected shadow."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    m.surface_render_method = 'DITHERED'
    n, links = m.node_tree.nodes, m.node_tree.links
    n.clear()
    uv = n.new('ShaderNodeTexCoord')
    center = n.new('ShaderNodeVectorMath')
    center.operation = 'DISTANCE'
    center.inputs[1].default_value = (.5, .5, 0)
    links.new(uv.outputs['UV'], center.inputs[0])
    ramp = n.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].position = .04
    ramp.color_ramp.elements[0].color = (opacity, opacity, opacity, 1)
    ramp.color_ramp.elements[1].position = .49
    ramp.color_ramp.elements[1].color = (0, 0, 0, 1)
    ramp.color_ramp.interpolation = 'EASE'
    links.new(center.outputs['Value'], ramp.inputs[0])
    mix = n.new('ShaderNodeMixShader')
    links.new(ramp.outputs[0], mix.inputs[0])
    links.new(n.new('ShaderNodeBsdfTransparent').outputs[0], mix.inputs[1])
    dark = n.new('ShaderNodeEmission')
    dark.inputs[0].default_value = (.008, .006, .004, 1)
    links.new(dark.outputs[0], mix.inputs[2])
    links.new(mix.outputs[0], n.new('ShaderNodeOutputMaterial').inputs[0])
    return m


def mesh_batches(parent, excluded):
    """Combine unanimated, world-textured meshes without changing their silhouette.

    Keep lit objects, procedural object-coordinate textures and animation groups separate.
    """
    bpy.context.view_layer.update()
    inverse=parent.matrix_world.inverted()
    partitions={}
    for o in parent.children_recursive:
        if (o in excluded or o.type!='MESH' or len(o.data.materials)!=1
                or o.modifiers or o.data.shape_keys):
            continue
        mat=o.data.materials[0]
        if any(node.bl_idname in ('ShaderNodeTexCoord','ShaderNodeTexImage') for node in mat.node_tree.nodes):
            continue
        partitions.setdefault(mat,[]).append(o)

    count=0
    for mat, objects in partitions.items():
        if len(objects)<3:
            continue
        vertices=[]
        polygons=[]
        smooth=[]
        for o in objects:
            matrix=inverse @ o.matrix_world
            offset=len(vertices)
            vertices.extend(matrix @ v.co for v in o.data.vertices)
            reverse=matrix.to_3x3().determinant()<0
            for polygon in o.data.polygons:
                seq=reversed(polygon.vertices) if reverse else polygon.vertices
                polygons.append(tuple(offset+i for i in seq))
                smooth.append(polygon.use_smooth)
        mesh=bpy.data.meshes.new('Static '+mat.name)
        mesh.from_pydata(vertices,[],polygons)
        mesh.materials.append(mat)
        for face,value in zip(mesh.polygons,smooth):
            face.use_smooth=value
        mesh.update()
        new=bpy.data.objects.new('Static '+mat.name,mesh)
        new.parent=parent
        S.collection.objects.link(new)
        for o in objects:
            bpy.data.objects.remove(o,do_unlink=True)
        count+=len(objects)-1
    return count


def reaching_arm(parent):
    """Create a stylized arm to connect an actor card to a contact in set space."""
    material=mat_emit('#2b1f1c',.98)
    holder=grp('Reach and grip',parent=parent)
    curve=bpy.data.curves.new('Bending arm','CURVE')
    curve.dimensions='3D'
    curve.bevel_depth=.023
    curve.bevel_resolution=3
    curve.use_fill_caps=True
    spline=curve.splines.new('BEZIER')
    spline.bezier_points.add(2)
    for point in spline.bezier_points:
        point.handle_left_type=point.handle_right_type='AUTO'
    arm=bpy.data.objects.new('Arm from card to prop',curve)
    S.collection.objects.link(arm)
    arm.parent=holder
    curve.materials.append(material)
    hand=ellipsoid(holder,'Hand in contact',(0,0,0),(.032,.028,.030),material)
    return holder, spline, hand


def pose_reaching_arm(rig, shoulder, grip, elbow_bend):
    """Pose the shoulder, elbow, and hand in the same Y-up coordinates as the set."""
    _, spline, hand=rig
    elbow=shoulder.lerp(grip,.51)+Vector(elbow_bend)
    for point, position in zip(spline.bezier_points,(shoulder,elbow,grip)):
        point.co=position
    hand.location=grip


def image_surface(name, image_path, *, repeat=(1, 1), rough=.62, bump=.03, emit=0., alpha=False):
    """Load a PNG/JPG texture into a Principled material with optional bump, glow, or alpha."""
    key = ('image_surface', name, str(image_path), repeat, rough, bump, emit, alpha)
    if key in _surface_cache:
        return _surface_cache[key]
    resolved = Path(image_path)
    if not resolved.is_file():
        candidate = Path('Blender') / image_path
        if candidate.is_file():
            resolved = candidate
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    n, links = m.node_tree.nodes, m.node_tree.links
    bsdf = n.get('Principled BSDF')
    bsdf.inputs['Roughness'].default_value = rough
    tex = n.new('ShaderNodeTexImage')
    tex.image = bpy.data.images.load(str(resolved.resolve()), check_existing=True)
    tc = n.new('ShaderNodeTexCoord')
    if repeat != (1, 1):
        mp = n.new('ShaderNodeMapping')
        mp.inputs['Scale'].default_value = (repeat[0], repeat[1], 1)
        links.new(tc.outputs['UV'], mp.inputs[0])
        links.new(mp.outputs[0], tex.inputs[0])
    else:
        links.new(tc.outputs['UV'], tex.inputs[0])
    links.new(tex.outputs['Color'], bsdf.inputs['Base Color'])
    if emit > 0:
        links.new(tex.outputs['Color'], bsdf.inputs['Emission Color'])
        bsdf.inputs['Emission Strength'].default_value = emit
    if alpha:
        links.new(tex.outputs['Alpha'], bsdf.inputs['Alpha'])
        m.surface_render_method = 'DITHERED'
    if bump > 0:
        height = n.new('ShaderNodeBump')
        height.inputs['Strength'].default_value = bump
        height.inputs['Distance'].default_value = .012
        links.new(tex.outputs['Color'], height.inputs['Height'])
        links.new(height.outputs['Normal'], bsdf.inputs['Normal'])
    _surface_cache[key] = m
    return m


def decal_plane(parent, name, loc, size, image_path, *, turn=(0, 0, 0), emit=0.,
                alpha=False, rough=.58, ink=0., frame_depth=0., frame_mat=None):
    """Place an illustrated PNG plane in 3D space with optional inked backing frame."""
    mat = image_surface(f"{name} tex", image_path, rough=rough, bump=0., emit=emit, alpha=alpha)
    if frame_depth > 0 and frame_mat is not None:
        holder = grp(name, loc, turn, parent=parent)
        bm = g_plane(size[0], size[1])
        obj(name + ' face', bm, mat, (0, 0, frame_depth * .5 + .0015), (0, 0, 0), holder, ink=0.)
        solid(holder, name + ' frame', (0, 0, 0), (size[0] + .018, size[1] + .018, frame_depth),
              frame_mat, bevel=.004, ink=ink)
        return holder
    bm = g_plane(size[0], size[1])
    return obj(name, bm, mat, loc, turn, parent, ink=ink)

"""Photographic texture projection, shore vegetation and outdoor light."""
from mathutils import noise as terrain_noise


ASSETS = Path('Blender/assets').resolve()


def asset_image(name, *, data=False):
    image = bpy.data.images.load(str(ASSETS / name), check_existing=True)
    if data:
        image.colorspace_settings.name = 'Non-Color'
    return image


def mapped_image(material, filename, *, coordinates=None, data=False):
    nodes, links = material.node_tree.nodes, material.node_tree.links
    texture = nodes.new('ShaderNodeTexImage')
    texture.image = asset_image(filename, data=data)
    if coordinates:
        texture.projection = 'BOX'
        texture.projection_blend = .19
        links.new(coordinates, texture.inputs['Vector'])
    return texture


def painted_surface(name, prefix, *, scale=.9, bump=.18, relief=.045, turn=0, tint=None):
    material = matte(name, '#7b6b59')
    nodes, links = material.node_tree.nodes, material.node_tree.links
    shader = nodes.get('Principled BSDF')
    mapping = nodes.new('ShaderNodeTexCoord')
    mapping.object = ROOT
    position = mapping.outputs['Object']
    if turn:
        rotation = nodes.new('ShaderNodeVectorRotate')
        rotation.rotation_type = 'Z_AXIS'
        rotation.inputs['Angle'].default_value = turn
        links.new(position, rotation.inputs['Vector'])
        position = rotation.outputs['Vector']
    repeat = nodes.new('ShaderNodeVectorMath')
    repeat.operation = 'SCALE'
    repeat.inputs['Scale'].default_value = scale
    links.new(position, repeat.inputs[0])
    coord = repeat.outputs['Vector']
    color = mapped_image(material, f'{prefix}-diffuse.jpg', coordinates=coord).outputs['Color']
    if tint:
        blend = nodes.new('ShaderNodeMixRGB')
        blend.inputs[0].default_value = tint[1]
        links.new(color, blend.inputs[1])
        blend.inputs[2].default_value = hexc(tint[0])
        color = blend.outputs[0]
    links.new(color, shader.inputs['Base Color'])
    roughness = mapped_image(material, f'{prefix}-rough.jpg', coordinates=coord, data=True)
    links.new(roughness.outputs['Color'], shader.inputs['Roughness'])
    height = mapped_image(material, f'{prefix}-displacement.jpg', coordinates=coord, data=True)
    grain = nodes.new('ShaderNodeBump')
    grain.inputs['Strength'].default_value = bump
    grain.inputs['Distance'].default_value = relief
    links.new(height.outputs['Color'], grain.inputs['Height'])
    links.new(grain.outputs['Normal'], shader.inputs['Normal'])
    return material


def coastal_water():
    material = matte('Baltic water with wind ripples', '#244849', .27)
    nodes, links = material.node_tree.nodes, material.node_tree.links
    shader = nodes.get('Principled BSDF')
    shader.inputs['IOR'].default_value = 1.333
    shader.inputs['Specular IOR Level'].default_value = .44
    position = nodes.new('ShaderNodeNewGeometry').outputs['Position']
    lengthen = nodes.new('ShaderNodeVectorMath')
    lengthen.operation = 'MULTIPLY'
    lengthen.inputs[1].default_value = (3.2, 9.4, 1.)
    links.new(position, lengthen.inputs[0])
    wave = nodes.new('ShaderNodeTexNoise')
    wave.noise_dimensions = '4D'
    wave.inputs['Scale'].default_value = 1.6
    wave.inputs['Detail'].default_value = 3.2
    links.new(lengthen.outputs['Vector'], wave.inputs['Vector'])
    swell = nodes.new('ShaderNodeTexWave')
    swell.bands_direction = 'Y'
    swell.inputs['Scale'].default_value = .79
    swell.inputs['Distortion'].default_value = 6.2
    swell.inputs['Detail Scale'].default_value = 1.7
    links.new(position, swell.inputs['Vector'])
    ripples = nodes.new('ShaderNodeBump')
    ripples.inputs['Strength'].default_value = .34
    ripples.inputs['Distance'].default_value = .028
    links.new(wave.outputs['Fac'], ripples.inputs['Height'])
    wind = nodes.new('ShaderNodeBump')
    wind.inputs['Strength'].default_value = .16
    wind.inputs['Distance'].default_value = .066
    links.new(swell.outputs['Fac'], wind.inputs['Height'])
    links.new(ripples.outputs['Normal'], wind.inputs['Normal'])
    links.new(wind.outputs['Normal'], shader.inputs['Normal'])
    reflection = nodes.new('ShaderNodeLayerWeight')
    reflection.inputs['Blend'].default_value = .29
    tones = nodes.new('ShaderNodeValToRGB')
    tones.color_ramp.elements[0].position = .04
    tones.color_ramp.elements[0].color = hexc('#6a8a88')
    tones.color_ramp.elements[1].position = .74
    tones.color_ramp.elements[1].color = hexc('#244849')
    links.new(reflection.outputs['Facing'], tones.inputs[0])
    links.new(tones.outputs[0], shader.inputs['Base Color'])
    return material, wave, swell


def eroded_rock(parent, name, at, size, material, seed):
    mesh = bmesh.new()
    bmesh.ops.create_icosphere(mesh, subdivisions=2, radius=1.)
    offset = Vector((seed * .107, seed * .193, seed * .061))
    for vertex in mesh.verts:
        point = vertex.co.copy()
        ridge = terrain_noise.noise_vector(point * 2.25 + offset)[0]
        point *= .95 + .22 * ridge
        point.y = min(point.y, .78 + .12 * ridge)
        vertex.co = (point.x * size[0], point.y * size[1], point.z * size[2])
    return obj(name, mesh, material, at, (0, seed * .37, 0), parent, ink=0, smooth=True)


def shore_bank(parent, material, *, x_min=-12, x_max=11, far=-17, line=-5.2):
    mesh = bmesh.new()
    rng = random.Random(618)
    rows = []
    count = 31
    for depth in range(7):
        row = []
        for i in range(count):
            x = x_min + (x_max - x_min) * i / (count - 1)
            edge = line + .71 * math.sin(x * .43) + .46 * math.sin(x * 1.17)
            z = edge + (far - edge) * (depth / 6)
            y = -.54 + min(1, depth / 2) * (.92 + .34 * math.sin(.51 * x + .52 * depth))
            row.append(mesh.verts.new((x, y + rng.uniform(-.095, .095), z)))
        rows.append(row)
    for near, back in zip(rows, rows[1:]):
        for i in range(count - 1):
            mesh.faces.new((near[i], near[i + 1], back[i + 1], back[i]))
    return obj('Continuous rocky wooded shoreline', mesh, material, parent=parent, ink=0, smooth=True)


def pine_leaf_material():
    leaf = matte('Photographic pine needles', '#4b5835', .82)
    leaf.surface_render_method = 'DITHERED'
    shader = leaf.node_tree.nodes.get('Principled BSDF')
    texture = mapped_image(leaf, 'pine-twig_diff.jpg')
    alpha = mapped_image(leaf, 'pine-twig_alpha.jpg', data=True)
    nodes, links = leaf.node_tree.nodes, leaf.node_tree.links
    tint = nodes.new('ShaderNodeMixRGB')
    tint.blend_type = 'MULTIPLY'
    tint.inputs[0].default_value = .64
    tint.inputs[2].default_value = (.51, .83, .45, 1.)
    links.new(texture.outputs['Color'], tint.inputs[1])
    links.new(tint.outputs[0], shader.inputs['Base Color'])
    links.new(alpha.outputs['Color'], shader.inputs['Alpha'])
    shader.inputs['Specular IOR Level'].default_value = .22
    return leaf


pine_leaves = pine_leaf_material()
pine_bark = surface('Fissured Scots pine bark', '#373329', '#756449',
                    grain=(16., 24., 2.8), scale=4.6, bump=.44, detail=4.7)
pine_templates = {}


def pine_meshes(variant):
    if variant in pine_templates:
        return pine_templates[variant]
    rng = random.Random(342 + 39 * variant)
    leaves = bmesh.new()
    uv = leaves.loops.layers.uv.new()
    wood = bmesh.new()
    outline = ((46, 411), (34, 326), (8, 255), (8, 19), (206, 19),
               (241, 127), (225, 327), (210, 382), (164, 450), (96, 450))

    def foliage(start, direction, length, twist):
        axis = Vector(direction).normalized()
        across = axis.cross(Vector((0., 1., 0.))).normalized()
        across.rotate(Quaternion(axis, twist))
        points = [leaves.verts.new(start + axis * ((452 - y) / 429 * length)
                                  + across * ((x - 139) / 430 * length)) for x, y in outline]
        face = leaves.faces.new(points)
        for loop, (x, y) in zip(face.loops, outline):
            loop[uv].uv = (x / 1024, 1 - y / 1024)

    def stem(start, end, radius, taper):
        direction = end - start
        if direction.length < .01:
            return
        pose = direction.to_track_quat('Y', 'Z')
        rings = []
        for pos, scale in ((start, radius), (end, radius * taper)):
            rings.append([wood.verts.new(pos + pose @ Vector((math.cos(i * math.tau / 6) * scale,
                                0, math.sin(i * math.tau / 6) * scale))) for i in range(6)])
        for i in range(6):
            j = (i + 1) % 6
            wood.faces.new((rings[0][i], rings[0][j], rings[1][j], rings[1][i]))

    lean = rng.uniform(-.22, .23)
    trunk = [Vector((lean * math.sin(n * .19) * n / 12, n * .44, .032 * math.sin(n * .49)))
             for n in range(13)]
    for i, (bottom, top) in enumerate(zip(trunk, trunk[1:])):
        stem(bottom, top, .18 - .0136 * i, .91)
    for tier in range(6):
        for spoke in range(6):
            h = 2.38 + tier * .445 + rng.uniform(-.21, .18)
            origin = Vector((lean * h * .15, h, rng.uniform(-.025, .025)))
            angle = spoke * math.tau / 6 + tier * 1.36 + rng.uniform(-.23, .23)
            radius = (1.42 - tier * .15) * rng.uniform(.76, 1.31)
            end = origin + Vector((math.cos(angle) * radius, rng.uniform(-.07, .35), math.sin(angle) * radius))
            stem(origin, end, .044 - tier * .0039, .24)
            for j in range(5):
                mid = origin.lerp(end, .29 + .158 * j)
                for side in (-1, 1):
                    turn = angle + side * rng.uniform(.38, 1.16)
                    twig = Vector((math.cos(turn), rng.uniform(-.38, .82), math.sin(turn)))
                    length = (.71 - .058 * tier) * rng.uniform(.72, 1.24)
                    stem(mid, mid + twig.normalized() * length * .43, .010, .19)
                    for face_angle in (0, 1.39):
                        foliage(mid, twig, length, face_angle + rng.uniform(-.29, .37))
            foliage(end, Vector((math.cos(angle), .62, math.sin(angle))), .43, rng.uniform(-.9, .9))
    for i in range(11):
        at = trunk[-1] - Vector((0, .52 - i * .044, 0))
        foliage(at, (.29 * math.cos(i * 2.4), 1, .29 * math.sin(i * 2.4)), .57, i * 2.4)
    bmesh.ops.triangulate(leaves, faces=list(leaves.faces))
    bmesh.ops.recalc_face_normals(wood, faces=list(wood.faces))
    output = []
    for label, data, material in (('branches', wood, pine_bark), ('needles', leaves, pine_leaves)):
        model = bpy.data.meshes.new(f'Pine {variant} {label}')
        data.to_mesh(model)
        data.free()
        model.materials.append(material)
        for face in model.polygons:
            face.use_smooth = label == 'branches'
        output.append(model)
    pine_templates[variant] = tuple(output)
    return pine_templates[variant]


def scots_pine(parent, at, height, seed):
    tree = grp('Scots pine', at, rot=(0, seed * 1.87, 0), parent=parent)
    scale = height / 5.65
    tree.scale = (scale * (.92 + .057 * (seed % 4)), scale, scale)
    for model in pine_meshes(seed % 3):
        part = bpy.data.objects.new(model.name, model)
        part.parent = tree
        S.collection.objects.link(part)
    return tree


outdoor_maps = None
day_photo = asset_image('day-hdri.hdr')


def outdoor_light(area, dusk=False, night=False):
    global outdoor_maps
    tree = W.node_tree
    if outdoor_maps is None:
        coords = tree.nodes.new('ShaderNodeTexCoord')
        view_direction = tree.nodes.new('ShaderNodeVectorMath')
        view_direction.operation = 'SCALE'
        view_direction.inputs['Scale'].default_value = -1.
        tree.links.new(coords.outputs['Normal'], view_direction.inputs[0])
        tilt = tree.nodes.new('ShaderNodeVectorMath')
        tilt.operation = 'ADD'
        tilt.inputs[1].default_value = (0., 0., .17)
        tree.links.new(view_direction.outputs['Vector'], tilt.inputs[0])
        sky = tree.nodes.new('ShaderNodeTexEnvironment')
        sky.image = day_photo
        tree.links.new(tilt.outputs['Vector'], sky.inputs['Vector'])
        sky_mix = tree.nodes.new('ShaderNodeMixRGB')
        tree.links.new(sky.outputs['Color'], sky_mix.inputs[2])
        tree.links.new(sky_mix.outputs[0], stage.sky_background.inputs['Color'])
        outdoor_maps = sky_mix
    sky_mix = outdoor_maps
    is_outside = area in ('dock', 'deck', 'hill')
    sky_mix.inputs[0].default_value = (.37 if dusk else .94) if is_outside else 0.
    sky_mix.inputs[1].default_value = hexc('#efa77a' if dusk else SET_LIGHT[area][0])
    stage.sky_background.inputs['Strength'].default_value = .59 if is_outside else .60
    bg.inputs['Color'].default_value = hexc('#b2c8d2' if is_outside else '#a8b6c9')
    bg.inputs['Strength'].default_value = .32 if is_outside else (.13 if night else .22)

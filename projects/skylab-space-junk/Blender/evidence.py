"""The open evidence bag and reusable, metrically sized insulation fragments."""

def mesh_asset(parent, name, vertices, faces, material):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(material)
    item = bpy.data.objects.new(name, mesh)
    S.collection.objects.link(item)
    item.parent = parent
    return item


char = surface('Blackened insulation', '#1b1720', '#756056', grain=(5, 45, 22),
               scale=14, bump=.38, rough=.86, object_space=True)
film = matte('Soft clear sandwich film', '#b1c7d3', .27)
film.surface_render_method = 'BLENDED'
film_shader = film.node_tree.nodes.get('Principled BSDF')
film_shader.inputs['Alpha'].default_value = .19
film_shader.inputs['IOR'].default_value = 1.46
seam = matte('Raised translucent bag seams', '#a9bcc0', .33)
seam.surface_render_method = 'BLENDED'
seam.node_tree.nodes.get('Principled BSDF').inputs['Alpha'].default_value = .49
BAG_FLOOR = -.151


def bag_model(parent, name):
    root = grp(name, parent=parent)
    segments = 32
    rings = ((BAG_FLOOR, .071, .019), (-.126, .074, .024), (-.046, .080, .026),
             (-.007, .084, .027), (0., .083, .029))
    vertices = []
    for j, (y, width, depth) in enumerate(rings):
        for i in range(segments):
            angle = math.tau * i / segments
            c, s = math.cos(angle), math.sin(angle)
            vertices.append((width * math.copysign(abs(c)**.54, c),
                             y + (.0028*math.sin(3*angle+j*.7) if j else 0),
                             depth * s + .0023*math.sin(6*angle+j*1.15)))
    faces = [tuple(reversed(range(segments)))]
    for j in range(len(rings)-1):
        for i in range(segments):
            a, b = j*segments+i, j*segments+(i+1)%segments
            faces.append((a, b, b+segments, a+segments))
    shell = mesh_asset(root, 'Wrinkled open film', vertices, faces, film)
    for face in shell.data.polygons:
        face.use_smooth = True
    lip = bpy.data.curves.new(name + ' mouth seam', 'CURVE')
    lip.dimensions = '3D'
    lip.bevel_depth = .0010
    lip.bevel_resolution = 2
    lip.materials.append(seam)
    path = lip.splines.new('POLY')
    path.points.add(segments-1)
    for point, vertex in zip(path.points, vertices[-segments:]):
        point.co = (*vertex, 1)
    path.use_cyclic_u = True
    edge = bpy.data.objects.new('Heat-sealed open rim', lip)
    S.collection.objects.link(edge)
    edge.parent = root
    return root


def fragment(parent, name, size, seed):
    """Build a rough chip with a flat contact face on its local y=0 plane."""
    rng = random.Random(seed)
    width, height, depth = size
    outline = tuple((math.cos(a)*width*rng.uniform(.79,1.06),
                     math.sin(a)*depth*rng.uniform(.79,1.06))
                    for a in (math.tau*i/7 for i in range(7)))
    vertices = [(x*.81, 0, z*.87) for x,z in outline]
    vertices.extend((x, height*rng.uniform(.61,.87), z) for x,z in outline)
    vertices.extend((x*.66, height*rng.uniform(.84,1), z*.63) for x,z in outline)
    faces = [tuple(range(7)), tuple(reversed(range(14,21)))]
    for offset in (0,7):
        for i in range(7):
            a, b = offset+i, offset+(i+1)%7
            faces.append((a, a+7, b+7, b))
    return mesh_asset(parent, name, vertices, faces, char)


def clear_height(item, rotation):
    orientation = Euler(rotation, 'XYZ').to_matrix()
    return -min((orientation @ vertex.co).y for vertex in item.data.vertices)


def chip_rotation(item, origin, turn):
    """Put the lowest vertex at the desired support height for the current tilt."""
    item.rotation_euler = turn
    item.location = (origin[0], origin[1] + clear_height(item, turn), origin[2])


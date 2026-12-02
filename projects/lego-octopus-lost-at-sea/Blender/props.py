"""Models and deforming surfaces for the cargo spill and beach discovery."""

def modeled_mesh(parent, name, vertices, faces, material):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(material)
    model = bpy.data.objects.new(name, mesh)
    S.collection.objects.link(model)
    model.parent = parent
    return model


def rock(parent, name, loc, radii, material, seed, angle):
    rng = random.Random(seed)
    count = 9
    outline = [rng.uniform(.83, 1.12) for _ in range(count)]
    vertices = []
    for radius, y in ((.68,-.10), (1,.33), (.75,.78), (.43,1)):
        for i, irregularity in enumerate(outline):
            a = i * 2 * math.pi / count
            vertices.append((math.cos(a)*radii[0]*radius*irregularity,
                             radii[1]*(y if radius == .43 else y + rng.uniform(-.09,.09)),
                             math.sin(a)*radii[2]*radius*irregularity))
    faces = [tuple(range(count))]
    for row in range(3):
        for i in range(count):
            a,b = row*count+i,row*count+(i+1)%count
            faces.append((a,a+count,b+count,b))
    faces.append(tuple(reversed(range(count*3,count*4))))
    model = modeled_mesh(parent,name,vertices,faces,material)
    for face in model.data.polygons:
        face.use_smooth = True
    model.location = loc
    model.rotation_euler.y = angle
    return model


def molded_curve(parent, name, coords, material, width):
    data = bpy.data.curves.new(name,'CURVE')
    data.dimensions = '3D'
    data.resolution_u = 8
    data.bevel_depth = width
    data.bevel_resolution = 3
    data.use_fill_caps = True
    spline = data.splines.new('BEZIER')
    spline.bezier_points.add(len(coords)-1)
    for point,(x,y,z,radius) in zip(spline.bezier_points, coords):
        point.co = (x,y,z)
        point.radius = radius
        point.handle_left_type = point.handle_right_type = 'AUTO'
    data.materials.append(material)
    model = bpy.data.objects.new(name,data)
    S.collection.objects.link(model)
    model.parent = parent
    return model


def octopus(parent, name):
    toy = grp(name,parent=parent)
    ellipsoid(toy,'Rounded molded head',(0,.015,-.001),(.013,.017,.013),toy_black,resolution=(24,16))
    round_prop(toy,'Circular neck seam',(0,.009,0),.013,.013,.003,toy_graphite,segments=20)
    for side in (-1,1):
        ellipsoid(toy,'Molded eye',(.0053*side,.018,.0107),(.0032,.0028,.0023),toy_graphite)
    for i in range(8):
        a = i * math.pi / 4
        profile = ((.007,.007,0,1.0),(.018,.005,.033,.87),(.029,.005,.092,.66),
                   (.037,.005,.19,.48),(.040,.009,.32,.36),(.038,.014,.45,.27))
        points = [(r*math.cos(a+da),y,r*math.sin(a+da),width)
                  for r,y,da,width in profile]
        molded_curve(toy,f'Plastic arm {i+1}',points,toy_black,.0051)
    return toy


def flipper(parent,name,color):
    toy=grp(name,parent=parent)
    outline=((-0.011, .031),(.011,.031),(.013,.007),(.028,-.017),
             (.027,-.032),(0,-.038),(-.027,-.032),(-.028,-.017),(-.013,.007))
    vertices=[(x,y,z) for y in (0,.007) for x,z in outline]
    n=len(outline)
    faces=[tuple(reversed(range(n))),tuple(range(n,2*n))]
    faces.extend((i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n))
    blade=modeled_mesh(toy,'Flat flipper blade',vertices,faces,color)
    bevel=blade.modifiers.new('Rounded molded edge','BEVEL')
    bevel.width,bevel.segments=.002,2
    solid(toy,'Flipper foot pocket',(0,.008,.016),(.022,.012,.028),color,bevel=.004)
    for x in (-.012,0,.012):
        rod(toy,'Molded flipper rib',(x*.45,.008,.001),(x,.008,-.027),.0016,color,8)
    return toy


def flower(parent,name):
    toy=grp(name,parent=parent)
    ellipsoid(toy,'Flower hub',(0,.008,0),(.011,.006,.011),toy_yellow)
    for i in range(5):
        a=i*2*math.pi/5
        ellipsoid(toy,'Molded petal',(.016*math.sin(a),.006,.016*math.cos(a)),
                  (.008,.005,.011),toy_rust,turn=(0,a,0))
    return toy


def broom(parent,name):
    toy=grp(name,parent=parent)
    rod(toy,'Broom handle',(0,.007,-.039),(0,.007,.020),.0038,toy_graphite,10)
    solid(toy,'Broom collar',(0,.007,.019),(.018,.011,.012),toy_yellow,bevel=.003)
    for i in range(7):
        x=(i-3)*.0044
        rod(toy,'Molded broom bristle',(x*.65,.006,.020),(x,.006,.040),.0026,toy_rust,6)
    return toy


def vest(parent,name):
    toy=grp(name,parent=parent)
    for side in (-1,1):
        ellipsoid(toy,'Vest flotation panel',(side*.014,.008,0),(.013,.009,.029),toy_orange,turn=(0,side*.15,0))
        rod(toy,'Vest webbing',(side*.024,.012,-.009),(side*.006,.014,-.009),.002,toy_graphite,8)
    solid(toy,'Buckle',(0,.013,-.010),(.014,.003,.009),toy_yellow,bevel=.001)
    rod(toy,'Collar back',(-.015,.012,.017),(.015,.012,.017),.006,toy_orange,12)
    return toy


def ship_mesh(parent, sections):
    def strip(name, upper, lower, material):
        vertices = []
        for x, width, deck in sections:
            a = upper(deck)
            b = lower(deck)
            vertices.extend([(x,a,width),(x,a,-width),(x,b,.77*width),(x,b,-.77*width)])
        faces = []
        for i in range(len(sections)-1):
            a,b=i*4,(i+1)*4
            faces.extend([(a,b,b+2,a+2),(a+1,a+3,b+3,b+1),
                          (a,a+1,b+1,b),(a+2,b+2,b+3,a+3)])
        faces.extend([(0,2,3,1),tuple(len(vertices)+i for i in (-4,-3,-1,-2))])
        model=modeled_mesh(parent,name,vertices,faces,material)
        bevel=model.modifiers.new('Hull plate bevel','BEVEL')
        bevel.width,bevel.segments=.025,2
    strip('Paint above the waterline',lambda deck:deck,lambda deck:.17,ship_hull)
    strip('Rust red at the waterline',lambda deck:.19,lambda deck:-.47,ship_red)


def container(parent,name,loc,paint,hero=False,opened=False):
    crate=grp(name,loc,parent=parent)
    if opened:
        for z in (-.444,.444):
            solid(crate,'Corrugated steel side',(0,0,z),(1.76,.652,.022),paint,bevel=.014)
        for y in (-.312,.312):
            solid(crate,'Steel floor or roof',(0,y,0),(1.76,.027,.91),paint,bevel=.011)
        solid(crate,'Dark back of container',(-.873,0,0),(.028,.628,.91),hatch,bevel=.006)
    else:
        solid(crate,'Steel container shell',(0,0,0),(1.76,.652,.91),paint,bevel=.019)
    for x in (-.87,.87):
        for z in (-.454,.454):
            solid(crate,'Corner post',(x,0,z),(.034,.681,.025),steel,bevel=.005)
    for side in (-1,1):
        for i in range(13):
            solid(crate,'Pressed wall rib',(-.80+i*.133,0,side*.459),(.041,.575,.025),paint,bevel=.007)
        for y in (-.315,.315):
            solid(crate,'Container edge',(0,y,side*.459),(1.745,.028,.028),steel,bevel=.007)
    for side in (-1,1):
        door = grp('Container door pivot',(.883,0,side*.434),parent=crate)
        door.rotation_euler.y=side*1.46 if opened else 0
        z=-side*.214
        solid(door,'Recessed door panel',(.004,0,z),(.021,.552,.387),paint,bevel=.006)
        rod(door,'Door locking bar',(.025,-.262,z),(.025,.263,z),.010,steel,8)
        solid(door,'Lock handle',(.034,-.068,z+.038),(.019,.023,.073),steel,bevel=.002)
    if hero:
        solid(crate,'Weathered shipping label',(.495,.123,.477),(.264,.125,.008),ivory,bevel=.006)
        typography(crate,'Shipping destination','NEW YORK',(.495,.120,.484),.231,.037,hatch)
    return crate


def water_mesh(parent,name,bounds,nx,nz,material,depth_distribution=1):
    x0,x1,z0,z1=bounds
    depth = [z1-(z1-z0)*(1-j/nz)**depth_distribution for j in range(nz+1)]
    vertices=[(x0+(x1-x0)*i/nx,0,z) for z in depth for i in range(nx+1)]
    faces=[]
    for j in range(nz):
        for i in range(nx):
            first=j*(nx+1)+i
            faces.append((first,first+nx+1,first+nx+2,first+1))
    model=modeled_mesh(parent,name,vertices,faces,material)
    for face in model.data.polygons:
        face.use_smooth=True
    return model


def foam_strip(parent,name,material,count):
    vertices=[(float(i),0,float(side)) for i in range(count+1) for side in range(2)]
    faces=[(i,i+1,i+3,i+2) for i in range(0,count*2,2)]
    return modeled_mesh(parent,name,vertices,faces,material)

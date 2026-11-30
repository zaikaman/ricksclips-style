"""Optional localized shafts of light for a cinematic world.

Compose this file after surfaces.py, using the same exec/compile pattern as performance.py.
"""


def haze_spot(parent, name, source, target, *, fog_center, fog_size,
              power=135, angle=34, tint=(1.,.75,.46), density=.035):
    """Aim a real spotlight through a bounded volume in the set's Y-up meters."""
    beam = light(parent,name,'SPOT',source,power,tint,size=.06,aim=target)
    beam.data.spot_size = math.radians(angle)
    beam.data.spot_blend = .48

    material = bpy.data.materials.new(name + ' haze')
    material.use_nodes = True
    tree = material.node_tree
    tree.nodes.clear()
    scatter = tree.nodes.new('ShaderNodeVolumeScatter')
    scatter.inputs['Color'].default_value = (.82,.84,.87,1.)
    scatter.inputs['Density'].default_value = density
    scatter.inputs['Anisotropy'].default_value = .20
    output = tree.nodes.new('ShaderNodeOutputMaterial')
    tree.links.new(scatter.outputs['Volume'],output.inputs['Volume'])
    volume = obj(name + ' bounds',g_box(*fog_size),material,fog_center,parent=parent,ink=0)
    return beam,volume

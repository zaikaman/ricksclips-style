# Final entry point, composed by blender/build.py.
def movable(value, result):
    if isinstance(value,dict):
        for item in value.values():
            movable(item,result)
    elif isinstance(value,(tuple,list)):
        for item in value:
            movable(item,result)
    elif isinstance(value,bpy.types.Object):
        result.add(value)
        result.update(value.children_recursive)


if '--batch-static' in argv:
    blocked=set()
    movable(PROPS,blocked)
    movable(SPARKS,blocked)
    blocked.add(PROPS['kitchen']['discs'][0].parent)
    blocked.update(PROPS['kitchen']['discs'][0].parent.children_recursive)
    grouped=sum(mesh_batches(parent,blocked) for parent in SETS.values())
    print(f"Combined {grouped} static set meshes",flush=True)

stage = CineStage(SETS, SET_LIGHT, DURATION, SHOTS, actors, animated_props, attached_props, accent_at)
if '--still-midpoints' in argv:
    FR = [int(S.render.fps * (shot_state['time'] + (SHOTS[i+1]['time'] if i+1<len(SHOTS) else DURATION)) * .5)
          for i,shot_state in enumerate(SHOTS)]
    FR = sorted(set(FR + [int((a+b)*S.render.fps*.5) for a,b,*_ in ACCENTS]))
if '--only-accents' in argv:
    FR = [f for f in FR if any(a < f/S.render.fps < b for a,b,*_ in ACCENTS)]
stage.run(FR,OUT,RESUME)

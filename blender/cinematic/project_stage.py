# Composed after the project world and timeline. The runner supplies a frame count at 30 fps.
if '--batch-static' in argv:
    protected=set()
    for item in MOVING_OBJECTS:
        protected.add(item)
        protected.update(item.children_recursive)
    grouped=sum(mesh_batches(parent, protected) for parent in SETS.values())
    print(f"Combined {grouped} static set meshes", flush=True)

frame_count=int(arg('--total-frames', '0'))
if frame_count<1 or not SHOTS or SHOTS[0]['time']!=0:
    raise ValueError('Supply a positive frame count and start the timeline at zero.')
duration=frame_count/S.render.fps
times=[entry['time'] for entry in SHOTS]
if times!=sorted(set(times)) or times[-1]>=duration:
    raise ValueError('Shot times must increase, and the last shot must start before the end.')
if any(entry['set'] not in SETS for entry in SHOTS):
    raise ValueError('Every shot must use a set registered in SETS.')
stage=CineStage(SETS, SET_LIGHT, duration, SHOTS, actors, animated_props,
                globals().get('attached_props'), globals().get('accent_at'))
if '--review' in argv:
    samples={}

    def sample(frame,label):
        samples.setdefault(min(frame_count-1,max(0,frame)),[]).append(label)

    starts=[math.ceil(t*S.render.fps) for t in times]
    for i,(start,end) in enumerate(zip(starts,starts[1:]+[frame_count]),1):
        for frame, label in ((start,'first'),((start+end-1)//2,'middle'),(end-1,'last')):
            sample(frame,f'Shot {i} {label}')
        shot=SHOTS[i-1]
        for at,_ in shot.get('camera_keys',())[1:-1]:
            frame=round((shot['time']+at)*S.render.fps)
            sample(min(end-1,max(start,frame)),f'Shot {i} camera key')
    for seconds in globals().get('ACCENT_MIDPOINTS', ()):
        if 0 <= seconds < duration:
            sample(round(seconds*S.render.fps),'Camera accent')
    for seconds,label in globals().get('REVIEW_TIMES', ()):
        if not 0 <= seconds < duration or not isinstance(label,str) or not label.strip():
            raise ValueError(f'Invalid REVIEW_TIMES entry: {(seconds,label)!r}')
        frame=round(seconds*S.render.fps)
        for offset,phase in ((-4,'before'),(0,'at'),(4,'after')):
            sample(frame+offset,f'{label} ({phase})')
    FR=sorted(samples)
    Path(OUT,'review.json').write_text(json.dumps(samples,indent=2),encoding='utf-8')
elif '--still-midpoints' in argv:
    ends=times[1:]+[duration]
    midpoints=[int((a+b)*S.render.fps/2) for a,b in zip(times,ends)]
    inserts=[int(t*S.render.fps) for t in globals().get('ACCENT_MIDPOINTS', ())]
    FR=sorted(set(midpoints+inserts))
stage.run(FR,OUT,RESUME)

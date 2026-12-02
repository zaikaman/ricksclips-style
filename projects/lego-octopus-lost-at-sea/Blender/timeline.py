def shot(beat, area, start, entrance, exit, *, fstop=5.6, keys=()):
    return {'beat':beat, 'set':area, 'time':start, 'from':entrance, 'to':exit,
            'fstop':fstop, 'drift':.07, 'roll':.20, 'interior_keys':keys}


SHOTS = [
    shot('hook', 'beach', 0,
         (.53,.30,1.045, .288,.154,.692,40), (.46,.252,.949, .278,.150,.698,40), fstop=8.0),
    shot('spill_hook', 'storm', 1.40,
         (-8.9,3.55,12.75, -.51,1.49,.31,50), (-6.13,2.60,10.30, -.66,1.48,.46,49)),
    shot('beach_intro', 'beach', 4.10,
         (-.87,1.27,2.77, -.14,.64,.46,43), (-.65,1.14,2.50, -.08,.56,.56,43)),
    shot('tease', 'beach', 5.70,
         (.39,.49,1.39, .206,.197,.743,44), (.25,.66,1.36, .073,.478,.778,43), fstop=7.0,
         keys=((6.74,(.305,.493,1.25,.205,.238,.760,44)),)),
    shot('deck', 'storm', 7.84,
         (4.6,2.47,4.82, 1.08,1.83,.58,53), (3.85,2.55,4.62, .53,1.76,.57,52)),
    shot('wave', 'storm', 9.65,
         (-9.10,1.29,8.68, -1.51,1.16,.91,48), (-7.29,1.56,7.49, -.94,1.20,.86,47)),
    shot('slides', 'storm', 10.83,
         (-.20,3.83,5.92, -.82,1.92,.97,46), (.46,2.91,5.02, -.55,1.34,1.72,47)),
    shot('impact', 'storm', 11.96,
         (1.13,1.35,7.08, -.54,.92,2.25,45), (.89,1.07,6.25, -.40,.22,2.83,45)),
    shot('submerge', 'under', 13.07,
         (2.05,1.42,3.72, -.16,.98,-.69,49), (1.48,1.12,3.52, -.04,.66,-.64,48)),
    shot('little_flippers', 'under', 15.98,
         (.50,.99,1.87, -.18,.76,.60,44), (.15,.91,1.63, -.05,.72,.69,43), fstop=8.0),
    shot('little_vests', 'under', 17.43,
         (-.55,.88,1.98, .22,.60,.63,44), (-.28,.80,1.87, .12,.58,.59,43), fstop=7.1),
    shot('octopus_underwater', 'under', 18.79,
         (.64,1.11,1.90, .06,.77,.48,44), (.31,.94,1.69, -.05,.69,.66,41), fstop=7.1),
    shot('scuba_shop', 'under', 21.49,
         (-.33,1.25,3.88, -.05,.71,-.05,49), (-.84,1.06,3.46, .04,.63,.01,48)),
    shot('wash', 'beach', 24.28,
         (1.16,.23,.67, 1.039,.035,.218,45), (1.35,.86,1.74, 1.04,.13,-.07,49), fstop=8.0,
         keys=((25.22,(1.39,.40,1.14, 1.03,.075,.13,47)),)),
    shot('litter', 'beach', 26.51,
         (-.63,.92,2.38, -.13,.47,.46,45), (-.47,.81,2.18, -.09,.43,.43,46)),
    shot('flipper', 'beach', 29.32,
         (-.47,.49,1.31, -.16,.115,.72,43), (-.34,.48,1.10, -.14,.237,.74,40),fstop=7.8),
    shot('flower', 'beach', 30.56,
         (.16,.53,1.25, -.13,.131,.75,43), (.08,.46,1.16, -.12,.233,.75,40),fstop=7.8),
    shot('broom', 'beach', 31.58,
         (-.05,.43,1.34, -.14,.105,.72,39), (-.20,.57,1.20, -.14,.254,.75,42),fstop=7.8),
    shot('stones', 'beach', 32.93,
         (.48,1.08,2.50, -.10,.55,.50,48), (.84,.69,1.76, .12,.32,.64,45)),
    shot('tumble', 'beach', 35.25,
         (.44,.35,1.21, .234,.143,.723,43), (.30,.315,1.08, .204,.132,.763,42),fstop=8.7),
    shot('lift', 'beach', 37.09,
         (.37,.66,1.92, .025,.265,.68,51), (.18,.88,1.61, -.145,.56,.62,46),fstop=7.3,
         keys=((37.71,(.38,.72,1.82, .101,.335,.731,50)),
               (38.10,(.24,.78,1.67, -.035,.466,.696,47)))),
    shot('eight_arms', 'beach', 39.25,
         (.34,.71,1.25, .022,.508,.779,39), (.24,.68,1.15, .026,.519,.784,40), fstop=8.0),
    shot('destination', 'storm', 40.63,
         (1.11,2.69,3.34, .040,2.29,1.072,38), (.83,2.57,3.00, .043,2.293,1.076,35), fstop=7.0),
    shot('display_detail', 'display', 42.14,
         (.20,1.62,.68, 0,1.54,.102,42), (.11,1.57,.62, 0,1.54,.100,39), fstop=8.4),
    shot('display_wide', 'display', 43.63,
         (.52,1.73,1.89, -.054,1.45,.06,46), (.39,1.74,2.26, -.055,1.47,.1,46), fstop=6.0),
]
for index, entry in enumerate(SHOTS):
    interior=entry.pop('interior_keys')
    if interior:
        start=entry['time']
        end=SHOTS[index+1]['time']
        entry['camera_keys']=[(0,entry['from']), *((at-start,pose) for at,pose in interior),
                              (end-start,entry['to'])]

REVIEW_TIMES = [
    (.42,'Opener finger reaches pebble'), (.87,'Pebble clears the opening'),
    (6.24,'Teaser pinch approaches the octopus'),
    (10.40,'Crest contacts lower hull'), (10.87,'Copper container breaks from the stack'),
    (11.21,'Upper container nearest rail gap'), (11.59,'Corner clears the hull'),
    (12.18,'Front lower corner entering water'), (12.51,'Spray rises after water entry'),
    (18.72,'Submerged container passes above the seabed'),
    (25.03,'Foam passes the grounded flipper'),
    (27.96,'Glove contacts wrapper'), (28.96,'Wrapper reaches mouth of bag'), (29.13,'Wrapper drops inside bag'),
    (29.69,'Flipper grip and ground clearance'), (30.83,'Glove reaches the flower'),
    (31.86,'Glove reaches the broom'), (34.08,'Index rests against the upper pebble'),
    (34.31,'Closest upper pebble and toy pass'), (34.88,'Lower pebble begins to roll'),
    (35.13,'Both pebbles come to rest'), (35.85,'Toy leaves the upper support'),
    (36.37,'Toy lands on the flat stone'), (37.34,'Index and thumb close around toy'),
    (37.61,'Toy and fingers clear the raised stone'), (38.12,'Arm clears coat and wrist'),
    (38.73,'Held reveal with Adam’s expression'), (39.8,'Full toy silhouette in pinch'),
    (44.09,'Wall frame finishes settling'),
]


def progress(t,a,b):
    return gradual((t-a)/(b-a))


def blend_vec(a,b,u):
    return Vector(a).lerp(Vector(b),u)


def path_point(time,keys):
    for (a,p),(b,q) in zip(keys,keys[1:]):
        if time <= b:
            return blend_vec(p,q,progress(time,a,b))
    return Vector(keys[-1][1])


def coast_waves(x,z,t):
    return -.035 + .056*math.sin(1.17*z+1.6*t+.4*math.sin(x*.86)) + .044*math.sin(.87*x-.92*z+t*2.1)


def storm_waves(x,z,t):
    crest=3.75 - 2.20*(t-8.8) + .40*math.sin(x*.28)
    front=z-crest
    swell=(.56+.37*math.exp(-((t-10.22)/.81)**2))*math.exp(-((front-.10)/1.28)**2)
    chop=.11*math.sin(z*1.04-.73*t+x*.27)+.079*math.sin(x*.92+z*1.57+t*1.8)
    return -.085+swell+chop


def deform_wave(mesh, height, t):
    for v in mesh.data.vertices:
        x,_,z=v.co
        v.co.y=height(x,z,t)
    mesh.data.update()


def wave_edge(strip, height,t, center, span, width):
    count=len(strip.data.vertices)//2-1
    for i in range(count+1):
        x=span*(2*i/count-1)
        z=center+.24*math.sin(x*.81+t*.86)+.17*math.sin(x*1.63-t*1.07)
        thickness=width*(.22+.78*(.5+.5*math.sin(i*1.17+t*2.6)))
        for side in range(2):
            edge=z+thickness*side
            strip.data.vertices[i*2+side].co=(x,height(x,edge,t)+.023,edge)
    strip.data.update()


def storm_time(beat,t):
    if beat=='spill_hook':
        return 9.70+.80*(t-1.40)
    if beat=='destination':
        return 8.13+.32*(t-40.63)
    return t


def load_shift(cargo,t,first,drop,x,y,z):
    slip=progress(t,first,drop)
    airborne=max(0,t-drop)
    cargo.location=(x+.073*slip, y-.10*slip-1.84*airborne**2, z+1.27*slip+1.08*airborne)
    cargo.rotation_euler=(.115*slip+airborne*.95, .06*slip+.21*airborne, -.17*airborne)


def swash(x,z,t):
    edge=.29-.59*progress(t,24.50,26.27)+.033*math.sin(8*x)
    return .029-.200*progress(z,edge-.014,edge+.046)+.006*math.sin(t*6+x*16+z*11)


def animate_storm(beat,t):
    t=storm_time(beat,t)
    roll=progress(t,9.45,10.76)-.70*progress(t,11.10,13.36)
    ship.rotation_euler=(.04*math.sin(t*2.6)+.24*roll, .028*math.sin(t*.70), .035*math.sin(t*1.45))
    ship.location=(.03*math.sin(t*.9), .035+.085*math.sin(t*2.3)+.12*roll, 0)
    load_shift(hero_container,t,10.62,11.39,-.45,2.17,.62)
    load_shift(second_container,t,11.11,11.86,-2.63,2.17,.62)
    deform_wave(ship_grid,storm_waves,t)
    wave_edge(storm_foam,storm_waves,t,3.75-2.20*(t-8.8)+.59,12,.14)
    wave_edge(far_foam,storm_waves,t,3.75-2.20*(t-8.8)+1.29,13,.11)
    for drop,(vx,vy,vz),delay in spray:
        age=t-12.18-delay
        y=vy*age-3.2*age**2
        drop.hide_render=not (age>=0 and y>=0)
        drop.location=(-.43+vx*age,.005+y,3.02+vz*age)
        drop.rotation_euler=(.3*vz,0,-.3*vx)


def animate_under(beat,t):
    age=t-13.07
    under_box.rotation_euler=(.25+.32*age,-.64+.13*age,-.22-.07*age)
    down=under_box.rotation_euler.to_matrix()[1]
    box_depth=1.38*(abs(down[0])*1.27 + abs(down[1])*.35 + abs(down[2])*.48)
    floor_limit=-1.16+box_depth
    under_box.location=(-.94-.18*age-.10*max(0,age-2.6)**2, max(floor_limit,1.78-.40*age), -1.48-.04*age)
    for i,(particle,(x,y,z),speed) in enumerate(particles):
        particle.location=(x+.12*math.sin(age*1.92+i),-.75+(y+.75+age*speed)%3.56,z)
    for i,(part,(x,y,z),speed) in enumerate(drifting_toys):
        part.location=(x+.20*math.sin(age*1.13+i),-1.12+(y+1.12-age*speed)%3.7,z+.07*math.sin(age*1.47+i))
        part.rotation_euler=(.43*age+i,1.8+.35*age,.65*age+i)
    for name,model in under_props.items():
        hide_group(model,False)
    objects={'little_flippers':('flipper',15.98,(-.27,.83,.59),(.10,.70,.68)),
             'little_vests':('vest',17.43,(.25,.70,.60),(.07,.57,.66)),
             'octopus_underwater':('octopus',18.79,(.15,.88,.55),(-.12,.64,.72))}
    if beat in objects:
        name,start,initial,finish=objects[beat]
        elapsed=t-start
        model=under_props[name]
        model.location=blend_vec(initial,finish,clamp01(elapsed/2.28))
        model.scale=(5.6,)*3
        model.rotation_euler=(.62+.45*math.sin(1.47*elapsed), .98*elapsed-.54, .25+.31*elapsed)
        hide_group(model,True)
    elif beat=='scuba_shop':
        for i,model in enumerate(under_props.values()):
            elapsed=t-21.49
            model.scale=(4.7,)*3
            model.location=(-.49+i*.45+.05*math.sin(elapsed*1.9+i),.66+.15*math.sin(elapsed*1.7+i),.33-i*.10)
            model.rotation_euler=(.76+elapsed*.44+i*.25,elapsed*.67,.27*math.sin(elapsed+i))
            hide_group(model,True)


def discovery_time(beat,t):
    if beat=='hook':
        return 33.82+1.00*t
    if beat=='beach_intro':
        return 33.02+.53*(t-4.10)
    if beat=='tease':
        return 37.01+.61*(t-5.70)
    return t


DISCOVERY={'hook','beach_intro','tease','stones','tumble','lift','eight_arms'}
HELD_FINDS={'litter':(27.96,.019),'flipper':(29.63,.008),
            'flower':(30.82,.008),'broom':(31.84,.008)}
ACTOR_POS=(-.365,-.006,.47)


def move_beach(beat,t):
    global active_grip, active_hand_turn
    active_grip=None
    active_hand_turn=(0,0,0)
    hide_group(coast_grid,beat!='wash')
    hide_group(shore_foam,beat!='wash')
    if beat!='wash':
        deform_wave(coast_grid,coast_waves,t)
        wave_edge(shore_foam,coast_waves,t,-2.68+.23*math.sin(t*1.9),10,.08)
    show_stones=beat in DISCOVERY
    hide_group(cover,show_stones)
    hide_group(second_pebble,show_stones)
    hide_group(hero,show_stones)
    hide_group(bag,beat=='litter')
    for name, (_,model) in find_data.items():
        hide_group(model,name==beat or (name=='washed' and beat=='wash'))
    hide_group(wash_water,beat=='wash')
    hide_group(wash_foam,beat=='wash')
    if beat=='wash':
        deform_wave(wash_water,swash,t)
        wave_edge(wash_foam,swash,t,.29-.59*progress(t,24.50,26.27)-.19,8.0,.045)
        base,model=find_data['washed']
        u=progress(t,24.28,25.06)
        model.location=(base[0]+.05*(1-u),.028-.030*u+.023*math.sin(math.pi*u),base[2]+.08*(1-u))
        model.rotation_euler=(.23*(1-u),.29+1.2*(1-u),-.18*(1-u))
        return
    if beat in HELD_FINDS:
        base,model=find_data[beat]
        touch,height=HELD_FINDS[beat]
        lift=progress(t,touch+.11,touch+.82)
        if beat=='litter':
            model.location=path_point(t,[(touch,base),(touch+.44,(-.081,.359,.654)),
                                         (touch+1.0,(.24,.310,.235)),(touch+1.20,(.24,.233,.235))])
            release=progress(t,touch+1.0,touch+1.20)
            hide_group(model,release<.96)
        else:
            model.location=blend_vec(base,(base[0]+.030,.295,base[2]+.037),lift)
        model.rotation_euler=(.10+lift*.46,.29+lift*.48,lift*-.17)
        reach=progress(t,touch-.32,touch)
        contact=model.location+Vector((0,height,.003))
        active_grip=blend_vec((base[0]-.04,.46,base[2]+.048),contact,reach)
        if beat=='litter' and t>touch+1.0:
            active_grip=blend_vec((.24,.329,.239),(.15,.45,.48),progress(t,touch+1.0,touch+1.41))
        return
    if not show_stones:
        return
    t=discovery_time(beat,t)
    push=progress(t,34.08,34.69)
    lower=progress(t,34.82,35.14)
    cover.location=blend_vec(cover_rest,(.355,.010,.880),push)
    cover.location.x+=.051*math.sin(math.pi*push)**.75
    cover.location.y+=.022*math.sin(math.pi*push)
    cover.rotation_euler=(.40*push,.36-.33*push,-.34*push)
    second_pebble.location=blend_vec(second_rest,(.032,.006,.628),lower)
    second_pebble.location.y+=.016*math.sin(math.pi*lower)
    second_pebble.rotation_euler=(.28*lower,-.49+.92*lower,-.43*lower)
    tumble=progress(t,35.84,36.38)
    lift=progress(t,37.38,38.30)
    rest_to_hand=path_point(t,[(37.38,landed),(37.71,(.207,.232,.784)),(38.30,(.060,.503,.792)),
                               (38.78,(.030,.524,.794)),(39.39,(.037,.528,.782)),
                               (40.63,(.023,.516,.792))])
    hero.location=blend_vec(buried,landed,tumble) if t < 37.38 else rest_to_hand
    hero.location.y+=.025*math.sin(math.pi*tumble)
    hero.rotation_euler=(.01*(1-tumble)-.23*math.sin(math.pi*tumble)+lift*.94,
                         -.52+1.10*tumble-lift*.26, lift*.14)
    a = (cover.location.x-.038,cover.location.y+.069,cover.location.z+.029)
    b = (second_pebble.location.x+.017,second_pebble.location.y+.045,second_pebble.location.z+.025)
    if t<34.70:
        active_grip=blend_vec((.124,.42,.79),a,progress(t,33.45,34.08))
    elif t<35.14:
        active_grip=blend_vec(a,b,progress(t,34.70,34.83))
    else:
        orient=hero.rotation_euler.to_matrix()
        contact=hero.location+orient @ Vector((0,.022,0))
        active_hand_turn=tuple(hero.rotation_euler) if t>=37.34 else (0,0,0)
        active_grip=path_point(t,[(35.14,b),(35.55,(.098,.305,.824)),(36.90,(.155,.303,.806)),
                                   (37.34,contact)]) if t<37.34 else contact


def actors(shot,t):
    beat=shot['beat']
    if beat in DISCOVERY:
        reference=discovery_time(beat,t)
        return [pose_actor('adam',ACTOR_POS,reference,[(33.0,'search',2.41),(36.28,'discover',2.83)],
                           scale=.81,samples=25, emission=.87,
                           weight_shifts=[(33.58,-.039,.24,.34),(35.84,.027,.21,.39),(37.41,.039,.23,.55)])]
    if beat in HELD_FINDS:
        touch,_=HELD_FINDS[beat]
        return [pose_actor('adam',ACTOR_POS,t,[(touch-.32,'gather',1.65)],
                           scale=.81,samples=25,emission=.87)]
    return []


def animated_props(shot,t):
    beat=shot['beat']
    area=shot['set']
    if area=='storm':
        animate_storm(beat,t)
    elif area=='under':
        animate_under(beat,t)
    elif area=='beach':
        move_beach(beat,t)
    else:
        settle=progress(t,43.73,44.14)
        shown.rotation_euler.z=0 if t<43.63 else -.023*(1-settle)
        shown.location.y=1.40 + (0 if t<43.63 else .021*(1-settle))


def attached_props(shot,t,hands):
    if shot['set']!='beach':
        return
    has_grip=active_grip is not None and (0,'shoulder') in hands
    hide_group(grip_root,has_grip)
    hide_group(pinch,has_grip)
    if has_grip:
        shoulder=hands[0,'shoulder']
        pinch.location=active_grip
        pinch.rotation_euler=active_hand_turn
        palm=pinch.location+pinch.rotation_euler.to_matrix() @ Vector((-.024,.018,.019))
        raised=progress(palm.y,.26,.47)
        pose_reaching_arm(grip_rig,shoulder,palm,(-.039+.058*raised,-.019-.15*raised,.065))
        grip_palm.hide_render=True

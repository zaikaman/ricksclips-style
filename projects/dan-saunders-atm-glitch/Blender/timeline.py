# Scene beats are timed to the original ElevenLabs take.
def shot(t, key, beat, start, end, fstop=4.6, roll=1.1):
    return {'time':t, 'set':key, 'beat':beat, 'from':start, 'to':end,
            'fstop':fstop, 'roll':roll}

SHOTS = [
    shot(0, 'street','hook', (.05,1.48,2.16,.04,1.18,.19,46), (-.62,1.48,2.31,.02,1.13,.24,47)),
    shot(1.40,'street','reveal', (-1.20,1.89,3.52,-.11,1.35,.12,47), (.87,1.77,3.16,.04,1.26,.24,43)),
    shot(3.10,'street','count', (.75,1.91,2.03,.34,1.40,.16,34), (.41,1.61,1.37,.36,1.40,.17,38)),
    shot(4.63,'street','payoff', (.23,1.54,1.93,-.02,1.29,.34,44), (-.84,1.57,2.51,-.07,1.27,.39,49)),
    shot(6.70,'street','town', (1.70,2.55,4.67,.37,2.00,-.23,46), (-.38,2.14,4.93,.16,1.68,-.07,48)),
    shot(9.62,'pub','shift', (-1.33,1.86,3.17,-.47,1.47,.20,42), (.22,1.78,2.77,-.05,1.42,.10,43)),
    shot(11.58,'pub','round', (.64,1.91,3.01,.28,1.43,.29,47), (-.14,1.66,2.85,.29,1.35,.36,47)),
    shot(13.73,'street','screen', (-.27,1.90,1.90,.32,1.34,.13,36), (.36,1.65,1.36,.38,1.43,.15,33)),
    shot(15.56,'street','cancelled', (.42,1.59,1.47,.36,1.29,.15,49), (.58,1.21,1.89,.18,1.10,.24,49)),
    shot(17.10,'street','walk', (-1.00,1.64,3.23,-.37,.99,.62,48), (-1.74,1.61,3.44,-1.14,.97,.65,47),5.3),
    shot(18.94,'pub','cash', (.69,1.91,2.46,-.06,1.18,.46,43), (.04,1.61,2.01,-.11,1.25,.44,44)),
    shot(20.96,'air','coast', (-4.0,3.4,8.21,-.62,.97,.11,46), (-1.5,2.81,6.79,.09,1.12,.17,44)),
    shot(23.08,'air','flyby', (-1.9,2.42,7.49,.30,1.30,.25,49), (2.11,2.51,7.48,.82,1.23,.11,49)),
    shot(24.50,'cabin','toast', (.29,1.52,4.24,0,1.04,.43,65), (-.23,1.58,4.17,0,1.09,.44,64),5.6),
    shot(26.24,'cabin','invoice', (-.28,2.19,1.64,0,.95,.60,44), (.12,1.96,1.54,0,.86,.59,42),5.6),
    shot(28.48,'cabin','rent', (-.78,1.99,1.84,-.46,.96,.88,42), (-.55,1.78,1.69,-.47,.87,.88,38),5.6),
    shot(29.92,'cabin','cars', (.33,1.96,1.84,-.06,.97,.88,48), (.21,1.79,1.75,0,.87,.88,43),5.6),
    shot(30.89,'cabin','tuition', (.68,2.13,2.01,.31,.97,.87,50), (.64,1.89,1.83,.35,.87,.88,46),5.6),
    shot(32.84,'room','dream', (.56,1.76,3.54,-1.13,.90,1.17,45), (.06,1.66,3.35,-1.15,.89,1.18,44),5.6),
    shot(34.23,'hall','nightmare', (1.59,1.41,3.57,.08,1.16,-.10,42), (-.25,1.40,3.06,-.19,1.30,-.12,43)),
    shot(35.98,'hall','at_door', (-.30,1.41,2.76,-.13,1.17,-.49,39), (.51,1.54,2.33,-.05,1.27,-.47,39)),
    shot(37.22,'room','wake', (.02,1.64,3.39,-1.15,.91,1.18,44), (.47,1.62,3.42,-1.15,.90,1.18,44),5.6),
    shot(38.15,'hall','ring', (1.06,1.35,.70,.51,1.045,-.459,30), (.76,1.27,.44,.51,1.045,-.459,30)),
    shot(39.35,'hall','towels', (.26,1.56,2.75,.97,1.33,-.04,41), (1.19,1.59,2.54,.93,1.26,.02,39)),
    shot(41.65,'room','call', (-.51,1.72,2.73,.33,1.35,.41,40), (.51,1.81,2.50,.35,1.36,.40,42)),
    shot(43.91,'room','years', (.48,1.51,1.73,-.12,.88,.75,42), (-.37,1.23,1.65,-.12,.86,.75,39)),
    shot(45.29,'room','waiting', (1.12,1.52,2.68,.53,1.32,.10,48), (.36,1.52,2.47,.56,1.34,.10,44)),
    shot(46.67,'tv','broadcast', (-1.53,1.85,3.52,.23,1.42,.33,49), (.13,1.83,3.25,.38,1.37,.31,47)),
    shot(48.19,'tv','on_air', (.78,1.81,2.75,.07,1.20,.43,40), (.31,1.67,2.31,-.03,1.31,.36,40)),
    shot(50.15,'cell','sentence', (1.64,1.83,4.04,.21,1.43,-.11,47), (.63,1.73,3.60,.20,1.39,-.08,45)),
    shot(52.31,'cell','inside', (-.66,1.60,3.27,.26,1.22,-.36,44), (.17,1.57,3.11,.23,1.27,-.41,42)),
    shot(54.08,'cell','listen', (.25,1.69,2.75,.37,1.27,-.42,38), (-.63,1.72,2.83,.18,1.30,-.42,41)),
    shot(56.01,'cell','slam', (-.62,1.54,2.52,.16,1.25,-.12,45), (.24,1.51,2.33,.19,1.19,-.11,44)),
]

REVIEW_TIMES = [(t,label) for t,label in (
    (.22,'Cash payout begins'),(.48,'Hand grips banknote'),(1.07,'Cash clears dispenser'),
    (15.14,'Cancellation screen lights'),(15.63,'Dan grips the second payout'),
    (17.39,'First shoe plants'),(17.75,'Second shoe plants'),(18.11,'Third shoe plants'),
    (18.47,'Fourth shoe plants'),(19.42,'Banknotes come to rest on the bar'),
    (25.3,'Both passengers seated with their feet planted'),
    (26.56,'Invoice lands on the tabletop'),(28.96,'Rent bill lands'),
    (30.30,'Key tag lands in its own space'),(31.36,'Tuition bill lands clear of keys and glasses'),
    (33.34,'Dan dozes on the bed edge'),
    (37.47,'Dan startles with both feet planted'),(38.35,'Button depresses'),(40.40,'Towels lift'),
    (42.52,'Phone reaches ear'),(56.55,'Cell gate starts sliding'),(57.45,'Gate reaches stop'),
)]

def beat(t, a, b):
    return gradual((t-a)/(b-a))

def pose(who, action, x, y, z, progress, scale=1, lean=0, seated=False, yaw=0):
    stage = round(clamp01(progress)*11)
    return {'card':f'{who}-{action}-{stage}', 'pos':(x,y,z), 'scale':scale,
            'lean':lean, 'seated':seated, 'yaw':yaw}

def actors(shot, t):
    key = shot['beat']
    q = clamp01((t-shot['time'])/1.46)
    if key in ('hook','reveal','screen','cancelled'):
        return [pose('dan','reach',-.35,0,.43,beat(t,.26,1.22) if t<2 else beat(t,14.2,16.5),lean=-.049)]
    if key in ('count','payoff','town'):
        return [pose('dan','rich',-.37,0,.46,beat(t,2.8,5.65),lean=-.045)]
    if key == 'walk':
        phase,x,y = walking_body(t)
        camera = stage.camera.location
        yaw = -.27-.88*math.atan2(camera.x-x,-camera.y-.77)
        return [pose('dan','walk',x,y,.77,(phase*.5)%1,seated=True,yaw=yaw)]
    if key in ('shift','round','cash'):
        return [
            pose('dan','shift',-.73,0,-.04,q,1.01,lean=-.035),
            pose('friend','cheer',.47,0,.90,beat(t,11.72,13.38) if key!='cash' else q,.91),
            pose('guest','react',1.06,0,.73,q,.81,yaw=-.10)]
    if key in ('toast','invoice','rent','cars','tuition'):
        camera = stage.camera.location
        return [pose(who,act,x,cabin_seat_top-.448,cabin_hip_depth,q,seated=True,
                     yaw=-.88*math.atan2(camera.x-x,-camera.y-cabin_hip_depth))
                for (who,act),x in zip((('dan','toast' if key=='toast' else 'pay'),('friend','fly')),cabin_seats)]
    if key in ('dream','wake'):
        action = 'doze' if key=='dream' else 'wake'
        progress = beat(t,33.02,34.02) if key=='dream' else beat(t,37.34,37.66)
        # Plant the card at the quilt support and lock its orientation to
        # the 3D thighs. A camera-facing pivot would shift their join.
        camera = stage.camera.location
        yaw = -.88*math.atan2(camera.x-bed_x,-camera.y-bed_hip_depth)
        return [pose('dan',action,bed_x,bed_quilt_top-.448,bed_hip_depth,
                     progress,seated=True,yaw=yaw)]
    if key in ('nightmare','at_door'):
        return [pose('guard','wait',x,0,z,beat(t,34.23,37.05),scale,yaw=-x*.12)
                for x,z,scale in [(-.92,-.35,1.09),(.12,-.10,1.12),(.93,.33,1.04)]]
    if key == 'ring':
        return [pose('porter','knock',1.02,0,-.21,beat(t,38.18,38.42),1.0,yaw=-.13)]
    if key == 'towels':
        return [pose('porter','offer',.99,0,.06,q,.99,yaw=-.16)]
    if key == 'call':
        return [pose('dan','admit',.39,0,.43,beat(t,42.05,42.54),lean=.03)]
    if key in ('years','waiting'):
        return [pose('dan','listen',.52,0,.40,beat(t,44.0,46.39),lean=-.04)]
    if key in ('broadcast','on_air'):
        return [
            pose('dan','speak',-.09,.22,.14,.22+.67*math.sin(t*6.8)**2,1.02,seated=True),
            pose('anchor','read',.99,.23,.10,q,1.0,seated=True)]
    if shot['set']=='cell':
        return [pose('dan','cell',.33,0,-.36,beat(t,55.94,57.50),1.02)]
    return []

def walking_body(t):
    phase = min(4,max(0,(t-17.1)/.36))
    # One step advances the root by .245 m. The feet take turns holding still.
    return phase,-.33-.245*phase,.012+.018*math.sin(math.pi*phase)**2


def position_leg_segment(segment,a,b):
    axis = b-a
    segment.location = (a+b)*.5
    segment.scale.y = axis.length
    segment.rotation_quaternion = axis.to_track_quat('Y','Z')


def plant_walking_feet(t):
    phase,x,y = walking_body(t)
    step = min(3,int(phase))
    for i,(thigh,shin,shoe,shadow) in enumerate(walk_feet):
        base = (-.205,-.449)[i]-.49*((step+1-i)//2)
        swing = clamp01((phase-step)/.80) if step%2==i else 0
        lift = .116*math.sin(math.pi*swing)**2
        shoe_x = base-.49*gradual(swing)
        z = .77+(-.078,.078)[i]
        hip = Vector((x+(.065,-.065)[i],y+.655,.77+(-.019,.019)[i]))
        ankle = Vector((shoe_x+.033,.031+lift,z))
        knee = (hip+ankle)*.5+Vector((-.054-.07*swing*(1-swing),.008,0))
        position_leg_segment(thigh,hip,knee)
        position_leg_segment(shin,knee,ankle)
        shoe.location = (shoe_x,.019+lift,z)
        shadow.location = (shoe_x,.003,z)
        shadow.scale = (1-.44*lift/.116,1-.44*lift/.116,1)


def drop_receipt(item,size,x,depth,t,start,fall):
    # One fixed X lane per prop. Offset the center by the rotated half-height
    # so the lowest paper edge touches the table at the end of the fall.
    phase = clamp01((t-start)/fall)
    tilt = .23*(1-phase)
    lowest_edge = .5*(size[1]*math.sin(tilt)+size[2]*math.cos(tilt))
    height = .24*(1-phase*phase)
    if t<start:
        height += min(.76,(start-t)*4.8)
    item.location = (x,cabin_table_top+lowest_edge+height,depth)
    item.rotation_euler = (-math.pi/2+tilt,0,0)


def animated_props(shot, t):
    key=shot['beat']
    if shot['set']=='street':
        count = key in ('count','payoff') and t>=4.22
        hide_group(atm_count,count)
        hide_group(atm_ready,not count and key not in ('screen','cancelled'))
        hide_group(atm_error,key in ('screen','cancelled') and t>=15.14)
        if key=='screen' and t<15.14:
            hide_group(atm_ready,True)
        for i, drop in enumerate(rain):
            drop.location.y = .09 + ((i*.456-t*(2.8+(i%5)*.14))%2.7)
        hide_group(note_atm,key in ('hook','reveal','payoff','cancelled','walk'))
        hide_group(walk_legs,key=='walk')
        if key=='walk':
            plant_walking_feet(t)
        hide_group(arm_atm[0],key in ('hook','reveal','screen','cancelled'))
        if key=='walk':
            note_atm.location = (-.08-.88*clamp01((t-17.1)/1.46), .74,.62)
            note_atm.rotation_euler = (.16,.29,-.22)
    if shot['set']=='pub':
        for i, cash in enumerate(bar_cash):
            hide_group(cash,key=='cash')
            travel = .09*(1-beat(t,19.16,19.42))
            cash.location = (-.37+i*.105+travel,1.1325+i*.006,.440+i*.008)
            cash.rotation_euler = (-math.pi/2,.12*i,0)
    if shot['set']=='air':
        p=beat(t,20.85,25.06)
        jet.location = (-1.06+2.20*p,1.22+.24*p,.20+.21*p)
        jet.rotation_euler = (-.13+.18*p,-.15+.3*p,.06+.07*math.sin(p*math.pi))
    if shot['set']=='cabin':
        hide_group(flight_cost,key!='toast')
        drop_receipt(flight_cost,cabin_invoice_size,0,cabin_invoice_depth,t,26.28,.28)
        active = ('rent','cars','tuition')
        show = active.index(key) if key in active else -1
        for i, prop in enumerate(bills):
            hide_group(prop,i<=show)
            drop_receipt(prop,cabin_bill_size,cabin_bill_x[i],cabin_card_depth,t,
                         (28.68,30.02,31.08)[i],.28)
    if shot['set']=='hall':
        hide_group(towels,key=='towels')
        hide_group(arm_bell[0],key=='ring')
        bell.location.z = -.483-.006*(beat(t,38.28,38.35)-beat(t,38.40,38.56))
    if shot['set']=='room':
        hide_group(bed_legs,key in ('dream','wake'))
        hide_group(phone,key=='call')
        hide_group(calendar,key=='years')
        calendar.location = (-.12,nightstand_top+calendar_half_height,.75)
        calendar.rotation_euler.y = .19*(1-beat(t,44.10,44.80))
    if shot['set']=='tv':
        camera_rig.rotation_euler.y = .18+.13*beat(t,46.67,49.8)
        tally.scale.y = 1+.12*math.sin(t*8.)
    if shot['set']=='cell':
        progress = beat(t,56.54,57.40)
        recoil = .019*(beat(t,57.40,57.44)-beat(t,57.44,57.56))
        gate.location.x = lerp_value(gate_open_x,gate_closed_x,progress)+recoil

def mask_card_legs(slot,cut_row):
    _, _, image, shader = slot
    tree = shader.id_data
    trim = tree.nodes.get('Actor leg trim')
    if trim is None and cut_row is not None:
        # Retain the drawn torso and hips up to the handoff to 3D legs.
        uv = tree.nodes.new('ShaderNodeTexCoord')
        components = tree.nodes.new('ShaderNodeSeparateXYZ')
        cutoff = tree.nodes.new('ShaderNodeMath')
        cutoff.operation = 'GREATER_THAN'
        cutoff.name = 'Actor hip cutoff'
        trim = tree.nodes.new('ShaderNodeMath')
        trim.name = 'Actor leg trim'
        trim.operation = 'MULTIPLY'
        tree.links.new(uv.outputs['UV'],components.inputs[0])
        tree.links.new(components.outputs['Y'],cutoff.inputs[0])
        tree.links.new(image.outputs['Alpha'],trim.inputs[0])
        tree.links.new(cutoff.outputs[0],trim.inputs[1])
        tree.links.new(trim.outputs[0],shader.inputs['Alpha'])
    if trim is not None:
        trim.mute = cut_row is None
        if cut_row is not None:
            tree.nodes['Actor hip cutoff'].inputs[1].default_value = 1-cut_row/1460


def attached_props(shot,t,hands):
    key = shot['beat']
    trim_rows = {0:1007} if key=='walk' else {}
    if key in ('dream','wake'):
        trim_rows = {0:1142}
    if shot['set']=='cabin':
        trim_rows = {0:1142,1:1142}
    for index, slot in enumerate(stage.slots):
        mask_card_legs(slot,trim_rows.get(index))
    if key in ('hook','reveal','screen','cancelled') and (0,'shoulder') in hands:
        shoulder=hands[0,'shoulder']
        payout = key in ('hook','reveal')
        event = 0 if payout else 15.15
        approach = beat(t,event-.02,event+.48)
        retract = beat(t,event+.48,event+1.15)
        mouth = Vector((.364,.844,.210 + .054*beat(t,event+.08,event+.40)))
        resting = shoulder + Vector((.105,-.40,.082))
        withdrawn = shoulder + Vector((.27,-.21,.22))
        grip = resting.lerp(mouth,approach).lerp(withdrawn,retract)
        if key=='reveal':
            grip=withdrawn + Vector((-.033,.12*beat(t,1.43,2.72),.024))
        if key=='screen':
            grip = shoulder + Vector((.23,-.17,.08))
        pose_reaching_arm(arm_atm,shoulder,grip,(.045,-.08,.15))
        note_atm.location = (grip.x-.059,grip.y,grip.z-.003) if t>=event+.48 else (.305,.844,.150+.114*beat(t,event+.04,event+.48))
        note_atm.rotation_euler=(math.pi*.5*(1-retract),.29*retract,-.16*retract)
    if key=='walk' and (0,'R') in hands:
        note_atm.location = hands[0,'R']+Vector((.015,-.024,.027))
    if key=='payoff' and (0,'R') in hands:
        note_atm.location = hands[0,'R']+Vector((.020,.014,.029))
        note_atm.rotation_euler = (.08,.16,-.19)
    if key=='ring' and (0,'shoulder') in hands:
        shoulder=hands[0,'shoulder']
        approach=beat(t,38.18,38.35)-beat(t,38.49,38.81)
        contact=Vector((.51,1.04,bell.location.z+.034))
        rest=shoulder+Vector((-.095,-.36,.055))
        pose_reaching_arm(arm_bell,shoulder,rest.lerp(contact,approach),(-.07,-.102,.11))
    if key=='towels' and all((0,side) in hands for side in ('L','R')):
        mid=(hands[0,'L']+hands[0,'R'])*.5
        towels.location=mid+Vector((0,-.025,.085))
        towels.rotation_euler.y=.07
    if key=='call' and (0,'R') in hands:
        phone.location=hands[0,'R']+Vector((.012,.046,.029))
        phone.rotation_euler.z=-.28-.16*beat(t,42.05,42.54)

def accent_at(shot,t,keys):
    if shot['beat']=='slam':
        strike=math.exp(-((t-57.43)/.123)**2)
        keys[0]+=.061*math.sin((t-57.41)*84)*strike
        keys[1]+=.059*math.cos((t-57.41)*71)*strike
    return keys


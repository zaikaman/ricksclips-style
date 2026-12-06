"""Camera and performance timed to the edited ElevenLabs take."""


def shot(beat, area, frame, entrance, exit, *, fstop=7.0, roll=.60, drift=.36):
    return {'beat': beat, 'set': area, 'time': frame / 30., 'from': entrance,
            'to': exit, 'fstop': fstop, 'roll': roll, 'drift': drift}


SHOTS = [
    shot('The catch jumps', 'funeral_home', 0,
         (.92,1.29,1.63, .54,1.169,1.075,39), (.69,1.36,1.49, .53,1.18,1.08,34)),
    shot('The undertaker turns', 'funeral_home', 22,
         (1.39,1.61,2.35, .77,1.40,1.06,60), (1.02,1.73,2.13, .78,1.36,1.09,52)),
    shot('Something is inside', 'funeral_home', 52,
         (-.96,1.37,2.27, .23,1.19,.86,58), (-.63,1.57,2.11, .14,1.19,.90,52)),
    shot('The undertaker lifts the lid', 'funeral_home', 79,
         (1.43,1.61,2.26, .35,1.34,.96,56), (1.10,1.93,2.21, .21,1.49,.78,51)),
    shot('An old man opens his eyes', 'funeral_home', 115,
         (-.91,2.28,1.80, -.51,1.00,.91,41), (-.51,2.11,1.58, -.53,.99,.99,38)),
    shot('His first day alive', 'funeral_home', 175,
         (-1.64,2.49,2.13, -.38,1.10,.90,51), (-1.37,2.52,1.91, -.40,1.08,.92,47)),
    shot('Stamped with today’s date', 'ward', 198,
         (1.19,1.56,1.78, .82,.855,1.12,37), (1.01,1.48,1.62, .82,.85,1.10,33)),
    shot('One birthday candle', 'ward', 227,
         (1.08,1.15,1.96, .65,1.02,1.18,42), (.78,1.14,1.76, .66,1.04,1.23,37)),
    shot('He gets younger', 'ward', 258,
         (1.42,1.78,2.70, .05,1.20,.81,55), (.88,1.58,2.35, -.01,1.22,.79,49)),
    shot('Two aides at the bed', 'ward', 287,
         (-.81,1.69,2.46, -.32,1.10,.64,60), (-.47,1.55,2.33, -.34,1.09,.69,56)),
    shot('Up from the mattress', 'ward', 330,
         (-1.18,1.26,2.30, -.39,.98,.88,60), (-.86,1.43,2.09, -.38,.99,.89,59)),
    shot('A wheelchair lands on its casters', 'corridor', 367,
         (-.84,.47,1.71, -.76,.29,.95,43), (-.60,.53,1.51, -.71,.29,.97,39)),
    shot('He takes the handles', 'corridor', 393,
         (.12,1.36,2.45, -.89,1.09,.93,69), (.57,1.55,2.38, -.34,1.07,.89,66)),
    shot('He pushes another patient', 'corridor', 430,
         (1.03,1.42,2.55, -.04,1.04,.89,61), (1.35,1.57,2.66, .49,1.10,.89,59)),
    shot('An envelope at breakfast', 'kitchen', 459,
         (.53,1.21,1.96, -.08,.87,1.08,48), (.31,1.35,1.67, -.12,.865,1.10,43)),
    shot('First payday', 'kitchen', 482,
         (.72,1.62,2.30, -.20,1.21,.74,54), (.45,1.55,2.16, -.25,1.24,.75,51)),
    shot('Pension check', 'kitchen', 499,
         (-.51,1.43,1.64, -.16,.865,1.0,38), (-.34,1.41,1.58, -.16,.865,.95,37)),
    shot('His first paycheck sinks in', 'kitchen', 515,
         (-.02,1.51,2.20, -.28,1.29,.70,48), (-.29,1.50,1.99, -.30,1.31,.72,45)),
    shot('The driver reaches for the lever', 'cab', 527,
         (-1.15,1.78,2.42, -.23,1.37,.71,60), (-.68,1.71,2.24, -.13,1.35,.72,57)),
    shot('Braking for the platform', 'cab', 567,
         (.80,1.42,1.88, .32,1.12,.87,44), (.57,1.46,1.66, .31,1.14,.85,40)),
    shot('The station rushes past', 'cab', 599,
         (-.79,1.83,2.10, .09,1.63,-.36,55), (-.46,1.75,1.88, .28,1.55,-.41,49)),
    shot('The driver calls the next stop', 'cab', 630,
         (.57,1.75,2.11, -.28,1.45,.53,53), (.04,1.65,1.96, -.30,1.45,.59,47)),
    shot('He hands back his keys', 'depot', 669,
         (.76,1.51,2.45, .06,1.17,.81,62), (.54,1.39,2.25, -.04,1.13,.88,57)),
    shot('A brass ring slides to a stop', 'depot', 695,
         (.18,1.32,1.71, -.15,.916,1.05,43), (-.17,1.26,1.57, -.34,.916,1.04,38)),
    shot('Now he is in railway college', 'college', 717,
         (1.24,1.76,2.61, .05,1.21,.76,59), (.79,1.68,2.47, .02,1.25,.71,54)),
    shot('He sees inside the train', 'college', 746,
         (-.50,1.40,1.97, .13,1.01,.99,43), (-.23,1.49,1.86, .23,1.01,1.02,40)),
    shot('A few birthdays go by', 'school', 778,
         (.97,1.69,2.55, -.04,1.01,.78,51), (.62,1.59,2.32, -.07,.99,.81,47)),
    shot('The blocks split into two rows', 'school', 810,
         (-.60,1.11,1.79, -.02,.65,1.01,48), (-.25,1.26,1.69, -.04,.65,1.06,43)),
    shot('He counts on both hands', 'school', 843,
         (.43,1.46,1.96, -.095,1.08,.70,52), (.03,1.41,1.81, -.11,1.08,.71,50)),
    shot('The light switch is too high', 'hall', 886,
         (1.04,1.40,1.26, .29,1.04,-.68,55), (.76,1.40,1.10, .31,1.09,-.74,50)),
    shot('He climbs the chair', 'hall', 917,
         (1.02,.67,.89, .32,.56,-.42,56), (.71,.86,.80, .35,.72,-.49,54)),
    shot('The hall goes dark', 'hall', 939,
         (.87,1.55,.88, .33,1.35,-.72,55), (.71,1.49,.77, .34,1.39,-.79,47)),
    shot('One night in the nursery', 'nursery', 961,
         (1.59,1.66,2.60, .02,1.05,.74,60), (1.14,1.50,2.25, -.16,1.05,.73,53)),
    shot('He cannot ask to be picked up', 'nursery', 1000,
         (-.57,1.38,1.86, -.25,1.04,.70,44), (-.28,1.39,1.73, -.22,1.04,.72,40)),
    shot('A little hand reaches between the bars', 'nursery', 1045,
         (.25,1.13,1.66, .06,.94,1.06,42), (.09,1.17,1.57, .05,.95,1.08,38)),
    shot('He holds a finger', 'nursery', 1105,
         (.51,1.17,1.68, .05,.95,1.08,38), (.22,1.22,1.60, .058,.98,1.09,37)),
    shot('He falls asleep', 'nursery', 1159,
         (.11,1.40,1.77, -.22,1.05,.77,41), (-.19,1.37,1.69, -.22,1.03,.78,38)),
]

REVIEW_TIMES = [(.12, 'First lid knock'), (2.74, 'Palm closes around the handle'),
                (3.08, 'Lid clears the rim'), (3.58, 'Lid reaches its stop'),
                (6.92, 'Intake stamp contacts the card'), (11.79, 'Aides support the lift'),
                (13.34, 'Wheelchair push handle grip'), (14.25, 'Wheel rotates under load'),
                (15.53, 'Envelope settles on table'), (16.88, 'Pension check clears envelope'),
                (19.21, 'Lever moves under the hand'), (23.41, 'Keys stop on the counter'),
                (25.04, 'Demonstration cover clears motor'), (27.46, 'Blocks stop on desk'),
                (30.81, 'Foot reaches the chair seat'), (31.42, 'Toggle reaches the stop'),
                (35.76, 'Baby palm reaches the crib gap'), (37.47, 'Baby hand meets the finger'),
                (38.53, 'Grip settles before sleep')]


def ramp(t, start, end):
    return gradual((t - start) / (end - start))


def funeral_cast(beat, t):
    if beat == 'The catch jumps':
        return []
    if beat in ('The undertaker turns', 'Something is inside'):
        return [pose_actor('undertaker', (.80,0,1.23), t, [(.72,'knock',1.13)],
                           samples=25, scale=1.06,
                           weight_shifts=[(.83,-.075,.17,.24)])]
    undertaker = pose_actor('undertaker', (.73,0,1.20), t, [(2.65,'lift',1.2)],
                            samples=25, scale=1.08, facing=-.16,
                            weight_shifts=[(2.66,.08,.26,.65)])
    elder = pose_actor('elder', (.52,1.09,.73), t, [(4.17,'awake',1.36)],
                       samples=25, scale=.77, facing=.10, roll=math.pi / 2, no_shadow=True)
    return [undertaker, elder]


def cue(name, action, position, t, begin, span, **settings):
    return pose_actor(name, position, t, [(begin,action,span)], samples=25, **settings)


def chair_location(t):
    return -.54 + 1.32 * ramp(t,13.40,15.24)


def actors(shot, t):
    area, beat = shot['set'], shot['beat']
    if area == 'funeral_home':
        return funeral_cast(beat,t)
    if area == 'ward':
        if beat in ('Stamped with today’s date', 'One birthday candle'):
            return []
        if beat == 'He gets younger':
            return [cue('elder','birthday',(-.33,.375,.93),t,8.62,.78,scale=.94,seated=True),
                    cue('nurse','help',(.81,0,.73),t,8.80,.52,scale=.93)]
        lift = ramp(t,10.99,12.04)
        return [cue('elder','recover',(-.40,.401-.16*lift,.91+.14*lift),t,10.49,1.59,
                    scale=.89,seated=True,facing=-.14),
                cue('aide','lift',(-.98,0,1.03),t,10.51,.65,scale=.93,facing=.09),
                cue('nurse','lift',(.29,0,1.03),t,10.88,.72,scale=.97,facing=-.10)]
    if area == 'corridor':
        x = chair_location(t)
        passenger = cue('nurse','ride',(x + .055,.34,.81),t,13.60,.83,scale=.75,seated=True)
        walk_time = 13.40 + 1.84 * ramp(t,13.40,15.24)
        push = walk_actor('retired','push',(-1.20,0,.87),(.12,0,.87),walk_time,
                          onset=13.40,duration=1.84,cycles=1.7,scale=.88,facing=.44)
        return [passenger,push] if t >= 13.07 else [passenger]
    if area == 'kitchen':
        return [cue('retired','check',(-.31,.08,.67),t,15.92,1.63,scale=.91,seated=True)]
    if area == 'cab':
        return [cue('driver','control' if t < 20.64 else 'stop',(-.33,.21,.47),t,
                    17.76 if t < 20.64 else 20.83,2.17 if t < 20.64 else 1.23,scale=.97)]
    if area == 'depot':
        return [cue('driver','handoff',(.46,0,.68),t,22.35,.84,scale=.94),
                cue('aide','help',(-.72,0,.73),t,23.07,.52,scale=.89)]
    if area == 'college':
        return [cue('student','learn',(.48,0,.77),t,24.23,1.51,scale=.95),
                cue('instructor','teach',(-.65,0,.71),t,24.52,.63,scale=.91)]
    if area == 'school':
        return [cue('kid','count',(-.11,.10,.69),t,26.74,2.55,scale=.91),
                cue('aide','help',(-1.45,0,.10),t,26.83,1.11,scale=.84)]
    if area == 'hall':
        climb = ramp(t,30.34,30.91)
        approach = ramp(t,29.57,30.28)
        return [cue('kid','switch',(.25-.07*approach,.458*climb,-.12-.34*approach),t,30.28,1.53,
                    scale=.68,facing=-.12)]
    caregiver = cue('instructor','comfort',(.68-.07*ramp(t,33.1,34.2),0,1.03),t,32.7,1.65,
                    scale=.89, facing=-.29)
    action = 'reach' if t < 38.95 else 'sleep'
    infant = cue('baby',action,(-.22,.51,.72),t,33.04 if action == 'reach' else 38.95,
                 4.69 if action == 'reach' else .71,scale=.58,seated=True)
    return [infant,caregiver]


def funeral_props(t):
    knock = math.sin(t * 34 + .8) ** 2 * (.029 * (1 - ramp(t,.49,.78)))
    knock += .028 * (ramp(t,1.09,1.145) - ramp(t,1.16,1.24))
    knock += .057 * (ramp(t,1.92,1.99) - ramp(t,2.03,2.17))
    coffin_lid.rotation_euler.x = -knock - 1.33 * ramp(t,2.75,3.58)
    coffin_catch.rotation_euler.x = -.47 * ramp(t,2.58,2.72) + knock * 5


def animated_props(shot, t):
    area = shot['set']
    if area == 'funeral_home':
        funeral_props(t)
    elif area == 'ward':
        strike = ramp(t,6.66,6.92) - ramp(t,6.98,7.28)
        stamp.location.y = .965 - .111*strike
        hide_group(stamp, t < 7.53)
        birthday = 7.53 <= t < 9.54
        hide_group(cupcake, birthday)
        hide_group(flame, birthday and t < 8.92)
        cupcake.location.x = -.36 + .155*ramp(t,7.56,8.05)
        flame.scale.y = .023*(.88+.18*math.sin(21*t))
    elif area == 'corridor':
        chair.location.x = chair_location(t)
        chair.location.y = .034 * (1-ramp(t,12.2,12.46))
        for wheel in chair_wheels:
            wheel.rotation_euler.z = -(chair.location.x+.54)/.288
    elif area == 'kitchen':
        arrival = ramp(t,15.26,15.55)
        envelope.location = (-.54+.26*arrival,.821+.11*(1-arrival),.17-.05*arrival)
        envelope.rotation_euler = (0,.24*(1-arrival),-.25*(1-arrival))
        pull = ramp(t,16.51,17.06)
        pension.location = (0,.018,-.29*pull)
        hide_group(pension, t >= 16.48)
    elif area == 'cab':
        brake.rotation_euler.z = .48 - .93*ramp(t,19.08,19.65)
        passing_platform.location.x = 4.6-max(0,t-17.4)*2.1+1.13*ramp(t,19.62,20.3)
    elif area == 'depot':
        slide = ramp(t,23.04,23.47)
        keys.location.x = .55 - .91*slide
        keys.rotation_euler.y = -.25 + .61*slide
    elif area == 'college':
        model_panel.rotation_euler.x = -1.42*ramp(t,24.79,25.23)
    elif area == 'school':
        for i, block in enumerate(count_blocks):
            block.location.x = (i%5-2)*.14 + (.055 if i < 5 else -.071)*(1-ramp(t,26.85+i*.026,27.21+i*.026))
            block.rotation_euler.y = .22*(1-ramp(t,26.94+i*.029,27.25+i*.029))
    elif area == 'hall':
        step_chair.location.z = .18 - .68*ramp(t,30.02,30.37)
        switch.rotation_euler.x = -.28+.62*ramp(t,31.29,31.42)
        for fixture, energy in hall_lighting:
            fixture.energy = energy * (1 if t < 31.43 else .15)


def funeral_attachments(t, hands):
    shoulder = hands.get((0, 'shoulder'))
    hide_group(undertaker_arm[0], shoulder is not None)
    if shoulder is None:
        return
    grip = (coffin.location + coffin_lid.location + coffin_lid.rotation_euler.to_matrix()
            @ (coffin_lid_handle.location + Vector((.12,.015,.005))))
    rest = Vector((.54,.86,1.22))
    palm = rest.lerp(grip, ramp(t,2.58,2.74))
    pose_stick_arm(undertaker_arm, shoulder, palm, Vector((.13,-.10,.14)))


def attached_props(shot, t, hands):
    area = shot['set']
    if area == 'funeral_home':
        funeral_attachments(t,hands)
    elif area == 'ward':
        lift = ramp(t,10.99,12.04)
        for i, arm in enumerate(ward_arms,1):
            shoulder = hands.get((i,'shoulder'))
            hide_group(arm[0],shoulder is not None)
            if shoulder is not None:
                rest = shoulder + Vector((0,-.24,.025))
                support = Vector((-.40 + (.23 if i == 2 else -.23),.977-.14*lift,.98+.13*lift))
                palm = rest.lerp(support,ramp(t,10.38+i*.17,10.81+i*.13))
                pose_stick_arm(arm,shoulder,palm,Vector((0,-.09,.075)))
    elif area == 'corridor':
        shoulder = hands.get((1,'shoulder'))
        hide_group(push_arm[0], shoulder is not None)
        if shoulder is not None:
            palm = Vector((chair_location(t)-.36,.925,1.065))
            pose_stick_arm(push_arm, shoulder, palm, Vector((-.01,-.075,.095)))
    elif area in ('cab','depot','hall'):
        arm = {'cab':cab_arm,'depot':depot_arm,'hall':switch_arm}[area]
        shoulder = hands.get((0,'shoulder'))
        hide_group(arm[0],shoulder is not None)
        if shoulder is None:
            return
        rest = shoulder + Vector((.04,-.21,.07))
        if area == 'cab':
            contact = brake.location + brake.rotation_euler.to_matrix() @ Vector((0,.216,.019))
            progress = ramp(t,18.58,19.09) - ramp(t,20.08,20.6)
        elif area == 'depot':
            contact = keys.location + Vector((.008,.030,.010))
            progress = ramp(t,22.5,23.05) - ramp(t,23.40,23.60)
        else:
            contact = Vector((.43,1.368,-.951))
            progress = ramp(t,30.91,31.34)
        pose_stick_arm(arm,shoulder,rest.lerp(contact,progress),Vector((.075,-.08,.11)))
    elif area == 'nursery':
        baby_shoulder = hands[0,'shoulder']
        caregiver_shoulder = hands[1,'shoulder']
        toward_gap = ramp(t,35.16,35.76)
        grip = ramp(t,36.91,37.47)
        baby_palm = Vector((-.020+.119*toward_gap,.895+.049*grip,.79+.327*toward_gap))
        adult_palm = Vector((.36-.230*grip,.89+.138*grip,1.26-.092*grip))
        pose_stick_arm(baby_arm,baby_shoulder,baby_palm,Vector((.049,-.045,.02)))
        pose_stick_arm(comfort_arm,caregiver_shoulder,adult_palm,Vector((.06,-.10,.13)))
        comfort_finger.location = adult_palm + Vector((-.019,-.060,-.034))
        comfort_finger.rotation_euler = (.29,0,-.22)

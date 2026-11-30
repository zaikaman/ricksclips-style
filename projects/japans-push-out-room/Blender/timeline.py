"""Coverage timed to the supplied 59.324-second read."""

from pathlib import Path

NOTES = {
    "assignment": "Transfer folder",
    "paycheck": "Badge still active",
    "zero": "A desk with nothing on it",
    "warning": "The isolated door",
    "walk": "Past the occupied office",
    "door": "Grip and Staff Development reveal",
    "room": "Clock, then two seats",
    "phone": "Neighbor in the spare room",
    "six": "Direction from the doorway",
    "snacks": "The perk wears in",
    "neighbor": "Neighbor knows the vending schedule",
    "vend": "Vending machine payoff",
    "messages": "The inbox goes quiet",
    "replacement": "Someone else at the desk",
    "friday": "Same Friday check-in",
    "check": "Waiting for company",
    "morning": "Return to the spare room",
    "empty": "The second chair",
    "mug": "Only the mug ring",
    "ask": "Coworkers look away",
    "law": "Article 16",
    "pressure": "The room gets quieter",
    "forms": "Resignation paperwork",
    "end": "The clock outlasts the shift",
}


def camera(beat, area, *keys, aperture=4.25, roll=.42, focus=None):
    start = keys[0][0]
    return {
        'time':start, 'set':area, 'beat':beat, 'label':NOTES[beat],
        'fstop':aperture, 'roll':roll, 'focus_target':focus,
        'camera_keys':[(round(at-start,7),pose) for at,*pose in keys],
    }


SHOTS = [
    camera('assignment','active',
        (0.0,-.83,1.57,.29,-.77,1.19,-1.52,63),
        (.54,-.69,1.52,.14,-.70,1.13,-1.47,62),
        (1.13,-.52,1.49,-.02,-.58,1.18,-1.53,59),
        (1.62,-.27,1.58,-.14,-.50,1.37,-1.72,53),
        (2.10,-.14,1.59,-.19,-.45,1.43,-1.77,46),aperture=5.6),
    camera('paycheck','active',
        (2.10,.57,1.43,-.23, .22,.910,-1.21,34),
        (2.78,.34,1.40,-.19, .19,.903,-1.23,35),
        (3.16,.24,1.48,-.24, .11,.882,-1.20,37)),
    camera('zero','office',
        (3.16,-1.32,1.47,-.63,-.86,.84,-1.69,41),
        (3.55,-1.23,1.55,-.53,-.80,.88,-1.76,42),
        (4.39,-.98,1.62,-.41,-.74,.96,-1.80,44)),
    camera('warning','office',
        (4.39,-1.42,1.31,2.55, -.05,1.40,.053,49),
        (5.14,-1.07,1.36,2.22, .01,1.46,.051,46),
        (6.94,-.26,1.48,1.93, .02,1.56,.08,45)),
    camera('walk','active',
        (6.94,-1.29,1.36,2.38,-.82,1.02,-.70,62),
        (7.75,-.58,1.47,2.29,-.25,1.05,-.73,60),
        (8.49,.14,1.47,2.19,.30,1.04,-.77,60),
        (9.15,.80,1.49,2.05,.75,1.14,-.65,58),
        (9.56,1.28,1.60,2.00,.69,1.22,-.58,56),aperture=5.6),
    camera('door','office',
        (9.56,1.14,1.42,2.16,.40,1.17,.01,49),
        (10.06,.40,1.54,2.02,.38,1.07,.03,46),
        (10.69,.31,1.51,1.81,.24,1.18,-.23,45),
        (11.35,.33,1.47,1.40,-.06,1.49,-.61,43),
        (12.37,.04,1.57,1.29,-.08,1.46,-1.08,46),focus=(.04,1.09,-.15)),
    camera('room','office',
        (12.37,.23,2.12,-1.40,0,2.08,-3.65,29),
        (12.76,.37,2.03,-1.45,.05,2.02,-3.64,31),
        (13.20,.29,1.71,-.59,-.10,1.32,-2.99,62),
        (13.65,.39,1.58,.29,-.04,1.15,-2.40,74),
        (14.24,.31,1.54,.45,.04,1.08,-2.30,75),aperture=5.6),
    camera('phone','office',
        (14.24,1.71,1.64,-.43,.75,1.08,-2.14,46),
        (15.10,1.55,1.60,-.52,.78,1.07,-2.17,45),
        (16.44,1.41,1.54,-.58,.78,1.09,-2.19,46)),
    camera('six','office',
        (16.44,-.42,1.51,2.15,.38,1.18,.16,47),
        (17.10,-.34,1.55,2.02,.41,1.23,.05,46),
        (17.86,-.24,1.61,2.08,.19,1.31,-.26,49),
        (19.09,-.21,1.65,1.98,.07,1.36,-.58,47)),
    camera('snacks','office',
        (19.09,-1.57,1.62,-.52,-.84,1.13,-1.91,47),
        (19.74,-1.40,1.56,-.55,-.90,.99,-1.82,47),
        (20.58,-1.30,1.47,-.58,-1.03,.898,-1.63,43),
        (21.44,-1.12,1.56,-.49,-.88,1.12,-2.04,48)),
    camera('neighbor','office',
        (21.44,1.99,1.57,-.43,.01,1.12,-2.31,55),
        (22.30,1.63,1.54,-.46,.32,1.15,-2.28,53),
        (23.48,1.33,1.52,-.66,.57,1.10,-2.24,48),
        (24.78,1.28,1.46,-.80,.76,1.11,-2.13,44)),
    camera('vend','vending',
        (24.78,-.58,1.53,1.27,.24,1.19,-.22,52),
        (25.04,-.11,1.28,1.20,.34,.80,-.22,46),
        (25.39,.12,1.00,1.12,.32,.48,-.21,39),
        (26.24,.34,.90,1.22,.36,.44,-.19,42)),
    camera('messages','office',
        (26.24,-1.34,1.41,-.82,-.98,.894,-1.53,35),
        (26.70,-1.16,1.37,-.88,-.98,.894,-1.53,31),
        (27.26,-.98,1.36,-.92,-.98,.894,-1.52,30),
        (27.94,-.89,1.36,-.91,-.97,.894,-1.53,31),focus=(-.98,.899,-1.53)),
    camera('replacement','active',
        (27.94,1.86,1.48,.84,.32,1.18,-1.14,49),
        (28.57,1.32,1.58,.69,.25,1.18,-1.40,48),
        (29.29,.78,1.43,.35,.35,1.01,-1.29,43),
        (30.37,.49,1.49,.14,.42,.95,-1.36,41)),
    camera('friday','office',
        (30.37,1.36,1.49,.96,1.09,1.34,.123,39),
        (30.83,1.20,1.56,.84,1.10,1.34,.124,37),
        (31.28,1.05,1.52,.84,1.06,1.33,.121,38)),
    camera('check','office',
        (31.28,1.62,1.58,-2.51,.22,1.20,.105,48),
        (32.11,1.37,1.54,-2.29,.27,1.24,.07,47),
        (33.48,.98,1.57,-2.06,.18,1.18,-.24,47),
        (35.92,.65,1.60,-1.57,-.79,1.15,-2.02,52)),
    camera('morning','office',
        (35.92,-1.27,1.55,2.25,0,1.35,.065,49),
        (36.52,-.65,1.56,1.85,.03,1.38,-.18,46),
        (37.04,-.21,1.56,1.60,.14,1.39,-.42,47)),
    camera('empty','office',
        (37.04,1.12,1.67,-.34,-.16,1.06,-2.34,71),
        (37.53,1.39,1.61,-.47,-.18,1.10,-2.24,70),
        (38.19,1.69,1.56,-.81,.25,.95,-2.19,59),
        (38.79,1.87,1.54,-1.29,.72,.84,-2.07,49),aperture=5.6),
    camera('mug','office',
        (38.79,1.16,1.48,-.65,.77,.81,-1.48,34),
        (39.18,.94,1.52,-.68,.77,.814,-1.48,33),
        (40.05,.81,1.48,-.71,.77,.818,-1.48,32),focus=(.77,.809,-1.48)),
    camera('ask','active',
        (40.05,-1.36,1.60,1.55,-.36,1.25,-.52,51),
        (40.92,-.98,1.58,1.69,-.12,1.21,-.61,56),
        (41.65,-.62,1.60,1.72,.02,1.24,-.69,56),
        (42.86,-.07,1.63,1.42,.42,1.30,-.67,49),aperture=5.0),
    camera('law','paperwork',
        (42.86,-.44,1.48,.62,-.03,.829,-.13,40),
        (43.79,-.27,1.54,.63,0,.827,-.17,41),
        (44.90,.13,1.52,.62,0,.827,-.124,42),
        (46.10,.44,1.41,.55,.04,.830,-.060,37),
        (47.02,.57,1.42,.66,.14,.826,-.012,40),focus=(0,.834,-.13)),
    camera('pressure','office',
        (47.02,-1.63,1.33,2.44,-.05,1.23,.012,50),
        (47.97,-1.22,1.48,2.16,.01,1.35,-.02,46),
        (48.85,-.61,1.48,1.90,.031,1.31,-.11,45),
        (49.68,.29,1.47,1.29,-.36,1.22,-1.46,51),
        (50.82,.70,1.48,.88,-.55,1.17,-1.62,46)),
    camera('forms','paperwork',
        (50.82,-.35,1.55,.87,.32,.852,.327,56),
        (51.65,-.10,1.52,.86,.43,.855,.350,55),
        (52.50,.19,1.45,.80,.40,.855,.332,54),
        (53.36,.36,1.49,.74,.32,.853,.319,53),
        (54.49,.50,1.54,.75,.24,.849,.290,48),aperture=5.6),
    camera('end','office',
        (54.49,.10,2.09,-1.63,0,2.087,-3.68,30),
        (55.14,.09,2.08,-1.87,0,2.084,-3.69,26),
        (56.48,.12,2.10,-1.90,0,2.085,-3.68,27),
        (57.28,.58,1.95,-1.27,-.38,1.55,-2.92,47),
        (58.39,1.16,1.67,-.51,-.33,1.32,-2.75,68),
        (1780/30,1.34,1.70,-.44,-.31,1.32,-2.78,71)),
]

REVIEW_TIMES = [
    (.55,'Hand pushes folder within the tray'), (1.15,'Folder settles inside the tray'),
    (1.43,'Worker lifts a hand as the folder stops'),
    (7.92,'Lead step lands'), (8.38,'Worker clears end of occupied desk'),
    (10.02,'Manager grasps handle'), (10.30,'Door starts swinging into room'),
    (10.67,'Nearest wrist pass to jamb'), (11.42,'Door reaches clear open position'),
    (10.86,'Manager releases handle'), (13.75,'Both chairs in the same room'),
    (15.04,'Neighbor lifts phone'), (15.48,'Neighbor looks up past phone'),
    (20.57,'Worker gives the snack a thumbs-up'), (23.16,'Neighbor points to the machine'),
    (25.31,'Can contacts the pickup shelf'), (25.48,'Can settles behind the lip'),
    (27.51,'Team status dims'),
    (29.32,'Former desk now in use'), (31.70,'Manager pauses at the doorway'),
    (36.92,'Worker reaches door'), (37.61,'Worker recoils from the empty chair'),
    (39.23,'Ring on the empty desk'), (41.54,'Coworker avoids answering'),
    (49.63,'Camera clears the door edge'), (50.46,'Worker visible through doorway'),
    (51.34,'Palm reaches the resignation folder'), (53.09,'Folder stops at release'), (53.34,'Cuff clears the desk'),
    (55.92,'Hands mark six'), (58.28,'Worker looks from the clock to the empty chair'),
]


def ease_between(t,first,last):
    return gradual((t-first)/(last-first))


def walk(actor, start, end, t, duration, onset, stride, *, phase=0):
    q=clamp01((t-onset)/duration)
    i=round(((q*stride+phase) % 1)*24)
    p=tuple(lerp_value(a,b,q) for a,b in zip(start,end))
    return {'card':f'{actor}-{"lead" if actor=="manager" else "walk"}-{i}',
            'pos':p,'lean':.045,'emission':.67}


def act(name, position, time, cues, **options):
    return pose_actor(name,position,time,[(at,bank,duration,25) for at,bank,duration in cues],
                      emission=options.pop('emission',.70),**options)


def actors(shot,t):
    beat=shot['beat']
    if beat in {'assignment','paycheck'}:
        cast = [act('worker',(-.42,0,-1.80),t,[(.26,'notice',1.36)],
                    weight_shifts=[(.76,.105,.19,.62)],emission=.79)]
        if beat=='assignment':
            cast.append(act('manager',(-1.12,0,-1.52),t,[(.08,'invite',1.26)],
                            weight_shifts=[(.33,-.08,.24,.66)]))
        return cast
    if beat=='walk':
        return [
            walk('worker',(-1.34,0,-.51),(.61,0,-.44),t,2.50,7.06,4.21),
            walk('manager',(-.54,0,-.62),(1.38,0,-.58),t,2.62,6.94,4.14,phase=.24),
            act('replacement',(-1.61,0,-1.97),t,[(7.15,'work',1.19)],scale=.89),
            act('colleague',(.13,0,-1.96),t,[(7.75,'shrug',1.32)],scale=.87),
            act('replacement',(1.77,0,-1.99),t,[(8.02,'work',1.44)],scale=.84)]
    if beat in {'warning','zero','friday','vend','law','forms','messages'}:
        return []
    if beat=='door':
        return [
            act('manager',(.73,0,.17),t,[(9.68,'invite',1.12)],
                weight_shifts=[(10.29,-.06,.20,.33)],emission=.76),
            act('worker',(-.47,0,.67),t,[(10.32,'threshold',1.23)],
                weight_shifts=[(10.91,-.10,.26,.52)],emission=.79)]
    if beat=='six':
        return [act('manager',(.54,0,.37),t,[(16.60,'check',1.47)],emission=.76),
                act('worker',(-1.13,0,.40),t,[(17.10,'notice',1.32)],
                    weight_shifts=[(17.56,.067,.13,.42)],emission=.75)]
    if beat=='replacement':
        return [
            act('replacement',(.13,0,-1.80),t,[(28.31,'work',1.51)],emission=.77),
            act('colleague',(-1.62,0,-1.88),t,[(28.49,'shrug',1.47)],scale=.88),
            act('replacement',(1.76,0,-1.98),t,[(29.02,'work',1.16)],scale=.82)]
    if beat=='ask':
        return [
            act('worker',(-.61,0,-.37),t,[(40.12,'ask',1.66)],
                weight_shifts=[(40.41,-.095,.29,.62)],emission=.77),
            act('colleague',(.54,0,-.58),t,[(40.91,'shrug',1.68)],
                weight_shifts=[(41.37,.074,.19,.47)],emission=.72)]
    if beat=='morning':
        return [act('worker',(-.64,0,.72),t,[(35.98,'threshold',1.06)],
                    weight_shifts=[(36.37,-.09,.25,.35)],emission=.68)]
    if beat=='mug':
        return []

    worker = act(
        'worker',(-.86,0,-2.24),t,
        [(12.44,'sit',1.38), (19.14,'relax',1.62), (21.54,'relax',1.32),
         (31.42,'relax',1.12), (33.45,'wait',1.82), (37.02,'missing',1.34),
         (48.91,'empty',1.62), (56.70,'clock',2.39)],
        weight_shifts=[(19.72,-.069,.20,.45),(21.88,.052,.24,.39),
                       (33.86,.061,.32,.57),(37.38,-.103,.21,.58),
                       (49.39,.045,.37,.54),(57.45,-.047,.26,.6)],
        seated=True,emission=.73 if t<35.92 else .62)
    cast=[worker]
    if t<35.92:
        cast.append(act('neighbor',(.81,0,-2.24),t,
                    [(12.43,'phone',1.43),(14.41,'phone',1.49),(21.59,'proud',2.66),
                     (31.50,'phone',1.59)],
                    weight_shifts=[(14.82,.054,.20,.34),(22.36,-.08,.31,.52)],
                    seated=True,emission=.73))
    if beat=='check':
        cast.append(act('manager',(.19,0,.27),t,[(31.69,'check',2.14)],
                        weight_shifts=[(32.24,.081,.26,.46)],emission=.69))
    return cast


def animated_props(shot,t):
    beat=shot['beat']
    if shot['set']=='active':
        q=ease_between(t,.15,1.13)
        TRANSFER.location.z=lerp_value(-1.48,-1.30,q)
        TRANSFER.rotation_euler.y=.045*(1-q)
        hide_group(TRANSFER,beat in {'assignment','paycheck','walk'})
        hide_group(BADGE_MARKER,beat in {'assignment','paycheck'})
        hide_group(REPLACEMENT_PHOTO,beat in {'replacement','ask'})
        return
    if shot['set']=='vending':
        fall=ease_between(t,25.13,25.31)
        rebound=.024*math.sin(math.pi*max(0,min(1,(t-25.31)/.17)))
        VEND_CAN.location.y=lerp_value(.402,.2915,fall)+rebound
        VEND_CAN.location.z=lerp_value(-.181,-.162,fall)
        VEND_CAN.rotation_euler.z=math.pi/2+.26*(1-fall)
        hide_group(VEND_CAN,t>=25.13)
        return
    if shot['set']=='paperwork':
        q=ease_between(t,51.33,53.09)
        RESIGN.location.x=lerp_value(.68,.21,q)
        RESIGN.location.z=lerp_value(.42,.39,q)
        RESIGN.rotation_euler.y=.22*(1-q)
        show=beat=='forms'
        hide_group(RESIGN,show)
        hide_group(PAPER_ARM[0],show and 50.91<=t<53.52)
        if show:
            shoulder=Vector((1.19,1.01,.49))
            contact=RESIGN.location+RESIGN.rotation_euler.to_matrix() @ Vector((.206,.045,.032))
            reach=ease_between(t,50.91,51.33)*(1-ease_between(t,53.09,53.52))
            palm=Vector((1.15,1.04,.51)).lerp(contact,reach)
            pose_reaching_arm(PAPER_ARM,shoulder,palm,(0,.060,.14))
            elbow=PAPER_ARM[1].bezier_points[1].co
            PAPER_CUFF.location=palm.lerp(elbow,.32)
            PAPER_CUFF.rotation_mode='QUATERNION'
            PAPER_CUFF.rotation_quaternion=(elbow-palm).to_track_quat('Y','Z')
        return

    open_amount = {
        'door':ease_between(t,10.30,11.42),
        'room':1.,'phone':1.,'six':1.,'snacks':.67,'neighbor':.67,'messages':.67,
        'friday':.08,'check':.92,'morning':.50,'empty':.50,'mug':.50,
        'pressure':.08+.92*ease_between(t,48.,49.65),'end':.16,
    }.get(beat,0)
    DOOR.rotation_euler.y=1.52*open_amount
    hide_group(MUG_LEFT,beat not in {'warning','zero','door','morning','friday'})
    hide_group(MUG_RIGHT,t<35.92 and beat!='zero')
    hide_group(MUG_RING,t>=35.92)
    hide_group(PHONE,beat in {'phone','neighbor'})
    hide_group(TEAM_PHONE,beat=='messages')
    hide_group(TEAM_STATUS,beat=='messages' and t>=27.51)
    hide_group(SNACK,beat in {'snacks','neighbor','check','messages'})
    CHAIRS[1].location.z=.19 if t>=35.92 else 0
    floor_time=18 if t>=54.49 else (17.18 if t>=47.02 else (8.12 if t>=35.92 else 11.38))
    HANDS[0].rotation_euler.z=-math.tau*floor_time/12
    HANDS[1].rotation_euler.z=-math.tau*(floor_time%1)
    HANDS[2].rotation_euler.z=-math.tau*((int(t*1.00)+17)%60)/60
    OUTSIDE_KEY.data.energy=119 if beat in {'morning','empty','mug'} else (67 if beat=='end' else 202)
    after_hours=ease_between(t,57.42,58.63) if beat=='end' else 0
    ROOM_TUBE_GAIN.default_value=lerp_value(2.77,.73,after_hours)
    INSIDE_KEY.data.energy=lerp_value(132,48,after_hours) if beat=='end' else (108 if beat=='pressure' else 162)
    WINDOW_KEY.data.energy=40 if t>=35.92 else (188 if beat in {'snacks','neighbor','check'} else 125)
    for i,page in enumerate(FRIDAYS):
        hide_group(page,i==min(2,max(0,int((t-30.38)*4))))


def attached_props(shot,t,hands):
    if shot['set']=='active':
        with_folder = shot['beat']=='assignment'
        hide_group(TRANSFER_ARM[0],with_folder)
        if with_folder:
            shoulder=hands[(1,'shoulder')]
            grip=TRANSFER.location+Vector((-.183,.046,0))
            rest=shoulder+Vector((.12,-.24,.052))
            pose_reaching_arm(TRANSFER_ARM,shoulder,grip.lerp(rest,ease_between(t,1.13,1.42)),
                              (.01,.09,.08))
        return
    if shot['set']!='office':
        return
    use_arm = shot['beat']=='door'
    hide_group(ARM[0],use_arm)
    if use_arm:
        shoulder=hands[(0,'shoulder')]
        true_grip=DOOR.location+DOOR.rotation_euler.to_matrix() @ Vector(HANDLE_LOCAL)
        home=shoulder+Vector((-.109,-.31,.115))
        grip=ease_between(t,9.64,10.02)*(1-ease_between(t,10.72,10.86))
        pose_reaching_arm(ARM,shoulder,home.lerp(true_grip,grip),(.059,-.011,.204))
    if shot['beat'] in {'phone','neighbor'}:
        hand=hands.get((1,'R'))
        if hand is not None:
            PHONE.location=hand+Vector((.018,.059,.020))
            PHONE.rotation_euler=(-.17,.16,-.04)

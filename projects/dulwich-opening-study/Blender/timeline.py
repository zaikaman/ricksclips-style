import math

START_LIFT_SHOT = 3.40
START_WIDE_SHOT = 5.60
START_DESK_SHOT = 7.60
KNOB_CONTACT = 3.91
LIFT = 4.10
REACTION = 4.64
CLICK = 7.98

SHOTS = [
    {'time':0., 'set':'terrace', 'beat':'Five stars to host and table', 'roll':.6, 'fstop':3.1,
     'camera_keys': [
         (0., (-.47,1.69,3.38, -.11,1.25,.96, 45)),
         (.56, (-.36,1.61,3.01, -.21,1.20,1.07, 42)),
         (1.37, (-.20,1.54,2.66, -.22,1.18,1.18, 40)),
         (2.18, (.09,1.55,2.72, -.09,1.22,1.05, 41)),
         (3.40, (.25,1.64,2.97, .09,1.26,.88, 44))]},
    {'time':START_LIFT_SHOT, 'set':'terrace', 'beat':'Hand, rising lid, empty plate, reaction', 'roll':.5, 'fstop':4.15,
     'focus_target':(.07,1.03,1.09),
     'camera_keys': [
         (0., (.54,1.72,2.69, .06,1.24,.89, 42)),
         (.74, (.37,1.74,2.55, .07,1.20,.98, 43)),
         (1.27, (.20,1.71,2.45, .14,1.16,1.00, 44)),
         (2.20, (.11,1.60,2.53, .29,1.26,.77, 43))]},
    {'time':START_WIDE_SHOT, 'set':'terrace', 'beat':'Wide reveal of the real garden shed', 'roll':.45, 'fstop':5.6,
     'focus_target':(-.05,1.18,-.91),
     'camera_keys': [
         (0., (-1.58,1.48,3.48, -.42,1.23,-1.10, 49)),
         (.66, (-1.40,1.52,3.38, -.25,1.22,-1.05, 48)),
         (1.27, (-1.01,1.62,3.19, -.15,1.18,-.92, 46)),
         (2.00, (-.72,1.73,3.00, -.07,1.18,-.86, 45))]},
    {'time':START_DESK_SHOT, 'set':'workshop', 'beat':'Oobah clicks to publish the listing', 'roll':.32, 'fstop':4.5,
     'camera_keys': [
         (0., (-.60,1.55,2.45,-.13,1.26,.73,45)),
         (.66, (-.33,1.63,2.41, -.05,1.21,.75,44)),
         (1.48, (-.02,1.63,2.30, .10,1.20,.76,43)),
         (77/30, (.22,1.57,2.22, .17,1.17,.75,42))]},
]

REVIEW_TIMES = [(KNOB_CONTACT,'Host contacts knob'), (LIFT,'Cover starts lifting past plate rim'),
                (4.43,'Cover clears plate and moves sideways'), (REACTION,'Guest registers empty plate'),
                (CLICK,'Writer clicks mouse'), (8.27,'Hand leaves mouse')]


def actors(shot,t):
    if shot['set']=='workshop':
        return [pose_actor('writer',(-.33,0,.39),t,[(START_DESK_SHOT,'work',.31),(CLICK,'click',.35)],
                           scale=.88, emission=.72)]
    if shot['time']==START_WIDE_SHOT:
        return [pose_actor('writer',(-.74,0,-.70),t,[(6.30,'street',.43)],
                           scale=.92, emission=.76)]
    return [
        pose_actor('host',(-.33,0,.47),t,[(0,'proud',.62),(2.08,'glance',.42),(LIFT+.19,'reveal',.42)],
                   scale=.90, emission=.78, weight_shifts=[(1.84,.05,.24,.40),(3.56,-.09,.25,.36)]),
        pose_actor('guest',(.38,0,.25),t,[(0,'watch',1.2),(2.66,'nod',.44),(REACTION,'react',.31)],
                   scale=.89, emission=.76, weight_shifts=[(REACTION,.115,.16,.44)]),
    ]


def animated_props(shot,t):
    if shot['set']=='workshop':
        visible = max(.001, gradual((t-CLICK)/.14))
        status.scale = (visible,visible,1)
        mouse.location.y = .956-.004*max(0,1-abs(t-CLICK)/.08)
        return
    if t>=START_WIDE_SHOT:
        lid.location=(.07,.962,1.09)
        lid.rotation_euler=(0,0,0)
        return
    rise=gradual((t-LIFT)/.37)
    drift=gradual((t-(LIFT+.27))/.34)
    lid.location=(.07-.41*drift,.962+.30*rise,1.09-.17*drift)
    lid.rotation_euler=(.10*drift,0,-.24*drift)


def attached_props(shot,t,hands):
    shoulder=hands.get((0,'shoulder'))
    if shot['set']=='workshop':
        if shoulder is not None:
            reach=gradual((t-(CLICK-.32))/.32)
            home=shoulder+Vector((.10,-.28,.09))
            target=mouse.location+Vector((0,.030,.014))
            release=gradual((t-(CLICK+.10))/.27)
            pose_reaching_arm(click_arm,shoulder,home.lerp(target,reach*(1-release)),(-.070,-.025,.12))
        return
    show=shoulder is not None and t<START_WIDE_SHOT
    hide_group(arm[0],show)
    if not show:
        return
    grip=lid.location+lid.rotation_euler.to_matrix()@Vector((0,.251,.012))
    start=shoulder+Vector((.095,-.31,.035))
    reach=gradual((t-(KNOB_CONTACT-.32))/.32)
    pose_reaching_arm(arm,shoulder,start.lerp(grip,reach),(.048,.070,.17))

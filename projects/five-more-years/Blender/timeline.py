from pathlib import Path
import json

clock_path = Path(__file__).with_name('edit_clock.py')
if not clock_path.is_file():
    clock_path = Path('Blender/edit_clock.py')
exec(compile(clock_path.read_text(encoding='utf-8-sig'), str(clock_path), 'exec'))
runtime = json.loads(clock_path.with_name('project.json').read_text(encoding='utf-8-sig'))['frames'] / 30


def shot(beat, area, start, entrance, exit, *, fstop=7.1, turn=None):
    return {'beat': beat, 'set': area, 'time': picture_time(start), 'from': entrance,
            'to': exit, 'fstop': fstop, 'roll': .55, 'drift': .42, 'turn': turn}


SHOTS = [
    shot('release_form','court',0,
         (.60,1.44,1.56,.15,.826,.86,43), (.87,1.28,1.53,.14,.86,.97,49)),
    shot('bench','court',.92,
         (1.29,1.51,2.46,.14,1.33,-.05,57), (.87,1.91,2.08,.08,1.40,-.23,55)),
    shot('request','court',2.28,
         (1.07,1.69,2.13,.24,.90,.78,49), (.76,1.37,1.78,.31,1.01,.57,48),
         turn=(3.40,(1.01,1.49,1.91,.18,.87,.67,46))),
    shot('plea','court',4.27,
         (1.10,1.35,1.80,.57,1.41,.40,41), (.63,1.55,1.68,.52,1.47,.37,40)),
    shot('case','court',6.55,
         (-.10,1.53,1.28,-.62,.945,.79,42), (-.41,1.28,1.46,-.63,.969,.76,38)),
    shot('gallery','court',8.35,
         (-2.28,1.22,2.71,-1.49,1.13,1.01,53), (-1.61,1.42,2.44,-1.29,1.22,1.04,44)),
    shot('judge','court',10.42,
         (-1.07,1.53,1.05,-.16,1.50,-.51,48), (-.62,1.70,.98,-.14,1.53,-.55,48)),
    shot('gavel','court',11.55,
         (-.91,1.66,.33,-.41,1.33,-.32,35), (-.66,1.50,.32,-.39,1.32,-.35,32)),
    shot('escort','corridor',12.48,
         (.74,.96,3.95,.12,1.13,.90,58), (-.48,1.38,3.91,-.19,1.11,1.70,58),
         turn=(13.20,(.38,1.10,3.70,.12,1.04,1.15,59))),
    shot('cell_door','corridor',14.32,
         (-1.18,2.10,4.17,-.18,.89,2.03,62),(-1.03,1.52,3.95,-.04,1.08,2.50,59)),
    shot('sit','cell',15.35,
         (-1.39,.89,1.78,-.66,.87,.58,51), (-.94,1.38,1.76,-.61,1.20,.53,48)),
    shot('street_sign','street',16.68,
         (-2.43,.83,3.38,-.32,1.79,.05,59),(-1.31,1.32,3.12,.12,2.36,-.13,56),
         turn=(17.78,(-1.70,1.01,3.34,-.07,2.12,-.06,59))),
    shot('bars','cell',19.05,
         (.39,2.07,.30,.74,2.39,-3.63,38),(.79,1.95,-.22,.81,2.41,-3.70,35)),
    shot('smile','cell',20.75,
         (-.25,1.53,1.51,-.61,1.43,.57,44), (-.74,1.54,1.73,-.65,1.43,.55,40)),
    shot('patrol','corridor',22.31,
         (-.50,1.72,2.71,.30,1.19,1.03,53),(-.62,1.49,2.13,.32,1.27,.48,48)),
    shot('scrape','cell',23.27,
         (1.30,1.25,2.70,.59,1.19,.99,45),(.91,1.58,2.24,.56,1.35,1.02,43)),
    shot('torch','cell',24.50,
         (.13,1.50,2.82,-.10,.97,.71,58),(.61,1.19,2.65,-.16,.89,.70,57)),
    shot('beam','cell',25.84,
         (.65,.75,1.75,.09,.40,.53,50),(.03,.31,1.03,-.43,.07,.37,47),
         turn=(26.67,(.31,.53,1.51,-.27,.21,.39,48))),
    shot('sock','cell',27.55,
         (-.66,.30,.97,-.49,.072,.35,37),(-.42,.24,.87,-.49,.080,.35,41)),
    shot('bank_day','street',29.19,
         (2.66,1.12,3.58,.74,1.48,.13,55),(1.31,1.75,2.68,.22,1.49,-.10,56)),
    shot('clerk','vault',30.28,
         (1.10,1.69,2.46,.67,1.02,.25,52),(1.56,1.38,2.11,.60,1.17,.16,49)),
    shot('gaps','vault',31.63,
         (.12,1.82,1.31,-.23,1.23,-.05,51),(-.45,1.56,1.15,-.47,1.23,-.04,42)),
    shot('tally','office',33.25,
         (-.43,1.89,1.38,-.24,.971,.65,41),(.03,1.67,1.34,-.18,.984,.66,43)),
    shot('phone','office',34.30,
         (.91,1.38,1.61,.37,1.04,.53,42),(.82,1.46,1.91,.47,1.32,.21,46)),
    shot('recount','vault',35.28,
         (1.99,1.47,2.70,1.02,1.11,.16,51),(1.33,1.67,2.48,1.11,1.22,.04,49)),
    shot('dark_rack','vault',37.78,
         (-.25,.69,1.83,.42,1.22,.02,53),(.02,1.26,1.25,.43,1.24,.00,43)),
    shot('last_bar','vault',39.13,
         (.12,1.61,1.19,.43,1.26,.025,38),(.13,1.40,1.16,.42,1.22,.18,39)),
    shot('catch','vault',40.40,
         (.30,1.37,2.59,.72,1.17,.50,49),(.45,1.51,2.57,.72,1.19,.55,47),
         turn=(41.20,(.31,1.36,2.48,.72,1.13,.53,50))),
    shot('route','section',42.79,
         (-1.67,.57,3.02,-1.51,-.09,.38,59), (1.06,1.27,5.61,1.43,.19,.19,57),
         turn=(44.04,(-.22,.43,5.49,-.16,-.32,.38,65))),
    shot('breakfast','cell',45.69,
         (-1.20,1.90,1.74,-.59,1.00,.48,53),(-1.02,1.35,1.46,-.64,1.26,.57,45)),
    shot('dawn','street',47.89,
         (-3.13,3.84,5.68,.24,.49,.23,51),(-1.66,3.14,4.08,.29,.82,.03,51)),
    shot('one_more','vault',49.20,
         (1.29,1.71,2.16,.69,1.31,.23,45),(.98,1.40,1.90,.65,1.23,.17,46)),
    shot('empty_slot','vault',50.12,
         (.07,1.73,1.18,.365,1.24,-.09,49),(.44,1.48,1.06,.42,1.22,-.08,41)),
]

for index, entry in enumerate(SHOTS):
    turn = entry.pop('turn')
    if turn:
        at, coords = turn
        start = entry['time']
        end = SHOTS[index+1]['time'] if index+1 < len(SHOTS) else runtime
        entry['camera_keys'] = [(0, entry['from']), (picture_time(at)-start, coords),
                                (end-start, entry['to'])]

REVIEW_TIMES = [(picture_time(t), label) for t, label in [
    (.22, 'Opening palm on the release form'),
    (3.0, 'Palm meets the trailing edge'),
    (4.06, 'Hand leaves the tabletop'),
    (7.34, 'Briefcase lid stops closing'),
    (11.84, 'Gavel hits the block'),
    (14.38, 'Escort passes the last gate'),
    (15.88, 'Prisoner settles on mattress'),
    (26.47, 'Flashlight clears the bed rail'),
    (28.41, 'Flashlight finds the sock'),
    (34.69, 'Receiver clears the cradle'),
    (40.37, 'Gold reaches the shelf lip'),
    (40.93, 'Gold clears the rack'),
    (41.18, 'Gold contacts both hands'),
    (41.71, 'Arms clear the uprights'),
    (50.60, 'Final empty slot'),
]]


def ramp(t, start, end):
    return gradual((t-start)/(end-start))


def pose(name, at, t, bank, start, duration, scale, **kwargs):
    return pose_actor(name, at, t, [(start, bank, duration)], samples=25, scale=scale, **kwargs)


def actors(shot, t):
    t = source_time(t)
    beat = shot['beat']
    if beat in ('release_form', 'bench', 'request', 'plea'):
        return [
            pose_actor('prisoner', (.55, 0, .37), t,
                       [(0, 'request', .7), (2.41, 'request', .54), (4.21, 'ask', 1.82)],
                       scale=.93, samples=25, facing=.25,
                       weight_shifts=[(4.54, -.11, .18, .46), (5.55, .06, .19, .39)]),
            pose('judge', (-.17, .28, -.78), t, 'considers', .80, .76, .94),
            pose('lawyer', (-.62, 0, .37), t, 'pauses', 5.79, .49, .91),
        ]
    if beat in ('case', 'gallery', 'judge', 'gavel'):
        performers = [
            pose('judge', (-.13, .25, -.79), t, 'strike' if beat == 'gavel' else 'decides',
                 11.57 if beat == 'gavel' else 10.73, .49 if beat == 'gavel' else 1.03, .99,
                 weight_shifts=[(11.29,.12,.17,.37)]),
            pose('lawyer', (-.65, 0, .40), t, 'pauses', 6.78, .71, .96),
            pose('spectator', (-1.17, 0, 1.12), t, 'laugh', 9.03, 1.03, .86,
                 weight_shifts=[(9.33,.15,.14,.31)]),
            pose('spectator', (-1.85, 0, .75), t, 'laugh', 9.19, .90, .76, yaw=.34),
        ]
        return performers[:1] if beat in ('judge','gavel') else performers
    if beat in ('escort', 'cell_door'):
        return [
            walk_actor('guard', 'escort', (.37,0,-.89), (.40,0,2.48), t, onset=12.48,
                       duration=2.9, cycles=3.2, samples=25, scale=.96, facing=-.32),
            walk_actor('prisoner', 'walk', (-.33,0,-.64), (-.37,0,2.78), t, onset=12.55,
                       duration=2.9, cycles=3.2, phase=.35, samples=25, scale=.93, facing=.33),
        ]
    if beat in ('sit', 'bars', 'smile', 'breakfast'):
        settle = .17*(1-ramp(t,15.51,15.93)) if beat == 'sit' else 0
        return [pose('prisoner', (-.67,.137+settle,.58), t,
                     'morning' if beat == 'breakfast' else 'sit',
                     46.10 if beat == 'breakfast' else 20.89,
                     .86 if beat == 'breakfast' else .73, .94, seated=True,
                     weight_shifts=[(15.79,-.11,.14,.29), (46.20,.06,.22,.44)])]
    if beat == 'patrol':
        return [walk_actor('guard','escort',(.31,0,1.75),(.43,0,.21),t, onset=22.3,
                           duration=1.12, cycles=1.24, samples=25, scale=.96)]
    if beat in ('scrape', 'torch', 'beam', 'sock'):
        return [
            pose_actor('guard', (.54,0,1.03), t,
                       [(23.36,'listens',.79),(24.75,'search',1.20),(27.77,'listens',.52)],
                       samples=25, scale=.96, weight_shifts=[
                           (23.53,-.11,.19,.22),(24.85,-.16,.30,.56),(26.35,.09,.23,.42)]),
            pose('prisoner', (-.64+.22*ramp(t,24.60,25.09), 0, .72+.21*ramp(t,24.60,25.09)),
                 t, 'stopped', 24.72, .61, .93, weight_shifts=[(24.74,-.12,.16,.44)]),
        ]
    if beat in ('clerk','gaps','tally','phone','recount','one_more'):
        in_office = shot['set'] == 'office'
        at = (.42,0,.09) if in_office else (.83,0,.37)
        start = {'phone':34.38,'tally':33.40,'one_more':49.26}.get(beat,30.49)
        clerk = pose('clerk', at, t, 'call' if in_office else 'count', start,
                     1.0 if beat == 'phone' else .74, .93, yaw=-.22,
                     weight_shifts=[(31.12,.09,.19,.29),(49.55,.09,.15,.42)])
        if beat != 'recount':
            return [clerk]
        manager = walk_actor('manager','enter',(1.74,0,-.53),(1.36,0,-.33),t,
                             onset=35.28,duration=.57,cycles=.51,samples=25,scale=.96)
        if t >= 35.85:
            manager = pose('manager',(1.36,0,-.33),t,'recount',35.85,.80,.96,
                           weight_shifts=[(36.12,-.13,.2,.49)])
        return [clerk, manager]
    if beat == 'catch':
        rise = .063*ramp(t,40.58,40.87) - .089*ramp(t,41.17,41.53)
        return [pose('prisoner', (.94,.035+rise,.68), t, 'catch', 40.22, 1.60, .96,
                     facing=.31, weight_shifts=[(41.16,-.13,.16,.40)])]
    return []


def bullion_position(t):
    slide = ramp(t, 39.24, 40.66)
    fall = min(1, max(0, (t-40.66)/.52))
    settle = ramp(t, 41.18, 41.69)
    return Vector((.423 + .061*settle, 1.260-.282*fall**2-.045*settle,
                   -.045+.371*slide+.19*fall+.035*settle))


def animated_props(shot, t):
    t = source_time(t)
    beat, area = shot['beat'], shot['set']
    if area == 'court':
        if beat in ('judge','gavel'):
            release.location = (-.03+.40*ramp(t,10.74,11.60), 1.263, -.29)
            release.rotation_euler.y = -.23*ramp(t,10.74,11.60)
        else:
            release.location = (.08, .825, .69+.25*ramp(t,0,.44)-.352*ramp(t,2.89,3.88))
            release.rotation_euler.y = .03 + .10*ramp(t,2.9,3.9)
        case_lid.rotation_euler.x = -1.05+.69*ramp(t,6.70,7.25)-.08*ramp(t,7.25,7.40)
        lift = ramp(t,11.54,11.69)*(1-ramp(t,11.69,11.84))
        bounce = ramp(t,11.84,11.91)*(1-ramp(t,11.91,12.02))
        gavel.location.y = 1.338+.19*lift+.045*bounce
        gavel.rotation_euler.x = -.38*lift
    if area == 'cell':
        morning = beat == 'breakfast'
        cell_key.data.energy = 510 if morning else 238
        cell_key.data.color = (1,.65,.36) if morning else (.56,.76,1)
        cell_rim.data.energy = 210 if morning else 125
        cell_window.data.energy = 525 if morning else 146
        bank_letters.data.materials[0] = neon if 18.06 <= t < 45 else neon_dim
        searching = beat in ('scrape','torch','beam','sock')
        hide_group(flash, searching)
        spot.hide_render = not searching
        spot.data.energy = 128 if searching else 0
    if area == 'street':
        day = beat in ('bank_day','dawn')
        street_key.data.energy = 655 if day else 240
        street_key.data.color = (1,.72,.46) if day else (.49,.68,1)
        lit = not day and (18.07 <= t < 18.15 or t >= 18.23)
        street_letters.data.materials[0] = neon if lit else neon_dim
    if area == 'office':
        for index, mark in enumerate(tally_marks):
            mark.hide_render = t < 33.31 + .16*index
        lift = ramp(t,34.47,34.94)
        receiver.location = (.22*lift, .154+.357*lift, .015-.32*lift)
        receiver.rotation_euler.z = 1.05*lift
        sweep = ramp(t,33.30,33.87)
        office_pen.location = (-.215+.19*sweep,.994+.022*math.sin(sweep*8*math.pi)**2,.723)
        office_pen.hide_render = beat != 'tally'
    if area == 'section':
        for index, marker in enumerate(route_lights):
            marker.hide_render = t < 43.01 + index*.17
    if area == 'vault':
        night = beat in ('dark_rack','last_bar','catch')
        vault_key.data.energy = 120 if night else 405
        vault_key.data.color = (.42,.64,1) if night else (1,.89,.68)
        vault_rim.data.energy = 183 if night else 225
        vault_lamp.data.energy = 216 if night else 130
        hide_group(hero_bar, beat not in ('one_more','empty_slot'))
        hero_bar.location = bullion_position(t) if night else (.423,1.260,-.045)
        hero_bar.rotation_euler.x = (.27*ramp(t,40.35,40.86) -
                                     .21*ramp(t,40.87,41.19)) if night else 0
        hide_group(catch_rig, beat == 'catch')
        access_cover.hide_render = beat == 'catch'
        hide_group(pencil, beat in ('clerk','gaps','recount','one_more'))


def attached_props(shot, t, hands):
    t = source_time(t)
    beat = shot['beat']
    if shot['set'] == 'court':
        shoulder = hands.get((0, 'shoulder')) if beat in ('release_form','bench','request','plea') else None
        hide_group(court_arm, shoulder is not None)
        hide_group(gavel_arm, beat == 'gavel')
        if shoulder is not None:
            near_form = Vector((.207,.858,release.location.z+.116))
            rest = shoulder + Vector((-.077,-.27,.06))
            amount = (1-ramp(t,.42,.75) if beat == 'release_form' else
                      ramp(t,2.61,3.0)*(1-ramp(t,3.88,4.14)))
            pose_stick_arm(court_reach, shoulder, rest.lerp(near_form, amount), (.06,-.064,.045))
        if beat == 'gavel' and (0,'shoulder') in hands:
            grip = gavel.location + gavel.rotation_euler.to_matrix() @ Vector((.016,.013,.17))
            pose_stick_arm(gavel_reach, hands[0,'shoulder'], grip, (.08,-.06,.06))
    if beat in ('scrape','torch','beam','sock'):
        hand = hands.get((0,'R'), Vector((.85,.76,.91)))
        sweep = ramp(t,25.79,27.36)
        point = Vector((.48-.97*sweep, .08+.48*(1-ramp(t,24.65,26.43)), .70-.33*sweep))
        if beat == 'sock':
            point = Vector((-.49,.050,.35))
        direction = (point-hand).normalized()
        flash.location = hand + direction*.041
        flash.rotation_euler = direction.to_track_quat('Z','Y').to_euler('ZYX')
        spot.location = hand + direction*.19
        spot.rotation_quaternion = direction.to_track_quat('-Z','Y')
    if shot['set'] == 'office':
        shoulder = hands.get((0,'shoulder'))
        hide_group(phone_arm, shoulder is not None)
        if shoulder is not None and beat == 'tally':
            grip = office_pen.location + Vector((0,.104,.02))
            pose_stick_arm(phone_reach, shoulder, grip, (.11,-.05,.11))
        if shoulder is not None and beat == 'phone':
            reached = ramp(t,34.34,34.49)
            grip = telephone.location + receiver.location + Vector((.016,.035,.02))
            rest = shoulder + Vector((.04,-.24,.03))
            pose_stick_arm(phone_reach, shoulder, rest.lerp(grip,reached), (.10,-.06,.10))
    if beat == 'catch':
        left = hands.get((0,'shoulder'))
        if left is not None:
            right = left + Vector((.25,-.018,-.035))
            center = bullion_position(max(41.18,t))
            ready = ramp(t,40.38,40.89)
            for index,(rig,shoulder) in enumerate(zip(catch_arms,(left,right))):
                side = 2*index-1
                target = center + Vector((side*.078,-.063,.012))
                rest = shoulder + Vector((side*.066,-.27,.06))
                pose_stick_arm(rig, shoulder, rest.lerp(target,ready), (side*.070,-.075,.12))
    if beat in ('clerk','gaps','recount','one_more'):
        hand = hands.get((0,'R'), Vector((.70,1.05,.43)))
        pencil.location = hand + Vector((-.018,-.017,.035))
        pencil.rotation_euler.y = .96
        pencil.rotation_euler.x = -.24


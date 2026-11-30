"""Picture beats and prop contacts locked to the supplied narration at 30 fps."""


def shot(frame, room, beat, start, end, *, aperture=5.6, drift=.55, roll=.5):
    t = 0 if frame == 0 else frame / 30 - 1e-9
    return {'time': t, 'set': room, 'beat': beat, 'from': start, 'to': end,
            'fstop': aperture, 'drift': drift, 'roll': roll}


SHOTS = [
    shot(0, 'lobby', 'glasses', (.87,1.58,2.15,.46,1.46,.69,50),
         (.62,1.53,2.02,.47,1.44,.69,47)),
    shot(46, 'entrance', 'arrival', (.38,1.39,3.98,-.24,1.30,.22,48),
         (.73,1.49,3.76,-.04,1.32,.22,47), aperture=7.1),
    shot(95, 'records', 'totals', (.48,1.72,2.23,0,1.44,.20,52),
         (.18,1.61,2.03,0,1.44,.21,53)),
    shot(158, 'records', 'totals', (-.35,1.45,1.99,0,1.38,.22,50),
         (-.16,1.42,1.84,0,1.38,.22,54)),
    shot(231, 'records', 'source', (-.61,1.76,2.33,.00,1.44,.21,53),
         (-.35,1.57,2.13,.00,1.43,.21,54)),
    shot(286, 'records', 'source', (1.28,1.68,3.25,.40,1.48,.21,50),
         (1.05,1.62,2.83,.38,1.48,.21,48)),
    shot(322, 'account-room', 'phone-pickup', (.91,1.68,1.89,.04,.92,.39,48),
         (.80,1.53,1.69,.065,1.05,.30,48), aperture=7.1),
    shot(363, 'account-room', 'phone-listen', (.79,1.62,2.12,.01,1.27,.14,48),
         (.48,1.51,1.91,.019,1.31,.10,47)),
    shot(431, 'account-room', 'wallet', (-.37,1.19,1.10,-.33,.764,.54,46),
         (-.43,1.13,.95,-.33,.767,.55,44), drift=.16),
    shot(484, 'lobby', 'teller-review', (-1.02,1.68,1.76,-.61,1.42,-.49,48),
         (-.77,1.57,1.51,-.58,1.39,-.48,49)),
    shot(550, 'lobby', 'amount', (.72,1.41,.26,.78,1.032,-.057,47),
         (.74,1.35,.19,.78,1.032,-.061,45), aperture=8, drift=.10),
    shot(613, 'lobby', 'note', (.842,1.295,.095,.78,1.033,-.026,55),
         (.824,1.27,.075,.78,1.033,-.024,54), aperture=10, drift=.06),
    shot(679, 'lobby', 'note', (.763,1.245,.067,.778,1.033,-.019,56),
         (.775,1.232,.060,.781,1.033,-.018,55), aperture=9, drift=.05),
    shot(731, 'account-room', 'phone-deny', (.33,1.59,1.88,.03,1.41,.075,51),
         (.52,1.51,1.76,.03,1.40,.075,51)),
    shot(827, 'lobby', 'at-counter', (.84,1.92,3.60,.02,1.17,.08,54),
         (1.17,1.72,3.46,.03,1.22,.11,54), aperture=7.1),
    shot(882, 'lobby', 'id', (.825,1.232,.275,.79,1.033,.115,51),
         (.82,1.215,.234,.79,1.033,.115,48), aperture=8, drift=.10),
    shot(947, 'lobby', 'glasses', (.205,1.60,2.12,.465,1.48,.69,50),
         (.26,1.57,2.00,.465,1.47,.69,49)),
    shot(977, 'lobby', 'cane', (-.06,.92,2.24,.28,.54,.72,50),
         (-.005,.71,2.10,.28,.42,.72,49), aperture=7.1),
    shot(1008, 'lobby', 'signature', (.86,1.205,.13,.824,1.034,-.010,55),
         (.875,1.19,.112,.835,1.034,-.011,52), aperture=10, drift=.07),
    shot(1055, 'lobby', 'manager', (-1.74,1.67,2.25,-.91,1.36,-.40,49),
         (-1.38,1.58,2.08,-.90,1.39,-.40,51)),
    shot(1111, 'lobby', 'hesitate', (-.76,1.61,1.66,-.58,1.45,-.47,52),
         (-.45,1.53,1.49,-.58,1.46,-.47,51)),
    shot(1166, 'lobby', 'at-counter', (.34,1.75,3.06,-.04,1.33,.065,54),
         (.55,1.76,2.95,-.02,1.34,.08,53), aperture=7.1),
    shot(1219, 'lobby', 'name', (.69,1.23,.134,.748,1.034,-.013,50),
         (.705,1.20,.113,.746,1.034,-.010,50), aperture=10, drift=.08),
    shot(1264, 'lobby', 'take', (1.27,1.60,1.30,.44,1.102,.30,46),
         (1.25,1.55,1.26,.43,1.103,.36,45), aperture=8, drift=.19),
    shot(1292, 'lobby', 'take', (1.20,1.88,.74,.52,1.155,.405,46),
         (1.21,1.79,.73,.56,1.15,.482,45), aperture=8, drift=.12),
    shot(1315, 'entrance', 'exit', (.12,1.57,3.93,.03,1.19,.29,45),
         (.10,1.58,3.50,.04,1.16,.28,46), aperture=6.3),
]

PHONE_REACH = (10.83, 11.24)
PHONE_LIFT = (11.24, 11.58)
PHONE_ROTATE = (11.54, 12.10)
ENVELOPE_REACH = (42.20, 42.66)
ENVELOPE_LIFT = (42.66, 43.12)
ENVELOPE_CARRY = (42.98, 43.71)
REVIEW_TIMES = [
    (1.533, 'Arrival first foot support'), (1.933, 'Arrival foot landing'),
    (2.333, 'Arrival next foot landing'), (2.733, 'Arrival foot landing'),
    (10.83, 'Phone reach begins'), (11.24, 'Phone grip on tabletop'),
    (11.33, 'Phone leaves tabletop'), (11.55, 'Phone rotation begins at table clearance'),
    (12.10, 'Phone reaches ear'), (32.75, 'Planted cane tip and shoe clearance'),
    (42.20, 'Envelope reach begins'), (42.53, 'Hand clears the counter edge'),
    (42.66, 'Envelope grip on countertop'), (42.80, 'Envelope lifts off countertop'),
    (43.36, 'Envelope crosses front edge'), (43.70, 'Envelope settles in hand'),
    (43.833, 'Exit foot and envelope continuity'), (44.233, 'Exit foot landing'),
    (44.633, 'Exit second foot landing'), (45.033, 'Exit third foot landing'),
]

SOLE_DROP = .0284041
HOLD_HEIGHT = 2.21 * (.45008219 - .5) + 1.066
IMPOSTOR_SCALE = .995 / (HOLD_HEIGHT + SOLE_DROP)
IMPOSTOR_FACING = .17
IMPOSTOR_AT = (.467, SOLE_DROP * IMPOSTOR_SCALE, .685)
TELLER_AT = (-.58, SOLE_DROP * 1.02, -.47)
HOLDER_AT = (-.026, SOLE_DROP * 1.01, .06)
MANAGER_AT = (-1.22, SOLE_DROP, -.28)
WALK_CYCLE_FRAMES = 24
WALK_CYCLE_METERS = 2 * 56 * 1.76 / 840 * 1.31 * IMPOSTOR_SCALE
LOBBY_WITH_CUSTOMER = {'glasses', 'at-counter', 'cane', 'take'}
PHONE_BEATS = {'phone-pickup', 'phone-listen', 'phone-deny'}


def progress(time, window):
    start, end = window
    return gradual((time - start) / (end - start))


def walk_actor(beat, t):
    start = 46 if beat == 'arrival' else 1315
    elapsed = round(t * 30) - start
    traveled = elapsed / WALK_CYCLE_FRAMES * WALK_CYCLE_METERS
    origin = -.58 if beat == 'arrival' else -.22
    pos = (origin + math.cos(IMPOSTOR_FACING) * traveled, IMPOSTOR_AT[1],
           .34 - math.sin(IMPOSTOR_FACING) * traveled)
    gait = 'walk' if beat == 'arrival' else 'depart'
    return {'card': f'impostor-{gait}-{elapsed % WALK_CYCLE_FRAMES}', 'pos': pos,
            'scale': IMPOSTOR_SCALE, 'facing': IMPOSTOR_FACING}


def actors(shot, t):
    beat = shot['beat']
    if beat == 'source' and t >= 286 / 30:
        return [pose_actor('teller', (.77, SOLE_DROP, -.07), t, [(9.55, 'review', .49)])]
    if beat in ('arrival', 'exit'):
        return [walk_actor(beat, t)]
    if beat in LOBBY_WITH_CUSTOMER:
        bank = 'take' if beat == 'take' else 'wait'
        lead = pose_actor('impostor', IMPOSTOR_AT, t, [(shot['time'], bank, .48)],
                          scale=IMPOSTOR_SCALE, facing=IMPOSTOR_FACING)
        if beat == 'at-counter':
            clerk = pose_actor('teller', TELLER_AT, t, [(27.69, 'review', .44), (38.98, 'hesitate', .41)],
                               scale=1.02, weight_shifts=[(39.16,.018,.21,.54)])
            return [lead, clerk]
        return [lead]
    if beat in ('teller-review', 'hesitate', 'manager'):
        clerk = pose_actor('teller', TELLER_AT, t, [(16.39, 'review', .49), (37.39, 'hesitate', .43)],
                           scale=1.02, weight_shifts=[(37.73,.025,.21,.74)])
        if beat == 'manager':
            manager = pose_actor('manager', MANAGER_AT, t, [(35.47, 'explain', .49)])
            return [clerk, manager]
        return [clerk]
    if beat in PHONE_BEATS:
        return [pose_actor('holder', HOLDER_AT, t, [(11.48, 'call', 1.91), (26.36, 'deny', 1.15)],
                           scale=1.01, facing=.08)]
    return []


def animated_props(shot, t):
    beat = shot['beat']
    room = shot['set']
    if room == 'lobby':
        hide_group(COUNTER_ARM[0], beat == 'take')
        hide_group(CASH_ENVELOPE, beat == 'take')
        hide_group(CANE, beat in LOBBY_WITH_CUSTOMER)
        hide_group(CUSTOMER_ID, beat in {'id', 'at-counter', 'signature', 'name'})
    elif room == 'entrance':
        hide_group(EXIT_ENVELOPE, beat == 'exit')
        hide_group(EXIT_ARM[0], beat == 'exit')
    elif room == 'account-room':
        hide_group(PHONE_ARM[0], beat in PHONE_BEATS)
        hide_group(PHONE, beat in PHONE_BEATS)
    elif room == 'records':
        hide_group(TOTALS, beat == 'totals')
        hide_group(ANONYMOUS_ACCOUNT, beat == 'source')


def cane_from_hand(prop, hand, trail):
    prop.rotation_euler = (0, 0, trail)
    prop.location = hand - prop.rotation_euler.to_matrix() @ Vector(CANE_HANDLE)


def phone_action(t, hands):
    phone_raise = progress(t, PHONE_LIFT)
    upright = progress(t, PHONE_ROTATE)
    raised = PHONE_REST + Vector((0, .163 * phone_raise, 0))
    PHONE.location = raised.lerp(PHONE_EAR, upright)
    PHONE.rotation_euler = (-1.46 * upright, -.14 * upright, -.08 * upright)
    grip = PHONE.location + PHONE.rotation_euler.to_matrix() @ PHONE_GRIP
    shoulder = hands[0, 'shoulder']
    idle = shoulder + Vector((.045, -.257, .050))
    wrist = idle.lerp(grip, progress(t, PHONE_REACH))
    pose_reaching_arm(PHONE_ARM, shoulder, wrist, (.104, -.057 + .040 * upright, .055))


def envelope_action(t, hands):
    lift = progress(t, ENVELOPE_LIFT)
    carry = progress(t, ENVELOPE_CARRY)
    reach = progress(t, ENVELOPE_REACH)
    turn = progress(t, (42.92, 43.44))
    CASH_ENVELOPE.location = Vector(ENVELOPE_REST) + Vector((.141 * carry, .138 * lift - .034 * carry, .275 * carry))
    CASH_ENVELOPE.rotation_euler = (1.04 * turn, -.20 * carry, -.21 * carry)
    grip = CASH_ENVELOPE.location + CASH_ENVELOPE.rotation_euler.to_matrix() @ Vector(ENVELOPE_GRIP)
    shoulder = hands[0, 'shoulder']
    resting = shoulder + Vector((.052, -.197, .038))
    wrist = resting.lerp(grip, reach)
    wrist.y += .186 * math.sin(math.pi * reach)
    pose_reaching_arm(COUNTER_ARM, shoulder, wrist, (.065, .065, .057))


def attached_props(shot, t, hands):
    beat = shot['beat']
    if beat in PHONE_BEATS:
        phone_action(t, hands)
    if beat in LOBBY_WITH_CUSTOMER:
        hand = hands[0, 'L']
        # Account for the outer rim of the tilted rubber tip, the first point to touch the tile.
        length, radius = CANE_HANDLE[1], .013
        lean = math.acos(hand.y / math.hypot(length, radius)) + math.atan2(radius, length)
        cane_from_hand(CANE, hand, -lean)
    if beat == 'take':
        envelope_action(t, hands)
    if beat in ('arrival', 'exit'):
        cane_from_hand(EXIT_CANE, hands[0, 'L'], -.35)
        if beat == 'exit':
            pulse = math.sin(2 * math.pi * ((round(t * 30) - 1315) % WALK_CYCLE_FRAMES) / WALK_CYCLE_FRAMES)
            grip = hands[0, 'R'] + Vector((.045, .095 + .016 * pulse, .157))
            EXIT_ENVELOPE.rotation_euler = (1.04, -.20, -.21)
            EXIT_ENVELOPE.location = grip - EXIT_ENVELOPE.rotation_euler.to_matrix() @ Vector(ENVELOPE_GRIP)
            pose_reaching_arm(EXIT_ARM, hands[0, 'shoulder'], grip, (.104, -.067, .024))

def shot(time, setting, beat, start, end, *, lens=37, fstop=5, roll=.75, arc=0, action=''):
    return {'time': time, 'set': setting, 'beat': beat, 'from': (*start, lens),
            'to': (*end, lens), 'fstop': fstop, 'roll': roll, 'arc': arc, 'action': action}


SHOTS = [
    shot(0, 'boardroom', 'Executive meeting room',
         (1.63, 1.87, 3.06, .10, 1.63, .37), (1.36, 1.76, 2.69, .10, 1.66, .34), lens=42),
    shot(1.72, 'boardroom', 'Around the television',
         (1.84, 1.70, .228, .78, 1.55, .205), (1.38, 1.64, .106, .76, 1.53, .195), lens=45),
    shot(4.40, 'boardroom', 'The tissue wrapping',
         (1.23, 1.58, .072, .75, 1.535, .207), (1.06, 1.57, .108, .75, 1.535, .201), lens=42, fstop=7),
    shot(6.38, 'evidence', 'An allegation in federal court',
         (1.46, 1.73, 2.52, .84, 1.21, 1.29), (1.27, 1.61, 2.37, .84, 1.22, 1.29),
         lens=49, action='charge'),
    shot(7.92, 'boardroom', 'The engineer looks over his shoulder',
         (2.29, 1.51, 2.84, 1.04, .97, .79), (1.81, 1.49, 2.32, 1.03, 1.14, .77),
         lens=51, action='glance'),
    shot(10.32, 'boardroom', 'The device behind the TV',
         (1.58, 1.61, .191, .76, 1.535, .222), (1.37, 1.59, .137, .76, 1.532, .202), lens=40),
    shot(11.37, 'office', 'At the workstation',
         (-2.83, 1.57, 3.47, -1.56, .97, 1.39), (-2.64, 1.51, 3.15, -1.63, .98, 1.36),
         lens=57, fstop=7, action='typing'),
    shot(12.82, 'office', 'Chat history about a recorder',
         (.59, 1.68, 2.66, .18, 1.48, 1.08), (.39, 1.57, 2.37, .18, 1.47, 1.08),
         lens=54, fstop=7, action='query'),
    shot(15.27, 'office', 'The chatbot account link',
         (-.26, 1.69, 2.59, .16, 1.47, 1.08), (.01, 1.56, 2.38, .17, 1.46, 1.08),
         lens=53, fstop=7, action='account'),
    shot(17.37, 'aisle', 'The spy movie prop budget',
         (.60, 2.02, 1.43, .12, 1.64, .32), (.32, 1.91, 1.16, .10, 1.65, .32),
         lens=47, fstop=7, action='joke'),
    shot(19.81, 'aisle', 'One roll of toilet paper',
         (-.24, 1.92, 1.17, .10, 1.65, .32), (-.14, 1.84, 1.10, .10, 1.65, .32),
         lens=44, fstop=8, action='joke'),
    shot(21.23, 'boardroom', 'Security examines the recorder',
         (1.57, 1.57, .125, .82, 1.52, .183), (1.68, 1.62, .143, 1.03, 1.46, .17),
         lens=48, fstop=9, roll=.30, action='recover'),
    shot(23.92, 'evidence', 'Two days from alleged placement to discovery',
         (1.24, 1.65, 2.55, .83, 1.22, 1.28), (.91, 1.53, 2.34, .83, 1.22, 1.28),
         lens=49, fstop=7, action='two_days'),
    shot(26.67, 'office', 'OpenAI describes its internal AI analysis',
         (.83, 1.73, 2.59, .20, 1.48, 1.08), (.43, 1.60, 2.35, .17, 1.49, 1.08),
         lens=47, fstop=7, action='trace'),
    shot(29.90, 'office', 'The employee identified',
         (-.49, 1.66, 2.65, .13, 1.47, 1.08), (-.16, 1.60, 2.38, .17, 1.47, 1.08),
         lens=53, fstop=7, action='identity'),
    shot(31.56, 'evidence', 'The bag on the evidence bench',
         (-1.29, 1.95, 2.86, -.43, 1.18, 1.35), (-.99, 1.81, 2.37, -.46, 1.16, 1.37),
         lens=43, action='bag'),
    shot(33.29, 'evidence', 'Inside the bag',
         (-1.03, 1.99, 2.10, -.48, 1.08, 1.35), (-.70, 1.82, 1.98, -.47, 1.08, 1.31),
         lens=45, fstop=8, action='bag'),
    shot(36.65, 'evidence', 'The wallet and employee ID',
         (-.35, 2.08, 1.99, -.35, 1.046, 1.34), (-.32, 1.84, 1.82, -.34, 1.047, 1.34),
         lens=39, fstop=8, action='bag'),
    shot(38.43, 'evidence', 'The November court filing',
         (1.41, 1.69, 2.59, .83, 1.24, 1.28), (1.13, 1.62, 2.38, .84, 1.23, 1.28),
         lens=49, fstop=7, action='november'),
    shot(40.23, 'office', 'Hundreds of audio files',
         (.62, 1.68, 2.71, .17, 1.48, 1.08), (.43, 1.56, 2.39, .17, 1.46, 1.08),
         lens=55, fstop=7, action='files'),
    shot(43.04, 'office', 'Dozens of OpenAI recordings',
         (-.29, 1.69, 2.62, .17, 1.47, 1.08), (-.03, 1.56, 2.38, .17, 1.48, 1.08),
         lens=54, fstop=7, action='meetings'),
    shot(44.55, 'boardroom', 'Illustration of an executive meeting',
         (2.52, 1.74, 3.72, -.87, 1.32, 2.64), (2.15, 1.67, 3.59, -.89, 1.29, 2.64),
         lens=52, fstop=7, action='meeting'),
    shot(46.38, 'evidence', 'The not-guilty plea',
         (1.25, 1.57, 2.55, .83, 1.21, 1.29), (.97, 1.51, 2.37, .83, 1.21, 1.29),
         lens=50, fstop=8, action='plea'),
    shot(48.10, 'evidence', 'Federal wiretapping charge',
         (.43, 1.75, 2.28, .23, .969, 1.56), (.37, 1.58, 2.05, .23, .969, 1.56),
         lens=47, fstop=7, action='plea'),
    shot(49.97, 'aisle', 'Back to the bathroom aisle',
         (-.77, 1.96, 2.36, -.13, 1.79, .27), (-.43, 1.93, 2.23, .03, 1.79, .27),
         lens=53, fstop=7, action='roll'),
    shot(51.90, 'aisle', 'The toilet paper payoff',
         (.34, 1.99, 1.47, .09, 1.63, .305), (.15, 1.92, 1.30, .10, 1.63, .32),
         lens=43, fstop=8, action='roll'),
]

TOUCH = 22.22
PULL = 22.39
FREE = 22.67
HELD = 23.32
STANDING_SOLE = .0284
SEATED_SOLE = .0193
# At this card scale the seated hip is at .513 m when the soles are on the floor.
SEATED_SCALE = 1.055
REVIEW_TIMES = [(8.03, 'Engineer planted on the boardroom floor'),
                (11.45, 'Engineer and desk edge with both shoes in view'),
                (11.78, 'Hand reaches the key'), (12.03, 'Wrist clearance and end of key press'),
                (12.30, 'Hand lifts clear of keyboard'),
                (21.66, 'Hand starts its approach'), (TOUCH, 'Fingers meet the tissue'),
                (PULL, 'Grip takes the recorder weight'), (FREE, 'Recorder passes behind the television edge'),
                (23.08, 'Recorder and grip clear the television edge'), (HELD, 'Recorder held clear'),
                (45.30, 'Meeting participants seated behind the table'),
                (50.20, 'Paper roll moves on the shelf'), (52.42, 'Paper roll settles on the shelf')]


def pose_index(progress):
    return round(11 * clamp01(progress))


def actors(shot, t):
    action = shot['action']
    if action == 'recover':
        p = gradual((t - 21.23) / 1.93)
        return [{'card': f'security-recover-{pose_index(p)}', 'pos': (1.29, 1.01 * STANDING_SOLE, .61),
                 'scale': 1.01}]
    if action == 'glance':
        p = gradual((t - 7.94) / 1.95)
        return [{'card': f'engineer-glance-{pose_index(p)}', 'pos': (1.04, 1.02 * STANDING_SOLE, .81),
                 'scale': 1.02}]
    if action == 'typing':
        p = gradual((t - 11.37) / 1.38)
        # The desk starts at x=-1.33 m. Keep the actor entirely beyond that edge.
        return [{'card': f'engineer-typing-{pose_index(p)}', 'pos': (-1.86, .97 * STANDING_SOLE, 1.23),
                 'scale': .97}]
    if action == 'meeting':
        p = gradual((t - 44.55) / 1.73)
        height = SEATED_SCALE * SEATED_SOLE
        # The vertical leg drawing drops off the front edge of each seat.
        return [
            {'card': f'executive-speak-{pose_index(p)}', 'pos': (-.914, height, 3.12),
             'scale': SEATED_SCALE, 'seated': True, 'yaw': .34},
            {'card': f'counsel-listen-{pose_index(p)}', 'pos': (-.914, height, 2.12),
             'scale': SEATED_SCALE, 'seated': True, 'yaw': .58},
        ]
    return []


def animated_props(shot, t):
    action = shot['action']
    if shot['set'] == 'office':
        active = 'query' if action == 'typing' else action
        for key, visible in prompt_views.items():
            hide_group(visible, key == active)
        cursor = prompt_cursors[active]
        cursor.location.x = -.41 + .82 * gradual((t - shot['time'] + .10) / 1.62)
        action_key.location.y = .045 - .004 * key_press(t) if action == 'typing' else .045
    if shot['set'] == 'evidence':
        for key, visible in case_views.items():
            hide_group(visible, key == action and key != 'bag')
    recorder.location = recorder_seat
    if shot['set'] == 'aisle':
        p = clamp01((t - 49.97) / (52.42 - 49.97)) if action == 'roll' else 1
        hero_roll.location.x = .10 - .29 * (1 - p) ** 2
        hero_roll.rotation_euler.z = -hero_roll.location.x / .145
    if action == 'recover':
        clear = Vector((.169, -.018, -.075))
        carry = Vector((.336, -.099, .030))
        released = gradual((t - PULL) / (FREE - PULL))
        away = gradual((t - FREE) / (HELD - FREE))
        recorder.location += clear * released + (carry - clear) * away


def attached_props(shot, t, hands):
    enabled = shot['action'] == 'recover' and (0, 'shoulder') in hands
    hide_group(security_arm[0], enabled)
    if enabled:
        grip = recorder.location + recorder_grip
        approach = gradual((t - 21.66) / (TOUCH - 21.66))
        grip += Vector((.31, -.15, -.015)) * (1 - approach)
        pose_reaching_arm(security_arm, hands[0, 'shoulder'], grip, (.13, -.22, -.25))

    typing = shot['action'] == 'typing' and (0, 'shoulder') in hands
    hide_group(typing_arm[0], typing)
    if typing:
        grip = keyboard.location + action_key.location + Vector((0, .030, 0))
        grip.y += .072 * (1 - key_press(t))
        pose_reaching_arm(typing_arm, hands[0, 'shoulder'], grip, (-.035, .067, -.025))


def key_press(t):
    return gradual((t - 11.50) / .29) * (1 - gradual((t - 12.03) / .27))

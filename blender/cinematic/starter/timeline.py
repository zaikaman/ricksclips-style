# Silent calibration. Replace these shots with the story timed to its chosen take.
# Camera tuples contain position XYZ, aim XYZ and vertical field of view.
SHOTS = [
    {'beat': 'needle snaps', 'time': 0, 'set': 'workspace',
     'from': (.56,1.32,1.93, .38,1.03,1.30,41),
     'to': (.29,1.19,1.86, .38,1.02,1.31,39), 'fstop': 7.2, 'roll': .55},
    {'beat': 'operator reacts', 'time': .45, 'set': 'workspace', 'fstop': 6.5,
     'camera_keys': [
         (0, (.89,1.52,2.82, .02,1.09,.90,54)),
         (.27, (.71,1.78,2.88, -.11,1.25,.71,51)),
         (.75, (.20,1.85,2.81, -.19,1.29,.66,49)),
     ]},
]

REVIEW_TIMES = [(.22, 'Needle snaps across dial'), (.58, 'Operator reacts to the reading')]


def actors(shot, t):
    index = round(24 * gradual((t-.42)/.58))
    shift = .10 * (gradual((t-.44)/.17) - gradual((t-.64)/.34))
    return [{'card': f'maker-notice-{index}', 'pos': (-.33,0,.51),
             'scale': 1.0, 'lean': shift}]


def animated_props(shot, t):
    needle.rotation_euler.z = -.78 + 1.55*gradual((t-.06)/.25) - .16*gradual((t-.31)/.18)

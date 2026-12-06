"""Frame-aligned camera and interaction blocking for the approved narration."""

from pathlib import Path

def coverage(beat, set_name, start, entrance, exit, *, fstop=6.5, focus=None):
    shot = {'beat': beat, 'set': set_name, 'time': start, 'from': entrance, 'to': exit,
            'fstop': fstop, 'drift': .11, 'roll': .17}
    if focus:
        shot['focus_target'] = focus
    return shot



# The delivery auditor reads this file without Blender or an assembled scene.
production_scene = 'SETS' in globals()
project_sources = Path('Blender') if production_scene else Path(__file__).parent
shots_path = project_sources / 'shots.py'
exec(compile(shots_path.read_text(encoding='utf-8-sig'), str(shots_path), 'exec'))
faster_shots_path = project_sources / 'faster_shots.py'
exec(compile(faster_shots_path.read_text(encoding='utf-8-sig'), str(faster_shots_path), 'exec'))

GRAVITY = 9.81


def board_bag(time):
    motion = gradual((time + .08)/.54)
    return Vector((-.245+.035*motion, 1.115+.028*motion, .883)), -1.07-1.24*motion


def pour_path(index):
    chip = news_chips[index]
    release = .18 + index*.045
    local_x = (-.047,.052,-.018,.018)[index]
    local_z = (-.010,.007,.009,-.009)[index]
    bag_at, twist = board_bag(release)
    axis = Euler((0,0,twist)).to_matrix()
    start = bag_at + axis @ Vector((local_x, .009, local_z))
    drift = axis @ Vector((index*.027-.04, .36+index*.030, (index-1.5)*.16))
    turn = .22 + index*.78

    def drop(age):
        location = start + age*drift + Vector((0,-.5*GRAVITY*age**2,0))
        rotation = (.10*index+age*3.22, turn+age*2.6, -.28+age*2.65)
        return location, rotation

    low, high = 0., .5
    for _ in range(22):
        age = (low+high)*.5
        at, rotation = drop(age)
        if at.y - clear_height(chip, rotation) > desk_height:
            low = age
        else:
            high = age
    flight = high
    impact, landing_rotation = drop(flight)
    rebound = max(0., (GRAVITY*flight-drift.y)*.27)
    bounce = 2*rebound/GRAVITY
    return release, local_x, local_z, start, drift, turn, drop, flight, impact, landing_rotation, rebound, bounce


def animate_pour(time):
    at, twist = board_bag(time)
    news_bag.location = at
    news_bag.rotation_euler = (0,0,twist)
    bag_axis = news_bag.rotation_euler.to_matrix()
    for i, (chip, path) in enumerate(zip(news_chips, POURS)):
        release, local_x, local_z, start, drift, turn, drop, flight, impact, land_rotation, rebound, bounce = path
        if time < release:
            local_y = lerp_value(-.107+i*.016, .009, gradual((time+.13)/(release+.13)))
            chip.location = at + bag_axis @ Vector((local_x,local_y,local_z))
            chip.rotation_euler = (0,turn,twist+.10)
            continue
        age = time-release
        if age < flight:
            chip.location, chip.rotation_euler = drop(age)
            continue
        since = age-flight
        loft = max(0., rebound*since-.5*GRAVITY*since**2) if since < bounce else 0.
        slide_span = .25 + i*.028
        travel = 1-(1-clamp01(since/slide_span))**2
        settle = gradual(since/max(.20,bounce))
        rotation = tuple(lerp_value(a,b,settle) for a,b in zip(land_rotation,(0,turn+.55,0)))
        slide = drift*.082*travel
        chip_rotation(chip, (impact.x+slide.x,desk_height+loft,impact.z+slide.z),rotation)


if production_scene:
    POURS = [pour_path(i) for i in range(len(news_chips))]
    actions_path = project_sources / 'actions.py'
    exec(compile(actions_path.read_text(encoding='utf-8-sig'), str(actions_path), 'exec'))
    faster_actions_path = project_sources / 'faster_actions.py'
    exec(compile(faster_actions_path.read_text(encoding='utf-8-sig'), str(faster_actions_path), 'exec'))


# Keep the approved recut's action clock so hands, props and poses stay in sync.
PLAYBACK_SPEED = .88
DELIVERY_END = 59.0

paced_shots = []
for source_shot in SHOTS:
    start = source_shot['time'] / PLAYBACK_SPEED
    end = (DELIVERY_END if source_shot['end'] == PICTURE_END
           else source_shot['end'] / PLAYBACK_SPEED)
    shot = dict(source_shot, time=start, end=end, timing_source=source_shot)
    stretch = (end - start) / (source_shot['end'] - source_shot['time'])
    if 'camera_keys' in source_shot:
        shot['camera_keys'] = [(at * stretch, camera) for at, camera in source_shot['camera_keys']]
    paced_shots.append(shot)

payoff = paced_shots[-1]
payoff_source = payoff['timing_source']
payoff_stretch = (payoff['end'] - payoff['time']) / (PICTURE_END - payoff_source['time'])
REVIEW_TIMES = [
    (at / PLAYBACK_SPEED if at < payoff_source['time'] else
     payoff['time'] + (at - payoff_source['time']) * payoff_stretch, label)
    for at, label in REVIEW_TIMES
]
SHOTS = paced_shots


def source_playback(shot, time):
    source = shot['timing_source']
    progress = (time - shot['time']) / (shot['end'] - shot['time'])
    return source, source['time'] + progress * (source['end'] - source['time'])


if production_scene:
    recut_actors = actors
    recut_props = animated_props
    recut_attachments = attached_props

    def actors(shot, time):
        return recut_actors(*source_playback(shot, time))

    def animated_props(shot, time):
        recut_props(*source_playback(shot, time))

    def attached_props(shot, time, hands):
        source, at = source_playback(shot, time)
        recut_attachments(source, at, hands)


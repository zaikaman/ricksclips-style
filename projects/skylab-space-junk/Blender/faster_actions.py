
"""Resample approved blocking to the faster edit and stage its new actions."""

base_actors = actors
base_props = animated_props
base_attachments = attached_props


def playback(shot,time):
    original, first, last = shot['source']
    progress = clamp01((time-shot['time'])/(shot['end']-shot['time']))
    return original, lerp_value(first,last,progress)


def actors(shot,time):
    beat = shot['beat']
    if 'source' in shot:
        cast_poses = base_actors(*playback(shot,time))
        if beat=='alabama_carry':
            cast_poses[0]['card'] = cast_poses[0]['card'].replace('stan-','editor-',1)
        return cast_poses
    if shot['set']=='recovery':
        return [acting_pose('finder','study',(.82,0,-.16),time,8.26,1.56,scale=.87)]
    if beat=='raise_the_bag':
        return [acting_pose('stan','raise',STAN_YARD,time,20.42,.71,scale=.95)]
    if beat=='keys_to_the_city':
        return [
            acting_pose('stan','win',(-.48,0,.37),time,47.38,1.18,scale=.94),
            acting_pose('mayor','award',(.44,0,.34),time,47.42,1.2,scale=1.02),
        ]
    return []


def animate_runway(shot,time):
    local = clamp01((time-shot['time'])/(shot['end']-shot['time']))
    approach = shot['beat']=='runway_alabama'
    flight = 1-clamp01(local/.77) if approach else clamp01((local-.26)/.74)
    runway_plane.location = (-1.85 + 4.15*local**1.32,
                             .603 + .78*flight**2,.51-.24*local)
    runway_plane.rotation_euler = (0,-.14 if approach else .15,.175*gradual(flight))
    for label,obj in runway_signs.items():
        hide_group(obj, label==shot['beat'])


def animate_new_news_shot(beat,time):
    for group in (news_bag,prize,*(arm[0] for arm in news_hands)):
        hide_group(group,False)
    for chip in news_chips:
        chip.hide_render = True
    award_flash.data.energy = 0
    show_front_page = beat=='front_page'
    page = headline if show_front_page else verdict
    hide_group(headline,show_front_page)
    hide_group(verdict,not show_front_page)
    onset = 46.22 if show_front_page else 39.66
    advance = 1-(1-clamp01((time-onset)/.32))**3
    page.location = (-.235+.079*advance,desk_height+.0015,.846+.157*advance)
    page.rotation_euler = (0,-.22+.144*advance,0)


def animated_props(shot,time):
    beat = shot['beat']
    if 'source' in shot:
        if shot['set']=='news':
            hide_group(headline,False)
            hide_group(verdict,False)
        base_props(*playback(shot,time))
        if shot['set']=='terminal':
            for label,obj in recut_airport_signs.items():
                hide_group(obj,label==beat)
            if beat in recut_airport_signs:
                hide_group(arrivals_label,False)
                hide_group(departures_label,False)
        return
    if shot['set']=='runway':
        animate_runway(shot,time)
    elif shot['set']=='news':
        animate_new_news_shot(beat,time)
    elif beat=='raise_the_bag':
        hide_group(yard_bag,True)
        hide_group(yard_arm[0],False)
        for item in yard_air:
            item.hide_render=True
        for chip in yard_chips:
            chip.hide_render=False
    elif shot['set']=='city':
        transfer = gradual((time-47.56)/.82)
        city_key.location = (.295-.441*transfer,1.186+.089*transfer,.846+.012*transfer)
        city_key.rotation_euler = (0,.121-.101*transfer,-.16+.169*transfer)


def attached_props(shot,time,hands):
    if 'source' in shot:
        original, at = playback(shot,time)
        base_attachments(original,at,hands)
    elif shot['beat']=='raise_the_bag':
        tilt = -.09 + .16*gradual((time-20.42)/.54)
        yard_bag.rotation_euler=(0,0,tilt)
        rig=yard_bag.rotation_euler.to_matrix()
        yard_bag.location=hands[0,'L']+Vector((0,0,.033))-rig @ Vector((-.069,-.005,.009))
        fill_bag(yard_bag,yard_chips)
    elif shot['beat']=='keys_to_the_city':
        orientation = city_key.rotation_euler.to_matrix()
        bow = city_key.location + orientation @ Vector((-.237,.006,.011))
        shaft = city_key.location + orientation @ Vector((.20,-.016,.013))
        reach = gradual((time-47.51)/.42)
        release = gradual((time-48.43)/.26)
        direct_arm(key_hands[0],hands,0,Vector((-.36,1.07,.491)).lerp(bow,reach),(-.095,-.091,.057))
        direct_arm(key_hands[1],hands,1,shaft.lerp(Vector((.33,1.08,.49)),release),(.066,-.10,.048))


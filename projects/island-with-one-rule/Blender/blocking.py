"""Prop paths and pose banks for the timed visual beats."""


def ramp(frame, start, end):
    return gradual((frame - start) / (end - start))


def pose(name, bank, position, t, start, span, scale=.85, **style):
    return pose_actor(name, position, t, [(start / 30, bank, span / 30)], samples=25,
                      scale=scale, **style)


def on_boat(point):
    return service_launch.location + service_launch.rotation_euler.to_matrix() @ Vector(point)


def board_mark(frame):
    across = ramp(frame, 743, 762)
    lift = .37 * math.sin(math.pi * across)
    return (.65 + 1.17 * across, lift - .06 * across, .47)


def wave_palm(frame):
    phase = frame * .117
    return Vector((.32 + .19 * math.cos(phase), 1.19 + .13 * math.sin(phase),
                   1.39 + .075 * math.sin(phase + .25)))


def luggage_mark(frame):
    if frame < 1250:
        return (.53 + .38 * ramp(frame, 1193, 1234), 0, .54)
    across = ramp(frame, 1264, 1289)
    lift = .365 * ramp(frame, 1259, 1268) * (1 - ramp(frame, 1289, 1295))
    return (.91 + .65 * across, lift - .06 * ramp(frame, 1289, 1295), .54)


seats = ('guest', 'lilac', 'green', 'blue', 'rose', 'mint', 'amber', 'plum')
boat_beats = {'Deckhand steps aboard', 'Boat key hits its stop', 'Outboard coughs', 'The deckhand tries again'}
handoff_beats = {'The first guest presents a suitcase', 'Two hands on the suitcase'}
wave_beats = {'Mat snaps', 'Guest flags the launch', 'Launch meets the fender'}


def actors(shot, t):
    beat, area = shot['beat'], shot['set']
    start = shot['time'] * 30
    frame = t * 30
    if beat in wave_beats:
        swing = frame if frame < 80 else frame - 1146
        guest = pose('guest', 'signal', (.12, 0, 1.29), t, start, 25, .83,
                     lean=-.075 * math.sin(.13 * swing))
        if frame < 80:
            return [guest]
        return [guest, pose('technician', 'wait', on_boat((-.06, 0, .61)), t, 1167, 22, .76)]
    if beat == 'Owner turns the sign':
        return [pose('owner', 'grip', (-.26, 0, -1.25), t, 306, 32, .80, yaw=-.14)]
    if beat == 'Staff at the gate':
        return [pose('deckhand', 'notice', (.32, 0, -.96), t, 377, 25, .83),
                pose('owner', 'wait', (-.46, 0, -1.48), t, 385, 26, .75)]
    if beat == 'Guest makes herself at home':
        return [pose('guest', 'wait', (-.54, .029, .70), t, 420, 32, .75)]
    if beat == 'Yoga arms rise':
        return [pose(who, 'yoga', (x, .030, z), t, 460 + 3 * index, 24, .70)
                for index, (who, (x, z)) in enumerate(zip(seats, mat_marks))]
    if beat == 'Dinner rolls on the tray':
        return [pose('deckhand', 'grip', (-1.35, 0, .02), t, 500, 24, .81, yaw=.16)]
    if beat == 'Towel catches the breeze':
        return [pose('guest', 'wait', (-1.23, 0, 1.47), t, 535, 25, .78)]
    if beat == 'Midnight in the cabin':
        rise = ramp(frame, 650, 665)
        return [pose('guest', 'sit', (-1.30, .202, .40 + .025 * rise), t, 646, 25, .78,
                     seated=True, roll=1.15 * (1 - rise))]
    if beat == 'Brochure turns into a fan':
        return [pose('guest', 'heat', (-.62, 0, .63), t, 674, 32, .88),
                pose('lilac', 'wait', (.45, 0, -.53), t, 680, 34, .75)]
    if beat in boat_beats:
        if beat == 'Deckhand steps aboard':
            step = walk_actor('deckhand', 'walking', (.65, 0, .47), (1.82, -.06, .47), t,
                              onset=743 / 30, duration=19 / 30, cycles=1,
                              scale=.77, no_shadow=frame > 747, yaw=-.24)
            return [{**step, 'pos': board_mark(frame)}]
        if beat == 'Outboard coughs':
            return []
        return [pose('deckhand', 'grip', on_boat((-.12, 0, .52)), t, start + 2, 27, .79,
                     yaw=-.15, no_shadow=True)]
    if beat == 'Guest climbs the ridge':
        return [walk_actor('guest', 'walking', (-.83, 0, .67), (.23, 0, .37), t,
                           onset=921 / 30, duration=47 / 30, cycles=1.8,
                           scale=.83, yaw=-.15)]
    if beat == 'One bar':
        return [pose('guest', 'grip', (.10, 0, .53), t, 971, 22, .84, yaw=-.20)]
    if area == 'dispatch':
        return [pose('technician', 'grip' if beat == 'Tool case closes' else 'wait',
                     (-.24, 0, -.37), t, start + 2, 25, .92)]
    if beat == 'Owner stops at latch':
        return [pose('owner', 'hesitate', (-.41, 0, -2.47), t, 1080, 32, .85, yaw=-.22)]
    if beat == 'They see the empty benches':
        return [pose('guest', 'yoga', (.61, 0, .15), t, 1126, 34, .76),
                pose('lilac', 'wait', (-.34, 0, -.18), t, 1135, 28, .77),
                pose('green', 'wait', (-.27, 0, -.81), t, 1132, 28, .72)]
    if beat in handoff_beats:
        return [pose('guest', 'handoff', (.56, 0, .59), t, start + 2, 31, .76, yaw=.17),
                pose('technician', 'receive', on_boat((-.12, 0, .59)), t, start + 6, 33, .78,
                     yaw=-.19, no_shadow=True),
                pose('lilac', 'wait', (-.26, 0, .21), t, start + 10, 35, .68)]
    if beat == 'Guests leave aboard the launch':
        passengers = []
        for index, who in enumerate(seats):
            z = (-1.95, -1.26, -.60, .08)[index // 2]
            x = -.223 if index % 2 == 0 else .223
            passengers.append(pose(who, 'sit', on_boat((x, .179, z - .159)), t, 1302 + 4 * index, 59,
                                   .50, seated=True, yaw=.12))
        return [*passengers, pose('technician', 'wait', on_boat((.21, 0, .80)), t, 1312, 34,
                                  .78, no_shadow=True)]
    return []


def dock_props(beat, frame):
    service_launch.location = (1.89, -.06, .04)
    service_launch.rotation_euler.y = 0
    wake.location = (service_launch.location.x, waterline, service_launch.location.z - 2.25)
    wake.rotation_euler.y = 0
    wake.scale = (1, 1, 1)
    if frame < 103:
        travel = min(1, frame / 116)
        service_launch.location = (2.63 + 1.37 * travel, -.05 + .012 * math.sin(.11 * frame), -.17 - .54 * travel)
        service_launch.rotation_euler.y = 1.05
    elif 1080 <= frame < 1192:
        land = ramp(frame, 1114, 1183)
        service_launch.location = (3.78 - 1.89 * land, -.06 + .016 * (1 - land), -.77 + .81 * land)
        service_launch.rotation_euler.y = -.39 * (1 - land)
    elif frame >= 1301:
        depart = ramp(frame, 1304, 1407)
        service_launch.location = (1.89 + 2.39 * depart, -.06 + .012 * math.sin(.10 * frame),
                                   .04 + 4.55 * depart)
        service_launch.rotation_euler.y = .34 * depart
    moving = frame < 103 or 1120 <= frame < 1183 or frame > 1309
    hide_group(wake, moving)
    wake.location = on_boat((0, 0, -2.29))
    wake.location.y = waterline + .006
    wake.rotation_euler.y = service_launch.rotation_euler.y
    if 1165 <= frame < 1192:
        wake.scale = (1, 1, 1 - .58 * ramp(frame, 1165, 1183))
    dock_sun.data.color = (1, .75, .56) if frame >= 1080 else (1, .91, .80)
    dock_sun.data.energy = 1.75 if frame >= 1080 else 2.22
    buoy.location.y = -.40 + .055 * math.sin(.11 * frame)
    buoy.rotation_euler.z = .13 * math.sin(.087 * frame)

    sign_face.rotation_euler.y = -.72 + .76 * ramp(frame, 303, 346)
    gate_leaf.rotation_euler.y = 1.27 if frame < 1060 else -.065 * ramp(frame, 1097, 1106)
    boat_key.rotation_euler.z = -.68 * (ramp(frame, 783, 792) - ramp(frame, 806, 815))
    burst = ramp(frame, 807, 815) - ramp(frame, 821, 842)
    engine_cowl.rotation_euler.z = .13 * burst * math.sin(frame * 1.15)
    hide_group(engine_ripple, 810 <= frame < 846)
    ripple = .24 + 1.13 * ramp(frame, 810, 845)
    engine_ripple.scale = (ripple, 1, ripple)
    wheel.rotation_euler.z = .35 * ramp(frame, 1165, 1182)

    hide_group(carry_on, beat in handoff_beats or beat == 'They see the empty benches')
    carry_on.location = luggage_mark(frame)
    carry_on.rotation_euler.y = .13 * ramp(frame, 1267, 1284)
    if beat == 'They see the empty benches':
        carry_on.location = (.20 + .30 * ramp(frame, 1132, 1151), 0, .60)
    hide_group(signal_mat, beat in wave_beats or beat == 'Guests leave aboard the launch')
    if beat in wave_beats:
        pivot_frame = frame if frame < 80 else frame - 1146
        signal_mat.location = wave_palm(pivot_frame)
        signal_mat.rotation_euler = (-1.16, -.19 + .37 * math.cos(pivot_frame * .12),
                                     .76 * math.cos(pivot_frame * .117 + .28) - .38)
        for index, section in enumerate(mat_sections):
            section.rotation_euler.x = .067 * math.sin(pivot_frame * .19 - index * .36)
    elif beat == 'Guests leave aboard the launch':
        signal_mat.location = on_boat((.13, .10, -1.38))
        signal_mat.rotation_euler = (.01, 1.48 + service_launch.rotation_euler.y, 0)
        for index, section in enumerate(mat_sections):
            section.rotation_euler.x = .57 if index else 0


def animated_props(shot, t):
    beat, area, frame = shot['beat'], shot['set'], 30 * t
    outdoor_light(area, dusk=frame >= 1301, night=area == 'cabin')
    bay_ripple.inputs['W'].default_value = .21 * t
    bay_swell.inputs['Phase Offset'].default_value = -.65 * t
    if area == 'dock':
        dock_props(beat, frame)
    elif area == 'deck':
        hide_group(unroll, beat == 'Rewind to the rolled mat')
        unroll.location.z = 1.18 - 1.13 * ramp(frame, 153, 191)
        revealed = 1.28 - unroll.location.z if beat == 'Rewind to the rolled mat' else 1.26
        red_mat.location.z = 1.28 - revealed * .5
        red_mat.scale.z = revealed / 1.26
        unroll.rotation_euler.x = 16 * ramp(frame, 153, 191)
        unroll.scale = (1, 1 - .61 * ramp(frame, 160, 193), 1 - .61 * ramp(frame, 160, 193))
        receipt.location.x = 2.01 - .18 * ramp(frame, 108, 134)
        cover_brochure.rotation_euler.y = -.17 * ramp(frame, 249, 277)
        tray.location.x = -1.98 + .24 * ramp(frame, 499, 509)
        lid.location.y = .016 + .205 * ramp(frame, 513, 525)
        lid.rotation_euler.z = -.18 * ramp(frame, 514, 524)
        flutter = math.sin(math.pi * ramp(frame, 536, 561))
        towel.location.y = .435 + .10 * flutter
        towel.rotation_euler.x = .27 * flutter
        sunset = frame >= 1407
        deck_sun.data.color = (1, .67, .49) if sunset else (1, .92, .83)
        deck_sun.data.energy = 1.94 if sunset else 2.36
        final_brochure.rotation_euler.x = -.052 * math.sin(.09 * frame)
    elif area == 'cabin':
        tilt = (1 - ramp(frame, 608, 622)) * math.sin(.23 * frame)
        air_louver.rotation_euler.x = .39 * tilt
        air_led.hide_render = frame >= 622
        pillow.rotation_euler.x = -.32 * (ramp(frame, 649, 654) - ramp(frame, 659, 669))
        duvet.location.z = 1.06 + .28 * ramp(frame, 650, 671)
        hide_group(cabin_fan, beat == 'Brochure turns into a fan')
        for index, led in enumerate(router_lights):
            led.hide_render = frame >= 893 - index * 3 or (int(frame / 4) % 4 == index)
    elif area == 'hill':
        showing_phone = beat == 'One bar'
        hide_group(signal_phone, showing_phone)
        signal_bar.hide_render = not showing_phone or frame < 985
        search_status.hide_render = not showing_phone or frame >= 985
        connected_status.hide_render = not showing_phone or frame < 985
        signal_phone.rotation_euler.y = -.13 + .12 * ramp(frame, 973, 988)
    elif area == 'dispatch':
        case_lid.rotation_euler.x = -.86 * (1 - ramp(frame, 1011, 1030))


opening_label = None


def attach(rig, shoulder, palm, bend):
    root, _, _ = rig
    hide_group(root, True)
    root.location = (0, 0, 0)
    pose_stick_arm(rig, shoulder, Vector(palm), bend)


def attached_props(shot, t, hands):
    global opening_label
    beat, area, frame = shot['beat'], shot['set'], 30 * t
    if opening_label is None:
        opening_label = grp('Fiction label', parent=stage.camera)
        solid(opening_label, 'Label backing', (0, 0, -.005), (.322, .034, .006), mat_emit('#182a30', .68), bevel=.008)
        typography(opening_label, 'Opening context', 'FICTION INSPIRED BY A REAL RETREAT',
                   (0, 0, 0), .298, .017, mat_emit('#fff0d9', 1.36), font='C:/Windows/Fonts/arialbd.ttf')
    hide_group(opening_label, frame < 103)
    picture_height = .57 * math.tan(stage.cam_data.angle_y / 2)
    opening_label.location = (0, .79 * picture_height, -.57)
    opening_label.scale = (picture_height / .35,) * 3

    rigs = {'dock': (wave_arm, ignition_arm, suitcase_shore_arm, suitcase_boat_arm),
            'deck': (serve_arm,), 'cabin': (cabin_arm,), 'hill': (hill_arm,),
            'dispatch': (dispatch_arm,)}
    for rig in rigs.get(area, ()):
        hide_group(rig[0], False)

    shoulder = hands.get((0, 'shoulder'))
    if shoulder is not None:
        if beat in wave_beats:
            attach(wave_arm, shoulder, signal_mat.location, (0, -.095, .09))
        elif beat == 'Owner turns the sign':
            attach(ignition_arm, shoulder, Vector((-.66, .93, -1.15)), (-.03, -.13, .10))
        elif beat == 'Dinner rolls on the tray':
            knob = tray.location + Vector((0, lid.location.y + .128, .014))
            hand = shoulder.lerp(knob, ramp(frame, 501, 512))
            attach(serve_arm, shoulder, hand, (.09, -.08, .10))
        elif beat in ('Boat key hits its stop', 'The deckhand tries again'):
            key_palm = on_boat(boat_key.location + Vector((.012, .007, -.088)))
            attach(ignition_arm, shoulder, key_palm, (.051, -.10, .13))
        elif beat == 'Brochure turns into a fan':
            cabin_fan.location = (-.34, 1.06 + .12 * math.sin(frame * .28), .75)
            cabin_fan.rotation_euler.x = -.95 + .55 * math.sin(frame * .28)
            grip = cabin_fan.location + cabin_fan.rotation_euler.to_matrix() @ Vector((0, 0, -.16))
            attach(cabin_arm, shoulder, grip, (.04, -.12, .13))
        elif beat == 'One bar':
            signal_phone.location = (.49, 1.10 + .34 * ramp(frame, 972, 988), .61)
            attach(hill_arm, shoulder, signal_phone.location + Vector((-.038, -.064, .009)),
                   (.10, -.095, .13))
        elif beat == 'Tool case closes':
            target = tool_case.location + case_lid.location + case_lid.rotation_euler.to_matrix() @ Vector((.10, .062, .268))
            palm = (shoulder + Vector((.05, -.20, .11))).lerp(target, ramp(frame, 1002, 1011))
            attach(dispatch_arm, shoulder, palm, (.08, -.03, .12))
        elif beat in handoff_beats:
            active = ramp(frame, 1196, 1204) * (1 - ramp(frame, 1280, 1286))
            grip = carry_on.location + carry_on.rotation_euler.to_matrix() @ (suitcase_grip + Vector((-.035, 0, 0)))
            palm = (shoulder + Vector((.04, -.20, .027))).lerp(grip, active)
            attach(suitcase_shore_arm, shoulder, palm, (.05, -.10, .11))
    if beat in handoff_beats and (receiver := hands.get((1, 'shoulder'))) is not None:
        active = ramp(frame, 1264, 1277) * (1 - ramp(frame, 1295, 1300))
        grip = carry_on.location + carry_on.rotation_euler.to_matrix() @ (suitcase_grip + Vector((.035, 0, 0)))
        palm = (receiver + Vector((-.05, -.20, .032))).lerp(grip, active)
        attach(suitcase_boat_arm, receiver, palm, (-.05, -.10, .09))

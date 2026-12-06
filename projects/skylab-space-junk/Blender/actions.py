"""Performances and support changes driven by the checked narration times."""

STAN_DESK = (-.57,0,.33)
EDITOR_DESK = (.57,0,.17)
STAN_YARD = (.89,0,.66)
TECH_LAB = (-.33,0,.34)


def acting_pose(who, bank, position, time, start, span, **options):
    return pose_actor(who,position,time,[(start,bank,span)],samples=25,**options)


def actors(shot,time):
    beat = shot['beat']
    if beat in {'opener','desk_reaction'}:
        return [
            pose_actor('stan',STAN_DESK,time,[(0,'pour',2.1)],samples=25,scale=.94,
                       weight_shifts=[(.08,.034,.20,.55)]),
            acting_pose('editor','study',EDITOR_DESK,time,.25,2.05,scale=1.03),
        ]
    if beat == 'mission_control':
        return [acting_pose('controller','phone',(-.59,0,.24),time,6.56,1.58,scale=.98)]
    if beat == 'streaks':
        return [acting_pose('stan','crowd',(1.05,0,.66),time,10.65,1.6,scale=.90)]
    if beat in {'yard_reach','yard_lift'}:
        return [acting_pose('stan','pick',STAN_YARD,time,15.83,2.02,scale=.95)]
    if beat == 'yard_bag':
        return [acting_pose('stan','bag',STAN_YARD,time,23.54,1.28,scale=.95)]
    if beat == 'radio':
        return [acting_pose('producer','phone',(-.12,0,.22),time,27.89,1.68,scale=.97)]
    if beat == 'boarding':
        return [walk_actor('stan','carry',(-1.75,0,.18),(-.63,0,.19),time,onset=29.69,
                           duration=1.31,cycles=1.55,samples=25,scale=.88)]
    if beat in {'arrivals','press_crowd'}:
        return [
            acting_pose('stan','crowd',(-.46,0,.23),time,32.00,1.35,scale=.94),
            acting_pose('photographer','shot',(.86,0,.47),time,32.17,1.66,scale=.97,lean=-.035),
            acting_pose('reporter','shot',(-1.47,0,.64),time,32.61,1.24,
                        scale=.88, facing=.17),
            acting_pose('stringer','press',(.61,0,-.69),time,31.50,2.05,scale=.83),
        ]
    if beat == 'handoff':
        return [
            acting_pose('stan','pour',STAN_DESK,time,34.40,1.44,scale=.94),
            acting_pose('editor','receive',EDITOR_DESK,time,34.58,1.34,scale=1.03),
        ]
    if shot['set'] == 'lab' and beat != 'insulation':
        return [acting_pose('technician','examine',TECH_LAB,time,37.10,4.23,scale=.99)]
    if beat in {'award','award_amount','last_scrap'}:
        return [
            acting_pose('stan','win',STAN_DESK,time,44.02,2.59,scale=.94),
            acting_pose('editor','award',EDITOR_DESK,time,43.65,2.13,scale=1.03),
            acting_pose('photographer','press',(1.75,0,.45),time,44.54,2.4,scale=.99),
        ]
    return []


def orbit_pose(time):
    start = min(10.44,max(3.94,time))-3.94
    acceleration = max(0.,time-8.22)
    position = Vector((-.108*start,.12-.041*start,-.04))
    rotation = Euler((.17+start*.105, -.12+start*.082, -.21+start*.115+acceleration*.096))
    return position, rotation


def animate_orbit(time):
    station.location, station.rotation_euler = orbit_pose(time)
    detached = max(0.,time-9.19)
    workshop_wing.location = (-.48-detached*1.37,-.50-detached*.68,-.23-detached*.32)
    workshop_wing.rotation_euler = (detached*1.46,detached*.55,-detached*.89)
    for i, item in enumerate(orbit_shards):
        released = 8.76+i*.134
        age = time-released
        hide_group(item,age>=0)
        if age >= 0:
            center, orient = orbit_pose(released)
            origin = center + orient.to_matrix() @ Vector((-.96+.16*i,.27-.107*i,.65-.14*(i%3)))
            item.location = origin + age*Vector((-1.34-.17*i,.31-.147*i,-.36+.11*i))
            item.rotation_euler = (.12*i+age*.32, .09*i+age*.40, -.13-.145*i+.20*age)


def roof_pass(i):
    landing = 13.76+i*.085
    eave = 14.33+i*.07
    x0 = -.14-.19*i
    z0 = .22-.106*i
    end_x = .20-.26*i
    end_z = shed_eave_z
    vx = (end_x-x0)/(eave-landing)
    vz = (end_z-z0)/(eave-landing)
    edge_y = roof_surface(end_z)+.007
    vy = -shed_slope*vz
    flight = (vy+math.sqrt(vy**2+2*GRAVITY*edge_y))/GRAVITY
    return landing,eave,x0,z0,end_x,end_z,vx,vz,edge_y,vy,flight


ROOF_PASSES = [roof_pass(i) for i in range(len(yard_chips))]


def yard_landing(path):
    _,_,_,_,x,z,vx,vz,_,_,flight = path
    return Vector((x+vx*(flight+.035),0,z+vz*(flight+.035)))


def animate_roof(i,chip,time,path):
    landing,eave,x0,z0,end_x,end_z,vx,vz,edge_y,vy,flight = path
    yaw = i*.87+.22
    if time < landing:
        before = time-landing
        y = roof_surface(z0)+.007 - before*3.95 - .5*GRAVITY*before**2
        chip_rotation(chip,(x0+before*vx,y,z0+before*vz),(.09*i,yaw+before*.65,-.24+before*1.8))
        return
    if time < eave:
        age = time-landing
        z = z0+age*vz
        hops = max(0., math.sin(age*math.tau*6.4))*.032*math.exp(-age*6.7)
        chip_rotation(chip,(x0+age*vx,roof_surface(z)+.007+hops,z),(-.278,yaw+age*.79,-.24+age*.55))
        return
    if time < eave+flight:
        age = time-eave
        point = (end_x+age*vx,edge_y+vy*age-.5*GRAVITY*age**2,end_z+age*vz)
        chip_rotation(chip,point,(-.278+age*.70,yaw+(time-landing)*.79,-.24+age*2.15))
        return
    age = time-eave-flight
    easing = 1-(1-clamp01(age/.155))**2
    foot = yard_landing(path)
    foot.x += vx*.035*(easing-1)
    foot.z += vz*.035*(easing-1)
    hop = max(0., .87*age-.5*GRAVITY*age**2)
    tilt = (1-gradual(age/.21))*.131
    chip_rotation(chip,(foot.x,hop,foot.z),(tilt,yaw+1.17,-tilt))


def animate_yard(time,beat):
    for i, streak in enumerate(yard_air):
        streak.hide_render = beat != 'streaks'
        dt = time-10.44
        streak.location = (-4.18+.92*i+2.25*dt,2.88+.14*(i%4)-.50*dt,-2.14-i*.365)
    hide_group(yard_bag, beat == 'yard_bag')
    hide_group(yard_arm[0], beat in {'yard_reach','yard_lift','yard_bag'})
    for i, chip in enumerate(yard_chips):
        path = ROOF_PASSES[i]
        chip.hide_render = beat == 'streaks' or (beat == 'roof' and time < path[0]-.36)
        if beat == 'roof':
            animate_roof(i,chip,time,path)
        elif beat in {'yard_reach','yard_lift'}:
            foot = yard_landing(path)
            if i == 0:
                rise = gradual((time-17.07)/.67)
                foot += Vector((.219*rise,.613*rise,-.053*rise))
            chip.rotation_euler = (0,1.38+i*.87,0)
            chip.location = foot


def animate_map(time):
    progress = gradual((time-25.05)/2.66)
    route_airliner.location = map_start.lerp(map_end,progress) + Vector((0,math.sin(math.pi*progress)*.33,.156))
    route_airliner.rotation_euler = (.44,0,.32+.33*math.cos(math.pi*progress))
    for index, dot in enumerate(path_line):
        dot.hide_render = index > progress*(len(path_line)-1)+.1
    route_clock.rotation_euler.z = -1.46-3.1*gradual((time-26.68)/1.05)


def animate_news(beat,time):
    pouring = beat in {'opener','desk_reaction'}
    handoff = beat == 'handoff'
    winning = beat in {'award','award_amount','last_scrap'}
    hide_group(news_bag,pouring or handoff)
    hide_group(prize,winning)
    hide_group(news_hands[0][0],True)
    hide_group(news_hands[1][0],handoff or winning)
    award_flash.data.energy = 720 if 44.98<=time<45.05 else 0
    for i, chip in enumerate(news_chips):
        chip.hide_render = handoff and i >= 3
        if winning:
            chip.location = (-.243+i*.061,desk_height,.91+.031*(i%2))
            chip.rotation_euler = (0,.73*i,0)
    if pouring:
        animate_pour(time)
    if handoff:
        deliver = gradual((time-34.29)/.52)
        set_down = gradual((time-35.12)/.54)
        news_bag.rotation_euler = (0,0,-.126*(1-set_down))
        news_bag.location = (-.39+.58*deliver+.22*set_down,
                             lerp_value(1.231,desk_height-BAG_FLOOR,set_down),.826+.028*set_down)
        fill_bag(news_bag,news_chips[:3])
    if winning:
        pass_check = gradual((time-43.77)/1.40)
        reveal = gradual((time-45.30)/.79)
        lower = gradual((time-47.14)/.96)
        prize.location = (.287-.46*pass_check+.034*lower,1.185+.070*pass_check-.101*lower,.755+.051*reveal)
        prize.rotation_euler = (-.055, -.15+.137*reveal,.092-.121*pass_check)


def animate_lab(time,beat):
    hide_group(lab_arm[0],beat!='insulation')
    hide_group(tweezers,beat!='insulation')
    approach = gradual((time-38.90)/.36)
    lift = gradual((time-39.26)/.61)
    turn = gradual((time-40.37)/.57)
    lab_chip.location = (-.039-.025*lift,sample_floor+.190*lift,1.021-.042*lift)
    lab_chip.rotation_euler = (.17*turn,.23+.67*turn,.16*turn)
    tweezers.location = lab_chip.location + Vector((.012+.165*(1-approach),
                                                   .011+.116*(1-approach),.005))
    tweezers.rotation_euler = (0,-.23+.24*turn,.50-.19*approach-.11*turn)


def animated_props(shot,time):
    beat, set_name = shot['beat'],shot['set']
    if set_name == 'news':
        animate_news(beat,time)
    elif set_name == 'orbit':
        animate_orbit(time)
    elif set_name == 'mission':
        scan = gradual((time-6.34)/1.82)
        tracking_dot.location = (-.282+.557*scan,.134-.245*scan,.157)
        mission_toggle.rotation_euler.z = .44*gradual((time-7.05)/.28)
    elif set_name == 'yard':
        animate_yard(time,beat)
    elif set_name == 'press':
        feed = gradual((time-18.48)/2.26)
        news_sheet.location = (0,1.142,.50+.62*feed)
        press_clock.rotation_euler.z = -1.1-.18*(time-18.23)
        flywheel.rotation_euler.x = (time-18.23)*7.8
    elif set_name == 'route':
        animate_map(time)
    elif set_name == 'radio':
        pickup = gradual((time-28.64)/.81)
        telephone.location = (.68-.62*pickup,1.056+.57*pickup,.807-.38*pickup)
        telephone.rotation_euler = (0,.09,1.26*pickup)
    elif set_name == 'terminal':
        hide_group(arrivals_label,beat!='boarding')
        hide_group(departures_label,beat=='boarding')
        for camera in press_cameras:
            hide_group(camera, beat!='boarding')
        terminal_flash.data.energy = 695 if 32.91<=time<32.98 or 33.52<=time<33.57 else 0
    elif set_name == 'lab':
        animate_lab(time,beat)


def bag_grip(bag,side=-1):
    return bag.location + bag.rotation_euler.to_matrix() @ Vector((side*.069,-.005,.009))


def fill_bag(bag,chips):
    rotation = bag.rotation_euler.to_matrix()
    for index, chip in enumerate(chips):
        x,z = ((-.038,-.002),(.004,.002),(.038,-.002))[index]
        chip.location = bag.location+rotation @ Vector((x,BAG_FLOOR,z))
        chip.rotation_euler = bag.rotation_euler


def direct_arm(arm,hands,actor,grip,bend):
    pose_reaching_arm(arm,hands[actor,'shoulder'],Vector(grip),bend)


def attached_props(shot,time,hands):
    beat = shot['beat']
    if beat in {'opener','desk_reaction'}:
        direct_arm(news_hands[0],hands,0,bag_grip(news_bag),(-.084,-.105,.067))
    elif beat == 'mission_control':
        reach = gradual((time-6.51)/.54)
        contact = mission_toggle.location + mission_toggle.rotation_euler.to_matrix() @ Vector((0,.066,.011))
        grip = Vector((-.44,1.09,.48)).lerp(contact,reach)
        direct_arm(mission_arm,hands,0,grip,(-.064,-.077,.078))
    elif beat == 'handoff':
        first = bag_grip(news_bag)
        second = bag_grip(news_bag,1)
        let_go = gradual((time-35.03)/.26)
        reach = gradual((time-34.38)/.36)
        direct_arm(news_hands[0],hands,0,first.lerp(Vector((-.40,1.05,.489)),let_go),(-.072,-.14,.063))
        direct_arm(news_hands[1],hands,1,Vector((.431,1.075,.431)).lerp(second,reach),(.097,-.12,.072))
    elif beat in {'award','award_amount','last_scrap'}:
        orientation = prize.rotation_euler.to_matrix()
        left = prize.location + orientation @ Vector((-.224,-.012,.006))
        right = prize.location + orientation @ Vector((.224,.012,.006))
        reach = gradual((time-43.96)/.49)
        release = gradual((time-45.11)/.32)
        direct_arm(news_hands[0],hands,0,Vector((-.41,1.11,.486)).lerp(left,reach),(-.075,-.104,.048))
        direct_arm(news_hands[1],hands,1,right.lerp(Vector((.426,1.12,.484)),release),(.09,-.13,.071))
    elif beat in {'yard_reach','yard_lift'}:
        reach = gradual((time-16.54)/.53)
        contact = yard_chips[0].location + Vector((.008,.030,-.001))
        grip = Vector((.67,.48,.776)).lerp(contact,reach)
        direct_arm(yard_arm,hands,0,grip,(-.081,-.042,.062))
    elif beat == 'yard_bag':
        tilt = -.15+.11*gradual((time-24.31)/.28)
        yard_bag.rotation_euler = (0,0,tilt)
        rig = yard_bag.rotation_euler.to_matrix()
        yard_bag.location = hands[0,'L'] - rig @ Vector((-.069,-.005,.009)) + Vector((0,0,.033))
        fill_bag(yard_bag,yard_chips)
        age = time-24.20
        # The piece enters along the bag axis, with acceleration after release.
        fall = .065 - .5*GRAVITY*max(0.,age)**2
        local_y = max(BAG_FLOOR,fall)
        yard_chips[0].location = yard_bag.location + rig @ Vector((-.038,local_y,-.002))
        grip = yard_bag.location + rig @ Vector((-.038,.095,-.002))
        retract = gradual((time-24.20)/.37)
        grip = grip.lerp(Vector((.91,.902,.85)),retract)
        direct_arm(yard_arm,hands,0,grip,(.092,-.035,.061))
    elif beat == 'radio':
        reach = gradual((time-28.04)/.60)
        grip = Vector((.26,1.138,.524)).lerp(telephone.location+Vector((0,.03,.02)),reach)
        direct_arm(studio_arm,hands,0,grip,(.08,-.115,.10))
    elif shot['set'] == 'terminal':
        terminal_bag.rotation_euler = (0,.09,.11*math.sin((time-29.70)*6.9) if beat=='boarding' else -.12)
        transform = terminal_bag.rotation_euler.to_matrix()
        terminal_bag.location = hands[0,'R'] + Vector((0,0,.032)) - transform @ Vector((.069,-.005,.010))
        fill_bag(terminal_bag,terminal_chips)
        if beat != 'boarding':
            target = Vector((-.46,1.49,.26))
            for index, camera in enumerate(press_cameras):
                camera.location = hands[index+1,'R'] + Vector((0,.045,.029))
                delta = target-camera.location
                camera.rotation_euler = (-.16,math.atan2(delta.x,delta.z),0)
    elif shot['set'] == 'lab' and beat != 'insulation':
        grip = tweezers.location + tweezers.rotation_euler.to_matrix() @ Vector((.157,.029,0))
        direct_arm(lab_arm,hands,0,grip,(-.04,-.07,.053))


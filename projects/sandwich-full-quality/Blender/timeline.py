def camera(beat, stage, *keys, stop=4.8, roll=.45, focus=None):
    """Author camera time against the selected narration, in absolute seconds."""
    time = keys[0][0]
    return {
        'time':time, 'set':stage, 'beat':beat, 'fstop':stop, 'roll':roll,
        'focus_target':focus,
        'camera_keys':[(round(at-time,7),pose) for at,*pose in keys],
    }


SHOTS = [
    # See the plate leave one table and reach another in one geography.
    camera('first service','saloon',
        (0.0, -.30,1.57,2.49, -.64,1.02,1.37, 43),
        (.52, -.30,1.49,2.63, -.60,1.03,1.25, 44),
        (1.16, -.23,1.50,3.10, -.41,1.11,1.18, 46),
        (1.70, .12,1.55,3.32, -.02,1.15,1.20, 48),
        (2.49, .55,1.66,3.25, .58,1.13,1.26, 45),
        (3.10, .79,1.62,3.22, .81,1.13,1.25, 44),
        (3.63, .86,1.61,3.22, .88,1.15,1.24, 44)),
    camera('teaser bite','saloon',
        (3.63, 1.55,1.58,2.84, .92,1.16,1.18, 43),
        (4.15, 1.42,1.49,2.61, .93,1.22,1.16, 40),
        (4.68, 1.20,1.45,2.54, .91,1.30,1.16, 37),
        (5.27, 1.05,1.42,2.46, .89,1.32,1.14, 38)),
    camera('teaser cops','saloon',
        (5.27,-1.13,1.11,3.34, -.71,1.15,.52, 49),
        (5.73,-.78,1.36,3.43, -.48,1.19,.61, 48),
        (6.62,-.52,1.43,3.23, -.21,1.23,.62, 46)),
    camera('street establish','street',
        (6.62,-2.14,1.48,3.07, -.35,1.38,-.50, 51),
        (7.24,-1.74,1.56,2.93, -.36,1.50,-.55, 47),
        (8.39,-1.18,1.54,2.72, -.36,1.63,-.59, 44)),
    camera('law','street',
        (8.39,-.73,1.66,2.22, -.10,1.66,-.50, 43),
        (9.19,-.36,1.60,2.16, .01,1.63,-.54, 39),
        (9.74,.12,1.69,1.97, .07,1.57,-.53, 38),
        (10.84,.49,1.73,2.09, .07,1.55,-.50, 40),focus=(0,1.56,-.48)),
    camera('hotel sign','street',
        (10.84,1.76,1.72,2.47, 2.63,1.88,-.54, 49),
        (11.34,2.17,1.77,2.32, 2.79,2.06,-.59, 44),
        (12.11,2.60,1.82,2.27, 2.86,1.78,-.55, 42)),
    camera('meal','saloon',
        (12.11,1.22,1.40,2.47, .84,1.05,1.48, 40),
        (12.66,1.07,1.56,2.32, .85,.99,1.50, 43),
        (13.58,.84,1.62,2.45, .77,1.06,1.36, 45)),
    camera('beds','lodging',
        (13.58,-1.58,1.43,3.18, -.16,.92,.68, 48),
        (14.30,-1.11,1.64,3.29, -.19,.97,.75, 49),
        (15.20,-.42,1.62,3.24, .15,1.06,.68, 48),
        (15.49,-.29,1.64,3.19, .29,1.13,.60, 47)),
    camera('room','lodging',
        (15.49,.29,1.72,2.76, .55,1.51,-.18, 44),
        (16.20,.46,1.77,2.45, .71,1.74,-.43, 41),
        (17.41,.65,1.81,2.39, .77,1.82,-.48, 40)),
    camera('second service','saloon',
        (17.41,-1.27,1.16,2.66, -.41,1.02,1.29, 49),
        (18.07,-.83,1.46,3.13, -.33,1.16,1.23, 48),
        (18.61,-.31,1.63,3.39, .03,1.15,1.19, 46),
        (19.76,.24,1.68,3.44, .49,1.15,1.29, 47)),
    camera('second service','saloon',
        (19.76,1.44,1.50,2.91, .77,1.08,1.42, 45),
        (20.45,1.14,1.52,2.59, .76,.98,1.43, 41),
        (21.02,1.02,1.47,2.55, .89,1.01,1.59, 39),
        (21.59,1.00,1.43,2.48, .92,.97,1.64, 37),
        (22.02,.81,1.47,2.67, .77,1.04,1.52, 41)),
    camera('second service','saloon',
        (22.02,.81,1.47,2.67, .77,1.04,1.52, 41),
        (22.58,.36,1.58,3.12, .38,1.09,1.35, 44),
        (23.16,-.44,1.57,3.13, -.48,1.07,1.37, 46),
        (23.76,-.85,1.49,2.76, -.75,1.08,1.32, 44),
        (24.06,-.92,1.46,2.71, -.77,1.12,1.32, 44)),
    camera('brick','saloon',
        (24.06,1.17,1.67,3.02, .62,1.26,1.22, 47),
        (24.88,1.04,1.56,2.63, .72,1.13,1.35, 43),
        (25.58,.98,1.40,2.37, .75,.98,1.38, 41)),
    camera('brick','saloon',
        (25.58,1.02,1.094,1.97, .75,.932,1.37, 35),
        (26.12,.86,1.019,1.96, .75,.915,1.38, 33),
        (26.87,.63,1.052,1.99, .75,.925,1.38, 35),
        (27.99,.49,1.18,2.29, .73,.984,1.37, 38),focus=(.75,.94,1.38)),
    camera('brooklyn','street',
        (27.99,-1.98,1.57,3.04, -.55,1.83,-.59, 49),
        (28.59,-1.61,1.64,2.78, -.55,2.05,-.61, 45),
        (29.29,-1.19,1.80,2.66, -.46,2.15,-.52, 44),
        (30.18,-.84,1.64,2.73, -.22,1.54,-.42, 46)),
    camera('bite','saloon',
        (30.18,1.54,1.49,3.05, .89,1.18,1.20, 46),
        (31.24,1.23,1.46,2.79, .88,1.16,1.20, 42),
        (32.22,.98,1.54,2.45, .87,1.22,1.17, 41)),
    camera('bite','saloon',
        (32.22,.82,1.45,2.28, .93,1.29,1.13, 35),
        (33.10,.74,1.43,2.18, .918,1.33,1.12, 33),
        (34.28,.87,1.41,2.29, .867,1.32,1.13, 36),focus=(.88,1.30,1.14)),
    camera('tug','saloon',
        (34.28,-.10,1.60,3.03, .19,1.24,1.15, 47),
        (34.83,.12,1.51,2.83, .37,1.21,1.16, 45),
        (35.32,.40,1.52,2.78, .48,1.26,1.11, 45),
        (35.84,.62,1.54,2.87, .46,1.27,1.12, 46)),
    camera('report','precinct',
        (35.84,-1.78,1.37,3.58, -.60,1.12,.50, 49),
        (36.39,-1.17,1.43,3.29, -.39,1.12,.56, 48),
        (36.98,-.63,1.71,3.34, .23,1.33,.44, 48),
        (37.72,-.37,1.65,3.21, .35,1.42,.44, 47)),
    camera('separate','saloon',
        (37.72,-1.39,1.38,3.77, -.14,1.13,.83, 53),
        (38.21,-.86,1.48,3.79, .19,1.16,.98, 49),
        (38.64,-.21,1.58,3.70, .33,1.19,.95, 48),
        (39.28,.45,1.61,3.57, .44,1.24,.92, 47),
        (40.10,.68,1.55,3.29, .43,1.25,.91, 46)),
    camera('inspection','saloon',
        (40.10,.84,1.53,2.72, .32,1.28,.94, 42),
        (40.62,.70,1.52,2.57, .35,1.28,.93, 40),
        (41.53,.38,1.47,2.56, .22,1.23,1.00, 41)),
    camera('handoff','saloon',
        (41.53,.38,1.47,2.56, .22,1.23,1.00, 41),
        (42.11,.16,1.48,2.66, .17,1.23,1.02, 42),
        (42.60,-.13,1.54,2.58, .03,1.18,1.05, 39),
        (43.53,-.27,1.61,2.67, .10,1.18,1.11, 43)),
    camera('ending','saloon',
        (43.53,.35,1.46,2.76, .39,1.15,1.20, 43),
        (44.36,.62,1.41,2.55, .53,1.07,1.27, 42),
        (45.13,.92,1.41,2.53, .64,1.03,1.32, 42),
        (45.51,1.09,1.55,2.86, .62,1.15,1.26, 45),
        (1394/30,1.19,1.65,3.15, .59,1.16,1.24, 48)),
]


REVIEW_TIMES = [
    (9.27,'Law notice swings into reading position'), (36.91,'Messenger stops before answering officer'),
    (.38,'Opening hand closes on plate rim'), (.72,'Opening plate clears table'),
    (1.66,'Plate crosses gap between tables'), (2.96,'First delivery touches right table'),
    (3.22,'First plate grip releases'), (4.08,'Teaser diner reaches sandwich'),
    (4.77,'Teaser sandwich approaches mouth'), (18.36,'Service loop passes table edge'),
    (20.48,'Plate lands while the glass is clear'), (20.62,'Plate release pulls back above table'),
    (20.92,'Beer grip holds near plate'), (21.48,'Mug foot lands'),
    (21.72,'Mug grip releases before plate reach'), (22.17,'Plate grip before pickup'),
    (22.56,'Plate clears mug on its left'), (23.51,'Plate lands at next table'),
    (23.72,'Plate hand releases at table one'), (24.32,'Brick plate held level in the air'),
    (25.68,'Brick plate touches oak'), (25.93,'Brick plate released and wrist retracts'),
    (31.89,'Customer grip meets bread'), (32.42,'Sandwich lifts off plate'),
    (33.27,'Closest approach to mouth'), (35.05,'Barkeep grips opposite end'),
    (35.59,'Both hands hold at peak tug'), (38.22,'Officer reaches in'),
    (38.48,'Third hand secures sandwich'), (38.64,'Barkeep and diner let go'),
    (38.91,'Both men recoil with feet planted'), (39.20,'Officer draws sandwich clear'),
    (41.98,'Barkeep reaches to accept sandwich'),
    (42.42,'Police handoff shares the load'), (42.60,'Officer releases bread'),
    (44.87,'Final approach to plate'), (45.14,'Bread settles flat on china'),
    (45.37,'Final release and pullback'),
]

BAR_POS = (-.30,0,.82)
SERVICE_POS = (-.17,0,.89)
DINER_POS = (1.04,0,1.02)
REGULAR_POS = (-1.01,0,1.00)
COP_POS = (.35,0,.67)
PARTNER_POS = (-.82,0,.60)
CASE = {'teaser bite','bite','tug','separate','inspection','handoff','ending'}
SERVICE = {'first service','second service'}


def ease(t,a,b):
    return gradual((t-a)/(b-a))


def wave(t,a,b):
    return sin(pi*clamp01((t-a)/(b-a)))


def vlerp(a,b,q):
    return Vector(a).lerp(Vector(b),q)


def slide(t, start, end, a, b, c, d, lift):
    # Hold the horizontal coordinate during lift and set-down.
    pos = vlerp(start,end,ease(t,b,c))
    pos.y += lift*(ease(t,a,b)-ease(t,c,d))
    return pos


def plate_position(beat,t):
    if beat=='first service':
        return slide(t,PLATE_LEFT,PLATE_RIGHT,.51,1.10,2.52,2.96,.159)
    if t<21.9:
        arrival = slide(t,(-.56,TABLE_TOP,1.38),PLATE_RIGHT,16.99,17.46,19.91,20.48,.168)
        arrival.z -= .128*wave(t,17.46,19.91)
        return arrival
    return slide(t,PLATE_RIGHT,PLATE_LEFT,22.19,22.59,23.16,23.51,.167)


def beer_position(beat,t):
    if beat!='second service':
        return Vector(BEER_BASE)
    return slide(t,(1.014,TABLE_TOP,1.96),BEER_BASE,20.88,21.03,21.28,21.48,.112)


def brick_position(t):
    pos=Vector(PLATE_RIGHT)
    pos.y += .186*(1-clamp01((t-25.17)/(25.68-25.17))**2)
    return pos


def fight_time(beat,t):
    return 30.04+(t-3.63)*2.33 if beat=='teaser bite' else t


def case_position(t):
    near_mouth = (.880,1.278,1.147)
    seized = (.684,1.169,1.18)
    officer_hold = (.272,1.162,1.023)
    barkeep_hold = (.030,1.061,1.151)
    if t<34.18:
        return vlerp(FIGHT_BASE,near_mouth,ease(t,32.04,33.13))
    if t<38.55:
        pos = vlerp(near_mouth,seized,ease(t,34.55,35.09))
        amplitude = ease(t,35.06,35.27)*(1-ease(t,38.23,38.54))
        pos.x += .054*sin((t-35.06)*21)*amplitude
        pos.z += .018*sin((t-35.06)*14)*amplitude
        return pos
    if t<41.78:
        return vlerp(seized,officer_hold,ease(t,38.55,39.42))
    if t<42.67:
        return vlerp(officer_hold,barkeep_hold,ease(t,41.91,42.66))
    if t<45.14:
        pos = vlerp(barkeep_hold,FIGHT_BASE,ease(t,43.80,45.14))
        pos.y += .079*wave(t,43.80,45.14)
        return pos
    return Vector(FIGHT_BASE)


def person(who, action, q, where, *, scale=1., lean=0., rig=None, target=None,
           reach=0., elbow=(.04,-.045,.074)):
    return {'card':f'{who}-{action}-{round(clamp01(q)*11)}','pos':where,
            'scale':scale,'lean':lean,'rig':rig,'target':target,'reach':reach,'elbow':elbow}


def walkers(who,a,b,t,face,position,scale=1.):
    # Footfall phases are distance based rather than driven by speech.
    q = clamp01((t-a)/(b-a))
    x,y,z = position
    phase_of_stride = (q*2.6) % 1 if 0<q<1 else 0
    return person(who,'dash' if who=='runner' else 'approach',phase_of_stride,
                  (x,y,z),scale=scale,lean=face*.067)


def actors(shot,t):
    beat = shot['beat']
    if beat in {'law','street establish'}:
        return [person('barkeep','show',ease(t,6.67,10.40),(-.94,0,.26))]
    if beat=='hotel sign':
        return [person('barkeep','show',ease(t,10.86,11.90),(2.42,0,.34)),
                person('regular','watch',ease(t,11.38,12.09),(3.23,0,.27),scale=.94)]
    if beat=='brooklyn':
        return [person('barkeep','pose',ease(t,10.86,11.9),(.51,0,.23)),
                person('regular','watch',ease(t,28.22,30.14),(-.60,0,.40))]
    if beat in {'beds','room'}:
        return [person('barkeep','show',ease(t,13.7,16.37),(-.01,0,1.09)),
                person('regular','watch',ease(t,14.8,16.8),(1.38,0,.71),scale=.92)]
    if beat=='report':
        progress = ease(t,35.87,36.91)
        origin = (-1.38+1.40*progress,0,.81)
        kid = (walkers('runner',35.87,36.91,t,1,origin,.73) if t<36.91
               else person('runner','report',ease(t,36.91,37.68),origin,scale=.73))
        return [kid,person('officer','pose',ease(t,36.78,37.60),(.56,0,.49),scale=1.03),
                person('partner','halt',ease(t,37.07,37.61),(1.25,0,.27),scale=.96)]
    if beat=='teaser cops':
        rush = ease(t,5.34,6.48)
        return [walkers('officer',5.30,6.48,t,1,(-1.24+1.28*rush,0,.75),1.04),
                walkers('partner',5.34,6.6,t,1,(-1.94+1.30*rush,0,.55),.97)]
    if beat in SERVICE:
        p = plate_position(beat,t)
        if beat=='first service':
            reach = (.24+.76*ease(t,.0,.38))*(1-ease(t,2.97,3.22))
        else:
            reach = (1-ease(t,20.48,20.68)) if t<21 else ease(t,21.78,22.17)*(1-ease(t,23.52,23.75))
        grip = p+Vector((.032,.039,-.183))
        serving_beer = beat=='second service' and 20.68 <= t < 21.78
        if serving_beer:
            reach = ease(t,20.68,20.87)*(1-ease(t,21.50,21.72))
            grip = beer_position(beat,t)+Vector((-.119,.089,-.004))
        return [person('barkeep','service',ease(t,0,3.4) if t<4 else ease(t,17.4,23.45),
                       SERVICE_POS,rig=bartender_arm,target=grip,reach=reach),
                person('diner','wait',ease(t,1.62,3.28) if t<4 else ease(t,19.46,21.60),DINER_POS),
                person('regular','flinch',ease(t,22.57,23.59),REGULAR_POS)]
    if beat=='brick':
        catch = brick_position(t)+Vector((.032,.039,-.183))
        return [person('barkeep','service',ease(t,24.19,25.91),(.18,0,.89),
                       rig=bartender_arm,target=catch,reach=1-ease(t,25.72,25.96)),
                person('diner','recoil',ease(t,25.43,26.05),DINER_POS),
                person('regular','marvel',ease(t,25.42,27.21),REGULAR_POS)]
    if beat=='meal':
        return [person('barkeep','show',ease(t,24.19,27.30),BAR_POS),
                person('diner','wait',.72,DINER_POS),
                person('regular','marvel',ease(t,25.46,27.75),REGULAR_POS)]

    history = fight_time(beat,t)
    snack = case_position(history)
    bar_grip = snack+Vector((-.106,.031,.018))
    diner_grip = snack+Vector((.105,.030,.010))
    cop_grip = snack+Vector((.024,.013,.108))
    bar_reach = (ease(history,34.63,35.05)*(1-ease(history,38.57,38.74))+
                 ease(history,41.88,42.40)*(1-ease(history,45.17,45.43)))
    diner_reach = ease(history,31.26,31.89)*(1-ease(history,38.55,38.79))
    cop_reach = ease(history,38.19,38.48)*(1-ease(history,42.44,42.70))
    keep_barkeep_arm = history>=34.25
    keep_diner_arm = history<38.92
    weight_into_pull = ease(history,37.73,38.42)*(1-ease(history,38.59,38.84))
    weight_back = ease(history,38.58,38.88)*(1-ease(history,39.06,39.72))
    cast = [
        person('barkeep','seize' if keep_barkeep_arm else 'pose',
               ease(history,34.45,35.19),BAR_POS,rig=bartender_arm if keep_barkeep_arm else None,
               target=bar_grip,reach=bar_reach,elbow=(-.024,-.042,.078),
               lean=-.053*weight_into_pull+.101*weight_back),
        person('diner',('bite' if history<34.34 else 'tug') if keep_diner_arm else 'recoil',
               ease(history,31.20,33.48) if history<34.34 else ease(history,34.59,39.47),
               DINER_POS,rig=customer_arm if keep_diner_arm else None,target=diner_grip,
               reach=diner_reach,elbow=(.085,-.09,.030),lean=.060*weight_into_pull-.123*weight_back),
        person('regular','marvel',ease(history,34.55,38.14),REGULAR_POS),
    ]
    if history>=37.72:
        if history<38.29:
            q=ease(history,37.72,38.29)
            officer=walkers('officer',37.72,38.29,history,1,(-.018+.368*q,0,-.016+.686*q))
        else:
            officer = person('officer','inspect' if history<41.53 else 'award',
                             ease(history,39.22,42.40),COP_POS,rig=officer_arm,
                             target=cop_grip,reach=cop_reach,
                             elbow=(.048,-.048-.044*cop_reach,.025+.048*cop_reach))
        q=ease(history,37.74,38.83)
        partner = (walkers('partner',37.74,38.83,history,1,
                          (PARTNER_POS[0]-.54*(1-q),0,PARTNER_POS[2]-.60*(1-q)),.97)
                   if history<38.83 else
                   person('partner','halt',ease(history,38.83,39.31),PARTNER_POS,scale=.97))
        cast.extend((officer,partner))
    return cast


def animated_props(shot,t):
    beat=shot['beat']
    if shot['set']=='street':
        street_law.rotation_euler.x = .69*(1-ease(t,8.65,9.27))-.115*wave(t,9.19,9.52)
        hide_group(street_sign,beat in {'street establish','law','brooklyn','hotel sign'})
        hide_group(street_hotel,beat=='hotel sign')
        hide_group(street_police,beat=='report')
        hide_group(street_law,beat=='law')
        return
    if shot['set']!='saloon':
        return
    hide_group(dining_haze, beat in {'separate','inspection','handoff','ending'})
    hide_group(service_plate,beat in SERVICE or beat=='meal')
    hide_group(brick_plate,beat=='brick')
    hide_group(fight_plate,beat in CASE)
    hide_group(fight_sandwich,beat in CASE)
    hide_group(beer,beat not in {'first service','teaser cops','brick'})
    hide_group(other_beer,beat not in {'brick','teaser cops'})
    if beat in SERVICE:
        service_plate.location = plate_position(beat,t)
    elif beat=='meal':
        service_plate.location = PLATE_RIGHT
    if beat=='brick':
        brick_plate.location = brick_position(t)
    if beat in CASE:
        fight_sandwich.location=case_position(fight_time(beat,t))
    beer.location = beer_position(beat,t)
    beer.rotation_euler.y = pi
    clock_hand.rotation_euler.z = -.108*t
    for i,flame in enumerate(lamps):
        flame.scale.y = .047+.004*sin(t*8+i)+.002*sin(t*15+.57*i)


def attached_props(shot,t,hands):
    if shot['set']!='saloon':
        return
    for rig in (bartender_arm,customer_arm,officer_arm):
        hide_group(rig[0],False)
    for index,actor in enumerate(actors(shot,t)):
        rig=actor['rig']
        if rig is None:
            continue
        shoulder=hands[index,'shoulder']
        side = -1 if rig is customer_arm else 1
        rest = shoulder+Vector((side*.114,-.200,.035))
        hand = rest.lerp(actor['target'],actor['reach'])
        hide_group(rig[0],True)
        pose_reaching_arm(rig,shoulder,hand,actor['elbow'])


def accent_at(shot,t,base):
    if shot['beat']=='brick':
        after=t-25.68
        if 0<=after<.22:
            base[1] += .019*sin(after*63)*(1-after/.22)**2
    return base

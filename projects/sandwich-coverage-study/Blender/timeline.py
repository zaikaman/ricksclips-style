# Shot and contact times follow the supplied ElevenLabs take at 30 fps.
def shot(t, beat, begin, end, *, stage='saloon', lens=45, stop=4.2, roll=1.1):
    return {'time':t, 'beat':beat, 'set':stage,
            'from':(*begin,lens), 'to':(*end,lens), 'fstop':stop, 'roll':roll}


SHOTS = [
    shot(0,'first service',(-.49,1.23,2.48,-.67,1.02,1.38),(.22,1.32,2.88,.02,1.09,1.38),lens=53),
    shot(1.66,'first service',(.26,1.38,3.05,.18,1.12,1.39),(.83,1.60,3.41,.66,1.21,1.32),lens=49),
    shot(3.68,'teaser bite',(1.23,1.49,3.01,.91,1.22,1.18),(.91,1.44,2.66,.98,1.36,1.16),lens=47),
    shot(5.34,'teaser cops',(-1.26,1.34,3.26,-.54,1.17,.38),(-.7,1.46,2.97,-.16,1.24,.46),lens=50),
    shot(6.57,'law',(-.76,1.79,2.65,-.18,1.80,-.59),(.15,1.63,2.30,.00,1.64,-.59),stage='street',lens=46),
    shot(8.47,'law',(.54,1.65,2.52,.02,1.61,-.58),(-.32,1.54,2.19,0,1.57,-.58),stage='street',lens=45),
    shot(10.86,'hotel sign',(-.68,1.73,2.35,0,2.35,-.54),(.31,2.30,2.13,0,2.32,-.57),stage='street',lens=40),
    shot(12.12,'meal',(.96,1.72,3.09,.72,1.22,1.27),(.41,1.39,2.47,.67,1.00,1.42),lens=51),
    shot(13.66,'beds',(1.43,1.81,3.66,.33,1.05,.82),(.24,1.67,3.54,-.24,1.11,.82),stage='lodging',lens=52),
    shot(15.53,'room',(.51,1.77,2.92,.38,1.35,.07),(.63,2.08,2.39,.60,1.82,-.27),stage='lodging',lens=48),
    shot(17.40,'second service',(-.75,1.77,3.63,-.39,1.18,1.29),(.22,1.62,3.34,.45,1.16,1.31),lens=55),
    shot(19.52,'second service',(.57,1.52,2.80,.68,1.05,1.40),(.97,1.42,2.66,.76,1.03,1.40),lens=49),
    shot(20.84,'second service',(1.66,1.53,2.89,.97,1.08,1.51),(1.11,1.47,2.65,.95,1.02,1.51),lens=51),
    shot(22.03,'second service',(.91,1.72,3.31,.63,1.05,1.36),(-.74,1.59,3.23,-.64,1.10,1.37),lens=55),
    shot(23.33,'second service',(-1.26,1.64,2.99,-.76,1.16,1.32),(-.85,1.52,2.59,-.75,1.12,1.36),lens=50),
    shot(24.06,'brick',(1.27,1.54,2.76,.77,1.03,1.38),(.96,1.48,2.30,.75,.99,1.39),lens=46),
    shot(25.37,'brick',(.46,1.07,2.14,.75,.895,1.38),(.94,1.014,1.93,.75,.878,1.37),lens=40,stop=6.0),
    shot(27.08,'brick',(.91,1.20,2.12,.78,1.0,1.38),(1.32,1.63,2.89,.79,1.13,1.35),lens=47),
    shot(28.23,'brooklyn',(-1.13,1.74,2.88,-.13,1.64,-.43),(-.31,1.56,2.60,-.04,1.46,-.48),stage='street',lens=48),
    shot(30.18,'bite',(1.39,1.57,3.00,.82,1.18,1.22),(.80,1.44,2.65,.73,1.28,1.16),lens=46),
    shot(32.26,'bite',(.57,1.45,2.44,.80,1.33,1.13),(1.16,1.50,2.55,.80,1.35,1.11),lens=42),
    shot(34.22,'tug',(1.34,1.52,3.10,.50,1.26,1.22),(.00,1.59,2.99,.41,1.23,1.16),lens=55),
    shot(35.86,'report',(-1.34,1.32,3.28,-.62,1.18,.44),(.50,1.41,3.19,.15,1.31,.41),stage='street',lens=57),
    shot(37.72,'separate',(-1.36,1.43,3.92,-.29,1.14,.87),(.19,1.64,4.03,.29,1.21,1.03),lens=55),
    shot(39.27,'separate',(.90,1.63,3.54,.37,1.23,.91),(.16,1.53,3.18,.24,1.20,.86),lens=55),
    shot(40.13,'inspection',(-.60,1.54,3.12,.08,1.24,.97),(-.23,1.49,2.86,.14,1.26,.96),lens=52),
    shot(41.55,'handoff',(.85,1.58,2.94,.17,1.24,1.03),(.12,1.42,2.50,.16,1.21,1.01),lens=51),
    shot(43.32,'ending',(.00,1.50,2.48,.18,1.24,1.05),(.54,1.59,2.71,.37,1.16,1.22),lens=55),
    shot(44.52,'ending',(.42,1.38,2.46,.44,1.06,1.32),(.92,1.32,2.27,.64,.99,1.35),lens=50,stop=5.0),
]

REVIEW_TIMES = [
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
    return 30.04+(t-3.68)*2.18 if beat=='teaser bite' else t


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
    if beat=='law':
        return [person('barkeep','show',ease(t,6.67,10.40),(-.94,0,.26))]
    if beat in {'hotel sign','brooklyn'}:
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
        hide_group(street_sign,beat in {'law','brooklyn'})
        hide_group(street_hotel,beat=='hotel sign')
        hide_group(street_police,beat=='report')
        hide_group(street_law,beat=='law')
        return
    if shot['set']!='saloon':
        return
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
    # Keep adjacent views of one action connected by a continuous camera move.
    index = SHOTS.index(shot)
    if index==0:
        follow=ease(t,.03,.41)*(1-ease(t,1.37,1.66))
        plate=plate_position('first service',t)
        base[0] -= .105*follow
        base[2] += .185*follow
        base[3] = lerp_value(base[3],plate.x+.156,follow)
        base[4] = lerp_value(base[4],1.045+.095*(plate.y-TABLE_TOP)/.159,follow)
    if index:
        prior = SHOTS[index-1]
        if prior['beat']==shot['beat'] or (prior['beat'],shot['beat']) in {
            ('beds','room'),('bite','tug'),('separate','inspection'),
            ('inspection','handoff'),('handoff','ending')
        }:
            blend = ease(t,shot['time'],shot['time']+.24)
            base = [lerp_value(a,b,blend) for a,b in zip(prior['to'],base)]
    if shot['beat']=='brick':
        after=t-25.68
        if 0<=after<.23:
            base[1] += .036*sin(after*63)*(1-after/.23)**2
    return base

# Coverage study. Keep the original models and grips with the original take.
# Use one continuous camera path through grab, crossing, landing and reaction.
SHOTS = [
    {'time':0., 'beat':'first service', 'set':'saloon', 'fstop':5.6, 'roll':.35,
     'camera_keys': [
         (0., (-.25,1.57,2.41, -.68,.95,1.38, 42)),
         (.53, (-.26,1.49,2.56, -.59,1.01,1.24, 45)),
         (1.17, (-.21,1.48,2.95, -.44,1.11,1.19, 45)),
         (1.69, (.14,1.54,3.20, -.02,1.13,1.21, 47)),
         (2.49, (.55,1.68,3.23, .58,1.14,1.26, 45)),
         (3.07, (.78,1.64,3.24, .81,1.15,1.24, 45)),
         (3.70, (.85,1.62,3.24, .88,1.16,1.24, 45)),
     ]},
]
REVIEW_TIMES = [(t,label) for t,label in REVIEW_TIMES if t < 3.7]

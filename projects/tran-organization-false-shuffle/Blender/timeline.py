"""Picture timing for the production take, 1526 frames at 30 fps."""
from math import pi, radians, sin


def shot(time, key, beat, start, end, *, set_name='casino', fstop=5, arc=1, roll=.7):
    return {'time':time, 'key':key, 'beat':beat, 'set':set_name, 'from':start, 'to':end,
            'fstop':fstop, 'arc':arc, 'roll':roll}


SHOE_IN = (.228,1.185,.859, .105,.951,.524,48)
SHOE_OUT = (.165,1.209,.887, -.015,.952,.608,49)
SHOTS = [
    shot(0,'shoe','Opening card draw',SHOE_IN,SHOE_OUT,fstop=11,arc=0,roll=0),
    shot(1.93,'opening','Up to $7 million',(.67,1.56,1.57, .333,1.024,.516,46),
         (.44,1.47,1.47, .333,1.021,.520,45),fstop=8),
    shot(4.96,'introduce','San Diego, 2002',(-.96,1.74,2.39, -.67,1.23,.03,45),
         (-.77,1.58,2.26, -.66,1.19,.06,44)),
    shot(7.83,'van','Van Thu Tran',(-.45,1.66,1.55, -.385,1.17,-.159,42),
         (-.20,1.61,1.40, -.38,1.17,-.17,41)),
    shot(10.51,'bribe','Bribing the dealer',(.32,1.58,1.34, .071,.95,.70,38),
         (.16,1.52,1.29, .002,.959,.698,36),fstop=9,arc=.25),
    shot(13.00,'overhead','The false shuffle',(.035,1.75,1.136, .084,.942,.691,43),
         (.015,1.68,1.079, .084,.948,.687,41),fstop=10,arc=.15),
    shot(15.25,'order','The order stays the same',(.08,1.78,1.059, .087,.940,.644,45),
         (.051,1.72,1.092, .087,.946,.646,44),fstop=10,arc=.04),
    shot(17.90,'slug','The preserved run',(-.18,1.64,1.09, .086,.945,.651,45),
         (-.08,1.56,1.07, .089,.948,.643,45),fstop=10,arc=.12),
    shot(19.71,'shoe','The sequence returns',SHOE_IN,SHOE_OUT,fstop=11,arc=0,roll=0),
    shot(21.55,'next','A bigger bet',(1.11,1.68,1.67, .741,.973,.998,42),
         (.97,1.62,1.57, .748,.975,.955,39),fstop=10,arc=.25),
    shot(24.78,'spotter','Concealed microphones',(.86,1.64,1.58, .44,1.12,-.07,44),
        (.66,1.57,1.44, .43,1.12,-.09,43)),
    shot(27.90,'operator','Computer operator',(.39,1.59,1.93, -.15,1.18,.29,46),
         (.22,1.54,1.77, -.16,1.19,.30,45),set_name='office',fstop=7),
    shot(29.72,'terminal','The computer finds the pattern',(.38,1.43,1.09, .097,1.165,.417,35),
         (.24,1.40,.990, .087,1.169,.411,35),set_name='office',fstop=8,arc=.18),
    shot(31.60,'cities','Twenty-nine casinos',(.32,1.72,1.97, .0,1.62,.13,50),
         (.10,1.67,1.87, .0,1.60,.13,48),set_name='map',fstop=10),
    shot(35.02,'indiana','Resorts East Chicago',(.24,1.51,1.20, .081,1.32,.14,42),
        (.12,1.45,1.105, .079,1.318,.135,42),set_name='map',fstop=10,arc=.12),
    shot(39.45,'agent','The undercover dealer',(.11,1.72,2.41, -.35,1.217,.125,45),
         (-.36,1.63,2.02, -.43,1.289,.066,41)),
    shot(42.84,'agent_close','Undercover reveal',(-.17,1.59,1.56, -.39,1.225,-.12,37),
         (-.29,1.58,1.49, -.44,1.272,-.145,36)),
    shot(44.22,'reaction','The crew reacts',(1.61,1.61,2.23, 1.30,1.434,.79,43),
         (1.45,1.56,2.07, 1.36,1.46,.82,41)),
    shot(46.69,'payoff','An undercover investigation',(.30,1.61,1.32, .01,.89,.612,39),
         (.16,1.54,1.24, .01,.89,.62,36),set_name='office',fstop=10,arc=.12),
    shot(48.72,'file','Forty-seven indicted',(.23,1.63,1.27, .076,.906,.655,44),
         (.085,1.51,1.17, .035,.901,.614,40),set_name='office',fstop=10,arc=.12),
]

DEAL_PHASES = {'approach':.13,'touch':.25,'clear':.53,'turn':.75,'release':.85,'land':.89}
HERO_DURATION = {0:1.87,19.71:1.77}
REVIEW_TIMES = [
    (start+duration*event_at,'Card '+name)
    for start,duration in HERO_DURATION.items()
    for name,event_at in DEAL_PHASES.items()
]
REVIEW_TIMES += [
    (10.95,'Envelope hand contact'), (11.32,'Envelope shelf clearance'),
    (12.05,'Envelope stops and release'),
    (13.26,'Shuffle packet grips'), (14.27,'Lifted packet clears lower packet'),
    (14.68,'Upper packet settles'), (14.93,'Shuffle hand release'),
    (22.18,'Chip stack contact'), (22.75,'Chip stack closest to betting ring'),
    (23.0,'Chip stack stops'), (23.24,'Chip hand release'),
    (48.77,'File in hand'), (49.31,'File clears keyboard'),
    (49.76,'File settles on mat'), (50.04,'File hand release'),
    (5.65,'Van greets'), (8.40,'Van points'), (9.48,'Van leans in'),
    (25.53,'Spotter checks receiver'), (26.82,'Spotter signals'),
    (28.21,'Operator spots the pattern'), (29.40,'Operator answers'),
    (39.86,'Dealer looks right'), (41.13,'Dealer looks back'),
    (43.35,'Undercover dealer reacts'), (44.91,'Bettor recoils'), (45.60,'Bettor freezes'),
]


def actors(shot,t):
    key = shot['key']
    if key == 'introduce':
        return [pose_actor('van',(-.43,0,-.24),t,
            [(5.43,'greet',.40),(6.54,'lower',.44)], scale=.87,
            weight_shifts=[(5.44,-.055,.14,.34),(6.57,.044,.16,.34)])]
    if key == 'van':
        return [pose_actor('van',(-.43,0,-.24),t,
            [(8.18,'point',.39),(9.29,'lean_in',.33),(9.95,'finish',.38)],
            scale=.87, weight_shifts=[(8.19,-.082,.13,.38),(9.30,.074,.15,.34)])]
    if key == 'next':
        # The push and hold use the original shoulder-to-chip contact.
        return [pose_actor('bettor',(1.39,.45,.81),t,
            [(21.55,'bet',2.16)],scale=.82,seated=True)]
    if key == 'spotter':
        spotter = pose_actor('watch',(.42,0,-.09),t,
            [(25.19,'listen',.40),(26.55,'signal',.39),(27.16,'conceal',.39)],
            scale=.87, weight_shifts=[(25.2,.065,.15,.32),(26.59,-.075,.13,.33)])
        dealer = pose_actor('dealer',(-.43,0,-.24),t,[(26.54,'glance',.47)],scale=.87)
        return [spotter,dealer]
    if key == 'operator':
        return [pose_actor('tech',(-.36,.12,.023),t,
            [(27.97,'notice',.31),(28.64,'answer',.34),(29.19,'confirm',.31)],
            scale=.91,seated=True,weight_shifts=[(28.01,-.043,.12,.24),(29.18,.040,.12,.24)])]
    if key in ('agent','agent_close'):
        if key == 'agent':
            cues = [(39.66,'check',.33),(40.90,'return',.36),(42.04,'mask',.34)]
            shifts = [(39.66,-.068,.14,.33),(40.91,.073,.16,.36)]
        else:
            cues = [(43.11,'flash',.33),(43.71,'settle',.34)]
            shifts = [(43.14,-.081,.14,.32),(43.70,.040,.13,.27)]
        cover = pose_actor('agent',(-.43,0,-.24),t,cues,scale=.88,weight_shifts=shifts)
        bettor = pose_actor('bettor',(1.39,.45,.81),t,
            [(40.47,'watch',.43)],scale=.78,seated=True)
        lookout = pose_actor('watch',(.44,0,-.34),t,[(41.62,'watch',.47)],scale=.82)
        return [cover,bettor,lookout]
    if key == 'reaction':
        bettor = pose_actor('bettor',(1.39,.45,.81),t,
            [(44.68,'jolt',.32),(45.35,'doubt',.36),(46.09,'sink',.39)],
            scale=.86,seated=True,weight_shifts=[(44.70,-.061,.12,.28),(45.39,.047,.11,.29)])
        lookout = pose_actor('watch',(.44,0,-.34),t,[(45.00,'watch',.41)],scale=.82)
        return [bettor,lookout]
    return []


def show_props(items, visible):
    for item in items:
        show_set_object(item,visible)


def phase_at(value,start,end):
    return gradual((value-start)/(end-start))


def move_prop_hand(hand, grip, retreat, spin=0):
    hand.location = Vector(grip)+Vector(retreat)
    hand.rotation_euler = (0,spin,0)
    sign = -1 if spin else 1
    shoulder = (hand.location.x+sign*.41, hand.location.y+.18, hand.location.z+.15)
    trail_sleeve(hand,shoulder,(sign*.075,.061,.037))


def table_actions(key,t):
    is_dealing = key=='shoe'
    show_props((deal_card,deal_hand,rigid_back),is_dealing)
    show_props((win_marker,),key=='opening')
    show_props((city_badge,),key=='introduce')
    show_props((earpiece,mic),key=='spotter')
    show_props((bet_arm[0],),key=='next')
    show_props((envelope,envelope_hand),key=='bribe')
    show_props(shuffle_packets+shuffle_hands,key=='overhead')
    show_props(table_cards,key in ('order','slug','next','reaction'))
    if key in ('order','slug','next','reaction'):
        for index,card in enumerate(table_cards):
            angle = CARD_PORTRAIT_ANGLE + (0,.025,.05)[index]
            laid_card(card,-.022+index*.109,.642,face_up=True,angle=angle)
    if is_dealing:
        start = 0 if t<2 else 19.71
        progress = clamp01((t-start)/HERO_DURATION[start])
        samples, grip, axis, normal = shoe_pose(progress)
        write_paper(deal_card,samples)
        place_dealer_hand(deal_hand,grip,axis,normal,progress)
    elif key == 'bribe':
        slide = phase_at(t,10.95,12.05)
        envelope.location.x = lerp_value(.154,-.078,slide)
        take = 1-phase_at(t,10.51,10.95)
        leave = phase_at(t,12.05,12.45)
        move_prop_hand(envelope_hand,
                       (envelope.location.x+.076,FELT_Y+.0035,.697),
                       (.085*(take+leave),.045*(take+leave),.059*leave))
    elif key == 'overhead':
        align = phase_at(t,13.26,13.93)
        raise_packet = phase_at(t,13.94,14.15)
        stack_again = phase_at(t,14.15,14.52)
        settle = phase_at(t,14.52,14.68)
        take = 1-phase_at(t,13.0,13.26)
        for index,(packet,hand) in enumerate(zip(shuffle_packets,shuffle_hands)):
            side = -1 if index==0 else 1
            x = .076+side*lerp_value(.089,.052,align)
            y = FELT_Y
            z = .686+side*.009
            if index:
                # Finish the apparent cut with both piles squared in one footprint.
                x -= .104*stack_again
                z -= .018*stack_again
                y += .026*raise_packet-.02164*settle
            packet.location = (x,y,z)
            leave = phase_at(t,14.20,14.60) if not index else phase_at(t,14.68,15.12)
            move_prop_hand(hand,(x+side*.043,y+.0042,z+.020),
                           (side*.080*(take+leave),.065*(take+leave),.012*leave),
                           0 if side>0 else pi)
    bet_movement = phase_at(t,22.18,23.0) if key=='next' else 0
    bet_stack.location.x = lerp_value(.754,.582,bet_movement)
    bet_stack.location.z = lerp_value(1.075,.919,bet_movement)


def office_actions(key,t):
    on_computer = key in ('operator','terminal')
    show_props((terminal,keyboard),on_computer)
    show_props((sequences,),on_computer and t>=28.05)
    show_props((match,),on_computer and t>=30.08)
    show_props((evidence_card,evidence_tag),key=='payoff')
    show_props((file_folder,file_hand),key=='file')
    if key=='file':
        settle = phase_at(t,48.77,49.76)
        file_folder.location = (.03,DESK_Y+.082*(1-settle),.608+.095*(1-settle))
        file_folder.rotation_euler.y = -.08*(1-settle)
        leave = phase_at(t,49.76,50.04)
        forecorner = file_folder.rotation_euler.to_matrix() @ Vector((folder_w/2,.010,.079))
        grip = file_folder.location + forecorner
        move_prop_hand(file_hand,grip,(.107*leave,.075*leave,.01*leave))


def animated_props(shot,t):
    key = shot['key']
    if shot['set']=='casino':
        table_actions(key,t)
    elif shot['set']=='office':
        office_actions(key,t)
    elif shot['set']=='map':
        show_props((loss_card,),key=='indiana')


def attached_props(shot,t,hands):
    if shot['key'] == 'spotter':
        card = stage.slots[0][0]
        transform = card.rotation_euler.to_matrix()
        for item, point in ((earpiece,(-.264,1.428,.016)),(mic,(.018,1.086,.016))):
            item.location = card.location + transform @ (Vector(point)*.87)
            item.rotation_euler = card.rotation_euler
    elif shot['key'] == 'next':
        shoulder = hands[0,'shoulder']
        contact = Vector((bet_stack.location.x+.016,FELT_Y+.029,bet_stack.location.z+.041))
        approach = phase_at(t,21.63,22.18)
        release = phase_at(t,23.0,23.24)
        reach = approach*(1-release)
        resting = shoulder+Vector((.047,-.091,.056))
        grip = resting.lerp(contact,reach)
        pose_reaching_arm(bet_arm,shoulder,grip,(.128,.061,.055))


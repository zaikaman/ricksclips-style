"""Narration-locked scene coverage, contact actions and camera moves."""

# The Blender scene and the delivery audit both read this shot list.
def shot(beat, at, place, start, end, *, stop=8., roll=.56, **more):
    return {'beat': beat, 'time': at, 'set': place, 'from': start, 'to': end,
            'fstop': stop, 'roll': roll, **more}


SHOTS = [
    shot('Gold slides under the merchant', 0, 'town',
         (.64,1.10,3.80, .05,.95,1.21,61), (.24,1.31,3.67, 0,1.14,1.10,55), stop=7.1),
    shot('Merchant above the pile', .97, 'town',
         (-.51,1.68,4.07, 0,1.28,1.06,51), (-.06,1.82,4.32, 0,1.31,1.14,51)),
    shot('One last coin', 2.10, 'town',
         (.75,1.62,4.10, .02,1.21,2.01,44), (.48,1.36,3.89, .10,1.10,1.98,43), stop=6.5),
    shot('The chicken arrives', 3.70, 'town',
         (-.48,.60,3.91, -.18,.71,2.03,56), (.19,.75,4.18, -.04,.97,2.02,54)),
    shot('Two lines on the slate', 4.83, 'slate',
         (-.49,1.07,4.41, -.05,1.22,.04,49), (.19,1.45,4.03, 0,1.30,-.03,49)),
    shot('Hand between the rooftops', 6.29, 'town',
         (1.27,2.90,5.15, .02,3.88,-1.45,45), (.65,4.15,5.79, .0,3.47,-1.66,48)),
    shot('Coins lift off the street', 8.15, 'town',
         (-.68,.77,3.61, .05,.51,1.16,46), (-.10,1.47,4.17, .0,1.18,1.08,50)),
    shot('The houses are gone', 9.43, 'town',
         (.02,2.55,6.10, .18,2.15,-1.30,49), (-.82,3.65,6.80, .14,1.78,-3.22,53)),
    shot('The fields are gone', 10.50, 'town',
         (2.2,10.7,3.8, -.2,.08,-9.82,48), (-.63,10.85,2.88, -.2,.10,-10.73,51)),
    shot('The first three empty barrels', 11.34, 'square',
         (.42,1.44,5.21, .02,1.00,.87,48), (-.64,1.67,5.77, -.02,1.04,.66,50)),
    shot('Everyone is hungry', 12.42, 'square',
         (.40,4.55,6.89, .0,.68,-.62,42), (.08,5.54,7.52, .03,.69,-.75,48)),
    shot('A chicken drops to each household', 13.66, 'square',
         (.52,3.10,6.07, 0,2.52,-.15,47), (-.18,1.80,5.90, 0,1.02,.64,50)),
    shot('First group gathers', 15.30, 'square',
         (-.56,1.38,5.03, .0,1.12,.75,50), (-.15,1.50,4.86, 0,1.21,.91,48)),
    shot('Dinner cooks at night', 16.72, 'fire',
         (.51,1.46,5.16, .04,1.00,.91,49), (-.50,1.11,4.64, .0,1.06,.87,49), stop=7.),
    shot('One bite of the drumstick', 17.82, 'fire',
         (.57,1.54,3.99, .05,1.39,1.03,43), (.05,1.65,3.70, 0,1.43,1.03,44)),
    shot('An empty barrel in the morning', 19.20, 'bare',
         (-.34,1.51,4.13, .0,1.40,1.02,44), (.33,1.41,4.09, .0,1.30,1.04,45)),
    shot('Nothing left but bones', 20.11, 'bare',
         (.55,.52,3.10, .03,.086,1.82,52), (-.32,.40,2.83, .04,.095,1.80,49), stop=5.8),
    shot('The keepers hold on to their birds', 21.44, 'yard',
         (.58,1.22,5.44, .14,1.11,.63,50), (1.24,1.42,5.56, .36,1.15,.81,49)),
    shot('The hen and her eggs', 23.28, 'yard',
         (.76,1.52,3.85, .19,1.08,1.17,50), (.38,1.68,3.71, .01,.97,1.41,49), stop=7.2),
    shot('The rooster stays alive too', 24.78, 'yard',
         (-.96,1.50,3.73, -.62,1.18,.74,49), (-.47,1.67,3.58, -.59,1.28,.73,48)),
    shot('The third group sees a deal', 26.30, 'yard',
         (.82,1.56,5.88, .30,1.18,-.13,52), (.28,1.75,4.44, .18,1.48,.85,52)),
    shot('They bring their birds together', 27.83, 'yard',
         (-.88,1.48,5.51, .0,1.13,.38,51), (.76,1.81,5.01, 0,1.03,.32,51)),
    shot('Eggs change hands at the coop', 29.25, 'yard',
         (.84,1.96,4.31, .14,1.06,.99,48), (-.35,1.52,3.81, .05,1.04,1.05,45)),
    shot('The keepers want eggs', 30.73, 'slate',
         (-.55,1.02,3.94, -.10,1.38,-.04,50), (.04,1.37,4.05, -.04,1.34,-.10,47)),
    shot('The breeders want chickens', 32.12, 'slate',
         (.58,1.29,4.04, .05,1.32,-.10,49), (.20,1.58,3.71, .07,1.27,-.07,48)),
    shot('Inside the warm coop', 33.65, 'nest',
         (1.21,1.42,2.85, -.14,.53,.51,51), (.55,1.14,2.55, -.14,.56,.55,50), stop=6.6),
    shot('The first shell opens', 34.69, 'nest',
         (.39,.86,2.16, -.19,.60,.58,51), (-.22,1.03,2.11, -.13,.67,.58,50), stop=7.2),
    shot('Chicks find their feet', 36.04, 'nest',
         (-.88,.93,2.43, -.16,.59,.55,50), (.22,.95,2.25, .09,.60,.72,49), stop=7.4),
    shot('Young hens lay their own eggs', 37.15, 'nest',
         (.71,1.19,2.64, .19,.75,.48,51), (-.29,1.25,2.42, .09,.62,.75,51), stop=8.),
    shot('A single coop', 38.79, 'farm',
         (.33,1.54,3.92, -2.1,.79,-.70,47), (-.69,2.07,4.15, -2.01,.98,-.98,45)),
    shot('Now rows of coops', 39.70, 'farm',
         (-.58,3.79,5.47, -.74,1.04,-3.62,50), (1.76,8.83,7.77, .03,.97,-4.53,54)),
    shot('The first group has nothing to eat', 40.90, 'bare',
         (-.92,.63,4.79, .0,.68,.88,47), (.06,1.53,5.1, .0,1.05,.95,50)),
    shot('The first group complains', 42.62, 'bare',
         (.80,1.50,4.37, -.39,1.16,.80,51), (-.53,1.77,5.17, -.27,1.02,.75,52)),
    shot('The second group lives comfortably', 44.17, 'porch',
         (-1.15,1.23,6.04, .0,1.08,1.15,48), (.43,1.48,5.62, 0,1.10,1.19,50)),
    shot('Breakfast from the porch', 45.39, 'porch',
         (-.83,1.10,4.98, -.64,.78,1.54,54), (-.41,1.38,4.70, -.45,.95,1.42,52)),
    shot('The third group is surrounded by birds', 46.20, 'farm',
         (.82,1.29,5.35, .0,1.02,1.00,50), (-.57,1.92,5.76, .0,.89,.74,53)),
    shot('An overhead look at the crowded farm', 47.54, 'farm',
         (-.62,5.13,7.25, -.14,.31,-2.91,55), (1.09,11.89,6.60, .05,.33,-3.42,57)),
    shot('The breeder offers a job', 48.94, 'bare',
         (-.37,1.48,5.38, -.37,1.24,.77,50), (.44,1.58,5.51, -.37,1.23,1.01,49)),
    shot('The worker is paid an egg', 50.49, 'bare',
         (.28,1.44,4.19, .34,1.05,1.08,50), (.67,1.49,4.04, .31,1.05,1.11,49), stop=8.),
    shot('Everybody started with one chicken', 51.52, 'map',
         (-1.96,4.1,6.63, -.11,.52,2.32,49), (-1.1,8.89,7.32, 0,.33,.63,53)),
    shot('From bare parcel to poultry farm', 52.77, 'map',
         (-1.22,9.1,7.8, 0,.27,-.96,58), (1.13,13.20,7.05, 0,.24,-2.15,54)),
    shot('Some work for eggs', 53.64, 'bare',
         (-.57,1.21,4.64, .03,1.02,1.08,51), (.20,1.37,4.25, .03,1.06,1.10,50)),
    shot('Some have enough', 55.08, 'porch',
         (.61,1.56,5.49, 0,1.09,1.20,52), (-.68,1.61,5.72, .0,1.17,1.17,53)),
    shot('Back on top of the gold', 56.66, 'town',
         (-.80,1.27,4.44, .0,1.09,1.06,56), (.28,1.87,4.54, .0,1.34,1.09,52)),
]

REVIEW_TIMES = [
    (.23, 'Gold clears the front of the pile'),
    (3.12, 'Last coin sits against the palm'),
    (4.19, 'Chicken steps across the street'),
    (14.95, 'Gift chicken approaches the keeper'),
    (15.16, 'The worker steadies the descending bird'),
    (15.40, 'Chicken feet settle on the barrel perch'),
    (18.51, 'Drumstick reaches the mouth'),
    (23.98, 'Hen’s feet and egg basket have separate supports'),
    (25.37, 'Rooster turns on the barrel perch'),
    (28.64, 'Three birds walk clear of the coop ramp and the cast'),
    (29.96, 'Egg basket crosses between the keepers'),
    (30.31, 'Receiving hand supports the basket'),
    (35.14, 'Shell clears the chick’s head'),
    (36.60, 'Chick steps free of the lower shell'),
    (37.85, 'New egg rolls onto the nest bedding'),
    (45.54, 'Porch birds clear the stairs'),
    (46.97, 'Flock birds clear coops and one another'),
    (50.96, 'The egg changes hands'),
    (51.26, 'Egg rests against the worker’s palm'),
]

# Blender executes the performance helpers in its assembled scene namespace.
if 'bpy' in globals():
    performance = Path('Blender/performance.py')
    exec(compile(performance.read_text(encoding='utf-8-sig'), str(performance), 'exec'))
    gift_hand = moving(square, 'Hand giving chickens')
    for part in hand.children:
        copy = part.copy()
        S.collection.objects.link(copy)
        copy.parent = gift_hand


RICH_BEATS = {'Gold slides under the merchant', 'Merchant above the pile', 'Back on top of the gold'}
TOWN_POOR_BEATS = {'One last coin', 'The chicken arrives', 'Coins lift off the street',
                  'The houses are gone', 'The fields are gone'}
GIFT_BEATS = {'A chicken drops to each household', 'First group gathers'}
HATCH_BEATS = {'Inside the warm coop', 'The first shell opens', 'Chicks find their feet'}
DEAL_BEATS = {'They bring their birds together', 'Eggs change hands at the coop'}
POOR = ('baker', 'worker', 'mason')
KEEPERS = ('cooper', 'keeper', 'miller')
BREEDERS = ('partner', 'merchant', 'runner')


def pulse(t, center, span):
    return max(0, 1-abs(t-center)/span)


def cue(name, pose, x,y,z, t, onset=0, span=.57, *, steps=12, scale=1., lean=0., yaw=0.):
    return pose_actor(name,(x,y,z),t,[(onset,pose,span)],samples=steps,scale=scale,lean=lean,yaw=yaw)


def barrel_group(names, t, onset, *, bank='worry', steps=12, offset=0, gray=False):
    return [cue(name+'Gray' if gray else name,bank,x,.087,z-.055,t,onset+i*.121,.59,steps=steps,scale=.91,
                lean=.029*math.sin((t-onset)*4+i),yaw=.11*(i-1))
            for i,(name,(x,z)) in enumerate(zip(names,barrel_spots[offset:offset+len(names)]))]


def actors(shot,t):
    key, place, first = shot['beat'],shot['set'],shot['time']
    if place == 'town':
        if key in RICH_BEATS:
            return [cue('merchant','smile',0,.51,1.04,t,first+.21,scale=1.02,
                        lean=.047*math.sin((t-first)*2.9))]
        if key in TOWN_POOR_BEATS and key != 'The fields are gone':
            return [cue('worker','coin',0,0,1.92,t,2.03,.63,steps=16,scale=1.0,
                        lean=.07*math.sin(t*2.1))]
    if place == 'square':
        gray = t < 14.45
        if key == 'The first three empty barrels':
            main = barrel_group(POOR,t,11.45,gray=gray)
        else:
            main = barrel_group(POOR,t,14.78,bank='receive',steps=18,gray=gray)
            if t < 13.5:
                main = barrel_group(POOR,t,11.54,gray=gray)
        if key in GIFT_BEATS:
            main[1]=cue('workerGray' if gray else 'worker','catch',0,.087,.975,t,14.62,.77,
                        steps=16,scale=.91)
        back = barrel_group(KEEPERS,t,14.69,bank='receive',steps=18,offset=3,gray=gray)
        far = barrel_group(BREEDERS,t,14.71,bank='receive',steps=18,offset=6,gray=gray)
        return main + back + far
    if place == 'fire':
        group = barrel_group(POOR,t,16.98)
        group[1] = cue('worker','eat',0,.087,.98,t,18.03,1.01,steps=18,scale=.91)
        return group
    if place == 'bare':
        group = barrel_group(POOR,t,first+.11,bank='empty',steps=16,gray=True)
        if key == 'The breeder offers a job':
            group[1] = cue('workerGray','worry',0,.087,.98,t,49.33,.4,scale=.91)
            traveler = walk_actor('merchant','walk',(1.22,0,1.23),(.64,0,1.13),
                                  t,onset=49.00,duration=.77,cycles=1.13,scale=.92)
            if t >= 49.77:
                traveler=cue('merchant','offer',.64,0,1.13,t,49.78,.60,steps=16,scale=.92)
            return group + [traveler]
        if key in {'The worker is paid an egg','Some work for eggs'}:
            group[1] = cue('workerGray','take',0,.087,.98,t,50.49,.60,steps=16,scale=.91)
            return group + [cue('merchant','give',.69,0,1.15,t,50.49,.56,steps=16,scale=.92,yaw=-.22)]
        return group
    if place == 'yard':
        if key == 'The third group sees a deal':
            return [cue('partner','smile',-1.0,.087,.57,t,26.47,scale=.91),
                    cue('merchant','idea',0,.087,.98,t,26.45,.59,steps=16,scale=.91),
                    cue('runner','smile',.98,.087,.52,t,27.0,scale=.91)]
        if key in DEAL_BEATS:
            close = key=='Eggs change hands at the coop'
            return [cue('keeper','take' if close else 'inspect',-.51,0,.71,t,29.2,.72,steps=16,scale=.97),
                    cue('merchant','give' if close else 'offer',.58,0,.75,t,28.46,.97,steps=16,scale=.97,yaw=-.15),
                    cue('partner','ask',1.26,0,-.55,t,28.0,.8,steps=16,scale=.91),
                    cue('miller','smile',-1.21,0,-.57,t,28.7,.61,scale=.91)]
        return barrel_group(KEEPERS,t,first+.13,bank='inspect',steps=16)
    if place == 'porch':
        return [cue('keeper','inspect',-.69,.46,.84,t,44.41,.91,steps=16,scale=.96),
                cue('miller','smile',.68,.46,.88,t,first+.33,.66,scale=.97)]
    if place == 'farm' and t >= 46.2:
        return [cue('merchant','idea',-.64,0,.57,t,46.53,.71,steps=16,scale=.99),
                cue('partner','ask',.68,0,.50,t,46.80,.71,steps=16,scale=1.)]
    if place == 'map':
        return [cue('worker','worry',-.40,.27,2.44,t,52.10,scale=.78),
                cue('keeper','smile',.84,.272,.71,t,52.52,scale=.62)]
    return []


def bird_motion(b, t, *, gait=None, flapping=0., bend=0., phase=0.):
    _,body,head,wings,legs,_ = b
    speed=0. if gait is None else gait[0]/.22
    signed=1. if gait is None else gait[1]
    body.location.y=0 if gait is None else .016*(1-math.cos(speed*math.tau*2))
    head.rotation_euler.z=-.86*bend+.08*math.sin(7*t+phase)
    head.rotation_euler.y=.10*math.sin(4*t+phase)
    for i,wing in enumerate(wings):
        side=2*i-1
        wing.rotation_euler.x=side*flapping*(.49+.48*math.sin(28*t))
        wing.rotation_euler.y=side*(.035 + .29*flapping)
    for i,(foot,shin,hip,sole) in enumerate(legs):
        cycle=(speed+.5*i)%1
        swing=max(0,2*cycle-1)
        foot_position=Vector(sole)
        if gait is not None:
            offset=(.25-cycle) if cycle<.5 else (-.25+.5*gradual(swing))
            foot_position.x+=.22*signed*offset
            foot_position.y+=.064*math.sin(math.pi*swing)
        if flapping:
            foot_position.x-=.031*flapping
            foot_position.y+=.055*flapping
        foot.location=foot_position
        bottom=foot_position+Vector((0,.012,0))
        top=Vector(hip)+Vector((body.location.x,body.location.y,0))
        shin.location=(top+bottom)*.5
        direction=top-bottom
        shin.rotation_mode='QUATERNION'
        shin.rotation_quaternion=direction.to_track_quat('Y','Z')
        shin.scale.y=direction.length


def stroll(b,path,t,index,*,farm_ground=False,reveal=0.):
    x,z,scale,angle,travel=path
    # A planted-foot loop advances during the first half and backs up during
    # the return, inside the obstacle-free envelope reserved for this bird.
    clock=(t*.73+index*.261)%2
    q=gradual(clock if clock<1 else 2-clock)
    offset=travel*(2*q-1)
    dx,dz=math.cos(angle)*offset,-math.sin(angle)*offset
    floor=(.037 if abs(x+dx)<1.075 else -.005) if farm_ground else (
        .045 if x+dx < -.725 else -.005)
    b[0].location=(x+dx,floor,z+dz)
    foot_travel=(2*q if clock<1 else 4-2*q)*travel/scale
    bird_motion(b,t,gait=(foot_travel,1 if clock<1 else -1),
                bend=.65*pulse((t+index*.27)%1.73,.79,.48)+reveal,phase=index)


def animated_props(shot,t):
    key,place=shot['beat'],shot['set']
    if place == 'town':
        rich=key in RICH_BEATS
        closing=key=='Back on top of the gold'
        town_sun.data.color=(1,.68,.46) if closing else (1,.86,.72)
        stage.sky_background.inputs['Color'].default_value=hexc('#db9d85' if closing else street_sky)
        lift=gradual((t-8.37)/.77) if key=='Coins lift off the street' else 0
        hide_group(heap,rich or key=='Coins lift off the street')
        hide_group(hand,key=='Hand between the rooftops')
        hand.location=(.84-.96*gradual((t-6.34)/.95),5.65-2.30*gradual((t-6.41)/1.26),-1.75)
        hand.rotation_euler.z=-.21+.14*math.sin(t*2)
        hide_group(coin_hand,key=='One last coin')
        step=gradual((t-3.63)/.88)
        hide_group(town_bird[0],key=='The chicken arrives')
        town_bird[0].location=(-.88+.73*step,.032,2.29-.12*step)
        bird_motion(town_bird,t,gait=(.64*step,1) if step<.99 else None,bend=.18*pulse(t,4.67,.29))
        buildings.location.y=0 if closing else -6.5*gradual((t-9.62)/.74)
        fields.location.y=0 if closing else -2.0*gradual((t-10.72)/.52)
        heap.location.y=2.97*lift
        heap.scale=(1-.96*lift,)*3
        for i,c in enumerate(loose):
            onset=.028*i if t<9.1 else 57+.07*i
            p=gradual((t-onset)/(.56+.036*i))
            x=(i-4)*.139
            c.location=(x+.18*p*(-1 if i%2 else 1),.053+.35*(1-p)*(1-abs(x)),.37+.73*p)
            c.rotation_euler=(-p*6.7,i*.07,p*3.0)
    if place == 'square':
        gift=key in GIFT_BEATS
        hide_group(gift_hand,key=='A chicken drops to each household')
        pull=gradual((t-13.66)/.55)-gradual((t-14.80)/.56)
        gift_hand.location=(.26,5.04-1.86*pull,.13)
        gift_hand.rotation_euler.z=.20-.33*pull
        squaresweep.location.x=.07*(t-12)
        for i,b in enumerate(gift_birds):
            x,z=barrel_spots[i]
            start=14.44+(.023*i)
            p=gradual((t-start)/(.93 if i==1 else .68))
            lane=x+.08*(1-p)*math.sin(i+1)
            b[0].location=(lane,.821+2.44*(1-p),z+.33)
            hide_group(b[0],gift and t>start)
            hide_group(gift_perches[i],gift)
            bird_motion(b,t,flapping=(1.-p)*.94,bend=.22*math.sin(i+t*3),phase=i)
        hide_group(gift_arm[0],gift)
    if place == 'slate':
        opening=key=='Two lines on the slate'
        hide_group(opening_graph,opening)
        hide_group(deal_graph,not opening)
        hide_group(egg_mark,not opening and t>=31.17)
        for i,mark in enumerate(flock_marks):
            hide_group(mark,not opening and t>=32.47+i*.106)
        presenter[0].location=(-.59+.10*math.sin(t*3.2),.032,.70)
        bird_motion(presenter,t,flapping=.25+.19*math.sin(5*t),bend=.17,phase=1.2)
    if place == 'fire':
        for i,flame in enumerate(flames):
            flame.scale.y=(.27-i*.047)*(1+.36*math.sin(t*(12+2*i)+i))
            flame.rotation_euler.z=i*.23-.22+.18*math.sin(10*t+i)
        firelight.data.energy=100+27*math.sin(t*11)+13*math.sin(t*19)
        hide_group(drumstick,key=='One bite of the drumstick' and t<18.91)
    if place == 'bare':
        hide_group(bones,key in {'Nothing left but bones','The first group has nothing to eat','The first group complains'})
        hide_group(sign,key in {'The breeder offers a job','The worker is paid an egg','Some work for eggs'})
        hide_group(payment,key in {'The worker is paid an egg','Some work for eggs'})
        for arm in (pay_giver,pay_receiver):
            hide_group(arm[0],key in {'The worker is paid an egg','Some work for eggs'})
        sign.rotation_euler.z=.03*math.sin(t*3)
    if place == 'yard':
        solo=key=='The third group sees a deal'
        deals=key in DEAL_BEATS
        for barrel,shelf in zip(yard_barrels[:3],yard_perches):
            hide_group(barrel,not deals)
            hide_group(shelf,not deals and not solo)
        for arm in (basket_giver,basket_receiver):
            hide_group(arm[0],key=='Eggs change hands at the coop')
        hide_group(yard_hen[0],(not solo and key!='The rooster stays alive too') or deals)
        hide_group(yard_white[0],key=='The keepers hold on to their birds' or deals)
        hide_group(yard_rooster[0],key in {'The rooster stays alive too','The keepers hold on to their birds'} or deals)
        yard_walkers=((yard_hen,(.10,1.50,.82,.28,.11),(.06,.820,1.36)),
                      (yard_white,(1.39,.40,.79,2.8,.065),(1.02,.820,.90)),
                      (yard_rooster,(-1.16,1.53,.91,.45,.07),(-.95,.820,.95)))
        for i,(b,path,perched) in enumerate(yard_walkers):
            if deals:
                stroll(b,path,t,i)
                b[0].location.y=.032
            else:
                b[0].location=perched
                bird_motion(b,t,bend=.43*pulse(t,23.96+i*.16,.47),phase=i)
        hide_group(bulb,solo and t>=26.86)
        bulb.location=(.085,2.04+.055*math.sin(t*8),.96)
        hide_group(heart,key=='The rooster stays alive too' and t>=25.37)
        heart.location=(-.64,1.55+.12*gradual((t-25.37)/.42),.91)
        hide_group(yard_eggs,key in {'The hen and her eggs','Eggs change hands at the coop'})
        hide_group(egg_stand,key=='The hen and her eggs')
        yard_eggs.location=(-.33,.576,1.72)
    if place == 'nest':
        hatch=key in HATCH_BEATS
        hide_group(fresh_eggs,not hatch)
        hide_group(new_egg,not hatch and t>=37.67)
        roll=gradual((t-37.67)/.34)
        new_egg.location=(-.28-.049*roll,.545+.046*(1-roll)**2,.34+.35*roll)
        new_egg.rotation_euler.x=roll*3.1
        new_egg.rotation_euler.z=.24*roll
        for i,((whole,base,cap,x,z),new,hen) in enumerate(zip(shells,hatchlings,grown)):
            at=35.01+(.21 if i==0 else .105*(i-1))
            p=gradual((t-at)/.52)
            emerge=gradual((t-at)/.34)
            walk=gradual((t-35.76-i*.088)/.86)
            hide_group(whole,hatch and t<at)
            hide_group(base,hatch and t>=at)
            hide_group(cap,hatch and t>=at)
            hide_group(new[0],hatch and t>=at+.047)
            hide_group(hen[0],not hatch)
            cap.location=(x-.22*p,.573+.212*math.sin(math.pi*p)+.019*p,z-.082*p)
            cap.rotation_euler.z=.24*math.sin(math.pi*p)+1.45*p
            root_y=.444-.115*(1-emerge)+.180*math.sin(math.pi*walk)
            new[0].location=(x+.14*walk,root_y,z+.31*walk)
            bird_motion(new,t,gait=(walk*.85,1) if .02<walk<.98 else None,phase=i)
            bird_motion(hen,t,bend=.65*pulse(t,37.77+i*.27,.45),phase=i)
    if place == 'porch':
        for i,(b,path) in enumerate(zip(porch_birds,PORCH_PATHS)):
            stroll(b,path,t,i,reveal=.25*pulse(t,45.63+i*.4,.42))
        porch_basket.location=(.48,.468,1.505)
    if place == 'farm':
        for i,(b,path) in enumerate(zip(farm_birds,FARM_BIRD_PATHS)):
            stroll(b,path,t,i,farm_ground=True)


def attached_props(shot,t,hands):
    key=shot['beat']
    if key=='One last coin':
        coin_hand.location=hands[0,'R']+Vector((.028,.079,.04))
        coin_hand.rotation_euler.x=math.pi/2+.14*math.sin(t*6)
    if key in GIFT_BEATS:
        child=gift_birds[1][0]
        approach=Vector((.075,3.39,1.37))
        catch=Vector((.065,1.11,1.37))
        support=Vector((.065,.821,1.36))
        travel=gradual((t-14.47)/.66)
        settle=gradual((t-15.13)/.27)
        child.location=approach.lerp(catch,travel).lerp(support,settle)
        lowered=gradual((t-15.41)/.31)
        palm=Vector((.235,.63,1.23)).lerp(catch+Vector((.088,.03,.02)),
                    gradual((t-14.79)/.34))
        palm=palm.lerp(support+Vector((.088,.03,.02)),settle).lerp(Vector((.27,.72,1.30)),lowered)
        pose_stick_arm(gift_arm,hands[1,'shoulder'],palm,(.07,-.10,.08))
    if key=='One bite of the drumstick':
        drumstick.location=hands[1,'R']+Vector((.008,.085,.036))
        drumstick.rotation_euler.z=-.78-.15*math.sin((t-17.82)*3.)
    if key=='Eggs change hands at the coop':
        origin=Vector((.36,.83,1.10))
        meeting=Vector((.025,.91,1.14))
        destination=Vector((-.30,.87,1.08))
        progress=gradual((t-29.57)/.43)
        settle=gradual((t-30.0)/.43)
        center=origin.lerp(meeting,progress).lerp(destination,settle)
        yard_eggs.location=center
        sender=origin.lerp(meeting,progress).lerp(Vector((.42,.82,1.04)),settle)
        receiver=Vector((-.32,.76,1.02)).lerp(meeting,progress).lerp(destination,settle)
        pose_stick_arm(basket_giver,hands[1,'shoulder'],sender+Vector((.14,-.013,.01)),(.06,-.09,.08))
        pose_stick_arm(basket_receiver,hands[0,'shoulder'],receiver+Vector((-.14,-.013,.01)),(-.07,-.06,.08))
    if key in {'The worker is paid an egg','Some work for eggs'}:
        source=Vector((.58,.79,1.38))
        meeting=Vector((.36,.84,1.38))
        target=Vector((.15,1.01,1.32))
        p=gradual((t-50.63)/.34)
        q=gradual((t-50.97)/.34)
        palm=source.lerp(meeting,p).lerp(target,q)
        payment.location=palm
        payment.rotation_euler.z=.20*(1-q)
        giver=source.lerp(meeting,p).lerp(Vector((.58,.79,1.31)),q)
        receiver=Vector((.13,.81,1.31)).lerp(meeting,p).lerp(target,q)
        pose_stick_arm(pay_giver,hands[3,'shoulder'],giver+Vector((.031,0,0)),(.03,-.07,.07))
        pose_stick_arm(pay_receiver,hands[1,'shoulder'],receiver+Vector((-.037,0,0)),(-.03,-.06,.07))

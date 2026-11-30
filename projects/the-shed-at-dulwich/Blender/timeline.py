# The 48-second edit follows the aligned narration in Raw/captions.json.
DURATION=48
SHOTS=[]


def shot(t, set_name, beat, start, end, *, fstop=3.6, dissolve=0., focus=0., roll=1.6):
    SHOTS.append({'time':t,'set':set_name,'beat':beat,'from':start,'to':end,
                  'fstop':fstop,'focus_bias':focus,'dissolve':dissolve,'roll':roll})


# Seven values per camera key: position, look-at, and vertical angle of view.
shot(0.00,'garden','award',(1.32,1.89,5.52,.30,1.23,2.62,45),
     (.62,1.73,4.91,.25,1.17,2.61,42),fstop=3.2,roll=1.9)
shot(2.32,'garden','award',(.54,2.38,3.93,.07,.991,2.70,42),
     (-.54,1.94,4.93,-.13,1.17,2.58,40),fstop=3.05,roll=1.3)
shot(4.34,'street','exterior',(-1.79,1.75,4.67,-.22,1.38,-.73,44),
     (.67,1.78,3.98,-.25,1.28,-.83,43),fstop=5,roll=.7)
shot(6.37,'study','register',(-.44,1.72,3.03,-.11,1.19,.92,45),
     (.71,1.72,2.40,.05,1.00,.98,37),fstop=2.9)
shot(8.48,'tasting','menu',(.79,2.11,3.01,.15,1.14,.97,42),
     (-.11,2.18,2.51,.01,1.01,1.19,39),fstop=2.8)
shot(10.81,'tasting','menu',(.88,1.53,2.83,.43,1.30,.67,43),
     (.11,1.69,3.27,.15,1.18,.95,45),fstop=3.1)
shot(13.17,'kitchen','photo',(-.93,2.12,3.19,-.29,1.12,1.20,43),
     (-.50,1.95,2.47,-.34,1.06,1.24,39),fstop=3.1)
shot(15.57,'kitchen','photo',(-.50,1.95,2.47,-.34,1.06,1.24,39),
     (1.01,1.85,2.57,.34,1.17,1.17,39),fstop=3.0)
shot(17.41,'study','reviews',(-.77,2.78,2.50,-.08,.96,1.19,42),
     (-.52,2.41,2.64,-.19,1.07,1.24,42),fstop=3.4)
shot(19.29,'study','reviews',(.49,1.35,2.85,.06,1.25,.79,46),
     (.34,1.62,2.37,.13,1.04,.98,37),fstop=3.0)
shot(21.57,'study','phone',(.35,1.68,2.31,-.24,1.01,1.24,37),
     (-.96,1.75,2.97,-.32,1.27,.84,41),fstop=3.2,roll=2.4)
shot(23.31,'study','phone',(-.96,1.75,2.97,-.32,1.27,.84,41),
     (-.38,1.47,2.70,-.37,1.23,.80,39),fstop=3.3,roll=1.8)
shot(24.39,'garden','crowd',(-1.34,1.88,5.59,-.12,1.18,2.05,47),
     (.69,1.89,5.16,.02,1.23,2.13,45),fstop=4.1)
shot(26.24,'study','rank',(-.55,1.77,2.77,.018,1.14,.90,43),
     (.36,1.66,2.49,.096,1.05,.96,38),fstop=3.1)
shot(27.92,'study','rank',(.36,1.66,2.49,.096,1.05,.96,38),
     (.58,1.59,3.07,-.14,1.17,.90,43),fstop=3.5,roll=2.0)
shot(29.63,'night','opening',(.76,1.98,5.16,-.40,1.22,1.68,44),
     (-.57,1.89,4.49,-.68,1.34,1.65,40),fstop=3.3)
shot(31.56,'night','opening',(-.57,1.89,4.49,-.68,1.34,1.65,40),
     (-1.51,1.65,3.64,-.58,1.36,1.57,43),fstop=3.6)
shot(33.40,'kitchen','dj',(-1.50,1.84,3.58,-.53,1.17,.89,46),
     (-.12,1.70,2.79,-.36,1.15,.94,39),fstop=3.5)
shot(35.38,'kitchen','dj',(-.12,1.70,2.79,-.36,1.15,.94,39),
     (1.22,1.81,2.78,.47,1.22,1.24,39),fstop=3.65,roll=2.0)
shot(37.09,'kitchen','plating',(-.88,1.91,3.04,-.36,1.17,1.07,42),
     (-.51,2.04,2.55,-.30,1.04,1.19,36),fstop=3.65)
shot(39.22,'kitchen','plating',(-.51,2.04,2.55,-.30,1.04,1.19,36),
     (.82,1.89,2.58,.275,1.14,1.29,39),fstop=3.4,roll=2.7)
shot(41.20,'night','dinner',(-1.20,1.83,5.32,-.10,1.14,2.37,45),
     (.72,1.73,4.70,.06,1.19,2.48,46),fstop=4.0)
shot(42.95,'night','dinner',(.72,1.73,4.70,.06,1.19,2.48,46),
     (-.81,1.67,4.32,-.18,1.15,2.53,43),fstop=3.6)
shot(44.55,'night','finale',(-.81,1.67,4.32,-.18,1.15,2.53,43),
     (1.03,2.31,6.13,.10,1.46,1.86,43),fstop=3.5)
shot(46.12,'night','finale',(1.03,2.31,6.13,.10,1.46,1.86,43),
     (.82,2.16,5.79,.08,1.30,2.14,43),fstop=3.7)
shot(46.78,'kitchen','closing',(1.25,1.71,2.91,.43,1.12,1.23,43),
     (.88,1.63,2.59,.48,1.11,1.21,42),fstop=3.8,roll=.65)

# Portrait coverage uses wider group lenses, with the closest angles reserved for named props.
WIDE_KEYS = {
    0.00: (53,53), 2.32: (49,45), 4.34: (49,49), 6.37: (49,40),
    8.48: (44,43), 10.81: (43,50), 13.17: (48,43), 15.57: (43,44),
    17.41: (54,53), 19.29: (53,40), 21.57: (39,47), 23.31: (47,46),
    24.39: (54,51), 26.24: (49,40), 27.92: (40,50), 29.63: (50,48),
    31.56: (48,49), 33.40: (51,48), 35.38: (48,46), 37.09: (47,38),
    39.22: (38,44), 41.20: (53,53), 42.95: (53,48), 44.55: (48,49),
    46.12: (49,49), 46.78: (43,42),
}
for key in SHOTS:
    lens = WIDE_KEYS[key['time']]
    key['from'] = (*key['from'][:6], lens[0])
    key['to'] = (*key['to'][:6], lens[1])


# Brief focus changes on narrated hero props. These accents preserve the main camera path.
ACCENTS=[
    (.58,1.48,'award',(.90,1.55,3.91,.54,1.16,2.07,46),(-.11,.01,-.09)),
    (14.41,15.25,'photo',(-.53,2.39,1.68,-.34,.99,1.24,39),(.32,-.11,.03)),
    (28.31,29.13,'rank',(.15,1.28,1.83,.09,1.11,.92,40),(.14,-.09,-.03)),
    (34.22,35.08,'dj',(-.89,2.29,1.73,-.65,1.05,1.08,42),(.24,-.16,-.07)),
    (38.41,39.16,'plating',(-.48,2.00,1.63,-.40,1.05,1.18,39),(.12,-.09,.01)),
    (39.83,40.70,'plating',(.23,2.16,1.75,.37,1.01,1.28,43),(.21,-.12,.01)),
    (42.71,43.64,'dinner',(-.64,1.46,3.67,-.51,1.15,2.45,43),(.18,.11,-.07)),
]


def accent_at(shot,t,base):
    for begin,end,beat,key,delta in ACCENTS:
        if begin<t<end and beat==shot['beat']:
            arrival=gradual((t-begin)/.24)
            departure=gradual((end-t)/.25)
            amount=arrival*departure
            drift=(t-begin)/(end-begin)
            target=(*[key[i]+delta[i]*drift for i in range(3)],*key[3:])
            return [lerp_value(a,b,amount) for a,b in zip(base,target)]
    return base


def between(t,a,b):
    return gradual((t-a)/(b-a))


def person(who, action, progress, where, *, scale=1., seated=False, lean=0., emission=.98):
    mood=min(11,max(0,round(progress*11)))
    return {'card':f'{who}-{action}-{mood}','pos':where,'scale':scale,
            'seated':seated,'lean':lean,'emission':emission}


def chatter(t, speed=1.):
    return .52+.28*sin(t*speed*5.5)+.13*sin(t*speed*11.2)


def actors(shot,t):
    beat=shot['beat']
    if beat=='award':
        lift=between(t,2.60,3.34)
        return [
            person('host','flourish',lift,(-.43-lift*.03,0,2.29),scale=.98,lean=-.036*lift),
            person('ava','skeptic',between(t,2.65,3.55),(.77,0,1.92),scale=1.05,lean=.09*lift)]
    if beat=='register':
        click=between(t,5.26,7.06)
        return [
            person('oobah','click',click,(-.46+click*.12,0,.49),scale=.98,lean=.035*click),
            person('rob','type',between(t,6.10,7.61),(.56,0,.58),scale=.87,lean=-.03)]
    if beat=='exterior':
        return [
            person('oobah','street',between(t,4.82,5.80),(-.53,.12,-.70),lean=-.035),
            person('georgia','cheer',between(t,5.02,6.12),(.62,.12,-.24),scale=.88,lean=.018)]
    if beat=='menu':
        pointing=between(t,10.38,11.76)
        return [
            person('host','menu',between(t,8.55,10.87),(-.64,0,.53),scale=.98,lean=.015),
            person('ava','ketchup',pointing,(.63,0,.48),scale=.98,lean=-.08*pointing)]
    if beat=='photo':
        reveal=between(t,15.75,16.70)
        return [
            person('oobah','reveal',reveal,(-.58+.16*reveal,0,.50),scale=.99,lean=.04*reveal),
            person('georgia','flinch',reveal,(.66+.11*reveal,0,.53),scale=.92,lean=.10*reveal)]
    if beat=='reviews':
        return [
            person('ava','type',chatter(t),(-.70,0,.63),scale=.88,lean=.019*sin(t*3)),
            person('rob','type',chatter(t+.31),(-.04,0,.25),scale=.91,lean=-.028),
            person('georgia','type',chatter(t+.20),(.67,0,.59),scale=.89,lean=-.015*sin(t*3))]
    if beat=='phone':
        lift=between(t,22.28,22.87)*(1-between(t,23.79,24.16))
        return [person('oobah','phone',lift,(-.49,0,.72),scale=1.04,lean=-.034*lift)]
    if beat=='crowd':
        return [
            person('rob','arrival',between(t,24.44,25.48),(-.78,0,2.30),lean=-.045),
            person('georgia','cheer',between(t,24.7,25.55),(-.11,0,1.66),scale=.96,lean=.045),
            person('ava','skeptic',between(t,24.58,25.34),(.66,0,2.19),scale=.94)]
    if beat=='rank':
        return [
            person('oobah','reveal',between(t,28.29,29.18),(-.53,0,.58),scale=1.02),
            person('georgia','cheer',between(t,28.41,29.11),(.61,0,.64),scale=.89,lean=.07)]
    if beat=='opening':
        opening=between(t,32.28,33.10)
        return [
            person('host','open',opening,(-.24+.08*opening,0,1.89),scale=.98,lean=.05*opening,emission=.92),
            person('rob','arrival',between(t,32.75,33.30),(.76,0,2.45),scale=.91,emission=.86),
            person('georgia','cheer',between(t,32.75,33.25),(1.26,0,1.92),scale=.88,emission=.86)]
    if beat=='dj':
        return [
            person('dj','deck',chatter(t),(-.67,0,.55),scale=.98,lean=.047*sin(t*4.2)),
            person('chef','push',between(t,35.52,36.38),(.63,0,.52),scale=1.02,lean=-.095*between(t,35.55,36.38))]
    if beat=='closing':
        return []
    if beat=='plating':
        reveal=between(t,39.45,40.14)
        return [
            person('chef','plate',reveal,(-.62+.15*reveal,0,.62),scale=1.03,lean=.045*reveal),
            person('host','plate',reveal,(.76,0,1.10),scale=.92,lean=-.023)]
    ask=between(t,42.76,43.56)
    surprise=between(t,43.03,43.97)
    triumph=between(t,46.10,47.15)
    return [
        person('ava','booking',ask,(-.69,.016,2.19),scale=.98,seated=True,lean=.025*ask,emission=.87),
        person('rob','dine',surprise,(.73,.043,2.19),scale=.93,seated=True,lean=-.03*ask,emission=.87),
        person('georgia','dine',ask,(1.80,.074,1.39),scale=.87,seated=True,lean=-.03,emission=.86),
        person('host','triumph' if beat=='finale' else 'watch',triumph if beat=='finale' else surprise,
               (-.13-.39*triumph,0,1.93+.19*triumph),scale=.99,lean=-.033*triumph,emission=.93)]


def visible_list(objects,state):
    for o in objects:
        hide_group(o,state)


def change_word(obj,value):
    if obj.data.body!=value:
        obj.data.body=value


SPARKS={}
for name,parent in SETS.items():
    spark_color=mat_emit('#dbb87a' if name in ('study','kitchen') else '#f6ba63',.77)
    SPARKS[name]=[
        ellipsoid(parent,'Airborne fleck',(0,0,0),(.004+(i%3)*.001,.004,.004),spark_color,resolution=(7,4))
        for i in range(19)
    ]


for name in ('garden','study','kitchen','night'):
    PROPS[name]['arm']=reaching_arm(SETS[name])


def animated_props(shot,t):
    name,beat=shot['set'],shot['beat']
    p=PROPS[name]
    if 'arm' in p:
        visible_list([p['arm'][0]],beat in ('award','phone','plating','opening'))
    for i,spark in enumerate(SPARKS[name]):
        spark.location = (((i*.743)%5)-2.5+.13*sin(t*.85+i),.21+((i*.44+t*.11)%2.31),
                          ((i*.943)%3.9)-.62+.12*cos(t*1.13+i*.78))
    if name=='street':
        return
    if name=='tasting':
        p['menu'].rotation_euler.y=-.04+.10*between(t,9.25,10.52)
        return
    if name=='garden':
        show=beat=='award'
        visible_list([p['table'],p['plate'],p['lid'],p['board']],show)
        return
    if name=='study':
        show_laptop=beat in ('register','reviews','rank')
        visible_list([p['laptop']],show_laptop)
        visible_list([p['receipt']],beat in ('register','rank'))
        visible_list([p['booking'],p['phone']],beat=='phone')
        visible_list(p['reviews'],beat=='reviews')
        if beat=='register':
            change_word(p['rank'],'LISTING LIVE' if t>7.01 else 'NEW LISTING')
            p['laptop'].rotation_euler.y=-.14+.10*between(t,6.43,7.56)
        elif beat=='reviews' or beat=='rank':
            levels=['#18,149','#1,456','#156','#30','#1']
            roll=[19.67,20.15,20.56,20.91,28.36]
            i=bisect_right(roll,t)-1
            change_word(p['rank'],levels[max(0,i)])
            p['laptop'].rotation_euler.y=-.10+.11*between(t,26.4,28.33)
            for j,o in enumerate(p['reviews']):
                appear=between(t,17.51+j*.12,18.13+j*.17)
                o.location.z=1.378+.027*appear
        elif beat=='phone':
            lift=between(t,22.29,22.83)*(1-between(t,23.81,24.19))
            ringing=(1-lift)*.008*sin(t*54)*between(t,21.88,22.01) if t<22.30 else 0.
            p['phone'].location=(-.14+ringing,.879,1.20)
            p['phone'].rotation_euler=(-pi/2+lift*pi/2,.62*lift,-.11*lift)
        return
    if name=='kitchen':
        visible_list(p['photo'],beat=='photo')
        visible_list([*p['music'],p['discs'][0].parent],beat in ('dj','closing'))
        visible_list(p['plating'],beat=='plating')
        p['lid'].location=(.30,.947,1.29)
        p['lid'].rotation_euler=(0,0,0)
        p['foot'].rotation_euler.y=.32
        p['door'].rotation_euler.y=(-1.12*between(t,47.09,47.68) if beat=='closing' else 0)
        change_word(p['digits'],'0:00' if t>(46.97 if beat=='closing' else 36.54) else '0:01')
        for i,disc in enumerate(p['discs']):
            disc.rotation_euler.y=(1.8+i*.67)*t
        return
    opening=between(t,32.37,32.93) if beat=='opening' else .89
    p['door'].rotation_euler.y=-1.15*opening
    p['hen'].location=(1.19,0,1.80)
    p['hen'].rotation_euler.y=-.48
    p['hen_head'].rotation_euler.x=.90*max(0,sin(t*8.1))**2
    visible_list([p['open']],t>32.60)
    visible_list([p['book'],p['board'],p['stand']],beat=='opening')
    visible_list([p['table'],p['back'],p['note'],*p['chairs']],beat!='opening')


def attached_props(shot,t,hands):
    beat=shot['beat']
    if beat not in ('award','phone','plating','opening'):
        return
    index=1 if beat=='plating' else 0
    shoulder=hands[index,'shoulder']
    rig=PROPS[shot['set']]['arm']
    resting=shoulder+Vector((-.085 if beat in ('plating','opening') else .085,-.245,.026))
    if beat=='award':
        lid=PROPS['garden']['lid']
        extend=between(t,2.37,2.72)
        up=between(t,2.72,3.28)
        sideways=between(t,2.79,3.42)
        lid.location=(.115*sideways,.965+.305*up,2.72-.10*sideways)
        lid.rotation_euler=(.03*up,-.14*up,-.18*sideways)
        grip=lid.location+lid.rotation_euler.to_matrix()@Vector((0,.255,0))
        pose_reaching_arm(rig,shoulder,resting.lerp(grip,extend),(.085,.21*up-.020,.019))
    elif beat=='phone':
        phone=PROPS['study']['phone']
        extend=between(t,22.01,22.30)*(1-between(t,24.20,24.36))
        factor=between(t,22.30,22.86)*(1-between(t,23.81,24.20))
        offset=phone.rotation_euler.to_matrix()@Vector((.057,-.105,.050))*.72
        target=hands[0,'R']-offset
        phone.location=phone.location.lerp(target,factor)
        phone.location.y=max(phone.location.y,.854+.72*(.035*abs(sin(phone.rotation_euler.x))
                             +.271*abs(cos(phone.rotation_euler.x))))
        pose_reaching_arm(rig,shoulder,resting.lerp(phone.location+offset,extend),(.12,-.035,.028))
    elif beat=='opening':
        door=PROPS['night']['door']
        extend=between(t,32.03,32.37)*(1-between(t,32.60,32.85))
        grip=door.parent.location+door.location+door.rotation_euler.to_matrix()@Vector((.96,1.047,.150))
        pose_reaching_arm(rig,shoulder,resting.lerp(grip,extend),(-.083+.22*extend,-.026,.024+.22*extend))
    else:
        lid=PROPS['kitchen']['lid']
        extend=between(t,39.10,39.61)
        up=between(t,39.61,40.16)
        sideways=between(t,39.70,40.33)
        lid.location=(.30+.34*sideways,.947+.36*up,1.29-.16*sideways)
        lid.rotation_euler.z=.24*sideways
        grip=lid.location+lid.rotation_euler.to_matrix()@Vector((0,.255,0))
        pose_reaching_arm(rig,shoulder,resting.lerp(grip,extend),(-.095,.24*up-.025,.025))


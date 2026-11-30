"""Off-table settings, evidence props, and foreground inserts."""
ink = matte('Letterpress dark brown', '#392c26', .75)
paper = surface('Warm uncoated file stock', '#a28d6e', '#d9c7a0',
                grain=(7,7,7), rough=.91, bump=.065)
cream_paper = matte('Index page ivory', '#eaddc2', .91)
computer_case = surface('Taupe PC plastic', '#6d6a61', '#aca28c', rough=.56, bump=.08)
pcb = matte('CRT green glass', '#2a4335', .38, 0, .23)
monitor_ink = mat_emit('#b2e8aa', 1.3)
monitor_dim = mat_emit('#6f9f71', .80)
paper_red = matte('Faded evidence stamp ink', '#902f32', .89)
lamp_white = mat_emit('#ffe2a6', 3.5)
folder_w = .302
folder_d = .240

office = set_room('office', '#252c33', .31)
solid(office, 'Office floor',(0,-.07,.65),(6,.14,5),wood_floor)
solid(office, 'Office wall',(0,1.58,-.67),(6,3.16,.13),plaster)
for x in (-.73,.79):
    solid(office,'File cabinet frame',(x,.592,-.47),(.46,1.184,.42),dark,bevel=.019)
    for i in range(4):
        height = .174+i*.275
        solid(office,'Cabinet drawer front',(x,height,-.246),(.424,.242,.038),computer_case,bevel=.013)
        solid(office,'Brass file pull',(x,height+.025,-.218),(.133,.024,.036),gold,bevel=.006)
        solid(office,'Drawer label',(x,height-.026,-.223),(.094,.028,.004),cream_paper,bevel=.001)
solid(office,'Desk worktop',(0,.841,.55),(1.84,.079,.91),oak,bevel=.013)
for x in (-.72,.72):
    for z in (.15,.93):
        solid(office,'Worktable leg',(x,.416,z),(.087,.832,.09),oak,bevel=.010)
solid(office,'Writing blotter',(.06,.8845,.59),(.706,.008,.59),leather,bevel=.014)
DESK_Y = .8885

lamp = grp('Office practical light',(-.53,.881,.35),parent=office)
round_prop(lamp,'Heavy lamp base',(0,.020,0),.116,.129,.040,gold)
rod(lamp,'Lamp stem',(0,.040,0),(.06,.385,.022),.014,gold)
rod(lamp,'Lamp head arm',(.06,.385,.022),(.155,.434,.102),.012,gold)
round_prop(lamp,'Bell shade',(.155,.418,.102),.053,.127,.126,dark,segments=36)
ellipsoid(lamp,'Lamp diffuser',(.155,.359,.102),(.093,.021,.094),lamp_white)
light(lamp,'Lamp pool','POINT',(.155,.323,.103),27,(1,.64,.33),size=.102)
light(office,'Office window fill','AREA',(1.05,2.11,.71),122,(.58,.74,1),
      size=1.36,aim=(0,1.0,.44))
light(office,'Desk bounce','AREA',(-.72,1.96,1.21),111,(1,.68,.41),
      size=1.16,aim=(0,1.03,.47))
light(office,'Blue case edge','AREA',(.65,1.88,-.32),70,(.44,.72,1),
      size=.82,aim=(0,1.22,.31),shadow=False)

terminal = grp('Period tracking computer',(.081,.883,.25),parent=office)
solid(terminal,'Desktop computer',(0,.032,0),(.39,.064,.297),computer_case,bevel=.013)
solid(terminal,'Floppy drive',(.057,.036,.151),(.15,.021,.009),dark,bevel=.003)
solid(terminal,'Disk slot',(.046,.035,.158),(.092,.004,.0014),clay_black,bevel=.0005)
solid(terminal,'CRT swivel base',(0,.081,0),(.227,.030,.232),computer_case,bevel=.010)
solid(terminal,'Deep cathode ray case',(0,.249,-.005),(.367,.304,.252),computer_case,bevel=.031)
solid(terminal,'Glass surround',(0,.253,.119),(.324,.240,.025),dark,bevel=.019)
solid(terminal,'Curved green screen face',(0,.253,.134),(.288,.204,.016),pcb,bevel=.015)
for y in (.184,.211,.238,.265,.292,.319):
    solid(terminal,'Soft phosphor scan line',(0,y,.143),(.24,.0017,.0005),monitor_dim,bevel=0)
sign(terminal,'Screen heading','CARD HISTORY',(0,.322,.144),.226,.022,monitor_dim)
sequences = grp('Computer pattern output',(0,0,0),parent=terminal)
sign(sequences,'Examples from previous hand','8     4     K',(0,.277,.146),.237,.044,monitor_ink)
match = grp('Matched history status',(0,0,0),parent=terminal)
sign(match,'Pattern match confirmation','SEQUENCE MATCH',(0,.209,.145),.236,.027,monitor_ink)
keyboard = grp('Period keyboard',(.08,.891,.512),parent=office)
solid(keyboard,'Molded keyboard housing',(0,.009,0),(.341,.017,.144),computer_case,bevel=.008)
for row in range(4):
    for column in range(12):
        solid(keyboard, 'Keycap', ((column-5.5)*.024,.020,.018*row-.026),
              (.017,.006,.014),ivory,bevel=.0016)
solid(keyboard,'Space bar',(0,.019,.057),(.132,.006,.013),ivory,bevel=.0018)
MOVING_OBJECTS.extend((terminal,keyboard))

file_folder = grp('Case file to be set on desk',(.03,DESK_Y,.608),parent=office)
solid(file_folder,'Manila bottom cover',(0,.001,0),(folder_w,.002,folder_d),paper,bevel=.0006)
for i in range(8):
    solid(file_folder,'Paper edges in folder',(0,.0027+i*.00065,-.003),
          (.285,.00069,.216),cream_paper,bevel=.0002)
solid(file_folder,'Top manila cover',(0,.0092,0),(folder_w,.002,folder_d),paper,bevel=.00055)
solid(file_folder,'Manila file index tab',(-.073,.0091,-.124),
      (.117,.002,.014),paper,bevel=.0006)
sign(file_folder,'File index title','TRAN ORGANIZATION',(0,.0106,-.060),.245,.023,ink,
     font=SERIF,turn=(-pi/2,0,0))
sign(file_folder,'Indictment count','47 INDICTED',(0,.0106,-.002),.234,.046,paper_red,
     font=SANS,turn=(-pi/2,0,0))
sign(file_folder,'Case date note','FEDERAL CASE FILE',(0,.0106,.053),
     .176,.014,ink,turn=(-pi/2,0,0))
sign(file_folder,'Music attribution','“Deadly Roulette” • Kevin MacLeod • CC BY 4.0',
     (0,.0106,.084),.261,.0113,ink,turn=(-pi/2,0,0))
MOVING_OBJECTS.append(file_folder)
file_hand = make_dealer_hand(office)
MOVING_OBJECTS.append(file_hand)

board_room = set_room('map','#2d272b',.29)
solid(board_room,'Investigator wall',(0,1.57,-.174),(6,3.14,.16),plaster)
solid(board_room,'Dark board frame',(0,1.44,.017),(1.45,1.42,.095),oak,bevel=.038)
cork = surface('Fine corkboard', '#775137', '#ad8055', grain=(17,17,17),
               scale=5, bump=.18, rough=.92)
solid(board_room,'Cork inside frame',(0,1.44,.063),(1.35,1.32,.036),cork,bevel=.018)
solid(board_room,'Cream board heading',(0,1.895,.085),(.64,.151,.010),
      cream_paper,bevel=.006)
sign(board_room,'Trace heading','29 CASINOS',(0,1.915,.092),.55,.091,ink,font=SERIF)
sign(board_room,'Trace caption','UNITED STATES  /  CANADA',(0,1.861,.092),.54,.029,paper_red)

cards_on_board = []
site_info = [
    (-.282,1.686,'ORILLIA','ONTARIO',.08),
    (.299,1.66,'EL CAJON','CALIFORNIA',-.092),
    (.076,1.374,'EAST CHICAGO','INDIANA',.04),
    (-.299,1.208,'TACOMA','WASHINGTON',.105),
    (.364,1.144,'BILOXI','MISSISSIPPI',-.115),
]
for x,y,location,region,tilt in site_info:
    tag = grp(location+' casino location',(x,y,.093),(0,0,tilt),parent=board_room)
    solid(tag,'Pinned site slip',(0,0,0),(.309,.129,.010),cream_paper,bevel=.005)
    sign(tag,'Site city',location,(0,.015,.006),.265,.037,ink,font=SANS)
    sign(tag,'Site region',region,(0,-.027,.006),.23,.025,paper_red)
    ellipsoid(tag,'Brass pushpin',(0,.046,.014),(.009,.009,.010),gold)
    cards_on_board.append(tag)
for first,second in ((0,2),(1,2),(2,3),(2,4)):
    a, b = site_info[first], site_info[second]
    rod(board_room,'Evidence-board thread',(a[0],a[1]+.044,.108),
        (b[0],b[1]+.044,.108),.0016,paper_red)
loss_card = grp('Indiana evidence clipping',(.079,1.316,.121),parent=board_room)
solid(loss_card,'Amount slip',(0,0,0),(.442,.205,.012),cream_paper,bevel=.006)
sign(loss_card,'Venue identifier','RESORTS EAST CHICAGO',(0,.063,.008),.384,.034,ink)
sign(loss_card,'Documented amount','$1.5 MILLION',(0,-.007,.008),.387,.065,paper_red,font=SERIF)
sign(loss_card,'Venue location','INDIANA',(0,-.068,.008),.26,.026,ink)
ellipsoid(loss_card,'Pushpin at top',(0,.092,.018),(.009,.009,.012),gold)
MOVING_OBJECTS.append(loss_card)
light(board_room,'Golden paper key','AREA',(-.39,2.15,1.16),104,(1,.77,.51),
      size=1.50,aim=(.02,1.45,.12))
light(board_room,'Cool fill on clipping','AREA',(.81,1.9,1.43),58,(.64,.80,1),
      size=1.20,aim=(0,1.43,.09))

city_badge = grp('San Diego introduction placard',(-.85,1.44,-.829),parent=casino)
solid(city_badge,'Dealer room plaque',(0,0,0),(.430,.247,.072),gold,bevel=.011)
solid(city_badge,'Dark plate',(0,0,.039),(.406,.218,.012),dark,bevel=.008)
sign(city_badge,'City text','SAN DIEGO',(0,.045,.048),.36,.063,warm_line,SERIF)
sign(city_badge,'Date text','2002',(0,-.054,.048),.29,.052,chalk,SANS)
MOVING_OBJECTS.append(city_badge)
win_marker = grp('Opening dollar marker',(.331,FELT_Y,.502),parent=casino)
solid(win_marker,'Heavy payout plaque',(0,.074,0),(.385,.148,.058),oak,bevel=.012)
solid(win_marker,'Engraved gold plate',(0,.074,.032),(.362,.128,.011),gold,bevel=.005)
sign(win_marker,'Opening figure','$7 MILLION',(0,.055,.039),.326,.060,dark,SERIF)
sign(win_marker,'Figure qualifier','UP TO',(0,.108,.039),.154,.026,dark,SANS)
MOVING_OBJECTS.append(win_marker)

shuffle_packets = []
for index in range(2):
    packet = grp('Shuffle packet',parent=casino)
    for layer in range(13):
        solid(packet,'Squared card edge',(0,(layer+.5)*CARD_THICKNESS,0),
              (CARD_LONG_EDGE,CARD_THICKNESS,CARD_SHORT_EDGE),ivory,bevel=.0001)
    top = paper_card(packet,CARD_RANKS[index])
    laid_card(top,0,0,face_up=False)
    top.location.y = -FELT_Y + 13*CARD_THICKNESS
    shuffle_packets.append(packet)
    MOVING_OBJECTS.append(packet)

shuffle_hands = [make_dealer_hand(casino) for _ in range(2)]
MOVING_OBJECTS.extend(shuffle_hands)


evidence_card = paper_card(office,'eight')
laid_card(evidence_card,-.113,.603,angle=CARD_PORTRAIT_ANGLE-.18)
evidence_card.location.y = DESK_Y-FELT_Y
evidence_tag = grp('Undercover investigation desk slip',(.06,DESK_Y,.648),parent=office)
solid(evidence_tag,'Investigation slip',(0,.0008,0),(.226,.0016,.142),cream_paper,bevel=.0003)
sign(evidence_tag,'Investigation description','UNDERCOVER',(0,.0020,-.021),.201,.034,ink,
     font=SERIF,turn=(-pi/2,0,0))
sign(evidence_tag,'Investigation subline','FEDERAL INVESTIGATION',(0,.0020,.020),.191,.014,paper_red,
     turn=(-pi/2,0,0))
MOVING_OBJECTS.extend((evidence_card,evidence_tag))

envelope = grp('Unmarked bribe envelope',(0,FELT_Y,.67),parent=casino)
solid(envelope,'Opaque folded paper',(0,.002,0),(.156,.004,.087),paper,bevel=.0006)
solid(envelope,'Folded paper lip',(0,.0042,-.019),(.149,.001,.038),cream_paper,bevel=.0003)
envelope_hand = make_dealer_hand(casino)
MOVING_OBJECTS.extend((envelope,envelope_hand))

earpiece = grp('Concealed receiver',parent=casino)
ellipsoid(earpiece,'Receiver shell',(0,0,.005),(.015,.028,.012),dark,
          turn=(0,0,.34))
ellipsoid(earpiece,'Receiver cap',(0,0,.013),(.010,.016,.004),computer_case)
rod(earpiece,'Thin receiver lead',(.008,-.018,.007),(.021,-.065,.006),.0017,dark)
mic = grp('Lapel microphone',parent=casino)
ellipsoid(mic,'Dark microphone capsule',(0,0,.006),(.015,.018,.008),dark)
round_prop(mic,'Silver grille',(0,.002,.013),.009,.009,.002,gold,
           turn=(pi/2,0,0))
MOVING_OBJECTS.extend((earpiece,mic))

bettor_seat = grp('Player’s stool',(1.39,0,.81),parent=casino)
round_prop(bettor_seat,'Weighted base',(0,.027,0),.181,.201,.054,dark,segments=36)
round_prop(bettor_seat,'Pedestal column',(0,.419,0),.032,.040,.793,gold,segments=28)
round_prop(bettor_seat,'Foot support',(0,.443,0),.131,.131,.014,gold,segments=36)
round_prop(bettor_seat,'Padded stool seat',(0,.818,0),.150,.152,.029,leather,segments=36)

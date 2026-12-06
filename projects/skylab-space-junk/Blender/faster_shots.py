
"""Picture edits checked against the 51.6-second narration."""

PICTURE_END = 51.6
original_shots = {shot['beat']:shot for shot in SHOTS}
original_markers = REVIEW_TIMES


def borrow(label, beat, start, source_start, source_end, *, camera=None):
    original = original_shots[beat]
    shot = dict(original,beat=label,time=start,source=(original,source_start,source_end))
    if camera is not None:
        shot['from'],shot['to'] = camera
        shot.pop('camera_keys',None)
    return shot


SHOTS = [
    borrow('falling_hook','reentry',0,9.24,10.42,
           camera=((1.55,1.28,6.37,-.90,-.25,.13,47),(.93,1.72,7.83,-.79,-.36,.12,51))),
    borrow('bag_hook','opener',1.32,0,1.18),
    borrow('bag_reaction','desk_reaction',2.50,2.26,3.68,
           camera=((.69,1.74,2.72,-.19,1.20,.68,49),(.34,1.77,2.87,-.06,1.29,.62,51))),
    borrow('amount_hook','award_amount',3.40,45.54,46.83),
    borrow('tracking_year','mission_control',4.65,6.54,7.82),
    borrow('skylab_breakup','reentry',5.82,8.20,10.43),
    coverage('tank_surface','recovery',7.76,
             (-1.16,.89,2.16,-.42,.43,.44,45),(-1.37,1.12,2.66,-.26,.54,.31,49),fstop=7.9),
    coverage('tank_scale','recovery',8.92,
             (-1.02,1.30,4.03,.14,.65,.36,49),(-.40,1.40,3.97,.19,.67,.41,48),fstop=8.4),
    borrow('esperance','streaks',10.16,11.19,12.22,
           camera=((2.49,2.66,5.00,-.84,2.34,-.22,48),(1.99,2.34,4.48,-.56,2.02,.02,46))),
    borrow('roof_fall','roof',10.98,13.50,15.21),
    borrow('reach_scrap','yard_reach',12.67,16.26,16.98,
           camera=((1.31,1.13,2.76,.73,.56,.80,50),(1.24,.98,2.74,.73,.53,.83,51))),
    borrow('lift_scrap','yard_lift',13.57,16.98,18.20),
    borrow('press_machine','press_roll',14.82,18.42,19.68),
    borrow('offer_headline','press_offer',16.22,20.56,22.50),
    borrow('genuine_skylab','orbit_intro',17.66,4.43,5.63,
           camera=((-1.21,-1.92,5.86,-.63,.10,.10,47),(-1.78,-.91,5.58,-.75,.12,.03,51))),
    borrow('packing_setup','yard_bag',18.78,23.72,24.19,
           camera=((1.44,1.34,2.74,.82,1.04,.77,47),(1.35,1.28,2.58,.85,.94,.78,46))),
    borrow('packing_drop','yard_bag',19.63,24.17,24.94,
           camera=((1.49,1.24,2.39,.84,.95,.76,45),(1.18,1.34,2.51,.86,1.06,.74,46))),
    coverage('raise_the_bag','yard',20.42,
             (1.41,1.30,2.62,.83,1.14,.73,47),(1.52,1.38,2.36,.87,1.23,.70,47),fstop=8.2),
    borrow('pacific_distance','travel',21.38,25.12,27.03),
    borrow('deadline_clock','deadline',22.67,26.65,27.61),
    borrow('call_for_a_flight','radio',23.84,28.09,29.66,
           camera=((.94,1.74,2.46,.34,1.21,.71,48),(.48,1.77,2.48,.09,1.31,.56,46))),
    borrow('departure_gate','boarding',25.04,29.69,30.98),
    borrow('transfer_melbourne','boarding',26.03,29.97,30.34,
           camera=((-1.25,1.34,2.66,-1.24,1.02,.07,48),(-.94,1.37,2.72,-1.11,1.08,.08,46))),
    coverage('runway_sydney','runway',26.55,
             (-2.46,1.35,5.38,-.64,.79,.27,50),(-.64,1.40,4.82,.53,.98,.41,49),fstop=8.3),
    borrow('transfer_bag','boarding',27.04,29.72,30.97,
           camera=((.42,1.52,3.12,-.93,1.20,.05,49),(.71,1.42,2.77,-.70,1.15,.11,47))),
    borrow('bag_close_connection','boarding',28.35,30.18,30.96,
           camera=((-1.27,1.35,2.09,-1.02,.99,.29,43),(-.73,1.41,2.17,-.63,1.04,.25,46))),
    borrow('san_francisco','arrivals',29.67,31.00,32.20),
    borrow('reporters_reach','press_crowd',30.89,32.20,34.12),
    borrow('deliver_the_bag','handoff',32.56,34.13,36.30,
           camera=((.89,1.67,3.19,.025,1.28,.67,50),(.41,1.65,3.05,.096,1.24,.68,50))),
    borrow('alabama_carry','boarding',34.63,29.71,30.82,
           camera=((-1.08,1.18,2.57,-1.17,1.14,.02,48),(-.15,1.37,2.95,-.66,1.20,-.21,50))),
    coverage('runway_alabama','runway',35.96,
             (2.59,1.54,5.28,-.25,.91,.46,48),(2.11,1.85,4.93,.83,1.20,.45,49),fstop=8.5),
    borrow('lab_arrival_quick','lab_arrival',37.34,37.89,38.95),
    borrow('lab_grip','lab_lift',38.17,38.95,40.35),
    coverage('verdict_document','news',39.62,
             (.38,1.69,1.59,-.23,.92,.91,49),(.15,1.63,1.54,-.19,.92,.94,45),fstop=8.9),
    borrow('charred_piece','lab_peek',40.87,40.61,41.61),
    borrow('see_the_insulation','insulation',42.15,41.62,43.55,
           camera=((-1.05,1.28,1.43,-.68,1.01,.77,45),(-.65,1.34,1.19,-.60,1.008,.66,46))),
    borrow('prize_handoff','award',43.82,43.67,45.50),
    borrow('prize_amount','award_amount',45.34,45.54,46.68),
    coverage('front_page','news',46.19,
             (.40,1.97,1.75,-.23,.94,.94,47),(.12,1.78,1.64,-.18,.92,.91,44),fstop=9.5),
    coverage('keys_to_the_city','city',47.32,
             (.40,1.70,3.26,.037,1.29,.71,49),(.14,1.61,3.08,-.03,1.24,.73,49),fstop=8.5),
    borrow('stan_reacts','award_amount',48.94,46.14,47.10,
           camera=((.11,1.62,2.32,-.28,1.32,.74,49),(-.10,1.60,2.10,-.28,1.29,.75,47))),
    borrow('payoff_scraps','last_scrap',50.05,47.55,49.03,
           camera=((-.27,1.38,2.04,-.15,1.11,.87,47),(-.18,1.29,1.66,-.185,1.027,.88,44))),
]
REVIEW_TIMES = []
for shot, stop in zip(SHOTS, [s['time'] for s in SHOTS[1:]]+[PICTURE_END]):
    shot['end'] = stop
    if 'source' not in shot:
        continue
    original, first, last = shot['source']
    duration = stop-shot['time']
    for timestamp, label in original_markers:
        if first <= timestamp < last:
            at = shot['time'] + (timestamp-first)*duration/(last-first)
            REVIEW_TIMES.append((at,label))
    if 'camera_keys' in shot:
        # Follow the same roof geometry even when the camera enters mid-path.
        old = original['camera_keys']
        base = original['time']
        def roof_camera(at):
            difference = at-base
            for (lo,a),(hi,b) in zip(old,old[1:]):
                if difference <= hi:
                    amount = max(0,(difference-lo)/(hi-lo))
                    return tuple(x+(y-x)*amount for x,y in zip(a,b))
            return old[-1][1]
        interior = [base+at for at,_ in old if first < base+at < last]
        shot['camera_keys'] = [(at,roof_camera(sec)) for at,sec in (
            (0,first),*((duration*(i-first)/(last-first),i) for i in interior),(duration,last))]
REVIEW_TIMES += [
    (8.63,'Oxygen tank collars are supported on the recovery ground'),
    (20.65,'Bag contents stay supported as Stan raises the rim'),
    (26.67,'Sydney jet rolls on its wheels'), (26.88,'Sydney jet clears the runway'),
    (35.19,'Editor carries the evidence bag on its next leg'),
    (37.02,'Huntsville plane touches down'),
    (39.98,'Examination report slides flat on the city desk'),
    (46.52,'Front page completes its slide on the desk'),
    (47.93,'Stan reaches the key bow'), (48.12,'Both hands support the ceremonial key'),
    (48.48,'The mayor releases the key while Stan carries it'),
]
REVIEW_TIMES.sort()


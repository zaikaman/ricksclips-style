"""21-shot continuous-flight storyboard, acting, and prop choreography for cashier-lottery-sting."""
from pathlib import Path
import json
import math

proj_path = Path(__file__).with_name('project.json')
if not proj_path.is_file():
    proj_path = Path('Blender/project.json')
runtime = json.loads(proj_path.read_text(encoding='utf-8-sig'))['frames'] / 30.0


def clamp01(x):
    return min(1.0, max(0.0, x))


def ramp(t, start, end):
    if end <= start:
        return 1.0 if t >= start else 0.0
    u = clamp01((t - start) / (end - start))
    return u * u * (3.0 - 2.0 * u)


def shot(beat, area, start, entrance, exit, *, fstop=6.8, roll=.65, drift=.45,
         roll_bias=0.0, up=None, focus_target=None, keys=None, dissolve=0.0):
    entry = {
        'beat': beat,
        'set': area,
        'time': start,
        'from': entrance,
        'to': exit,
        'fstop': fstop,
        'roll': roll,
        'drift': drift,
    }
    if roll_bias:
        entry['roll_bias'] = roll_bias
    if up is not None:
        entry['up'] = up
    if focus_target is not None:
        entry['focus_target'] = focus_target
    if keys is not None:
        entry['camera_keys'] = keys
    if dissolve > 0:
        entry['dissolve'] = dissolve
    return entry


def focus_door_rack(t):
    u = ramp(t, 43.0, 44.2)
    return (0.48 * (1 - u) - 0.04 * u, 1.15 * (1 - u) + 1.38 * u, 0.58 * (1 - u) - 1.50 * u)


SHOTS = [
    # 1. Opening counter wide push-in (already scanning at frame 0)
    shot('scan_wide', 'store', 0.00,
         (.22, 1.56, 1.88, 0.0, 1.24, -.28, 50),
         (.10, 1.46, 1.38, -.02, 1.22, -.26, 45),
         fstop=6.4, roll=.6),
    # 2. Macro top-down onto ticket & scanner laser
    shot('ticket_macro', 'store', 1.35,
         (.04, 1.82, .22, .04, .95, .04, 44),
         (.04, 1.56, .16, .04, .95, .06, 40),
         up=(0, 0, -1), roll=.5, fstop=5.6),
    # 3. LED screen flashes $1,000,000 + Kyle sweatShock -> deadpan lie
    shot('jackpot_lie', 'store', 2.85,
         (-.26, 1.48, 1.66, -.20, 1.30, -.22, 48),
         (-.10, 1.44, 1.28, -.10, 1.36, -.32, 43),
         keys=[
             (0.00, (-.26, 1.48, 1.66, -.20, 1.30, -.22, 48)),
             (1.60, (-.20, 1.45, 1.48, -.14, 1.35, -.28, 45)),
             (3.40, (-.12, 1.43, 1.32, -.06, 1.38, -.34, 43)),
             (4.90, (-.10, 1.44, 1.28, -.10, 1.36, -.32, 43)),
         ],
         fstop=5.8, roll=.65),
    # 4. Reverse OTS past Kyle onto Agent in fishing hat shrugging
    shot('customer_shrug', 'store', 7.75,
         (-.22, 1.50, -.58, .18, 1.38, .92, 46),
         (-.14, 1.48, -.42, .18, 1.38, .92, 43),
         fstop=5.2, focus_target=(.22, 1.38, .86)),
    # 5. Track Agent walking out through hinged storefront glass door
    shot('customer_exit', 'store', 11.80,
         (-.10, 1.50, -.42, .38, 1.32, 2.85, 50),
         (.06, 1.48, .35, .44, 1.30, 3.25, 45),
         fstop=6.2),
    # 6. Dynamic Dutch dive into trash bin (camera behind counter)
    shot('trash_dive', 'store', 14.85,
         (.32, 1.02, -.76, -.92, .62, -.86, 52),
         (.04, .96, -.72, -.92, .62, -.86, 46),
         roll_bias=-6.5, roll=.85, fstop=5.8),
    # 7. POV from inside bottom of trash bin looking UP at Kyle grabbing ticket
    shot('trash_pov', 'store', 16.95,
         (-.92, .16, -.86, -.92, 1.18, -.86, 62),
         (-.92, .24, -.86, -.92, 1.18, -.86, 54),
         up=(0, 0, 1), roll=.75, fstop=5.4),
    # 8. Top-down macro over open wallet & Kyle Driver License
    shot('wallet_stash', 'store', 18.85,
         (.02, 1.82, .20, .02, .955, .12, 46),
         (.02, 1.58, .15, .02, .955, .12, 42),
         up=(0, 0, -1), roll=.55, fstop=5.2),
    # 9. Sweeping crane pull-back: Finders Keepers yacht, hot tub, mansion & fireworks
    shot('yacht_dream', 'yacht', 21.45,
         (-.35, 2.35, 5.25, .10, 1.45, -.40, 50),
         (-3.05, 3.55, 8.60, .45, 1.65, -1.20, 54),
         keys=[
             (0.00, (-.35, 2.35, 5.25, .10, 1.45, -.40, 50)),
             (2.30, (-1.65, 2.85, 6.65, .25, 1.55, -.80, 52)),
             (5.35, (-3.05, 3.55, 8.60, .45, 1.65, -1.20, 54)),
         ],
         fstop=6.4, roll=.7, dissolve=.22),
    # 10. Bedroom reality wake-up (blue midnight -> golden sunrise)
    shot('bedroom_wake', 'bedroom', 26.80,
         (-1.82, 2.38, 1.82, -.12, .45, -.42, 52),
         (-1.48, 2.08, 1.48, -.06, .46, -.42, 47),
         fstop=5.8, roll=.6, dissolve=.20),
    # 11. Morning 2-hour drive in red Jeep ("LUCKY 7")
    shot('morning_drive', 'highway', 28.70,
         (-1.95, 1.24, 3.65, -.15, 1.06, .20, 48),
         (-1.25, 1.38, 2.82, -.15, 1.12, .15, 44),
         fstop=6.2, roll=.75),
    # 12. Claims counter OTS: ticket slides under glass
    shot('claims_slide', 'claims', 31.95,
         (.36, 1.46, 1.38, -.04, 1.22, -.25, 48),
         (.22, 1.42, 1.14, -.02, 1.26, -.32, 44),
         fstop=5.4, focus_target=(.04, 1.02, .18)),
    # 13. Claims lady grins awkwardly and sneaks hand to SECURITY button
    shot('claims_lady', 'claims', 33.90,
         (-.18, 1.52, 1.34, .06, 1.34, -.45, 46),
         (.12, 1.44, 1.04, .12, 1.32, -.42, 40),
         keys=[
             (0.00, (-.18, 1.52, 1.34, .06, 1.34, -.45, 46)),
             (2.60, (-.02, 1.48, 1.16, .04, 1.38, -.55, 42)),
             (4.90, (.12, 1.44, 1.04, .12, 1.32, -.42, 40)),
         ],
         fstop=5.2, focus_target=(.04, 1.36, -.58)),
    # 14. Waiting room: Kyle bored -> springs upright with teethGrin
    shot('wait_tick', 'waiting', 38.80,
         (-.35, 1.52, 2.68, .28, 1.15, .10, 52),
         (-.08, 1.48, 2.38, .32, 1.18, .15, 48),
         fstop=5.8, focus_target=(.52, 1.15, .58)),
    # 15. Door swings open into bright white backlight -> Agent & 2 Cops step out!
    shot('door_bust', 'waiting', 41.95,
         (-.08, 1.48, 2.38, .12, 1.24, -.45, 50),
         (.24, 1.54, 2.92, .04, 1.26, -.55, 52),
         keys=[
             (0.00, (-.08, 1.48, 2.38, .12, 1.24, -.45, 50)),
             (2.80, (.08, 1.50, 2.62, .05, 1.26, -.65, 51)),
             (6.00, (.18, 1.52, 2.82, .02, 1.26, -.55, 52)),
             (9.35, (.24, 1.54, 2.92, .04, 1.26, -.55, 52)),
         ],
         fstop=5.4, focus_target=focus_door_rack),
    # 16. Match-cut pull-back from Kyle Polaroid onto venetian-blind corkboard
    shot('corkboard_match', 'corkboard', 51.30,
         (.04, 1.38, .92, .04, 1.36, .04, 40),
         (.02, 1.44, 1.98, .02, 1.40, .04, 48),
         fstop=6.4, dissolve=.18),
    # 17. Sweep up the towering CLERKS Polaroid stack vs single EVERYONE ELSE
    shot('corkboard_tower', 'corkboard', 54.20,
         (.06, 1.15, 2.85, .04, 1.05, .04, 54),
         (-.30, 2.75, 2.36, -.48, 2.85, .04, 48),
         fstop=6.6),
    # 18. Pinning Kyle's Polaroid onto top of CLERKS tower
    shot('corkboard_pin', 'corkboard', 57.95,
         (-.08, 3.12, 1.76, -.48, 3.38, .05, 46),
         (-.26, 3.36, 1.46, -.48, 3.55, .05, 42),
         fstop=5.8),
    # 19. Top-down HQ desk: decoy ticket printer + briefcase opens/closes
    shot('bait_printer', 'desk', 60.85,
         (0.0, 2.25, -.20, 0.0, .04, -.12, 48),
         (0.0, 1.92, .08, 0.0, .04, .06, 44),
         up=(0, 0, -1), fstop=6.2, roll=.55),
    # 20. Night exterior Bait & Gas: undercover agent enters store
    shot('exterior_in', 'exterior', 64.15,
         (-1.02, 1.48, 3.35, -.05, 1.32, -.95, 50),
         (-.30, 1.45, 2.45, .0, 1.30, -1.05, 46),
         fstop=6.0),
    # 21. Loop callback inside store: naive Trainee scans decoy ticket
    shot('sting_callback', 'store', 66.05,
         (-.16, 1.50, 1.56, .06, 1.26, -.30, 48),
         (-.06, 1.46, 1.26, .04, 1.26, -.34, 44),
         fstop=5.8),
]


def actors(shot, t):
    beat = shot['beat']
    if beat == 'scan_wide':
        return [
            pose_actor('kyle', (0.0, 0, -.56), t, [(0.0, 'scan', 1.35)], samples=18, scale=.96),
        ]
    if beat == 'ticket_macro':
        return [
            pose_actor('kyle', (0.0, 0, -.56), t, [(1.35, 'scan', 1.40)], samples=18, scale=.96),
        ]
    if beat == 'jackpot_lie':
        return [
            pose_actor('kyle', (0.0, 0, -.56), t, [(2.85, 'shock_lie', 4.65)],
                       samples=32, scale=.96,
                       weight_shifts=[(2.95, -.07, .14, .32), (6.05, .05, .18, .42)]),
        ]
    if beat == 'customer_shrug':
        return [
            pose_actor('agentFish', (.22, 0, .86), t, [(7.85, 'shrug_leave', 3.70)],
                       samples=26, scale=.95, facing=-.32,
                       weight_shifts=[(8.15, .06, .16, .35), (9.95, -.05, .18, .35)]),
            pose_actor('kyleBack', (-.64, 0, -.12), t, [(7.75, 'idle', 1.0)],
                       samples=6, scale=.84, facing=.35),
        ]
    if beat == 'customer_exit':
        return [
            walk_actor('agentFishBack', 'walk_out', (.24, 0, .92), (.54, 0, 3.85), t,
                       onset=11.80, duration=2.15, cycles=2.4, samples=14, scale=.95, facing=0.0),
            pose_actor('kyleBack', (-.78, 0, -.32), t, [(11.80, 'idle', 1.0)],
                       samples=6, scale=.84, facing=.25),
        ]
    if beat == 'trash_dive':
        kick = .18 * math.sin((t - 14.85) * 14.0)
        return [
            pose_actor('kyle', (-.92, 1.66 + .05 * math.sin((t - 14.85) * 10), -.86), t,
                       [(14.85, 'trash_legs', 1.95)], samples=16, scale=.92,
                       facing=.35, roll=math.pi + kick, no_shadow=True),
        ]
    if beat == 'trash_pov':
        return [
            pose_actor('kyle', (-.92, 1.18, -2.04), t, [(16.95, 'trash_peek', 1.75)],
                       samples=24, scale=.82, facing=0.0, pitch=math.pi / 2, no_shadow=True),
        ]
    if beat == 'wallet_stash':
        return [
            pose_actor('kyle', (.04, 0, -.52), t, [(18.85, 'wallet_smug', 2.40)],
                       samples=20, scale=.96),
        ]
    if beat == 'yacht_dream':
        bob = .045 * math.sin((t - 21.45) * 2.4)
        return [
            pose_actor('kyleCaptain', (0.0, 1.15 + bob, -.68), t, [(21.45, 'steer', 4.8)],
                       samples=18, scale=.78, seated=True),
            pose_actor('friend1', (-.32, .86 + bob, 1.08), t, [(21.55, 'party', 4.5)],
                       samples=10, scale=.72, seated=True),
            pose_actor('friend2', (0.0, .86 + bob, 1.22), t, [(21.75, 'party', 4.5)],
                       samples=10, scale=.74, seated=True),
            pose_actor('friend3', (.32, .86 + bob, 1.08), t, [(21.95, 'party', 4.5)],
                       samples=10, scale=.72, seated=True),
        ]
    if beat == 'bedroom_wake':
        return [
            pose_actor('kyle', (.40, .34, .45), t, [(26.80, 'wallet_smug', 1.5)],
                       samples=20, scale=.82, facing=.25, pitch=-math.pi / 2, no_shadow=True),
        ]
    if beat == 'morning_drive':
        bounce = .018 * math.sin((t - 28.70) * 18.0)
        return [
            pose_actor('kyleSuit', (-.30, .44 + bounce, -.28), t, [(28.70, 'drive', 3.1)],
                       samples=20, scale=.76, seated=True, facing=-.18),
        ]
    if beat == 'claims_slide':
        return [
            pose_actor('claimLady', (0.0, 0, -.62), t, [(31.95, 'inspect_alarm', 1.8)],
                       samples=32, scale=.96),
            pose_actor('kyleSuitBack', (.76, 0, .74), t, [(31.95, 'idle', 1.0)],
                       samples=6, scale=.84, facing=-.45),
        ]
    if beat == 'claims_lady':
        return [
            pose_actor('claimLady', (0.0, 0, -.62), t, [(33.90, 'inspect_alarm', 4.7)],
                       samples=32, scale=.96,
                       weight_shifts=[(36.15, -.05, .16, .36)]),
        ]
    if beat == 'wait_tick':
        return [
            pose_actor('kyleSuit', (.52, .42, .58), t, [(38.80, 'wait_cycle', 3.0)],
                       samples=30, scale=.92, seated=True,
                       weight_shifts=[(40.95, -.08, .12, .28)]),
        ]
    if beat == 'door_bust':
        res = [
            pose_actor('kyleSuit', (.52, .42, .58), t, [(41.95, 'busted', 8.8)],
                       samples=30, scale=.92, seated=True,
                       weight_shifts=[(46.80, .10, .14, .45)]),
        ]
        if t >= 42.75:
            z_agent = -2.25 + 1.65 * ramp(t, 42.90, 47.40)
            x_agent = -.10 * ramp(t, 42.90, 47.40)
            res.append(walk_actor('agentSuit', 'enter_bust', (0.0, 0, -2.25), (x_agent, 0, z_agent),
                                  t, onset=42.90, duration=4.50, cycles=3.2, samples=20, scale=.95))
        if t >= 46.20:
            res.append(walk_actor('cop1', 'step_in', (-.32, 0, -2.25), (-.56, 0, -1.05),
                                  t, onset=46.20, duration=3.60, cycles=2.4, samples=14, scale=.95))
            res.append(walk_actor('cop2', 'step_in', (.32, 0, -2.25), (.44, 0, -1.10),
                                  t, onset=46.40, duration=3.60, cycles=2.4, phase=.4, samples=14, scale=.95))
        return res
    if beat == 'exterior_in':
        return [
            walk_actor('agentFishBack', 'walk_in', (-.15, 0, 1.85), (.02, 0, -1.35),
                       t, onset=64.15, duration=1.85, cycles=2.2, samples=14, scale=.94, facing=math.pi),
        ]
    if beat == 'sting_callback':
        return [
            pose_actor('trainee', (.04, 0, -.56), t, [(66.05, 'scan_loop', 2.0)],
                       samples=18, scale=.96),
            pose_actor('agentFishBack', (-.64, 0, .82), t, [(66.05, 'walk_in', 1.0)],
                       samples=14, scale=.86, facing=math.pi + .28),
        ]
    return []


def ticket_pos_store(t):
    if t < 5.50:
        slide = ramp(t, 0.05, 1.35)
        return (.02 - .08 * slide, .946, .14 - .06 * slide)
    if t < 16.95:
        toss = ramp(t, 6.20, 7.25)
        return (-.06 - .84 * toss, .946 - .80 * toss, .08 - .94 * toss)
    if t < 18.85:
        pull = ramp(t, 17.20, 18.45)
        return (-.90 + .08 * pull, .22 + .78 * pull, -.86 + .32 * pull)
    stash = ramp(t, 19.15, 20.65)
    return (.06 + .10 * (1 - stash), .968 - .010 * stash, .12)


def animated_props(shot, t):
    beat, area = shot['beat'], shot['set']
    if area == 'store':
        million_on = 2.85 <= t < 66.00
        hide_group(screen_ready, not million_on)
        hide_group(screen_million, million_on)
        hide_group(wallet_prop, beat == 'wallet_stash')
        hide_group(hero_ticket, beat in ('scan_wide', 'ticket_macro', 'jackpot_lie', 'wallet_stash', 'sting_callback'))
        if beat == 'sting_callback':
            hero_ticket.location = (.04, .946, .08)
            hero_ticket.rotation_euler = (0, .1, 0)
        else:
            hero_ticket.location = ticket_pos_store(t)
            hero_ticket.rotation_euler = (0, .08 * ramp(t, 0.05, 1.35), 0)

        # Storefront hinged door opening/closing
        if beat == 'customer_exit':
            swing = math.sin(math.pi * ramp(t, 12.15, 13.75))
            store_door.rotation_euler = (0, -1.25 * swing, 0)
        else:
            store_door.rotation_euler = (0, 0, 0)

        # Laser visibility only during scanning
        scanning = beat in ('scan_wide', 'ticket_macro', 'sting_callback')
        hide_group(laser_beam, scanning)

    if area == 'yacht':
        bob = .045 * math.sin((t - 21.45) * 2.4)
        yacht_grp.location = (0, .18 + bob, .2)
        yacht_grp.rotation_euler = (.025 * math.sin((t - 21.45) * 1.9), 0, .03 * math.cos((t - 21.45) * 2.1))
        fw_pop = ramp(t, 23.0, 26.2)
        fireworks.scale = (.55 + .75 * fw_pop,) * 3
        hide_group(fireworks, t >= 22.8)

    if area == 'bedroom':
        dawn = ramp(t, 27.65, 28.55)
        bed_night_light.data.energy = 140 * (1 - dawn) + 40 * dawn
        bed_morning_light.data.energy = 10 + 540 * dawn

    if area == 'highway':
        dt = t - 28.70
        car_grp.location = (0, .018 * math.sin(dt * 18.0), 0)
        fence_posts.location = (0, 0, -((dt * 14.0) % 3.2))

    if area == 'claims':
        slide = ramp(t, 32.05, 33.65)
        claims_ticket.location = (.04, .948, .32 - .44 * slide)
        hide_group(claims_ticket, t < 35.10)
        pressed = ramp(t, 37.35, 37.65)
        alarm_cap.location = (.36, 1.068 - .018 * pressed, -.22)

    if area == 'waiting':
        open_amt = ramp(t, 42.05, 43.35)
        waiting_door.rotation_euler = (0, 1.42 * open_amt, 0)

    if area == 'corkboard':
        if t < 58.15:
            kyle_polaroid.location = (.04, 1.36, .048)
            kyle_polaroid.rotation_euler = (0, 0, .04)
        else:
            fly = ramp(t, 58.15, 59.65)
            kyle_polaroid.location = (.04 - .56 * fly, 1.36 + 2.28 * fly, .048 + .012 * math.sin(math.pi * fly))
            kyle_polaroid.rotation_euler = (0, 0, .04 * (1 - fly))

    if area == 'desk':
        p1 = ramp(t, 60.95, 62.10)
        p2 = ramp(t, 61.50, 62.75)
        printed_ticket_1.location = (-.18 * p1, .012, -.52 + .24 * p1)
        printed_ticket_2.location = (.16 * p2, .010, -.58 + .26 * p2)
        open_u = ramp(t, 61.95, 62.70) * (1 - ramp(t, 63.35, 63.95))
        briefcase_lid_L.rotation_euler = (0, 0, 1.95 * open_u)
        briefcase_lid_R.rotation_euler = (0, 0, -1.95 * open_u)

    if area == 'exterior':
        swing = math.sin(math.pi * ramp(t, 64.45, 65.85))
        ext_door.rotation_euler = (0, 1.25 * swing, 0)


def attached_props(shot, t, hands):
    beat, area = shot['beat'], shot['set']
    if area == 'store':
        hide_group(scanner_prop, beat in ('scan_wide', 'ticket_macro', 'jackpot_lie', 'sting_callback'))
        use_kyle_arm = beat in ('scan_wide', 'ticket_macro', 'jackpot_lie', 'wallet_stash') and (0, 'shoulder') in hands
        use_trainee_arm = beat == 'sting_callback' and (0, 'shoulder') in hands
        hide_group(kyle_arm[0], use_kyle_arm)
        hide_group(trainee_arm[0], use_trainee_arm)

        if use_kyle_arm:
            sh = hands[0, 'shoulder']
            if beat == 'scan_wide':
                sweep = math.sin(t * 3.2) * .08
                palm = Vector((.10 + sweep, 1.14, .06))
                pose_stick_arm(kyle_arm, sh, palm, (.07, -.05, .06))
                scanner_prop.location = palm + Vector((-.02, -.02, .04))
                scanner_prop.rotation_euler = (.15, .35 - sweep, 0)
            elif beat == 'ticket_macro':
                sweep = math.sin(t * 3.2) * .06
                palm = Vector((.19 + sweep * .5, 1.18, .02))
                pose_stick_arm(kyle_arm, sh, palm, (.08, -.05, .06))
                scanner_prop.location = palm + Vector((-.02, -.02, .04))
                scanner_prop.rotation_euler = (.15, .42 - sweep, 0)
            elif beat == 'jackpot_lie':
                u = ramp(t, 6.20, 7.20)
                rest = sh + Vector((.08, -.20, .06))
                palm = rest.lerp(Vector((-.55, 1.05, -.35)), u)
                pose_stick_arm(kyle_arm, sh, palm, (.08, -.06, .08))
                scanner_prop.location = (.26, .99, -.12)
                scanner_prop.rotation_euler = (0, .4, 0)
            elif beat == 'wallet_stash':
                u = ramp(t, 19.15, 20.65)
                palm = Vector((.24 - .09 * u, .98, .22))
                pose_stick_arm(kyle_arm, sh, palm, (.08, -.04, .08))
        if use_trainee_arm:
            sh = hands[0, 'shoulder']
            sweep = math.sin((t - 66.05) * 4.0) * .06
            palm = Vector((.10 + sweep, 1.14, .06))
            pose_stick_arm(trainee_arm, sh, palm, (.07, -.05, .06))
            scanner_prop.location = palm + Vector((-.02, -.02, .04))
            scanner_prop.rotation_euler = (.15, .30, 0)
    else:
        hide_group(kyle_arm[0], False)
        hide_group(trainee_arm[0], False)

    if area == 'claims':
        sh = hands.get((0, 'shoulder'))
        active = beat == 'claims_lady' and sh is not None and t >= 36.85
        hide_group(lady_arm[0], active)
        if active:
            u = ramp(t, 36.85, 37.55)
            rest = sh + Vector((.08, -.24, .05))
            btn = Vector((.36, 1.10, -.22))
            pose_stick_arm(lady_arm, sh, rest.lerp(btn, u), (.08, -.05, .08))
    else:
        hide_group(lady_arm[0], False)

    if area == 'corkboard':
        active = beat == 'corkboard_pin'
        hide_group(pin_arm[0], active)
        if active:
            u = ramp(t, 58.15, 59.65)
            sh = Vector((.45, 2.55, .42))
            palm = kyle_polaroid.location + Vector((.02, .20, .06))
            pose_stick_arm(pin_arm, sh, sh.lerp(palm, u), (.14, -.06, .12))
    else:
        hide_group(pin_arm[0], False)


ACCENT_MIDPOINTS = [2.10, 19.80, 44.50, 62.35]

REVIEW_TIMES = [
    (1.65, 'Scanner laser over ticket'),
    (3.15, 'LED screen flashes $1M'),
    (8.60, 'Agent shrugs at counter'),
    (12.80, 'Store door swings open'),
    (15.55, 'Kyle dives into trash bin'),
    (17.75, 'Trash bin POV upward grab'),
    (19.90, 'Ticket enters Kyle wallet'),
    (23.80, 'Midnight yacht and fireworks'),
    (27.80, 'Bedroom sunrise wake'),
    (30.20, 'Morning drive in red Jeep'),
    (32.85, 'Ticket slides under glass'),
    (37.50, 'Lady presses security button'),
    (41.20, 'Kyle waiting teeth grin'),
    (43.40, 'Backlit door swings open'),
    (47.20, 'Agent badge & cops bust'),
    (59.60, 'Polaroid pinned on CLERKS'),
    (62.40, 'Briefcase reveals decoy traps'),
]

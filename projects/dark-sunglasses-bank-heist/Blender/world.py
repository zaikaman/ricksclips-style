ASSETS = Path.cwd() / 'Blender'
for filename in ('bank_assets.py', 'performance.py'):
    file = ASSETS / filename
    exec(compile(file.read_text(encoding='utf-8'), str(file), 'exec'))

AIRLOCK = register_bank_set('entrance', '#8fa8b5', .27)
for i in range(-5, 6):
    for j in range(-3, 7):
        solid(AIRLOCK, 'Entry paving', (i * .44, -.025, j * .48), (.437, .05, .477), floor_stone, bevel=.004)
for x in (-1.80, 1.80):
    solid(AIRLOCK, 'Entrance limestone', (x, 1.48, -.35), (2.02, 2.96, .26), limestone)
    solid(AIRLOCK, 'Tall entrance jamb', (math.copysign(.79, x), 1.16, -.18), (.12, 2.32, .17), brass)
    solid(AIRLOCK, 'Entrance pilaster', (math.copysign(1.20, x), 1.44, -.12), (.23, 2.88, .32), limestone)
solid(AIRLOCK, 'Entrance lintel', (0, 2.64, -.28), (5.63, .63, .35), limestone)
solid(AIRLOCK, 'Carved nameplate', (0, 2.59, -.092), (1.40, .34, .048), black, bevel=.027)
typography(AIRLOCK, 'Entrance lettering', 'BANK', (0, 2.593, -.066), 1.15, .245,
           mat_emit('#e4c168', .59))
solid(AIRLOCK, 'Backlit vestibule panes', (0, 1.38, -1.12), (1.78, 2.76, .058), mat_emit('#95bfcc', .8))
for x in (-.66, 0, .66):
    solid(AIRLOCK, 'Vestibule glazing mullion', (x, 1.13, -1.068), (.057, 2.26, .082), brass)
for y in (.1, 1.07, 2.26):
    solid(AIRLOCK, 'Vestibule glazing rail', (0, y, -1.06), (1.59, .051, .079), brass)
solid(AIRLOCK, 'Entry runner', (0, .004, -.44), (1.46, .008, 1.27), paint, bevel=.002)
light(AIRLOCK, 'Pale street light', 'AREA', (-1.21, 3.01, .56), 500, (.69, .86, 1),
      size=2.45, aim=(0, 1.0, .32))
light(AIRLOCK, 'Vestibule warm bounce', 'AREA', (1.25, 2.26, 1.47), 170, (1, .76, .50),
      size=2.1, aim=(0, 1.22, .17))


def screen_set():
    room = register_bank_set('records', '#849291', .26)
    solid(room, 'Records room wall', (0, 1.65, -.79), (4, 3.3, .15), paint)
    solid(room, 'Records floor', (0, -.05, 1.17), (4, .10, 4), floor_stone)
    solid(room, 'Records desk', (0, .489, .33), (1.55, .978, .91), walnut)
    solid(room, 'Records desk pad', (0, .987, .32), (1.28, .018, .68), black)
    solid(room, 'Leather desk blotter', (0, .998, .43), (.91, .004, .31), green_stone)
    screen = grp('Account screen', (0, 1.001, .17), parent=room)
    solid(screen, 'Foot plate', (0, .015, 0), (.41, .030, .25), black)
    solid(screen, 'Display stand', (0, .115, -.027), (.060, .20, .073), black)
    solid(screen, 'Monitor case', (0, .432, 0), (1.15, .65, .083), black, bevel=.034)
    solid(screen, 'Pale LCD surface', (0, .432, .044), (1.043, .536, .007), mat_emit('#a6c8b4', .86), bevel=.008)
    light(room, 'Records desk key', 'AREA', (-1.32, 2.74, 2.15), 285, (1, .78, .56),
          size=1.9, aim=(0, 1.33, .3))
    light(room, 'Records soft window fill', 'AREA', (1.10, 2.49, -.5), 190, (.49, .73, 1),
          size=1.55, aim=(0, 1.46, .24))
    totals = grp('Withdrawals screen graphics', parent=screen)
    account = grp('Anonymous account graphic', parent=screen)
    for name, label, y, size in (
        ('Record type', 'WITHDRAWAL HISTORY', .622, .070),
        ('Repeat count', '3 WITHDRAWALS', .492, .084),
        ('Approximate total', 'ABOUT $25,000', .319, .124),
    ):
        typography(totals, name, label, (0, y, .050), .93, size, ink)
    for name, label, y, size in (
        ('Source type', 'ANONYMOUS ACCOUNT', .612, .067),
        ('Page subject', 'Bank employee', .491, .101),
        ('Page subject detail', 'Account fraud report', .356, .064),
    ):
        typography(account, name, label, (0, y, .050), .93, size, ink)
    for parent, y in ((totals, .426), (account, .425)):
        solid(parent, 'Screen rule', (0, y, .050), (.88, .006, .001), paint, bevel=0)
    return totals, account


TOTALS, ANONYMOUS_ACCOUNT = screen_set()
COUNTER_ARM = reaching_arm(LOBBY)
PHONE_ARM = reaching_arm(ACCOUNT_ROOM)
EXIT_ARM = reaching_arm(AIRLOCK)
EXIT_CANE = grp('Exit cane root', parent=AIRLOCK)
EXIT_ENVELOPE = grp('Exit envelope root', parent=AIRLOCK)
for prototype, copy in ((CANE, EXIT_CANE), (CASH_ENVELOPE, EXIT_ENVELOPE)):
    for part in prototype.children:
        clone = part.copy()
        S.collection.objects.link(clone)
        clone.parent = copy

PHONE_REST = PHONE.location.copy()
PHONE_GRIP = Vector((.027, .033, .022))
PHONE_EAR = Vector((.217, 1.390, .101))

wallet = grp('Open wallet', (-.33, .752, .55), parent=ACCOUNT_ROOM)
for x in (-.063, .063):
    solid(wallet, 'Leather fold', (x, .007, 0), (.125, .014, .102), black, bevel=.008)
solid(wallet, 'Empty card pocket', (.060, .016, 0), (.099, .004, .068), plaster, bevel=.005)
solid(wallet, 'Pocket lip', (.060, .020, .010), (.101, .006, .060), black, bevel=.004)

typography(WITHDRAWAL_SLIP, 'Slip account label', 'Account holder', (-.052, .00144, .048),
           .077, .008, ink, turn=face_up)
signature_a = ((.035,.045),(.042,.040),(.038,.052),(.052,.046),(.058,.042),(.056,.051),(.066,.045),(.078,.047))
for (x0, z0), (x1, z1) in zip(signature_a, signature_a[1:]):
    rod(WITHDRAWAL_SLIP, 'Illegible signature mark', (x0,.00157,z0), (x1,.00157,z1), .00038, ink, segments=5)

MOVING_OBJECTS.extend((TOTALS, ANONYMOUS_ACCOUNT, COUNTER_ARM[0], PHONE_ARM[0], EXIT_ARM[0], EXIT_CANE, EXIT_ENVELOPE))

"""Locations and moving props introduced in the faster cut."""
corridor = grp('Cell block corridor')
street = grp('Street outside the bank')
office = grp('Bank counting office')
SETS.update(corridor=corridor, street=street, office=office)
SET_LIGHT.update(corridor=('#223b55', .23), street=('#345a83', .29), office=('#748896', .34))

ink_navy = matte('Painted blue steel', '#243e55', .49, .19)
red_tile = surface('Maroon tile', '#552c37', '#923d4a', grain=(18, 19, 13), rough=.43)
damp = surface('Damp paving', '#213f55', '#526b75', grain=(22, 22, 18), rough=.59)
cream = matte('Cream fittings', '#d6c5a1', .67)
leaf = matte('Bank brass', '#bf9b53', .36, .46)
cold_window = mat_emit('#a7caef', .64)
red_bulb = mat_emit('#ff4933', 1.65)

# Foreground posts and benches make the gallery camera travel through a real space.
for z in (1.48, 2.28, 3.04):
    box(court, 'Gallery seat', (-1.63, .34, z), (2.27, .09, .42), oak)
    box(court, 'Gallery backrest', (-1.63, .66, z+.19), (2.29, .52, .08), oak)
    for x in (-2.59, -.66):
        box(court, 'Gallery bench end', (x, .35, z), (.103, .70, .48), oak)
for x in (-2.57, 2.57):
    solid(court, 'Plaster pilaster', (x, 1.37, -1.25), (.26, 2.68, .25), cream)
case_lid = grp('Hinged case lid', (-.62, .923, .685), parent=court)
box(case_lid, 'Leather lid', (0, 0, .084), (.30, .040, .19), burgundy, .013)
gavel_rest = (-.40, 1.256, -.36)
round_prop(court, 'Gavel block', gavel_rest, .105, .106, .043, oak)
gavel = grp('Gavel', (-.40, 1.345, -.35), parent=court)
round_prop(gavel, 'Gavel head', (0, 0, 0), .059, .059, .156,
           oak, turn=(0, 0, math.pi/2))
round_prop(gavel, 'Gavel brass ring', (0, 0, 0), .061, .061, .046,
           leaf, turn=(0, 0, math.pi/2))
rod(gavel, 'Gavel handle', (0, 0, .008), (.023, .019, .24), .017, oak)

# Corridor drops down to the cell door. The escort moves in depth along the center aisle.
box(corridor, 'Corridor floor', (0, -.06, .10), (5.7, .12, 10.3), damp)
for x in (-1.55, 1.55):
    box(corridor, 'Blue brick wall', (x, 1.52, -.32), (.20, 3.04, 8.25), brick)
    box(corridor, 'Painted skirting', (x*.943, .23, -.20), (.09, .46, 8.2), ink_navy)
for z in (-3.83, -2.48, -1.13, .22, 1.57):
    for x in (-1.40, 1.40):
        box(corridor, 'Recessed cell door', (x, 1.11, z), (.093, 2.17, 1.03), black)
        for index in range(6):
            pos = z + (index-2.5)*.147
            rod(corridor, 'Cell gate bar', (x*.958, .14, pos), (x*.958, 2.17, pos), .016, iron)
        box(corridor, 'Cell gate lintel', (x*.958, 2.22, z), (.17, .14, 1.07), iron)
    box(corridor, 'Ceiling beam', (0, 2.86, z), (3.05, .16, .15), ink_navy)
    box(corridor, 'Caged lamp', (0, 2.70, z-.19), (.38, .11, .22), lamp_glass)
    light(corridor, 'Alternating pools', 'POINT', (0, 2.54, z-.19), 38,
          (1, .66, .34) if z < -.2 else (.51, .70, 1), size=.23)
box(corridor, 'End wall', (0, 1.50, -4.35), (3.4, 3.10, .17), bank_brick)
box(corridor, 'Cell block header', (0, 2.34, -4.207), (.98, .30, .09), ink_navy)
typography(corridor, 'Block C marker', 'BLOCK C', (0, 2.34, -4.15), .89, .15, ivory)
layer_lights(corridor, (.54, .76, 1), (1, .71, .46), key=190)

# Across the street from the cell, windows and the awning read from curb height.
box(street, 'Asphalt', (0, -.067, 1.23), (12, .134, 10), damp)
box(street, 'Sidewalk', (0, .04, .42), (10.6, .17, 1.71), concrete)
box(street, 'Bank facade', (0, 2.14, -.54), (6.7, 4.28, .31), bank_brick)
for x in (-3.20, -2.04, 2.04, 3.20):
    box(street, 'Raised stone pilaster', (x, 2.12, -.31), (.23, 4.08, .26), cream)
for y in (.32, 2.49, 4.06):
    box(street, 'Bank course', (0, y, -.252), (6.55, .17, .25), cream)
for x in (-2.57, -1.42, 1.43, 2.58):
    box(street, 'Inset window', (x, 1.55, -.345), (.79, 1.42, .105), ink_navy)
    box(street, 'Window glass', (x, 1.56, -.287), (.63, 1.26, .05), cold_window)
    for y in (1.24, 1.85):
        box(street, 'Horizontal sash', (x, y, -.242), (.72, .04, .08), mint)
box(street, 'Center bank doors', (0, 1.16, -.20), (1.39, 2.06, .16), mint)
box(street, 'Center seam', (0, 1.17, -.108), (.025, 1.99, .020), ink_navy)
for x in (-.15, .15):
    box(street, 'Pull handle', (x, 1.15, -.08), (.050, .28, .053), leaf)
for i in range(15):
    x = (i-7)*.182
    box(street, 'Jade canopy tile', (x, 2.28, .207), (.176, .11, .85), mint, .027)
box(street, 'Sign backing', (0, 2.85, -.21), (2.01, .50, .14), ink_navy)
street_letters = typography(street, 'Bank street letters', 'BANK', (0, 2.85, -.126), 1.72,
                            .39, neon, extrusion=.006)
for x in (-2.93, 1.98):
    rod(street, 'Street gas post', (x, 0, 1.15), (x, 2.60, 1.15), .043, black)
    box(street, 'Amber post lantern', (x, 2.56, 1.15), (.23, .28, .23), lamp_glass)
    light(street, 'Street lamp pool', 'POINT', (x, 2.52, 1.22),
          43, (1, .68, .34), size=.27)
for i in range(9):
    box(street, 'Curb segment', ((i-4)*1.11, .028, 1.29), (1.089, .16, .22), concrete)
street_key, _ = layer_lights(street, (.57, .72, 1), (1, .70, .39), key=360)

# Switch from bullion to its paper record. Desk objects support the count and phone cuts.
box(office, 'Terrazzo floor', (0, -.066, 1.09), (5.6, .132, 5.5), concrete)
box(office, 'Dark teal dado', (0, .67, -1.1), (5.4, 1.36, .13), mint)
box(office, 'Upper cream wall', (0, 2.29, -1.1), (5.4, 1.89, .13), plaster)
box(office, 'Brass trim', (0, 1.43, -1.01), (5.4, .071, .11), leaf)
for y in (.45, .86, 1.28, 1.69, 2.10):
    for x in (-1.65, -1.22, -.79):
        box(office, 'Steel file drawer', (x, y, -.87), (.40, .355, .28), ink_navy)
        box(office, 'Drawer label', (x, y+.043, -.711), (.128, .060, .019), ivory, .005)
        box(office, 'Drawer handle', (x, y-.046, -.697), (.11, .022, .043), leaf, .005)
table(office, 'Counting desk', .12, .63, 2.04, .84, .94, oak)
ledger = grp('Open stock ledger', (-.31, .952, .69), parent=office)
box(ledger, 'Burgundy book cover', (0, -.003, 0), (.63, .019, .33), red_tile, .012)
for x in (-.147, .147):
    box(ledger, 'Book page stack', (x, .014, 0), (.28, .026, .31), ivory, .008)
    for z in (-.049, -.01, .029, .068, .106):
        box(ledger, 'Printed rule', (x, .028, z), (.204, .002, .0025), ink_navy, .0004)
typography(ledger, 'Ledger print', 'GOLD STOCK', (-.147, .029, -.103), .245, .040,
           ink_navy, turn=(-math.pi/2, 0, 0))
tally_marks = []
for i in range(4):
    tally_marks.append(solid(ledger, 'Count mark', (.11+i*.045, .030, .034),
                             (.017, .003, .034), red_tile, bevel=.001, turn=(0, .46, 0)))
telephone = grp('Desk telephone', (.47, .943, .60), parent=office)
box(telephone, 'Bakelite handset cradle', (0, .063, 0), (.31, .126, .248), red_tile, .037)
round_prop(telephone, 'Brass dial', (0, .127, -.011), .062, .062, .018, leaf)
receiver = grp('Phone receiver', (0, .154, .015), parent=telephone)
box(receiver, 'Receiver grip', (0, 0, 0), (.27, .038, .062), black, .018)
for x in (-.122, .122):
    ellipsoid(receiver, 'Receiver earpiece', (x, -.005, 0), (.053, .035, .061), black)
practical_lantern(office, (1.48, 2.12, -.86), power=76, scale=.64)
layer_lights(office, (1, .81, .57), (.50, .73, 1), key=338)

MOVING_OBJECTS += [case_lid, gavel, street_key, street_letters, receiver, *tally_marks]

phone_arm = grp('Clerk phone reach', (0, 0, 0), parent=office)
phone_reach = stick_arm(phone_arm, 'Clerk phone arm')
gavel_arm = grp('Judge gavel reach', (0, 0, 0), parent=court)
gavel_reach = stick_arm(gavel_arm, 'Gavel arm')
office_pen = grp('Ledger pencil', (0, 0, 0), parent=office)
rod(office_pen, 'Pencil body', (0, 0, 0), (0, .176, .032), .010, red_tile)
rod(office_pen, 'Lead', (0, -.01, -.002), (0, .013, .002), .006, black)
MOVING_OBJECTS += [phone_arm, gavel_arm, office_pen]


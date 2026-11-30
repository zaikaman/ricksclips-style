# Loaded after the shared Blender materials and geometry helpers.
from math import cos, radians, sin, tan


CARD_LONG_EDGE = 0.0889
CARD_SHORT_EDGE = 0.0635
CARD_THICKNESS = 0.00030
SHOE_CARD_TILT = radians(42)
SHOE_RAMP = radians(12)
SHOE_TONGUE_TOP = 0.008
SHOE_CHAMBER_DEPTH = 0.235
SHOE_INSIDE_WIDTH = 0.092


def playing_card(parent, name, face, suit, location=(0, 0, 0)):
    """Create a landscape card with its face on the local negative Z side."""
    card = grp(name, location, parent=parent)
    stock = matte('Warm paper card stock', '#f4ead4', .65)
    artwork = matte('Oxblood card back', '#883835', .59)
    border = matte('Card back linework', '#e4c797', .64)
    red = suit in ('♥', '♦')
    ink = matte('Red face ink' if red else 'Black face ink',
                '#952c33' if red else '#241d1c', .82)
    width, height = CARD_LONG_EDGE, CARD_SHORT_EDGE
    solid(card, 'Rounded paper', (0, 0, 0), (width, height, CARD_THICKNESS),
          stock, bevel=.00012)
    solid(card, 'Printed back', (0, 0, CARD_THICKNESS / 2 + .00001),
          (.082, .056, .00002), artwork, bevel=0)
    for side in (-1, 1):
        solid(card, 'Back horizontal rule', (0, side * .0258, .00018),
              (.077, .0006, .00002), border, bevel=0)
        solid(card, 'Back vertical rule', (side * .0382, 0, .00018),
              (.0006, .0522, .00002), border, bevel=0)
    font = 'C:/Windows/Fonts/arial.ttf'
    typography(card, 'Back diamond', '◆', (0, 0, .00019), .022, .024, border, font=font)
    for side in (-1, 1):
        typography(card, 'Corner rank', face,
                   (side * .033, side * .021, -.00016), .012, .015, ink,
                   font=font, turn=(0, radians(180), 0 if side == -1 else radians(180)))
    typography(card, 'Face suit', suit, (0, 0, -.00016), .029, .035, ink,
               font=font, turn=(0, radians(180), 0))
    return card


def manual_shoe(parent, location):
    """Build an open-top, long-edge dealing shoe. Its tongue points along +Z."""
    shoe = grp('Manual card shoe', location, parent=parent)
    shell = matte('Black phenolic shoe', '#261c1b', .31, 0, .18)
    rails = matte('Brushed bronze shoe trim', '#807152', .38, .53)
    paper = matte('Pale card edges', '#ecdec3', .73)
    inside = SHOE_INSIDE_WIDTH
    depth = SHOE_CHAMBER_DEPTH
    table_to_tip = SHOE_TONGUE_TOP
    ramp_toe = table_to_tip - .0010
    top_at_rear = ramp_toe + depth * tan(SHOE_RAMP)
    solid(shoe, 'Felt-supported chassis', (0, .003, -depth / 2),
          (inside + .016, .006, depth), shell, bevel=.001)
    solid(shoe, 'Flat dealing tongue', (0, table_to_tip / 2, .016),
          (inside, table_to_tip, .032), shell, bevel=.0012)
    axis_length = depth / cos(SHOE_RAMP)
    floor_thickness = .005
    solid(shoe, 'Inclined card support',
          (0, (ramp_toe + top_at_rear) / 2 - cos(SHOE_RAMP) * floor_thickness / 2,
           -depth / 2 - sin(SHOE_RAMP) * floor_thickness / 2),
          (inside, floor_thickness, axis_length), shell, bevel=0, turn=(SHOE_RAMP, 0, 0))
    solid(shoe, 'Rear wall', (0, .047, -depth - .003),
          (inside + .016, .094, .008), shell, bevel=.0015)
    for side in (-1, 1):
        x = side * (inside + .008) / 2
        solid(shoe, 'Reservoir side wall', (x, .046, -depth / 2),
              (.008, .092, depth), shell, bevel=.0016)
        solid(shoe, 'Trim on side wall', (x + side * .0042, .077, -depth / 2 - .011),
              (.0007, .0012, depth - .031), rails, bevel=.0002)

    front = grp('Sloped front mask', (0, table_to_tip, 0),
                (-SHOE_CARD_TILT, 0, 0), parent=shoe)
    for side in (-1, 1):
        # The center cutout leaves room to put a fingertip on the lead card.
        solid(front, 'Face guard', (side * .034, .0275, .004),
              (.024, .053, .005), shell, bevel=.001)
    solid(front, 'Face guard bridge', (0, .053, .004),
          (inside, .016, .005), shell, bevel=.001)

    # Convert the ramp slope to the mask's local axes. Each card's rear lower
    # corner rests on that ramp, and the separate lead card can slide out.
    local_slope = tan(SHOE_RAMP + SHOE_CARD_TILT)
    funnel_offset = (ramp_toe-table_to_tip) / (
        cos(SHOE_CARD_TILT)-sin(SHOE_CARD_TILT)*tan(SHOE_RAMP))
    stack_size = 184
    feed_clearance = .012
    for index in range(1, stack_size):
        solid(front, 'Supported card edge',
              (0, CARD_SHORT_EDGE / 2 + funnel_offset + ((index + .5) * CARD_THICKNESS + feed_clearance) * local_slope,
               -index * CARD_THICKNESS-feed_clearance),
              (CARD_LONG_EDGE, CARD_SHORT_EDGE, CARD_THICKNESS), paper, bevel=0)
    follower_depth = .019
    follower_z = -(stack_size - .5) * CARD_THICKNESS - feed_clearance - follower_depth / 2
    follower_base = funnel_offset-local_slope*follower_z
    solid(front, 'Weighted shoe follower', (0, follower_base + .024, follower_z),
          (.078, .032, follower_depth), shell, bevel=.002)
    solid(front, 'Follower pull tab', (0, follower_base + .046, follower_z),
          (.022, .012, .013), rails, bevel=.002)
    lead_y = CARD_SHORT_EDGE / 2 + CARD_THICKNESS / 2 * local_slope
    lead_card = playing_card(front, 'Lead card', '8', '♠', (0, lead_y, 0))
    return shoe, lead_card

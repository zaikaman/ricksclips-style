"""Generate original artwork for the cards seen in the macro shots."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ART = HERE / 'card-art'
SIZE = (600, 429)
FONT = Path('C:/Windows/Fonts/arialbd.ttf')
CREAM = '#f4ead4'
OXBLOOD = '#883835'
RULE = '#e4c797'


def centered(draw, center, text, size, fill):
    draw.text(center, text, font=ImageFont.truetype(str(FONT), size),
              fill=fill, anchor='mm')


def back():
    image = Image.new('RGB', SIZE, CREAM)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((20, 20, 579, 408), 16, fill=OXBLOOD)
    draw.rounded_rectangle((34, 34, 565, 394), 12, outline=RULE, width=5)
    draw.rounded_rectangle((46, 46, 553, 382), 10, outline=RULE, width=2)
    for x in range(70, 550, 24):
        for y in range(69, 370, 24):
            draw.polygon(((x, y-5), (x+5, y), (x, y+5), (x-5, y)), fill='#a85b55')
    centered(draw, (300, 214), '◆', 164, RULE)
    centered(draw, (300, 214), '◆', 90, OXBLOOD)
    image.save(ART / 'back.png')


def pip(image, center, suit, color, size, invert=False):
    stamp = Image.new('RGBA', (size * 2, size * 2))
    centered(ImageDraw.Draw(stamp), (size, size), suit, size, color)
    if invert:
        stamp = stamp.transpose(Image.Transpose.ROTATE_180)
    image.paste(stamp, (center[0]-size, center[1]-size), stamp)


def king_panel():
    # An original two-way court illustration in muted print colors.
    panel = Image.new('RGB', (244, 376), '#e7d3a9')
    upper = Image.new('RGB', (244, 188), '#e7d3a9')
    pen = ImageDraw.Draw(upper)
    outline, red, blue, gold, skin = '#302829', '#a74443', '#36545e', '#c99248', '#e8b683'
    pen.polygon([(0,188),(34,139),(100,119),(141,114),(209,138),(244,186)],
                fill=blue, outline=outline, width=5)
    pen.polygon([(28,187),(77,138),(107,123),(141,129),(179,187)],
                fill=red, outline=outline, width=5)
    pen.polygon([(19,188),(175,125),(201,141),(91,188)],
                fill=gold, outline=outline, width=4)
    pen.polygon([(80,64),(98,46),(153,48),(166,73),(159,113),
                 (140,139),(104,131),(83,107)], fill=skin, outline=outline, width=5)
    pen.polygon([(81,74),(72,26),(92,47),(104,22),(126,46),
                 (153,19),(164,44),(179,26),(172,70)],
                fill=gold, outline=outline, width=5)
    pen.line([(82,62),(174,57)],fill=red,width=6)
    pen.arc((89,75,121,96),185,339,fill=outline,width=3)
    pen.arc((130,73,159,94),197,343,fill=outline,width=3)
    pen.polygon([(91,103),(119,111),(145,99),(158,118),(142,137),
                 (118,149),(99,132)],fill=outline)
    pen.arc((105,107,143,127),14,170,fill=skin,width=4)
    pen.line([(188,174),(216,27)],fill=outline,width=12)
    pen.line([(188,173),(215,26)],fill='#c6bfab',width=6)
    pen.line([(177,148),(213,157)],fill=gold,width=9)
    panel.paste(upper,(0,0))
    panel.paste(upper.transpose(Image.Transpose.ROTATE_180),(0,188))
    ImageDraw.Draw(panel).rectangle((1,1,242,374),outline=outline,width=4)
    return panel


def face(rank, suit, name, red=False):
    width, height = SIZE[1], SIZE[0]
    image = Image.new('RGB', (width, height), CREAM)
    ink = '#9e3239' if red else '#242026'
    if rank == 'K':
        illustration = king_panel()
        image.paste(illustration, ((width-illustration.width)//2, (height-illustration.height)//2))
    else:
        rows = (.23,.50,.77) if rank == '8' else (.28,.72)
        positions = [(x,y) for x in (.29,.71) for y in rows]
        if rank == '8':
            positions.extend(((.5,.365),(.5,.635)))
        for x,y in positions:
            pip(image,(round(x*width),round(y*height)),suit,ink,102,invert=y>.5)
    corner = Image.new('RGBA', (80, 125))
    text = ImageDraw.Draw(corner)
    centered(text, (40, 30), rank, 64, ink)
    centered(text, (40, 88), suit, 62, ink)
    inset = 13
    image.paste(corner, (inset, inset), corner)
    flip = corner.transpose(Image.Transpose.ROTATE_180)
    image.paste(flip, (width-inset-corner.width,height-inset-corner.height), flip)
    # The mesh retains the shoe's long-edge feed and turns after clearing it.
    # Map portrait print to that mesh's UVs so the laid ranks read upright.
    image.transpose(Image.Transpose.TRANSVERSE).save(ART / f'{name}.png')


if __name__ == '__main__':
    ART.mkdir(exist_ok=True)
    back()
    for args in [('8', '♠', 'eight'), ('4', '♥', 'four', True), ('K', '♣', 'king')]:
        face(*args)


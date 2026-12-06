"""Generate high-detail Ricks-Clips-style illustrated PNG textures for all sets and props."""
import math
import random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent / "textures"
OUT.mkdir(parents=True, exist_ok=True)
RAW = Path(__file__).resolve().parents[1] / "Raw"
KIT_FONTS = Path(__file__).resolve().parents[3] / "tools" / "fonts"

INK = "#241916"


def load_font(size, style="lilita"):
    candidates = {
        "lilita": [KIT_FONTS / "LilitaOne.ttf", Path("C:/Windows/Fonts/impact.ttf"), Path("C:/Windows/Fonts/arialbd.ttf")],
        "impact": [Path("C:/Windows/Fonts/impact.ttf"), KIT_FONTS / "LilitaOne.ttf", Path("C:/Windows/Fonts/arialbd.ttf")],
        "bold": [Path("C:/Windows/Fonts/arialbd.ttf"), KIT_FONTS / "LilitaOne.ttf"],
        "reg": [Path("C:/Windows/Fonts/arial.ttf"), Path("C:/Windows/Fonts/arialbd.ttf")],
    }[style]
    for p in candidates:
        if p.is_file():
            return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()


def text_c(draw, xy, txt, font, fill, stroke_fill=None, stroke_width=0, anchor="mm"):
    draw.text(xy, txt, font=font, fill=fill, anchor=anchor,
              stroke_fill=stroke_fill, stroke_width=stroke_width)


def rect_ink(draw, box, fill, outline=INK, width=6, radius=0):
    if radius > 0:
        draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)
    else:
        draw.rectangle(box, fill=fill, outline=outline, width=width)


def star_pts(cx, cy, r_out, r_in, n=5):
    pts = []
    for i in range(2 * n):
        r = r_out if i % 2 == 0 else r_in
        a = -math.pi / 2 + i * math.pi / n
        pts.append((cx + math.cos(a) * r, cy + math.sin(a) * r))
    return pts


def draw_mini_character(draw, cx, cy, scale, shirt="#df3229", hair="#734523", smile=True, glasses=False, curly=False, hat_col=None):
    s = scale
    # body
    draw.rounded_rectangle([cx - 26 * s, cy + 16 * s, cx + 26 * s, cy + 72 * s],
                           radius=int(18 * s), fill=shirt, outline=INK, width=max(2, int(3 * s)))
    # head
    draw.ellipse([cx - 32 * s, cy - 36 * s, cx + 32 * s, cy + 26 * s],
                 fill="#fffcf7", outline=INK, width=max(2, int(3 * s)))
    if curly:
        for a_deg in range(190, 360, 28):
            a = math.radians(a_deg)
            px, py = cx + math.cos(a) * 29 * s, cy - 8 * s + math.sin(a) * 28 * s
            draw.ellipse([px - 10 * s, py - 10 * s, px + 10 * s, py + 10 * s], fill=hair, outline=INK, width=max(1, int(2 * s)))
    else:
        draw.chord([cx - 32 * s, cy - 38 * s, cx + 32 * s, cy + 12 * s], 180, 360, fill=hair, outline=INK, width=max(2, int(2.5 * s)))
    if hat_col:
        draw.rectangle([cx - 36 * s, cy - 26 * s, cx + 36 * s, cy - 18 * s], fill=hat_col, outline=INK, width=max(1, int(2 * s)))
    # eyes & mouth
    for sx in (-9, 9):
        draw.ellipse([cx + (sx - 3) * s, cy - 12 * s, cx + (sx + 3) * s, cy - 4 * s], fill=INK)
        if glasses:
            draw.rectangle([cx + (sx - 8) * s, cy - 15 * s, cx + (sx + 8) * s, cy - 1 * s], outline=INK, width=max(1, int(2 * s)))
    if smile:
        draw.arc([cx - 12 * s, cy - 4 * s, cx + 12 * s, cy + 14 * s], 10, 170, fill=INK, width=max(2, int(2.5 * s)))
    else:
        draw.line([cx - 9 * s, cy + 8 * s, cx + 9 * s, cy + 8 * s], fill=INK, width=max(2, int(2.5 * s)))


def save_tex(name, im):
    path = OUT / name
    im.save(path)
    return path


def build_all():
    created = []

    # 1. ticket_reel_big_cash.png (600x900)
    im = Image.new("RGB", (600, 900), "#f6d142")
    d = ImageDraw.Draw(im)
    rect_ink(d, [8, 8, 592, 892], "#f6d142", INK, 12, radius=24)
    rect_ink(d, [28, 28, 572, 872], "#2174c7", INK, 8, radius=16)
    # starburst stripes in header
    for i in range(12):
        a0 = i * math.pi / 6
        a1 = a0 + math.pi / 12
        pts = [(300, 260), (300 + 420 * math.cos(a0), 260 + 420 * math.sin(a0)),
               (300 + 420 * math.cos(a1), 260 + 420 * math.sin(a1))]
        d.polygon(pts, fill="#358de0")
    rect_ink(d, [28, 28, 572, 872], None, INK, 8, radius=16)
    rect_ink(d, [130, 42, 470, 90], "#e83b32", INK, 5, radius=10)
    text_c(d, (300, 66), "STATE LOTTERY", load_font(30, "bold"), "#ffffff", INK, 4)
    text_c(d, (300, 145), "REEL BIG", load_font(84, "lilita"), "#ffe138", INK, 9)
    text_c(d, (300, 228), "CASH", load_font(104, "lilita"), "#ffe138", INK, 10)
    # $20 price burst
    d.polygon(star_pts(498, 232, 62, 44, 10), fill="#e83b32", outline=INK, width=5)
    text_c(d, (498, 232), "$20", load_font(34, "lilita"), "#ffffff", INK, 4)
    # cartoon jumping marlin fish
    d.arc([80, 290, 520, 440], 190, 350, fill="#63d2ff", width=18)
    d.polygon([(140, 385), (275, 290), (415, 318), (475, 280), (445, 355), (370, 375), (235, 392)],
              fill="#174a8c", outline=INK, width=6)
    d.polygon([(275, 290), (320, 245), (360, 295)], fill="#2b8be0", outline=INK, width=5)
    d.ellipse([172, 344, 194, 366], fill="#ffffff", outline=INK, width=3)
    d.ellipse([178, 350, 188, 360], fill=INK)
    # red banner
    rect_ink(d, [44, 412, 556, 480], "#e83b32", INK, 6, radius=10)
    text_c(d, (300, 446), "WIN UP TO $1,000,000!", load_font(36, "lilita"), "#fff6a8", INK, 5)
    # scratch play area
    rect_ink(d, [46, 502, 554, 780], "#eef4fa", INK, 6, radius=14)
    for r in range(2):
        for c in range(3):
            x0, y0 = 68 + c * 158, 522 + r * 124
            rect_ink(d, [x0, y0, x0 + 144, y0 + 106], "#c5cdd8", INK, 4, radius=10)
            label = "$1M!" if (r == 0 and c == 1) else f"${(c+1)*10}"
            col = "#178a3d" if (r == 0 and c == 1) else "#4b5566"
            text_c(d, (x0 + 72, y0 + 53), label, load_font(34, "lilita"), col)
    # barcode footer
    rect_ink(d, [80, 800, 520, 856], "#ffffff", INK, 4, radius=6)
    rng = random.Random(7)
    bx = 100
    while bx < 500:
        bw = rng.choice([3, 6, 9, 4])
        d.rectangle([bx, 808, bx + bw, 848], fill=INK)
        bx += bw + rng.choice([3, 6])
    created.append(save_tex("ticket_reel_big_cash.png", im))

    # 2. sign_lottery.png (900x300)
    im = Image.new("RGB", (900, 300), "#784925")
    d = ImageDraw.Draw(im)
    rect_ink(d, [10, 10, 890, 290], "#784925", INK, 10, radius=14)
    rect_ink(d, [32, 32, 868, 268], "#f8eed2", INK, 7, radius=8)
    text_c(d, (450, 150), "LOTTERY", load_font(148, "impact"), "#d12a24", INK, 7)
    created.append(save_tex("sign_lottery.png", im))

    # 3. scratch_grid.png (900x700)
    im = Image.new("RGB", (900, 700), "#303642")
    d = ImageDraw.Draw(im)
    rect_ink(d, [8, 8, 892, 692], "#d8dfe8", INK, 10, radius=12)
    rect_ink(d, [28, 24, 872, 92], "#f2c138", INK, 6, radius=8)
    text_c(d, (450, 58), "SCRATCH & WIN", load_font(44, "lilita"), "#241916")
    cols = ["#2578d4", "#2aa85e", "#e8543e", "#d6429c", "#e89f24"]
    prices = ["$10", "$20", "$5", "$2", "$30"]
    for r in range(4):
        for c in range(5):
            x0, y0 = 38 + c * 168, 114 + r * 142
            col = cols[(c + r) % len(cols)]
            rect_ink(d, [x0, y0, x0 + 150, y0 + 126], col, INK, 5, radius=10)
            d.ellipse([x0 + 42, y0 + 22, x0 + 108, y0 + 78], fill="#ffe45e", outline=INK, width=3)
            rect_ink(d, [x0 + 30, y0 + 88, x0 + 120, y0 + 118], "#ffffff", INK, 3, radius=4)
            text_c(d, (x0 + 75, y0 + 103), prices[c], load_font(22, "bold"), INK)
    created.append(save_tex("scratch_grid.png", im))

    # 4. pegboard_lures.png (1000x800)
    im = Image.new("RGB", (1000, 800), "#cf9b5a")
    d = ImageDraw.Draw(im)
    rect_ink(d, [8, 8, 992, 792], "#d4a162", INK, 10, radius=10)
    for y in range(36, 770, 36):
        for x in range(36, 970, 36):
            d.ellipse([x - 4, y - 4, x + 4, y + 4], fill="#6b4423")
    lure_cols = ["#e5453b", "#f5cc38", "#2fa8b8", "#3cb85c", "#d9509a", "#f28424"]
    idx = 0
    for r in range(4):
        for c in range(6):
            x0, y0 = 54 + c * 154, 48 + r * 182
            rect_ink(d, [x0, y0, x0 + 122, y0 + 152], "#ffffff", INK, 4, radius=8)
            rect_ink(d, [x0, y0, x0 + 122, y0 + 34], lure_cols[(idx + 2) % len(lure_cols)], INK, 3, radius=6)
            lc = lure_cols[idx % len(lure_cols)]
            d.ellipse([x0 + 26, y0 + 68, x0 + 96, y0 + 108], fill=lc, outline=INK, width=4)
            d.polygon([(x0 + 92, y0 + 88), (x0 + 110, y0 + 72), (x0 + 110, y0 + 104)], fill=lc, outline=INK, width=3)
            d.ellipse([x0 + 36, y0 + 78, x0 + 48, y0 + 90], fill="#ffffff", outline=INK, width=2)
            idx += 1
    created.append(save_tex("pegboard_lures.png", im))

    # 5. sign_lures.png (700x240)
    im = Image.new("RGB", (700, 240), "#6e4322")
    d = ImageDraw.Draw(im)
    rect_ink(d, [8, 8, 692, 232], "#6e4322", INK, 10, radius=14)
    rect_ink(d, [24, 24, 676, 216], "#e8d29c", INK, 6, radius=8)
    d.ellipse([48, 60, 175, 130], fill="#459e4c", outline=INK, width=5)
    d.polygon([(165, 95), (205, 65), (205, 125)], fill="#459e4c", outline=INK, width=5)
    text_c(d, (430, 125), "LURES & TACKLE", load_font(56, "lilita"), "#2c5e2e", INK, 3)
    created.append(save_tex("sign_lures.png", im))

    # 6. sign_live_bait.png (1200x360)
    im = Image.new("RGB", (1200, 360), "#9e6836")
    d = ImageDraw.Draw(im)
    rect_ink(d, [10, 10, 1190, 350], "#a8703c", INK, 12, radius=14)
    for y in range(70, 320, 70):
        d.line([16, y, 1184, y], fill="#754922", width=4)
    text_c(d, (600, 125), "LIVE BAIT", load_font(124, "impact"), "#23522b", "#f4e6c2", 6)
    text_c(d, (600, 265), "ICE  •  LOTTO  •  TACKLE", load_font(56, "lilita"), "#f6e7bd", INK, 6)
    created.append(save_tex("sign_live_bait.png", im))

    # 7. mat_thank_you.png (600x400)
    im = Image.new("RGB", (600, 400), "#1c4aa6")
    d = ImageDraw.Draw(im)
    rect_ink(d, [10, 10, 590, 390], "#1c4aa6", INK, 10, radius=18)
    rect_ink(d, [28, 28, 572, 372], None, "#f5cc38", 6, radius=12)
    text_c(d, (300, 200), "THANK YOU", load_font(82, "lilita"), "#f5cc38", INK, 5)
    created.append(save_tex("mat_thank_you.png", im))

    # 8. poster_emp_kyle.png (400x500)
    im = Image.new("RGB", (400, 500), "#f5cc38")
    d = ImageDraw.Draw(im)
    rect_ink(d, [8, 8, 392, 492], "#f5cc38", INK, 10, radius=10)
    rect_ink(d, [28, 28, 372, 390], "#cfe8fa", INK, 6, radius=6)
    draw_mini_character(d, 200, 220, 3.0, shirt="#df3229", hair="#734523", smile=True)
    text_c(d, (200, 442), "EMP. OF THE MONTH", load_font(30, "lilita"), INK)
    created.append(save_tex("poster_emp_kyle.png", im))

    # 9. sticker_we_card.png (300x300)
    im = Image.new("RGB", (300, 300), "#ffffff")
    d = ImageDraw.Draw(im)
    rect_ink(d, [10, 10, 290, 290], "#ffffff", INK, 8, radius=16)
    rect_ink(d, [24, 24, 276, 100], "#d92e28", INK, 4, radius=8)
    text_c(d, (150, 62), "WE CARD", load_font(44, "lilita"), "#ffffff")
    text_c(d, (150, 168), "WINNERS", load_font(44, "lilita"), "#d92e28")
    text_c(d, (150, 226), "PAID HERE!", load_font(36, "lilita"), INK)
    created.append(save_tex("sticker_we_card.png", im))

    # 10. screen_ready.png (640x320)
    im = Image.new("RGB", (640, 320), "#0c2419")
    d = ImageDraw.Draw(im)
    rect_ink(d, [6, 6, 634, 314], "#0c2419", "#184d35", 8, radius=12)
    text_c(d, (320, 160), "READY", load_font(120, "bold"), "#4fffa8")
    created.append(save_tex("screen_ready.png", im))

    # 11. screen_million.png (640x320)
    im = Image.new("RGB", (640, 320), "#0a291a")
    d = ImageDraw.Draw(im)
    rect_ink(d, [6, 6, 634, 314], "#0f3824", "#44ff9c", 10, radius=12)
    text_c(d, (320, 118), "$1,000,000", load_font(104, "bold"), "#63ffb4")
    text_c(d, (320, 242), "★ JACKPOT ★", load_font(54, "lilita"), "#ffe44d")
    created.append(save_tex("screen_million.png", im))

    # 12. driver_license_kyle.png (640x400)
    im = Image.new("RGB", (640, 400), "#f4f2eb")
    d = ImageDraw.Draw(im)
    rect_ink(d, [8, 8, 632, 392], "#f4f2eb", INK, 8, radius=18)
    rect_ink(d, [8, 8, 632, 86], "#2b6cc4", INK, 8, radius=14)
    text_c(d, (320, 47), "DRIVER LICENSE", load_font(42, "lilita"), "#ffffff", INK, 4)
    rect_ink(d, [36, 112, 224, 354], "#cbe3f5", INK, 5, radius=8)
    draw_mini_character(d, 130, 226, 2.2, shirt="#df3229", hair="#734523", smile=True)
    text_c(d, (265, 145), "KYLE", load_font(62, "lilita"), INK, anchor="lm")
    text_c(d, (265, 212), "DOB: 04/12/1998", load_font(28, "bold"), "#4a5260", anchor="lm")
    text_c(d, (265, 258), "LAKE RD  •  CLASS D", load_font(24, "bold"), "#4a5260", anchor="lm")
    d.polygon(star_pts(555, 175, 34, 15, 5), fill="#f2c138", outline=INK, width=4)
    for bx in range(265, 580, 14):
        d.rectangle([bx, 305, bx + 7, 352], fill=INK)
    created.append(save_tex("driver_license_kyle.png", im))

    # 13. floor_checker.png (512x512)
    im = Image.new("RGB", (512, 512), "#d9dad4")
    d = ImageDraw.Draw(im)
    for r in range(4):
        for c in range(4):
            col = "#dedfd9" if (r + c) % 2 == 0 else "#494d54"
            d.rectangle([c * 128, r * 128, (c + 1) * 128, (r + 1) * 128], fill=col, outline="#2b2e33", width=3)
    created.append(save_tex("floor_checker.png", im))

    # 14. wall_beadboard.png (512x512)
    im = Image.new("RGB", (512, 512), "#74a656")
    d = ImageDraw.Draw(im)
    for x in range(0, 512, 32):
        d.line([x, 0, x, 512], fill="#538039", width=4)
        d.line([x + 4, 0, x + 4, 512], fill="#89bd68", width=2)
    created.append(save_tex("wall_beadboard.png", im))

    # 15. counter_formica.png (512x512)
    im = Image.new("RGB", (512, 512), "#b8bcc2")
    d = ImageDraw.Draw(im)
    rng = random.Random(42)
    for _ in range(320):
        x, y = rng.randint(0, 500), rng.randint(0, 500)
        col = rng.choice(["#d5d9df", "#8a9099", "#9aa0a8"])
        d.arc([x, y, x + 16, y + 10], 10, 160, fill=col, width=2)
    created.append(save_tex("counter_formica.png", im))

    # 16. window_dusk.png (1024x768)
    im = Image.new("RGB", (1024, 768), "#7aa2d4")
    d = ImageDraw.Draw(im)
    for y in range(768):
        t = y / 768
        if t < 0.45:
            u = t / 0.45
            col = (int(84 + 130 * u), int(118 + 60 * u), int(196 - 10 * u))
        elif t < 0.72:
            u = (t - 0.45) / 0.27
            col = (int(214 + 35 * u), int(178 - 30 * u), int(186 - 60 * u))
        else:
            col = (68, 76, 122)
        d.line([0, y, 1024, y], fill=col)
    # distant hills & pines
    d.polygon([(0, 560), (240, 490), (520, 530), (820, 480), (1024, 530), (1024, 768), (0, 768)], fill="#525a8f")
    for px in range(20, 1020, 48):
        h = 90 + (px * 17) % 70
        d.polygon([(px, 540 - h), (px - 22, 575), (px + 22, 575)], fill="#313966")
    d.rectangle([0, 575, 1024, 768], fill="#38405c")
    created.append(save_tex("window_dusk.png", im))

    # 17. banner_finders_keepers.png (900x220)
    im = Image.new("RGB", (900, 220), "#1f3e6e")
    d = ImageDraw.Draw(im)
    rect_ink(d, [6, 6, 894, 214], "#1f3e6e", INK, 8, radius=12)
    rect_ink(d, [20, 20, 880, 200], "#f2ede2", INK, 5, radius=8)
    text_c(d, (450, 110), "FINDERS KEEPERS", load_font(86, "lilita"), "#f2ba2c", INK, 7)
    created.append(save_tex("banner_finders_keepers.png", im))

    # 18. poster_soon.png (400x300)
    im = Image.new("RGB", (400, 300), "#fffaf0")
    d = ImageDraw.Draw(im)
    rect_ink(d, [12, 18, 388, 282], "#fff9ec", INK, 6, radius=6)
    text_c(d, (200, 100), "$$$", load_font(88, "lilita"), "#248f48", INK, 5)
    text_c(d, (200, 210), "SOON!", load_font(76, "lilita"), "#e03a2f", INK, 5)
    created.append(save_tex("poster_soon.png", im))

    # 19. pizza_box.png (512x512)
    im = Image.new("RGB", (512, 512), "#f4ede0")
    d = ImageDraw.Draw(im)
    rect_ink(d, [10, 10, 502, 502], "#f4ede0", INK, 10, radius=12)
    rect_ink(d, [36, 36, 476, 476], "#e03a2f", INK, 6, radius=8)
    d.ellipse([96, 96, 416, 416], fill="#fff6e0", outline=INK, width=6)
    text_c(d, (256, 218), "HOT", load_font(78, "lilita"), "#e03a2f", INK, 5)
    text_c(d, (256, 300), "PIZZA", load_font(78, "lilita"), "#248f48", INK, 5)
    created.append(save_tex("pizza_box.png", im))

    # 20. plate_lucky7.png (512x256)
    im = Image.new("RGB", (512, 256), "#f7f5ee")
    d = ImageDraw.Draw(im)
    rect_ink(d, [8, 8, 504, 248], "#f7f5ee", INK, 8, radius=18)
    rect_ink(d, [20, 20, 492, 68], "#2b6cc4", INK, 4, radius=8)
    text_c(d, (256, 44), "STATE PLATE", load_font(26, "bold"), "#ffffff")
    text_c(d, (256, 156), "LUCKY 7", load_font(96, "impact"), "#1f3254")
    created.append(save_tex("plate_lucky7.png", im))

    # 21. sign_prize_claims.png (1200x380)
    im = Image.new("RGBA", (1200, 380), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    text_c(d, (600, 82), "STATE LOTTERY", load_font(72, "lilita"), "#ffe14d", INK, 9)
    text_c(d, (600, 245), "PRIZE CLAIMS", load_font(164, "lilita"), "#ffd028", INK, 14)
    for sx in (75, 1125):
        d.polygon(star_pts(sx, 245, 48, 20, 5), fill="#ffd028", outline=INK, width=6)
    created.append(save_tex("sign_prize_claims.png", im))

    # 22. board_emp_month.png (800x800)
    im = Image.new("RGB", (800, 800), "#c9965d")
    d = ImageDraw.Draw(im)
    rect_ink(d, [10, 10, 790, 790], "#c9965d", INK, 12, radius=12)
    rect_ink(d, [30, 30, 770, 770], "#b8844c", INK, 6, radius=6)
    text_c(d, (400, 72), "EMPLOYEE OF THE MONTH", load_font(44, "lilita"), "#ffffff", INK, 5)
    for r in range(3):
        for c in range(4):
            x0, y0 = 62 + c * 176, 118 + r * 206
            rect_ink(d, [x0, y0, x0 + 148, y0 + 184], "#fffaf0", INK, 5, radius=6)
            rect_ink(d, [x0 + 12, y0 + 12, x0 + 136, y0 + 150], "#bfe7ea", INK, 3)
            draw_mini_character(d, x0 + 74, y0 + 82, 1.35, shirt="#228e96", hair="#9e5225", smile=True, glasses=True, curly=True)
            d.ellipse([x0 + 66, y0 - 8, x0 + 82, y0 + 8], fill="#e83b32", outline=INK, width=2)
    created.append(save_tex("board_emp_month.png", im))

    # 23. sign_place_ticket.png (700x180)
    im = Image.new("RGB", (700, 180), "#e0332b")
    d = ImageDraw.Draw(im)
    rect_ink(d, [8, 8, 692, 172], "#e0332b", INK, 8, radius=14)
    text_c(d, (320, 90), "PLACE TICKET HERE", load_font(54, "lilita"), "#ffffff", INK, 4)
    d.polygon([(590, 52), (656, 90), (590, 128)], fill="#ffffff", outline=INK, width=4)
    created.append(save_tex("sign_place_ticket.png", im))

    # 24. form_prize_claim.png (600x800)
    im = Image.new("RGB", (600, 800), "#faf8f2")
    d = ImageDraw.Draw(im)
    rect_ink(d, [8, 8, 592, 792], "#faf8f2", INK, 8, radius=8)
    rect_ink(d, [8, 8, 592, 100], "#243b6b", INK, 8, radius=6)
    text_c(d, (300, 54), "PRIZE CLAIM FORM", load_font(44, "lilita"), "#ffffff")
    for y in range(165, 620, 62):
        d.line([48, y, 552, y], fill="#9ca4b0", width=4)
    rect_ink(d, [48, 650, 320, 745], "#eef2f7", INK, 4, radius=4)
    text_c(d, (184, 672), "SIGNATURE", load_font(20, "bold"), "#606875")
    created.append(save_tex("form_prize_claim.png", im))

    # 25. label_security.png (480x240)
    im = Image.new("RGB", (480, 240), "#d0d4dc")
    d = ImageDraw.Draw(im)
    rect_ink(d, [6, 6, 474, 234], "#e8ecf2", INK, 8, radius=10)
    rect_ink(d, [28, 22, 452, 122], "#ffffff", INK, 5, radius=6)
    text_c(d, (240, 72), "SECURITY", load_font(62, "lilita"), "#d92e28", INK, 3)
    # hazard stripes
    for sx in range(-80, 520, 48):
        d.polygon([(sx, 224), (sx + 24, 224), (sx + 56, 138), (sx + 32, 138)], fill="#f2c138")
    rect_ink(d, [28, 138, 452, 220], None, INK, 5)
    created.append(save_tex("label_security.png", im))

    # 26. sticky_smile.png (256x256)
    im = Image.new("RGB", (256, 256), "#ffe347")
    d = ImageDraw.Draw(im)
    rect_ink(d, [6, 6, 250, 250], "#ffe347", INK, 6, radius=4)
    text_c(d, (128, 108), "SMILE :)", load_font(44, "lilita"), INK)
    created.append(save_tex("sticky_smile.png", im))

    # 27. sign_our_winners.png (1200x260)
    im = Image.new("RGBA", (1200, 260), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    text_c(d, (600, 130), "OUR WINNERS", load_font(128, "lilita"), "#1d356e", "#ffffff", 6)
    for sx, sy, r in [(120, 130, 38), (1080, 130, 38), (60, 60, 20), (1140, 200, 20)]:
        d.polygon(star_pts(sx, sy, r, r * 0.45, 5), fill="#ffe45e", outline=INK, width=5)
    created.append(save_tex("sign_our_winners.png", im))

    # 28. 5 winner portraits
    winners = [
        ("winner_mavis.png", "$500", "MAVIS", "#8e6ec9", "#d9d4e0", True),
        ("winner_dwayne.png", "$25,000", "DWAYNE", "#e04c38", "#6e4427", False),
        ("winner_trish.png", "$5,000", "TRISH", "#7848b8", "#3a281d", False),
        ("winner_ray.png", "$10,000", "RAY", "#3ca856", "#875a36", False),
        ("winner_bev.png", "$50,000", "BEV", "#e65392", "#f2c14e", True),
    ]
    for fname, amt, wname, shirt, hair, curly in winners:
        im = Image.new("RGB", (360, 460), "#fffaf0")
        d = ImageDraw.Draw(im)
        rect_ink(d, [6, 6, 354, 454], "#fffaf0", INK, 8, radius=6)
        rect_ink(d, [22, 22, 338, 386], "#aee3f5", INK, 5)
        draw_mini_character(d, 180, 222, 2.0, shirt=shirt, hair=hair, smile=True, curly=curly)
        # oversized check held above
        rect_ink(d, [50, 56, 310, 140], "#ffffff", INK, 5, radius=6)
        text_c(d, (180, 98), amt, load_font(44, "lilita"), "#1b7838")
        text_c(d, (180, 422), wname, load_font(34, "lilita"), INK)
        created.append(save_tex(fname, im))

    # 29. sign_staff_only.png (400x180)
    im = Image.new("RGB", (400, 180), "#243b6b")
    d = ImageDraw.Draw(im)
    rect_ink(d, [8, 8, 392, 172], "#243b6b", INK, 8, radius=10)
    text_c(d, (200, 90), "STAFF ONLY", load_font(54, "lilita"), "#ffffff")
    created.append(save_tex("sign_staff_only.png", im))

    # 30. floor_terrazzo.png (512x512)
    im = Image.new("RGB", (512, 512), "#f2efe6")
    d = ImageDraw.Draw(im)
    for g in range(0, 512, 128):
        d.line([g, 0, g, 512], fill="#c7c2b6", width=4)
        d.line([0, g, 512, g], fill="#c7c2b6", width=4)
    rng = random.Random(99)
    chips = ["#2ba89c", "#e8634f", "#f2c138", "#6c7682", "#3e7cd4"]
    for _ in range(280):
        x, y, sz = rng.randint(6, 502), rng.randint(6, 502), rng.randint(4, 11)
        d.polygon([(x, y), (x + sz, y + 3), (x + sz // 2, y + sz)], fill=rng.choice(chips))
    created.append(save_tex("floor_terrazzo.png", im))

    # 31. star_rug.png (512x512)
    im = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([14, 14, 498, 498], fill="#24949c", outline=INK, width=10)
    d.ellipse([36, 36, 476, 476], outline="#f5cc38", width=8)
    d.polygon(star_pts(256, 256, 175, 76, 5), fill="#ffe047", outline=INK, width=8)
    created.append(save_tex("star_rug.png", im))

    # 32. cork_board.png (512x512)
    im = Image.new("RGB", (512, 512), "#b88652")
    d = ImageDraw.Draw(im)
    rng = random.Random(21)
    for _ in range(900):
        x, y = rng.randint(0, 506), rng.randint(0, 506)
        c = rng.choice(["#9e6c3d", "#c99a67", "#8c5c30"])
        d.rectangle([x, y, x + rng.randint(3, 8), y + rng.randint(2, 6)], fill=c)
    created.append(save_tex("cork_board.png", im))

    # 33. polaroid_kyle.png (600x720)
    im = Image.new("RGB", (600, 720), "#faf8f2")
    d = ImageDraw.Draw(im)
    rect_ink(d, [8, 8, 592, 712], "#faf8f2", INK, 8, radius=8)
    rect_ink(d, [38, 42, 562, 560], "#f2c629", INK, 6)
    # miniature waiting room scene inside polaroid
    d.rectangle([38, 420, 562, 560], fill="#f0eee6")
    d.rectangle([205, 110, 355, 420], fill="#e8f3ff", outline=INK, width=4)
    text_c(d, (300, 82), "OUR WINNERS", load_font(38, "lilita"), "#1d356e")
    draw_mini_character(d, 230, 315, 1.55, shirt="#2d446e", hair="#6b4428", smile=False)
    draw_mini_character(d, 130, 340, 1.4, shirt="#223354", hair="#233354", smile=False, hat_col="#233354")
    draw_mini_character(d, 470, 340, 1.4, shirt="#223354", hair="#233354", smile=False, hat_col="#233354")
    draw_mini_character(d, 355, 385, 1.65, shirt="#7c5127", hair="#734523", smile=False)
    d.ellipse([284, 18, 316, 50], fill="#e0332b", outline=INK, width=4)
    text_c(d, (300, 640), "KYLE • LAKE RD", load_font(54, "lilita"), "#1d356e")
    created.append(save_tex("polaroid_kyle.png", im))

    # 34. polaroid_clerks_col.png (480x2400)
    im = Image.new("RGBA", (480, 2400), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    clerks = [
        ("DALE - AGAIN!", "#df3229", "#5c3b22"), ("KAY - RT 56", "#df3229", "#a85228"),
        ("KEV - I-80", "#e55b2b", "#3a2a22"), ("MIKE - EXIT 4", "#df3229", "#734523"),
        ("TOM - HWY 9", "#248f48", "#8f6b42"), ("CARL - 2ND WIN", "#df3229", "#4a3322"),
        ("BOB - GAS #4", "#2a75c4", "#6b4428"), ("LOU - RT 12", "#df3229", "#241e1c"),
        ("ED - NIGHT SHIFT", "#df3229", "#9c703e"), ("SAL - MINI MART", "#e59624", "#4f3220"),
    ]
    for idx, (lbl, shirt, hair) in enumerate(clerks):
        y0 = idx * 240 + 8
        rect_ink(d, [40, y0, 440, y0 + 224], "#faf8f2", INK, 6, radius=6)
        rect_ink(d, [58, y0 + 16, 422, y0 + 166], "#bfe2fa", INK, 4)
        draw_mini_character(d, 165, y0 + 92, 1.25, shirt=shirt, hair=hair, smile=True)
        rect_ink(d, [245, y0 + 52, 405, y0 + 132], "#ffffff", INK, 4, radius=4)
        text_c(d, (325, y0 + 92), "$1,000,000", load_font(22, "lilita"), "#178a3d")
        text_c(d, (240, y0 + 196), lbl, load_font(30, "lilita"), "#241916")
        d.ellipse([228, y0 - 4, 252, y0 + 20], fill="#e0332b", outline=INK, width=3)
    created.append(save_tex("polaroid_clerks_col.png", im))

    # 35. polaroid_gary.png (480x580)
    im = Image.new("RGB", (480, 580), "#faf8f2")
    d = ImageDraw.Draw(im)
    rect_ink(d, [8, 8, 472, 572], "#faf8f2", INK, 8, radius=6)
    rect_ink(d, [32, 36, 448, 446], "#d9e8f5", INK, 5)
    draw_mini_character(d, 240, 260, 2.5, shirt="#4d79a8", hair="#6b4428", smile=True)
    text_c(d, (240, 512), "GARY, R.", load_font(54, "lilita"), "#241916")
    d.ellipse([224, 14, 256, 46], fill="#2a75c4", outline=INK, width=4)
    created.append(save_tex("polaroid_gary.png", im))

    # 36. label_clerks.png & label_everyone_else.png
    im = Image.new("RGB", (500, 160), "#fff9e8")
    d = ImageDraw.Draw(im)
    rect_ink(d, [6, 6, 494, 154], "#fff9e8", INK, 8, radius=6)
    text_c(d, (250, 80), "CLERKS", load_font(92, "lilita"), "#d92e28", INK, 5)
    created.append(save_tex("label_clerks.png", im))

    im = Image.new("RGB", (760, 160), "#fff9e8")
    d = ImageDraw.Draw(im)
    rect_ink(d, [6, 6, 754, 154], "#fff9e8", INK, 8, radius=6)
    text_c(d, (380, 80), "EVERYONE ELSE", load_font(82, "lilita"), "#1d356e", INK, 5)
    created.append(save_tex("label_everyone_else.png", im))

    # 37. sticker_gone_fishin.png (500x180)
    im = Image.new("RGBA", (500, 180), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 10, 490, 170], radius=76, fill="#e0332b", outline="#ffffff", width=8)
    d.rounded_rectangle([18, 18, 482, 162], radius=70, outline=INK, width=5)
    text_c(d, (250, 90), "GONE FISHIN'", load_font(56, "lilita"), "#ffffff", INK, 4)
    created.append(save_tex("sticker_gone_fishin.png", im))

    # 38. sign_bait_gas.png (1000x280)
    im = Image.new("RGB", (1000, 280), "#243b6b")
    d = ImageDraw.Draw(im)
    rect_ink(d, [10, 10, 990, 270], "#243b6b", INK, 10, radius=16)
    rect_ink(d, [28, 28, 972, 252], "#f4ecd6", INK, 6, radius=10)
    text_c(d, (500, 140), "BAIT  •  GAS", load_font(124, "impact"), "#1f3254")
    created.append(save_tex("sign_bait_gas.png", im))

    # Assemble labeled contact sheet of all textures
    cols, cell_w, cell_h = 6, 280, 280
    rows = math.ceil(len(created) / cols)
    sheet = Image.new("RGB", (cols * cell_w, rows * cell_h), (28, 30, 36))
    sd = ImageDraw.Draw(sheet)
    lbl_font = load_font(18, "bold")
    for idx, p in enumerate(created):
        r, c = divmod(idx, cols)
        x0, y0 = c * cell_w, r * cell_h
        tile = Image.open(p).convert("RGBA")
        bg = Image.new("RGBA", (cell_w - 16, cell_h - 44), (54, 58, 66, 255))
        tile.thumbnail((cell_w - 24, cell_h - 52), Image.Resampling.LANCZOS)
        bg.paste(tile, ((bg.width - tile.width) // 2, (bg.height - tile.height) // 2), tile)
        sheet.paste(bg.convert("RGB"), (x0 + 8, y0 + 8))
        sd.text((x0 + 10, y0 + cell_h - 28), p.stem[:26], font=lbl_font, fill=(245, 225, 110))
    sheet_path = RAW / "textures_sheet.jpg"
    sheet.save(sheet_path, quality=90)
    print(f"Generated {len(created)} textures in {OUT} and contact sheet {sheet_path}")


if __name__ == "__main__":
    build_all()

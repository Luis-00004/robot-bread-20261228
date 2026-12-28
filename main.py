#!/usr/bin/env python3
"""It Rose Too Well - a tiny flour-dusted kitchen robot lifted off the floor
by its own hilariously lopsided, over-risen sourdough loaf.
Deterministic, stdlib + Pillow only. Writes a 1024x1024 PNG."""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter

S = 2                      # supersample factor
W = H = 1024 * S


def sc(v):
    return int(round(v * S))


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def pts(seq):
    return [(sc(x), sc(y)) for x, y in seq]


# palette
WALL_TOP = (255, 238, 205)
WALL_BOT = (250, 205, 150)
FLOOR = (176, 112, 66)
FLOOR_D = (146, 88, 50)
CRUST = (214, 132, 52)
CRUST_D = (172, 92, 34)
CRUST_L = (240, 178, 96)
CRUMB = (252, 230, 184)
FLOUR = (255, 252, 244)
METAL = (64, 160, 168)
METAL_D = (38, 112, 122)
METAL_L = (140, 214, 218)
CREAM = (255, 246, 226)
DARK = (52, 38, 30)
ROPE = (120, 84, 52)
RED = (214, 74, 60)


def gradient(img, top, bottom, y0=0, y1=1024):
    d = ImageDraw.Draw(img)
    for y in range(y0, y1):
        t = (y - y0) / max(1, (y1 - y0 - 1))
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.line([(0, sc(y)), (W, sc(y))], fill=c, width=S)


def kitchen(img):
    d = ImageDraw.Draw(img, "RGBA")
    gradient(img, WALL_TOP, WALL_BOT, 0, 880)
    d = ImageDraw.Draw(img, "RGBA")
    # wall tiles hint
    for x in range(0, 1025, 128):
        d.line(pts([(x, 0), (x, 880)]), fill=(255, 255, 255, 46), width=sc(3))
    for y in range(0, 881, 128):
        d.line(pts([(0, y), (1024, y)]), fill=(255, 255, 255, 46), width=sc(3))
    # floor (low in frame: the robot dangles well above it)
    d.rectangle(box(0, 880, 1024, 1024), fill=FLOOR)
    for i, y in enumerate(range(880, 1025, 48)):
        d.line(pts([(0, y), (1024, y)]), fill=FLOOR_D, width=sc(4))
    for x in range(-200, 1300, 180):
        d.line(pts([(x, 880), (x - 80, 1024)]), fill=(160, 100, 58), width=sc(4))
    d.rectangle(box(0, 872, 1024, 886), fill=(140, 84, 48))
    # window top-left with morning light
    d.rounded_rectangle(box(56, 56, 300, 330), radius=sc(22), fill=(196, 228, 240),
                        outline=(150, 96, 56), width=sc(14))
    d.ellipse(box(196, 86, 272, 162), fill=(255, 214, 92))
    d.line(pts([(178, 56), (178, 330)]), fill=(150, 96, 56), width=sc(10))
    d.line(pts([(56, 196), (300, 196)]), fill=(150, 96, 56), width=sc(10))
    d.polygon(pts([(80, 330), (300, 330), (560, 880), (240, 880)]),
              fill=(255, 226, 150, 52))
    # shelf top-right with jars
    d.rounded_rectangle(box(730, 150, 982, 172), radius=sc(8), fill=(150, 96, 56))
    for i, (jx, jc) in enumerate([(752, (226, 120, 80)), (822, (120, 180, 120)),
                                  (892, (240, 200, 90))]):
        d.rounded_rectangle(box(jx, 92, jx + 56, 150), radius=sc(10), fill=jc,
                            outline=DARK, width=sc(3))
        d.rectangle(box(jx + 8, 80, jx + 48, 94), fill=(150, 96, 56))
    # oven bottom-right
    d.rounded_rectangle(box(792, 692, 990, 880), radius=sc(16), fill=(96, 100, 112),
                        outline=DARK, width=sc(5))
    d.rounded_rectangle(box(820, 736, 962, 852), radius=sc(12), fill=(56, 44, 44),
                        outline=(200, 205, 215), width=sc(6))
    d.ellipse(box(852, 770, 930, 824), fill=(255, 150, 60, 200))
    for i in range(3):
        d.ellipse(box(828 + i * 52, 704, 856 + i * 52, 732), fill=(200, 205, 215),
                  outline=DARK, width=sc(3))
    # little table bottom-left with flour sack + bowl
    d.rounded_rectangle(box(48, 764, 300, 792), radius=sc(8), fill=(150, 96, 56))
    for lx in (70, 262):
        d.rectangle(box(lx, 792, lx + 18, 880), fill=(126, 78, 44))
    d.polygon(pts([(84, 764), (96, 676), (176, 676), (190, 764)]), fill=(238, 222, 190),
              outline=DARK, width=sc(4))
    d.ellipse(box(96, 660, 178, 696), fill=FLOUR, outline=DARK, width=sc(3))
    d.polygon(pts([(204, 764), (216, 720), (292, 720), (300, 764)]), fill=RED,
              outline=DARK, width=sc(4))
    d.ellipse(box(216, 708, 292, 732), fill=FLOUR)


def loaf_layer():
    """Giant lopsided sourdough, drawn tilted on its own layer."""
    lw, lh = sc(820), sc(520)
    layer = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    # round boule body + over-risen bump high on the right (the lopsided part)
    d.ellipse(box(40, 90, 640, 500), fill=CRUST, outline=CRUST_D, width=sc(8))
    d.ellipse(box(380, 20, 790, 400), fill=CRUST, outline=CRUST_D, width=sc(8))
    d.ellipse(box(420, 48, 750, 330), fill=CRUST_L)
    d.ellipse(box(100, 130, 540, 420), fill=(228, 152, 70))
    # toasted bottom band
    d.chord(box(40, 90, 640, 500), start=18, end=162, fill=(196, 110, 44))
    d.chord(box(380, 20, 790, 400), start=10, end=150, fill=(196, 110, 44))
    # scoring: tapered leaf-shaped slashes of pale opened crumb
    for (cx, cy, ln, wd, ang) in [(300, 230, 320, 44, -16), (560, 170, 250, 38, -22),
                                  (400, 330, 230, 34, -10)]:
        a = math.radians(ang)
        ux, uy = math.cos(a), math.sin(a)
        vx, vy = -uy, ux
        leaf = []
        for i in range(21):
            t = i / 20
            off = math.sin(t * math.pi) * wd / 2
            leaf.append((cx + (t - 0.5) * ln * ux + off * vx,
                         cy + (t - 0.5) * ln * uy + off * vy))
        for i in range(20, -1, -1):
            t = i / 20
            off = math.sin(t * math.pi) * wd / 2
            leaf.append((cx + (t - 0.5) * ln * ux - off * vx,
                         cy + (t - 0.5) * ln * uy - off * vy))
        d.polygon(pts(leaf), fill=CRUMB, outline=CRUST_D)
    # flour dusting: soft, sparse, mostly near the top
    rng = random.Random(7)
    for _ in range(30):
        cx = rng.uniform(110, 730)
        cy = rng.uniform(60, 320)
        r = rng.uniform(10, 30)
        d.ellipse(box(cx - r, cy - r * 0.5, cx + r, cy + r * 0.5),
                  fill=(255, 252, 244, rng.randint(45, 110)))
    # a few blisters / seeds
    for _ in range(26):
        cx = rng.uniform(110, 770)
        cy = rng.uniform(100, 440)
        r = rng.uniform(3, 7)
        d.ellipse(box(cx - r, cy - r, cx + r, cy + r), fill=(150, 84, 36, 200))
    return layer.rotate(11, resample=Image.BICUBIC, expand=True)


def robot(img):
    """Tiny earnest robot hanging from the tray, feet off the floor."""
    d = ImageDraw.Draw(img, "RGBA")
    cx = 512
    # dangling legs (hanging down, kicking, feet clear of the floor at y=880)
    for side, kick in [(-1, -20), (1, 26)]:
        hip = (cx + side * 54, 788)
        knee = (cx + side * 84, 814)
        foot = (knee[0] + kick, 842 if side < 0 else 830)
        d.line(pts([hip, knee, foot]), fill=METAL_D, width=sc(30), joint="curve")
        d.ellipse(box(foot[0] - 36, foot[1] - 13, foot[0] + 38, foot[1] + 17),
                  fill=RED, outline=DARK, width=sc(4))
    # body
    d.rounded_rectangle(box(cx - 108, 676, cx + 108, 806), radius=sc(46),
                        fill=METAL, outline=METAL_D, width=sc(7))
    d.rounded_rectangle(box(cx - 66, 716, cx + 66, 792), radius=sc(24), fill=CREAM,
                        outline=METAL_D, width=sc(5))
    d.ellipse(box(cx - 20, 730, cx + 20, 770), fill=(255, 196, 64), outline=DARK,
              width=sc(4))  # proud glowing chest light
    for i, bc in enumerate([RED, (120, 200, 120), (90, 150, 230)]):
        bx = cx - 44 + i * 44
        d.ellipse(box(bx - 11, 778, bx + 11, 800), fill=bc, outline=DARK, width=sc(3))
    # arms reaching UP gripping the tray ropes
    for side in (-1, 1):
        shoulder = (cx + side * 100, 700)
        elbow = (cx + side * 178, 592)
        hand = (cx + side * 198, 468)
        d.line(pts([shoulder, elbow, hand]), fill=METAL_D, width=sc(32), joint="curve")
        d.ellipse(box(hand[0] - 30, hand[1] - 30, hand[0] + 30, hand[1] + 30),
                  fill=METAL_L, outline=METAL_D, width=sc(6))
        for f in range(3):  # fingers wrapped on the rope
            fy = hand[1] - 20 + f * 18
            d.line(pts([(hand[0] - side * 6, fy), (hand[0] + side * 26, fy - 6)]),
                   fill=METAL_D, width=sc(9))
    # head
    d.rounded_rectangle(box(cx - 118, 468, cx + 118, 682), radius=sc(64),
                        fill=METAL_L, outline=METAL_D, width=sc(8))
    d.rounded_rectangle(box(cx - 92, 500, cx + 92, 648), radius=sc(48), fill=CREAM)
    # ear dials
    for side in (-1, 1):
        ex = cx + side * 118
        d.ellipse(box(ex - 24, 556, ex + 24, 612), fill=(255, 196, 64),
                  outline=METAL_D, width=sc(6))
    # antenna with a flour puff on top
    d.line(pts([(cx, 468), (cx + 14, 408)]), fill=METAL_D, width=sc(10))
    d.ellipse(box(cx - 8, 380, cx + 38, 426), fill=RED, outline=DARK, width=sc(4))
    # eyes: wide, proud and slightly panicked; brows raised
    for side in (-1, 1):
        ex = cx + side * 46
        d.ellipse(box(ex - 27, 536, ex + 27, 596), fill=(255, 255, 255),
                  outline=DARK, width=sc(5))
        d.ellipse(box(ex - 12, 550, ex + 12, 582), fill=DARK)
        d.ellipse(box(ex - 4, 554, ex + 6, 566), fill=(255, 255, 255))
        brow_y = 510 if side < 0 else 520
        d.arc(box(ex - 32, brow_y - 6, ex + 32, brow_y + 26), start=200, end=340,
              fill=DARK, width=sc(9))
    # cheeks + open proud grin
    for side in (-1, 1):
        chx = cx + side * 72
        d.ellipse(box(chx - 20, 596, chx + 20, 624), fill=(255, 150, 130, 190))
    d.pieslice(box(cx - 40, 584, cx + 40, 652), start=8, end=172, fill=(120, 52, 44),
               outline=DARK, width=sc(5))
    d.rectangle(box(cx - 34, 592, cx + 34, 606), fill=(255, 255, 255))
    # flour dust all over the robot
    rng = random.Random(11)
    for _ in range(60):
        fx = rng.uniform(cx - 150, cx + 150)
        fy = rng.uniform(470, 830)
        r = rng.uniform(4, 17)
        d.ellipse(box(fx - r, fy - r * 0.6, fx + r, fy + r * 0.6),
                  fill=(255, 252, 244, rng.randint(90, 210)))


def main():
    img = Image.new("RGB", (W, H), WALL_TOP)
    kitchen(img)
    d = ImageDraw.Draw(img, "RGBA")
    # floor shadow far below the lifted pair (sells the height)
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.ellipse(box(330, 922, 710, 976), fill=(90, 52, 30, 140))
    img.paste(Image.alpha_composite(img.convert("RGBA"),
                                    shadow.filter(ImageFilter.GaussianBlur(sc(14)))),
              (0, 0))
    # the giant loaf, tilted like a balloon, filling the top of the frame
    loaf = loaf_layer()
    img.paste(loaf, (sc(512) - loaf.width // 2, sc(-30)), loaf)
    d = ImageDraw.Draw(img, "RGBA")
    # ropes IN FRONT: from the loaf's belly down to the tray the robot grips
    tray_y = 452
    for (rx, ry, tx) in [(212, 330, 316), (512, 408, 512), (816, 300, 708)]:
        d.line(pts([(rx, ry), (tx, tray_y)]), fill=ROPE, width=sc(10))
        d.ellipse(box(rx - 13, ry - 13, rx + 13, ry + 13), fill=ROPE,
                  outline=DARK, width=sc(3))
    # baking tray slung under the loaf, above the robot's head
    d.polygon(pts([(286, tray_y), (738, tray_y), (694, tray_y + 38),
                   (330, tray_y + 38)]), fill=(150, 158, 170), outline=DARK)
    d.line(pts([(286, tray_y), (738, tray_y)]), fill=(216, 222, 232), width=sc(9))
    robot(img)
    d = ImageDraw.Draw(img, "RGBA")
    # gentle steam wisps above the loaf + floating flour motes
    for sx in (360, 540, 700):
        wisp = [(sx + 18 * math.sin(i / 2.4), 118 - i * 13) for i in range(7)]
        d.line(pts(wisp), fill=(255, 255, 255, 165), width=sc(9), joint="curve")
    rng = random.Random(23)
    for _ in range(90):
        fx, fy = rng.uniform(30, 994), rng.uniform(40, 900)
        r = rng.uniform(2, 6)
        d.ellipse(box(fx - r, fy - r, fx + r, fy + r), fill=(255, 252, 244, 170))
    out = img.resize((1024, 1024), Image.LANCZOS)
    targets = []
    if os.path.isdir("/output"):
        targets.append("/output/entry.png")
    os.makedirs("output", exist_ok=True)
    targets.append(os.path.join("output", "entry.png"))
    for t in targets:
        out.save(t, "PNG", optimize=True)
    print("wrote", targets, out.size)


if __name__ == "__main__":
    main()

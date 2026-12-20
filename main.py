#!/usr/bin/env python3
"""Shh, The Lookout Wags -- a wordless snack-heist sight gag.

A proud guard dog, cap on and badge shining, holds a flashlight for the
tiny raccoon raiding the cookie jar and shushes the viewer.  Drawn from
scratch with Pillow shapes at 2x and downscaled to a clean 1024x1024 PNG.
No lettering anywhere: faces, poses and staging carry the joke.
"""
import os
from PIL import Image, ImageDraw

S = 2                      # supersample factor
W = H = 1024 * S
INK = (62, 39, 35, 255)    # warm outline brown
CREAM = (255, 243, 214, 255)
WALL = (168, 216, 205, 255)
WALL_D = (140, 196, 186, 255)
FLOOR = (222, 171, 120, 255)
FLOOR_D = (198, 145, 96, 255)
CABINET = (94, 140, 132, 255)
CABINET_D = (72, 114, 108, 255)
COUNTER = (250, 226, 178, 255)
DOG = (240, 178, 96, 255)
DOG_D = (214, 138, 66, 255)
DOG_L = (255, 224, 178, 255)
NAVY = (43, 62, 105, 255)
NAVY_D = (32, 47, 82, 255)
GOLD = (255, 196, 64, 255)
RAC = (150, 152, 160, 255)
RAC_D = (96, 98, 110, 255)
RAC_L = (226, 228, 232, 255)
PINK = (244, 140, 150, 255)
RED = (214, 76, 72, 255)
COOKIE = (216, 156, 92, 255)
CHOCO = (92, 54, 36, 255)
GLASS = (205, 235, 240, 200)
NIGHT = (38, 54, 96, 255)


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def pts(seq):
    return [(sc(x), sc(y)) for x, y in seq]


class Canvas:
    def __init__(self):
        self.img = Image.new("RGBA", (W, H), WALL)
        self.d = ImageDraw.Draw(self.img, "RGBA")

    def ellipse(self, b, fill, outline=INK, width=7):
        self.d.ellipse(box(*b), fill=fill,
                       outline=outline, width=sc(width) if outline else 1)

    def rect(self, b, fill, outline=INK, width=7, radius=0):
        if radius:
            self.d.rounded_rectangle(box(*b), radius=sc(radius), fill=fill,
                                     outline=outline,
                                     width=sc(width) if outline else 1)
        else:
            self.d.rectangle(box(*b), fill=fill, outline=outline,
                             width=sc(width) if outline else 1)

    def poly(self, seq, fill, outline=INK, width=7):
        self.d.polygon(pts(seq), fill=fill)
        if outline:
            self.d.line(pts(seq + [seq[0]]), fill=outline,
                        width=sc(width), joint="curve")

    def line(self, seq, fill=INK, width=8):
        p = pts(seq)
        self.d.line(p, fill=fill, width=sc(width), joint="curve")
        r = sc(width) / 2
        for x, y in (p[0], p[-1]):
            self.d.ellipse([x - r, y - r, x + r, y + r], fill=fill)

    def arc(self, b, start, end, fill=INK, width=7):
        self.d.arc(box(*b), start, end, fill=fill, width=sc(width))


def kitchen(c):
    # tiled wall
    for y in range(0, 700, 92):
        c.line([(0, y), (1024, y)], WALL_D, 4)
    for x in range(46, 1024, 92):
        c.line([(x, 0), (x, 700)], WALL_D, 4)
    # window with moon, top left: it is the middle of the night
    c.rect((52, 52, 292, 312), NIGHT, INK, 9, radius=18)
    c.ellipse((196, 84, 262, 150), (255, 240, 190, 255), None)
    c.ellipse((176, 76, 236, 142), NIGHT, None)
    for x, y in [(96, 110), (140, 190), (96, 250), (238, 226), (168, 268)]:
        c.ellipse((x, y, x + 10, y + 10), (255, 248, 210, 255), None)
    c.line([(172, 52), (172, 312)], INK, 8)
    c.line([(52, 182), (292, 182)], INK, 8)
    # wall clock, hands near midnight (no numerals: wordless)
    c.ellipse((880, 58, 986, 164), CREAM, INK, 8)
    c.line([(933, 111), (933, 78)], INK, 8)
    c.line([(933, 111), (958, 122)], INK, 8)
    c.ellipse((925, 103, 941, 119), RED, None)
    # hanging pans, top centre
    c.line([(430, 0), (430, 66)], INK, 7)
    c.ellipse((384, 62, 476, 154), (120, 128, 138, 255), INK, 7)
    c.ellipse((404, 82, 456, 134), (160, 168, 178, 255), None)
    c.line([(548, 0), (548, 52)], INK, 7)
    c.ellipse((510, 48, 586, 124), RED, INK, 7)
    # floor boards
    c.rect((0, 856, 1024, 1024), FLOOR, None)
    c.line([(0, 856), (1024, 856)], INK, 8)
    for x in range(-200, 1100, 170):
        c.line([(x, 1024), (x + 90, 856)], FLOOR_D, 5)
    # counter block on the right
    c.rect((566, 636, 1024, 892), CABINET, INK, 8)
    c.rect((540, 600, 1024, 652), COUNTER, INK, 8, radius=12)
    for x in (612, 782):
        c.rect((x, 684, x + 140, 838), CABINET_D, INK, 6, radius=10)
        c.ellipse((x + 58, 700, x + 82, 724), GOLD, INK, 5)
    # fruit bowl nobody is stealing
    c.poly([(884, 560), (1004, 560), (972, 606), (916, 606)], RED)
    c.ellipse((896, 516, 946, 566), (255, 166, 66, 255))
    c.ellipse((938, 508, 990, 560), (214, 76, 72, 255))
    c.line([(964, 510), (976, 488)], (90, 140, 80, 255), 7)


def cookie(c, cx, cy, r):
    c.ellipse((cx - r, cy - r, cx + r, cy + r), COOKIE, INK, 5)
    for dx, dy in [(-0.4, -0.3), (0.35, -0.45), (0.05, 0.1),
                   (-0.45, 0.4), (0.45, 0.35)]:
        c.ellipse((cx + dx * r - 5, cy + dy * r - 5,
                   cx + dx * r + 5, cy + dy * r + 5), CHOCO, None)


def raccoon_and_jar(c):
    # tipped cookie jar spilling its treasure across the counter
    c.poly([(618, 600), (640, 492), (724, 470), (748, 586)], GLASS)
    c.ellipse((632, 458, 736, 500), GLASS)
    c.ellipse((640, 466, 728, 492), (90, 60, 44, 255), None)
    cookie(c, 676, 552, 30)
    cookie(c, 706, 520, 26)
    for cx, cy, r in [(596, 606, 22), (640, 616, 18), (776, 610, 20)]:
        cookie(c, cx, cy, r)
    # loot sack, already bulging
    c.poly([(842, 606), (830, 516), (864, 478), (906, 478),
            (940, 516), (928, 606)], (150, 112, 78, 255))
    c.line([(848, 512), (922, 512)], (110, 80, 52, 255), 9)
    cookie(c, 872, 470, 24)
    cookie(c, 908, 462, 20)
    # the tiny thief, standing tall on the counter, utterly pleased
    # striped tail curling low behind the jar, unmistakably raccoon
    c.line([(808, 578), (756, 596), (728, 568)], RAC, 34)
    for x, y in [(770, 592), (744, 582)]:
        c.line([(x - 8, y - 15), (x + 10, y + 15)], RAC_D, 12)
    # body and feet
    c.ellipse((796, 452, 902, 612), RAC)
    c.ellipse((822, 500, 878, 600), RAC_L, None)
    c.ellipse((792, 588, 842, 618), RAC_D)
    c.ellipse((858, 588, 908, 618), RAC_D)
    # one paw hauling a cookie toward the sack, the other waving thanks
    c.line([(884, 500), (928, 452)], RAC, 30)
    cookie(c, 940, 438, 27)
    c.line([(812, 498), (764, 448)], RAC, 30)
    c.ellipse((744, 424, 786, 466), RAC_D)
    for dx in (-12, 0, 12):
        c.line([(765 + dx, 428), (765 + dx * 1.6, 404)], RAC_D, 8)
    # head: bandit mask, smug closed eyes, cookie in the grin
    c.poly([(800, 388), (788, 336), (836, 362)], RAC)
    c.poly([(898, 388), (910, 336), (862, 362)], RAC)
    c.poly([(806, 378), (800, 350), (826, 366)], PINK, None)
    c.poly([(892, 378), (898, 350), (872, 366)], PINK, None)
    c.ellipse((786, 356, 912, 478), RAC)
    c.ellipse((800, 398, 898, 452), RAC_D, None)          # mask band
    c.ellipse((818, 428, 880, 478), RAC_L, None)          # muzzle
    c.arc((814, 404, 848, 436), 20, 160, CREAM, 8)         # smug eye
    c.arc((852, 404, 886, 436), 20, 160, CREAM, 8)         # smug eye
    c.ellipse((838, 436, 862, 456), INK, None)             # nose
    c.arc((822, 440, 878, 484), 15, 165, INK, 7)           # grin
    cookie(c, 884, 468, 21)                                # cookie in teeth
    c.ellipse((798, 440, 826, 462), (244, 160, 160, 160), None)
    # sparkles of triumph
    for x, y in [(742, 392), (936, 372), (900, 300)]:
        c.line([(x - 16, y), (x + 16, y)], GOLD, 7)
        c.line([(x, y - 16), (x, y + 16)], GOLD, 7)


def guard_dog(c):
    # wagging tail, motion arcs: he could not be happier about this
    c.arc((58, 640, 238, 820), 120, 300, INK, 6)
    c.arc((28, 610, 238, 850), 130, 290, INK, 6)
    c.line([(232, 760), (118, 700), (92, 606)], DOG, 52)
    c.line([(232, 760), (118, 700), (92, 606)], DOG_D, 20)
    # sitting haunches and big front paws
    c.ellipse((196, 640, 520, 934), DOG)
    c.ellipse((168, 842, 316, 922), DOG)
    c.ellipse((398, 842, 548, 922), DOG)
    for x in (216, 256, 446, 486):
        c.line([(x, 872), (x, 906)], INK, 6)
    # belly and guard vest with a shining star badge (no lettering)
    c.ellipse((262, 560, 472, 884), DOG_L, None)
    c.poly([(226, 560), (322, 520), (352, 760), (252, 800)], NAVY)
    c.poly([(508, 560), (412, 520), (382, 760), (482, 800)], NAVY)
    star = []
    import math
    for i in range(10):
        r = 34 if i % 2 == 0 else 15
        a = -math.pi / 2 + i * math.pi / 5
        star.append((300 + r * math.cos(a), 712 + r * math.sin(a)))
    c.poly(star, GOLD)
    c.ellipse((288, 700, 312, 724), (255, 226, 130, 255), None)
    # flashlight arm stretched toward the counter, doing his "job"
    c.line([(486, 620), (592, 548)], DOG, 56)
    c.ellipse((566, 516, 626, 576), DOG)
    # head: huge, dopey, proud
    c.poly([(196, 330), (150, 520), (238, 560), (262, 400)], DOG_D)  # ear
    c.poly([(500, 330), (556, 512), (466, 556), (442, 400)], DOG_D)  # ear
    c.ellipse((196, 252, 512, 580), DOG)
    c.ellipse((252, 420, 458, 572), DOG_L, None)          # muzzle
    c.ellipse((316, 428, 396, 486), INK, None)             # nose
    c.ellipse((334, 438, 362, 456), (255, 255, 255, 200), None)
    # enormous grin with tongue lolling out one side
    c.arc((262, 452, 452, 572), 10, 170, INK, 10)
    c.ellipse((394, 512, 464, 620), PINK)                  # lolling tongue
    c.line([(429, 540), (429, 596)], (214, 104, 120, 255), 6)
    c.arc((262, 452, 452, 572), 25, 120, INK, 10)          # grin over tongue
    c.poly([(286, 522), (316, 522), (301, 552)], CREAM)    # one proud fang
    # eyes: one winking at the viewer, one watching his partner
    c.arc((246, 356, 316, 404), 15, 165, INK, 10)          # wink
    c.ellipse((392, 344, 448, 412), CREAM)
    c.ellipse((416, 362, 444, 398), INK, None)
    c.ellipse((428, 366, 438, 378), (255, 255, 255, 255), None)
    c.arc((238, 322, 322, 366), 200, 335, INK, 9)          # raised brow
    c.arc((386, 318, 456, 360), 205, 335, INK, 9)
    c.ellipse((216, 452, 272, 494), (244, 160, 140, 170), None)
    # guard cap, tilted at a jaunty, wholly unprofessional angle
    c.poly([(228, 292), (262, 196), (452, 182), (492, 282)], NAVY)
    c.rect((214, 276, 506, 316), NAVY_D, INK, 7, radius=16)
    c.poly([(430, 300), (566, 322), (556, 352), (438, 336)], NAVY_D)  # brim
    c.ellipse((330, 206, 392, 258), GOLD)
    c.ellipse((348, 220, 374, 244), (255, 226, 130, 255), None)
    # shushing paw pressed to the grin: our secret, viewer
    c.line([(252, 640), (300, 540)], DOG, 58)
    c.ellipse((262, 486, 338, 562), DOG)
    c.line([(300, 512), (300, 452)], DOG, 26)              # raised toe
    c.ellipse((284, 430, 318, 470), DOG)
    c.line([(272, 522), (262, 500)], INK, 6)
    c.line([(328, 522), (338, 500)], INK, 6)


def flashlight(c):
    # beam first, so it washes over counter and thief alike
    beam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(beam, "RGBA")
    bd.polygon(pts([(612, 520), (884, 306), (986, 648), (640, 576)]),
               fill=(255, 238, 150, 118))
    c.img.alpha_composite(beam)
    c.d = ImageDraw.Draw(c.img, "RGBA")
    # the torch itself, gripped in the outstretched paw
    c.poly([(574, 502), (640, 486), (652, 540), (588, 560)], RED)
    c.poly([(640, 486), (668, 494), (676, 536), (652, 540)], GOLD)
    c.ellipse((660, 496, 684, 534), (255, 248, 190, 255))
    c.line([(596, 528), (612, 556)], DOG, 22)              # toes over grip


def crumbs(c):
    # a guilty trail of crumbs from counter to dog
    for x, y, r in [(560, 902, 9), (612, 926, 7), (520, 938, 6),
                    (668, 900, 8), (470, 912, 6)]:
        c.ellipse((x - r, y - r, x + r, y + r), COOKIE, INK, 4)
    cookie(c, 596, 862, 20)   # his share, already waiting by his paw


def main():
    c = Canvas()
    kitchen(c)
    raccoon_and_jar(c)
    guard_dog(c)
    flashlight(c)
    crumbs(c)
    out = c.img.convert("RGB").resize((1024, 1024), Image.LANCZOS)
    os.makedirs("/output", exist_ok=True)
    out.save("/output/entry.png", optimize=True)


if __name__ == "__main__":
    main()

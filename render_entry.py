#!/usr/bin/env python3
"""Render entry.png locally with Pillow (not used by the shipped main.py).

Scene: the fridge door has just opened at 3 a.m. and caught the leftovers
mid-poker-game around an upturned bottle-cap table, playing for the missing
cake slice. Everyone freezes and stares at the viewer. One frame, one joke.
"""
from PIL import Image, ImageDraw, ImageFont
import math

S = 2  # supersample
W = H = 1024
img = Image.new("RGB", (W * S, H * S), (10, 18, 38))
d = ImageDraw.Draw(img, "RGBA")
INK = (24, 30, 52)

def box(x0, y0, x1, y1): return [x0 * S, y0 * S, x1 * S, y1 * S]
def rr(x0, y0, x1, y1, r, **kw): d.rounded_rectangle(box(x0, y0, x1, y1), radius=r * S, **kw)
def ell(x0, y0, x1, y1, **kw): d.ellipse(box(x0, y0, x1, y1), **kw)
def poly(pts, **kw): d.polygon([(x * S, y * S) for x, y in pts], **kw)
def line(pts, fill, w=6): d.line([(x * S, y * S) for x, y in pts], fill=fill, width=w * S, joint="curve")
def font(sz): return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", sz * S)
def text(x, y, s, sz, fill, anchor="mm"):
    d.text((x * S, y * S), s, font=font(sz), fill=fill, anchor=anchor)

def eyes(cx, cy, gap=34, r=17):
    for sgn in (-1, 1):
        ex = cx + sgn * gap
        # raised brow arc
        d.arc(box(ex - r, cy - r * 1.25 - 26, ex + r, cy - r * 1.25 + 6), 200, 340, fill=INK, width=6 * S)
        ell(ex - r, cy - r * 1.25, ex + r, cy + r * 1.25, fill=(255, 255, 255), outline=INK, width=5 * S)
        ell(ex - 7, cy - 10, ex + 7, cy + 4, fill=INK)
        ell(ex - 3, cy - 8, ex + 2, cy - 3, fill=(255, 255, 255))

def mouth_o(cx, cy, r=13):
    ell(cx - r, cy - r, cx + r, cy + r, fill=(90, 35, 35), outline=INK, width=5 * S)

def sweat(x, y, s=1.0):
    poly([(x, y - 26 * s), (x - 13 * s, y + 8 * s), (x + 13 * s, y + 8 * s)], fill=(120, 210, 255))
    ell(x - 13 * s, y - 4 * s, x + 13 * s, y + 22 * s, fill=(120, 210, 255), outline=(60, 140, 210), width=3 * S)

def cards(x, y, labels=("K", "A", "K")):
    for i, dx in enumerate((-30, 0, 30)):
        cx, cy = x + dx, y + (10 if i == 1 else 0)
        rr(cx - 27, cy - 40, cx + 27, cy + 40, 7, fill=(255, 255, 250), outline=INK, width=4 * S)
        col = (205, 45, 55) if i % 2 == 0 else INK
        text(cx, cy - 12, labels[i], 30, col)
        ell(cx - 7, cy + 8, cx + 7, cy + 22, fill=col)

# ---------- kitchen darkness + open door edge ----------
for i in range(H):
    t = i / H
    d.line([(0, i * S), (W * S, i * S)], fill=(int(8 + 10 * t), int(14 + 16 * t), int(34 + 26 * t)))
poly([(930, 40), (1024, 90), (1024, 980), (930, 940)], fill=(150, 190, 220), outline=INK)
rr(948, 300, 982, 620, 16, fill=(210, 235, 250), outline=INK, width=5 * S)
for yy in (380, 500):
    rr(952, yy, 978, yy + 46, 8, fill=(240, 190, 90), outline=INK, width=3 * S)

# ---------- fridge shell + cold interior ----------
rr(46, 36, 946, 972, 42, fill=(196, 228, 246), outline=INK, width=10 * S)
for i in range(860):
    t = i / 860
    c = (int(148 + 72 * t), int(203 + 40 * t), int(233 + 20 * t))
    d.line([(86 * S, (76 + i) * S), (906 * S, (76 + i) * S)], fill=c)
rr(78, 68, 914, 940, 30, outline=(90, 140, 180), width=5 * S)
poly([(78, 68), (150, 120), (150, 890), (78, 940)], fill=(120, 175, 215, 150))
poly([(914, 68), (842, 120), (842, 890), (914, 940)], fill=(120, 175, 215, 150))
ell(430, 78, 562, 128, fill=(255, 246, 190), outline=INK, width=5 * S)
poly([(452, 120), (540, 120), (820, 920), (180, 920)], fill=(255, 244, 180, 50))

# clock: 3:00
ell(116, 100, 240, 224, fill=(255, 255, 250), outline=INK, width=7 * S)
for a in range(0, 360, 30):
    line([(178 + 44 * math.sin(math.radians(a)), 162 - 44 * math.cos(math.radians(a))),
          (178 + 52 * math.sin(math.radians(a)), 162 - 52 * math.cos(math.radians(a)))], INK, 5)
line([(178, 162), (178, 120)], INK, 8)
line([(178, 162), (216, 162)], (205, 45, 55), 9)
ell(170, 154, 186, 170, fill=INK)
text(178, 252, "3:00", 36, INK)

# disco lemon + music (party evidence)
line([(792, 76), (792, 138)], INK, 5)
ell(736, 136, 848, 222, fill=(250, 215, 70), outline=INK, width=6 * S)
for dx in (-34, 0, 34):
    line([(792 + dx, 144), (792 + dx, 214)], (215, 170, 40), 4)
line([(742, 179), (842, 179)], (215, 170, 40), 4)
for x, y in ((688, 128), (872, 150)):
    text(x, y, "♪", 46, (70, 110, 170))

# ---------- top shelf: cake with a missing slice, jam, pickles ----------
line([(96, 336), (896, 336)], (235, 248, 255), 14)
line([(96, 344), (896, 344)], (110, 160, 200), 5)
# warm fairy lights strung under the shelf
for i, x in enumerate(range(140, 880, 62)):
    y = 366 + (14 if i % 2 else 0)
    line([(x, 348), (x, y - 10)], INK, 3)
    ell(x - 22, y - 22, x + 22, y + 22, fill=(255, 190, 90, 60))
    ell(x - 11, y - 11, x + 11, y + 11, fill=(255, 180, 80), outline=(210, 120, 40), width=3 * S)
# cake (missing wedge, sunglasses, pretending nothing happened)
rr(292, 238, 520, 336, 18, fill=(255, 240, 225), outline=INK, width=6 * S)
rr(292, 238, 520, 272, 16, fill=(240, 130, 170), outline=INK, width=5 * S)
poly([(428, 238), (520, 238), (474, 336)], fill=(190, 222, 242))  # missing slice
line([(428, 238), (474, 336)], INK, 6); line([(520, 238), (474, 336)], INK, 6)
for t in [i / 9 for i in range(9)]:  # dashed ghost where the slice used to be
    if int(t * 9) % 2 == 0:
        line([(428 + 92 * t, 238), (428 + 92 * (t + 0.07), 238)], (150, 110, 130), 5)
for x in (322, 378):
    ell(x - 15, 218, x + 15, 248, fill=(205, 45, 55), outline=INK, width=4 * S)
    line([(x, 220), (x + 10, 204)], (60, 140, 70), 5)
rr(306, 282, 366, 314, 12, fill=INK); rr(380, 282, 440, 314, 12, fill=INK)
line([(366, 292), (380, 292)], INK, 7)
line([(348, 326), (398, 326)], INK, 6)  # flat guilty mouth
# jam jar
rr(566, 240, 640, 336, 14, fill=(215, 70, 90), outline=INK, width=5 * S)
rr(560, 220, 646, 246, 8, fill=(250, 215, 90), outline=INK, width=5 * S)
eyes(603, 290, gap=19, r=11)
# pickle jar
rr(664, 232, 752, 336, 16, fill=(170, 215, 175), outline=INK, width=5 * S)
rr(658, 212, 758, 238, 8, fill=(90, 160, 90), outline=INK, width=5 * S)
for px in (688, 716, 740):
    ell(px - 12, 252, px + 12, 330, fill=(70, 150, 80), outline=(40, 100, 55), width=3 * S)
eyes(708, 292, gap=20, r=11)

# ---------- main stage ----------
for x0, x1 in ((120, 380), (390, 650), (670, 870)):
    ell(x0, 884, x1, 922, fill=(90, 140, 185, 120))

# leftover container chairing the game (centre back)
poly([(338, 556), (424, 428), (506, 474), (420, 600)], fill=(120, 200, 235), outline=INK)  # lid ajar, leaning
rr(402, 430, 626, 730, 26, fill=(240, 248, 252), outline=INK, width=7 * S)
rr(420, 568, 608, 714, 18, fill=(245, 150, 70))  # pasta
for x, y in ((458, 612), (520, 645), (568, 608), (488, 682), (562, 682)):
    ell(x - 30, y - 14, x + 30, y + 14, outline=(205, 105, 40), width=6 * S)
for x, y in ((486, 600), (548, 660)):
    ell(x - 17, y - 17, x + 17, y + 17, fill=(150, 80, 55), outline=(110, 55, 35), width=4 * S)
rr(436, 656, 592, 700, 8, fill=(255, 246, 200), outline=INK, width=4 * S)  # tape label
text(514, 678, "LEFTOVERS", 21, INK)
poly([(514, 578), (478, 560), (478, 596)], fill=(205, 45, 55), outline=INK)  # dealer bowtie
poly([(514, 578), (550, 560), (550, 596)], fill=(205, 45, 55), outline=INK)
ell(504, 568, 524, 588, fill=(160, 30, 40), outline=INK, width=3 * S)
eyes(514, 492, gap=42, r=21)
mouth_o(514, 546, 15)
sweat(642, 470, 1.15)
text(366, 430, "!", 66, (205, 45, 55))

# cheese wedge, left player, cards up
poly([(138, 902), (138, 540), (398, 902)], fill=(252, 196, 60), outline=INK)
line([(138, 540), (398, 902)], INK, 8); line([(138, 902), (398, 902)], INK, 8); line([(138, 540), (138, 902)], INK, 8)
for x, y, r in ((188, 812, 30), (268, 852, 24), (164, 756, 16)):
    ell(x - r, y - r, x + r, y + r, fill=(232, 160, 40), outline=(200, 130, 30), width=4 * S)
eyes(196, 656, gap=25, r=16)
mouth_o(196, 706, 12)
sweat(126, 576, 1.05)
line([(292, 762), (352, 690)], INK, 12)  # arm to cards
cards(372, 656, labels=("Q", "A", "Q"))

# milk carton guard, right, cards up + toothpick spear
poly([(696, 500), (758, 424), (820, 500)], fill=(235, 245, 252), outline=INK)
line([(696, 500), (820, 500)], INK, 6)
rr(696, 500, 820, 902, 10, fill=(250, 252, 255), outline=INK, width=7 * S)
rr(696, 676, 820, 902, 10, fill=(70, 140, 220))
text(762, 714, "MILK", 40, (255, 255, 255))
eyes(758, 578, gap=33, r=18)
mouth_o(758, 632, 13)
sweat(838, 528, 1.05)
line([(700, 740), (646, 684)], INK, 12)
cards(628, 650)
line([(852, 902), (884, 540)], (190, 140, 80), 9)  # spear
poly([(884, 540), (866, 494), (902, 508)], fill=(220, 230, 240), outline=INK)
ell(848, 616, 894, 662, fill=(140, 200, 90), outline=INK, width=4 * S)  # olive
text(668, 452, "!", 66, (205, 45, 55))

# bottle-cap poker table, playing for the missing cake slice
cx, cy, rx, ry = 512, 812, 228, 96
for a in range(0, 360, 9):
    x = cx + rx * math.cos(math.radians(a)); y = cy + ry * math.sin(math.radians(a))
    ell(x - 18, y - 16, x + 18, y + 16, fill=(205, 45, 55), outline=(140, 25, 35), width=3 * S)
ell(cx - rx, cy - ry, cx + rx, cy + ry, fill=(45, 150, 95), outline=INK, width=7 * S)
ell(cx - rx + 28, cy - ry + 22, cx + rx - 28, cy + ry - 22, outline=(255, 255, 255), width=4 * S)
for x, y, c in ((408, 788, (250, 215, 70)), (446, 824, (90, 160, 240)),
                (584, 784, (250, 120, 160)), (622, 820, (250, 215, 70))):
    for k in range(3):
        ell(x - 26, y - 11 - k * 12, x + 26, y + 11 - k * 12, fill=c, outline=INK, width=4 * S)
poly([(464, 858), (512, 748), (566, 858)], fill=(255, 240, 225), outline=INK)  # the pot: cake slice
line([(482, 812), (550, 812)], (240, 130, 170), 12)
line([(474, 840), (558, 840)], (190, 130, 90), 8)
ell(497, 728, 529, 760, fill=(205, 45, 55), outline=INK, width=4 * S)
line([(513, 730), (526, 712)], (60, 140, 70), 5)

line([(96, 910), (896, 910)], (235, 248, 255), 14)
line([(96, 918), (896, 918)], (110, 160, 200), 5)

img = img.resize((W, H), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("saved entry.png", img.size)

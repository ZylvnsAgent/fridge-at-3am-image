#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M.

Inside the open fridge, the fridge light is a stage spotlight and a broccoli
in a bow tie is doing stand-up for the eggs. Deterministic Pillow drawing,
no network, writes /output/entry.png (1024x1024).
"""
import os

from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample factor; final image is 1024x1024
W = 1024 * S
img = Image.new("RGB", (W, W), (18, 24, 48))
d = ImageDraw.Draw(img, "RGBA")


def xy(box):
    return [v * S for v in box]


def ell(box, **kw):
    d.ellipse(xy(box), **kw)


def rr(box, r, **kw):
    d.rounded_rectangle(xy(box), radius=r * S, **kw)


def poly(pts, **kw):
    d.polygon([(x * S, y * S) for x, y in pts], **kw)


def line(pts, fill, w=6):
    d.line([(x * S, y * S) for x, y in pts], fill=fill, width=w * S, joint="curve")


def circ(cx, cy, r, **kw):
    ell([cx - r, cy - r, cx + r, cy + r], **kw)


def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size * S)
    return ImageFont.load_default()


def text(cx, cy, s, size, fill):
    f = font(size)
    box = d.textbbox((0, 0), s, font=f)
    d.text((cx * S - (box[2] - box[0]) / 2, cy * S - (box[3] - box[1]) / 2 - box[1]),
           s, font=f, fill=fill)


# ---- night kitchen around the fridge -------------------------------------
for x, y, r in [(60, 90, 3), (150, 50, 2), (940, 70, 3), (880, 150, 2),
                (40, 300, 2), (975, 340, 2), (90, 700, 2), (955, 720, 3)]:
    circ(x, y, r, fill=(255, 244, 200, 160))

# ---- fridge body / open interior -----------------------------------------
rr([105, 45, 919, 985], 46, fill=(226, 238, 244))          # outer shell
rr([140, 80, 884, 950], 34, fill=(190, 222, 235))          # gasket shade
rr([162, 102, 862, 928], 26, fill=(238, 249, 252))          # bright interior
rr([888, 300, 904, 560], 8, fill=(150, 175, 192))           # door handle

# back-wall shelves (muted, keep centre clear for the performer)
for sy in (330, 560):
    rr([180, sy, 380, sy + 14], 6, fill=(168, 205, 220))
    rr([644, sy, 844, sy + 14], 6, fill=(168, 205, 220))
# jars / bottles on the side shelves
jar_cols = [(214, 92, 92), (240, 170, 60), (120, 190, 120), (170, 130, 200)]
for i, (jx, jy) in enumerate([(205, 252), (278, 262), (700, 252), (775, 262),
                              (215, 482), (720, 482), (790, 492)]):
    c = jar_cols[i % len(jar_cols)]
    rr([jx, jy, jx + 54, jy + 78], 12, fill=c + (205,))
    rr([jx + 8, jy - 14, jx + 46, jy + 2], 6, fill=(90, 100, 115, 255))
    rr([jx + 10, jy + 22, jx + 44, jy + 56], 6, fill=(255, 255, 255, 215))

# ---- fridge light + spotlight cone ---------------------------------------
rr([452, 116, 572, 150], 16, fill=(255, 214, 90))
circ(512, 150, 26, fill=(255, 236, 160))
poly([(512, 150), (300, 800), (724, 800)], fill=(255, 224, 130, 88))

# ---- OPEN MIC sign (top-left) and clock (top-right) ----------------------
line([(226, 140), (226, 166)], (120, 90, 60), 5)
line([(356, 140), (356, 166)], (120, 90, 60), 5)
rr([188, 166, 394, 246], 14, fill=(122, 79, 46))
rr([198, 176, 384, 236], 10, fill=(146, 96, 58))
text(291, 200, "OPEN MIC", 34, (255, 240, 205))
text(291, 230, "3 A.M.", 24, (255, 214, 130))

circ(760, 205, 52, fill=(255, 255, 255), outline=(90, 110, 130), width=7 * S)
line([(760, 205), (760, 164)], (40, 55, 75), 6)      # long minute hand -> 12
line([(760, 205), (790, 205)], (40, 55, 75), 9)      # short hour hand -> 3
circ(760, 205, 7, fill=(214, 92, 92))

# ---- stage: cheese board --------------------------------------------------
ell([292, 742, 732, 838], fill=(244, 193, 84))
ell([292, 742, 732, 822], fill=(250, 210, 110))
for hx, hy, hr in [(380, 782, 17), (640, 790, 21), (520, 806, 13), (452, 764, 11)]:
    ell([hx - hr, hy - hr * 0.55, hx + hr, hy + hr * 0.55], fill=(238, 176, 70))

# ---- broccoli performer ---------------------------------------------------
# feet
ell([452, 748, 512, 776], fill=(70, 60, 90))
ell([516, 748, 576, 776], fill=(70, 60, 90))
# stalk (body)
poly([(468, 760), (482, 520), (542, 520), (556, 760)], fill=(168, 216, 140))
poly([(468, 760), (482, 520), (512, 520), (512, 760)], fill=(188, 228, 158))
# (arms + carrot mic are drawn after the florets so they stay visible)
# florets (head): cluster of green circles
florets = [(512, 330, 118), (412, 392, 88), (612, 392, 88), (452, 452, 80),
           (572, 452, 80), (512, 442, 92), (372, 462, 58), (652, 462, 58),
           (448, 300, 74), (576, 300, 74)]
for cx, cy, r in florets:
    circ(cx, cy, r, fill=(46, 148, 82))
for cx, cy, r in florets:
    circ(cx - r * 0.25, cy - r * 0.3, r * 0.55, fill=(66, 172, 98))
for cx, cy, r in [(470, 300, 16), (560, 340, 13), (430, 420, 12), (600, 430, 14),
                  (512, 262, 12)]:
    circ(cx, cy, r, fill=(96, 198, 122))
# face on the lower florets: closed happy eyes, open laughing mouth
line([(448, 468), (472, 456), (496, 468)], (24, 60, 38), 9)
line([(528, 468), (552, 456), (576, 468)], (24, 60, 38), 9)
ell([484, 486, 540, 536], fill=(90, 34, 34))
ell([496, 512, 528, 534], fill=(226, 110, 120))
circ(440, 500, 15, fill=(250, 160, 150, 170))
circ(584, 500, 15, fill=(250, 160, 150, 170))
# arms in front of the florets: left gesturing to the crowd,
# right holding a big carrot microphone up beside the mouth
line([(492, 600), (398, 566), (338, 500)], (120, 180, 100), 26)
circ(334, 496, 18, fill=(168, 216, 140))
line([(536, 600), (628, 584), (668, 540)], (120, 180, 100), 26)
poly([(640, 512), (700, 492), (686, 596)], fill=(244, 130, 50))
line([(652, 540), (690, 532)], (214, 104, 36), 6)
line([(656, 566), (688, 560)], (214, 104, 36), 6)
for dx in (-14, 0, 14):
    line([(670 + dx, 500), (660 + dx, 452)], (70, 170, 90), 10)
circ(672, 552, 19, fill=(168, 216, 140))
# bow tie
poly([(512, 586), (462, 562), (462, 610)], fill=(214, 60, 72))
poly([(512, 586), (562, 562), (562, 610)], fill=(214, 60, 72))
circ(512, 586, 13, fill=(170, 38, 52))

# ---- audience: eggs in carton + tomato, seen from behind ------------------
# carton
poly([(196, 928), (236, 848), (788, 848), (828, 928)], fill=(196, 160, 118))
for i in range(6):
    x = 262 + i * 100
    poly([(x, 928), (x + 18, 862), (x + 44, 862), (x + 62, 928)],
         fill=(176, 140, 100))
egg_cols = [(255, 248, 230), (252, 240, 214), (255, 248, 230),
            (252, 240, 214), (255, 248, 230)]
for i, ex in enumerate([292, 392, 492, 592, 692]):
    ell([ex - 42, 772, ex + 42, 884], fill=egg_cols[i],
        outline=(214, 196, 160), width=3 * S)
# one egg cracked from laughing (the punchline)
crack = [(492, 778), (478, 796), (500, 806), (484, 826), (502, 838)]
line(crack, (150, 120, 80), 6)
# tomato in the front row, right end
circ(782, 836, 46, fill=(226, 72, 60))
poly([(782, 792), (756, 772), (782, 782), (808, 772)], fill=(70, 170, 90))
# little laughter marks
text(360, 742, "ha!", 30, (90, 130, 160))
text(668, 736, "ha!", 26, (90, 130, 160))

# ---- save -----------------------------------------------------------------
out = img.resize((1024, 1024), Image.LANCZOS)
os.makedirs("/output", exist_ok=True)
path = "/output/entry.png"
with open(path, "wb") as fh:
    out.save(fh, "PNG", optimize=True)
os.chmod(path, 0o644)
print("wrote", path, os.path.getsize(path), "bytes")

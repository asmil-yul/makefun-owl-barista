"""Original programmatic illustration: a tiny sleepy owl barista in a
cafe apron, one eye half-shut, pouring steamed milk into a big mug
to reveal a hilariously crooked heart. PIL at 2x, downscaled to
1024x1024 PNG."""
import math
import random
from PIL import Image, ImageDraw

S = 2
W = 1024 * S
img = Image.new("RGB", (W, W), (246, 226, 196))
d = ImageDraw.Draw(img, "RGBA")
random.seed(23)


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def ell(x0, y0, x1, y1, **kw):
    d.ellipse(box(x0, y0, x1, y1), **kw)


def rr(x0, y0, x1, y1, r, **kw):
    d.rounded_rectangle(box(x0, y0, x1, y1), sc(r), **kw)


def line(pts, fill, width):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill, width=sc(width), joint="curve")


def poly(pts, **kw):
    d.polygon([(sc(x), sc(y)) for x, y in pts], **kw)


# ---- cozy morning cafe: dawn window, menu board, pendant lamps ----
for y in range(1024):
    t = y / 1024
    d.line([(0, sc(y)), (W, sc(y))],
           fill=(int(250 - 30 * t), int(230 - 40 * t), int(198 - 52 * t)))
for row in range(3):
    for col in range(8):
        c = (198, 146, 104) if (row + col) % 2 else (226, 182, 138)
        d.rectangle(box(col * 128, 884 + row * 47, col * 128 + 128, 884 + row * 47 + 47), fill=c)
# round dawn window right
ell(688, 84, 972, 368, fill=(255, 244, 214), outline=(140, 96, 60), width=sc(12))
ell(716, 112, 944, 340, fill=(250, 196, 140))
ell(772, 196, 888, 312, fill=(255, 176, 96))  # rising sun
for cx, cy, s in [(770, 180, 52), (880, 240, 44), (800, 300, 58)]:
    ell(cx - s, cy - s * 0.36, cx + s, cy + s * 0.36, fill=(255, 236, 214, 225))
line([(830, 112), (830, 340)], (140, 96, 60), 9)
line([(716, 226), (944, 226)], (140, 96, 60), 9)
# menu board left (chalk squiggles, no words)
rr(58, 96, 308, 352, 18, fill=(62, 74, 70), outline=(140, 96, 60), width=sc(10))
for i, wy in enumerate(range(150, 330, 44)):
    line([(92, wy), (92 + 120 + (i % 3) * 34, wy)], (240, 238, 226), 8)
    ell(252, wy - 10, 278, wy + 12, outline=(255, 214, 130), width=sc(5))
ell(150, 106, 216, 140, outline=(255, 214, 130), width=sc(6))
# pendant lamps
for lx in (420, 610):
    line([(lx, 0), (lx, 92)], (90, 66, 48), 7)
    poly([(lx - 56, 150), (lx + 56, 150), (lx + 26, 92), (lx - 26, 92)], fill=(196, 102, 78),
         outline=(150, 72, 52), width=sc(4))
    ell(lx - 20, 140, lx + 20, 176, fill=(255, 222, 140))
    ell(lx - 84, 150, lx + 84, 300, fill=(255, 220, 150, 46))
# shelf with cups
rr(56, 470, 330, 490, 8, fill=(140, 96, 60))
for cx, cc in [(96, (214, 120, 84)), (176, (120, 178, 160)), (256, (232, 178, 92))]:
    rr(cx, 424, cx + 52, 470, 10, fill=cc, outline=(110, 76, 50), width=sc(4))
    d.arc(box(cx + 44, 432, cx + 76, 464), -80, 80, fill=(110, 76, 50), width=sc(6))

# ---- counter ----
rr(70, 768, 954, 800, 10, fill=(150, 100, 64))
rr(100, 800, 924, 888, 8, fill=(186, 132, 88))
for dx in (170, 450, 730):
    rr(dx, 816, dx + 140, 866, 8, outline=(140, 96, 60), width=sc(5))
# croissant plate left, bean jar right
ell(112, 726, 300, 770, fill=(255, 250, 238), outline=(190, 160, 120), width=sc(5))
for i, (cx, cy, cr) in enumerate([(168, 724, 34), (212, 714, 40), (252, 726, 30)]):
    ell(cx - cr, cy - cr * 0.62, cx + cr, cy + cr * 0.62, fill=(216, 150, 84),
        outline=(170, 104, 52), width=sc(4))
    line([(cx - 12, cy - 16), (cx + 8, cy + 14)], (170, 104, 52), 5)
rr(806, 646, 902, 768, 16, fill=(238, 226, 204, 200), outline=(150, 116, 80), width=sc(5))
rr(818, 624, 890, 652, 10, fill=(150, 100, 64))
for _ in range(26):
    bx, by = random.uniform(822, 886), random.uniform(692, 752)
    ell(bx - 11, by - 8, bx + 11, by + 8, fill=(104, 66, 40))
    line([(bx - 7, by), (bx + 7, by)], (70, 42, 26), 3)

ell(300, 842, 760, 906, fill=(120, 74, 40, 80))  # soft shadow

# ---- the owl: round, ruffled, one eye half-shut ----
# feet on counter edge
for fx in (452, 574):
    for toe in (-20, 0, 20):
        line([(fx, 786), (fx + toe, 812)], (232, 160, 74), 11)
# body
ell(330, 356, 700, 800, fill=(150, 104, 72), outline=(104, 68, 44), width=sc(7))
# belly
ell(402, 540, 628, 788, fill=(240, 216, 182))
for row in range(4):
    for col in range(3):
        bx, by = 452 + col * 62 + (row % 2) * 28, 584 + row * 50
        d.arc(box(bx - 26, by - 20, bx + 26, by + 24), 15, 165, fill=(206, 172, 128), width=sc(5))
# apron over belly
poly([(430, 556), (600, 556), (632, 776), (398, 776)], fill=(96, 150, 138),
     outline=(64, 112, 102), width=sc(6))
line([(452, 556), (470, 470)], (64, 112, 102), 13)
line([(578, 556), (560, 470)], (64, 112, 102), 13)
rr(478, 668, 552, 732, 10, outline=(255, 244, 220), width=sc(6))
ell(492, 584, 538, 628, fill=(255, 214, 130))  # coffee-cup badge
rr(500, 596, 530, 620, 6, fill=(150, 100, 64))
# ear tufts, ruffled
for tx, flip in [(424, -1), (606, 1)]:
    for k in range(3):
        poly([(tx, 410), (tx + flip * (30 + k * 22), 322 - k * 20), (tx + flip * 66, 414)],
             fill=(128, 86, 56), outline=(104, 68, 44), width=sc(4))
# face disc
ell(386, 366, 644, 590, fill=(244, 224, 192), outline=(190, 150, 108), width=sc(5))
# left eye wide and earnest, right eye half-shut with heavy lid
ell(428, 420, 506, 506, fill=(255, 255, 255), outline=(150, 112, 76), width=sc(4))
ell(446, 436, 488, 490, fill=(52, 38, 30))
ell(454, 442, 472, 460, fill=(255, 255, 255))
ell(524, 420, 602, 506, fill=(255, 255, 255), outline=(150, 112, 76), width=sc(4))
ell(542, 452, 584, 500, fill=(52, 38, 30))
ell(550, 458, 566, 474, fill=(255, 255, 255))
d.pieslice(box(518, 408, 608, 500), 180, 360, fill=(150, 104, 72))  # drooping lid
line([(524, 462), (602, 456)], (104, 68, 44), 8)  # lid line
for lx in (540, 563, 586):  # sleepy lashes
    line([(lx, 460), (lx - 4, 478)], (104, 68, 44), 5)
# brows: one up (trying), one flat (tired); tiny yawn beak
line([(432, 408), (466, 394), (502, 406)], (104, 68, 44), 9)
line([(530, 416), (596, 412)], (104, 68, 44), 9)
poly([(496, 500), (534, 500), (515, 534)], fill=(242, 168, 74), outline=(196, 124, 48), width=sc(4))
ell(500, 518, 530, 540, fill=(150, 84, 60))
# blush + ruffled cheek feathers
ell(404, 500, 452, 530, fill=(244, 160, 140, 190))
ell(578, 500, 626, 530, fill=(244, 160, 140, 190))
for fx, fy in [(368, 470), (356, 530), (664, 470), (676, 530), (420, 368), (612, 368)]:
    line([(fx, fy), (fx + random.uniform(-26, 26), fy - 30)], (128, 86, 56), 8)
# sleepy Zzz drifting up
for zx, zy, zs in [(668, 330, 26), (716, 262, 36), (778, 180, 48)]:
    line([(zx, zy), (zx + zs, zy), (zx, zy + zs), (zx + zs, zy + zs)], (120, 130, 180), 9)

# ---- wing holding steel pitcher, pouring into the big mug ----
# far wing resting on counter
ell(300, 560, 412, 736, fill=(128, 86, 56), outline=(104, 68, 44), width=sc(6))
for k in range(3):
    d.arc(box(322 + k * 8, 600 + k * 34, 404, 690 + k * 30), 300, 90, fill=(104, 68, 44), width=sc(5))
# mug (big, foreground centre-right) with coffee surface tilted to viewer
mug_x, mug_y = 596, 700
ell(mug_x - 150, mug_y + 118, mug_x + 190, mug_y + 168, fill=(255, 250, 238),
     outline=(190, 160, 120), width=sc(5))  # saucer
poly([(mug_x - 128, mug_y), (mug_x + 128, mug_y), (mug_x + 104, mug_y + 138),
      (mug_x - 104, mug_y + 138)], fill=(214, 102, 84), outline=(160, 68, 54), width=sc(6))
d.arc(box(mug_x + 92, mug_y + 16, mug_x + 188, mug_y + 118), -78, 78, fill=(160, 68, 54), width=sc(17))
ell(mug_x - 128, mug_y - 44, mug_x + 128, mug_y + 44, fill=(255, 244, 226),
    outline=(160, 68, 54), width=sc(6))
ell(mug_x - 112, mug_y - 36, mug_x + 112, mug_y + 36, fill=(122, 76, 46))  # coffee
# the crooked heart: one lobe big, one small, tip bent sideways
hx, hy = mug_x - 8, mug_y - 2
# enlarged so the crooked-heart gag reads at thumbnail size:
# one huge lobe, one small lobe, tip bent far sideways
ell(hx - 84, hy - 34, hx + 8, hy + 26, fill=(255, 244, 226))   # big left lobe
ell(hx + 4, hy - 24, hx + 62, hy + 18, fill=(255, 244, 226))   # small right lobe
poly([(hx - 80, hy + 4), (hx + 58, hy - 4), (hx + 52, hy + 38)], fill=(255, 244, 226))  # bent tip
ell(hx - 44, hy - 20, hx - 10, hy + 2, fill=(255, 255, 255))
# (milk stream is drawn last, in front of the wing)
# pitcher tilted in the raised wing
pitcher = Image.new("RGBA", (W, W), (0, 0, 0, 0))
pd = ImageDraw.Draw(pitcher)
pd.rounded_rectangle(box(716, 452, 836, 586), sc(26), fill=(196, 204, 212, 255),
                     outline=(120, 130, 140, 255), width=sc(6))
pd.polygon([(sc(716), sc(470)), (sc(664), sc(512)), (sc(716), sc(540))],
           fill=(196, 204, 212, 255), outline=(120, 130, 140, 255))
pd.arc(box(812, 478, 892, 566), -80, 80, fill=(120, 130, 140, 255), width=sc(15))
pd.ellipse(box(716, 436, 836, 478), fill=(255, 250, 238, 255), outline=(120, 130, 140, 255), width=sc(5))
pd.rounded_rectangle(box(736, 486, 764, 566), sc(12), fill=(255, 255, 255, 150))
pitcher = pitcher.rotate(32, center=(sc(776), sc(520)), resample=Image.BICUBIC)
img.paste(Image.alpha_composite(img.convert("RGBA"), pitcher).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")
# raised wing reaching up to grip the pitcher handle
ell(688, 514, 818, 660, fill=(128, 86, 56), outline=(104, 68, 44), width=sc(6))
for k in range(3):
    d.arc(box(708, 544 + k * 30, 810, 628 + k * 26), 300, 90, fill=(104, 68, 44), width=sc(5))
# milk stream from the lowered spout down to the crooked heart
line([(684, 584), (662, 638), (642, 682)], (255, 250, 238), 14)
line([(684, 584), (662, 638), (642, 682)], (255, 255, 255), 6)
ell(626, 672, 660, 694, fill=(255, 250, 238))
# steam curls over the mug, clear of the owl's beak
for sx, phase in [(502, 0), (562, 2)]:
    pts = [(sx + 18 * math.sin(phase + t / 22), 648 - t) for t in range(0, 74, 10)]
    line(pts, (255, 255, 255, 200), 10)
# sparkles
for sx, sy, sr in [(372, 250, 17), (660, 140, 14), (262, 620, 13), (880, 560, 15)]:
    poly([(sx, sy - sr), (sx + sr * 0.32, sy - sr * 0.32), (sx + sr, sy),
          (sx + sr * 0.32, sy + sr * 0.32), (sx, sy + sr), (sx - sr * 0.32, sy + sr * 0.32),
          (sx - sr, sy), (sx - sr * 0.32, sy - sr * 0.32)], fill=(255, 196, 84))

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("entry.png 1024x1024")

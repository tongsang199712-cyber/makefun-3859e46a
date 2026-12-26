"""Wordless standoff: robot vacuum vs one stubborn sock. PIL only, offline."""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter

S = 2
W = 1024 * S
def p(x, y): return (x * S, y * S)
def box(x0, y0, x1, y1): return [x0 * S, y0 * S, x1 * S, y1 * S]

def main():
    random.seed(3859)
    img = Image.new("RGB", (W, W), (238, 214, 178))
    d = ImageDraw.Draw(img, "RGBA")
    # wall with warm gradient bands
    for y in range(0, 560, 8):
        t = y / 560
        d.rectangle(box(0, y, 1024, y + 8), fill=(int(242-28*t), int(219-34*t), int(186-40*t)))
    # skirting + floor
    d.rectangle(box(0, 548, 1024, 572), fill=(196, 158, 116))
    for y in range(572, 1024, 8):
        t = (y - 572) / 452
        d.rectangle(box(0, y, 1024, y + 8), fill=(int(176-34*t), int(126-24*t), int(82-14*t)))
    # floorboards in perspective
    for i, x in enumerate(range(-300, 1400, 150)):
        d.line([p(512 + (x-512)*0.45, 572), p(x, 1024)], fill=(120, 80, 48, 160), width=3*S)
    for y in (620, 690, 780, 900):
        d.line([p(0, y), p(1024, y)], fill=(125, 84, 50, 110), width=3*S)
    # window top-right with sun
    d.rounded_rectangle(box(700, 56, 968, 360), radius=14*S, fill=(255, 244, 200), outline=(146, 104, 66), width=12*S)
    d.line([p(834, 56), p(834, 360)], fill=(146, 104, 66), width=10*S)
    d.line([p(700, 208), p(968, 208)], fill=(146, 104, 66), width=10*S)
    d.ellipse(box(858, 82, 946, 170), fill=(255, 205, 84))
    # sun rays across floor
    for pts, a in [([(700,360),(968,360),(1024,760),(560,760)], 52),
                   ([(720,360),(830,360),(700,900),(430,900)], 38)]:
        d.polygon([p(*q) for q in pts], fill=(255, 226, 150, a))
    # picture frame + plant silhouettes (no text anywhere)
    d.rounded_rectangle(box(70, 80, 300, 300), radius=8*S, fill=(214, 180, 138), outline=(130, 92, 58), width=10*S)
    d.ellipse(box(140, 120, 230, 210), fill=(226, 160, 92))
    d.polygon([p(90,280), p(170,205), p(235,280)], fill=(150, 116, 84))
    d.polygon([p(190,280), p(250,225), p(292,280)], fill=(120, 96, 74))
    # rug: big western arena ellipse with rings + fringe
    d.ellipse(box(72, 586, 952, 968), fill=(154, 62, 52))
    d.ellipse(box(104, 610, 920, 944), fill=(196, 96, 66))
    d.ellipse(box(150, 642, 874, 912), fill=(226, 164, 104))
    d.ellipse(box(205, 680, 819, 874), fill=(238, 196, 138))
    for ang in range(0, 360, 6):
        cx, cy = 512 + 440*math.cos(math.radians(ang)), 777 + 191*math.sin(math.radians(ang))
        d.line([p(cx, cy), p(512+462*math.cos(math.radians(ang)), 777+202*math.sin(math.radians(ang)))],
               fill=(240, 210, 160), width=3*S)
    for ang in range(0, 360, 15):  # rug diamonds
        cx, cy = 512 + 330*math.cos(math.radians(ang)), 777 + 128*math.sin(math.radians(ang))
        d.polygon([p(cx, cy-13), p(cx+18, cy), p(cx, cy+13), p(cx-18, cy)], fill=(154, 62, 52, 190))
    # long duel shadows stretching toward viewer-right
    d.polygon([p(180,760), p(430,760), p(700,930), p(380,930)], fill=(90, 45, 30, 70))
    d.polygon([p(690,780), p(810,780), p(980,925), p(820,925)], fill=(90, 45, 30, 70))

    # ---- robot vacuum, left, facing right ----
    vx, vy = 300, 712
    d.ellipse(box(vx-178, vy+58, vx+190, vy+118), fill=(70, 38, 28, 110))  # contact shadow
    # body disc
    d.ellipse(box(vx-185, vy-72, vx+185, vy+92), fill=(52, 58, 68), outline=(28, 32, 40), width=6*S)
    d.ellipse(box(vx-168, vy-88, vx+168, vy+62), fill=(92, 104, 120), outline=(40, 48, 60), width=5*S)
    d.ellipse(box(vx-128, vy-108, vx+118, vy+18), fill=(126, 140, 158), outline=(52, 62, 76), width=5*S)
    d.ellipse(box(vx-92, vy-96, vx+62, vy-30), fill=(160, 176, 194))  # sheen
    # lidar turret + angry glowing eye
    d.ellipse(box(vx-58, vy-148, vx+58, vy-84), fill=(64, 74, 88), outline=(34, 40, 50), width=5*S)
    d.ellipse(box(vx-34, vy-140, vx+34, vy-96), fill=(38, 44, 54))
    d.ellipse(box(vx-2, vy-136, vx+38, vy-96), fill=(255, 74, 52), outline=(160, 30, 24), width=4*S)  # red eye
    d.ellipse(box(vx+20, vy-130, vx+31, vy-116), fill=(255, 230, 210))
    d.line([p(vx-14, vy-148), p(vx+48, vy-126)], fill=(20, 22, 28), width=12*S)  # angry brow
    # front bumper + sensor dots
    d.arc(box(vx+40, vy-58, vx+182, vy+78), start=-58, end=58, fill=(30, 36, 46), width=16*S)
    for yy in (-28, 4, 36):
        d.ellipse(box(vx+150, vy+yy-8, vx+166, vy+yy+8), fill=(255, 176, 66))
    # cowboy hat tilted back on the turret, clear of the angry eye
    d.ellipse(box(vx-150, vy-166, vx+44, vy-118), fill=(150, 102, 58), outline=(104, 68, 36), width=5*S)
    d.pieslice(box(vx-118, vy-232, vx+14, vy-120), start=180, end=360, fill=(172, 120, 68), outline=(104, 68, 36), width=5*S)
    d.rectangle(box(vx-118, vy-156, vx+14, vy-134), fill=(96, 58, 34))
    # bristle 'hand' hovering at a holster brush on its right flank
    d.rounded_rectangle(box(vx+118, vy+18, vx+172, vy+96), radius=10*S, fill=(120, 78, 44), outline=(80, 50, 26), width=5*S)
    d.line([p(vx+96, vy+34), p(vx+150, vy+6)], fill=(70, 78, 92), width=17*S)   # arm
    for i in range(7):  # spinning side-brush fingers
        a = math.radians(-70 + i*22)
        d.line([p(vx+152, vy+2), p(vx+152+44*math.cos(a), vy+2+44*math.sin(a))],
               fill=(255, 196, 84), width=7*S)
    d.ellipse(box(vx+136, vy-14, vx+168, vy+18), fill=(52, 58, 68), outline=(28, 32, 40), width=4*S)
    # wheels / dust trail behind
    for dx in (-110, 96):
        d.ellipse(box(vx+dx-30, vy+70, vx+dx+30, vy+112), fill=(30, 34, 42))
    for cx, cy, r in [(96,760,26),(66,724,18),(130,716,15),(104,800,20)]:
        d.ellipse(box(cx-r, cy-r*0.62, cx+r, cy+r*0.62), fill=(244, 226, 196, 150))

    # ---- one stubborn sock, right, standing upright ----
    sx, sy = 752, 776  # heel base
    # sock silhouette: upright leg, toe pointing left toward vacuum
    pts = []
    for t in range(101):  # outer (right) side down from cuff to heel
        u = t/100
        pts.append((sx+62+14*math.sin(u*2.6), sy-300+u*292))
    pts += [(sx+58, sy+8), (sx-8, sy+16), (sx-96, sy+14), (sx-138, sy-2),
            (sx-142, sy-38), (sx-112, sy-64), (sx-52, sy-70), (sx-44, sy-120)]
    for t in range(100, -1, -1):  # inner (left) side up
        u = t/100
        pts.append((sx-46+10*math.sin(u*2.6+0.6), sy-128-u*172))
    d.polygon([p(*q) for q in pts], fill=(66, 128, 196), outline=(34, 74, 128))
    # stripes on leg + heel/toe patches
    for i, yy in enumerate(range(sy-288, sy-120, 34)):
        col = (244, 240, 228) if i % 2 == 0 else (232, 96, 84)
        d.polygon([p(sx-44, yy), p(sx+66, yy-4), p(sx+68, yy+15), p(sx-44, yy+19)], fill=col)
    d.pieslice(box(sx+6, sy-78, sx+82, sy+20), start=-40, end=110, fill=(232, 96, 84))
    d.pieslice(box(sx-150, sy-72, sx-62, sy+22), start=110, end=275, fill=(244, 240, 228))
    # cuff
    d.rounded_rectangle(box(sx-52, sy-322, sx+74, sy-272), radius=14*S, fill=(44, 96, 162), outline=(28, 62, 110), width=5*S)
    for x in range(sx-38, sx+66, 16):
        d.line([p(x, sy-316), p(x, sy-278)], fill=(30, 70, 122), width=5*S)
    # defiant face on the leg: narrowed eyes, flat mouth, sweat drop
    d.line([p(sx-26, sy-238), p(sx+2, sy-226)], fill=(24, 40, 66), width=9*S)
    d.line([p(sx+44, sy-238), p(sx+16, sy-226)], fill=(24, 40, 66), width=9*S)
    d.ellipse(box(sx-16, sy-222, sx+2, sy-202), fill=(24, 40, 66))
    d.ellipse(box(sx+18, sy-222, sx+36, sy-202), fill=(24, 40, 66))
    d.line([p(sx-8, sy-172), p(sx+30, sy-172)], fill=(24, 40, 66), width=8*S)
    d.polygon([p(sx+96, sy-262), p(sx+78, sy-222), p(sx+114, sy-222)], fill=(120, 200, 245))
    d.ellipse(box(sx+76, sy-238, sx+116, sy-202), fill=(120, 200, 245))
    d.ellipse(box(sx+86, sy-230, sx+98, sy-214), fill=(220, 245, 255))
    # sock's tiny 'hand' (loose thread fist) at its side, ready to draw
    d.line([p(sx+66, sy-150), p(sx+108, sy-112)], fill=(44, 96, 162), width=15*S)
    d.ellipse(box(sx+94, sy-128, sx+126, sy-96), fill=(66, 128, 196), outline=(34, 74, 128), width=4*S)

    # tumbleweed of dust + lint rolling between them
    tx, ty = 532, 796
    d.ellipse(box(tx-58, ty+34, tx+62, ty+58), fill=(90, 45, 30, 80))
    for i in range(34):
        a = random.uniform(0, 6.283); r = random.uniform(16, 56)
        cx, cy = tx + random.uniform(-22, 22), ty + random.uniform(-16, 16)
        d.arc(box(cx-r, cy-r*0.82, cx+r, cy+r*0.82), start=random.uniform(0, 360),
              end=random.uniform(0, 360) + 170, fill=(150, 106, 58, 235), width=5*S)
    for i in range(12):  # stray lint strands trailing left
        y = ty + random.uniform(-30, 34)
        d.line([p(tx-52, y), p(tx-52-random.uniform(26, 64), y+random.uniform(-8, 8))],
               fill=(170, 128, 76, 200), width=4*S)
    for cx, cy, r in [(452,852,17),(612,862,14),(492,756,11),(580,742,9)]:
        d.ellipse(box(cx-r, cy-r*0.6, cx+r, cy+r*0.6), fill=(246, 230, 200, 160))
    # stare-down tension lines
    for yy in (612, 640, 668):
        d.line([p(472, yy), p(560, yy-6)], fill=(120, 70, 40, 120), width=4*S)
    # vignette
    vig = Image.new("L", (W, W), 0)
    vd = ImageDraw.Draw(vig)
    vd.ellipse(box(-260, -260, 1284, 1284), fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(90*S))
    img = Image.composite(img, Image.new("RGB", (W, W), (96, 58, 36)), vig)
    img = img.resize((1024, 1024), Image.LANCZOS)
    out = "/output/entry.png" if os.path.isdir("/output") else "output/entry.png"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    img.save(out, optimize=True)
    print(out)

if __name__ == "__main__":
    main()

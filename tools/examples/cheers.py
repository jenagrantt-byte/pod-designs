from lib import *
random.seed(27)
INK, CREAM, GOLD, GOLD2, DEEP = '#2B1A12', '#FFF3D6', '#F2B632', '#FFD873', '#B9741A'
b = []
bx, by, R = CX, 1120, 900
b.append(dot(bx, by, R + 26, INK))
rows = 17
lx, ly, lz = -.45, -.6, .66


def proj(lat, lon):
    x, y, z = math.cos(lat) * math.sin(lon), math.sin(lat), math.cos(lat) * math.cos(lon)
    t = .32
    return x, y * math.cos(t) - z * math.sin(t), y * math.sin(t) + z * math.cos(t)


for i in range(rows):
    la0, la1 = -math.pi / 2 + math.pi * i / rows, -math.pi / 2 + math.pi * (i + 1) / rows
    n = max(6, round(2 * rows * math.cos((la0 + la1) / 2)))
    off = random.random()
    for k in range(n):
        lo0, lo1 = 2 * math.pi * (k + off) / n, 2 * math.pi * (k + 1 + off) / n
        e, g = .01, .05 * (lo1 - lo0)
        pts = [(la0 + e, lo0 + g), (la0 + e, lo1 - g), (la1 - e, lo1 - g), (la1 - e, lo0 + g)]
        q = []
        for m in range(4):
            a, c = pts[m], pts[(m + 1) % 4]
            q += [proj(a[0] + (c[0] - a[0]) * t / 5, a[1] + (c[1] - a[1]) * t / 5) for t in range(5)]
        if max(v[2] for v in q) < .05:
            continue
        q = [v if v[2] >= 0 else (v[0] / math.hypot(v[0], v[1]), v[1] / math.hypot(v[0], v[1]), 0) for v in q]
        cx, cy, cz = [sum(v[j] for v in q) / len(q) for j in range(3)]
        s = .5 * max(0, cx * lx + cy * ly + cz * lz) + .34 + random.uniform(-.17, .2)
        s = max(.16, min(1, s))
        warm = random.random() < .15
        c0, c1 = ((120, 72, 18), (255, 226, 140)) if warm else ((58, 62, 78), (246, 249, 255))
        col = '#%02x%02x%02x' % tuple(int(c0[j] + (c1[j] - c0[j]) * s) for j in range(3))
        b.append(P(d([[(bx + v[0] * R, by + v[1] * R) for v in q]]), col))
for x, y, r in ((-400, -470, 210), (180, -640, 120), (-640, 60, 120), (520, -330, 150)):
    b.append(star4(bx + x, by + y, r, '#FFFFFF', None, 0, .07))


def flute():
    bowl = 'M-205 0C-225 260 -200 560 -120 720C-80 795 -34 820 -24 850L-20 1210C-22 1262 -90 1282 -190 1300L190 1300C90 1282 22 1262 20 1210L24 850C34 820 80 795 120 720C200 560 225 260 205 0Z'
    s = P(bowl, INK, INK, 64) + P(bowl, '#DDEFF2')
    s += P('M-211 215C-120 160 -60 260 20 205C90 160 150 210 211 190C212 420 186 590 110 712C78 765 36 790 0 792C-36 790 -78 765 -110 712C-186 590 -210 440 -211 215Z', GOLD)
    s += P('M60 230C130 190 170 215 211 190C212 420 186 590 110 712C78 765 36 790 0 792C90 640 120 420 60 230Z', '#DE9420')
    s += P('M-211 215C-120 160 -60 260 20 205C90 160 150 210 211 190L209 262C150 285 100 235 30 280C-50 330 -120 240 -210 295Z', CREAM)
    for x, y, r in ((-90, 420, 20), (-20, 520, 15), (40, 400, 22), (-60, 610, 14), (80, 560, 17), (10, 650, 12), (-130, 500, 13), (110, 440, 12), (-15, 370, 12)):
        s += dot(x, y, r, CREAM)
    s += P('M-158 60C-168 250 -150 470 -104 610', 'none', '#FFFFFF', 34)
    s += P('M-205 0A205 46 0 0 0 205 0A205 46 0 0 0 -205 0Z', '#F3FBFC', INK, 24)
    return s + P('M0 880L0 1200', 'none', '#FFFFFF', 12)


b.append(f'<g transform="translate({CX-262} 1330) rotate(17)">{flute()}</g>')
b.append(f'<g transform="translate({CX+262} 1330) rotate(-17) scale(-1 1)">{flute()}</g>')
for a, r0, L in ((-62, 60, 330), (-34, 60, 250), (0, 70, 420), (34, 60, 250), (62, 60, 330)):
    a = math.radians(a)
    ux, uy, nx, ny = math.sin(a), -math.cos(a), math.cos(a), math.sin(a)
    x0, y0, x1, y1, w = CX + ux * r0, 1235 + uy * r0, CX + ux * L, 1235 + uy * L, 34
    b.append(P(f'M{x0-nx*8} {y0-ny*8}L{x1-nx*w} {y1-ny*w}A{w} {w} 0 0 1 {x1+nx*w} {y1+ny*w}L{x0+nx*8} {y0+ny*8}Z', GOLD2, INK, 22))
f = font('chango')
arch = lambda u: -330 * (1 - (2 * u - 1)**2)
p1 = envelope(glyph_polys(f, 'CHEERS TO', 10)[0], 330, W - 330, lambda u: 2905 + arch(u), lambda u: 3390 + arch(u) * .82)
p2 = envelope(glyph_polys(f, '2027', 10)[0], 560, W - 560, lambda u: 3560 + arch(.12 + .76 * u) * .84, lambda u: 4245 - 70 * (1 - (2 * u - 1)**2))
defs = f'<linearGradient id="g" x1="0" y1="2500" x2="0" y2="4250" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{GOLD2}"/><stop offset=".45" stop-color="{GOLD}"/><stop offset="1" stop-color="#E08A1C"/></linearGradient>'
for p in (p2, p1):
    b.append(layered_text(d(p), 'url(#g)', CREAM, INK, 62, 130, 34, 62, 12, DEEP))


def curl(x, y, rot, n=3, s=1):
    front, back = [], []
    w, h = 74 * s, 96 * s
    for i in range(n):
        y0 = i * h
        back.append(f'M{w} {y0+h*.5}L{-w} {y0+h}L{-w} {y0+h+46*s}L{w} {y0+h*.5+46*s}Z')
    for i in range(n + 1):
        y0 = i * h
        front.append(f'M{-w} {y0}L{w} {y0+h*.5}L{w} {y0+h*.5+46*s}L{-w} {y0+46*s}Z')
    return f'<g transform="translate({x} {y}) rotate({rot})">{P("".join(back), DEEP, INK, 20)}{P("".join(front), GOLD, INK, 20)}</g>'


S = [star4(560, 560, 270, GOLD, INK, 24), star4(860, 200, 130, GOLD2, INK, 20), star4(300, 1010, 170, GOLD2, INK, 20), star4(690, 1950, 230, GOLD, INK, 24),
     star4(900, 1660, 110, GOLD2, INK, 18), star4(300, 2330, 140, GOLD, INK, 20), curl(330, 1290, -28), curl(700, 2240, 30, 2, .9), curl(250, 280, 24, 2, .85)]
D = [(720, 900, 40), (440, 1800, 44), (190, 720, 34), (620, 1480, 34), (960, 2200, 38), (180, 1980, 34), (1010, 2480, 32), (480, 2620, 34)]
S += [dot(x, y, r, CREAM if i % 2 else GOLD, INK, 18) for i, (x, y, r) in enumerate(D)]
save('cheers', mirror(''.join(S)) + ''.join(b), defs)

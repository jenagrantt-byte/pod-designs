from lib import *
INK, CREAM, GOLD, GOLD2, DEEP = '#3A0A0A', '#FFF0CF', '#F0B23A', '#FFD97A', '#B8791E'
RED, DRED, OR, YE = '#D42A1E', '#9C1515', '#F26A1B', '#FFB52E'
CYH = 1720  # head centre
b = []


def flame(x, y, ang, L, w, bend, col, sw=26):
    """tongue from base (x,y) pointing ang degrees clockwise from up"""
    a = math.radians(ang)
    f = lambda p, q: (x + p * math.cos(a) + q * math.sin(a), y + p * math.sin(a) - q * math.cos(a))
    pt = [f(-w, 0), f(-w * 1.15, L * .4), f(bend * .2 - w * .5, L * .62), f(bend, L), f(bend * .55 + w * .75, L * .68), f(w * 1.35, L * .4), f(w, 0)]
    s = ' '.join
    q = ['%.1f %.1f' % p for p in pt]
    base = '%.1f %.1f' % f(0, -w * .9)
    return P(f'M{q[0]}C{q[1]} {q[2]} {q[3]}C{q[4]} {q[5]} {q[6]}Q{base} {q[0]}Z', col, INK if sw else None, sw)


# ---- fire mane, back to front (right half, mirrored)
L1 = [(8, 1180, 1.0), (30, 1320, 1), (53, 1260, 1), (76, 1330, 1), (98, 1250, 1), (120, 1330, 1), (142, 1290, 1), (163, 1420, 1)]
back, mid, front = [], [], []
for i, (a, L, _) in enumerate(L1):
    r = math.radians(a)
    px, py = CX + 330 * math.sin(r), CYH + 120 - 380 * math.cos(r)
    bend = -170 if a < 100 else 150
    back.append(flame(px, py, a, L, 250, bend, DRED))
    back.append(flame(px, py, a, L * .8, 185, bend * .8, RED, 0))
    a2 = a + 11
    r2 = math.radians(a2)
    qx, qy = CX + 300 * math.sin(r2), CYH + 120 - 350 * math.cos(r2)
    if a2 < 172:
        mid.append(flame(qx, qy, a2, L * .74, 180, bend * .8, OR))
        mid.append(flame(qx, qy, a2, L * .55, 105, bend * .6, YE, 0))
b.append(mirror(''.join(back)))
b.append(mirror(''.join(mid)))
# ---- coin
c = (CX, 640)
hole = 'M{0} {1}h{2}v{2}h-{2}Z'.format(c[0] - 105, c[1] - 105, 210)
circ = lambda r: f'M{c[0]-r} {c[1]}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0Z'
eo = 'fill-rule="evenodd"'
b.append(P(circ(400) + hole, GOLD, INK, 34, eo) + P(circ(335), 'none', DEEP, 20) + P(hole, 'none', INK, 30))
for k in range(4):
    g = P(f'M{c[0]-70} {c[1]-215}q70 -70 140 0M{c[0]-36} {c[1]-190}q36 -34 72 0', 'none', DEEP, 20)
    b.append(f'<g transform="rotate({k*90} {c[0]} {c[1]})">{g}</g>')
# ---- horns: tapered spiral tube with ridges
half = []
sx, sy = CX + 690, CYH - 330
n = 220
pts = []
for i in range(n + 1):
    t = i / n
    a = math.radians(-112 + 455 * t)
    r = 560 * (1 - t)**.8 + 120
    if t < .001:
        pass
    w = 190 * (1 - t)**.75 + 16
    pts.append((sx + r * math.sin(a), sy - r * math.cos(a), w))


def edges(i):
    x0, y0, _ = pts[max(0, i - 1)]
    x1, y1, _ = pts[min(n, i + 1)]
    L = math.hypot(x1 - x0, y1 - y0)
    nx, ny = -(y1 - y0) / L, (x1 - x0) / L
    x, y, w = pts[i]
    return (x + nx * w, y + ny * w), (x - nx * w, y - ny * w)


ed = [edges(i) for i in range(n + 1)]
seg = []
k, i = 0, 0
while i < n:
    st = max(5, int(17 * (1 - i / n) + 5))
    j = min(n, i + st)
    poly = [ed[m][0] for m in range(i, j + 1)] + [ed[m][1] for m in range(j, i - 1, -1)]
    seg.append((poly, GOLD if k % 2 else GOLD2))
    k += 1
    i = j
for poly, col in reversed(seg):
    half.append(P(d([poly]), INK, INK, 60))
for poly, col in reversed(seg):
    half.append(P(d([poly]), col, INK, 20))
hl = [((ed[m][0][0] * .68 + ed[m][1][0] * .32), (ed[m][0][1] * .68 + ed[m][1][1] * .32)) for m in range(6, 150)]
half.append(P('M' + 'L'.join('%.1f %.1f' % p for p in hl), 'none', CREAM, 24, 'opacity=".75"'))
b.append(mirror(''.join(half)))
# ---- ears
X = lambda x: CX + x
Y = lambda y: CYH + y
ear = P(f'M{X(250)} {Y(-110)}C{X(430)} {Y(-190)} {X(760)} {Y(-90)} {X(930)} {Y(150)}C{X(720)} {Y(210)} {X(420)} {Y(190)} {X(260)} {Y(80)}Z', RED, INK, 40)
ear += P(f'M{X(340)} {Y(-40)}C{X(490)} {Y(-80)} {X(690)} {Y(-10)} {X(800)} {Y(115)}C{X(650)} {Y(130)} {X(460)} {Y(110)} {X(340)} {Y(30)}Z', YE)
b.append(mirror(ear))


def sym(right):
    """right = list of cubic segments from top centre to bottom centre"""
    s = f'M{X(right[0][0])} {Y(right[0][1])}'
    for a, c_, e in right[1:]:
        s += f'C{X(a[0])} {Y(a[1])} {X(c_[0])} {Y(c_[1])} {X(e[0])} {Y(e[1])}'
    prev = [right[0]] + [e for _, _, e in right[1:]]
    for i in range(len(right) - 1, 0, -1):
        a, c_, e = right[i]
        p = prev[i - 1]
        s += f'C{X(-c_[0])} {Y(c_[1])} {X(-a[0])} {Y(a[1])} {X(-p[0])} {Y(p[1])}'
    return s + 'Z'


# beard behind chin
for x, L, w, col in ((150, 560, 80, DEEP), (0, 760, 120, GOLD)):
    for sgn in ((1, -1) if x else (1,)):
        b.append(P(f'M{X(sgn*x-w)} {Y(790)}C{X(sgn*x-w)} {Y(900)} {X(sgn*x*.6-40)} {Y(790+L*.7)} {X(sgn*x*.4)} {Y(790+L)}C{X(sgn*x*.8+50)} {Y(790+L*.7)} {X(sgn*x+w)} {Y(900)} {X(sgn*x+w)} {Y(790)}Z', col, INK, 32))
b.append(P(f'M{X(-40)} {Y(1000)}Q{X(-30)} {Y(1250)} {X(0)} {Y(1400)}M{X(45)} {Y(1000)}Q{X(40)} {Y(1160)} {X(20)} {Y(1270)}', 'none', CREAM, 20))
head = sym([(0, -430), ((190, -430), (330, -330), (350, -120)), ((365, 40), (330, 160), (290, 330)), ((262, 470), (262, 560), (262, 680)), ((262, 860), (130, 930), (0, 930))])
b.append(P(head, RED, INK, 46))
# side shadow planes and blaze
sh = P(f'M{X(350)} {Y(-120)}C{X(365)} {Y(40)} {X(330)} {Y(160)} {X(290)} {Y(330)}C{X(262)} {Y(470)} {X(262)} {Y(560)} {X(262)} {Y(680)}C{X(200)} {Y(560)} {X(190)} {Y(420)} {X(215)} {Y(260)}C{X(240)} {Y(110)} {X(330)} {Y(40)} {X(350)} {Y(-120)}Z', DRED)
b.append(mirror(sh))
b.append(P(sym([(0, -400), ((70, -330), (150, -260), (130, -120)), ((115, 0), (75, 60), (85, 230)), ((95, 380), (120, 440), (120, 560)), ((60, 590), (30, 600), (0, 600))]), OR))
b.append(P(sym([(0, -330), ((40, -270), (80, -210), (66, -120)), ((55, -20), (30, 40), (34, 180)), ((36, 300), (46, 380), (40, 470)), ((20, 490), (10, 495), (0, 495))]), YE))
# muzzle
b.append(P(sym([(0, 545), ((110, 545), (215, 600), (225, 700)), ((230, 830), (120, 890), (0, 890))]), CREAM, INK, 28))
b.append(P(sym([(0, 575), ((70, 565), (130, 580), (140, 620)), ((120, 690), (50, 725), (0, 735))]), DRED, INK, 22))
b.append(P(f'M{X(0)} {Y(735)}V{Y(790)}M{X(0)} {Y(790)}Q{X(60)} {Y(845)} {X(135)} {Y(800)}M{X(0)} {Y(790)}Q{X(-60)} {Y(845)} {X(-135)} {Y(800)}', 'none', INK, 24))
eye = P(f'M{X(118)} {Y(105)}C{X(160)} {Y(10)} {X(270)} {Y(-20)} {X(318)} {Y(0)}C{X(312)} {Y(80)} {X(220)} {Y(140)} {X(118)} {Y(105)}Z', CREAM, INK, 28)
eye += dot(X(222), Y(55), 46, GOLD, INK, 14) + P(f'M{X(190)} {Y(55)}h64', 'none', INK, 26) + dot(X(236), Y(36), 10, '#FFFFFF')
eye += P(f'M{X(95)} {Y(40)}C{X(150)} {Y(-70)} {X(270)} {Y(-105)} {X(345)} {Y(-75)}', 'none', INK, 34)
eye += P(f'M{X(75)} {Y(650)}q30 -26 54 -8', 'none', INK, 22)
eye += P(f'M{X(175)} {Y(330)}q40 90 26 180M{X(225)} {Y(300)}q22 70 14 130', 'none', GOLD2, 20)
b.append(mirror(eye))
# forehead jewel
b.append(P(f'M{X(0)} {Y(-300)}L{X(62)} {Y(-205)}L{X(0)} {Y(-95)}L{X(-62)} {Y(-205)}Z', GOLD2, INK, 24) + P(f'M{X(0)} {Y(-250)}L{X(28)} {Y(-205)}L{X(0)} {Y(-150)}L{X(-28)} {Y(-205)}Z', RED))
# fringe between the horns
fr = [flame(X(a), Y(-330), g_, L, 80, bd, col, 24) for a, g_, L, bd, col in ((190, 24, 330, -50, OR), (95, 10, 400, 50, YE))]
b.append(mirror(''.join(fr)) + flame(X(0), Y(-330), 0, 330, 80, 0, OR, 24))


def blossom(x, y, r, rot, c1, c2):
    s = ''
    for k in range(5):
        s += f'<g transform="rotate({72*k} 0 0)">' + P(f'M0 0C{-r*.75} {-r*.3} {-r*.62} {-r*1.08} 0 {-r}C{r*.62} {-r*1.08} {r*.75} {-r*.3} 0 0Z', c1, INK, 24) + '</g>'
    for k in range(5):
        s += f'<g transform="rotate({72*k+36} 0 0)">' + P(f'M0 0V{-r*.45}', 'none', GOLD2, 14) + dot(0, -r * .5, r * .06, GOLD2) + '</g>'
    return f'<g transform="translate({x} {y}) rotate({rot})">{s}{dot(0, 0, r*.17, GOLD, INK, 14)}</g>'


fl = blossom(420, 2650, 290, 10, '#F2566B', 0) + blossom(860, 2960, 200, 30, CREAM, 0) + blossom(330, 640, 190, -14, CREAM, 0) + blossom(690, 330, 140, 20, '#F2566B', 0)
fl += dot(200, 2280, 34, GOLD, INK, 18) + dot(560, 3010, 30, GOLD, INK, 18) + dot(180, 930, 32, GOLD, INK, 18)
b.append(mirror(fl))
f = font('bowlby-one')
p1 = envelope(glyph_polys(f, 'FIRE GOAT', 30)[0], 210, W - 210, lambda u: 3290, lambda u: 3790)
p2 = envelope(glyph_polys(f, 'LUNAR NEW YEAR 2027', 60)[0], 620, W - 620, lambda u: 4010, lambda u: 4200)
defs = f'<linearGradient id="g" x1="0" y1="3290" x2="0" y2="3790" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{YE}"/><stop offset=".5" stop-color="{OR}"/><stop offset="1" stop-color="{RED}"/></linearGradient>'
b.append(layered_text(d(p1), 'url(#g)', CREAM, INK, 60, 124, 24, 50, 12, DEEP))
b.append(layered_text(d(p2), GOLD2, INK, INK, 56, 80))
for s in (-1, 1):
    b.append(P(f'M{CX+s*1480} {4030}l75 75l-75 75l-75 -75Z', RED, INK, 26))
save('goat', ''.join(b), defs)

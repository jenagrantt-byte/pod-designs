from lib import *
INK, CREAM, RED, PINK, BLUSH = '#4A0F1C', '#FFF1DC', '#D7263D', '#F4719B', '#FFC4CF'
b = []
hx, hy, S = CX, 2140, 74


def heart(cx, cy, s, n=160):
    r = []
    for i in range(n):
        t = 2 * math.pi * i / n
        r.append((cx + s * 16 * math.sin(t)**3, cy - s * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))))
    return r


hp = d([heart(hx, hy, S, 400)])
defs = f'<clipPath id="h"><path d="{hp}"/></clipPath>'
b += [P(hp, INK, INK, 150), P(hp, CREAM, CREAM, 86)]
g = []
N, cell = 8, 330
x0, y0 = hx - N * cell / 2, hy - 1240


def wv(i, j):
    x, y = x0 + i * cell, y0 + j * cell
    return x + 58 * math.sin(y / 260), y + 58 * math.sin(x / 260 + .6)


for i in range(N):
    for j in range(N):
        q = []
        for (a, c) in (((i, j), (i + 1, j)), ((i + 1, j), (i + 1, j + 1)), ((i + 1, j + 1), (i, j + 1)), ((i, j + 1), (i, j))):
            q += [wv(a[0] + (c[0] - a[0]) * t / 12, a[1] + (c[1] - a[1]) * t / 12) for t in range(12)]
        light = (i + j) % 2
        col = (CREAM if (i + j * 3) % 4 < 2 else BLUSH) if light else (RED if (i - j) % 4 == 0 else PINK)
        g.append(P(d([q]), col, INK, 16))
        if light:
            cx, cy = wv(i + .5, j + .5)
            g.append(P(d([heart(cx, cy - 8, 6.1)]), RED if (i + 3 * j) % 4 == 1 else PINK, INK, 12))
b.append(f'<g clip-path="url(#h)">{"".join(g)}</g>' + P(hp, 'none', INK, 34))
f = font('chango')
p1 = on_arc(glyph_polys(f, 'VALENTINE', 25)[0], CX, 2230, 1330, 520, -66, 66)
arc = lambda u: 300 * (1 - (2 * u - 1)**2)
p2 = envelope(glyph_polys(f, 'VIBES', 40)[0], 830, W - 830, lambda u: 3290 + arc(u), lambda u: 3860 + arc(u) * 1.05)
b.append(layered_text(d(p1), RED, CREAM, INK, 62, 124, 26, 52, 12, PINK))
b.append(layered_text(d(p2), PINK, CREAM, INK, 62, 124, 26, 52, 12, RED))
bow = lambda x, y, r, col: star4(x, y, r, col, INK, 22, .15)
sd = [bow(330, 2430, 210, RED), bow(600, 2800, 150, BLUSH), bow(250, 2960, 110, PINK),
      P(d([heart(480, 3330, 13)]), RED, INK, 24), P(d([heart(300, 3690, 8)]), PINK, INK, 20), P(d([heart(560, 3850, 8)]), BLUSH, INK, 20),
      bow(300, 4030, 110, RED), dot(420, 3060, 34, CREAM, INK, 18), dot(720, 3130, 30, RED, INK, 18), dot(280, 3440, 28, CREAM, INK, 18), dot(520, 3600, 28, BLUSH, INK, 18)]
save('valentine', ''.join(b) + mirror(''.join(sd)), defs)

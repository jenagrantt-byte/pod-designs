import math, random, glob, subprocess, os
ROOT = os.environ.get('POD_DIR', os.getcwd())
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
W, H = int(os.environ.get('POD_W', 3852)), int(os.environ.get('POD_H', 4398))  # print area px
CX = W / 2


def font(name, weight=400):
    return TTFont(glob.glob(f'{ROOT}/node_modules/@fontsource/{name}/files/{name}-latin-{weight}-normal.woff2')[0])


def lerp(a, b, t):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def glyph_polys(f, text, track=0):
    """text -> contours normalised to 0..1 (y up), plus aspect"""
    gs, cmap, hm = f.getGlyphSet(), f.getBestCmap(), f['hmtx']
    x, out = 0, []
    for ch in text:
        g = cmap[ord(ch)]
        pen = DecomposingRecordingPen(gs)
        gs[g].draw(pen)
        cur, p0 = [], None
        for op, a in pen.value:
            if op == 'moveTo':
                cur = [a[0]]
                p0 = a[0]
            elif op == 'lineTo':
                s = cur[-1]
                cur += [lerp(s, a[0], i / 14) for i in range(1, 15)]
            elif op == 'qCurveTo':
                pts = list(a)
                if pts[-1] is None:
                    pts = pts[:-1]
                    st = lerp(pts[-1], pts[0], .5)
                    cur = [st]
                    p0 = st
                    pts.append(st)
                s = cur[-1]
                for i in range(len(pts) - 1):
                    c = pts[i]
                    e = pts[i + 1] if i == len(pts) - 2 else lerp(pts[i], pts[i + 1], .5)
                    cur += [lerp(lerp(s, c, t / 14), lerp(c, e, t / 14), t / 14) for t in range(1, 15)]
                    s = e
            elif op == 'curveTo':
                s = cur[-1]
                c1, c2, e = a
                for i in range(1, 19):
                    t = i / 18
                    u = 1 - t
                    cur.append(tuple(u**3 * s[k] + 3 * u * u * t * c1[k] + 3 * u * t * t * c2[k] + t**3 * e[k] for k in (0, 1)))
            elif op in ('closePath', 'endPath'):
                s = cur[-1]
                cur += [lerp(s, p0, i / 14) for i in range(1, 15)]
                out.append([(px + x, py) for px, py in cur])
        x += hm[g][0] + track
    xs = [p[0] for c in out for p in c]
    ys = [p[1] for c in out for p in c]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    return [[((px - x0) / (x1 - x0), (py - y0) / (y1 - y0)) for px, py in c] for c in out], (x1 - x0) / (y1 - y0)


def d(polys):
    return ''.join('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in c) + 'Z' for c in polys)


def envelope(polys, x0, x1, top, bot):
    return [[(x0 + u * (x1 - x0), bot(u) + (top(u) - bot(u)) * v) for u, v in c] for c in polys]


def on_arc(polys, cx, cy, r, h, a0, a1):
    res = []
    for c in polys:
        q = []
        for u, v in c:
            a = math.radians(a0 + (a1 - a0) * u)
            rr = r + v * h
            q.append((cx + rr * math.sin(a), cy - rr * math.cos(a)))
        res.append(q)
    return res


def P(path, fill='none', stroke=None, sw=0, extra=''):
    s = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"' if stroke else ''
    return f'<path d="{path}" fill="{fill}"{s} {extra}/>'


def layered_text(path, fill, inner, outer, wi, wo, dx=0, dy=0, steps=12, shade=None):
    tr = lambda i, k: f'transform="translate({dx*k*i/steps:.1f} {dy*k*i/steps:.1f})"'
    o = [P(path, outer, outer, wo, tr(i, 1)) for i in range(steps, -1, -1)]
    if shade:
        o += [P(path, shade, shade, wi, tr(i, .8)) for i in range(steps, 0, -1)]
    o += [P(path, inner, inner, wi), P(path, fill)]
    return ''.join(o)


def star4(x, y, r, fill, ink=None, sw=0, k=.13):
    p = f'M{x} {y-r}Q{x+r*k} {y-r*k} {x+r*.72} {y}Q{x+r*k} {y+r*k} {x} {y+r}Q{x-r*k} {y+r*k} {x-r*.72} {y}Q{x-r*k} {y-r*k} {x} {y-r}Z'
    return P(p, fill, ink, sw)


def dot(x, y, r, fill, ink=None, sw=0):
    s = f' stroke="{ink}" stroke-width="{sw}"' if ink else ''
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"{s}/>'


def mirror(g):
    return g + f'<g transform="translate({W} 0) scale(-1 1)">{g}</g>'


def save(name, body, defs=''):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{defs}</defs>{body}</svg>'
    open(f'{ROOT}/{name}.svg', 'w').write(svg)
    js = ("const{Resvg}=require('@resvg/resvg-js');const fs=require('fs');"
          f"fs.writeFileSync('{name}.png',new Resvg(fs.readFileSync('{name}.svg','utf8')).render().asPng())")
    subprocess.run(['node', '-e', js], cwd=ROOT, check=True)


def preview(names, out='preview.png'):
    from PIL import Image
    im = Image.new('RGB', (len(names) * 700, 1600), 'gray')
    for i, n in enumerate(names):
        a = Image.open(f'{ROOT}/{n}.png').convert('RGBA').resize((690, 788), Image.LANCZOS)
        for j, c in enumerate(['#ffffff', '#111111']):
            b = Image.new('RGBA', a.size, c)
            b.alpha_composite(a)
            im.paste(b.convert('RGB'), (i * 700 + 5, j * 800 + 6))
    im.save(f'{ROOT}/{out}')


def check(name):
    """fail loudly unless the PNG is the exact size with a truly transparent background"""
    from PIL import Image
    im = Image.open(f'{ROOT}/{name}.png')
    a = im.convert('RGBA').getchannel('A')
    corners = [a.getpixel(p) for p in ((0, 0), (W - 1, 0), (0, H - 1), (W - 1, H - 1))]
    box = a.getbbox()
    assert im.format == 'PNG' and im.mode == 'RGBA' and im.size == (W, H), (im.format, im.mode, im.size)
    assert corners == [0] * 4 and box and box[0] > 20 and box[1] > 20 and box[2] < W - 20 and box[3] < H - 20, (corners, box)
    im.save(f'{ROOT}/{name}.png', dpi=(300, 300))
    return True

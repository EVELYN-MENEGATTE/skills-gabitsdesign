"""Toile sálvia: canteiro de alecrim num sítio em Colombo (PR), com araucárias.
Uma cor só (#5e6b4e) sobre papel. Terço de cima vazio. Gera SVG panorâmico."""
import math, random
random.seed(27)
W, H = 2560, 1100
INK = "#5e6b4e"
out = []
def P(d, w=1.6, op=1, fill="none"):
    out.append(f'<path d="{d}" stroke="{INK}" stroke-width="{w:.2f}" fill="{fill}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>')

def curve_pts(base, amp, freq, phase, x0=-40, x1=W+40, step=16):
    pts = []
    x = x0
    while x <= x1:
        y = base + amp * math.sin(x * freq + phase) + amp * .45 * math.sin(x * freq * 2.3 + phase * 1.7)
        pts.append((x, y)); x += step
    return pts

def poly(pts):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)

def ridge_y(pts, x):
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        if ax <= x <= bx:
            t = (x - ax) / (bx - ax); return ay + (by - ay) * t
    return pts[-1][1]

# ---- colinas ao fundo (linha + hachura curta) ----
far = curve_pts(560, 26, 0.0021, 1.1)
mid = curve_pts(640, 34, 0.0016, 3.0)
P(poly(far), 1.3, .75)
P(poly(mid), 1.6, .9)
# hachuras: traços inclinados logo abaixo das cristas, mais densos à direita (sombra)
for ridge, depth, dens, op in ((far, 60, 5, .5), (mid, 80, 4, .6)):
    x = 0
    while x < W:
        y = ridge_y(ridge, x)
        shade = .5 + .5 * math.sin(x * 0.004 + 1.3)
        if random.random() < .35 + .5 * shade:
            L = depth * (.35 + .65 * random.random()) * shade
            P(f"M{x:.1f},{y+4:.1f} l{-L*.35:.1f},{L:.1f}", .9, op)
        x += dens + random.random() * 4

# ---- araucárias (candelabro) ----
def araucaria(x, base, h, s=1.0):
    top = base - h
    P(f"M{x-3*s:.1f},{base:.1f} C{x-2*s:.1f},{base-h*.5:.1f} {x-1*s:.1f},{top+h*.2:.1f} {x:.1f},{top:.1f}", 2.0 * s)
    P(f"M{x+3*s:.1f},{base:.1f} C{x+2*s:.1f},{base-h*.5:.1f} {x+1*s:.1f},{top+h*.2:.1f} {x:.1f},{top:.1f}", 1.4 * s)
    yy = base - 4
    while yy > top + h * .3:
        P(f"M{x-2*s:.1f},{yy:.1f} l{5*s:.1f},{-5*s:.1f}", .9, .8); yy -= 6 * s
    cw = h * .46 * s / s  # meia-largura da copa
    ytop = top + h * .02
    # copa: muitos galhos em taça, pontas formando um topo quase plano
    nb = 11
    for side in (-1, 1):
        for k in range(nb):
            f = (k + 1) / nb
            ex = x + side * cw * f * (0.85 + .15 * random.random())
            ey = ytop + (h * .05) * (f ** 2) + random.uniform(-4, 4) * s
            y0 = ytop + h * (.2 + .12 * (1 - f))
            cx = x + side * cw * f * .35
            cy = y0 + h * .02
            P(f"M{x:.1f},{y0:.1f} Q{cx:.1f},{cy:.1f} {ex:.1f},{ey:.1f}", 1.0 * s, .85)
            # tufo denso: leque de agulhas para cima e para os lados
            for j in range(11):
                a = -math.pi / 2 + (j - 5) * .2 + side * .12
                l = (8 + random.random() * 10) * s
                P(f"M{ex:.1f},{ey:.1f} l{math.cos(a)*l:.1f},{math.sin(a)*l:.1f}", .8, .9)
            # sombra sob o tufo
            for j in range(4):
                P(f"M{ex-6*s+j*4*s:.1f},{ey+4*s:.1f} l{-3*s:.1f},{7*s:.1f}", .7, .6)
    # massa de sombra sob a copa: hachura cruzada
    for i in range(int(cw * 1.6 / (4 * s))):
        hx = x - cw * .8 + i * 4 * s
        d = 1 - abs(hx - x) / (cw * .85)
        if d <= 0: continue
        y1 = ytop + h * .06
        P(f"M{hx:.1f},{y1:.1f} l{-6*s:.1f},{h*.12*d:.1f}", .7, .55)

# ---- casa do sítio ----
def casa(x, base, w=150, h=78):
    roof = h * .62
    P(f"M{x:.1f},{base:.1f} L{x:.1f},{base-h:.1f} L{x+w:.1f},{base-h:.1f} L{x+w:.1f},{base:.1f}", 1.6)
    P(f"M{x-14:.1f},{base-h+2:.1f} L{x+w*.5:.1f},{base-h-roof:.1f} L{x+w+14:.1f},{base-h+2:.1f}", 1.8)
    # telhas
    for i in range(1, 7):
        t = i / 7
        P(f"M{x-14+ (w*.5+14)*t:.1f},{base-h+2 - roof*t:.1f} L{x+w+14 - (w*.5+14)*t:.1f},{base-h+2 - roof*t:.1f}", .7, .55)
    # porta e janelas
    P(f"M{x+w*.42:.1f},{base:.1f} l0,-40 l24,0 l0,40", 1.3)
    for wx in (x + 18, x + w - 44):
        P(f"M{wx:.1f},{base-52:.1f} l26,0 l0,22 l-26,0 Z M{wx+13:.1f},{base-52:.1f} l0,22", 1.1)
    # sombra lateral (hachura)
    for i in range(0, int(h), 6):
        P(f"M{x+w-2:.1f},{base-i:.1f} l-14,-10", .7, .5)
    # chaminé com fumaça
    cx = x + w * .72
    P(f"M{cx:.1f},{base-h-roof*.45:.1f} l0,-26 l14,0 l0,{26-roof*.12:.1f}", 1.2)
    sm = f"M{cx+7:.1f},{base-h-roof*.45-30:.1f} " + " ".join(
        f"q{(-1)**i*14:.1f},-12 {(-1)**i*2+3:.1f},-22" for i in range(5))
    P(sm, 1.0, .55)

# ---- moitas de alecrim: hastes com folhas-agulha ----
def ramo(x, y, ang, L, s=1.0, flores=0):
    pts = []
    bend = (random.random() - .5) * .6
    n = max(6, int(L / (5.5 * s)))
    for i in range(n + 1):
        t = i / n
        a = ang + bend * t * t
        if i == 0: px, py = x, y
        else: px, py = pts[-1][0] + math.cos(a) * L / n, pts[-1][1] + math.sin(a) * L / n
        pts.append((px, py))
    P(poly(pts), 1.2 * s, .95)
    for i in range(1, n + 1):
        px, py = pts[i]
        t = i / n
        a = ang + bend * t * t
        for side in (-1, 1):
            if random.random() < .12: continue
            leaf = (11 + random.random() * 6) * (1 - .55 * t) * s
            la = a + side * (0.35 + .3 * random.random())
            mx, my = px + math.cos(la) * leaf * .55, py + math.sin(la) * leaf * .55
            ex, ey = px + math.cos(la - side*.12) * leaf, py + math.sin(la - side*.12) * leaf
            P(f"M{px:.1f},{py:.1f} Q{mx:.1f},{my:.1f} {ex:.1f},{ey:.1f}", .8 * s, .85)
    for k in range(flores):
        i = random.randint(n // 3, n)
        px, py = pts[i]
        r = 3.2 * s
        ox = px + (random.random() - .5) * 12 * s; oy = py + (random.random() - .5) * 12 * s
        for p in range(5):
            aa = p * 2 * math.pi / 5
            P(f"M{ox:.1f},{oy:.1f} l{math.cos(aa)*r:.1f},{math.sin(aa)*r:.1f}", .9 * s, .8)

def moita(x, y, r, s=1.0, flores=0):
    k = int(16 + r / 5)
    for i in range(k):
        a = -math.pi / 2 + (i / (k - 1) - .5) * 1.9 + (random.random() - .5) * .2
        ramo(x + (random.random() - .5) * r * .3, y, a, r * (.6 + .45 * random.random()), s, flores)
    # sombra no chão
    P(f"M{x-r*.7:.1f},{y+3:.1f} q{r*.7:.1f},8 {r*1.4:.1f},0", .9, .6)

# composição -------------------------------------------------------------
# araucárias ao fundo, distribuídas
for ax, hgt in ((180, 300), (430, 210), (1640, 330), (1830, 240), (2350, 280)):
    araucaria(ax, ridge_y(mid, ax) + 10, hgt, hgt / 300)
casa(1180, ridge_y(mid, 1250) + 18, 160, 82)

# cerca de madeira na linha da colina média
fy = lambda x: ridge_y(mid, x) + 46
for x in range(560, 1120, 46):
    P(f"M{x:.1f},{fy(x):.1f} l0,-34", 1.3)
P(poly([(x, fy(x) - 26) for x in range(560, 1121, 20)]), 1.0, .9)
P(poly([(x, fy(x) - 12) for x in range(560, 1121, 20)]), 1.0, .9)

# canteiros: fileiras em perspectiva (meio da imagem)
for row, (yb, sc, count) in enumerate(((750, .5, 24), (820, .7, 19), (910, .88, 15), (1030, 1.1, 11))):
    for i in range(count):
        x = 80 + (W - 160) * (i + .5 * (row % 2)) / count + random.uniform(-14, 14)
        if row < 2 and 1120 < x < 1380:  # deixa a casa visível
            continue
        moita(x, yb + random.uniform(-6, 6), 86 * sc + random.random() * 18 * sc, sc, flores=2 if row == 2 else 0)
    # sulco de terra entre fileiras
    P(poly([(x, yb + 22 * sc + 4 * math.sin(x * .01)) for x in range(-20, W + 21, 40)]), .8, .5)

# primeiro plano: ramos grandes saindo das bordas de baixo
for (x, a, L) in ((-10, -1.05, 420), (40, -1.25, 360), (120, -1.4, 300), (W + 10, -2.1, 430), (W - 50, -1.9, 360), (W - 140, -1.75, 280)):
    ramo(x, H + 10, a, L, 2.6, flores=7)

# pontilhado de terra nas fileiras
for _ in range(2600):
    x = random.uniform(0, W); y = random.uniform(700, H)
    if random.random() < .5:
        P(f"M{x:.1f},{y:.1f} l1.2,0.6", 1.0, .45)
# pássaros
for (bx, by, s) in ((900, 300, 1), (960, 330, .8), (1010, 290, .7), (2050, 380, .9)):
    P(f"M{bx:.1f},{by:.1f} q{8*s:.1f},{-8*s:.1f} {16*s:.1f},0 q{8*s:.1f},{-8*s:.1f} {16*s:.1f},0", 1.1, .8)

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
       + "".join(out) + "</svg>")
open("/home/claude/alecrim/toile.svg", "w").write(svg)
print(len(svg) // 1024, "KB", len(out), "paths")

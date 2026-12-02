"""Gravuras das 5 plantas (traço único, cor via currentColor) para a seção do frasco.
Cada uma num viewBox 0 0 200 200, centrada, traço fino com hachura."""
import math, random, json
random.seed(14)

def f(v): return f"{v:.1f}"
def line(x1, y1, x2, y2, w=1.2, op=1):
    return f'<path d="M{f(x1)},{f(y1)} L{f(x2)},{f(y2)}" stroke-width="{w}" opacity="{op}"/>'
def path(d, w=1.4, op=1, fill="none"):
    return f'<path d="{d}" stroke-width="{w}" opacity="{op}" fill="{fill}"/>'

def petal(cx, cy, ang, r0, r1, wid, w=1.2, hatch=2):
    """pétala alongada de r0 a r1 na direção ang, com veios"""
    ca, sa = math.cos(ang), math.sin(ang)
    px, py = -sa, ca
    bx, by = cx + ca * r0, cy + sa * r0
    tx, ty = cx + ca * r1, cy + sa * r1
    mx, my = cx + ca * (r0 + (r1 - r0) * .55), cy + sa * (r0 + (r1 - r0) * .55)
    d = (f"M{f(bx)},{f(by)} Q{f(mx + px*wid)},{f(my + py*wid)} {f(tx)},{f(ty)} "
         f"Q{f(mx - px*wid)},{f(my - py*wid)} {f(bx)},{f(by)}")
    out = [path(d, w)]
    for k in range(hatch):
        o = (k - (hatch - 1) / 2) * wid * .45
        sx, sy = bx + px*o*.3 + ca*3, by + py*o*.3 + sa*3
        ex, ey = mx + px*o + ca*(r1-r0)*.25, my + py*o + sa*(r1-r0)*.25
        out.append(line(sx, sy, ex, ey, .7, .7))
    return out

def stem(x1, y1, x2, y2, bend=10, w=1.6):
    mx, my = (x1+x2)/2 + bend, (y1+y2)/2
    return path(f"M{f(x1)},{f(y1)} Q{f(mx)},{f(my)} {f(x2)},{f(y2)}", w)

def leaf(x, y, ang, L, W, w=1.2):
    ca, sa = math.cos(ang), math.sin(ang); px, py = -sa, ca
    tx, ty = x + ca*L, y + sa*L; mx, my = x + ca*L*.5, y + sa*L*.5
    out = [path(f"M{f(x)},{f(y)} Q{f(mx+px*W)},{f(my+py*W)} {f(tx)},{f(ty)} Q{f(mx-px*W)},{f(my-py*W)} {f(x)},{f(y)}", w)]
    out.append(line(x, y, tx, ty, .7, .8))
    for k in range(1, 6):
        t = k / 6; cx, cy = x + ca*L*t, y + sa*L*t
        for s in (-1, 1):
            out.append(line(cx, cy, cx + (ca*.5 + px*s)*W*.7*(1-t*.5), cy + (sa*.5 + py*s)*W*.7*(1-t*.5), .6, .6))
    return out

def girassol():
    o = []; cx, cy = 100, 82
    for i in range(22):
        a = i / 22 * 2*math.pi + random.uniform(-.05, .05)
        o += petal(cx, cy, a, 26, 62 + random.uniform(-5, 4), 9, 1.1)
    o.append(path(f"M{cx-27},{cy} a27,27 0 1,0 54,0 a27,27 0 1,0 -54,0", 1.6))
    # sementes em espiral (fibonacci)
    for k in range(140):
        r = 2.1 * math.sqrt(k); a = k * 2.39996
        if r > 25: break
        x, y = cx + r*math.cos(a), cy + r*math.sin(a)
        o.append(path(f"M{f(x)},{f(y)} m-.9,0 a.9,.9 0 1,0 1.8,0 a.9,.9 0 1,0 -1.8,0", .8, .9))
    o.append(stem(cx, cy+28, cx-4, 198, 6, 2))
    o += leaf(cx-2, 160, math.radians(200), 44, 13)
    o += leaf(cx-2, 178, math.radians(-25), 40, 12)
    return o

def calendula():
    o = []; cx, cy = 100, 78
    for layer, (n, r0, r1, wd) in enumerate(((26, 14, 52, 6), (20, 10, 36, 5))):
        for i in range(n):
            a = (i + layer*.5) / n * 2*math.pi
            o += petal(cx, cy, a, r0, r1 + random.uniform(-4, 3), wd, 1, 1)
    o.append(path(f"M{cx-13},{cy} a13,13 0 1,0 26,0 a13,13 0 1,0 -26,0", 1.4))
    for k in range(40):
        a = random.uniform(0, 2*math.pi); r = random.uniform(0, 11)
        o.append(line(cx+r*math.cos(a), cy+r*math.sin(a), cx+r*math.cos(a)+1.2, cy+r*math.sin(a)+1, .8, .8))
    o.append(stem(cx, cy+15, cx+6, 198, -8, 1.8))
    o += leaf(cx+3, 150, math.radians(-20), 46, 11)
    o += leaf(cx+5, 176, math.radians(205), 40, 10)
    # botão fechado
    o.append(stem(cx+4, 130, 150, 104, -6, 1.3))
    o.append(path("M150,104 q-6,-14 0,-22 q6,8 0,22 M150,104 q-10,-8 -8,-18 M150,104 q10,-8 8,-18", 1.1))
    return o

def camomila():
    o = []
    for (cx, cy, s, sx) in ((86, 70, 1, 96), (138, 98, .78, 120), (58, 118, .7, 92)):
        for i in range(18):
            a = i / 18 * 2*math.pi
            o += petal(cx, cy, a, 9*s, 34*s, 5*s, 1, 1)
        o.append(path(f"M{f(cx-10*s)},{f(cy)} a{f(10*s)},{f(9*s)} 0 1,0 {f(20*s)},0 a{f(10*s)},{f(9*s)} 0 1,0 {f(-20*s)},0", 1.3))
        for k in range(22):
            a = random.uniform(0, 2*math.pi); r = random.uniform(0, 8*s)
            o.append(line(cx+r*math.cos(a), cy+r*math.sin(a), cx+r*math.cos(a)+.9, cy+r*math.sin(a)+.9, .8, .85))
        o.append(stem(cx, cy+9*s, sx, 198, (sx-cx)*.3+6, 1.3))
    # folhas finas e recortadas
    for (x, y, a) in ((96, 168, 200), (100, 182, -30), (92, 150, -40)):
        ang = math.radians(a)
        for k in range(6):
            t = k/6; px, py = x + math.cos(ang)*30*t, y + math.sin(ang)*30*t
            o.append(line(px, py, px + math.cos(ang-.9)*10*(1-t*.5), py + math.sin(ang-.9)*10*(1-t*.5), .8))
            o.append(line(px, py, px + math.cos(ang+.9)*10*(1-t*.5), py + math.sin(ang+.9)*10*(1-t*.5), .8))
        o.append(line(x, y, x+math.cos(ang)*30, y+math.sin(ang)*30, 1))
    return o

def alecrim():
    o = []
    def ramo(x, y, ang, L, s=1.0, flores=0):
        pts = []; bend = random.uniform(-.25, .25); n = int(L / 7)
        for i in range(n+1):
            t = i/n; a = ang + bend*t*t
            if i == 0: px, py = x, y
            else: px, py = pts[-1][0] + math.cos(a)*L/n, pts[-1][1] + math.sin(a)*L/n
            pts.append((px, py))
        out = [path("M" + " L".join(f"{f(a)},{f(b)}" for a, b in pts), 1.4*s)]
        for i in range(1, n+1):
            px, py = pts[i]; t = i/n; a = ang + bend*t*t
            for side in (-1, 1):
                lf = (15 + random.uniform(0, 5)) * (1 - .5*t) * s
                la = a + side*(.75 + random.uniform(0, .3))
                mx, my = px + math.cos(la)*lf*.55, py + math.sin(la)*lf*.55
                ex, ey = px + math.cos(la - side*.12)*lf, py + math.sin(la - side*.12)*lf
                out.append(path(f"M{f(px)},{f(py)} Q{f(mx)},{f(my)} {f(ex)},{f(ey)}", .9*s))
        for k in range(flores):
            i = random.randint(n//2, n); px, py = pts[i]
            ox, oy = px + random.uniform(-9, 9), py + random.uniform(-9, 9)
            for p in range(5):
                aa = p*2*math.pi/5
                out.append(path(f"M{f(ox)},{f(oy)} q{f(math.cos(aa)*4)},{f(math.sin(aa)*4-2)} {f(math.cos(aa)*5)},{f(math.sin(aa)*5)}", .9))
        return out
    o += ramo(98, 198, math.radians(-92), 180, 1, 4)
    o += ramo(98, 170, math.radians(-125), 90, .8, 2)
    o += ramo(100, 150, math.radians(-55), 80, .8, 2)
    return o

def aloe():
    o = []; cx, base = 100, 196
    leaves = [(-100, 150, 22), (-80, 168, 20), (-62, 140, 18), (-118, 140, 18), (-138, 118, 16), (-42, 116, 16), (-92, 110, 14)]
    for ang_d, L, W in leaves:
        ang = math.radians(ang_d); ca, sa = math.cos(ang), math.sin(ang); px, py = -sa, ca
        bx1, by1 = cx + px*W*.5, base + py*W*.5; bx2, by2 = cx - px*W*.5, base - py*W*.5
        tx, ty = cx + ca*L, base + sa*L
        curv = 10 * (1 if ang_d > -90 else -1)
        d = (f"M{f(bx1)},{f(by1)} Q{f(cx+ca*L*.55+px*(W*.5)+px*curv*.3)},{f(base+sa*L*.55+py*(W*.5))} {f(tx)},{f(ty)} "
             f"Q{f(cx+ca*L*.55-px*(W*.5))},{f(base+sa*L*.55-py*(W*.5))} {f(bx2)},{f(by2)}")
        o.append(path(d, 1.3))
        o.append(line(cx, base, tx - ca*8, ty - sa*8, .7, .7))
        # dentes na borda
        for k in range(1, 9):
            t = k/9; w = W*.5*(1-t)
            for s in (-1, 1):
                ex, ey = cx + ca*L*t + px*w*s, base + sa*L*t + py*w*s
                o.append(line(ex, ey, ex + (px*s*2.6 + ca*2), ey + (py*s*2.6 + sa*2), .8))
        # manchinhas
        for k in range(6):
            t = random.uniform(.15, .7)
            ex, ey = cx + ca*L*t + px*random.uniform(-W*.25, W*.25)*(1-t), base + sa*L*t + py*random.uniform(-W*.25, W*.25)*(1-t)
            o.append(line(ex, ey, ex+ca*2.4, ey+sa*2.4, 1.1, .6))
    o.append(path(f"M{cx-36},{base} q36,8 72,0", 1.1, .7))
    return o


def karite():
    o = []; cx, cy = 100, 92
    o.append(stem(100, 198, 100, cy+6, 4, 2))
    for i in range(9):
        a = math.radians(-90 + (i - 4) * 26 + random.uniform(-5, 5))
        o += leaf(cx, cy, a, 70 + random.uniform(-10, 8), 11, 1.1)
    for (x, y) in ((84, 128), (114, 134)):
        o.append(stem(cx, cy+10, x, y-12, 3, 1))
        o.append(path(f"M{x-9},{y} a9,12 0 1,0 18,0 a9,12 0 1,0 -18,0", 1.3))
        for kk in range(5):
            o.append(line(x+3, y-8+kk*4, x+8, y-10+kk*4, .7, .7))
    return o

ILUS = {"girassol": girassol(), "calendula": calendula(), "camomila": camomila(), "alecrim": alecrim(), "aloe": aloe(), "karite": karite()}
out = {}
for k, parts in ILUS.items():
    out[k] = ('<svg viewBox="0 0 200 200" aria-hidden="true" focusable="false"><g fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">'
              + "".join(parts) + '</g></svg>')
    print(k, len(out[k]) // 1024, "KB")
json.dump(out, open("/home/claude/alecrim/gravuras.json", "w"))
# prévia
prev = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 200" width="1500" height="300" style="background:#f4f0e8;color:#5e6b4e">' + "".join(
    f'<g transform="translate({i*200} 0)" color="#5e6b4e">' + v.replace('<svg viewBox="0 0 200 200" aria-hidden="true" focusable="false">', '').replace('</svg>', '') + '</g>'
    for i, v in enumerate(out.values())) + '</svg>'
open("/home/claude/alecrim/gravuras-prev.svg", "w").write(prev.replace('currentColor', '#5e6b4e'))

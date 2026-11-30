"""Gera as imagens da Brasa Lenta em código (numpy + PIL): luz de vela, bokeh, grão, vinheta."""
import math, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
rng = random.Random(1912)
np.random.seed(1912)

AMBER = [(255, 170, 80), (255, 140, 60), (240, 120, 50), (255, 200, 120), (230, 100, 40)]


def canvas(w, h, top=(12, 8, 7), bottom=(28, 17, 13)):
    y = np.linspace(0, 1, h)[:, None, None]
    a, b = np.array(top, float), np.array(bottom, float)
    return np.broadcast_to(a * (1 - y) + b * y, (h, w, 3)).copy()


def glow(img, cx, cy, r, color, strength=1.0):
    h, w, _ = img.shape
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r
    g = np.exp(-d ** 2 * 2.2) * strength
    img += g[..., None] * np.array(color, float)


def bokeh(img, n, rmin, rmax, area=None, colors=AMBER, alpha=(.15, .55), blur=2):
    h, w, _ = img.shape
    x0, y0, x1, y1 = area or (0, 0, w, h)
    layer = Image.new("RGB", (w, h), (0, 0, 0))
    d = ImageDraw.Draw(layer)
    for _ in range(n):
        r = rng.uniform(rmin, rmax)
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        c = rng.choice(colors)
        a = rng.uniform(*alpha)
        col = tuple(int(v * a) for v in c)
        d.ellipse([x - r, y - r, x + r, y + r], fill=col)
        # aro mais claro, típico do bokeh de lente
        d.ellipse([x - r, y - r, x + r, y + r], outline=tuple(int(v * min(1, a * 1.5)) for v in c), width=max(1, int(r * .06)))
    layer = layer.filter(ImageFilter.GaussianBlur(blur))
    img += np.asarray(layer, float)


def finish(img, name, grain=7, vignette=.55, size=None, q=82):
    h, w, _ = img.shape
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    img *= (1 - vignette * np.clip(d - .35, 0, 1.2) / 1.2)[..., None]
    img += np.random.normal(0, grain, img.shape)
    # tone map suave para a luz não estourar
    img = 255 * (1 - np.exp(-np.clip(img, 0, None) / 190))
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    if size:
        im = im.resize(size, Image.LANCZOS)
    im.save(f"{OUT}/{name}.webp", "WEBP", quality=q, method=6)
    print(name, im.size)


def layer_to_np(layer):
    return np.asarray(layer, float)


# ---------- 1. HERO: salão à luz de velas, garrafas contra a luz ----------
def hero():
    w, h = 2400, 1350
    img = canvas(w, h, (10, 7, 6), (24, 14, 11))
    glow(img, w * .68, h * .42, w * .32, (200, 95, 40), 1.0)
    glow(img, w * .2, h * .8, w * .18, (160, 80, 35), .6)
    bokeh(img, 160, 14, 70, (0, 0, w, h * .75), alpha=(.08, .35), blur=6)
    bokeh(img, 40, 60, 150, (w * .35, h * .1, w, h * .7), alpha=(.08, .25), blur=14)
    # garrafas da prateleira contra a luz
    sil = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(sil)
    x = w * .42
    while x < w * .98:
        bw = rng.uniform(46, 80)
        bh = rng.uniform(220, 330)
        base = h * .62
        d.rounded_rectangle([x, base - bh, x + bw, base], radius=int(bw * .35), fill=255)
        nw = bw * .32
        d.rectangle([x + bw / 2 - nw / 2, base - bh - rng.uniform(70, 120), x + bw / 2 + nw / 2, base - bh + 30], fill=255)
        x += bw + rng.uniform(10, 40)
    d.rectangle([0, h * .62, w, h * .64], fill=255)  # prateleira
    sil = sil.filter(ImageFilter.GaussianBlur(5))
    m = np.asarray(sil, float)[..., None] / 255
    img = img * (1 - .82 * m)
    # borda de luz nas garrafas (rim light)
    rim = np.asarray(sil.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.GaussianBlur(3)), float)[..., None] / 255
    img += rim * np.array((255, 150, 70)) * 1.4
    # vela em primeiro plano, à esquerda
    glow(img, w * .16, h * .74, 70, (255, 190, 110), 2.4)
    glow(img, w * .16, h * .74, 260, (230, 110, 40), .7)
    finish(img, "hero", grain=8, vignette=.7, size=(1920, 1080))


# ---------- 2. BALCÃO de madeira com backbar ----------
def balcao():
    w, h = 2000, 1250
    img = canvas(w, h, (14, 9, 7), (20, 12, 9))
    glow(img, w * .5, h * .35, w * .45, (190, 90, 40), .9)
    bokeh(img, 90, 20, 70, (0, h * .05, w, h * .45), alpha=(.12, .45), blur=5)
    # prateleiras com garrafas
    sil = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(sil)
    for shelf_y in (h * .28, h * .48):
        x = 30
        while x < w - 30:
            bw = rng.uniform(34, 62); bh = rng.uniform(120, 190)
            d.rounded_rectangle([x, shelf_y - bh, x + bw, shelf_y], radius=int(bw * .3), fill=200)
            d.rectangle([x + bw * .35, shelf_y - bh - rng.uniform(40, 70), x + bw * .65, shelf_y - bh + 20], fill=200)
            x += bw + rng.uniform(8, 26)
        d.rectangle([0, shelf_y, w, shelf_y + 10], fill=230)
    sil = sil.filter(ImageFilter.GaussianBlur(4))
    m = np.asarray(sil, float)[..., None] / 255
    img = img * (1 - .7 * m)
    rim = np.asarray(sil.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.GaussianBlur(2)), float)[..., None] / 255
    img += rim * np.array((255, 160, 80)) * 1.2
    # tampo do balcão em perspectiva, com veio de madeira
    top = Image.new("RGB", (w, h), (0, 0, 0))
    td = ImageDraw.Draw(top)
    y0, y1 = h * .64, h
    for i in range(int(y0), h):
        t = (i - y0) / (y1 - y0)
        base = np.array((92, 44, 24)) * (1.15 - .5 * t)
        td.line([(0, i), (w, i)], fill=tuple(int(v) for v in base))
    for _ in range(220):  # veios
        y = rng.uniform(y0, h); amp = rng.uniform(2, 8); col = rng.choice([(60, 28, 14), (120, 60, 30), (70, 33, 17)])
        pts = [(x, y + amp * math.sin(x / rng.uniform(80, 200))) for x in range(0, w + 40, 40)]
        td.line(pts, fill=col, width=rng.choice([1, 2, 2, 3]))
    top = top.filter(ImageFilter.GaussianBlur(1.2))
    tnp = np.asarray(top, float)
    mask = np.zeros((h, w, 1)); mask[int(y0):] = 1
    img = img * (1 - mask) + tnp * mask
    # borda frontal do balcão + reflexos das velas no verniz
    img[int(y0):int(y0) + 6] = (190, 110, 60)
    for cx in (w * .18, w * .46, w * .79):
        glow(img, cx, y0 - 30, 26, (255, 200, 120), 2.6)
        glow(img, cx, y0 - 30, 140, (220, 110, 40), .8)
        glow(img, cx, y0 + 80, 90, (180, 90, 40), .5)  # reflexo
    finish(img, "balcao", grain=7, vignette=.6, size=(1600, 1000))


# ---------- 3. DRINKS ----------
def drink(name, liquid, glass="rocks", garnish=None):
    w, h = 1200, 1500
    img = canvas(w, h, (12, 8, 7), (22, 13, 10))
    glow(img, w * .5, h * .35, w * .55, tuple(c * .55 for c in liquid), .9)
    bokeh(img, 34, 30, 110, (0, 0, w, h * .5), alpha=(.04, .18), blur=16)
    # mesa
    img[int(h * .72):] *= .55
    img[int(h * .72):] += np.array((40, 20, 12))
    cx, base = w / 2, h * .80
    L = Image.new("RGB", (w, h), (0, 0, 0)); d = ImageDraw.Draw(L)
    M = Image.new("L", (w, h), 0); dm = ImageDraw.Draw(M)
    if glass == "rocks":
        gw, gh = 640, 600
        box = [cx - gw / 2, base - gh, cx + gw / 2, base]
        dm.rounded_rectangle(box, radius=34, fill=255)
        lvl = base - gh * .7
        for yy in range(int(lvl), int(base - 30)):
            t = (yy - lvl) / (base - 30 - lvl)
            col = tuple(int(c * (1.25 - .75 * t)) for c in liquid)
            d.line([(box[0] + 18, yy), (box[2] - 18, yy)], fill=col)
        # cubo de gelo translúcido
        d.rounded_rectangle([cx - 170, lvl - 60, cx + 150, lvl + 230], radius=30, fill=tuple(min(255, int(c * .55 + 70)) for c in liquid))
        d.line([(cx - 150, lvl - 40), (cx + 120, lvl - 40)], fill=(255, 235, 210), width=6)
        rim_y = base - gh
    else:  # taça coupe
        bowl = [cx - 380, base - 760, cx + 380, base - 380]
        dm.chord([bowl[0], bowl[1] - 300, bowl[2], bowl[3]], 0, 180, fill=255)
        dm.rectangle([cx - 12, base - 385, cx + 12, base - 14], fill=255)
        dm.ellipse([cx - 150, base - 30, cx + 150, base + 10], fill=255)
        d.chord([bowl[0] + 22, bowl[1] - 282, bowl[2] - 22, bowl[3] - 18], 0, 180, fill=liquid)
        rim_y = bowl[1] + 150 - 300 + 150
    L = L.filter(ImageFilter.GaussianBlur(3))
    Mb = M.filter(ImageFilter.GaussianBlur(2))
    m = np.asarray(Mb, float)[..., None] / 255
    liq = np.asarray(L, float)
    img = img * (1 - .55 * m) + liq * 1.15 + m * 14
    # contorno do vidro e brilho especular
    edge = np.asarray(M.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.GaussianBlur(1.5)), float)[..., None] / 255
    img += edge * np.array((255, 210, 160)) * 1.6
    hl = Image.new("L", (w, h), 0); dh = ImageDraw.Draw(hl)
    dh.rounded_rectangle([cx - 270, base - 560, cx - 236, base - 140], radius=16, fill=120)
    hl = np.asarray(hl.filter(ImageFilter.GaussianBlur(9)), float)[..., None] / 255
    img += hl * np.array((255, 225, 190)) * (m > .2) * 1.0
    if garnish == "laranja":
        glow(img, cx + 170, base - (440 if glass == "rocks" else 600), 60, (255, 130, 30), 1.6)
    if garnish == "caju":
        glow(img, cx + 240, base - 560, 55, (255, 170, 40), 1.4)
        glow(img, cx + 240, base - 560, 20, (255, 210, 120), 1.4)
    # reflexo na mesa
    glow(img, cx, base + 60, 260, tuple(c * .5 for c in liquid), .6)
    # vela ao fundo
    glow(img, w * .82, h * .5, 26, (255, 200, 120), 2.2)
    glow(img, w * .82, h * .5, 160, (220, 110, 40), .6)
    finish(img, name, grain=7, vignette=.6, size=(960, 1200))


# ---------- 4. POLAROIDS ----------
def vitrola():
    w = h = 1100
    img = canvas(w, h, (60, 32, 20), (40, 20, 13))
    glow(img, w * .3, h * .2, w * .7, (200, 110, 50), .7)
    L = Image.new("RGB", (w, h), (0, 0, 0)); d = ImageDraw.Draw(L)
    cx, cy, R = w * .48, h * .52, 430
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(16, 13, 12))
    for r in range(int(R * .36), R - 8, 5):
        g = 22 + int(10 * math.sin(r * .9))
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(g, g - 3, g - 5), width=2)
    d.ellipse([cx - 140, cy - 140, cx + 140, cy + 140], fill=(160, 40, 34))
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=(210, 200, 190))
    d.line([(w * .9, h * .1), (w * .86, h * .55), (cx + 150, cy + 120)], fill=(190, 180, 170), width=14)
    L = L.filter(ImageFilter.GaussianBlur(1.4))
    arr = np.asarray(L, float); mask = (arr.sum(-1, keepdims=True) > 0)
    img = np.where(mask, arr, img)
    # reflexo da vela no vinil
    glow(img, cx - 160, cy - 200, 120, (255, 170, 90), .9)
    img = np.asarray(Image.fromarray(np.clip(img,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3)), float)
    finish(img, "pol-vitrola", grain=8, vignette=.5, size=(800, 800))


def escada():
    w = h = 1100
    img = canvas(w, h, (16, 10, 8), (40, 22, 15))
    glow(img, w * .7, h * .2, w * .5, (230, 130, 60), 1.1)
    L = Image.new("RGB", (w, h), (0, 0, 0)); d = ImageDraw.Draw(L)
    for i in range(16):  # degraus em curva
        t = i / 15
        x0 = w * (.08 + .5 * t); y = h * (.95 - .75 * t)
        d.polygon([(x0, y), (x0 + 420 - 200 * t, y - 18), (x0 + 420 - 200 * t, y - 60), (x0, y - 46)], fill=(120 + int(80 * t), 60 + int(40 * t), 30 + int(15 * t)))
        d.line([(x0, y - 46), (x0 + 420 - 200 * t, y - 60)], fill=(230, 150, 80), width=3)
    for i in range(0, 16, 2):  # balaústres de ferro
        t = i / 15; x = w * (.08 + .5 * t); y = h * (.95 - .75 * t)
        d.line([(x + 8, y - 46), (x + 8, y - 250)], fill=(20, 12, 10), width=8)
    d.line([(w * .09, h * .95 - 250), (w * .6, h * .2 - 250)], fill=(25, 14, 11), width=14)
    L = L.filter(ImageFilter.GaussianBlur(1.5))
    arr = np.asarray(L, float); mask = (arr.sum(-1, keepdims=True) > 0)
    img = np.where(mask, arr, img)
    glow(img, w * .82, h * .12, 40, (255, 210, 140), 2)
    img = np.asarray(Image.fromarray(np.clip(img,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3)), float)
    finish(img, "pol-escada", grain=9, vignette=.55, size=(800, 800))


def mesa7():
    w = h = 1100
    img = canvas(w, h, (20, 28, 40), (30, 16, 12))
    # janela com a noite azul e luzes da cidade
    img[: int(h * .55), int(w * .45):] = np.array((22, 34, 56))
    bokeh(img, 50, 8, 30, (w * .47, 0, w, h * .5), colors=[(255, 200, 120), (255, 230, 170), (150, 180, 255)], alpha=(.2, .6), blur=4)
    img[: int(h * .55), int(w * .44):int(w * .46)] = (30, 18, 13)
    img[int(h * .26):int(h * .28), int(w * .45):] = (30, 18, 13)
    # mesa
    img[int(h * .62):] = np.array((70, 34, 20))
    glow(img, w * .32, h * .52, 36, (255, 205, 130), 2.6)  # chama
    glow(img, w * .32, h * .55, 300, (230, 120, 50), 1.0)
    L = Image.new("RGB", (w, h), (0, 0, 0)); d = ImageDraw.Draw(L)
    d.rectangle([w * .3, h * .56, w * .34, h * .66], fill=(230, 210, 180))  # vela
    d.rounded_rectangle([w * .5, h * .5, w * .6, h * .66], radius=10, fill=(150, 40, 30))  # copo de negroni
    d.rounded_rectangle([w * .63, h * .53, w * .71, h * .66], radius=10, fill=(190, 110, 40))
    L = L.filter(ImageFilter.GaussianBlur(2))
    arr = np.asarray(L, float); mask = (arr.sum(-1, keepdims=True) > 0)
    img = np.where(mask, arr * 1.1, img)
    img = np.asarray(Image.fromarray(np.clip(img,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3)), float)
    finish(img, "pol-mesa7", grain=9, vignette=.55, size=(800, 800))


def bonde():
    w = h = 1100
    img = canvas(w, h, (14, 20, 34), (34, 20, 16))
    bokeh(img, 60, 10, 40, (0, h * .1, w, h * .6), colors=[(255, 190, 110), (255, 220, 150)], alpha=(.15, .5), blur=5)
    # bonde amarelo em movimento (borrado)
    L = Image.new("RGB", (w, h), (0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle([w * .12, h * .42, w * .86, h * .74], radius=30, fill=(200, 150, 30))
    for i in range(6):
        x = w * (.16 + i * .115)
        d.rectangle([x, h * .47, x + w * .085, h * .58], fill=(255, 220, 140))
    d.rectangle([w * .1, h * .74, w * .9, h * .77], fill=(40, 25, 18))
    L = L.filter(ImageFilter.BoxBlur(0)).transform(L.size, Image.AFFINE, (1, 0, 0, 0, 1, 0))
    # borrão de movimento horizontal
    arr = np.asarray(L, float)
    k = 46
    blurred = sum(np.roll(arr, s, axis=1) for s in range(0, k, 2)) / (k / 2)
    mask = (blurred.sum(-1, keepdims=True) > 8)
    img = np.where(mask, img * .3 + blurred, img)
    img[int(h * .77):] = np.array((26, 18, 15))  # trilho/calçada
    glow(img, w * .5, h * .8, 300, (200, 140, 60), .5)
    img = np.asarray(Image.fromarray(np.clip(img,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3)), float)
    finish(img, "pol-bonde", grain=10, vignette=.55, size=(800, 800))


if __name__ == "__main__":
    hero(); balcao()
    drink("drink-negroni", (170, 30, 24), "rocks", "laranja")
    drink("drink-fitzgerald", (205, 120, 35), "coupe", "caju")
    drink("drink-oldfashioned", (150, 75, 25), "rocks", "laranja")
    escada(); vitrola(); mesa7(); bonde()

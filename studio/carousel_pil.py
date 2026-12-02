"""carousel_pil.py — cadangan carousel.py TANPA browser (Pillow saja), untuk sesi yang tidak punya Chromium.

Pemakaian: python3 studio/carousel_pil.py spec.json out_dir
Spec sama dengan carousel.py (cover/items/close, bad_label/good_label, brand/brand_mark/handle, theme, swipe_label).
Tampilan meniru carousel.py (1080x1350): header brand, angka besar, kartu "bad"/"good", penutup dengan pill Simpan/Bagikan.
Tidak mengubah carousel.py; output @naik_kelas_id tetap dibuat dengan carousel.py.
"""
import json, os, re, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1350
FD = "/usr/share/fonts/opentype/inter/"
DEF = {"--bg": "#071226", "--ink": "#F4F6FA", "--gray": "#C8D1E0", "--mute": "#8392AB", "--line": "#1A2A47",
       "--card": "#0D1C36", "--card2": "#132544", "--acc": "#F2B632", "--acc2": "#3CC7B8", "--bad": "#FF6B6B",
       "--ok": "#3DD68C"}


def F(name, size):
    return ImageFont.truetype(FD + name, size)


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def mix(a, b, t):
    return tuple(round(a[i] * (1 - t) + b[i] * t) for i in range(3))


class Slide:
    def __init__(self, T):
        self.T = T
        self.im = Image.new("RGB", (W, H), T["bg"])
        # glow
        g = Image.new("L", (W, H), 0)
        ImageDraw.Draw(g).ellipse((-300, 200, 800, 1300), fill=60)
        g = g.filter(ImageFilter.GaussianBlur(220))
        glow = Image.new("RGB", (W, H), mix(T["bg"], T["acc"], 0.55))
        self.im = Image.composite(glow, self.im, g.point(lambda v: int(v * 0.45)))
        d = ImageDraw.Draw(self.im)
        dot = mix(T["bg"], T["line"], 0.55)
        for y in range(27, H, 54):
            for x in range(27, W, 54):
                d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=dot)
        self.d = d

    # teks dengan tracking (px per huruf), digambar per karakter
    def tw(self, s, font, tr=0.0):
        return sum(font.getlength(c) for c in s) + tr * max(len(s) - 1, 0)

    def text(self, xy, s, font, fill, tr=0.0):
        x, y = xy
        for c in s:
            self.d.text((x, y), c, font=font, fill=fill)
            x += font.getlength(c) + tr
        return x


def runs(html, base, acc):
    """'Judul <span class='acc'>x</span>' -> [(kata, warna)]"""
    out = []
    for part in re.split(r"(<span class='acc'>.*?</span>)", html):
        if not part:
            continue
        m = re.match(r"<span class='acc'>(.*?)</span>", part)
        col = acc if m else base
        txt = m.group(1) if m else part
        for w in txt.split():
            out.append((w, col))
    return out


def wrap(sl, words, font, maxw, tr):
    lines, cur, cw = [], [], 0
    sp = font.getlength(" ")
    for w, c in words:
        ww = sl.tw(w, font, tr)
        add = ww if not cur else cw + sp + ww
        if cur and add > maxw:
            lines.append(cur); cur, cw = [(w, c)], ww
        else:
            cur.append((w, c)); cw = add
    if cur:
        lines.append(cur)
    return lines


def block_h(sl, words, font, maxw, lh, tr=0.0):
    return len(wrap(sl, words, font, maxw, tr)) * lh


def draw_block(sl, x, y, words, font, maxw, lh, tr=0.0, dy=0):
    sp = font.getlength(" ")
    for line in wrap(sl, words, font, maxw, tr):
        cx = x
        for w, c in line:
            cx = sl.text((cx, y + dy), w, font, c, tr) + sp
        y += lh
    return y


def icon(d, kind, x, y, s, col, wd=5):
    if kind == "x":
        d.line((x, y, x + s, y + s), fill=col, width=wd); d.line((x + s, y, x, y + s), fill=col, width=wd)
    elif kind == "v":
        d.line((x, y + s * 0.55, x + s * 0.38, y + s * 0.92, x + s, y + s * 0.1), fill=col, width=wd, joint="curve")
    elif kind == "q":
        d.text((x, y - s * 0.25), "?", font=F("Inter-Black.otf", int(s * 1.4)), fill=col)


def label_parts(lbl):
    lbl = lbl.strip()
    for ch, k in (("✕", "x"), ("×", "x"), ("✓", "v"), ("✔", "v"), ("❓", "q"), ("⚠", "q")):
        if lbl.startswith(ch):
            return k, lbl[len(ch):].strip()
    return None, lbl


def chrome(sl, i, n, B, swipe):
    T, d = sl.T, sl.d
    d.rounded_rectangle((84, 110, 128, 154), radius=11, fill=T["acc"])
    fm = F("Inter-Black.otf", 25)
    mw = fm.getlength(B["mark"])
    d.text((106 - mw / 2, 117), B["mark"], font=fm, fill=T["bg"])
    sl.text((142, 116), B["name"], F("Inter-ExtraBold.otf", 30), T["ink"], tr=3.6)
    fp = F("Inter-Bold.otf", 28)
    pg = f"{i}/{n}"
    d.text((996 - fp.getlength(pg), 117), pg, font=fp, fill=T["mute"])
    ff = F("Inter-Bold.otf", 30)
    if swipe and B["swipe"]:
        s = B["swipe"].replace("→", "").strip()
        tw = ff.getlength(s)
        x = 996 - 34 - tw
        d.text((x, 1195), s, font=ff, fill=T["acc"])
        ay = 1213
        d.line((970, ay, 994, ay), fill=T["acc"], width=4)
        d.line((983, ay - 10, 994, ay, 983, ay + 10), fill=T["acc"], width=4, joint="curve")
    elif not swipe:
        s = B["handle"]
        d.text((996 - ff.getlength(s), 1195), s, font=ff, fill=T["mute"])


def cover(sl, c, items, T):
    kf, hf, sf, tf = F("Inter-ExtraBold.otf", 32), F("InterDisplay-Black.otf", 100), F("Inter-SemiBold.otf", 40), F("Inter-Bold.otf", 36)
    maxw = 912
    hw = runs(c["title"], T["ink"], T["acc"])
    sw = runs(c.get("sub", ""), T["gray"], T["gray"])
    teaser = c.get("teaser")
    h = 40 + 22 + block_h(sl, hw, hf, maxw, 100, -3.5) + 26 + block_h(sl, sw, sf, 880, 54)
    if teaser:
        h += 40 + len(items) * 92 + (len(items) - 1) * 12
    top, bot = 155 + 40, 1180
    y = top + max(0, (bot - top - h) / 2)
    sl.text((84, y), c["kicker"].upper(), kf, T["acc2"], tr=4.5)
    y += 40 + 22
    y = draw_block(sl, 84, y, hw, hf, maxw, 100, -3.5, dy=-8)
    y += 26
    y = draw_block(sl, 84, y, sw, sf, 880, 54)
    if teaser:
        y += 40
        for k, it in enumerate(items):
            sl.d.rounded_rectangle((84, y, 996, y + 92), radius=22, fill=T["card"], outline=T["line"], width=2)
            sl.d.rounded_rectangle((114, y + 19, 168, y + 73), radius=14, fill=mix(T["card"], T["bad"], 0.18))
            nf = F("Inter-Black.otf", 30)
            num = str(k + 1)
            sl.d.text((141 - nf.getlength(num) / 2, y + 27), num, font=nf, fill=T["bad"])
            sl.d.text((192, y + 24), it["title"], font=tf, fill=T["gray"])
            y += 92 + 12


def card(sl, x0, y, lbl, text, good, T):
    tf, pf = F("Inter-ExtraBold.otf", 28), F("Inter-SemiBold.otf", 40)
    words = [(w, T["ink"] if good else T["gray"]) for w in text.split()]
    ph = block_h(sl, words, pf, 996 - x0 - 84, 54)
    hh = 38 + 34 + 16 + ph + 38
    bg = T["card2"] if good else T["card"]
    border = mix(bg, T["ok"] if good else T["bad"], 0.55 if good else 0.45)
    sl.d.rounded_rectangle((x0, y, 996, y + hh), radius=30, fill=bg, outline=border, width=2)
    k, s = label_parts(lbl)
    col = T["ok"] if good else T["bad"]
    tx = x0 + 42
    if k:
        icon(sl.d, k, tx + 2, y + 38 + 7, 18, col, 4)
        tx += 34
    sl.text((tx, y + 38), s.upper(), tf, col, tr=2.2)
    draw_block(sl, x0 + 42, y + 38 + 34 + 16, words, pf, 996 - x0 - 84, 54, dy=-4)
    return y + hh


def item_slide(sl, k, it, bl, gl, T):
    nf, hf, pf = F("InterDisplay-Black.otf", 220), F("InterDisplay-Black.otf", 74), F("Inter-SemiBold.otf", 40)
    tw = [(w, T["ink"]) for w in it["title"].split()]
    hh = block_h(sl, tw, hf, 912, 78, -2.2)

    def ch(t):
        return 38 + 34 + 16 + block_h(sl, [(w, 0) for w in t.split()], pf, 828, 54) + 38
    total = 187 + 26 + hh + 50 + ch(it["bad"]) + 26 + ch(it["good"])
    top, bot = 160, 1180
    y = top + max(0, (bot - top - total) / 2)
    sl.text((78, y - 30), f"{k + 1:02d}", nf, T["acc"], tr=-11)
    y += 187 + 26
    y = draw_block(sl, 84, y, tw, hf, 912, 78, -2.2, dy=-6)
    y += 50
    y = card(sl, 84, y, bl, it["bad"], False, T)
    y += 26
    card(sl, 84, y, gl, it["good"], True, T)


def close_slide(sl, cl, T):
    hf, sf, pf = F("InterDisplay-Black.otf", 96), F("Inter-SemiBold.otf", 40), F("Inter-ExtraBold.otf", 40)
    hw = runs(cl["title"], T["ink"], T["acc"])
    sw = runs(cl.get("sub", ""), T["gray"], T["gray"])
    h = block_h(sl, hw, hf, 912, 96, -3.3) + 40 + block_h(sl, sw, sf, 880, 54) + 56 + 100
    top, bot = 160, 1180
    y = top + max(0, (bot - top - h) / 2)
    y = draw_block(sl, 84, y, hw, hf, 912, 96, -3.3, dy=-8)
    y += 40
    y = draw_block(sl, 84, y, sw, sf, 880, 54)
    y += 56
    # pill Simpan (ikon bookmark)
    w1 = 38 + 26 + 14 + pf.getlength("Simpan") + 38
    sl.d.rounded_rectangle((84, y, 84 + w1, y + 100), radius=24, fill=T["acc"])
    bx, by = 84 + 38, y + 34
    sl.d.polygon([(bx, by), (bx + 24, by), (bx + 24, by + 34), (bx + 12, by + 24), (bx, by + 34)], fill=T["bg"])
    sl.d.text((bx + 26 + 14, y + 25), "Simpan", font=pf, fill=T["bg"])
    x2 = 84 + w1 + 24
    w2 = 38 + 26 + 14 + pf.getlength("Bagikan") + 38
    sl.d.rounded_rectangle((x2, y, x2 + w2, y + 100), radius=24, outline=T["acc2"], width=2)
    ax, ay = x2 + 38, y + 36
    sl.d.line((ax, ay + 26, ax + 26, ay), fill=T["acc2"], width=5)
    sl.d.line((ax + 8, ay, ax + 26, ay, ax + 26, ay + 18), fill=T["acc2"], width=5, joint="curve")
    sl.d.text((ax + 26 + 14, y + 25), "Bagikan", font=pf, fill=T["acc2"])


def theme(spec):
    t = dict(DEF)
    th = spec.get("theme")
    if isinstance(th, str):
        th = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tema_pemda.json")))[th]
    if th:
        t.update(th)
    return {k[2:]: rgb(v) for k, v in t.items() if v.startswith("#")}


def render(spec, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    T = theme(spec)
    B = {"name": spec.get("brand", "NAIK KELAS HQ"), "mark": spec.get("brand_mark", "N"),
         "handle": spec.get("handle", "naikkelashq"), "swipe": spec.get("swipe_label", "Geser →")}
    items = spec["items"]; n = len(items) + 2
    bl = spec.get("bad_label", "✕ Yang sering terjadi"); gl = spec.get("good_label", "✓ Lakukan ini")
    paths = []

    def save(sl, i):
        f = os.path.join(out_dir, f'{spec["slug"]}-{i:02d}.jpg')
        sl.im.save(f, "JPEG", quality=92); paths.append(f)

    sl = Slide(T); chrome(sl, 1, n, B, True); cover(sl, spec["cover"], items, T); save(sl, 1)
    for k, it in enumerate(items):
        sl = Slide(T); chrome(sl, k + 2, n, B, True); item_slide(sl, k, it, bl, gl, T); save(sl, k + 2)
    sl = Slide(T); chrome(sl, n, n, B, False); close_slide(sl, spec["close"], T); save(sl, n)
    print("\n".join(paths))


if __name__ == "__main__":
    render(json.load(open(sys.argv[1])), sys.argv[2])

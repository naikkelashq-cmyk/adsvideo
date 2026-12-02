"""reels.py — Reels karakter motion graphic (9:16, tanpa voice-over; audio = lagu IG dari Repliz).

Pakai:  python3 reels.py spec.json proj_dir      -> menulis proj_dir/index.html (+assets)
Render: cd proj_dir && npx hyperframes render -o renders/final.mp4

spec = {
  "brand": "pemda" | "nkhq",
  "scenes": [
    {"type":"hook",    "bg":"kantor_keuangan", "char":"bendahara", "mood":"sad",
                       "kicker":"BENDAHARA SKPD", "title":"SPJ balik lagi <b>untuk ketiga kalinya</b>", "papers":true},
    {"type":"dialog",  "bg":"ruang_rapat", "left":{"char":"verifikator","mood":"happy"}, "right":{"char":"pptk","mood":"sad"},
                       "lines":[{"who":"left","text":"..."},{"who":"right","text":"..."}]},
    {"type":"point",   "bg":"kantor_keuangan", "char":"bendahara", "num":"01", "title":"...", "text":"..."},
    {"type":"compare", "bg":"...", "char":"...", "bad":"...", "good":"...", "bad_label":"✕ Biasanya", "good_label":"✓ Lebih aman"},
    {"type":"checklist","bg":"...", "char":"...", "title":"...", "items":["...","...","..."]},
    {"type":"doc",     "bg":"...", "char":"...", "doc_title":"SPJ GU Desember", "rows":["Kuitansi","Nota","BAST"], "stamp":"LOLOS", "good":true},
    {"type":"cta",     "bg":"kantor_dinas_luar", "chars":["bendahara","ppk","pptk"], "title":"Simpan buat pegangan", "sub":"Follow untuk tips tiap hari"}
  ]
}
Setiap scene boleh "dur" (detik). Kalau tidak diisi, dihitung dari jumlah kata (≈ waktu baca).
Nama karakter: lihat art.PROFESI. Nama latar: lihat art.BG.
"""
import json, os, re, shutil, sys, glob

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import char, BG, PROFESI  # noqa: E402

BRANDS = {
    "pemda": dict(name="PEMDA NAIK KELAS", handle="@pemdanaikkelas", dark="#0B1B3A", acc="#E3B341", acc2="#1F3A6B", ok="#14915A", bad="#C8402F"),
    "nkhq":  dict(name="NAIK KELAS HQ", handle="@naik_kelas_id", dark="#071226", acc="#F2B632", acc2="#157A6E", ok="#2E8B57", bad="#E0533D"),
}

FEET = 1640          # garis kaki karakter (px)
CH_W, CH_H = 300, 720


def words(s):
    return len(re.sub(r"<[^>]+>", " ", s or "").split())


def auto_dur(sc):
    t = sc.get("type")
    txt = " ".join(str(sc.get(k, "")) for k in ("kicker", "title", "text", "bad", "good", "sub", "doc_title", "name"))
    txt += " " + " ".join(sc.get("items", []) + sc.get("rows", []) + sc.get("bullets", []) + [l["text"] for l in sc.get("lines", [])])
    base = {"hook": 2.2, "dialog": 1.6, "point": 1.6, "compare": 2.4, "checklist": 2.0, "doc": 2.6, "cta": 2.4, "product": 3.0}.get(t, 2.0)
    return round(min(9.0, max(3.2, base + words(txt) * 0.30)), 2)


def split_sent(t):
    return [x.strip() for x in re.split(r"(?<=[.?!])\s+", t.strip()) if x.strip()]


class R:
    def __init__(self, spec, voice_dir=None):
        self.spec = spec
        self.voice_dir = voice_dir
        self.W = None
        if voice_dir:
            d = json.load(open(os.path.join(voice_dir, "words.json")))
            self.W = d["words"] if isinstance(d, dict) else d
        self.b = BRANDS[spec.get("brand", "pemda")]
        self.html, self.js, self.css = [], [], []
        self.t = 0.0
        self.n = 0
        self.assets = []

    # ---------- util ----------
    def uid(self, p):
        self.n += 1
        return f"{p}{self.n}"

    def person(self, nama, x, scale=1.0, mood="happy", flip=False):
        cid = self.uid("ch")
        top = FEET - CH_H
        fl = "scaleX(-1) " if flip else ""
        svg = char(cid, nama, mood=mood)
        return cid, (f'<div class="cw" id="w{cid}" style="left:{x}px;top:{top}px;transform:{fl}scale({scale})">{svg}</div>')

    def life(self, cid, t0, t1, amp=6):
        """bernapas + kedip selama scene."""
        d = max(0.5, t1 - t0)
        n = max(1, int(d / 0.9))
        js = f'tl.to("#{cid} .bob",{{y:-{amp},duration:.45,yoyo:true,repeat:{n*2-1},ease:"sine.inOut"}},{t0:.2f});'
        k = t0 + 1.1
        while k < t1 - 0.3:
            js += f'tl.to("#{cid} .eyes",{{scaleY:.12,transformOrigin:"50% 50%",duration:.07,yoyo:true,repeat:1}},{k:.2f});'
            k += 2.3
        return js

    def to_happy(self, cid, t):
        return (f'tl.to("#{cid} .m-sad",{{opacity:0,duration:.15}},{t:.2f});'
                f'tl.to("#{cid} .m-hap",{{opacity:1,duration:.15}},{t:.2f});'
                f'tl.to("#{cid} .bob",{{y:-40,duration:.18,yoyo:true,repeat:1,ease:"power2.out"}},{t:.2f});')

    def to_sad(self, cid, t):
        return (f'tl.to("#{cid} .m-hap",{{opacity:0,duration:.15}},{t:.2f});'
                f'tl.to("#{cid} .m-sad",{{opacity:1,duration:.15}},{t:.2f});'
                f'tl.from("#{cid} .sweat",{{y:-16,opacity:0,duration:.4}},{t:.2f});')

    def wave(self, cid, t, side="R", times=2):
        o = "234 290" if side == "R" else "66 290"
        rot = -150 if side == "R" else 150
        return (f'tl.to("#{cid} .arm{side}",{{rotation:{rot},svgOrigin:"{o}",duration:.25}},{t:.2f});'
                f'tl.to("#{cid} .arm{side}",{{rotation:{rot+25 if side=="R" else rot-25},svgOrigin:"{o}",duration:.18,yoyo:true,repeat:{times*2-1}}},{t+.25:.2f});'
                f'tl.to("#{cid} .arm{side}",{{rotation:0,svgOrigin:"{o}",duration:.25}},{t+.25+.18*times*2:.2f});')

    def point_up(self, cid, t, hold=1.2, side="R"):
        o = "234 290" if side == "R" else "66 290"
        rot = -120 if side == "R" else 120
        return (f'tl.to("#{cid} .arm{side}",{{rotation:{rot},svgOrigin:"{o}",duration:.28,ease:"back.out(2)"}},{t:.2f});'
                f'tl.to("#{cid} .arm{side}",{{rotation:0,svgOrigin:"{o}",duration:.3}},{t+hold:.2f});')

    def enter(self, cid, t, frm="right"):
        dx = {"right": 900, "left": -900}.get(frm)
        if dx is None:
            return f'tl.from("#w{cid}",{{y:900,duration:.5,ease:"back.out(1.2)"}},{t:.2f});'
        return (f'tl.from("#w{cid}",{{x:{dx},duration:.9,ease:"power2.out"}},{t:.2f});'
                f'tl.to("#{cid} .bob",{{y:-16,duration:.15,yoyo:true,repeat:5,ease:"sine.inOut"}},{t:.2f});')

    def add_scene(self, sid, dur, inner, cls="", trans="slide"):
        a = round(self.t, 2)
        last = len(self.html) + 1 == len(self.spec["scenes"])
        hold = dur if last else round(dur + 0.6, 2)   # tumpang tindih supaya transisi tidak menampilkan layar kosong
        self.html.append(f'<div id="{sid}" class="sc clip {cls}" data-start="{a}" data-duration="{hold}" data-track-index="0">{inner}</div>')
        if a > 0:
            if trans == "slide":
                self.js.append(f'tl.from("#{sid}",{{x:1080,duration:.38,ease:"power3.out"}},{a:.2f});')
            elif trans == "circle":
                self.js.append(f'tl.from("#{sid}",{{clipPath:"circle(0% at 50% 55%)",duration:.45,ease:"power2.in"}},{a:.2f});')
            else:
                self.js.append(f'tl.from("#{sid}",{{y:1920,duration:.4,ease:"power3.out"}},{a:.2f});')
        return a

    def bgsvg(self, name, sid):
        return f'<div class="bgw">{BG[name](sid)}</div>'

    # ---------- tipe scene ----------
    def s_hook(self, sc, sid, dur):
        cid, cw = self.person(sc["char"], 390, 1.12, sc.get("mood", "sad"))
        inner = self.bgsvg(sc["bg"], sid)
        papers = ""
        if sc.get("papers"):
            for i in range(6):
                papers += (f'<div class="paper" id="{sid}p{i}" style="left:{120+i*150}px;top:{980+(i%2)*120}px;transform:rotate({(-1)**i*14}deg)">'
                           '<i></i><i></i><i></i></div>')
        inner += papers + cw
        inner += (f'<div class="tcard" id="{sid}c"><div class="kick" id="{sid}k">{sc.get("kicker","")}</div>'
                  f'<div class="ttl" id="{sid}t">{sc["title"]}</div></div>')
        a = self.add_scene(sid, dur, inner, trans=sc.get("trans", "circle"))
        js = (f'tl.from("#{sid}c",{{y:-260,opacity:0,duration:.5,ease:"back.out(1.5)"}},{a+.15:.2f});'
              f'tl.from("#{sid}k",{{scale:0,duration:.3,ease:"back.out(3)"}},{a+.45:.2f});'
              f'tl.from("#{sid}t b",{{color:"#10231A",duration:.3}},{a+1.0:.2f});'
              + self.enter(cid, a + .2, "up") + self.life(cid, a + .8, a + dur))
        if sc.get("papers"):
            js += f'tl.from("#{sid} .paper",{{y:-900,rotation:180,opacity:0,duration:.7,stagger:.12,ease:"bounce.out"}},{a+.6:.2f});'
            js += f'tl.to("#{sid} .paper",{{y:"-=24",duration:.6,yoyo:true,repeat:{int(dur)},ease:"sine.inOut",stagger:.1}},{a+1.6:.2f});'
        if sc.get("mood", "sad") == "sad":
            js += f'tl.to("#w{cid}",{{x:"+=10",duration:.07,yoyo:true,repeat:7}},{a+1.2:.2f});'
        self.js.append(js)

    def s_dialog(self, sc, sid, dur):
        L, Rr = sc["left"], sc["right"]
        c1, w1 = self.person(L["char"], 40, 1.0, L.get("mood", "happy"))
        c2, w2 = self.person(Rr["char"], 740, 1.0, Rr.get("mood", "happy"))
        inner = self.bgsvg(sc["bg"], sid) + w1 + w2
        lines = sc["lines"]
        for i, ln in enumerate(lines):
            side = "l" if ln["who"] == "left" else "r"
            inner += f'<div class="bub {side}" id="{sid}b{i}" style="top:{290 + i*250}px"><span class="who">{PRETTY.get((L if side=="l" else Rr)["char"], "")}</span>{ln["text"]}</div>'
        a = self.add_scene(sid, dur, inner, trans=sc.get("trans", "slide"))
        js = self.enter(c1, a + .1, "left") + self.enter(c2, a + .25, "right")
        js += self.life(c1, a + 1.0, a + dur) + self.life(c2, a + 1.1, a + dur)
        slot = (dur - 1.0) / max(1, len(lines))
        for i, ln in enumerate(lines):
            t = a + 0.9 + i * slot
            org = "15% 100%" if ln["who"] == "left" else "85% 100%"
            js += f'tl.from("#{sid}b{i}",{{scale:.2,opacity:0,transformOrigin:"{org}",duration:.35,ease:"back.out(2)"}},{t:.2f});'
            if i < len(lines) - 1:
                js += f'tl.to("#{sid}b{i}",{{opacity:.6,duration:.25}},{t+slot-.15:.2f});'
            who = c1 if ln["who"] == "left" else c2
            js += f'tl.to("#{who} .bob",{{y:-14,duration:.14,yoyo:true,repeat:3}},{t:.2f});'
            if ln.get("mood") == "happy":
                js += self.to_happy(who, t + .2)
            elif ln.get("mood") == "sad":
                js += self.to_sad(who, t + .2)
        self.js.append(js)

    def s_point(self, sc, sid, dur):
        cid, cw = self.person(sc["char"], 640, 1.05, sc.get("mood", "happy"))
        inner = self.bgsvg(sc["bg"], sid) + cw
        inner += (f'<div class="pcard" id="{sid}c"><div class="num" id="{sid}n">{sc.get("num","")}</div>'
                  f'<div class="pt">{sc["title"]}</div><div class="px">{sc.get("text","")}</div></div>')
        a = self.add_scene(sid, dur, inner, trans=sc.get("trans", "slide"))
        js = (f'tl.from("#{sid}c",{{x:-700,opacity:0,duration:.5,ease:"power3.out"}},{a+.2:.2f});'
              f'tl.from("#{sid}n",{{scale:3,opacity:0,duration:.4,ease:"power4.in"}},{a+.45:.2f});'
              f'tl.from("#{sid} .px",{{opacity:0,y:30,duration:.4}},{a+1.0:.2f});'
              + self.enter(cid, a + .15, "right") + self.point_up(cid, a + 1.1, 1.4, "L") + self.life(cid, a + 1.2, a + dur))
        self.js.append(js)

    def s_compare(self, sc, sid, dur):
        cid, cw = self.person(sc["char"], 390, 1.0, "sad")
        inner = self.bgsvg(sc["bg"], sid) + cw
        inner += (f'<div class="ccard bad" id="{sid}x"><div class="lab">{sc.get("bad_label","✕ Yang sering terjadi")}</div><div class="cx">{sc["bad"]}</div></div>'
                  f'<div class="ccard good" id="{sid}o"><div class="lab">{sc.get("good_label","✓ Lakukan ini")}</div><div class="cx">{sc["good"]}</div></div>')
        a = self.add_scene(sid, dur, inner, trans=sc.get("trans", "slide"))
        tg = a + dur * 0.48
        js = (f'tl.from("#{sid}x",{{y:-200,opacity:0,duration:.45,ease:"back.out(1.6)"}},{a+.2:.2f});'
              f'tl.to("#{sid}x",{{x:"+=12",duration:.06,yoyo:true,repeat:5}},{a+.8:.2f});'
              f'tl.from("#{sid}o",{{scale:.3,opacity:0,duration:.45,ease:"back.out(2)"}},{tg:.2f});'
              f'tl.to("#{sid}x",{{opacity:.45,scale:.95,duration:.3}},{tg:.2f});'
              + self.enter(cid, a + .1, "up") + self.to_happy(cid, tg + .15) + self.wave(cid, tg + .5, "R", 1)
              + self.life(cid, a + .8, a + dur))
        self.js.append(js)

    def s_checklist(self, sc, sid, dur):
        cid, cw = self.person(sc["char"], 700, 0.98, sc.get("mood", "happy"))
        items = sc["items"]
        rows = "".join(f'<div class="ck" id="{sid}i{i}"><span class="bx" id="{sid}b{i}">✓</span>{it}</div>' for i, it in enumerate(items))
        inner = self.bgsvg(sc["bg"], sid) + cw + f'<div class="lcard" id="{sid}c"><div class="lt">{sc["title"]}</div>{rows}</div>'
        a = self.add_scene(sid, dur, inner, trans=sc.get("trans", "slide"))
        js = f'tl.from("#{sid}c",{{y:-300,opacity:0,duration:.45,ease:"back.out(1.4)"}},{a+.15:.2f});' + self.enter(cid, a + .2, "right")
        slot = (dur - 1.2) / len(items)
        for i in range(len(items)):
            t = a + 0.8 + i * slot
            js += (f'tl.from("#{sid}i{i}",{{x:-60,opacity:0,duration:.3}},{t:.2f});'
                   f'tl.from("#{sid}b{i}",{{scale:0,rotation:-90,duration:.3,ease:"back.out(3)"}},{t+slot*.45:.2f});'
                   f'tl.set("#{sid}b{i}",{{className:"bx on"}},{t+slot*.45:.2f});')
        js += self.point_up(cid, a + .9, dur - 1.6, "L") + self.life(cid, a + 1.0, a + dur)
        self.js.append(js)

    def s_doc(self, sc, sid, dur):
        good = sc.get("good", True)
        cid, cw = self.person(sc["char"], 640, 1.0, "sad")
        rows = "".join(f'<div class="dr"><span>{r}</span><i></i></div>' for r in sc.get("rows", []))
        col = self.b["ok"] if good else self.b["bad"]
        inner = self.bgsvg(sc["bg"], sid) + cw
        inner += (f'<div class="dcard" id="{sid}d"><div class="dh">{sc.get("doc_title","DOKUMEN")}</div>{rows}'
                  f'<div class="stamp" id="{sid}s" style="color:{col};border-color:{col}">{sc.get("stamp","LOLOS")}</div></div>')
        if sc.get("caption"):
            inner += f'<div class="dcap" id="{sid}k">{sc["caption"]}</div>'
        a = self.add_scene(sid, dur, inner, trans=sc.get("trans", "up"))
        ts = a + dur * 0.5
        js = (f'tl.from("#{sid}d",{{y:600,rotation:-8,opacity:0,duration:.55,ease:"power3.out"}},{a+.15:.2f});'
              f'tl.from("#{sid} .dr",{{opacity:0,x:-40,duration:.25,stagger:.18}},{a+.6:.2f});'
              f'tl.from("#{sid}s",{{scale:3.2,opacity:0,duration:.28,ease:"power4.in"}},{ts:.2f});'
              f'tl.to("#{sid}d",{{x:"+=8",y:"+=6",duration:.05,yoyo:true,repeat:3}},{ts+.28:.2f});'
              + self.enter(cid, a + .2, "right") + self.life(cid, a + .9, a + dur))
        if sc.get("caption"):
            js += f'tl.from("#{sid}k",{{y:40,opacity:0,duration:.35}},{ts+.4:.2f});'
        js += self.to_happy(cid, ts + .3) + self.wave(cid, ts + .6, "L", 1) if good else self.to_sad(cid, ts + .3)
        self.js.append(js)

    def s_cta(self, sc, sid, dur):
        names = sc.get("chars", [])[:3]
        xs = {1: [390], 2: [200, 580], 3: [40, 390, 740]}[max(1, len(names))]
        inner = self.bgsvg(sc["bg"], sid)
        cids = []
        for n, x in zip(names, xs):
            c, w = self.person(n, x, 0.98, "happy")
            cids.append(c); inner += w
        inner += (f'<div class="ctac" id="{sid}c"><div class="ct">{sc.get("title","Simpan buat pegangan")}</div>'
                  f'<div class="cs">{sc.get("sub","")}</div>'
                  f'<div class="pills">' + "".join(f'<span class="pl {"a" if j==0 else "b"}" id="{sid}p{j+1}">{t}</span>' for j, t in enumerate(sc.get("pills", ["Simpan", "Follow " + self.b["handle"]]))) + '</div></div>')
        a = self.add_scene(sid, dur, inner, trans=sc.get("trans", "circle"))
        js = (f'tl.from("#{sid}c",{{y:-300,opacity:0,duration:.5,ease:"back.out(1.5)"}},{a+.2:.2f});'
              f'tl.from("#{sid} .pl",{{scale:0,duration:.35,stagger:.2,ease:"back.out(3)"}},{a+.8:.2f});'
              f'tl.to("#{sid} .pl:last-child",{{scale:1.07,duration:.35,yoyo:true,repeat:{int(dur)},ease:"sine.inOut"}},{a+1.5:.2f});')
        for i, c in enumerate(cids):
            js += f'tl.from("#w{c}",{{y:900,duration:.5,ease:"back.out(1.3)"}},{a+.25+.15*i:.2f});'
            js += self.wave(c, a + 1.0 + .25 * i, "R" if i % 2 == 0 else "L", 2) + self.life(c, a + .9, a + dur)
        self.js.append(js)

    def s_product(self, sc, sid, dur):
        """Scene promo: mockup produk + harga + 3 poin isi, karakter menunjuk.
        sc: image (path lokal jpg/png/webp), name, price ("149.000"), normal_price ("499.000" opsional),
            badge ("PROMO HARI INI" opsional), bullets [≤3], char."""
        img = f"assets/{sid}_produk.png"
        self.assets.append((sc["image"], img))
        cid, cw = self.person(sc.get("char", "bendahara"), 700, 0.92, "happy")
        bl = "".join(f'<div class="pb" id="{sid}b{i}"><span>✓</span>{b}</div>' for i, b in enumerate(sc.get("bullets", [])[:3]))
        price = ""
        if sc.get("price"):
            np_ = f'<s>Rp{sc["normal_price"]}</s>' if sc.get("normal_price") else ""
            price = f'<div class="pp" id="{sid}pp">{np_}<b>Rp{sc["price"]}</b></div>'
        badge = f'<div class="pbad" id="{sid}bd">{sc["badge"]}</div>' if sc.get("badge") else ""
        inner = (f'<div class="pglow"></div><div class="pmk" id="{sid}m"><img src="{img}"></div>{badge}'
                 f'<div class="pname" id="{sid}n">{sc["name"]}</div>{price}<div class="pbl">{bl}</div>' + cw)
        a = self.add_scene(sid, dur, inner, cls="dark", trans=sc.get("trans", "circle"))
        js = (f'tl.from("#{sid}m",{{scale:.2,rotation:-14,opacity:0,duration:.6,ease:"back.out(1.6)"}},{a+.2:.2f});'
              f'tl.to("#{sid}m",{{y:-14,duration:.9,yoyo:true,repeat:{int(dur)},ease:"sine.inOut"}},{a+.9:.2f});'
              f'tl.from("#{sid}n",{{y:40,opacity:0,duration:.35}},{a+.6:.2f});'
              f'tl.from("#{sid} .pb",{{x:-80,opacity:0,duration:.3,stagger:.35}},{a+1.1:.2f});'
              + self.enter(cid, a + .3, "right") + self.point_up(cid, a + 1.0, 1.6, "L") + self.life(cid, a + 1.0, a + dur))
        if sc.get("price"):
            js += f'tl.from("#{sid}pp",{{scale:0,duration:.4,ease:"back.out(3)"}},{a+1.0+.35*len(sc.get("bullets",[])[:3]):.2f});'
        if sc.get("badge"):
            js += f'tl.from("#{sid}bd",{{scale:2.4,opacity:0,rotation:20,duration:.35,ease:"power4.in"}},{a+.7:.2f});'
        self.js.append(js)

    # ---------- build ----------
    def vo_timing(self):
        """Durasi scene & subtitle dari words.json (urutan kata = gabungan sc['vo'])."""
        scs = self.spec["scenes"]
        k, starts, subs = 0, [], []
        for sc in scs:
            n = len(sc.get("vo", "").split())
            starts.append(self.W[min(k, len(self.W) - 1)]["start"])
            for sent in split_sent(sc.get("vo", "")):
                subs.append((sent, self.W[min(k, len(self.W) - 1)]["start"]))
                k += len(sent.split())
        starts[0] = 0.0
        end = round(self.W[-1]["end"] + 1.2, 2)
        durs = [round((starts[i + 1] if i + 1 < len(starts) else end) - max(0, starts[i] - (0 if i == 0 else 0.15)), 2) for i in range(len(starts))]
        # mulai scene 0,15 dtk sebelum kata pertamanya
        self._starts = [0.0] + [round(x - 0.15, 2) for x in starts[1:]]
        durs = [round((self._starts[i + 1] if i + 1 < len(self._starts) else end) - self._starts[i], 2) for i in range(len(self._starts))]
        self._subs = [(t, round(a, 2), round(subs[j + 1][1] - 0.05, 2) if j + 1 < len(subs) else end) for j, (t, a) in enumerate(subs)]
        return durs, end

    def build(self, out):
        durs = None
        if self.W:
            durs, _ = self.vo_timing()
        for i, sc in enumerate(self.spec["scenes"]):
            sid = f"s{i+1}"
            dur = durs[i] if durs else (sc.get("dur") or auto_dur(sc))
            if durs:
                self.t = self._starts[i]
            getattr(self, "s_" + sc["type"])(sc, sid, dur)
            self.t += dur
        END = round(self.t, 2)
        subs_html, subs_js, audio = "", "", ""
        if self.W:
            subs_html = "".join(f'<div class="vsub" id="u{j}"><span>{t}</span></div>' for j, (t, a, b) in enumerate(self._subs))
            subs_html = f'<div id="vsubs" class="clip" data-start="0" data-duration="{END}" data-track-index="3">{subs_html}</div>'
            subs_js = "".join(f'tl.set("#u{j}",{{opacity:1}},{a});' + (f'tl.set("#u{j}",{{opacity:0}},{b});' if b < END else "") for j, (t, a, b) in enumerate(self._subs))
            audio = f'<audio id="vo" data-start="0" data-duration="{END}" data-track-index="2" data-volume="1" src="assets/voice.wav"></audio>'
            os.makedirs(f"{out}/assets", exist_ok=True)
            shutil.copy(os.path.join(self.voice_dir, "voice.wav"), f"{out}/assets/voice.wav")
        b = self.b
        brand_tag = (f'<div id="brand" class="clip" data-start="0" data-duration="{END}" data-track-index="4">'
                     f'<div class="btag"><span class="bm">{b["name"][0]}</span>{b["name"]}</div></div>')
        css = CSS.replace("$DARK", b["dark"]).replace("$ACC2", b["acc2"]).replace("$ACC", b["acc"]).replace("$OK", b["ok"]).replace("$BAD", b["bad"])
        html = f'''<!doctype html><html lang="id" data-resolution="portrait"><head><meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" /><script src="assets/gsap.min.js"></script>
<style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
{chr(10).join(self.html)}
{brand_tag}
{subs_html}
{audio}
</div><script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(self.js)}
tl.from("#brand .btag",{{y:-60,opacity:0,duration:.4}},0.1);
{subs_js}
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl; tl.seek(0);
</script></body></html>'''
        os.makedirs(f"{out}/assets", exist_ok=True)
        open(f"{out}/index.html", "w").write(html)
        for src, dst in self.assets:
            from PIL import Image
            Image.open(src).convert("RGBA").save(f"{out}/{dst}")
        g = glob.glob(os.path.expanduser("~/studio-video/node_modules/gsap/dist/gsap.min.js"))
        if g:
            shutil.copy(g[0], f"{out}/assets/gsap.min.js")
        print("ok durasi", END, "detik,", len(self.spec["scenes"]), "scene")
        return END


PRETTY = {
    "bendahara": "BENDAHARA", "bendahara_batik": "BENDAHARA", "pptk": "PPTK", "ppk": "PPK", "pejabat_pengadaan": "PEJABAT PENGADAAN",
    "verifikator": "VERIFIKATOR", "kepala_dinas": "KEPALA DINAS", "pengurus_barang": "PENGURUS BARANG", "auditor": "PEMERIKSA",
    "staf_perencanaan": "PERENCANAAN", "asn_pria": "REKAN KANTOR", "perawat": "PERAWAT", "perawat_pria": "PERAWAT",
    "kepala_ruangan": "KEPALA RUANGAN", "bidan": "BIDAN", "dokter": "DOKTER", "dokter_wanita": "DOKTER", "apoteker": "APOTEKER",
    "kapus": "KEPALA PUSKESMAS", "perekam_medis": "PEREKAM MEDIS", "petugas_ppi": "IPCN", "direktur_rs": "DIREKTUR", "pasien": "PASIEN",
}

CSS = r'''
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#EEF2F5}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"Inter",sans-serif;color:#10231A}
.sc{position:absolute;inset:0;overflow:hidden;background:#EEF2F5}
.sc.dark{background:radial-gradient(circle at 50% 35%,$ACC2 0%,$DARK 70%)}
.bgw{position:absolute;inset:0}
.cw{position:absolute;width:300px;height:720px;transform-origin:50% 100%}
.chr{overflow:visible}
.btag{position:absolute;left:0;right:0;top:150px;margin:0 auto;width:max-content;display:flex;align-items:center;gap:14px;
  background:$DARK;color:#fff;font:800 28px Inter;letter-spacing:.14em;padding:12px 26px 12px 14px;border-radius:40px;box-shadow:0 8px 20px rgba(0,0,0,.18)}
.btag .bm{width:42px;height:42px;border-radius:12px;background:$ACC;color:$DARK;font:900 24px/42px Inter;text-align:center;letter-spacing:0}
/* hook */
.tcard{position:absolute;left:60px;right:60px;top:270px;background:#fff;border-radius:36px;padding:40px 44px 46px;box-shadow:0 18px 40px rgba(16,35,26,.18)}
.kick{display:inline-block;background:$DARK;color:$ACC;font:800 30px Inter;letter-spacing:.12em;padding:10px 22px;border-radius:14px;margin-bottom:22px}
.ttl{font:900 80px/1.02 "Inter Display",Inter;letter-spacing:-.03em;color:#10231A}
.ttl b{color:$BAD}
.paper{position:absolute;width:110px;height:140px;background:#fff;border:3px solid #D9D3C4;border-radius:6px;padding:22px 14px;box-shadow:0 6px 14px rgba(0,0,0,.12)}
.paper i{display:block;height:8px;border-radius:4px;background:#C9D2DA;margin-bottom:14px}
/* dialog */
.bub{position:absolute;top:300px;width:820px;background:#fff;border-radius:34px;padding:30px 38px;font:800 50px/1.15 "Inter Display",Inter;color:#10231A;box-shadow:0 14px 34px rgba(16,35,26,.16)}
.bub .who{display:block;font:800 26px Inter;letter-spacing:.1em;color:$ACC2;margin-bottom:8px}
.bub.l{left:50px}.bub.r{right:50px}
.bub.l:after,.bub.r:after{content:"";position:absolute;bottom:-34px;border:22px solid transparent;border-top:36px solid #fff;border-bottom:0}
.bub.l:after{left:90px}.bub.r:after{right:90px}
/* point */
.pcard{position:absolute;left:60px;top:280px;width:700px;background:#fff;border-radius:36px;padding:34px 40px 40px;box-shadow:0 18px 40px rgba(16,35,26,.18)}
.num{font:900 150px/0.9 "Inter Display",Inter;color:$ACC;letter-spacing:-.05em}
.pt{font:900 62px/1.05 "Inter Display",Inter;letter-spacing:-.02em;margin-top:14px}
.px{font:600 40px/1.3 Inter;color:#33483D;margin-top:18px}
/* compare */
.ccard{position:absolute;left:60px;right:60px;border-radius:32px;padding:30px 40px;background:#fff;box-shadow:0 14px 34px rgba(16,35,26,.16)}
.ccard.bad{top:270px;border:5px solid $BAD}
.ccard.good{top:600px;border:5px solid $OK;background:#F1FBF5}
.ccard .lab{font:800 30px Inter;letter-spacing:.08em;margin-bottom:10px}
.ccard.bad .lab{color:$BAD}.ccard.good .lab{color:$OK}
.ccard .cx{font:800 46px/1.18 "Inter Display",Inter;color:#10231A}
/* checklist */
.lcard{position:absolute;left:60px;top:270px;width:720px;background:#fff;border-radius:36px;padding:34px 36px 26px;box-shadow:0 18px 40px rgba(16,35,26,.18)}
.lt{font:900 54px/1.05 "Inter Display",Inter;margin-bottom:18px}
.ck{display:flex;align-items:center;gap:20px;font:700 38px/1.2 Inter;padding:16px 0;border-top:2px solid #EEF3EF}
.bx{flex:none;width:58px;height:58px;border-radius:14px;border:4px solid #C9D2DA;color:transparent;font:900 36px/50px Inter;text-align:center}
.bx.on{background:$OK;border-color:$OK;color:#fff}
/* doc */
.dcard{position:absolute;left:70px;top:280px;width:560px;background:#fff;border-radius:18px;padding:0 0 30px;box-shadow:0 18px 40px rgba(16,35,26,.22);overflow:visible}
.dh{background:$DARK;color:#fff;font:800 34px Inter;padding:24px 30px;border-radius:18px 18px 0 0}
.dr{display:flex;justify-content:space-between;align-items:center;padding:20px 30px;border-bottom:2px solid #EEF3EF;font:700 36px Inter}
.dr i{width:120px;height:12px;border-radius:6px;background:#E1E7EC}
.stamp{position:absolute;right:-40px;bottom:-40px;border:9px solid;border-radius:18px;padding:12px 26px;font:900 64px "Inter Display",Inter;transform:rotate(-12deg);background:rgba(255,255,255,.94);letter-spacing:.04em}
.dcap{position:absolute;left:60px;right:60px;top:790px;text-align:center;font:900 54px/1.1 "Inter Display",Inter;color:#fff;background:$DARK;border-radius:26px;padding:22px 30px}
/* subtitle VO */
.vsub{position:absolute;left:70px;right:70px;top:1560px;text-align:center;opacity:0}
.vsub span{background:rgba(16,35,26,.9);color:#fff;font:700 42px/1.5 Inter;padding:6px 18px;border-radius:12px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
/* product */
.pglow{position:absolute;left:140px;top:240px;width:800px;height:800px;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.35),transparent 65%)}
.pmk{position:absolute;left:190px;top:250px;width:700px;height:700px;border-radius:40px;background:#fff;box-shadow:0 30px 60px rgba(0,0,0,.35);overflow:hidden}
.pmk img{width:700px;height:700px;object-fit:contain}
.pbad{position:absolute;right:120px;top:230px;background:$BAD;color:#fff;font:900 34px Inter;padding:14px 24px;border-radius:18px;transform:rotate(8deg);box-shadow:0 10px 20px rgba(0,0,0,.25)}
.pname{position:absolute;left:60px;width:640px;top:985px;text-align:left;color:#fff;font:900 54px/1.08 "Inter Display",Inter;letter-spacing:-.02em}
.pp{position:absolute;left:60px;top:1120px;display:flex;flex-direction:column;gap:4px;color:#fff}
.pp s{font:700 34px Inter;color:#D2D6E0}.pp b{font:900 76px "Inter Display",Inter;color:$ACC}
.pbl{position:absolute;left:60px;width:620px;top:1280px;display:flex;flex-direction:column;gap:14px}
.pb{display:flex;gap:16px;align-items:center;background:rgba(255,255,255,.12);color:#fff;font:800 34px/1.15 Inter;padding:16px 22px;border-radius:18px}
.pb span{flex:none;width:44px;height:44px;border-radius:12px;background:$OK;color:#fff;font:900 28px/44px Inter;text-align:center}
/* cta */
.ctac{position:absolute;left:60px;right:60px;top:280px;background:$DARK;color:#fff;border-radius:40px;padding:44px 40px;text-align:center;box-shadow:0 18px 40px rgba(0,0,0,.25)}
.ct{font:900 78px/1.02 "Inter Display",Inter;letter-spacing:-.03em}
.cs{font:600 40px/1.3 Inter;color:#D2D6E0;margin-top:18px}
.pills{display:flex;justify-content:center;gap:20px;margin-top:34px;flex-wrap:wrap}
.pl{display:inline-block;padding:20px 32px;border-radius:24px;font:800 38px Inter}
.pl.a{background:$ACC;color:$DARK}.pl.b{border:3px solid $ACC;color:$ACC}
'''

def naskah(spec):
    """Gabungan teks VO semua scene (untuk TTS)."""
    return " ".join(sc.get("vo", "").strip() for sc in spec["scenes"] if sc.get("vo"))


if __name__ == "__main__":
    # python3 reels.py spec.json proj_dir [voice_dir]   (voice_dir berisi voice.wav + words.json)
    # python3 reels.py --naskah spec.json > naskah.txt
    if sys.argv[1] == "--naskah":
        print(naskah(json.load(open(sys.argv[2]))))
    else:
        spec = json.load(open(sys.argv[1]))
        R(spec, sys.argv[3] if len(sys.argv) > 3 else None).build(sys.argv[2])

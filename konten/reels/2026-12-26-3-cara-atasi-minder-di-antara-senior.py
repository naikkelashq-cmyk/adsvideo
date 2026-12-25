"""Konten motivasi: 3 cara atasi minder di antara rekan senior — Naik Kelas HQ."""
import sys
sys.path.insert(0, ".")
from kit import Video

words, voice, out = sys.argv[1:4]
fmt = sys.argv[4] if len(sys.argv) > 4 else "portrait"
brand = sys.argv[5] if len(sys.argv) > 5 else "nkhq"
v = Video(words, voice, out, fmt=fmt, brand=brand)
at = v.at

S = v.scenes([("s1", 0), ("s2", "Tenang"), ("s3", "Pertama"), ("s4", "Kedua"), ("s5", "Ketiga"),
              ("s6", ("Percaya", 2)), ("s7", "Simpan")])

v.css("""
  :root { --bad:#FF6464; }
  .brandhdr { position:absolute; top:120px; left:0; right:0; display:flex; justify-content:center; align-items:center; gap:16px; z-index:5; }
  .brandhdr .sq { width:46px; height:46px; border-radius:12px; background:var(--acc); color:var(--bg); font:900 26px/46px Inter; text-align:center; }
  .brandhdr span { font:800 36px Inter; letter-spacing:.12em; color:var(--ink); }
  .ppl { display:flex; align-items:flex-end; gap:34px; margin-bottom:70px; }
  .pp { display:flex; flex-direction:column; align-items:center; }
  .hd { border-radius:50%; background:var(--card2); border:4px solid var(--line); }
  .bd { border-radius:60px 60px 18px 18px; background:var(--card2); border:4px solid var(--line); margin-top:10px; }
  .pp.me .hd, .pp.me .bd { background:color-mix(in srgb, var(--acc) 35%, var(--card)); border-color:var(--acc); }
  .tg { font:800 30px Inter; color:var(--mute); margin-top:14px; letter-spacing:.06em; }
  .pp.me .tg { color:var(--acc); }
  .big3 { font:900 400px/0.9 Inter; color:var(--acc); letter-spacing:-.05em; }
  .num { display:inline-block; padding:12px 30px; border-radius:18px; background:var(--acc); color:var(--bg); font:900 40px Inter; letter-spacing:.06em; }
  .ttl { font:900 80px/1.05 Inter; letter-spacing:-.03em; margin:34px 0 50px; }
  .badgecard { width:780px; padding:40px 44px; text-align:left; display:flex; gap:30px; align-items:center; }
  .av { width:130px; height:130px; flex:none; border-radius:50%; background:color-mix(in srgb, var(--acc2) 30%, var(--card)); border:5px solid var(--acc2);
        font:900 60px/120px Inter; color:var(--acc2); text-align:center; }
  .badgecard b { font:800 48px Inter; display:block; } .badgecard small { font:600 34px Inter; color:var(--mute); }
  .tagrow { display:flex; gap:22px; margin-top:40px; }
  .tagx { padding:22px 34px; border-radius:22px; background:var(--card2); border:2px solid var(--acc2); color:var(--acc2); font:800 40px Inter; }
  .bubq { margin-top:40px; padding:26px 36px; border-radius:34px; border-bottom-left-radius:8px; background:var(--card2); font:700 42px Inter; }
  .lst { width:780px; display:flex; flex-direction:column; gap:24px; }
  .rw { display:flex; align-items:center; gap:28px; padding:30px 40px; text-align:left; }
  .rw .n { width:76px; height:76px; flex:none; border-radius:20px; background:var(--card2); color:var(--acc); font:900 40px/76px Inter; text-align:center; }
  .rw b { font:800 52px Inter; } .rw .ck { margin-left:auto; font:900 52px Inter; color:var(--ok); }
  .two { display:flex; gap:26px; width:100%; max-width:900px; }
  .col { flex:1; padding:34px 30px; text-align:center; }
  .col h4 { font:800 42px/1.15 Inter; margin-top:14px; }
  .col .ic { font:900 80px Inter; }
  .bars { display:flex; gap:34px; align-items:flex-end; height:300px; margin-top:50px; }
  .bw { display:flex; flex-direction:column; align-items:center; gap:12px; }
  .bar { width:110px; border-radius:18px 18px 8px 8px; background:var(--acc2); }
  .bl { font:700 30px Inter; color:var(--mute); }
  .cta { display:flex; gap:30px; margin-top:50px; }
  .pill { padding:26px 40px; border-radius:24px; font:800 44px Inter; }
  .pill.a { background:var(--acc); color:var(--bg); } .pill.b { background:var(--card2); border:2px solid var(--acc2); color:var(--acc2); }
  .bigbrand { font:900 100px/1 Inter; letter-spacing:-.02em; }
""")

v.overlay('<div class="brandhdr" id="hdr"><div class="sq">N</div><span>NAIK KELAS HQ</span></div>')
v.js('tl.fromTo("#hdr", {opacity:0, y:-24}, {opacity:1, y:0, duration:.6, ease:E}, 0);')

# S1 hook
def person(i, h, w, tag, me=False):
    return (f'<div class="pp{" me" if me else ""}" id="ps{i}"><div class="hd" style="width:{int(w*.62)}px;height:{int(w*.62)}px"></div>'
            f'<div class="bd" style="width:{w}px;height:{h}px"></div><div class="tg">{tag}</div></div>')
v.scene("s1", '<div class="stage"><div class="ppl">' + person(1, 300, 190, "SENIOR") + person(2, 150, 140, "KAMU", True)
        + person(3, 300, 190, "SENIOR") + '</div>'
        '<div class="h" id="t1" style="font-size:104px">Minder di antara<br><span class="acc">senior?</span></div></div>')
for i, t in enumerate([0.05, 0.25, 0.15]):
    v.js(f'tl.from("#ps{i+1}", {{opacity:0, y:80, duration:.45, ease:E}}, {t});')
v.js(f'tl.from("#t1", {{opacity:0, y:40, duration:.4, ease:E}}, {at("minder")});')
v.js(f'tl.to("#ps2", {{scale:.9, duration:.4, ease:E}}, {at("senior")});')

# S2 tenang + 3 cara
v.scene("s2", '<div class="stage"><div class="lbl" id="l2">Kamu nggak sendirian</div>'
              '<div class="big3" id="b3" style="margin-top:20px">3</div>'
              '<div class="h" id="t2" style="font-size:88px">cara biar makin<br><span class="acc">percaya diri</span></div></div>')
v.js(f'tl.from("#l2", {{opacity:0, y:20, duration:.35}}, {at("kamu")});')
v.js(f'tl.from("#b3", {{opacity:0, scale:.4, duration:.5, ease:B}}, {at("tiga")});')
v.js(f'tl.from("#t2", {{opacity:0, y:40, duration:.4, ease:E}}, {at("cara")});')

# S3 cara 1
v.scene("s3", '<div class="stage"><div class="num" id="n3">CARA #1</div>'
              '<div class="ttl" id="h3">Kuasai satu hal<br>sampai jadi rujukan</div>'
              '<div class="card badgecard" id="bc3"><div class="av">✓</div><div><b>Rujukan unit</b><small>yang dicari saat ada pertanyaan</small></div></div>'
              '<div class="tagrow"><div class="tagx" id="tg1">Satu alat</div><div class="tagx" id="tg2">Alur dokumen</div></div></div>')
v.js(f'tl.from("#n3", {{opacity:0, y:-20, duration:.3}}, {S["s3"][0]});')
v.js(f'tl.from("#h3", {{opacity:0, y:30, duration:.4, ease:E}}, {at("kuasai")});')
v.js(f'tl.from("#bc3", {{opacity:0, x:-120, duration:.45, ease:E}}, {at("rujukan")});')
v.js(f'tl.from("#tg1", {{opacity:0, scale:.6, duration:.3, ease:B}}, {at("alat")});')
v.js(f'tl.from("#tg2", {{opacity:0, scale:.6, duration:.3, ease:B}}, {at("alur")});')

# S4 cara 2
rows = [("1", "Kondisi", "kondisi"), ("2", "Data", "data"), ("3", "Usulanmu", "usulanmu")]
lst = "".join(f'<div class="card rw" id="rw{i}"><div class="n">{n}</div><b>{t}</b><div class="ck" id="ck{i}">✓</div></div>'
              for i, (n, t, _) in enumerate(rows))
v.scene("s4", '<div class="stage"><div class="num" id="n4">CARA #2</div>'
              '<div class="ttl" id="h4">Sebelum bicara,<br>siapkan faktanya</div>'
              f'<div class="lst">{lst}</div><div class="sub" id="s4b">singkat & jelas.</div></div>')
v.js(f'tl.from("#n4", {{opacity:0, y:-20, duration:.3}}, {S["s4"][0]});')
v.js(f'tl.from("#h4", {{opacity:0, y:30, duration:.4, ease:E}}, {at("sebelum")});')
for i, (_, _, w) in enumerate(rows):
    v.js(f'tl.from("#rw{i}", {{opacity:0, x:80, duration:.35, ease:E}}, {at(w)});')
    v.js(f'tl.from("#ck{i}", {{opacity:0, scale:0, duration:.3, ease:B}}, {at(w) + .35});')
v.js(f'tl.from("#s4b", {{opacity:0, y:20, duration:.3, ease:E}}, {at("singkat")});')

# S5 cara 3
v.scene("s5", '<div class="stage"><div class="num" id="n5">CARA #3</div>'
              '<div class="ttl" id="h5" style="font-size:72px">Bandingkan dengan<br>kamu bulan lalu</div>'
              '<div class="two"><div class="card col" id="c5a"><div class="ic bad">✕</div><h4>Orang lain</h4></div>'
              '<div class="card col" id="c5b" style="border-color:var(--ok)"><div class="ic ok" style="color:var(--ok)">✓</div><h4>Kamu bulan lalu</h4></div></div>'
              '<div class="bars">' + "".join(f'<div class="bw"><div class="bar" id="br{i}" style="height:{70 + i*60}px"></div><div class="bl">Mg {i+1}</div></div>' for i in range(4))
              + '</div></div>')
v.css(".bad{color:var(--bad);}")
v.js(f'tl.from("#n5", {{opacity:0, y:-20, duration:.3}}, {S["s5"][0]});')
v.js(f'tl.from("#c5a", {{opacity:0, y:50, duration:.4, ease:E}}, {at("berhenti")});')
v.js(f'tl.to("#c5a", {{opacity:.35, duration:.3}}, {at("bandingkan")});')
v.js(f'tl.from("#h5", {{opacity:0, y:30, duration:.4, ease:E}}, {at("bandingkan")});')
v.js(f'tl.from("#c5b", {{opacity:0, y:50, duration:.4, ease:E}}, {at("bulan")});')
c = at("catat")
for i in range(4):
    v.js(f'tl.from("#br{i}", {{scaleY:0, transformOrigin:"50% 100%", duration:.35, ease:E}}, {round(c + i*0.35, 3)});')

# S6 quote
v.scene("s6", '<div class="stage"><div class="lbl" id="l6">Ingat ini</div>'
              '<div class="h" id="t6" style="margin-top:30px;font-size:110px">Percaya diri itu<br><span class="acc">dibangun,</span></div>'
              '<div class="sub" id="s6b" style="font-size:64px">bukan ditunggu.</div></div>')
v.js(f'tl.from("#l6", {{opacity:0, y:20, duration:.3}}, {S["s6"][0]});')
v.js(f'tl.from("#t6", {{opacity:0, scale:.85, duration:.45, ease:B}}, {S["s6"][0] + .05});')
v.js(f'tl.from("#s6b", {{opacity:0, y:30, duration:.35, ease:E}}, {at("bukan")});')

# S7 CTA
s7 = S["s7"][0]
v.js(f'tl.to("#hdr", {{opacity:0, duration:.3}}, {s7});')
v.scene("s7", '<div class="stage"><div class="lbl" id="l7">Naik Kelas HQ</div>'
              '<div class="bigbrand" id="t7" style="margin-top:24px">Tips naik kelas<br><span class="acc">setiap hari.</span></div>'
              '<div class="cta"><div class="pill a" id="cp1">Simpan</div><div class="pill b" id="cp2">Follow @naik_kelas_id</div></div></div>')
v.js(f'tl.from("#l7", {{opacity:0, duration:.3}}, {s7});')
v.js(f'tl.from("#t7", {{opacity:0, y:40, duration:.45, ease:E}}, {s7 + .1});')
v.js(f'tl.from("#cp1", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("simpan")});')
v.js(f'tl.from("#cp2", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("follow")});')

v.captions()
v.build()

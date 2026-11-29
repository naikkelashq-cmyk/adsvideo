"""Konten motivasi: 3 Cara Siapkan Minggu Kerja dari Minggu Malam — Naik Kelas HQ."""
import sys
sys.path.insert(0, ".")
from kit import Video

words, voice, out = sys.argv[1:4]
fmt = sys.argv[4] if len(sys.argv) > 4 else "portrait"
brand = sys.argv[5] if len(sys.argv) > 5 else "nkhq"
v = Video(words, voice, out, fmt=fmt, brand=brand)
at = v.at

S = v.scenes([("s1", 0), ("s2", "Coba"), ("s3", "Pertama"), ("s4", "Kedua"), ("s5", "Ketiga"),
              ("s6", ("Senin", 2)), ("s7", "Simpan")])

v.css("""
  :root { --bad:#FF6464; }
  .brandhdr { position:absolute; top:120px; left:0; right:0; display:flex; justify-content:center; align-items:center; gap:16px; z-index:5; }
  .brandhdr .sq { width:46px; height:46px; border-radius:12px; background:var(--acc); color:var(--bg); font:900 26px/46px Inter; text-align:center; }
  .brandhdr span { font:800 36px Inter; letter-spacing:.12em; color:var(--ink); }
  .mg-tag { display:inline-block; padding:12px 30px; border-radius:18px; background:var(--acc); color:var(--bg); font:900 40px Inter; letter-spacing:.06em; }
  .mg-ttl { font:900 74px/1.05 Inter; letter-spacing:-.03em; margin:28px 0 40px; }
  /* s1 lock screen */
  .mg-phone { width:560px; height:640px; border-radius:60px; background:var(--card); border:6px solid var(--card2); position:relative; overflow:hidden; padding:50px 30px 0; }
  .mg-day { font:700 34px Inter; color:var(--mute); letter-spacing:.1em; }
  .mg-time { font:900 130px/1 Inter; letter-spacing:-.04em; margin-top:6px; }
  .mg-nt { margin-top:22px; padding:20px 24px; border-radius:24px; background:var(--card2); text-align:left; font:700 32px/1.2 Inter; display:flex; gap:16px; align-items:center; }
  .mg-nt i { font-style:normal; width:56px; height:56px; flex:none; border-radius:16px; background:var(--bad); color:#fff; font:900 32px/56px Inter; text-align:center; }
  /* s2 malam */
  .mg-moon { width:220px; height:220px; border-radius:50%; background:var(--acc); position:relative; box-shadow:0 0 90px color-mix(in srgb, var(--acc) 55%, transparent); }
  .mg-moon:after { content:""; position:absolute; left:70px; top:-24px; width:220px; height:220px; border-radius:50%; background:var(--bg); }
  .mg-pill { margin-top:50px; padding:18px 36px; border-radius:40px; border:3px solid var(--acc2); color:var(--acc2); font:800 40px Inter; letter-spacing:.06em; }
  /* s3 kalender minggu */
  .mg-week { display:grid; grid-template-columns:repeat(7, 116px); gap:12px; }
  .mg-dc { height:200px; border-radius:22px; background:var(--card); border:2px solid var(--line); padding-top:18px; position:relative; }
  .mg-dc b { display:block; font:800 30px Inter; color:var(--mute); }
  .mg-dc span { display:block; margin-top:22px; font:900 52px Inter; color:var(--acc2); }
  .mg-mk { margin-top:40px; display:flex; gap:24px; justify-content:center; }
  .mg-chip { padding:20px 32px; border-radius:22px; font:800 40px Inter; display:flex; gap:14px; align-items:center; }
  .mg-chip.r1 { background:color-mix(in srgb, var(--acc2) 20%, transparent); border:3px solid var(--acc2); color:var(--acc2); }
  .mg-chip.r2 { background:color-mix(in srgb, var(--bad) 18%, transparent); border:3px solid var(--bad); color:var(--bad); }
  /* s4 prioritas */
  .mg-opts { display:flex; flex-wrap:wrap; gap:18px; justify-content:center; max-width:900px; }
  .mg-op { padding:20px 30px; border-radius:20px; background:var(--card2); border:2px solid var(--line); font:700 36px Inter; color:var(--gray); }
  .mg-sticky { margin-top:44px; width:700px; padding:34px 44px; background:#FFF6DA; color:#1C2433; border-radius:20px; text-align:left;
               transform:rotate(-2deg); box-shadow:0 30px 60px rgba(0,0,0,.35); position:relative; }
  .mg-sticky .sh { font:800 30px Inter; color:#8A6A12; letter-spacing:.08em; text-transform:uppercase; }
  .mg-sticky .sl { margin-top:16px; font:800 52px/1.2 Inter; border-bottom:3px dashed #D9C78F; padding-bottom:12px; }
  .mg-one { position:absolute; right:30px; top:-50px; width:100px; height:100px; border-radius:50%; background:var(--acc); color:var(--bg); font:900 64px/100px Inter; text-align:center; }
  /* s5 checklist */
  .mg-list { width:820px; padding:26px 40px; text-align:left; }
  .mg-li { display:flex; align-items:center; gap:26px; font:800 50px Inter; padding:22px 0; border-bottom:2px solid var(--line); }
  .mg-li:last-child { border-bottom:none; }
  .mg-em { width:90px; height:90px; flex:none; border-radius:22px; background:var(--card2); font:52px/90px Inter; text-align:center; }
  .mg-li .tx { flex:1; }
  .mg-bx { width:64px; height:64px; flex:none; border-radius:16px; border:4px solid var(--mute); font:900 42px/56px Inter; text-align:center; color:var(--bg); }
  /* s6 meter */
  .mg-meter { width:800px; margin-top:60px; }
  .mg-bar { height:44px; border-radius:22px; background:var(--card2); overflow:hidden; }
  .mg-fill { height:100%; width:100%; border-radius:22px; background:linear-gradient(90deg, var(--bad), var(--acc), var(--ok)); transform-origin:0 50%; }
  .mg-lab { display:flex; justify-content:space-between; margin-top:18px; font:800 36px Inter; }
  .mg-up { margin-top:60px; display:flex; align-items:center; gap:20px; padding:24px 40px; border-radius:26px; background:var(--card); border:3px solid var(--acc); font:800 46px Inter; }
  .mg-up i { font-style:normal; color:var(--acc); font-size:56px; }
  /* s7 cta */
  .cta { display:flex; gap:30px; margin-top:50px; }
  .mg-pl { padding:26px 40px; border-radius:24px; font:800 44px Inter; display:flex; align-items:center; gap:16px; }
  .mg-pl.a { background:var(--acc); color:var(--bg); } .mg-pl.b { background:var(--card2); border:2px solid var(--acc2); color:var(--acc2); }
  .bigbrand { font:900 96px/1 Inter; letter-spacing:-.02em; }
""")

v.overlay('<div class="brandhdr" id="hdr"><div class="sq">N</div><span>NAIK KELAS HQ</span></div>')
v.js('tl.fromTo("#hdr", {opacity:0, y:-24}, {opacity:1, y:0, duration:.6, ease:E}, 0);')
s7 = S["s7"][0]
v.js(f'tl.to("#hdr", {{opacity:0, duration:.3}}, {s7});')

# S1 — hook: lock screen Senin
v.scene("s1", '<div class="stage"><div class="mg-phone" id="ph1"><div class="mg-day">SENIN</div><div class="mg-time">06.30</div>'
              '<div class="mg-nt" id="nt1"><i>!</i>Rapat jam 8, lupa?</div>'
              '<div class="mg-nt" id="nt2"><i>!</i>Seragam belum disetrika</div>'
              '<div class="mg-nt" id="nt3"><i>!</i>Laporan tenggat hari ini</div></div>'
              '<div class="h" id="t1" style="font-size:96px;margin-top:50px">Senin <span class="acc">berantakan?</span></div></div>')
v.js('tl.from("#ph1", {opacity:0, y:60, duration:.45, ease:E}, 0.05);')
for i, t in enumerate([at("pagi"), at("selalu"), at("terasa")]):
    v.js(f'tl.from("#nt{i+1}", {{opacity:0, y:-40, scale:.9, duration:.3, ease:B}}, {t});')
v.js(f'tl.from("#t1", {{opacity:0, y:40, duration:.4, ease:E}}, {at("berantakan")});')
v.js(f'tl.to("#ph1", {{x:-10, duration:.06, repeat:5, yoyo:true}}, {at("berantakan") + .2});')

# S2 — Minggu malam
v.scene("s2", '<div class="stage"><div class="mg-moon" id="mn2"></div>'
              '<div class="h" id="t2" style="font-size:100px;margin-top:70px">Siapkan dari<br><span class="acc">Minggu malam</span></div>'
              '<div class="mg-pill" id="pl2">MINGGU · 20.00</div></div>')
v.js(f'tl.from("#mn2", {{opacity:0, scale:.3, rotate:-40, duration:.5, ease:B}}, {S["s2"][0]});')
v.js(f'tl.from("#t2", {{opacity:0, y:40, duration:.4, ease:E}}, {at("siapkan")});')
v.js(f'tl.from("#pl2", {{opacity:0, y:20, duration:.35, ease:E}}, {at("malam")});')

# S3 — jadwal seminggu
days = [("SEN", "P"), ("SEL", "P"), ("RAB", "S"), ("KAM", "S"), ("JUM", "M"), ("SAB", "L"), ("MIN", "L")]
cells = "".join(f'<div class="mg-dc" id="dc{i}"><b>{d}</b><span>{s}</span></div>' for i, (d, s) in enumerate(days))
v.scene("s3", '<div class="stage"><div class="mg-tag" id="tg3">CARA #1</div>'
              '<div class="mg-ttl" id="h3">Buka jadwal seminggu</div>'
              f'<div class="mg-week">{cells}</div>'
              '<div class="mg-mk"><div class="mg-chip r1" id="ch3a">📅 Rapat · Sel</div><div class="mg-chip r2" id="ch3b">⏰ Tenggat · Kam</div></div></div>')
v.js(f'tl.from("#tg3", {{opacity:0, y:-20, duration:.3}}, {S["s3"][0]});')
v.js(f'tl.from("#h3", {{opacity:0, y:30, duration:.4, ease:E}}, {at("buka")});')
for i in range(7):
    v.js(f'tl.from("#dc{i}", {{opacity:0, y:40, duration:.25, ease:E}}, {round(at("jadwal") + i*0.1, 3)});')
v.js(f'tl.to("#dc1", {{borderColor:"#3CC7B8", backgroundColor:"#13324A", duration:.2}}, {at("rapat")});')
v.js(f'tl.from("#ch3a", {{opacity:0, scale:.6, duration:.3, ease:B}}, {at("rapat")});')
v.js(f'tl.to("#dc3", {{borderColor:"#FF6464", backgroundColor:"#3A1E2A", duration:.2}}, {at("tenggat")});')
v.js(f'tl.from("#ch3b", {{opacity:0, scale:.6, duration:.3, ease:B}}, {at("tenggat")});')

# S4 — satu prioritas
opts = ["Rapikan laporan", "Supervisi shift", "Belajar materi baru", "Evaluasi tim", "Beresin arsip"]
ops = "".join(f'<div class="mg-op" id="op{i}">{o}</div>' for i, o in enumerate(opts))
v.scene("s4", '<div class="stage"><div class="mg-tag" id="tg4">CARA #2</div>'
              '<div class="mg-ttl" id="h4">Pilih satu prioritas</div>'
              f'<div class="mg-opts">{ops}</div>'
              '<div class="mg-sticky" id="sk4"><div class="sh">Prioritas minggu ini</div><div class="sl">Rapikan laporan</div><div class="mg-one">1</div></div></div>')
v.js(f'tl.from("#tg4", {{opacity:0, y:-20, duration:.3}}, {S["s4"][0]});')
v.js(f'tl.from("#h4", {{opacity:0, y:30, duration:.4, ease:E}}, {at("pilih")});')
for i in range(5):
    v.js(f'tl.from("#op{i}", {{opacity:0, scale:.7, duration:.22, ease:B}}, {round(at("pilih") + .15 + i*0.1, 3)});')
v.js(f'tl.to("#op0", {{backgroundColor:"#F2B632", color:"#071226", borderColor:"#F2B632", duration:.25}}, {at("prioritas")});')
v.js(f'tl.to(["#op1","#op2","#op3","#op4"], {{opacity:.25, duration:.3}}, {at("cukup")});')
v.js(f'tl.from("#sk4", {{opacity:0, y:60, rotate:6, duration:.45, ease:E}}, {at("tulis")});')

# S5 — siapkan malam ini
items = [("👕", "Seragam", "seragam"), ("🎒", "Tas", "tas"), ("🍱", "Bekal", "bekal")]
lis = "".join(f'<div class="mg-li" id="li{i}"><div class="mg-em">{e}</div><div class="tx">{t}</div><div class="mg-bx" id="bx{i}">✓</div></div>'
              for i, (e, t, _) in enumerate(items))
v.scene("s5", '<div class="stage"><div class="mg-tag" id="tg5">CARA #3</div>'
              '<div class="mg-ttl" id="h5">Siapkan hal kecil<br>malam ini</div>'
              f'<div class="card mg-list" id="ls5">{lis}</div></div>')
v.js(f'tl.from("#tg5", {{opacity:0, y:-20, duration:.3}}, {S["s5"][0]});')
v.js(f'tl.from("#h5", {{opacity:0, y:30, duration:.4, ease:E}}, {at("siapkan", 2)});')
v.js(f'tl.from("#ls5", {{opacity:0, y:50, duration:.4, ease:E}}, {at("malam", 2)});')
for i, (_, _, w) in enumerate(items):
    v.js(f'tl.to("#bx{i}", {{backgroundColor:"#3DD68C", borderColor:"#3DD68C", duration:.15}}, {at(w)});')
    v.js(f'tl.from("#bx{i}", {{scale:.5, duration:.3, ease:B}}, {at(w)});')

# S6 — Senin tanpa panik
v.scene("s6", '<div class="stage"><div class="h" id="t6" style="font-size:104px">Senin<br><span class="acc">tanpa panik</span></div>'
              '<div class="mg-meter" id="mt6"><div class="mg-bar"><div class="mg-fill" id="fl6"></div></div>'
              '<div class="mg-lab"><span style="color:var(--bad)">Panik</span><span style="color:var(--ok)">Siap</span></div></div>'
              '<div class="mg-up" id="up6"><i>↗</i>Lebih siap naik kelas</div></div>')
s6 = S["s6"][0]
v.js(f'tl.from("#t6", {{opacity:0, y:40, duration:.4, ease:E}}, {s6});')
v.js(f'tl.from("#mt6", {{opacity:0, duration:.3}}, {at("datang")});')
v.js(f'tl.from("#fl6", {{scaleX:.08, duration:1.0, ease:"power2.out"}}, {at("tanpa")});')
v.js(f'tl.from("#up6", {{opacity:0, y:40, duration:.4, ease:B}}, {at("naik")});')

# S7 — CTA
v.scene("s7", '<div class="stage"><div class="lbl" id="l7">Naik Kelas HQ</div>'
              '<div class="bigbrand" id="t7" style="margin-top:24px">Siap dari Minggu,<br><span class="acc">naik kelas.</span></div>'
              '<div class="cta"><div class="mg-pl a" id="pa7">🔖 Simpan</div><div class="mg-pl b" id="pb7">↗ Bagikan</div></div></div>')
v.js(f'tl.from("#l7", {{opacity:0, duration:.3}}, {s7});')
v.js(f'tl.from("#t7", {{opacity:0, y:40, duration:.45, ease:E}}, {s7 + .1});')
v.js(f'tl.from("#pa7", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("simpan")});')
v.js(f'tl.from("#pb7", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("bagikan")});')

v.captions()
v.build()

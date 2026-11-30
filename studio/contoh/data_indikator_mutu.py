"""Konten edukasi: 3 kebiasaan biar data indikator mutu unit nggak dadakan — Naik Kelas HQ."""
import sys
sys.path.insert(0, ".")
from kit import Video

words, voice, out = sys.argv[1:4]
fmt = sys.argv[4] if len(sys.argv) > 4 else "portrait"
brand = sys.argv[5] if len(sys.argv) > 5 else "nkhq"
v = Video(words, voice, out, fmt=fmt, brand=brand)
at = v.at

S = v.scenes([("s1", 0), ("s2", "Ini"), ("s3", "Pertama"), ("s4", "Kedua"), ("s5", "Ketiga"),
              ("s6", "Cari"), ("s7", ("Data", 2)), ("s8", "Simpan")])

v.css("""
  :root { --bad:#FF6464; }
  .brandhdr { position:absolute; top:120px; left:0; right:0; display:flex; justify-content:center; align-items:center; gap:16px; z-index:5; }
  .brandhdr .sq { width:46px; height:46px; border-radius:12px; background:var(--acc); color:var(--bg); font:900 26px/46px Inter; text-align:center; }
  .brandhdr span { font:800 36px Inter; letter-spacing:.12em; color:var(--ink); }
  .kb { display:inline-block; padding:12px 30px; border-radius:18px; background:var(--acc); color:var(--bg); font:900 38px Inter; letter-spacing:.06em; }
  .ttlx { font:900 74px/1.05 Inter; letter-spacing:-.03em; margin:30px 0 40px; }
  /* S1 sheet */
  .sheet { width:820px; padding:40px 42px 70px; text-align:left; position:relative; }
  .sheet .st { font:800 46px Inter; } .sheet .ss { font:600 30px Inter; color:var(--mute); margin-top:6px; }
  .cells { display:grid; grid-template-columns:repeat(7, 1fr); gap:12px; margin-top:30px; }
  .cl { height:62px; border-radius:12px; background:var(--card2); border:2px dashed var(--line); }
  .dl { position:absolute; right:30px; bottom:-40px; padding:14px 26px; border:6px solid var(--bad); border-radius:16px;
        color:var(--bad); font:900 36px Inter; letter-spacing:.04em; transform:rotate(-5deg); background:var(--bg); }
  /* S2 */
  .trio { display:flex; gap:40px; }
  .ball { width:210px; height:210px; border-radius:50%; background:var(--card); border:6px solid var(--acc);
          font:900 130px/198px Inter; color:var(--acc); text-align:center; }
  /* S3 tally */
  .clip3 { width:800px; padding:36px 42px; text-align:left; }
  .clip3 .ch { font:800 40px Inter; color:var(--acc2); margin-bottom:14px; }
  .tl3 { display:flex; align-items:center; justify-content:space-between; padding:18px 0; border-top:2px solid var(--line); }
  .tl3 b { font:700 38px Inter; color:var(--gray); }
  .tl3 i { font:800 44px Inter; color:var(--ink); font-style:normal; letter-spacing:.12em; }
  .mem { margin-top:40px; padding:20px 34px; border-radius:22px; border:3px solid var(--bad); color:var(--bad); font:800 40px Inter; position:relative; }
  .mem .strk { position:absolute; left:20px; right:20px; top:50%; height:6px; background:var(--bad); transform-origin:left center; }
  /* S4 pic table */
  .pic { width:840px; padding:20px 40px; text-align:left; }
  .pr { display:flex; align-items:center; gap:26px; padding:22px 0; border-top:2px solid var(--line); }
  .pr:first-child { border-top:none; }
  .pr .ind { flex:1; font:800 40px Inter; white-space:nowrap; }
  .av { width:84px; height:84px; border-radius:50%; background:var(--acc2); color:var(--bg); font:900 36px/84px Inter; text-align:center; flex:none; }
  .pr .nm { font:600 34px Inter; color:var(--gray); width:290px; white-space:nowrap; }
  .cal { margin-top:40px; padding:22px 36px; border-radius:22px; background:var(--card2); border:3px solid var(--acc2); color:var(--acc2); font:800 42px Inter; }
  /* S5 chart */
  .meet { width:820px; padding:36px 44px 30px; text-align:left; }
  .meet .mh { font:800 40px Inter; } .meet .ms { font:600 30px Inter; color:var(--mute); margin-top:4px; }
  .bars { display:flex; align-items:flex-end; gap:40px; height:320px; margin-top:30px; padding:0 20px; border-bottom:3px solid var(--line); }
  .bwrap { flex:1; display:flex; flex-direction:column; align-items:center; justify-content:flex-end; height:100%; }
  .bar { width:100%; border-radius:16px 16px 0 0; background:var(--acc2); transform-origin:bottom center; }
  .blab { display:flex; gap:40px; padding:14px 20px 0; }
  .blab span { flex:1; text-align:center; font:700 30px Inter; color:var(--mute); }
  /* S6 before-after */
  .ba { width:860px; padding:40px 44px; text-align:left; display:flex; align-items:center; gap:30px; position:relative; }
  .ba .mk { width:96px; height:96px; flex:none; border-radius:24px; font:900 58px/96px Inter; text-align:center; }
  .ba .tx { font:800 54px/1.12 Inter; }
  .ba.good { border-color:var(--ok); } .ba.good .mk { background:var(--ok); color:var(--bg); }
  .ba.bad6 { margin-top:34px; opacity:.85; } .ba.bad6 .mk { background:var(--bad); color:var(--bg); } .ba.bad6 .tx { color:var(--gray); }
  .ba .strk6 { position:absolute; left:160px; right:44px; top:50%; height:7px; background:var(--bad); transform-origin:left center; }
  /* S7 trend */
  .trend { width:860px; height:420px; margin-top:40px; }
  .bigbrand { font:900 96px/1 Inter; letter-spacing:-.02em; }
  .cta { display:flex; gap:30px; margin-top:50px; }
  .pill { padding:26px 40px; border-radius:24px; font:800 44px Inter; display:flex; align-items:center; gap:16px; }
  .pill.a { background:var(--acc); color:var(--bg); } .pill.b { background:var(--card2); border:2px solid var(--acc2); color:var(--acc2); }
""")

v.overlay('<div class="brandhdr" id="hdr"><div class="sq">N</div><span>NAIK KELAS HQ</span></div>')
v.js('tl.fromTo("#hdr", {opacity:0, y:-24}, {opacity:1, y:0, duration:.6, ease:E}, 0);')
s8 = S["s8"][0]
v.js(f'tl.to("#hdr", {{opacity:0, duration:.3}}, {s8});')

# S1 — hook: lembar rekap kosong + stempel tenggat
cells = "".join(f'<div class="cl" id="ce{i}"></div>' for i in range(21))
v.scene("s1", '<div class="stage"><div class="card sheet" id="sh1"><div class="st">Rekap Indikator Mutu</div>'
              '<div class="ss">Unit rawat inap · bulan ini</div>'
              f'<div class="cells">{cells}</div><div class="dl" id="dl1">⏰ DIKUMPUL BESOK!</div></div>'
              '<div class="h" id="t1" style="font-size:100px;margin-top:140px">Diisi <span class="acc">dadakan?</span></div></div>')
v.js('tl.from("#sh1", {opacity:0, y:60, duration:.5, ease:E}, 0.05);')
for i in range(21):
    v.js(f'tl.from("#ce{i}", {{opacity:0, scale:.5, duration:.15}}, {round(0.25 + i*0.03, 3)});')
v.js(f'tl.from("#t1", {{opacity:0, y:40, duration:.4, ease:E}}, {at("diisi")});')
v.js(f'tl.from("#dl1", {{opacity:0, scale:2.2, duration:.35, ease:"power4.in"}}, {at("akhir")});')

# S2 — 3 kebiasaan
v.scene("s2", '<div class="stage"><div class="trio"><div class="ball" id="bl1">1</div><div class="ball" id="bl2">2</div><div class="ball" id="bl3">3</div></div>'
              '<div class="h" id="t2" style="font-size:92px;margin-top:70px">kebiasaan</div>'
              '<div class="sub" id="t2b">biar nggak dadakan lagi</div></div>')
for i in range(3):
    v.js(f'tl.from("#bl{i+1}", {{opacity:0, scale:0, duration:.4, ease:B}}, {round(at("tiga") + i*0.15, 3)});')
v.js(f'tl.from("#t2", {{opacity:0, y:40, duration:.4, ease:E}}, {at("kebiasaan")});')
v.js(f'tl.from("#t2b", {{opacity:0, y:20, duration:.35, ease:E}}, {at("nggak")});')

# S3 — catat saat kejadian (lembar tally)
rows = [("Senin", "||||"), ("Selasa", "||"), ("Rabu", "|||"), ("Kamis", "|")]
rh = "".join(f'<div class="tl3" id="tr{i}"><b>{d}</b><i id="tk{i}">{t}</i></div>' for i, (d, t) in enumerate(rows))
v.scene("s3", '<div class="stage"><div class="kb" id="k3">KEBIASAAN #1</div>'
              '<div class="ttlx" id="h3">Catat saat kejadian</div>'
              f'<div class="card clip3" id="c3"><div class="ch">📋 Lembar catat harian</div>{rh}</div>'
              '<div class="mem" id="m3">🧠 andalkan ingatan<div class="strk" id="sk3"></div></div></div>')
v.js(f'tl.from("#k3", {{opacity:0, y:-20, duration:.3}}, {S["s3"][0]});')
v.js(f'tl.from("#h3", {{opacity:0, y:30, duration:.4, ease:E}}, {at("catat")});')
v.js(f'tl.from("#c3", {{opacity:0, y:60, duration:.45, ease:E}}, {at("lembar")});')
for i, w in enumerate(["sederhana", "di", "meja", "perawat,"]):
    v.js(f'tl.from("#tr{i}", {{opacity:0, x:40, duration:.25, ease:E}}, {at(w)});')
v.js(f'tl.from("#m3", {{opacity:0, scale:.7, duration:.35, ease:B}}, {at("jangan")});')
v.js(f'tl.from("#sk3", {{scaleX:0, duration:.35, ease:E}}, {at("ingatan.")});')

# S4 — 1 indikator 1 penanggung jawab
pics = [("Indikator A", "RA", "Perawat Rina"), ("Indikator B", "DW", "Perawat Dewi"), ("Indikator C", "AH", "Perawat Andi")]
ph = "".join(f'<div class="pr" id="pq{i}"><div class="ind">{a}</div><div class="av" id="av{i}">{b}</div><div class="nm">{c}</div></div>'
             for i, (a, b, c) in enumerate(pics))
v.scene("s4", '<div class="stage"><div class="kb" id="k4">KEBIASAAN #2</div>'
              '<div class="ttlx" id="h4">1 indikator,<br><span class="acc">1 penanggung jawab</span></div>'
              f'<div class="card pic" id="c4">{ph}</div>'
              '<div class="cal" id="cal4">📅 Rekap tiap minggu</div></div>')
v.js(f'tl.from("#k4", {{opacity:0, y:-20, duration:.3}}, {S["s4"][0]});')
v.js(f'tl.from("#h4", {{opacity:0, y:30, duration:.4, ease:E}}, {at("tunjuk")});')
v.js(f'tl.from("#c4", {{opacity:0, y:50, duration:.4, ease:E}}, {at("penanggung")});')
for i in range(3):
    v.js(f'tl.from("#av{i}", {{opacity:0, scale:0, duration:.3, ease:B}}, {round(at("per") + i*0.2, 3)});')
v.js(f'tl.from("#cal4", {{opacity:0, y:30, duration:.35, ease:B}}, {at("jadwal")});')

# S5 — bahas angka di rapat unit (grafik batang)
hs = [55, 72, 64, 88]
bh = "".join(f'<div class="bwrap"><div class="bar" id="br{i}" style="height:{h}%"></div></div>' for i, h in enumerate(hs))
v.scene("s5", '<div class="stage"><div class="kb" id="k5">KEBIASAAN #3</div>'
              '<div class="ttlx" id="h5">Bahas di rapat unit</div>'
              '<div class="card meet" id="c5"><div class="mh">👥 Rapat unit</div><div class="ms">Data indikator per minggu</div>'
              f'<div class="bars">{bh}</div><div class="blab"><span>M1</span><span>M2</span><span>M3</span><span>M4</span></div></div></div>')
v.js(f'tl.from("#k5", {{opacity:0, y:-20, duration:.3}}, {S["s5"][0]});')
v.js(f'tl.from("#h5", {{opacity:0, y:30, duration:.4, ease:E}}, {at("bahas")});')
v.js(f'tl.from("#c5", {{opacity:0, y:50, duration:.4, ease:E}}, {at("angkanya")});')
for i in range(4):
    v.js(f'tl.from("#br{i}", {{scaleY:0, duration:.4, ease:E}}, {round(at("rapat") + i*0.12, 3)});')

# S6 — before/after
v.scene("s6", '<div class="stage">'
              '<div class="card ba good" id="g6"><div class="mk">✓</div><div class="tx">Cari 1 perbaikan<br>kecil</div></div>'
              '<div class="card ba bad6" id="b6"><div class="mk">✕</div><div class="tx">Cari yang salah</div><div class="strk6" id="sk6"></div></div></div>')
v.js(f'tl.from("#g6", {{opacity:0, x:-80, duration:.4, ease:E}}, {at("satu", 2)});')
v.js(f'tl.from("#b6", {{opacity:0, x:80, duration:.4, ease:E}}, {at("bukan")});')
v.js(f'tl.from("#sk6", {{scaleX:0, duration:.3, ease:E}}, {at("salah.")});')

# S7 — data rapi, mutu naik (garis tren)
v.scene("s7", '<div class="stage"><div class="h" id="t7" style="font-size:100px">Data rapi,<br><span class="acc">mutu naik kelas.</span></div>'
              '<svg class="trend" viewBox="0 0 860 420"><polyline id="ln7" points="30,380 220,300 400,320 600,170 820,50" fill="none" '
              'stroke="#3CC7B8" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1200" stroke-dashoffset="1200"/>'
              '<circle id="dt7" cx="820" cy="50" r="26" fill="#F2B632"/></svg></div>')
v.js(f'tl.from("#t7", {{opacity:0, y:40, duration:.4, ease:E}}, {S["s7"][0]});')
v.js(f'tl.to("#ln7", {{attr:{{"stroke-dashoffset":0}}, duration:1.2, ease:"power2.inOut"}}, {at("mutu", 2)});')
v.js(f'tl.from("#dt7", {{opacity:0, scale:0, transformOrigin:"center", duration:.35, ease:B}}, {at("kelas.")});')

# S8 — CTA
v.scene("s8", '<div class="stage"><div class="lbl" id="l8">Naik Kelas HQ</div>'
              '<div class="bigbrand" id="t8" style="margin-top:24px">Bagikan ke<br><span class="acc">tim mutu</span> kamu</div>'
              '<div class="cta"><div class="pill a" id="cta1">🔖 Simpan</div><div class="pill b" id="cta2">↗ Bagikan</div></div></div>')
v.js(f'tl.from("#l8", {{opacity:0, duration:.3}}, {s8});')
v.js(f'tl.from("#t8", {{opacity:0, y:40, duration:.45, ease:E}}, {s8 + .1});')
v.js(f'tl.from("#cta1", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("Simpan")});')
v.js(f'tl.from("#cta2", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("bagikan")});')

v.captions()
v.build()

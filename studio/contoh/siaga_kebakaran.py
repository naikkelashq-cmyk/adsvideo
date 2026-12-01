"""Konten edukasi: 3 kebiasaan siaga kebakaran di ruangan — Naik Kelas HQ."""
import sys
sys.path.insert(0, ".")
from kit import Video

words, voice, out = sys.argv[1:4]
fmt = sys.argv[4] if len(sys.argv) > 4 else "portrait"
brand = sys.argv[5] if len(sys.argv) > 5 else "nkhq"
v = Video(words, voice, out, fmt=fmt, brand=brand)
at = v.at

S = v.scenes([("s1", 0), ("s2", "Ini"), ("s3", "Pertama"), ("s4", "Kedua"), ("s5", "Ketiga"),
              ("s6", ("Siaga", 2)), ("s7", "Simpan")])

v.css("""
  :root { --bad:#FF6464; }
  .brandhdr { position:absolute; top:120px; left:0; right:0; display:flex; justify-content:center; align-items:center; gap:16px; z-index:5; }
  .brandhdr .sq { width:46px; height:46px; border-radius:12px; background:var(--acc); color:var(--bg); font:900 26px/46px Inter; text-align:center; }
  .brandhdr span { font:800 36px Inter; letter-spacing:.12em; color:var(--ink); }
  .kbx { display:inline-block; padding:12px 30px; border-radius:18px; background:var(--acc); color:var(--bg); font:900 38px Inter; letter-spacing:.06em; }
  .ttlz { font:900 72px/1.05 Inter; letter-spacing:-.03em; margin:28px 0 36px; }
  /* S1 alarm notif */
  .notif { width:860px; padding:34px 38px; text-align:left; display:flex; gap:28px; align-items:center; border:3px solid var(--bad); }
  .notif .ic { width:120px; height:120px; flex:none; border-radius:30px; background:var(--bad); font:900 70px/120px Inter; text-align:center; }
  .notif .nt { font:900 46px Inter; color:var(--bad); letter-spacing:.04em; }
  .notif .ns { font:600 32px Inter; color:var(--gray); margin-top:8px; }
  .notif .nw { font:600 26px Inter; color:var(--mute); margin-top:6px; }
  .ring { position:absolute; inset:-3px; border-radius:30px; border:4px solid var(--bad); }
  /* S2 checklist */
  .chk { width:820px; padding:36px 44px; text-align:left; }
  .chk .ch { font:800 42px Inter; margin-bottom:10px; }
  .ci { display:flex; align-items:center; gap:26px; padding:22px 0; border-top:2px solid var(--line); font:800 46px Inter; }
  .ci .bx { width:64px; height:64px; flex:none; border-radius:16px; border:4px solid var(--acc2); color:var(--bg); font:900 44px/56px Inter; text-align:center; }
  .ci .bxon { background:var(--ok); border-color:var(--ok); }
  /* S3 denah */
  .plan { width:860px; padding:28px; position:relative; }
  .plan .ph { font:800 34px Inter; color:var(--mute); text-align:left; margin:0 6px 18px; }
  .grid3 { display:grid; grid-template-columns:1fr 1fr 1fr; grid-template-rows:150px 90px 150px; gap:12px; }
  .rm { border:3px solid var(--line); border-radius:16px; background:var(--card2); font:700 28px Inter; color:var(--gray); display:flex; align-items:center; justify-content:center; }
  .rm.lor { grid-column:1 / span 3; background:transparent; border-style:dashed; color:var(--mute); }
  .pin { position:absolute; left:610px; top:236px; padding:14px 24px; border-radius:20px; background:var(--bad); color:#fff; font:900 36px Inter; white-space:nowrap; }
  .pin:after { content:""; position:absolute; left:50%; bottom:-18px; margin-left:-14px; border:14px solid transparent; border-top-color:var(--bad); border-bottom:0; }
  .chips3 { display:flex; gap:22px; margin-top:34px; }
  .chp { padding:20px 30px; border-radius:22px; font:800 38px Inter; white-space:nowrap; }
  .chp.a { background:var(--card2); border:3px solid var(--acc2); color:var(--acc2); }
  .chp.b { background:var(--acc); color:var(--bg); }
  /* S4 lorong */
  .corr { width:880px; height:360px; position:relative; padding:0; overflow:hidden; }
  .corr .wall { position:absolute; left:0; right:0; height:16px; background:var(--line); }
  .corr .exit { position:absolute; right:24px; top:50%; margin-top:-62px; width:130px; height:124px; border-radius:18px; background:var(--ok); color:var(--bg); font:900 30px Inter; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:4px; }
  .corr .exit b { font-size:52px; }
  .obs { position:absolute; top:50%; margin-top:-70px; width:170px; height:140px; border-radius:20px; border:4px solid var(--bad); background:var(--card2); display:flex; flex-direction:column; align-items:center; justify-content:center; font:800 30px Inter; color:var(--gray); white-space:nowrap; }
  .obs b { font-size:58px; line-height:1.1; }
  .arr { position:absolute; left:40px; top:50%; margin-top:-8px; width:640px; height:16px; border-radius:8px; background:var(--ok); transform-origin:left center; }
  .arr:after { content:""; position:absolute; right:-26px; top:-16px; border:24px solid transparent; border-left:30px solid var(--ok); border-right:0; }
  .tagok { margin-top:36px; padding:20px 34px; border-radius:22px; border:3px solid var(--ok); color:var(--ok); font:800 42px Inter; }
  /* S5 listrik */
  .strips { position:relative; width:820px; height:300px; }
  .stp { position:absolute; width:340px; height:96px; border-radius:22px; background:var(--card2); border:3px solid var(--line); display:flex; align-items:center; justify-content:space-around; padding:0 20px; }
  .stp i { width:44px; height:44px; border-radius:50%; background:var(--bg); border:3px solid var(--mute); }
  .xbig { position:absolute; right:40px; top:40px; width:200px; height:200px; border-radius:50%; background:var(--bad); color:#fff; font:900 130px/200px Inter; text-align:center; }
  .insp { width:820px; padding:26px 40px; text-align:left; margin-top:30px; }
  .ir { display:flex; align-items:center; gap:24px; padding:16px 0; font:800 42px Inter; }
  .ir + .ir { border-top:2px solid var(--line); }
  .ir .xm { width:60px; height:60px; flex:none; border-radius:16px; background:var(--bad); color:#fff; font:900 40px/60px Inter; text-align:center; }
  /* S6 */
  .shield { margin-top:44px; width:820px; padding:34px 40px; display:flex; align-items:center; gap:30px; text-align:left; border:3px solid var(--ok); }
  .shield .si { width:130px; height:130px; flex:none; border-radius:34px; background:var(--ok); font:900 74px/130px Inter; text-align:center; }
  .shield .st6 { font:900 60px/1.05 Inter; }
  .mini3 { display:flex; gap:22px; margin-top:34px; }
  .mc { padding:16px 26px; border-radius:20px; background:var(--card2); border:2px solid var(--ok); color:var(--ok); font:800 34px Inter; white-space:nowrap; }
  .bigbrand { font:900 96px/1 Inter; letter-spacing:-.02em; }
  .ctarow { display:flex; gap:30px; margin-top:50px; }
  .pillz { padding:26px 40px; border-radius:24px; font:800 44px Inter; display:flex; align-items:center; gap:16px; }
  .pillz.a { background:var(--acc); color:var(--bg); } .pillz.b { background:var(--card2); border:2px solid var(--acc2); color:var(--acc2); }
""")

v.overlay('<div class="brandhdr" id="hdr"><div class="sq">N</div><span>NAIK KELAS HQ</span></div>')
v.js('tl.fromTo("#hdr", {opacity:0, y:-24}, {opacity:1, y:0, duration:.6, ease:E}, 0);')
s7 = S["s7"][0]
v.js(f'tl.to("#hdr", {{opacity:0, duration:.3}}, {s7});')

# S1 — hook: notifikasi alarm
v.scene("s1", '<div class="stage"><div class="card notif" id="nf1"><div class="ring" id="rg1"></div><div class="ic">🔥</div>'
              '<div><div class="nt">ALARM KEBAKARAN</div><div class="ns">Ruang rawat inap · lantai 2</div><div class="nw">baru saja</div></div></div>'
              '<div class="h" id="t1" style="font-size:96px;margin-top:90px">Tim kamu<br><span class="acc">tahu harus apa?</span></div></div>')
v.js('tl.from("#nf1", {opacity:0, y:-80, duration:.45, ease:B}, 0.1);')
v.js('tl.fromTo("#rg1", {opacity:.9, scale:1}, {opacity:0, scale:1.12, duration:.8, repeat:4, ease:"power1.out"}, 0.5);')
v.js(f'tl.from("#t1", {{opacity:0, y:40, duration:.4, ease:E}}, {at("tim")});')

# S2 — checklist 3 kebiasaan (kosong)
items = [("🧯", "Letak APAR"), ("🚪", "Jalur evakuasi"), ("🔌", "Colokan listrik")]
ih = "".join(f'<div class="ci" id="ci{i}"><div class="bx"></div>{e} {t}</div>' for i, (e, t) in enumerate(items))
v.scene("s2", '<div class="stage"><div class="h" id="t2" style="font-size:92px">3 kebiasaan<br><span class="acc">siaga kebakaran</span></div>'
              f'<div class="card chk" id="c2" style="margin-top:60px"><div class="ch">📋 Cek ruangan</div>{ih}</div></div>')
v.js(f'tl.from("#t2", {{opacity:0, y:40, duration:.4, ease:E}}, {at("tiga")});')
v.js(f'tl.from("#c2", {{opacity:0, y:60, duration:.4, ease:E}}, {at("kebiasaan")});')
for i in range(3):
    v.js(f'tl.from("#ci{i}", {{opacity:0, x:50, duration:.3, ease:E}}, {round(at("kebiasaan") + .3 + i*.3, 3)});')

# S3 — denah + pin APAR
v.scene("s3", '<div class="stage"><div class="kbx" id="k3">KEBIASAAN #1</div>'
              '<div class="ttlz" id="h3">Kenali letak <span class="acc">APAR</span></div>'
              '<div class="card plan" id="c3"><div class="ph">🗺️ Denah ruangan</div><div class="grid3">'
              '<div class="rm">Kamar 1</div><div class="rm">Kamar 2</div><div class="rm">Kamar 3</div>'
              '<div class="rm lor">lorong</div>'
              '<div class="rm">Nurse station</div><div class="rm">Gudang</div><div class="rm">Kamar 4</div></div>'
              '<div class="pin" id="pin3">🧯 APAR</div></div>'
              '<div class="chips3"><div class="chp a" id="cp3a">📘 Cara pakai</div><div class="chp b" id="cp3b">👥 Ikut latihan</div></div></div>')
v.js(f'tl.from("#k3", {{opacity:0, y:-20, duration:.3}}, {S["s3"][0]});')
v.js(f'tl.from("#h3", {{opacity:0, y:30, duration:.4, ease:E}}, {at("kenali")});')
v.js(f'tl.from("#c3", {{opacity:0, y:50, duration:.4, ease:E}}, {at("letak")});')
v.js(f'tl.from("#pin3", {{opacity:0, y:-120, duration:.45, ease:"bounce.out"}}, {at("APAR")});')
v.js(f'tl.from("#cp3a", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("cara")});')
v.js(f'tl.from("#cp3b", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("ajak")});')

# S4 — lorong: penghalang disingkirkan, panah ke pintu keluar
obs = [("🛒", "Troli", 60, "troli"), ("♿", "Kursi roda", 260, "kursi"), ("📦", "Kardus", 460, "kardus")]
oh = "".join(f'<div class="obs" id="ob{i}" style="left:{x}px"><b>{e}</b>{t}</div>' for i, (e, t, x, _) in enumerate(obs))
v.scene("s4", '<div class="stage"><div class="kbx" id="k4">KEBIASAAN #2</div>'
              '<div class="ttlz" id="h4">Jalur evakuasi<br><span class="acc">jangan dihalangi</span></div>'
              '<div class="card corr" id="c4"><div class="wall" style="top:0"></div><div class="wall" style="bottom:0"></div>'
              f'<div class="arr" id="ar4"></div>{oh}<div class="exit"><b>🏃</b>KELUAR</div></div>'
              '<div class="tagok" id="tg4">✓ Lorong bebas</div></div>')
v.js(f'tl.from("#k4", {{opacity:0, y:-20, duration:.3}}, {S["s4"][0]});')
v.js(f'tl.from("#h4", {{opacity:0, y:30, duration:.4, ease:E}}, {at("jalur")});')
v.js(f'tl.from("#c4", {{opacity:0, y:50, duration:.4, ease:E}}, {at("evakuasi")});')
for i in range(3):
    v.js(f'tl.from("#ob{i}", {{opacity:0, scale:.5, duration:.3, ease:B}}, {round(at("jangan") + i*.15, 3)});')
for i, (_, _, _, w) in enumerate(obs):
    v.js(f'tl.to("#ob{i}", {{opacity:0, y:-160, duration:.4, ease:"power2.in"}}, {at(w)});')
v.js(f'tl.from("#ar4", {{scaleX:0, duration:.6, ease:E}}, {at("lorong")});')
v.js(f'tl.from("#tg4", {{opacity:0, y:30, duration:.35, ease:B}}, {at("lorong")});')

# S5 — listrik: stop kontak bertumpuk + kabel terkelupas
v.scene("s5", '<div class="stage"><div class="kbx" id="k5">KEBIASAAN #3</div>'
              '<div class="ttlz" id="h5">Cek <span class="acc">colokan listrik</span></div>'
              '<div class="strips" id="st5">'
              '<div class="stp" id="sp0" style="left:20px;top:190px"><i></i><i></i><i></i><i></i></div>'
              '<div class="stp" id="sp1" style="left:120px;top:100px"><i></i><i></i><i></i><i></i></div>'
              '<div class="stp" id="sp2" style="left:220px;top:10px"><i></i><i></i><i></i><i></i></div>'
              '<div class="xbig" id="xb5">✕</div></div>'
              '<div class="card insp" id="c5"><div class="ir" id="ir0"><div class="xm">✕</div>Stop kontak bertumpuk</div>'
              '<div class="ir" id="ir1"><div class="xm">✕</div>Kabel terkelupas</div></div></div>')
v.js(f'tl.from("#k5", {{opacity:0, y:-20, duration:.3}}, {S["s5"][0]});')
v.js(f'tl.from("#h5", {{opacity:0, y:30, duration:.4, ease:E}}, {at("cek")});')
for i in range(3):
    v.js(f'tl.from("#sp{i}", {{opacity:0, y:-60, duration:.3, ease:B}}, {round(at("colokan") + i*.2, 3)});')
v.js(f'tl.from("#xb5", {{opacity:0, scale:2.2, duration:.35, ease:"power4.in"}}, {at("bertumpuk")});')
v.js(f'tl.from("#c5", {{opacity:0, y:40, duration:.35, ease:E}}, {at("hindari")});')
v.js(f'tl.from("#ir0", {{opacity:0, x:40, duration:.3, ease:E}}, {at("stop")});')
v.js(f'tl.from("#ir1", {{opacity:0, x:40, duration:.3, ease:E}}, {at("kabel")});')

# S6 — siaga: semua tercentang, pasien aman
v.scene("s6", '<div class="stage"><div class="h" id="t6" style="font-size:100px">Siaga<br><span class="acc">sebelum terjadi</span></div>'
              '<div class="mini3"><div class="mc" id="mc0">✓ APAR</div><div class="mc" id="mc1">✓ Lorong</div><div class="mc" id="mc2">✓ Listrik</div></div>'
              '<div class="card shield" id="sh6"><div class="si">🛡️</div><div class="st6">Pasien<br><span style="color:var(--ok)">lebih aman</span></div></div></div>')
v.js(f'tl.from("#t6", {{opacity:0, y:40, duration:.4, ease:E}}, {S["s6"][0]});')
for i in range(3):
    v.js(f'tl.from("#mc{i}", {{opacity:0, scale:.5, duration:.3, ease:B}}, {round(at("sebelum") + i*.2, 3)});')
v.js(f'tl.from("#sh6", {{opacity:0, y:50, duration:.4, ease:B}}, {at("pasien")});')

# S7 — CTA
v.scene("s7", '<div class="stage"><div class="lbl" id="l7">Naik Kelas HQ</div>'
              '<div class="bigbrand" id="t7" style="margin-top:24px">Bagikan ke<br><span class="acc">tim ruangan</span> kamu</div>'
              '<div class="ctarow"><div class="pillz a" id="ct1">🔖 Simpan</div><div class="pillz b" id="ct2">↗ Bagikan</div></div></div>')
v.js(f'tl.from("#l7", {{opacity:0, duration:.3}}, {s7});')
v.js(f'tl.from("#t7", {{opacity:0, y:40, duration:.45, ease:E}}, {s7 + .1});')
v.js(f'tl.from("#ct1", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("Simpan")});')
v.js(f'tl.from("#ct2", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("bagikan")});')

v.captions()
v.build()

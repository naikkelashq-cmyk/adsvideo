"""Konten motivasi: 3 Pertanyaan Refleksi Akhir Tahun untuk Nakes — Naik Kelas HQ."""
import sys
sys.path.insert(0, ".")
from kit import Video

words, voice, out = sys.argv[1:4]
fmt = sys.argv[4] if len(sys.argv) > 4 else "portrait"
brand = sys.argv[5] if len(sys.argv) > 5 else "nkhq"
v = Video(words, voice, out, fmt=fmt, brand=brand)
at = v.at

S = v.scenes([("s1", 0), ("s2", "Sebelum"), ("s3", "Pertama,"), ("s4", "Kedua,"), ("s5", "Ketiga,"),
              ("s6", "Lima"), ("s7", "Simpan")])

v.css("""
  :root { --bad:#FF6464; }
  .brandhdr { position:absolute; top:120px; left:0; right:0; display:flex; justify-content:center; align-items:center; gap:16px; z-index:5; }
  .brandhdr .sq { width:46px; height:46px; border-radius:12px; background:var(--acc); color:var(--bg); font:900 26px/46px Inter; text-align:center; }
  .brandhdr span { font:800 36px Inter; letter-spacing:.12em; color:var(--ink); }
  .cal { display:grid; grid-template-columns:repeat(4, 180px); gap:20px; }
  .mo { height:130px; border-radius:22px; background:var(--card); border:2px solid var(--line); text-align:center;
        font:800 38px/1 Inter; color:var(--gray); padding-top:26px; position:relative; }
  .mo i { display:block; font-style:normal; font:900 40px Inter; color:var(--ok); margin-top:12px; opacity:0; }
  .mo.dec { border-color:var(--acc); color:var(--acc); }
  .big3 { font:900 400px/0.9 Inter; color:var(--acc); letter-spacing:-.05em; }
  .qs { display:flex; gap:22px; margin-top:40px; }
  .qq { width:120px; height:120px; border-radius:50%; background:var(--card2); border:3px solid var(--acc2);
        font:900 70px/114px Inter; color:var(--acc2); text-align:center; }
  .num { display:inline-block; padding:12px 30px; border-radius:18px; background:var(--acc); color:var(--bg); font:900 40px Inter; letter-spacing:.06em; }
  .ttl { font:900 80px/1.05 Inter; letter-spacing:-.03em; margin:34px 0 46px; }
  .note { width:780px; padding:40px 46px; text-align:left; }
  .note h4 { font:800 40px Inter; color:var(--mute); margin-bottom:10px; }
  .nl { font:700 44px Inter; display:flex; gap:20px; align-items:center; padding:20px 0; border-bottom:2px dashed var(--line); }
  .nl:last-child { border-bottom:none; }
  .star { color:var(--acc); font:900 44px Inter; }
  .habit { width:800px; padding:40px 46px; position:relative; text-align:left; }
  .habit b { font:800 50px/1.15 Inter; display:block; }
  .habit small { font:600 34px Inter; color:var(--mute); display:block; margin-top:14px; }
  .strike { position:absolute; left:40px; right:40px; top:62px; height:8px; border-radius:4px; background:var(--bad); transform-origin:left center; }
  .stamp { position:absolute; right:30px; bottom:-60px; padding:14px 26px; border:6px solid var(--bad); border-radius:16px;
           color:var(--bad); font:900 36px Inter; letter-spacing:.06em; transform:rotate(-6deg); background:var(--bg); }
  .goal { width:800px; display:flex; flex-direction:column; gap:24px; }
  .gcard { padding:32px 40px; text-align:left; display:flex; align-items:center; gap:28px; }
  .gico { width:96px; height:96px; flex:none; border-radius:20px; background:var(--acc2); color:var(--bg); font:900 48px/96px Inter; text-align:center; }
  .gcard b { font:800 44px Inter; display:block; } .gcard small { font:600 32px Inter; color:var(--mute); }
  .timer { width:420px; height:420px; border-radius:50%; border:16px solid var(--card2); position:relative; display:flex;
           flex-direction:column; align-items:center; justify-content:center; }
  .timer svg { position:absolute; inset:-16px; transform:rotate(-90deg); }
  .timer .t15 { font:900 170px/1 Inter; color:var(--acc); } .timer .tm { font:800 46px Inter; color:var(--gray); }
  .cta { display:flex; gap:30px; margin-top:50px; }
  .pill { padding:26px 40px; border-radius:24px; font:800 44px Inter; display:flex; align-items:center; gap:16px; }
  .pill.pa { background:var(--acc); color:var(--bg); } .pill.pb { background:var(--card2); border:2px solid var(--acc2); color:var(--acc2); }
  .bigbrand { font:900 96px/1 Inter; letter-spacing:-.02em; }
""")

v.overlay('<div class="brandhdr" id="hdr"><div class="sq">N</div><span>NAIK KELAS HQ</span></div>')
v.js('tl.fromTo("#hdr", {opacity:0, y:-24}, {opacity:1, y:0, duration:.6, ease:E}, 0);')
s7 = S["s7"][0]
v.js(f'tl.to("#hdr", {{opacity:0, duration:.3}}, {s7});')

# S1 — kalender setahun
months = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]
cal = "".join(f'<div class="mo{" dec" if i == 11 else ""}" id="mo{i}">{m}<i id="mk{i}">{"?" if i == 11 else "✓"}</i></div>'
              for i, m in enumerate(months))
v.scene("s1", f'<div class="stage"><div class="cal" id="cal">{cal}</div>'
              '<div class="h" id="t1" style="font-size:92px;margin-top:60px">Sudah <span class="acc">menengok<br>ke belakang?</span></div></div>')
v.js('tl.from("#cal", {opacity:0, y:50, duration:.45, ease:E}, 0.05);')
for i in range(12):
    v.js(f'tl.to("#mk{i}", {{opacity:1, duration:.12}}, {round(0.25 + i * 0.12, 3)});')
v.js(f'tl.from("#t1", {{opacity:0, y:40, duration:.4, ease:E}}, {at("menengok")});')

# S2 — 3 pertanyaan
v.scene("s2", '<div class="stage"><div class="big3" id="b3">3</div>'
              '<div class="h" id="t2" style="font-size:96px">pertanyaan<br><span class="acc">akhir tahun</span></div>'
              '<div class="qs"><div class="qq" id="qa">?</div><div class="qq" id="qb">?</div><div class="qq" id="qc">?</div></div></div>')
v.js(f'tl.from("#b3", {{opacity:0, scale:.4, duration:.5, ease:B}}, {at("tiga")});')
v.js(f'tl.from("#t2", {{opacity:0, y:40, duration:.4, ease:E}}, {at("pertanyaan")});')
for i, q in enumerate("abc"):
    v.js(f'tl.from("#q{q}", {{opacity:0, scale:0, duration:.3, ease:B}}, {round(at("ini.") + i * .15, 3)});')

# S3 — apa yang berhasil
v.scene("s3", '<div class="stage"><div class="num" id="n3">PERTANYAAN #1</div>'
              '<div class="ttl" id="h3">Apa yang <span class="acc">berhasil?</span></div>'
              '<div class="card note" id="c3"><h4>Yang aku banggakan tahun ini</h4>'
              '<div class="nl" id="l31"><span class="star">★</span>Satu</div>'
              '<div class="nl" id="l32"><span class="star">★</span>Dua</div>'
              '<div class="nl" id="l33"><span class="star">★</span>Tiga</div></div></div>')
v.js(f'tl.from("#n3", {{opacity:0, y:-20, duration:.3}}, {S["s3"][0]});')
v.js(f'tl.from("#h3", {{opacity:0, y:30, duration:.4, ease:E}}, {at("apa")});')
v.js(f'tl.from("#c3", {{opacity:0, y:60, duration:.45, ease:E}}, {at("Tulis")});')
for i, t in enumerate([at("hal"), at("banggakan,"), at("sekecil")]):
    v.js(f'tl.from("#l3{i+1}", {{opacity:0, x:-40, duration:.3, ease:E}}, {t});')

# S4 — yang ditinggalkan
v.scene("s4", '<div class="stage"><div class="num" id="n4">PERTANYAAN #2</div>'
              '<div class="ttl" id="h4">Apa yang mau<br><span class="acc">ditinggalkan?</span></div>'
              '<div class="card habit" id="c4"><b>Kebiasaan yang bikin<br>kerja terburu-buru</b>'
              '<small>pilih satu saja dulu</small><div class="strike" id="sk4"></div>'
              '<div class="stamp" id="st4">TINGGALKAN</div></div></div>')
v.js(f'tl.from("#n4", {{opacity:0, y:-20, duration:.3}}, {S["s4"][0]});')
v.js(f'tl.from("#h4", {{opacity:0, y:30, duration:.4, ease:E}}, {at("apa", 3)});')
v.js(f'tl.from("#c4", {{opacity:0, x:-120, duration:.45, ease:E}}, {at("Pilih")});')
v.js(f'tl.from("#sk4", {{scaleX:0, duration:.4, ease:"power2.inOut"}}, {at("kerjamu")});')
v.js(f'tl.from("#st4", {{opacity:0, scale:2.2, duration:.35, ease:"power4.in"}}, {at("terburu-buru.")});')

# S5 — yang dikuasai
v.scene("s5", '<div class="stage"><div class="num" id="n5">PERTANYAAN #3</div>'
              '<div class="ttl" id="h5">Apa yang mau<br><span class="acc">dikuasai?</span></div>'
              '<div class="goal"><div class="card gcard" id="g51"><div class="gico">1</div><div><b>Satu keterampilan</b>'
              '<small>yang mau kamu kuasai tahun depan</small></div></div>'
              '<div class="card gcard" id="g52"><div class="gico">→</div><div><b>Langkah pertama</b>'
              '<small>ditulis untuk bulan Januari</small></div></div></div></div>')
v.js(f'tl.from("#n5", {{opacity:0, y:-20, duration:.3}}, {S["s5"][0]});')
v.js(f'tl.from("#h5", {{opacity:0, y:30, duration:.4, ease:E}}, {at("kuasai")});')
v.js(f'tl.from("#g51", {{opacity:0, y:50, duration:.4, ease:E}}, {at("Tentukan")});')
v.js(f'tl.from("#g52", {{opacity:0, y:50, duration:.4, ease:E}}, {at("langkah")});')

# S6 — 15 menit
v.scene("s6", '<div class="stage"><div class="timer" id="tm6">'
              '<svg width="452" height="452" viewBox="0 0 452 452"><circle id="arc6" cx="226" cy="226" r="210" fill="none" '
              'stroke="#F2B632" stroke-width="16" stroke-linecap="round" stroke-dasharray="1320" stroke-dashoffset="1320"/></svg>'
              '<div class="t15">15</div><div class="tm">menit</div></div>'
              '<div class="h" id="t6" style="font-size:92px;margin-top:60px">arah jadi<br><span class="acc">lebih jelas.</span></div></div>')
v.js(f'tl.from("#tm6", {{opacity:0, scale:.7, duration:.45, ease:B}}, {S["s6"][0]});')
v.js(f'tl.to("#arc6", {{attr:{{"stroke-dashoffset":0}}, duration:2.2, ease:"power1.inOut"}}, {at("menit")});')
v.js(f'tl.from("#t6", {{opacity:0, y:40, duration:.4, ease:E}}, {at("arahmu")});')

# S7 — CTA
v.scene("s7", '<div class="stage"><div class="lbl" id="l7">Naik Kelas HQ</div>'
              '<div class="bigbrand" id="t7" style="margin-top:24px">Tutup tahun,<br><span class="acc">naik kelas.</span></div>'
              '<div class="cta"><div class="pill pa" id="pq1">Simpan</div><div class="pill pb" id="pq2">Follow @naik_kelas_id</div></div></div>')
v.js(f'tl.from("#l7", {{opacity:0, duration:.3}}, {s7});')
v.js(f'tl.from("#t7", {{opacity:0, y:40, duration:.45, ease:E}}, {s7 + .1});')
v.js(f'tl.from("#pq1", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("Simpan")});')
v.js(f'tl.from("#pq2", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("follow")});')

v.captions()
v.build()

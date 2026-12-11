"""Konten motivasi: 3 Langkah Bikin Target Tahun Depan yang Jalan — Naik Kelas HQ."""
import sys
sys.path.insert(0, ".")
from kit import Video

words, voice, out = sys.argv[1:4]
fmt = sys.argv[4] if len(sys.argv) > 4 else "portrait"
brand = sys.argv[5] if len(sys.argv) > 5 else "nkhq"
v = Video(words, voice, out, fmt=fmt, brand=brand)
at = v.at

S = v.scenes([("s1", 0), ("s2", "Coba"), ("s3", "Pertama"), ("s4", "Kedua"), ("s5", "Ketiga"),
              ("s6", ("Target", 3)), ("s7", ("Tulis", 2)), ("s8", "Simpan")])

v.css("""
  :root { --bad:#FF6464; }
  .brandhdr { position:absolute; top:120px; left:0; right:0; display:flex; justify-content:center; align-items:center; gap:16px; z-index:5; }
  .brandhdr .sq { width:46px; height:46px; border-radius:12px; background:var(--acc); color:var(--bg); font:900 26px/46px Inter; text-align:center; }
  .brandhdr span { font:800 36px Inter; letter-spacing:.12em; color:var(--ink); }
  .resk { width:720px; padding:44px 50px; text-align:left; position:relative; }
  .resk h3 { font:900 52px Inter; margin-bottom:26px; }
  .resk .ln { font:700 40px Inter; color:var(--gray); margin-top:18px; display:flex; gap:16px; align-items:center; position:relative; }
  .strk { position:absolute; left:0; top:50%; height:5px; width:100%; background:var(--bad); transform-origin:left center; }
  .febk { position:absolute; right:30px; top:-50px; padding:14px 26px; border-radius:18px; background:var(--bad); color:#fff;
          font:900 36px Inter; transform:rotate(6deg); }
  .big3 { font:900 400px/0.9 Inter; color:var(--acc); letter-spacing:-.05em; }
  .numk { display:inline-block; padding:12px 30px; border-radius:18px; background:var(--acc); color:var(--bg); font:900 40px Inter; letter-spacing:.06em; }
  .ttlk { font:900 76px/1.05 Inter; letter-spacing:-.03em; margin:34px 0 46px; }
  .twok { display:flex; gap:26px; width:100%; max-width:900px; }
  .colk { flex:1; padding:34px 30px; text-align:left; }
  .colk h4 { font:800 40px Inter; margin-bottom:18px; }
  .itk { font:600 34px Inter; color:var(--gray); margin-top:12px; }
  .one { font:800 42px/1.2 Inter; color:var(--ink); margin-top:14px; }
  .okk { color:var(--ok); } .badk { color:var(--bad); }
  .tlk { width:800px; display:flex; flex-direction:column; gap:22px; }
  .mok { display:flex; align-items:center; gap:28px; padding:28px 36px; text-align:left; }
  .mok .mm { width:150px; flex:none; padding:14px 0; border-radius:16px; background:var(--card2); border:3px solid var(--acc2);
             color:var(--acc2); font:900 34px Inter; text-align:center; }
  .mok b { font:800 42px Inter; }
  .notek { width:620px; padding:50px 46px; background:#F2B632; color:#14213D; border-radius:12px; transform:rotate(-3deg);
           text-align:left; box-shadow:0 30px 60px rgba(0,0,0,.35); position:relative; }
  .notek .pin { position:absolute; top:-22px; left:50%; width:44px; height:44px; margin-left:-22px; border-radius:50%; background:#FF6464; }
  .notek small { font:800 30px Inter; letter-spacing:.1em; opacity:.7; }
  .notek div { font:900 58px/1.1 Inter; margin-top:14px; }
  .chkb { display:flex; gap:16px; margin-top:44px; }
  .bxm { width:120px; padding:18px 0; border-radius:16px; border:3px solid var(--line); font:800 30px Inter; text-align:center; color:var(--gray); }
  .stepbig { display:flex; align-items:flex-end; gap:18px; margin-top:40px; height:320px; }
  .stp { width:130px; border-radius:16px 16px 0 0; background:var(--card2); border:3px solid var(--acc2); }
  .flag { font:900 44px Inter; color:var(--acc); }
  .penk { width:760px; padding:44px 46px; text-align:left; }
  .penk small { font:700 32px Inter; color:var(--mute); }
  .penk .line { height:6px; border-radius:3px; background:var(--acc); margin-top:30px; transform-origin:left center; }
  .penk .tx { font:800 50px Inter; margin-top:22px; }
  .ctak { display:flex; gap:30px; margin-top:50px; }
  .pillk { padding:26px 40px; border-radius:24px; font:800 44px Inter; }
  .pillk.a { background:var(--acc); color:var(--bg); } .pillk.b { background:var(--card2); border:2px solid var(--acc2); color:var(--acc2); }
  .bigbrand { font:900 96px/1 Inter; letter-spacing:-.02em; }
""")

v.overlay('<div class="brandhdr" id="hdr"><div class="sq">N</div><span>NAIK KELAS HQ</span></div>')
v.js('tl.fromTo("#hdr", {opacity:0, y:-24}, {opacity:1, y:0, duration:.6, ease:E}, 0);')
s8 = S["s8"][0]
v.js(f'tl.to("#hdr", {{opacity:0, duration:.3}}, {s8});')

# S1 — hook resolusi terlupa
lns = ["Rajin olahraga", "Ikut pelatihan", "Belajar hal baru"]
lh = "".join(f'<div class="ln"><span>☐</span>{t}<div class="strk" id="sk{i}"></div></div>' for i, t in enumerate(lns))
v.scene("s1", f'<div class="stage"><div class="card resk" id="k1"><h3>Resolusi tahun ini</h3>{lh}'
              '<div class="febk" id="fb">FEBRUARI: LUPA</div></div>'
              '<div class="h" id="t1" style="font-size:92px;margin-top:70px">Sudah <span class="acc">lupa?</span></div></div>')
v.js('tl.from("#k1", {opacity:0, y:60, rotate:-3, duration:.5, ease:E}, 0.05);')
for i in range(3):
    v.js(f'tl.from("#sk{i}", {{scaleX:0, duration:.25, ease:E}}, {round(at("Februari") + i*.2, 3)});')
v.js(f'tl.from("#fb", {{opacity:0, scale:2, duration:.35, ease:"power4.in"}}, {at("sudah")});')
v.js(f'tl.from("#t1", {{opacity:0, y:40, duration:.4, ease:E}}, {at("lupa")});')

# S2 — 3 langkah
v.scene("s2", '<div class="stage"><div class="big3" id="b3">3</div>'
              '<div class="h" id="t2" style="font-size:88px">langkah target<br><span class="acc">tahun depan</span></div></div>')
v.js(f'tl.from("#b3", {{opacity:0, scale:.4, duration:.5, ease:B}}, {at("tiga")});')
v.js(f'tl.from("#t2", {{opacity:0, y:40, duration:.4, ease:E}}, {at("langkah")});')

# S3 — satu target
v.scene("s3", '<div class="stage"><div class="numk" id="n3">LANGKAH #1</div>'
              '<div class="ttlk" id="h3">Pilih satu target,<br>bukan sepuluh</div>'
              '<div class="twok"><div class="card colk" id="c3a"><h4 class="badk">✕ Sepuluh target</h4>'
              '<div class="itk">Semua mau dikejar</div><div class="itk">Tak ada yang selesai</div></div>'
              '<div class="card colk" id="c3b"><h4 class="okk">✓ Satu target</h4>'
              '<div class="one">Kuasai satu keterampilan baru di unitmu</div></div></div></div>')
v.js(f'tl.from("#n3", {{opacity:0, y:-20, duration:.3}}, {S["s3"][0]});')
v.js(f'tl.from("#h3", {{opacity:0, y:30, duration:.4, ease:E}}, {at("pilih")});')
v.js(f'tl.from("#c3a", {{opacity:0, x:-80, duration:.4, ease:E}}, {at("sepuluh")});')
v.js(f'tl.from("#c3b", {{opacity:0, x:80, duration:.4, ease:E}}, {at("kuasai")});')

# S4 — langkah kecil per bulan
mons = [("JAN", "Cari materinya", "Januari"), ("FEB", "Latihan bareng senior", "Februari"), ("MAR", "Coba di dinas", None)]
mh = "".join(f'<div class="card mok" id="mo{i}"><div class="mm">{m}</div><b>{t}</b></div>' for i, (m, t, _) in enumerate(mons))
v.scene("s4", '<div class="stage"><div class="numk" id="n4">LANGKAH #2</div>'
              f'<div class="ttlk" id="h4">Pecah jadi langkah<br>kecil per bulan</div><div class="tlk">{mh}</div></div>')
v.js(f'tl.from("#n4", {{opacity:0, y:-20, duration:.3}}, {S["s4"][0]});')
v.js(f'tl.from("#h4", {{opacity:0, y:30, duration:.4, ease:E}}, {at("pecah")});')
v.js(f'tl.from("#mo0", {{opacity:0, x:-80, duration:.4, ease:E}}, {at("Januari")});')
v.js(f'tl.from("#mo1", {{opacity:0, x:-80, duration:.4, ease:E}}, {at("Februari", 2)});')
v.js(f'tl.from("#mo2", {{opacity:0, x:-80, duration:.4, ease:E}}, {at("senior") + .3});')

# S5 — tulis & tempel, cek tiap bulan
boxes = "".join(f'<div class="bxm" id="bm{i}">{m}</div>' for i, m in enumerate(["JAN", "FEB", "MAR", "APR"]))
v.scene("s5", '<div class="stage"><div class="numk" id="n5">LANGKAH #3</div>'
              '<div class="ttlk" id="h5">Tulis, tempel,<br>cek tiap bulan</div>'
              '<div class="notek" id="nt"><div class="pin"></div><small>TARGETKU TAHUN DEPAN</small>'
              '<div>Kuasai 1 keterampilan baru</div></div>'
              f'<div class="chkb">{boxes}</div></div>')
v.js(f'tl.from("#n5", {{opacity:0, y:-20, duration:.3}}, {S["s5"][0]});')
v.js(f'tl.from("#h5", {{opacity:0, y:30, duration:.4, ease:E}}, {at("tulis")});')
v.js(f'tl.from("#nt", {{opacity:0, y:-120, rotate:8, duration:.5, ease:B}}, {at("tempel")});')
c0 = at("Cek")
for i in range(4):
    v.js(f'tl.from("#bm{i}", {{opacity:0, y:30, duration:.25, ease:E}}, {round(c0 + i*.15, 3)});')
for i in range(2):
    v.js(f'tl.to("#bm{i}", {{backgroundColor:"#3DD68C", borderColor:"#3DD68C", color:"#0B1530", duration:.2}}, {round(at("sampai") + i*.3, 3)});')

# S6 — langkah pertama
v.scene("s6", '<div class="stage"><div class="h" id="t6" style="font-size:80px">Bukan kurang <span class="badk">niat</span>…</div>'
              '<div class="h" id="t6b" style="font-size:80px;margin-top:20px">tapi belum ada<br><span class="acc">langkah pertama</span></div>'
              '<div class="stepbig" id="sb"><div class="stp" id="sp0" style="height:80px"></div><div class="stp" id="sp1" style="height:160px"></div>'
              '<div class="stp" id="sp2" style="height:240px"></div><div class="flag" id="fl">2027</div></div></div>')
v.js(f'tl.from("#t6", {{opacity:0, y:30, duration:.4, ease:E}}, {S["s6"][0]});')
v.js(f'tl.from("#t6b", {{opacity:0, y:30, duration:.4, ease:E}}, {at("tapi", 2)});')
for i in range(3):
    v.js(f'tl.from("#sp{i}", {{scaleY:0, transformOrigin:"bottom", duration:.3, ease:E}}, {round(at("langkah", 3) + i*.2, 3)});')
v.js(f'tl.from("#fl", {{opacity:0, y:30, duration:.3, ease:B}}, {round(at("langkah", 3) + .7, 3)});')

# S7 — tulis malam ini
v.scene("s7", '<div class="stage"><div class="h" id="t7" style="font-size:88px;margin-bottom:50px">Tulis <span class="acc">malam ini</span></div>'
              '<div class="card penk" id="pk"><small>Target saya tahun depan:</small>'
              '<div class="tx" id="tx">1 keterampilan baru</div><div class="line" id="ln7"></div></div></div>')
v.js(f'tl.from("#t7", {{opacity:0, y:40, duration:.4, ease:E}}, {S["s7"][0]});')
v.js(f'tl.from("#pk", {{opacity:0, y:50, duration:.4, ease:E}}, {at("targetmu", 2)});')
v.js(f'tl.from("#tx", {{opacity:0, x:-30, duration:.4, ease:E}}, {at("malam")});')
v.js(f'tl.from("#ln7", {{scaleX:0, duration:.5, ease:E}}, {at("malam") + .2});')

# S8 — CTA
v.scene("s8", '<div class="stage"><div class="lbl" id="l8">Naik Kelas HQ</div>'
              '<div class="bigbrand" id="t8" style="margin-top:24px">Satu target,<br><span class="acc">satu langkah.</span></div>'
              '<div class="ctak"><div class="pillk a" id="pq1">Simpan</div><div class="pillk b" id="pq2">Follow @naik_kelas_id</div></div></div>')
v.js(f'tl.from("#l8", {{opacity:0, duration:.3}}, {s8});')
v.js(f'tl.from("#t8", {{opacity:0, y:40, duration:.45, ease:E}}, {s8 + .1});')
v.js(f'tl.from("#pq1", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("Simpan")});')
v.js(f'tl.from("#pq2", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("follow")});')

v.captions()
v.build()

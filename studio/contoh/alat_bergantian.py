"""Konten edukasi: 3 Kebiasaan Bersihkan Alat yang Dipakai Bergantian — Naik Kelas HQ."""
import sys
sys.path.insert(0, ".")
from kit import Video

words, voice, out = sys.argv[1:4]
fmt = sys.argv[4] if len(sys.argv) > 4 else "portrait"
brand = sys.argv[5] if len(sys.argv) > 5 else "nkhq"
v = Video(words, voice, out, fmt=fmt, brand=brand)
at = v.at

S = v.scenes([("s1", 0), ("s2", "Cek"), ("s3", "Pertama"), ("s4", "Kedua"), ("s5", "Ketiga"),
              ("s6", "Kelihatannya"), ("s7", "Mulai"), ("s8", "Simpan")])

v.css("""
  :root { --bad:#FF6464; }
  .brandhdr { position:absolute; top:120px; left:0; right:0; display:flex; justify-content:center; align-items:center; gap:16px; z-index:5; }
  .brandhdr .sq { width:46px; height:46px; border-radius:12px; background:var(--acc); color:var(--bg); font:900 26px/46px Inter; text-align:center; }
  .brandhdr span { font:800 36px Inter; letter-spacing:.12em; color:var(--ink); }
  .tool { width:600px; padding:48px 46px; position:relative; text-align:center; }
  .tool svg { width:300px; height:300px; }
  .tool .nm { font:800 50px Inter; margin-top:16px; }
  .qmk { position:absolute; right:30px; top:-60px; width:150px; height:150px; border-radius:50%; background:var(--acc);
        color:var(--bg); font:900 110px/150px Inter; text-align:center; }
  .big3 { font:900 420px/0.9 Inter; color:var(--acc); letter-spacing:-.05em; }
  .numk { display:inline-block; padding:12px 30px; border-radius:18px; background:var(--acc); color:var(--bg); font:900 40px Inter; letter-spacing:.06em; }
  .ttlk { font:900 76px/1.05 Inter; letter-spacing:-.03em; margin:34px 0 46px; }
  .stepk { width:780px; display:flex; align-items:center; gap:30px; padding:34px 40px; text-align:left; margin-top:24px; }
  .icok { width:100px; height:100px; flex:none; border-radius:22px; background:var(--card2); border:3px solid var(--acc2);
         font:900 50px/96px Inter; color:var(--acc2); text-align:center; }
  .stepk b { font:800 44px/1.15 Inter; display:block; } .stepk small { font:600 32px Inter; color:var(--mute); }
  .stampk { position:absolute; right:30px; bottom:-70px; padding:14px 26px; border:6px solid var(--acc2); border-radius:16px;
           color:var(--acc2); font:900 36px Inter; letter-spacing:.06em; transform:rotate(-5deg); background:var(--bg); }
  .twok { display:flex; gap:26px; width:100%; max-width:900px; position:relative; }
  .colk { flex:1; padding:34px 30px; text-align:left; }
  .colk h4 { font:800 40px Inter; margin-bottom:22px; }
  .itk { font:600 38px Inter; color:var(--gray); margin-top:16px; display:flex; gap:14px; align-items:center; }
  .okk { color:var(--ok); } .badk { color:var(--bad); }
  .flowk { display:flex; align-items:center; gap:22px; margin-top:10px; }
  .nodek { width:230px; padding:30px 10px; text-align:center; font:800 38px/1.15 Inter; }
  .arrk { font:900 64px Inter; color:var(--acc); }
  .germ { width:34px; height:34px; border-radius:50%; background:var(--bad); position:absolute; top:-14px; }
  .chkk { width:760px; display:flex; flex-direction:column; gap:22px; }
  .rowk { display:flex; align-items:center; gap:26px; padding:28px 36px; text-align:left; font:800 44px Inter; }
  .boxk { width:64px; height:64px; flex:none; border-radius:16px; border:4px solid var(--line); font:900 44px/58px Inter; text-align:center; color:var(--bg); }
  .ctak { display:flex; gap:30px; margin-top:50px; }
  .pillk { padding:26px 40px; border-radius:24px; font:800 44px Inter; }
  .pillk.a { background:var(--acc); color:var(--bg); } .pillk.b { background:var(--card2); border:2px solid var(--acc2); color:var(--acc2); }
  .bigbrand { font:900 96px/1 Inter; letter-spacing:-.02em; }
""")

v.overlay('<div class="brandhdr" id="hdr"><div class="sq">N</div><span>NAIK KELAS HQ</span></div>')
v.js('tl.fromTo("#hdr", {opacity:0, y:-24}, {opacity:1, y:0, duration:.6, ease:E}, 0);')
s8 = S["s8"][0]
v.js(f'tl.to("#hdr", {{opacity:0, duration:.3}}, {s8});')

steth = ('<svg viewBox="0 0 200 200" fill="none" stroke="#3CC7B8" stroke-width="10" stroke-linecap="round">'
         '<path d="M50 20 v50 a40 40 0 0 0 80 0 v-50"/><path d="M90 110 v30 a30 30 0 0 0 60 0 v-20"/>'
         '<circle cx="150" cy="105" r="18" fill="#F2B632" stroke="#F2B632"/><circle cx="50" cy="20" r="6" fill="#3CC7B8"/>'
         '<circle cx="130" cy="20" r="6" fill="#3CC7B8"/></svg>')

# S1 — hook
v.scene("s1", f'<div class="stage"><div class="card tool" id="k1">{steth}<div class="nm">Stetoskop kamu</div>'
              '<div class="qmk" id="q1">?</div></div>'
              '<div class="h" id="t1" style="font-size:100px;margin-top:70px">Sudah <span class="acc">dibersihkan?</span></div></div>')
v.js('tl.from("#k1", {opacity:0, y:60, rotate:-4, duration:.5, ease:E}, 0.05);')
v.js(f'tl.from("#q1", {{opacity:0, scale:0, duration:.4, ease:B}}, {at("sudah")});')
v.js(f'tl.from("#t1", {{opacity:0, y:40, duration:.4, ease:E}}, {at("dibersihkan")});')

# S2 — 3 kebiasaan
v.scene("s2", '<div class="stage"><div class="big3" id="b3">3</div>'
              '<div class="h" id="t2" style="font-size:92px">kebiasaan <span class="acc">sederhana</span></div></div>')
v.js(f'tl.from("#b3", {{opacity:0, scale:.4, duration:.5, ease:B}}, {at("tiga")});')
v.js(f'tl.from("#t2", {{opacity:0, y:40, duration:.4, ease:E}}, {at("kebiasaan")});')

# S3 — stetoskop tiap pasien
v.scene("s3", '<div class="stage"><div class="numk" id="n3">KEBIASAAN #1</div>'
              '<div class="ttlk" id="h3">Stetoskop dibersihkan<br>tiap ganti pasien</div>'
              '<div class="card stepk" id="st3a"><div class="icok">1</div><div><b>Selesai periksa pasien</b><small>sebelum pindah ke pasien lain</small></div></div>'
              '<div class="card stepk" id="st3b"><div class="icok">2</div><div><b>Usap bagian yang<br>menempel ke kulit</b><small>pakai tisu alkohol</small></div></div></div>')
v.js(f'tl.from("#n3", {{opacity:0, y:-20, duration:.3}}, {S["s3"][0]});')
v.js(f'tl.from("#h3", {{opacity:0, y:30, duration:.4, ease:E}}, {at("bersihkan")});')
v.js(f'tl.from("#st3a", {{opacity:0, x:-120, duration:.45, ease:E}}, {at("selesai")});')
v.js(f'tl.from("#st3b", {{opacity:0, x:120, duration:.45, ease:E}}, {at("usap")});')

# S4 — manset & termometer
v.scene("s4", '<div class="stage"><div class="numk" id="n4">KEBIASAAN #2</div>'
              '<div class="ttlk" id="h4">Manset tensi &amp;<br>termometer juga</div>'
              '<div class="twok"><div class="card colk" id="c4a"><h4>Sering diingat</h4>'
              '<div class="itk"><span class="okk">✓</span>Stetoskop</div></div>'
              '<div class="card colk" id="c4b"><h4>Sering terlupa</h4>'
              '<div class="itk" id="i1"><span class="badk">✕</span>Manset tensi</div>'
              '<div class="itk" id="i2"><span class="badk">✕</span>Termometer</div></div>'
              '<div class="stampk" id="sp4">IKUTI SPO PPI</div></div></div>')
v.js(f'tl.from("#n4", {{opacity:0, y:-20, duration:.3}}, {S["s4"][0]});')
v.js(f'tl.from("#h4", {{opacity:0, y:30, duration:.4, ease:E}}, {at("manset")});')
v.js(f'tl.from("#c4a", {{opacity:0, y:50, duration:.4, ease:E}}, {at("manset") + .3});')
v.js(f'tl.from("#c4b", {{opacity:0, y:50, duration:.4, ease:E}}, {at("tensi")});')
v.js(f'tl.from("#i1", {{opacity:0, x:30, duration:.25, ease:E}}, {at("tensi") + .3});')
v.js(f'tl.from("#i2", {{opacity:0, x:30, duration:.25, ease:E}}, {at("termometer")});')
v.js(f'tl.from("#sp4", {{opacity:0, scale:2.2, duration:.35, ease:"power4.in"}}, {at("SPO")});')

# S5 — cuci tangan dulu
v.scene("s5", '<div class="stage"><div class="numk" id="n5">KEBIASAAN #3</div>'
              '<div class="ttlk" id="h5">Cuci tangan dulu,<br>baru pegang alat</div>'
              '<div class="flowk" id="f5a"><div class="card nodek">Tangan<br><span class="okk">bersih</span></div><div class="arrk">→</div>'
              '<div class="card nodek">Alat<br><span class="okk">tetap bersih</span></div></div>'
              '<div class="flowk" id="f5b" style="margin-top:30px"><div class="card nodek">Tangan<br><span class="badk">kotor</span></div><div class="arrk">→</div>'
              '<div class="card nodek">Alat<br><span class="badk">kotor lagi</span></div></div></div>')
v.js(f'tl.from("#n5", {{opacity:0, y:-20, duration:.3}}, {S["s5"][0]});')
v.js(f'tl.from("#h5", {{opacity:0, y:30, duration:.4, ease:E}}, {at("cuci")});')
v.js(f'tl.from("#f5a", {{opacity:0, y:40, duration:.4, ease:E}}, {at("memegang")});')
v.js(f'tl.from("#f5b", {{opacity:0, y:40, duration:.4, ease:E}}, {at("tangan", 2)});')

# S6 — sepele tapi jalan kuman
v.scene("s6", '<div class="stage"><div class="lbl" id="l6">Kelihatannya sepele…</div>'
              '<div class="h" id="t6" style="font-size:84px;margin:30px 0 60px">Alat bergantian =<br><span class="acc">jalan kuman</span></div>'
              '<div class="flowk" id="f6"><div class="card nodek">Pasien A</div><div class="arrk">→</div>'
              '<div class="card nodek" style="position:relative">Alat<div class="germ" id="gm" style="left:98px"></div></div>'
              '<div class="arrk">→</div><div class="card nodek">Pasien B</div></div></div>')
v.js(f'tl.from("#l6", {{opacity:0, y:20, duration:.3}}, {S["s6"][0]});')
v.js(f'tl.from("#t6", {{opacity:0, scale:.85, duration:.45, ease:B}}, {at("tapi")});')
v.js(f'tl.from("#f6", {{opacity:0, y:40, duration:.4, ease:E}}, {at("bergantian")});')
v.js(f'tl.from("#gm", {{opacity:0, scale:0, duration:.35, ease:B}}, {at("kuman")});')

# S7 — mulai shift ini
items = ["Stetoskop", "Manset &amp; termometer", "Cuci tangan dulu"]
rows = "".join(f'<div class="card rowk" id="r7{i}"><div class="boxk" id="bx{i}">✓</div>{t}</div>' for i, t in enumerate(items))
v.scene("s7", '<div class="stage"><div class="h" id="t7" style="font-size:88px;margin-bottom:50px">Mulai <span class="acc">shift ini</span></div>'
              f'<div class="chkk">{rows}</div></div>')
v.js(f'tl.from("#t7", {{opacity:0, y:40, duration:.4, ease:E}}, {S["s7"][0]});')
g0 = at("shift")
for i in range(3):
    v.js(f'tl.from("#r7{i}", {{opacity:0, x:-60, duration:.3, ease:E}}, {round(S["s7"][0] + .2 + i*.2, 3)});')
    v.js(f'tl.to("#bx{i}", {{backgroundColor:"#3DD68C", borderColor:"#3DD68C", duration:.15}}, {round(g0 + i*0.3, 3)});')

# S8 — CTA
v.scene("s8", '<div class="stage"><div class="lbl" id="l8">Naik Kelas HQ</div>'
              '<div class="bigbrand" id="t8" style="margin-top:24px">Alat bersih,<br><span class="acc">pasien aman.</span></div>'
              '<div class="ctak"><div class="pillk a" id="pk1">Simpan</div><div class="pillk b" id="pk2">Follow @naik_kelas_id</div></div></div>')
v.js(f'tl.from("#l8", {{opacity:0, duration:.3}}, {s8});')
v.js(f'tl.from("#t8", {{opacity:0, y:40, duration:.45, ease:E}}, {s8 + .1});')
v.js(f'tl.from("#pk1", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("Simpan")});')
v.js(f'tl.from("#pk2", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("follow")});')

v.captions()
v.build()

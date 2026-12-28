"""Konten edukasi: 3 kebiasaan kecil jaga privasi pasien di ruang rawat — Naik Kelas HQ."""
import sys
sys.path.insert(0, ".")
from kit import Video

words, voice, out = sys.argv[1:4]
fmt = sys.argv[4] if len(sys.argv) > 4 else "portrait"
brand = sys.argv[5] if len(sys.argv) > 5 else "nkhq"
v = Video(words, voice, out, fmt=fmt, brand=brand)
at = v.at

S = v.scenes([("s1", 0), ("s2", "Ini"), ("s3", "Pertama"), ("s4", "Kedua"), ("s5", "Ketiga"),
              ("s6", "Privasi"), ("s7", "Simpan")])

v.css("""
  :root { --bad:#FF6464; }
  .brandhdr { position:absolute; top:120px; left:0; right:0; display:flex; justify-content:center; align-items:center; gap:16px; z-index:5; }
  .brandhdr .sq { width:46px; height:46px; border-radius:12px; background:var(--acc); color:var(--bg); font:900 26px/46px Inter; text-align:center; }
  .brandhdr span { font:800 36px Inter; letter-spacing:.12em; color:var(--ink); }
  .room { position:relative; width:760px; height:420px; border-radius:36px; background:var(--card); border:3px solid var(--line); overflow:hidden; margin-bottom:60px; }
  .bedx { position:absolute; left:150px; right:150px; bottom:70px; height:120px; border-radius:24px; background:var(--card2); border:4px solid var(--line); }
  .pillow { position:absolute; left:170px; bottom:170px; width:150px; height:70px; border-radius:30px; background:color-mix(in srgb, var(--acc2) 35%, var(--card)); }
  .eyes { position:absolute; top:40px; right:50px; display:flex; gap:18px; }
  .eye { width:70px; height:70px; border-radius:50%; background:var(--card2); border:4px solid var(--bad); color:var(--bad); font:900 34px/62px Inter; text-align:center; }
  .cur { position:absolute; top:0; bottom:0; width:50%; background:repeating-linear-gradient(90deg, color-mix(in srgb, var(--acc2) 55%, var(--card)) 0 34px, color-mix(in srgb, var(--acc2) 35%, var(--card)) 34px 68px); }
  .cur.l { left:0; } .cur.r { right:0; }
  .rail { position:absolute; top:0; left:0; right:0; height:16px; background:var(--line); z-index:3; }
  .lockok { position:absolute; inset:0; display:flex; align-items:center; justify-content:center; font:900 64px Inter; color:var(--ok); z-index:4; }
  .big3 { font:900 400px/0.9 Inter; color:var(--acc); letter-spacing:-.05em; }
  .num { display:inline-block; padding:12px 30px; border-radius:18px; background:var(--acc); color:var(--bg); font:900 40px Inter; letter-spacing:.06em; }
  .ttl { font:900 80px/1.05 Inter; letter-spacing:-.03em; margin:34px 0 46px; }
  .tagrow { display:flex; gap:22px; margin-top:10px; }
  .tagx { padding:22px 34px; border-radius:22px; background:var(--card2); border:2px solid var(--acc2); color:var(--acc2); font:800 40px Inter; }
  .places { display:flex; gap:24px; }
  .plc { width:250px; padding:40px 10px 34px; text-align:center; position:relative; }
  .plc .ic { font:900 76px Inter; color:var(--acc2); }
  .plc b { display:block; font:800 46px Inter; margin-top:14px; }
  .plc .xx { position:absolute; top:-22px; right:-14px; width:72px; height:72px; border-radius:50%; background:var(--bad); color:#fff; font:900 42px/72px Inter; text-align:center; }
  .bubq { margin-top:50px; padding:28px 38px; border-radius:34px; border-bottom-left-radius:8px; background:var(--card2); font:700 44px Inter; }
  .mon { position:relative; width:760px; padding:34px 40px 40px; text-align:left; overflow:hidden; }
  .mon h5 { font:800 40px Inter; color:var(--acc2); margin-bottom:22px; }
  .ln { height:30px; border-radius:10px; background:var(--card2); margin-top:18px; }
  .lockpane { position:absolute; inset:0; background:color-mix(in srgb, var(--bg) 88%, transparent); display:flex; flex-direction:column; align-items:center; justify-content:center; gap:14px; }
  .lockpane .lk { width:120px; height:120px; border-radius:30px; background:var(--acc); color:var(--bg); font:900 70px/120px Inter; text-align:center; }
  .lockpane b { font:800 50px Inter; color:var(--ok); }
  .stand { width:200px; height:40px; margin:0 auto; background:var(--card2); border-radius:0 0 20px 20px; }
  .cta { display:flex; gap:30px; margin-top:50px; }
  .pill { padding:26px 40px; border-radius:24px; font:800 44px Inter; }
  .pill.a { background:var(--acc); color:var(--bg); } .pill.b { background:var(--card2); border:2px solid var(--acc2); color:var(--acc2); }
  .bigbrand { font:900 100px/1 Inter; letter-spacing:-.02em; }
""")

v.overlay('<div class="brandhdr" id="hdr"><div class="sq">N</div><span>NAIK KELAS HQ</span></div>')
v.js('tl.fromTo("#hdr", {opacity:0, y:-24}, {opacity:1, y:0, duration:.6, ease:E}, 0);')

# S1 hook: kamar terbuka, banyak mata melihat
v.scene("s1", '<div class="stage"><div class="room" id="rm1"><div class="pillow"></div><div class="bedx"></div>'
        '<div class="eyes"><div class="eye" id="ey1">!</div><div class="eye" id="ey2">!</div><div class="eye" id="ey3">!</div></div></div>'
        '<div class="h" id="t1" style="font-size:92px">Pasien malu karena<br><span class="acc">privasinya</span><br>nggak dijaga</div></div>')
v.js('tl.from("#rm1", {opacity:0, y:60, duration:.5, ease:E}, 0.05);')
for i in range(3):
    v.js(f'tl.from("#ey{i+1}", {{opacity:0, scale:0, duration:.3, ease:B}}, {round(at("privasinya") + i*0.2, 3)});')
v.js(f'tl.from("#t1", {{opacity:0, y:40, duration:.4, ease:E}}, {at("malu")});')

# S2 3 kebiasaan
v.scene("s2", '<div class="stage"><div class="lbl" id="l2">Kebiasaan kecil</div>'
              '<div class="big3" id="b3" style="margin-top:20px">3</div>'
              '<div class="h" id="t2" style="font-size:84px">biar pasien<br><span class="acc">merasa aman</span></div></div>')
v.js(f'tl.from("#l2", {{opacity:0, y:20, duration:.35}}, {S["s2"][0]});')
v.js(f'tl.from("#b3", {{opacity:0, scale:.4, duration:.5, ease:B}}, {at("tiga")});')
v.js(f'tl.from("#t2", {{opacity:0, y:40, duration:.4, ease:E}}, {at("merasa")});')

# S3 tirai
v.scene("s3", '<div class="stage"><div class="num" id="n3">KEBIASAAN #1</div>'
              '<div class="ttl" id="h3">Tutup tirai<br>sebelum memeriksa</div>'
              '<div class="room" id="rm3" style="height:340px"><div class="rail"></div><div class="pillow"></div><div class="bedx"></div>'
              '<div class="cur l" id="cl3"></div><div class="cur r" id="cr3"></div><div class="lockok" id="ok3">✓ Tertutup</div></div>'
              '<div class="tagrow"><div class="tagx" id="tg1">Ketuk dulu</div><div class="tagx" id="tg2">Sebut nama & tujuan</div></div></div>')
v.js(f'tl.from("#n3", {{opacity:0, y:-20, duration:.3}}, {S["s3"][0]});')
v.js(f'tl.from("#h3", {{opacity:0, y:30, duration:.4, ease:E}}, {at("tutup")});')
v.js(f'tl.from("#rm3", {{opacity:0, y:40, duration:.4, ease:E}}, {at("tutup")});')
v.js(f'tl.from("#cl3", {{xPercent:-100, duration:.7, ease:E}}, {at("tirai")});')
v.js(f'tl.from("#cr3", {{xPercent:100, duration:.7, ease:E}}, {at("tirai")});')
v.js(f'tl.from("#ok3", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("balutan")});')
v.js(f'tl.from("#tg1", {{opacity:0, scale:.6, duration:.3, ease:B}}, {at("ketuk")});')
v.js(f'tl.from("#tg2", {{opacity:0, scale:.6, duration:.3, ease:B}}, {at("sebut")});')

# S4 area umum
pl = [("lift", "Lift", "▤"), ("lorong", "Lorong", "⇄"), ("kantin", "Kantin", "☕")]
cards = "".join(f'<div class="card plc" id="pl{i}"><div class="ic">{ic}</div><b>{t}</b><div class="xx" id="px{i}">✕</div></div>'
                for i, (_, t, ic) in enumerate(pl))
v.scene("s4", '<div class="stage"><div class="num" id="n4">KEBIASAAN #2</div>'
              '<div class="ttl" id="h4">Jangan bahas<br>kondisi pasien di sini</div>'
              f'<div class="places">{cards}</div>'
              '<div class="bubq" id="bq4">Bisa saja itu keluarganya.</div></div>')
v.js(f'tl.from("#n4", {{opacity:0, y:-20, duration:.3}}, {S["s4"][0]});')
v.js(f'tl.from("#h4", {{opacity:0, y:30, duration:.4, ease:E}}, {at("jangan")});')
for i, (w, _, _) in enumerate(pl):
    v.js(f'tl.from("#pl{i}", {{opacity:0, y:60, duration:.35, ease:E}}, {at(w)});')
    v.js(f'tl.from("#px{i}", {{opacity:0, scale:0, duration:.3, ease:B}}, {round(at(w) + .3, 3)});')
v.js(f'tl.from("#bq4", {{opacity:0, y:30, duration:.35, ease:E}}, {at("orang")});')

# S5 kunci layar
v.scene("s5", '<div class="stage"><div class="num" id="n5">KEBIASAAN #3</div>'
              '<div class="ttl" id="h5">Kunci layar<br>saat tinggalkan meja</div>'
              '<div><div class="card mon" id="mn5"><h5>REKAM MEDIS PASIEN</h5>'
              '<div class="ln" style="width:90%"></div><div class="ln" style="width:70%"></div><div class="ln" style="width:82%"></div><div class="ln" style="width:60%"></div>'
              '<div class="lockpane" id="lp5"><div class="lk">✓</div><b>Layar terkunci</b></div></div><div class="stand"></div></div>'
              '<div class="sub" id="s5b" style="margin-top:40px">Rekam medis bukan tontonan.</div></div>')
v.js(f'tl.from("#n5", {{opacity:0, y:-20, duration:.3}}, {S["s5"][0]});')
v.js(f'tl.from("#h5", {{opacity:0, y:30, duration:.4, ease:E}}, {at("kunci")});')
v.js(f'tl.from("#mn5", {{opacity:0, y:50, duration:.4, ease:E}}, {at("layar")});')
v.js(f'tl.from("#lp5", {{opacity:0, duration:.4}}, {at("tinggalkan")});')
v.js(f'tl.from("#s5b", {{opacity:0, y:20, duration:.35, ease:E}}, {at("rekam")});')

# S6 quote
v.scene("s6", '<div class="stage"><div class="lbl" id="l6">Ingat ini</div>'
              '<div class="h" id="t6" style="margin-top:30px;font-size:110px">Privasi dijaga,</div>'
              '<div class="h" id="t6b" style="font-size:100px"><span class="acc">kepercayaan<br>pasien tumbuh.</span></div></div>')
v.js(f'tl.from("#l6", {{opacity:0, y:20, duration:.3}}, {S["s6"][0]});')
v.js(f'tl.from("#t6", {{opacity:0, scale:.85, duration:.45, ease:B}}, {S["s6"][0] + .05});')
v.js(f'tl.from("#t6b", {{opacity:0, y:30, duration:.4, ease:E}}, {at("kepercayaan")});')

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

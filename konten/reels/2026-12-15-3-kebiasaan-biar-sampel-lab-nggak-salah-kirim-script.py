"""Konten edukasi: 3 Kebiasaan Biar Sampel Lab Nggak Salah Kirim — Naik Kelas HQ."""
import sys
sys.path.insert(0, ".")
from kit import Video

words, voice, out = sys.argv[1:4]
fmt = sys.argv[4] if len(sys.argv) > 4 else "portrait"
brand = sys.argv[5] if len(sys.argv) > 5 else "nkhq"
v = Video(words, voice, out, fmt=fmt, brand=brand)
at = v.at

S = v.scenes([("s1", 0), ("s2", "Seringnya"), ("s3", "Ini"), ("s4", "Pertama"), ("s5", "Kedua"),
              ("s6", "Ketiga"), ("s7", "Satu"), ("s8", "Simpan")])

v.css("""
  :root { --bad:#FF6464; }
  .brandhdr { position:absolute; top:120px; left:0; right:0; display:flex; justify-content:center; align-items:center; gap:16px; z-index:5; }
  .brandhdr .sq { width:46px; height:46px; border-radius:12px; background:var(--acc); color:var(--bg); font:900 26px/46px Inter; text-align:center; }
  .brandhdr span { font:800 36px Inter; letter-spacing:.12em; color:var(--ink); }
  .tubewrap { position:relative; display:flex; gap:40px; align-items:flex-end; }
  .tube { width:130px; height:420px; border-radius:20px 20px 65px 65px; background:rgba(255,255,255,.08); border:4px solid #C8D1E0; position:relative; overflow:hidden; }
  .tube .cap { position:absolute; top:-4px; left:-4px; right:-4px; height:70px; border-radius:16px 16px 6px 6px; background:#7B3FE4; }
  .tube .blood { position:absolute; left:0; right:0; bottom:0; height:55%; background:#C0263A; }
  .tube .lab { position:absolute; left:8px; right:8px; top:110px; height:170px; background:#F4F6FA; border-radius:6px;
               color:#14213D; font:900 64px/170px Inter; text-align:center; }
  .stampd { position:absolute; left:110px; top:250px; white-space:nowrap; padding:16px 30px; border:7px solid var(--bad); color:var(--bad);
            border-radius:16px; font:900 60px Inter; letter-spacing:.06em; transform:rotate(-12deg); background:rgba(7,18,38,.85); }
  .needle { font:900 54px Inter; color:var(--bad); margin-top:34px; }
  .big3 { font:900 400px/0.9 Inter; color:var(--acc); letter-spacing:-.05em; }
  .numk { display:inline-block; padding:12px 30px; border-radius:18px; background:var(--acc); color:var(--bg); font:900 40px Inter; letter-spacing:.06em; }
  .ttlk { font:900 72px/1.05 Inter; letter-spacing:-.03em; margin:30px 0 44px; }
  .okk { color:var(--ok); } .badk { color:var(--bad); }
  .bedk { width:860px; padding:36px 40px; display:flex; align-items:center; gap:34px; text-align:left; }
  .bedk .ic { width:150px; height:150px; flex:none; border-radius:28px; background:var(--card2); border:3px solid var(--acc2);
              color:var(--acc2); font:900 40px/150px Inter; text-align:center; }
  .bedk b { font:800 46px/1.2 Inter; display:block; }
  .bedk small { font:600 34px Inter; color:var(--gray); display:block; margin-top:10px; }
  .wrongk { width:860px; margin-top:28px; padding:30px 40px; text-align:left; border-color:var(--bad); font:800 42px/1.25 Inter; position:relative; }
  .wrongk .xx { color:var(--bad); margin-right:16px; }
  .trip { display:flex; gap:22px; }
  .trc { width:280px; padding:30px 18px; text-align:center; position:relative; }
  .trc .tc { font:800 40px Inter; margin-top:16px; }
  .trc .ico { width:110px; height:110px; margin:0 auto; border-radius:24px; background:var(--card2); border:3px solid var(--line); }
  .trc .ck { position:absolute; top:-26px; right:-14px; width:66px; height:66px; border-radius:50%; background:var(--ok); color:var(--bg);
             font:900 42px/66px Inter; text-align:center; }
  .eqk { margin-top:44px; width:900px; padding:30px 36px; font:800 44px/1.25 Inter; border-color:var(--acc2); }
  .eqk span { color:var(--acc2); }
  .lblcard { width:760px; padding:40px 46px; background:#F4F6FA; color:#14213D; border-radius:22px; text-align:left; box-shadow:0 30px 60px rgba(0,0,0,.35); }
  .lblcard .r { font:700 38px Inter; margin-top:14px; display:flex; justify-content:space-between; border-bottom:3px dashed #C8D1E0; padding-bottom:10px; }
  .lblcard .r b { font:900 38px Inter; }
  .jamk { color:#C0263A; }
  .sendk { margin-top:50px; display:flex; align-items:center; gap:30px; }
  .sendk .ar { font:900 80px Inter; color:var(--acc); }
  .sendk .bx { padding:24px 36px; border-radius:22px; background:var(--card2); border:3px solid var(--acc2); color:var(--acc2); font:900 44px Inter; }
  .eqbig { font:900 92px/1.05 Inter; letter-spacing:-.03em; }
  .ctak { display:flex; gap:30px; margin-top:50px; }
  .pillk { padding:26px 40px; border-radius:24px; font:800 44px Inter; }
  .pillk.a { background:var(--acc); color:var(--bg); } .pillk.b { background:var(--card2); border:2px solid var(--acc2); color:var(--acc2); }
  .bigbrand { font:900 96px/1 Inter; letter-spacing:-.02em; }
""")

v.overlay('<div class="brandhdr" id="hdr"><div class="sq">N</div><span>NAIK KELAS HQ</span></div>')
v.js('tl.fromTo("#hdr", {opacity:0, y:-24}, {opacity:1, y:0, duration:.6, ease:E}, 0);')
s8 = S["s8"][0]
v.js(f'tl.to("#hdr", {{opacity:0, duration:.3}}, {s8});')

def tube(i, txt):
    return (f'<div class="tube" id="tb{i}"><div class="cap"></div><div class="blood"></div>'
            f'<div class="lab" id="lb{i}">{txt}</div></div>')

# S1 — hook
v.scene("s1", '<div class="stage"><div class="tubewrap" id="tw1">' + tube(1, "?") +
              '<div class="stampd" id="st1">DITOLAK</div></div>'
              '<div class="h" id="t1" style="font-size:84px;margin-top:60px">Pasien harus<br><span class="badk">ditusuk ulang?</span></div></div>')
v.js('tl.from("#tw1", {opacity:0, y:80, duration:.5, ease:E}, 0.05);')
v.js(f'tl.from("#st1", {{opacity:0, scale:2.2, duration:.3, ease:"power4.in"}}, {at("ditolak")});')
v.js(f'tl.from("#t1", {{opacity:0, y:40, duration:.4, ease:E}}, {at("pasien")});')

# S2 — bukan teknik, tapi label
v.scene("s2", '<div class="stage"><div class="h" id="t2a" style="font-size:80px">Bukan <span class="badk" style="text-decoration:line-through">tekniknya</span></div>'
              '<div class="h" id="t2b" style="font-size:96px;margin-top:30px">tapi <span class="acc">labelnya</span></div>'
              '<div class="tubewrap" style="margin-top:60px" id="tw2">' + tube(2, "✕") + '</div></div>')
v.js(f'tl.from("#t2a", {{opacity:0, y:30, duration:.4, ease:E}}, {S["s2"][0]});')
v.js(f'tl.from("#t2b", {{opacity:0, y:30, duration:.4, ease:E}}, {at("tapi")});')
v.js(f'tl.from("#tw2", {{opacity:0, y:60, duration:.4, ease:E}}, {at("label")});')
v.js(f'tl.fromTo("#lb2", {{backgroundColor:"#F4F6FA"}}, {{backgroundColor:"#FFB3B3", duration:.25, repeat:3, yoyo:true}}, {at("label") + .2});')

# S3 — 3 kebiasaan
v.scene("s3", '<div class="stage"><div class="big3" id="b3">3</div>'
              '<div class="h" id="t3" style="font-size:84px">kebiasaan biar sampel<br><span class="acc">nggak salah kirim</span></div></div>')
v.js(f'tl.from("#b3", {{opacity:0, scale:.4, duration:.5, ease:B}}, {at("tiga")});')
v.js(f'tl.from("#t3", {{opacity:0, y:40, duration:.4, ease:E}}, {at("kebiasaan")});')

# S4 — label di samping pasien
v.scene("s4", '<div class="stage"><div class="numk" id="n4">KEBIASAAN #1</div>'
              '<div class="ttlk" id="h4">Tempel label di<br>samping pasien</div>'
              '<div class="card bedk" id="bd4"><div class="ic">BED</div><div><b>Identitas dicocokkan dulu</b>'
              '<small>baru label ditempel ke tabung</small></div></div>'
              '<div class="card wrongk" id="wr4"><span class="xx">✕</span>Label disiapkan duluan di meja</div></div>')
v.js(f'tl.from("#n4", {{opacity:0, y:-20, duration:.3}}, {S["s4"][0]});')
v.js(f'tl.from("#h4", {{opacity:0, y:30, duration:.4, ease:E}}, {at("tempel")});')
v.js(f'tl.from("#bd4", {{opacity:0, x:-80, duration:.4, ease:E}}, {at("setelah")});')
v.js(f'tl.from("#wr4", {{opacity:0, scale:.8, duration:.35, ease:B}}, {at("Jangan")});')

# S5 — cocokkan 3 hal
items = [("Label", "label", 2), ("Formulir", "formulir", 1), ("Gelang", "gelang", 1)]
th = "".join(f'<div class="card trc" id="tc{i}"><div class="ico"></div><div class="tc">{t}</div><div class="ck" id="ck{i}">✓</div></div>'
             for i, (t, _, _) in enumerate(items))
v.scene("s5", '<div class="stage"><div class="numk" id="n5">KEBIASAAN #2</div>'
              f'<div class="ttlk" id="h5">Cocokkan tiga<br>sekaligus</div><div class="trip">{th}</div>'
              '<div class="card eqk" id="eq5">Nama + tanggal lahir <span>sama persis</span></div></div>')
v.js(f'tl.from("#n5", {{opacity:0, y:-20, duration:.3}}, {S["s5"][0]});')
v.js(f'tl.from("#h5", {{opacity:0, y:30, duration:.4, ease:E}}, {at("cocokkan")});')
for i, (_, w, n) in enumerate(items):
    t = at(w if w != "label" else "label,") if False else None
lbl2 = [x for x in v.W if x["word"].lower().startswith("label")][2]["start"]
times = [round(lbl2, 3), at("formulir"), at("gelang")]
for i, t in enumerate(times):
    v.js(f'tl.from("#tc{i}", {{opacity:0, y:50, duration:.35, ease:E}}, {t});')
    v.js(f'tl.from("#ck{i}", {{opacity:0, scale:0, duration:.3, ease:B}}, {round(at("Nama") + i*.25, 3)});')
v.js(f'tl.from("#eq5", {{opacity:0, y:40, duration:.4, ease:E}}, {at("Nama")});')

# S6 — jam pengambilan + kirim segera
v.scene("s6", '<div class="stage"><div class="numk" id="n6">KEBIASAAN #3</div>'
              '<div class="ttlk" id="h6">Tulis jam ambil,<br>kirim segera</div>'
              '<div class="lblcard" id="lc6"><div class="r">Nama <b>Tn. Contoh</b></div><div class="r">Tgl lahir <b>__/__/____</b></div>'
              '<div class="r">Jam ambil <b class="jamk" id="jm6">08.15</b></div></div>'
              '<div class="sendk" id="sd6"><div class="ar">→</div><div class="bx">Kirim ke lab</div></div></div>')
v.js(f'tl.from("#n6", {{opacity:0, y:-20, duration:.3}}, {S["s6"][0]});')
v.js(f'tl.from("#h6", {{opacity:0, y:30, duration:.4, ease:E}}, {at("tulis")});')
v.js(f'tl.from("#lc6", {{opacity:0, y:60, duration:.4, ease:E}}, {at("jam")});')
v.js(f'tl.from("#jm6", {{opacity:0, scale:1.8, duration:.3, ease:B}}, {at("pengambilan") + .3});')
v.js(f'tl.from("#sd6", {{opacity:0, x:-80, duration:.4, ease:E}}, {at("kirim", 2)});')

# S7 — penutup pesan
v.scene("s7", '<div class="stage"><div class="eqbig" id="t7a">1 label benar</div>'
              '<div class="eqbig" id="t7b" style="margin-top:30px">= <span class="acc">1 tusukan</span> saja</div></div>')
v.js(f'tl.from("#t7a", {{opacity:0, y:40, duration:.4, ease:E}}, {S["s7"][0]});')
v.js(f'tl.from("#t7b", {{opacity:0, y:40, duration:.4, ease:E}}, {at("menyelamatkan")});')

# S8 — CTA
v.scene("s8", '<div class="stage"><div class="lbl" id="l8">Naik Kelas HQ</div>'
              '<div class="bigbrand" id="t8" style="margin-top:24px">Label dulu,<br><span class="acc">baru kirim.</span></div>'
              '<div class="ctak"><div class="pillk a" id="pq1">Simpan</div><div class="pillk b" id="pq2">Follow @naik_kelas_id</div></div></div>')
v.js(f'tl.from("#l8", {{opacity:0, duration:.3}}, {s8});')
v.js(f'tl.from("#t8", {{opacity:0, y:40, duration:.45, ease:E}}, {s8 + .1});')
v.js(f'tl.from("#pq1", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("Simpan")});')
v.js(f'tl.from("#pq2", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("follow")});')

v.captions()
v.build()

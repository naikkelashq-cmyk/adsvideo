"""Konten edukasi: 3 kebiasaan biar info penting di grup WA ruangan nggak tenggelam — Naik Kelas HQ."""
import sys
sys.path.insert(0, ".")
from kit import Video

words, voice, out = sys.argv[1:4]
fmt = sys.argv[4] if len(sys.argv) > 4 else "portrait"
brand = sys.argv[5] if len(sys.argv) > 5 else "nkhq"
v = Video(words, voice, out, fmt=fmt, brand=brand)
at = v.at

S = v.scenes([("s1", 0), ("s2", "Coba"), ("s3", "Pertama"), ("s4", "Kedua"), ("s5", "Ketiga"),
              ("s6", ("satu", 3)), ("s7", "Simpan")])

v.css("""
  :root { --bad:#FF6464; }
  .brandhdr { position:absolute; top:120px; left:0; right:0; display:flex; justify-content:center; align-items:center; gap:16px; z-index:5; }
  .brandhdr .sq { width:46px; height:46px; border-radius:12px; background:var(--acc); color:var(--bg); font:900 26px/46px Inter; text-align:center; }
  .brandhdr span { font:800 36px Inter; letter-spacing:.12em; color:var(--ink); }
  .phone { width:700px; height:640px; padding:0; overflow:hidden; position:relative; text-align:left; }
  .ptop { position:relative; z-index:3; height:96px; background:var(--card2); display:flex; align-items:center; gap:20px; padding:0 30px; border-bottom:2px solid var(--line); }
  .ava { width:58px; height:58px; border-radius:50%; background:var(--acc2); color:var(--bg); font:900 28px/58px Inter; text-align:center; }
  .ptop b { font:800 34px Inter; display:block; } .ptop small { font:600 24px Inter; color:var(--mute); }
  .feed { position:absolute; left:26px; right:26px; bottom:26px; display:flex; flex-direction:column; gap:14px; }
  .msg { align-self:flex-start; max-width:560px; padding:16px 24px; border-radius:24px; border-bottom-left-radius:6px;
         background:var(--card2); font:600 30px/1.25 Inter; color:var(--gray); }
  .msg.me { align-self:flex-end; background:#1E4F5A; border-bottom-left-radius:24px; border-bottom-right-radius:6px; color:var(--ink); }
  .msg.imp { border:3px solid var(--acc); color:var(--ink); font-weight:800; }
  .nm { display:block; font:700 22px Inter; color:var(--acc2); margin-bottom:4px; }
  .big3 { font:900 400px/0.9 Inter; color:var(--acc); letter-spacing:-.05em; }
  .num { display:inline-block; padding:12px 30px; border-radius:18px; background:var(--acc); color:var(--bg); font:900 40px Inter; letter-spacing:.06em; }
  .ttl { font:900 78px/1.05 Inter; letter-spacing:-.03em; margin:30px 0 44px; }
  .bubx { width:820px; padding:34px 40px; border-radius:34px; border-bottom-left-radius:8px; background:var(--card2); text-align:left;
          font:700 44px/1.25 Inter; position:relative; }
  .tagk { display:inline-block; padding:6px 18px; border-radius:12px; background:var(--acc); color:var(--bg); font:900 40px Inter; margin-right:10px; }
  .tagj { display:inline-block; padding:6px 18px; border-radius:12px; background:var(--acc2); color:var(--bg); font:900 40px Inter; margin-right:10px; }
  .bubx2 { margin-top:26px; }
  .info { width:820px; padding:30px 40px; text-align:left; }
  .irow { display:flex; align-items:center; gap:26px; padding:20px 0; border-bottom:2px solid var(--line); }
  .irow:last-child { border-bottom:none; }
  .ik { width:190px; flex:none; font:900 40px Inter; color:var(--acc); }
  .iv { font:700 42px Inter; color:var(--ink); }
  .reps { width:820px; display:flex; flex-direction:column; gap:16px; margin-top:24px; }
  .rep { align-self:flex-end; padding:18px 30px; border-radius:26px; border-bottom-right-radius:6px; background:#1E4F5A; font:700 38px Inter; }
  .pin { position:absolute; right:26px; top:-30px; padding:10px 22px; border-radius:14px; background:var(--acc); color:var(--bg); font:900 28px Inter; letter-spacing:.08em; }
  .warn { width:780px; padding:46px 44px; border:4px solid var(--bad); display:flex; align-items:center; gap:34px; text-align:left; }
  .xx { width:130px; height:130px; flex:none; border-radius:50%; background:var(--bad); color:var(--bg); font:900 90px/130px Inter; text-align:center; }
  .warn b { font:900 54px/1.1 Inter; display:block; } .warn small { font:700 36px Inter; color:var(--gray); }
  .ctabox { display:flex; gap:30px; margin-top:54px; }
  .pillx { padding:26px 44px; border-radius:24px; font:800 46px Inter; }
  .pillx.a { background:var(--acc); color:var(--bg); } .pillx.b { background:var(--card2); border:2px solid var(--acc2); color:var(--acc2); }
  .bigbrand { font:900 100px/1 Inter; letter-spacing:-.02em; }
""")

v.overlay('<div class="brandhdr" id="hdr"><div class="sq">N</div><span>NAIK KELAS HQ</span></div>')
v.js('tl.fromTo("#hdr", {opacity:0, y:-24}, {opacity:1, y:0, duration:.6, ease:E}, 0);')
s7 = S["s7"][0]
v.js(f'tl.to("#hdr", {{opacity:0, duration:.3}}, {s7});')

# S1 — hook: pesan penting tenggelam
chat = [("Kepala Ruangan", "Rapat ruangan Senin jam 13.00, semua hadir ya", "imp"),
        ("Rina", "Selamat pagi semua", ""), ("", "Pagi kak", "me"), ("Dimas", "Ada yang lihat charger?", ""),
        ("Sari", "Siap kak", ""), ("", "Mantap", "me"), ("Rina", "Nanti siang pesan makan?", "")]
msgs = "".join(f'<div class="msg {c}" id="cm{i}">' + (f'<span class="nm">{n}</span>' if n else "") + f'{t}</div>'
               for i, (n, t, c) in enumerate(chat))
v.scene("s1", '<div class="stage"><div class="card phone" id="ph1"><div class="ptop"><div class="ava">R</div>'
              '<div><b>Grup Ruangan</b><small>32 anggota</small></div></div>'
              f'<div class="feed" id="fd1">{msgs}</div></div>'
              '<div class="h" id="t1" style="font-size:96px;margin-top:56px">Info penting<br><span class="acc">tenggelam?</span></div></div>')
v.js('tl.from("#ph1", {opacity:0, y:60, duration:.45, ease:E}, 0.05);')
for i in range(1, len(chat)):
    v.js(f'tl.from("#cm{i}", {{opacity:0, height:0, padding:0, marginTop:0, duration:.18, ease:E}}, {round(0.5 + i*0.32, 3)});')
v.js(f'tl.to("#cm0", {{opacity:.25, duration:.4}}, {at("tenggelam?")});')
v.js(f'tl.from("#t1", {{opacity:0, y:40, duration:.4, ease:E}}, {at("sering")});')

# S2 — 3 kebiasaan
v.scene("s2", '<div class="stage"><div class="big3" id="b3">3</div>'
              '<div class="h" id="t2" style="font-size:92px">kebiasaan<br><span class="acc">grup rapi</span></div></div>')
v.js(f'tl.from("#b3", {{opacity:0, scale:.4, duration:.5, ease:B}}, {at("tiga")});')
v.js(f'tl.from("#t2", {{opacity:0, y:40, duration:.4, ease:E}}, {at("kebiasaan")});')

# S3 — kata kunci di depan
v.scene("s3", '<div class="stage"><div class="num" id="n3">KEBIASAAN #1</div>'
              '<div class="ttl" id="h3">Kata kunci<br>di depan</div>'
              '<div class="bubx" id="bx1"><span class="tagk" id="tk1">PENTING</span>Rapat ruangan Senin 13.00</div>'
              '<div class="bubx bubx2" id="bx2"><span class="tagj" id="tk2">JADWAL</span>Tukar dinas minggu depan</div></div>')
v.js(f'tl.from("#n3", {{opacity:0, y:-20, duration:.3}}, {S["s3"][0]});')
v.js(f'tl.from("#h3", {{opacity:0, y:30, duration:.4, ease:E}}, {at("taruh")});')
v.js(f'tl.from("#bx1", {{opacity:0, x:-100, duration:.4, ease:E}}, {at("tulis")});')
v.js(f'tl.from("#tk1", {{opacity:0, scale:2, duration:.3, ease:"power4.in"}}, {at("PENTING")});')
v.js(f'tl.from("#bx2", {{opacity:0, x:-100, duration:.4, ease:E}}, {at("JADWAL,")});')

# S4 — satu pesan satu urusan
v.scene("s4", '<div class="stage"><div class="num" id="n4">KEBIASAAN #2</div>'
              '<div class="ttl" id="h4">Satu pesan,<br>satu urusan</div>'
              '<div class="card info" id="if4">'
              '<div class="irow" id="ir1"><div class="ik">SIAPA</div><div class="iv">Tim dinas pagi</div></div>'
              '<div class="irow" id="ir2"><div class="ik">APA</div><div class="iv">Cek gelang identitas</div></div>'
              '<div class="irow" id="ir3"><div class="ik">KAPAN</div><div class="iv">Selasa, 08.00</div></div></div></div>')
v.js(f'tl.from("#n4", {{opacity:0, y:-20, duration:.3}}, {S["s4"][0]});')
v.js(f'tl.from("#h4", {{opacity:0, y:30, duration:.4, ease:E}}, {at("satu", 1)});')
v.js(f'tl.from("#if4", {{opacity:0, y:50, duration:.4, ease:E}}, {at("sebut")});')
for i, wd in enumerate(["siapa,", "apa,", "kapan,"]):
    v.js(f'tl.from("#ir{i+1}", {{opacity:0, x:40, duration:.3, ease:E}}, {at(wd)});')

# S5 — balasan singkat + sematkan
v.scene("s5", '<div class="stage"><div class="num" id="n5">KEBIASAAN #3</div>'
              '<div class="ttl" id="h5">Minta balasan<br>singkat</div>'
              '<div class="bubx" id="bx5"><span class="tagk">PENTING</span>Rapat ruangan Senin 13.00'
              '<div class="pin" id="pn5">DISEMATKAN</div></div>'
              '<div class="reps"><div class="rep" id="rp1">Oke - Rina</div><div class="rep" id="rp2">Oke - Dimas</div>'
              '<div class="rep" id="rp3">Oke - Sari</div></div></div>')
v.js(f'tl.from("#n5", {{opacity:0, y:-20, duration:.3}}, {S["s5"][0]});')
v.js(f'tl.from("#h5", {{opacity:0, y:30, duration:.4, ease:E}}, {at("minta")});')
v.js(f'tl.from("#bx5", {{opacity:0, y:40, duration:.4, ease:E}}, {at("cukup")});')
for i, t in enumerate([at("oke"), at("plus"), at("nama,")]):
    v.js(f'tl.from("#rp{i+1}", {{opacity:0, x:60, duration:.28, ease:E}}, {t});')
v.js(f'tl.from("#pn5", {{opacity:0, scale:2.2, duration:.35, ease:"power4.in"}}, {at("sematkan")});')

# S6 — data pasien
v.scene("s6", '<div class="stage"><div class="lbl" id="l6">Satu lagi</div>'
              '<div class="h" id="t6" style="font-size:96px;margin:30px 0 60px">Data pasien<br><span class="acc">bukan untuk grup</span></div>'
              '<div class="card warn" id="wr6"><div class="xx">✕</div><div><b>Nama, diagnosis, foto rekam medis</b>'
              '<small>jangan dibagikan di grup</small></div></div></div>')
v.js(f'tl.from("#l6", {{opacity:0, y:20, duration:.3}}, {S["s6"][0]});')
v.js(f'tl.from("#t6", {{opacity:0, scale:.9, duration:.4, ease:B}}, {at("data")});')
v.js(f'tl.from("#wr6", {{opacity:0, y:50, duration:.4, ease:E}}, {at("jangan")});')

# S7 — CTA
v.scene("s7", '<div class="stage"><div class="lbl" id="l7">Naik Kelas HQ</div>'
              '<div class="bigbrand" id="t7" style="margin-top:24px">Grup rapi,<br><span class="acc">kerja naik kelas.</span></div>'
              '<div class="ctabox"><div class="pillx a" id="pa7">Simpan</div><div class="pillx b" id="pb7">Follow</div></div></div>')
v.js(f'tl.from("#l7", {{opacity:0, duration:.3}}, {s7});')
v.js(f'tl.from("#t7", {{opacity:0, y:40, duration:.45, ease:E}}, {s7 + .1});')
v.js(f'tl.from("#pa7", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("Simpan")});')
v.js(f'tl.from("#pb7", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("follow")});')

v.captions()
v.build()

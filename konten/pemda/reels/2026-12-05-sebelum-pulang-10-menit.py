"""Konten motivasi kerja ASN: kebiasaan 10 menit sebelum pulang kantor — PEMDA NAIK KELAS (reels-biasa VO)."""
import sys, os
sys.path.insert(0, os.path.expanduser("~/studio-video"))
from kit import Video

words, voice, out = sys.argv[1:4]
fmt = sys.argv[4] if len(sys.argv) > 4 else "portrait"
brand = sys.argv[5] if len(sys.argv) > 5 else "pemda"
v = Video(words, voice, out, fmt=fmt, brand=brand)
at = v.at

S = v.scenes([("s1", 0), ("s2", "Pertama,"), ("s3", "Kedua,"), ("s4", "Ketiga,"), ("s5", "Cuma"),
              ("s6", ("besok", 2)), ("s7", ("kerja", 1)), ("s8", ("simpan", 2))])

v.css("""
  :root { --bad:#FF7A7A; }
  .brandhdr { position:absolute; top:120px; left:0; right:0; display:flex; justify-content:center; align-items:center; gap:16px; z-index:5; }
  .brandhdr .sq { width:46px; height:46px; border-radius:12px; background:var(--acc); color:var(--bg); font:900 26px/46px Inter; text-align:center; }
  .brandhdr span { font:800 36px Inter; letter-spacing:.12em; color:var(--ink); }
  .num3 { display:inline-block; padding:12px 30px; border-radius:18px; background:var(--acc); color:var(--bg); font:900 40px Inter; letter-spacing:.06em; }
  .ttl { font:900 80px/1.05 Inter; letter-spacing:-.03em; margin:30px 0 44px; }
  .absen { width:700px; padding:44px 48px; position:relative; }
  .absen .clk { font:900 130px/1 Inter; letter-spacing:-.03em; color:var(--ink); }
  .absen .dt { font:700 32px Inter; color:var(--mute); margin-top:10px; }
  .absen .btnp { margin-top:36px; padding:26px; border-radius:22px; background:var(--acc2); color:var(--bg); font:900 46px Inter; letter-spacing:.06em; }
  .stpx { position:absolute; left:50%; top:80%; transform:translate(-50%,-50%) rotate(-6deg); padding:14px 30px; border:8px solid var(--bad);
          border-radius:18px; color:var(--bad); font:900 60px Inter; letter-spacing:.05em; background:rgba(11,27,58,.94); white-space:nowrap; }
  .todo { width:860px; padding:36px 40px; text-align:left; background:#F5F2E8; color:#0B1B3A; border:none; }
  .todo .hd { font:900 38px Inter; letter-spacing:.06em; color:#0B1B3A; border-bottom:4px solid #E3B341; padding-bottom:16px; }
  .todo .it { display:flex; align-items:center; gap:22px; font:700 42px Inter; margin-top:26px; color:#1C2F57; }
  .todo .bx { width:52px; height:52px; border-radius:12px; border:4px solid #0B1B3A; flex:none; font:900 30px/44px Inter; text-align:center; }
  .desk { width:880px; height:470px; position:relative; border-radius:30px; background:var(--card); border:2px solid var(--line); }
  .desk .bar { position:absolute; left:0; right:0; bottom:0; height:64px; border-radius:0 0 28px 28px; background:var(--card2); }
  .fil { position:absolute; width:150px; height:120px; border-radius:16px; background:var(--card2); border:2px solid var(--acc2);
         font:800 26px/1.1 Inter; color:var(--acc2); display:flex; align-items:center; justify-content:center; text-align:center; }
  .fold { position:absolute; left:340px; top:150px; width:210px; height:160px; border-radius:20px; background:var(--acc); color:var(--bg);
          font:900 30px Inter; display:flex; align-items:flex-end; justify-content:center; padding-bottom:18px; }
  .fold:before { content:""; position:absolute; left:0; top:-28px; width:90px; height:40px; border-radius:14px 14px 0 0; background:var(--acc); }
  .chat { width:860px; padding:20px 34px; text-align:left; }
  .crow { display:flex; align-items:center; gap:24px; padding:22px 0; border-bottom:2px solid var(--line); position:relative; }
  .crow:last-child { border-bottom:none; }
  .crow .av { width:76px; height:76px; border-radius:50%; background:var(--card2); border:3px solid var(--acc2); flex:none; }
  .crow .tx b { display:block; font:800 38px Inter; color:var(--ink); }
  .crow .tx i { font-style:normal; font:600 30px Inter; color:var(--mute); }
  .crow .bdg { margin-left:auto; min-width:56px; height:56px; border-radius:28px; background:var(--bad); color:#fff; font:900 30px/56px Inter; text-align:center; }
  .crow .flg { position:absolute; right:84px; top:50%; transform:translateY(-50%); padding:10px 18px; border-radius:14px; background:var(--acc); color:var(--bg); font:900 26px Inter; white-space:nowrap; }
  .ring { width:440px; height:440px; border-radius:50%; position:relative; display:flex; align-items:center; justify-content:center; flex-direction:column;
          background:conic-gradient(var(--acc) var(--p, 0%), var(--card2) 0); }
  .ring:after { content:""; position:absolute; inset:34px; border-radius:50%; background:var(--bg); }
  .ring b, .ring span { position:relative; z-index:2; }
  .ring b { font:900 150px/1 Inter; color:var(--ink); }
  .ring span { font:800 44px Inter; color:var(--acc); letter-spacing:.08em; }
  .morn { width:860px; padding:40px 44px; text-align:left; }
  .morn .hd { font:800 32px Inter; color:var(--acc2); letter-spacing:.08em; text-transform:uppercase; }
  .morn .big { font:900 64px/1.1 Inter; margin-top:16px; }
  .morn .ln2 { font:700 40px Inter; color:var(--gray); margin-top:22px; display:flex; gap:16px; align-items:center; }
  .okp { display:inline-block; margin-top:44px; padding:20px 36px; border-radius:22px; border:5px solid var(--ok); color:var(--ok); font:900 50px Inter; transform:rotate(-4deg); }
  .grid7 { display:grid; grid-template-columns:repeat(7, 96px); gap:18px; margin-top:56px; }
  .grid7 div { width:96px; height:96px; border-radius:22px; background:var(--card2); border:2px solid var(--line); font:900 46px/92px Inter; text-align:center; color:var(--bg); }
  .quote { font:900 92px/1.04 Inter; letter-spacing:-.03em; }
  .cta { display:flex; gap:30px; margin-top:50px; }
  .pill { padding:26px 40px; border-radius:24px; font:800 44px Inter; display:flex; align-items:center; gap:16px; }
  .pill.a { background:var(--acc); color:var(--bg); } .pill.b { background:var(--card2); border:2px solid var(--acc2); color:var(--acc2); }
  .bigbrand { font:900 96px/1 Inter; letter-spacing:-.02em; }
""")

v.overlay('<div class="brandhdr" id="hdr"><div class="sq">P</div><span>PEMDA NAIK KELAS</span></div>')
v.js('tl.fromTo("#hdr", {opacity:0, y:-24}, {opacity:1, y:0, duration:.6, ease:E}, 0);')
s8 = S["s8"][0]
v.js(f'tl.to("#hdr", {{opacity:0, duration:.3}}, {s8});')

# S1 — hook: kartu absen pulang + stempel tunggu
v.scene("s1", '<div class="stage"><div class="card absen" id="a1"><div class="clk">16.00</div><div class="dt">Absen pulang</div>'
              '<div class="btnp">PULANG</div><div class="stpx" id="x1">✕ TUNGGU DULU</div></div>'
              '<div class="h" id="t1" style="font-size:92px;margin-top:70px">Sebelum pulang,<br><span class="acc">10 menit ini.</span></div></div>')
v.js('tl.from("#a1", {opacity:0, y:60, rotate:-3, duration:.5, ease:E}, 0.05);')
v.js(f'tl.from("#x1", {{opacity:0, scale:2.2, duration:.35, ease:"power4.in"}}, {at("pulang")});')
v.js(f'tl.from("#t1", {{opacity:0, y:40, duration:.4, ease:E}}, {at("lakukan")});')

# S2 — #1 tiga prioritas besok
v.scene("s2", '<div class="stage"><div class="num3" id="n2">KEBIASAAN #1</div><div class="ttl" id="h2">Tulis 3 prioritas<br>besok</div>'
              '<div class="card todo" id="td2"><div class="hd">PRIORITAS BESOK</div>'
              '<div class="it" id="i21"><div class="bx">1</div>Kirim laporan kegiatan</div>'
              '<div class="it" id="i22"><div class="bx">2</div>Lengkapi berkas SPJ</div>'
              '<div class="it" id="i23"><div class="bx">3</div>Rapat koordinasi</div></div></div>')
v.js(f'tl.from("#n2", {{opacity:0, y:-20, duration:.3}}, {S["s2"][0]});')
v.js(f'tl.from("#h2", {{opacity:0, y:30, duration:.4, ease:E}}, {at("tulis")});')
v.js(f'tl.from("#td2", {{opacity:0, y:60, duration:.4, ease:E}}, {at("tiga")});')
for i, w in enumerate(["pekerjaan", "penting", "besok."]):
    v.js(f'tl.from("#i2{i+1}", {{opacity:0, x:-40, duration:.3, ease:E}}, {at(w)});')

# S3 — #2 file berantakan masuk folder
files = [("f1", 60, 50, "Nota.pdf"), ("f2", 670, 40, "Foto<br>kegiatan"), ("f3", 90, 280, "Draf<br>surat"), ("f4", 660, 270, "Daftar<br>hadir")]
fh = "".join(f'<div class="fil" id="{i}" style="left:{x}px;top:{y}px">{t}</div>' for i, x, y, t in files)
v.scene("s3", '<div class="stage"><div class="num3" id="n3">KEBIASAAN #2</div><div class="ttl" id="h3">Simpan ke folder<br>yang benar</div>'
              f'<div class="desk" id="dk3">{fh}<div class="fold" id="fd3">KEGIATAN</div><div class="bar"></div></div></div>')
v.js(f'tl.from("#n3", {{opacity:0, y:-20, duration:.3}}, {S["s3"][0]});')
v.js(f'tl.from("#h3", {{opacity:0, y:30, duration:.4, ease:E}}, {at("simpan")});')
v.js(f'tl.from("#dk3", {{opacity:0, scale:.9, duration:.4, ease:E}}, {at("dokumen")});')
v.js(f'tl.from("#fd3", {{opacity:0, scale:0, duration:.4, ease:B}}, {at("folder")});')
v.js(f'tl.fromTo("#f1,#f2,#f3,#f4", {{rotate:-8}}, {{rotate:8, duration:.12, repeat:5, yoyo:true}}, {at("menumpuk")});')
for i, (fid, x, y, _) in enumerate(files):
    v.js(f'tl.to("#{fid}", {{x:{370 - x}, y:{170 - y}, scale:.3, opacity:0, rotate:0, duration:.4, ease:"power2.in"}}, {round(at("desktop.") + .35 + i * .12, 3)});')

# S4 — #3 pesan belum dibalas, tandai
v.scene("s4", '<div class="stage"><div class="num3" id="n4">KEBIASAAN #3</div><div class="ttl" id="h4">Tandai pesan<br>yang perlu dijawab</div>'
              '<div class="card chat" id="ch4">'
              '<div class="crow" id="c41"><div class="av"></div><div class="tx"><b>Grup Bidang</b><i>Mohon data realisasi…</i></div><div class="bdg">3</div><div class="flg" id="fg1">Jawab pagi</div></div>'
              '<div class="crow" id="c42"><div class="av"></div><div class="tx"><b>Bendahara</b><i>Kuitansi sudah lengkap?</i></div><div class="bdg">1</div><div class="flg" id="fg2">Jawab pagi</div></div>'
              '<div class="crow" id="c43"><div class="av"></div><div class="tx"><b>Kasubbag</b><i>Jadwal rapat besok</i></div><div class="bdg">2</div></div></div></div>')
v.js(f'tl.from("#n4", {{opacity:0, y:-20, duration:.3}}, {S["s4"][0]});')
v.js(f'tl.from("#h4", {{opacity:0, y:30, duration:.4, ease:E}}, {at("cek")});')
v.js(f'tl.from("#c41,#c42,#c43", {{opacity:0, y:30, stagger:.15, duration:.35, ease:E}}, {at("pesan")});')
v.js(f'tl.from("#fg1", {{opacity:0, scale:0, duration:.3, ease:B}}, {at("tandai")});')
v.js(f'tl.from("#fg2", {{opacity:0, scale:0, duration:.3, ease:B}}, {at("dijawab")});')

# S5 — timer 10 menit
v.scene("s5", '<div class="stage"><div class="ring" id="r5"><b id="m5">10</b><span>MENIT</span></div>'
              '<div class="h" id="t5" style="font-size:96px;margin-top:70px">Cuma <span class="acc">10 menit.</span></div></div>')
v.js(f'tl.from("#r5", {{opacity:0, scale:.7, duration:.45, ease:B}}, {S["s5"][0]});')
v.js(f'tl.fromTo("#r5", {{"--p":"0%"}}, {{"--p":"100%", duration:{round(S["s5"][1] - .3, 2)}, ease:"none"}}, {S["s5"][0]});')
v.js(f'tl.from("#t5", {{opacity:0, y:40, duration:.4, ease:E}}, {at("sepuluh")});')

# S6 — besok pagi langsung mulai
v.scene("s6", '<div class="stage"><div class="card morn" id="mo6"><div class="hd">☀ Besok pagi, 07.30</div>'
              '<div class="big">Mulai dari:<br><span class="acc">Prioritas #1</span></div>'
              '<div class="ln2" id="l61">✓ Dokumen sudah di folder</div><div class="ln2" id="l62">✓ Pesan penting sudah ditandai</div></div>'
              '<div class="okp" id="ok6">✓ TANPA PANIK</div></div>')
v.js(f'tl.from("#mo6", {{opacity:0, y:50, duration:.4, ease:E}}, {S["s6"][0]});')
v.js(f'tl.from("#l61", {{opacity:0, x:30, duration:.3, ease:E}}, {at("mulai")});')
v.js(f'tl.from("#l62", {{opacity:0, x:30, duration:.3, ease:E}}, {at("mana,")});')
v.js(f'tl.from("#ok6", {{opacity:0, scale:2, duration:.35, ease:"power4.in"}}, {at("panik")});')

# S7 — motivasi: kebiasaan, bukan bakat
days = "".join(f'<div id="dy{i}">✓</div>' for i in range(7))
v.scene("s7", '<div class="stage"><div class="quote" id="q7">Kerja rapi itu<br><span style="color:var(--mute)" id="q7b">bukan bakat.</span></div>'
              '<div class="quote" id="q7c" style="margin-top:20px"><span class="acc">Itu kebiasaan.</span></div>'
              f'<div class="grid7">{days}</div></div>')
v.js(f'tl.from("#q7", {{opacity:0, y:40, duration:.4, ease:E}}, {S["s7"][0]});')
v.js(f'tl.from("#q7b", {{opacity:0, duration:.3}}, {at("bukan")});')
v.js(f'tl.from("#q7c", {{opacity:0, y:40, duration:.4, ease:E}}, {at("itu", 2)});')
v.js(f'tl.to("#dy0,#dy1,#dy2,#dy3,#dy4,#dy5,#dy6", {{backgroundColor:"#5FD6A0", borderColor:"#5FD6A0", stagger:.22, duration:.2}}, {at("dilatih")});')

# S8 — CTA
v.scene("s8", '<div class="stage"><div class="lbl" id="l8">Pemda Naik Kelas</div>'
              '<div class="bigbrand" id="t8" style="margin-top:24px">Pulang tenang,<br><span class="acc">besok siap.</span></div>'
              '<div class="cta"><div class="pill a" id="pp1">🔖 Simpan</div><div class="pill b" id="pp2">＋ Follow</div></div></div>')
v.js(f'tl.from("#l8", {{opacity:0, duration:.3}}, {s8});')
v.js(f'tl.from("#t8", {{opacity:0, y:40, duration:.45, ease:E}}, {s8 + .1});')
v.js(f'tl.from("#pp1", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("simpan", 2)});')
v.js(f'tl.from("#pp2", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("follow")});')

v.captions()
v.build()

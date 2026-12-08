"""Konten edukasi aset/BMD (tanya-jawab): boleh nggak laptop kantor dibawa pulang — PEMDA NAIK KELAS (reels-biasa VO)."""
import sys, os
sys.path.insert(0, os.path.expanduser("~/studio-video"))
from kit import Video

words, voice, out = sys.argv[1:4]
fmt = sys.argv[4] if len(sys.argv) > 4 else "portrait"
brand = sys.argv[5] if len(sys.argv) > 5 else "pemda"
v = Video(words, voice, out, fmt=fmt, brand=brand)
at = v.at

S = v.scenes([("s1", 0), ("s2", "Jawabannya,"), ("s3", "Pertama,"), ("s4", "Kedua,"), ("s5", "Ketiga,"),
              ("s6", "Tanpa"), ("s7", "Simpan")])

v.css("""
  :root { --bad:#FF7A7A; }
  .brandhdr { position:absolute; top:120px; left:0; right:0; display:flex; justify-content:center; align-items:center; gap:16px; z-index:5; }
  .brandhdr .sq { width:46px; height:46px; border-radius:12px; background:var(--acc); color:var(--bg); font:900 26px/46px Inter; text-align:center; }
  .brandhdr span { font:800 36px Inter; letter-spacing:.12em; color:var(--ink); }
  .lapt { width:640px; position:relative; margin:0 auto; }
  .lapt .scr { height:380px; border-radius:26px 26px 8px 8px; background:var(--card2); border:10px solid #1C2F57; display:flex; align-items:center; justify-content:center; }
  .lapt .scr span { font:900 44px Inter; color:var(--acc2); letter-spacing:.06em; }
  .lapt .bse { height:34px; margin:0 -50px; border-radius:0 0 30px 30px; background:#1C2F57; }
  .lapt .tagx { position:absolute; left:-30px; top:30px; padding:10px 20px; border-radius:12px; background:var(--acc); color:var(--bg); font:900 26px Inter; transform:rotate(-8deg); }
  .qbub { position:absolute; right:-40px; top:-70px; width:150px; height:150px; border-radius:50%; background:var(--acc); color:var(--bg); font:900 110px/150px Inter; text-align:center; }
  .qtxt { font:900 92px/1.05 Inter; letter-spacing:-.03em; margin-top:80px; }
  .ansb { display:inline-block; padding:22px 60px; border:10px solid var(--ok); border-radius:26px; color:var(--ok); font:900 140px/1 Inter; letter-spacing:.04em; transform:rotate(-5deg); }
  .anss { font:900 84px/1.1 Inter; margin-top:60px; }
  .stp { display:inline-block; padding:12px 30px; border-radius:18px; background:var(--acc); color:var(--bg); font:900 40px Inter; letter-spacing:.06em; }
  .stt { font:900 74px/1.05 Inter; letter-spacing:-.03em; margin:30px 0 44px; }
  .kir { width:880px; padding:34px 38px; text-align:left; background:#F5F2E8; color:#0B1B3A; border-radius:26px; }
  .kir .hd { font:900 34px Inter; letter-spacing:.06em; border-bottom:4px solid #E3B341; padding-bottom:14px; }
  .kln { display:flex; justify-content:space-between; font:700 38px Inter; padding:18px 14px; border-bottom:2px solid #D2D6E0; color:#1C2F57; border-radius:12px; }
  .kln b { font:800 30px Inter; color:#8C97AE; }
  .frm { width:860px; padding:38px 42px; text-align:left; position:relative; }
  .frm .hd { font:900 38px Inter; color:var(--acc); letter-spacing:.05em; }
  .fld { margin-top:24px; }
  .fld small { font:700 28px Inter; color:var(--mute); display:block; }
  .fld div { font:700 40px Inter; color:var(--ink); border-bottom:3px dashed var(--line); padding:8px 0; }
  .sgn { font:italic 700 54px Georgia, serif; color:var(--acc2); }
  .stmpx { position:absolute; right:30px; bottom:-50px; padding:14px 28px; border:7px solid var(--ok); border-radius:16px; color:var(--ok); font:900 44px Inter; letter-spacing:.05em; transform:rotate(-7deg); background:var(--bg); }
  .chk { width:860px; padding:30px 40px; text-align:left; }
  .cit { display:flex; align-items:center; gap:24px; font:700 44px Inter; padding:20px 0; border-bottom:2px solid var(--line); }
  .cit:last-child { border-bottom:none; }
  .cbx { width:62px; height:62px; flex:none; border-radius:14px; border:4px solid var(--acc2); color:var(--bg); font:900 40px/56px Inter; text-align:center; }
  .duo { display:flex; gap:26px; width:100%; max-width:920px; }
  .dcol { flex:1; padding:38px 30px; text-align:center; }
  .dcol h4 { font:900 46px Inter; margin-bottom:24px; }
  .dcol .ic { font:900 120px/1 Inter; }
  .dcol p { font:700 36px/1.25 Inter; color:var(--gray); margin-top:22px; }
  .dbad { border-color:var(--bad) !important; } .dbad h4, .dbad .ic { color:var(--bad); }
  .dok { border-color:var(--ok) !important; } .dok h4, .dok .ic { color:var(--ok); }
  .bigbrand { font:900 96px/1 Inter; letter-spacing:-.02em; }
  .ctarow { display:flex; gap:30px; margin-top:56px; justify-content:center; }
  .cpill { padding:26px 40px; border-radius:24px; font:800 44px Inter; }
  .cpa { background:var(--acc); color:var(--bg); } .cpb { background:var(--card2); border:2px solid var(--acc2); color:var(--acc2); }
""")

v.overlay('<div class="brandhdr" id="hdr"><div class="sq">P</div><span>PEMDA NAIK KELAS</span></div>')
v.js('tl.fromTo("#hdr", {opacity:0, y:-24}, {opacity:1, y:0, duration:.6, ease:E}, 0);')
s7 = S["s7"][0]
v.js(f'tl.to("#hdr", {{opacity:0, duration:.3}}, {s7});')

# S1 — hook
v.scene("s1", '<div class="stage"><div class="lapt" id="lp"><div class="scr"><span>MILIK DAERAH</span></div><div class="bse"></div>'
              '<div class="tagx" id="tg">ASET KANTOR</div><div class="qbub" id="qb">?</div></div>'
              '<div class="qtxt" id="qt">Boleh dibawa<br><span class="acc">pulang?</span></div></div>')
v.js('tl.from("#lp", {opacity:0, y:70, duration:.5, ease:E}, 0.05);')
v.js(f'tl.from("#tg", {{opacity:0, scale:.5, duration:.35, ease:B}}, {at("kantor")});')
v.js(f'tl.from("#qt", {{opacity:0, y:40, duration:.4, ease:E}}, {at("dibawa")});')
v.js(f'tl.from("#qb", {{opacity:0, scale:0, duration:.4, ease:B}}, {at("lembur?")});')

# S2 — jawaban
v.scene("s2", '<div class="stage"><div class="lbl" id="l2">Jawabannya</div><div style="margin-top:50px"><div class="ansb" id="ab">BOLEH</div></div>'
              '<div class="anss" id="as">asal <span class="acc">tercatat.</span></div></div>')
v.js(f'tl.from("#l2", {{opacity:0, y:20, duration:.3}}, {S["s2"][0]});')
v.js(f'tl.from("#ab", {{opacity:0, scale:2.2, duration:.35, ease:"power4.in"}}, {at("boleh,")});')
v.js(f'tl.from("#as", {{opacity:0, y:40, duration:.4, ease:E}}, {at("asal")});')

# S3 — kartu inventaris ruangan
v.scene("s3", '<div class="stage"><div class="stp" id="n3">LANGKAH 1</div><div class="stt" id="h3">Ada di kartu<br>inventaris ruangan</div>'
              '<div class="kir" id="k3"><div class="hd">KARTU INVENTARIS RUANGAN</div>'
              '<div class="kln"><span>Meja kerja</span><b>01</b></div><div class="kln"><span>Printer</span><b>02</b></div>'
              '<div class="kln" id="kl"><span>Laptop</span><b>03</b></div><div class="kln"><span>Lemari arsip</span><b>04</b></div></div></div>')
v.js(f'tl.from("#n3", {{opacity:0, y:-20, duration:.3}}, {S["s3"][0]});')
v.js(f'tl.from("#h3", {{opacity:0, y:30, duration:.4, ease:E}}, {at("pastikan")});')
v.js(f'tl.from("#k3", {{opacity:0, y:60, duration:.45, ease:E}}, {at("ada")});')
v.js(f'tl.to("#kl", {{backgroundColor:"#E3B341", duration:.3}}, {at("inventaris")});')

# S4 — izin + formulir
v.scene("s4", '<div class="stage"><div class="stp" id="n4">LANGKAH 2</div><div class="stt" id="h4">Izin atasan +<br>formulir peminjaman</div>'
              '<div class="card frm" id="f4"><div class="hd">FORMULIR PEMINJAMAN BARANG</div>'
              '<div class="fld" id="fa"><small>Barang</small><div>Laptop (No. 03)</div></div>'
              '<div class="fld" id="fb"><small>Keperluan</small><div>Lembur di rumah</div></div>'
              '<div class="fld" id="fc"><small>Disetujui atasan</small><div class="sgn">~ Ttd ~</div></div>'
              '<div class="stmpx" id="sx">DISETUJUI</div></div></div>')
v.js(f'tl.from("#n4", {{opacity:0, y:-20, duration:.3}}, {S["s4"][0]});')
v.js(f'tl.from("#h4", {{opacity:0, y:30, duration:.4, ease:E}}, {at("minta")});')
v.js(f'tl.from("#f4", {{opacity:0, x:-120, duration:.45, ease:E}}, {at("atasan")});')
v.js(f'tl.from("#fa", {{opacity:0, x:30, duration:.25}}, {at("formulir")});')
v.js(f'tl.from("#fb", {{opacity:0, x:30, duration:.25}}, {at("peminjaman")});')
v.js(f'tl.from("#fc", {{opacity:0, x:30, duration:.25}}, {at("sesuai")});')
v.js(f'tl.from("#sx", {{opacity:0, scale:2.2, duration:.35, ease:"power4.in"}}, {at("kantormu.")});')

# S5 — cek kondisi saat kembali
items = [("Barang lengkap", "dikembalikan,"), ("Kondisi baik", "kondisinya"), ("Dicek pengurus barang", "pengurus"), ("Tanda tangan kembali", "tanda")]
rows = "".join(f'<div class="cit"><div class="cbx" id="cb{i}">✓</div><span>{t}</span></div>' for i, (t, _) in enumerate(items))
v.scene("s5", f'<div class="stage"><div class="stp" id="n5">LANGKAH 3</div><div class="stt" id="h5">Cek saat<br>dikembalikan</div>'
              f'<div class="card chk" id="c5">{rows}</div></div>')
v.js(f'tl.from("#n5", {{opacity:0, y:-20, duration:.3}}, {S["s5"][0]});')
v.js(f'tl.from("#h5", {{opacity:0, y:30, duration:.4, ease:E}}, {at("saat")});')
v.js(f'tl.from("#c5", {{opacity:0, y:50, duration:.4, ease:E}}, {at("saat") + .2});')
for i, (_, w) in enumerate(items):
    v.js(f'tl.to("#cb{i}", {{backgroundColor:"#5FD6A0", borderColor:"#5FD6A0", duration:.2}}, {at(w)});')

# S6 — tanpa vs dengan catatan
v.scene("s6", '<div class="stage"><div class="duo">'
              '<div class="card dcol dbad" id="d6a"><h4>Tanpa catatan</h4><div class="ic">✕</div><p>dicari-cari saat inventarisasi</p></div>'
              '<div class="card dcol dok" id="d6b"><h4>Dengan catatan</h4><div class="ic">✓</div><p>kamu tenang, barang terlacak</p></div>'
              '</div></div>')
v.js(f'tl.from("#d6a", {{opacity:0, y:60, duration:.45, ease:E}}, {S["s6"][0]});')
v.js(f'tl.from("#d6b", {{opacity:0, y:60, duration:.45, ease:E}}, {at("Dengan")});')

# S7 — CTA
v.scene("s7", '<div class="stage"><div class="lbl" id="l7">Pemda Naik Kelas</div>'
              '<div class="bigbrand" id="t7" style="margin-top:24px">Pinjam boleh,<br><span class="acc">catat dulu.</span></div>'
              '<div class="ctarow"><div class="cpill cpa" id="cpa">🔖 Simpan</div><div class="cpill cpb" id="cpb">+ Follow</div></div></div>')
v.js(f'tl.from("#l7", {{opacity:0, duration:.3}}, {s7});')
v.js(f'tl.from("#t7", {{opacity:0, y:40, duration:.45, ease:E}}, {s7 + .1});')
v.js(f'tl.from("#cpa", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("Simpan")});')
v.js(f'tl.from("#cpb", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("follow")});')

v.captions()
v.build()

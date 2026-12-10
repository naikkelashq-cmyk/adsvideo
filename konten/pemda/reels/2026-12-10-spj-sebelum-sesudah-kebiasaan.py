"""Konten edukasi penatausahaan & SPJ (sebelum vs sesudah): kebiasaan kecil biar SPJ nggak bolak-balik — PEMDA NAIK KELAS (reels-biasa VO)."""
import sys, os
sys.path.insert(0, os.path.expanduser("~/studio-video"))
from kit import Video

words, voice, out = sys.argv[1:4]
fmt = sys.argv[4] if len(sys.argv) > 4 else "portrait"
brand = sys.argv[5] if len(sys.argv) > 5 else "pemda"
v = Video(words, voice, out, fmt=fmt, brand=brand)
at = v.at

S = v.scenes([("s1", 0), ("s2", "Bisa"), ("s3", "Coba"), ("s4", ("Dulu", 1)), ("s5", ("Dulu", 2)),
              ("s6", ("Kebiasaan", 2)), ("s7", "Simpan")])

v.css("""
  :root { --bad:#FF7A7A; }
  .brandhdr { position:absolute; top:120px; left:0; right:0; display:flex; justify-content:center; align-items:center; gap:16px; z-index:5; }
  .brandhdr .sq { width:46px; height:46px; border-radius:12px; background:var(--acc); color:var(--bg); font:900 26px/46px Inter; text-align:center; }
  .brandhdr span { font:800 36px Inter; letter-spacing:.12em; color:var(--ink); }
  .spjd { width:720px; padding:40px 44px; text-align:left; background:#F5F2E8; color:#0B1B3A; border-radius:26px; position:relative; }
  .spjd .hd { font:900 40px Inter; letter-spacing:.06em; border-bottom:4px solid #E3B341; padding-bottom:16px; }
  .spjd .ln { height:22px; border-radius:11px; background:#D2D6E0; margin-top:26px; }
  .spjd .meta { font:700 30px Inter; color:#55627C; margin-top:26px; }
  .stmpb { position:absolute; right:24px; top:-34px; padding:14px 26px; border:8px solid #D9443A; border-radius:16px; color:#D9443A; font:900 50px Inter; letter-spacing:.04em; transform:rotate(-9deg); background:rgba(245,242,232,.92); }
  .stmpg { position:absolute; right:24px; top:-34px; padding:14px 26px; border:8px solid #1E9E67; border-radius:16px; color:#1E9E67; font:900 56px Inter; letter-spacing:.04em; transform:rotate(-9deg); background:rgba(245,242,232,.92); }
  .hk { font:900 86px/1.05 Inter; letter-spacing:-.03em; margin-top:70px; }
  .big2 { font:900 104px/1.08 Inter; letter-spacing:-.03em; }
  .strk { position:relative; display:inline-block; color:var(--mute); }
  .strk i { position:absolute; left:-10px; right:-10px; top:52%; height:12px; background:var(--bad); border-radius:6px; transform-origin:left center; }
  .stp { display:inline-block; padding:12px 30px; border-radius:18px; background:var(--acc); color:var(--bg); font:900 38px Inter; letter-spacing:.06em; }
  .ba { width:900px; text-align:left; padding:34px 40px; margin-top:30px; border-width:4px !important; }
  .ba .tg { font:900 32px Inter; letter-spacing:.12em; }
  .ba .tx { font:800 50px/1.15 Inter; margin-top:14px; }
  .ba .ic { float:right; font:900 70px/1 Inter; margin-left:20px; }
  .bab { border-color:var(--bad) !important; } .bab .tg, .bab .ic { color:var(--bad); }
  .bag { border-color:var(--ok) !important; } .bag .tg, .bag .ic { color:var(--ok); }
  .chips { display:flex; gap:16px; margin-top:20px; flex-wrap:wrap; }
  .chip { padding:10px 22px; border-radius:14px; background:var(--card2); font:700 32px Inter; color:var(--gray); }
  .bigbrand { font:900 96px/1 Inter; letter-spacing:-.02em; }
  .ctarow { display:flex; gap:30px; margin-top:56px; justify-content:center; }
  .cpill { padding:26px 40px; border-radius:24px; font:800 44px Inter; }
  .cpa { background:var(--acc); color:var(--bg); } .cpb { background:var(--card2); border:2px solid var(--acc2); color:var(--acc2); }
""")

v.overlay('<div class="brandhdr" id="hdr"><div class="sq">P</div><span>PEMDA NAIK KELAS</span></div>')
v.js('tl.fromTo("#hdr", {opacity:0, y:-24}, {opacity:1, y:0, duration:.6, ease:E}, 0);')
s7 = S["s7"][0]
v.js(f'tl.to("#hdr", {{opacity:0, duration:.3}}, {s7});')

# S1 — hook: SPJ dikembalikan
v.scene("s1", '<div class="stage"><div class="spjd" id="d1"><div class="hd">BERKAS SPJ</div>'
              '<div class="ln" style="width:90%"></div><div class="ln" style="width:70%"></div><div class="ln" style="width:82%"></div>'
              '<div class="meta">Diperiksa: verifikator</div><div class="stmpb" id="sb1">DIKEMBALIKAN</div></div>'
              '<div class="hk" id="h1">Lagi-lagi<br><span class="acc">dikembalikan?</span></div></div>')
v.js('tl.from("#d1", {opacity:0, y:70, duration:.45, ease:E}, 0.05);')
v.js(f'tl.from("#sb1", {{opacity:0, scale:2.4, duration:.3, ease:"power4.in"}}, {at("dikembalikan")});')
v.js(f'tl.from("#h1", {{opacity:0, y:40, duration:.4, ease:E}}, {at("verifikator")});')

# S2 — bukan angka, tapi kebiasaan
v.scene("s2", '<div class="stage"><div class="big2" id="b2a"><span class="strk">Angkanya<i id="sk2"></i></span></div>'
              '<div class="big2" id="b2b" style="margin-top:40px">Kebiasaannya<span class="acc">.</span></div></div>')
v.js(f'tl.from("#b2a", {{opacity:0, y:30, duration:.35, ease:E}}, {S["s2"][0]});')
v.js(f'tl.from("#sk2", {{scaleX:0, duration:.35, ease:E}}, {at("angka,")});')
v.js(f'tl.from("#b2b", {{opacity:0, scale:.7, duration:.4, ease:B}}, {at("kebiasaan.")});')

def pair(sid, n, title, bad, good, chips_bad, chips_good):
    cb = "".join(f'<div class="chip">{c}</div>' for c in chips_bad)
    cg = "".join(f'<div class="chip">{c}</div>' for c in chips_good)
    v.scene(sid, f'<div class="stage"><div class="stp" id="n{n}">{title}</div>'
                 f'<div class="card ba bab" id="x{n}"><div class="ic">✕</div><div class="tg">SEBELUM</div><div class="tx">{bad}</div><div class="chips">{cb}</div></div>'
                 f'<div class="card ba bag" id="y{n}"><div class="ic">✓</div><div class="tg">SESUDAH</div><div class="tx">{good}</div><div class="chips">{cg}</div></div></div>')

# S3 — kuitansi
pair("s3", 3, "1 · KUITANSI", "Dikumpulkan akhir bulan", "Difoto &amp; diberi nomor hari itu juga",
     ["sebagian hilang"], ["No. 014", "tersimpan"])
v.js(f'tl.from("#n3", {{opacity:0, y:-20, duration:.3}}, {S["s3"][0]});')
v.js(f'tl.from("#x3", {{opacity:0, x:-120, duration:.45, ease:E}}, {at("sebelum")});')
v.js(f'tl.from("#y3", {{opacity:0, x:120, duration:.45, ease:E}}, {at("sesudah,")});')

# S4 — tanda tangan
pair("s4", 4, "2 · TANDA TANGAN", "Dikejar belakangan", "Dicek sebelum uang keluar",
     ["kolom kosong"], ["lengkap dulu", "baru bayar"])
v.js(f'tl.from("#n4", {{opacity:0, y:-20, duration:.3}}, {S["s4"][0]});')
v.js(f'tl.from("#x4", {{opacity:0, x:-120, duration:.45, ease:E}}, {at("dikejar")});')
v.js(f'tl.from("#y4", {{opacity:0, x:120, duration:.45, ease:E}}, {at("sekarang", 1)});')

# S5 — lampiran
pair("s5", 5, "3 · LAMPIRAN", "Dicari pas mau diajukan", "Satu map per kegiatan, urut daftar periksa",
     ["panik", "tercecer"], ["map kegiatan", "daftar periksa"])
v.js(f'tl.from("#n5", {{opacity:0, y:-20, duration:.3}}, {S["s5"][0]});')
v.js(f'tl.from("#x5", {{opacity:0, x:-120, duration:.45, ease:E}}, {at("lampiran")});')
v.js(f'tl.from("#y5", {{opacity:0, x:120, duration:.45, ease:E}}, {at("sekarang", 2)});')

# S6 — hasil
v.scene("s6", '<div class="stage"><div class="spjd" id="d6"><div class="hd">BERKAS SPJ</div>'
              '<div class="ln" style="width:90%"></div><div class="ln" style="width:70%"></div><div class="ln" style="width:82%"></div>'
              '<div class="meta">Kuitansi ✓ · Tanda tangan ✓ · Lampiran ✓</div><div class="stmpg" id="sg6">LOLOS</div></div>'
              '<div class="hk" id="h6">Kebiasaan kecil,<br><span class="acc">verifikasi tenang.</span></div></div>')
v.js(f'tl.from("#d6", {{opacity:0, y:70, duration:.45, ease:E}}, {S["s6"][0]});')
v.js(f'tl.from("#h6", {{opacity:0, y:40, duration:.4, ease:E}}, {at("verifikasi")});')
v.js(f'tl.from("#sg6", {{opacity:0, scale:2.4, duration:.3, ease:"power4.in"}}, {at("tenang.")});')

# S7 — CTA
v.scene("s7", '<div class="stage"><div class="lbl" id="l7">Pemda Naik Kelas</div>'
              '<div class="bigbrand" id="t7" style="margin-top:24px">Rapi sejak<br><span class="acc">hari pertama.</span></div>'
              '<div class="ctarow"><div class="cpill cpa" id="cpa">Simpan</div><div class="cpill cpb" id="cpb">+ Follow</div></div></div>')
v.js(f'tl.from("#l7", {{opacity:0, duration:.3}}, {s7});')
v.js(f'tl.from("#t7", {{opacity:0, y:40, duration:.45, ease:E}}, {s7 + .1});')
v.js(f'tl.from("#cpa", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("Simpan")});')
v.js(f'tl.from("#cpb", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("follow")});')

v.captions()
v.build()

"""Konten edukasi perencanaan & anggaran (istilah yang sering tertukar): pagu vs DPA vs realisasi — PEMDA NAIK KELAS (reels-biasa VO)."""
import sys, os
sys.path.insert(0, os.path.expanduser("~/studio-video"))
from kit import Video

words, voice, out = sys.argv[1:4]
fmt = sys.argv[4] if len(sys.argv) > 4 else "portrait"
brand = sys.argv[5] if len(sys.argv) > 5 else "pemda"
v = Video(words, voice, out, fmt=fmt, brand=brand)
at = v.at

S = v.scenes([("s1", 0), ("s2", "Ini"), ("s3", "Pertama"), ("s4", "Kedua"), ("s5", "Ketiga"),
              ("s6", ("Jadi", 2)), ("s7", "Kalau"), ("s8", "Simpan")])

v.css("""
  :root { --bad:#FF7A7A; }
  .brandhdr { position:absolute; top:120px; left:0; right:0; display:flex; justify-content:center; align-items:center; gap:16px; z-index:5; }
  .brandhdr .sq { width:46px; height:46px; border-radius:12px; background:var(--acc); color:var(--bg); font:900 26px/46px Inter; text-align:center; }
  .brandhdr span { font:800 36px Inter; letter-spacing:.12em; color:var(--ink); }
  .tag3 { display:block; width:640px; margin:18px auto 0; padding:22px 0; border-radius:24px; font:900 72px Inter; letter-spacing:.04em; background:var(--card2); border:3px solid var(--line); }
  .tag3.a { color:var(--acc); border-color:var(--acc); }
  .hk { font:900 92px/1.05 Inter; letter-spacing:-.03em; margin-top:60px; }
  .big2 { font:900 116px/1.05 Inter; letter-spacing:-.03em; }
  .pill { display:inline-block; margin-top:40px; padding:18px 40px; border-radius:40px; background:var(--acc); color:var(--bg); font:900 48px Inter; }
  .stp { display:inline-block; padding:12px 30px; border-radius:18px; background:var(--acc); color:var(--bg); font:900 40px Inter; letter-spacing:.06em; }
  .def { font:800 64px/1.12 Inter; margin-top:40px; max-width:900px; }
  .meter { width:880px; margin-top:50px; padding:44px 40px 70px; text-align:left; }
  .meter .tl { font:800 34px Inter; color:var(--gray); }
  .bar { position:relative; height:70px; border-radius:20px; background:var(--line); margin-top:26px; }
  .bar .fill { position:absolute; left:0; top:0; bottom:0; width:68%; border-radius:20px; background:var(--acc2); transform-origin:left center; }
  .bar .lim { position:absolute; right:-6px; top:-22px; bottom:-22px; width:10px; border-radius:5px; background:var(--acc); }
  .bar .limt { position:absolute; right:-6px; top:92px; font:900 30px Inter; color:var(--acc); letter-spacing:.08em; }
  .xchip { display:inline-block; margin-top:36px; padding:18px 34px; border-radius:20px; border:4px solid var(--bad); color:var(--bad); font:900 46px Inter; }
  .okchip { display:inline-block; margin-top:22px; padding:18px 34px; border-radius:20px; border:4px solid var(--ok); color:var(--ok); font:900 46px Inter; }
  .doc { width:720px; margin-top:40px; padding:40px 44px; text-align:left; background:#F5F2E8; color:#0B1B3A; border-radius:26px; position:relative; }
  .doc .hd { font:900 46px Inter; letter-spacing:.06em; border-bottom:4px solid #E3B341; padding-bottom:16px; }
  .doc .ln { height:22px; border-radius:11px; background:#D2D6E0; margin-top:24px; }
  .doc .row { display:flex; justify-content:space-between; font:700 34px Inter; color:#33405A; margin-top:22px; }
  .doc .row b { color:#1E9E67; }
  .stmp { position:absolute; right:22px; top:-36px; padding:14px 26px; border:8px solid #1E9E67; border-radius:16px; color:#1E9E67; font:900 50px Inter; letter-spacing:.04em; transform:rotate(-8deg); background:rgba(245,242,232,.94); }
  .duo { display:flex; flex-direction:column; align-items:center; margin-top:16px; }
  .sumrow { display:flex; align-items:center; width:900px; margin-top:30px; padding:30px 40px; text-align:left; }
  .sumrow .k { width:360px; font:900 54px Inter; color:var(--acc); }
  .sumrow .eq { font:900 54px Inter; color:var(--mute); margin-right:30px; }
  .sumrow .val { font:800 58px Inter; }
  .bigbrand { font:900 96px/1 Inter; letter-spacing:-.02em; }
  .ctarow { display:flex; gap:30px; margin-top:56px; justify-content:center; }
  .cpill { padding:26px 40px; border-radius:24px; font:800 44px Inter; }
  .cpa { background:var(--acc); color:var(--bg); } .cpb { background:var(--card2); border:2px solid var(--acc2); color:var(--acc2); }
""")

v.overlay('<div class="brandhdr" id="hdr"><div class="sq">P</div><span>PEMDA NAIK KELAS</span></div>')
v.js('tl.fromTo("#hdr", {opacity:0, y:-24}, {opacity:1, y:0, duration:.6, ease:E}, 0);')
s8 = S["s8"][0]
v.js(f'tl.to("#hdr", {{opacity:0, duration:.3}}, {s8});')

# S1 — hook: tiga istilah
v.scene("s1", '<div class="stage"><div class="tag3" id="t1a">PAGU</div><div class="tag3" id="t1b">DPA</div>'
              '<div class="tag3" id="t1c">REALISASI</div><div class="hk" id="h1">Yakin nggak<br><span class="acc">ketuker?</span></div></div>')
v.js('tl.from("#t1a", {opacity:0, x:-160, duration:.35, ease:E}, 0.05);')
v.js(f'tl.from("#t1b", {{opacity:0, x:160, duration:.35, ease:E}}, {at("DPA", 1)});')
v.js(f'tl.from("#t1c", {{opacity:0, x:-160, duration:.35, ease:E}}, {at("realisasi", 1)});')
v.js(f'tl.from("#h1", {{opacity:0, y:40, duration:.4, ease:E}}, {at("yakin")});')
v.js(f'tl.to(["#t1a","#t1c"], {{rotation:-4, duration:.12, yoyo:true, repeat:3}}, {at("ketuker?", 1)});')

# S2 — ini bedanya
v.scene("s2", '<div class="stage"><div class="big2" id="b2">Ini<br><span class="acc">bedanya.</span></div><div class="pill" id="p2">singkat aja</div></div>')
v.js(f'tl.from("#b2", {{opacity:0, scale:.7, duration:.4, ease:B}}, {S["s2"][0]});')
v.js(f'tl.from("#p2", {{opacity:0, y:30, duration:.35, ease:E}}, {at("singkat")});')

# S3 — pagu = batas
v.scene("s3", '<div class="stage"><div class="stp" id="n3">1 · PAGU</div>'
              '<div class="card meter" id="m3"><div class="tl">Anggaran kegiatan</div>'
              '<div class="bar"><div class="fill" id="f3"></div><div class="lim" id="l3"></div><div class="limt" id="lt3">BATAS</div></div></div>'
              '<div class="def" id="d3">Batas <span class="acc">tertinggi</span> anggaran</div>'
              '<div class="xchip" id="x3">✕ bukan wajib habis</div></div>')
v.js(f'tl.from("#n3", {{opacity:0, y:-20, duration:.3}}, {S["s3"][0]});')
v.js(f'tl.from("#m3", {{opacity:0, y:60, duration:.4, ease:E}}, {S["s3"][0] + .15});')
v.js(f'tl.from("#f3", {{scaleX:0, duration:1.2, ease:"power2.out"}}, {S["s3"][0] + .4});')
v.js(f'tl.from(["#l3","#lt3"], {{opacity:0, scaleY:.2, duration:.35, ease:B}}, {at("batas", 1)});')
v.js(f'tl.from("#d3", {{opacity:0, y:30, duration:.35, ease:E}}, {at("tertinggi")});')
v.js(f'tl.from("#x3", {{opacity:0, scale:1.6, duration:.3, ease:"power4.in"}}, {at("wajib")});')

# S4 — DPA = pegangan
v.scene("s4", '<div class="stage"><div class="stp" id="n4">2 · DPA</div>'
              '<div class="doc" id="d4"><div class="hd">DPA</div><div class="ln" style="width:92%"></div>'
              '<div class="ln" style="width:74%"></div><div class="ln" style="width:84%"></div><div class="stmp" id="st4">PEGANGAN</div></div>'
              '<div class="duo"><div class="okchip" id="o4">✓ Belanja ikut DPA</div><div class="xchip" id="x4">✕ ikut catatan rapat</div></div></div>')
v.js(f'tl.from("#n4", {{opacity:0, y:-20, duration:.3}}, {S["s4"][0]});')
v.js(f'tl.from("#d4", {{opacity:0, y:70, duration:.45, ease:E}}, {at("dokumen")});')
v.js(f'tl.from("#st4", {{opacity:0, scale:2.4, duration:.3, ease:"power4.in"}}, {at("pelaksanaan")});')
v.js(f'tl.from("#o4", {{opacity:0, x:-120, duration:.4, ease:E}}, {at("belanja")});')
v.js(f'tl.from("#x4", {{opacity:0, x:120, duration:.4, ease:E}}, {at("catatan")});')

# S5 — realisasi = bukti
v.scene("s5", '<div class="stage"><div class="stp" id="n5">3 · REALISASI</div>'
              '<div class="doc" id="d5"><div class="hd">REALISASI BELANJA</div>'
              '<div class="row" id="r5a"><span>Belanja ATK</span><b>✓ ada bukti</b></div>'
              '<div class="row" id="r5b"><span>Konsumsi rapat</span><b>✓ ada bukti</b></div>'
              '<div class="row" id="r5c"><span>Honor narasumber</span><b>✓ ada bukti</b></div>'
              '<div class="stmp" id="st5">TERBUKTI</div></div>'
              '<div class="def" id="d5t">Yang <span class="acc">benar-benar</span> sudah dibelanjakan</div></div>')
v.js(f'tl.from("#n5", {{opacity:0, y:-20, duration:.3}}, {S["s5"][0]});')
v.js(f'tl.from("#d5", {{opacity:0, y:70, duration:.45, ease:E}}, {S["s5"][0] + .15});')
v.js(f'tl.from("#d5t", {{opacity:0, y:30, duration:.35, ease:E}}, {at("benar-benar")});')
v.js(f'tl.from(["#r5a","#r5b","#r5c"], {{opacity:0, x:-60, duration:.3, stagger:.18, ease:E}}, {at("dibelanjakan,")});')
v.js(f'tl.from("#st5", {{opacity:0, scale:2.4, duration:.3, ease:"power4.in"}}, {at("buktinya.")});')

# S6 — ringkasan
v.scene("s6", '<div class="stage"><div class="lbl" id="l6">Ingat begini</div>'
              '<div class="card sumrow" id="r6a"><div class="k">PAGU</div><div class="eq">=</div><div class="val">batas</div></div>'
              '<div class="card sumrow" id="r6b"><div class="k">DPA</div><div class="eq">=</div><div class="val">pegangan</div></div>'
              '<div class="card sumrow" id="r6c"><div class="k">REALISASI</div><div class="eq">=</div><div class="val">bukti</div></div></div>')
v.js(f'tl.from("#l6", {{opacity:0, duration:.3}}, {S["s6"][0]});')
v.js(f'tl.from("#r6a", {{opacity:0, x:-140, duration:.4, ease:E}}, {at("pagu", 3)});')
v.js(f'tl.from("#r6b", {{opacity:0, x:140, duration:.4, ease:E}}, {at("DPA", 4)});')
v.js(f'tl.from("#r6c", {{opacity:0, x:-140, duration:.4, ease:E}}, {at("realisasi", 3)});')

# S7 — manfaat
v.scene("s7", '<div class="stage"><div class="doc" id="d7"><div class="hd">LAPORAN ANGGARAN</div>'
              '<div class="row"><span>Pagu</span><b>✓</b></div><div class="row"><span>DPA</span><b>✓</b></div>'
              '<div class="row"><span>Realisasi</span><b>✓</b></div><div class="stmp" id="st7">JELAS</div></div>'
              '<div class="hk" id="h7">Lebih gampang<br><span class="acc">dibaca.</span></div></div>')
v.js(f'tl.from("#d7", {{opacity:0, y:70, duration:.45, ease:E}}, {S["s7"][0]});')
v.js(f'tl.from("#h7", {{opacity:0, y:40, duration:.4, ease:E}}, {at("gampang")});')
v.js(f'tl.from("#st7", {{opacity:0, scale:2.4, duration:.3, ease:"power4.in"}}, {at("dibaca.")});')

# S8 — CTA
v.scene("s8", '<div class="stage"><div class="lbl" id="l8">Pemda Naik Kelas</div>'
              '<div class="bigbrand" id="t8" style="margin-top:24px">Istilah rapi,<br><span class="acc">kerja tenang.</span></div>'
              '<div class="ctarow"><div class="cpill cpa" id="cpa">Simpan</div><div class="cpill cpb" id="cpb">+ Follow</div></div></div>')
v.js(f'tl.from("#l8", {{opacity:0, duration:.3}}, {s8});')
v.js(f'tl.from("#t8", {{opacity:0, y:40, duration:.45, ease:E}}, {s8 + .1});')
v.js(f'tl.from("#cpa", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("Simpan")});')
v.js(f'tl.from("#cpb", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("follow")});')

v.captions()
v.build()

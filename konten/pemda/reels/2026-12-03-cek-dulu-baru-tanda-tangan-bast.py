"""Konten edukasi Pemda: Boleh nggak sih tanda tangan BAST sebelum barang dicek? — PEMDA NAIK KELAS."""
import sys, os
sys.path.insert(0, os.path.expanduser("~/studio-video"))
from kit import Video

words, voice, out = sys.argv[1:4]
fmt = sys.argv[4] if len(sys.argv) > 4 else "portrait"
brand = sys.argv[5] if len(sys.argv) > 5 else "pemda"
v = Video(words, voice, out, fmt=fmt, brand=brand)
at = v.at

S = v.scenes([("s1", 0), ("s2", "Jawabannya:"), ("s3", "Pertama,"), ("s4", "Kedua,"), ("s5", "Ketiga,"),
              ("s6", "Kalau"), ("s7", "Baru"), ("s8", "Simpan")])

v.css("""
  :root { --bad:#FF7A7A; }
  .brandhdr { position:absolute; top:120px; left:0; right:0; display:flex; justify-content:center; align-items:center; gap:16px; z-index:5; }
  .brandhdr .sq { width:46px; height:46px; border-radius:12px; background:var(--acc); color:var(--bg); font:900 26px/46px Inter; text-align:center; }
  .brandhdr span { font:800 36px Inter; letter-spacing:.12em; color:var(--ink); }
  .bdoc { width:640px; padding:40px 46px 50px; text-align:left; position:relative; background:#F5F2E8; color:#0B1B3A; border:none; }
  .bdoc .tt { font:900 40px Inter; letter-spacing:.04em; text-align:center; }
  .bdoc .st { font:600 26px Inter; text-align:center; color:#5A6580; margin-top:6px; }
  .bdoc .ln { height:18px; border-radius:9px; background:#D9DCE4; margin-top:20px; }
  .sig { display:flex; justify-content:space-between; margin-top:40px; }
  .sig div { width:230px; border-top:3px dashed #8C97AE; padding-top:10px; font:700 24px Inter; color:#5A6580; text-align:center; }
  .pen { position:absolute; right:60px; bottom:60px; font:900 70px Inter; color:#0B1B3A; transform:rotate(-12deg); }
  .qm { position:absolute; right:-40px; top:-60px; width:140px; height:140px; border-radius:50%; background:var(--acc);
        color:var(--bg); font:900 100px/140px Inter; text-align:center; }
  .stampx { position:absolute; left:50%; top:46%; transform:translate(-50%,-50%) rotate(-8deg); padding:16px 34px; border:8px solid var(--bad);
            border-radius:18px; color:var(--bad); font:900 72px Inter; letter-spacing:.06em; background:rgba(11,27,58,.92); white-space:nowrap; }
  .stampok { position:absolute; right:30px; bottom:-60px; padding:14px 28px; border:7px solid var(--ok); border-radius:16px;
             color:var(--ok); font:900 46px Inter; letter-spacing:.06em; transform:rotate(-7deg); background:var(--bg); }
  .num3 { display:inline-block; padding:12px 30px; border-radius:18px; background:var(--acc); color:var(--bg); font:900 40px Inter; letter-spacing:.06em; }
  .ttl { font:900 80px/1.05 Inter; letter-spacing:-.03em; margin:30px 0 44px; position:relative; z-index:2; }
  .tbl { width:860px; padding:30px 36px; text-align:left; }
  .tr3 { display:flex; justify-content:space-between; align-items:center; padding:20px 6px; border-bottom:2px solid var(--line); font:700 40px Inter; color:var(--gray); }
  .tr3:last-child { border-bottom:none; }
  .tr3 b { color:var(--ink); font-weight:900; }
  .ck { width:58px; height:58px; border-radius:14px; background:var(--ok); color:var(--bg); font:900 38px/58px Inter; text-align:center; }
  .cmp { display:flex; gap:26px; width:900px; }
  .spec { flex:1; padding:34px 30px; text-align:left; position:relative; }
  .spec h4 { font:800 34px Inter; color:var(--mute); letter-spacing:.06em; text-transform:uppercase; margin-bottom:18px; }
  .spec .it3 { font:700 38px Inter; color:var(--ink); margin-top:12px; }
  .spec .eq { position:absolute; top:-34px; right:24px; width:76px; height:76px; border-radius:50%; font:900 44px/76px Inter; text-align:center; }
  .box { width:420px; height:300px; position:relative; margin-top:40px; border-radius:26px; background:var(--card2); border:3px solid var(--acc2); }
  .box .lid { position:absolute; left:-20px; right:-20px; top:-36px; height:60px; border-radius:16px; background:var(--acc2); }
  .box .tag3 { position:absolute; left:50%; top:54%; transform:translate(-50%,-50%); font:900 54px Inter; color:var(--acc2); }
  .chip { margin-top:44px; display:flex; gap:20px; }
  .chip div { padding:18px 30px; border-radius:20px; background:var(--card); border:2px solid var(--line); font:800 38px Inter; color:var(--gray); }
  .note { width:820px; padding:34px 40px; text-align:left; }
  .note .hd { font:800 32px Inter; color:var(--acc); letter-spacing:.08em; text-transform:uppercase; }
  .note .li { font:700 42px Inter; color:var(--ink); margin-top:22px; display:flex; gap:18px; align-items:center; }
  .note .li span { color:var(--bad); }
  .cam { margin-top:40px; display:flex; align-items:center; gap:24px; padding:22px 34px; border-radius:24px; background:var(--card2); border:2px solid var(--acc2); }
  .cam .lens { width:84px; height:64px; border-radius:16px; background:var(--acc2); position:relative; }
  .cam .lens:after { content:""; position:absolute; left:24px; top:14px; width:36px; height:36px; border-radius:50%; background:var(--card2); }
  .cam b { font:800 42px Inter; color:var(--acc2); }
  .cta { display:flex; gap:30px; margin-top:50px; }
  .pill { padding:26px 40px; border-radius:24px; font:800 44px Inter; display:flex; align-items:center; gap:16px; }
  .pill.a { background:var(--acc); color:var(--bg); } .pill.b { background:var(--card2); border:2px solid var(--acc2); color:var(--acc2); }
  .bigbrand { font:900 96px/1 Inter; letter-spacing:-.02em; }
""")

v.overlay('<div class="brandhdr" id="hdr"><div class="sq">P</div><span>PEMDA NAIK KELAS</span></div>')
v.js('tl.fromTo("#hdr", {opacity:0, y:-24}, {opacity:1, y:0, duration:.6, ease:E}, 0);')
s8 = S["s8"][0]
v.js(f'tl.to("#hdr", {{opacity:0, duration:.3}}, {s8});')

# S1 — hook: dokumen BAST + tanda tanya
v.scene("s1", '<div class="stage"><div class="card bdoc" id="d1"><div class="tt">BERITA ACARA</div><div class="st">Serah Terima Barang</div>'
              '<div class="ln" style="width:94%"></div><div class="ln" style="width:72%"></div><div class="ln" style="width:86%"></div>'
              '<div class="sig"><div>Penyedia</div><div>Penerima</div></div><div class="pen" id="pn1">✍</div><div class="qm" id="q1">?</div></div>'
              '<div class="h" id="t1" style="font-size:96px;margin-top:70px">Tanda tangan<br><span class="acc">sebelum dicek?</span></div></div>')
v.js('tl.from("#d1", {opacity:0, y:60, rotate:-4, duration:.5, ease:E}, 0.05);')
v.js(f'tl.from("#pn1", {{opacity:0, x:60, duration:.35, ease:E}}, {at("tanda")});')
v.js(f'tl.from("#t1", {{opacity:0, y:40, duration:.4, ease:E}}, {at("sebelum")});')
v.js(f'tl.from("#q1", {{opacity:0, scale:0, duration:.4, ease:B}}, {at("dicek?")});')

# S2 — jawaban: jangan + artinya
v.scene("s2", '<div class="stage"><div class="card bdoc" id="d2"><div class="tt">BERITA ACARA</div><div class="st">Serah Terima Barang</div>'
              '<div class="ln" style="width:94%"></div><div class="ln" style="width:72%"></div><div class="ln" style="width:86%"></div>'
              '<div class="sig"><div>Penyedia</div><div>Penerima</div></div><div class="stampx" id="x2">✕ JANGAN DULU</div></div>'
              '<div class="h" id="t2" style="font-size:78px;margin-top:70px">Tanda tangan =<br><span class="acc">barang diterima sesuai</span></div></div>')
v.js(f'tl.from("#d2", {{opacity:0, y:40, duration:.35, ease:E}}, {S["s2"][0]});')
v.js(f'tl.from("#x2", {{opacity:0, scale:2.2, duration:.35, ease:"power4.in"}}, {at("jangan.")});')
v.js(f'tl.from("#t2", {{opacity:0, y:40, duration:.4, ease:E}}, {at("artinya")});')

# S3 — #1 jumlah
v.scene("s3", '<div class="stage"><div class="num3" id="n3">CEK #1</div><div class="ttl" id="h3">Jumlah cocok</div>'
              '<div class="card tbl" id="tb3">'
              '<div class="tr3"><span>Di kontrak / pesanan</span><b>10 unit</b></div>'
              '<div class="tr3"><span>Barang datang</span><b id="dt3">10 unit</b></div>'
              '<div class="tr3" id="r3"><span>Hasil cek</span><div class="ck">✓</div></div></div></div>')
v.js(f'tl.from("#n3", {{opacity:0, y:-20, duration:.3}}, {S["s3"][0]});')
v.js(f'tl.from("#h3", {{opacity:0, y:30, duration:.4, ease:E}}, {at("jumlahnya")});')
v.js(f'tl.from("#tb3", {{opacity:0, x:-100, duration:.45, ease:E}}, {at("kontrak")});')
v.js(f'tl.from("#r3", {{opacity:0, scale:.8, duration:.35, ease:B}}, {at("pesanan.")});')

# S4 — #2 spesifikasi sama, bukan mirip
v.scene("s4", '<div class="stage"><div class="num3" id="n4">CEK #2</div><div class="ttl" id="h4">Spesifikasi sama,<br>bukan mirip</div>'
              '<div class="cmp"><div class="card spec" id="c4a"><h4>Kontrak</h4><div class="it3">Tipe A</div><div class="it3">RAM 16 GB</div><div class="it3">Garansi resmi</div></div>'
              '<div class="card spec" id="c4b"><h4>Yang datang</h4><div class="it3">Tipe A</div><div class="it3">RAM 16 GB</div><div class="it3">Garansi resmi</div>'
              '<div class="eq" id="e4" style="background:var(--ok);color:var(--bg)">=</div></div></div></div>')
v.js(f'tl.from("#n4", {{opacity:0, y:-20, duration:.3}}, {S["s4"][0]});')
v.js(f'tl.from("#h4", {{opacity:0, y:30, duration:.4, ease:E}}, {at("spesifikasinya")});')
v.js(f'tl.from("#c4a", {{opacity:0, y:50, duration:.4, ease:E}}, {at("spesifikasinya") + .3});')
v.js(f'tl.from("#c4b", {{opacity:0, y:50, duration:.4, ease:E}}, {at("sama,")});')
v.js(f'tl.from("#e4", {{opacity:0, scale:0, duration:.35, ease:B}}, {at("mirip.")});')

# S5 — #3 kondisi baik
v.scene("s5", '<div class="stage"><div class="num3" id="n5">CEK #3</div><div class="ttl" id="h5">Kondisi baik</div>'
              '<div class="box" id="bx5"><div class="lid" id="ld5"></div><div class="tag3">BARANG</div></div>'
              '<div class="chip"><div id="ch1">✓ Utuh</div><div id="ch2">✓ Lengkap</div><div id="ch3">✓ Bisa dipakai</div></div></div>')
v.js(f'tl.from("#n5", {{opacity:0, y:-20, duration:.3}}, {S["s5"][0]});')
v.js(f'tl.from("#h5", {{opacity:0, y:30, duration:.4, ease:E}}, {at("kondisinya")});')
v.js(f'tl.from("#bx5", {{opacity:0, scale:.7, duration:.45, ease:B}}, {at("kondisinya") + .2});')
v.js(f'tl.to("#ld5", {{y:-20, rotate:-6, duration:.4, ease:E}}, {at("baik")});')
for i, w in enumerate(["baik", "bisa", "dipakai."]):
    v.js(f'tl.from("#ch{i+1}", {{opacity:0, y:30, duration:.3, ease:E}}, {at(w)});')

# S6 — ada kurang: catat + foto
v.scene("s6", '<div class="stage"><div class="card note" id="nt6"><div class="hd">Catatan pemeriksaan</div>'
              '<div class="li" id="l61"><span>✕</span>Kurang 1 unit</div>'
              '<div class="li" id="l62"><span>✕</span>Kabel daya tidak ada</div>'
              '<div class="li" id="l63" style="color:var(--acc)">→ Penyedia melengkapi</div></div>'
              '<div class="cam" id="cm6"><div class="lens"></div><b>Foto sebagai bukti</b></div></div>')
v.js(f'tl.from("#nt6", {{opacity:0, y:50, duration:.4, ease:E}}, {S["s6"][0]});')
v.js(f'tl.from("#l61", {{opacity:0, x:30, duration:.3, ease:E}}, {at("kurang,")});')
v.js(f'tl.from("#l62", {{opacity:0, x:30, duration:.3, ease:E}}, {at("catat")});')
v.js(f'tl.from("#l63", {{opacity:0, x:30, duration:.3, ease:E}}, {at("penyedia")});')
v.js(f'tl.from("#cm6", {{opacity:0, scale:.7, duration:.4, ease:B}}, {at("Foto")});')

# S7 — baru tanda tangan
v.scene("s7", '<div class="stage"><div class="card bdoc" id="d7"><div class="tt">BERITA ACARA</div><div class="st">Serah Terima Barang</div>'
              '<div class="ln" style="width:94%"></div><div class="ln" style="width:72%"></div><div class="ln" style="width:86%"></div>'
              '<div class="sig"><div>Penyedia</div><div>Penerima</div></div><div class="stampok" id="ok7">✓ SESUAI</div></div>'
              '<div class="h" id="t7" style="font-size:96px;margin-top:90px">Baru tanda tangan,<br><span class="acc">tenang.</span></div></div>')
v.js(f'tl.from("#d7", {{opacity:0, y:40, duration:.4, ease:E}}, {S["s7"][0]});')
v.js(f'tl.from("#ok7", {{opacity:0, scale:2.2, duration:.35, ease:"power4.in"}}, {at("sesuai,")});')
v.js(f'tl.from("#t7", {{opacity:0, y:40, duration:.4, ease:E}}, {at("tanda", 3)});')

# S8 — CTA
v.scene("s8", '<div class="stage"><div class="lbl" id="l8">Pemda Naik Kelas</div>'
              '<div class="bigbrand" id="t8" style="margin-top:24px">Cek dulu,<br><span class="acc">baru teken.</span></div>'
              '<div class="cta"><div class="pill a" id="pp1">🔖 Simpan</div><div class="pill b" id="pp2">＋ Follow</div></div></div>')
v.js(f'tl.from("#l8", {{opacity:0, duration:.3}}, {s8});')
v.js(f'tl.from("#t8", {{opacity:0, y:40, duration:.45, ease:E}}, {s8 + .1});')
v.js(f'tl.from("#pp1", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("Simpan")});')
v.js(f'tl.from("#pp2", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("follow")});')

v.captions()
v.build()

"""PROMO Reels biasa: Paket Dokumen Inti PJ PPI Puskesmas 2027 — Naik Kelas HQ."""
import sys
sys.path.insert(0, ".")
from kit import Video

words, voice, out = sys.argv[1:4]
fmt = sys.argv[4] if len(sys.argv) > 4 else "portrait"
brand = sys.argv[5] if len(sys.argv) > 5 else "nkhq"
v = Video(words, voice, out, fmt=fmt, brand=brand)
at = v.at

S = v.scenes([("s1", 0), ("s2", ("Data", 2)), ("s3", "Kenalan"), ("s4", ("Ada", 2)), ("s5", ("Isi", 2)),
              ("s6", "Plus"), ("s7", "Harganya"), ("s8", "Cek")])

v.css("""
  :root { --bad:#FF6464; }
  .brandhdr { position:absolute; top:120px; left:0; right:0; display:flex; justify-content:center; align-items:center; gap:16px; z-index:5; }
  .brandhdr .sq { width:46px; height:46px; border-radius:12px; background:var(--acc); color:var(--bg); font:900 26px/46px Inter; text-align:center; }
  .brandhdr span { font:800 36px Inter; letter-spacing:.12em; color:var(--ink); }
  .rpt { width:640px; padding:42px 44px; text-align:left; position:relative; }
  .rpt .tt { font:800 46px Inter; } .rpt .tt small { display:block; font:600 30px Inter; color:var(--mute); margin-top:6px; }
  .rpt .ln { height:22px; border-radius:11px; background:var(--card2); margin-top:22px; }
  .clk { position:absolute; right:30px; top:-70px; width:150px; height:150px; border-radius:50%; background:var(--bad);
         color:#fff; font:900 92px/150px Inter; text-align:center; }
  .painx { width:860px; display:flex; flex-direction:column; gap:26px; margin-top:44px; }
  .pnx { display:flex; align-items:center; gap:28px; padding:30px 36px; text-align:left; }
  .pnx .ix { width:76px; height:76px; flex:none; border-radius:50%; background:color-mix(in srgb, var(--bad) 22%, transparent);
             color:var(--bad); font:900 44px/76px Inter; text-align:center; }
  .pnx b { font:800 42px/1.15 Inter; display:block; } .pnx small { font:600 30px Inter; color:var(--mute); }
  .prodimg { width:560px; height:560px; border-radius:36px; object-fit:cover; box-shadow:0 30px 80px rgba(0,0,0,.5); }
  .badgep { display:inline-block; padding:12px 30px; border-radius:18px; background:var(--acc); color:var(--bg); font:900 38px Inter; letter-spacing:.08em; }
  .pname { font:900 60px/1.08 Inter; letter-spacing:-.02em; margin-top:34px; }
  .dash { width:880px; padding:34px 36px; text-align:left; }
  .dash h4 { font:800 40px Inter; margin-bottom:20px; display:flex; justify-content:space-between; align-items:center; }
  .dash h4 em { font:800 30px Inter; font-style:normal; color:var(--acc2); }
  .drow { display:flex; align-items:center; gap:20px; padding:16px 0; border-top:2px solid var(--line); font:700 34px Inter; color:var(--gray); }
  .drow .nmd { flex:1; } .drow .vd { width:130px; text-align:right; font-weight:900; }
  .dot { width:26px; height:26px; border-radius:50%; flex:none; }
  .tagd { padding:8px 16px; border-radius:12px; font:900 24px Inter; letter-spacing:.04em; }
  .tagd.okd { background:color-mix(in srgb, var(--ok) 20%, transparent); color:var(--ok); }
  .tagd.pd { background:color-mix(in srgb, var(--bad) 22%, transparent); color:var(--bad); }
  .bigttl { font:900 74px/1.05 Inter; letter-spacing:-.03em; margin-bottom:40px; }
  .gridr { display:grid; grid-template-columns:repeat(5, 116px); gap:12px; }
  .cellr { width:116px; height:116px; border-radius:18px; }
  .gradel { margin-top:36px; padding:22px 34px; font:800 40px Inter; }
  .files { display:grid; grid-template-columns:1fr 1fr; gap:24px; width:880px; }
  .fl { padding:36px 30px; text-align:center; }
  .fl b { display:block; font:900 76px/1 Inter; color:var(--acc); } .fl span { font:700 36px Inter; color:var(--gray); }
  .oldp { font:700 54px Inter; color:var(--mute); text-decoration:line-through; text-decoration-color:var(--bad); text-decoration-thickness:5px; }
  .newp { font:900 150px/1 Inter; color:var(--acc); letter-spacing:-.04em; margin-top:18px; }
  .newp small { font:900 64px Inter; vertical-align:top; margin-right:8px; }
  .pricecap { font:700 40px Inter; color:var(--acc2); margin-top:30px; }
  .ctab { display:flex; flex-direction:column; gap:28px; margin-top:54px; align-items:center; }
  .pillq { padding:28px 48px; border-radius:26px; font:800 48px Inter; }
  .pillq.a { background:var(--acc); color:var(--bg); } .pillq.b { background:var(--card2); border:2px solid var(--acc2); color:var(--acc2); }
  .bigbrand { font:900 92px/1.02 Inter; letter-spacing:-.02em; }
""")

v.overlay('<div class="brandhdr" id="hdr"><div class="sq">N</div><span>NAIK KELAS HQ</span></div>')
v.js('tl.fromTo("#hdr", {opacity:0, y:-24}, {opacity:1, y:0, duration:.6, ease:E}, 0);')


v.css("""
  .sheetp { width:700px; padding:40px 44px; text-align:left; background:#F4F1E8; color:#1d2633; border-radius:22px; position:relative; transform:rotate(-2deg); }
  .sheetp .tt { font:800 42px Inter; color:#1d2633; } .sheetp .tt small { display:block; font:600 28px Inter; color:#6b7280; margin-top:4px; }
  .tal { display:flex; justify-content:space-between; font:700 32px Inter; padding:14px 0; border-top:2px dashed #c9c3b2; color:#374151; }
  .tal i { font-style:normal; letter-spacing:.18em; color:#6b7280; }
  .xl5 { width:880px; display:flex; flex-direction:column; gap:18px; }
  .xr { display:flex; align-items:center; gap:24px; padding:24px 30px; text-align:left; }
  .xr .xi { width:70px; height:70px; flex:none; border-radius:16px; background:#1D7A46; color:#fff; font:900 40px/70px Inter; text-align:center; }
  .xr b { font:800 40px/1.15 Inter; display:block; }
  .chk { margin-left:auto; padding:8px 16px; border-radius:12px; font:900 24px Inter; letter-spacing:.04em; }
  .chk.okd { background:color-mix(in srgb, var(--ok) 20%, transparent); color:var(--ok); }
  .chk.pd { background:color-mix(in srgb, var(--bad) 22%, transparent); color:var(--bad); }
  .chk.wd { background:color-mix(in srgb, var(--acc) 22%, transparent); color:var(--acc); }
""")

# S1 — hook: rekap di kertas
tal = [("Poli Umum", "IIII IIII I"), ("Poli Gigi", "IIII II"), ("UGD", "IIII IIII"), ("KIA", "IIII III")]
tl_ = "".join(f'<div class="tal"><span>{a}</span><i>{b}</i></div>' for a, b in tal)
v.scene("s1", '<div class="stage"><div class="lbl" id="l1">PJ PPI Puskesmas</div>'
              f'<div class="sheetp" id="d1" style="margin-top:100px"><div class="tt">Observasi Cuci Tangan<small>rekap manual · kertas</small></div>{tl_}'
              '<div class="clk" id="ck1" style="top:-105px">!</div></div>'
              '<div class="h" id="t1" style="font-size:92px;margin-top:64px">Rekapnya masih<br><span class="acc">di kertas?</span></div></div>')
v.js('tl.from("#l1", {opacity:0, y:-20, duration:.35}, 0.05);')
v.js('tl.from("#d1", {opacity:0, y:60, rotate:-8, duration:.5, ease:E}, 0.15);')
v.js(f'tl.from("#ck1", {{opacity:0, scale:0, duration:.4, ease:B}}, {at("kepatuhan")});')
v.js(f'tl.to("#ck1", {{rotate:12, yoyo:true, repeat:5, duration:.12}}, {at("kepatuhan") + .4});')
v.js(f'tl.from("#t1", {{opacity:0, y:40, duration:.4, ease:E}}, {at("rekapnya")});')

# S2 — 3 pain
pains = [("Kepatuhan APD", "belum pernah dihitung", ("Data", 2)),
         ("Isi TPS tidak jelas", "logbook limbah ada, angkanya tidak", "Logbook"),
         ("Laporan semester mepet", "disusun tanpa grafik", "Laporan")]
rows = "".join(f'<div class="card pnx" id="pn{i}"><div class="ix">✕</div><div><b>{a}</b><small>{b}</small></div></div>'
               for i, (a, b, _) in enumerate(pains))
v.scene("s2", f'<div class="stage"><div class="h" id="t2" style="font-size:84px">Yang sering<br><span class="acc">terjadi</span></div>'
              f'<div class="painx">{rows}</div></div>')
v.js(f'tl.from("#t2", {{opacity:0, y:30, duration:.4, ease:E}}, {S["s2"][0]});')
for i, (_, _, w) in enumerate(pains):
    t = at(*w) if isinstance(w, tuple) else at(w)
    v.js(f'tl.from("#pn{i}", {{opacity:0, x:-80, duration:.4, ease:E}}, {t});')

# S3 — produk
v.scene("s3", '<div class="stage"><div class="badgep" id="bp3">PROMO</div>'
              '<img class="prodimg" id="im3" src="assets/produk.png" style="margin-top:34px" alt="">'
              '<div class="pname" id="pn3">Paket Dokumen Inti<br><span class="acc">PJ PPI Puskesmas 2027</span></div></div>')
v.js(f'tl.from("#bp3", {{opacity:0, y:-20, duration:.3}}, {S["s3"][0]});')
v.js(f'tl.from("#im3", {{opacity:0, scale:.7, rotate:-6, duration:.6, ease:B}}, {at("Paket")});')
v.js(f'tl.from("#pn3", {{opacity:0, y:30, duration:.45, ease:E}}, {at("PJ", 2)});')

# S4 — 5 Excel otomatis
xls = [("Audit HH &amp; APD", "audit"), ("Surveilans HAIs", "surveilans"), ("Limbah &amp; TPS", ("limbah", 2)),
       ("Sterilisasi &amp; petugas", None), ("Program, ICRA &amp; dashboard", "skor")]
xh = "".join(f'<div class="card xr" id="xr{i}"><div class="xi">X</div><b>{n}</b></div>' for i, (n, _) in enumerate(xls))
v.scene("s4", '<div class="stage"><div class="bigttl" id="t4"><span class="acc">5 Excel</span><br>otomatis</div>'
              f'<div class="xl5">{xh}</div></div>')
v.js(f'tl.from("#t4", {{opacity:0, y:30, duration:.4, ease:E}}, {at("lima", 1)});')
for i, (_, w) in enumerate(xls):
    t = (at(*w) if isinstance(w, tuple) else at(w)) if w else round(at("limbah", 2) + .5, 3)
    v.js(f'tl.from("#xr{i}", {{opacity:0, x:60, duration:.3, ease:E}}, {t});')

# S5 — status keluar sendiri (contoh tampilan)
inds = [("Poli Umum", "86%", "var(--ok)", "TERCAPAI", "okd"),
        ("Poli Gigi", "65%", "var(--bad)", "BELUM", "pd"),
        ("Gawat Darurat", "62%", "var(--bad)", "BELUM", "pd"),
        ("KIA", "88%", "var(--ok)", "TERCAPAI", "okd")]
dr = "".join(f'<div class="drow" id="dr{i}"><div class="dot" style="background:{c}"></div><div class="nmd">{n}</div>'
             f'<div class="vd" style="color:{c}">{val}</div><div class="tagd {cl}" id="tg{i}">{tg}</div></div>'
             for i, (n, val, c, tg, cl) in enumerate(inds))
v.scene("s5", '<div class="stage"><div class="bigttl" id="t5">Isi data,<br><span class="acc">status keluar sendiri</span></div>'
              f'<div class="card dash" id="ds5"><h4>Kepatuhan Cuci Tangan <em>contoh tampilan</em></h4>{dr}</div></div>')
v.js(f'tl.from("#t5", {{opacity:0, y:30, duration:.4, ease:E}}, {S["s5"][0]});')
v.js(f'tl.from("#ds5", {{opacity:0, y:60, duration:.45, ease:E}}, {at("datanya")});')
for i in range(4):
    v.js(f'tl.from("#dr{i}", {{opacity:0, x:40, duration:.25, ease:E}}, {round(at("datanya") + .3 + i*.15, 3)});')
v.js(f'tl.from("#tg0, #tg1, #tg2, #tg3", {{opacity:0, scale:1.8, duration:.3, stagger:.08, ease:"power4.in"}}, {at("statusnya")});')

# S6 — isi lain
fls = [("25", "SOP", "SOP,"), ("25", "Formulir", "formulir,"),
       ("12", "Paket rapat Tim PPI", "rapat"), ("+", "Poster &amp; leaflet", ("PPI", 3))]
fh = "".join(f'<div class="card fl" id="fl{i}"><b>{a}</b><span>{b}</span></div>' for i, (a, b, _) in enumerate(fls))
v.scene("s6", f'<div class="stage"><div class="bigttl" id="t6">Plus dokumen<br><span class="acc">siap diedit</span></div>'
              f'<div class="files">{fh}</div></div>')
v.js(f'tl.from("#t6", {{opacity:0, y:30, duration:.4, ease:E}}, {S["s6"][0]});')
for i, (_, _, w) in enumerate(fls):
    t = at(*w) if isinstance(w, tuple) else at(w)
    v.js(f'tl.from("#fl{i}", {{opacity:0, scale:.6, duration:.35, ease:B}}, {t});')

# S7 — harga
v.scene("s7", '<div class="stage"><div class="lbl" id="l7">Harga promo</div>'
              '<div class="oldp" id="op7" style="margin-top:40px">Rp1.445.000</div>'
              '<div class="newp" id="np7"><small>Rp</small>149.000</div>'
              '<div class="pricecap" id="pc7">sekali bayar · Word &amp; Excel siap edit</div></div>')
v.js(f'tl.from("#l7", {{opacity:0, y:-20, duration:.3}}, {S["s7"][0]});')
v.js(f'tl.from("#op7", {{opacity:0, y:20, duration:.35, ease:E}}, {S["s7"][0] + .2});')
v.js(f'tl.from("#np7", {{opacity:0, scale:.5, duration:.5, ease:B}}, {at("seratus")});')
v.js(f'tl.from("#pc7", {{opacity:0, y:20, duration:.35, ease:E}}, {at("ribu", 2)});')

# S8 — CTA
s8 = S["s8"][0]
v.scene("s8", '<div class="stage"><div class="lbl" id="l8">Naik Kelas HQ</div>'
              '<div class="bigbrand" id="t8" style="margin-top:24px">PPI rapi,<br><span class="acc">naik kelas.</span></div>'
              '<div class="ctab"><div class="pillq a" id="pq1">Link di bio</div><div class="pillq b" id="pq2">Follow @naik_kelas_id</div></div></div>')
v.js(f'tl.from("#l8", {{opacity:0, duration:.3}}, {s8});')
v.js(f'tl.from("#t8", {{opacity:0, y:40, duration:.45, ease:E}}, {s8 + .1});')
v.js(f'tl.from("#pq1", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("link")});')
v.js(f'tl.from("#pq2", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("follow")});')

v.captions()
v.build()

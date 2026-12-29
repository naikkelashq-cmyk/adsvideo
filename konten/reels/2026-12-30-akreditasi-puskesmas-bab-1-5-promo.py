"""PROMO Reels biasa: Paket Dokumen Inti Akreditasi Puskesmas Bab I–V 2027 — Naik Kelas HQ."""
import sys
sys.path.insert(0, ".")
from kit import Video

words, voice, out = sys.argv[1:4]
fmt = sys.argv[4] if len(sys.argv) > 4 else "portrait"
brand = sys.argv[5] if len(sys.argv) > 5 else "nkhq"
v = Video(words, voice, out, fmt=fmt, brand=brand)
at = v.at

S = v.scenes([("s1", 0), ("s2", "SK"), ("s3", "Kenalan"), ("s4", "Isinya"), ("s5", "Ada"),
              ("s6", "Plus"), ("s7", "Harganya"), ("s8", "Cek")])

v.css("""
  :root { --bad:#FF6464; }
  .brandhdr { position:absolute; top:120px; left:0; right:0; display:flex; justify-content:center; align-items:center; gap:16px; z-index:5; }
  .brandhdr .sq { width:46px; height:46px; border-radius:12px; background:var(--acc); color:var(--bg); font:900 26px/46px Inter; text-align:center; }
  .brandhdr span { font:800 36px Inter; letter-spacing:.12em; color:var(--ink); }
  .fldwrap { position:relative; width:820px; height:520px; margin-top:40px; }
  .fd { position:absolute; width:330px; padding:26px 28px; text-align:left; background:#F4F1E8; color:#1d2633; border-radius:18px;
        box-shadow:0 20px 50px rgba(0,0,0,.45); }
  .fd b { font:900 34px Inter; display:block; } .fd small { font:600 24px Inter; color:#6b7280; }
  .fd .ln2 { height:14px; border-radius:7px; background:#d9d3c3; margin-top:14px; }
  .clk { position:absolute; right:30px; top:-40px; width:140px; height:140px; border-radius:50%; background:var(--bad);
         color:#fff; font:900 88px/140px Inter; text-align:center; z-index:3; }
  .painx { width:880px; display:flex; flex-direction:column; gap:26px; margin-top:44px; }
  .pnx { display:flex; align-items:center; gap:28px; padding:30px 36px; text-align:left; }
  .pnx .ix { width:76px; height:76px; flex:none; border-radius:50%; background:color-mix(in srgb, var(--bad) 22%, transparent);
             color:var(--bad); font:900 44px/76px Inter; text-align:center; }
  .pnx b { font:800 42px/1.15 Inter; display:block; } .pnx small { font:600 30px Inter; color:var(--mute); }
  .prodimg { width:580px; height:580px; border-radius:36px; object-fit:cover; box-shadow:0 30px 80px rgba(0,0,0,.5); }
  .badgep { display:inline-block; padding:12px 30px; border-radius:18px; background:var(--acc); color:var(--bg); font:900 38px Inter; letter-spacing:.08em; }
  .pname { font:900 56px/1.08 Inter; letter-spacing:-.02em; margin-top:34px; }
  .bigttl { font:900 74px/1.05 Inter; letter-spacing:-.03em; margin-bottom:36px; }
  .big194 { font:900 190px/1 Inter; color:var(--acc); letter-spacing:-.05em; }
  .big194cap { font:800 44px Inter; margin:6px 0 34px; }
  .files5 { display:grid; grid-template-columns:repeat(3, 1fr); gap:20px; width:900px; }
  .fl { padding:28px 18px; text-align:center; }
  .fl b { display:block; font:900 70px/1 Inter; color:var(--acc); } .fl span { font:700 32px Inter; color:var(--gray); }
  .flow { display:flex; flex-direction:column; gap:22px; width:820px; }
  .fstep { display:flex; align-items:center; gap:26px; padding:26px 34px; text-align:left; font:800 46px Inter; }
  .fstep .nm { width:72px; height:72px; flex:none; border-radius:18px; color:var(--bg); font:900 40px/72px Inter; text-align:center; }
  .arrw { font:900 40px Inter; color:var(--mute); text-align:center; height:20px; line-height:20px; }
  .xl5 { width:880px; display:flex; flex-direction:column; gap:20px; }
  .xr { display:flex; align-items:center; gap:24px; padding:28px 30px; text-align:left; }
  .xr .xi { width:72px; height:72px; flex:none; border-radius:16px; background:#1D7A46; color:#fff; font:900 40px/72px Inter; text-align:center; }
  .xr b { font:800 42px/1.15 Inter; display:block; }
  .meter { width:880px; margin-top:34px; padding:28px 34px; text-align:left; }
  .meter h4 { font:800 34px Inter; display:flex; justify-content:space-between; } .meter h4 em { font-style:normal; color:var(--mute); font-weight:700; font-size:26px; }
  .bar { height:34px; border-radius:17px; background:var(--card2); margin-top:20px; overflow:hidden; }
  .bar i { display:block; height:100%; width:100%; border-radius:17px; background:linear-gradient(90deg, var(--acc2), var(--ok)); transform-origin:left; }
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

# S1 — hook: dokumen tercecer
docs = [("SK", "folder lama", 20, 10, -8), ("SOP", "versi 2023?", 450, 0, 6), ("Bukti", "di flashdisk", 60, 250, 5), ("Notulen", "belum ttd", 470, 260, -5)]
dh = "".join(f'<div class="fd" id="fd{i}" style="left:{x}px;top:{y}px;transform:rotate({r}deg)"><b>{a}</b><small>{b}</small>'
             f'<div class="ln2"></div><div class="ln2" style="width:70%"></div></div>' for i, (a, b, x, y, r) in enumerate(docs))
v.scene("s1", '<div class="stage"><div class="lbl" id="l1">Kepala Puskesmas</div>'
              f'<div class="fldwrap">{dh}<div class="clk" id="ck1">!</div></div>'
              '<div class="h" id="t1" style="font-size:84px;margin-top:20px">Dokumen Bab I–V<br><span class="acc">masih tercecer?</span></div></div>')
v.js('tl.from("#l1", {opacity:0, y:-20, duration:.35}, 0.05);')
for i in range(4):
    v.js(f'tl.from("#fd{i}", {{opacity:0, y:-140, rotate:{-20 + i*12}, duration:.45, ease:B}}, {round(0.15 + i*0.18, 2)});')
v.js(f'tl.from("#t1", {{opacity:0, y:40, duration:.4, ease:E}}, {at("dokumen")});')
v.js(f'tl.from("#ck1", {{opacity:0, scale:0, duration:.4, ease:B}}, {at("tercecer")});')
v.js(f'tl.to("#ck1", {{rotate:12, yoyo:true, repeat:5, duration:.12}}, {at("tercecer") + .4});')

# S2 — 3 pain
pains = [("SK dicari di banyak folder", "waktu habis untuk mencari", "SK"),
         ("SOP versi lama", "belum diperbarui", "SOP"),
         ("Bukti kegiatan mendadak", "dikumpulkan menjelang survei", "Bukti")]
rows = "".join(f'<div class="card pnx" id="pnn{i}"><div class="ix">✕</div><div><b>{a}</b><small>{b}</small></div></div>'
               for i, (a, b, _) in enumerate(pains))
v.scene("s2", f'<div class="stage"><div class="h" id="t2" style="font-size:84px">Yang sering<br><span class="acc">terjadi</span></div>'
              f'<div class="painx">{rows}</div></div>')
v.js(f'tl.from("#t2", {{opacity:0, y:30, duration:.4, ease:E}}, {S["s2"][0]});')
for i, (_, _, w) in enumerate(pains):
    v.js(f'tl.from("#pnn{i}", {{opacity:0, x:-80, duration:.4, ease:E}}, {round(at(w) - (0.15 if i == 0 else 0), 3)});')

# S3 — produk
v.scene("s3", '<div class="stage"><div class="badgep" id="bp3">PROMO</div>'
              '<img class="prodimg" id="im3" src="assets/produk.png" style="margin-top:34px" alt="">'
              '<div class="pname" id="pn3">Paket Dokumen Inti<br><span class="acc">Akreditasi Puskesmas Bab I–V 2027</span></div></div>')
v.js(f'tl.from("#bp3", {{opacity:0, y:-20, duration:.3}}, {S["s3"][0]});')
v.js(f'tl.from("#im3", {{opacity:0, scale:.7, rotate:-6, duration:.6, ease:B}}, {at("Paket")});')
v.js(f'tl.from("#pn3", {{opacity:0, y:30, duration:.45, ease:E}}, {at("Akreditasi", 2)});')

# S4 — 194 dokumen
fls = [("32", "SK", ("SK", 2)), ("77", "SOP", ("SOP", 2)), ("51", "Formulir bukti", ("formulir", 1)),
       ("27", "KAK / Program", ("formulir", 1)), ("7", "Pedoman", ("formulir", 1))]
fh = "".join(f'<div class="card fl" id="fl{i}"><b>{a}</b><span>{b}</span></div>' for i, (a, b, _) in enumerate(fls))
v.scene("s4", '<div class="stage"><div class="big194" id="n4">194</div><div class="big194cap" id="c4">dokumen <span class="acc">siap edit</span></div>'
              f'<div class="files5">{fh}</div></div>')
v.js(f'tl.from("#n4", {{opacity:0, scale:.5, duration:.5, ease:B}}, {at("seratus")});')
v.js(f'tl.from("#c4", {{opacity:0, y:20, duration:.35, ease:E}}, {at("siap")});')
for i, (_, _, w) in enumerate(fls):
    t = at(*w) + (0.25 * (i - 2) if i > 2 else 0)
    v.js(f'tl.from("#fl{i}", {{opacity:0, scale:.6, duration:.35, ease:B}}, {round(t, 3)});')

# S5 — peta 82 kriteria
steps = [("Kriteria", "var(--acc)", "peta"), ("Dokumen", "var(--acc2)", "kriteria"), ("Bukti", "var(--ok)", "lengkap"), ("Cara telusur", "#FF8A5B", "cara")]
sh = '<div class="arrw">↓</div>'.join(f'<div class="card fstep" id="fs{i}"><div class="nm" style="background:{c}">{i+1}</div>{n}</div>'
                                    for i, (n, c, _) in enumerate(steps))
v.scene("s5", '<div class="stage"><div class="bigttl" id="t5">Peta <span class="acc">82 kriteria</span></div>'
              f'<div class="flow">{sh}</div></div>')
v.js(f'tl.from("#t5", {{opacity:0, y:30, duration:.4, ease:E}}, {S["s5"][0]});')
for i, (_, _, w) in enumerate(steps):
    v.js(f'tl.from("#fs{i}", {{opacity:0, x:70, duration:.35, ease:E}}, {at(w)});')

# S6 — 3 Excel otomatis
xls = [("Rekap dokumen", "tiga"), ("Monitoring bukti", "Excel"), ("Dashboard kesiapan", "otomatis")]
xh = "".join(f'<div class="card xr" id="xr{i}"><div class="xi">X</div><b>{n}</b></div>' for i, (n, _) in enumerate(xls))
v.scene("s6", '<div class="stage"><div class="bigttl" id="t6"><span class="acc">3 Excel</span> otomatis</div>'
              f'<div class="xl5">{xh}</div>'
              '<div class="card meter" id="mt6"><h4>Kesiapan dokumen <em>contoh tampilan</em></h4><div class="bar"><i id="br6"></i></div></div></div>')
v.js(f'tl.from("#t6", {{opacity:0, y:30, duration:.4, ease:E}}, {S["s6"][0]});')
for i, (_, w) in enumerate(xls):
    v.js(f'tl.from("#xr{i}", {{opacity:0, x:60, duration:.3, ease:E}}, {at(w, 2) if w == "tiga" else at(w)});')
v.js(f'tl.from("#mt6", {{opacity:0, y:40, duration:.35, ease:E}}, {at("memantau")});')
v.js(f'tl.fromTo("#br6", {{scaleX:.15}}, {{scaleX:.86, duration:1, ease:E}}, {at("memantau") + .2});')

# S7 — harga
v.scene("s7", '<div class="stage"><div class="lbl" id="l7">Harga promo</div>'
              '<div class="oldp" id="op7" style="margin-top:40px">Rp1.699.000</div>'
              '<div class="newp" id="np7"><small>Rp</small>149.000</div>'
              '<div class="pricecap" id="pc7">194 dokumen · peta 82 kriteria · 3 Excel</div></div>')
v.js(f'tl.from("#l7", {{opacity:0, y:-20, duration:.3}}, {S["s7"][0]});')
v.js(f'tl.from("#op7", {{opacity:0, y:20, duration:.35, ease:E}}, {S["s7"][0] + .2});')
v.js(f'tl.from("#np7", {{opacity:0, scale:.5, duration:.5, ease:B}}, {at("seratus", 2)});')
v.js(f'tl.from("#pc7", {{opacity:0, y:20, duration:.35, ease:E}}, {at("ribu", 2)});')

# S8 — CTA
s8 = S["s8"][0]
v.scene("s8", '<div class="stage"><div class="lbl" id="l8">Naik Kelas HQ</div>'
              '<div class="bigbrand" id="t8" style="margin-top:24px">Akreditasi rapi,<br><span class="acc">naik kelas.</span></div>'
              '<div class="ctab"><div class="pillq a" id="pq1">Link di bio</div><div class="pillq b" id="pq2">Follow @naik_kelas_id</div></div></div>')
v.js(f'tl.from("#l8", {{opacity:0, duration:.3}}, {s8});')
v.js(f'tl.from("#t8", {{opacity:0, y:40, duration:.45, ease:E}}, {s8 + .1});')
v.js(f'tl.from("#pq1", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("link")});')
v.js(f'tl.from("#pq2", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("follow")});')

v.captions()
v.build()

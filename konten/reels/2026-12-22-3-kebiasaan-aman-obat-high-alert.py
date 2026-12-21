"""Konten edukasi: 3 Kebiasaan Aman Saat Memberi Obat High Alert — Naik Kelas HQ."""
import sys
sys.path.insert(0, ".")
from kit import Video

words, voice, out = sys.argv[1:4]
fmt = sys.argv[4] if len(sys.argv) > 4 else "portrait"
brand = sys.argv[5] if len(sys.argv) > 5 else "nkhq"
v = Video(words, voice, out, fmt=fmt, brand=brand)
at = v.at

S = v.scenes([("s1", 0), ("s2", "Jadi"), ("s3", "Pertama"), ("s4", "Kedua"), ("s5", "Ketiga"),
              ("s6", "Ragu"), ("s7", ("Simpan", 2))])

v.css("""
  :root { --bad:#FF6464; }
  .brandhdr { position:absolute; top:120px; left:0; right:0; display:flex; justify-content:center; align-items:center; gap:16px; z-index:5; }
  .brandhdr .sq { width:46px; height:46px; border-radius:12px; background:var(--acc); color:var(--bg); font:900 26px/46px Inter; text-align:center; }
  .brandhdr span { font:800 36px Inter; letter-spacing:.12em; color:var(--ink); }
  .vial { width:300px; height:420px; position:relative; }
  .vial .cap { position:absolute; left:80px; width:140px; height:60px; top:0; border-radius:14px; background:#C8D1E0; opacity:1; }
  .vial .bd { position:absolute; left:30px; right:30px; top:50px; bottom:0; border-radius:40px; background:var(--card2); border:4px solid var(--acc2); overflow:hidden; }
  .vial .liq { position:absolute; left:0; right:0; bottom:0; height:55%; background:color-mix(in srgb, var(--acc2) 45%, transparent); }
  .vial .lb { position:absolute; left:0; right:0; top:110px; padding:16px 0; background:var(--bad); color:#fff; font:900 34px Inter; letter-spacing:.06em; }
  .warn { position:absolute; right:-40px; top:20px; width:130px; height:130px; border-radius:50%; background:var(--acc); color:var(--bg); font:900 100px/130px Inter; text-align:center; }
  .big3 { font:900 420px/0.9 Inter; color:var(--acc); letter-spacing:-.05em; }
  .num { display:inline-block; padding:12px 30px; border-radius:18px; background:var(--acc); color:var(--bg); font:900 40px Inter; letter-spacing:.06em; }
  .ttl { font:900 74px/1.05 Inter; letter-spacing:-.03em; margin:30px 0 44px; }
  .shelf { display:flex; gap:26px; width:100%; max-width:900px; }
  .bin { flex:1; padding:30px 26px; text-align:left; }
  .bin h4 { font:800 38px Inter; margin-bottom:20px; }
  .bin.ha { border:4px solid var(--bad); }
  .bin.ha h4 { color:var(--bad); }
  .amp { display:flex; gap:12px; flex-wrap:wrap; }
  .amp i { width:56px; height:96px; border-radius:14px; background:var(--card2); border:2px solid var(--line); display:block; }
  .bin.ha .amp i { border-color:var(--bad); background:color-mix(in srgb, var(--bad) 22%, var(--card2)); }
  .tag { margin-top:20px; display:inline-block; padding:8px 16px; border-radius:10px; background:var(--bad); color:#fff; font:900 26px Inter; letter-spacing:.06em; }
  .xx { font:900 120px/1 Inter; color:var(--bad); margin-top:30px; }
  .dc { display:flex; gap:26px; width:100%; max-width:900px; }
  .nurse { flex:1; padding:30px 26px; }
  .nurse .who2 { font:700 30px Inter; color:var(--mute); }
  .nurse .calc { font:900 72px Inter; color:var(--acc2); margin-top:14px; }
  .nurse .nt { font:600 30px Inter; color:var(--gray); margin-top:10px; }
  .match { margin-top:34px; padding:18px 34px; border-radius:20px; background:var(--ok); color:var(--bg); font:900 46px Inter; }
  .sign { margin-top:26px; font:700 38px Inter; color:var(--mute); position:relative; display:inline-block; }
  .sign .strike { position:absolute; left:-10px; right:-10px; top:50%; height:6px; background:var(--bad); border-radius:3px; transform-origin:left center; }
  .pump { width:820px; padding:36px 40px; text-align:left; }
  .pump .scr { background:#0A1830; border:2px solid var(--acc2); border-radius:20px; padding:22px 28px; font:800 34px Inter; color:var(--acc2); display:flex; justify-content:space-between; }
  .chk { display:flex; align-items:center; gap:22px; font:800 44px Inter; margin-top:26px; }
  .chk .bx { width:62px; height:62px; border-radius:16px; border:3px solid var(--line); background:var(--card2); color:var(--bg); font:900 40px/58px Inter; text-align:center; flex:none; }
  .sop { margin-top:30px; font:700 34px Inter; color:var(--acc); }
  .chat { width:820px; display:flex; flex-direction:column; gap:26px; margin-top:20px; }
  .bub { max-width:660px; padding:28px 36px; border-radius:34px; font:700 44px/1.2 Inter; text-align:left; }
  .bub.l { align-self:flex-start; background:var(--card2); border-bottom-left-radius:8px; }
  .bub.r { align-self:flex-end; background:var(--acc2); color:var(--bg); border-bottom-right-radius:8px; }
  .who { font:700 28px Inter; color:var(--mute); margin-bottom:8px; }
  .bub.r .who { color:var(--bg); opacity:.7; }
  .stop { padding:20px 44px; border-radius:24px; background:var(--bad); color:#fff; font:900 64px Inter; letter-spacing:.04em; }
  .ctarow { display:flex; gap:30px; margin-top:50px; }
  .pillx { padding:26px 40px; border-radius:24px; font:800 44px Inter; }
  .pillx.a { background:var(--acc); color:var(--bg); } .pillx.b { background:var(--card2); border:2px solid var(--acc2); color:var(--acc2); }
  .bigbrand { font:900 96px/1 Inter; letter-spacing:-.02em; }
""")

v.overlay('<div class="brandhdr" id="hdr"><div class="sq">N</div><span>NAIK KELAS HQ</span></div>')
v.js('tl.fromTo("#hdr", {opacity:0, y:-24}, {opacity:1, y:0, duration:.6, ease:E}, 0);')
s7 = S["s7"][0]
v.js(f'tl.to("#hdr", {{opacity:0, duration:.3}}, {s7});')

# S1 hook
v.scene("s1", '<div class="stage"><div class="vial" id="vl"><div class="cap"></div><div class="bd"><div class="liq"></div>'
              '<div class="lb">HIGH ALERT</div></div><div class="warn" id="wn">!</div></div>'
              '<div class="h" id="t1" style="font-size:100px;margin-top:60px">Salah hitung<br><span class="acc">bisa fatal.</span></div></div>')
v.js('tl.from("#vl", {opacity:0, y:60, rotate:-6, duration:.5, ease:E}, 0.05);')
v.js(f'tl.from("#wn", {{opacity:0, scale:0, duration:.4, ease:B}}, {at("satu")});')
v.js(f'tl.from("#t1", {{opacity:0, y:40, duration:.4, ease:E}}, {at("salah")});')
v.js(f'tl.to("#wn", {{scale:1.15, repeat:3, yoyo:true, duration:.2}}, {at("fatal.")});')

# S2 tiga hal
v.scene("s2", '<div class="stage"><div class="big3" id="b3">3</div>'
              '<div class="h" id="t2" style="font-size:92px">kebiasaan <span class="acc">wajib</span></div></div>')
v.js(f'tl.from("#b3", {{opacity:0, scale:.4, duration:.5, ease:B}}, {at("tiga")});')
v.js(f'tl.from("#t2", {{opacity:0, y:40, duration:.4, ease:E}}, {at("hal")});')

# S3 simpan terpisah
amps = "".join("<i></i>" for _ in range(6))
v.scene("s3", '<div class="stage"><div class="num" id="n3">KEBIASAAN #1</div>'
              '<div class="ttl" id="h3">Simpan terpisah,<br>label khusus</div>'
              f'<div class="shelf"><div class="card bin" id="bn1"><h4>Obat biasa</h4><div class="amp">{amps}</div></div>'
              f'<div class="card bin ha" id="bn2"><h4>High alert</h4><div class="amp">{amps}</div><div class="tag" id="tg3">LABEL KHUSUS</div></div></div>'
              '</div>')
v.js(f'tl.from("#n3", {{opacity:0, y:-20, duration:.3}}, {S["s3"][0]});')
v.js(f'tl.from("#h3", {{opacity:0, y:30, duration:.4, ease:E}}, {at("simpan")});')
v.js(f'tl.from("#bn1", {{opacity:0, x:-80, duration:.4, ease:E}}, {at("terpisah")});')
v.js(f'tl.from("#bn2", {{opacity:0, x:80, duration:.4, ease:E}}, {at("terpisah") + .2});')
v.js(f'tl.from("#tg3", {{opacity:0, scale:1.8, duration:.3, ease:"power4.in"}}, {at("label")});')
v.js(f'tl.to("#bn2", {{x:20, duration:.08, repeat:3, yoyo:true}}, {at("jangan")});')

# S4 double check
v.scene("s4", '<div class="stage"><div class="num" id="n4">KEBIASAAN #2</div>'
              '<div class="ttl" id="h4">Cek ulang mandiri</div>'
              '<div class="dc"><div class="card nurse" id="nr1"><div class="who2">Perawat 1</div><div class="calc">dosis A</div><div class="nt">hitung sendiri</div></div>'
              '<div class="card nurse" id="nr2"><div class="who2">Rekan</div><div class="calc">dosis A</div><div class="nt">hitung sendiri</div></div></div>'
              '<div class="match" id="mt4">✓ COCOK</div>'
              '<div class="sign" id="sg4">ikut tanda tangan saja<div class="strike" id="sk4"></div></div></div>')
v.js(f'tl.from("#n4", {{opacity:0, y:-20, duration:.3}}, {S["s4"][0]});')
v.js(f'tl.from("#h4", {{opacity:0, y:30, duration:.4, ease:E}}, {at("minta")});')
v.js(f'tl.from("#nr1", {{opacity:0, y:50, duration:.4, ease:E}}, {at("Dia")});')
v.js(f'tl.from("#nr2", {{opacity:0, y:50, duration:.4, ease:E}}, {at("sendiri")});')
v.js(f'tl.from("#mt4", {{opacity:0, scale:.5, duration:.35, ease:B}}, {at("dicocokkan,")});')
v.js(f'tl.from("#sg4", {{opacity:0, y:20, duration:.3, ease:E}}, {at("bukan")});')
v.js(f'tl.from("#sk4", {{scaleX:0, duration:.35, ease:E}}, {at("tanda")});')

# S5 pompa infus
chks = [("pengenceran,", "Pengenceran"), ("jalur,", "Jalur infus"), ("kecepatan", "Kecepatan pompa")]
rows = "".join(f'<div class="chk"><div class="bx" id="bx{i}">✓</div><span>{t}</span></div>' for i, (_, t) in enumerate(chks))
v.scene("s5", '<div class="stage"><div class="num" id="n5">KEBIASAAN #3</div>'
              '<div class="ttl" id="h5">Cek lagi sebelum<br>infus jalan</div>'
              f'<div class="card pump" id="pm5"><div class="scr"><span>POMPA INFUS</span><span>SIAP?</span></div>{rows}</div>'
              '<div class="sop" id="sp5">Sesuai SPO RS</div></div>')
v.js(f'tl.from("#n5", {{opacity:0, y:-20, duration:.3}}, {S["s5"][0]});')
v.js(f'tl.from("#h5", {{opacity:0, y:30, duration:.4, ease:E}}, {at("sebelum")});')
v.js(f'tl.from("#pm5", {{opacity:0, y:60, duration:.45, ease:E}}, {at("jalan,")});')
for i, (wd, _) in enumerate(chks):
    v.js(f'tl.to("#bx{i}", {{backgroundColor:"#3DD68C", borderColor:"#3DD68C", duration:.2}}, {at(wd)});')
v.js(f'tl.from("#sp5", {{opacity:0, y:20, duration:.3, ease:E}}, {at("sesuai")});')

# S6 ragu -> tanya apoteker
v.scene("s6", '<div class="stage"><div class="h" id="t6" style="font-size:96px">Ragu <span class="acc">sedikit?</span></div>'
              '<div class="stop" id="st6" style="margin-top:44px">BERHENTI DULU</div>'
              '<div class="chat"><div class="bub l" id="m61"><div class="who">Perawat</div>Boleh cek pengenceran ini?</div>'
              '<div class="bub r" id="m62"><div class="who">Apoteker</div>Boleh, kita hitung bareng.</div></div></div>')
v.js(f'tl.from("#t6", {{opacity:0, y:40, duration:.4, ease:E}}, {S["s6"][0]});')
v.js(f'tl.from("#st6", {{opacity:0, scale:1.8, duration:.3, ease:"power4.in"}}, {at("Berhenti")});')
v.js(f'tl.from("#m61", {{opacity:0, x:-60, duration:.35, ease:E}}, {at("lalu")});')
v.js(f'tl.from("#m62", {{opacity:0, x:60, duration:.35, ease:E}}, {at("apoteker.")});')

# S7 CTA
v.scene("s7", '<div class="stage"><div class="lbl" id="l7">Naik Kelas HQ</div>'
              '<div class="bigbrand" id="t7" style="margin-top:24px">Teliti dulu,<br><span class="acc">pasien aman.</span></div>'
              '<div class="ctarow"><div class="pillx a" id="pp1">Simpan</div><div class="pillx b" id="pp2">Follow</div></div></div>')
v.js(f'tl.from("#l7", {{opacity:0, duration:.3}}, {s7});')
v.js(f'tl.from("#t7", {{opacity:0, y:40, duration:.45, ease:E}}, {s7 + .1});')
v.js(f'tl.from("#pp1", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("Simpan", 2)});')
v.js(f'tl.from("#pp2", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("follow")});')

v.captions()
v.build()

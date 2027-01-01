"""Konten edukasi: 3 kebiasaan biar alarm monitor nggak diabaikan (kelelahan alarm) — Naik Kelas HQ."""
import sys
sys.path.insert(0, ".")
from kit import Video

words, voice, out = sys.argv[1:4]
fmt = sys.argv[4] if len(sys.argv) > 4 else "portrait"
brand = sys.argv[5] if len(sys.argv) > 5 else "nkhq"
v = Video(words, voice, out, fmt=fmt, brand=brand)
at = v.at

S = v.scenes([("s1", 0), ("s2", "Hati-hati,"), ("s3", "Tiga"), ("s4", "Pertama,"), ("s5", "Kedua,"),
              ("s6", "Ketiga,"), ("s7", ("alarm", 7)), ("s8", "Simpan")])

v.css("""
  :root { --bad:#FF6464; }
  .brandhdr { position:absolute; top:120px; left:0; right:0; display:flex; justify-content:center; align-items:center; gap:16px; z-index:5; }
  .brandhdr .sq { width:46px; height:46px; border-radius:12px; background:var(--acc); color:var(--bg); font:900 26px/46px Inter; text-align:center; }
  .brandhdr span { font:800 36px Inter; letter-spacing:.12em; color:var(--ink); }
  .mon { width:820px; height:470px; border-radius:36px; background:#050B16; border:10px solid #22324F; position:relative; overflow:hidden; text-align:left; }
  .mon svg { position:absolute; left:0; top:80px; }
  .mon .vit { position:absolute; right:34px; top:30px; text-align:right; }
  .mon .vit b { display:block; font:900 92px/1 Inter; color:var(--ok); }
  .mon .vit small { font:700 26px Inter; color:var(--mute); letter-spacing:.1em; }
  .mon .lb { position:absolute; left:34px; top:28px; font:800 30px Inter; color:var(--mute); letter-spacing:.12em; }
  .alm { position:absolute; left:34px; bottom:30px; padding:14px 30px; border-radius:16px; background:var(--bad); color:#fff; font:900 40px Inter; letter-spacing:.1em; }
  .hk { font:900 100px/1.0 Inter; letter-spacing:-.035em; margin-top:60px; }
  .stack { position:relative; width:760px; height:430px; }
  .nt { position:absolute; left:0; right:0; height:120px; border-radius:26px; background:var(--card); border:2px solid var(--line);
        display:flex; align-items:center; gap:24px; padding:0 34px; font:800 40px Inter; color:var(--gray); }
  .nt i { font-style:normal; width:60px; height:60px; border-radius:50%; background:var(--bad); color:#fff; font:900 36px/60px Inter; text-align:center; flex:none; }
  .kl { font:900 110px/0.98 Inter; letter-spacing:-.035em; margin-top:40px; }
  .big3 { font:900 420px/0.9 Inter; color:var(--acc); letter-spacing:-.05em; }
  .num { display:inline-block; padding:12px 30px; border-radius:18px; background:var(--acc); color:var(--bg); font:900 40px Inter; letter-spacing:.06em; }
  .ttl { font:900 74px/1.05 Inter; letter-spacing:-.03em; margin:30px 0 44px; }
  .flow { display:flex; flex-direction:column; gap:22px; width:820px; }
  .stp { display:flex; align-items:center; gap:28px; padding:28px 36px; border-radius:28px; background:var(--card); border:2px solid var(--line); text-align:left; font:800 46px Inter; }
  .stp b { width:74px; height:74px; border-radius:20px; background:var(--acc2); color:var(--bg); font:900 42px/74px Inter; text-align:center; flex:none; }
  .stp.no { border-color:var(--bad); color:var(--gray); }
  .stp.no b { background:var(--bad); color:#fff; }
  .set { width:820px; padding:40px 44px; text-align:left; }
  .set h4 { font:800 44px Inter; margin-bottom:30px; display:flex; justify-content:space-between; }
  .set h4 span { color:var(--acc2); font:700 32px Inter; }
  .sopt { display:flex; align-items:center; gap:24px; padding:24px 0; border-top:2px solid var(--line); font:700 42px Inter; }
  .sopt .bx { width:58px; height:58px; border-radius:14px; border:4px solid var(--mute); font:900 38px/50px Inter; text-align:center; flex:none; }
  .sopt.off { color:var(--mute); }
  .sopt.off .txt { text-decoration:line-through; text-decoration-color:var(--bad); text-decoration-thickness:5px; }
  .bar { height:26px; border-radius:13px; background:var(--card2); margin-top:30px; position:relative; }
  .bar .fill { position:absolute; left:20%; right:20%; top:0; bottom:0; border-radius:13px; background:var(--acc2); }
  .sens { display:flex; flex-direction:column; gap:22px; width:820px; }
  .sn { display:flex; align-items:center; gap:26px; padding:28px 34px; border-radius:28px; background:var(--card); border:2px solid var(--line); font:800 44px Inter; text-align:left; }
  .sn .ck { width:64px; height:64px; border-radius:50%; background:var(--ok); color:var(--bg); font:900 40px/64px Inter; text-align:center; flex:none; }
  .meter { width:820px; margin-top:40px; text-align:left; }
  .meter small { font:700 34px Inter; color:var(--mute); }
  .mtr { height:44px; border-radius:22px; background:var(--card2); margin-top:16px; position:relative; overflow:hidden; }
  .mtr .mf { position:absolute; left:0; top:0; bottom:0; width:90%; background:var(--bad); border-radius:22px; }
  .dots7 { display:flex; gap:26px; margin-bottom:50px; }
  .dt { width:90px; height:90px; border-radius:50%; background:var(--card2); border:3px solid var(--line); }
  .dt.on { background:var(--bad); border-color:var(--bad); }
  .st7 { font:900 104px/1.0 Inter; letter-spacing:-.035em; }
  .cta { display:flex; gap:30px; margin-top:50px; }
  .pill { padding:26px 44px; border-radius:24px; font:800 46px Inter; }
  .pill.a { background:var(--acc); color:var(--bg); } .pill.b { background:var(--card2); border:2px solid var(--acc2); color:var(--acc2); }
  .bigbrand { font:900 96px/1 Inter; letter-spacing:-.02em; }
""")

v.overlay('<div class="brandhdr" id="hdr"><div class="sq">N</div><span>NAIK KELAS HQ</span></div>')
v.js('tl.fromTo("#hdr", {opacity:0, y:-24}, {opacity:1, y:0, duration:.6, ease:E}, 0);')
s8 = S["s8"][0]
v.js(f'tl.to("#hdr", {{opacity:0, duration:.3}}, {s8});')

# S1 — monitor berbunyi
ecg = ("M0 160 L120 160 L150 160 L170 100 L190 230 L210 60 L230 190 L250 160 L380 160 L410 160 L430 100 L450 230 L470 60 "
       "L490 190 L510 160 L640 160 L670 160 L690 100 L710 230 L730 60 L750 190 L770 160 L800 160")
v.scene("s1", '<div class="stage"><div class="mon" id="mn1"><div class="lb">MONITOR PASIEN</div>'
              '<div class="vit"><b id="hr1">88</b><small>NADI</small></div>'
              f'<svg width="800" height="300" viewBox="0 0 800 300"><path id="ecg1" d="{ecg}" fill="none" stroke="#3DD68C" stroke-width="7" stroke-linejoin="round"/></svg>'
              '<div class="alm" id="al1">ALARM</div></div>'
              '<div class="hk" id="hk1">Bunyi lagi,<br><span class="acc">diabaikan lagi?</span></div></div>')
v.js('tl.from("#mn1", {opacity:0, y:60, duration:.5, ease:E}, 0.05);')
v.js('tl.fromTo("#ecg1", {strokeDasharray:1600, strokeDashoffset:1600}, {strokeDashoffset:0, duration:2.2, ease:"none"}, 0.2);')
v.js(f'tl.from("#al1", {{opacity:0, scale:.5, duration:.3, ease:B}}, {at("bunyi")});')
for k in range(6):
    t = round(at("bunyi") + 0.4 + k * 0.55, 3)
    v.js(f'tl.to("#al1", {{opacity:.25, duration:.2, yoyo:true, repeat:1}}, {t});')
v.js(f'tl.from("#hk1", {{opacity:0, y:40, duration:.45, ease:E}}, {at("mulai")});')

# S2 — kelelahan alarm
notes = "".join(f'<div class="nt" id="nt{i}" style="top:{i*100}px;z-index:{10-i}"><i>!</i>Alarm berbunyi</div>' for i in range(4))
v.scene("s2", f'<div class="stage"><div class="lbl" id="l2">Hati-hati</div><div class="stack" id="stk2" style="margin-top:40px">{notes}</div>'
              '<div class="kl" id="kl2">Kelelahan<br><span class="acc">alarm</span></div></div>')
v.js(f'tl.from("#l2", {{opacity:0, y:20, duration:.3}}, {S["s2"][0]});')
for i in range(4):
    v.js(f'tl.from("#nt{i}", {{opacity:0, y:-40, duration:.3, ease:E}}, {round(S["s2"][0] + .15 + i*.22, 3)});')
    v.js(f'tl.to("#nt{i}", {{opacity:.25, duration:.3}}, {round(at("namanya") + i*.12, 3)});')
v.js(f'tl.from("#kl2", {{opacity:0, scale:.85, duration:.45, ease:B}}, {at("kelelahan")});')

# S3 — 3 kebiasaan
v.scene("s3", '<div class="stage"><div class="big3" id="b3">3</div>'
              '<div class="h" id="t3" style="font-size:92px">kebiasaan biar alarm<br><span class="acc">berarti lagi</span></div></div>')
v.js(f'tl.from("#b3", {{opacity:0, scale:.4, duration:.5, ease:B}}, {at("tiga")});')
v.js(f'tl.from("#t3", {{opacity:0, y:40, duration:.4, ease:E}}, {at("kebiasaan")});')

# S4 — lihat pasien dulu
v.scene("s4", '<div class="stage"><div class="num" id="n4">KEBIASAAN #1</div>'
              '<div class="ttl" id="h4">Lihat pasiennya dulu,<br>baru matikan</div>'
              '<div class="flow"><div class="stp" id="fa"><b>1</b>Datangi &amp; lihat pasien</div>'
              '<div class="stp" id="fb"><b>2</b>Baru matikan alarm</div>'
              '<div class="stp no" id="fc"><b>✕</b>Cuma lihat layar</div></div></div>')
v.js(f'tl.from("#n4", {{opacity:0, y:-20, duration:.3}}, {S["s4"][0]});')
v.js(f'tl.from("#h4", {{opacity:0, y:30, duration:.4, ease:E}}, {at("setiap")});')
v.js(f'tl.from("#fa", {{opacity:0, x:-100, duration:.4, ease:E}}, {at("dilihat")});')
v.js(f'tl.from("#fb", {{opacity:0, x:-100, duration:.4, ease:E}}, {at("dimatikan.")});')
v.js(f'tl.from("#fc", {{opacity:0, x:100, duration:.4, ease:E}}, {at("bukan")});')
v.js(f'tl.to("#fa", {{borderColor:"#3DD68C", duration:.3}}, {at("pasiennya,")});')

# S5 — batas alarm sesuai pasien
v.scene("s5", '<div class="stage"><div class="num" id="n5">KEBIASAAN #2</div>'
              '<div class="ttl" id="h5">Atur batas alarm<br>sesuai pasien</div>'
              '<div class="card set" id="set5"><h4>Pengaturan alarm <span>bed 4</span></h4>'
              '<div class="sopt" id="o1"><div class="bx" id="bx1">✓</div><div class="txt">Sesuai kondisi pasien</div></div>'
              '<div class="sopt" id="o2"><div class="bx" id="bx2">✓</div><div class="txt">Sesuai instruksi dokter</div></div>'
              '<div class="sopt off" id="o3"><div class="bx" style="border-color:var(--bad);color:var(--bad)">✕</div><div class="txt">Setelan bawaan</div></div>'
              '<div class="bar"><div class="fill" id="fl5"></div></div></div></div>')
v.js(f'tl.from("#n5", {{opacity:0, y:-20, duration:.3}}, {S["s5"][0]});')
v.js(f'tl.from("#h5", {{opacity:0, y:30, duration:.4, ease:E}}, {at("atur")});')
v.js(f'tl.from("#set5", {{opacity:0, y:60, duration:.45, ease:E}}, {at("batas")});')
v.js(f'tl.from("#o1", {{opacity:0, x:40, duration:.3, ease:E}}, {at("kondisi")});')
v.js(f'tl.to("#bx1", {{backgroundColor:"#3DD68C", borderColor:"#3DD68C", color:"#071226", duration:.2}}, {at("pasien")});')
v.js(f'tl.from("#o2", {{opacity:0, x:40, duration:.3, ease:E}}, {at("instruksi")});')
v.js(f'tl.to("#bx2", {{backgroundColor:"#3DD68C", borderColor:"#3DD68C", color:"#071226", duration:.2}}, {at("dokter,")});')
v.js(f'tl.to("#fl5", {{left:"34%", right:"30%", duration:.8, ease:"power2.inOut"}}, {at("sesuai")});')
v.js(f'tl.from("#o3", {{opacity:0, x:40, duration:.3, ease:E}}, {at("setelan")});')

# S6 — rawat sensor
v.scene("s6", '<div class="stage"><div class="num" id="n6">KEBIASAAN #3</div>'
              '<div class="ttl" id="h6">Rawat sensornya</div>'
              '<div class="sens"><div class="sn" id="sn1"><div class="ck">✓</div>Elektroda lepas? Ganti</div>'
              '<div class="sn" id="sn2"><div class="ck">✓</div>Klip saturasi terpasang benar</div></div>'
              '<div class="meter" id="mt6"><small>Alarm palsu</small><div class="mtr"><div class="mf" id="mf6"></div></div></div></div>')
v.js(f'tl.from("#n6", {{opacity:0, y:-20, duration:.3}}, {S["s6"][0]});')
v.js(f'tl.from("#h6", {{opacity:0, y:30, duration:.4, ease:E}}, {at("rawat")});')
v.js(f'tl.from("#sn1", {{opacity:0, x:-100, duration:.4, ease:E}}, {at("ganti")});')
v.js(f'tl.from("#sn2", {{opacity:0, x:-100, duration:.4, ease:E}}, {at("pasang")});')
v.js(f'tl.from("#mt6", {{opacity:0, y:30, duration:.35, ease:E}}, {at("supaya")});')
v.js(f'tl.to("#mf6", {{width:"22%", backgroundColor:"#3DD68C", duration:.9, ease:"power2.out"}}, {at("berkurang.")});')

# S7 — sedikit tapi benar
dots = "".join(f'<div class="dt on" id="dt{i}"></div>' for i in range(6))
v.scene("s7", f'<div class="stage"><div class="dots7">{dots}</div>'
              '<div class="st7" id="t7">Sedikit,<br>tapi <span class="acc">benar.</span></div>'
              '<div class="sub" id="s7b">Lebih mudah dipercaya.</div></div>')
s7 = S["s7"][0]
for i in range(6):
    v.js(f'tl.from("#dt{i}", {{opacity:0, scale:.3, duration:.2, ease:B}}, {round(s7 + i*.06, 3)});')
for i in (0, 2, 3, 5):
    v.js(f'tl.to("#dt{i}", {{backgroundColor:"#132544", borderColor:"#1A2A47", duration:.25}}, {round(at("sedikit") + i*.05, 3)});')
v.js(f'tl.from("#t7", {{opacity:0, y:40, duration:.4, ease:E}}, {at("sedikit")});')
v.js(f'tl.from("#s7b", {{opacity:0, y:20, duration:.35, ease:E}}, {at("lebih")});')

# S8 — CTA
v.scene("s8", '<div class="stage"><div class="lbl" id="l8">Naik Kelas HQ</div>'
              '<div class="bigbrand" id="t8" style="margin-top:24px">Alarm didengar,<br><span class="acc">pasien aman.</span></div>'
              '<div class="cta"><div class="pill a" id="pp1">Simpan</div><div class="pill b" id="pp2">Bagikan</div></div></div>')
v.js(f'tl.from("#l8", {{opacity:0, duration:.3}}, {s8});')
v.js(f'tl.from("#t8", {{opacity:0, y:40, duration:.45, ease:E}}, {s8 + .1});')
v.js(f'tl.from("#pp1", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("simpan")});')
v.js(f'tl.from("#pp2", {{opacity:0, scale:.6, duration:.35, ease:B}}, {at("bagikan")});')

v.captions()
v.build()

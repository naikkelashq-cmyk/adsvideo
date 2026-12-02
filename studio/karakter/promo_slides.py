"""promo_slides.py — "carousel promo" yang tayang sebagai slideshow Reels (agar bisa pakai lagu viral IG).

Pakai:  python3 promo_slides.py spec.json out_dir
Hasil:  out_dir/slide-01..05.jpg (1080x1350, gaya carousel) + out_dir/final.mp4 (1080x1920, h264+aac senyap, faststart)
        + out_dir/cover.jpg (thumbnail)

spec = {
  "brand": "pemda" | "nkhq",
  "image": "/path/mockup.webp",              # gambar produk dari Daekan (unduh dulu)
  "hook":  {"kicker": "BENDAHARA SKPD", "title": "Takut kena <b>TGR</b> gara-gara SPJ?", "sub": "1 kalimat"},
  "pain":  {"title": "Yang sering bikin pusing", "items": ["...", "...", "..."]},          # 3 poin
  "product": {"name": "Bendahara Aman dari TGR", "tagline": "1 kalimat manfaat"},
  "isi":   {"title": "Isi paketnya", "items": ["...", "...", "...", "..."]},             # 3–5 poin, dari data produk
  "cta":   {"title": "Ambil sebelum tutup buku", "price": "149.000", "normal_price": "499.000", "note": "Link di bio"}
}
"""
import asyncio, glob, json, os, subprocess, sys, base64, io
from PIL import Image
from playwright.async_api import async_playwright

BR = {
    "pemda": dict(name="PEMDA NAIK KELAS", m="P", handle="@pemdanaikkelas", dark="#0B1B3A", dark2="#122650", acc="#E3B341", acc2="#9CC3FF", bad="#FF7A7A", ok="#5FD6A0"),
    "nkhq": dict(name="NAIK KELAS HQ", m="N", handle="@naik_kelas_id", dark="#071226", dark2="#0D1C36", acc="#F2B632", acc2="#3CC7B8", bad="#FF6B6B", ok="#3DD68C"),
}

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden}
.s{position:relative;width:1080px;height:1350px;background:$DARK;color:#F5F2E8;font-family:Inter,sans-serif;padding:96px 84px;display:flex;flex-direction:column;overflow:hidden}
.dots{position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.08) 2px,transparent 2px);background-size:54px 54px}
.glow{position:absolute;width:1200px;height:1200px;left:-300px;top:150px;border-radius:50%;background:radial-gradient(circle,rgba(227,179,65,.18),transparent 62%)}
.top{position:relative;display:flex;justify-content:space-between;align-items:center}
.brand{display:flex;align-items:center;gap:14px;font:800 28px Inter;letter-spacing:.12em}
.brand i{font-style:normal;width:44px;height:44px;border-radius:11px;background:$ACC;color:$DARK;font:900 25px/44px Inter;text-align:center;letter-spacing:0}
.pg{font:700 28px Inter;color:#8C97AE}
.body{position:relative;flex:1;display:flex;flex-direction:column;justify-content:center}
.kick{font:800 32px Inter;letter-spacing:.14em;color:$ACC2;text-transform:uppercase}
.h1{font:900 104px/1.0 "Inter Display",Inter;letter-spacing:-.035em;margin-top:26px}
.h1 b,.h2 b{color:$ACC}
.sub{font:600 40px/1.35 Inter;color:#D2D6E0;margin-top:34px}
.h2{font:900 76px/1.04 "Inter Display",Inter;letter-spacing:-.03em;margin-bottom:44px}
.it{display:flex;gap:24px;align-items:flex-start;background:$DARK2;border:2px solid rgba(255,255,255,.08);border-radius:26px;padding:28px 32px;font:700 40px/1.3 Inter;margin-bottom:22px}
.it b{flex:none;width:56px;height:56px;border-radius:14px;font:900 32px/56px Inter;text-align:center}
.it.bad b{background:rgba(255,122,122,.15);color:$BAD}
.it.good b{background:rgba(95,214,160,.18);color:$OK}
.mk{width:720px;height:720px;margin:0 auto;border-radius:36px;background:#fff;overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.45)}
.mk img{width:720px;height:720px;object-fit:contain}
.pn{font:900 62px/1.05 "Inter Display",Inter;text-align:center;margin-top:44px;letter-spacing:-.02em}
.tg{font:600 38px/1.3 Inter;color:#D2D6E0;text-align:center;margin-top:18px}
.price{display:flex;align-items:flex-end;gap:26px;margin-top:40px}
.price s{font:700 46px Inter;color:#8C97AE}
.price b{font:900 120px/0.9 "Inter Display",Inter;color:$ACC;letter-spacing:-.03em}
.btn{margin-top:50px;display:inline-block;align-self:flex-start;background:$ACC;color:$DARK;font:900 48px Inter;padding:28px 44px;border-radius:26px}
.note{font:700 36px Inter;color:$ACC2;margin-top:26px}
.mini{position:absolute;right:84px;bottom:110px;width:300px;height:300px;border-radius:26px;background:#fff;overflow:hidden;transform:rotate(6deg);box-shadow:0 20px 40px rgba(0,0,0,.4)}
.mini img{width:300px;height:300px;object-fit:contain}
"""


def page(b, body, n, total=5):
    return (f'<div class="s"><div class="dots"></div><div class="glow"></div>'
            f'<div class="top"><div class="brand"><i>{b["m"]}</i>{b["name"]}</div><div class="pg">{n}/{total}</div></div>'
            f'<div class="body">{body}</div></div>')


def slides(spec, b, img):
    h, p, pr, isi, c = spec["hook"], spec["pain"], spec["product"], spec["isi"], spec["cta"]
    out = []
    out.append(f'<div class="kick">{h.get("kicker","")}</div><div class="h1">{h["title"]}</div><div class="sub">{h.get("sub","")}</div>')
    out.append(f'<div class="h2">{p["title"]}</div>' + "".join(f'<div class="it bad"><b>✕</b><span>{x}</span></div>' for x in p["items"][:3]))
    out.append(f'<div class="mk"><img src="{img}"></div><div class="pn">{pr["name"]}</div><div class="tg">{pr.get("tagline","")}</div>')
    out.append(f'<div class="h2">{isi.get("title","Isi paketnya")}</div>' + "".join(f'<div class="it good"><b>✓</b><span>{x}</span></div>' for x in isi["items"][:5]))
    pc = ""
    if c.get("price"):
        pc = f'<div class="price">{"<s>Rp"+c["normal_price"]+"</s>" if c.get("normal_price") else ""}<b>Rp{c["price"]}</b></div>'
    out.append(f'<div class="h2">{c["title"]}</div>{pc}<div class="btn">{c.get("button","Order sekarang")}</div>'
               f'<div class="note">{c.get("note","Link di bio")}</div><div class="mini"><img src="{img}"></div>')
    return out


async def render(htmls, out):
    exe = glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0]
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=exe)
        pg = await br.new_page(viewport={"width": 1080, "height": 1350})
        for i, h in enumerate(htmls):
            await pg.set_content(h); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f"{out}/slide-{i+1:02d}.png")
        await br.close()


def video(out, n):
    dur = [3.2, 4.0, 3.6, 4.4, 4.0][:n]
    inputs, f, last = [], [], None
    for i in range(n):
        inputs += ["-loop", "1", "-t", str(dur[i]), "-i", f"{out}/slide-{i+1:02d}.png"]
        f.append(f"[{i}:v]split[a{i}][b{i}];[a{i}]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.08[bg{i}];"
                 f"[b{i}]scale=1000:-2,zoompan=z='min(zoom+0.0007,1.05)':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1000x1250:fps=30[fg{i}];"
                 f"[bg{i}][fg{i}]overlay=(W-w)/2:(H-h)/2,fps=30,format=yuv420p[v{i}]")
    off, cur = 0.0, "v0"
    for i in range(1, n):
        off += dur[i - 1] - 0.4
        nxt = f"x{i}"
        f.append(f"[{cur}][v{i}]xfade=transition=slideleft:duration=0.4:offset={off:.2f}[{nxt}]")
        cur = nxt
    cmd = (["ffmpeg", "-loglevel", "error", "-y"] + inputs + ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
           "-filter_complex", ";".join(f), "-map", f"[{cur}]", "-map", f"{n}:a", "-shortest",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k",
           "-movflags", "+faststart", f"{out}/final.mp4"])
    subprocess.run(cmd, check=True)
    Image.open(f"{out}/slide-01.png").convert("RGB").save(f"{out}/cover.jpg", quality=90)
    for i in range(n):
        Image.open(f"{out}/slide-{i+1:02d}.png").convert("RGB").save(f"{out}/slide-{i+1:02d}.jpg", quality=90)


def main(spec_path, out):
    spec = json.load(open(spec_path))
    b = BR[spec.get("brand", "pemda")]
    os.makedirs(out, exist_ok=True)
    buf = io.BytesIO(); Image.open(spec["image"]).convert("RGB").save(buf, "JPEG", quality=90)
    img = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
    css = (CSS.replace("$DARK2", b["dark2"]).replace("$DARK", b["dark"]).replace("$ACC2", b["acc2"])
           .replace("$ACC", b["acc"]).replace("$BAD", b["bad"]).replace("$OK", b["ok"]))
    bodies = slides(spec, b, img)
    htmls = [f"<html><head><meta charset='utf-8'><style>{css}</style></head><body>{page(b, x, i+1, len(bodies))}</body></html>" for i, x in enumerate(bodies)]
    asyncio.run(render(htmls, out))
    video(out, len(bodies))
    print("ok", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

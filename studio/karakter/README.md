# Reels Karakter — motion graphic berkarakter (tanpa AI image, tanpa voice-over)

Reels 9:16 berisi karakter vektor animasi (per profesi) di latar tempat kerja yang sesuai.
Audio = lagu IG trending yang dipasang lewat Repliz, jadi video cukup punya track AAC senyap.

## File
- `art.py` — karakter (`PROFESI`) & latar (`BG`). Tambah profesi/latar baru di sini.
- `reels.py` — spec JSON → `proj/index.html` (HyperFrames + GSAP).

## Karakter (`"char"`)
Pemda: bendahara, bendahara_batik, pptk, ppk, pejabat_pengadaan, verifikator, kepala_dinas, pengurus_barang,
auditor, staf_perencanaan, asn_pria
Nakes: perawat, perawat_pria, kepala_ruangan, bidan, dokter, dokter_wanita, apoteker, kapus, perekam_medis,
petugas_ppi, direktur_rs, pasien

## Latar (`"bg"`)
Pemda: kantor_keuangan, ruang_rapat, gudang_aset, loket_pemda, kantor_dinas_luar
Nakes: bangsal_rs, nurse_station, farmasi, rekam_medis, puskesmas_luar, rs_luar

## Tipe scene
| type | isi | kapan dipakai |
|---|---|---|
| hook | kicker, title (`<b>` = merah), char, mood sad/happy, papers true/false | pembuka, selalu scene 1 |
| dialog | left/right {char,mood}, lines [{who:"left"/"right", text, mood?}] maks 3 baris | situasi nyata/percakapan kantor |
| point | num "01", title ≤28 karakter, text ≤90 karakter, char | daftar langkah/tips |
| compare | bad, good, bad_label, good_label, char (sedih→senang) | mitos-fakta, salah-benar, sebelum-sesudah |
| checklist | title, items (3–5, ≤34 karakter) | checklist sebelum X |
| doc | doc_title, rows (3–5), stamp ("LOLOS ✓"/"DIKEMBALIKAN"), good true/false, caption | hasil akhir/konsekuensi |
| cta | chars (1–3), title, sub, pills (opsional, mis. ["Link di bio","Follow @..."]) | penutup, selalu scene terakhir |
| product | image (path lokal mockup), name, price, normal_price, badge, bullets (≤3, ≤30 karakter), char | PROMO: scene ke-2 dari akhir |

Durasi otomatis dari jumlah kata (boleh `"dur"`). Target total 22–40 detik, 5–8 scene.
Jangan pakai emoji di teks (tidak ada font emoji di renderer); ✓ ✕ → aman.

## Langkah
```
cd ~/studio-video && npm i -s hyperframes@latest gsap@3.14.2   # sekali per sesi
export HYPERFRAMES_BROWSER_PATH=$(ls -d /opt/pw-browsers/chromium_headless_shell-*/chrome-*/*headless*shell | grep -v '\.' | head -1)
python3 studio/karakter/reels.py spec.json /tmp/proj
cd /tmp/proj && ~/studio-video/node_modules/.bin/hyperframes render -o renders/final.mp4      # ±1,5 menit
ffmpeg -i renders/final.mp4 -f lavfi -i anullsrc=r=44100:cl=stereo -shortest -map 0:v -map 1:a -c:v copy -c:a aac -b:a 128k -movflags +faststart final.mp4
```
QC: ambil frame tiap scene (ffmpeg -ss), gabung jadi contact sheet, Read. Cek teks terpotong/tumpang tindih.

## Catatan
- Lengan dianimasikan dengan `svgOrigin` (bukan transformOrigin) — sudah diurus reels.py.
- Video ke IG lewat Repliz WAJIB pakai URL jsDelivr dengan hash commit (raw GitHub ditolak IG, error 2207082).

## PROMO
### Reels karakter promo
Alur: hook (masalah profesi) → dialog/checklist/compare (rasa sakitnya) → **product** → cta (pills: "Link di bio").
Contoh: `contoh/promo_reels_pemda_tgr.json`.

### Carousel promo = slideshow Reels (supaya bisa pakai lagu viral IG)
`python3 studio/karakter/promo_slides.py spec.json out/` → out/slide-01..05.jpg, out/final.mp4 (1080x1920, h264+aac), out/cover.jpg (±18 dtk).
5 slide: hook → pain (3 poin) → produk (mockup) → isi paket (3–5 poin) → CTA harga.
Contoh: `contoh/promo_slides_nkhq_rekam_medis.json`.

### Aturan data produk
- Ambil dari Daekan: list_products → get_product (name, image, details.discount_price, details.normal_price). Harga format "149.000".
- Unduh mockup: `curl -s -o /tmp/produk.webp <image>` (cdn.daekan.app bisa diakses).
- Deskripsi produk di Daekan kosong → isi paket WAJIB dibaca dari teks mockup (Read gambar) dan/atau LP produk (daekans list_landing_pages search nama → get_landing_page_json). Jangan mengarang isi, angka, testimoni, atau klaim.
- Jangan ulang klaim menakutkan dari mockup (mis. "gaji dipotong 50%") di teks video kecuali sudah diverifikasi sumber resmi.

## VOICE-OVER (gaya mgchar, Sultan 2 Des: Reels karakter pakai VO)
1. Tiap scene diberi `"vo": "kalimat yang diucapkan"` (1–2 kalimat pendek, total 70–100 kata ≈ 30–40 dtk).
2. `python3 studio/karakter/reels.py --naskah spec.json > work/naskah.txt`
3. Suara: `set -a; . ~/studio-video/.env.gemini; set +a; python3 studio/tts_gemini.py work/naskah.txt work/voice.wav Achernar "perempuan muda Indonesia, suara halus, lembut dan hangat, enak didengar, tempo santai dan jelas. Singkatan dieja per huruf."`
4. Timing: `python3 studio/transcribe_words.py work/voice.wav work/naskah.txt work/words.json small` (export HF_HUB_DISABLE_XET=1)
5. Build: `python3 studio/karakter/reels.py spec.json /tmp/proj work` → durasi scene & subtitle per kalimat otomatis dari suara.
6. Posting: lagu IG tetap boleh, volume {music 15, video 100}.

# Runbook — Konten Harian Motion Graphic Naik Kelas HQ

Video edukasi/motivasi 9:16, ±30 detik, faceless, dark navy (brand `nkhq`), suara Gemini **Achernar**, caption karaoke.
Diposting ke Instagram @naik_kelas_id (Reels) + Threads @naikkelas_hq lewat Buffer (video 15:00 masih Buffer sampai Threads @naikkelas_hq tersambung di Repliz; carousel 10:00 sudah lewat Repliz).

## Environment (wajib di-export di setiap command)
```
export HF_HUB_DISABLE_XET=1   # xet CDN HuggingFace diblokir proxy
export HYPERFRAMES_BROWSER_PATH=$(ls -d /opt/pw-browsers/chromium_headless_shell-*/chrome-*/*headless*shell | grep -v '\.' | head -1)  # download Chrome diblokir
```
Cek path headless_shell dengan `ls /opt/pw-browsers/` kalau versinya berubah.

## Langkah
1. `bash studio/setup.sh` → ~/studio-video siap.
2. API key Gemini **tidak** disimpan di repo ini (repo publik). Ambil dari instruksi task, simpan: `umask 077 && printf 'GEMINI_API_KEY=%s\n' '<key>' > ~/studio-video/.env.gemini`
3. Tulis naskah 55–70 kata ke `work/naskah.txt` (hook ≤3 detik, 1 ide per kalimat, penutup "Simpan konten ini..."). Tanpa angka/regulasi/klaim karangan.
4. Suara: `set -a; . ./.env.gemini; set +a; python3 tts_gemini.py work/naskah.txt work/voice.wav Achernar "perempuan muda Indonesia, suara halus, lembut dan hangat, enak didengar, tempo santai dan jelas. Singkatan dieja per huruf."`
5. Timestamp: `python3 transcribe_words.py work/voice.wav work/naskah.txt work/words.json small` → harus "matched" = jumlah kata.
6. Komposisi: salin pola `contoh/tanda_akreditasi.py` → `work/<slug>.py` (6–8 scene, kartu UI/mockup, tiap elemen dikunci ke kata via `v.at()`), header teks "NAIK KELAS HQ".
   `HYPERFRAMES_SKIP_SKILLS=1 npx hyperframes init proj_<slug> --example blank --resolution portrait --skip-transcribe --non-interactive`
   `python3 work/<slug>.py work/words.json work/voice.wav proj_<slug> portrait nkhq`
7. Render: `cd proj_<slug> && npx hyperframes render -o renders/final.mp4` (±3 menit). QC: ambil 9 frame dengan ffmpeg, Read, cek teks terpotong/tumpang tindih/keluar layar. Perbaiki lalu render ulang.
8. Simpan ke repo: `konten/YYYY-MM-DD-<slug>.mp4` + thumbnail `.jpg`, tambah baris di `konten/LOG.md`, commit & push ke main. URL publik: `https://raw.githubusercontent.com/naikkelashq-cmyk/adsvideo/main/konten/<file>`
9. Buffer (org "My organization"): Instagram channel `6ad5cdc9778b240e2f55b00a` (reel, shouldShareToFeed true) + Threads channel `6ad5d2fa778b240e2f55ea40` (post, tanpa hashtag), mode customScheduled, dueAt hari ini 15:00:00+07:00.
   (Nanti pindah ke Repliz: dua jadwal `type "video"`, `scheduleAt` `08:00:00.000Z`, IG `additionalInfo.isShareToFeed: true`, `medias: [{type "video", url: <URL jsDelivr>, thumbnail: <URL raw .jpg>, customThumbnail: true}]` — lihat bagian **Posting lewat Repliz**.)

## Pelajaran
- Decoder PyAV faster-whisper error → transcribe_words.py sudah decode via ffmpeg.
- `render.sh draft` bisa gagal diam-diam; jalankan `npx hyperframes render` langsung kalau perlu lihat error.
- Elemen dekat tepi kanan (cap/stamp) sering keluar layar — beri `right:30px`, bukan nilai negatif.
- Path headless shell sekarang `chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell` (export di atas mencarinya otomatis).
- Class CSS bernama `.row` (dan `className` yang diganti via GSAP) bisa tidak berlaku saat render → teks jadi kecil. Pakai nama class unik atau style inline; untuk efek "terpilih" pakai `tl.to(color/borderColor/opacity)`.
- google-genai 3.x default ke API v1 → TTS 404 "model not found". `tts_gemini.py` sudah memakai `http_options={"api_version":"v1beta"}`.
- Caption Threads maks 500 karakter (`description` Repliz untuk Threads juga dibatasi 500) → pakai versi ringkas, bukan caption IG penuh tanpa hashtag.
- `pip install` di setup.sh bisa macet tanpa output (-q); kalau >3 menit, kill lalu jalankan ulang tanpa `-q`.
- Whisper dengan initial_prompt bisa menumpuk 10+ kata awal di satu timestamp (mis. semua @8.76) walau "matched" penuh → cek sebaran timestamp; transcribe_words.py kini selalu membandingkan hasil dengan/tanpa prompt.
- ID elemen bentrok dengan ID bawaan: `#w0..#wN` dipakai caption karaoke dan `#p1/#p2` sering dipakai pill CTA → elemen jadi kecil/hilang. Pakai prefiks unik per scene (mis. `#pp1`, `#sw1`).

---

# Carousel Harian (tayang 10:00 WIB)

Carousel IG 4:5 (1080x1350), **5 slide**: sampul + teaser, 3 slide poin (kartu "Yang sering terjadi" / "Lakukan ini"), penutup ajakan komentar + simpan/bagikan. (Album Repliz hanya menerima 2–5 gambar, jadi tidak bisa 7 slide lagi.)

1. Tulis spec JSON (pola: `studio/contoh/carousel_spo.json`; `cover.teaser: true`). Judul poin ≤ 32 karakter, teks kartu ≤ 95 karakter.
   Variasikan format lewat "bad_label"/"good_label" (mis. "✕ Mitos"/"✓ Fakta", "✕ Sebelum"/"✓ Sesudah", "⚠ Tanda bahaya"/"✓ Langkah aman"). Jumlah poin **tepat 3** (total 5 slide).
2. Render: `python3 studio/carousel.py spec.json out/` (Playwright + Chromium /opt/pw-browsers/chromium). Read tiap slide untuk QC: tidak ada teks terpotong/tumpang tindih/mepet header.
3. Simpan ke `konten/carousel/YYYY-MM-DD-<slug>-NN.jpg`, tambah baris di `konten/LOG_CAROUSEL.md`, commit & push, cek URL raw status 200.
4. Repliz — lihat bagian **Posting lewat Repliz** di bawah. Dua jadwal, `scheduleAt` hari ini `03:00:00.000Z` (= 10:00 WIB):
   - Instagram @naik_kelas_id: `type "album"`, `medias` = 5 image berurutan (url raw GitHub, `alt` singkat per slide), caption IG + hashtag.
   - Threads @naikkelas_hq: belum tersambung di Repliz → untuk sementara carousel TIDAK diposting ke Threads (Buffer tidak dipakai lagi). Begitu akunnya tersambung: `type "album"`, `medias` sama, caption ringkas tanpa hashtag (≤500 karakter).

---

# Posting lewat Repliz (pengganti Buffer)

Jadwal posting lewat Repliz dibuat dengan konektor MCP `repliz` (`repliz_create_schedule`). Tidak perlu API key atau env var di repo: akses Repliz lewat konektor yang tersambung di akun Claude Sultan (rutinitas harus menyertakan konektor `repliz`).

**Akun** — cari tiap run dengan `repliz_list_accounts` (`types ["instagram"]` / `["threads"]`, `status "connected"`), cocokkan `username`:
- Instagram: `naik_kelas_id`
- Threads: `naikkelas_hq`

Pakai `id` akun dari hasil itu sebagai `accountId`. Kalau salah satu akun tidak ada atau tidak connected: BERHENTI untuk akun itu dan laporkan "Akun <platform> @<username> belum tersambung di Repliz — sambungkan dulu". JANGAN posting ke akun Repliz lain (mis. @pemdanaikkelas atau akun Threads pribadi).

**Media** (pelajaran rutinitas Pemda, 30 Nov):
- Akun Repliz tidak punya add-on Storage (`repliz_init_file` → HTTP 402). Jangan pakai `repliz_init_file` / `repliz_upload_file` / `repliz_complete_file`; pakai URL publik dari repo ini.
- Gambar (slide carousel, thumbnail video): URL raw GitHub `https://raw.githubusercontent.com/naikkelashq-cmyk/adsvideo/main/konten/<file>` — berhasil.
- Video: raw GitHub DITOLAK Instagram (error 2207082). Wajib jsDelivr dengan hash commit lengkap: `https://cdn.jsdelivr.net/gh/naikkelashq-cmyk/adsvideo@<hash>/konten/<file>.mp4`. Ambil hash dengan `git rev-parse HEAD` SETELAH push. mp4 wajib h264 + audio AAC dan `-movflags +faststart` (cek dengan ffprobe).
- Commit & push dulu, pastikan URL raw status 200 (curl), baru `repliz_create_schedule`. jsDelivr tidak bisa di-curl dari sandbox; cukup cek raw.

**Jadwal**
- `scheduleAt` ISO 8601 UTC (WIB − 7 jam), harus di masa depan. Kalau jam tayang sudah lewat atau kurang dari 10 menit lagi, jadwalkan 15 menit dari sekarang.
- Sebelum membuat jadwal, cek `repliz_list_schedules` (accountIds akun tsb, rentang hari ini) supaya tidak dobel.
- Verifikasi tiap jadwal dengan `repliz_get_schedule`: status `pending`/`process`/`success` tanpa error. Jangan melaporkan berhasil sebelum verifikasi lolos.
- Ingat batas Repliz: album 2–5 gambar; caption Threads ≤500 karakter.


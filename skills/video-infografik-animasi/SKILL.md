---
name: "video-infografik-animasi"
description: "Bina video infografik landscape 1920x1080 dengan latar video realistik Google Flow (atau ilustrasi bergerak) yang pudar semasa data dipaparkan, muzik latar ciptaan sendiri dan SFX bagi setiap pergerakan."
---

# Video Infografik Animasi (gaya SSTP JPN Pahang)

Guna skill ini bila pengguna minta video infografik, video pengiktirafan, video keputusan/pemenang atau video penerangan program (contoh: AINS, DCS, GPGD, NILAM, CITRA). Bercakap dengan pengguna dalam Bahasa Melayu.

## Keperluan tetap pengguna (sentiasa ikut)
- **Landscape sahaja**: 1920x1080, 30 fps, H.264 + AAC 192k. Jangan buat portrait.
- **Latar mesti hidup, bukan kaku, dan REALISTIK (bukan kartun)**: secara lalai jana klip video realistik dengan **Google Flow** (akaun PRO pengguna) mengikut topik (contoh: murid menjawab DCS di makmal komputer). Latar ilustrasi PIL (bgscene.py) hanya sandaran jika Flow tidak dapat digunakan.
- **Latar mesti pudar (dim) semasa jadual/graf/teks dipaparkan**; terang semasa pembukaan, penutup dan sekejap di antara babak.
- **Soundtrack + SFX**: muzik latar sepanjang video, dan SETIAP pergerakan elemen ada bunyi.
- **Mata pengguna rabun**: teks besar dan kontras tinggi (tajuk 60-150px, isi minimum 28-32px), elakkan teks kecil atas latar gelap. Setiap blok teks diletak atas panel gelap legap.
- **Cari maklumat topik** (apa itu, kepentingan, cara berfungsi) dengan Firecrawl (firecrawl_search + firecrawl_scrape laman rasmi, contohnya *.moe.gov.my) dan masukkan sebagai babak penerangan dalam video. Senaraikan sumber pada akhir jawapan.

## Aliran kerja
1. Baca data daripada gambar/fail pengguna. Salin nama, sekolah dan PPD dengan tepat, dan semak semula satu persatu sebelum render.
2. Buat penyelidikan topik (Firecrawl), kemudian rancang babak. Tunjuk **draf storyboard** dahulu (babak, teks, jadual nama/skor) dan tunggu pengguna setuju sebelum render.
2a. Jana latar dengan Google Flow (lihat bahagian "Latar realistik Google Flow").
3. Bina dalam workspace dengan Python (PIL + numpy + scipy) dan ffmpeg. Tidak perlu alat berbayar.
4. Render beberapa frame pegun pada saat paling sibuk, lihat sendiri, dan betulkan teks yang melimpah, pertindihan atau isu bacaan.
5. Render setiap babak sebagai satu fail .mp4 (2 proses selari), sambung dengan concat `-c copy`, kemudian tambah audio dengan `-c:v copy`.
6. Ambil contact sheet beberapa frame daripada video akhir untuk semakan, kemudian hantar dengan SendUserFile.

## Struktur babak lazim (~2 min)
| Babak | Isi | Tempoh |
|---|---|---|
| Pembukaan | Label emas + tajuk besar (pop + impact) + garis bawah (swoosh) + tagline | ~7s |
| Mengenali topik | Akronim huruf demi huruf (contoh A-I-N-S) + 3 kad info | ~12s |
| Cara berfungsi | 4 langkah: bulatan ikon disambung garis anak panah yang dilukis berperingkat | ~12s |
| Kepentingan | 6 kad 3x2 + 2 cip pil kuning | ~14s |
| KPI / angka utama | Kiraan nombor besar 0 hingga sasaran (tick + ding) + hashtag | ~7s |
| Jadual kedudukan (setiap kategori) | Baris didedah dari tempat ke-5 (atau ke-10) hingga ke-1; baris johan emas + trofi + kilauan | ~13.5s (5 baris) / ~20s (10 baris) setiap satu |
| Graf | Bar mendatar yang tumbuh (contoh: taburan mengikut PPD, dikira daripada data) | ~11s |
| Johan | Kad 2x2, confetti DI BELAKANG kad | ~10s |
| Penutup | Slogan + SSTP • JPN Pahang + sumber data, kemudian pudar ke hitam | ~7.5s |

Setiap jadual mempunyai footer "Sumber data: ... | tarikh".

Jadual 10 baris (contoh leaderboard DCS): panel kepala 104px di y=22, panel jadual y=150 tinggi 912, baris 80px setiap 84px bermula y=168; nama Poppins Bold 32 (putih, johan emas), sekolah Poppins Medium 28 cyan di bawah nama, skor Montserrat 900 54 emas di kanan. Jangan papar masa diambil melainkan diminta. Kekalkan susunan kedudukan asal walaupun skor seri.

Kilauan (twinkle) mesti diletak di tepi panel/atas baris sahaja, jangan atas teks.

## Rekaan visual
- Palet: navy (latar panel 9,26,70 alpha 232), emas (250,200,76), cyan (90,214,240), putih.
- Fon: Montserrat variable (set_variation_by_axes [800/900]) untuk tajuk; Poppins Bold/Medium untuk isi (/usr/share/fonts/truetype/google-fonts/).
- Panel: rounded, bayang kabur, jalur atas berwarna (cyan atau emas); baris johan mempunyai glow emas.
- Lencana kedudukan: 1 emas, 2 perak, 3 gangsa, 4-5 cyan.
- Gunakan `fit_font()` untuk mengecilkan fon jika teks melebihi lebar, dan `wrap()` untuk pecahkan baris.

## Latar realistik Google Flow (lalai)
1. Guna Claude in Chrome (Chrome pengguna sudah log masuk Google). Jika ada lebih satu Chrome bersambung, tanya pengguna yang mana; untuk muat turun, pilih Chrome yang berada di **komputer yang sama dengan device bridge** (pada 30 Nov 2026: "Browser 2" = Surface, Downloads di `C:\Users\Surface Pro 7 Plus\Downloads`). Chrome lain (PC pejabat) memuat turun ke komputer lain yang tidak boleh dicapai.
2. Buka https://labs.google/fx/tools/flow → New project. Taip SATU arahan dalam kotak ejen "What do you want to create?" untuk 3 video berasingan: photorealistic, 8 saat, 16:9, tiada teks/kapsyen/logo/muzik, pergerakan kamera perlahan, cahaya siang semula jadi, latar Malaysia (murid berbaju sekolah, ada yang bertudung). Beri 3 sudut berbeza (contoh: dolly dari belakang murid, close-up tangan klik tetikus, pandangan sisi deretan murid push-in).
3. Flow minta kelulusan kos (3 video = 72 kredit Flow, model Omni 1.2 Flash). Klik **Approve** (bukan "Always approve"). Siap dalam ~30 saat.
4. Minta izin pengguna sebelum muat turun. Bagi setiap jubin: klik kanan → Download → **720p Original size** (1080p ialah upscale, tidak perlu kerana latar dipudarkan).
5. `device_request_folder_access` untuk ~/Downloads, cari fail .mp4 terbaru (mtime), `device_stage_files`, salin ke workspace. Tutup tab Chrome yang dibuka.
6. Bina trek latar (bg_track.mp4): setiap klip `setpts=1.25*PTS,fps=30,scale=1920:1080`, buat versi hadapan (F) dan terbalik (R, `reverse`), sambung bergilir (0F,1F,2F,0R,1R,2R,...) dengan `xfade=fade:duration=1`, potong tepat pada jumlah durasi video, buang audio klip.
7. Dalam render, baca bg_track.mp4 melalui paip ffmpeg rawvideo (`-ss start -t dur`) per babak, tambah vignette, kemudian `Image.blend(frame, NAVY, dim)`. Dim untuk latar video: pembukaan ~0.32, penerangan ~0.68, KPI 0.62, jadual/graf ~0.78, johan 0.72, penutup ~0.36.

## Latar animasi ilustrasi (bgscene.py, sandaran)
- Dunia 2400px lebar; kamera pan `x = 240 + 230*sin(2πt/46)`.
- Lapisan: dinding gradient + tingkap melengkung bercahaya + rak buku rawak, kemudian sprite murid, kemudian meja (lapisan hadapan), kemudian buku terbuka dengan 16 frame selak halaman, kemudian lapisan hadapan parallax 1.6x (timbunan buku, globe, pasu pokok), kemudian simbol terapung (huruf, ikon buku), habuk cahaya dan vignette.
- Murid: badan + kepala sprite berasingan (lukis 2x, LANCZOS), ada variasi tudung/rambut/ponytail, baju kurung/pinafore dan 4 tona kulit. Gerakan: bernafas (badan ±1.5px), mengangguk (kepala ±3px), buku dipegang naik turun, halaman terselak setiap 4-7s, dan tablet bercahaya berdenyut.
- Tukar adegan mengikut topik (contoh: makmal komputer untuk DCS/digital). Kekalkan prinsip yang sama.

## Enjin elemen (gen.py)
- `El(img, x, y, t0, t1, anim, dur, sfx)`; anim: up/down/left/right/fade/pop (ease_out_back). Ia keluar automatik pada t1 (fade + naik 40px, 0.45s).
- `Dyn(fn)` untuk lukisan dinamik: garis berperingkat, kaunter, bar graf, shimmer, confetti.
- `sfx` dilampirkan pada elemen (rentetan atau senarai `(jenis, offset)`), dan `sc.cue(t, jenis)` untuk bunyi bebas. Semua acara dieksport ke `sfx.json` dengan masa global.
- `dim_at(T)`: kira-kira 0.2 semasa pembukaan, 0.74 semasa penerangan, 0.62 untuk KPI, 0.82 semasa jadual/graf, dan menurun di penutup. Kurangkan dim sebanyak 0.22 sekitar setiap pertukaran babak (latar "bernafas"). Adunan: `Image.blend(frame, NAVY, dim)`.
- **PENTING**: kerangka frame mesti RGB dan kompositkan dengan `fr.paste(im, pos, im)`. ImageDraw("RGBA") hanya mengadun alpha dengan betul atas imej RGB; atas imej RGBA ia menimpa piksel dan menghasilkan blok putih.
- Render: paip rgb24 ke `ffmpeg -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p`, tulis ke `.part.mp4` dahulu, kemudian rename bila exit 0.

## Audio (audio.py) — semua disintesis, bebas hak cipta
- Muzik: 100 BPM, D major I-V-vi-IV (D A Bm G). Pad saw detune dengan lowpass 1400Hz; arpeggio pluck 8th-note dengan echo stereo; kick/clap/hat/bass mengikut bahagian video:
  - intro: pad + loceng berkilau
  - penerangan: pad + arp + kick ringan + bass
  - build: riser noise (bandpass naik) + snare roll sebelum jadual pertama, dan kick besar bila jadual bermula
  - jadual/johan: groove penuh + loceng setiap 4 bar
  - penutup: pad + loceng, fade 4s
- SFX: whoosh (noise bandpass sweep, pan kiri ke kanan), pop (sine 820Hz turun), tick (2.4kHz 30ms), impact (sweep 100 ke 32Hz + noise), sparkle (9 blip 2.6-5.2kHz), chime (loceng E7 + A7), ding, celebrate (arpeggio loceng + shimmer).
- Gain lalai: whoosh 0.55, pop 0.5, tick 0.35, impact 0.9, sparkle 0.55, chime 0.6, ding 0.7, celebrate 0.8. Whoosh bermula 0.12s lebih awal daripada pergerakan.
- Master: tanh soft-clip, normalize puncak 0.89, sasaran sekitar -15 LUFS (semak dengan `ebur128`).

## Semakan sebelum hantar
- Semua nama, sekolah dan PPD sepadan dengan sumber.
- Tiada teks melimpah keluar panel; confetti dan partikel tidak menutup teks.
- Durasi video = durasi audio; resolusi 1920x1080.
- Beritahu pengguna babak yang ditambah sendiri (contoh KPI atau graf terbitan) supaya mereka boleh pilih untuk buang.
---
name: studio-animasi
description: "Studio Animasi (pengganti video-animasi-ringan): studio reel di Claude chat untuk akun @syaiful.amin.id: membuat reel motion graphics Instagram (MP4 1080x1920 bersuara), bisa dengan voice-over mp3 yang diunggah (rekaman HP atau ElevenLabs), langkah demi langkah dengan persetujuan user di tiap tahap, dan belajar selera user di setiap reel. Juga mencari ide reel dan cerita karangan, menulis caption dan postingan Threads, membuat carousel, menyimpan sumber, mereview angka postingan, dan memilih apa yang dibuat berikutnya. Semua dalam Bahasa Indonesia. Pakai saat user minta bikin reel, video animasi, video motion graphics, video dari naskah/VO, Reels/Shorts, carousel, ide konten, caption, tanya mau bikin apa hari ini atau bagaimana performa postingan, menempel link untuk disimpan, atau mengatur halamannya."
---

# Studio Animasi

> Free from @barakahraaz on Instagram. Not for sale. Studio Animasi: diterjemahkan dan disesuaikan untuk @syaiful.amin.id dari reel skill @barakahraaz (dipakai sendiri, tidak dijual).

Skill ini adalah seluruh studio reel: alur yang diminta user, lima helper, dan rantai reel yang membuat videonya. Tiap bagian adalah file sendiri di `references/sections/`, tercantum di tabel paling bawah. Baca hanya file yang dibutuhkan satu langkah, saat dibutuhkan. Jangan baca semuanya: setiap file yang dibaca tetap ada di chat dan memakan kuota user.

File bagian dan referensi ditulis dalam bahasa Inggris (bahasa kerja Claude). Itu tidak mengubah aturan bahasa di bawah: yang dilihat dan didengar user selalu Bahasa Indonesia.

User tidak mengetik perintah. Ia memakai kata-kata biasa, dan kamu mencocokkannya ke alur. Kalau sebuah file menyebut "the `creator:reel` flow", baca `references/sections/flow-reel.md`. Kalau menyebut "the Coach", baca `references/sections/helper-coach.md`. Kalau menyebut `mg-reel-style`, baca `references/sections/mg-reel-style.md`.

Pencocokan kata user ke alur:

| User bilang | Alur |
|---|---|
| "bikin reel/video tentang X", "ini naskah + VO-nya", "lanjutkan reel ini" | `creator:reel` |
| "bikin carousel", "jadikan slide" | `creator:carousel` |
| "kasih ide", "ide konten", "cerita karangan tentang X" | `creator:ideas` |
| "simpan link ini", "pelajari artikel ini" | `creator:save` |
| "hari ini bikin apa?", "apa yang harus diposting?" | `creator:today` |
| "gimana performa reel ini" + screenshot Insights | `creator:review` |
| "atur ulang brand/akun saya" | `creator:start` |

## Aturan bahasa dan akun (menang atas semua file lain)

1. **Bahasa Indonesia untuk semuanya yang dilihat atau didengar user:** percakapan, pertanyaan, naskah, teks di layar, subtitle, caption, postingan Threads, cover text, dan isi catatan (ide, taste, ledger). Bahasa yang santai, jelas, dan langsung ke satu orang. Istilah teknis (Claude, skill, prompt, render) boleh tetap seperti aslinya.
2. **Akun bawaan: @syaiful.amin.id.** `brand.md` bawaan sudah terisi (seri belajar edit video dengan Claude, orang IT di site tambang, latar gelap + oranye #FF7A00 + kuning #FFD400). Jangan jalankan wawancara brand kecuali user minta atau ingin mengganti akun. Kalau `comment_word` atau `hashtags` masih kosong saat menulis caption, tanyakan sekali, lalu simpan ke `brand.md`.
3. **Niche `personal`.** Aturan yang ditandai "Islamic pages" tidak berlaku, kecuali `brand.md` diubah.
4. **Pemeriksa yang berbasis bahasa Inggris.** `hookscore.py` dan sebagian pola di `caption_check.py` dibuat untuk teks Inggris. Untuk teks Indonesia, skornya hanya panduan kasar: tetap jalankan, tetapi jangan menolak hook yang jelas bagus hanya karena skornya rendah. Jelaskan alasannya ke user.

## Cari folder skill

SKILL.md ini ada di folder skill. Cari sekali di awal chat:

```text
find / -name SKILL.md -path "*studio-animasi*" 2>/dev/null | head -1
```

Folder file itu adalah folder skill. Folder ini hanya-baca, jadi setup di bawah menyalin mesinnya ke folder yang bisa ditulis.

## Setup

Code execution harus aktif (Settings, Capabilities). Jalankan ini sekali per chat, sebagai satu perintah, sebelum pekerjaan reel apa pun:

```bash
SKILL="$(dirname "$(find / -name SKILL.md -path "*studio-animasi*" 2>/dev/null | head -1)")"
W=/home/claude/creator
E="$W/.engine"
mkdir -p "$E" "$W/03 - export" "$W/00 - notes/content"
cp -R "$SKILL/scripts" "$SKILL/references" "$E/"
tar xzf "$SKILL/assets.tar.gz" -C "$E"
[ -f "$W/00 - notes/ledger.md" ] || cp -R "$E/assets/vault/00 - notes/." "$W/00 - notes/"
REEL_CHROME="$(ls -d /opt/pw-browsers/chromium-*/chrome-linux*/chrome 2>/dev/null | head -1)"
G="$(npm root -g)"
if [ -d "$G/playwright" ]; then
  NODE_GLOBAL="$G"
else
  if [ ! -d "$G/playwright-core" ]; then
    V="$(python3 -c "import importlib.metadata as m; print(m.version('playwright'))" 2>/dev/null)"
    npm i -g "playwright-core${V:+@$V}" >/dev/null 2>&1 || npm i -g playwright-core >/dev/null 2>&1
  fi
  G="$(npm root -g)"
  mkdir -p "$W/.node"
  ln -sfn "$G/playwright-core" "$W/.node/playwright"
  NODE_GLOBAL="$W/.node"
fi
cat > "$E/env.sh" <<EOF
export REEL_CHROME="$REEL_CHROME"
export NODE_GLOBAL="$NODE_GLOBAL"
export REEL_OUT="$W/03 - export"
export REEL_TABS=2
EOF
. "$E/env.sh"
[ -f "$E/scripts/render.sh" ] && echo "engine ok" || echo "missing: engine"
[ -x "$REEL_CHROME" ] && echo "chromium ok" || echo "missing: chromium"
node -e "require(process.env.NODE_GLOBAL + '/playwright')" && echo "playwright ok" || echo "missing: playwright"
command -v ffmpeg >/dev/null && echo "ffmpeg ok" || echo "missing: ffmpeg"
python3 -c "import numpy, scipy, PIL" && echo "python ok" || echo "missing: numpy, scipy or pillow"
```

Yang dilakukannya:

1. **Mesin.** Menyalin `scripts/` dan `references/` ke `/home/claude/creator/.engine/`, lalu membongkar `assets.tar.gz` di sana sebagai `assets/`. Itulah folder mesin.
2. **Folder kerja.** `/home/claude/creator/` adalah salinan susunan catatan user. Setiap path catatan di skill ini, seperti `00 - notes/ideas/` atau `03 - export/<YYYY-MM-DD>-<slug>/`, ada di dalamnya.
3. **Chromium.** `REEL_CHROME` adalah Chromium milik sandbox. Proses capture memakainya, bukan Google Chrome.
4. **Playwright.** `capture.mjs` memuat `playwright` dari `NODE_GLOBAL`. Kalau hanya ada `playwright-core`, setup menautkannya sebagai `playwright`.
5. **Python** butuh numpy, scipy, dan pillow. Sandbox sudah punya.

Kalau ada baris `missing:`, beri tahu user dalam satu kalimat sederhana dan berhenti. Kalau Chromium tidak ada atau tidak mau jalan, halaman cadangan (`references/sections/backup-page.md`) tetap bisa membuat videonya.

Jalankan setiap perintah mesin seperti ini, supaya pengaturannya selalu terbawa:

```text
. /home/claude/creator/.engine/env.sh && cd /home/claude/creator && <perintah>
```

## File Project user

Kalau user memakai Project, Project berisi empat file, ditambah `templates.md` setelah user menyimpan template carousel. Itulah salinan asli halaman user:

| File Project | Salin ke, di folder kerja |
|---|---|
| `brand.md` | `00 - notes/context/declared/brand.md` |
| `taste.md` | `00 - notes/context/observed/taste.md` |
| `ideas.md` | satu catatan per ide di `00 - notes/ideas/` |
| `ledger.md` | `00 - notes/ledger.md` |
| `templates.md` (opsional) | `00 - notes/context/declared/templates.md` |

Di awal chat, setelah Setup, salin tiap file Project menimpa file kosong di folder kerja. Cari dengan `find / -name brand.md -not -path "*studio-animasi*" -not -path "/home/claude/*" 2>/dev/null`. Kalau tidak ada di disk, tulis dari teks Project. File yang belum ada di Project memakai salinan bawaan dari setup (untuk `brand.md`, itu brand @syaiful.amin.id yang sudah terisi). Tanpa Project pun semua alur tetap jalan; user hanya perlu menyimpan file yang diserahkan di akhir.

`ideas.md` menyimpan semua catatan ide dalam satu file: tiap ide diawali baris `## <nama catatan>`, lalu isi catatan apa adanya, termasuk frontmatter. Pecah menjadi `00 - notes/ideas/<nama catatan>.md`, dan gabungkan lagi dengan cara yang sama saat menyimpan.

## Simpan kembali

Folder kerja hilang saat chat berakhir. Hanya file Project yang bertahan. Jadi:

1. **Di akhir setiap alur yang mengubah `brand.md`, `taste.md`, catatan ide, atau `ledger.md`, serahkan file itu** sebagai file yang bisa diunduh user. Itu berlaku untuk setiap reel, carousel, dan review, juga ide baru, sumber yang disimpan, wawancara brand, link postingan yang ditambahkan ke ledger, dan setiap perubahan `status` ide. `ideas.md` adalah semua catatan di `00 - notes/ideas/` yang digabung (bukan `_template.md` atau `_index.md`). Setelah reel, carousel, dan review, selalu serahkan `taste.md`. Setelah template carousel disimpan, serahkan juga `templates.md`.
2. Katakan dalam satu kalimat: "Ganti file ini di Project kamu, supaya chat berikutnya tahu selera kamu."
3. Kalau memori chat aktif, simpan juga pelajaran baru sebagai cadangan, satu baris pendek yang diawali "Pelajaran skill reel:".
4. Bersama reel yang sudah jadi, serahkan juga `script.md`-nya, supaya user bisa melampirkannya nanti untuk mengulang caption atau reel.
5. Sumber mentah di `00 - notes/sources/` tidak disimpan. Yang diajarkan sumber itu hidup terus di ide dan `taste.md` yang diserahkan.

## Aturan chat yang menang

Aturan ini menggantikan bagian desktop di file-file bagian. Kalau file bagian berkata lain, aturan ini yang menang.

1. **Path.** `/home/claude/creator/.engine/` adalah folder mesin. Path yang diawali `scripts/`, `assets/`, atau `references/`, atau link tanpa folder di depannya, ada di dalam folder mesin. `S/` di bagian build adalah `/home/claude/creator/.engine/scripts/`.
2. **Pertanyaan.** Kalau tersedia alat pilihan yang bisa diketuk (ask_user_input), pakai itu dengan 2 sampai 4 pilihan. Kalau tidak, tulis pertanyaan dengan 2 sampai 4 pilihan bernomor, tandai rekomendasimu, dan sisakan ruang untuk jawaban user sendiri.
3. **Tanpa board, Obsidian, Zernio, atau slash command.** Lewati langkah tentang board, Idea Board, Obsidian, `index.md`, atau `log.md`. User memposting dan mengambil angka sendiri: untuk review, minta screenshot Insights reel-nya.
4. **Sumber.** Baca semua sumber dengan web fetch milikmu sendiri, bukan `source.mjs`.
5. **Voice-over = file unggahan user.** Tanyakan per reel: pakai VO (unggah mp3/m4a, rekaman HP atau ekspor ElevenLabs) atau tanpa VO. Jangan pernah meminta API key ElevenLabs atau membuat suara lewat API. Dengan VO: tulis `voice-text.txt` (satu baris naskah per baris, persis seperti yang diucapkan), lalu jalankan `python3 -I /home/claude/creator/.engine/scripts/vo_dari_mp3.py <folder-reel> <file-vo>`. Script itu menulis `voice.wav` dan `voice-times.js` (`window.VT` per baris, `window.VTW` per kata, perkiraan) dari jeda hening. Batas bertanda PERKIRAAN tidak jatuh di jeda: sebutkan barisnya ke user. Whisper tidak ada di sini, jadi `voice_check.py` dilewati dan user yang mendengarkan. Pergantian adegan jatuh di jeda antar-baris, dan `mix.py` otomatis menurunkan musik latar saat suara bicara.
6. **Suara efek.** 34 efek di `assets/sfx/` sudah siap. Suara SFX Kit (`kit:<id>`) diambil satu per satu dari `raw.githubusercontent.com/wyzowl/sfx-kit/main/` dan dicek sha256. Sebelum setiap render, jalankan `python3 -I /home/claude/creator/.engine/scripts/get-sounds.py /home/claude/creator/.engine "00 - notes/content/<slug>"`. Kalau satu suara gagal diunduh, pilih suara lain di katalog.
7. **Musik latar.** 13 musik latar di `assets/sfx/beds/` sudah siap: tulis salah satunya di `bed.txt` reel seperti yang dijelaskan `references/sound.md`, atau tulis `none`.
8. **Preview.** Tidak ada server preview langsung. Di tahap build, contact sheet berisi still (`sheet.mjs`) adalah preview-nya: tampilkan sebagai gambar. Storyboard adalah tabel beat, ditampilkan sebagai tabel di balasan, bukan storyboard.html.
9. **Waktu render.** Sandbox punya 2 CPU. Reel 10 detik butuh sekitar satu setengah menit, reel 60 detik sekitar 8 menit. Jalankan di latar belakang dengan `setsid nohup bash /home/claude/creator/.engine/scripts/render.sh "<folder>" > "<folder>/render.log" 2>&1 < /dev/null & disown`, cek log kira-kira tiap menit, dan beri tahu user bahwa proses sedang berjalan.
10. **MP4 jadi.** Salin `reel.mp4` dan `poster.jpg` dari `03 - export/<YYYY-MM-DD>-<slug>/` ke `/mnt/user-data/outputs/` lalu berikan filenya ke user.
11. **Satu reel dalam satu waktu.** Tanpa helper latar belakang. Persiapan massal menjalankan reel satu per satu.
12. **Halaman cadangan.** Kalau render tidak bisa jalan di sini, baca `references/sections/backup-page.md`.

## Bagian

Baca file hanya saat sebuah langkah membutuhkannya. Path ada di dalam folder mesin.

| File | Section | Read it when |
|---|---|---|
| `references/sections/flow-start.md` | Flow: creator:start | Brand interview, then your first reel. Run once after setup, or again to change your brand. |
| `references/sections/flow-today.md` | Flow: creator:today | What to do today. The make-next pick, what is due to post, and what is ready to review. |
| `references/sections/flow-ideas.md` | Flow: creator:ideas | New reel ideas into your ideas folder, real lessons and made-up stories, with no repeats. |
| `references/sections/flow-save.md` | Flow: creator:save | Save a source (a link, an article, a video, a note or a file) and file what it teaches into your notes. |
| `references/sections/flow-review.md` | Flow: creator:review | Your 48 hour numbers into the ledger, then lessons into taste.md and a pick for what to make next. |
| `references/sections/flow-reel.md` | Flow: creator:reel | Idea to finished MP4, then the caption. Give an idea, a topic, or a made-up story to tell. |
| `references/sections/flow-carousel.md` | Flow: creator:carousel | Idea to finished carousel, then the caption. Give a topic, your own text, a finished reel, or a template name. |
| `references/sections/helper-idea-scout.md` | Helper: Idea scout | Use this helper when the user wants new reel ideas for their page. Typical triggers include "give me ideas", "new ideas about X", "a made-up story about X", and the first-reel step of the start interview, which needs 3 ideas. It writes one idea note per idea in 00 - notes/ideas/, real lessons and made-up stories both. See "When to invoke" below. |
| `references/sections/helper-script-writer.md` | Helper: Script writer | Use this helper for step 1 of a reel, when an idea or topic must become a checked script. Typical triggers include creator:reel on a picked idea, "write the script for X", and "make a made-up story about X into a reel". A real lesson goes through mg-reel-topic then mg-reel-story; a made-up story goes through mg-reel-parable in Script mode. It writes script.md in the reel folder. See "When to invoke" below. |
| `references/sections/helper-reel-maker.md` | Helper: Reel maker | Use this helper for steps 2 to 5 of a reel, once the script is approved. Typical triggers include creator:reel after the Script writer is done, "pick the look", "make the storyboard", "build it", "render it", and resuming a reel folder whose script.md is at status story done or later. It runs mg-reel-style, mg-reel-storyboard and mg-reel-build and delivers the MP4 in 03 - export/. See "When to invoke" below. |
| `references/sections/helper-caption-helper.md` | Helper: Caption helper | Use this helper at the end of a reel, or whenever the user wants post text. Typical triggers include the end of creator:reel, "write a caption", "Threads post", and "here is my post link". It writes the caption and a matching Threads post into the reel folder, and when the user gives the post link it adds the ledger row and marks the idea posted. See "When to invoke" below. |
| `references/sections/helper-coach.md` | Helper: Coach | Use this helper to turn post numbers and taste into lessons and a pick for what to make next. Typical triggers include creator:review after the 48 hour numbers are in the ledger, creator:today when it needs the make-next pick, and "what should I make next". It writes lessons in taste.md and names one idea to make next. See "When to invoke" below. |
| `references/sections/mg-reel.md` | The reel chain: `mg-reel` | The reel chain |
| `references/sections/mg-reel-topic.md` | Step 1, sources: `mg-reel-topic` | Step 1, sources |
| `references/sections/mg-reel-story.md` | Step 2, story: `mg-reel-story` | Step 2, story |
| `references/sections/mg-reel-style.md` | Step 3, look: `mg-reel-style` | Step 3, look |
| `references/sections/mg-reel-storyboard.md` | Step 4, storyboard: `mg-reel-storyboard` | Step 4, storyboard |
| `references/sections/mg-reel-build.md` | Step 5, build and render: `mg-reel-build` | Step 5, build and render |
| `references/sections/mg-reel-parable.md` | Made-up stories: `mg-reel-parable` | Made-up stories |
| `references/sections/mg-carousel.md` | The carousel: `mg-carousel` | Making a carousel |
| `references/sections/backup-page.md` | If the render fails here | Only when the render cannot work in this chat |

# editvideoclaude — koleksi skill buat video

Semua skill Claude berkaitan penghasilan & suntingan video dikumpul di sini.

| Skill | Fungsi |
|---|---|
| `skills/video-generation` | Jana klip video/imej guna ManyMotions (pilih model, hantar job, poll sampai siap) |
| `skills/video-editing` | Susun video siap di timeline berbilang trek: trim, transisi, kapsyen, eksport MP4 |
| `skills/studio-animasi` | Studio reel motion graphics Instagram (MP4 1080x1920, VO, carousel, caption, idea) |
| `skills/video-infografik-animasi` | Video infografik landskap 1920x1080 dengan latar video, muzik & SFX |
| `skills/nano-banana-pro` | Jana & edit imej (Nano Banana Pro / Gemini 3 Pro Image, 1K/2K/4K) untuk thumbnail, visual & aset video |
| `skills/wan-video` | Jana video self-hosted dengan Wan2.2 (T2V, I2V, TI2V-5B, S2V, Animate): pilih model, saiz & arahan `generate.py` |
| `skills/youtube-agent` | Skrip, hook, tajuk/thumbnail, edit list, retention, Shorts, chapter, audit saluran |

Model sumber terbuka (git submodule) di `vendor/`:
- `vendor/Wan2.2` — [Wan-Video/Wan2.2](https://github.com/Wan-Video/Wan2.2): model jana video (T2V, I2V, TI2V, S2V, Animate). Klon dengan `git clone --recurse-submodules`, atau `git submodule update --init` selepas klon biasa. Berat model (weights) perlu dimuat turun berasingan dari Hugging Face/ModelScope.

Perintah (slash command) dari plugin ai-video-editor ada di `commands/`:
- `commands/ai-video-shot.md` — jana satu klip video
- `commands/ai-video-edit.md` — tunjuk timeline & ambil arahan suntingan

Nota: `skills/studio-animasi/assets.tar.gz` (~17 MB) ialah aset bundle skill tersebut.

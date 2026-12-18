---
name: wan-video
description: Jana video dengan Wan2.2 (model sumber terbuka Wan-Video) yang dijalankan sendiri pada GPU — text-to-video, image-to-video, TI2V-5B, speech-to-video dan Wan-Animate. Guna bila pengguna mahu jana klip video secara tempatan/self-hosted guna Wan, pilih model & saiz, atau susun arahan generate.py. Bukan untuk ManyMotions (guna video-generation).
---

# Wan2.2 — jana video self-hosted

Kod ada di `vendor/Wan2.2` (git submodule). Mula dengan `git submodule update --init vendor/Wan2.2`.
Wan2.2 jalan pada **GPU milik pengguna** (bukan dalam sesi cloud Claude). Tugas anda: pilih model, bina arahan yang betul, terangkan keperluan. Jangan dakwa video telah dijana kalau arahan tak dijalankan di mesin ber-GPU.

## 1. Soal dulu (jika belum jelas)

- Input apa? prompt sahaja / prompt + imej / imej + audio / video rujukan
- GPU apa & berapa kad? (VRAM menentukan model)
- Orientasi: landskap atau menegak (reel/Shorts)?

## 2. Pilih model

| Ada | `--task` | Folder model | Saiz sah (`--size`) |
|---|---|---|---|
| Prompt sahaja | `t2v-A14B` | `Wan2.2-T2V-A14B` | `1280*720`, `720*1280`, `832*480`, `480*832` |
| Prompt + imej (bingkai pertama) | `i2v-A14B` | `Wan2.2-I2V-A14B` | sama seperti atas (nisbah ikut imej) |
| GPU kecil (cth. RTX 4090), T2V atau I2V, 720p 24fps | `ti2v-5B` | `Wan2.2-TI2V-5B` | `1280*704`, `704*1280` |
| Imej + audio (suara/nyanyian) | `s2v-14B` | `Wan2.2-S2V-14B` | termasuk `1024*704`, `704*1024` + saiz di atas |
| Tukar/ganti watak dalam video | `animate-14B` | `Wan2.2-Animate-14B` | `1280*720`, `720*1280` |

Cadangan: GPU pengguna kecil atau mahu cepat → `ti2v-5B`. Kualiti tertinggi & ada banyak VRAM → A14B.
Saiz di luar senarai akan gagal assert dalam `generate.py`.

## 3. Pasang & muat turun model

```bash
cd vendor/Wan2.2
pip install -r requirements.txt          # torch >= 2.4.0; pasang flash_attn paling akhir jika gagal
pip install -r requirements_s2v.txt      # hanya untuk S2V + TTS CosyVoice
pip install "huggingface_hub[cli]"
huggingface-cli download Wan-AI/Wan2.2-TI2V-5B --local-dir ./Wan2.2-TI2V-5B
```

Weights besar (puluhan GB) — beritahu pengguna sebelum muat turun. Alternatif: `modelscope download Wan-AI/<model> --local_dir ./<model>`.

## 4. Arahan generate (satu GPU)

Semua dijalankan dari `vendor/Wan2.2`. `--offload_model True --convert_model_dtype` menjimatkan VRAM.

```bash
# Text-to-video
python generate.py --task t2v-A14B --size 1280*720 --ckpt_dir ./Wan2.2-T2V-A14B \
  --offload_model True --convert_model_dtype --prompt "<prompt>"

# Image-to-video
python generate.py --task i2v-A14B --size 1280*720 --ckpt_dir ./Wan2.2-I2V-A14B \
  --offload_model True --convert_model_dtype --image <imej.jpg> --prompt "<prompt>"

# TI2V-5B (tambah --image untuk I2V; tanpa --image = T2V)
python generate.py --task ti2v-5B --size 1280*704 --ckpt_dir ./Wan2.2-TI2V-5B \
  --offload_model True --convert_model_dtype --t5_cpu --prompt "<prompt>"

# Speech-to-video
python generate.py --task s2v-14B --size 1024*704 --ckpt_dir ./Wan2.2-S2V-14B \
  --offload_model True --convert_model_dtype --image <imej> --audio <audio.wav> --prompt "<prompt>"
```

Pilihan berguna: `--frame_num` (panjang klip), `--sample_steps`, `--sample_guide_scale`, `--base_seed` (ulang hasil), `--save_file` (nama output).

### Berbilang GPU (contoh 8 kad)

```bash
torchrun --nproc_per_node=8 generate.py --task t2v-A14B --size 1280*720 \
  --ckpt_dir ./Wan2.2-T2V-A14B --dit_fsdp --t5_fsdp --ulysses_size 8 --prompt "<prompt>"
```

### Wan-Animate

Perlu pra-proses video/imej dahulu (hasil dalam `process_results/`), kemudian:
`python generate.py --task animate-14B --ckpt_dir ./Wan2.2-Animate-14B --src_root_path <process_results> --refert_num 1`
(tambah `--replace_flag --use_relighting_lora` untuk mod ganti watak). Rujuk bahagian "Run Wan-Animate" dalam `vendor/Wan2.2/README.md` untuk langkah pra-proses.

### Prompt extension (pilihan)

`--use_prompt_extend --prompt_extend_method dashscope` (perlu `DASH_API_KEY`) atau `local_qwen`. Menambah butiran pada prompt pendek.

## 5. Tulis prompt yang baik

Wan memberi hasil terbaik dengan prompt terperinci: subjek + aksi + persekitaran + gaya cahaya/komposisi/warna + gerakan kamera, dalam satu perenggan. Wan2.2 dilatih dengan label estetik (pencahayaan, komposisi, kontras, tona warna), jadi sebut istilah sinematik secara terus. Prompt boleh dalam bahasa Inggeris atau Cina; tulis dalam Inggeris kecuali pengguna mahu lain.

## 6. Selepas jana

- Output MP4 disimpan mengikut `--save_file` (atau nama auto) dalam folder semasa.
- Untuk sambung/susun klip, kapsyen dan eksport, guna skill `video-editing`.
- Lesen: rujuk `vendor/Wan2.2/LICENSE.txt` sebelum guna secara komersial.

## Had

- Tak boleh dijalankan dalam sesi cloud tanpa GPU; sediakan arahan siap-salin untuk mesin pengguna.
- Kos masa/VRAM tinggi untuk A14B satu GPU; mulakan dengan 480p atau `ti2v-5B` untuk ujian.

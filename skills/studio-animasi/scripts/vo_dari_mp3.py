#!/usr/bin/env python3
"""usage: python3 -I vo_dari_mp3.py <folder-reel> <file-vo.mp3|.m4a|.wav> [--noise -35] [--jeda 0.25]

Tambahan untuk akun @syaiful.amin.id: memakai VO yang DIUNGGAH user (rekaman HP atau
ElevenLabs), bukan membuat suara lewat API. Tidak butuh internet atau API key.

Membaca  <folder>/voice-text.txt : satu baris naskah per baris (urutan sama dengan VO).
Menulis  <folder>/voice.wav      : mono 48 kHz, dipakai mix.py dari detik 0.
         <folder>/voice-times.js : window.VT  = {"L0": [mulai, selesai], ...}  (per baris)
                                   window.VTW = {"L0": [[kata, mulai, selesai], ...]} (per kata, PERKIRAAN)

Cara kerja: ffmpeg silencedetect mencari jeda hening, lalu batas antar-baris ditaruh di jeda
yang paling dekat dengan perkiraan (panjang huruf tiap baris). Batas yang tidak menemukan jeda
dalam 1,2 detik ditandai PERKIRAAN: dengarkan bagian itu. Waktu per kata selalu perkiraan.
Exit: 0 semua batas jatuh di jeda, 1 ada batas perkiraan, 2 gagal jalan.
"""
import argparse, json, os, re, subprocess, sys

ap = argparse.ArgumentParser()
ap.add_argument('folder'); ap.add_argument('audio')
ap.add_argument('--noise', type=float, default=-35.0)
ap.add_argument('--jeda', type=float, default=0.25)
a = ap.parse_args()
d = os.path.abspath(a.folder)
tp = os.path.join(d, 'voice-text.txt')
if not os.path.isfile(tp) or not os.path.isfile(a.audio):
    print('gagal: voice-text.txt atau file audio tidak ada'); sys.exit(2)

# 1) teks: buang [tag], baris kosong dilewati
baris = [re.sub(r'\[[^\]]*\]', '', l).strip() for l in open(tp, encoding='utf-8')]
baris = [l for l in baris if l]
if not baris:
    print('gagal: voice-text.txt kosong'); sys.exit(2)

# 2) ubah ke voice.wav (mono 48 kHz, format yang dibaca mix.py)
wav = os.path.join(d, 'voice.wav')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', a.audio, '-ac', '1', '-ar', '48000', wav], check=True)
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', wav],
                           capture_output=True, text=True).stdout.strip())

# 3) cari jeda hening
log = subprocess.run(['ffmpeg', '-v', 'info', '-i', wav, '-af', f'silencedetect=noise={a.noise}dB:d={a.jeda}',
                      '-f', 'null', '-'], capture_output=True, text=True).stderr
mulai = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]
akhir = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
hening = list(zip(mulai, akhir + [dur] * (len(mulai) - len(akhir))))
# awal & akhir bicara
s0 = hening[0][1] if hening and hening[0][0] <= 0.05 else 0.0
s1 = hening[-1][0] if hening and hening[-1][1] >= dur - 0.05 else dur
celah = [(x, y) for x, y in hening if x > s0 + 0.05 and y < s1 - 0.05]   # jeda di tengah

# 4) perkiraan batas dari panjang huruf, lalu tempel ke jeda terdekat (urut, tak dipakai dua kali)
pj = [max(len(l), 1) for l in baris]
tot = sum(pj); bicara = s1 - s0
batas, tanda, dipakai, kum = [], [], set(), 0
for i in range(len(baris) - 1):
    kum += pj[i]
    t = s0 + bicara * kum / tot
    lo = batas[-1][1] if batas else s0
    calon = [(abs((x + y) / 2 - t), j) for j, (x, y) in enumerate(celah)
             if j not in dipakai and x >= lo and abs((x + y) / 2 - t) <= 1.2]
    if calon:
        _, j = min(calon); dipakai.add(j); batas.append(celah[j]); tanda.append('jeda')
    else:
        t = max(t, lo + 0.1); batas.append((t, t)); tanda.append('PERKIRAAN')

vt, vtw, rows = {}, {}, []
for i, l in enumerate(baris):
    st = s0 if i == 0 else batas[i - 1][1]
    en = s1 if i == len(baris) - 1 else batas[i][0]
    vt[f'L{i}'] = [round(st, 3), round(en, 3)]
    kata = l.split(); n = sum(len(k) for k in kata) or 1; t = st; w = []
    for k in kata:
        e = t + (en - st) * len(k) / n
        w.append([k, round(t, 3), round(e, 3)]); t = e
    vtw[f'L{i}'] = w
    rows.append((i, st, en, tanda[i - 1] if i else 'awal', l[:48]))

with open(os.path.join(d, 'voice-times.js'), 'w', encoding='utf-8') as f:
    f.write('window.VT = ' + json.dumps(vt) + ';\n')
    f.write('window.VTW = ' + json.dumps(vtw, ensure_ascii=False) + ';\n')

print(f'voice.wav {dur:.2f} s, bicara {s0:.2f}-{s1:.2f} s, {len(celah)} jeda di tengah, {len(baris)} baris')
for i, st, en, tg, l in rows:
    print(f'L{i:<3} {st:6.2f} - {en:6.2f}  [{tg:9}]  {l}')
nperk = tanda.count('PERKIRAAN')
if nperk:
    print(f'{nperk} batas PERKIRAAN: dengarkan bagian itu, atau minta user rekam ulang dengan jeda lebih jelas.')
sys.exit(1 if nperk else 0)

# Misty Kelly Brooch — 4 versi hook (motion slow + SFX lembut)

Gaya sama dengan `style-edit-brooch-variants/`. Transkrip & storyboard: `STORYBOARD.md`.

| Versi | Hook pembuka | Output |
|---|---|---|
| `v1_sekali_cucuk` | Demo: "Sekali cucuk, terus terkeluar" — *Jarum tajam, sekali cucuk settle!* | `video/BroochKelly_v1_sekali_cucuk.mp4` |
| `v2_jarum_tajam` | Close-up jarum — *Cucuk mudah, tudung pun selamat!* | `video/BroochKelly_v2_jarum_tajam.mp4` |
| `v3_tudung_mahal` | Masalah tudung mahal — *Tak nak dah tudung berlubang!* | `video/BroochKelly_v3_tudung_mahal.mp4` |
| `v4_tebal_masuk` | Bahu tebal — *Tudung tebal pun boleh masuk!* | `video/BroochKelly_v4_tebal_masuk.mp4` |

## Cara guna
1. Segmen, teks & hook: edit `variants.py`.
2. `python3 sfx_soft.py` → `python3 build.py <footage.mov>` (potong footage + jana `index.html` setiap versi).
3. `cd v1_sekali_cucuk && npx hyperframes render . -q delivery --video-frame-format png -o FINAL.mp4`
4. Tukar SFX sahaja (tanpa render semula visual): `python3 remix_audio.py v1_sekali_cucuk <render.mp4> <out.mp4>`

SFX ringan: bell 0.09, chime 0.07 (berselang), whoosh 0.05 — set di atas `build.py`.

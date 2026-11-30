# Style Edit — Stylo Barrel Pant (ikut style Gummies)

9:16, 1080x1920, ~36s. Ayat ulang dah dibuang (50.8s → 36s). Tiada zoom, warna asal (BT.709, tiada filter).

## Ayat yang dibuang
"cutting dia sangat cantik… punya cutting", "Bila anak dia fully getah" (ulang), "Grab yang ini serius",
"Anak saya suka… stylo-mylo" (ulang stylo), "Mami tengah cari design barrel pants…" (ulang).

## 5 versi (beza hook pembuka) — `cut.py` senarai `V`
| Versi | Ayat pembuka |
|---|---|
| V1 | "Saya grab seluar anak cutting barrel pants. Serius cantik gila." |
| V2 | "Memang cantik bila anak pakai, on point, nampak stylo." |
| V3 | "Mami tengah cari seluar barrel pants? Dia tengah trending sekarang ni." |
| V4 | "Yang tak beli memang sangat-sangat rugi." |
| V5 | "Serius memang cantik sangat, tak menyesal pun beli." |

## Overlay
- **Hook 0–3.5s**: "Stylo Barrel Pant" — Lexend Mega 700, 50px, pop per-perkataan.
- **9 USP** diagih sama rata dari 3.6s hingga hujung (~3.5s setiap satu): Lexend Mega 600 putih 32px, kinetic per-perkataan + garis kecil, tengah atas (safe zone).
- 🇰🇷 guna subset Noto Color Emoji (`assets/EmojiKR.ttf`).

## Cara guna
`./render_all.sh` → `../video/BarrelPant_V1..V5.mp4`. Satu versi: `python3 cut.py 2 && python3 build.py 2 && npx hyperframes render . -q delivery --video-frame-format png -o out.mp4`

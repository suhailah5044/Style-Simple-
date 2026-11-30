# Style Edit — Stylo Barrel Pant (ikut style Gummies)

9:16, 1080x1920, 50.8s. Footage penuh, tiada potongan, tiada zoom, warna asal (BT.709, tiada filter).

- **Hook 0–3.5s**: "Stylo Barrel Pant" — Lexend Mega 700, 50px, pop per-perkataan (`back.out`), riser shimmer + sub boom.
- **9 overlay USP** (~5s setiap satu, 3.7s → 50.75s): Lexend Mega 600 putih 32px, kinetic per-perkataan + garis putih kecil, tengah atas (`top:250px`, dalam safe zone TikTok/Reels). Setiap USP ada SFX UI sendiri.
- 🇰🇷 guna subset Noto Color Emoji (`assets/EmojiKR.ttf`, 9KB) supaya render cloud pun keluar bendera.

## Cara guna
`cut.py` (src.mov → assets/footage.mp4) → edit senarai `O` dalam `build.py` → `python3 build.py` →
`npx hyperframes snapshot . --at 6,11` → `npx hyperframes render . -q delivery --video-frame-format png -o FINAL.mp4`

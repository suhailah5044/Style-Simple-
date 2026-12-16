# Style Edit — Stylo Barrel Pant (ikut style Gummies)

9:16, 1080x1920, ~38s. Ayat ulang dah dibuang. Sumber: `src.mov` (footage utama) + `src2.mov` (klip "sesuai untuk budak sekolah rendah", 7.5s). Tiada zoom, warna asal (BT.709, tiada filter).

## Ayat yang dibuang
"cutting dia sangat cantik… punya cutting", "Bila anak dia fully getah" (ulang), "Grab yang ini serius",
"Anak saya suka… stylo-mylo" (ulang stylo), "Mami tengah cari design barrel pants…" (ulang),
"Harga murah je, jahitan kemas, sesuai budak sekolah rendah" (klip baru dah sebut).
Ayat lama "Yang tak beli memang rugi" diganti dengan klip baru (ayat penuh hingga "sesuai untuk budak sekolah rendah").

## 5 versi (beza hook pembuka) — `cut.py` senarai `V`
| Versi | Ayat pembuka |
|---|---|
| V1 | "Saya grab seluar anak cutting barrel pants. Serius cantik gila." |
| V2 | "Memang cantik bila anak pakai, on point, nampak stylo." |
| V3 | "Mami tengah cari seluar barrel pants? Dia tengah trending sekarang ni." |
| V4 | "Yang tak beli memang rugi sebab harga murah… sesuai untuk budak sekolah rendah." (hook dipanjangkan hingga 5.3s) |
| V5 | "Serius memang cantik sangat, tak menyesal pun beli." |

## Overlay
- **Hook 0–3.5s**: "STYLO" (96px) / "Barrel Pant" (64px) — Lexend Mega 800, bayang kuat + lapisan gelap lembut di atas skrin masa intro sahaja supaya jelas.
- **"Sesuai Untuk Budak Sekolah Rendah!"** keluar tepat masa ayat tu disebut.
- **9 USP lain** diagih sama rata dalam ruang yang tinggal (~3.3–3.7s setiap satu): Lexend Mega 600 putih 32px, kinetic per-perkataan + garis kecil, tengah atas (safe zone).
- 🇰🇷 guna subset Noto Color Emoji (`assets/EmojiKR.ttf`).

## Cara guna
`./render_all.sh` → `../video/BarrelPant_V1..V5.mp4`. Satu versi: `python3 cut.py 2 && python3 build.py 2 && npx hyperframes render . -q delivery --video-frame-format png -o out.mp4`

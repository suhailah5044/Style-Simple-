# Style Edit — Stylo Barrel Pant (Grey + Navy), gaya Gummies

9:16, 1080x1920, ~60s. Sumber: `src.mp4` (114s, 720x1280, dinaikkan ke 1080x1920), B-roll budak: `broll_kids.mov` + `kids.jpg` (tidak dimasukkan ke git atas sebab privasi; letak semula dalam folder ini untuk render).

## Peraturan edit
- Semua poin yang disebut masuk, **ayat/poin ulang dibuang** (setiap poin sekali sahaja, ambil ayat paling lengkap).
- **Ayat lengkap sahaja** — potong tepat lepas habis cakap; dalam crossfade audio senyap, jadi tiada ayat separuh.
- **Disusun semula** ikut aliran logik (bukan urutan rakaman): hook → beli lagi/repeat → cutting & harga → saiz → detail → selesa → unisex → cara pakai → warna/saiz → CTA.
- **Scene sebelah tak sama**: framing selang-seli penuh ↔ dekat (1.18x), crossfade pendek 0.12s, potong tepat pada suara (tiada jeda panjang), + B-roll budak pakai.

## Susunan (cut.py, senarai `V[1]`)
1. HOOK: "Korang nak nampak anak korang tu stylo mahal? Pakai barrel pants ni memang cantik, memang stylo."
2. Kita tak grab satu, grab lagi, tambah warna grey → 3. Kalau tak best tak repeat sampai 3 helai
4. Cutting cantik, harga bawah 20 → 5. Anak 10 & 12 tahun, saiz 150 & 160
6. Jahitan tertulang depan, style belon smart → 7. Pinggang getah, poket kiri kanan → 8. Jahitan kemas
9. Ringan, breathable, selesa → 10. Anak suka jenis ni ("selesa" disebut sekali sahaja) → 11. Lelaki & perempuan
12. Match hoodie / t-shirt (+ B-roll budak) → 13. Banyak warna & size di bakul kuning
14. CTA: Tolonglah grab… auto nampak tinggi (+ gambar budak)… Serius memang cantik.

## Cara guna
`python3 cut.py 1 && python3 build.py && npx hyperframes render . -q delivery --video-frame-format png -o out_v1.mp4`

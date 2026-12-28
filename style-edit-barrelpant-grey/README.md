# Style Edit — Stylo Barrel Pant (Grey + Navy), gaya Gummies

9:16, 1080x1920, ~60s. Sumber: `src.mp4` (114s, 720x1280, dinaikkan ke 1080x1920), B-roll budak: `broll_kids.mov` + `kids.jpg` (tidak dimasukkan ke git atas sebab privasi; letak semula dalam folder ini untuk render).

## Peraturan edit
- Semua poin yang disebut masuk, **ayat/poin ulang dibuang** (setiap poin sekali sahaja, ambil ayat paling lengkap).
- **Ayat lengkap sahaja** — potong tepat lepas habis cakap; dalam crossfade audio senyap, jadi tiada ayat separuh.
- **Disusun semula** ikut aliran logik (bukan urutan rakaman): hook → beli lagi/repeat → cutting & harga → saiz → detail → selesa → unisex → cara pakai → warna/saiz → CTA.
- **Scene sebelah tak sama**: framing selang-seli penuh ↔ dekat (1.18x), crossfade pendek 0.12s, potong tepat pada suara (tiada jeda panjang), + B-roll budak pakai.

## 10 versi (cut.py `V`, build.py `HOOKS`) — beza hook + tukar 2-3 scene
| V | Hook (suara) | Teks hook | Footage hook |
|---|---|---|---|
| 1 | Korang nak nampak anak korang tu stylo mahal? | Nak Anak Nampak Mahal? / STYLO / Barrel Pant | navy (dekat) |
| 2 | Kalau tak best, kita tak akan repeat sampai tiga helai | Kalau Tak Best, Takkan / REPEAT 3X / Barrel Pant Ni! | grey+navy |
| 3 | Kita tak grab satu, kita grab lagi, tambah warna grey | Tak Cukup Satu, / BELI LAGI! / Tambah Warna Grey | grey |
| 4 | Auto nampak handsome, auto nampak tinggi, memang stylo | Pakai Je Terus / AUTO TINGGI / & Handsome! | gambar budak |
| 5 | Harga bawah dua puluh tapi dapat cutting serius cantik | Harga Bawah / RM20?! / Cutting Serius Cantik | grey+navy |
| 6 | Mami cari pants anak senang mix & match… grab yang ini | Mami Cari Seluar Anak? / MIX & MATCH / Senang Gila! | video budak (slow-mo) |
| 7 | Anak saya tak suka jenis kecil-kecil, suka jenis macam ni | Anak Tak Suka Ketat? / LOOSE FIT / Barrel Pant | grey |
| 8 | Ini ringan, breathable… memang selesa | Anak Aktif? / RINGAN! / & Breathable | navy |
| 9 | Unisex, lelaki perempuan boleh pakai | Lelaki? Perempuan? / UNISEX / Dua-Dua Boleh! | grey |
| 10 | Tengok cutting dia jadi belon, memang cantik, memang stylo | Tengok Cutting Dia! / BELON / Memang Stylo | grey |

Bila ayat hook sama dengan poin dalam badan, poin itu dibuang/dipendekkan (cth V5 guna `cutA`, V10 guna `tulangA`, V4 tamat `close`, V6 tiada `hoodie`).
Hook dizoom 1.25x supaya produk besar; scene lain selang-seli penuh/dekat.

## Cara guna
`./render_all.sh` → `../video/BarrelPantGrey_V1..V10.mp4` (perlu `broll_kids.mov` + `kids.jpg` dalam folder ini; tidak dalam git).

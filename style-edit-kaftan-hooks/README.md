# Kaftan Zebra — 3 versi HOOK KUAT di depan (gaya Misty Brooch)

Setiap versi = **klip hook 1.9–2.8s** (petikan ayat paling power dari footage sendiri, dengan suara asal) →
flash putih + whoosh → video penuh v2 (`../style-edit-kaftan-brooch`, teks & motion sebijik, masa dianjak).

| Versi | Klip footage | Teks hook | Audio hook (unik) |
|---|---|---|---|
| h1 | 64.65–66.5s "orang tak perasan ini baju tidur" | Orang Tak Perasan / Ni Baju Tidur! 😳 | `hk_impact` — swish + thump bass lembut + kilau |
| h2 | 5.75–8.55s "harga sangat-sangat murah" | Harga / Murah Gila! 😍 | `hk_kaching` — loceng cerah + gemerincing syiling |
| h3 | 73.0–75.3s "dah beribu dah terjual" (tunjuk telefon) | Dah Beribu / Terjual! 🔥 | `hk_celebrate` — pop + pluck naik + percikan kilau |

Gaya hook: Lexend Mega 700 44px putih, bayang, garis 96x4px. Masuk baris demi baris (pop 1.35→1 + blur→jelas, `back.out`),
kamera punch-in 1.16→1.03 lalu tolak perlahan. Semua audio hook berbeza dari video 1 (`airy_swell`) & video 2 (`harp_rise`).

## Cara guna
```
python3 sfx_hooks.py
ffmpeg -ss 64.65 -i assets/footage.mp4 -t 1.85 ... assets/hook_h1.mp4   # (h2: -ss 5.75 -t 2.8, h3: -ss 73.0 -t 2.3)
python3 build.py h1 && npx hyperframes render . -q delivery --video-frame-format png -o FINAL.mp4
```
`assets/footage.mp4` & `assets/hook_*.mp4` tak di-commit.

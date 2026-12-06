# Kaftan Zebra — set hook ke-2 (video 6, 7, 8)

Hook, intro & gaya edit berbeza untuk setiap video, dan tak sama dengan 5 video sebelum ni.
Asas tetap gaya Misty Brooch (Lexend Mega putih, posisi ruang kosong yang sama, tak tutup muka/produk).
5 frame pantas di awal footage asal (0.17s) dipotong supaya peralihan dari hook licin.

| Video | Hook (klip footage) | Teks hook | Audio hook | Gaya edit |
|---|---|---|---|---|
| 6 `h4` | 58.2–61.05s "janganlah grab satu, grab banyak-banyak" | Jangan Grab / Satu Je! 🛒 | `hk_poppop` — pop bertangga + bass | **A Word Pop**: perkataan muncul satu-satu (pop), kamera condong sikit (tilt ±1.2°), peralihan zoom-blur, SFX `word_pop` |
| 7 `h5` | 31.3–34.45s "pakai ke kampung pun recommend, tak seksi" | Balik Kampung / Pun Sesuai! 🏡 | `hk_shutter` — klik kamera + desir kertas | **B Label**: teks dalam bingkai garis nipis, menyapu dari tepi; hook masuk gaya polaroid; kamera pan; peralihan slide; SFX `label_swipe` |
| 8 `h6` | 78.45–81.85s "gerak cepat sementara corak ada lagi" | Cepat! / Corak Laju / Habis ⏳ | `hk_tick` — tik-tok jam + chime | **C Wipe**: teks didedah sapuan kiri→kanan, garis menegak di sisi, bar masa mengecil pada hook, kamera zoom-out lembut, peralihan flash; SFX `wipe_tick` / `soft_chime` |

## Cara guna
```
python3 sfx_hooks2.py
ffmpeg -ss 58.2 -i assets/footage.mp4 -t 2.85 ... assets/hook_h4.mp4    # h5: -ss 31.3 -t 3.15 · h6: -ss 78.45 -t 3.4
ffmpeg -ss 0.1667 -i assets/footage.mp4 ... assets/main_trim.mp4
python3 build.py h4 && npx hyperframes render . -q delivery --video-frame-format png -o FINAL.mp4
```

# Style Edit — Boxer Pokémon (gaya Brooch Misty: elegan, minimal, TIADA TEKS)

Template HyperFrames 9:16 (1080x1920, 30fps). Footage asal tak diubah warna, tiada grading/filter.

## Susunan (hook paling kuat di depan)
`cut.py` susun semula footage asal:
1. **HOOK 0–7.4s**: "Cari yang betul-betul murah, betul-betul cantik, betul-betul berkualiti… harga murah mampu milik" (sumber 14.18–21.55)
2. Pembukaan asal (Pikachu reveal) 0–14.18
3. 21.62–53.28, buang ayat berulang (28.75–34.40) + tersasul/senyap kecil.
Durasi akhir 46.1s.

## Motion
- Buka: zoom 1.16→1.0 + blur-in 12px→0 (0.45s).
- 3 transisi utama: zoom-through (scale 1.14 + blur 7px sekejap) + whoosh / swell-hit.
- Jump cut kecil: punch zoom 1.07→1.0.
- Drift perlahan setiap segmen (scale 1.02↔1.07, x ±8px).
- Aksen produk: tap zoom 1.05→1.0 atau breathe 1.0↔1.035.

## Audio (dijana `audio_gen.py`, original & bebas royalti)
- `music.wav`: lo-fi elegan 98 BPM (EP + pad + pluck + shaker), vol 0.13 bawah suara.
- SFX: `swell_hit`, `whoosh_soft`, `shimmer`, `ting`, `pop_soft`, `fabric`, `riser`.

## Cara guna
`python3 cut.py <src.mov>` → `python3 audio_gen.py` → `python3 build.py` → `npx hyperframes lint .` → `npx hyperframes render . -q delivery --video-frame-format png -o FINAL.mp4`

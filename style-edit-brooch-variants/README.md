# Brooch — 4 versi hook (motion slow + SFX lembut)

Satu footage, 4 susunan berbeza supaya hook paling kuat di depan. Transkrip & storyboard: `STORYBOARD.md`.

| Versi | Hook pembuka | Output |
|---|---|---|
| `v1_problem_tembus` | Masalah banyak layer → "tapi yang ini tidak" | `video/Brooch_v1_problem_tembus.mp4` |
| `v2_jarum_tajam` | Close-up jarum: "Tengok, sangat-sangat tajam…" | `video/Brooch_v2_jarum_tajam.mp4` |
| `v3_masuk_mesin` | "Masuk mesin pun dia tak tanggal weh!" | `video/Brooch_v3_masuk_mesin.mp4` |
| `v4_tebal_tembus` | Demo: "Walaupun ni tebal… tembus!" | `video/Brooch_v4_tebal_tembus.mp4` |

## Gaya
- Font Lexend Mega 600 (hook 34px, kata kunci 30px) + garis kecil — sama macam `style-edit-brooch/`.
- Motion slow: zoom hanyut 1.00↔1.05 setiap segmen (sine), teks fade + naik 0.7s, keluar 0.45s. Tiada punch zoom.
- SFX lembut (`sfx_soft.py`): `soft_bell` (hook, 0.18), `soft_chime` (kata kunci, 0.16), `soft_whoosh` (cut tanpa teks, 0.12).
- Audio cut: fade 30–40ms di setiap sambungan.

## Cara guna
1. Segmen & susunan: edit `variants.py`.
2. `python3 sfx_soft.py` → `python3 build.py ../style-edit-brooch/assets/footage.mp4` (potong footage + jana `index.html` setiap versi).
3. `cd v1_problem_tembus && npx hyperframes render . -q delivery --video-frame-format png -o FINAL.mp4`

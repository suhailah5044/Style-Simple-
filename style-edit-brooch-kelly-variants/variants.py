# Footage v2 (Drive 1LFEtHM…, ayat "rosakkan korang punya tudung" lengkap).
# Segmen footage asal (saat) + teks overlay (teks prompt sebijik). Lihat STORYBOARD.md.
SEG = {
    "A":  (0.00, 3.40,  "Sharp Stainless Steel Pin"),
    "B":  (3.42, 7.20,  "Banyak layer? Still boleh masuk!"),
    "C":  (7.90, 13.70, "Smooth &amp; Easy Piercing"),
    "D":  (16.10, 21.88, "Less Fabric Damage"),
    "E":  (23.80, 25.72, "Brooch kecil, function memang besar!"),
    "E2": (26.26, 27.55, None),
    "F":  (27.62, 32.05, "Lightweight &amp; Practical"),
    "G1": (32.08, 34.02, None),
    "G2": (34.04, 36.82, "Cucuk mudah, tudung pun selamat!"),
    "H":  (36.86, 39.30, "Secure Hijab Folds"),
    "J":  (42.70, 45.48, "Finally, jumpa brooch yang smooth!"),
    "K":  (45.55, 48.80, "Perfect For Hijab Styling"),
    "L":  (48.88, 53.78, "Glittery &amp; Elegant"),
    "M":  (53.80, 56.12, "2 Pcs Per Set"),
}
BODY = ["A", "B", "C", "D", "E", "E2", "F", "G1", "G2", "H", "J", "K", "L", "M"]

def order(first):
    return [first] + [k for k in BODY if k != first]

# versi: (susunan, hook 2 baris)
VARIANTS = {
    "v1_sekali_cucuk": (order("C"),  ("Jarum tajam,", "sekali cucuk settle!")),
    "v2_jarum_tajam":  (order("G2"), ("Cucuk mudah,", "tudung pun selamat!")),
    "v3_tudung_mahal": (order("D"),  ("Tak nak dah", "tudung berlubang!")),
    "v4_tebal_masuk":  (order("B"),  ("Tudung tebal pun", "boleh masuk!")),
}

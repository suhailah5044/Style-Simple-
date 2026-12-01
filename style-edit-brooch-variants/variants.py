# Segmen footage asal (saat) + kata kunci (teks prompt sebijik). Lihat STORYBOARD.md.
SEG = {
    "A":  (0.00, 5.66,  "Easy pin, easy styling!"),
    "B":  (5.72, 10.80, "Panjang &amp; sturdy!"),
    "C":  (10.80, 15.22, "Jarum tajam, cucuk pun smooth!"),
    "C2": (11.30, 15.22, "Jarum tajam, cucuk pun smooth!"),   # mula dari "tengok..."
    "D":  (15.56, 20.30, "Banyak layer? No problem!"),
    "E":  (20.40, 26.30, "Tak payah struggle!"),
    "E2": (21.20, 26.30, "Tak payah struggle!"),              # mula dari "walaupun ni tebal..."
    "F":  (26.59, 30.47, "Small but useful!"),
    "G":  (30.96, 38.88, None),
    "H":  (39.20, 48.08, "Brooch yang lebih catchy"),
    "I":  (48.46, 55.22, "Cantik, practical &amp; affordable!"),
    "K":  (62.66, 66.95, "Secure fit, kemas je!"),
}
HOOK = ("No more struggle", "cucuk brooch!")
VARIANTS = {
    "v1_problem_tembus": ["D", "E", "A", "B", "C", "F", "G", "H", "I", "K"],
    "v2_jarum_tajam":    ["C2", "D", "E", "A", "B", "F", "G", "H", "I", "K"],
    "v3_masuk_mesin":    ["K", "A", "B", "C", "D", "E", "F", "G", "H", "I"],
    "v4_tebal_tembus":   ["E2", "D", "A", "B", "C", "F", "G", "H", "I", "K"],
}

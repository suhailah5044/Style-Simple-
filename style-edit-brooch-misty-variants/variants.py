# Footage: upload copy_DF52C3B1…mp4 (56.5s, 720x1280). Lihat STORYBOARD.md.
# Sempadan setiap segmen dipotong di senyap antara ayat -> ayat sentiasa habis.
# SEG[k] = (mula, tamat, [(teks USP sebijik, kumpulan)])
#   kumpulan "baby"/"long" -> label kecil di atas teks;  "__CMP__" -> overlay perbandingan
SEG = {
    "A":  (0.15, 2.15,  []),                                            # "Daripada Misty ni memang sangat-sangat best."
    "B":  (2.15, 5.85,  [("Stainless steel sharp pin", "baby")]),       # "Korang tengok je punya jarum, memang sharp…"
    "C":  (5.90, 11.58, [("Saiz mini, cute sangat!", "baby")]),         # "Memang tak sangkut-sangkut. Sekali cucuk je…"
    "D":  (11.60, 14.88, [("Glittery design yang cantik", "baby")]),    # "Yang paling best, brooch ni tak rosakkan tudung kita."
    "E":  (14.92, 19.90, [("Sesuai untuk styling tudung", "baby")]),    # "So kalau kita buat layering dekat bawal pun mudah."
    "F":  (22.52, 26.80, [("Small size, sweet look", "baby")]),         # "Small size but very useful…"
    "G":  (26.80, 32.95, [("Sesuai untuk styling bahu", "long")]),      # "Lagi-lagi bahagian sini tebal kan…"
    "H":  (33.10, 36.98, [("Design panjang, lebih catchy!", "long")]),  # "Korang tengok. Nampak tak? Terus tembus, wah!"
    "I1": (36.98, 38.16, []),                                           # "Memang sangat-sangat recommend."
    "IJ": (38.18, 48.30, [("Nampak menyerlah bila pakai", "long"),      # "Kalau korang tengah cari brooch… beli set macam ni. Cantik kan?"
                          ("Glittery &amp; sparkling finish", "long"),
                          ("Pilihan warna cantik", "long"),
                          ("__CMP__", None)]),
    "L1": (49.98, 50.77, [("Pilih ikut style favourite!", None)]),      # "Tolonglah grab."
    "L2": (50.80, 55.25, [("Available in pretty colours", None)]),      # "Lagi-lagi nak raya ni, tak nak tudung rosak…"
    "L3": (55.30, 56.20, []),                                           # "Grab this one!"
}
KICK = {"baby": "Kelly Baby (Mini Size)", "long": "Kelly Long (Shoulder Size)"}
CMP = ("Dua pilihan saiz berbeza", "Kelly Long – Shoulder Size", "Kelly Baby – Mini Size")

BODY = ["A", "B", "C", "D", "E", "F", "G", "H"]
CLOSE = ["I1", "IJ", "L1", "L2", "L3"]

# Hook 0-5s (teks user sebijik; setiap ayat jadi satu baris)
HOOKS = {
    1: "Girls, kalau sayang your tudung, please choose your brooch wisely. Cantik tu penting, but kena jaga kain sekali tau!",
    2: "Sis, tudung dah mahal-mahal. Jangan main cucuk je! Better pilih brooch yang sesuai, baru confident nak pakai hari-hari.",
    3: "Eh korang, pernah tak buka brooch? Sekali benang tudung ikut tertarik! Sebab tu pin design pun kena alert tau!",
    4: "Kalau tudung favourite, mestilah nak jaga elok-elok. So pilih brooch yang cantik and suitable dengan material tudung!",
    5: "Seriously, brooch ni nampak small. Tapi boleh buat outfit nampak extra pretty! Just make sure pilih pin yang sesuai.",
    6: "Girls, jangan tengok design sahaja. Check pin dia juga! Kita nak cantik, but at the same time nak jaga tudung.",
    7: "Siapa suka collect tudung? Haa, mesti faham feeling ni! Sayang sangat kalau kain tersangkut sebab salah pilih brooch.",
    8: "Simple brooch, but look so pretty! Senang nak match dengan tudung. Daily wear pun nampak more polished!",
    9: "Kalau jenis suka pakai tudung lembut, please be careful pilih brooch. Tak naklah kain mudah tersangkut bila buka nanti!",
    10: "This is your reminder, girls! Jangan asal cantik terus grab. Choose wisely sebab tudung pun kena jaga!",
}

# font: (nama, fail woff2, berat, skala saiz)
FONTS = {
    "poppins":   ("Poppins", "poppins-latin-600-normal.woff2", 600, 1.00),
    "montserrat":("Montserrat", "montserrat-latin-600-normal.woff2", 600, 1.00),
    "playfair":  ("Playfair Display", "playfair-display-latin-600-normal.woff2", 600, 1.12),
    "dmsans":    ("DM Sans", "dm-sans-latin-600-normal.woff2", 600, 1.06),
    "quicksand": ("Quicksand", "quicksand-latin-700-normal.woff2", 700, 1.06),
    "nunito":    ("Nunito", "nunito-latin-700-normal.woff2", 700, 1.06),
    "josefin":   ("Josefin Sans", "josefin-sans-latin-600-normal.woff2", 600, 1.12),
    "outfit":    ("Outfit", "outfit-latin-600-normal.woff2", 600, 1.06),
    "sora":      ("Sora", "sora-latin-600-normal.woff2", 600, 0.95),
    "lexend":    ("Lexend Mega", "LexendMega.woff2", 600, 0.82),
}

# 10 video: intro (klip suara paling kuat, semua berbeza) + hook + font + benih susunan scene tengah
VIDEOS = {
    "m01_tembus_bahu":   ("H",  2,  "poppins",    1),
    "m02_jarum_sharp":   ("B",  6,  "montserrat", 2),
    "m03_nak_raya":      ("L2", 1,  "playfair",   3),
    "m04_tak_sangkut":   ("C",  9,  "dmsans",     4),
    "m05_jaga_tudung":   ("D",  4,  "quicksand",  5),
    "m06_small_useful":  ("F",  5,  "nunito",     6),
    "m07_bahagian_tebal":("G",  3,  "josefin",    7),
    "m08_layering":      ("E",  8,  "outfit",     8),
    "m09_reminder":      ("IJ", 10, "sora",       9),
    "m10_misty_best":    ("A",  7,  "lexend",     10),
}


def order(first, seed):
    """Intro dulu, kemudian scene tengah dengan 2-3 pertukaran (lain setiap video), penutup tetap di hujung."""
    import random
    r = random.Random(seed * 7919)
    body = [k for k in BODY if k != first]
    for _ in range(2 + seed % 2):
        i, j = r.sample(range(len(body)), 2)
        body[i], body[j] = body[j], body[i]
    close = [k for k in CLOSE if k != first]
    return [first] + body + close


# ---------- tambahan m02+ : intro scene bertukar + popup ----------
ENHANCED = {n for n in VIDEOS if n != "m01_tembus_bahu"}

# cutaway intro (video sahaja, suara intro jalan terus): (nama, mula asal, tempoh)
CUTAWAYS = [("needle", 2.40, 0.9), ("tembus", 35.75, 0.9), ("set", 55.30, 0.9),
            ("card", 25.00, 0.9), ("chin", 8.40, 0.9)]
CUT_AT = (1.35, 2.85)          # masa dalam video (s)

# popup gambar produk: nama -> (masa asal, crop x, y, saiz) dalam footage 720x1280
POPS = {"needle": (3.0, 60, 420, 320), "card": (25.4, 180, 560, 340),
        "shoulder": (39.2, 380, 680, 300), "set": (46.0, 300, 740, 330)}
# segmen mana keluar popup (bukan segmen intro)
POP_AT = {"A": "needle", "D": "shoulder", "E": "card", "L2": "set"}


def cutaways(first, seed):
    s, e = SEG[first][:2]
    pool = [c for c in CUTAWAYS if c[1] + c[2] < s or c[1] > e]
    pool = pool[seed % len(pool):] + pool[:seed % len(pool)]
    return [(c[0], c[1], c[2], t) for c, t in zip(pool[:2], CUT_AT)]

import subprocess,json,sys
# Segmen bersih (ayat ulang dah dibuang) — masa dalam src.mov
S={
 "A":[0.0,4.06],    # Saya grab seluar anak cutting barrel pants. Serius cantik gila.
 "B":[4.05,5.9],    # Dia yang tak beli memang sangat-sangat rugi
 "C":[12.5,15.94],  # Sangat halus, sangat cantik. Material dia tak apa-apa.
 "D":[15.94,17.52], # Kalau mami tengok sangat kemas tau.
 "E":[17.66,19.42], # Pinggang dia elastik, fully getah.
 "F":[20.68,22.58], # Bila anak kita pakai memang selesa.
 "G":[22.7,29.96],  # Ada poket kiri & kanan… navy blue untuk anak 11 nak masuk 12 tahun.
 "H":[30.1,33.72], # Memang cantik bila anak pakai, on point, nampak stylo.
 "I":[33.72,35.56], # Mami tengah cari seluar jenis barrel pants?
 "J":[35.56,36.72], # Dia tengah trending sekarang ni.
 "K":[37.6,41.24], # Harga murah je, jahitan kemas. Sesuai budak sekolah rendah.
 "L":[41.42,42.24], # Confirm dia orang suka.
 "M1":[47.15,48.11], # Tolonglah grab okay.
 "M2":[48.12,50.4], # Serius memang cantik sangat-sangat, tak menyesal pun beli.
}
# 5 versi — beza ayat pembuka (hook 3s pertama)
V={
 1:"A B C D E F G H I J K L M1 M2",       # hook: "Saya grab… cantik gila"
 2:"H A C D E F G I J K L B M1 M2",       # hook: "Cantik bila anak pakai, on point, stylo"
 3:"I J A C D E F G H K L B M1 M2",       # hook: "Mami cari barrel pants? Tengah trending"
 4:"B A C D E F G H I J K L M1 M2",       # hook: "Yang tak beli memang rugi"
 5:"M2 A C D E F G H I J K L B M1",       # hook: "Serius cantik, tak menyesal beli"
}
def seg(v): return [S[k] for k in V[v].split()]
if __name__=="__main__":
    v=int(sys.argv[1]); SEG=seg(v)
    f=";".join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b-a-0.03:.2f}:d=0.03[a{i}]" for i,(a,b) in enumerate(SEG))
    f+=";"+"".join(f"[v{i}][a{i}]" for i in range(len(SEG)))+f"concat=n={len(SEG)}:v=1:a=1[v][a]"
    subprocess.run(["ffmpeg","-v","error","-y","-i","src.mov","-filter_complex",f,"-map","[v]","-map","[a]","-c:v","libx264","-crf","15","-preset","medium","-pix_fmt","yuv420p","-color_primaries","bt709","-color_trc","bt709","-colorspace","bt709","-c:a","aac","-b:a","192k","assets/footage.mp4"],check=True)
    print("DUR",round(sum(b-a for a,b in SEG),2))

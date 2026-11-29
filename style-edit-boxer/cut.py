# Susun semula footage: HOOK dulu, buang ayat berulang. Tiada perubahan warna.
import subprocess,sys
SRC=sys.argv[1]
SEG=[(14.18,21.55),(0.0,14.18),(21.62,28.75),(34.40,37.30),(38.15,39.18),(39.78,53.28)]
fc=[];n=len(SEG)
for i,(a,b) in enumerate(SEG):
    d=b-a
    fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}]")
    fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={d-0.03:.3f}:d=0.03[a{i}]")
fc.append("".join(f"[v{i}][a{i}]" for i in range(n))+f"concat=n={n}:v=1:a=1[v][a]")
subprocess.run(["ffmpeg","-v","error","-y","-i",SRC,"-filter_complex",";".join(fc),"-map","[v]","-map","[a]",
 "-c:v","libx264","-crf","12","-preset","slow","-pix_fmt","yuv420p","-r","30",
 "-color_primaries","bt709","-color_trc","bt709","-colorspace","bt709",
 "-c:a","aac","-b:a","256k","-ar","48000","-movflags","+faststart","assets/footage.mp4"],check=True)
t=0
for a,b in SEG: print(f"{a:6.2f}-{b:6.2f} -> out {t:6.2f}"); t+=b-a
print("DUR",round(t,2))

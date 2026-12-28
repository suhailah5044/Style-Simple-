import subprocess,json,sys
# Semua segmen = ayat lengkap [mula_cakap, habis_cakap] dalam src.mp4 (poin ulang dibuang).
S={
 "stylo":[33.22,37.92],   # Korang nak nampak anak korang tu stylo mahal? Pakai barrel pants ni memang cantik, memang stylo.
 "grab":[0.0,3.96],       # Kita tak grab satu, kita grab lagi, kita tambah lagi warna dekat anak, warna grey.
 "rep3":[19.58,22.0],     # Kalau tak best, kita tak akan repeat sampai tiga helai.
 "cut":[4.08,9.66],       # Serius cutting barrel pants memang cantik, harga bawah dua puluh tapi dapat cutting serius cantik.
 "cutA":[4.08,6.56],      # Serius cutting barrel pants ni, serius memang cantik.   (bila "harga" jadi hook)
 "harga":[6.68,9.66],     # Harga bawah dua puluh tapi korang akan dapat cutting yang serius cantik ini.
 "size":[9.82,17.82],     # Saya ambil untuk anak 10 & 12 tahun, saiz 150 & 160.
 "tulang":[59.56,65.84],  # Depan ada jahitan tertulang, style belon macam ni memang smart, belakang dia macam ni.
 "tulangA":[59.56,61.8],  # Dekat bahagian depan ni kan ada jahitan tertulang.   (bila "belon" jadi hook)
 "belon":[49.68,52.6],    # Kalau korang tengok cutting dia jadi belon macam ni, memang cantik, memang stylo.
 "ping":[45.46,48.08],    # Pinggang dia fully getah, ada kocek kiri dan juga kanan.
 "jahit":[28.38,29.36],   # Jahitan kemas.
 "ringan":[86.2,89.38],   # Ini ringan, breathable, kalau anak nak bergerak tu memang selesa.
 "suka":[89.8,93.86],     # Macam anak saya, dia tak suka jenis kecil-kecil, dia memang suka pakai jenis begini macam ni.
 "unisex":[31.6,33.02],   # Memang sesuai untuk anak lelaki dan juga perempuan.
 "unisex2":[57.04,59.3],  # Unisex, lelaki perempuan boleh pakai.
 "hoodie":[52.66,56.84],  # Kalau anak nak matchkan dengan hoodie, dengan t-shirt memang handsome tau.
 "mix":[78.16,84.22],     # Kalau mami tengah cari pants anak senang nak mix & match dengan apa-apa outfit, grab yang ini, sangat-sangat stylo.
 "auto":[70.16,73.26],    # Auto nampak handsome, auto nampak tinggi, memang stylo.
 "warna":[100.44,104.6],  # Serius memang cantik, banyak pilihan warna dekat bakul kuning, pilihan size pun banyak.
 "cta":[105.06,111.72],   # Tolonglah grab sebab bila anak pakai auto nampak handsome, auto nampak tinggi, memang love sangat-sangat. Serius memang cantik.
 "close":[110.98,111.72], # Serius memang cantik.
}
# 10 versi: segmen pertama = hook. Setiap versi tukar susunan 2-3 scene.
V={
 1:"stylo grab rep3 cut size tulang ping jahit ringan suka unisex hoodie warna cta",
 2:"rep3 grab cut stylo size ping tulang jahit suka ringan unisex hoodie warna cta",
 3:"grab rep3 stylo cut size tulang jahit ping ringan suka hoodie unisex warna cta",
 4:"auto grab rep3 size cut tulang ping jahit unisex ringan suka hoodie warna close",
 5:"harga grab rep3 cutA stylo size ping tulang jahit ringan suka hoodie unisex warna cta",
 6:"mix grab rep3 cut stylo size tulang ping jahit suka ringan unisex warna cta",
 7:"suka grab rep3 cut stylo size jahit ping tulang ringan unisex hoodie warna cta",
 8:"ringan grab rep3 cut size stylo tulang ping jahit suka hoodie unisex warna cta",
 9:"unisex2 rep3 grab cut stylo size tulang jahit ping ringan suka hoodie warna cta",
 10:"belon grab rep3 stylo cut size ping tulangA jahit ringan suka unisex hoodie warna cta",
}
X=0.12  # crossfade pendek & lembut; audio senyap dalam zon crossfade -> hampir tiada jeda, ayat tak terpotong
import numpy as np,wave
_wf=wave.open("audio.wav");_A=np.frombuffer(_wf.readframes(_wf.getnframes()),np.int16).astype(np.float32)/32768;_SR=_wf.getframerate()
def _db(t0,t1):
    i0,i1=int(t0*_SR),int(t1*_SR);x=_A[max(0,i0):i1]
    return 20*np.log10(np.sqrt(np.mean(x**2))+1e-9) if len(x) else -120
def tight(a,b,th=-30,w=0.02):
    # potong tepat pada suara: buang senyap di awal/hujung ayat, tapi jangan lebih dari had Whisper (tak ambil perkataan lain)
    t=a
    while t<a+0.25 and _db(t,t+w)<th: t+=w
    a2=max(a-0.03,t-0.03,0)
    t=b
    while t>b-0.25 and _db(t-w,t)<th: t-=w
    return a2,min(b+0.03,t+0.05)
def plan(v):
    K=V[v].split();S=[tight(*globals()['S'][k]) for k in K];out=[];t=0
    for i,(a,b) in enumerate(S):
        pre=0.02 if i==0 else X; post=0.5 if i==len(S)-1 else X
        L=(b-a)+pre+post
        out.append(dict(k=K[i],a=a,b=b,pre=pre,post=post,L=L,off=t,speech=[round(t+pre,2),round(t+pre+b-a,2)]))
        t+=L-X
    return out,round(t+X,2)
if __name__=="__main__":
    import os
    v=int(sys.argv[1]);P,DUR=plan(v);os.makedirs("segs",exist_ok=True)
    for i,p in enumerate(P):
        s=p["a"]-p["pre"];L=p["L"]
        z=1.25 if i==0 else (1.0 if i%2 else 1.18)   # hook dekat (kuat); lepas tu selang-seli penuh <-> dekat
        cw=int(720/z)//2*2;ch=int(1280/z)//2*2
        vf=f"crop={cw}:{ch}:{(720-cw)//2}:{int((1280-ch)*0.4)},scale=1080:1920:flags=lanczos,fps=30,format=yuv420p,setsar=1"
        af=f"afade=t=in:st={max(0,p['pre']-0.03):.3f}:d=0.03,afade=t=out:st={p['pre']+p['b']-p['a']+0.02:.3f}:d=0.05"
        pad=max(0,-s)   # ayat bermula di 0:00 -> tambah ruang (frame pertama + senyap) supaya tak terpotong
        if pad: vf=f"tpad=start_duration={pad:.3f}:start_mode=clone,"+vf; af=f"adelay={int(pad*1000)}:all=1,"+af
        subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{max(0,s):.3f}","-t",f"{L-pad:.3f}","-i","src.mp4","-vf",vf,"-af",af,
          "-c:v","libx264","-crf","14","-preset","fast","-c:a","pcm_s16le","-ar","48000","-ac","2",f"segs/s{i}.mov"],check=True)
    ins=[];f=[]
    for i in range(len(P)): ins+=["-i",f"segs/s{i}.mov"]
    vl="0:v";al="0:a"
    for i in range(1,len(P)):
        f.append(f"[{vl}][{i}:v]xfade=transition=fade:duration={X}:offset={P[i]['off']:.3f}[vx{i}]")
        f.append(f"[{al}][{i}:a]acrossfade=d={X}:c1=tri:c2=tri[ax{i}]")
        vl=f"vx{i}";al=f"ax{i}"
    subprocess.run(["ffmpeg","-v","error","-y",*ins,"-filter_complex",";".join(f),"-map",f"[{vl}]","-map",f"[{al}]",
      "-c:v","libx264","-crf","15","-preset","medium","-pix_fmt","yuv420p","-color_primaries","bt709","-color_trc","bt709","-colorspace","bt709",
      "-c:a","aac","-b:a","192k","assets/footage.mp4"],check=True)
    json.dump(dict(ver=v,dur=DUR,seg=[p["speech"] for p in P],keys=[p["k"] for p in P],src=[[p["a"],p["b"]] for p in P]),open("plan.json","w"))
    print("DUR",DUR,[p["speech"] for p in P])

# SFX hook set ke-2 — semua baru (tak sama dengan airy_swell, harp_rise, hk_impact, hk_kaching, hk_celebrate)
import numpy as np, wave
from scipy.signal import butter, lfilter
SR=48000; rng=np.random.default_rng(33)
def t(d): return np.arange(int(SR*d))/SR
def save(n,x,g=0.8):
    x=x/(np.max(np.abs(x))+1e-9)*g
    x=x*np.minimum(1,np.arange(len(x))[::-1]/(SR*0.02))
    d=(np.column_stack([x,x])*32767).astype(np.int16)
    w=wave.open(f"sfx/{n}.wav","wb");w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(d.tobytes());w.close()
def place(total,parts):
    out=np.zeros(int(SR*total))
    for off,s in parts:
        i=int(SR*off); n=min(len(s),len(out)-i); out[i:i+n]+=s[:n]
    return out
def bp(x,lo,hi): b,a=butter(2,[lo/(SR/2),hi/(SR/2)],'band'); return lfilter(b,a,x)
def bell(f,d,dec): tt=t(d); return sum(a*np.sin(2*np.pi*f*m*tt) for m,a in ((1,1),(2.0,.25),(3.0,.08)))*np.exp(-dec*tt)*np.minimum(1,tt/0.003)
def pop(f0,f1,d=0.16):
    tt=t(d); return np.sin(2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-tt*45))/SR)*np.exp(-tt*28)*np.minimum(1,tt/0.002)
# hk_poppop — bubble pop bertangga naik (setiap baris hook) + bass lembut
tt=t(0.6); bass=np.sin(2*np.pi*70*tt)*np.exp(-tt*8)*np.minimum(1,tt/0.005)
save("hk_poppop", place(1.4,[(0,bass*0.6)]+[(0.06+i*0.16,pop(900+i*250,300+i*120)) for i in range(4)]+[(0.75,bell(3520,0.6,9)*0.2)]))
# word_pop — pop kecil untuk teks gaya A
save("word_pop", place(0.3,[(0,pop(1100,420,0.2))]),0.6)
# hk_shutter — klik kamera + desir kertas (polaroid)
n=rng.standard_normal(int(SR*0.03)); click=bp(n,1500,9000)*np.exp(-np.linspace(0,1,len(n))*6)
n2=rng.standard_normal(int(SR*0.05)); click2=bp(n2,800,6000)*np.exp(-np.linspace(0,1,len(n2))*8)
n3=rng.standard_normal(int(SR*0.5)); swish=bp(n3,600,4000)*np.sin(np.pi*np.linspace(0,1,len(n3)))**2
save("hk_shutter", place(1.3,[(0,click),(0.07,click2*0.8),(0.25,swish*0.35),(0.6,bell(1760,0.7,6)*0.25)]))
# label_swipe — desir pendek untuk teks gaya B
n=rng.standard_normal(int(SR*0.3)); save("label_swipe", bp(n,1200,7000)*np.sin(np.pi*np.linspace(0,1,len(n)))**3, 0.5)
# hk_tick — tik-tok jam x4 + chime lembut (urgency)
def tick(f): n=rng.standard_normal(int(SR*0.04)); return bp(n,f,f*2.2)*np.exp(-np.linspace(0,1,len(n))*10)
save("hk_tick", place(1.6,[(i*0.22,tick(2200 if i%2==0 else 1600)) for i in range(5)]+[(1.0,bell(1568,0.6,5)*0.4),(1.06,bell(2093,0.55,6)*0.3)]))
# wipe_tick — tik halus untuk teks gaya C
save("wipe_tick", place(0.25,[(0,tick(2600))]), 0.5)

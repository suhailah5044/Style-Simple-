# Muzik latar original (procedural) - berbeza setiap varian: seed, BPM, key, progression, corak arp
import numpy as np, wave, sys
from scipy.signal import butter, sosfilt
SR=48000
PROGS=[[[53,57,60,64],[50,53,57,60,64],[46,50,53,57],[48,53,55,57]],   # Fmaj7 Dm9 Bbmaj7 Csus
       [[48,52,55,59],[45,48,52,55],[41,45,48,52],[43,47,50,53]],      # Cmaj7 Am7 Fmaj7 G7
       [[50,53,57,60],[46,50,53,57],[43,46,50,53],[45,49,52,55]],      # Dm7 Bbmaj7 Gm7 A7
       [[52,55,59,62],[48,52,55,59],[45,48,52,55],[47,50,54,57]]]      # Em7 Cmaj7 Am7 Bm7
ARPS=[[0,2,1,3,2,1,3,2],[0,1,2,3,2,1,0,2],[3,2,1,0,1,2,3,1],[0,2,3,2,1,2,3,1]]
def make(path,dur,seed,bpm,key,prog):
    rng=np.random.default_rng(seed); b=60/bpm; N=int(SR*dur); L=np.zeros(N); R=np.zeros(N)
    T=lambda d: np.arange(int(SR*d))/SR
    env=lambda n,a,r: np.minimum(1,np.arange(n)/SR/a)*np.exp(-np.arange(n)/SR*r)
    m2f=lambda m: 440*2**((m+key-69)/12)
    def add(x,t0,pan=0,g=1):
        i=int(t0*SR); n=min(len(x),N-i)
        if n>0: L[i:i+n]+=x[:n]*g*(1-pan); R[i:i+n]+=x[:n]*g*(1+pan)
    def ep(m,d):
        t=T(d); f=m2f(m); return np.sin(2*np.pi*f*t+np.sin(2*np.pi*f*t)*1.2*np.exp(-t*5))*env(len(t),.004,2.2)
    def pl(m,d):
        t=T(d); f=m2f(m); return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*env(len(t),.002,6)
    def pad(ms,d):
        t=T(d); x=sum(2*((t*m2f(m)*2**(dt/12))%1)-1 for m in ms for dt in(-.08,.08))
        x=sosfilt(butter(2,1400,"low",fs=SR,output="sos"),x); return x*np.minimum(1,t/.6)*np.minimum(1,(d-t)/.6)
    CH=PROGS[prog]; ARP=ARPS[prog]; bar=4*b
    for k in range(int(dur/bar)+1):
        t0=k*bar; ch=CH[k%4]
        add(pad([m+12 for m in ch[:3]],bar+.3),t0,0,.05); add(ep(ch[0]-12,bar),t0,0,.32)
        for j,s in enumerate([0,1.5,2.5]): add(ep(ch[1+j%3],1.2),t0+s*b,(-.2,.2,0)[j],.16)
        if k>=1:
            for i in range(8): add(pl(ch[ARP[i]%len(ch)]+24,.6),t0+i*b/2,(-.35 if i%2 else .35),.07)
            for s in (0,2):
                t=T(.25); add(np.sin(2*np.pi*np.cumsum(50+70*np.exp(-t*30))/SR)*np.exp(-t*14),t0+s*b,0,.35)
            for i in range(8):
                sh=sosfilt(butter(2,7000,"high",fs=SR,output="sos"),rng.standard_normal(int(SR*.06)))*env(int(SR*.06),.004,60)
                add(sh,t0+i*b/2+rng.uniform(-.006,.006),.15,.05 if i%2 else .025)
    mix=np.column_stack([L,R])
    for d,g in ((.031,.25),(.047,.2),(.073,.15),(.113,.1)):
        s=int(d*SR); mix[s:,0]+=mix[:-s,1]*g; mix[s:,1]+=mix[:-s,0]*g
    f=np.ones(N); fi=int(SR*.8); fo=int(SR*2.2); f[:fi]=np.linspace(0,1,fi); f[-fo:]=np.linspace(1,0,fo); mix*=f[:,None]
    mix=mix/np.max(np.abs(mix))*.8
    w=wave.open(path,"wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()

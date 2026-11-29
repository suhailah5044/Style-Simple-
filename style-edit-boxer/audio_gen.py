# Jana muzik latar (original, bebas royalti) + SFX lembut premium. Semua procedural.
import numpy as np, wave
from scipy.signal import butter, sosfilt
SR=48000; rng=np.random.default_rng(11)
def save(p,x,g=0.85):
    x=np.atleast_2d(x.T).T if x.ndim==1 else x
    if x.ndim==1 or x.shape[1]==1: x=np.column_stack([x.ravel(),x.ravel()])
    x=x/(np.max(np.abs(x))+1e-9)*g
    w=wave.open(p,"wb");w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype(np.int16).tobytes());w.close()
def T(d): return np.arange(int(SR*d))/SR
def flt(x,kind,f,o=2): return sosfilt(butter(o,f,kind,fs=SR,output="sos"),x)
def env(n,a,r):
    t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t*r)

# ---------- MUSIK: 98 BPM, Fmaj7-Dm9-Bbmaj7-C6sus, EP + pad + pluck + shaker + soft kick
DUR=46.4; BPM=98; b=60/BPM; N=int(SR*DUR)
L=np.zeros(N); R=np.zeros(N)
def add(x,t0,pan=0.0,g=1.0):
    i=int(t0*SR); n=min(len(x),N-i)
    if n<=0: return
    L[i:i+n]+=x[:n]*g*(1-pan)*0.5*2**0.5*0.7; R[i:i+n]+=x[:n]*g*(1+pan)*0.5*2**0.5*0.7
def m2f(m): return 440*2**((m-69)/12)
def ep(m,d):  # electric piano (FM-ish)
    t=T(d); f=m2f(m); mod=np.sin(2*np.pi*f*t)*1.2*np.exp(-t*5)
    return np.sin(2*np.pi*f*t+mod)*env(len(t),0.004,2.2)
def pluck(m,d):
    t=T(d); f=m2f(m)
    x=(np.sin(2*np.pi*f*t)+0.3*np.sin(4*np.pi*f*t)+0.1*np.sin(6*np.pi*f*t))*env(len(t),0.002,6)
    return x
def pad(ms,d):
    t=T(d); x=np.zeros(len(t))
    for m in ms:
        for dt in (-0.08,0.08):
            f=m2f(m)*2**(dt/12); x+=2*((t*f)%1)-1
    x=flt(x,"low",1400,2); a=np.minimum(1,t/0.6)*np.minimum(1,(d-t)/0.6)
    return x*a
CH=[[53,57,60,64],[50,53,57,60,64],[46,50,53,57],[48,53,55,57]]  # Fmaj7 Dm9 Bbmaj7 C6sus
ARP=[0,2,1,3,2,1,3,2]
bar=4*b; nb=int(DUR/bar)+1
for k in range(nb):
    t0=k*bar; ch=CH[k%4]
    add(pad([m+12 for m in ch[:3]],bar+0.3),t0,0,0.05)
    add(ep(ch[0]-12,bar),t0,0,0.32)       # bass note
    for j,s in enumerate([0,1.5,2.5]): add(ep(ch[1+j%3],1.2),t0+s*b,(-0.2,0.2,0)[j],0.16)
    if k>=1:
        for i in range(8):
            m=ch[ARP[i]%len(ch)]+24; add(pluck(m,0.6),t0+i*b/2,(-0.35 if i%2 else 0.35),0.07)
    # soft kick on 1 & 3, shaker 8ths
    if k>=1:
        for s in (0,2):
            t=T(0.25); f=50+70*np.exp(-t*30); kk=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*14)
            add(kk,t0+s*b,0,0.35)
        for i in range(8):
            sh=flt(rng.standard_normal(int(SR*0.06)),"high",7000)*env(int(SR*0.06),0.004,60)
            add(sh,t0+i*b/2,0.15,0.05 if i%2 else 0.025)
mix=np.column_stack([L,R])
# reverb-ish: few delays
for d,g in ((0.031,0.25),(0.047,0.2),(0.073,0.15),(0.113,0.1)):
    s=int(d*SR); mix[s:,0]+=mix[:-s,1]*g; mix[s:,1]+=mix[:-s,0]*g
fade=np.ones(N); fi=int(SR*0.8); fo=int(SR*2.2)
fade[:fi]=np.linspace(0,1,fi); fade[-fo:]=np.linspace(1,0,fo)
mix*=fade[:,None]
save("sfx/music.wav",mix,0.8)

# ---------- SFX
# soft whoosh (transisi)
d=0.7; t=T(d); n=rng.standard_normal(len(t))
w=flt(n,"band",[300,4500],2)*np.sin(np.pi*np.clip(t/d,0,1))**2.2
save("sfx/whoosh_soft.wav",w,0.7)
# whoosh reverse-swell into impact (hook)
d=1.1; t=T(d); w=flt(rng.standard_normal(len(t)),"band",[500,6000])*(t/d)**3
tt=T(0.6); thud=np.sin(2*np.pi*np.cumsum(60+80*np.exp(-tt*25))/SR)*np.exp(-tt*9)
x=np.zeros(int(SR*1.8)); x[:len(w)]+=w*0.8; i=len(w); x[i:i+len(thud)]+=thud
tail=flt(rng.standard_normal(int(SR*0.7)),"band",[2000,9000])*np.exp(-T(0.7)*7)*0.15; x[i:i+len(tail)]+=tail
save("sfx/swell_hit.wav",x,0.8)
# shimmer / sparkle (premium ting)
d=1.4; x=np.zeros(int(SR*d))
for k,m in enumerate([88,91,95,100,103]):
    s=pluck(m,1.0)*0.6; i=int(k*0.045*SR); x[i:i+len(s)]+=s[:len(x)-i]
save("sfx/shimmer.wav",x,0.6)
# soft pop (produk muncul)
t=T(0.18); f=220+600*np.exp(-t*40); x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*30)
save("sfx/pop_soft.wav",x,0.7)
# fabric swish (kain digerak)
d=0.45; t=T(d); x=flt(rng.standard_normal(len(t)),"band",[1500,7000])*np.sin(np.pi*t/d)**1.5*(1+0.4*np.sin(2*np.pi*18*t))
save("sfx/fabric.wav",x,0.55)
# soft ting (glass)
x=np.zeros(int(SR*1.0))
for off,m in ((0,96),(0.09,100)):
    t=T(0.9); f=m2f(m); s=(np.sin(2*np.pi*f*t)+0.25*np.sin(2*np.pi*f*2.32*t))*env(len(t),0.002,6); i=int(off*SR); x[i:i+len(s)]+=s[:len(x)-i]
save("sfx/ting.wav",x,0.5)
# riser airy (ending)
d=1.6; t=T(d); x=flt(rng.standard_normal(len(t)),"band",[1200,8000])*(t/d)**2*np.minimum(1,(d-t)/0.08)
save("sfx/riser.wav",x,0.55)
print("ok")
# ui pop untuk overlay masuk (lembut, 2 nota)
x=np.zeros(int(SR*0.5))
for off,m in ((0,84),(0.06,91)):
    t=T(0.35); s=np.sin(2*np.pi*m2f(m)*t)*env(len(t),0.003,14); i=int(off*SR); x[i:i+len(s)]+=s
save("sfx/ui_pop.wav",x,0.55)

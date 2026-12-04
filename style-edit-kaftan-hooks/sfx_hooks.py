# SFX hook kuat (tapi tak kasar) — satu bunyi berbeza untuk setiap versi hook + whoosh peralihan
import numpy as np, wave
from scipy.signal import butter, lfilter
SR=48000; rng=np.random.default_rng(21)
def t(d): return np.arange(int(SR*d))/SR
def save(n,x,g=0.8):
    x=x/(np.max(np.abs(x))+1e-9)*g
    x=x*np.minimum(1,np.arange(len(x))[::-1]/(SR*0.03))
    d=(np.column_stack([x,x])*32767).astype(np.int16)
    w=wave.open(f"sfx/{n}.wav","wb");w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(d.tobytes());w.close()
def place(total,parts):
    out=np.zeros(int(SR*total))
    for off,s in parts:
        i=int(SR*off); n=min(len(s),len(out)-i); out[i:i+n]+=s[:n]
    return out
def bp(x,lo,hi): b,a=butter(2,[lo/(SR/2),hi/(SR/2)],'band'); return lfilter(b,a,x)
def bell(f,d,dec): tt=t(d); return sum(a*np.sin(2*np.pi*f*m*tt) for m,a in ((1,1),(2.0,.25),(3.0,.08)))*np.exp(-dec*tt)*np.minimum(1,tt/0.003)
def pluck(f,d=1.0): tt=t(d); return sum(a*np.sin(2*np.pi*f*m*tt)*np.exp(-(3+m*2)*tt) for m,a in ((1,1),(2,.4),(3,.15)))*np.minimum(1,tt/0.003)
# 1) hk_impact — "tak perasan" : swish naik pendek -> thump bass lembut + kilau
tt=t(0.9); thump=np.sin(2*np.pi*np.cumsum(110*np.exp(-tt*6)+45)/SR)*np.exp(-tt*5)*np.minimum(1,tt/0.004)
n=rng.standard_normal(int(SR*0.25)); sw=bp(n,800,5000)*np.linspace(0,1,len(n))**2
glit=place(1.2,[(i*0.05,bell(f,0.9,7)*0.25) for i,f in enumerate([2637,3136,3951])])
save("hk_impact", place(1.6,[(0,sw*0.5),(0.22,thump),(0.3,glit)]))
# 2) hk_kaching — "murah" : dua loceng cerah + gemerincing syiling
coins=sum(place(1.3,[(0.12+k*0.035,bell(f,0.5,14)*0.35)]) for k,f in enumerate([4186,4699,5274,4434,4978]))
save("hk_kaching", place(1.3,[(0,bell(2093,1.1,4.5)),(0.09,bell(2637,1.1,4.5)*0.9)])+coins)
# 3) hk_celebrate — "beribu terjual" : pop + pluck naik pantas + percikan kilau
tt=t(0.2); pop=np.sin(2*np.pi*np.cumsum(300+900*np.exp(-tt*40))/SR)*np.exp(-tt*25)
spark=[(0.3+i*0.04,bell(f,0.8,8)*0.3) for i,f in enumerate([3136,3520,3951,4699,5274])]
save("hk_celebrate", place(1.6,[(0,pop*0.8)]+[(0.06+i*0.07,pluck(f)*0.8) for i,f in enumerate([659.25,783.99,1046.5,1318.5])]+spark))
# trans_whoosh — peralihan hook -> video utama
n=rng.standard_normal(int(SR*0.55)); env=np.linspace(0,1,len(n))**2.5*np.exp(-np.maximum(0,np.linspace(0,0.55,len(n))-0.45)*40)
save("trans_whoosh", bp(n,400,6000)*env, 0.6)

# python3 storyboard.py <n> <src.mov> -> storyboard/boxer-v<n>/Storyboard_Boxer_V<n>.jpg
import sys,os,subprocess,html
from variants import S,V,VO,timeline
n=int(sys.argv[1]); SRC=sys.argv[2]; tl=timeline(n); H=os.path.dirname(os.path.abspath(__file__))
D=f"{H}/../storyboard/boxer-v{n}"; os.makedirs(f"{D}/frames",exist_ok=True)
import shutil; shutil.copy(f"{H}/../style-edit-boxer/assets/LexendMega.woff2",D)
ref=f"{H}/../storyboard/boxer-v2/ref_brooch_misty.jpg"
if not os.path.exists(f"{D}/ref_brooch_misty.jpg"): shutil.copy(ref,D)
mi=0; cards=[]
for i,x in enumerate(tl,1):
    a,b=S[x["k"]][0]; t=a+0.25 if i==1 else a+min(1.6,(b-a)*0.4)
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",SRC,"-frames:v","1","-vf","scale=540:-2","-q:v","3",f"{D}/frames/p{i}.jpg"],check=True)
    sd=x["side"]; o=x["ov"]
    ovh=f'<div class="ov {sd}"><span class="tx">{html.escape(o)}</span>{"" if sd=="C" else "<i class=bar></i>"}</div>' if o else ''
    if x["mot"]:
        mi+=1; mo=f"MOTION {mi}: "+("zoom halus 1.06→1.0" if (mi==1 and x['start']==0) else "zoom-in perlahan 1.0→1.05")
    else: mo="Tiada motion"
    sfx=("shimmer" if i==1 else ("pop lembut" if o else "—")) + (" · whoosh lembut" if x["mot"] and i>1 else "") + (" · riser + shimmer hujung" if i==len(tl) else "")
    badge=('<span class="hook">HOOK</span>' if i==1 else '')+(f'<span class="mo">MOTION {mi}</span>' if x["mot"] else '')
    cls=" hk" if i==1 else (" mv" if x["mot"] else "")
    cards.append(f'''<div class="card{cls}"><div class="shot"><img src="frames/p{i}.jpg">{ovh}<span class="num">{i}</span>{badge}</div>
<div class="meta"><div class="time">{x["start"]:.1f} – {x["end"]:.1f}s</div><div class="vo">“{html.escape(VO[x["k"]])}”</div>
<div class="row"><b>Overlay</b><span>{html.escape(o)+" ("+{"C":"tengah","L":"kiri","R":"kanan"}[sd]+")" if o else "<i>tiada</i>"}</span></div>
<div class="row"><b>Motion / SFX</b><span>{mo} · {sfx}</span></div></div></div>''')
DUR=tl[-1]["end"]; m=V[n]["music"]
doc=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:"Lexend Mega";src:url("LexendMega.woff2") format("woff2");font-weight:100 900;}}
*{{box-sizing:border-box}} body{{margin:0;background:#f4f1ec;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;color:#1d1b18;}}
.wrap{{width:1400px;padding:44px 48px 52px;}} h1{{margin:0;font-size:34px;letter-spacing:-.02em}} .sub{{margin:6px 0 18px;color:#6b655c;font-size:17px}}
.rules{{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:24px}} .rules span{{background:#fff;border:1px solid #e3ddd3;border-radius:999px;padding:7px 14px;font-size:14px;color:#3d3933}}
.ref{{background:#fff;border:1px solid #e3ddd3;border-radius:16px;padding:14px 16px;margin-bottom:26px;display:flex;gap:16px;align-items:center}} .ref img{{width:62%;border-radius:10px}} .ref h2{{margin:0 0 6px;font-size:18px}} .ref p{{margin:0;color:#6b655c;font-size:14px;line-height:1.5}}
.grid{{display:grid;grid-template-columns:repeat(5,1fr);gap:18px}}
.card{{background:#fff;border-radius:14px;overflow:hidden;border:1px solid #e6e0d6}} .card.hk{{outline:3px solid #e0a43a}} .card.mv{{outline:3px solid #2f6fe0}}
.shot{{position:relative;aspect-ratio:9/16;background:#000;overflow:hidden}} .shot img{{width:100%;height:100%;object-fit:cover;display:block}}
.ov{{position:absolute;top:12.5%;width:39%}} .ov.C{{left:20%;right:20%;width:auto;text-align:center}} .ov.L{{left:15.7%;text-align:left}} .ov.R{{right:15.7%;text-align:right}}
.ov .tx{{font-family:"Lexend Mega",sans-serif;font-weight:600;font-size:7.6px;line-height:1.3;letter-spacing:-.03em;color:#fff;text-shadow:0 1px 3px rgba(0,0,0,.5)}}
.ov .bar{{display:block;width:13px;height:1.3px;background:#fff;margin-top:3px}} .ov.R .bar{{margin-left:auto}}
.num{{position:absolute;left:8px;bottom:8px;width:26px;height:26px;border-radius:50%;background:rgba(255,255,255,.92);display:grid;place-items:center;font-weight:700;font-size:13px}}
.hook{{position:absolute;right:8px;bottom:10px;background:#e0a43a;color:#fff;font-weight:800;font-size:11px;padding:3px 8px;border-radius:6px}}
.mo{{position:absolute;right:8px;top:8px;background:#2f6fe0;color:#fff;font-weight:800;font-size:10px;padding:3px 7px;border-radius:6px}}
.meta{{padding:11px 13px 13px}} .time{{font-weight:700;font-size:14px;margin-bottom:5px}} .vo{{font-size:12.5px;line-height:1.4;color:#3d3933;min-height:52px;margin-bottom:6px}}
.row{{display:flex;flex-direction:column;font-size:12px;margin-top:5px}} .row b{{font-size:10px;text-transform:uppercase;letter-spacing:.06em;color:#9a9286}} .row i{{color:#aaa}}
</style></head><body><div class="wrap">
<h1>Storyboard V{n} · Boxer Pokémon</h1>
<div class="sub">{DUR:.1f} saat · 9:16 · Hook: “{html.escape(VO[tl[0]["k"]])}” · Frame = gambar sebenar footage (panel 1 = frame pertama hook)</div>
<div class="rules"><span>Motion 4 kali sahaja (biru)</span><span>Habis cakap baru tukar</span><span>Warna &amp; suara asal kekal</span><span>Muzik latar V{n}: {m["bpm"]} BPM, melodi berbeza</span><span>Overlay gaya Brooch Misty</span></div>
<div class="ref"><img src="ref_brooch_misty.jpg"><div><h2>Rujukan: Brooch Misty</h2><p>Teks putih kecil Lexend Mega, tanpa kotak · garis putih nipis di bawah · overlay pertama di tengah, lain-lain atas kanan / kiri · motion sangat sikit</p></div></div>
<div class="grid">{"".join(cards)}</div></div></body></html>'''
open(f"{D}/storyboard.html","w").write(doc)
print(D)

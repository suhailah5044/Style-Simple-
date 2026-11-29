# python3 make_variant.py <n> <src.mov>  -> v<n>/ (projek HyperFrames sedia render)
import sys, os, shutil, subprocess, json
from variants import S, V, timeline
from music import make
n=int(sys.argv[1]); SRC=sys.argv[2]; cfg=V[n]; tl=timeline(n); DUR=tl[-1]["end"]
D=f"v{n}"; os.makedirs(f"{D}/assets",exist_ok=True); os.makedirs(f"{D}/sfx",exist_ok=True)
H=os.path.dirname(os.path.abspath(__file__))
shutil.copy(f"{H}/../style-edit-boxer/assets/LexendMega.woff2",f"{D}/assets/")
for f in ["shimmer","riser","whoosh_soft","ui_pop"]: shutil.copy(f"{H}/../style-edit-boxer/sfx/{f}.wav",f"{D}/sfx/")
for f in ["ui_blip","ui_notif","glass_ting"]: shutil.copy(f"{H}/../style-edit-standphone-v2/sfx/{f}.wav",f"{D}/sfx/")
# 1) potong footage (tiada perubahan warna)
segs=[p for x in tl for p in S[x["k"]]]
fc=[]
for i,(a,b) in enumerate(segs):
    fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}]")
    fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b-a-0.03:.3f}:d=0.03[a{i}]")
fc.append("".join(f"[v{i}][a{i}]" for i in range(len(segs)))+f"concat=n={len(segs)}:v=1:a=1[v][a]")
if not os.path.exists(f"{D}/assets/footage.mp4"):
    subprocess.run(["ffmpeg","-v","error","-y","-i",SRC,"-filter_complex",";".join(fc),"-map","[v]","-map","[a]","-c:v","libx264","-crf","12","-preset","slow",
     "-pix_fmt","yuv420p","-r","30","-color_primaries","bt709","-color_trc","bt709","-colorspace","bt709","-c:a","aac","-b:a","256k","-ar","48000",f"{D}/assets/footage.mp4"],check=True)
# 2) muzik
make(f"{D}/sfx/music.wav",DUR+0.3,**cfg["music"])
# 3) HTML
ov=[];au=[];js=[]
def A(src,t,v,d=1.2): au.append(f'<audio id="s{len(au)}" src="sfx/{src}.wav" data-start="{max(0,t):.2f}" data-duration="{min(d,DUR-max(0,t)):.2f}" data-volume="{v}"></audio>')
A("shimmer",0.0,0.25,1.4)
mi=0
for i,x in enumerate(tl):
    s,e=x["start"],x["end"]
    if x["ov"]:
        side=x["side"]; a=s+0.05; b=e-0.05
        bar="" if side=="C" else '<i class="bar"></i>'
        ov.append(f'<div id="w{i}" class="clip word {side}" data-start="{a:.2f}" data-duration="{b-a:.2f}"><span class="tx">{x["ov"].replace("&","&amp;")}</span>{bar}</div>')
        js.append(f'tl.fromTo("#w{i} .tx",{{opacity:0,y:22}},{{opacity:1,y:0,duration:0.38,ease:"expo.out"}},{a:.2f});')
        if bar: js.append(f'tl.fromTo("#w{i} .bar",{{scaleX:0}},{{scaleX:1,duration:0.4,ease:"expo.out"}},{a+0.08:.2f});')
        js.append(f'tl.to("#w{i} .tx,#w{i} .bar",{{opacity:0,y:-10,duration:0.2,ease:"power2.in"}},{b-0.22:.2f});')
        if i>0: A(cfg["ui"],a-0.02,0.35,0.9)
    if x["mot"]:
        mi+=1
        if mi==1 and s==0: js.append(f'tl.fromTo("#cam",{{scale:1.06}},{{scale:1.0,duration:1.4,ease:"power2.out"}},0);')
        else:
            js.append(f'tl.fromTo("#cam",{{scale:1.0}},{{scale:1.05,duration:{e-s-0.05:.2f},ease:"sine.inOut"}},{s:.2f});')
            js.append(f'tl.set("#cam",{{scale:1.0}},{e:.2f});')
            if s>0: A("whoosh_soft",s-0.3,0.22,0.9)
A("riser",DUR-1.9,0.22,1.7); A("shimmer",DUR-1.0,0.25,1.0)
html=f'''<!doctype html>
<html><head><meta charset="utf-8">
<style>
@font-face{{font-family:"Lexend Mega";src:url("assets/LexendMega.woff2") format("woff2");font-weight:100 900;}}
html,body{{margin:0;background:#000;}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000;}}
#cam{{position:absolute;inset:0;transform-origin:50% 45%;}}
#cam video{{width:100%;height:100%;object-fit:cover;display:block;}}
.word{{position:absolute;top:240px;width:420px;z-index:5;}}
.word.L{{left:170px;text-align:left;}} .word.R{{right:170px;text-align:right;}} .word.C{{left:220px;right:220px;width:auto;text-align:center;}}
.word .tx{{display:inline-block;font-family:"Lexend Mega",sans-serif;font-weight:600;font-size:30px;line-height:1.3;letter-spacing:-0.03em;color:#fff;
  text-shadow:0 2px 6px rgba(0,0,0,.45),0 0 2px rgba(0,0,0,.3);opacity:0;}}
.word .bar{{display:block;height:3px;width:56px;background:#fff;border-radius:2px;margin-top:10px;box-shadow:0 1px 4px rgba(0,0,0,.35);transform:scaleX(0);}}
.word.L .bar{{transform-origin:0 50%;}} .word.R .bar{{margin-left:auto;transform-origin:100% 50%;}}
</style></head>
<body>
<div id="root" data-composition-id="root" data-width="1080" data-height="1920" data-start="0" data-duration="{DUR}" data-fps="30">
  <div id="cam"><video id="footage" src="assets/footage.mp4" data-start="0" data-duration="{DUR}" data-has-audio="true" data-volume="1"></video></div>
  {chr(10).join("  "+x for x in ov)}
  <audio id="bgm" src="sfx/music.wav" data-start="0" data-duration="{DUR}" data-volume="0.13"></audio>
  {chr(10).join("  "+x for x in au)}
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script>
const tl=gsap.timeline({{paused:true}});
tl.set("#cam",{{scale:1}},0);
{chr(10).join(js)}
tl.set({{}},{{}},{DUR});
window.__timelines=window.__timelines||{{}};window.__timelines["root"]=tl;
</script>
</body></html>'''
open(f"{D}/index.html","w").write(html)
json.dump(tl,open(f"{D}/timeline.json","w"),indent=1,ensure_ascii=False)
print(n,"DUR",DUR,"motions",mi,"overlays",len(ov))

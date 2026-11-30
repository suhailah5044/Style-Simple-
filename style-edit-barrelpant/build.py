import sys
from cut import seg
VER=int(sys.argv[1]) if len(sys.argv)>1 else 1
import subprocess
DUR=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','assets/footage.mp4']))//0.01/100
USP=[("Korean Boy Aesthetic <span class=\"emo\">🇰🇷</span>","ui_blip"),("Loose Fit, Extra Chill!","ui_notif"),("Wide Leg Cutting!","swoosh"),
 ("Lightweight & Comfy!","glass_ting"),("Tak Nampak Sendat!","sub_boom"),("Easy Match With Anything!","ui_tap"),
 ("Simple Fit, Stylish Look!","ui_confirm"),("Daily OOTD Approved!","riser_shimmer"),("Banyak Colour Options!","coin")]
# USP diagih sama rata selepas hook (3.6s) hingga hujung
T0=3.6; step=(DUR-0.05-T0)/len(USP)
O=[[round(T0+i*step,2),round(T0+(i+1)*step-0.1,2),t,sfx] for i,(t,sfx) in enumerate(USP)]
VOL={"sub_boom":0.45,"swoosh":0.3,"riser_shimmer":0.38,"coin":0.35,"ui_tap":0.45,"glass_ting":0.35}
def words(t):
    t=t.replace('<span class="emo">','<span~class="emo">')
    return " ".join(f'<span class="k">{w.replace("~"," ")}</span>' for w in t.split(" "))
ov=[];au=[];js=[]
for i,(s,e,t,sfx) in enumerate(O):
    ov.append(f'<div id="w{i}" class="clip word" data-start="{s}" data-duration="{round(e-s,2)}"><div class="tx">{words(t)}</div><i class="bar"></i></div>')
    au.append(f'<audio id="a{i}" src="sfx/{sfx}.wav" data-start="{max(0,s-0.02):.2f}" data-duration="1.1" data-volume="{VOL.get(sfx,0.42)}"></audio>')
    js.append(f'tl.fromTo("#w{i} .k",{{opacity:0,y:26,scale:.7}},{{opacity:1,y:0,scale:1,duration:0.34,ease:"back.out(2.2)",stagger:0.07}},{s});')
    js.append(f'tl.fromTo("#w{i} .bar",{{scaleX:0}},{{scaleX:1,duration:0.4,ease:"expo.out"}},{s+0.12:.2f});')
    js.append(f'tl.to("#w{i} .tx,#w{i} .bar",{{opacity:0,y:-10,duration:0.2,ease:"power2.in"}},{e-0.22:.2f});')
html=f'''<!doctype html>
<html><head><meta charset="utf-8">
<style>
@font-face{{font-family:"Lexend Mega";src:url("assets/LexendMega.woff2") format("woff2");font-weight:100 900;}}
@font-face{{font-family:"EmojiKR";src:url("assets/EmojiKR.ttf") format("truetype");}}
html,body{{margin:0;background:#000;}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000;}}
#cam{{position:absolute;inset:0;transform-origin:50% 45%;}}
#cam video{{width:100%;height:100%;object-fit:cover;display:block;}}
/* safe zone TikTok/Reels: atas 220px, kanan 140px, bawah 420px */
.word{{position:absolute;top:250px;left:170px;right:170px;text-align:center;z-index:5;}}
.word .tx{{font-family:"Lexend Mega",sans-serif;font-weight:600;font-size:32px;line-height:1.3;letter-spacing:-0.03em;color:#fff;
  text-shadow:0 2px 6px rgba(0,0,0,.45),0 0 2px rgba(0,0,0,.3);}}
.word .k{{display:inline-block;opacity:0;}}
.emo{{font-family:"EmojiKR";text-shadow:none;}}
.word .bar{{display:block;height:3px;width:56px;margin:10px auto 0;background:#fff;border-radius:2px;box-shadow:0 1px 4px rgba(0,0,0,.35);transform:scaleX(0);}}
#title{{position:absolute;top:240px;left:150px;right:150px;text-align:center;z-index:6;color:#fff;font-family:"Lexend Mega",sans-serif;font-weight:700;letter-spacing:-0.04em;text-shadow:0 2px 8px rgba(0,0,0,.45);}}
#title .l2{{font-size:50px;line-height:1.15;}}
#title .k{{display:inline-block;opacity:0;}}
</style></head>
<body>
<div id="root" data-composition-id="root" data-width="1080" data-height="1920" data-start="0" data-duration="{DUR}" data-fps="30">
  <div id="cam"><video id="footage" src="assets/footage.mp4" data-start="0" data-duration="{DUR}" data-has-audio="true" data-volume="1"></video></div>
  <div id="title" class="clip" data-start="0" data-duration="3.5"><div class="l2">{words("Stylo Barrel Pant")}</div></div>
  {chr(10).join("  "+x for x in ov)}
  <audio id="ai1" src="sfx/riser_shimmer.wav" data-start="0.05" data-duration="1.0" data-volume="0.3"></audio>
  <audio id="ai2" src="sfx/sub_boom.wav" data-start="0.4" data-duration="1.0" data-volume="0.4"></audio>
  {chr(10).join("  "+x for x in au)}
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script>
const tl=gsap.timeline({{paused:true}});
tl.set("#cam",{{scale:1}},0);
tl.fromTo("#title .l2 .k",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2.8)",stagger:.12}},0.15);
tl.to("#title .k",{{opacity:0,y:-10,duration:.22,ease:"power2.in"}},3.25);
{chr(10).join(js)}
tl.set({{}},{{}},{DUR});
window.__timelines=window.__timelines||{{}};window.__timelines["root"]=tl;
</script>
</body></html>'''
open("index.html","w").write(html)

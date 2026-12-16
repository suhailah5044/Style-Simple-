import sys
from cut import seg,sr_time
VER=int(sys.argv[1]) if len(sys.argv)>1 else 1
import subprocess
DUR=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','assets/footage.mp4']))//0.01/100
USP=[("Korean Boy Aesthetic <span class=\"emo\">🇰🇷</span>","ui_blip"),("Loose Fit, Extra Chill!","ui_notif"),("Wide Leg Cutting!","swoosh"),
 ("Lightweight & Comfy!","glass_ting"),("Tak Nampak Sendat!","sub_boom"),("Easy Match With Anything!","ui_tap"),
 ("Simple Fit, Stylish Look!","ui_confirm"),("Daily OOTD Approved!","riser_shimmer"),("Banyak Colour Options!","coin")]
# "Sesuai Untuk | Budak Sekolah Rendah!" keluar tepat masa disebut; 9 USP lain diagih sama rata
# dalam ruang yang tinggal (selepas hook 3.6s hingga hujung).
SR=sr_time(VER); SR[0]=max(SR[0],3.6)
free=[[3.6,SR[0]-0.05],[SR[1]+0.1,DUR-0.05]]
tot=sum(y-x for x,y in free)
n0=round(len(USP)*(free[0][1]-free[0][0])/tot); n=[n0,len(USP)-n0]
SR_END=SR[1] if n[1] else DUR-0.05          # tiada USP selepas -> overlay sekolah rendah kekal hingga hujung
O=[];k=0
for (x,y),c in zip(free,n):
    st=(y-x)/c if c else 0
    for j in range(c):
        t,sfx=USP[k];k+=1
        O.append([round(x+j*st,2),round(x+(j+1)*st-0.1,2),t,sfx])
HOOK=round(SR[0]-0.05,2) if not n[0] else 3.5   # tiada USP sebelum sekolah rendah -> hook lebih lama
O.append([SR[0],round(SR_END,2),"Sesuai Untuk | Budak Sekolah Rendah!","ui_confirm"])
O.sort()
VOL={"sub_boom":0.45,"swoosh":0.3,"riser_shimmer":0.38,"coin":0.35,"ui_tap":0.45,"glass_ting":0.35}
def words(t):
    t=t.replace('<span class="emo">','<span~class="emo">')
    return " ".join("<br>" if w=="|" else f'<span class="k">{w.replace("~"," ")}</span>' for w in t.split(" "))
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
#hookbg{{position:absolute;left:0;right:0;top:0;height:720px;z-index:5;opacity:0;
  background:linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,.38) 45%,rgba(0,0,0,0) 100%);}}
#title{{position:absolute;top:235px;left:110px;right:110px;text-align:center;z-index:6;color:#fff;font-family:"Lexend Mega",sans-serif;font-weight:800;letter-spacing:-0.05em;
  text-shadow:0 4px 18px rgba(0,0,0,.6),0 2px 4px rgba(0,0,0,.55),0 0 1px rgba(0,0,0,.6);}}
#title .l1{{font-size:96px;line-height:1.05;}}
#title .l2{{font-size:64px;line-height:1.1;margin-top:6px;}}
#title .k{{display:inline-block;opacity:0;}}
</style></head>
<body>
<div id="root" data-composition-id="root" data-width="1080" data-height="1920" data-start="0" data-duration="{DUR}" data-fps="30">
  <div id="cam"><video id="footage" src="assets/footage.mp4" data-start="0" data-duration="{DUR}" data-has-audio="true" data-volume="1"></video></div>
  <div id="hookbg" class="clip" data-start="0" data-duration="{HOOK+0.1:.2f}"></div>
  <div id="title" class="clip" data-start="0" data-duration="{HOOK}"><div class="l1">{words("STYLO")}</div><div class="l2">{words("Barrel Pant")}</div></div>
  {chr(10).join("  "+x for x in ov)}
  <audio id="ai1" src="sfx/riser_shimmer.wav" data-start="0.05" data-duration="1.0" data-volume="0.3"></audio>
  <audio id="ai2" src="sfx/sub_boom.wav" data-start="0.4" data-duration="1.0" data-volume="0.4"></audio>
  {chr(10).join("  "+x for x in au)}
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script>
const tl=gsap.timeline({{paused:true}});
tl.set("#cam",{{scale:1}},0);
tl.fromTo("#hookbg",{{opacity:0}},{{opacity:1,duration:.3,ease:"sine.out"}},0);
tl.fromTo("#title .l1 .k",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2.8)"}},0.1);
tl.fromTo("#title .l2 .k",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.38,ease:"expo.out",stagger:.1}},0.35);
tl.to("#hookbg",{{opacity:0,duration:.3,ease:"sine.in"}},{HOOK-0.2:.2f});
tl.to("#title .k",{{opacity:0,y:-10,duration:.22,ease:"power2.in"}},{HOOK-0.25:.2f});
{chr(10).join(js)}
tl.set({{}},{{}},{DUR});
window.__timelines=window.__timelines||{{}};window.__timelines["root"]=tl;
</script>
</body></html>'''
open("index.html","w").write(html)

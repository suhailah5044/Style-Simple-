"""Flower Bracelet variants V3-V12: setiap video buka dengan ayat (audio) lain.
Guna: python3 make.py [V3 V4 ...]  -> build/<V>/index.html + footage potong.
Footage asal: ../style-edit-flower/assets/footage.mp4 (66.4s)."""
import os, sys, shutil, subprocess
HERE=os.path.dirname(os.path.abspath(__file__))
SRC=os.path.join(HERE,"../style-edit-flower")
END=66.40; BODY0=1.30
# overlay asal v1 (masa sumber): text, s, e, pos
OV=[
 ("Pretty Flower<br>Design 🌸",4.0,7.4,("R",150,520),"ui_notif","in"),
 ("Sparkling<br>Crystal Details",7.5,11.0,("L",150,1600),"glass_ting","punch"),
 ("Premium Gift<br>Box Included",11.05,14.4,("L",150,1240),"ui_confirm","out"),
 ("Elegant<br>Gold Finish",17.46,20.0,("L",150,560),"riser_shimmer","in"),
 ("Classy &amp;<br>Timeless Look",23.2,27.6,("R",150,1500),"sub_boom","punch"),
 ("Easy To Match<br>Any Outfit",30.8,34.4,("R",120,1520),"ui_blip","out"),
 ("Perfect For<br>Daily Wear",45.3,48.7,("L",150,1320),"ui_tap","in"),
 ("Adjustable<br>Length",48.82,50.9,("R",150,1380),"swoosh","out"),
 ("16CM + 5CM<br>Extension",50.95,53.6,("R",150,1580),"coin","punch"),
 ("Sweet Gift<br>For Her 🎁",59.66,66.3,("R",140,1450),"riser_shimmer","in"),
]
# slot ganti (masa sumber) bila overlay asal jatuh dalam intro
SLOTS=[(38.0,41.0,("R",130,1500)),(41.25,44.2,("R",130,1500)),(35.0,37.8,("R",130,1480))]
# V: intro (a,b), hook 2 baris, pos hook, sfx intro, gaya animasi hook
V={
 "V3": ((27.55,30.68),"Tak mudah","luntur!",("R",130,1100),("ui_notif","glass_ting"),"slide"),
 "V4": ((34.40,37.80),"Kualiti tak pernah","mengecewakan!",("R",130,1480),("sub_boom","riser_shimmer"),"pop"),
 "V5": ((52.22,56.68),"Raya nanti,","grab siap-siap!",("R",130,1560),("riser_shimmer","coin"),"rise"),
 "V6": ((48.80,52.20),"Besar, kecil,","semua muat!",("L",150,1000),("ui_blip","ui_confirm"),"slide"),
 "V7": ((6.15,10.85),"Batu-batu dia","cantik sangat!",("L",150,1600),("glass_ting","riser_shimmer"),"pop"),
 "V8": ((63.00,66.40),"Cantik kan?","Kita memang love!",("R",130,1350),("ui_tap","ui_notif"),"rise"),
 "V9": ((45.20,48.80),"Pakai hari-hari,","tak luntur warna!",("L",150,1420),("swoosh","ui_confirm"),"pop"),
 "V10":((37.85,41.12),"Tak mudah rosak!","elok sampai kini!",("R",110,1640),("sub_boom","glass_ting"),"slide"),
 "V11":((17.40,21.00),"Ini design","paling terbaru!",("L",150,560),("ui_notif","riser_shimmer"),"rise"),
 "V12":((56.75,59.40),"Jangan tunggu,","terus checkout!",("R",130,1480),("coin","sub_boom"),"pop"),
}
HEND={"V6":2.7,"V11":2.8}
VOL={"sub_boom":0.5,"swoosh":0.3,"riser_shimmer":0.4,"coin":0.35,"ui_tap":0.45}

def plan(k):
    (a,b),h1,h2,hp,isfx,anim=V[k]
    segs=[(a,b)]+([(BODY0,a)] if a>BODY0 else [])+([(b,END)] if b<END-0.5 else [])
    off=[];t=0
    for s,e in segs: off.append(t); t+=e-s
    dur=round(t,2)
    def mp(s,e):  # potongan terpanjang overlay dalam segmen badan (bukan intro)
        best=None
        for i,(ss,ee) in enumerate(segs):
            if i==0: continue
            lo,hi=max(s,ss),min(e,ee)
            if hi-lo>=1.2 and (best is None or hi-lo>best[1]-best[0]): best=(lo-ss+off[i],hi-ss+off[i])
        return best
    out=[];lost=[]
    for tx,s,e,p,sfx,z in OV:
        r=mp(s,e)
        if r: out.append([round(r[0],2),round(r[1],2),tx,p,sfx,z])
        else: lost.append((tx,sfx,z))
    for tx,sfx,z in lost:
        for s,e,p in SLOTS:
            r=mp(s,e)
            if r and all(r[1]<=o[0] or r[0]>=o[1] for o in out):
                out.append([round(r[0],2),round(r[1],2),tx,p,sfx,z]); break
        else: print("DROP",k,tx)
    out.sort()
    cuts=[round(o,2) for o in off[1:]]
    return segs,dur,out,cuts

def html(k,dur,O,cuts):
    (a,b),h1,h2,hp,isfx,anim=V[k]
    ilen=b-a; hend=round(min(3.4,ilen-0.15,HEND.get(k,9)),2)
    css=lambda p:f"top:{p[2]}px;{'left' if p[0]=='L' else 'right'}:{p[1]}px;"
    ov=[];au=[];js=[]
    for i,(s,e,t,p,sfx,z) in enumerate(O):
        ov.append(f'<div id="w{i}" class="clip word {p[0]}" style="{css(p)}" data-start="{s}" data-duration="{round(e-s,2)}"><span class="tx">{t}</span><i class="bar"></i></div>')
        au.append(f'<audio id="a{i}" src="sfx/{sfx}.wav" data-start="{max(0,s-0.02):.2f}" data-duration="1.1" data-volume="{VOL.get(sfx,0.45)}"></audio>')
        js+= [f'tl.fromTo("#w{i} .tx",{{opacity:0,y:22}},{{opacity:1,y:0,duration:0.38,ease:"expo.out"}},{s});',
              f'tl.fromTo("#w{i} .bar",{{scaleX:0}},{{scaleX:1,duration:0.4,ease:"expo.out"}},{s+0.08:.2f});',
              f'tl.to("#w{i} .tx,#w{i} .bar",{{opacity:0,y:-10,duration:0.2,ease:"power2.in"}},{e-0.22:.2f});']
        if z=="punch": js.append(f'tl.fromTo("#cam",{{scale:1.1}},{{scale:1.02,duration:0.45,ease:"power3.out"}},{s});')
        elif z=="in": js.append(f'tl.to("#cam",{{scale:1.07,duration:{round(e-s,2)},ease:"sine.inOut"}},{s});')
        else: js.append(f'tl.to("#cam",{{scale:1.0,duration:{round(e-s,2)},ease:"sine.inOut"}},{s});')
    for c in cuts:
        au.append(f'<audio src="sfx/swoosh.wav" data-start="{max(0,c-0.1):.2f}" data-duration="1.0" data-volume="0.28"></audio>')
        js.append(f'tl.fromTo("#cam",{{scale:1.09}},{{scale:1.0,duration:0.5,ease:"power3.out"}},{c});')
    A={"slide":('{opacity:0,x:%d}'%(60 if hp[0]=='R' else -60),'{opacity:1,x:0,duration:.45,ease:"expo.out"}','{opacity:0,scale:.6}','{opacity:1,scale:1,duration:.45,ease:"back.out(2.6)"}'),
       "pop":('{opacity:0,scale:.6,y:10}','{opacity:1,scale:1,y:0,duration:.45,ease:"back.out(2.6)"}','{opacity:0,y:16}','{opacity:1,y:0,duration:.45,ease:"expo.out"}'),
       "rise":('{opacity:0,y:30}','{opacity:1,y:0,duration:.5,ease:"expo.out"}','{opacity:0,y:30}','{opacity:1,y:0,duration:.5,ease:"expo.out"}')}[anim]
    hook_js=f'''tl.fromTo("#t1",{A[0]},{A[1]},0.1);
tl.fromTo("#t2",{A[2]},{A[3]},0.55);
tl.fromTo("#cam",{{scale:1.1}},{{scale:1.0,duration:1.0,ease:"power3.out"}},0.1);
tl.to("#cam",{{scale:1.05,duration:{max(0.5,hend-1.2):.2f},ease:"sine.inOut"}},1.1);
tl.to("#title span",{{opacity:0,y:-10,duration:.25,ease:"power2.in"}},{hend-0.25:.2f});'''
    return f'''<!doctype html>
<html><head><meta charset="utf-8">
<style>
@font-face{{font-family:"Noto Color Emoji";src:url("assets/NotoColorEmoji.ttf") format("truetype");}}
@font-face{{font-family:"Lexend Mega";src:url("assets/LexendMega.woff2") format("woff2");font-weight:100 900;}}
html,body{{margin:0;background:#000;}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000;}}
#cam{{position:absolute;inset:0;transform-origin:50% 45%;}}
#cam video{{width:100%;height:100%;object-fit:cover;display:block;}}
.word{{position:absolute;width:440px;z-index:5;}}
.word.L{{text-align:left;}} .word.R{{text-align:right;}}
.word .tx{{display:inline-block;font-family:"Lexend Mega","Noto Color Emoji",sans-serif;font-weight:600;font-size:30px;line-height:1.3;letter-spacing:-0.03em;color:#fff;
  text-shadow:0 2px 6px rgba(0,0,0,.45),0 0 2px rgba(0,0,0,.3);opacity:0;}}
.word .bar{{display:block;height:3px;width:56px;background:#fff;border-radius:2px;margin-top:10px;box-shadow:0 1px 4px rgba(0,0,0,.35);transform:scaleX(0);}}
.word.L .bar{{transform-origin:0 50%;}} .word.R .bar{{margin-left:auto;transform-origin:100% 50%;}}
#title{{position:absolute;{css(hp)}width:520px;text-align:{'right' if hp[0]=='R' else 'left'};z-index:6;color:#fff;font-family:"Lexend Mega",sans-serif;font-weight:600;font-size:34px;line-height:1.35;letter-spacing:-0.03em;
  text-shadow:0 2px 6px rgba(0,0,0,.45),0 0 2px rgba(0,0,0,.3);}}
#title span{{display:inline-block;opacity:0;}}
</style></head>
<body>
<div id="root" data-composition-id="root" data-width="1080" data-height="1920" data-start="0" data-duration="{dur}" data-fps="30">
  <div id="cam"><video id="footage" src="assets/footage.mp4" data-start="0" data-duration="{dur}" data-has-audio="true" data-volume="1"></video></div>
  <div id="title" class="clip" data-start="0" data-duration="{hend}"><span id="t1">{h1}</span><br><span id="t2">{h2}</span></div>
  {chr(10).join("  "+x for x in ov)}
  <audio id="hk1" src="sfx/{isfx[0]}.wav" data-start="0.08" data-duration="1.1" data-volume="{VOL.get(isfx[0],0.45)}"></audio>
  <audio id="hk2" src="sfx/{isfx[1]}.wav" data-start="0.55" data-duration="1.1" data-volume="{min(0.35,VOL.get(isfx[1],0.45))}"></audio>
  {chr(10).join("  "+x for x in au)}
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script>
const tl=gsap.timeline({{paused:true}});
tl.set("#cam",{{scale:1}},0);
{hook_js}
{chr(10).join(js)}
tl.set({{}},{{}},{dur});
window.__timelines=window.__timelines||{{}};window.__timelines["root"]=tl;
</script>
</body></html>'''

def cut(segs,out):
    fc=[];cat=""
    for i,(s,e) in enumerate(segs):
        L=e-s
        fc.append(f"[0:v]trim={s}:{e},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={s}:{e},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={L-0.05:.2f}:d=0.05[a{i}]")
        cat+=f"[v{i}][a{i}]"
    fc.append(f"{cat}concat=n={len(segs)}:v=1:a=1[v][a]")
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i",os.path.join(SRC,"assets/footage.mp4"),"-filter_complex",";".join(fc),
        "-map","[v]","-map","[a]","-c:v","libx264","-crf","15","-preset","fast","-pix_fmt","yuv420p","-r","30","-c:a","aac","-b:a","192k",out],check=True)

for k in (sys.argv[1:] or list(V)):
    segs,dur,O,cuts=plan(k)
    d=os.path.join(HERE,"build",k); os.makedirs(os.path.join(d,"assets"),exist_ok=True)
    if not os.path.exists(os.path.join(d,"sfx")): shutil.copytree(os.path.join(SRC,"sfx"),os.path.join(d,"sfx"))
    for f in ("LexendMega.woff2","NotoColorEmoji.ttf"): shutil.copy(os.path.join(SRC,"assets",f),os.path.join(d,"assets",f))
    if not os.path.exists(os.path.join(d,"assets/footage.mp4")): cut(segs,os.path.join(d,"assets/footage.mp4"))
    open(os.path.join(d,"index.html"),"w").write(html(k,dur,O,cuts))
    print(k,dur,"cuts",cuts,"|"," ; ".join(f"{o[0]}-{o[1]} {o[2].replace('<br>',' ')}" for o in O))

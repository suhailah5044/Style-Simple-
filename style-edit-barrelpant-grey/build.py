# Gaya gummies: Lexend Mega putih, pop per-perkataan, garis kecil, tiada zoom, warna asal.
import json
P=json.load(open("plan.json")); DUR=P["dur"]; SEG=P["seg"]
HOOK=3.2
# Teks setiap scene (ikut poin yang disebut) — [scene, teks, sfx, (mula_relatif, tamat_relatif) atau None=seluruh scene]
T=[
 (0,"Korean Boy Aesthetic <span~class=\"emo\">🇰🇷</span>","ui_blip",(HOOK+0.05-SEG[0][0],None)),
 (1,"Tambah Warna Grey!","ui_notif",None),
 (2,"Repeat Sampai 3 Helai!","sub_boom",None),
 (3,"Wide Leg Cutting!","swoosh",None),
 (4,"Anak 10 & 12 Tahun | Size 150 & 160","ui_tap",None),
 (5,"Simple Fit, Stylish Look!","ui_confirm",None),
 (6,"Pinggang Getah | + Poket Kiri Kanan","ui_blip",None),
 (7,"Jahitan Kemas!","glass_ting",None),
 (8,"Lightweight & Comfy!","ui_notif",None),
 (9,"Loose Fit, | Tak Nampak Sendat!","sub_boom",None),
 (10,"Lelaki & Perempuan | Boleh Pakai!","ui_confirm",None),
 (11,"Easy Match With Anything!","ui_tap",None,"low"),
 (12,"Banyak Colour Options!","coin",None),
 (13,"Auto Nampak Tinggi!","riser_shimmer",(1.6,4.9),"low"),
 (13,"Daily OOTD Approved!","ui_confirm",(5.0,None)),
]
BROLL=[("vid","assets/broll_kids.mp4",SEG[11][0]+0.3,3.9),     # budak pakai jaket+seluar masa "match dengan hoodie"
       ("img","assets/kids.jpg",SEG[13][0]+1.6,3.3)]            # gambar budak masa "auto nampak tinggi"
VOL={"sub_boom":0.4,"swoosh":0.28,"riser_shimmer":0.32,"coin":0.33,"ui_tap":0.4,"glass_ting":0.32}
def words(t): return " ".join("<br>" if w=="|" else f'<span class="k">{w.replace("~"," ")}</span>' for w in t.split(" "))
ov=[];au=[];js=[];br=[]
for i,row in enumerate(T):
    sc,t,sfx,rng=row[:4]; cls="word low" if len(row)>4 else "word"   # low = teks di bawah masa B-roll (tak tutup muka budak)
    a,b=SEG[sc]; s=a+0.1 if rng is None else a+rng[0]; e=(b+0.1 if (rng is None or rng[1] is None) else a+rng[1])
    if sc==len(SEG)-1 and (rng is None or rng[1] is None): e=DUR-0.05
    s=round(s,2);e=round(e,2)
    ov.append(f'<div id="w{i}" class="clip {cls}" data-start="{s}" data-duration="{round(e-s,2)}"><div class="tx">{words(t)}</div><i class="bar"></i></div>')
    au.append(f'<audio id="a{i}" src="sfx/{sfx}.wav" data-start="{max(0,s-0.02):.2f}" data-duration="1.1" data-volume="{VOL.get(sfx,0.38)}"></audio>')
    js.append(f'tl.fromTo("#w{i} .k",{{opacity:0,y:26,scale:.7}},{{opacity:1,y:0,scale:1,duration:0.34,ease:"back.out(2.2)",stagger:0.07}},{s});')
    js.append(f'tl.fromTo("#w{i} .bar",{{scaleX:0}},{{scaleX:1,duration:0.4,ease:"expo.out"}},{s+0.12:.2f});')
    js.append(f'tl.to("#w{i} .tx,#w{i} .bar",{{opacity:0,y:-10,duration:0.2,ease:"power2.in"}},{e-0.22:.2f});')
for n,(k,src,s,d) in enumerate(BROLL):
    s=round(s,2)
    inner=f'<video id="vb{n}" src="{src}" data-start="{s}" data-duration="{d}" muted></video>' if k=="vid" else f'<img id="ib{n}" src="{src}">'
    br.append(f'<div id="br{n}" class="clip broll" data-start="{s}" data-duration="{d}">{inner}</div>')
    js.append(f'tl.fromTo("#br{n}",{{opacity:0}},{{opacity:1,duration:0.35,ease:"sine.out"}},{s});')
    js.append(f'tl.to("#br{n}",{{opacity:0,duration:0.35,ease:"sine.in"}},{s+d-0.35:.2f});')
    if k=="img": js.append(f'tl.fromTo("#ib{n}",{{scale:1.0}},{{scale:1.06,duration:{d},ease:"none"}},{s});')
html=f'''<!doctype html>
<html><head><meta charset="utf-8">
<style>
@font-face{{font-family:"Lexend Mega";src:url("assets/LexendMega.woff2") format("woff2");font-weight:100 900;}}
@font-face{{font-family:"EmojiKR";src:url("assets/EmojiKR.ttf") format("truetype");}}
html,body{{margin:0;background:#000;}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000;}}
#cam{{position:absolute;inset:0;}}
#cam video{{width:100%;height:100%;object-fit:cover;display:block;}}
.broll{{position:absolute;inset:0;z-index:3;opacity:0;overflow:hidden;}}
.broll video,.broll img{{width:100%;height:100%;object-fit:cover;display:block;}}
/* safe zone TikTok/Reels: atas 220px, kanan 140px, bawah 420px */
.word{{position:absolute;top:250px;left:160px;right:160px;text-align:center;z-index:5;}}
.word.low{{top:auto;bottom:470px;}}
.word .tx{{font-family:"Lexend Mega",sans-serif;font-weight:600;font-size:32px;line-height:1.35;letter-spacing:-0.03em;color:#fff;
  text-shadow:0 2px 7px rgba(0,0,0,.55),0 0 2px rgba(0,0,0,.4);}}
.word .k{{display:inline-block;opacity:0;}}
.emo{{font-family:"EmojiKR";text-shadow:none;}}
.word .bar{{display:block;height:3px;width:56px;margin:10px auto 0;background:#fff;border-radius:2px;box-shadow:0 1px 4px rgba(0,0,0,.35);transform:scaleX(0);}}
#hookbg{{position:absolute;left:0;right:0;top:0;height:820px;z-index:5;opacity:0;
  background:linear-gradient(180deg,rgba(0,0,0,.6) 0%,rgba(0,0,0,.42) 50%,rgba(0,0,0,0) 100%);}}
#title{{position:absolute;top:225px;left:90px;right:90px;text-align:center;z-index:6;color:#fff;font-family:"Lexend Mega",sans-serif;font-weight:800;letter-spacing:-0.05em;
  text-shadow:0 4px 18px rgba(0,0,0,.6),0 2px 4px rgba(0,0,0,.55),0 0 1px rgba(0,0,0,.6);}}
#title .l0{{font-size:40px;font-weight:700;letter-spacing:-0.04em;margin-bottom:8px;}}
#title .l1{{font-size:128px;line-height:1.0;}}
#title .l2{{font-size:66px;line-height:1.1;margin-top:8px;}}
#title .k{{display:inline-block;opacity:0;}}
</style></head>
<body>
<div id="root" data-composition-id="root" data-width="1080" data-height="1920" data-start="0" data-duration="{DUR}" data-fps="30">
  <div id="cam"><video id="footage" src="assets/footage.mp4" data-start="0" data-duration="{DUR}" data-has-audio="true" data-volume="1"></video></div>
  {chr(10).join("  "+x for x in br)}
  <div id="hookbg" class="clip" data-start="0" data-duration="{HOOK+0.1:.2f}"></div>
  <div id="title" class="clip" data-start="0" data-duration="{HOOK}"><div class="l0">{words("Nak Anak Nampak Mahal?")}</div><div class="l1">{words("STYLO")}</div><div class="l2">{words("Barrel Pant")}</div></div>
  {chr(10).join("  "+x for x in ov)}
  <audio id="ai1" src="sfx/sub_boom.wav" data-start="0.55" data-duration="1.0" data-volume="0.28"></audio>
  {chr(10).join("  "+x for x in au)}
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script>
const tl=gsap.timeline({{paused:true}});
tl.fromTo("#hookbg",{{opacity:0}},{{opacity:1,duration:.25,ease:"sine.out"}},0);
tl.fromTo("#title .l0 .k",{{opacity:0,y:18}},{{opacity:1,y:0,duration:.3,ease:"expo.out",stagger:.06}},0.05);
tl.fromTo("#title .l1 .k",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.45,ease:"back.out(3)"}},0.55);
tl.fromTo("#title .l2 .k",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.38,ease:"expo.out",stagger:.1}},0.8);
tl.to("#hookbg",{{opacity:0,duration:.3,ease:"sine.in"}},{HOOK-0.2:.2f});
tl.to("#title .k",{{opacity:0,y:-10,duration:.22,ease:"power2.in"}},{HOOK-0.25:.2f});
{chr(10).join(js)}
tl.set({{}},{{}},{DUR});
window.__timelines=window.__timelines||{{}};window.__timelines["root"]=tl;
</script>
</body></html>'''
open("index.html","w").write(html)

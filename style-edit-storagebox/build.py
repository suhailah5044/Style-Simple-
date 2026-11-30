# Storage Box 16L — style edit v2 (HyperFrames, 1080x1920)
# Clean white text, soft entrance. Only 4 SFX, on 4 highlight transitions at real cuts.
# Text: [start, end, main, sub, pos]   pos: T top centre | TT very top (close-up) | TR top right
T = [
 [0.15, 2.8,  "Siapa Suka Organize,", "Wajib Tengok!",           "T"],
 [2.9,  5.2,  "Sesuai Untuk Alat Tulis", "",                     "T"],
 [5.95, 8.0,  "Kemas &amp; Teratur", "",                         "TR"],
 [8.1,  10.9, "Multi-Compartment Design", "Mudah Asingkan Barang","TR"],
 [11.0, 12.05,"Transparent Lid", "Senang Nampak Isi Dalam",      "TT"],
 [12.2, 16.2, "Satu Box,", "Macam-Macam Boleh Simpan!",          "T"],
 [16.8, 18.2, "Simpan Mainan &amp; Aksesori", "",                "T"],
 [20.25, 21.7,"16L Storage Capacity", "",                        "T"],
 [21.75, 23.0,"Praktikal Untuk Rumah", "",                       "T"],
 [23.2, 26.3, "Jimat Ruang Penyimpanan", "",                     "TT"],
 [26.4, 28.25,"Rumah Terus Nampak Kemas!", "",                   "TT"],
]
CTA = [28.4, 32.6, "Grab Masa Promo!"]          # ending: only this text
# Image cards (stills from the footage), soft fade-in, no sound
IMG = [
 ["c_comp", "card_comp.jpg", 13.4, 16.2, "top:560px;left:70px;width:230px", -4],
 ["c_box",  "card_box.jpg",  20.3, 23.0, "top:560px;left:70px;width:230px",  4],
]
# 4 highlight transitions at real cuts: [time, kind, sfx, volume]
FX = [
 [5.87,  "zoom", "whoosh", 0.4],
 [12.1,  "whip", "swoosh", 0.45],
 [23.1,  "spin", "whoosh", 0.4],
 [28.33, "zap",  "zap",    0.4],
]
DUR = 32.6

ov=[];au=[];js=[]
for i,(s,e,m,sub,pos) in enumerate(T):
    subh=f'<span class="sub">{sub}</span>' if sub else ''
    ov.append(f'<div id="w{i}" class="clip word {pos}" data-start="{s}" data-duration="{round(e-s,2)}"><span class="main">{m}</span>{subh}<i class="bar"></i></div>')
    js.append(f'tl.fromTo("#w{i} .main",{{opacity:0,y:10}},{{opacity:1,y:0,duration:0.35,ease:"power2.out"}},{s});')
    if sub:
        js.append(f'tl.fromTo("#w{i} .sub",{{opacity:0,y:8}},{{opacity:1,y:0,duration:0.35,ease:"power2.out"}},{s+0.15:.2f});')
    js.append(f'tl.fromTo("#w{i} .bar",{{scaleX:0}},{{scaleX:1,duration:0.4,ease:"power2.out"}},{s+0.1:.2f});')
    js.append(f'tl.to("#w{i} > *",{{opacity:0,duration:0.2,ease:"power1.in"}},{e-0.2:.2f});')

for id_,src,s,e,css,rot in IMG:
    ov.append(f'<div id="{id_}" class="clip card" style="{css};transform:rotate({rot}deg)" data-start="{s}" data-duration="{round(e-s,2)}"><img src="assets/{src}"></div>')
    js.append(f'tl.fromTo("#{id_}",{{opacity:0,scale:.92}},{{opacity:1,scale:1,duration:.4,ease:"power2.out"}},{s});')
    js.append(f'tl.to("#{id_}",{{opacity:0,duration:.2}},{e-0.2:.2f});')

s,e,txt=CTA
ov.append(f'<div id="cta" class="clip word T cta" data-start="{s}" data-duration="{round(e-s,2)}"><span class="main">{txt}</span><i class="bar"></i></div>')
js.append(f'tl.fromTo("#cta .main",{{opacity:0,scale:.85}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},{s+0.1:.2f});')
js.append(f'tl.fromTo("#cta .bar",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"power2.out"}},{s+0.25:.2f});')

for k,(t,kind,sfx,vol) in enumerate(FX):
    au.append(f'<audio id="fx{k}" src="sfx/{sfx}.wav" data-start="{max(0,t-0.12):.2f}" data-duration="1.0" data-volume="{vol}"></audio>')
    if kind=="zoom":
        js.append(f'tl.fromTo("#cam",{{scale:1.3,filter:"blur(10px)"}},{{scale:1,filter:"blur(0px)",duration:.45,ease:"power3.out",immediateRender:false}},{t});')
    elif kind=="whip":
        js.append(f'tl.fromTo("#cam",{{x:-150,filter:"blur(14px)",scale:1.32}},{{x:0,filter:"blur(0px)",scale:1,duration:.4,ease:"power3.out",immediateRender:false}},{t});')
    elif kind=="spin":
        js.append(f'tl.fromTo("#cam",{{rotation:-14,scale:1.3,filter:"blur(8px)"}},{{rotation:0,scale:1,filter:"blur(0px)",duration:.55,ease:"power3.out",immediateRender:false}},{t});')
    elif kind=="zap":
        js.append(f'tl.fromTo("#flash",{{opacity:.85}},{{opacity:0,duration:.12,immediateRender:false}},{t});')
        js.append(f'tl.fromTo("#flash",{{opacity:.6}},{{opacity:0,duration:.1,immediateRender:false}},{t+0.14:.2f});')
        js.append(f'tl.fromTo("#cam",{{x:-16,scale:1.06,filter:"contrast(1.4) saturate(1.6)"}},{{x:0,scale:1,filter:"contrast(1) saturate(1)",duration:.35,ease:"rough({{strength:2,points:8,taper:\\"out\\",randomize:false}})",immediateRender:false}},{t});')

html=f'''<!doctype html>
<html><head><meta charset="utf-8">
<style>
@font-face{{font-family:"Fredoka";src:url("assets/Fredoka.woff2") format("woff2");font-weight:300 700;}}
html,body{{margin:0;background:#000;}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000;}}
#cam{{position:absolute;inset:0;transform-origin:50% 45%;}}
#cam video{{width:100%;height:100%;object-fit:cover;display:block;}}
#flash{{position:absolute;inset:0;background:#fff;opacity:0;z-index:8;pointer-events:none;}}
.word{{position:absolute;z-index:5;display:flex;flex-direction:column;align-items:center;gap:8px;}}
.word.T{{top:200px;left:0;right:0;}}
.word.TT{{top:120px;left:0;right:0;}}
.word.TR{{top:140px;right:70px;align-items:flex-end;}}
.word .main,.word .sub{{font-family:"Fredoka",sans-serif;color:#fff;text-transform:uppercase;letter-spacing:.04em;opacity:0;
  text-shadow:0 2px 14px rgba(0,0,0,.6),0 1px 3px rgba(0,0,0,.55);}}
.word .main{{font-size:36px;font-weight:600;}}
.word .sub{{font-size:25px;font-weight:500;letter-spacing:.06em;}}
.word .bar{{display:block;width:48px;height:3px;border-radius:2px;background:#fff;box-shadow:0 1px 6px rgba(0,0,0,.55);transform:scaleX(0);}}
.cta{{top:240px;}} .cta .main{{font-size:44px;font-weight:700;}} .cta .bar{{width:80px;}}
.card{{position:absolute;z-index:6;opacity:0;}}
.card img{{display:block;width:100%;border-radius:20px;border:4px solid #fff;box-shadow:0 10px 24px rgba(0,0,0,.28);}}
</style></head>
<body>
<div id="root" data-composition-id="root" data-width="1080" data-height="1920" data-start="0" data-duration="{DUR}" data-fps="30">
  <div id="cam"><video id="footage" src="assets/footage.mp4" data-start="0" data-duration="{DUR}" data-has-audio="true" data-volume="1"></video></div>
  <div id="flash"></div>
{chr(10).join("  "+x for x in ov)}
{chr(10).join("  "+x for x in au)}
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/EasePack.min.js"></script>
<script>
const tl=gsap.timeline({{paused:true}});
tl.set("#cam",{{scale:1,x:0,rotation:0,filter:"blur(0px) contrast(1) saturate(1)"}},0);
tl.set("#flash",{{opacity:0}},0);
{chr(10).join(js)}
tl.set({{}},{{}},{DUR});
window.__timelines=window.__timelines||{{}};window.__timelines["root"]=tl;
</script>
</body></html>'''
open("index.html","w").write(html)

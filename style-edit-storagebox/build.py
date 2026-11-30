# Storage Box 16L — style edit (HyperFrames, 1080x1920)
# Text: [start, end, main, sub, pos, sfx, zoom]
#   pos: T = top centre (medium shot, white wall)  |  TT = very top (close-up, over marble)  |  TR = top right (close-up)
T = [
 [0.15, 2.8,  "Siapa Suka Organize,", "Wajib Tengok!",           "T",  "whoosh",     "out"],
 [2.9,  5.2,  "Sesuai Untuk Alat Tulis", "",                     "T",  "ui_blip",    "in"],
 [5.3,  7.9,  "Kemas &amp; Teratur", "",                         "TR", "ui_tap",     "punch"],
 [8.0,  10.9, "Multi-Compartment Design", "Mudah Asingkan Barang","TR", "ui_notif",   "in"],
 [11.0, 13.3, "Transparent Lid", "Senang Nampak Isi Dalam",      "TT", "glass_ting", "out"],
 [13.4, 16.2, "Satu Box,", "Macam-Macam Boleh Simpan!",          "T",  "ui_confirm", "in"],
 [16.8, 18.2, "Simpan Mainan &amp; Aksesori", "",                "T",  "ui_tap",     "out"],
 [20.25, 21.7,"16L Storage Capacity", "",                        "T",  "sub_boom",   "punch"],
 [21.75, 24.0,"Praktikal Untuk Rumah", "",                       "T",  "ui_blip",    "in"],
 [24.6, 26.3, "Jimat Ruang Penyimpanan", "",                     "TT", "swoosh",     "out"],
 [26.4, 29.1, "Rumah Terus Nampak Kemas!", "",                   "TT", "ui_confirm", "in"],
]
# Ending CTA (only text in the ending)
CTA = [29.2, 32.6, "Grab Masa Promo!"]
# Image cards (stills from the footage): [id, src, start, end, css]
IMG = [
 ["c_comp", "card_comp.jpg", 13.5, 16.2, "top:560px;left:70px;width:230px;--r:-5deg"],
 ["c_box",  "card_box.jpg",  20.3, 24.0, "top:560px;left:70px;width:230px;--r:4deg"],
 ["c_end",  "card_box.jpg",  29.35,32.6, "top:420px;left:70px;width:250px;--r:-4deg"],
]
VOL = {"sub_boom":0.45,"swoosh":0.28,"whoosh":0.3,"coin":0.32,"ui_tap":0.4,"pop":0.35}
DUR = 32.6

ov=[];au=[];js=[]
def zoom(z,s,e):
    if z=="punch": return f'tl.fromTo("#cam",{{scale:1.09}},{{scale:1.02,duration:0.45,ease:"power3.out"}},{s});'
    if z=="in":    return f'tl.to("#cam",{{scale:1.06,duration:{round(e-s,2)},ease:"sine.inOut"}},{s});'
    return f'tl.to("#cam",{{scale:1.0,duration:{round(e-s,2)},ease:"sine.inOut"}},{s});'

for i,(s,e,m,sub,pos,sfx,z) in enumerate(T):
    subh=f'<br><span class="pill sub">{sub}</span>' if sub else ''
    ov.append(f'<div id="w{i}" class="clip word {pos}" data-start="{s}" data-duration="{round(e-s,2)}"><span class="pill main"><i class="dot"></i>{m}</span>{subh}</div>')
    au.append(f'<audio id="a{i}" src="sfx/{sfx}.wav" data-start="{max(0,s-0.03):.2f}" data-duration="1.1" data-volume="{VOL.get(sfx,0.4)}"></audio>')
    js.append(f'tl.fromTo("#w{i} .main",{{opacity:0,y:16,scale:.92}},{{opacity:1,y:0,scale:1,duration:0.4,ease:"back.out(2)"}},{s});')
    js.append(f'tl.fromTo("#w{i} .dot",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{s+0.12:.2f});')
    if sub:
        js.append(f'tl.fromTo("#w{i} .sub",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.38,ease:"expo.out"}},{s+0.28:.2f});')
    js.append(f'tl.to("#w{i} .pill",{{opacity:0,y:-8,duration:0.2,ease:"power2.in"}},{e-0.22:.2f});')
    js.append(zoom(z,s,e))

for k,(id_,src,s,e,css) in enumerate(IMG):
    ov.append(f'<div id="{id_}" class="clip card" style="{css}" data-start="{s}" data-duration="{round(e-s,2)}"><img src="assets/{src}"></div>')
    au.append(f'<audio id="ai{k}" src="sfx/pop.wav" data-start="{max(0,s-0.02):.2f}" data-duration="0.8" data-volume="0.3"></audio>')
    js.append(f'tl.fromTo("#{id_}",{{opacity:0,scale:.6,rotation:0}},{{opacity:1,scale:1,rotation:{css.split("--r:")[1].replace("deg","")},duration:.5,ease:"back.out(2)"}},{s});')
    js.append(f'tl.to("#{id_}",{{y:-8,duration:{round((e-s-0.8)/2,2)},ease:"sine.inOut",yoyo:true,repeat:1}},{s+0.5:.2f});')
    js.append(f'tl.to("#{id_}",{{opacity:0,scale:.85,duration:.22,ease:"power2.in"}},{e-0.24:.2f});')

s,e,txt=CTA
ov.append(f'<div id="cta" class="clip word T cta" data-start="{s}" data-duration="{round(e-s,2)}"><span class="pill grab">{txt}</span></div>')
au.append(f'<audio id="a_cta" src="sfx/riser_shimmer.wav" data-start="{s-0.05:.2f}" data-duration="1.1" data-volume="0.38"></audio>')
au.append(f'<audio id="a_cta2" src="sfx/coin.wav" data-start="{s+0.35:.2f}" data-duration="0.6" data-volume="0.3"></audio>')
js.append(f'tl.fromTo("#cta .grab",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.55,ease:"back.out(2.6)"}},{s});')
js.append(f'tl.fromTo("#cta .grab",{{scale:1}},{{scale:1.06,duration:.5,ease:"sine.inOut",yoyo:true,repeat:3}},{s+0.7:.2f});')
js.append(f'tl.fromTo("#cam",{{scale:1.08}},{{scale:1.0,duration:.6,ease:"power3.out"}},{s});')

html=f'''<!doctype html>
<html><head><meta charset="utf-8">
<style>
@font-face{{font-family:"Fredoka";src:url("assets/Fredoka.woff2") format("woff2");font-weight:300 700;}}
html,body{{margin:0;background:#000;}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000;}}
#cam{{position:absolute;inset:0;transform-origin:50% 45%;}}
#cam video{{width:100%;height:100%;object-fit:cover;display:block;}}
.word{{position:absolute;z-index:5;line-height:1;}}
.word.T{{top:210px;left:0;right:0;text-align:center;}}
.word.TT{{top:110px;left:0;right:0;text-align:center;}}
.word.TR{{top:130px;right:60px;text-align:right;}}
.pill{{display:inline-flex;align-items:center;gap:12px;font-family:"Fredoka",sans-serif;font-weight:600;text-transform:uppercase;
  letter-spacing:.03em;color:#fff;background:rgba(18,18,22,.66);border-radius:999px;opacity:0;
  box-shadow:0 6px 18px rgba(0,0,0,.25);}}
.pill.main{{font-size:31px;padding:14px 26px;}}
.pill.sub{{font-size:23px;font-weight:500;padding:10px 20px;margin-top:10px;background:rgba(255,255,255,.88);color:#1b1b1f;}}
.dot{{width:11px;height:11px;border-radius:50%;background:#ffd23f;flex:none;}}
.cta{{top:250px;}}
.pill.grab{{font-size:40px;font-weight:700;padding:18px 36px;background:#ffd23f;color:#141414;box-shadow:0 8px 26px rgba(0,0,0,.3);}}
.card{{position:absolute;z-index:6;opacity:0;}}
.card img{{display:block;width:100%;border-radius:22px;border:5px solid #fff;box-shadow:0 10px 26px rgba(0,0,0,.3);}}
</style></head>
<body>
<div id="root" data-composition-id="root" data-width="1080" data-height="1920" data-start="0" data-duration="{DUR}" data-fps="30">
  <div id="cam"><video id="footage" src="assets/footage.mp4" data-start="0" data-duration="{DUR}" data-has-audio="true" data-volume="1"></video></div>
{chr(10).join("  "+x for x in ov)}
{chr(10).join("  "+x for x in au)}
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script>
const tl=gsap.timeline({{paused:true}});
tl.set("#cam",{{scale:1}},0);
tl.fromTo("#cam",{{scale:1.08}},{{scale:1.0,duration:1.0,ease:"power3.out"}},0);
{chr(10).join(js)}
tl.set({{}},{{}},{DUR});
window.__timelines=window.__timelines||{{}};window.__timelines["root"]=tl;
</script>
</body></html>'''
open("index.html","w").write(html)

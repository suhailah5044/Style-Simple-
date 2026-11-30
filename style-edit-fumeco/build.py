# Fumeco Micromatic — style edit (HyperFrames, 1080x1920)
# Text: [start, end, html, pos, sfx, zoom]   pos: T (top centre), TL, TR, BL
T = [
 [3.55, 5.55, "Bye Bau Hapak &amp; Kepam", "T",  "swoosh",     "in"],
 [6.35, 7.85, "Khas Untuk Fabrik",         "T",  "ui_blip",    "punch"],
 [8.0, 13.9,  "Sesuai Untuk",              "T",  "ui_notif",   "out"],
 [16.3, 18.1, "Spray 1–2 Kali Je",         "T",  "ui_tap",     "in"],
 [18.15, 19.75, "Wangi Melekat!",          "T",  "sub_boom",   "punch"],
 [19.8, 20.85, "Soft &amp; Lembut",        "T",  "glass_ting", "out"],
 [21.4, 25.2, "2 Haruman <b class=p>Pink</b> &amp; <b class=b>Biru</b>", "T", "ui_confirm", "in"],
 [26.6, 29.8, "Spray Pagi, Balik Rumah Wangi", "T", "swoosh",  "out"],
 [30.0, 31.85, "Buka Pintu Terus Wangi!",  "T",  "sub_boom",   "punch"],
 [32.45, 34.65, "400ML<br>Super Jimat",     "TR", "ui_tap",     "in"],
]
# Image stickers: [id, src, start, end, css-position, sfx]
IMG = [
 ["logo",  "logo.png",      0.25, 2.9,  "top:150px;left:50%;width:420px;margin-left:-210px", "pop"],
 ["i_sofa","ic_sofa.png",   9.35, 13.9, "top:250px;left:216px;width:150px",  "pop"],
 ["i_baju","ic_baju.png",   10.65,13.9, "top:250px;left:386px;width:150px",  "pop"],
 ["i_tud", "ic_tudung.png", 11.65,13.9, "top:250px;left:556px;width:150px",  "pop"],
 ["i_cad", "ic_cadar.png",  12.55,13.9, "top:250px;left:726px;width:150px",  "pop"],
 ["badge", "badge.png",     32.05,34.65,"top:150px;right:90px;width:300px", "coin"],
]
VOL = {"sub_boom":0.45,"swoosh":0.28,"coin":0.32,"ui_tap":0.4,"pop":0.35,"whoosh":0.3}
DUR = 39.4

ov=[];au=[];js=[]
for i,(s,e,t,pos,sfx,z) in enumerate(T):
    ov.append(f'<div id="w{i}" class="clip word {pos}" data-start="{s}" data-duration="{round(e-s,2)}"><span class="tx"><i class="dot"></i>{t}</span></div>')
    au.append(f'<audio id="a{i}" src="sfx/{sfx}.wav" data-start="{max(0,s-0.03):.2f}" data-duration="1.1" data-volume="{VOL.get(sfx,0.4)}"></audio>')
    js.append(f'tl.fromTo("#w{i} .tx",{{opacity:0,y:18,clipPath:"inset(0 100% 0 0)"}},{{opacity:1,y:0,clipPath:"inset(0 0% 0 0)",duration:0.42,ease:"expo.out"}},{s});')
    js.append(f'tl.fromTo("#w{i} .dot",{{scale:0}},{{scale:1,duration:0.35,ease:"back.out(3)"}},{s+0.12:.2f});')
    js.append(f'tl.to("#w{i} .tx",{{opacity:0,y:-8,duration:0.2,ease:"power2.in"}},{e-0.22:.2f});')
    if z=="punch":
        js.append(f'tl.fromTo("#cam",{{scale:1.09}},{{scale:1.02,duration:0.45,ease:"power3.out"}},{s});')
    elif z=="in":
        js.append(f'tl.to("#cam",{{scale:1.06,duration:{round(e-s,2)},ease:"sine.inOut"}},{s});')
    else:
        js.append(f'tl.to("#cam",{{scale:1.0,duration:{round(e-s,2)},ease:"sine.inOut"}},{s});')
for k,(id_,src,s,e,css,sfx) in enumerate(IMG):
    ov.append(f'<div id="{id_}" class="clip stk" style="{css}" data-start="{s}" data-duration="{round(e-s,2)}"><img src="assets/{src}"></div>')
    au.append(f'<audio id="ai{k}" src="sfx/{sfx}.wav" data-start="{max(0,s-0.02):.2f}" data-duration="1.0" data-volume="{VOL.get(sfx,0.35)}"></audio>')
    js.append(f'tl.fromTo("#{id_}",{{opacity:0,scale:.5,y:-20,rotation:-6}},{{opacity:1,scale:1,y:0,rotation:0,duration:.5,ease:"back.out(2.2)"}},{s});')
    js.append(f'tl.to("#{id_}",{{y:-6,duration:{round((e-s-0.8)/2,2)},ease:"sine.inOut",yoyo:true,repeat:1}},{s+0.5:.2f});')
    js.append(f'tl.to("#{id_}",{{opacity:0,scale:.85,duration:.22,ease:"power2.in"}},{e-0.24:.2f});')

html=f'''<!doctype html>
<html><head><meta charset="utf-8">
<style>
@font-face{{font-family:"Fredoka";src:url("assets/Fredoka.woff2") format("woff2");font-weight:300 700;}}
html,body{{margin:0;background:#000;}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000;}}
#cam{{position:absolute;inset:0;transform-origin:50% 40%;}}
#cam video{{width:100%;height:100%;object-fit:cover;display:block;}}
.word{{position:absolute;z-index:5;}}
.word.T{{top:170px;left:0;right:0;text-align:center;}}
.word.TR{{top:405px;right:96px;text-align:right;}}
.word.TR .tx{{text-align:right;}} .word.TR .dot{{display:none;}}
.word .tx{{display:inline-flex;align-items:center;gap:12px;font-family:"Fredoka",sans-serif;font-weight:600;font-size:34px;line-height:1.2;
  letter-spacing:.04em;text-transform:uppercase;color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.5),0 0 2px rgba(0,0,0,.35);opacity:0;}}
.word .dot{{width:12px;height:12px;border-radius:50%;background:#ff6fa5;box-shadow:0 0 10px rgba(255,111,165,.9);flex:none;}}
.word b.p{{color:#ffb3cf;font-weight:600}} .word b.b{{color:#a9d4ff;font-weight:600}}
.stk{{position:absolute;z-index:6;opacity:0;}}
.stk img{{display:block;width:100%;border-radius:26px;border:4px solid #fff;box-shadow:0 8px 24px rgba(0,0,0,.35);}}
</style></head>
<body>
<div id="root" data-composition-id="root" data-width="1080" data-height="1920" data-start="0" data-duration="{DUR}" data-fps="30">
  <div id="cam"><video id="footage" src="assets/footage.mp4" data-start="0" data-duration="{DUR}" data-has-audio="true" data-volume="1"></video></div>
{chr(10).join("  "+x for x in ov)}
  <audio id="a_end" src="sfx/sub_boom.wav" data-start="38.15" data-duration="1.0" data-volume="0.4"></audio>
{chr(10).join("  "+x for x in au)}
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script>
const tl=gsap.timeline({{paused:true}});
tl.set("#cam",{{scale:1}},0);
tl.fromTo("#cam",{{scale:1.08}},{{scale:1.0,duration:1.2,ease:"power3.out"}},0);
{chr(10).join(js)}
// ending: audio only, no text - one punch on "ambil yang ini"
tl.fromTo("#cam",{{scale:1.0}},{{scale:1.08,duration:0.5,ease:"power3.out"}},38.15);
tl.set({{}},{{}},{DUR});
window.__timelines=window.__timelines||{{}};window.__timelines["root"]=tl;
</script>
</body></html>'''
open("index.html","w").write(html)

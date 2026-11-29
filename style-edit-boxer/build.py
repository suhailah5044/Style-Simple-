# Style edit "Brooch Misty" (elegan, minimal) — TIADA TEKS. Motion + SFX + muzik sahaja.
DUR=46.11
CUTS=[7.37,21.55,28.68]          # transisi zoom-through + whoosh
JUMPS=[31.58,32.61]              # jump cut kecil -> punch sahaja
# drift perlahan per segmen: (mula, tamat, scale_dari, scale_ke, x_dari, x_ke)
SEGS=[0,7.37,21.55,28.68,31.58,32.61,DUR]
# aksen produk: (masa, jenis, sfx, vol)
ACC=[
 (1.02,"tap","ting",0.22),(2.12,"tap","ting",0.24),(3.30,"tap","pop_soft",0.35),
(5.50,"tap","pop_soft",0.3),
 (12.6,"soft","fabric",0.3),(19.6,"soft","shimmer",0.22),
 (22.45,"soft","fabric",0.3),(23.65,"tap","ting",0.2),(27.70,"tap","pop_soft",0.38),
 (33.2,"soft","fabric",0.3),(36.45,"tap","pop_soft",0.32),(38.55,"soft","fabric",0.25),
 (42.5,"soft","shimmer",0.2),(44.45,"tap","ting",0.22),
]
# overlay USP: (mula, tamat, teks)
OV=[(0.9,3.4,"Soft &amp; Comfortable"),(4.5,7.25,"Harga Mesra Poket!"),(7.6,9.5,"Design Kartun Menarik"),
 (16.3,19.0,"Kain Lembut"),(19.1,21.4,"Selesa Dipakai"),(21.75,23.5,"Pilihan 27 Design"),
 (25.9,28.55,"4 Pcs Dalam 1 Pack"),(28.85,31.5,"Banyak Pilihan Saiz"),(35.3,38.4,"Tak Rasa Rimas"),
 (41.3,44.0,"Sesuai Untuk Daily Wear")]
au=[]; js=[]; ov=[]
def A(src,t,v,d=1.6): au.append(f'<audio id="s{len(au)}" src="sfx/{src}.wav" data-start="{max(0,t):.2f}" data-duration="{d}" data-volume="{v}"></audio>')
# --- HOOK open: zoom + blur-in yang cepat & halus
A("shimmer",0.0,0.3); A("pop_soft",0.02,0.3)
js.append('tl.fromTo("#pu",{scale:1.16},{scale:1.0,duration:0.9,ease:"expo.out"},0);')
js.append('tl.fromTo("#bl",{filter:"blur(12px)"},{filter:"blur(0px)",duration:0.45,ease:"power2.out"},0);')
# --- drift
for i in range(len(SEGS)-1):
    s,e=SEGS[i],SEGS[i+1]; up=i%2==0
    a,b=(1.02,1.07) if up else (1.07,1.02); xa,xb=(-8,8) if up else (8,-8)
    js.append(f'tl.fromTo("#dr",{{scale:{a},x:{xa}}},{{scale:{b},x:{xb},duration:{e-s:.2f},ease:"sine.inOut",immediateRender:false}},{s});')
# --- transisi zoom-through
for c in CUTS:
    big = c==7.37
    A("swell_hit" if big else "whoosh_soft", c-(1.1 if big else 0.32), 0.42 if big else 0.32, 1.8)
    js.append(f'tl.to("#pu",{{scale:1.14,duration:0.16,ease:"power2.in"}},{c-0.16:.2f});')
    js.append(f'tl.to("#bl",{{filter:"blur(7px)",duration:0.16,ease:"power2.in"}},{c-0.16:.2f});')
    js.append(f'tl.fromTo("#pu",{{scale:1.14}},{{scale:1.0,duration:0.5,ease:"expo.out",immediateRender:false}},{c});')
    js.append(f'tl.fromTo("#bl",{{filter:"blur(7px)"}},{{filter:"blur(0px)",duration:0.32,ease:"power2.out",immediateRender:false}},{c});')
    if big: A("shimmer",c+0.05,0.2)
for c in JUMPS:
    js.append(f'tl.fromTo("#pu",{{scale:1.07}},{{scale:1.0,duration:0.45,ease:"power3.out",immediateRender:false}},{c});')
# --- aksen
for t,k,sfx,v in ACC:
    if sfx: A(sfx,t-0.03,v)
    if k=="tap": js.append(f'tl.fromTo("#pu",{{scale:1.05}},{{scale:1.0,duration:0.5,ease:"power3.out",immediateRender:false}},{t});')
    else: js.append(f'tl.fromTo("#pu",{{scale:1.0}},{{scale:1.035,duration:0.6,ease:"sine.inOut",yoyo:true,repeat:1,immediateRender:false}},{t});')
# --- overlay
for i,(a,b,t) in enumerate(OV):
    ov.append(f'<div id="o{i}" class="clip ov" data-start="{a}" data-duration="{b-a:.2f}"><span class="pill">{t}</span></div>')
    js.append(f'tl.fromTo("#o{i} .pill",{{opacity:0,y:26,scale:0.92,filter:"blur(8px)"}},{{opacity:1,y:0,scale:1,filter:"blur(0px)",duration:0.55,ease:"expo.out",immediateRender:false}},{a});')
    js.append(f'tl.to("#o{i} .pill",{{opacity:0,y:-12,filter:"blur(6px)",duration:0.25,ease:"power2.in"}},{b-0.25:.2f});')
    if not any(abs(t0-a)<0.4 for t0,_,sf,_ in ACC if sf): A("ui_pop",a-0.02,0.3,0.6)
# --- ending
A("riser",DUR-2.0,0.25,1.7); A("shimmer",DUR-0.95,0.28,0.95)
js.append(f'tl.to("#pu",{{scale:1.04,duration:0.9,ease:"sine.inOut"}},{DUR-0.95:.2f});')
html=f'''<!doctype html>
<html><head><meta charset="utf-8">
<style>
html,body{{margin:0;background:#000;}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000;}}
#dr,#pu,#bl{{position:absolute;inset:0;transform-origin:50% 45%;will-change:transform;}}
@font-face{{font-family:"Lexend Mega";src:url("assets/LexendMega.woff2") format("woff2");font-weight:100 900;}}
.ov{{position:absolute;top:250px;left:0;right:0;text-align:center;z-index:5;}}
.ov .pill{{display:inline-block;opacity:0;font-family:"Lexend Mega",sans-serif;font-weight:600;font-size:34px;line-height:1.2;letter-spacing:-0.03em;color:#fff;
  padding:18px 36px;border-radius:999px;background:rgba(18,18,22,.34);border:1.5px solid rgba(255,255,255,.42);
  backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);box-shadow:0 8px 28px rgba(0,0,0,.18);text-shadow:0 1px 3px rgba(0,0,0,.25);}}
#bl video{{width:100%;height:100%;object-fit:cover;display:block;}}
</style></head>
<body>
<div id="root" data-composition-id="root" data-width="1080" data-height="1920" data-start="0" data-duration="{DUR}" data-fps="30">
  <div id="dr"><div id="pu"><div id="bl"><video id="footage" src="assets/footage.mp4" data-start="0" data-duration="{DUR}" data-has-audio="true" data-volume="1"></video></div></div></div>
  {chr(10).join("  "+x for x in ov)}
  <audio id="bgm" src="sfx/music.wav" data-start="0" data-duration="{DUR}" data-volume="0.13"></audio>
  {chr(10).join("  "+x for x in au)}
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script>
const tl=gsap.timeline({{paused:true}});
tl.set("#dr",{{scale:1.02,x:0}},0);tl.set("#pu",{{scale:1}},0);tl.set("#bl",{{filter:"blur(0px)"}},0);
{chr(10).join(js)}
tl.set({{}},{{}},{DUR});
window.__timelines=window.__timelines||{{}};window.__timelines["root"]=tl;
</script>
</body></html>'''
open("index.html","w").write(html)
print("ok",len(au),"audio")

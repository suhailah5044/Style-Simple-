# Kaftan Zebra — versi HOOK KUAT di depan (gaya Misty Brooch).
# Guna: python3 build.py h1|h2|h3  -> tulis index.html
# Struktur: [klip hook dari footage + teks besar + SFX hook unik] -> flash + whoosh -> video penuh v2 (gaya brooch).
import sys, re
V = sys.argv[1] if len(sys.argv) > 1 else "h1"

# klip hook: fail, tempoh, baris teks, posisi (L|R:top), SFX hook (berbeza setiap versi)
HOOKS = {
 "h1": dict(clip="assets/hook_h1.mp4", dur=1.85, lines=["Orang Tak Perasan", "Ni Baju Tidur! 😳"], pos="L:330", sfx="hk_impact"),
 "h2": dict(clip="assets/hook_h2.mp4", dur=2.80, lines=["Harga", "Murah Gila! 😍"], pos="L:270", sfx="hk_kaching"),
 "h3": dict(clip="assets/hook_h3.mp4", dur=2.30, lines=["Dah Beribu", "Terjual! 🔥"], pos="R:330", sfx="hk_celebrate"),
}
HK = HOOKS[V]
H = HK["dur"]

# Ambil senarai teks, cut & motion dari video v2 (style-edit-kaftan-brooch/build.py) supaya sebijik sama
src = open("../style-edit-kaftan-brooch/build.py").read().split("ov, au, js")[0]
ns = {}; exec(src, ns)
O, CUTS, MOT, ORDER, VOL, MAIN = ns["O"], ns["CUTS"], ns["MOT"], ns["ORDER"], ns["VOL"], ns["DUR"]
DUR = round(H + MAIN, 2)

ov, au, js = [], [], []
# ---- HOOK ----
side, top = HK["pos"].split(":")
spans = "".join(f'<span class="hl" id="hl{k}">{l}</span>' for k, l in enumerate(HK["lines"]))
ov.append(f'<div id="hook" class="clip hk {side}" style="top:{top}px" data-start="0" data-duration="{H}">{spans}<i class="bar"></i></div>')
au.append(f'<audio id="a_hk" src="sfx/{HK["sfx"]}.wav" data-start="0.02" data-duration="1.6" data-volume="0.32"></audio>')
au.append(f'<audio id="a_tr" src="sfx/trans_whoosh.wav" data-start="{H-0.45:.2f}" data-duration="0.55" data-volume="0.14"></audio>')
js.append('tl.fromTo("#hcam",{scale:1.16},{scale:1.03,duration:0.5,ease:"power3.out"},0);')
js.append(f'tl.to("#hcam",{{scale:1.08,duration:{H-0.5:.2f},ease:"sine.inOut"}},0.5);')
for k in range(len(HK["lines"])):
    js.append(f'tl.fromTo("#hl{k}",{{opacity:0,scale:1.35,filter:"blur(10px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.42,ease:"back.out(2.2)"}},{0.08+k*0.16:.2f});')
js.append(f'tl.fromTo("#hook .bar",{{scaleX:0}},{{scaleX:1,duration:0.5,ease:"power3.out"}},{0.2+len(HK["lines"])*0.16:.2f});')
js.append(f'tl.to("#hook .hl,#hook .bar",{{opacity:0,scale:1.08,filter:"blur(8px)",duration:0.22,ease:"power1.in"}},{H-0.24:.2f});')
js.append(f'tl.fromTo("#flash",{{opacity:0}},{{opacity:0.75,duration:0.08,ease:"none"}},{H-0.08:.2f});')
js.append(f'tl.to("#flash",{{opacity:0,duration:0.35,ease:"power2.out"}},{H:.2f});')

# ---- VIDEO UTAMA (gaya v2, semua masa dianjak +H) ----
ov.append(f'<div id="title" class="clip" data-start="{H}" data-duration="2.95"><span id="t1">Floral Design,</span><br><span id="t2">So Aesthetic!</span><i class="bar"></i></div>')
au.append(f'<audio id="a_title" src="sfx/soft_chime.wav" data-start="{H+0.2:.2f}" data-duration="1.3" data-volume="0.16"></audio>')
js.append(f'tl.fromTo("#cam",{{scale:1.06,x:0,y:0}},{{scale:1,x:0,y:0,duration:1.6,ease:"power2.out"}},{H});')
js.append(f'tl.fromTo("#t1",{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.8,ease:"power2.out"}},{H+0.2:.2f});')
js.append(f'tl.fromTo("#t2",{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.8,ease:"power2.out"}},{H+0.55:.2f});')
js.append(f'tl.fromTo("#title .bar",{{scaleX:0}},{{scaleX:1,duration:0.7,ease:"power2.out"}},{H+0.8:.2f});')
js.append(f'tl.to("#title span,#title .bar",{{opacity:0,y:-6,duration:0.45,ease:"power1.in"}},{H+2.45:.2f});')
for i, (s, e, tx, pos, sfx) in enumerate(O):
    sd, tp = pos.split(":"); s2, e2 = round(s + H, 2), round(e + H, 2)
    ov.append(f'<div id="w{i}" class="clip word {sd}" style="top:{tp}px" data-start="{s2}" data-duration="{round(e-s,2)}"><span class="tx">{tx}</span><i class="bar"></i></div>')
    au.append(f'<audio id="a{i}" src="sfx/{sfx}.wav" data-start="{s2:.2f}" data-duration="1.3" data-volume="{VOL[sfx]}"></audio>')
    js.append(f'tl.fromTo("#w{i} .tx",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.7,ease:"power2.out"}},{s2});')
    js.append(f'tl.fromTo("#w{i} .bar",{{scaleX:0,opacity:1}},{{scaleX:1,duration:0.7,ease:"power2.out"}},{s2+0.15:.2f});')
    js.append(f'tl.to("#w{i} .tx,#w{i} .bar",{{opacity:0,y:-6,duration:0.45,ease:"power1.in"}},{e2-0.45:.2f});')
text_starts = [o[0] for o in O]
moments = sorted(set(CUTS + [s for s in text_starts if not any(abs(s - c) < 1.3 for c in CUTS)]))
for k, c in enumerate(moments):
    js.append(f'tl.fromTo("#cam",{MOT[ORDER[k % 4]]},{{scale:1,x:0,y:0,duration:1.2,ease:"power2.out",immediateRender:false}},{c+H:.2f});')
    if c in CUTS and not any(abs(c - s) < 0.4 for s in text_starts):
        au.append(f'<audio id="c{k}" src="sfx/air_whoosh.wav" data-start="{max(0,c+H-0.25):.2f}" data-duration="0.8" data-volume="0.08"></audio>')

SH = "text-shadow:0 2px 6px rgba(0,0,0,.45),0 0 2px rgba(0,0,0,.3);"
html = f'''<!doctype html>
<html><head><meta charset="utf-8">
<style>
@font-face{{font-family:"Lexend Mega";src:url("assets/LexendMega.woff2") format("woff2");font-weight:100 900;}}
html,body{{margin:0;background:#000;}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000;}}
.cam{{position:absolute;inset:0;transform-origin:50% 45%;}}
.cam video{{width:100%;height:100%;object-fit:cover;display:block;}}
#flash{{position:absolute;inset:0;background:#fff;opacity:0;z-index:9;pointer-events:none;}}
.word{{position:absolute;width:460px;z-index:5;}}
.word.L,.hk.L{{left:150px;text-align:left;}}
.word.R{{right:150px;text-align:right;}}
.word .tx{{display:inline-block;font-family:"Lexend Mega","Noto Color Emoji",sans-serif;font-weight:600;font-size:30px;line-height:1.35;letter-spacing:-0.03em;color:#fff;{SH}opacity:0;}}
.bar{{display:block;height:3px;width:56px;background:#fff;border-radius:2px;margin-top:12px;box-shadow:0 1px 4px rgba(0,0,0,.35);transform:scaleX(0);}}
.word.L .bar,.hk.L .bar{{transform-origin:0 50%;}} .word.R .bar,.hk.R .bar{{margin-left:auto;transform-origin:100% 50%;}}
.hk{{position:absolute;z-index:6;}}
.hk.L{{left:110px;}} .hk.R{{right:110px;text-align:right;}}
.hk .hl{{display:block;font-family:"Lexend Mega","Noto Color Emoji",sans-serif;font-weight:700;font-size:44px;line-height:1.28;letter-spacing:-0.04em;color:#fff;
  text-shadow:0 3px 10px rgba(0,0,0,.55),0 0 3px rgba(0,0,0,.4);opacity:0;white-space:nowrap;}}
.hk.L .hl{{transform-origin:0 50%;}} .hk.R .hl{{transform-origin:100% 50%;}}
.hk .bar{{width:96px;height:4px;margin-top:16px;}}
#title{{position:absolute;top:420px;left:0;right:0;text-align:center;z-index:6;color:#fff;font-family:"Lexend Mega","Noto Color Emoji",sans-serif;font-weight:600;font-size:34px;line-height:1.4;letter-spacing:-0.03em;{SH}}}
#title span{{display:inline-block;opacity:0;}}
#title .bar{{margin:12px auto 0;}}
</style></head>
<body>
<div id="root" data-composition-id="root" data-width="1080" data-height="1920" data-start="0" data-duration="{DUR}" data-fps="30">
  <div id="hcam" class="cam clip" data-start="0" data-duration="{H}"><video id="hookclip" src="{HK["clip"]}" data-start="0" data-duration="{H}" data-has-audio="true" data-volume="1"></video></div>
  <div id="cam" class="cam clip" data-start="{H}" data-duration="{MAIN}"><video id="footage" src="assets/footage.mp4" data-start="{H}" data-duration="{MAIN}" data-has-audio="true" data-volume="1"></video></div>
  <div id="flash"></div>
  {chr(10).join("  "+x for x in ov)}
  {chr(10).join("  "+x for x in au)}
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script>
const tl=gsap.timeline({{paused:true}});
{chr(10).join(js)}
tl.set({{}},{{}},{DUR});
window.__timelines=window.__timelines||{{}};window.__timelines["root"]=tl;
</script>
</body></html>'''
open("index.html", "w").write(html)
print("built", V, "hook", H, "s, total", DUR, "s")

# Kaftan Zebra — set hook ke-2 (video 6, 7, 8). Hook, intro & gaya edit berbeza untuk setiap video.
# Guna: python3 build.py h4|h5|h6  -> index.html
#   h4 = gaya A "Word Pop"   : teks keluar perkataan demi perkataan, kamera condong sikit
#   h5 = gaya B "Label"      : teks dalam bingkai garis nipis, masuk menyapu dari tepi, kamera pan; hook gaya polaroid
#   h6 = gaya C "Wipe"       : teks didedah sapuan kiri->kanan, garis menegak di sisi, kamera zoom-out lembut; hook ada bar masa
import sys
V = sys.argv[1] if len(sys.argv) > 1 else "h4"

CFG = {
 "h4": dict(clip="assets/hook_h4.mp4", dur=2.85, lines=["Jangan Grab", "Satu Je! 🛒"], pos="R:330", sfx="hk_poppop", style="A"),
 "h5": dict(clip="assets/hook_h5.mp4", dur=3.15, lines=["Balik Kampung", "Pun Sesuai! 🏡"], pos="R:290", sfx="hk_shutter", style="B"),
 "h6": dict(clip="assets/hook_h6.mp4", dur=3.40, lines=["Cepat!", "Corak Laju", "Habis ⏳"], pos="R:240", sfx="hk_tick", style="C"),
}[V]
H, ST = CFG["dur"], CFG["style"]

src = open("../style-edit-kaftan-brooch/build.py").read().split("ov, au, js")[0]
ns = {}; exec(src, ns)
O, CUTS, MAIN = ns["O"], ns["CUTS"], ns["DUR"]
TRIM = 0.17  # buang 5 frame pantas di awal footage asal supaya peralihan dari hook licin
MAIN = round(MAIN - TRIM, 2)
DUR = round(H + MAIN, 2)

# motion kamera (4 jenis) ikut gaya
MOT = {
 "A": [("pulse", "{scale:1.05,rotation:0,x:0,y:0}"), ("tiltL", "{scale:1.045,rotation:-1.2,x:0,y:0}"),
       ("sink", "{scale:1.04,rotation:0,x:0,y:-18}"), ("tiltR", "{scale:1.045,rotation:1.2,x:0,y:0}")],
 "B": [("panL", "{scale:1.05,rotation:0,x:40,y:0}"), ("panU", "{scale:1.05,rotation:0,x:0,y:30}"),
       ("panR", "{scale:1.05,rotation:0,x:-40,y:0}"), ("settle", "{scale:1.06,rotation:0,x:0,y:0}")],
 "C": [("zoomOut", "{scale:1.07,rotation:0,x:0,y:0}"), ("rise", "{scale:1.04,rotation:0,x:0,y:24}"),
       ("driftL", "{scale:1.04,rotation:0,x:24,y:0}"), ("driftR", "{scale:1.04,rotation:0,x:-24,y:0}")],
}[ST]
KW_SFX = {"A": ["word_pop"], "B": ["label_swipe"], "C": ["wipe_tick", "soft_chime"]}[ST]
VOL = {"word_pop": 0.2, "label_swipe": 0.16, "wipe_tick": 0.2, "soft_chime": 0.16, "soft_sparkle": 0.15, "soft_tap": 0.18}

def words(tx):
    out, k = [], 0
    for tok in tx.replace("<br>", " <br> ").split():
        if tok == "<br>": out.append("<br>")
        else: out.append(f'<span class="wd">{tok}</span>'); k += 1
    return " ".join(out).replace(" <br> ", "<br>")

ov, au, js = [], [], []

# ================= HOOK =================
side, top = CFG["pos"].split(":")
if ST == "A":
    inner = "<br>".join(words(l) for l in CFG["lines"])
    ov.append(f'<div id="hook" class="clip hk {side}" style="top:{top}px" data-start="0" data-duration="{H}"><div class="hl">{inner}</div><i class="bar"></i></div>')
    js.append('tl.fromTo("#hook .wd",{opacity:0,scale:1.7,y:6},{opacity:1,scale:1,y:0,duration:0.32,ease:"power4.out",stagger:0.16},0.06);')
    js.append('tl.fromTo("#hcam",{scale:1.12,rotation:-1.5},{scale:1.02,rotation:0,duration:0.6,ease:"power3.out"},0);')
elif ST == "B":
    inner = "".join(f'<span class="lb"><span class="hl">{l}</span></span>' for l in CFG["lines"])
    ov.append(f'<div id="hook" class="clip hk {side}" style="top:{top}px" data-start="0" data-duration="{H}">{inner}</div>')
    js.append('tl.fromTo("#hcam",{scale:0.8,rotation:-4,boxShadow:"0 0 0 26px #fff, 0 30px 80px rgba(0,0,0,.45)"},{scale:1,rotation:0,boxShadow:"0 0 0 0px #fff, 0 0 0 rgba(0,0,0,0)",duration:0.75,ease:"power3.inOut"},0.15);')
    js.append('tl.fromTo("#hook .lb",{opacity:0,clipPath:"inset(0 100% 0 0)"},{opacity:1,clipPath:"inset(0 0% 0 0)",duration:0.45,ease:"power3.out",stagger:0.18},0.75);')
else:
    inner = "".join(f'<span class="hl">{l}</span>' for l in CFG["lines"])
    ov.append(f'<div id="hook" class="clip hk {side}" style="top:{top}px" data-start="0" data-duration="{H}">{inner}<i class="timer"></i></div>')
    js.append('tl.fromTo("#hook .hl",{opacity:1,clipPath:"inset(0 100% 0 0)"},{clipPath:"inset(0 0% 0 0)",duration:0.5,ease:"power2.out",stagger:0.22},0.1);')
    js.append(f'tl.fromTo("#hook .timer",{{scaleX:1,opacity:1}},{{scaleX:0,duration:{H-0.7:.2f},ease:"none"}},0.5);')
    js.append('tl.fromTo("#hcam",{scale:1.0},{scale:1.1,duration:1.1,ease:"power2.in"},0); tl.to("#hcam",{scale:1.03,duration:0.5,ease:"power3.out"},1.1);')
js.append(f'tl.to("#hook",{{opacity:0,duration:0.22,ease:"power1.in"}},{H-0.24:.2f});')
au.append(f'<audio id="a_hk" src="sfx/{CFG["sfx"]}.wav" data-start="0.02" data-duration="1.6" data-volume="0.32"></audio>')
au.append(f'<audio id="a_tr" src="sfx/air_whoosh.wav" data-start="{H-0.4:.2f}" data-duration="0.8" data-volume="0.12"></audio>')
# peralihan berbeza ikut gaya
if ST == "A":   # zoom-blur
    js.append(f'tl.to("#hcam",{{scale:1.25,filter:"blur(6px)",duration:0.25,ease:"power2.in"}},{H-0.25:.2f});')
    js.append(f'tl.fromTo("#cam",{{scale:1.2,filter:"blur(6px)"}},{{scale:1,filter:"blur(0px)",duration:0.45,ease:"power3.out"}},{H:.2f});')
elif ST == "B": # slide
    js.append(f'tl.to("#hcam",{{x:-1080,duration:0.3,ease:"power3.in"}},{H-0.3:.2f});')
    js.append(f'tl.fromTo("#cam",{{x:1080}},{{x:0,duration:0.45,ease:"power3.out"}},{H-0.05:.2f});')
else:           # dip to white
    js.append(f'tl.fromTo("#flash",{{opacity:0}},{{opacity:0.85,duration:0.12,ease:"none"}},{H-0.12:.2f});')
    js.append(f'tl.to("#flash",{{opacity:0,duration:0.4,ease:"power2.out"}},{H:.2f});')

# ================= VIDEO UTAMA =================
def kw(i, s, e, tx, sd, tp, idname):
    s2, e2 = round(s + H - (TRIM if s > 0 else 0), 2), round(e + H - TRIM, 2)
    if ST == "A":
        ov.append(f'<div id="{idname}" class="clip word {sd} sA" style="top:{tp}px" data-start="{s2}" data-duration="{round(e-s,2)}"><span class="tx">{words(tx)}</span><i class="bar"></i></div>')
        js.append(f'tl.fromTo("#{idname} .wd",{{opacity:0,y:14,scale:0.9}},{{opacity:1,y:0,scale:1,duration:0.45,ease:"back.out(1.8)",stagger:0.09}},{s2});')
        js.append(f'tl.fromTo("#{idname} .bar",{{scaleX:0}},{{scaleX:1,duration:0.6,ease:"power2.out"}},{s2+0.25:.2f});')
        js.append(f'tl.to("#{idname} .wd,#{idname} .bar",{{opacity:0,y:-6,duration:0.35,ease:"power1.in",stagger:0.03}},{e2-0.45:.2f});')
    elif ST == "B":
        ov.append(f'<div id="{idname}" class="clip word {sd} sB" style="top:{tp}px" data-start="{s2}" data-duration="{round(e-s,2)}"><span class="lb"><span class="tx">{tx}</span></span></div>')
        js.append(f'tl.fromTo("#{idname} .lb",{{opacity:0,clipPath:"{"inset(0 100% 0 0)" if sd=="L" else "inset(0 0 0 100%)"}"}},{{opacity:1,clipPath:"inset(0 0% 0 0%)",duration:0.6,ease:"power3.out"}},{s2});')
        js.append(f'tl.fromTo("#{idname} .tx",{{x:{-18 if sd=="L" else 18}}},{{x:0,duration:0.7,ease:"power3.out"}},{s2});')
        js.append(f'tl.to("#{idname} .lb",{{opacity:0,duration:0.4,ease:"power1.in"}},{e2-0.42:.2f});')
    else:
        ov.append(f'<div id="{idname}" class="clip word {sd} sC" style="top:{tp}px" data-start="{s2}" data-duration="{round(e-s,2)}"><i class="vbar"></i><span class="tx">{tx}</span></div>')
        js.append(f'tl.fromTo("#{idname} .vbar",{{scaleY:0}},{{scaleY:1,duration:0.4,ease:"power3.out"}},{s2});')
        js.append(f'tl.fromTo("#{idname} .tx",{{opacity:1,clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:0.65,ease:"power2.out"}},{s2+0.12:.2f});')
        js.append(f'tl.to("#{idname} .tx,#{idname} .vbar",{{opacity:0,duration:0.4,ease:"power1.in"}},{e2-0.42:.2f});')

kw(-1, 0, 2.95, "Floral Design,<br>So Aesthetic!", "C", 420, "title")
au.append(f'<audio id="a_title" src="sfx/soft_sparkle.wav" data-start="{H+0.15:.2f}" data-duration="1.3" data-volume="0.13"></audio>')
for i, (s, e, tx, pos, sfx) in enumerate(O):
    sd, tp = pos.split(":")
    kw(i, s, e, tx, sd, tp, f"w{i}")
    snd = "soft_sparkle" if sfx == "soft_sparkle" else KW_SFX[i % len(KW_SFX)]
    au.append(f'<audio id="a{i}" src="sfx/{snd}.wav" data-start="{s+H-TRIM:.2f}" data-duration="1.3" data-volume="{VOL[snd]}"></audio>')

text_starts = [o[0] for o in O]
moments = sorted(set(CUTS + [s for s in text_starts if not any(abs(s - c) < 1.3 for c in CUTS)]))
for k, c in enumerate(moments):
    js.append(f'tl.fromTo("#cam",{MOT[k % 4][1]},{{scale:1,rotation:0,x:0,y:0,duration:{1.0 if ST=="C" else 1.2},ease:"power2.out",immediateRender:false}},{c+H-TRIM:.2f});')
    if c in CUTS and not any(abs(c - s) < 0.4 for s in text_starts):
        au.append(f'<audio id="c{k}" src="sfx/air_whoosh.wav" data-start="{max(0,c+H-TRIM-0.25):.2f}" data-duration="0.8" data-volume="0.08"></audio>')

SH = "text-shadow:0 2px 6px rgba(0,0,0,.45),0 0 2px rgba(0,0,0,.3);"
FONT = 'font-family:"Lexend Mega","Noto Color Emoji",sans-serif;'
html = f'''<!doctype html>
<html><head><meta charset="utf-8">
<style>
@font-face{{font-family:"Lexend Mega";src:url("assets/LexendMega.woff2") format("woff2");font-weight:100 900;}}
html,body{{margin:0;background:#000;}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#f1e7ee;}}
.cam{{position:absolute;inset:0;transform-origin:50% 45%;overflow:hidden;}}
.cam video{{width:100%;height:100%;object-fit:cover;display:block;}}
#flash{{position:absolute;inset:0;background:#fff;opacity:0;z-index:9;pointer-events:none;}}
.word{{position:absolute;width:460px;z-index:5;}}
.word.L,.hk.L{{left:150px;text-align:left;}} .word.R,.hk.R{{right:150px;text-align:right;}}
.word.C{{left:310px;text-align:center;}}
.tx{{display:inline-block;{FONT}font-weight:600;font-size:30px;line-height:1.35;letter-spacing:-0.03em;color:#fff;{SH}}}
.wd{{display:inline-block;opacity:0;}}
.word.L .wd{{transform-origin:0 100%;}} .word.R .wd{{transform-origin:100% 100%;}}
.bar{{display:block;height:3px;width:56px;background:#fff;border-radius:2px;margin-top:12px;box-shadow:0 1px 4px rgba(0,0,0,.35);transform:scaleX(0);}}
.L .bar{{transform-origin:0 50%;}} .R .bar{{margin-left:auto;transform-origin:100% 50%;}} .C .bar{{margin:12px auto 0;transform-origin:50% 50%;}}
/* gaya B: label bingkai */
.lb{{display:inline-block;padding:10px 18px 11px;border:2px solid rgba(255,255,255,.9);border-radius:16px;background:rgba(30,15,35,.14);opacity:0;
  box-shadow:0 2px 10px rgba(0,0,0,.18);}}
.word.sB .tx{{font-size:28px;}}
/* gaya C: garis menegak */
.word.sC .vbar{{display:inline-block;width:4px;align-self:stretch;background:#fff;border-radius:2px;box-shadow:0 1px 4px rgba(0,0,0,.35);transform:scaleY(0);transform-origin:50% 0;}}
.word.sC{{display:flex;gap:14px;}} .word.R.sC{{flex-direction:row-reverse;}} .word.C.sC{{justify-content:center;}}
.word.sC .tx{{clip-path:inset(0 100% 0 0);}}
#title{{left:150px;right:150px;width:auto;}}
/* hook */
.hk{{position:absolute;z-index:6;}}
.hk.L{{left:110px;}} .hk.R{{right:110px;}}
.hk .hl{{display:block;{FONT}font-weight:700;font-size:44px;line-height:1.3;letter-spacing:-0.04em;color:#fff;text-shadow:0 3px 10px rgba(0,0,0,.55),0 0 3px rgba(0,0,0,.4);white-space:nowrap;}}
.hk .bar{{width:96px;height:4px;margin-top:16px;transform:scaleX(1);}}
.hk .lb{{display:table;margin:0 0 12px;}} .hk.R .lb{{margin-left:auto;}}
.hk .lb .hl{{font-size:40px;}}
.hk .timer{{display:block;height:5px;border-radius:3px;background:linear-gradient(90deg,#fff,#ffd3ea);margin-top:16px;transform-origin:100% 50%;box-shadow:0 1px 4px rgba(0,0,0,.35);}}
.hk.R .timer{{transform-origin:0 50%;}}
.hk.R .hl{{text-align:right;}}
</style></head>
<body>
<div id="root" data-composition-id="root" data-width="1080" data-height="1920" data-start="0" data-duration="{DUR}" data-fps="30">
  <div id="hcam" class="cam clip" data-start="0" data-duration="{H}"><video src="{CFG["clip"]}" data-start="0" data-duration="{H}" data-has-audio="true" data-volume="1"></video></div>
  <div id="cam" class="cam clip" data-start="{H-0.05 if ST=="B" else H}" data-duration="{MAIN}"><video id="footage" src="assets/main_trim.mp4" data-start="{H-0.05 if ST=="B" else H}" data-duration="{MAIN}" data-has-audio="true" data-volume="1"></video></div>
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
print("built", V, "style", ST, "hook", H, "total", DUR)

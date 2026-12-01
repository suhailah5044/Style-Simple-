# 5 hook variants of the Storage Box 16L edit. Each variant gets its own HyperFrames project in hooks/<id>/.
# Usage: python3 build_hooks.py /path/to/raw.mov      (raw footage is cut + re-encoded per variant)
import os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)                     # style-edit-storagebox/
RAW = sys.argv[1] if len(sys.argv) > 1 else None
TRIM = 0.07                                      # skip baked cover frame at start of raw clip
BODY_LEN = 32.6 - TRIM

# ---- body (same as final v2), times relative to original footage ----
BODY_T = [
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
CTA = [28.4, 32.6, "Grab Masa Promo!"]
IMG = [
 ["c_comp", "card_comp.jpg", 13.4, 16.2, "top:560px;left:70px;width:230px", -4],
 ["c_box",  "card_box.jpg",  20.3, 23.0, "top:560px;left:70px;width:230px",  4],
]
BODY_FX = [[5.87,"zoom","whoosh",0.4],[12.1,"whip","swoosh",0.45],[23.1,"spin","whoosh",0.4],[28.33,"zap","zap",0.4]]

# ---- variants ----
# pre: footage segments (orig seconds) played muted before the main clip
# hook: [start, end, main, sub, pos]  (times in final video)
# words: word-by-word hook [[t, word], ...] + line timing
# hfx: [time, kind]  visual-only effects in the hook; hsfx: [time, sfx, vol]
# lead: replacement for body line 0 (None = drop it), shift1: new start for body line 1
V = {
 "h1_zoom": dict(title="ZOOM PUNCH", pre=[(6.0,7.3)],
    hook=[[0.05,1.3,"16 Liter.","Semua Muat!","TT"]],
    hfx=[[0,"zoom"],[1.3,"whip"]], hsfx=[[0,"sub_boom",0.5]],
    lead=["Siapa Suka Organize,","Wajib Tengok!"], snap=[0.2,0.7,1.2,1.45,2.6]),
 "h2_spin": dict(title="PUSING", pre=[(11.0,12.1)],
    hook=[[0.1,1.1,"Barang Bersepah?","Ni Solution Dia","TT"]],
    hfx=[[0,"spin"],[1.1,"zoom"]], hsfx=[[0,"whoosh",0.45]],
    lead=["Stock Stationery?","Simpan Dalam Box Ni!"], snap=[0.15,0.6,1.0,1.25,2.4]),
 "h3_soalan": dict(title="SOALAN", pre=[],
    words=dict(t0=0.05,t1=3.35,pos="T",w=[[0.1,"Korang"],[0.5,"Suka"],[0.9,"Stock"],[1.55,"Stationery?"]],sub=[2.3,"Wajib Ada Box Ni"]),
    hfx=[[0,"push"],[3.43,"zap"]], hsfx=[[3.43,"zap",0.4]],
    lead=None, shift1=3.55, snap=[0.6,1.2,1.8,2.6,3.5]),
 "h4_result": dict(title="RESULT DULU", pre=[(30.3,32.0)],
    hook=[[0.05,1.7,"Viral Kat TikTok!","Box 16L Serba Guna","T"]],
    hfx=[[0,"zap"],[1.7,"whip"]], hsfx=[[0,"zap",0.4]],
    lead=["Siapa Suka Organize,","Wajib Tengok!"], snap=[0.25,0.8,1.5,1.85,3.0]),
 "h5_montaj": dict(title="MONTAJ LAJU", pre=[(6.2,6.7),(11.3,11.8),(24.3,24.8),(30.9,31.4)],
    hook=[[0.0,0.5,"Susun.","","TT"],[0.5,1.0,"Simpan.","","TT"],[1.0,1.5,"Nampak.","","TT"],[1.5,2.0,"Kemas!","","T"]],
    hfx=[[0,"zoom"],[0.5,"blink"],[1.0,"blink"],[1.5,"blink"],[2.0,"whip"]], hsfx=[[0.0,"riser_shimmer",0.35],[1.5,"sub_boom",0.4]],
    lead=["Satu Box Je,","Semua Tersusun!"], snap=[0.25,0.75,1.25,1.75,2.4]),
}

def fx_js(t, kind):
    ir = "immediateRender:false"
    if kind=="zoom":  return [f'tl.fromTo("#cam",{{scale:1.3,filter:"blur(10px)"}},{{scale:1,filter:"blur(0px)",duration:.45,ease:"power3.out",{ir}}},{t:.2f});']
    if kind=="whip":  return [f'tl.fromTo("#cam",{{x:-150,filter:"blur(14px)",scale:1.32}},{{x:0,filter:"blur(0px)",scale:1,duration:.4,ease:"power3.out",{ir}}},{t:.2f});']
    if kind=="spin":  return [f'tl.fromTo("#cam",{{rotation:-14,scale:1.3,filter:"blur(8px)"}},{{rotation:0,scale:1,filter:"blur(0px)",duration:.55,ease:"power3.out",{ir}}},{t:.2f});']
    if kind=="blink": return [f'tl.fromTo("#flash",{{opacity:.45}},{{opacity:0,duration:.12,{ir}}},{t:.2f});',
                              f'tl.fromTo("#cam",{{scale:1.12}},{{scale:1,duration:.3,ease:"power3.out",{ir}}},{t:.2f});']
    if kind=="push":  return [f'tl.fromTo("#cam",{{scale:1}},{{scale:1.1,duration:3.4,ease:"sine.in",{ir}}},{t:.2f});']
    if kind=="zap":   return [f'tl.fromTo("#flash",{{opacity:.85}},{{opacity:0,duration:.12,{ir}}},{t:.2f});',
                              f'tl.fromTo("#flash",{{opacity:.6}},{{opacity:0,duration:.1,{ir}}},{t+0.14:.2f});',
                              f'tl.fromTo("#cam",{{x:-16,scale:1.06,filter:"contrast(1.4) saturate(1.6)"}},{{x:0,scale:1,filter:"contrast(1) saturate(1)",duration:.35,ease:"rough({{strength:2,points:8,taper:\\"out\\",randomize:false}})",{ir}}},{t:.2f});']
    raise ValueError(kind)

def text_block(id_, s, e, m, sub, pos, cls="", fast=False):
    subh = f'<span class="sub">{sub}</span>' if sub else ''
    ov = f'<div id="{id_}" class="clip word {pos} {cls}" data-start="{s:.2f}" data-duration="{e-s:.2f}"><span class="main">{m}</span>{subh}<i class="bar"></i></div>'
    d = 0.15 if fast else 0.35
    js = [f'tl.fromTo("#{id_} .main",{{opacity:0,y:10}},{{opacity:1,y:0,duration:{d},ease:"power2.out"}},{s:.2f});',
          f'tl.fromTo("#{id_} .bar",{{scaleX:0}},{{scaleX:1,duration:{d+0.05:.2f},ease:"power2.out"}},{s+0.05:.2f});']
    if sub: js.append(f'tl.fromTo("#{id_} .sub",{{opacity:0,y:8}},{{opacity:1,y:0,duration:0.35,ease:"power2.out"}},{s+0.2:.2f});')
    if not fast: js.append(f'tl.to("#{id_} > *",{{opacity:0,duration:0.2,ease:"power1.in"}},{e-0.2:.2f});')
    return ov, js

def build(vid, cfg):
    out = os.path.join(HERE, vid); os.makedirs(os.path.join(out,"assets"), exist_ok=True)
    for f in ["Fredoka.woff2","gsap.min.js","EasePack.min.js","card_comp.jpg","card_box.jpg"]:
        shutil.copy(os.path.join(BASE,"assets",f), os.path.join(out,"assets",f))
    shutil.copytree(os.path.join(BASE,"sfx"), os.path.join(out,"sfx"), dirs_exist_ok=True)
    OFF = round(sum(b-a for a,b in cfg["pre"]), 2)
    sh = lambda t: round(t - TRIM + OFF, 2)                 # orig footage time -> final time
    DUR = round(OFF + BODY_LEN, 2)
    ov, js, au = [], [], []

    # hook text
    for i,(s,e,m,sub,pos) in enumerate(cfg.get("hook",[])):
        o,j = text_block(f"h{i}", s, e, m, sub, pos, "hook", fast=len(cfg["hook"])>1); ov.append(o); js += j
    if "words" in cfg:
        w = cfg["words"]
        spans = "".join(f'<span class="wd" id="wd{k}">{x}</span> ' for k,(_,x) in enumerate(w["w"]))
        ov.append(f'<div id="hw" class="clip word {w["pos"]} hook" data-start="{w["t0"]}" data-duration="{w["t1"]-w["t0"]:.2f}"><span class="main" style="opacity:1">{spans}</span><span class="sub">{w["sub"][1]}</span><i class="bar"></i></div>')
        for k,(t,_) in enumerate(w["w"]):
            js.append(f'tl.fromTo("#wd{k}",{{opacity:0,y:12}},{{opacity:1,y:0,duration:.25,ease:"power2.out"}},{t});')
        js.append(f'tl.fromTo("#hw .sub",{{opacity:0,y:8}},{{opacity:1,y:0,duration:.35,ease:"power2.out"}},{w["sub"][0]});')
        js.append(f'tl.fromTo("#hw .bar",{{scaleX:0}},{{scaleX:1,duration:.4,ease:"power2.out"}},{w["sub"][0]+0.1:.2f});')
        js.append(f'tl.to("#hw > *",{{opacity:0,duration:.15}},{w["t1"]-0.15:.2f});')

    # body text (line 0 replaced by lead)
    for i,(s,e,m,sub,pos) in enumerate(BODY_T):
        if i==0:
            if cfg["lead"] is None: continue
            m,sub = cfg["lead"]; s = s + 0.1
        if i==1 and cfg.get("shift1"): s = cfg["shift1"] + TRIM - OFF
        o,j = text_block(f"w{i}", sh(s), sh(e), m, sub, pos); ov.append(o); js += j
    for id_,src,s,e,css,rot in IMG:
        ov.append(f'<div id="{id_}" class="clip card" style="{css};transform:rotate({rot}deg)" data-start="{sh(s)}" data-duration="{e-s:.2f}"><img src="assets/{src}"></div>')
        js += [f'tl.fromTo("#{id_}",{{opacity:0,scale:.92}},{{opacity:1,scale:1,duration:.4,ease:"power2.out"}},{sh(s)});',
               f'tl.to("#{id_}",{{opacity:0,duration:.2}},{sh(e)-0.2:.2f});']
    s,e,txt = CTA
    ov.append(f'<div id="cta" class="clip word T cta" data-start="{sh(s)}" data-duration="{DUR-sh(s):.2f}"><span class="main">{txt}</span><i class="bar"></i></div>')
    js += [f'tl.fromTo("#cta .main",{{opacity:0,scale:.85}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},{sh(s)+0.1:.2f});',
           f'tl.fromTo("#cta .bar",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"power2.out"}},{sh(s)+0.25:.2f});']

    # effects + sfx
    for t,kind in cfg["hfx"]: js += fx_js(t, kind)
    for k,(t,sfx,vol) in enumerate(cfg["hsfx"]):
        au.append(f'<audio id="hs{k}" src="sfx/{sfx}.wav" data-start="{max(0,t-0.05):.2f}" data-duration="1.1" data-volume="{vol}"></audio>')
    for k,(t,kind,sfx,vol) in enumerate(BODY_FX):
        js += fx_js(sh(t), kind)
        au.append(f'<audio id="fx{k}" src="sfx/{sfx}.wav" data-start="{max(0,sh(t)-0.12):.2f}" data-duration="1.0" data-volume="{vol}"></audio>')

    html = TEMPLATE.format(DUR=DUR, OV="\n".join("  "+x for x in ov), AU="\n".join("  "+x for x in au), JS="\n".join(js))
    open(os.path.join(out,"index.html"),"w").write(html)
    open(os.path.join(out,".gitignore"),"w").write("assets/footage.mp4\n.hyperframes/\n")

    # footage: muted pre-segments + main clip (audio delayed by OFF)
    fp = os.path.join(out,"assets","footage.mp4")
    if RAW and not os.path.exists(fp):
        parts=[]; fc=[]
        for k,(a,b) in enumerate(cfg["pre"]):
            fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[p{k}]"); parts.append(f"[p{k}]")
        fc.append(f"[0:v]trim=start={TRIM},setpts=PTS-STARTPTS[m]"); parts.append("[m]")
        fc.append(f"{''.join(parts)}concat=n={len(parts)}:v=1:a=0[v]")
        fc.append(f"[0:a]atrim=start={TRIM},asetpts=PTS-STARTPTS,adelay=delays={int(OFF*1000)}:all=1[a]")
        subprocess.run(["ffmpeg","-v","error","-y","-i",RAW,"-filter_complex",";".join(fc),"-map","[v]","-map","[a]",
            "-c:v","libx264","-crf","18","-preset","fast","-pix_fmt","yuv420p","-r","30","-c:a","aac","-b:a","192k","-movflags","+faststart",fp],check=True)
    print(vid, "OFF", OFF, "DUR", DUR)

TEMPLATE = '''<!doctype html>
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
.word.hook .main{{font-size:46px;font-weight:700;}} .word.hook .sub{{font-size:28px;}} .word.hook .bar{{width:64px;}}
.word .wd{{display:inline-block;opacity:0;}}
.cta{{top:240px;}} .cta .main{{font-size:44px;font-weight:700;}} .cta .bar{{width:80px;}}
.card{{position:absolute;z-index:6;opacity:0;}}
.card img{{display:block;width:100%;border-radius:20px;border:4px solid #fff;box-shadow:0 10px 24px rgba(0,0,0,.28);}}
</style></head>
<body>
<div id="root" data-composition-id="root" data-width="1080" data-height="1920" data-start="0" data-duration="{DUR}" data-fps="30">
  <div id="cam"><video id="footage" src="assets/footage.mp4" data-start="0" data-duration="{DUR}" data-has-audio="true" data-volume="1"></video></div>
  <div id="flash"></div>
{OV}
{AU}
</div>
<script src="assets/gsap.min.js"></script>
<script src="assets/EasePack.min.js"></script>
<script>
const tl=gsap.timeline({{paused:true}});
tl.set("#cam",{{scale:1,x:0,rotation:0,filter:"blur(0px) contrast(1) saturate(1)"}},0);
tl.set("#flash",{{opacity:0}},0);
{JS}
tl.set({{}},{{}},{DUR});
window.__timelines=window.__timelines||{{}};window.__timelines["root"]=tl;
</script>
</body></html>'''

if __name__ == "__main__":
    only = sys.argv[2:] or list(V)
    for vid in only: build(vid, V[vid])

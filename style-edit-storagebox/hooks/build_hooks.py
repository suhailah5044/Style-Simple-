# 5 variants of the Storage Box 16L edit (each opens with a different strong voice line + its shot)
# — each has its own hook AND its own look for the whole video:
# text theme, copy, transition set, SFX set, colour grade, cards and CTA wording.
# Usage: python3 build_hooks.py /path/to/raw.mov [variant ...]
import os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
RAW = sys.argv[1] if len(sys.argv) > 1 else None
TRIM = 0.07
BODY_LEN = 32.6 - TRIM

# text windows in ORIGINAL footage time + which shot is under them
#  M = medium shot (wall top/left free) | C1 = compartments close-up (top-right free)
#  C2 = lid close-up (top free)         | C3 = box close-up (top free)
WIN = [(0.15,2.8,"M"),(2.9,5.2,"M"),(5.95,8.0,"C1"),(8.1,10.9,"C1"),(11.0,12.05,"C2"),(12.2,16.2,"M"),
       (16.8,18.2,"M"),(20.25,21.7,"M"),(21.75,23.0,"M"),(23.2,26.3,"C3"),(26.4,28.25,"C3")]
CUTS = [5.87, 12.1, 23.1, 28.33]
CTA_AT = 28.4

THEMES = {  # shot -> position class
 "clean":   {"M":"T",  "C1":"TR","C2":"TT","C3":"TT"},
 "script":  {"M":"TL", "C1":"TR","C2":"TT","C3":"TT"},
 "label":   {"M":"T",  "C1":"TR","C2":"TT","C3":"TT"},
 "list":    {"M":"TL", "C1":"TR","C2":"TT","C3":"TT"},
 "kinetic": {"M":"T",  "C1":"TR","C2":"TT","C3":"TT"},
}

V = {
 "h1_zoom": dict(theme="clean", grade="none", pre=[(18.25,20.87)], pre_audio=(18.25,20.87),
    hook=[[0.05,2.62,("16 Liter.","Semua Muat!"),"T"]],
    hfx=[[0,"zoom"],[2.62,"whip"]], hsfx=[[0,"sub_boom",0.5]],
    copy=[("Siapa Suka Organize,","Wajib Tengok!"),("Sesuai Untuk Alat Tulis",""),("Kemas &amp; Teratur",""),
          ("Multi-Compartment Design","Mudah Asingkan Barang"),("Transparent Lid","Senang Nampak Isi Dalam"),
          ("Satu Box,","Macam-Macam Boleh Simpan!"),("Simpan Mainan &amp; Aksesori",""),("16L Storage Capacity",""),
          ("Praktikal Untuk Rumah",""),("Jimat Ruang Penyimpanan",""),("Rumah Terus Nampak Kemas!","")],
    cards=[("card_comp.jpg",13.4,16.2,-4),("card_box.jpg",20.3,23.0,4)],
    fx=[("zoom","whoosh",.4),("whip","swoosh",.45),("spin","whoosh",.4),("zap","zap",.4)],
    cta=("Grab Masa Promo!","")),
 "h2_spin": dict(theme="script", grade="warm", pre=[(8.06,10.9)], pre_audio=(8.06,10.9),
    hook=[[0.1,2.84,("Senang Cari","Sangat-Sangat Mudah"),"TR"]],
    hfx=[[0,"spin"],[2.84,"zoom"]], hsfx=[[0,"whoosh",0.45]],
    copy=[("Organize","Lover Wajib Tengok"),("Alat Tulis","Stock Sampai Penuh"),("Kemas","&amp; Teratur"),
          ("Banyak Petak","Mudah Asingkan"),("Transparent","Nampak Isi Dalam"),("Satu Box","Macam-Macam Muat"),
          ("Mainan","&amp; Aksesori Pun Boleh"),("16 Liter","Muat Banyak"),("Praktikal","Untuk Rumah"),
          ("Jimat Ruang","Tak Makan Tempat"),("Rumah Kemas","Hati Pun Tenang")],
    cards=[("card_lid.jpg",13.4,16.2,5)],
    fx=[("spin","glass_ting",.4),("zoom","swoosh",.4),("spin","glass_ting",.4),("flash","riser_shimmer",.38)],
    cta=("Grab","Masa Promo")),
 "h3_soalan": dict(theme="label", grade="cool", pre=[(29.15,32.4)], pre_audio=(29.15,32.4),
    words=dict(t0=0.02,t1=3.25,w=[[0.05,"Harga"],[0.85,"Mesra"],[1.15,"<em>Pocket</em>"]],sub=[1.65,"Yang Penting Berbaloi"]),
    hfx=[[0,"push"],[3.25,"zap"]], hsfx=[[0,"coin",0.4]],
    copy=[("Suka Stock <em>Stationery</em>?",""),("<em>Sesuai</em> Untuk Alat Tulis",""),("<em>Kemas</em> &amp; Teratur",""),("<em>Multi</em>-Compartment",""),
          ("Lid <em>Transparent</em>",""),("Satu Box <em>Macam-Macam</em> Muat",""),("Simpan <em>Mainan</em> Juga",""),
          ("<em>16L</em> Capacity",""),("<em>Praktikal</em> Untuk Rumah",""),("<em>Jimat</em> Ruang",""),("Rumah <em>Terus</em> Kemas","")],
    cards=[],
    fx=[("whip","ui_blip",.45),("zap","zap",.4),("whip","swoosh",.45),("zap","zap",.4)],
    cta=("<em>Grab</em> Sekarang!","")),
 "h4_result": dict(theme="list", grade="vivid", pre=[(24.55,26.38)], pre_audio=(24.55,26.38),
    hook=[[0.05,1.83,("Tak Besar, Tak Kecil","Saiz Ngam!"),"TT"]],
    hfx=[[0,"zap"],[1.83,"whip"]], hsfx=[[0,"zap",0.4]],
    copy=[("10 Sebab","Kena Ada Box Ni"),("01","Sesuai Alat Tulis"),("02","Kemas &amp; Teratur"),("03","Banyak Petak"),
          ("04","Penutup Lutsinar"),("05","Macam-Macam Boleh Simpan"),("06","Mainan &amp; Aksesori"),("07","Muat 16 Liter"),
          ("08","Praktikal"),("09","Jimat Ruang"),("10","Rumah Terus Kemas")],
    cards=[("card_box.jpg",20.3,23.0,-3)],
    fx=[("whip","ui_notif",.45),("whip","swoosh",.45),("zoom","ui_confirm",.45),("zap","coin",.35)],
    cta=("Jom Grab","Masa Promo!")),
 "h5_montaj": dict(theme="kinetic", grade="punchy", pre=[(6.2,6.8025),(11.3,11.9025),(24.3,24.9025),(30.9,31.5025)], pre_audio=(26.71,29.12),
    hook=[[0.0,0.6,("Susun.",""),"TT"],[0.6,1.2,("Simpan.",""),"TT"],[1.2,1.81,("Nampak.",""),"TT"],[1.81,2.41,("Kemas!",""),"T"]],
    hfx=[[0,"zoom"],[0.6,"blink"],[1.2,"blink"],[1.81,"blink"],[2.41,"whip"]], hsfx=[[0.0,"riser_shimmer",0.3],[1.81,"sub_boom",0.4]],
    copy=[("Organize?",""),("Alat Tulis",""),("Kemas.",""),("Banyak Petak",""),("Nampak Isi",""),("Semua Muat",""),
          ("Mainan Pun",""),("16 Liter",""),("Praktikal",""),("Jimat Ruang",""),("Kemas Terus!","")],
    cards=[],
    fx=[("zoom","sub_boom",.45),("zap","zap",.4),("zoom","sub_boom",.45),("zap","riser_shimmer",.38)],
    cta=("Grab!","")),
}
GRADE = {"none":"none","warm":"saturate(1.08) sepia(.12) brightness(1.02)","cool":"brightness(1.04) contrast(1.08) saturate(.92) hue-rotate(-4deg)",
         "vivid":"saturate(1.25) contrast(1.05)","punchy":"contrast(1.16) saturate(1.12)"}

IR = "immediateRender:false"
def fx_js(t, kind):
    if kind=="zoom":  return [f'tl.fromTo("#cam",{{scale:1.3,filter:"blur(10px)"}},{{scale:1,filter:"blur(0px)",duration:.45,ease:"power3.out",{IR}}},{t:.2f});']
    if kind=="whip":  return [f'tl.fromTo("#cam",{{x:-150,filter:"blur(14px)",scale:1.32}},{{x:0,filter:"blur(0px)",scale:1,duration:.4,ease:"power3.out",{IR}}},{t:.2f});']
    if kind=="spin":  return [f'tl.fromTo("#cam",{{rotation:-14,scale:1.3,filter:"blur(8px)"}},{{rotation:0,scale:1,filter:"blur(0px)",duration:.55,ease:"power3.out",{IR}}},{t:.2f});']
    if kind=="flash": return [f'tl.fromTo("#flash",{{opacity:.9}},{{opacity:0,duration:.35,ease:"power2.out",{IR}}},{t:.2f});',
                              f'tl.fromTo("#cam",{{scale:1.1}},{{scale:1,duration:.5,ease:"power3.out",{IR}}},{t:.2f});']
    if kind=="blink": return [f'tl.fromTo("#flash",{{opacity:.45}},{{opacity:0,duration:.12,{IR}}},{t:.2f});',
                              f'tl.fromTo("#cam",{{scale:1.12}},{{scale:1,duration:.3,ease:"power3.out",{IR}}},{t:.2f});']
    if kind=="push":  return [f'tl.fromTo("#cam",{{scale:1}},{{scale:1.1,duration:3.4,ease:"sine.in",{IR}}},{t:.2f});']
    if kind=="punch": return [f'tl.fromTo("#cam",{{scale:1.06}},{{scale:1,duration:.3,ease:"power3.out",{IR}}},{t:.2f});']
    if kind=="zap":   return [f'tl.fromTo("#flash",{{opacity:.85}},{{opacity:0,duration:.12,{IR}}},{t:.2f});',
                              f'tl.fromTo("#flash",{{opacity:.6}},{{opacity:0,duration:.1,{IR}}},{t+0.14:.2f});',
                              f'tl.fromTo("#cam",{{x:-16,scale:1.06,filter:"contrast(1.4) saturate(1.6)"}},{{x:0,scale:1,filter:"contrast(1) saturate(1)",duration:.35,ease:"rough({{strength:2,points:8,taper:\\"out\\",randomize:false}})",{IR}}},{t:.2f});']
    raise ValueError(kind)

def block(theme, id_, s, e, a, b, pos, extra="", exit=True):
    """One text block in the variant's theme. Returns (html, js)."""
    d = f'data-start="{s:.2f}" data-duration="{e-s:.2f}"'
    js = []
    if theme=="clean":
        sub = f'<span class="sub">{b}</span>' if b else ''
        html = f'<div id="{id_}" class="clip word {pos} th-clean {extra}" {d}><span class="main">{a}</span>{sub}<i class="bar"></i></div>'
        js += [f'tl.fromTo("#{id_} .main",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.35,ease:"power2.out"}},{s:.2f});',
               f'tl.fromTo("#{id_} .bar",{{scaleX:0}},{{scaleX:1,duration:.4,ease:"power2.out"}},{s+0.1:.2f});']
        if b: js.append(f'tl.fromTo("#{id_} .sub",{{opacity:0,y:8}},{{opacity:1,y:0,duration:.35,ease:"power2.out"}},{s+0.15:.2f});')
    elif theme=="script":
        sub = f'<span class="cp">{b}</span>' if b else ''
        html = f'<div id="{id_}" class="clip word {pos} th-script {extra}" {d}><span class="sc">{a}</span>{sub}</div>'
        js += [f'tl.fromTo("#{id_} .sc",{{opacity:0,x:-24}},{{opacity:1,x:0,duration:.45,ease:"power2.out"}},{s:.2f});']
        if b: js.append(f'tl.fromTo("#{id_} .cp",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.35,ease:"power2.out"}},{s+0.18:.2f});')
    elif theme=="label":
        sub = f'<span class="ls">{b}</span>' if b else ''
        html = f'<div id="{id_}" class="clip word {pos} th-label {extra}" {d}><span class="lb">{a}</span>{sub}</div>'
        js += [f'tl.fromTo("#{id_} .lb",{{opacity:0,scale:.85}},{{opacity:1,scale:1,duration:.35,ease:"back.out(1.6)"}},{s:.2f});']
        if b: js.append(f'tl.fromTo("#{id_} .ls",{{opacity:0,y:8}},{{opacity:1,y:0,duration:.3,ease:"power2.out"}},{s+0.15:.2f});')
    elif theme=="list":
        isnum = a.isdigit()
        if isnum:
            html = f'<div id="{id_}" class="clip word {pos} th-list {extra}" {d}><span class="row"><span class="no">{a}</span><i class="ln"></i><span class="lt">{b}</span></span></div>'
            js += [f'tl.fromTo("#{id_} .no",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2.4)"}},{s:.2f});',
                   f'tl.fromTo("#{id_} .ln",{{scaleX:0}},{{scaleX:1,duration:.25,ease:"power2.out"}},{s+0.12:.2f});',
                   f'tl.fromTo("#{id_} .lt",{{opacity:0,clipPath:"inset(0 100% 0 0)"}},{{opacity:1,clipPath:"inset(0 0% 0 0)",duration:.45,ease:"power2.out"}},{s+0.2:.2f});']
        else:
            sub = f'<span class="ls2">{b}</span>' if b else ''
            html = f'<div id="{id_}" class="clip word {pos} th-list {extra}" {d}><span class="lh">{a}</span>{sub}</div>'
            js += [f'tl.fromTo("#{id_} .lh",{{opacity:0,y:12}},{{opacity:1,y:0,duration:.35,ease:"power2.out"}},{s:.2f});']
            if b: js.append(f'tl.fromTo("#{id_} .ls2",{{opacity:0,y:8}},{{opacity:1,y:0,duration:.3,ease:"power2.out"}},{s+0.15:.2f});')
    elif theme=="kinetic":
        html = f'<div id="{id_}" class="clip word {pos} th-kin {extra}" {d}><span class="kw">{a}</span></div>'
        js += [f'tl.fromTo("#{id_} .kw",{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:.25,ease:"power3.out"}},{s:.2f});']
    if exit: js.append(f'tl.to("#{id_} > *",{{opacity:0,duration:.2,ease:"power1.in"}},{e-0.2:.2f});')
    return html, js

def build(vid, cfg):
    out = os.path.join(HERE, vid); os.makedirs(os.path.join(out,"assets"), exist_ok=True)
    for f in ["Fredoka.woff2","gsap.min.js","EasePack.min.js","card_comp.jpg","card_box.jpg","card_lid.jpg"]:
        shutil.copy(os.path.join(BASE,"assets",f), os.path.join(out,"assets",f))
    for f in ["yellowtail-latin-400-normal.woff2","montserrat-latin-800-normal.woff2"]:
        shutil.copy(os.path.join(BASE,"covers",f), os.path.join(out,"assets",f))
    shutil.copytree(os.path.join(BASE,"sfx"), os.path.join(out,"sfx"), dirs_exist_ok=True)
    th = cfg["theme"]; P = THEMES[th]
    OFF = round(sum(b-a for a,b in cfg["pre"]), 2)
    sh = lambda t: round(t - TRIM + OFF, 2)
    DUR = round(OFF + BODY_LEN, 2)
    ov, js, au = [], [], []

    for i,(s,e,(a,b),pos) in enumerate(cfg.get("hook",[])):
        h,j = block(th, f"h{i}", s, e, a, b, pos, "hook", exit=len(cfg["hook"])==1); ov.append(h); js += j
    if "words" in cfg:
        w = cfg["words"]
        spans = "".join(f'<span class="wd" id="wd{k}">{x}</span> ' for k,(_,x) in enumerate(w["w"]))
        ov.append(f'<div id="hw" class="clip word T th-label hook" data-start="{w["t0"]}" data-duration="{w["t1"]-w["t0"]:.2f}"><span class="lb" style="opacity:1">{spans}</span><span class="ls">{w["sub"][1]}</span></div>')
        for k,(t,_) in enumerate(w["w"]):
            js.append(f'tl.fromTo("#wd{k}",{{opacity:0,y:12}},{{opacity:1,y:0,duration:.25,ease:"power2.out"}},{t});')
        js.append(f'tl.fromTo("#hw .ls",{{opacity:0,y:8}},{{opacity:1,y:0,duration:.35,ease:"power2.out"}},{w["sub"][0]});')
        js.append(f'tl.to("#hw > *",{{opacity:0,duration:.15}},{w["t1"]-0.15:.2f});')

    for i,((s,e,shot),c) in enumerate(zip(WIN, cfg["copy"])):
        if c is None: continue
        if i==0 and cfg["pre"]: s += 0.1
        if i==1 and cfg.get("shift1"): s = cfg["shift1"] + TRIM - OFF
        h,j = block(th, f"w{i}", sh(s), sh(e), c[0], c[1], P[shot]); ov.append(h); js += j
        if th=="kinetic": js += fx_js(sh(s), "punch")

    for k,(src,s,e,rot) in enumerate(cfg["cards"]):
        ov.append(f'<div id="cd{k}" class="clip card" style="top:560px;left:70px;width:230px;transform:rotate({rot}deg)" data-start="{sh(s)}" data-duration="{e-s:.2f}"><img src="assets/{src}"></div>')
        js += [f'tl.fromTo("#cd{k}",{{opacity:0,scale:.92}},{{opacity:1,scale:1,duration:.4,ease:"power2.out"}},{sh(s)});',
               f'tl.to("#cd{k}",{{opacity:0,duration:.2}},{sh(e)-0.2:.2f});']

    a,b = cfg["cta"]; s = sh(CTA_AT)
    h,j = block(th, "cta", s+0.1, DUR, a, b, "T", "cta", exit=False); ov.append(h); js += j

    for t,kind in cfg["hfx"]: js += fx_js(t, kind)
    for k,(t,sfx,vol) in enumerate(cfg["hsfx"]):
        au.append(f'<audio id="hs{k}" src="sfx/{sfx}.wav" data-start="{max(0,t-0.05):.2f}" data-duration="1.1" data-volume="{vol}"></audio>')
    for k,(t,(kind,sfx,vol)) in enumerate(zip(CUTS, cfg["fx"])):
        js += fx_js(sh(t), kind)
        au.append(f'<audio id="fx{k}" src="sfx/{sfx}.wav" data-start="{max(0,sh(t)-0.12):.2f}" data-duration="1.1" data-volume="{vol}"></audio>')

    html = TEMPLATE.format(DUR=DUR, GRADE=GRADE[cfg["grade"]], OV="\n".join("  "+x for x in ov),
                           AU="\n".join("  "+x for x in au), JS="\n".join(js))
    open(os.path.join(out,"index.html"),"w").write(html)
    open(os.path.join(out,".gitignore"),"w").write("assets/footage.mp4\n.hyperframes/\n")

    fp = os.path.join(out,"assets","footage.mp4")
    if RAW and not os.path.exists(fp):
        parts=[]; fc=[]
        for k,(x,y) in enumerate(cfg["pre"]):
            fc.append(f"[0:v]trim={x}:{y},setpts=PTS-STARTPTS[p{k}]"); parts.append(f"[p{k}]")
        fc.append(f"[0:v]trim=start={TRIM},setpts=PTS-STARTPTS[m]"); parts.append("[m]")
        fc.append(f"{''.join(parts)}concat=n={len(parts)}:v=1:a=0[v]")
        pa, pb = cfg["pre_audio"]; d = pb - pa
        fc.append(f"[0:a]atrim={pa}:{pb},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={d-0.04:.3f}:d=0.04[ha]")
        fc.append(f"[0:a]atrim=start={TRIM},asetpts=PTS-STARTPTS,afade=t=in:d=0.02[ma]")
        fc.append("[ha][ma]concat=n=2:v=0:a=1[a]")
        subprocess.run(["ffmpeg","-v","error","-y","-i",RAW,"-filter_complex",";".join(fc),"-map","[v]","-map","[a]",
            "-c:v","libx264","-crf","18","-preset","fast","-pix_fmt","yuv420p","-r","30","-c:a","aac","-b:a","192k","-movflags","+faststart",fp],check=True)
    print(vid, th, "OFF", OFF, "DUR", DUR)

TEMPLATE = '''<!doctype html>
<html><head><meta charset="utf-8">
<style>
@font-face{{font-family:"Fredoka";src:url("assets/Fredoka.woff2") format("woff2");font-weight:300 700;}}
@font-face{{font-family:"YT";src:url("assets/yellowtail-latin-400-normal.woff2") format("woff2");}}
@font-face{{font-family:"MS";src:url("assets/montserrat-latin-800-normal.woff2") format("woff2");font-weight:800;}}
html,body{{margin:0;background:#000;}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000;}}
#cam{{position:absolute;inset:0;transform-origin:50% 45%;}}
#cam video{{width:100%;height:100%;object-fit:cover;display:block;filter:{GRADE};}}
#flash{{position:absolute;inset:0;background:#fff;opacity:0;z-index:8;pointer-events:none;}}
.word{{position:absolute;z-index:5;display:flex;flex-direction:column;align-items:center;gap:8px;color:#fff;
  text-shadow:0 2px 14px rgba(0,0,0,.6),0 1px 3px rgba(0,0,0,.55);}}
.word > *{{opacity:0;}}
.word.T{{top:200px;left:0;right:0;}}
.word.TT{{top:120px;left:0;right:0;}}
.word.TR{{top:140px;right:70px;align-items:flex-end;text-align:right;}}
.word.TL{{top:190px;left:70px;align-items:flex-start;text-align:left;}}
/* clean */
.th-clean .main,.th-clean .sub{{font-family:"Fredoka",sans-serif;text-transform:uppercase;letter-spacing:.04em;}}
.th-clean .main{{font-size:36px;font-weight:600;}} .th-clean .sub{{font-size:25px;font-weight:500;letter-spacing:.06em;}}
.th-clean .bar{{display:block;width:48px;height:3px;border-radius:2px;background:#fff;box-shadow:0 1px 6px rgba(0,0,0,.55);transform:scaleX(0);opacity:1;}}
.th-clean.hook .main{{font-size:46px;font-weight:700;}} .th-clean.hook .sub{{font-size:28px;}}
.th-clean.cta .main{{font-size:44px;font-weight:700;}}
/* script */
.th-script{{gap:0;}}
.th-script .sc{{font-family:"YT";font-size:64px;line-height:1;}}
.th-script .cp{{font-family:"MS";font-weight:800;font-size:28px;text-transform:uppercase;letter-spacing:.02em;margin-top:-4px;}}
.th-script.hook .sc{{font-size:84px;}} .th-script.hook .cp{{font-size:36px;}}
.th-script.cta .sc{{font-size:96px;}} .th-script.cta .cp{{font-size:42px;}}
/* label */
.th-label .lb{{font-family:"MS";font-weight:800;font-size:34px;text-transform:uppercase;letter-spacing:.01em;}}
.th-label .ls{{font-family:"Fredoka";font-weight:500;font-size:24px;text-transform:uppercase;letter-spacing:.08em;}}
.th-label em{{font-style:normal;color:#ffd23f;}}
.th-label.hook .lb{{font-size:44px;}} .th-label.hook .ls{{font-size:28px;}}
.th-label .wd{{display:inline-block;opacity:0;}}
.th-label.cta .lb{{font-size:50px;}}
/* list */
.th-list .row{{display:flex;align-items:center;gap:14px;opacity:1;}}
.th-list .row > *{{opacity:0;}}
.th-list .no{{font-family:"MS";font-weight:800;font-size:44px;color:#ffd23f;}}
.th-list .ln{{display:block;width:34px;height:3px;background:#fff;transform-origin:0 50%;opacity:1;}}
.th-list.TR .ln{{transform-origin:100% 50%;}}
.th-list .lt{{font-family:"Fredoka";font-weight:600;font-size:34px;text-transform:uppercase;letter-spacing:.03em;}}
.th-list .lh{{font-family:"MS";font-weight:800;font-size:42px;text-transform:uppercase;}}
.th-list .ls2{{font-family:"Fredoka";font-weight:500;font-size:26px;text-transform:uppercase;letter-spacing:.06em;}}
.th-list.hook .lh{{font-size:50px;}} .th-list.cta .lh{{font-size:52px;}} .th-list.cta .ls2{{font-size:34px;color:#ffd23f;}}
/* kinetic */
.th-kin .kw{{font-family:"MS";font-weight:800;font-size:58px;text-transform:uppercase;letter-spacing:-.01em;}}
.th-kin.hook .kw{{font-size:72px;}} .th-kin.cta .kw{{font-size:110px;}}
.cta{{top:240px;}}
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

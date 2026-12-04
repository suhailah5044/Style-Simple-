# python3 build.py <footage_asal.mp4>  -> folder per versi (assets/footage.mp4 + index.html)
import sys, os, shutil, subprocess, json
from variants import SEG, VARIANTS

SRC = sys.argv[1]
FPS = 30
V_BELL, V_CHIME, V_WHOOSH = 0.09, 0.07, 0.05   # SFX ringan (dulu 0.18/0.16/0.12)
HOOK_END = 3.2  # hook 2 baris 0-3.2s
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "..", "style-edit-brooch", "assets", "LexendMega.woff2")


def cut(order, out):
    """Potong & sambung segmen ikut frame (video+audio selari), fade audio 30ms di setiap sambungan."""
    fc, labels, bounds, t = [], "", [], 0.0
    for i, k in enumerate(order):
        s, e, _ = SEG[k]
        sf, ef = round(s * FPS), round(e * FPS)
        d = (ef - sf) / FPS
        fc.append(f"[0:v]trim=start_frame={sf}:end_frame={ef},setpts=PTS-STARTPTS[v{i}]")
        fc.append(f"[0:a]atrim=start={sf/FPS}:end={ef/FPS},asetpts=PTS-STARTPTS,"
                  f"afade=t=in:d=0.03,afade=t=out:st={d-0.04:.3f}:d=0.04[a{i}]")
        labels += f"[v{i}][a{i}]"
        bounds.append((k, round(t, 3), round(t + d, 3)))
        t += d
    fc.append(f"{labels}concat=n={len(order)}:v=1:a=1[v][a]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", SRC, "-filter_complex", ";".join(fc),
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "15", "-preset", "fast",
                    "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", out], check=True)
    return bounds, round(t, 3)


def words(bounds):
    """Masa kata kunci: tak bertindih, minimum 2.4s, mula selepas hook."""
    ev, prev = [], HOOK_END
    for i, (k, s, e) in enumerate(bounds):
        txt = SEG[k][2]
        if i == 0 or not txt:   # segmen pertama: hook sudah tutup, elak ulang
            continue
        a = max(s + 0.25, prev + 0.2)
        b = max(e - 0.25, a + 2.4)
        ev.append((round(a, 2), round(b, 2), txt, k))
        prev = b
    return ev


def html(bounds, dur, ev, HOOK):
    ov, au, js = [], [], []
    for i, (a, b, t, k) in enumerate(ev):
        side = "R" if i % 2 == 0 else "L"   # berselang kanan/kiri, muka di tengah
        ov.append(f'<div id="w{i}" class="clip word {side}" data-start="{a}" data-duration="{round(b-a,2)}">'
                  f'<span class="tx">{t}</span><i class="bar"></i></div>')
        if i % 2 == 0:   # chime berselang sahaja, lebih ringan
            au.append(f'<audio id="a{i}" src="sfx/soft_chime.wav" data-start="{max(0,a-0.05):.2f}" data-duration="1.9" data-volume="{V_CHIME}"></audio>')
        js.append(f'tl.fromTo("#w{i} .tx",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.7,ease:"power2.out"}},{a});')
        js.append(f'tl.fromTo("#w{i} .bar",{{scaleX:0}},{{scaleX:1,duration:0.8,ease:"power2.out"}},{a+0.15:.2f});')
        js.append(f'tl.to("#w{i} .tx,#w{i} .bar",{{opacity:0,y:-6,duration:0.45,ease:"power1.in"}},{b-0.45:.2f});')
    # zoom perlahan: setiap segmen hanyut 1.00<->1.05, berselang arah
    for i, (k, s, e) in enumerate(bounds):
        z0, z1 = (1.0, 1.05) if i % 2 == 0 else (1.05, 1.0)
        js.append(f'tl.fromTo("#cam",{{scale:{z0}}},{{scale:{z1},duration:{round(e-s,3)},ease:"sine.inOut",immediateRender:false}},{s});')
        if i > 0 and not SEG[k][2]:
            au.append(f'<audio id="c{i}" src="sfx/soft_whoosh.wav" data-start="{max(0,s-0.3):.2f}" data-duration="0.8" data-volume="{V_WHOOSH}"></audio>')
    ovs = "\n  ".join(ov); aus = "\n  ".join(au); jss = "\n".join(js)
    return f'''<!doctype html>
<html><head><meta charset="utf-8">
<style>
@font-face{{font-family:"Lexend Mega";src:url("assets/LexendMega.woff2") format("woff2");font-weight:100 900;}}
html,body{{margin:0;background:#000;}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000;}}
#cam{{position:absolute;inset:0;transform-origin:50% 45%;}}
#cam video{{width:100%;height:100%;object-fit:cover;display:block;}}
.word{{position:absolute;top:240px;width:420px;z-index:5;}}
.word.L{{left:170px;text-align:left;}}
.word.R{{right:170px;text-align:right;}}
.word .tx{{display:inline-block;font-family:"Lexend Mega",sans-serif;font-weight:600;font-size:30px;line-height:1.3;letter-spacing:-0.03em;color:#fff;
  text-shadow:0 2px 6px rgba(0,0,0,.45),0 0 2px rgba(0,0,0,.3);opacity:0;}}
.word .bar{{display:block;height:3px;width:56px;background:#fff;border-radius:2px;margin-top:10px;box-shadow:0 1px 4px rgba(0,0,0,.35);transform:scaleX(0);}}
.word.L .bar{{transform-origin:0 50%;}} .word.R .bar{{margin-left:auto;transform-origin:100% 50%;}}
#title{{position:absolute;top:230px;left:0;right:0;text-align:center;z-index:6;color:#fff;font-family:"Lexend Mega",sans-serif;font-weight:600;font-size:34px;line-height:1.35;letter-spacing:-0.03em;
  text-shadow:0 2px 6px rgba(0,0,0,.45),0 0 2px rgba(0,0,0,.3);}}
#title span{{display:inline-block;opacity:0;}}
</style></head>
<body>
<div id="root" data-composition-id="root" data-width="1080" data-height="1920" data-start="0" data-duration="{dur}" data-fps="30">
  <div id="cam"><video id="footage" src="assets/footage.mp4" data-start="0" data-duration="{dur}" data-has-audio="true" data-volume="1"></video></div>
  <div id="title" class="clip" data-start="0" data-duration="{HOOK_END}"><span id="t1">{HOOK[0]}</span><br><span id="t2">{HOOK[1]}</span></div>
  {ovs}
  <audio id="a_bell" src="sfx/soft_bell.wav" data-start="0.1" data-duration="2.2" data-volume="{V_BELL}"></audio>
  {aus}
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script>
const tl=gsap.timeline({{paused:true}});
tl.set("#cam",{{scale:1}},0);
tl.fromTo("#t1",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.7,ease:"power2.out"}},0.1);
tl.fromTo("#t2",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.7,ease:"power2.out"}},0.45);
tl.to("#title span",{{opacity:0,y:-6,duration:.45,ease:"power1.in"}},{HOOK_END-0.45});
{jss}
tl.set({{}},{{}},{dur});
window.__timelines=window.__timelines||{{}};window.__timelines["root"]=tl;
</script>
</body></html>'''


for name, (order, hook) in VARIANTS.items():
    d = os.path.join(HERE, name)
    os.makedirs(os.path.join(d, "assets"), exist_ok=True)
    shutil.copy(FONT, os.path.join(d, "assets"))
    shutil.copytree(os.path.join(HERE, "sfx"), os.path.join(d, "sfx"), dirs_exist_ok=True)
    bounds, dur = cut(order, os.path.join(d, "assets", "footage.mp4"))
    ev = words(bounds)
    open(os.path.join(d, "index.html"), "w").write(html(bounds, dur, ev, hook))
    json.dump({"bounds": bounds, "words": ev, "duration": dur}, open(os.path.join(d, "timeline.json"), "w"), indent=1)
    print(name, dur, [(a, t) for a, b, t, k in ev])

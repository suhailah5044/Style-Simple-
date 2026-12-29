# python3 build.py <footage_asal.mp4> [nama_video ...]
#   -> folder per video: assets/footage.mp4 (dipotong + crossfade) + index.html + timeline.json
import sys, os, re, shutil, subprocess, json
import numpy as np, cv2
from variants import SEG, KICK, CMP, HOOKS, FONTS, VIDEOS, order, ENHANCED, POPS, POP_AT, cutaways

SRC = sys.argv[1]
ONLY = sys.argv[2:]
FPS = 30
XF = 0.18                 # crossfade video+audio di setiap sambungan (saat)
HOOK_END = 5.0            # hook 0-5s
MIN_TXT = 1.9
V_BELL, V_CHIME, V_WHOOSH = 0.09, 0.07, 0.05
W, H = 1080, 1920
HERE = os.path.dirname(os.path.abspath(__file__))
FONTDIR = os.path.join(HERE, "fonts")
LEXEND = os.path.join(HERE, "..", "style-edit-brooch", "assets", "LexendMega.woff2")
SFX = os.path.join(HERE, "sfx")
V_POP = 0.10
FACE = [cv2.CascadeClassifier(cv2.data.haarcascades + n) for n in
        ("haarcascade_frontalface_default.xml", "haarcascade_profileface.xml")]


# ---------- potong + sambung smooth ----------
def cut(seq, out, cuts=()):
    fc, bounds, durs = [], [], []
    for i, k in enumerate(seq):
        s, e = SEG[k][:2]
        sf, ef = round(s * FPS), round(e * FPS)
        d = (ef - sf) / FPS
        durs.append(d)
        fc.append(f"[0:v]trim=start_frame={sf}:end_frame={ef},setpts=PTS-STARTPTS,"
                  f"scale={W}:{H}:flags=lanczos,setsar=1,fps={FPS},format=yuv420p[v{i}]")
        fc.append(f"[0:a]atrim=start={sf/FPS}:end={ef/FPS},asetpts=PTS-STARTPTS,aresample=48000[a{i}]")
    t, vl, al = 0.0, "v0", "a0"
    bounds.append((seq[0], 0.0, round(durs[0], 3)))
    total = durs[0]
    for i in range(1, len(seq)):
        off = total - XF
        fc.append(f"[{vl}][v{i}]xfade=transition=fade:duration={XF}:offset={off:.3f}[vx{i}]")
        fc.append(f"[{al}][a{i}]acrossfade=d={XF}:c1=qsin:c2=qsin[ax{i}]")
        vl, al = f"vx{i}", f"ax{i}"
        bounds.append((seq[i], round(off, 3), round(off + durs[i], 3)))
        total = off + durs[i]
    for j, (nm, cs, cd, ct) in enumerate(cuts):   # cutaway: visual sahaja, suara intro jalan terus
        fc.append(f"[0:v]trim=start={cs}:duration={cd},setpts=PTS-STARTPTS,scale={W}:{H}:flags=lanczos,setsar=1,"
                  f"fps={FPS},format=yuva420p,fade=t=in:st=0:d=0.12:alpha=1,fade=t=out:st={cd-0.12:.2f}:d=0.12:alpha=1,"
                  f"setpts=PTS+{ct}/TB[cw{j}]")
        fc.append(f"[{vl}][cw{j}]overlay=eof_action=pass:enable='between(t,{ct},{ct+cd:.2f})'[vo{j}]")
        vl = f"vo{j}"
    key = " ".join(seq) + " | " + " ".join(f"{c[0]}@{c[3]}" for c in cuts)
    if os.path.exists(out) and os.path.exists(out + ".order") and open(out + ".order").read() == key:
        return bounds, round(total, 3)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", SRC, "-filter_complex", ";".join(fc),
                    "-map", f"[{vl}]", "-map", f"[{al}]", "-c:v", "libx264", "-crf", "15", "-preset", "fast",
                    "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", out], check=True)
    open(out + ".order", "w").write(key)
    return bounds, round(total, 3)


# ---------- cari ruang kosong ----------
class Space:
    """Skor setiap kotak calon ikut: muka (elak), kesibukan tepi (edge), pergerakan. Rendah = kosong."""
    S = 0.25  # skala analisis

    def __init__(self, video):
        cap = cv2.VideoCapture(video)
        self.frames, self.t = [], []
        i = 0
        while True:
            ok, f = cap.read()
            if not ok:
                break
            if i % 6 == 0:  # 5 fps
                g = cv2.cvtColor(cv2.resize(f, None, fx=self.S, fy=self.S), cv2.COLOR_BGR2GRAY)
                self.frames.append(g); self.t.append(i / FPS)
            i += 1
        self.t = np.array(self.t)
        self.edges = [cv2.Canny(g, 60, 140) / 255.0 for g in self.frames]
        self.faces = []
        for g in self.frames:
            m = np.zeros_like(g, dtype=np.float32)
            for c in FACE:
                for (x, y, w, h) in c.detectMultiScale(g, 1.15, 5, minSize=(30, 30)):
                    # muka + tudung atas + dagu: besarkan kotak
                    x0, y0 = max(0, int(x - .35 * w)), max(0, int(y - .6 * h))
                    m[y0:int(y + 1.45 * h), x0:int(x + 1.35 * w)] = 1
            self.faces.append(m)

    def score(self, box, a, b):
        x, y, w, h = [int(v * self.S) for v in box]
        idx = np.where((self.t >= a) & (self.t <= b))[0]
        if len(idx) == 0:
            idx = [int(np.argmin(abs(self.t - a)))]
        e = np.mean([self.edges[i][y:y+h, x:x+w].mean() for i in idx])
        f = np.mean([self.faces[i][y:y+h, x:x+w].mean() for i in idx])
        mv = np.mean([abs(self.frames[i].astype(float) - self.frames[i-1])[y:y+h, x:x+w].mean() / 255
                      for i in idx if i > 0] or [0])
        return e * 4 + f * 6 + mv * 8


# kata kunci macam edit sebelum ni: atas (top 250), kiri/kanan 150px dari tepi, berselang.
KW_W, KW_H = 430, 190
def kw_boxes(h=KW_H):
    return [("L", (150, 250, KW_W, h)), ("R", (W - 150 - KW_W, 250, KW_W, h))]

def hook_boxes(h):
    return [("C", (90, y, 900, h)) for y in (240, 330, 1080, 1220) if y + h < 1500]

def pick(space, cands, a, b, prev=None):
    best = None
    for name, box in cands:
        s = space.score(box, a, b) + box[1] / H * 0.08       # sikit keutamaan ke atas
        if prev and prev[0] == name:
            s += 0.6           # berselang kiri/kanan macam edit sebelum ni; hanya kekal sebelah sama kalau ada muka
        if best is None or s < best[0]:
            best = (s, name, box)
    return best[1], best[2]


# ---------- masa teks ----------
def events(bounds, dur):
    ev, prev = [], HOOK_END
    for i, (k, s, e) in enumerate(bounds):
        items = SEG[k][2]
        if not items:
            continue
        wts = [2.0 if t == "__CMP__" else 1.0 for t, _ in items]
        a0 = HOOK_END + 0.15 if i == 0 else max(s + 0.25, prev + 0.2)
        a0 = max(a0, prev + 0.2)
        b0 = min(max(e - 0.25, a0 + MIN_TXT * sum(wts)), dur - 0.15)
        unit = (b0 - a0) / sum(wts)
        c = a0
        for (t, g), wt in zip(items, wts):
            ev.append([round(c, 2), round(c + unit * wt - 0.12, 2), t, g, k])
            c += unit * wt
        prev = b0
    return ev


# ---------- HTML ----------
def nobreak(txt):
    """Perkataan bersambung (hari-hari, mahal-mahal) tak dipecah ke baris lain."""
    return re.sub(r"(\S+-\S+)", r'<span style="white-space:nowrap">\1</span>', txt)

from fontTools.ttLib import TTFont
def fit_hook(fontfile, lines, base, maxw=960, ls=-0.01):
    f = TTFont(fontfile); cmap = f.getBestCmap(); hm = f["hmtx"]; upm = f["head"].unitsPerEm
    def width(t, size):
        return sum(hm[cmap.get(ord(c), cmap.get(32))][0] for c in t) * size / upm + ls * size * len(t)
    size = base
    while size > 16 and max(width(l, size) for l in lines) > maxw:
        size -= 0.5
    return size

def balance_hook(fontfile, text, base, maxw=960, ls=-0.01):
    """Sama ratakan: bahagi perkataan ke N baris supaya panjang setiap baris hampir sama (min. baris terpanjang).
    Pilih N paling kecil yang muat pada saiz asas; kalau tak muat 4 baris, kecilkan saiz."""
    f = TTFont(fontfile); cmap = f.getBestCmap(); hm = f["hmtx"]; upm = f["head"].unitsPerEm
    def width(t, size):
        return sum(hm[cmap.get(ord(c), cmap.get(32))][0] for c in t) * size / upm + ls * size * len(t)
    words = text.split()
    def best_split(n):
        from functools import lru_cache
        @lru_cache(None)
        def go(i, k):   # (max lebar, senarai baris) untuk words[i:] dalam k baris
            if k == 1:
                l = " ".join(words[i:]); return (width(l, 1), (l,))
            best = None
            for j in range(i + 1, len(words) - k + 2):
                l = " ".join(words[i:j]); w = width(l, 1)
                sub = go(j, k - 1); m = max(w, sub[0])
                if best is None or m < best[0]:
                    best = (m, (l,) + sub[1])
            return best
        return go(0, n)
    for n in (2, 3, 4):
        m, lines = best_split(n)
        if m * base <= maxw:
            return base, list(lines)
    size = base
    while size > 16 and m * size > maxw:
        size -= 0.5
    return size, list(lines)

def sentences(txt):
    return [nobreak(s) for s in re.split(r"(?<=[.!?])\s+", txt.strip()) if s]

def html(bounds, dur, ev, hook_lines, hook_box, font, hk, pops=(), cuts=()):
    fam, ffile, fw, k = font
    kw, kick, row = round(28 * k), round(17 * k), round(21 * k)
    SH = "0 2px 8px rgba(0,0,0,.6),0 0 3px rgba(0,0,0,.5)"
    ov, au, js = [], [], []
    for i, (a, b, t, g, seg, side, box) in enumerate(ev):
        x, y, w, h = box
        al = {"L": "left", "R": "right", "C": "center"}[side]
        pos = f'left:{x}px;top:{y}px;width:{w}px;text-align:{al};'
        if t == "__CMP__":
            body = (f'<span class="tx">{CMP[0]}</span><i class="bar {side}"></i>'
                    f'<span class="row r1">{CMP[1]}</span><span class="row r2">{CMP[2]}</span>')
            js += [f'tl.fromTo("#w{i} .r1",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.6,ease:"power2.out"}},{a+0.45:.2f});',
                   f'tl.fromTo("#w{i} .r2",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.6,ease:"power2.out"}},{a+0.8:.2f});',
                   f'tl.to("#w{i} .row",{{opacity:0,y:-6,duration:0.45,ease:"power1.in"}},{b-0.45:.2f});']
        else:
            kk = f'<span class="kick">{KICK[g]}</span>' if g else ""
            body = f'{kk}<span class="tx">{nobreak(t)}</span><i class="bar {side}"></i>'
            if g:
                js += [f'tl.fromTo("#w{i} .kick",{{opacity:0,y:10}},{{opacity:.92,y:0,duration:0.6,ease:"power2.out"}},{a:.2f});',
                       f'tl.to("#w{i} .kick",{{opacity:0,y:-6,duration:0.45,ease:"power1.in"}},{b-0.45:.2f});']
        ov.append(f'<div id="w{i}" class="clip word" style="{pos}" data-start="{a}" data-duration="{round(b-a,2)}">{body}</div>')
        js += [f'tl.fromTo("#w{i} .tx",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.7,ease:"power2.out"}},{a+0.1:.2f});',
               f'tl.fromTo("#w{i} .bar",{{scaleX:0}},{{scaleX:1,duration:0.8,ease:"power2.out"}},{a+0.25:.2f});',
               f'tl.to("#w{i} .tx,#w{i} .bar",{{opacity:0,y:-6,duration:0.45,ease:"power1.in"}},{b-0.45:.2f});']
        if i % 2 == 0:
            au.append(f'<audio id="a{i}" src="sfx/soft_chime.wav" data-start="{max(0,a-0.05):.2f}" data-duration="1.9" data-volume="{V_CHIME}"></audio>')
    for i, (seg, s, e) in enumerate(bounds):
        z0, z1 = (1.0, 1.05) if i % 2 == 0 else (1.05, 1.0)
        zd = (e - s) if i == len(bounds) - 1 else (e - s - XF)   # tak bertindih dengan crossfade
        js.append(f'tl.fromTo("#cam",{{scale:{z0}}},{{scale:{z1},duration:{round(zd,3)},ease:"sine.inOut",immediateRender:false}},{s});')
        if i > 0 and not SEG[seg][2]:
            au.append(f'<audio id="c{i}" src="sfx/soft_whoosh.wav" data-start="{max(0,s-0.2):.2f}" data-duration="0.8" data-volume="{V_WHOOSH}"></audio>')
    for j, (pa, pb, img, (px, py, ps)) in enumerate(pops):
        ov.append(f'<div id="p{j}" class="clip pop" style="left:{px}px;top:{py}px;width:{ps}px;height:{ps}px;" '
                  f'data-start="{pa}" data-duration="{round(pb-pa,2)}"><img src="assets/{img}.png"></div>')
        js += [f'tl.fromTo("#p{j}",{{opacity:0,scale:.6,rotation:-4}},{{opacity:1,scale:1,rotation:0,duration:.5,ease:"back.out(1.8)"}},{pa:.2f});',
               f'tl.to("#p{j}",{{scale:1.04,duration:{pb-pa-0.9:.2f},ease:"sine.inOut"}},{pa+0.5:.2f});',
               f'tl.to("#p{j}",{{opacity:0,scale:.85,duration:.35,ease:"power1.in"}},{pb-0.35:.2f});']
        au.append(f'<audio id="ap{j}" src="sfx/soft_pop.wav" data-start="{pa:.2f}" data-duration="0.4" data-volume="{V_POP}"></audio>')
    for j, (nm, cs, cd, ct) in enumerate(cuts):
        au.append(f'<audio id="ac{j}" src="sfx/soft_whoosh.wav" data-start="{max(0,ct-0.15):.2f}" data-duration="0.8" data-volume="{V_WHOOSH}"></audio>')
    hx, hy, hw, hh = hook_box
    hl = "".join(f'<span class="hl" id="h{j}">{s}</span>' for j, s in enumerate(hook_lines))
    for j in range(len(hook_lines)):
        js.insert(j, f'tl.fromTo("#h{j}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.7,ease:"power2.out"}},{0.12 + j*0.55:.2f});')
    js.insert(len(hook_lines), f'tl.to("#title .hl",{{opacity:0,y:-6,duration:.45,ease:"power1.in",stagger:.06}},{HOOK_END-0.6});')
    ovs, aus, jss = "\n  ".join(ov), "\n  ".join(au), "\n".join(js)
    return f'''<!doctype html>
<html><head><meta charset="utf-8">
<style>
@font-face{{font-family:"{fam}";src:url("assets/{ffile}") format("woff2");font-weight:{fw};}}
html,body{{margin:0;background:#000;}}
#root{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:#000;}}
#cam{{position:absolute;inset:0;transform-origin:50% 45%;}}
#cam video{{width:100%;height:100%;object-fit:cover;display:block;}}
.word{{position:absolute;z-index:5;color:#fff;font-family:"{fam}",sans-serif;font-weight:{fw};text-shadow:{SH};}}
.word .kick{{display:block;font-size:{kick}px;letter-spacing:.02em;margin-bottom:8px;opacity:0;font-weight:{min(fw,600)};}}
.word .tx{{display:inline-block;font-size:{kw}px;line-height:1.3;letter-spacing:-0.01em;opacity:0;}}
.word .bar{{display:block;height:3px;width:52px;background:#fff;border-radius:2px;margin-top:9px;box-shadow:0 1px 4px rgba(0,0,0,.5);transform:scaleX(0);transform-origin:0 50%;}}
.word .bar.R{{margin-left:auto;transform-origin:100% 50%;}} .word .bar.C{{margin:9px auto 0;transform-origin:50% 50%;}}
.word .row{{display:block;font-size:{row}px;line-height:1.35;margin-top:10px;opacity:0;}}
.pop{{position:absolute;z-index:4;border-radius:30px;overflow:hidden;border:6px solid #fff;box-shadow:0 10px 30px rgba(0,0,0,.35);opacity:0;}}
.pop img{{width:100%;height:100%;object-fit:cover;display:block;}}
#title{{position:absolute;left:{hx}px;top:{hy}px;width:{hw}px;text-align:center;z-index:6;color:#fff;font-family:"{fam}",sans-serif;font-weight:{fw};
  font-size:{hk}px;line-height:1.15;letter-spacing:-0.01em;text-shadow:{SH};}}
#title .hl{{display:block;opacity:0;margin-bottom:2px;white-space:nowrap;}}
</style></head>
<body>
<div id="root" data-composition-id="root" data-width="{W}" data-height="{H}" data-start="0" data-duration="{dur}" data-fps="30">
  <div id="cam"><video id="footage" src="assets/footage.mp4" data-start="0" data-duration="{dur}" data-has-audio="true" data-volume="1"></video></div>
  <div id="title" class="clip" data-start="0" data-duration="{HOOK_END}">{hl}</div>
  {ovs}
  <audio id="a_bell" src="sfx/soft_bell.wav" data-start="0.1" data-duration="2.2" data-volume="{V_BELL}"></audio>
  {aus}
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script>
const tl=gsap.timeline({{paused:true}});
tl.set("#cam",{{scale:1}},0);
{jss}
tl.set({{}},{{}},{dur});
window.__timelines=window.__timelines||{{}};window.__timelines["root"]=tl;
</script>
</body></html>'''


for name, (first, hook_no, fkey, seed) in VIDEOS.items():
    if ONLY and name not in ONLY:
        continue
    font = FONTS[fkey]
    d = os.path.join(HERE, name)
    os.makedirs(os.path.join(d, "assets"), exist_ok=True)
    shutil.copy(LEXEND if fkey == "lexend" else os.path.join(FONTDIR, font[1]), os.path.join(d, "assets", font[1]))
    shutil.copytree(SFX, os.path.join(d, "sfx"), dirs_exist_ok=True)
    seq = order(first, seed)
    foot = os.path.join(d, "assets", "footage.mp4")
    cuts = cutaways(first, seed) if name in ENHANCED else []
    bounds, dur = cut(seq, foot, cuts)
    sp = Space(foot)
    ffile = LEXEND if fkey == "lexend" else os.path.join(FONTDIR, font[1])
    hk, raw = balance_hook(ffile, HOOKS[hook_no], round(30 * font[3]))
    lines = [nobreak(l) for l in raw]
    hbox = (60, 240, 960, 0)
    ev, prev = [], None
    for a, b, t, g, seg in events(bounds, dur):
        hgt = 230 if t == "__CMP__" else KW_H
        side, box = pick(sp, kw_boxes(hgt), a, b, prev)
        prev = (side, box)
        ev.append((a, b, t, g, seg, side, box))
    pops = []
    if name in ENHANCED:
        for i, (seg, s0, e0) in enumerate(bounds):
            if i == 0 or seg not in POP_AT:
                continue
            nm = POP_AT[seg]; pt, cx, cy, cs = POPS[nm]
            png = os.path.join(d, "assets", nm + ".png")
            if not os.path.exists(png):
                subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(pt), "-i", SRC, "-frames:v", "1",
                                "-vf", f"crop={cs}:{cs}:{cx}:{cy},scale=600:600:flags=lanczos", png], check=True)
            pa = round(s0 + 0.7, 2); pb = round(min(e0 - 0.2, pa + 1.9), 2)
            if pb - pa < 1.2:
                continue
            cand = [("L", (110, 1000, 300, 300)), ("R", (610, 1000, 300, 300))]
            _, (px, py, pw, ph) = pick(sp, cand, pa, pb)
            pops.append((pa, pb, nm, (px, py, pw)))
    open(os.path.join(d, "index.html"), "w").write(html(bounds, dur, ev, lines, hbox, font, hk, pops, cuts))
    json.dump({"order": seq, "hook": hook_no, "font": font[0], "bounds": bounds, "duration": dur,
               "hook_box": hbox, "hook_px": hk, "events": ev, "cutaways": cuts, "popups": pops}, open(os.path.join(d, "timeline.json"), "w"), indent=1, ensure_ascii=False)
    print(f"{name}: {dur}s  font={font[0]}  hook#{hook_no} {hk}px  order={' '.join(seq)}  cuts={[c[0] for c in cuts]}  pops={[p[2] for p in pops]}")

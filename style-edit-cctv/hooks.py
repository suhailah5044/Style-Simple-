# Jana projek hook pendek (klip terkuat dari footage + teks hook besar).
# Guna: python3 hooks.py <outdir>  → <outdir>/h1..h5/index.html (+ klip footage)
import os, sys, shutil, subprocess
HERE=os.path.dirname(os.path.abspath(__file__))
OUT=sys.argv[1]
# [id, start, end, teks (<b> = highlight kuning)]
H=[
 ["h1",64.70,68.20,"CCTV <b>Murah</b> Tapi<br>Worth It Gila! 🔥"],
 ["h2",20.75,23.20,"Rumah Takde Orang? 👀<br>Tengok Anak <b>Live</b>!"],
 ["h3",32.40,36.75,"Boleh <b>Cakap</b> Dengan Anak<br>Terus Dari Phone?! 📱"],
 ["h4",36.85,39.30,"Ada Orang Gerak?<br>Terus Dapat <b>Notif!</b> 🚨"],
 ["h5",77.30,80.60,"Pantau <b>Mak Ayah</b> Kat Kampung<br>Terus Dari Phone! 🏡"],
]
for hid,s,e,t in H:
    d=os.path.join(OUT,hid); os.makedirs(d+"/assets",exist_ok=True)
    for f in ["LexendMega.woff2","NotoColorEmoji.ttf"]:
        shutil.copy(os.path.join(HERE,"assets",f),d+"/assets/")
    shutil.copytree(os.path.join(HERE,"sfx"),d+"/sfx",dirs_exist_ok=True)
    dur=round(e-s,2)
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(s),"-i",os.path.join(HERE,"assets/footage.mp4"),"-t",str(dur),
        "-c:v","libx264","-crf","15","-pix_fmt","yuv420p","-af",f"afade=t=in:d=0.03,afade=t=out:st={dur-0.08}:d=0.08",
        "-c:a","aac",d+"/assets/clip.mp4"],check=True)
    html=f'''<!doctype html>
<html><head><meta charset="utf-8">
<style>
@font-face{{font-family:"Lexend Mega";src:url("assets/LexendMega.woff2") format("woff2");font-weight:100 900;}}
@font-face{{font-family:"Noto Color Emoji";src:url("assets/NotoColorEmoji.ttf") format("truetype");}}
html,body{{margin:0;background:#000;}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000;}}
#cam{{position:absolute;inset:0;transform-origin:50% 45%;}}
#cam video{{width:100%;height:100%;object-fit:cover;display:block;}}
#hook{{position:absolute;top:240px;left:70px;right:70px;text-align:center;z-index:6;color:#fff;
  font-family:"Lexend Mega","Noto Color Emoji",sans-serif;font-weight:800;font-size:42px;line-height:1.3;letter-spacing:-0.05em;
  text-shadow:0 3px 12px rgba(0,0,0,.75),0 0 4px rgba(0,0,0,.6);}}
#hook b{{color:#FFE14D;font-weight:800;display:inline-block;}}
#hook .ln{{display:inline-block;opacity:0;white-space:nowrap;}}
#flash{{position:absolute;inset:0;background:#fff;opacity:0;z-index:9;}}
</style></head>
<body>
<div id="root" data-composition-id="root" data-width="1080" data-height="1920" data-start="0" data-duration="{dur}" data-fps="30">
  <div id="cam"><video id="clip" src="assets/clip.mp4" data-start="0" data-duration="{dur}" data-has-audio="true" data-volume="1"></video></div>
  <div id="hook" class="clip" data-start="0" data-duration="{dur}"><span class="ln" id="l1">{t.split("<br>")[0]}</span><br><span class="ln" id="l2">{t.split("<br>")[1]}</span></div>
  <div id="flash" class="clip" data-start="{dur-0.12:.2f}" data-duration="0.12"></div>
  <audio id="a1" src="sfx/sub_boom.wav" data-start="0" data-duration="1.0" data-volume="0.5"></audio>
  <audio id="a2" src="sfx/ui_notif.wav" data-start="0.35" data-duration="1.0" data-volume="0.4"></audio>
  <audio id="a3" src="sfx/swoosh.wav" data-start="{max(0,dur-0.35):.2f}" data-duration="0.6" data-volume="0.35"></audio>
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script>
const tl=gsap.timeline({{paused:true}});
tl.fromTo("#cam",{{scale:1.14}},{{scale:1.03,duration:.5,ease:"power3.out"}},0);
tl.to("#cam",{{scale:1.08,duration:{dur-0.5:.2f},ease:"sine.inOut"}},0.5);
tl.fromTo("#l1",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2.6)"}},0.02);
tl.fromTo("#l2",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2.6)"}},0.35);
tl.fromTo("#l2 b,#l1 b",{{scale:1}},{{scale:1.08,duration:.18,yoyo:true,repeat:1,ease:"sine.inOut"}},0.7);
tl.fromTo("#flash",{{opacity:0}},{{opacity:.55,duration:.06,yoyo:true,repeat:1}},{dur-0.12:.2f});
tl.set({{}},{{}},{dur});
window.__timelines=window.__timelines||{{}};window.__timelines["root"]=tl;
</script>
</body></html>'''
    open(d+"/index.html","w").write(html)
    print(hid,dur)

# Hook v2: setiap intro BERBEZA (visual + gaya teks + animasi + SFX).
# Guna: python3 hooks2.py <outdir>  → <outdir>/h1..h5/index.html
import os, sys, shutil, subprocess
HERE=os.path.dirname(os.path.abspath(__file__))
OUT=sys.argv[1]
FOOT=os.path.join(HERE,"assets/footage.mp4")

def cut(d,s,dur):
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(s),"-i",FOOT,"-t",str(dur),
        "-c:v","libx264","-crf","15","-pix_fmt","yuv420p","-af",f"afade=t=in:d=0.03,afade=t=out:st={dur-0.08:.2f}:d=0.08",
        "-c:a","aac",d+"/assets/clip.mp4"],check=True)

HEAD='''<!doctype html>
<html><head><meta charset="utf-8">
<style>
@font-face{font-family:"Lexend Mega";src:url("assets/LexendMega.woff2") format("woff2");font-weight:100 900;}
@font-face{font-family:"Noto Color Emoji";src:url("assets/NotoColorEmoji.ttf") format("truetype");}
html,body{margin:0;background:#000;}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000;}
#cam{position:absolute;inset:0;transform-origin:50% 45%;}
#cam video{width:100%;height:100%;object-fit:cover;display:block;}
.f{font-family:"Lexend Mega","Noto Color Emoji",sans-serif;letter-spacing:-0.05em;}
#flash{position:absolute;inset:0;background:#fff;opacity:0;z-index:9;}
'''
def page(dur,css,body,js,sfx):
    au="\n".join(f'  <audio id="s{i}" src="sfx/{n}.wav" data-start="{t:.2f}" data-duration="1.0" data-volume="{v}"></audio>' for i,(n,t,v) in enumerate(sfx))
    return HEAD+css+f'''</style></head>
<body>
<div id="root" data-composition-id="root" data-width="1080" data-height="1920" data-start="0" data-duration="{dur}" data-fps="30">
{body}
  <div id="flash" class="clip" data-start="{dur-0.12:.2f}" data-duration="0.12"></div>
{au}
  <audio id="sw" src="sfx/swoosh.wav" data-start="{max(0,dur-0.35):.2f}" data-duration="0.6" data-volume="0.35"></audio>
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script>
const tl=gsap.timeline({{paused:true}});
{js}
tl.fromTo("#flash",{{opacity:0}},{{opacity:.55,duration:.06,yoyo:true,repeat:1}},{dur-0.12:.2f});
tl.set({{}},{{}},{dur});
window.__timelines=window.__timelines||{{}};window.__timelines["root"]=tl;
</script>
</body></html>'''

def vid(dur): return f'  <div id="cam"><video id="clip" src="assets/clip.mp4" data-start="0" data-duration="{dur}" data-has-audio="true" data-volume="1"></video></div>'

def h1(d):  # A: phone live view, 2 baris putih + kata kunci kuning, atas
    dur=3.5; cut(d,64.70,dur)
    css='''#t{position:absolute;top:240px;left:60px;right:60px;text-align:center;z-index:6;color:#fff;font-weight:700;font-size:42px;line-height:1.3;
  text-shadow:0 3px 12px rgba(0,0,0,.75),0 0 4px rgba(0,0,0,.6);}
#t b{color:#fff;font-weight:inherit;display:inline-block;} #t .ln{display:inline-block;opacity:0;white-space:nowrap;}
'''
    body=vid(dur)+f'\n  <div id="t" class="clip f" data-start="0" data-duration="{dur}"><span class="ln" id="l1">CCTV <b>Murah</b> Tapi</span><br><span class="ln" id="l2">Worth It Gila! 🔥</span></div>'
    js='''tl.fromTo("#cam",{scale:1.14},{scale:1.03,duration:.5,ease:"power3.out"},0);
tl.to("#cam",{scale:1.08,duration:3,ease:"sine.inOut"},0.5);
tl.fromTo("#l1",{opacity:0,scale:.5},{opacity:1,scale:1,duration:.35,ease:"back.out(2.6)"},0.02);
tl.fromTo("#l2",{opacity:0,scale:.5},{opacity:1,scale:1,duration:.35,ease:"back.out(2.6)"},0.35);
tl.fromTo("#t b",{scale:1},{scale:1.1,duration:.18,yoyo:true,repeat:1},0.7);'''
    return dur,0.0,page(dur,css,body,js,[("sub_boom",0,0.5),("coin",0.35,0.35)])

def h2(d):  # B: iPad live view, label kotak putih teks hitam + pil merah LIVE, tengah
    dur=2.45; cut(d,20.75,dur)
    css='''#box{position:absolute;top:300px;left:0;right:0;text-align:center;z-index:6;}
#box .lab{display:inline-block;color:#fff;font-weight:700;font-size:44px;text-shadow:0 3px 12px rgba(0,0,0,.7),0 0 4px rgba(0,0,0,.5);opacity:0;}
#box .live{display:inline-block;margin-top:14px;color:#fff;font-weight:600;font-size:32px;text-shadow:0 3px 12px rgba(0,0,0,.7),0 0 4px rgba(0,0,0,.5);opacity:0;}
#box .dot{display:inline-block;width:14px;height:14px;border-radius:50%;background:#fff;box-shadow:0 0 6px rgba(0,0,0,.5);margin-right:12px;vertical-align:middle;}
'''
    body=vid(dur)+f'\n  <div id="box" class="clip f" data-start="0" data-duration="{dur}"><span class="lab" id="lab">Rumah Takde Orang? 👀</span><br><span class="live" id="live"><i class="dot"></i>Tengok Anak LIVE</span></div>'
    js='''tl.fromTo("#cam",{scale:1.0},{scale:1.1,duration:2.45,ease:"none"},0);
tl.fromTo("#lab",{opacity:0,y:40},{opacity:1,y:0,duration:.4,ease:"back.out(2)"},0.02);
tl.fromTo("#live",{opacity:0,x:-80},{opacity:1,x:0,duration:.35,ease:"expo.out"},0.45);
tl.fromTo("#live .dot",{opacity:1},{opacity:.2,duration:.3,yoyo:true,repeat:5},0.8);'''
    return dur,0.0,page(dur,css,body,js,[("ui_blip",0,0.45),("ui_notif",0.45,0.4)])

def h3(d):  # C: subtitle bawah, perkataan muncul satu-satu, highlight pink
    dur=4.35; cut(d,32.40,dur)
    words=["Boleh","<b>Cakap</b>","Dengan","Anak","Terus","Dari","Phone?!","📱"]
    sp=" ".join(f'<span class="w" id="w{i}">{w}</span>' for i,w in enumerate(words))
    css='''#sub{position:absolute;top:1380px;left:80px;right:80px;text-align:center;z-index:6;color:#fff;font-weight:700;font-size:46px;line-height:1.35;
  text-shadow:0 3px 10px rgba(0,0,0,.7);}
#sub .w{display:inline-block;opacity:0;margin:0 4px;}
#sub b{display:inline-block;color:#fff;font-weight:inherit;}
#tag{position:absolute;top:250px;left:0;right:0;text-align:center;z-index:6;}
#tag span{display:inline-block;color:#fff;font-weight:600;font-size:28px;opacity:0;text-shadow:0 3px 12px rgba(0,0,0,.7),0 0 4px rgba(0,0,0,.5);}
'''
    body=vid(dur)+f'\n  <div id="tag" class="clip f" data-start="0" data-duration="{dur}"><span id="tg">🎙️ TWO-WAY AUDIO</span></div>\n  <div id="sub" class="clip f" data-start="0" data-duration="{dur}">{sp}</div>'
    js='tl.fromTo("#cam",{scale:1.06},{scale:1.0,duration:4.35,ease:"sine.out"},0);\n'
    js+='tl.fromTo("#tg",{opacity:0,y:-30},{opacity:1,y:0,duration:.35,ease:"expo.out"},0.05);\n'
    for i in range(len(words)):
        js+=f'tl.fromTo("#w{i}",{{opacity:0,y:30,scale:.7}},{{opacity:1,y:0,scale:1,duration:.22,ease:"back.out(2.5)"}},{0.05+i*0.22:.2f});\n'
    return dur,0.0,page(dur,css,body,js,[("ui_tap",0,0.45),("glass_ting",0.27,0.3)])

def h4(d):  # D: gambar produk (AI detection) + notifikasi phone turun dari atas + banner merah
    dur=2.45; cut(d,36.85,dur)
    for f in ["IMG_4060","IMG_4061"]: shutil.copy(os.path.join(HERE,"img",f+".jpg"),d+"/assets/")
    css='''#bg{position:absolute;inset:0;background:#0d0f14;}
#bg img{position:absolute;inset:-40px;width:calc(100% + 80px);height:calc(100% + 80px);object-fit:cover;filter:blur(28px) brightness(.55);}
.pic{position:absolute;left:40px;width:1000px;top:520px;border-radius:26px;box-shadow:0 20px 50px rgba(0,0,0,.5);opacity:0;}
#notif{position:absolute;top:120px;left:50px;right:50px;z-index:7;background:rgba(245,245,247,.97);border-radius:34px;padding:26px 30px;
  display:flex;gap:24px;align-items:center;box-shadow:0 16px 40px rgba(0,0,0,.4);font-family:-apple-system,"Lexend Mega","Noto Color Emoji",sans-serif;}
#notif .ic{width:86px;height:86px;border-radius:20px;background:#E8183A;display:flex;align-items:center;justify-content:center;font-size:48px;flex:none;}
#notif .tt{font-weight:800;font-size:32px;color:#111;letter-spacing:-0.03em;}
#notif .bd{font-weight:500;font-size:28px;color:#333;margin-top:6px;letter-spacing:-0.03em;}
#ban{position:absolute;top:1590px;left:0;right:0;text-align:center;z-index:6;}
#ban span{display:inline-block;color:#fff;font-weight:700;font-size:44px;line-height:1.3;text-shadow:0 3px 12px rgba(0,0,0,.7),0 0 4px rgba(0,0,0,.5);opacity:0;}
'''
    body=f'''  <div id="bg"><img src="assets/IMG_4061.jpg"></div>
  <video id="vo" src="assets/clip.mp4" data-start="0" data-duration="{dur}" data-has-audio="true" data-volume="1" style="position:absolute;width:2px;height:2px;opacity:0;"></video>
  <img id="p1" class="pic clip" src="assets/IMG_4060.jpg" data-start="0" data-duration="1.3">
  <img id="p2" class="pic clip" src="assets/IMG_4061.jpg" data-start="1.2" data-duration="{dur-1.2:.2f}">
  <div id="ban" class="clip f" data-start="0" data-duration="{dur}"><span id="bn">Ada Orang Gerak? 🚨<br>Terus Dapat Notif!</span></div>'''
    js='''tl.fromTo("#p1",{opacity:0,scale:.85},{opacity:1,scale:1,duration:.3,ease:"back.out(1.8)"},0);
tl.fromTo("#p1",{x:0},{x:-12,duration:.05,yoyo:true,repeat:5},0.3);
tl.to("#p1",{opacity:0,duration:.1},1.2);
tl.fromTo("#p2",{opacity:0,scale:1.08},{opacity:1,scale:1,duration:.3,ease:"power3.out"},1.2);
tl.fromTo("#bn",{opacity:0,scale:1.6},{opacity:1,scale:1,duration:.3,ease:"power4.out"},0.05);
'''
    return dur,0.0,page(dur,css,body,js,[("sub_boom",0,0.45),("ui_notif",0.3,0.5)])

def h5(d):  # E: scene meja, teks besar slam, condong, outline pink
    dur=3.9; cut(d,0.0,dur)
    css='''#big{position:absolute;top:230px;left:0;right:0;text-align:center;z-index:6;}
#big .a,#big .b{display:block;font-weight:700;color:#fff;line-height:1.15;opacity:0;text-shadow:0 3px 12px rgba(0,0,0,.7),0 0 4px rgba(0,0,0,.5);}
#big .a{font-size:50px;} #big .b{font-size:50px;margin-top:4px;}
#big .s{display:inline-block;margin-top:16px;color:#fff;font-weight:600;font-size:28px;text-shadow:0 3px 12px rgba(0,0,0,.7),0 0 4px rgba(0,0,0,.5);opacity:0;}
'''
    body=vid(dur)+f'\n  <div id="big" class="clip f" data-start="0" data-duration="{dur}"><span class="a" id="ba">RUMAH SELAMAT,</span><span class="b" id="bb">HATI TENANG! 🏠</span><span class="s" id="bs">CCTV kecil, function padu</span></div>'
    js='''tl.fromTo("#cam",{scale:1.2},{scale:1.04,duration:.6,ease:"power4.out"},0);
tl.to("#cam",{scale:1.0,duration:3.3,ease:"sine.inOut"},0.6);
tl.fromTo("#ba",{opacity:0,scale:2.4},{opacity:1,scale:1,duration:.28,ease:"power4.in"},0.02);
tl.fromTo("#bb",{opacity:0,scale:2.4},{opacity:1,scale:1,duration:.28,ease:"power4.in"},0.38);
tl.fromTo("#big",{x:0},{x:10,duration:.04,yoyo:true,repeat:5},0.66);
tl.fromTo("#bs",{opacity:0,y:20},{opacity:1,y:0,duration:.3,ease:"expo.out"},1.0);'''
    # body video untuk H5 mula pada 4.0s supaya ayat pembuka tak berulang
    return dur,4.0,page(dur,css,body,js,[("sub_boom",0.3,0.4),("sub_boom",0.66,0.5),("ui_confirm",1.0,0.35)])

for hid,fn in [("h1",h1),("h2",h2),("h3",h3),("h4",h4),("h5",h5)]:
    d=os.path.join(OUT,hid); os.makedirs(d+"/assets",exist_ok=True)
    for f in ["LexendMega.woff2","NotoColorEmoji.ttf"]:
        shutil.copy(os.path.join(HERE,"assets",f),d+"/assets/")
    shutil.copytree(os.path.join(HERE,"sfx"),d+"/sfx",dirs_exist_ok=True)
    dur,bodystart,html=fn(d)
    open(d+"/index.html","w").write(html)
    open(d+"/BODYSTART","w").write(str(bodystart))
    print(hid,dur,bodystart)

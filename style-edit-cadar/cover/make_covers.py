# Cover 1080x1920 setiap video — gaya kotak lutsinar (frosted transparent box).
# python3 cover/make_covers.py  -> cover/Cadar_vN_COVER.png
import os, pathlib
from playwright.sync_api import sync_playwright
D = pathlib.Path(__file__).resolve().parent
A = D.parent / "assets"
# versi: (kicker, baris besar 1, baris besar 2, kiri_px atau "C", top_px)
C = {
 "v1": ("Cadar Cotton Floral", "Floral Design,", "So Aesthetic!", "C", 330),
 "v2": ("Soft &amp; Cooling Fabric", "Floral Design \U0001F33C", "Sweet Dreams,<br>Comfy Nights ✨", "C", 170),
 "v3": ("Cadar Cotton Floral", "Beli kat mall pun", "tak dapat<br>harga ni!", 80, 300),
 "v4": ("Getah 360° Keliling", "Pasang je terus", "fit &amp; kemas!", 70, 200),
 "v5": ("Sarung tilam + 2 sarung bantal", "1 set dapat", "3 helai terus!", "C", 190),
 "v6": ("Cotton • Machine Wash", "Dah basuh,", "warna tak<br>luntur!", 70, 300),
}
CSS = f"""
@font-face{{font-family:"Lexend Mega";src:url("file://{A}/LexendMega.woff2") format("woff2");font-weight:100 900;}}
@font-face{{font-family:"Noto Color Emoji";src:url("file://{A}/NotoColorEmoji.ttf") format("truetype");}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000;}}
#bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;}}
.box{{position:absolute;padding:34px 44px 38px;border-radius:30px;
  background:rgba(255,255,255,.42);-webkit-backdrop-filter:blur(14px) saturate(1.1);backdrop-filter:blur(14px) saturate(1.1);
  border:2px solid rgba(255,255,255,.75);box-shadow:0 10px 40px rgba(60,40,90,.18);
  font-family:"Lexend Mega","Noto Color Emoji",sans-serif;color:#2f2442;letter-spacing:-0.04em;}}
.box.C{{left:50%;transform:translateX(-50%);text-align:center;}}
.k{{display:inline-block;font-weight:500;font-size:24px;letter-spacing:-0.02em;padding:8px 18px;border-radius:999px;
  background:rgba(255,255,255,.7);color:#6b4f8f;margin-bottom:18px;}}
.h1{{font-weight:600;font-size:46px;line-height:1.2;white-space:nowrap;}}
.h2{{font-weight:800;font-size:62px;line-height:1.12;white-space:nowrap;color:#3a2556;}}
"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get("CHROME", "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome")); pg = b.new_page(viewport={"width":1080,"height":1920})
    for v,(k,h1,h2,left,top) in C.items():
        cls = "box C" if left == "C" else "box"
        pos = f"top:{top}px;" + ("" if left == "C" else f"left:{left}px;")
        html = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>' \
               f'<img id="bg" src="file://{D}/bg/{v}.png"><div class="{cls}" style="{pos}">' \
               f'<div class="k">{k}</div><div class="h1">{h1}</div><div class="h2">{h2}</div></div></body></html>'
        f = D / f"_{v}.html"; f.write_text(html)
        pg.goto(f"file://{f}"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
        pg.screenshot(path=str(D / f"Cadar_{v}_COVER.png")); f.unlink()
        print("cover", v)
    b.close()

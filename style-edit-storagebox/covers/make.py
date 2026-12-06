# Generates 5 cover HTML pages (1080x1920) for the Storage Box hook videos.
CSS = """
@font-face{font-family:"Fredoka";src:url("Fredoka.woff2") format("woff2");font-weight:300 700;}
html,body{margin:0;background:#000;}
.c{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"Fredoka",sans-serif;color:#fff;text-transform:uppercase;}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;}
.shade{position:absolute;left:0;right:0;top:0;height:900px;background:linear-gradient(rgba(0,0,0,.42),rgba(0,0,0,.18) 55%,rgba(0,0,0,0));}
.tx{position:absolute;left:0;right:0;text-align:center;display:flex;flex-direction:column;align-items:center;gap:14px;
  text-shadow:0 4px 22px rgba(0,0,0,.55),0 2px 4px rgba(0,0,0,.5);}
.k{font-size:34px;font-weight:500;letter-spacing:.14em;}
.h{font-size:104px;font-weight:700;line-height:.98;letter-spacing:.01em;}
.s{font-size:50px;font-weight:600;letter-spacing:.04em;}
.bar{width:110px;height:6px;border-radius:3px;background:#ffd23f;box-shadow:0 2px 8px rgba(0,0,0,.4);}
.grid{position:absolute;inset:0;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:8px;background:#fff;}
.cell{position:relative;overflow:hidden;}
.cell img{width:100%;height:100%;object-fit:cover;}
.cell b{position:absolute;left:0;right:0;bottom:120px;text-align:center;font-size:70px;font-weight:700;letter-spacing:.03em;
  text-shadow:0 4px 18px rgba(0,0,0,.6),0 2px 4px rgba(0,0,0,.55);}
.mid{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);background:#ffd23f;color:#141414;font-weight:700;font-size:44px;
  padding:18px 34px;border-radius:999px;box-shadow:0 8px 26px rgba(0,0,0,.35);white-space:nowrap;}
"""
def page(body): return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="c">{body}</div></body></html>'
def std(bg, top, k, h, s, pos="50% 50%"):
    return page(f'<img class="bg" src="{bg}" style="object-position:{pos}"><div class="shade"></div>'
                f'<div class="tx" style="top:{top}px"><span class="k">{k}</span><span class="h">{h}</span><span class="bar"></span><span class="s">{s}</span></div>')
covers = {
 "Cover1_zoom":   std("bg_7.0.jpg", 300, "Storage Box", "16 Liter", "Semua Muat!"),
 "Cover2_spin":   std("bg_11.8.jpg", 300, "Ada Masalah Ni?", "Barang<br>Bersepah?", "Ni Solution Dia"),
 "Cover3_soalan": std("bg_0.4.jpg", 250, "Korang Suka", "Stock<br>Stationery?", "Wajib Ada Box Ni"),
 "Cover4_result": std("bg_30.8.jpg", 250, "Box 16L Serba Guna", "Viral Kat<br>TikTok!", "Rumah Terus Kemas"),
 "Cover5_montaj": std("bg_24.5.jpg", 1400, "Susun. Simpan. Nampak.", "Kemas!", "Satu Box Je Semua Tersusun").replace('class="shade"','class="shade" style="top:auto;bottom:0;height:760px;transform:scaleY(-1)"'),
}
for name, html in covers.items():
    open(f"{name}.html","w").write(html)
print(" ".join(covers))

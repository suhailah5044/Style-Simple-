import html
R=[
("0.0 – 5.6","HOOK","Kalau ibu ayah tengah cari boxer untuk anak, tahun depan nak beli spender baru","Design Kartun Menarik","Zoom halus 1.06→1.0 · shimmer"),
("5.6 – 8.5","","Kalau korang beli satu set ni, dapat empat pieces","4 Pcs Dalam 1 Pack","Potong lepas ayat habis · whoosh lembut"),
("8.5 – 11.8","","Saya beli untuk anak ni corak Pokemon, comel cantik","","Potong biasa"),
("11.8 – 14.4","","Kualiti sangat-sangat elok","Kain Lembut","Pop lembut"),
("14.5 – 17.0","","Tengoklah design sangat-sangat comel","","—"),
("17.1 – 21.1","","Cari yang betul-betul murah, cantik, berkualiti","Soft & Comfortable","Pop lembut"),
("21.3 – 24.2","","Jahitan kemas, harga murah mampu milik","Harga Mesra Poket!","Pop lembut"),
("24.5 – 28.6","","Corak pun ada banyak… ambil corak Pokemon","Pilihan 27 Design","Whoosh lembut masa potong"),
("28.6 – 33.0","","Beli untuk anak 10 tahun, tengoklah cantik","Banyak Pilihan Saiz","Pop lembut"),
("34.9 – 36.8","","Sangat kualiti, memang elok, stretch tebal","Selesa Dipakai","Pop lembut"),
("37.2 – 40.8","","Kalau basuh pun tak luntur kaler dan corak","Tak Rasa Rimas","Pop lembut"),
("40.9 – 46.0","","Ibu ayah nak dapatkan boxer comel… beg kuning, cantik comel","Sesuai Untuk Daily Wear","Shimmer di hujung"),
]
cards=[]
for i,(t,tag,v,o,m) in enumerate(R,1):
    pill=f'<span class="pill">{html.escape(o)}</span>' if o else ''
    badge=f'<span class="hook">HOOK</span>' if tag else ''
    cards.append(f'''<div class="card{' hk' if tag else ''}"><div class="shot"><img src="frames/p{i}.jpg">{pill}<span class="num">{i}</span>{badge}</div>
<div class="meta"><div class="time">{t}s</div><div class="vo">“{html.escape(v)}”</div>
<div class="row"><b>Overlay</b><span>{html.escape(o) if o else '<i>tiada</i>'}</span></div>
<div class="row"><b>Motion / SFX</b><span>{html.escape(m)}</span></div></div></div>''')
doc=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:"Lexend Mega";src:url("LexendMega.woff2") format("woff2");font-weight:100 900;}}
*{{box-sizing:border-box}} body{{margin:0;background:#f4f1ec;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;color:#1d1b18;}}
.wrap{{width:1400px;padding:44px 48px 52px;}}
h1{{margin:0;font-size:34px;letter-spacing:-.02em}} .sub{{margin:6px 0 22px;color:#6b655c;font-size:17px}}
.rules{{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:28px}} .rules span{{background:#fff;border:1px solid #e3ddd3;border-radius:999px;padding:7px 14px;font-size:14px;color:#3d3933}}
.grid{{display:grid;grid-template-columns:repeat(4,1fr);gap:22px}}
.card{{background:#fff;border-radius:16px;overflow:hidden;border:1px solid #e6e0d6;box-shadow:0 2px 10px rgba(0,0,0,.04)}}
.card.hk{{outline:3px solid #e0a43a}}
.shot{{position:relative;aspect-ratio:9/16;background:#000;overflow:hidden}} .shot img{{width:100%;height:100%;object-fit:cover;display:block}}
.pill{{position:absolute;top:13%;left:50%;transform:translateX(-50%);white-space:nowrap;font-family:"Lexend Mega",sans-serif;font-weight:600;font-size:10.5px;letter-spacing:-.03em;color:#fff;
 padding:6px 12px;border-radius:999px;background:rgba(18,18,22,.4);border:1px solid rgba(255,255,255,.45);backdrop-filter:blur(6px)}}
.num{{position:absolute;left:10px;bottom:10px;width:30px;height:30px;border-radius:50%;background:rgba(255,255,255,.92);display:grid;place-items:center;font-weight:700;font-size:15px}}
.hook{{position:absolute;right:10px;bottom:12px;background:#e0a43a;color:#fff;font-weight:800;font-size:12px;padding:4px 9px;border-radius:6px;letter-spacing:.06em}}
.meta{{padding:14px 16px 16px}} .time{{font-weight:700;font-size:16px;margin-bottom:6px}}
.vo{{font-size:14px;line-height:1.4;color:#3d3933;min-height:58px;margin-bottom:10px}}
.row{{display:flex;flex-direction:column;gap:1px;font-size:13px;margin-top:6px}} .row b{{font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:#9a9286}} .row i{{color:#aaa}}
</style></head><body><div class="wrap">
<h1>Storyboard V2 · Boxer Pokémon</h1>
<div class="sub">±46 saat · 9:16 · Hook: panggil terus ibu ayah sambil tunjuk boxer, kemudian terus "dapat empat pieces" · Frame = gambar sebenar dari footage</div>
<div class="rules"><span>Motion sikit: tiada punch / blur, drift perlahan sahaja</span><span>Habis cakap baru tukar</span><span>Warna &amp; suara asal kekal</span><span>Muzik latar lembut</span><span>Overlay: pill kaca, tengah atas</span></div>
<div class="grid">{"".join(cards)}</div></div></body></html>'''
open("storyboard.html","w").write(doc)

# Ayat dalam footage asal (masa sumber, dipotong pada jeda senyap -> "habis cakap baru tukar")
S={
"A":[(0.00,3.30)],  "B":[(3.30,8.94)],  "C":[(8.94,11.99)], "D":[(11.99,14.20)],
"E":[(14.20,18.29)],"F":[(18.29,21.55)],"G":[(21.62,25.92)],"I":[(25.92,28.75)],
"J":[(34.40,37.30),(38.15,39.18)],"K":[(39.78,41.96)],"L":[(41.96,44.69)],
"M":[(44.69,48.18)],"N":[(48.18,52.35)],"O":[(52.35,53.28)],
}
VO={"A":"Saya beli untuk anak ni corak Pokemon, comel cantik","B":"Kalau ibu ayah tengah cari boxer untuk anak, tahun depan nak beli spender baru",
"C":"Kualiti sangat-sangat elok","D":"Tengoklah design sangat-sangat comel","E":"Cari yang betul-betul murah, cantik, berkualiti",
"F":"Jahitan kemas, harga murah mampu milik","G":"Corak pun ada banyak… ambil corak Pokemon, sangat comel","I":"Kalau korang beli satu set ni, dapat empat pieces",
"J":"Beli untuk anak 10 tahun, tengoklah cantik","K":"Ada macam-macam corak lagi dekat beg kuning","L":"Sangat kualiti, memang elok, stretch tebal",
"M":"Kalau basuh pun tak luntur kaler dan corak","N":"Ibu ayah nak dapatkan boxer comel… beg kuning","O":"Cantik comel"}
# setiap varian: susunan [(ayat, overlay, sisi)], MOTION = 4 ayat, muzik
V={
2:dict(order=[("A","Design Kartun Menarik","C"),("B","",""),("I","4 Pcs Dalam 1 Pack","R"),("C","Kain Lembut","R"),("D","",""),
  ("E","Soft & Comfortable","R"),("F","Harga Mesra Poket!","R"),("G","Pilihan 27 Design","R"),("J","Banyak Pilihan Saiz","L"),("K","",""),
  ("L","Selesa Dipakai","L"),("M","Tak Rasa Rimas","L"),("N","Sesuai Untuk Daily Wear","L"),("O","","")],
  motion=["A","I","F","J"],music=dict(seed=2,bpm=98,key=0,prog=0),ui="ui_pop"),
3:dict(order=[("E","Harga Mesra Poket!","C"),("F","Kain Lembut","L"),("I","4 Pcs Dalam 1 Pack","L"),("A","Design Kartun Menarik","L"),("B","",""),
  ("C","Selesa Dipakai","L"),("G","Pilihan 27 Design","R"),("J","Banyak Pilihan Saiz","R"),("K","",""),("L","Soft & Comfortable","R"),
  ("M","Tak Rasa Rimas","R"),("N","Sesuai Untuk Daily Wear","R"),("O","","")],
  motion=["E","I","A","G"],music=dict(seed=3,bpm=92,key=2,prog=1),ui="ui_blip"),
4:dict(order=[("I","4 Pcs Dalam 1 Pack","C"),("A","Design Kartun Menarik","R"),("B","Sesuai Untuk Daily Wear","R"),("E","Soft & Comfortable","L"),
  ("F","Harga Mesra Poket!","L"),("G","Pilihan 27 Design","R"),("C","Kain Lembut","R"),("D","",""),("J","Banyak Pilihan Saiz","L"),
  ("L","Selesa Dipakai","L"),("M","Tak Rasa Rimas","L"),("N","",""),("O","","")],
  motion=["I","A","F","J"],music=dict(seed=4,bpm=104,key=-3,prog=2),ui="glass_ting"),
5:dict(order=[("L","Soft & Comfortable","C"),("M","Tak Rasa Rimas","R"),("A","Design Kartun Menarik","R"),("I","4 Pcs Dalam 1 Pack","R"),
  ("E","Selesa Dipakai","L"),("F","Harga Mesra Poket!","L"),("G","Pilihan 27 Design","L"),("J","Banyak Pilihan Saiz","R"),
  ("B","Sesuai Untuk Daily Wear","R"),("C","Kain Lembut","L"),("N","",""),("O","","")],
  motion=["L","A","I","F"],music=dict(seed=5,bpm=88,key=5,prog=3),ui="ui_notif"),
}
def timeline(n):
    t=0; out=[]
    for k,ov,side in V[n]["order"]:
        d=sum(b-a for a,b in S[k]); out.append(dict(k=k,ov=ov,side=side,start=round(t,2),end=round(t+d,2),mot=k in V[n]["motion"])); t+=d
    return out

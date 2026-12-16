import sys, json; sys.path.insert(0,'/home/claude/geri-alim-videolari/araclar')
from ortak import BOLD,SEMI,REG,BG,CARD,TXT,MUTED,ACC,GRN,GOLD,ORG,RED,marka
from PIL import Image, ImageDraw
H=json.load(open('hafta.json')); S=H['sirketler']; G=H['gunluk']
tr=lambda n,k=0: f"{n:,.{k}f}".replace(',','X').replace('.',',').replace('X','.')
W,Hh=1080,1350; im=Image.new('RGB',(W,Hh),BG); d=ImageDraw.Draw(im)
d.rectangle([0,0,W,8],fill=ACC)
d.text((50,48),"HAFTALIK PAY GERİ ALIM RAPORU",font=SEMI(30),fill=ACC)
d.text((50,90),"7 – 11 Aralık 2026",font=BOLD(58),fill=TXT)
top=sum(a['tutar'] for a in S)
# özet kartları
for i,(b,v,c) in enumerate([("TOPLAM TUTAR",tr(top/1e9,2)+" mlr TL",GRN),("ŞİRKET SAYISI",str(len(S)),GOLD),("5 GÜN ALAN",str(sum(1 for a in S if a['gun']==5)),ACC)]):
    x=50+i*333; d.rounded_rectangle([x,180,x+313,290],16,fill=CARD)
    d.text((x+22,205),b,font=SEMI(22),fill=MUTED); d.text((x+22,250),v,font=BOLD(40),fill=c,anchor="lm")
# günlük çubuklar
gad=["Pzt","Sal","Çar","Per","Cum"]; mx=max(G.values())
d.rounded_rectangle([50,310,W-50,490],16,fill=CARD); d.text((72,330),"Günlük toplam (milyon TL)",font=SEMI(22),fill=MUTED)
for i,(k,v) in enumerate(G.items()):
    x=95+i*190; h=int(v/mx*50)
    d.rounded_rectangle([x,455-h,x+90,455],8,fill=GRN)
    d.text((x+45,447-h),tr(v/1e6),font=BOLD(24),fill=TXT,anchor="md"); d.text((x+45,474),gad[i],font=SEMI(20),fill=MUTED,anchor="mm")
# tablo
y=508; cols=[(70,"#","l"),(120,"ŞİRKET","l"),(470,"ADET","r"),(660,"ORT. FİYAT","r"),(890,"TUTAR (TL)","r"),(1010,"GÜN","r")]
d.rounded_rectangle([50,y,W-50,y+52],12,fill=CARD)
for x,t,a in cols: d.text((x,y+26),t,font=SEMI(20),fill=MUTED,anchor="lm" if a=="l" else "rm")
y+=60
for i,a in enumerate(S[:15]):
    if i%2==0: d.rectangle([50,y-4,W-50,y+42],fill=(16,22,30))
    vals=[str(i+1),a['kod'],tr(a['adet']),tr(a['ort'],2),tr(a['tutar']),f"{a['gun']}/5"]
    fs=[REG(24),BOLD(26),SEMI(24),SEMI(24),BOLD(24),SEMI(22)]; cl=[MUTED,TXT,ACC,ORG,GRN,GOLD if a['gun']==5 else MUTED]
    for (x,_,al),v,f,c in zip(cols,vals,fs,cl): d.text((x,y+20),v,font=f,fill=c,anchor="lm" if al=="l" else "rm")
    y+=48
d.text((50,Hh-28),"Kaynak: KAP · Yatırım tavsiyesi değildir.",font=REG(22),fill=MUTED,anchor="lm")
d.text((W-50,Hh-28),"X: Volkan_K0CABAS",font=SEMI(22),fill=MUTED,anchor="rm")
d.text((W-50,62),"1/3",font=SEMI(28),fill=MUTED,anchor="rm")
marka(im, kose=(W-50-55-170, 36, 170)).save(sys.argv[1].replace(".png","-1.png"))

# --- devam sayfaları: kalan tüm şirketler ---
import math
kalan=S[15:]; per=27; n=math.ceil(len(kalan)/per); toplam_sayfa=n+1
for p in range(n):
    im=Image.new('RGB',(W,Hh),BG); d=ImageDraw.Draw(im); d.rectangle([0,0,W,8],fill=ACC)
    d.text((50,48),"HAFTALIK PAY GERİ ALIM RAPORU",font=SEMI(30),fill=ACC)
    d.text((50,90),"7 – 11 Aralık 2026 · devamı",font=BOLD(46),fill=TXT)
    d.text((W-50,62),f"{p+2}/{toplam_sayfa}",font=SEMI(28),fill=MUTED,anchor="rm")
    y=170; d.rounded_rectangle([50,y,W-50,y+50],12,fill=CARD)
    for x,t,a in cols: d.text((x,y+25),t,font=SEMI(20),fill=MUTED,anchor="lm" if a=="l" else "rm")
    y+=56
    for j,a in enumerate(kalan[p*per:(p+1)*per]):
        i=15+p*per+j
        if j%2==0: d.rectangle([50,y-3,W-50,y+36],fill=(16,22,30))
        vals=[str(i+1),a['kod'],tr(a['adet']),tr(a['ort'],2),tr(a['tutar']),f"{a['gun']}/5"]
        fs=[REG(22),BOLD(24),SEMI(22),SEMI(22),BOLD(22),SEMI(20)]; cl=[MUTED,TXT,ACC,ORG,GRN,GOLD if a['gun']==5 else MUTED]
        for (x,_,al),v,f,c in zip(cols,vals,fs,cl): d.text((x,y+17),v,font=f,fill=c,anchor="lm" if al=="l" else "rm")
        y+=40
    d.text((50,Hh-28),"Kaynak: KAP · Yatırım tavsiyesi değildir.",font=REG(22),fill=MUTED,anchor="lm")
    d.text((W-50,Hh-28),"X: Volkan_K0CABAS",font=SEMI(22),fill=MUTED,anchor="rm")
    marka(im, kose=(W-50-55-170, 36, 170)).save(sys.argv[1].replace('.png',f'-{p+2}.png'))
print(toplam_sayfa)

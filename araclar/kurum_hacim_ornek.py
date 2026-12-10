import sys; sys.path.insert(0,'/home/claude/geri-alim-videolari/araclar')
from ortak import *
from PIL import Image, ImageDraw
CH=1350
def sayfa(n, baslik, alt):
    im=Image.new("RGB",(W,CH),BG); d=ImageDraw.Draw(im); d.rectangle([0,0,W,10],fill=ACC)
    text(d,(60,60),"BIST KURUM HACİM ANALİZİ",SEMI(34),ACC,1,"la")
    text(d,(W-60,60),f"{n}/2",SEMI(34),MUTED,1,"ra")
    text(d,(60,115),baslik,BOLD(64),TXT,1,"la")
    text(d,(60,200),alt,SEMI(36),MUTED,1,"la")
    text(d,(60,CH-45),"Kaynak: iDeal · seans içi veri, 10 Aralık ~15:10",REG(28),MUTED,1,"lm")
    text(d,(W-60,CH-45),"X: Volkan_K0CABAS",SEMI(28),MUTED,1,"rm")
    return im,d
def bar(d,y,ad,deger,pct,mx,renk,x0=60,w=W-120,h=64):
    d.rounded_rectangle([x0,y,x0+w,y+h],16,fill=CARD)
    bw=int((w-20)*deger/mx); d.rounded_rectangle([x0+10,y+h-14,x0+10+max(bw,16),y+h-6],4,fill=renk)
    text(d,(x0+24,y+26),ad,SEMI(36),TXT,1,"lm")
    text(d,(x0+w-24,y+26),f"{tr(deger/1e6,1)} mn TL · %{tr(pct,1)}",SEMI(34),renk,1,"rm")

# Sayfa 1
im,d=sayfa(1,"Kim aldı, kim sattı?","Net alıcı ve net satıcı ilk 5 kurum")
text(d,(60,280),"NET ALICILAR",BOLD(36),GRN,1,"la"); text(d,(W-60,280),"İlk 5: 1.480,8 mn TL",SEMI(32),GRN,1,"ra")
A=[("Global",489156466,20.57),("Garanti",397079460,16.70),("Kuveyt Türk",255005977,10.72),("Midas",228326128,9.60),("Oyak",111210031,4.68)]
S=[("Bank of America",842296954,35.42),("İş Yatırım",347491687,14.61),("Ak Yatırım",325780649,13.70),("Yapı Kredi",242350112,10.19),("QNB Invest",211624338,8.90)]
mx=842296954
for i,(a,v,p) in enumerate(A): bar(d,330+i*76,a,v,p,mx,GRN)
text(d,(60,730),"NET SATICILAR",BOLD(36),RED,1,"la"); text(d,(W-60,730),"İlk 5: 1.969,5 mn TL",SEMI(32),RED,1,"ra")
for i,(a,v,p) in enumerate(S): bar(d,780+i*76,a,v,p,mx,RED)
d.rounded_rectangle([60,1160,W-60,1240],20,fill=CARD,outline=GOLD,width=3)
text(d,(W//2,1200),"Net fark: −488,8 mn TL · BIST hacmi 166,2 mlr TL",SEMI(34),GOLD,1,"mm")
im.save('/home/claude/akd/akd-1.png')

# Sayfa 2
im,d=sayfa(2,"Bank of America ne yaptı?","Günün en büyük net satıcısı: −842,3 mn TL")
def tablo(y,baslik,renk,rows):
    text(d,(60,y),baslik,BOLD(38),renk,1,"la")
    text(d,(W-60,y+6),"Net tutar · ort. maliyet",SEMI(28),MUTED,1,"ra")
    mx=max(r[1] for r in rows)
    for i,(k,v,p,m) in enumerate(rows):
        yy=y+56+i*76; d.rounded_rectangle([60,yy,W-60,yy+66],16,fill=CARD)
        bw=int((W-140)*v/mx); d.rounded_rectangle([70,yy+56,70+bw,yy+62],3,fill=renk)
        text(d,(90,yy+28),k,BOLD(38),TXT,1,"lm")
        text(d,(W-90,yy+28),f"{tr(v/1e6,1)} mn TL · {tr(m,2)} TL",SEMI(32),renk,1,"rm")
tablo(280,"EN ÇOK ALDIKLARI",GRN,[("TOASO",171516523,15.06,270.8063),("TCELL",161208016,14.15,77.7972),("KCHOL",103112073,9.05,182.3798),("TTKOM",73635076,6.46,41.5329),("THYAO",52324459,4.59,310.1021)])
tablo(728,"EN ÇOK SATTIKLARI",RED,[("ISCTR",286836907,14.47,11.1304),("ASELS",164643865,8.31,346.9466),("YKBNK",158227001,7.98,31.1571),("BIMAS",157464908,7.95,372.4935),("AKBNK",155490496,7.85,55.6838)])
d.rounded_rectangle([60,1168,W-60,1262],20,fill=CARD,outline=GOLD,width=3)
text(d,(W//2,1199),"Bankalardan çıkış, Koç grubu ve telekoma giriş",SEMI(34),GOLD,1,"mm")
text(d,(W//2,1236),"Gün içi K/Z: +48,1 mn TL",SEMI(30),MUTED,1,"mm")
im.save('/home/claude/akd/akd-2.png')

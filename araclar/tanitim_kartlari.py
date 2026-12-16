import sys; sys.path.insert(0,'/tmp/bt2')
from PIL import Image, ImageDraw, ImageFilter
import grafik as G
B=lambda s:G._font("Inter-Bold.otf",s); S=lambda s:G._font("Inter-SemiBold.otf",s); R=lambda s:G._font("Inter-Regular.otf",s)
O='/mnt/user-data/outputs/'
W,H=1080,1350
KARTLAR=[
 ("📈","Grafik Getir","Hisse kodunu yaz, detaylı grafiği saniyeler içinde gelsin.",
  ["Bulunan formasyonlar, seviyeler ve hedefler çizili","Günlük, 60 dk ve 15 dk grafik bir arada","Tedbirli hisselerde uyarı şeridi"],O+'ASELS_grafik_getir.png'),
 ("🔍","Formasyon & Hisse Tara","Tüm Borsa İstanbul'u senin yerine tarar.",
  ["TOBO/OBO, üçgenler, trendler, fincan kulp…","ŞAHMERAN, Frida Kahlo gibi özel taramalar","BIST 30 / 50 / 100 ya da kendi takip listen"],O+'ALARK_TOBO_detay.png'),
 ("📡","Hacim & VİOP","Paranın nereye aktığını gör.",
  ["Hisse AKD: ilk 5 alıcı / satıcı kurum ve maliyetleri","Kurum Radarı: öne çıkan net alım ve satımlar","VİOP durum kartı ve kurum dağılımı"],O+'akd_THYAO_lot_tl.png'),
 ("🔔","Bildirimler & Takip","Fırsatı kaçırma, bot seni haber versin.",
  ["Kırılım olunca bildirim kanalına anında düşer","Hedefe gelince ayrıca haber verir","Takip listen, fiyat ve trend alarmların"],O+'TCKRC_hedef_duzeltilmis.png'),
 ("🚀","Hadi başlayalım!","İlk adım için birkaç ipucu:",
  ["Menü için sol alttaki Menü düğmesine dokun","İlk deneme: /grafik THYAO yaz","Videolu anlatımlar: Eğitim menüsünde"],None),
]
EMO={"📈":"1","🔍":"2","📡":"3","🔔":"4","🚀":"5"}
def kart(i):
    e,bas,alt,mad,gorsel=KARTLAR[i]
    im=Image.new("RGB",(W,H),G.BG); d=ImageDraw.Draw(im)
    # üst: adım
    d.rounded_rectangle([60,60,330,108],24,fill=G.KART,outline=G.CIZGI)
    d.text((195,84),f"BOTU TANI  •  {i+1}/5",font=B(22),fill=G.ALTIN,anchor="mm")
    for k in range(5):
        d.rounded_rectangle([60+k*52,128,60+k*52+40,136],4,fill=G.ALTIN if k<=i else G.CIZGI)
    d.text((60,172),bas,font=B(68),fill=G.YAZI)
    d.text((62,262),alt,font=S(30),fill=G.SOLUK)
    y=330
    for m in mad:
        d.ellipse([66,y+12,82,y+28],fill=G.YESIL)
        d.text((104,y+20),m,font=S(30),fill=G.YAZI,anchor="lm"); y+=62
    if gorsel:
        g=Image.open(gorsel).convert("RGB")
        gw=W-120; gh=int(g.height*gw/g.width); mx=H-y-150
        if gh>mx: g=g.crop((0,0,g.width,int(mx*g.width/gw))); gh=mx
        g=g.resize((gw,gh),Image.LANCZOS)
        yy=y+30
        m=Image.new("L",(gw,gh),0); ImageDraw.Draw(m).rounded_rectangle([0,0,gw-1,gh-1],22,fill=255)
        d.rounded_rectangle([58,yy-2,62+gw,yy+gh+2],24,outline=G.CIZGI,width=3)
        im.paste(g,(60,yy),m)
    else:
        lg=G._logo("logo_beyaz.png",640,1.0)
        im=im.convert("RGBA"); im.alpha_composite(lg,((W-lg.width)//2,y+200)); im=im.convert("RGB"); d=ImageDraw.Draw(im)
        d.text((W//2,y+200+lg.height+80),"Yatırım tavsiyesi değildir. Kararların sana aittir.",font=R(26),fill=G.SOLUK,anchor="mm")
    d.text((W-60,H-56),"By Volkan KOCABAŞ",font=B(26),fill=G.ALTIN,anchor="ra")
    d.text((60,H-56),"Yatırım Enstitüsü Tarama Botu",font=R(22),fill=G.SOLUK)
    im=G.marka(im,kose=True,filigran=False)
    return im.convert("RGB")
for i in range(5):
    kart(i).save(f'/tmp/tn/tanitim_{i+1}.png')
ims=[Image.open(f'/tmp/tn/tanitim_{i+1}.png').resize((432,540)) for i in range(5)]
o=Image.new("RGB",(432*5+40,540),"white")
for i,x in enumerate(ims): o.paste(x,(i*442,0))
o.save('/tmp/tn/hepsi.png')

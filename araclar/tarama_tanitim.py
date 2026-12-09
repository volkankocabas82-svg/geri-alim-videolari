"""YouTube tarama videosu için Instagram tanıtım Reel'i (~27 sn).
Kullanım: python3 tarama_tanitim.py cikti.mp4 [on]"""
import sys
from PIL import Image
from ortak import *

UST = "TradingView Tarama Serisi"
KAPAK = "/home/claude/kapak-gunluk-tarama.png"
GRUPLAR = [
    ("Momentum", GRN, ["RSI(5), RSI(14)'ü yukarı keser", "Fiyat, EMA(8)'i yukarı keser"]),
    ("Hacim", ACC, ["Günlük hacim değişimi %30 üzeri", "Hacim 1 milyon üzeri", "Bağıl hacim 1,4 üzeri"]),
    ("Filtre", GOLD, ["Haftalık değişim %15 altında", "Ortalama puanı: Al / Güçlü Al", "Teknik derece: Al / Güçlü Al"]),
]


def kanca(t, dur):
    im, d = base(UST)
    for i, ln in enumerate(["Yükselişin", "başındaki hisseyi", "nasıl yakalarsın?"]):
        text(d, (80, 620 + i * 120), ln, BOLD(100), TXT, ap(t, .1 + i * .2), "la")
    text(d, (80, 1020), "Günlük tarama: 8 kriter, tek ekran", SEMI(50), GOLD, ap(t, .9), "la")
    return fade(im, t, dur)


kapak = Image.open(KAPAK).convert("RGB").resize((960, 540), Image.LANCZOS)


def ekran(t, dur):
    im, d = base(UST)
    text(d, (W // 2, 520), "TradingView hisse takipçisinde", SEMI(50), MUTED, ap(t, .05), "mm")
    text(d, (W // 2, 600), "adım adım kuruyoruz", BOLD(70), TXT, ap(t, .2), "mm")
    a = ap(t, .4, .6)
    if a > 0:
        y = 720 + int((1 - a) * 60)
        im.paste(Image.blend(Image.new("RGB", kapak.size, BG), kapak, a), (60, y))
    text(d, (W // 2, 1380), "3 dakika 44 saniye", SEMI(48), ACC, ap(t, 1.0), "mm")
    return fade(im, t, dur)


def grup(i):
    ad, c, maddeler = GRUPLAR[i]
    def fn(t, dur):
        im, d = base(UST)
        text(d, (80, 560), f"{i + 1} / 3", SEMI(44), c, ap(t, .05), "la")
        text(d, (80, 630), ad, BOLD(120), TXT, ap(t, .15), "la")
        kartlar(d, t, maddeler, 820, [c], bas=.5, ara=.55, boy=54)
        return fade(im, t, dur)
    return fn


def son(t, dur):
    im, d = base(UST)
    text(d, (W // 2, 560), "Kurulumun tamamı", SEMI(60), MUTED, ap(t, .1), "mm")
    text(d, (W // 2, 680), "YouTube'da", BOLD(120), TXT, ap(t, .25), "mm")
    a = ap(t, .6)
    if a > 0:
        d.rounded_rectangle([160, 820, W - 160, 960], 70, fill=mix(RED, a))
    text(d, (W // 2, 890), "Hikayedeki linkten izle", BOLD(54), TXT, a, "mm")
    text(d, (W // 2, 1060), "YouTube'da \"Volkan KOCABAŞ\" ara", SEMI(46), MUTED, ap(t, .9), "mm")
    text(d, (W // 2, 1260), "Kaydet, ekranın başında uygula", SEMI(46), ACC, ap(t, 1.2), "mm")
    text(d, (W // 2, 1480), "Yatırım tavsiyesi değildir.", SEMI(40), GOLD, ap(t, 1.4), "mm")
    return fade(im, t, dur, .6)


if __name__ == "__main__":
    sah = [(kanca, 4.0), (ekran, 4.5), (grup(0), 4.5), (grup(1), 5.0), (grup(2), 5.0), (son, 5.0)]
    render(sah, sys.argv[1], onizleme=len(sys.argv) > 2)

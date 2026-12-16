"""TradingView Tarama Serisi tanitim Reel'i: 4 kapak + kisa kriterler."""
import sys
from PIL import Image
from ortak import *

KAPAKLAR = [
    ("/home/claude/mtf-kapak.png", "MTF Taraması", "3 zaman dilimi aynı yönde", ["1 saat + 4 saat + günlük", "Üç zaman diliminde aynı sinyal", "Tek tarama ekranında"], ACC),
    ("/home/claude/kapak-rsi-dip.png", "RSI Dip Taraması", "Dipten dönen hisseler", ["RSI 30'u yukarı kesiyor", "Stokastik RSI dipte", "Hacim ortalamanın üzerinde"], GRN),
    ("/home/claude/kapak-trend.png", "Trendi Devam Edenler", "4 saatlikte güçlü trend", ["Ichimoku üzerinde", "MACD sinyal üzerinde", "RSI 55 üzeri"], GOLD),
    ("/home/claude/kapak-hareketli-ortalama.png", "Hareketli Ortalama", "EMA kesişimi + trend filtresi", ["EMA5, SMA10'u yukarı kesiyor", "ADX 14 üzeri", "Fiyat SMA 50/100/200 üzerinde"], ORG),
]
UST = "TradingView Tarama Serisi"


def giris(t, dur):
    im, d = base(UST)
    text(d, (W // 2, 640), "YouTube'da yeni seri", SEMI(56), MUTED, ap(t, .1), "mm")
    text(d, (W // 2, 790), "4 hazır tarama", BOLD(112), TXT, ap(t, .3), "mm")
    text(d, (W // 2, 930), "adım adım anlatım", BOLD(80), ACC, ap(t, .55), "mm")
    for j, (_, ad, _, _, c) in enumerate(KAPAKLAR):
        a = ap(t, 1.0 + j * .25, .5)
        y = 1110 + j * 95
        if a > 0:
            d.rounded_rectangle([200, y, W - 200, y + 75], 20, fill=mix(CARD, a))
            d.rectangle([200, y + 18, 210, y + 57], fill=mix(c, a))
        text(d, (240, y + 38), f"{j + 1}. {ad}", SEMI(44), TXT, a, "lm")
    return fade(im, t, dur)


def sahne(i):
    yol, ad, alt, maddeler, c = KAPAKLAR[i]
    kapak = Image.open(yol).convert("RGB")
    kw = 940; kh = int(kapak.height * kw / kapak.width); kapak = kapak.resize((kw, kh), Image.LANCZOS)
    def fn(t, dur):
        im, d = base(UST)
        text(d, (W // 2, 250), f"Bölüm {i + 1} / 4", SEMI(44), c, ap(t, .05), "mm")
        a = ap(t, .15, .6)
        if a > 0:
            y = 330 + int((1 - a) * 60)
            k = Image.blend(Image.new("RGB", kapak.size, BG), kapak, a)
            im.paste(k, ((W - kw) // 2, y))
        y0 = 330 + kh + 70
        text(d, (W // 2, y0), ad, BOLD(78), TXT, ap(t, .5), "mm")
        text(d, (W // 2, y0 + 90), alt, SEMI(48), MUTED, ap(t, .7), "mm")
        kartlar(d, t, maddeler, y0 + 170, [c], bas=1.0, ara=.35, boy=46)
        return fade(im, t, dur)
    return fn


def son(t, dur):
    im, d = base(UST)
    text(d, (W // 2, 620), "Tamamı YouTube'da", SEMI(60), MUTED, ap(t, .1), "mm")
    text(d, (W // 2, 760), "Volkan KOCABAŞ", BOLD(104), TXT, ap(t, .3), "mm")
    text(d, (W // 2, 870), "kanalında", SEMI(56), MUTED, ap(t, .45), "mm")
    a = ap(t, .7)
    if a > 0:
        d.rounded_rectangle([190, 980, W - 190, 1110], 65, fill=mix(RED, a))
    text(d, (W // 2, 1045), "YouTube'da izle", BOLD(56), TXT, a, "mm")
    text(d, (W // 2, 1250), "Oynatma listesi: TradingView Tarama Serisi", SEMI(46), MUTED, ap(t, 1.0), "mm")
    text(d, (W // 2, 1480), "Yatırım tavsiyesi değildir.", SEMI(42), GOLD, ap(t, 1.2), "mm")
    return fade(im, t, dur, .6)


if __name__ == "__main__":
    sahneler = [(giris, 4.5)] + [(sahne(i), 4.0) for i in range(4)] + [(son, 4.5)]
    render(sahneler, sys.argv[1], onizleme=len(sys.argv) > 2)

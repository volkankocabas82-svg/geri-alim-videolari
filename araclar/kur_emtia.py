"""Kur & Emtia Görünümü videosu.

Kullanım: python3 kur_emtia.py veri.json cikti.mp4 [--onizleme]
veri.json:
{"tarih": "2026-12-07",
 "varliklar": [  # sırayla USD/TRY, EUR/TRY, ONS ALTIN, BRENT (renk sırası buna göre)
   {"ad": "USD/TRY", "fiyat": "51,02", "birim": "", "etiket": "Yeni zirve",
    "satirlar": [["MA50", "49,96", "Üzerinde"], ["MA200", "47,23", "Üzerinde"], ["RSI", "78,6", "Aşırı alım"], ["ADX", "53", "Güçlü trend"]],
    "destek": ["50,86", "50,57"], "direnc": [], "not": "Kontrollü yükseliş sürüyor."}, ...],
 "ekonomist": ["kısa cümle 1", "kısa cümle 2", "kısa cümle 3"]}
Sayılar Türk biçiminde metin olarak verilir. satirlar en fazla 5; not en fazla ~45 karakter.
"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ortak import *

V = json.load(open(sys.argv[1], encoding="utf-8"))
TARIH = tarih_metni(V["tarih"])
UST = "KUR & EMTİA GÖRÜNÜMÜ · " + TARIH.upper()
RENKLER = [GRN, ACC, GOLD, ORG, RED]
num = lambda s: float(str(s).replace(".", "").replace(",", "."))


def s_title(t, dur):
    im, d = base(UST)
    text(d, (W // 2, 700), TARIH.upper(), SEMI(46), ACC, ap(t, .1), "mm")
    text(d, (W // 2, 840), "Kur & Emtia", BOLD(130), TXT, ap(t, .3), "mm")
    text(d, (W // 2, 985), "Görünümü", BOLD(130), TXT, ap(t, .45), "mm")
    etiketler = [v["ad"].replace("ONS ", "") for v in V["varliklar"]]
    f = SEMI(38); gen = [d.textlength(l, font=f) + 50 for l in etiketler]
    x = (W - sum(gen) - 22 * (len(gen) - 1)) / 2
    for i, (lb, w) in enumerate(zip(etiketler, gen)):
        a = ap(t, .9 + i * .12); c = RENKLER[i % len(RENKLER)]
        if a > 0:
            d.rounded_rectangle([x, 1150, x + w, 1220], 35, outline=mix(c, a), width=3)
            text(d, (x + w / 2, 1185), lb, f, c, a, "mm")
        x += w + 22
    return fade(im, t, dur)


def seviye_cubugu(d, y, A, renk_, a, g):
    p = num(A["fiyat"])
    lv = [(num(s), s, GRN) for s in A.get("destek", [])] + [(num(s), s, RED) for s in A.get("direnc", [])]
    vals = [v for v, _, _ in lv] + [p]; lo, hi = min(vals), max(vals); pad = (hi - lo) * 0.12 or 1
    lo -= pad; hi += pad; x0, x1 = 120, W - 120
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    d.rounded_rectangle([x0, y, x1, y + 14], 7, fill=mix(LINE, a))
    for v, s, c in lv:
        xx = X(v); d.rectangle([xx - 3, y - 16, xx + 3, y + 30], fill=mix(c, a))
        text(d, (xx, y + 70), s, SEMI(32), c, a, "mm")
    xp = X(lo + (p - lo) * g)
    d.ellipse([xp - 22, y - 15, xp + 22, y + 29], fill=mix(renk_, a), outline=mix(TXT, a), width=4)
    text(d, (xp, y - 50), "Fiyat", SEMI(30), TXT, a, "mm")
    if A.get("destek"):
        text(d, (x0, y + 120), "■ Destek", SEMI(32), GRN, a)
    if A.get("direnc"):
        text(d, (x0 + 200, y + 120), "■ Direnç", SEMI(32), RED, a)


def s_varlik(A, renk_):
    def fn(t, dur):
        im, d = base(UST)
        a0 = ap(t, .1)
        text(d, (90, 250), A["ad"], BOLD(76), renk_, a0)
        tw = d.textlength(A["ad"], font=BOLD(76))
        if a0 > 0 and A.get("etiket"):
            f = SEMI(34); w = d.textlength(A["etiket"], font=f) + 44
            d.rounded_rectangle([110 + tw, 262, 110 + tw + w, 322], 30, fill=mix(CARD, a0))
            text(d, (110 + tw + w / 2, 292), A["etiket"], f, GOLD, a0, "mm")
        text(d, (90, 350), A["fiyat"] + A.get("birim", ""), BOLD(190), TXT, ap(t, .25))
        y = 640
        for i, (k, v, c) in enumerate(A.get("satirlar", [])[:5]):
            a = ap(t, .6 + i * .18)
            if a > 0:
                d.rounded_rectangle([70, y, W - 70, y + 110], 22, fill=mix(CARD, a))
                text(d, (110, y + 55), k, SEMI(42), MUTED, a, "lm")
                if v:
                    text(d, (420, y + 55), v, BOLD(50), TXT, a, "lm")
                text(d, (W - 110, y + 55), c, SEMI(38), renk_, a, "rm")
            y += 130
        yb = max(y + 110, 1290); ab = ap(t, 1.6)
        if ab > 0 and (A.get("destek") or A.get("direnc")):
            text(d, (90, yb - 140), "Destek & direnç seviyeleri", SEMI(40), MUTED, ab)
            seviye_cubugu(d, yb, A, renk_, ab, ease((t - 1.8) / 1.2))
        if A.get("not"):
            text(d, (W // 2, yb + 250), A["not"], SEMI(42), TXT, ap(t, 2.4), "mm")
        return fade(im, t, dur)
    return fn


def s_ekonomist(t, dur):
    im, d = base(UST)
    text(d, (90, 300), "Ekonomist notu", BOLD(84), GOLD, ap(t, .1))
    kartlar(d, t, V["ekonomist"], 470, [GRN, ORG, GOLD], bas=.5, ara=1.6, boy=52)
    return fade(im, t, dur)


_A = V["varliklar"][0]
# 20 Aralık 2026: ilk karede rakam (ortak.kanca); eski s_title yedek olarak duruyor
s_acilis = kanca(UST, TARIH.upper(), [_A["ad"]], _A["fiyat"] + _A.get("birim", ""),
                 (_A.get("etiket", "") + ". " + _A.get("not", "")).strip(". "), RENKLER[0])
sahneler = [(s_acilis, 3.0)] + [(s_varlik(A, RENKLER[i % len(RENKLER)]), 6.5) for i, A in enumerate(V["varliklar"])]
if V.get("ekonomist"):
    sahneler.append((s_ekonomist, 2.5 + 2.0 * len(V["ekonomist"])))
sahneler.append((kapanis(UST, "Kur & Emtia Görünümü"), 4.0))
print(render(sahneler, sys.argv[2], onizleme="--onizleme" in sys.argv))

"""Borsa İstanbul haftalık özet videosu (gün sonu videosunun haftalık hali).

Kullanım: python3 haftalik_ozet.py veri.json cikti.mp4 [--onizleme]
veri.json (sayılar ondalık NOKTALI; değişimler haftalık %, önceki haftanın son kapanışına göre):
{"bas":"2026-12-07","bit":"2026-12-11",
 "xu100":{"kapanis":..,"onceki":..,"degisim":..,"hacim":.. (haftalık toplam TL)},"xu030":{"kapanis":..,"degisim":..},
 "gunler":[{"tarih":"2026-12-07","kapanis":..,"degisim":..} her işlem günü],
 "artan":..,"azalan":..,"sabit":..,
 "yukselen":[{"kod":"..","kapanis":..,"degisim":..} x5],"dusen":[.. x5],
 "sektorler":[{"ad":"Bankacılık","degisim":..}, ...],
 "piyasa":{"usd":{"kapanis":..,"degisim":..},"eur":{..},"ons":{..},"brent":{..}},
 "notlar":["isteğe bağlı kısa cümle", ...]}
"""
import json, sys, os, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ortak import *

V = json.load(open(sys.argv[1], encoding="utf-8"))
A, B = (datetime.date.fromisoformat(V[k]) for k in ("bas", "bit"))
ARALIK = (f"{A.day}–{B.day} {AYLAR[B.month - 1]} {B.year}" if A.month == B.month
          else f"{A.day} {AYLAR[A.month - 1]} – {B.day} {AYLAR[B.month - 1]} {B.year}")
UST = "BORSA İSTANBUL HAFTALIK"
X, X30 = V["xu100"], V["xu030"]
hacim = lambda h: (tr(h / 1e9, 1) + " mlr TL") if h >= 1e9 else (tr(h / 1e6, 0) + " mn TL")
ok = lambda n: "▲" if n > 0 else "▼" if n < 0 else "■"
GUN_KISA = ['Pzt', 'Sal', 'Çar', 'Per', 'Cum', 'Cmt', 'Paz']


def s_title(t, dur):
    im, d = base(UST)
    text(d, (W // 2, 700), ARALIK.upper(), SEMI(46), ACC, ap(t, .1), "mm")
    text(d, (W // 2, 840), "Haftanın", BOLD(120), TXT, ap(t, .3), "mm")
    text(d, (W // 2, 980), "Özeti", BOLD(120), TXT, ap(t, .45), "mm")
    c = renk(X["degisim"])
    text(d, (W // 2, 1160), f"BIST 100  {ok(X['degisim'])} {pct(X['degisim'])}", BOLD(64), c, ap(t, .9), "mm")
    return fade(im, t, dur)


def s_endeks(t, dur):
    im, d = base(UST)
    k = ease((t - .3) / 1.4)
    text(d, (90, 300), "BIST 100 · haftalık", BOLD(70), ACC, ap(t, .1))
    text(d, (90, 400), tr(X["kapanis"] * k if k < 1 else X["kapanis"], 2), BOLD(170), TXT, ap(t, .2))
    text(d, (90, 610), f"{ok(X['degisim'])} {pct(X['degisim'])}", BOLD(72), renk(X["degisim"]), ap(t, .4))
    text(d, (W - 90, 625), f"önceki hafta {tr(X['onceki'], 2)}", REG(38), MUTED, ap(t, .5), "ra")
    y = 790
    for i, (lab, val, c) in enumerate([("BIST 30", f"{tr(X30['kapanis'], 2)}   {pct(X30['degisim'])}", renk(X30["degisim"])),
                                        ("Haftalık hacim", hacim(X["hacim"]), TXT)]):
        a = ap(t, .8 + i * .2)
        if a > 0:
            d.rounded_rectangle([70, y, W - 70, y + 120], 24, fill=mix(CARD, a))
            text(d, (110, y + 60), lab, SEMI(42), MUTED, a, "lm")
            text(d, (W - 110, y + 60), val, BOLD(50), c, a, "rm")
        y += 145
    a = ap(t, 1.4)
    if a > 0:
        top = max(1, V["artan"] + V["azalan"] + V.get("sabit", 0)); x0, x1 = 90, W - 90; yb = y + 120
        text(d, (90, y + 40), "Hisselerin haftalık dağılımı", SEMI(42), MUTED, a)
        g = ease((t - 1.6) / 1.0)
        wa = (x1 - x0) * V["artan"] / top * g; wd = (x1 - x0) * V["azalan"] / top * g
        d.rounded_rectangle([x0, yb, x1, yb + 50], 25, fill=mix(LINE, a))
        if wa > 50: d.rounded_rectangle([x0, yb, x0 + wa, yb + 50], 25, fill=mix(GRN, a))
        if wd > 50: d.rounded_rectangle([x1 - wd, yb, x1, yb + 50], 25, fill=mix(RED, a))
        text(d, (x0, yb + 90), f"▲ {V['artan']} yükselen", SEMI(40), GRN, a)
        text(d, (x1, yb + 90), f"{V['azalan']} düşen ▼", SEMI(40), RED, a, "ra")
        if V.get("sabit"):
            text(d, (W // 2, yb + 160), f"{V['sabit']} yatay", SEMI(36), MUTED, a, "ma")
    return fade(im, t, dur)


def s_seyir(t, dur):
    im, d = base(UST)
    text(d, (90, 300), "Gün gün BIST 100", BOLD(80), TXT, ap(t, .1))
    text(d, (90, 410), "Kapanış ve günlük değişim", REG(40), MUTED, ap(t, .25))
    G = V["gunler"]; y = 540; rh = 200
    for i, g in enumerate(G):
        a = ap(t, .5 + i * .3)
        if a > 0:
            gd = datetime.date.fromisoformat(g["tarih"])
            d.rounded_rectangle([70, y, W - 70, y + rh - 26], 26, fill=mix(CARD, a))
            text(d, (120, y + 60), f"{GUN_KISA[gd.weekday()]} {gd.day} {AYLAR[gd.month - 1][:3]}", SEMI(42), MUTED, a, "lm")
            text(d, (120, y + 125), tr(g["kapanis"], 2), BOLD(64), TXT, a, "lm")
            text(d, (W - 120, y + 87), f"{ok(g['degisim'])} {pct(g['degisim'])}", BOLD(60), renk(g["degisim"]), a, "rm")
        y += rh
    return fade(im, t, dur)


def s_liste(baslik, liste, c):
    def fn(t, dur):
        im, d = base(UST)
        text(d, (90, 330), baslik, BOLD(80), c, ap(t, .1))
        text(d, (90, 440), "BIST Tüm · haftalık değişim", REG(40), MUTED, ap(t, .25))
        y = 560
        for i, h in enumerate(liste[:5]):
            a = ap(t, .5 + i * .25)
            if a > 0:
                d.rounded_rectangle([70, y, W - 70, y + 170], 26, fill=mix(CARD, a))
                text(d, (120, y + 85), f"{i + 1}", BOLD(60), c, a, "lm")
                text(d, (200, y + 62), h["kod"], BOLD(70), TXT, a, "lm")
                text(d, (200, y + 128), tr(h["kapanis"], 2) + " TL", REG(36), MUTED, a, "lm")
                text(d, (W - 120, y + 85), pct(h["degisim"]), BOLD(64), renk(h["degisim"]), a, "rm")
            y += 195
        return fade(im, t, dur)
    return fn


def s_sektor(t, dur):
    im, d = base(UST)
    sek = sorted(V["sektorler"], key=lambda s: -s["degisim"])
    text(d, (90, 280), "Sektörler", BOLD(84), TXT, ap(t, .1))
    text(d, (W - 90, 310), "haftalık", REG(40), MUTED, ap(t, .2), "ra")
    mx = max(max(abs(s["degisim"]) for s in sek), 0.5); y = 430; rh = min(84, 1180 // max(1, len(sek)))
    cx = 560; half = 230
    for i, s in enumerate(sek):
        a = ap(t, .4 + i * .06)
        if a > 0:
            text(d, (90, y + rh // 2), s["ad"], SEMI(36), TXT, a, "lm")
            w = half * abs(s["degisim"]) / mx * ease((t - .6 - i * .06) / .8)
            c = renk(s["degisim"])
            if s["degisim"] >= 0: d.rounded_rectangle([cx, y + 18, cx + max(w, 6), y + rh - 18], 8, fill=mix(c, a))
            else: d.rounded_rectangle([cx - max(w, 6), y + 18, cx, y + rh - 18], 8, fill=mix(c, a))
            text(d, (W - 70, y + rh // 2), pct(s["degisim"]), BOLD(34), c, a, "rm")
        y += rh
    d.line([cx, 430, cx, y], fill=LINE, width=3)
    return fade(im, t, dur)


def s_piyasa(t, dur):
    im, d = base(UST)
    text(d, (90, 330), "Piyasalar", BOLD(84), TXT, ap(t, .1))
    text(d, (W - 90, 360), "haftalık", REG(40), MUTED, ap(t, .2), "ra")
    P = V["piyasa"]; y = 520
    for i, (ad, k, birim) in enumerate([("USD/TRY", "usd", ""), ("EUR/TRY", "eur", ""), ("Ons altın", "ons", " $"), ("Brent", "brent", " $")]):
        a = ap(t, .4 + i * .25); v = P[k]
        if a > 0:
            d.rounded_rectangle([70, y, W - 70, y + 210], 28, fill=mix(CARD, a))
            text(d, (120, y + 60), ad, SEMI(44), MUTED, a, "lm")
            text(d, (120, y + 145), tr(v["kapanis"], 2) + birim, BOLD(76), TXT, a, "lm")
            text(d, (W - 120, y + 105), pct(v["degisim"]), BOLD(60), renk(v["degisim"]), a, "rm")
        y += 240
    return fade(im, t, dur)


def s_not(t, dur):
    im, d = base(UST)
    text(d, (90, 330), "Haftanın notu", BOLD(84), GOLD, ap(t, .1))
    kartlar(d, t, V["notlar"], 500, [ACC, GOLD, GRN], bas=.5, ara=1.8, boy=54)
    return fade(im, t, dur)


def s_son(t, dur):
    im, d = base(UST)
    text(d, (W // 2, 660), "Haftanın özeti", SEMI(56), MUTED, ap(t, .1), "mm")
    text(d, (W // 2, 780), ARALIK, BOLD(80), TXT, ap(t, .25), "mm")
    text(d, (W // 2, 1000), "Takip et", SEMI(56), MUTED, ap(t, .6), "mm")
    text(d, (W // 2, 1100), HANDLE, BOLD(84), ACC, ap(t, .75), "mm")
    text(d, (W // 2, 1480), "Yatırım tavsiyesi değildir.", SEMI(42), GOLD, ap(t, 1.1), "mm")
    return fade(im, t, dur, 0.6)


sahneler = [(s_title, 3.5), (s_endeks, 6.5), (s_seyir, 2.5 + 0.3 * len(V["gunler"]) + 2.5),
            (s_liste("Haftanın kazandıranları", V["yukselen"], GRN), 5.5),
            (s_liste("Haftanın kaybettirenleri", V["dusen"], RED), 5.5), (s_sektor, 6.5), (s_piyasa, 5.5)]
if V.get("notlar"):
    sahneler.append((s_not, 2.5 + 2.0 * len(V["notlar"])))
sahneler.append((s_son, 4.0))
print(render(sahneler, sys.argv[2], onizleme="--onizleme" in sys.argv))

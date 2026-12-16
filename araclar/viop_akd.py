"""VİOP XU030 vadeli kurum dağılımı (AKD) tablosu — Volkan'ın klasik akşam tablosu düzeni.

Kullanım: python3 viop_akd.py veri.json cikti.png
veri.json:
{
  "tarih": "2026-12-09", "kontrat": "F_XU0301226",
  "vade_alicilar":  [["TEB Yatırım", 97086, 31.22, 15813.99], ... 5],  ["Diğer", 75225]  -> son satır "Diğer" (2 eleman)
  "vade_saticilar": [["İş Yatırım", -193503, 62.22, 14456.1], ... 5, ["Diğer", -3715]],
  "gun_alicilar":   [...aynı biçim...],
  "gun_saticilar":  [...aynı biçim...],
  "fiyat": 13919, "fiyat_onceki": 13660,
  "hacim": 295206, "hacim_onceki": 279049,   # kontrat
  "hacim_tl": 40776800000,                     # isteğe bağlı: TL hacim (yoksa yalnız kontrat gösterilir)
  "aps": 496527, "aps_onceki": 490000,
  "kalan_gun": 16
}
"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from ortak import BOLD, SEMI, REG, tr, marka

V = json.load(open(sys.argv[1], encoding="utf-8"))
OND = V.get("ondalik", 0)
WW, HH = 1700, 720
ZEMIN = (238, 243, 250); KUTU = (255, 255, 255); CIZGI = (40, 48, 64); YAZI = (22, 28, 40); SOLUK = (98, 110, 130)
YESIL = (46, 160, 90); KIRMIZI = (220, 60, 60); MAVI = (24, 160, 225); ACIKMAVI = (190, 225, 245)

im = Image.new("RGB", (WW, HH), ZEMIN); d = ImageDraw.Draw(im)
d.rounded_rectangle([8, 8, WW - 8, HH - 8], 60, outline=CIZGI, width=4, fill=(246, 249, 253))


def kutu(x0, y0, x1, y1, r=30):
    d.rounded_rectangle([x0, y0, x1, y1], r, outline=CIZGI, width=2, fill=KUTU)


def yaz(xy, s, f, c=YAZI, a="la"):
    d.text(xy, s, font=f, fill=c, anchor=a)


def tablo(x0, y0, x1, baslik, satirlar, renk, bar_sol):
    """satirlar: [ad, miktar, yuzde, maliyet] x5 + [\"Diğer\", miktar]"""
    kutu(x0, y0, x1, y0 + 236)
    yaz((x0 + 20, y0 + 14), baslik, SEMI(19), renk)
    bw = 70
    tx = x0 + (20 + bw + 14 if bar_sol else 20)
    sut = [tx, tx + 254, tx + 318, tx + 402]   # ad (sol), miktar/%/maliyet (sağa yaslı bitişler)
    yaz((sut[0], y0 + 44), "KURUM", SEMI(16), SOLUK)
    for i, h in ((1, "MİKTAR"), (2, "%"), (3, "MALİYET")):
        yaz((sut[i], y0 + 44), h, SEMI(16), SOLUK, "ra")
    mx = max(abs(r[1]) for r in satirlar) or 1
    for j, r in enumerate(satirlar):
        y = y0 + 72 + j * 26
        yaz((sut[0], y), r[0][:15], SEMI(18))
        yaz((sut[1], y), tr(r[1]), REG(19), a="ra")
        if len(r) > 2:
            yaz((sut[2], y), tr(r[2], 2), REG(19), a="ra")
            yaz((sut[3], y), tr(r[3], OND), REG(19), a="ra")
        L = max(3, int(bw * abs(r[1]) / mx))
        if bar_sol:
            d.rectangle([x0 + 20 + bw - L, y + 2, x0 + 20 + bw, y + 20], fill=renk)
        else:
            d.rectangle([x1 - 20 - bw, y + 2, x1 - 20 - bw + L, y + 20], fill=renk)


tablo(30, 40, 570, "VADE BAŞINDAN BERİ · NET ALICILAR", V["vade_alicilar"], YESIL, True)
tablo(590, 40, 1130, "VADE BAŞINDAN BERİ · NET SATICILAR", V["vade_saticilar"], KIRMIZI, False)

ay = ["", "Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
y_, m_, g_ = map(int, V["tarih"].split("-"))
yaz((1160, 58), f"{g_:02d}.{m_:02d}.{y_}", BOLD(48), YAZI, "lm")
yaz((1162, 100), f"{V.get('baslik', 'VİOP XU030')} · {V.get('kontrat', '')}", SEMI(18), SOLUK, "lm")
tablo(1150, 130, 1680, "GÜNLÜK · NET ALICILAR", V["gun_alicilar"], YESIL, False)
tablo(1150, 384, 1680, "GÜNLÜK · NET SATICILAR", V["gun_saticilar"], KIRMIZI, False)


def ok(cx, cy, yukari, renk):
    s = 34
    if yukari:
        d.polygon([(cx, cy - s), (cx - s, cy), (cx - s / 2.4, cy), (cx - s / 2.4, cy + s), (cx + s / 2.4, cy + s), (cx + s / 2.4, cy), (cx + s, cy)], fill=renk)
    else:
        d.polygon([(cx, cy + s), (cx - s, cy), (cx - s / 2.4, cy), (cx - s / 2.4, cy - s), (cx + s / 2.4, cy - s), (cx + s / 2.4, cy), (cx + s, cy)], fill=renk)


# Yön kutusu
kutu(30, 300, 570, 670)
pct = lambda a, b: (a / b - 1) * 100 if b else 0
oklar = [("FİYAT", V["fiyat"], V["fiyat_onceki"], tr(V["fiyat"], OND)),
         ("APS", V["aps"], V["aps_onceki"], tr(V["aps"])),
         ("HACİM", V["hacim"], V["hacim_onceki"],
          f"{tr(V['hacim_tl'] / 1e9, 1)} mlr TL" if V.get("hacim_tl") else tr(V["hacim"]))]
for i, (ad, v, o, gs) in enumerate(oklar):
    cx = 125 + i * 175
    yukari = v >= o
    yaz((cx, 340), ad, BOLD(28), YAZI, "mm")
    ok(cx, 420, yukari, (84, 160, 130) if yukari else (215, 100, 70))
    yaz((cx, 490), gs, SEMI(22), YAZI, "mm")
    p = pct(v, o)
    yaz((cx, 522), f"{'+' if p >= 0 else '−'}%{tr(abs(p), 2)}", SEMI(20), YESIL if p >= 0 else KIRMIZI, "mm")
yaz((300, 590), "Önceki güne göre değişim", REG(18), SOLUK, "mm")
if V.get("hacim_tl"):
    yaz((475, 555), f"{tr(V['hacim'])} kontrat", REG(17), SOLUK, "mm")

# Vadeye kalan gün halkası
kutu(590, 300, 850, 670)
yaz((720, 340), "Vadeye Kalan Gün", SEMI(24), YAZI, "mm")
cx, cy, R, r = 720, 480, 105, 68
n = max(V["kalan_gun"], 1)
for k in range(n):
    a0 = -90 + k * 360 / n + 1.5; a1 = -90 + (k + 1) * 360 / n - 1.5
    renk = MAVI
    pts = [(cx + R * math.cos(math.radians(a)), cy + R * math.sin(math.radians(a))) for a in (a0, (a0 + a1) / 2, a1)]
    pts += [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in (a1, (a0 + a1) / 2, a0)]
    d.polygon(pts, fill=renk)
yaz((cx, cy), str(V["kalan_gun"]), BOLD(56), YAZI, "mm")
yaz((cx, 620), "işlem günü", REG(20), SOLUK, "mm")

# APS kutusu
kutu(870, 300, 1130, 670)
yaz((1000, 360), "APS", BOLD(52), YAZI, "mm")
yaz((1000, 450), tr(V["aps"]), BOLD(40), YAZI, "mm")
p = pct(V["aps"], V["aps_onceki"])
yaz((1000, 500), f"{'+' if p >= 0 else '−'}{tr(abs(V['aps'] - V['aps_onceki']))} ({'+' if p >= 0 else '−'}%{tr(abs(p), 2)})", SEMI(20),
    YESIL if p >= 0 else KIRMIZI, "mm")
yaz((1000, 600), "Açık pozisyon sayısı", REG(18), SOLUK, "mm")

# İmza
yaz((1410, 660), "X: Volkan_K0CABAS  ·  IG: volkan_kocabas_", SEMI(20), SOLUK, "mm")
marka(im, kose=(1680 - 190, 34, 190), acik=True).save(sys.argv[2])
print(sys.argv[2])

"""Günlük pay geri alım raporu videosu.

Kullanım: python3 geri_alim.py veri.json cikti.mp4 [--onizleme]
          python3 geri_alim.py veri.json --carousel KLASOR   (Instagram carousel: 1080x1350 PNG sayfalar, video üretmez)
veri.json: kap_geri_alim.py çıktısı; isteğe bağlı "notlar": [iki kısa cümle] ve "slogan": "..."
Notlar verilmezse otomatik üretilir.
"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ortak import *

V = json.load(open(sys.argv[1], encoding="utf-8"))
data = V["sirketler"]
TOTAL = sum(d["tutar"] for d in data); N = len(data)
by_t = sorted(data, key=lambda d: -d["tutar"])[:3]
by_l = sorted(data, key=lambda d: -d["adet"])[:3]
TARIH = tarih_metni(V["tarih"], gun=True)
UST = "PAY GERİ ALIM RAPORU"
mn = lambda x: tr(x / 1e6, 1) + " mn TL"

if V.get("notlar"):
    NOTLAR = V["notlar"]
else:
    g = by_t[0]; share = g["tutar"] / TOTAL * 100
    NOTLAR = [f"{g['kod']} tek başına {mn(g['tutar'])} harcadı. Günün toplam geri alım tutarındaki payı: %{tr(share, 0)}."]
    l0 = by_l[0]
    if l0["kod"] != g["kod"]:
        sira = sorted(data, key=lambda d: -d["tutar"]).index(l0) + 1
        NOTLAR.append(f"{l0['kod']} {tr(l0['adet'])} lotla adette zirvede, ama tutarda {sira}. sırada: {mn(l0['tutar'])}.")
    else:
        NOTLAR.append(f"{l0['kod']} hem adette hem tutarda zirvede.")
SLOGAN = V.get("slogan", "Lot değil, tutar konuşur.")


def s_title(t, dur):
    im, d = base(UST)
    text(d, (W // 2, 700), TARIH.replace("i", "İ").upper(), SEMI(46), ACC, ap(t, .1), "mm")
    text(d, (W // 2, 840), "Pay Geri Alım", BOLD(120), TXT, ap(t, .3), "mm")
    text(d, (W // 2, 980), "Raporu", BOLD(120), TXT, ap(t, .45), "mm")
    text(d, (W // 2, 1140), "Şirketler kendi hissesinden", REG(46), MUTED, ap(t, .9), "mm")
    text(d, (W // 2, 1205), "ne kadar topladı?", REG(46), MUTED, ap(t, 1.0), "mm")
    return fade(im, t, dur)


def s_summary(t, dur):
    im, d = base(UST)
    k = ease((t - 0.3) / 1.6)
    text(d, (W // 2, 600), "Geri alım yapan şirket", SEMI(48), MUTED, ap(t, .1), "mm")
    text(d, (W // 2, 760), str(round(N * k)), BOLD(220), ACC, ap(t, .2), "mm")
    text(d, (W // 2, 1050), "Toplam tutar", SEMI(48), MUTED, ap(t, .8), "mm")
    text(d, (W // 2, 1200), "≈ " + tr(TOTAL / 1e6 * ease((t - 1.0) / 1.6), 1), BOLD(170), GRN, ap(t, .9), "mm")
    text(d, (W // 2, 1340), "milyon TL", SEMI(60), GRN, ap(t, 1.1), "mm")
    return fade(im, t, dur)


def s_rank(t, dur, title, items, key, fmt, color, note):
    im, d = base(UST)
    text(d, (90, 330), title, BOLD(84), TXT, ap(t, .1))
    text(d, (90, 440), note, REG(40), MUTED, ap(t, .25))
    mx = items[0][key]; y0 = 640
    for i, it in enumerate(items):
        st = 0.5 + i * 0.35; a = ap(t, st); y = y0 + i * 330
        if a <= 0:
            continue
        d.rounded_rectangle([70, y, W - 70, y + 290], 28, fill=mix(CARD, a))
        text(d, (120, y + 50), f"{i + 1}", BOLD(70), color, a)
        text(d, (210, y + 50), it["kod"], BOLD(80), TXT, a)
        g = ease((t - st - 0.2) / 1.2)
        text(d, (W - 120, y + 62), fmt(it[key] * g), BOLD(58), color, a, "ra")
        bw = (W - 240) * (it[key] / mx) * g
        d.rounded_rectangle([120, y + 190, W - 120, y + 226], 18, fill=mix(LINE, a))
        if g > 0.3:
            bw = max(bw, 36)  # çok küçük paylar da görünsün
            d.rounded_rectangle([120, y + 190, 120 + bw, y + 226], 18, fill=mix(color, a))
        sub = (f"{tr(it['adet'])} adet · ort. {tr(it['ort'], 2)} TL" if key == "tutar"
               else f"{mn(it['tutar'])} · ort. {tr(it['ort'], 2)} TL")
        text(d, (120, y + 240), sub, REG(34), MUTED, a)
    return fade(im, t, dur)


def s_note(t, dur):
    im, d = base(UST)
    text(d, (90, 380), "Dikkatimi çeken", BOLD(84), GOLD, ap(t, .1))
    y = kartlar(d, t, NOTLAR, 620, [ACC, GOLD], bas=.5, ara=2.1, boy=56)
    text(d, (W // 2, y + 90), SLOGAN, BOLD(68), ACC, ap(t, 4.8), "mm")
    return fade(im, t, dur)


TOPLAM_METIN = (tr(TOTAL / 1e9, 1) + " mlr TL") if TOTAL >= 1e9 else (tr(TOTAL / 1e6, 0) + " mn TL")
# 20 Aralık 2026: başlık kartı + özet sahnesi yerine ilk karede rakamı gösteren açılış (ortak.kanca)
s_acilis = kanca(UST, TARIH.replace("i", "İ").upper(), [f"{N} şirket", "kendi hissesini aldı"], "≈ " + TOPLAM_METIN,
                 ["En büyük alım", f"{by_t[0]['kod']} · {mn(by_t[0]['tutar'])}"], GRN)
sahneler = [(s_acilis, 3.5),
            (lambda t, dur: s_rank(t, dur, "Tutarda ilk 3", by_t, "tutar", mn, GRN, "Harcanan TL'ye göre"), 6.5),
            (lambda t, dur: s_rank(t, dur, "Lot adedinde ilk 3", by_l, "adet", lambda v: tr(v) + " lot", GOLD,
                                   "Geri alınan pay adedine göre"), 6.0),
            (s_note, 8.0), (kapanis(UST, "Geri Alım Raporu"), 4.5)]
if "--carousel" in sys.argv:
    from PIL import Image, ImageDraw
    kl = sys.argv[sys.argv.index("--carousel") + 1]; os.makedirs(kl, exist_ok=True)
    for i, (fn, dur) in enumerate(sahneler):
        kare = fn(dur - 0.6, dur).convert("RGB")
        k = 1350 / H; kare = kare.resize((int(W * k), 1350), Image.LANCZOS)
        sayfa = Image.new("RGB", (W, 1350), BG); sayfa.paste(kare, ((W - kare.width) // 2, 0))
        d = ImageDraw.Draw(sayfa); d.rectangle([0, 0, W, 8], fill=ACC)
        text(d, (W - 50, 1300), f"{i + 1}/{len(sahneler)}", SEMI(34), MUTED, 1, "rm")
        if i < len(sahneler) - 1:
            text(d, (50, 1300), "Kaydır →", SEMI(34), ACC, 1, "lm")
        marka(sayfa).save(os.path.join(kl, f"geri-alim-{i + 1:02d}.png"))
    print("carousel:", kl)
else:
    print(render(sahneler, sys.argv[2], onizleme="--onizleme" in sys.argv))
print(json.dumps({"sirket": N, "toplam_mn": round(TOTAL / 1e6, 1), "tutar_ilk3": [d["kod"] for d in by_t],
                  "lot_ilk3": [d["kod"] for d in by_l], "notlar": NOTLAR}, ensure_ascii=False))

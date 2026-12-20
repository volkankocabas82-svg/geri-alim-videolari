"""Genel eğitim içeriği: dikey video (1080x1920) + Instagram carousel (1080x1350). 21 Aralık 2026.
psikoloji.py'nin sahne düzeninin JSON'dan beslenen hali.

Kullanım: python3 egitim.py icerik.json video.mp4 carousel_klasoru
  Carousel'i açık temada üretmek için: TEMA=acik python3 egitim.py icerik.json - carousel_klasoru
  (video yolu "-" ise video üretilmez; klasör "-" ise carousel üretilmez)
icerik.json:
{"ust": "Borsa Sözlüğü", "dosya": "geri-alim-nedir",
 "sahneler": [
   {"etiket": "", "renk": "ACC", "baslik": ["Şirket kendi", "hissesini neden alır?"],
    "kart": ["kısa açıklama 1", "kısa açıklama 2"]},          # ilk sahne = kanca, videoda ilk karede tam görünür
   {"etiket": "1", "renk": "GRN", "baslik": ["..."], "alt": "isteğe bağlı alt satır", "kart": ["..."]},
   {"etiket": "", "renk": "ACC", "baslik": ["Kapanış cümlesi"], "kart": ["Soru? Yorumlara yaz"], "son": true}
 ]}
renk: ACC | GRN | RED | GOLD | ORG. Sahne süresi metin uzunluğundan hesaplanır ("sure" ile elle verilebilir).
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import ortak
from ortak import *

V = json.load(open(sys.argv[1], encoding="utf-8"))
UST = V["ust"]
S = V["sahneler"]
for s in S:
    s["renk"] = getattr(ortak, s.get("renk", "ACC"))


def ciz(d, t, s, y0, sayfa=None, k=1.0):
    y = y0
    if sayfa:
        text(d, (W - 80, 70), sayfa, SEMI(36), MUTED, 1, "rm")
    if s.get("etiket"):
        f = SEMI(int(44 * k)); tw = d.textlength(s["etiket"], font=f); a = ap(t, .05); eh = int(78 * k)
        if a > 0:
            d.rounded_rectangle([80, y, 80 + tw + 60, y + eh], eh // 2, outline=mix(s["renk"], a), width=4)
        text(d, (110, y + eh // 2), s["etiket"], f, s["renk"], a, "lm")
        y += int(130 * k)
    uzun = max(map(len, s["baslik"]))
    boy = 112 if len(s["baslik"]) < 3 and uzun <= 14 else 92 if uzun <= 18 else 80
    fb = BOLD(int(k * boy))
    for i, ln in enumerate(s["baslik"]):
        text(d, (80, y), ln, fb, TXT, ap(t, .2 + i * .15), "la")
        y += int(fb.size * 1.12)
    if s.get("alt"):
        y += 10
        fa = SEMI(int(48 * k))
        for ln in wrap(d, s["alt"], fa, W - 160):
            text(d, (80, y), ln, fa, s["renk"], ap(t, .6), "la")
            y += int(62 * k)
        y += int(18 * k)
    y += int(50 * k)
    if s.get("son"):
        y = kartlar(d, t, s["kart"], y, [s["renk"]], bas=1.0, ara=.5, boy=int(50 * k))
        text(d, (W // 2, y + int(50 * k)), "Kaydet, takip et", BOLD(int(60 * k)), ACC, ap(t, 1.6), "mm")
        text(d, (W // 2, y + int(130 * k)), "Yatırım tavsiyesi değildir.", SEMI(int(40 * k)), GOLD, ap(t, 1.8), "mm")
        return y + int(160 * k)
    return kartlar(d, t, s["kart"], y, [s["renk"]], bas=.9, ara=.6, boy=int(50 * k))


def sure(s):
    if s.get("sure"):
        return s["sure"]
    kel = sum(len(x.split()) for x in s["baslik"] + s.get("kart", []) + [s.get("alt", "")])
    return round(min(8.5, max(4.5, 2.2 + kel * 0.26)), 1)


def sahne_fn(s, ilk=False):
    def fn(t, dur):
        im, d = base(UST)
        dd = ImageDraw.Draw(Image.new("RGB", (W, H)))
        h = ciz(dd, 99, s, 0, k=1.18)
        # ilk sahne: animasyon yok, ilk kare dolu (kaydırıp geçen kişi metni hemen görsün)
        ciz(d, 99 if ilk else t, s, max(220, (H - h) // 2 - 30), k=1.18)
        if ilk:
            a = min(1, (dur - t) / 0.4)
            return im if a >= 1 else Image.blend(Image.new("RGB", (W, H), BG), im, max(0, a))
        return fade(im, t, dur)
    return fn


def carousel(klasor):
    os.makedirs(klasor, exist_ok=True)
    CH = 1350; out = []
    for i, s in enumerate(S):
        im = Image.new("RGB", (W, CH), BG); d = ImageDraw.Draw(im)
        d.rectangle([0, 0, W, 12], fill=ACC)
        text(d, (80, 70), UST, SEMI(36), MUTED, 1, "lm")
        dd = ImageDraw.Draw(Image.new("RGB", (W, CH)))
        h = ciz(dd, 99, s, 0, k=.86)
        ciz(d, 99, s, max(150, (CH - h) // 2 - 10), sayfa=f"{i + 1}/{len(S)}", k=.86)
        text(d, (80, CH - 80), "X: Volkan_K0CABAS", SEMI(36), MUTED, 1, "lm")
        if i < len(S) - 1:
            text(d, (W - 80, CH - 80), "Kaydır →", SEMI(40), ACC, 1, "rm")
        p = os.path.join(klasor, f"{V['dosya']}-{i + 1:02d}.png")
        marka(im, kose=(W - 80 - 75 - 170, 44, 170)).save(p); out.append(p)
    return out


if __name__ == "__main__":
    video, klasor = sys.argv[2], sys.argv[3]
    if klasor != "-":
        print("\n".join(carousel(klasor)))
    if video != "-":
        sahneler = [(sahne_fn(s, ilk=(i == 0)), sure(s)) for i, s in enumerate(S)]
        print(render(sahneler, video))
        print("sure:", sum(d for _, d in sahneler))

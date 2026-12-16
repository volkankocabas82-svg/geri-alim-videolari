"""Yatirimci Psikolojisi: 9 sahnelik Reel (1080x1920) + 9 sayfalik carousel (1080x1350).
Kullanim: python3 psikoloji.py video.mp4 carousel_klasoru"""
import os, sys
from PIL import Image, ImageDraw
from ortak import *

UST = "Yatırımcı Psikolojisi"
S = [
    dict(etiket="", renk=ACC, baslik=["Neden hep biz", "alınca düşüyor,", "satınca yükseliyor?"],
         kart=["Sorun karmaşık formüller ya da spekülatörler değil.", "Sorun bizzat kendi beynimiz."], giris=True),
    dict(etiket="Duygu döngüsü", renk=GOLD, baslik=["Piyasa bir", "duygu makinesi"],
         kart=["Boğada: Huzur → Heyecan → Coşku", "Ayıda: İnkâr → Panik → Depresyon",
               "En büyük hatalar duyguların zirvesinde yapılır."]),
    dict(etiket="Yanılgı 1", renk=RED, baslik=["FOMO"], alt="Fırsatı kaçırma korkusu",
         kart=["Hisse %50 yükselmiş, herkes tavan serisini konuşuyor.",
               "\"Treni yakalayayım\" dediğin an, çoğu zaman parti bitmiştir."]),
    dict(etiket="Yanılgı 2", renk=RED, baslik=["Zararda", "bekleme inadı"], alt="Kayıptan kaçınma",
         kart=["\"Satmadığım sürece zarar etmedim\" borsadaki en tehlikeli yalandır.",
               "Kötü hissede beklemek, sermayenin fırsat maliyetini yok eder."]),
    dict(etiket="Yanılgı 3", renk=RED, baslik=["Yankı odası"], alt="Sadece duymak istediğini duymak",
         kart=["Hisseni öven yorumları okuyup eleştirileri yok saymak.",
               "Objektifliği kaybettiğin an, borsada av olursun."]),
    dict(etiket="Yanılgı 4", renk=RED, baslik=["Sürü", "psikolojisi"], alt="\"Herkes alıyorsa bir bildikleri var\"",
         kart=["Borsa, çoğunluğun para kaybettiği bir yerdir.",
               "Kalabalıktan ayrılmak cesaret değil, disiplin işidir."]),
    dict(etiket="Ne yapmalı?", renk=GRN, baslik=["Planı duygular", "gelmeden yap"],
         kart=["Almadan önce tek soruyu cevapla:", "\"Nerede çıkacağım?\""]),
    dict(etiket="Ne yapmalı?", renk=GRN, baslik=["Panik ya da", "coşku anında"],
         kart=["Duygular tavan yaptığında rasyonel karar alınmaz.",
               "Sakin kal. Olmuyorsa ekranı kapat."]),
    dict(etiket="", renk=ACC, baslik=["Sabırlı olan,", "sabırsız olanın", "parasını alır."],
         kart=["Sen en çok hangi duyguya yenik düşüyorsun? Yorumlara yaz 👇".replace(" 👇", "")], son=True),
]


def ciz(d, t, s, hh, y0, sayfa=None, k=1.0):
    """Bir sahneyi çiz. t: animasyon zamanı (statik için büyük), hh: tuval yüksekliği."""
    y = y0
    if sayfa:
        text(d, (W - 80, 70), sayfa, SEMI(36), MUTED, 1, "rm")
    if s["etiket"]:
        f = SEMI(int(44 * k)); tw = d.textlength(s["etiket"], font=f); a = ap(t, .05); eh = int(78 * k)
        if a > 0:
            d.rounded_rectangle([80, y, 80 + tw + 60, y + eh], eh // 2, outline=mix(s["renk"], a), width=4)
        text(d, (110, y + eh // 2), s["etiket"], f, s["renk"], a, "lm")
        y += int(130 * k)
    fb = BOLD(int(k * (112 if len(s["baslik"]) < 3 and max(map(len, s["baslik"])) <= 14 else 92)))
    for i, ln in enumerate(s["baslik"]):
        text(d, (80, y), ln, fb, TXT, ap(t, .2 + i * .15), "la")
        y += int(fb.size * 1.12)
    if s.get("alt"):
        y += 10
        text(d, (80, y), s["alt"], SEMI(int(48 * k)), s["renk"], ap(t, .6), "la")
        y += int(80 * k)
    y += int(50 * k)
    if s.get("son"):
        y = kartlar(d, t, s["kart"], y, [s["renk"]], bas=1.0, ara=.5, boy=int(50 * k))
        text(d, (W // 2, y + int(50 * k)), "Kaydet, takip et", BOLD(int(60 * k)), ACC, ap(t, 1.6), "mm")
        text(d, (W // 2, y + int(130 * k)), "Yatırım tavsiyesi değildir.", SEMI(int(40 * k)), GOLD, ap(t, 1.8), "mm")
        return y + int(160 * k)
    return kartlar(d, t, s["kart"], y, [s["renk"]], bas=.9, ara=.6, boy=int(50 * k))


def sahne_fn(s):
    def fn(t, dur):
        im, d = base(UST)
        dd = ImageDraw.Draw(Image.new("RGB", (W, H)))
        h = ciz(dd, 99, s, H, 0, k=1.18)
        ciz(d, t, s, H, max(220, (H - h) // 2 - 30), k=1.18)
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
        h = ciz(dd, 99, s, CH, 0, k=.86)
        ciz(d, 99, s, CH, max(150, (CH - h) // 2 - 10), sayfa=f"{i + 1}/{len(S)}", k=.86)
        alt = "Kaydır →" if i < len(S) - 1 else ""
        text(d, (80, CH - 80), "X: Volkan_K0CABAS", SEMI(36), MUTED, 1, "lm")
        if alt:
            text(d, (W - 80, CH - 80), alt, SEMI(40), ACC, 1, "rm")
        p = os.path.join(klasor, f"psikoloji-{i + 1:02d}.png"); marka(im, kose=(W - 80 - 75 - 170, 44, 170)).save(p); out.append(p)
    return out


if __name__ == "__main__":
    video, klasor = sys.argv[1], sys.argv[2]
    carousel(klasor)
    sureler = [5.5, 6, 5.5, 5.5, 5, 5, 5, 5, 6.5]
    render([(sahne_fn(s), sureler[i]) for i, s in enumerate(S)], video, onizleme=len(sys.argv) > 3)

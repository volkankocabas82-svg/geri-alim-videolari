"""BIST kurum hacim analizi (iDeal 'BIST Hacim' ekranı) görselleri.

Kullanım:
  python3 kurum_hacim.py veri.json KLASOR            -> KLASOR/kurum-hacim-1.png, -2.png (1080x1350)
  python3 kurum_hacim.py veri.json KLASOR --video    -> ayrıca KLASOR/kurum-hacim.mp4 (1080x1920, ~14 sn, Shorts için)

veri.json (tutarlar TL, ondalık noktalı sayılar; yüzdeler 0-100):
{
  "tarih": "2026-12-10", "saat": "13:00", "tur": "seans içi" | "gün sonu",
  "alici_ilk5": 1480778061, "satici_ilk5": 1969543740, "fark": -488765679, "bist_toplam": 166235199190,
  "alicilar":  [["Global", 489156466, 20.57], ... 5 satır],
  "saticilar": [["Bank of America", 842296954, 35.42], ... 5 satır],
  "kurum": "Bank of America", "kurum_net": -842296954, "kurum_kz": 48096599,
  "alinan":  [["TOASO", 171516523, 15.06, 270.8063], ... 5 satır],   # kod, net alış TL, yüzde, ort. maliyet
  "satilan": [["ISCTR", 286836907, 14.47, 11.1304], ... 5 satır],
  "ozet": "Bankalardan çıkış, Koç grubu ve telekoma giriş"           # veriden tek satır, ≤48 karakter
}
"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from ortak import *

V = json.load(open(sys.argv[1], encoding="utf-8"))
KL = sys.argv[2]; os.makedirs(KL, exist_ok=True)
CH = 1350
TARIH = tarih_metni(V["tarih"])
KAYNAK = f"Kaynak: {V['tur']}, {TARIH} {V['saat']}"
mn = lambda x: tr(abs(x) / 1e6, 1)


def sayfa(n, baslik, alt):
    im = Image.new("RGB", (W, CH), BG); d = ImageDraw.Draw(im); d.rectangle([0, 0, W, 10], fill=ACC)
    text(d, (60, 60), "BIST KURUM HACİM ANALİZİ", SEMI(34), ACC, 1, "la")
    text(d, (W - 60, 60), f"{n}/2", SEMI(34), MUTED, 1, "ra")
    text(d, (60, 115), baslik, BOLD(64 if len(baslik) <= 26 else 54), TXT, 1, "la")
    text(d, (60, 200), alt, SEMI(36), MUTED, 1, "la")
    text(d, (60, CH - 45), KAYNAK, REG(28), MUTED, 1, "lm")
    text(d, (W - 60, CH - 45), "X: Volkan_K0CABAS", SEMI(28), MUTED, 1, "rm")
    return im, d


def bar(d, y, ad, deger, pct_, mx, renk_):
    x0, w, h = 60, W - 120, 64
    d.rounded_rectangle([x0, y, x0 + w, y + h], 16, fill=CARD)
    bw = int((w - 20) * abs(deger) / mx)
    d.rounded_rectangle([x0 + 10, y + h - 14, x0 + 10 + max(bw, 16), y + h - 6], 4, fill=renk_)
    text(d, (x0 + 24, y + 26), ad[:22], SEMI(36), TXT, 1, "lm")
    text(d, (x0 + w - 24, y + 26), f"{mn(deger)} mn TL · %{tr(pct_, 1)}", SEMI(34), renk_, 1, "rm")


# Sayfa 1
im, d = sayfa(1, "Kim aldı, kim sattı?", "Net alıcı ve net satıcı ilk 5 kurum")
mx = max(abs(r[1]) for r in V["alicilar"] + V["saticilar"])
text(d, (60, 280), "NET ALICILAR", BOLD(36), GRN, 1, "la")
text(d, (W - 60, 280), f"İlk 5: {tr(V['alici_ilk5'] / 1e6, 1)} mn TL", SEMI(32), GRN, 1, "ra")
for i, (a, v, p) in enumerate(V["alicilar"][:5]):
    bar(d, 330 + i * 76, a, v, p, mx, GRN)
text(d, (60, 730), "NET SATICILAR", BOLD(36), RED, 1, "la")
text(d, (W - 60, 730), f"İlk 5: {tr(V['satici_ilk5'] / 1e6, 1)} mn TL", SEMI(32), RED, 1, "ra")
for i, (a, v, p) in enumerate(V["saticilar"][:5]):
    bar(d, 780 + i * 76, a, v, p, mx, RED)
d.rounded_rectangle([60, 1160, W - 60, 1240], 20, fill=CARD, outline=GOLD, width=3)
isaret = "−" if V["fark"] < 0 else "+"
text(d, (W // 2, 1200), f"Net fark: {isaret}{mn(V['fark'])} mn TL · BIST hacmi {tr(V['bist_toplam'] / 1e9, 1)} mlr TL",
     SEMI(34), GOLD, 1, "mm")
marka(im, kose=(W - 60 - 60 - 165, 52, 165)).save(os.path.join(KL, "kurum-hacim-1.png"))

# Sayfa 2
yon = "net satıcısı" if V["kurum_net"] < 0 else "net alıcısı"
sira = "en büyük " if (V["saticilar"] and V["saticilar"][0][0] == V["kurum"]) or (V["alicilar"] and V["alicilar"][0][0] == V["kurum"]) else ""
im, d = sayfa(2, f"{V['kurum']} ne yaptı?",
              f"Günün {sira}{yon}: {'−' if V['kurum_net'] < 0 else '+'}{mn(V['kurum_net'])} mn TL")


def tablo(y, baslik, renk_, rows):
    text(d, (60, y), baslik, BOLD(38), renk_, 1, "la")
    text(d, (W - 60, y + 6), "Net tutar · ort. maliyet", SEMI(28), MUTED, 1, "ra")
    mx = max(abs(r[1]) for r in rows)
    for i, (k, v, p, m) in enumerate(rows[:5]):
        yy = y + 56 + i * 76; d.rounded_rectangle([60, yy, W - 60, yy + 66], 16, fill=CARD)
        bw = int((W - 140) * abs(v) / mx); d.rounded_rectangle([70, yy + 56, 70 + bw, yy + 62], 3, fill=renk_)
        text(d, (90, yy + 28), k, BOLD(38), TXT, 1, "lm")
        text(d, (W - 90, yy + 28), f"{mn(v)} mn TL · {tr(m, 2)} TL", SEMI(32), renk_, 1, "rm")


tablo(280, "EN ÇOK ALDIKLARI", GRN, V["alinan"])
tablo(728, "EN ÇOK SATTIKLARI", RED, V["satilan"])
d.rounded_rectangle([60, 1168, W - 60, 1262], 20, fill=CARD, outline=GOLD, width=3)
text(d, (W // 2, 1199), V.get("ozet", "")[:52], SEMI(34), GOLD, 1, "mm")
kz = V.get("kurum_kz")
if kz is not None:
    text(d, (W // 2, 1236), f"{'Gün içi' if V['tur'] == 'seans içi' else 'Günlük'} K/Z: {'+' if kz >= 0 else '−'}{mn(kz)} mn TL",
         SEMI(30), MUTED, 1, "mm")
marka(im, kose=(W - 60 - 60 - 165, 52, 165)).save(os.path.join(KL, "kurum-hacim-2.png"))

# Shorts videosu: iki sayfa, dikey çerçevede, yumuşak geçişle
if "--video" in sys.argv:
    def kare(png):
        c = Image.new("RGB", (W, H), BG); dd = ImageDraw.Draw(c); dd.rectangle([0, 0, W, 10], fill=ACC)
        c.paste(Image.open(png).convert("RGB"), (0, (H - CH) // 2))
        text(dd, (W // 2, 170), f"{TARIH} · {V['saat']}", SEMI(44), MUTED, 1, "mm")
        text(dd, (W // 2, H - 150), "Her iş günü takip et · Yatırım tavsiyesi değildir", SEMI(36), GOLD, 1, "mm")
        return c
    tmp = os.path.join(KL, "_v"); os.makedirs(tmp, exist_ok=True)
    for i in (1, 2):
        kare(os.path.join(KL, f"kurum-hacim-{i}.png")).save(os.path.join(tmp, f"k{i}.png"))
    out = os.path.join(KL, "kurum-hacim.mp4")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y",
                    "-framerate", "30", "-loop", "1", "-t", "7", "-i", os.path.join(tmp, "k1.png"),
                    "-framerate", "30", "-loop", "1", "-t", "7.5", "-i", os.path.join(tmp, "k2.png"),
                    "-f", "lavfi", "-t", "14", "-i", "anullsrc=r=44100:cl=stereo",
                    "-filter_complex", "[0:v]fade=t=in:st=0:d=0.4[a];[1:v]fade=t=out:st=7:d=0.5[b];"
                    "[a][b]xfade=transition=fade:duration=0.5:offset=6.5,format=yuv420p[v]",
                    "-map", "[v]", "-map", "2:a", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast",
                    "-c:a", "aac", "-shortest", "-movflags", "+faststart", out], check=True)
    print("video:", out)
print("sayfalar:", KL)

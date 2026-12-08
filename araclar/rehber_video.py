"""Borsa Hayatta Kalma Rehberi: seslendirmeli dikey video (görsel kaydırma + altyazı)."""
import sys, os, subprocess
from PIL import Image, ImageDraw
from ortak import *

UP = "/mnt/user-data/uploads/"
GORSELLER = ["9323ffa8", "7fbe8b8a", "00ca2a50", "71eed054", "80239301", "c12d0750", "bafb05c9", "7298fe57", "dac1bfc8"]
BASLIK = ["Borsa bir oyun parkı değil", "Umut bir strateji değildir", "\"Tüyo\" tuzağı", "İşlem mi, kumar mı?",
          "Egonu kapıda bırak", "BİST mayın tarlası", "Enflasyon ve dolar körlüğü", "\"Düştükçe alırım\" sarmalı",
          "Duygu yok, sistem var"]
RENK = [ACC, RED, RED, GOLD, RED, ORG, ORG, RED, GRN]
SINIR = [0, 12.3, 24.0, 34.4, 43.6, 55.9, 63.1, 73.3, 80.9, 97.5]

# (baş, son, [cümleler]) — bir konuşma parçası içinde cümleler uzunluğa göre paylaştırılır
PARCA = [
    (1.4, 11.8, ["Borsa bir oyun parkı değil.", "Duygusuz profesyonellerin, acemilerin parasını topladığı bir savaş alanı.",
                 "Çoğumuz borsada değil, kendi egomuzun altında eziliyoruz."]),
    (12.77, 18.36, ["\"Zarardayım ama elbet döner\" dediğin an,", "yatırımcı olmaktan çıkıp kurban olursun."]),
    (19.18, 20.19, ["O köprünün adı umut."]),
    (20.60, 23.39, ["Ve stop noktaların kırıldığı an, o köprü çöker."]),
    (24.50, 26.62, ["Neden aldığın hisse hep elinde kalıyor?"]),
    (27.30, 29.45, ["Çünkü çoğu zaman fırsatı değerlendirmiyorsun;"]),
    (30.49, 33.89, ["profesyonellerin maldan çıkması için gereken alıcı oluyorsun."]),
    (34.94, 38.65, ["Plansız alım-satım işlem değil, kumardır."]),
    (39.40, 43.09, ["Bu farkı görmediğin sürece piyasaya bağış yapmaya devam edersin."]),
    (44.22, 47.95, ["Borsadaki en pahalı hobi, haklı çıkmaya çalışmaktır."]),
    (48.97, 55.50, ["Piyasa tersine gittiğinde \"manipülasyon\" demek kolay.", "Asıl soru şu: Egon mu büyük, cüzdanın mı?"]),
    (56.30, 62.64, ["Burası Borsa İstanbul.", "Burada sadece fiyatlar değil, sabrın ve dikkatin de test edilir."]),
    (63.55, 72.49, ["Portföyün yeşil diye kendini şampiyon sanma.", "Türk lirası bazında kazandığını düşünürken,",
                    "enflasyona ve dolara karşı kaybediyor olabilirsin."]),
    (74.15, 77.41, ["\"Düştükçe alırım\" bir strateji değil."]),
    (78.22, 80.04, ["Düşen bıçağı çıplak elle tutmaktır."]),
    (81.67, 90.02, ["Artık gerçekleri biliyorsun.", "Savaş bitti, şimdi inşa vakti.",
                    "Planını yap, stopunu koy, duygularını masadan kaldır."]),
    (91.38, 95.65, ["Bu videoyu kaydet, ihtiyacın olduğunda tekrar izle.", "Takipte kal."]),
]
CUES = []
for b, s, cs in PARCA:
    top = sum(len(c) for c in cs); t = b
    for c in cs:
        d = (s - b) * len(c) / top; CUES.append((t, t + d + 0.25, c)); t += d

BANT_Y, BANT_H = 400, 820


def hazirla(i):
    return Image.open(UP + GORSELLER[i] + "-image.png").convert("RGB")


def sahne(i):
    img = hazirla(i); b0, b1 = SINIR[i], SINIR[i + 1]; dur = b1 - b0
    VW, VH = W - 60, BANT_H if i else 900
    z0 = VW / img.width; z1 = max(z0, VH / img.height)
    def fn(t, _):
        T = b0 + t
        im, d = base("Borsada Hayatta Kalma Rehberi")
        text(d, (W // 2, 205), f"{i + 1} / 9", SEMI(40), RENK[i], 1, "mm")
        text(d, (W // 2, 295), BASLIK[i], BOLD(72 if len(BASLIK[i]) < 24 else 62), TXT, ap(t, .05, .4), "mm")
        # önce görselin tamamı, sonra yakınlaşıp soldan sağa kaydırma
        a1, a2 = dur * .28, dur * .42
        if t < a1: z, cx = z0, img.width / 2
        elif t < a2:
            q = ease((t - a1) / (a2 - a1)); z = z0 + (z1 - z0) * q
            cx = img.width / 2 + (VW / (2 * z1) - img.width / 2) * q
        else:
            q = (t - a2) / max(.1, dur - a2 - .5); q = min(1, q); q = q * q * (3 - 2 * q); z = z1
            cx = VW / (2 * z1) + (img.width - VW / z1) * q
        sw = min(img.width, VW / z); sh = min(img.height, VH / z)
        x0 = max(0, min(img.width - sw, cx - sw / 2)); y0 = (img.height - sh) / 2
        parca = img.crop((int(x0), int(y0), int(x0 + sw), int(y0 + sh))).resize((int(sw * z), int(sh * z)), Image.BILINEAR)
        y = BANT_Y + (BANT_H - parca.height) // 2 + (40 if i == 0 else 0)
        im.paste(parca, ((W - parca.width) // 2, y)); h = parca.height
        d.rectangle([(W - parca.width) // 2 - 2, y - 2, (W + parca.width) // 2 + 1, y + h + 1], outline=LINE, width=3)
        # altyazı
        for a, s, c in CUES:
            if a <= T < s:
                f = BOLD(60); sat = wrap(d, c, f, W - 160)
                yy = 1480 - (len(sat) - 1) * 40
                for k, ln in enumerate(sat):
                    text(d, (W // 2, yy + k * 80), ln, f, TXT, 1, "mm")
                break
        if T > 95.9:
            text(d, (W // 2, 1650), "Takip et • Kaydet", BOLD(56), ACC, ap(T, 95.9, .4), "mm")
        return fade(im, t, dur, .25) if i in (0, 8) else (im if t > .25 else Image.blend(Image.new("RGB", (W, H), BG), im, max(.35, t / .25)))
    return fn, dur


if __name__ == "__main__":
    cikti = sys.argv[1]; on = len(sys.argv) > 2
    render([sahne(i) for i in range(9)], cikti + ".sessiz.mp4", onizleme=on)
    if not on:
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", cikti + ".sessiz.mp4", "-i", "/home/claude/hr/ses.wav",
                        "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-af", "highpass=f=80,afftdn=nf=-25,loudnorm=I=-15:TP=-1.5:LRA=11,apad",
                        "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", cikti], check=True)
        os.remove(cikti + ".sessiz.mp4")

"""Instagram Reels videolari icin ortak cizim ve kodlama araclari (1080x1920, 30 fps)."""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
_F = "/usr/share/fonts/opentype/inter/"
def _font(name, size):
    try:
        return ImageFont.truetype(_F + name, size)
    except OSError:
        return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size)
BOLD = lambda s: _font("InterDisplay-Bold.otf", s)
SEMI = lambda s: _font("Inter-SemiBold.otf", s)
REG = lambda s: _font("Inter-Regular.otf", s)

TEMA = os.environ.get("TEMA", "koyu")  # "koyu" (varsayılan) ya da "acik"; yalnız sosyal medya görselleri için
if TEMA == "acik":
    BG = (246, 248, 251); CARD = (255, 255, 255); LINE = (223, 228, 236)
    TXT = (15, 23, 42); MUTED = (100, 116, 139); ACC = (29, 98, 214)
    GRN = (21, 150, 90); RED = (214, 48, 49); GOLD = (196, 132, 0); ORG = (217, 102, 18)
else:
    BG = (11, 17, 32); CARD = (21, 30, 52); LINE = (40, 54, 86)
    TXT = (240, 244, 252); MUTED = (148, 163, 190); ACC = (59, 151, 255)
    GRN = (52, 211, 153); RED = (248, 113, 113); GOLD = (251, 191, 36); ORG = (251, 146, 60)
HANDLE = "@Volkan_K0CABAS"
AYLAR = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık']
GUNLER = ['Pazartesi', 'Salı', 'Çarşamba', 'Perşembe', 'Cuma', 'Cumartesi', 'Pazar']


_LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gorseller", "logo")
_logo_onbellek = {}


def _logo(ad, w, opak):
    k = (ad, w, round(opak, 3))
    if k not in _logo_onbellek:
        l = Image.open(os.path.join(_LOGO, ad + ".png")).convert("RGBA")
        l = l.resize((w, round(l.height * w / l.width)), Image.LANCZOS)
        if opak < 1:
            l.putalpha(l.split()[3].point(lambda v: int(v * opak)))
        _logo_onbellek[k] = l
    return _logo_onbellek[k]


def marka(im, kose=None, filigran=True, acik=None):
    """Yatırım Enstitüsü logosu: ortada silik filigran + üst köşede logo (12 Aralık 2026 kararı).
    kose: (x, y, genislik) sağ-üst köşe logosunun sol-üst noktası ve genişliği; None = sağ üst otomatik;
    False = köşe logosu yok. acik: zemin açık mı (None = sol üst pikselden anla). Aynı nesneyi döndürür."""
    Wi, Hi = im.size
    if acik is None:
        acik = sum(im.convert("RGB").getpixel((5, Hi // 2))) > 450
    rgba = im.convert("RGBA")
    if filigran:
        if acik:
            l = _logo("logo_renkli", int(Wi * 0.53), 0.07)
        else:
            l = _logo("isaret_beyaz", int(min(Wi, Hi) * 0.55), 0.06)
        rgba.alpha_composite(l, ((Wi - l.width) // 2, (Hi - l.height) // 2))
    if kose is not False:
        if kose is None:
            w = int(Wi * 0.17); kose = (Wi - w - int(Wi * 0.045), int(Wi * 0.03), w)
        x, y, w = kose
        l = _logo("logo_renkli" if acik else "logo_beyaz", int(w), 1.0 if acik else 0.9)
        rgba.alpha_composite(l, (int(x), int(y)))
    out = rgba.convert(im.mode if im.mode in ("RGB", "RGBA") else "RGB")
    if out.mode == im.mode and out.size == im.size:
        im.paste(out)
        return im
    return out


def tarih_metni(iso, gun=False):
    import datetime
    d = datetime.date.fromisoformat(iso)
    s = f"{d.day} {AYLAR[d.month - 1]} {d.year}"
    return s + (f" · {GUNLER[d.weekday()]}" if gun else "")


def tr(n, dec=0):
    s = f"{n:,.{dec}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def pct(n):
    return ("+" if n > 0 else "−" if n < 0 else "") + "%" + tr(abs(n), 2)


def renk(n):
    return GRN if n > 0 else RED if n < 0 else MUTED


def ease(x):
    x = max(0, min(1, x)); return 1 - (1 - x) ** 3


def ap(t, start, dur=0.5):
    return ease((t - start) / dur)


def mix(c, a):
    return tuple(int(BG[i] + (c[i] - BG[i]) * a) for i in range(3))


def text(d, xy, s, f, fill, a=1.0, anchor="la"):
    if a <= 0:
        return
    d.text((xy[0], xy[1] + (1 - a) * 40), s, font=f, fill=mix(fill, a), anchor=anchor)


def base(ust_baslik):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 12], fill=ACC)
    text(d, (W // 2, 120), ust_baslik, SEMI(36), MUTED, 1, "mm")
    text(d, (W // 2, H - 110), HANDLE, SEMI(40), MUTED, 1, "mm")
    return im, d


def fade(im, t, dur, fo=0.4):
    a = min(1, (dur - t) / fo, t / 0.25)
    return im if a >= 1 else Image.blend(Image.new("RGB", (W, H), BG), im, max(0, a))


def wrap(d, s, f, maxw):
    out, cur = [], ""
    for w in s.split():
        tst = (cur + " " + w).strip()
        if d.textlength(tst, font=f) <= maxw:
            cur = tst
        else:
            out.append(cur); cur = w
    out.append(cur); return out


def kartlar(d, t, maddeler, y, renkler, bas=0.5, ara=1.6, boy=52):
    """Sol kenarı renkli, kelime kaydırmalı metin kartları."""
    for j, p in enumerate(maddeler):
        a = ap(t, bas + j * ara, .6)
        lines = wrap(d, p, SEMI(boy), W - 230); h = len(lines) * int(boy * 1.38) + 70
        if a > 0:
            d.rounded_rectangle([70, y, W - 70, y + h], 26, fill=mix(CARD, a))
            d.rectangle([70, y + 28, 82, y + h - 28], fill=mix(renkler[j % len(renkler)], a))
        for k, ln in enumerate(lines):
            text(d, (120, y + 35 + k * int(boy * 1.38)), ln, SEMI(boy), TXT, a)
        y += h + 40
    return y


def _sigdir(d, s, boyut, maxw, f=BOLD):
    while boyut > 40 and d.textlength(s, font=f(boyut)) > maxw:
        boyut -= 4
    return f(boyut), boyut


def kanca(ust, ust_satir, buyuk, vurgu, alt, vurgu_renk=TXT):
    """Açılış sahnesi (20 Aralık 2026): videonun İLK KARESİ boş ekran ya da başlık kartı değil, günün çarpıcı
    rakamı olur; Reels/TikTok/Shorts'ta kaydırıp geçen kişi ilk anda rakamı görür. Giriş animasyonu yok
    (t=0'da her şey ekranda), yalnız sonda kısa geçiş var.
    ust_satir: küçük üst satır (tarih vb.), buyuk: 1-2 kısa satır (ör. ["61 şirket", "kendi hissesini aldı"]),
    vurgu: büyük renkli rakam (ör. "1,6 mlr TL"), alt: açıklama metni ya da satır listesi."""
    def fn(t, dur):
        im, d = base(ust)
        text(d, (W // 2, 520), ust_satir, SEMI(46), ACC, 1, "mm")
        y = 700
        for ln in buyuk:
            f, b = _sigdir(d, ln, 118, W - 140)
            text(d, (W // 2, y), ln, f, TXT, 1, "mm"); y += int(b * 1.2)
        f, b = _sigdir(d, vurgu, 190, W - 120)
        y += int(b * 0.45)
        text(d, (W // 2, y), vurgu, f, vurgu_renk, 1, "mm"); y += int(b * 0.95)
        for parca in ([alt] if isinstance(alt, str) else alt):
            for ln in wrap(d, parca, SEMI(50), W - 160)[:2]:
                text(d, (W // 2, y), ln, SEMI(50), MUTED, 1, "mm"); y += 68
        a = min(1, (dur - t) / 0.35)
        return im if a >= 1 else Image.blend(Image.new("RGB", (W, H), BG), im, max(0, a))
    return fn


def kapanis(ust, seri_adi, dur_fo=0.6):
    def fn(t, dur):
        im, d = base(ust)
        text(d, (W // 2, 660), "Her iş günü", SEMI(56), MUTED, ap(t, .1), "mm")
        f = BOLD(96 if len(seri_adi) < 18 else 80)
        text(d, (W // 2, 780), seri_adi, f, TXT, ap(t, .25), "mm")
        text(d, (W // 2, 1000), "Takip et", SEMI(56), MUTED, ap(t, .6), "mm")
        text(d, (W // 2, 1100), HANDLE, BOLD(84), ACC, ap(t, .75), "mm")
        text(d, (W // 2, 1480), "Yatırım tavsiyesi değildir.", SEMI(42), GOLD, ap(t, 1.1), "mm")
        return fade(im, t, dur, dur_fo)
    return fn


def render(sahneler, cikti, onizleme=False, klasor=None, logo=True):
    """sahneler: [(fn(t, dur) -> Image, sure_sn)]. Her sahne ayri dosya, sonra -c copy ile birlestirilir.
    logo=True: her kareye marka() (filigran + sag ust logo) eklenir."""
    if logo:
        sahneler = [((lambda f: (lambda t, d: marka(f(t, d))))(fn), dur) for fn, dur in sahneler]
    klasor = klasor or os.path.splitext(cikti)[0] + "_sahneler"
    os.makedirs(klasor, exist_ok=True)
    if onizleme:
        for i, (fn, dur) in enumerate(sahneler):
            fn(dur - 0.8, dur).save(os.path.join(klasor, f"onizleme_{i:02d}.png"))
        return klasor
    liste = []
    for i, (fn, dur) in enumerate(sahneler):
        son = os.path.join(klasor, f"sahne_{i:02d}.mp4"); tmp = son[:-4] + ".tmp.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                              "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18",
                              "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
        for k in range(int(round(dur * FPS))):
            p.stdin.write(fn(k / FPS, dur).tobytes())
        p.stdin.close()
        if p.wait() != 0:
            sys.exit(f"sahne {i} kodlanamadi")
        os.replace(tmp, son); liste.append(os.path.abspath(son))
    lst = os.path.join(klasor, "liste.txt")
    open(lst, "w").write("".join(f"file '{x}'\n" for x in liste))
    tmp = cikti + ".tmp.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-c", "copy", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, cikti)
    return cikti

"""X (Twitter) sabah flood'u için yatay görseller (1600x900, 16:9). 20 Aralık 2026.

Kullanım: python3 x_sabah.py veri.json KLASOR
veri.json:
{"tarih": "2026-12-21",
 "kartlar": [
   {"ad": "yurtdisi", "tur": "tablo", "baslik": "Yurt Dışı Piyasalar", "alt": "21 Aralık 2026 · sabah",
    "kolonlar": ["Gösterge", "Son", "Değişim"], "hizala": ["l", "r", "r"],
    "satirlar": [["S&P 500", "6.812,4", "+%0,42"], ...],          # metin olarak, Türk biçiminde
    "renk_kolon": 2},                                              # + yeşil, − kırmızı boyanacak kolon (isteğe bağlı)
   {"ad": "teminat", "tur": "cizgi", "baslik": "VİOP Teminat Tamamlama Çağrısı", "alt": "Son 60 işlem günü, milyon TL",
    "etiketler": ["22 Eyl", ...], "degerler": [291.4, ...], "referans": 291.0, "referans_ad": "60 gün medyanı"},
   {"ad": "kap", "tur": "liste", "baslik": "Önemli KAP Bildirimleri", "alt": "...",
    "maddeler": [["OZKGY", "Bağlı ortaklığın 3,2 mlr TL bedelli artırımına katılacak"], ...]}
 ]}
Her kart KLASOR/<sıra>-<ad>.png olarak yazılır. Satır sayısı çoksa yazı küçülür; en fazla 14 satır/madde çizilir.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from ortak import BOLD, SEMI, REG, BG, CARD, LINE, TXT, MUTED, ACC, GRN, RED, HANDLE, marka, wrap, _sigdir

XW, XH = 1600, 900
PAD = 60


def zemin(baslik, alt):
    im = Image.new("RGB", (XW, XH), BG); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, XW, 8], fill=ACC)
    f, _ = _sigdir(d, baslik, 56, XW - 2 * PAD - 260)
    d.text((PAD, 50), baslik, font=f, fill=TXT)
    if alt:
        d.text((PAD, 122), alt, font=SEMI(28), fill=MUTED)
    d.text((XW - PAD, XH - 40), HANDLE, font=SEMI(24), fill=MUTED, anchor="rm")
    return im, d


def isaret_rengi(s):
    s = str(s).strip()
    if s.startswith("+") or s.startswith("▲"):
        return GRN
    if s.startswith("−") or s.startswith("-") or s.startswith("▼"):
        return RED
    return TXT


def tablo(k):
    im, d = zemin(k["baslik"], k.get("alt", ""))
    kol = k["kolonlar"]; satir = k["satirlar"][:14]; hz = k.get("hizala", ["l"] + ["r"] * (len(kol) - 1))
    y0 = 185; alan = XH - y0 - 80
    rh = min(64, alan // (len(satir) + 1)); fs = max(20, min(32, int(rh * 0.5)))
    # kolon genişlikleri: metin uzunluğuna göre
    olc = [max([d.textlength(str(r[i]), font=SEMI(fs)) for r in satir] + [d.textlength(kol[i], font=SEMI(fs - 4))]) + 40
           for i in range(len(kol))]
    toplam = sum(olc); olc = [w * (XW - 2 * PAD) / toplam for w in olc]
    xs = [PAD + sum(olc[:i]) for i in range(len(kol))]
    d.rounded_rectangle([PAD - 10, y0, XW - PAD + 10, y0 + rh * (len(satir) + 1) + 10], 18, fill=CARD)
    for i, h in enumerate(kol):
        x = xs[i] + 14 if hz[i] == "l" else xs[i] + olc[i] - 14
        d.text((x, y0 + rh // 2 + 5), h.upper(), font=SEMI(fs - 8), fill=MUTED, anchor="lm" if hz[i] == "l" else "rm")
    for j, r in enumerate(satir):
        y = y0 + rh * (j + 1) + 5
        d.line([PAD, y, XW - PAD, y], fill=LINE, width=1)
        for i, v in enumerate(r):
            c = isaret_rengi(v) if i == k.get("renk_kolon", -1) else (TXT if i == 0 else TXT)
            f = BOLD(fs) if i == 0 else SEMI(fs)
            x = xs[i] + 14 if hz[i] == "l" else xs[i] + olc[i] - 14
            d.text((x, y + rh // 2), str(v), font=f, fill=c, anchor="lm" if hz[i] == "l" else "rm")
    return im


def liste(k):
    im, d = zemin(k["baslik"], k.get("alt", ""))
    m = k["maddeler"][:14]; y = 190; alan = XH - y - 80
    fs = 30 if len(m) <= 7 else 26 if len(m) <= 10 else 22
    satirlar = []
    for kod, metin in m:
        ln = wrap(d, metin, REG(fs), XW - 2 * PAD - 230)
        satirlar.append((kod, ln[:2]))
    gerek = sum(len(l) * int(fs * 1.3) + 18 for _, l in satirlar)
    if gerek > alan:
        fs = max(18, int(fs * alan / gerek))
    for kod, ln in satirlar:
        d.rounded_rectangle([PAD, y + 4, PAD + 170, y + int(fs * 1.25) + 4], 10, fill=CARD)
        d.text((PAD + 85, y + 4 + int(fs * 1.25) // 2), kod, font=BOLD(fs - 2), fill=ACC, anchor="mm")
        for t, s in enumerate(ln):
            d.text((PAD + 200, y + t * int(fs * 1.3)), s, font=REG(fs), fill=TXT)
        y += len(ln) * int(fs * 1.3) + 18
    return im


def cizgi(k):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    im, d = zemin(k["baslik"], k.get("alt", ""))
    for p in ["/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"]:
        try:
            font_manager.fontManager.addfont(p); plt.rcParams["font.family"] = font_manager.FontProperties(fname=p).get_name()
        except Exception:
            pass
    rgb = lambda c: tuple(v / 255 for v in c)
    fig = plt.figure(figsize=(14.8, 6.6), dpi=100); fig.patch.set_facecolor(rgb(BG))
    ax = fig.add_axes([0.06, 0.16, 0.9, 0.8]); ax.set_facecolor(rgb(BG))
    e, v = k["etiketler"], k["degerler"]; n = len(v)
    ax.plot(range(n), v, color=rgb(ACC), lw=2.6, marker="o", ms=3.5)
    if k.get("referans") is not None:
        ax.axhline(k["referans"], color=rgb(MUTED), ls="--", lw=1.4)
        ax.text(0, k["referans"], f"  {k.get('referans_ad', '')}: {k['referans']:,.0f}".replace(",", "."), color=rgb(MUTED),
                va="bottom", fontsize=13)
    ax.annotate(f"{v[-1]:,.0f}".replace(",", "."), (n - 1, v[-1]), xytext=(8, 10), textcoords="offset points",
                color=rgb(TXT), fontsize=16, fontweight="bold")
    adim = max(1, n // 12)
    ax.set_xticks(range(0, n, adim)); ax.set_xticklabels(e[::adim], color=rgb(MUTED), fontsize=12)
    ax.tick_params(axis="y", colors=rgb(MUTED), labelsize=12)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, _: f"{x:,.0f}".replace(",", ".")))
    for s in ax.spines.values():
        s.set_visible(False)
    ax.grid(axis="y", color=rgb(LINE), lw=0.8); ax.set_ylim(bottom=0)
    tmp = "/tmp/_x_cizgi.png"; fig.savefig(tmp, facecolor=fig.get_facecolor()); plt.close(fig)
    g = Image.open(tmp).convert("RGB"); im.paste(g, (40, 170))
    return im


if __name__ == "__main__":
    V = json.load(open(sys.argv[1], encoding="utf-8")); kl = sys.argv[2]; os.makedirs(kl, exist_ok=True)
    yollar = []
    for i, k in enumerate(V["kartlar"], 1):
        im = {"tablo": tablo, "liste": liste, "cizgi": cizgi}[k["tur"]](k)
        yol = os.path.join(kl, f"{i:02d}-{k['ad']}.png"); marka(im).save(yol); yollar.append(yol)
    print("\n".join(yollar))

"""Günlük Bülten grafikleri (koyu tema, Yatırım Enstitüsü logolu PNG).

Kullanım:
  python3 bulten_grafik.py line "<başlık>" "2 Kas,3 Kas,..." "10961.67,11023.55,..." cikti.png
  python3 bulten_grafik.py bar  "<başlık>" "BIST 100,Bankacılık,..." "-1.98,-1.61,..." cikti.png
"""
import os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ortak import marka

kind, title, labels, vals, out = sys.argv[1], sys.argv[2], sys.argv[3].split(","), [float(v) for v in sys.argv[4].split(",")], sys.argv[5]
BG, GRID, TICK, ACC = "#0d1117", (1, 1, 1, 0.08), "#8b949e", "#58a6ff"
trn = lambda v, k=2: f"{v:,.{k}f}".replace(",", "X").replace(".", ",").replace("X", ".")

plt.rcParams["font.family"] = "DejaVu Sans"
fig, ax = plt.subplots(figsize=(10, 5.625), dpi=120)
fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
for s in ax.spines.values():
    s.set_visible(False)
ax.tick_params(colors=TICK, labelsize=10)
ax.grid(True, color=GRID, linewidth=0.8)
if kind == "line":
    x = range(len(vals))
    ax.plot(x, vals, color=ACC, linewidth=2.5, marker="o", markersize=3)
    ax.fill_between(x, vals, min(vals) - (max(vals) - min(vals)) * 0.08, color=ACC, alpha=0.12)
    ax.set_ylim(min(vals) - (max(vals) - min(vals)) * 0.08, max(vals) + (max(vals) - min(vals)) * 0.12)
    step = max(1, len(labels) // 10)
    ax.set_xticks(list(x)[::step]); ax.set_xticklabels(labels[::step])
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: trn(v, 0)))
else:
    y = list(range(len(vals)))[::-1]
    cols = ["#7ee787" if v >= 0 else "#ff7b72" for v in vals]
    ax.barh(y, vals, color=cols, height=0.62)
    ax.set_yticks(y); ax.set_yticklabels(labels, color="#e6edf3", fontsize=11)
    span = max(abs(v) for v in vals) or 1
    ax.set_xlim(min(0, min(vals)) - span * 0.25, max(0, max(vals)) + span * 0.25)
    for yy, v in zip(y, vals):
        ax.text(v + (span * 0.02 if v >= 0 else -span * 0.02), yy, ("+" if v > 0 else "−" if v < 0 else "") + "%" + trn(abs(v)),
                va="center", ha="left" if v >= 0 else "right", color="#e6edf3", fontsize=10, fontweight="bold")
    ax.axvline(0, color=(1, 1, 1, 0.25), linewidth=1)
    ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: "%" + trn(v, 1).replace("-", "−")))
# başlık solda; sağ üstte logoya yer kalsın
fig.text(0.03, 0.95, title, color=ACC, fontsize=16, fontweight="bold", ha="left", va="top")
fig.subplots_adjust(left=0.1 if kind == "line" else 0.17, right=0.97, top=0.84, bottom=0.1)
fig.savefig(out, facecolor=BG)
im = Image.open(out).convert("RGB")
W = im.width
marka(im, kose=(W - int(W * 0.17) - int(W * 0.025), int(W * 0.018), int(W * 0.17))).save(out)
print(out)

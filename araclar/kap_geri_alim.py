"""KAP 'Payların Geri Alınmasına İlişkin Bildirim' chunk'larından belirli bir günün alımlarını toplar.

Kullanım: python3 kap_geri_alim.py 2026-12-04 cikti.json dosya1.txt [dosya2.txt ...]
Girdi dosyaları: Fintables dokuman_chunk_yukle çıktısı (JSON liste: [{"id":..,"content":..}, ...]).
Çıktı: {"tarih":..., "sirketler":[{"kod","adet","tutar","ort"}...], "uyarilar":[...]} (tutara göre sıralı)
"""
import json, re, sys, datetime

tarih = datetime.date.fromisoformat(sys.argv[1])
desen = re.compile(rf"^0?{tarih.day}[./]{tarih.month:02d}[./]{tarih.year}$")
num = lambda s: float(s.replace('.', '').replace(',', '.'))

agg, uyarilar, gorulen = {}, [], set()
for f in sys.argv[3:]:
    for d in json.load(open(f, encoding="utf-8")):
        c = d["content"]
        if d["id"] in gorulen:
            continue
        gorulen.add(d["id"])
        satirlar = 0
        for line in c.split("\n"):
            cells = [x.strip() for x in line.strip().strip('|').split('|')]
            if len(cells) >= 5 and desen.match(cells[1]):
                kodlar = [x.strip() for x in cells[0].split(',') if re.fullmatch(r'[A-Z0-9]{4,6}', x.strip())]
                if not kodlar:
                    continue
                if re.fullmatch(r'\d{1,2}[./]\d{1,2}[./]\d{4}', cells[2]):
                    continue  # program dönemi satırı (başlangıç|bitiş), işlem değil
                try:
                    q, p = num(cells[2]), num(cells[4])
                except ValueError:
                    continue
                if q <= 0 or p <= 0:
                    continue
                a = agg.setdefault(kodlar[0], [0.0, 0.0]); a[0] += q; a[1] += q * p; satirlar += 1
        if not satirlar and "Geri Alım" in c:
            m = re.search(r'Geri Alım İşlemini Gerçekleştiren Ortaklık \| ([^|]+)', c)
            uyarilar.append(f"{d['id']}: bu tarihli satır yok ({m.group(1).strip() if m else '?'})")

out = [{"kod": k, "adet": int(v[0]), "tutar": round(v[1]), "ort": round(v[1] / v[0], 2)} for k, v in agg.items()]
out.sort(key=lambda o: -o["tutar"])
json.dump({"tarih": sys.argv[1], "sirketler": out, "uyarilar": uyarilar},
          open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{len(out)} şirket, toplam {sum(o['tutar'] for o in out):,.0f} TL")
for o in out[:5]:
    print(o)
for u in uyarilar:
    print("UYARI", u)

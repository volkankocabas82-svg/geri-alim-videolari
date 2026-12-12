import json, re, sys, glob, datetime
num = lambda s: float(s.replace('.', '').replace(',', '.'))
gunler = [datetime.date(2026,12,d) for d in range(7,12)]
desen = {g: re.compile(rf"^0?{g.day}[./]{g.month:02d}[./]{g.year}$") for g in gunler}
# (kod, gun) -> {doc_id: [(q,p),...]}
kayit = {}
seen=set()
for f in sorted(glob.glob(sys.argv[1])):
    for d in json.load(open(f, encoding='utf-8')):
        if d['id'] in seen: continue
        seen.add(d['id'])
        for line in d['content'].split('\n'):
            c=[x.strip() for x in line.strip().strip('|').split('|')]
            if len(c)<5: continue
            for g,ds in desen.items():
                if ds.match(c[1]):
                    kod=[x.strip() for x in c[0].split(',') if re.fullmatch(r'[A-Z0-9]{4,6}',x.strip())]
                    if not kod: break
                    if re.fullmatch(r'\d{1,2}[./]\d{1,2}[./]\d{4}', c[2]): break  # program dönemi satırı (başlangıç|bitiş), işlem değil
                    try: q,p=num(c[2]),num(c[4])
                    except ValueError: break
                    if q>0 and p>0: kayit.setdefault((kod[0],g),{}).setdefault(d['id'],[]).append((q,p))
                    break
agg={}; gunluk={g:0 for g in gunler}; tekrar=0
for (kod,g),docs in kayit.items():
    if len(docs)>1: tekrar+=1
    rows=max(docs.values(), key=len)   # aynı gün birden çok bildirimde varsa tek bildirimi al
    q=sum(r[0] for r in rows); t=sum(r[0]*r[1] for r in rows)
    a=agg.setdefault(kod,{'kod':kod,'adet':0,'tutar':0,'gun':0}); a['adet']+=q; a['tutar']+=t; a['gun']+=1
    gunluk[g]+=t
out=sorted(agg.values(), key=lambda a:-a['tutar'])
for a in out: a['ort']=a['tutar']/a['adet']
json.dump({'sirketler':out,'gunluk':{str(k):v for k,v in gunluk.items()}},open('hafta.json','w'),ensure_ascii=False,indent=1,default=str)
print(len(out),'şirket, toplam',f"{sum(a['tutar'] for a in out):,.0f}", 'tekrarlanan (kod,gün):',tekrar)
for g,v in gunluk.items(): print(g, f"{v:,.0f}")
for a in out[:15]: print(a['kod'],int(a['adet']),f"{a['tutar']:,.0f}",round(a['ort'],2),a['gun'])

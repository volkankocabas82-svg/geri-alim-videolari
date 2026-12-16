import json
PL={'IND':('İndikatör Eğitimleri','PLS_fL7HjSKCA'),'TV':('TradingView Eğitimleri','PLIKbxbjBBYXo'),
'ALG':('iDeal, Matriks ve Algoritmik İşlem','PLNuYAPCs15nA'),'TA':('Temel Analiz','PLWblA83zh4-0'),
'AKD':('Takas ve Alıcı-Satıcı Analizi (AKD)','PLXKE65KCIQgw'),'PD':('Piyasa Değerlendirmeleri (Arşiv)','PLNR8-tKhm628'),
'CAN':('Canlı Eğitim Kayıtları','PLahIKdSpaMNc')}
TAG={'IND':'#borsa #teknikanaliz #indikatör','TV':'#tradingview #borsa #teknikanaliz','ALG':'#algotrade #idealdata #borsa',
'TA':'#temelanaliz #borsa #bist100','AKD':'#takasanalizi #akd #borsa','PD':'#bist100 #borsa #viop','CAN':'#borsaeğitimi #borsa #teknikanaliz'}
V=[
('SqW6Popzy8o','IND','Ichimoku indikatörünün bileşenleri, grafikte nasıl okunduğu ve Ichimoku tabanlı tarama nasıl yapılır, adım adım anlatıyoruz.'),
('fzRgnAPV_98','IND','MACD indikatörü nasıl kullanılır? MACD ve sinyal çizgisi kesişimleri, histogram okuma ve MACD taraması nasıl yapılır.'),
('W1xHDM5_MIM','IND','Parabolic SAR indikatörü ile trend yönü ve iz süren stop seviyelerini belirleme. PSAR grafikte nasıl yorumlanır.'),
('4KRvtYR1x3A','IND','Pivot noktaları nedir, destek ve direnç seviyeleri pivotlarla nasıl hesaplanır ve işlemlerde nasıl kullanılır.'),
('CuHoGGoAr9M','IND','ADX indikatörü ile trendin gücünü ölçmek: ADX, +DI ve -DI çizgileri nasıl okunur ve hangi seviyeler önemlidir.'),
('MeP9JEiGaLs','IND','Bollinger Bandı nedir, bantların daralması ve genişlemesi ne anlatır, fiyatın bantlara temasları nasıl yorumlanır.'),
('JOKcg-t-uHA','IND','Hareketli ortalamalar: basit ve üssel ortalamalar, ortalama kesişimleri ve trend takibinde hareketli ortalama kullanımı.'),
('o-aYW2BOu2Q','IND','Temel indikatörün kullanımı ve grafikte nasıl yorumlandığı üzerine anlatım.'),
('F4PuiNmZoFM','TV','TradingView taraması nasıl yapılır? Temel analiz tarama kriterlerini TradingView üzerinde kurmayı adım adım gösteriyoruz.'),
('m8bE1i-YfE8','TV','Bir hisse grafiği nasıl incelenir? Trend, destek-direnç ve indikatörlerle grafiğe sistemli bakış.'),
('F9c6XKfSgIk','TV','TradingView kullanımı: arayüz, grafik ayarları, çizim araçları ve temel özellikler.'),
('Zq5Jze4EPQg','TV','TradingView alarm kurmak: fiyat ve indikatör alarmları nasıl oluşturulur, bildirimler nasıl ayarlanır.'),
('iOBM9Dt5xpc','TV','TradingView grafiğine indikatör ekleme ve indikatör ayarlarını düzenleme.'),
('I46Qvebft_w','TV','TradingView üzerinde VİOP için 5 ve 10 dakikalık strateji ve kullanılan indikatörler.'),
('g89hQRl1b0w','TV','240 dakikalık (4 saatlik) TradingView stratejisi ve indikatör ayarları.'),
('Z0N1guCG5JQ','TV','TradingView ile gün içi trade: gün içi işlemlerde grafik ve indikatör kullanımı.'),
('pfwh2yytQR8','TV','Canlı işlem (live trade) sırasında kullanılan indikatörler ve ayarları.'),
('KghIIvxcuVk','ALG','Matriks tarama nasıl yapılır? Matriks üzerinde tarama kriterlerini oluşturmayı adım adım anlatıyoruz.'),
('KXJ26_X3Oqk','ALG','Matriks System Tester, indikatör ekleme ve Expert Advisor kullanımı.'),
('FJgfM7ck38g','ALG','iDeal Data sorgu taraması: iDeal üzerinde sorgu ile hisse taraması nasıl yapılır.'),
('ly6gF_DoBp8','ALG','iDeal Data sorgu taraması: iDeal üzerinde sorgu ile hisse taraması nasıl yapılır.'),
('2kXDO8LQ39k','ALG','iDeal Data sorgu taraması: iDeal üzerinde sorgu ile hisse taraması nasıl yapılır.'),
('eTBpwz7v-Ao','ALG','iDeal Data ile 10 dakikalık ve 240 dakikalık strateji kurulumu.'),
('gofRdUhaf3k','ALG','iDeal Data izci strateji: 10 dakikalık periyotta strateji kurulumu.'),
('f26WYePNf4s','ALG','BM Capital tarama robotları ve Nagants Trade ile otomatik işlem.'),
('BQJTUE8qqf0','ALG','Online BM Capital ve Nagants Trade eğitimi.'),
('S7XfvbC4kOI','ALG','Nagants Trade ile sepet oluşturma ve getiri eğrisini inceleme.'),
('b5C0zDQMV88','ALG','Nagants Trade ile sistem tasarlama ve sistemi robota bağlama.'),
('aoC6klVqrFA','ALG','Özel emir tipleri ve otomatik emir kullanımı.'),
('435b8oT1vs8','ALG','TraderTools ile kişiye özel Telegram botu: sinyal ve bildirimleri Telegram üzerinden almak.'),
('D24H7hXq3gU','ALG','Telegram botu kurulumu ve kullanımı: tarama ve sinyal bildirimlerini Telegram üzerinden almak.'),
('IOPGT0aKfCc','TA','Temel analiz nedir, bilanço ve finansal oranlarla şirket nasıl değerlendirilir.'),
('ue95Vn3LxTU','TA','2024 temel analiz puanlama sistemi: şirketleri bilanço verilerine göre puanlama (Zoom eğitimi, 10 Mart 2024).'),
('tFhbGxQ8-Ms','TA','Eğitim setinin içeriği ve nasıl kullanılacağının anlatımı.'),
('do8jpRGq07I','TA','Özkan Filiz eğitim seti tanıtımı.'),
('E2K-AbMdL4M','AKD','Alıcı-satıcı ve takas analizi: aracı kurum dağılımı nasıl okunur, kim alıyor kim satıyor.'),
('4Gj_bPZDRTg','AKD','Alıcı-satıcı analizi: aracı kurum verileriyle hissedeki alım-satım dengesini yorumlama.'),
('5edhcF-hff8','CAN','1 Mart 2026 online eğitiminin tam kaydı.'),
('qzMyp489GgM','PD','9 Mart haftası haftalık piyasa yayını: BIST 100, VİOP ve öne çıkan hisseler.'),
('jsYIv91Y1t0','PD','5 Temmuz 2026 haftalık değerlendirme: BIST 100, VİOP ve piyasa görünümü.'),
('XoFPIO9sv54','PD','5 Ocak 2026 haftalık değerlendirme: BIST 100, VİOP ve piyasa görünümü.'),
('TOspU3cWNKU','PD','Abonelere özel piyasa paylaşımları ve değerlendirme.'),
('I2AAhZ8OTTs','PD','2 Mart 2025 haftalık değerlendirme: BIST 100, VİOP ve piyasa görünümü.'),
('4u40D3nD3OM','PD','1 Aralık 2025 genel piyasa değerlendirmesi.'),
('iFnDp3S29qk','PD','Yatırım Ekseni 6. bölüm: Özkan Filiz ile borsa ve piyasalar üzerine sohbet.'),
('sn3yODZlsHI','PD','23 Şubat 2025 borsa değerlendirmesi.'),
('VlNOtF7MBqg','PD','10 Ocak 2023 genel değerlendirme: BIST 100 endeksi ve VİOP.'),
('AcYPzwx-hAg','PD','15 Aralık 2022 BIST 100 (XU100) endeks değerlendirmesi.'),
('geWXdwjYTx4','PD','8 Ekim BIST 100 (XU100) endeks değerlendirmesi.'),
('Gt3pZf2oZEE','PD','Mayıs 2022 1. hafta endeks değerlendirmesi.'),
('f-VjFxePRnI','PD','20 Haziran 2021 BIST 100 endeksi ve Dow Jones yorumu.'),
('QfIjw3uQu0E','PD','13 Haziran 2021 dolar, ons altın, gümüş, bitcoin, DXY ve Dow Jones yorumu.'),
('hEJJT0Gnqzw','PD','13 Haziran 2021 BIST 100 endeks yorumu.'),
('uU8ZB8adiFQ','PD','6 Haziran 2021 pazar değerlendirmesi.'),
]
out={}
for vid,k,txt in V:
    n,p=PL[k]
    d=(f"{txt}\n\n"
       f"📚 Bu video \"{n}\" listesinde. Serinin tamamı:\nhttps://www.youtube.com/playlist?list={p}\n\n"
       f"🔔 Yeni videolar için abone olun:\nhttps://www.youtube.com/@Yatirim_Enstitusu_?sub_confirmation=1\n\n"
       f"Diğer eğitim listeleri:\n"+"".join(f"▶ {PL[x][0]}: https://www.youtube.com/playlist?list={PL[x][1]}\n" for x in ['IND','TV','ALG','TA'] if x!=k)+
       f"\nYatırım tavsiyesi değildir.\n\n{TAG[k]}")
    assert '<' not in d and '>' not in d and len(d)<5000
    out[vid]=d
json.dump(out,open('desc.json','w'),ensure_ascii=False)
print(len(out)); print(out['SqW6Popzy8o'])

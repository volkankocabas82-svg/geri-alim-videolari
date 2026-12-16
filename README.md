# Instagram Reels videoları

Bu depo, @volkan_kocabas_ Instagram hesabında paylaşılan günlük Reels videolarını ve onları üreten araçları barındırır. Videolar `videolar/` klasöründedir; Buffer bu dosyaları `raw.githubusercontent.com` linkinden çeker.

## Seriler (hafta içi)

| Saat (TSİ) | Seri | Araç | Dosya adı |
|---|---|---|---|
| 08:45 | Pay geri alım raporu (önceki işlem günü) | `araclar/kap_geri_alim.py` + `araclar/geri_alim.py` | `videolar/geri-alim-YYYY-MM-DD.mp4` |
| 09:56 | Kur & Emtia Görünümü | `araclar/kur_emtia.py` | `videolar/kur-emtia-YYYY-MM-DD.mp4` |
| 18:56 | Borsa İstanbul gün sonu | `araclar/gun_sonu.py` | `videolar/gun-sonu-YYYY-MM-DD.mp4` |

Her aracın girdi biçimi dosyanın başındaki açıklamada yazıyor. Hepsi `--onizleme` ile sadece kare çizer, onsuz tam videoyu (1080x1920, 30 fps) üretir. Gerekenler: Python 3 + Pillow, ffmpeg, Inter yazı tipi (yoksa DejaVu kullanılır).

## YouTube hedef kanal (12 Aralık 2026 kararı)
Tüm YouTube yüklemeleri (Shorts ve uzun videolar) **Yatırım Enstitüsü** kanalına gider: YouTube `UCAMnkrv4xSl3NejUXiIIEhg` (@Yatirim_Enstitusu_), Buffer kanal id `6b1d8ba65ead0a865dacb35c`. Eski "Volkan KOCABAŞ" test kanalına (Buffer `6b167ed95ead0a865d424bca`) yükleme yapılmaz. Açıklamalardaki yönlendirmeler aynı kalır (X: Volkan_K0CABAS, Instagram volkan_kocabas_, Telegram t.me/volkan_kocabas). Oynatma listeleri: İndikatör Eğitimleri, TradingView Eğitimleri, TradingView Tarama Serisi, iDeal/Matriks/Algoritmik İşlem, Temel Analiz, Takas ve AKD, Piyasa Değerlendirmeleri (Arşiv), Canlı Eğitim Kayıtları. Studio'ya elle yüklerken 3,8 MB'tan büyük dosyalar raw.githubusercontent URL'sinden sayfa içinde fetch + DataTransfer ile verilir; yükleme bitmeden sekmeden ayrılma.

## Logo (12 Aralık 2026 kararı)
Tüm görsel ve videolarda Yatırım Enstitüsü logosu iki şekilde bulunur: ortada silik filigran (koyu zeminde beyaz işaret %6, açık zeminde renkli logo %7) + sağ üst köşede logo (koyu zeminde beyaz, açık zeminde renkli). `ortak.marka(im, kose=(x, y, genişlik))` ile eklenir; `ortak.render()` her kareye kendiliğinden ekler. Logo dosyaları: gorseller/logo/. Tarayıcıda çizilip Zapier webhook'una giden görseller (sabah/akşam paketleri, öğlen ve 09:40 grafik yorumları) için `araclar/marka_tarayici.js` sekmede bir kez çalıştırılır; webhook'a giden her 'photo' dosyasını gönderimden önce logolar. Günlük bülten grafikleri `araclar/bulten_grafik.py` ile logolu üretilir.

## YouTube uzun video kontrol listesi (10 Aralık 2026 kararı)
Elde tutma verisi (MTF, Trend): izleyicinin yarısı ilk 30-40 sn'de ayrılıyor, kalanlar sonuna kadar izliyor. Bundan sonraki uzun videolarda:
1. Başa 5 sn'lik giriş kartı (ortak.py stili): videonun ne kazandıracağı + "sonunda listeyi göreceksin" vaadi.
2. Açıklamaya bölümler (0:00 Giriş, kriterler, sonuçlar) zaman damgalarıyla.
3. Kapak (araclar tasarımı), "TradingView Tarama Serisi" oynatma listesi (Yatırım Enstitüsü kanalında), çocuklara özel değil, Eğitim kategorisi.
4. Mevcut videolar yeniden yüklenmez (izlenmeler sıfırlanmasın).

## VİOP XU030 AKD akşam tablosu (10 Aralık 2026'dan itibaren)
Volkan her iş günü akşamı sohbete iDeal "VİOP (AKD)" ekranının iki görüntüsünü (Gün ve Vade Başı, sembol F_XU030<AAYY>) ve o günün APS rakamını yükler. Sonrası ONAY BEKLEMEDEN (Volkan 10.12.2026'da otomatik gönderimi yeniden onayladı):
1. Ekranlardan ALANLAR/SATANLAR (ilk 5 + Diğer; net miktar, N %, maliyet) okunur. Kesik maliyetler tam sayıya yuvarlanır.
2. Fiyat, hacim, APS → Fintables. Hacim (kontrat + TL, birebir): Fintables MCP `veri_sorgula` → `SELECT zaman_utc,kapanis,islem_adedi_15_dk_gecikmeli,hacim_15_dk_gecikmeli FROM mumlar_gunluk_gh WHERE kod='F_XU0301226' ...` (islem_adedi = kontrat, hacim = TL → hacim_tl). Açık pozisyon (APS): Chrome'da fintables.com/viop/sozlesmeler, F_XU0301226 satırı 'Açık pozisyon' sütunu. APS gün sonu güncellenir: sayfadaki değer csv'deki önceki günle aynıysa henüz güncellenmemiştir → 30 dk arayla tekrar bak; Volkan APS yazarsa onunki esastır. Önceki gün değerleri takip/viop.csv'den.
3. Vadeye kalan gün = bugünden sonraki işlem günleri, vade günü dahil (vade: çift ayların son iş günü; resmi tatiller hariç).
4. `python3 araclar/viop_akd.py veri.json gorseller/viop/<tarih>.png`; takip/viop.csv'ye satır eklenir; commit/push.
5. Telegram: Zapier workflow 01a2460b-dbda-7f01-87d0-eb5f78bdb1c8 (run_workflow, photo = raw GitHub URL, caption) — 4 hedef. Bir kez gönder, tekrar deneme.
6. X ve Instagram için metin sohbette verilir (Volkan paylaşır).
7. Görselde ve Telegram metninde kaynak / yatırım tavsiyesi uyarısı YAZILMAZ (Volkan'ın tercihi).

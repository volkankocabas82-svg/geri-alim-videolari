# Instagram Reels videoları

Bu depo, @volkan_kocabas_ Instagram hesabında paylaşılan günlük Reels videolarını ve onları üreten araçları barındırır. Videolar `videolar/` klasöründedir; Buffer bu dosyaları `raw.githubusercontent.com` linkinden çeker.

## Seriler (hafta içi)

| Saat (TSİ) | Seri | Araç | Dosya adı |
|---|---|---|---|
| 08:45 | Pay geri alım raporu (önceki işlem günü) | `araclar/kap_geri_alim.py` + `araclar/geri_alim.py` | `videolar/geri-alim-YYYY-MM-DD.mp4` |
| 09:56 | Kur & Emtia Görünümü | `araclar/kur_emtia.py` | `videolar/kur-emtia-YYYY-MM-DD.mp4` |
| 18:56 | Borsa İstanbul gün sonu | `araclar/gun_sonu.py` | `videolar/gun-sonu-YYYY-MM-DD.mp4` |

Her aracın girdi biçimi dosyanın başındaki açıklamada yazıyor. Hepsi `--onizleme` ile sadece kare çizer, onsuz tam videoyu (1080x1920, 30 fps) üretir. Gerekenler: Python 3 + Pillow, ffmpeg, Inter yazı tipi (yoksa DejaVu kullanılır).

## YouTube uzun video kontrol listesi (10 Aralık 2026 kararı)
Elde tutma verisi (MTF, Trend): izleyicinin yarısı ilk 30-40 sn'de ayrılıyor, kalanlar sonuna kadar izliyor. Bundan sonraki uzun videolarda:
1. Başa 5 sn'lik giriş kartı (ortak.py stili): videonun ne kazandıracağı + "sonunda listeyi göreceksin" vaadi.
2. Açıklamaya bölümler (0:00 Giriş, kriterler, sonuçlar) zaman damgalarıyla.
3. Kapak (araclar tasarımı), "TradingView Tarama Serisi" oynatma listesi, çocuklara özel değil, Eğitim kategorisi.
4. Mevcut videolar yeniden yüklenmez (izlenmeler sıfırlanmasın).

## VİOP XU030 AKD akşam tablosu (10 Aralık 2026'dan itibaren)
Volkan her iş günü akşamı sohbete iDeal "VİOP (AKD)" ekranının iki görüntüsünü (Gün ve Vade Başı, sembol F_XU030<AAYY>) ve o günün APS rakamını yükler. Sonrası ONAY BEKLEMEDEN:
1. Ekranlardan ALANLAR/SATANLAR (ilk 5 + Diğer; net miktar, N %, maliyet) okunur. Kesik maliyetler tam sayıya yuvarlanır.
2. Fiyat ve hacim: TradingView BIST:XU030D1! 1D (hacim = kontrat; kontrol: iDeal Genel Toplam / 2). TL hacim (hacim_tl): Volkan iDeal'de 'TL' görünümünü atarsa oradan; yoksa ≈ kontrat × (yüksek+düşük+kapanış)/3 × 10 TL. Tabloda TL büyük, kontrat küçük yazılır. Önceki gün değerleri ve önceki APS takip/viop.csv'den; yoksa TradingView'in önceki barı, APS yoksa okta "—".
3. Vadeye kalan gün = bugünden sonraki işlem günleri, vade günü dahil (vade: çift ayların son iş günü; resmi tatiller hariç).
4. `python3 araclar/viop_akd.py veri.json gorseller/viop/<tarih>.png`; takip/viop.csv'ye satır eklenir; commit/push.
5. Telegram: Zapier workflow 01a2460b-dbda-7f01-87d0-eb5f78bdb1c8 (run_workflow, photo = raw GitHub URL, caption) — 4 hedef. Bir kez gönder, tekrar deneme.
6. X ve Instagram için metin sohbette verilir (Volkan paylaşır).
7. Görselde ve Telegram metninde kaynak / yatırım tavsiyesi uyarısı YAZILMAZ (Volkan'ın tercihi).

# Instagram Reels videoları

Bu depo, @volkan_kocabas_ Instagram hesabında paylaşılan günlük Reels videolarını ve onları üreten araçları barındırır. Videolar `videolar/` klasöründedir; Buffer bu dosyaları `raw.githubusercontent.com` linkinden çeker.

## Seriler (hafta içi)

| Saat (TSİ) | Seri | Araç | Dosya adı |
|---|---|---|---|
| 08:45 | Pay geri alım raporu (önceki işlem günü) | `araclar/kap_geri_alim.py` + `araclar/geri_alim.py` | `videolar/geri-alim-YYYY-MM-DD.mp4` |
| 09:56 | Kur & Emtia Görünümü | `araclar/kur_emtia.py` | `videolar/kur-emtia-YYYY-MM-DD.mp4` |
| 18:56 | Borsa İstanbul gün sonu | `araclar/gun_sonu.py` | `videolar/gun-sonu-YYYY-MM-DD.mp4` |

Her aracın girdi biçimi dosyanın başındaki açıklamada yazıyor. Hepsi `--onizleme` ile sadece kare çizer, onsuz tam videoyu (1080x1920, 30 fps) üretir. Gerekenler: Python 3 + Pillow, ffmpeg, Inter yazı tipi (yoksa DejaVu kullanılır).

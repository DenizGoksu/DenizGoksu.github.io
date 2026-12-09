# mdenizdemir.com

Murat Deniz Demir'in kişisel sitesi: uygulamalar, hizmetler, projeler, özgeçmiş. Türkçe (`/`) ve İngilizce (`/en/`), açık/koyu tema.

- Metinler `tools/build.py` içinde; değiştirdikten sonra `python3 tools/build.py` çalıştır, üretilen HTML dosyalarını da commit et.
- Özgeçmişler `cv/` klasöründe (sitede yayınlanan, telefonsuz sürüm).
- GitHub Pages ile yayınlanır; sunucu yok.

## Yeni uygulama eklemek

1. `tools/build.py` içindeki `APPS` listesine bir kayıt ekle: ad, ikon (SVG), App Store linki, alt alan adı, kart renkleri, TR/EN açıklama ve üç madde.
2. `python3 tools/build.py` çalıştır, commit et.
3. Alt alan adı için: Cloudflare'de `<ad>` CNAME `denizgoksu.github.io` (proxy kapalı), uygulama reposunda `docs/CNAME` dosyasına `<ad>.mdenizdemir.com` yaz, GitHub Pages ayarından HTTPS'i aç.

Kartlar ızgarada kendiliğinden yerleşir (geniş ekranda 2'li sıra, telefonda alt alta).

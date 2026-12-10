#!/usr/bin/env python3
"""mirogamesstudios.com statik sayfa üretici. Çalıştır: python3 _uret.py
Ortak üst/alt kısım burada; sayfa içerikleri _icerik/ altındaki .html parçalarından gelir."""
import os, re, html, datetime

KOK = os.path.dirname(os.path.abspath(__file__))
SITE = "https://mirogamesstudios.com"
BUGUN = datetime.date.today().isoformat()

OYUNLAR = [
    ("mahallepatronu", "Mahalle Patronu", "Simülasyon · Ekonomi",
     "Seyyar tezgâhla başla, dükkân aç, şube kur, mahallenin patronu ol. 20'den fazla meslek, 40 şehir; ortak hal piyasası, ihale ve sohbet.",
     "com.mirogames.mahallepatronu"),
    ("kafamatik", "Kafamatik: Zekâ Oyunları", "Bulmaca",
     "Kibrit, kelime, boru, köprü ve kasa şifresi bulmacaları. Her gün yeni bir bulmaca, Türkçe ve İngilizce.",
     "com.mirogames.kafamatik"),
    ("cuppa", "CUPPA", "Arcade",
     "Duvarlardan sek, dönen çelik kolları aş ve topu potalara düşür. 8 dünya, 19 top, 20.000 metre.",
     "com.mirogames.cuppa"),
    ("dedektifbros", "Dedektif Bros", "Parti · Dedektiflik",
     "Aynı Wi‑Fi'da 2–6 kişi bir dosyayı birlikte çözer: soruları oylayın, çelişkiyi kanıtla yakalayın, faili gizli oyla seçin.",
     "com.mirogames.dedektifbros"),
    ("ghostshift", "Hayalet Vardiya", "Gerilim",
     "Gece vardiyası, saat 03:17. Kurallara uy, hayaletleri yakala, sabaha çıkmaya çalış.",
     "com.mirogames.ghostshift"),
    ("lostfound", "Kayıp Eşya Bürosu", "Yönetim · Gizem",
     "Kayıp eşyaları sahiplerine kavuştur, büroyu büyüt ve eski sahibinden kalan sırrı çöz.",
     "com.mirogames.lostfoundoffice"),
    ("alchemyshop", "Simyacının Dükkânı", "Bulmaca · Zanaat",
     "Malzemeleri element, ısı ve dengeye göre birleştir, kazanın ateşini ayarla ve grimuardaki 25 iksiri keşfet.",
     "com.mirogames.simyacininDukkani"),
    ("linestank", "LineStank: Tank Kule Savunma", "Kule savunma",
     "Yolun kenarına tank kur, aynı tankları birleştirip evrimleştir, düşmanları üsse ulaşmadan durdur. 4 dünya, 32 bölüm.",
     "com.mirogames.linestank"),
    ("robogallery", "Müze Atölyesi: Fosil & Robot", "Koleksiyon",
     "Fosil kayalarından 102 dinozor iskeleti birleştir, hurdalardan 55 robot üret ve iki müzeni büyüt.",
     "com.mirogames.robogallery"),
]

# (dosya, başlık, açıklama, tarih) — rehber yazıları; içerik _icerik/rehber-<dosya>.html
REHBERLER = [
    ("mahalle-patronu-baslangic", "Mahalle Patronu'na başlangıç: tezgâhtan ilk dükkâna",
     "Seyyar tezgâhta ilk günler: haldan ne kadar mal almalı, fiyat nasıl konur, ilk dükkân ne zaman açılır?", "2026-12-10"),
    ("mahalle-patronu-bozulma-ve-fiyat", "Bozulan mal ve doğru fiyat: tezgâhta kâr etmenin püf noktaları",
     "Taze ürünler hızlı kazandırır ama çabuk bozulur. Stok, fiyat ve satış hızını birlikte düşünmenin yolları.", "2026-12-10"),
    ("mahalle-patronu-sube-mi-sehir-mi", "Şube mi, yeni şehir mi? Mahalle Patronu'nda büyüme stratejisi",
     "Üç iyi yönetilen dükkân neden yirmi başıboş dükkândan iyidir; şube, yönetici ve yeni şehir kararları.", "2026-12-10"),
    ("mahalle-patronu-hal-ihale-ortaklik", "Ortak hal piyasası, ihaleler ve ortaklıklar",
     "Fiyatlar bütün oyuncuların alım satımıyla oynar. Piyasayı okumak, canlı ihalelere girmek ve ortaklık kurmak üzerine.", "2026-12-10"),
]

NAV = [("/", "Ana sayfa"), ("/oyunlar.html", "Oyunlar"), ("/rehber/", "Rehberler"),
       ("/hakkimizda.html", "Hakkımızda"), ("/iletisim.html", "İletişim")]


def sayfa(yol, baslik, aciklama, govde, tur="website"):
    url = SITE + "/" + (yol[:-10] if yol.endswith("index.html") else yol)
    nav = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    tam = baslik if baslik.startswith("MiroGames") else f"{baslik} · MiroGames Studios"
    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(tam)}</title>
<meta name="description" content="{html.escape(aciklama)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{tur}">
<meta property="og:title" content="{html.escape(baslik)}">
<meta property="og:description" content="{html.escape(aciklama)}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="MiroGames Studios">
<link rel="icon" href="/img/favicon.png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="stylesheet" href="/css/site.css">
</head>
<body>
<header class="ust"><div class="kap">
<a class="logo" href="/"><img src="/img/mirogames.webp" alt="" width="36" height="36"><span>MiroGames <b>Studios</b></span></a>
<nav>{nav}</nav>
</div></header>
<main class="kap">
{govde}
</main>
<footer class="alt"><div class="kap">
<p>© {datetime.date.today().year} MiroGames Studios · Türkiye'de geliştirilen mobil oyunlar</p>
<p><a href="/hakkimizda.html">Hakkımızda</a> · <a href="/iletisim.html">İletişim</a> · <a href="/gizlilik.html">Gizlilik</a> · <a href="/kullanim-kosullari.html">Kullanım koşulları</a></p>
</div></footer>
</body>
</html>
"""


def oku(ad):
    with open(os.path.join(KOK, "_icerik", ad), encoding="utf-8") as f:
        return f.read()


def yaz(yol, icerik):
    p = os.path.join(KOK, yol)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(icerik)


def kart(o):
    slug, ad, tur, ozet, paket = o
    return f"""<article class="oyun">
<img src="/img/{slug}-icon-128.webp" alt="{html.escape(ad)} simgesi" width="72" height="72" loading="lazy">
<div><h3>{html.escape(ad)}</h3><p class="tur">{tur}</p><p>{html.escape(ozet)}</p>
<a class="dugme" href="https://play.google.com/store/apps/details?id={paket}" rel="noopener">Google Play'de aç</a></div>
</article>"""


def rehber_listesi(adet=None):
    r = REHBERLER[:adet] if adet else REHBERLER
    return "<ul class=\"rehberler\">" + "".join(
        f'<li><a href="/rehber/{d}.html"><b>{html.escape(b)}</b><span>{html.escape(a)}</span></a></li>' for d, b, a, _ in r) + "</ul>"


def main():
    oyun_kartlari = "\n".join(kart(o) for o in OYUNLAR)

    yaz("index.html", sayfa("index.html", "MiroGames Studios: Türkiye'den bağımsız mobil oyunlar",
        "MiroGames Studios'un mobil oyunları, oyun rehberleri ve geliştirme notları.",
        oku("anasayfa.html").replace("{{REHBERLER}}", rehber_listesi(3)).replace("{{OYUNLAR}}", oyun_kartlari)))
    yaz("oyunlar.html", sayfa("oyunlar.html", "Oyunlarımız", "MiroGames Studios'un Google Play'deki oyunları.",
        "<h1>Oyunlarımız</h1><p class=\"giris\">Hepsi küçük bir ekiple, Türkiye'de geliştirildi. Bir oyunu merak ediyorsan mağaza sayfasından ekran görüntülerine bakabilirsin.</p>"
        f"<section class=\"oyunlar\">{oyun_kartlari}</section>"))
    yaz("rehber/index.html", sayfa("rehber/index.html", "Oyun rehberleri",
        "MiroGames oyunları için başlangıç rehberleri, strateji yazıları ve ipuçları.",
        "<h1>Oyun rehberleri</h1><p class=\"giris\">Oyunlarımızı geliştirirken öğrendiklerimizi ve oyuncuların en çok sorduğu soruların cevaplarını burada topluyoruz.</p>" + rehber_listesi()))
    for d, b, a, t in REHBERLER:
        govde = (f'<article class="yazi"><p class="ust-bilgi"><a href="/rehber/">Rehberler</a> · {t}</p>'
                 f"<h1>{html.escape(b)}</h1><p class=\"giris\">{html.escape(a)}</p>{oku('rehber-' + d + '.html')}"
                 '<p class="indir">Mahalle Patronu\'nu <a href="https://play.google.com/store/apps/details?id=com.mirogames.mahallepatronu">Google Play\'den indirebilirsin</a>.</p></article>'
                 "<h2>Diğer rehberler</h2>" + rehber_listesi())
        yaz(f"rehber/{d}.html", sayfa(f"rehber/{d}.html", b, a, govde, "article"))
    for ad, baslik, aciklama in [("hakkimizda", "Hakkımızda", "MiroGames Studios kimdir, nasıl oyun yapar?"),
                                 ("iletisim", "İletişim", "MiroGames Studios ile iletişim: destek, öneri ve iş birliği."),
                                 ("gizlilik", "Gizlilik politikası", "mirogamesstudios.com web sitesinin gizlilik politikası."),
                                 ("kullanim-kosullari", "Kullanım koşulları", "mirogamesstudios.com web sitesinin kullanım koşulları.")]:
        yaz(f"{ad}.html", sayfa(f"{ad}.html", baslik, aciklama, oku(ad + ".html")))
    yaz("404.html", sayfa("404.html", "Sayfa bulunamadı", "Aradığın sayfa bulunamadı.",
        '<h1>Sayfa bulunamadı</h1><p>Aradığın sayfa taşınmış ya da hiç olmamış olabilir. <a href="/">Ana sayfaya dön</a>.</p>'))

    adresler = ["", "oyunlar.html", "rehber/", "hakkimizda.html", "iletisim.html", "gizlilik.html", "kullanim-kosullari.html"] + \
               [f"rehber/{d}.html" for d, *_ in REHBERLER]
    yaz("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        "".join(f"  <url><loc>{SITE}/{a}</loc><lastmod>{BUGUN}</lastmod></url>\n" for a in adresler) + "</urlset>\n")
    yaz("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")


if __name__ == "__main__":
    main()

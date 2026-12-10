---
layout: default
title: Hakkımızda / About us
description: MiroGames kimdir, oyunlarını nasıl yapar ve nelere önem verir? — Who MiroGames is, how we make our games and what we care about.
permalink: /hakkimizda/
back: /
back_tr: Ana sayfa
back_en: Home
---
<div class="tr" markdown="1">
# Hakkımızda

MiroGames, oyun tutkusunu paylaşan üç kişilik küçük ve bağımsız bir ekip. Google Play'deki geliştirici adımız **MiroGamesStudio**. Telefon için kısa oturumlarda oynanabilen ama her açışta yeni bir şey öğreten oyunlar yapıyoruz: bir gece vardiyasında hayalet ayıklamak, bir kayıp eşya bürosunu ayakta tutmak, bir simyacının kazanında doğru iksiri tutturmak ya da mahallenin en büyük esnafı olmak gibi.

## Ne yapıyoruz?

Bugüne kadar dokuz oyunumuz Google Play'de yayınlandı; hepsi Türkçe ve İngilizce oynanabiliyor. Türler birbirinden epey farklı: korku-bulmaca, gizem-simülasyon, arcade, kule savunma, aynı Wi‑Fi'da oynanan polisiye grup oyunu, birçok bulmaca türünü bir araya getiren bir zekâ oyunu ve çevrimiçi bir esnaf simülasyonu. iPhone ve iPad sürümleri TestFlight üzerinden test ediliyor; [Beta sayfasından](/beta/) katılabilirsin.

## Nasıl çalışıyoruz?

- **Önce oyuncu.** Oyunlarımızın çoğunda reklam, hesap ya da internet zorunluluğu yok; ilerlemen yalnızca cihazında tutulur. Çevrimiçi olan Mahalle Patronu ise misafir hesapla çalışır ve neyi neden sakladığını [gizlilik sayfasında](/Store/mahallepatronu/privacy.html) tek tek anlatır.
- **Açık test.** Her oyun, yayına çıkmadan önce kapalı testten geçer. Test eden oyuncuların yorumları doğrudan oyuna yansır. Bu süreci başka geliştiricilerle de paylaşıyoruz: [Tester Kulübü](/testerkulubu/) birbirinin uygulamasını test eden geliştiricilerden oluşan ücretsiz bir topluluk; [kapalı test rehberimiz](/kapali-test-rehberi/) de Google Play'in test kurallarını adım adım anlatıyor.
- **Sık güncelleme.** Oyunlarımızı yayından sonra da geliştirmeye devam ediyoruz; hata bildirimleri ve öneriler çoğu zaman kısa sürede bir güncellemeye dönüşür.
- **Geliştirici günlüğü.** [Günlükte](/blog/) oyunları yaparken verdiğimiz kararları ve öğrendiklerimizi anlatıyoruz.
- **Rehberler.** Oyunlarımızı yapan ekip olarak her oyunun kurallarını en iyi biz biliyoruz. [Rehberler](/rehber/) bölümünde oyunların mekaniklerini, sayılarıyla birlikte ve oyunun kendi kurallarına dayanarak anlatıyoruz.

## Oyunlarımız

{% for g in site.data.games %}- [{{ g.name.tr }}](/Store/{{ g.slug }}/): {{ g.tagline.tr }}. <span class="muted">{{ g.status.tr }}</span>
{% endfor %}

## Bize ulaş

Soru, hata bildirimi, öneri ya da iş birliği için [bukesafiye@gmail.com](mailto:bukesafiye@gmail.com) adresine yazabilirsin. Oyunlara özel sorular için önce [Sık sorulan sorular](/sss/) sayfasına bakabilirsin.
</div>

<div class="en" markdown="1">
# About us

MiroGames is a small independent team of three who share a passion for games. Our developer name on Google Play is **MiroGamesStudio**. We make phone games you can play in short sessions but that teach you something new every time you open them: sorting ghosts from customers on a night shift, keeping a lost and found office afloat, hitting the right potion in an alchemist's cauldron or becoming the biggest shopkeeper in the neighbourhood.

## What we make

Nine of our games are out on Google Play so far, and every one of them plays in English and Turkish. The genres are quite different from each other: horror puzzle, mystery simulation, arcade, tower defense, a detective party game played over the same Wi‑Fi, a brain-game collection with many puzzle types and an online shopkeeping simulation. The iPhone and iPad versions are tested through TestFlight; you can join from the [Beta page](/beta/).

## How we work

- **Players first.** Most of our games have no ads, no accounts and don't need the internet; your progress stays on your device. Our online game Neighboss uses a guest account and explains exactly what it stores and why on its [privacy page](/Store/mahallepatronu/privacy.html).
- **Open testing.** Every game goes through closed testing before release, and testers' feedback goes straight into the game. We share this process with other developers too: [Tester Club](/testerkulubu/) is a free community of developers who test each other's apps, and our [closed testing guide](/kapali-test-rehberi/) walks through Google Play's testing rules step by step.
- **Frequent updates.** We keep improving our games after release; bug reports and suggestions often turn into an update soon after.
- **Dev diary.** In the [diary](/blog/) we write about the decisions we made while building our games and what we learned.
- **Guides.** As the team that makes these games, we know their rules best. In the [Guides](/rehber/) section we explain each game's mechanics with real numbers, based on the game's own rules.

## Our games

{% for g in site.data.games %}- [{{ g.name.en }}](/Store/{{ g.slug }}/): {{ g.tagline.en }}. <span class="muted">{{ g.status.en }}</span>
{% endfor %}

## Contact

For questions, bug reports, ideas or collaborations, write to [bukesafiye@gmail.com](mailto:bukesafiye@gmail.com). For game-specific questions, see the [FAQ](/sss/) first.
</div>

# re-cox · CloudStream ve Nuvio Türkçe Kaynak Deposu

Değişen site adreslerini otomatik takip eden, **CloudStream 3 / uyumlu NuvioTV istemcileri için 18 eklenti** ve **Nuvio JS için 18 sağlayıcı** içeren dizi, film ve belgesel deposu. Platform keşif katalogları ve internetten Canlı TV paketi ayrı bağlantılarla eklenir.

**Son dokümantasyon güncellemesi: 2 Aralık 2026.** Sağlayıcı sayısı, çalışan site veya sorunsuz oynatılan içerik sayısı değildir. Erişim; bölge, ağ, site değişiklikleri ve kullanılan istemciye göre değişebilir.

## Kurulum

### CloudStream 3 ve `.cs3` destekleyen NuvioTV

Uygulamanın **Ayarlar → Eklentiler → Depo ekle** bölümüne şu bağlantıyı ekleyin; ardından istediğiniz eklentileri yükleyin:

```text
https://raw.githubusercontent.com/re-cox/cloudstream-dizi-repo/main/repo.json
```

Siteye özel çıkarıcılar ve gerektiğinde istemcinin WebView ortamı bu paketlerde kullanılır. Nuvio istemcilerinin tümü `.cs3` desteklemez; uygulamanız JS sağlayıcı deposu istiyorsa aşağıdaki manifesti kullanın. Menü adları istemci sürümüne göre değişebilir.

### Nuvio JS

**Ayarlar → Eklentiler / Plugins → Depo ekle** bölümüne:

```text
https://raw.githubusercontent.com/re-cox/cloudstream-dizi-repo/main/nuvio/manifest.json
```

Manifest sürümü **1.4.2**. BelgeselX sağlayıcısı **1.5.1**, diğer JS sağlayıcıları **1.5.0** sürümündedir. JetFilmizle deneysel olduğu için JS manifestinde varsayılan kapalıdır. DiziKorea dahil diğer sağlayıcılar manifestte açıktır; kişisel kaynak seçiminizi istemciden yönetebilirsiniz.

## Dahil edilen kaynaklar

Aşağıdaki adresler 2 Aralık 2026 tarihindeki [domain kaydının](domains.json) bir görüntüsüdür; uygulamalar güncel adresi bu kayıttan alır. Adresin listede bulunması, bugün oynatma testinin geçtiği anlamına gelmez.

| Kaynak | İçerik | Kayıtlı adres |
| :--- | :--- | :--- |
| DiziPal | Dizi ve film | `https://dizipal2163.com` |
| HDFilmCehennemi | Film ve dizi | `https://www.hdfilmcehennemi.nl` |
| DiziBox | Dizi | `https://www.dizibox.live` |
| Dizilla | Dizi | `https://dizilla.la` |
| DiziYou | Dizi | `https://www.diziyou.love` |
| SezonlukDizi | Dizi | `https://sezonlukdizi.cc` |
| FilmModu | Film | `https://filmmodu.icu` |
| DiziMom | Dizi ve film | `https://ddizimom.icu` |
| FullHDFilmizlesene | Film | `https://www.fullhdfilmizlesene.now` |
| FilmMakinesi | Film | `https://filmmakinesi.co` |
| WebteIzle | Film | `https://webteizle.info` |
| SelcukFlix | Dizi ve film | `https://selcukflix.app` |
| SetFilmIzle | Film ve dizi | `https://www.setfilmizle.ltd` |
| DiziBal | Dizi ve film | `https://dizibal.org` |
| KültFilmler | Film ve dizi | `https://kultfilmler.net` |
| BelgeselX | Belgesel | `https://belgeselx.com` |
| DiziKorea | Asya dizileri ve film | `https://dizikorea3.com` |
| JetFilmizle | Film ve dizi · deneysel | `https://jetfilmizle.app` |

**InatBox ve RecTV bu deponun sağlayıcıları arasında değildir.** Ayrı kurulan Android uygulamaları ve üst kaynak depolardaki diğer eklentiler bu listeye dahil değildir.

### BelgeselX ve DiziKorea

29 Kasım 2026'da her iki paket türüne eklendi. BelgeselX araması sitenin Google CSE hizmetine bağlıdır; doğru sezon/bölüm seçimi ve OK.ru alternatifindeki medya verisi kontrol edildi. Bazı Google tabanlı alternatifler HTTP 403 dönebilir. DiziKorea'da arama → bölüm seçimi → FirePlayer → medya verisi zinciri doğrulandı.

Bu kontroller HTTP düzeyindedir; bu iki sağlayıcı için fiziksel TV'de görüntü/ses testi yapılmış sayılmaz. Kayıtlar: [BelgeselX](docs/belgeselx-live-2026-11-29.json), [DiziKorea](docs/dizikorea-live-2026-11-29.json).

## Kataloglar ve ana ekran

Kataloglar afişleri, tanıtımları ve bölüm listesini; kaynak sağlayıcıları ise oynatma bağlantılarını sunar. Bir kaynağa yeni bölüm eklenmesi, ayrı bir kataloğun bölüm listesini otomatik tamamlamaz.

### İzlemeli

Güncellemelerini doğrudan almak için kendi manifestini kullanın:

```text
https://izlemeli.github.io/nuvio/tr/manifest.json
```

Standart Nuvio PC istemcisinde hero için **Ayarlar → Görünüm → Düzen → Ana ekran → Öne çıkan kaynakları** bölümünden katalog seçilebilir. Menü ve seçenekler sürüme göre değişir. Bu ayar özel ALEN launcher'ın hero seçimiyle aynı değildir.

### Netflix, Disney+ ve Exxen keşif bantları

Ayrı katalog eklentisi olarak ekleyin:

```text
https://raw.githubusercontent.com/re-cox/cloudstream-dizi-repo/main/platforms/manifest.json
```

Bant sırası:

1. Netflix · Gündemdekiler
2. Disney+ · Türkiye’de Bugünün Top 10 Dizileri
3. Exxen · Öne Çıkanlar

Türkiye sayfalarından alınan keşif verileri GitHub Actions ile **6 saatte bir** yenilenmek üzere zamanlanır. Zamanlanmış işler gecikebilir; istemci önbelleği de görünürlüğü etkiler. Yanlış bölge veya geçersiz yanıt durumunda son geçerli veriyi koruyan kontroller vardır. Bunlar resmî platform oynatma servisleri değildir; abonelik veya yayın erişimi sağlamaz. Kaynak sitenin sunduğu içeriğe göre bantlar değişebilir.

### ALEN / özel box uygulaması

ALEN, ayrıca geliştirilmiş NuvioTV tabanlı launcher uygulamasıdır. Bu depoyu eklemek tek başına launcher'ı kurmaz veya başka Nuvio istemcilerinin görünümünü değiştirmez.

Mevcut özel ana ekran; uygulama kısayolları, hero, YouTube önerileri, Kütüphanem, Takip ettiklerim / İzlemeye devam et, platform bantları ve İzlemeli kataloglarını bir araya getirir. Hero, uygun yeni bölüm varsa takip edilen içerikten, yoksa İzlemeli'den seçilir; özel hero kaynak seçimi henüz bir ayar olarak sunulmaz.

Ayrı IPTV liste/hesap entegrasyonu ve Spor ekranı henüz bu deponun yayımlanmış özellikleri arasında değildir. Uydu girişine geçiş de Canlı TV paketinin özelliği değildir; TV'ye uygun ek kontrol ve cihazda doğrulama gerektirir.

## Nuvio içinde Canlı TV

Ayrı katalog eklentisi:

```text
https://raw.githubusercontent.com/re-cox/cloudstream-dizi-repo/main/live/manifest.json
```

**14 kanal:** TRT 1, TV8, Kanal D, ATV, NOW / FOX, Star TV, Show TV, Kanal 7, Beyaz TV, tv2, TV8,5, TV8 Int, A2 TV ve NTV. FOX, NOW'un eski adı olduğu için ayrı kopya oluşturulmadı. Şaban TV dahil değildir.

26 Kasım 2026'da 14 kanalın HLS listesi ve ilk medya parçası HTTP kontrolünden geçti. ATV için box'ta görüntü ve ses ayrıca kullanıcı tarafından doğrulandı; bu sonuç tüm kanalların sürekli çalıştığı anlamına gelmez. Paket internetten oynatır; HDMI girişini değiştirmez ve EPG/program rehberi sunmaz.

[Kanal paketi, kaynaklar ve kontrol komutları](live/README.md) · [HTTP doğrulama kaydı](docs/live-tv-expanded-http-2026-11-26.json)

## Reklam filtresi ve sınırları

Ortak reklam politikası, ayrı reklam bağlantılarını ve tanınan reklam alan adlarını filtreler. Nuvio JS tarafında reklam olarak işaretlenmiş kaynaklar ve VAST/VMAP gibi reklam yanıtları da ayıklanır. **Videonun içine gömülü logo, bant veya reklam sahneleri kaldırılmaz.** Her kaynağın reklamsız olduğu garanti edilmez.

Politika: [ad-policy.json](ad-policy.json). Sorun bildirirken kaynak adı, içerik adı, sezon/bölüm ve istemci sürümünü belirtin; şifre veya hesap anahtarı paylaşmayın.

## Otomatik bakım

- **Domain takibi — 4 saatte bir:** İzinli yönlendirmeleri, site kimliğini ve varsa sonraki adres duyurusunu denetler. Engel/park sayfalarını eler, doğrulanan adresleri `domains.json` içine yazar ve sağlık raporu üretir. Hiçbir site doğrulanamazsa iş başarısız olur; başarılı iş bütün sitelerin sağlıklı olduğunu göstermez.
- **Platform katalogları — 6 saatte bir:** Netflix, Disney+ ve Exxen keşif bantlarını yeniler.
- **Üst kaynak kontrolü — 6 saatte bir:** Neowatch'taki yeni commitleri inceleme için bildirir; uyarlanmış kodu otomatik değiştirmez. İncelenmiş son commit `reviewedCommit`, kodun alındığı asıl commit `pinnedCommit` alanında tutulur. Yeni incelenmemiş commit veya istek hatası kontrolü başarısız yapar.
- **Derleme ve doğrulama:** CloudStream paketlerini üretir; sağlayıcı ve katalog kontrollerini çalıştırır.

Uygulamalar güncel domain kaydını okur. Ortak istek akışındaki bağlantı/engel hatalarında alternatifler denenir; 404 tek başına domain değişikliği sayılmaz. Site yapısı, eski bölüm yolları veya oynatıcı değişiklikleri yalnızca domain takibiyle onarılmaz.

[GitHub Actions çalıştırmaları](https://github.com/re-cox/cloudstream-dizi-repo/actions) · [Üst kaynak ve lisans bilgileri](UPSTREAM.md) · [26 Kasım teknik değerlendirmesi](docs/GUNCELLEME-2026-11-26.md)

## Geliştirme ve yerel kontroller

Python testleri için bağımlılık:

```powershell
python -m pip install beautifulsoup4==4.14.2
```

Üretim ve testler:

```powershell
python scripts/generate_nuvio.py
python -m unittest discover -s scripts -v
node --test scripts/test_nuvio.cjs scripts/test_live_checker.cjs
```

JS sağlayıcıları `scripts/nuvio_provider.js` şablonundan üretilir; değişikliklerden sonra üreticiyi çalıştırın. Kripto yardımcılarının lisansları `scripts/vendor/` altındadır. Otomatik testler canlı oynatma garantisi değildir.

CloudStream derlemesi (JDK 17+ ve Android SDK 34):

```powershell
.\gradlew.bat make makePluginsJson :Dizilla:testDebugUnitTest
```

İsteğe bağlı canlı HTTP kontrolleri:

```powershell
python scripts/check_sites.py --output site-health.json
node scripts/check_nuvio_live.cjs --output site-streams.json
node scripts/check_live_tv.cjs --output live-tv-health.json
```

Bu denetimler medyanın tamamını indirmez ve fiziksel TV'de oynatmanın yerini tutmaz. `check_sites.py` yalnızca ana sayfa erişimini ölçer, domain listesini değiştirmez.

## Lisans

Kaynak ve çıkarıcı uyarlamaları **GPL-3.0** kapsamındadır. Asıl katkı sahipleri ve yerel uyarlamalar [UPSTREAM.md](UPSTREAM.md) içinde belirtilir; lisans metni [LICENSE](LICENSE) dosyasındadır.

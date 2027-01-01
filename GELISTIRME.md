# Geliştirme yol haritası

Yeni oturum buradan devam eder. Aşamalar sırayla, birer birer bitirilir ve gönderilir. 25 Aralık 2026'da proje sahibi 4-8. aşamaların durmadan art arda bitirilmesini istedi.
Önce oku: `README.md`, `belgeler/ANAYASA.md`, `belgeler/ICERIK-KURALLARI.md`, `belgeler/DENEME-PLANI.md`, `js/`.

**Şu an:** 8 aşamanın hepsi bitti (sürüm 2.1). Sonra 2.2'de yönetici görünümü (aşağıda), 2.3'te yeni Bugün sayfası, 2.4'te adım adım çözüm ekranı ve “Soru çöz” geldi. 2 tam deneme, 18 oynatılan ders ve 3 kısa video yayında. **Süren iş: havuzu büyütmek ve bütün soruların çözümünü yeni anlatıma geçirmek**, konu konu; nerede kalındığı `belgeler/HAVUZ-DURUMU.md`'de, nasıl yazılacağı `belgeler/COZUM-ANLATIMI.md`'de. Gerçek öğrenci sonuçları gelince önce onlara bakılır (aşağıda, “Sonraki işler için notlar”).

## Aşamalar

| # | İş | Bitti sayılması için | Durum |
|---|---|---|---|
| 1 | Bu dosya, deneme planı düzeltmesi, deneme motoru, sonuç ekranı, testler | Geçici soru dosyasıyla tam deneme baştan sona oynanıyor, yayında görünmüyor | Bitti |
| 2 | 1. deneme, sözel: 50 özgün soru | Cevap anahtarını görmeyen ikinci çözüm tutuyor, denetim temiz | Bitti |
| 3 | 1. deneme, sayısal: 40 özgün soru ve şekiller; kitapçık yazdırma ve “optik formu doldur” | Tam deneme yayında | Bitti |
| 4 | Soru defterim (öğrencinin kendi sorusu) ve hata bildirme düğmesinin paylaş menüsü | Fotoğraf ekleme ve tekrar gerçek akışta çalışıyor | Bitti |
| 5 | Ders oynatıcısı ve ilk 6 ders (Matematik 3, Türkçe 3) | Sesli, sessiz ve hareketsiz üç hâli de çalışıyor | Bitti |
| 6 | Arayüz, odak sayacı, iki tur taktiği, haftalık özet görseli, öğrenci raporu | Ekran görüntüleri kontrol edildi | Bitti |
| 7 | Kalan 12 oynatılan ders, 3 kısa videoluk pilot | Boyut sınırları tutuyor (video en çok 4 MB, çevrimdışı pakete girmez) | Bitti |
| 8 | 2. deneme | 2. ve 3. aşamadaki ölçülerle | Bitti |

## Ne var
- **`icerik/sinav-yapisi.json`**: oturumlar, ders sırası, soru sayısı, süre; ders denemesi süreleri; uyarı dakikaları; `denemeler` = öğrenciye açık tam denemelerin listesi (`deneme-01`, `deneme-02`); `hazirlanan` = yalnız `?onizleme`’de görünen, yazılmakta olan denemeler.
- **`icerik/deneme-01.json`, `deneme-02.json`**: birer tam denemenin 90 sorusu (Türkçe 20, İnkılap 10, Din 10, İngilizce 10, Matematik 20, Fen 20).
- **`js/deneme.js`**: motor. Süre, oturum, mola, seçim, harf dağılımı, sonuç, konu haritası, kazanç, süre özeti, kayıt onarımı ve 1.3 kaydının geçişi.
- **`js/deneme-ekran.js`**: `#/denemeler` (seçim, sonuçlar, gelişim), `#/tam/<id>` (başlangıç), `#/sinav` (soru, ızgara, son kontrol, mola), `#/sonuc/<t>`. `denemeKaydet` ortak bitiş yoludur: ekranda biten de kâğıttan işlenen de buradan geçer.
- **`js/kitapcik.js`**: `#/kitapcik/<id>` (A4 kitapçık, önizleme, yazdır) ve `#/optik/<id>` (optik formu doldur). Dizgi işlevleri (`sutunla`, `soruKagit`, `kapakKagit`) ekrandan bağımsız, testleri var.
- **`js/sorum.js`**: soru defterimin kuralları (ekleme, 1-3-7 gün tekrar, kendi sorusunun eksikleri, onarım). **`js/foto.js`**: fotoğraf deposu (IndexedDB `sira-bende-foto`, anahtar = sorunun kimliği), kırpma, JPEG. **`js/sorum-ekran.js`**: `#/sorular`, `#/soruekle`, `#/sorum/<id>`, `#/soruyaz`, tekrar ekranı. **`js/kart.js`**: paylaşılan görseli tuvale çizer.
- **`js/bugun-ekran.js`**: Bugün sayfası. Günün ilk işi üstteki renkli alandadır (`.sahne`, rengi `data-dz` ile dersten gelir), kalanı “Sonra” listesinde; satıra dokunan o işe başlar (`isBasla`). Planı `motor.js` çıkarır, burada yalnız çizim vardır.
- **`js/cozum-ekran.js`** (`js/cozum.js` kurallar): “Adım adım çözelim” kâğıdı. Soruyu anla, satır satır çöz, öbür şıklar neden olmuyor, bir örnek daha, aklında kalsın. Verisi `icerik/cozum-<konu>.json` ve `cozum-deneme-NN.json`; kaydı olmayan soru `cozum` satırlarından kurulur.
- **`js/canli.js`**: 30 tür canlı şekil (denklem terazisi, sayı doğrusu, tablo, zaman çizgisi, cümle çözümleme, bölme algoritması, kaldıraç, DNA…). Veri yazılır, çizim ve canlanma koddan gelir; “hareketi azalt” açıksa durağan gelir. Örnekleri `araclar/canli-ornek.mjs`, ekranda bakmak için `araclar/cozum-bak.html`.
- **`js/havuz-ekran.js`** (`js/havuz.js` kurallar): `#/havuz` ders ve konu, `#/havuz/<konu>` seçim (çözmediklerim, yanlışlarım, düzey, kaç soru) ve seri. Kayıtta `coz`: sorunun son cevabı doğru (1) mu yanlış (0) mı. Yoklama ve kanıt soruları vakti gelmeden bu listede görünmez.
- **`js/hamle-ekran.js`** (`js/hamle.js` kurallar): “İlk hamle”, `#/hamle` ve `#/hamle/<konu>`. Öğrenci soruyu çözmez; ne istendiğini, işe yarayan sözleri ve ilk hamleyi bulur. Önce 8, antrenmandan sonra başka 8 soruyla ölçülür. “Neden kaçırıyorsun?” karnesi tuzak defterindeki yanlış şıkları türüne ayırır. Verisi `icerik/hamle-<konu>.json`, `araclar/hamle.py` yazar. Yeni konu: betiğe eklenir, `js/hamle.js` → `KONU` listesine yazılır. Kayıtta `hamle`.
- **`icerik/soru-sayisi.json`**: konu başına soru sayısı; `araclar/paket.mjs` yazar, elle değiştirilmez.
- **`araclar/soru/`**: soru ve anlatım yazma araçları. `ortak.py` (yazma), `oku.py` (okunur döküm, `--kor` anahtarsız), `bak.py` (şekilleri resme çevirir), `denet.mjs` (tek konu denetimi), `durum.mjs` (ilerleme tablosu). `y:1` alanı, sorunun bu betikle yazıldığını gösterir.
- **`js/simge.js`**: kendi çizdiğimiz simgeler (24 birimlik kutu, tek çizgi kalınlığı). **`js/ek.js`**: odak sayacı, sınava kadar takvim, son hafta, iki tur, net değişimi ve deneme raporunun kuralları. **`js/ek-ekran.js`**: `#/odak`, `#/plan`, haftalık görsel. `#/rapor` ve `#/yol/<bölüm>` `app.js`'dedir.
- **`video/<konu>.mp4|jpg|json`**: kısa videolar. `python3 araclar/video.py <konu> <sahne>` ders verisinden üretir (Pillow ve ffmpeg gerekir), `node araclar/ders-liste.mjs` listeye boyutuyla yazar, `#/video/<konu>` açar. `araclar/paket.mjs` bunları pakete koymaz.
- **Yönetici görünümü** (`js/yonetici.js` kurallar, `js/yonetici-ekran.js` ekranlar): isim kısmına (ilk açılışta ya da Ayarlar'da) yönetici kelimesi yazılınca açılır. `#/yonetici` panel, `#/yders/<ders>`, `#/ykonu/<konu>` (adımlar ve cevaplı, çözümlü bütün sorular), `#/yanlat/<konu>` (anlatımın tamamı), `#/ydeneme/<id>`, `#/yara/<kelime>` (soru arama; hata bildirimindeki kimlik de yazılır), `#/yekranlar`. Kendi kaydına yazar (`sira-bende-1-yonetici`, fotoğraf `sira-bende-foto-yonetici`); öğrencinin kaydı açılmaz, değişmez. Görünüm `sira-bende-1-kip` ile anılır, “Çık” siler. Kod yalnız yöneticide yüklenir.
- **Yöneticide açılan kilitler:** konu sayfasındaki sıra ve “önce sınavı geç”, sorudaki `gerek` süzgeci, karışık soruda ve hap bilgide “başlanmış konu” süzgeci, kendi sorusunu yazmada “bitmiş konu” şartı. Yeni bir kilit eklenince `YONETICI` / `u.yonetici` ile yöneticiye açılır. Yeni ekran `#/yekranlar` listesine, soruya yeni bir alan gelirse `yonetici-ekran.js` içindeki `icerik` işlevine eklenir.
- **`stil.css` değişkenleri**: `--a1..6` boşluk, `--k1..3` köşe, `--y1..7` yazı boyu, `--g1` gölge, `--d-<ders>` ve `--z-<ders>` ders renkleri (açık ve koyu görünümde ayrı). Yeni ekran bunları ve `satir()`/`liste()` satırlarını kullanır.
- **`araclar/denetle-deneme.mjs`**: deneme dosyası denetimi (sayı, sıra, harf dağılımı, boş alan, çözüm, şekil, `kontrol`, havuzla ve birbiriyle benzerlik, plandaki şekil/öncüllü/olumsuz sayısı). `npm test` içinde çalışır.
- **`araclar/plan.mjs`**: `DENEME-PLANI.md`'deki sayılar, denetimin okuduğu biçimde.
- Kayıtta yeni alanlar: `denemeYarim` (süren deneme), `optik` (deneme başına yarım optik form), `sonuclar` (son 30 sonuç, soru soru), `gorulen` (görülmüş denemeler), `ayar.sureGizli`, `sorum` (öğrencinin soruları; fotoğraf burada değil, IndexedDB'de). Tam denemenin ders netleri eskisi gibi `deneme` listesine de yazılır. `v` hâlâ 1: eski kayıt olduğu gibi açılır.

## Deneme dosyası nasıl eklenir
1. `icerik/deneme-01.json` yaz (biçim: `ICERIK-KURALLARI.md`, son bölüm). Eksikken durabilir, öğrenci görmez.
2. `npm test` temiz olsun; “not” satırları plandan sapmayı söyler.
3. id'yi `sinav-yapisi.json` → `hazirlanan` listesine ekle, gönder; canlıda `araclar/oynat.html?d=deneme-01` ile baştan sona oynat, kitapçığa bak.
4. Altı ders tamamlanıp oynatma “HEPSİ TAMAM” deyince id'yi `denemeler` listesine taşı, `node araclar/paket.mjs`.

## Nasıl denenir
- `npm test`: motor testleri ve bütün içerik.
- `npm run oyna`: denemeyi gerçek uygulama koduyla baştan sona oynatır, saati ileri alır (jsdom gerekir, tarayıcı gerekmez).
- `araclar/oynat.html?d=deneme-01`: bir denemeyi gerçek tarayıcıda, gerçek düğmelerle baştan sona çözer; aynı cevapları optik formdan işler, iki sonucu ve eski bir öğrenci kaydını karşılaştırır, kitapçıkta taşan sayfa arar. Canlı adresten açılır, yalnız önizleme kaydını kullanır.
- `araclar/sekil-bak.html?d=deneme-02`: bir denemenin bütün şekillerini yan yana açar, üst üste binen yazıları arar (`&ders=matematik`, siyah beyaz baskı için `&gri=1`).
- `araclar/oynat-defter.html`: soru defterimi gerçek düğmelerle dener (fotoğraf, kırpma, konum bilgisinin silinmesi, tekrar, silme, yer dolması, hata bildirimi).
- `araclar/oynat-arayuz.html`: 35 ekranı iki telefon genişliğinde açar (yana taşma, 44 piksel, adsız öge, geri yolu), odak sayacını, iki turu, haftalık görseli ve raporu dener.
- `araclar/oynat-yonetici.html`: isimle girer, bütün ekranları, konuları, adımları ve denemeleri kilitsiz açar, çıkınca öğrenci kaydının harfi harfine aynı kaldığına bakar. Sınama kelimesi `yonetici.js` içindedir ve yalnız `?onizleme`'de geçer.
- `?onizleme=ad`: önizleme kaydı kendi adıyla durur; aynı anda süren denemeler birbirinin kaydını bozmaz (araçlarda `&ek=ad`).
- `araclar/bak.html?h=bugun,konular,defter`: birkaç ekranı dolu bir öğrenci kaydıyla yan yana açar.
- **Göndermeden bakmak:** `sh araclar/gonder.sh <n>` çalışılan hâli `araclar/on/<n>/` altına kopyalar ve yalnız onu gönderir; kök, yani öğrencinin gördüğü sürüm değişmez. Araçlara `&u=on/<n>/` eklenince kopya denenir. Aşama bitince `node araclar/on-yayin.mjs sil`, `sh araclar/yayinla.sh "mesaj"`.
- `?onizleme`: uygulamayı geçici soruların göründüğü önizlemede açar. Kaydı ayrıdır, öğrencinin defterine dokunmaz, hiçbir yerden bağlantı verilmez.
- `araclar/ekran.html?s=soru&w=360,414&tema=koyu`: istenen ekranı telefon genişliğinde yan yana açar (seçenekler dosyanın başında). Yerel tarayıcı olmayan ortamda gönderdikten sonra canlı adresten bakmak için. `&d=deneme-01` eklenince geçici sorular yerine gerçek deneme dosyasını açar (`i=0`-`49` sözel, `o=1` ile `i=0`-`39` sayısal sorular). `s=kitapcik&baski=1&yan=0.42&w=1880`: basılacak bütün sayfalar yan yana.
- `python3 araclar/uctan.py`, `tara.py`: Chrome olan bir makinede.

## Kararlar
**1. aşama**
- “Sınav gibi” sınavı ders denemesine dönüştü: aynı soru havuzu, aynı süre, aynı geçme kuralı; ekranı ve sonucu yenilendi. 1.3'te yarım kalan sınav taşınır, en az 5 dakikası kalır.
- Ders denemesinde konu seçilirse geçme sınavı sayılmaz (kolay konu seçip kapıyı geçmesin), gelişim çizgisine de girmez. Seçilen konularda yeterli soru yoksa soru ve süre birlikte azalır.
- Ders denemesi yalnız şıklı soru kullanır; üst basamak sorusu yetmezse 3. basamaktan tamamlar.
- Süre dakika olarak yazar, saniye saymaz; son dakikada “Son 1 dk” der. Sakin kalsın diye.
- Mola süresizdir. İkinci oturumun süresi başlatınca işler.
- Tam denemede şıklar karışmaz, dosyadaki sıra kitapçıktaki sıradır (3. aşamadaki yazdırma ve optik için şart).
- Tek cevap bile verilmiş bir tam deneme “görülmüş” sayılır; sonraki çözüm “tekrar” olur. Tekrar; gelişim çizgisine, şimdiki nete ve yaklaşık puana girmez.
- Konu haritası: %75 ve üstü oturmuş, %40'ın altı çalışılacak, arası az kaldı. Renge ek olarak simge ve sayı var.
- “En hızlı kazanç”: kaçan netin yaklaşık puan karşılığı en yüksek konu.
- Uzun soru: hedef sürenin bir buçuk katı ve en az 2 dakika.
- “Yanlışlarımdan deneme” en çok 20 soru getirir; çözülen soru tuzak defterinde bir adım ilerler.
- Türkçe'deki olumsuz kök sayısı ölçülmedi, kaynaktaki 7 esas alındı. Fen'in şekilsiz altı sorusundan yalnız 19. soru kesin; toplam 14 tutulur.

**2. aşama**
- Cevap anahtarını görmeyen iki ayrı çözüm yapıldı (50 soru, 100 cevap): 100'ü de anahtarla aynı. Yine de bir din sorusunda ikinci bir şık savunulabiliyordu, şık değiştirildi. İfadesi değişen 28 soru üçüncü kez, yine anahtarsız çözüldü: hepsi tuttu.
- Çözüm, ipucu ve yanlış şık açıklamaları ayrıca okundu; cevabı ele veren ipuçları ve metinde olmayan sözü tırnak içinde aktaran yerler düzeltildi.
- Bilgiler kaynaktan bakıldı (kanun ve kuruluş tarihleri, parti programı, hadisler, yazım). Kaynağı açılmadan, genel bilgiyle yazılanlar: hac hadisinin sözü (metinde yalnız dolaylı geçiyor), Sivas Kongresi'nde mandanın kesin reddi, Anadolu Ajansının kuruluş ayı, şemadaki bazı muharebe ve antlaşma ayları.
- **Zorluk ölçülmedi.** Çözenlerin tahmini, soruların plandaki doğru oranı hedefinden kolay kaldığı yönünde (en çok Türkçe ve İngilizce). Öğrenciler çözünce sonuçlara bakılıp ayarlanacak; sayısal oturumda çeldiriciler baştan daha güçlü kurulmalı.
- Kelime sayısı plana yakın: Türkçe 102 (plan 110), İnkılap 87 (100), Din 72 (80), İngilizce 100 (90). Denetim bunları “not” olarak yazar, hata değildir.
- Hedef sürelerin toplamı 72 dakika; oturum 75 dakika.

**3. aşama**
- 40 sayısal sorunun hepsinde matematik ve sayısal Fen cevapları kodla hesaplandı (`kontrol` alanı, `npm test` içinde). Cevap anahtarını görmeyen iki ayrı çözüm yapıldı (40 soru, 80 cevap): 80'i de anahtarla aynı. Çözenlerin ve ayrıca okuyanın itirazlarıyla 13 soru yeniden yazıldı ya da düzeltildi; değişenler üçüncü kez, yine anahtarsız çözüldü, hepsi tuttu.
- 30 şeklin hepsi renkli ve siyah beyaz görüntü olarak açıldı, ölçü ve oranı soruyla karşılaştırıldı; on kadarında yazı ve ölçü çizgisi düzeltildi.
- **Zorluk ölçülmedi.** Çözenlerin tahmini Matematik'te yaklaşık 0,43, Fen'de 0,61 doğru oranı; plandaki hedef 0,28 ve 0,45. Yani sayısal da plandan kolay kalmış görünüyor. Gerçek sonuçlar gelince 2. denemede ayarlanacak.
- Matematik 53 kelime (plan 60), Fen 81 kelime (plan 115). Hedef sürelerin toplamı 80 dakika.
- Kitapçık: her oturumun ilk yaprağı kurallar ve cevap kâğıdı, sonra iki sütun sorular. Soru sütuna bölünmez; her ders yeni sayfadan başlar; Matematik sorularının altında karalama yeri kalır. Kitapçıkta cevap yoktur, kendi sorularımız olduğu ve resmî sınav olmadığı yazar.
- Sayfa boyu yazı tipi indikten sonra ölçülür; kenar boşluğu `@page` ile gelir, sayfa kutusu ondan biraz küçüktür ki boş sayfa çıkmasın.
- Kökteki I, II, III yargıları `kokBicim` ile ayrı satırlara, ince yazıyla dizilir (bütün sorularda).
- Optik form: tek oturum işlenip bitirilmek istenirse öbür oturumun boş sayılacağı söylenir, “Sonra devam ederim” öne çıkar. Aynı deneme ekranda yarımsa optik açılmaz. Kâğıtta süre bilinmediği için sonuçta süre bölümü çıkmaz, “Kâğıttan işlendi” yazar.

**4. aşama**
- Kendi sorusu üç kez, 1, 3 ve 7 gün arayla çözülünce kapanır; çözülemezse yarına döner. Aynı gün iki kez çözmek ilerletmez. Günlük plana tuzak defterinden sonra, en çok 3 soru olarak girer.
- Fotoğraf her zaman yeniden çizilip JPEG yapılır; konum ve telefon bilgisi böyle silinir (gerçek tarayıcıda, içine sahte konum konmuş bir dosyayla denendi).
- Notu ve doğru şıkkı çözmeden önce göstermeyiz. Doğru şık yazılmamışsa “Çözebildin mi?” diye sorarız.
- Kendi sorusunu yalnız bitirdiği konudan yazar; her yanlış şıkkın tuzağı zorunludur. Kart varsayılan olarak cevapsız gider.
- Yedek alma ve geri yükleme yok (proje sahibinin kararı, 30 Aralık 2026): dışarıdan dosyayla kayıt değiştirilemesin. Yeniden eklenmez. Fotoğraf deposunu yalnız “Defterimi sil” boşaltır.
- Hata bildirimi beş hazır seçenek ve isteğe bağlı bir cümledir; soru kimliği ve sürümle paylaş menüsüne gider. Deneme sonucundaki her sorunun altında da vardır.

**5. aşama**
- Ders bir veri dosyasıdır (`icerik/ders-<konu>.json`), `araclar/dersler/<konu>.py` ile yazılır, `node araclar/ders-liste.mjs` listeyi çıkarır. Yeni ders için uygulama koduna dokunulmaz.
- Üç hâl: telefonda Türkçe ses varsa okur; yoksa altyazıyla, okuma süresi kadar bekleyerek akar; “hareketi azalt” açıksa hiçbir şey canlanmaz, yazı ve şekil doğrudan gelir. Üçü de gerçek tarayıcıda baştan sona oynatıldı (ses, sahte sesle denendi; gerçek telefon sesi denenmedi).
- Soru yanlışsa bölüm başka bir yoldan anlatılır, sonra ikinci bir soru gelir. İkincisi de yanlışsa doğrusu söylenir ve ders sürer; kimse derste takılı kalmaz.
- Ders izlemek konuyu bitmiş saydırmaz; yalnız günün dakikasına yazılır. Yarım bırakılan ders kaldığı bölümden sürer.
- Ses süresi güvenilmezdir (bazı telefonlar “bitti” demez): okuma süresinin 2,4 katı dolunca ders kendi ilerler.

**Bugün sayfası (2.3)**
- İki tasarım yan yana gösterildi, bu seçildi: günün işi tam genişlikte, dersinin renginde. Üstteki alanda tek iş, tek düğme durur; ikinci bir düğme ya da kutu eklenmez.
- Alandaki resim süs değil, bilgidir: konu adımlarında dokuz basamak (dolu olan bitti, sarı olan sırada, sarı çizgili olan bugünün kalanı), soru sayısı belli işlerde her soru bir kart. Ne basamağı ne sayısı olan işte (sınav, süren deneme) resim yoktur.
- Alanın yerini sırasıyla süren deneme, yarım kalan iş, planın ilk işi, “Bugünlük tamam” ve “Bekleyen iş yok” alır. Aynı konunun art arda gelen adımları tek satırdır.
- Bu sayfada defter çizgisi yoktur; çizgi, üstünde soru çözülen sayfalarda kalır. Koyu görünümde düğme sarı, açık görünümde laciverttir (`--basla`).

**Çözüm anlatımı ve havuz (2.4)**
- Her anlatım satırı iki parçadır: kâğıda yazılan (“ne yaptık”) ve altındaki açıklama (“neden yaptık”). Öğrenci dokundukça ilerler; istersen kendi akar, telefon okur.
- Yanlış şıkların nedeni sorudaki `tuzak` alanından gelir; iki yerde yazılmaz ki çelişmesin. Öğrencinin seçtiği şık işaretlenir.
- Anlatım soru dosyasına yazılmaz: soruya dokunulmadığı için öğrencinin kaydı ve denetimler bozulmaz.
- Havuza 2. basamak da girdi (ısınma soruları). Basamağı geçemeyen öğrenci ikinci denemede aynı üç soruyu değil, havuzdan başka soruları görür.
- Yeni sorular cevap anahtarı görülmeden ikinci kez çözülür; ilk 132 soruda 132 cevap da tuttu. Zorluk ölçülmedi, yalnız tahmin var.
- Güncellemede telefon yalnız değişen dosyaları indirir (`sw.js`, her dosyanın özetini karşılaştırır). Havuz büyüdükçe her sürümde bütün paketin inmesin diye.

**6. aşama**
- Alt menü beş yer: Bugün, Konular, Deneme, Defterim, Yolum. Öbür her ekranın sol üstünde nereye döneceğini adıyla söyleyen bir geri yolu vardır.
- Bugün ekranında tek büyük iş ve tek sarı düğme. Bozulan seri yok: çalışılan gün sayılır, boş gün için söz edilmez. Sayfanın çizimi 2.3'te değişti (aşağıda).
- Net artışı ancak son iki denemede gerçekten en az 1 net arttıysa yazılır. Azaldıysa bir şey denmez.
- Odak sayacı gerçek saatle işler, uygulama kapansa da sürer; yarıda bırakılan dakikalar da sayılır, mola sayılmaz.
- Plan: sınavdan önceki 8 hafta haftada bir tam deneme, son 7 gün yeni konu yok (günlük iş de o hafta yalnız tekrar getirir).
- İki tur: ilk tur, son soruya ya da soru listesine gelince biter. Sonuç, boş ya da işaretli kalanlara dönülüp dönülmediğini söyler. Kâğıtta çözülende bu bölüm çıkmaz.
- Haftalık görselde net ve yanlış sayısı yoktur; önce öğrenci görür, kendisi gönderir.
- Deneme raporu ad, not ve net yazmaz; bırakılan ekran bilgisi yalnız telefondaki kayıtta sayılır, öğrenci göndermeden bir yere gitmez.
- Yazı tipleri önden yüklenir; yedek yazı tipi ölçüsü ayarlı olduğu için ilk açılışta satırlar kaymaz.
- Ders renklerinin hepsi açık ve koyu görünümde en az 5,0 karşıtlıkta. Renk tek başına anlam taşımaz; simge ya da yazı eşlik eder.

**7. aşama**
- 18 ders oldu: Matematik 3, Türkçe 3, Fen 3 (DNA, basınç, mevsimler), İnkılap 3 (Milli Uyanış, Milli Destan, inkılaplar), Din 3 (kader, zekât, din ve hayat), İngilizce 3 (tourism, friendship, in the kitchen). Her biri 3-5 dakika. Hepsi gerçek tarayıcıda baştan sona oynatıldı, bütün tuvallerine bakıldı.
- İngilizce derste telefonun Türkçe sesi konuştuğu için İngilizce sözlerin okunuşu Türkçe harflerle, yaklaşık verilir; doğrusu altyazıda yazılıdır.
- 3 kısa video: köklü sayının dışına çıkarma (90 sn), fiilimsi (79 sn), katı basıncı (66 sn). Hepsi 1 MB'ın altında, sessiz, altyazısı görüntüde. **Konular tahminle seçildi:** öğrencilerin en çok takıldığı konu için elimizde henüz sonuç yok; veri gelince değiştirilebilir.
- Video dokunmadan inmez, düğmede boyutu yazar, internet yoksa derse yönlendirir. Dışarıdan video gömülmez.

**8. aşama**
- 2. deneme 90 soru: Türkçe 20, İnkılap 10, Din 10, İngilizce 10, Matematik 20, Fen 20; 39'u şekilli. Dağılım `DENEME-PLANI.md`'ye göre.
- Sorular cevap anahtarını görmeden iki kez, ayrı ayrı çözüldü; ikisinde de 90 cevabın 90'ı tuttu. Bulunan ifade ve şekil kusurları düzeltildi. Matematik cevapları ayrıca kodla hesaplanır (`kontrol`).
- **Zorluk ölçülmedi, yalnız tahmin var.** Çözenlerin tahmini (parantezde plan): Türkçe 0,63-0,66 (0,47), İnkılap 0,68-0,72 (0,53), Din 0,80 (0,63), İngilizce 0,57-0,60 (0,44), Matematik 0,40-0,45 (0,28), Fen 0,56-0,60 (0,45). Yine plandan kolay görünüyor; en çok sözel bölüm.
- Ortalama kelime: Türkçe 92, İnkılap 89, Din 82, İngilizce 117, Matematik 49, Fen 82 (plan 115).
- İnkılap ve Din bilgilerinin çoğu kaynaktan doğrulandı. Kaynağın kendisi açılamayanlar: Mondros 7. ve 24. maddelerin tam metni, ayet anlamlarının tam sözleri, cemiyet adları. Kütahya-Eskişehir için ders kitaplarındaki 10-24 Temmuz yazıldı; bazı kaynaklar taarruzun başlangıcını 8 Temmuz verir. Öğretmen kontrolü yapılmadı.

**Yönetici görünümü**
- Giriş yolunu proje sahibi seçti: isim kısmına yazılan kelime. **Kelime hiçbir yere açık yazılmaz** (kod, test, belge, commit); kodda tuzlu PBKDF2 özetinin ilk 5 hanesi durur. Kısaltma bilerek: özet kırılsa bile tek bir kelimeyi göstermez. Büyük küçük harf, boşluk, İ/I/ı farkı girişi bozmaz.
- Bu bir güvenlik sınırı değildir: uygulama sunucusuz, depo herkese açık. Panele öğrenci bilgisi ya da gizli bir şey konmaz; görünen her şey zaten yayındaki içeriktir.
- Panelde ad her yerde “Yönetici” yazar; kelime ad olarak kaydolmaz.
- Sekmeler boş görünmesin diye panel örnek bir öğrenciyle açılır (çalışan, ilk gün, sınavı geçemeyen, ilk açılış). Örnekler uydurmadır, kimsenin kaydı değildir.

## Sonraki işler için notlar
- **İlk hamle (2.5) iki konuda deneniyor:** Üslü ifadeler ve Sözel mantık. Gerçek öğrencide önce/sonra sayısı artarsa öbür konulara yayılır. Öğrencinin yanlış yaptığı soruların karalamalı fotoğrafları gelirse, takıldığı yerin bu üç adımdan biri olup olmadığına önce onlardan bakılır. Neden etiketleri ve hamleler yapay zekâyla yazıldı, öğretmen görmedi.
- **Dinleyerek öğrenilen ders sayısı çok az (proje sahibinin notu, 28 Aralık 2026):** 59 konunun yalnız 18'inde oynatılan sesli ders var. Kalan 41 konuya da yazılacak (`araclar/dersler/<konu>.py`, sonra `node araclar/ders-liste.mjs`).
- **Soru havuzunu büyütme (2.4 ile başladı, 28 Aralık 2026'da 2.4.7'de isteğe bağlı durduruldu):** Konu konu durum `belgeler/HAVUZ-DURUMU.md` içinde. Kalanlar: Dönüşüm geometrisi (`donusum`), Geometrik cisimler (`cisim`) ve Söz sanatları (`sanat`) hiç yazılmadı (18'er yeni soru ve 39'ar eski sorunun anlatımı); Fiil çatısı (`cati`) eski sorularının anlatımı yayında, 18 yeni sorusu yazılmadı. Devam etmek için: yazma rehberi `belgeler/COZUM-ANLATIMI.md`, yardımcılar `araclar/soru/ortak.py`, denetim `araclar/soru/denet.mjs` ve `bak.py`, anahtarsız ikinci çözüm `araclar/soru/oku.py <konu> --yeni --kor`. Bu dört konu bitince konu başına ikinci tur (12-18 soru daha) için kapsam yeterli; sonrasında tekrar başlar.
- **Gerçek sonuçlar:** Öğrenciler 1. ve 2. denemeyi çözünce soru soru doğru oranına bak, plandaki hedefle karşılaştır; 3. denemenin zorluğunu buna göre ayarla.
- **Yeni deneme soruları:** Özgün yazılır; gerçek sınavdan ya da yayınevinden soru, kurgu, sayı, şekil alınmaz (yasak kurgu listesi içerik kurallarında). Sayısal cevaplar kodla hesaplanır, öbürleri cevap anahtarı görülmeden ikinci kez çözülür; uyuşmayan soru düzeltilir ya da atılır. Şekiller görüntü olarak açılıp ölçüsüne bakılır. Zorluk hedefi planda.
- **Her aşamada:** hiçbir soru ve anlatım silinmez; önce ve sonra sayılır. Uygulamada başka uygulamanın adı geçmez.

## Ölçüler

| Sürüm | Kart | Konu | Havuz sorusu | Test | Çevrimdışı paket |
|---|---|---|---|---|---|
| 1.3 | 397 | 59 | 1881 | 37 | 9,39 MB |
| 1.4 | 397 | 59 | 1881 | 55 + 14 oynatma | 9,43 MB |
| 1.5 | 397 | 59 | 1881 + 50 deneme | 55 (motor değişmedi, oynatma çalıştırılmadı) | 9,53 MB |
| 1.6 | 397 | 59 | 1881 + 90 deneme | 60, gerçek tarayıcıda 90 soruluk oynatma | 9,67 MB |
| 1.7 | 397 | 59 | 1881 + 90 deneme | 66, gerçek tarayıcıda 21 adımlık soru defteri oynatması | 9,70 MB |
| 1.8 | 397 | 59 | 1881 + 90 deneme | 70, gerçek tarayıcıda 6 dersin üç hâliyle oynatılması | 9,79 MB |
| 1.9 | 397 | 59 | 1881 + 90 deneme | 76, gerçek tarayıcıda 34 ekran iki genişlikte, odak, iki tur, görsel, rapor | 9,83 MB |
| 2.0 | 397 | 59 | 1881 + 90 deneme | 77, gerçek tarayıcıda 12 yeni dersin oynatılması, 35 ekran, video | 9,95 MB |
| 2.1 | 397 | 59 | 1881 + 180 deneme | 77, gerçek tarayıcıda 2. denemenin 90 sorusu ekranda ve optikle | 10,15 MB |
| 2.2 | 397 | 59 | 1881 + 180 deneme | 81, gerçek tarayıcıda yönetici görünümünün 38 ekranı, 59 konusu ve 2 denemesi | 10,18 MB |
| 2.3 | 397 | 59 | 1881 + 180 deneme | 81, gerçek tarayıcıda Bugün sayfasının 9 hâli, 35 ekran iki genişlikte | 10,18 MB |
| 2.4 | 397 | 59 | 2013 + 180 deneme, 318 adım adım anlatım | 93, gerçek tarayıcıda soru çözme ve anlatım, açık ve koyu | 10,91 MB |
| 2.4.1 | 397 | 59 | 2079 + 180 deneme, 477 adım adım anlatım |  | 11,26 MB |
| 2.4.2 | 397 | 59 | 2145 + 180 deneme, 636 adım adım anlatım |  | 11,61 MB |
| 2.4.3 | 397 | 59 | 2211 + 180 deneme, 795 adım adım anlatım | 93 | 11,99 MB |
| 2.4.4 | 397 | 59 | 2481 + 180 deneme, 1425 adım adım anlatım |  | 13,14 MB |
| 2.4.5 | 397 | 59 | 2751 + 180 deneme, 2055 adım adım anlatım |  | 14,34 MB |
| 2.4.6 | 397 | 59 | 3027 + 180 deneme, 2754 adım adım anlatım |  | 15,62 MB |
| 2.4.7 | 397 | 59 | 3081 + 180 deneme, 2964 adım adım anlatım |  | 16,21 MB |
| 2.4.8 | 397 | 59 | 3081 + 180 deneme, 2964 adım adım anlatım | 95 | 16,21 MB |
| 2.5 | 397 | 59 | 3081 + 180 deneme, 40 ilk hamle | 99, gerçek tarayıcıda iki konunun ölçüsü ve 40 sorusu, açık ve koyu | 16,24 MB |
| 2.5.1 | 397 | 59 | 3081 + 180 deneme, 40 ilk hamle, 14 örnek | 99 | 16,25 MB |
| 2.5.2 | 397 | 59 | 3081 + 180 deneme, 40 ilk hamle, 14 örnek | 99 | 16,25 MB |
| 2.5.3 | 397 | 59 | 3081 + 180 deneme, 40 ilk hamle, 28 örnek | 99 | 16,25 MB |
| 2.5.4 | 397 | 59 | 3081 + 180 deneme, 40 ilk hamle, 28 örnek | 98 | 16,25 MB |
| 2.5.5 | 397 | 59 | 3081 + 180 deneme, 40 ilk hamle, 28 örnek | 98 | 16,25 MB |

## Sürüm notları
**2.5.5 (1 Ocak 2027):** Adsız kullanım sayısı eklendi (`js/sayac.js`, GoatCounter): hangi konu ve adım açıldı, bitti, hangi soru yanlış yapıldı. Ad, cevap, net, not, fotoğraf gitmez; “Zorlanıyorum”, not ve aile ekranları sayılmaz. Ayarlar’dan kapatılır. Yönetici ve önizleme görünümü sayılmaz. Defterin olduğu gibi durur.

**2.5.4 (30 Aralık 2026):** Ayarlardan yedek alma ve yedek yükleme kaldırıldı. Fotoğraf kırparken ekran artık yana kaymaz. Defterin olduğu gibi durur.

**2.5.3 (29 Aralık 2026):** Her hamleye “Sınavda böyle gelir” örneği geldi: aynı hamle, hikâyenin içine saklanmış hâliyle. Önce kendin denersin, dokununca satır satır çözümü açılır. Defterin olduğu gibi durur.
**2.5.2 (29 Aralık 2026):** Üslü ifadeler hamlelerinin örneklerinde satır atlanmıyor: 9^4'ün neden 3^8 olduğu gibi ara adımlar da yazıyor. Defterin olduğu gibi durur.
**2.5.1 (29 Aralık 2026):** İlk hamle kartlarında “Bunu görürsen” ve “Bunu yap” ayrı renkli kutularda, büyük yazıyla. Her hamleye satır satır çözülen kısa bir örnek eklendi. Defterin olduğu gibi durur.
**2.5 (29 Aralık 2026):** “İlk hamle” geldi: uzun soruyu çözmeden önce ne istediğini, hangi sözün işe yaradığını ve nereden başlanacağını çalışırsın. Şimdilik Üslü ifadeler ve Sözel mantık konularında, 20'şer soru. Önce ve sonra kısa bir ölçü var; “Neden kaçırıyorsun?” bölümü yanlışlarının türünü gösterir. Defterin olduğu gibi durur.
**2.4.8 (28 Aralık 2026):** Soru çöz sayfasında ders değiştirme düzeldi: Matematik, Fen, İnkılap, Din ve İngilizce düğmeleri artık çalışıyor. Defterin olduğu gibi durur.
**2.4.7 (28 Aralık 2026):** Eşlik ve benzerlik, cümlenin ögeleri ve anlatım bozuklukları konularına 54 yeni soru geldi, bu üç konu ile fiil çatısının bütün eski sorularının çözümü adım adım anlatıma geçti. İki tam denemenin 180 sorusunun hepsinde de adım adım, canlanan çözüm var. Defterin ve deneme sonuçların olduğu gibi durur.
**2.4.6 (28 Aralık 2026):** Besin zinciri, madde döngüleri, elektrik; doğrusal denklemler, eşitsizlikler, üçgenler; sözel mantık, görsel okuma, yazım ve noktalama; dış politika, Atatürk’ün ölümü ve sonrası; Science ve Natural Forces konularına 276 yeni soru geldi, bu 13 konunun bütün çözümleri adım adım anlatıma geçti. Defterin olduğu gibi durur.
**2.4.5 (28 Aralık 2026):** Mutasyon ve biyoteknoloji, kimyasal tepkimeler, asitler ve bazlar; sözcükte anlam, cümlede anlam, metin yapısı; Bir Kahraman Doğuyor, Atatürkçülük ve inkılaplar, demokratikleşme; The Internet, Adventures ve Chores konularına 270 yeni soru geldi, bu 12 konunun bütün çözümleri adım adım anlatıma geçti. “Yalnız I, I ve II” gibi numaralı şıklar artık sınavdaki gibi küçükten büyüğe sıralı geliyor. Çözümde öbür şıklar konuşulurken şeklin tamamı görünüyor. Defterin olduğu gibi durur.
**2.4.4 (28 Aralık 2026):** Fen (basit makineler, kalıtım, periyodik sistem), Matematik (olasılık, veri analizi, cebirsel ifadeler), İngilizce (In the Kitchen, On the Phone, Teen Life) ve Din (Din ve Hayat, Hz. Muhammed’in Örnekliği, Kur’an-ı Kerim) konularına 270 yeni soru geldi; bu 12 konunun bütün sorularının çözümü adım adım anlatıma geçti. Defterin olduğu gibi durur.
**2.4.3 (28 Aralık 2026):** Zekât ve Sadaka, Çarpanlar ve Katlar, Isı konularına 66 yeni soru geldi; bu konuların bütün sorularının çözümü adım adım anlatıma geçti. Dar telefonda ve büyük yazıda taşan çözüm tabloları artık sığıyor. Defterin olduğu gibi durur.
**2.4.2 (27 Aralık 2026):** DNA ve Genetik Kod, Milli Uyanış ve Fiilimsiler konularına 66 yeni soru geldi; bu konuların bütün sorularının çözümü adım adım anlatıma geçti. Defterin olduğu gibi durur.
**2.4.1 (27 Aralık 2026):** Kareköklü İfadeler, Mevsimler ve İklim, Friendship konularına 66 yeni soru geldi; bu konuların bütün sorularının çözümü adım adım anlatıma geçti. Defterin olduğu gibi durur.
**2.4 (27 Aralık 2026):** Çözümler artık adım adım canlanıyor: önce ne istendiğini anlıyorsun, sonra her satırın neden öyle yapıldığını görüyorsun; şekiller kendini çiziyor, öbür şıkların neden olmadığı ve kısa bir örnek de var. “Soru çöz” geldi: konuyu, düzeyi ve sayıyı seç, istediğin kadar çöz; çözmediklerin ya da yanlışların ayrı seçilir. Basınç, Milli Destan, Kader İnancı, Tourism, Üslü İfadeler ve Ana Düşünce konularına 132 yeni soru eklendi. Defterin olduğu gibi durur.
**2.3 (27 Aralık 2026):** Bugün sayfası yeniden tasarlandı: günün işi üstte, büyük ve dersinin renginde; kaçıncı adımda olduğun ve kaç dakika süreceği hemen altında. “Sonra” listesindeki bir işe dokununca doğrudan o iş başlar. Netin ve haftan daha sade çizildi. Defterin olduğu gibi durur.
**2.2 (26 Aralık 2026):** Kâğıtta izle ve “çözümü kâğıtta gör” düzeldi: 1.6'dan beri yazı satırı sayfa boyunca boş yer kaplıyordu. İlk açılışta isim yazıp klavyeden onaylamak da yeter. Geliştirici için yönetici görünümü eklendi; öğrencinin ekranında değişen bir şey yok, eski defter olduğu gibi durur.
**2.1 (26 Aralık 2026):** 2. deneme geldi: 90 yeni soru, 39'u şekilli. Ekranda çözülür ya da kitapçığı yazdırılıp optik formdan işlenir. Eski defterin olduğu gibi durur.
**2.0 (25 Aralık 2026):** Ders izle 18 derse çıktı: Fen, İnkılap, Din ve İngilizce de geldi. Üç konuya (kareköklü ifadeler, fiilimsiler, basınç) altyazılı kısa video eklendi; internetle açılır, boyutu önceden yazar. Eski defterin olduğu gibi durur.
**1.9 (25 Aralık 2026):** Arayüz baştan düzenlendi: Bugün ekranında tek büyük iş, her dersin kendi rengi ve simgesi, alt menüde Deneme, her ekranda adıyla yazan geri yolu. Odak sayacı (25 dakika çalışma, 5 dakika mola), sınava kadar plan, denemeden önce iki tur taktiği, haftanın görseli ve tek düğmeyle deneme raporu eklendi. Eski defterin olduğu gibi durur.

**1.8 (25 Aralık 2026):** Ders izle geldi: defter kendi yazar, kendi çizer, telefon Türkçe okur, altyazı hep açıktır; arada durup sorar, bilemezsen başka türlü anlatır. İlk 6 ders: üslü sayıların kuralları, karekökü sadeleştirmek, olasılık, ana düşünce, fiilimsiler, cümlenin ögeleri. İnternetsiz çalışır.

**1.7 (25 Aralık 2026):** Soru defterim geldi: takıldığın soruyu fotoğrafla ya da yaz, 1, 3 ve 7 gün sonra yeniden dene, konusunun anlatımına ve 5 benzer soruya tek dokunuşla geç, istersen soruyu ve notunu tek görsel olarak birine gönder. Bitirdiğin konudan kendi sorunu yazabilirsin. Yedek fotoğraflı ya da fotoğrafsız alınır. “Bu soruda hata var” hazır seçeneklerle paylaş menüsünü açar.

**1.6 (25 Aralık 2026):** 1. deneme açıldı: 90 özgün soru, iki oturum, gerçek sınavdaki sıra ve süre. Sayısal oturumun 40 sorusu ve 30 şekli yazıldı. Deneme kâğıtta da çözülebilir: A4 kitapçık yazdırılır, cevaplar “Optik formu doldur”dan işlenir, sonuç ekranda çözülmüş gibi çıkar.

**1.5.1 (25 Aralık 2026):** Bugün ekranına ve Ayarlar’a “Uygulamayı paylaş” düğmesi eklendi; yalnız bağlantı gider.

**1.5 (25 Aralık 2026):** 1. denemenin sözel oturumu yazıldı: 50 özgün soru, 7 şekil, 1 resimli şık sorusu. Sayısal oturum gelene kadar öğrenciye görünmez; uygulamada başka değişiklik yok.

**1.4 (25 Aralık 2026):** Ders denemesi yenilendi: gerçek saatle işleyen süre, süreyi gizleme, son 10 ve son 1 dakika uyarısı, “sonra bak”, soru ızgarası, optik form, konu seçme. Sonuçta net tablosu, hedefe uzaklık, konu haritası, süre dökümü, yanlışlardan deneme, konudan tekrar sına, net çizgisi. İki oturumlu tam denemenin motoru hazır; soruları gelene kadar görünmez.

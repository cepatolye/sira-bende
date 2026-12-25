# Geliştirme yol haritası

Yeni oturum buradan devam eder. Her çalışmada **tek aşama** yapılır, bitirilir, gönderilir, durulur. Sıra değişmez.
Önce oku: `README.md`, `belgeler/ANAYASA.md`, `belgeler/ICERIK-KURALLARI.md`, `belgeler/DENEME-PLANI.md`, `js/`.

**Şu an:** 2. aşama bitti (sürüm 1.5, 25 Aralık 2026). Sıradaki: **3. aşama, 1. denemenin sayısal oturumu (40 özgün soru ve şekiller), kitapçık yazdırma ve “optik formu doldur”.**

## Aşamalar

| # | İş | Bitti sayılması için | Durum |
|---|---|---|---|
| 1 | Bu dosya, deneme planı düzeltmesi, deneme motoru, sonuç ekranı, testler | Geçici soru dosyasıyla tam deneme baştan sona oynanıyor, yayında görünmüyor | Bitti |
| 2 | 1. deneme, sözel: 50 özgün soru | Cevap anahtarını görmeyen ikinci çözüm tutuyor, denetim temiz | Bitti |
| 3 | 1. deneme, sayısal: 40 özgün soru ve şekiller; kitapçık yazdırma ve “optik formu doldur” | Tam deneme yayında | Sırada |
| 4 | Soru defterim (öğrencinin kendi sorusu) ve hata bildirme düğmesinin paylaş menüsü | Fotoğraf ekleme, tekrar ve yedek gerçek akışta çalışıyor | |
| 5 | Ders oynatıcısı ve ilk 6 ders (Matematik 3, Türkçe 3) | Sesli, sessiz ve hareketsiz üç hâli de çalışıyor | |
| 6 | Arayüz, odak sayacı, iki tur taktiği, haftalık özet görseli, öğrenci raporu | Ekran görüntüleri kontrol edildi | |
| 7 | Kalan 12 oynatılan ders, 3 kısa videoluk pilot | Boyut sınırları tutuyor (video en çok 4 MB, çevrimdışı pakete girmez) | |
| 8 | 2. deneme | 2. ve 3. aşamadaki ölçülerle | |

## Ne var
- **`icerik/sinav-yapisi.json`**: oturumlar, ders sırası, soru sayısı, süre; ders denemesi süreleri; uyarı dakikaları; `denemeler` = öğrenciye açık tam denemelerin listesi (**şimdilik boş, bu yüzden tam deneme görünmüyor**).
- **`icerik/deneme-01.json`**: 1. denemenin sözel 50 sorusu (Türkçe 20, İnkılap 10, Din 10, İngilizce 10). Matematik ve Fen 3. aşamada aynı dosyaya eklenir; dosya listeye alınana kadar öğrenci görmez.
- **`js/deneme.js`**: motor. Süre, oturum, mola, seçim, harf dağılımı, sonuç, konu haritası, kazanç, süre özeti, kayıt onarımı ve 1.3 kaydının geçişi.
- **`js/deneme-ekran.js`**: `#/denemeler` (seçim, sonuçlar, gelişim), `#/tam/<id>` (başlangıç), `#/sinav` (soru, ızgara, son kontrol, mola), `#/sonuc/<t>`.
- **`araclar/denetle-deneme.mjs`**: deneme dosyası denetimi (sayı, sıra, harf dağılımı, boş alan, çözüm, şekil, `kontrol`, havuzla ve birbiriyle benzerlik, plandaki şekil/öncüllü/olumsuz sayısı). `npm test` içinde çalışır.
- **`araclar/plan.mjs`**: `DENEME-PLANI.md`'deki sayılar, denetimin okuduğu biçimde.
- Kayıtta yeni alanlar: `denemeYarim` (süren deneme), `sonuclar` (son 30 sonuç, soru soru), `gorulen` (görülmüş denemeler), `ayar.sureGizli`. Tam denemenin ders netleri eskisi gibi `deneme` listesine de yazılır. `v` hâlâ 1: eski kayıt olduğu gibi açılır.

## Deneme dosyası nasıl eklenir
1. `icerik/deneme-01.json` yaz (biçim: `ICERIK-KURALLARI.md`, son bölüm). Eksikken durabilir, öğrenci görmez.
2. `npm test` temiz olsun; “not” satırları plandan sapmayı söyler.
3. Altı ders tamamlanınca id'yi `sinav-yapisi.json` → `denemeler` listesine ekle, `node araclar/paket.mjs`.

## Nasıl denenir
- `npm test`: motor testleri ve bütün içerik.
- `npm run oyna`: denemeyi gerçek uygulama koduyla baştan sona oynatır, saati ileri alır (jsdom gerekir, tarayıcı gerekmez).
- `?onizleme`: uygulamayı geçici soruların göründüğü önizlemede açar. Kaydı ayrıdır, öğrencinin defterine dokunmaz, hiçbir yerden bağlantı verilmez.
- `araclar/ekran.html?s=soru&w=360,414&tema=koyu`: istenen ekranı telefon genişliğinde yan yana açar (seçenekler dosyanın başında). Yerel tarayıcı olmayan ortamda gönderdikten sonra canlı adresten bakmak için. `&d=deneme-01` eklenince geçici sorular yerine gerçek deneme dosyasını açar (`i=0`-`49` sözel sorular).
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

## Sonraki aşamalar için notlar
- **2 ve 3 (sorular):** Özgün yazılır; gerçek sınavdan ya da yayınevinden soru, kurgu, sayı, şekil alınmaz (yasak kurgu listesi içerik kurallarında). Sayısal cevaplar kodla hesaplanır, öbürleri cevap anahtarı görülmeden ikinci kez çözülür; uyuşmayan soru düzeltilir ya da atılır. Şekiller görüntü olarak açılıp ölçüsüne bakılır. Zorluk hedefi planda.
- **3 (kâğıt):** Yazdır: iki sütun, A4, siyah beyazda okunur, tarayıcının yazdırmasıyla. “Optik formu doldur”: kâğıttaki cevaplar işlenir, aynı sonuç ekranı çıkar.
- **4 (Soru defterim):** Fotoğraflar yalnız telefonda (IndexedDB, uzun kenar 1400 px, JPEG, konum bilgisi silinir), uygulama havuzuna karışmaz. Tekrar 1, 3, 7 gün. Uygulama fotoğraftaki soruyu çözmez; konu anlatımı, “Soruyu tanı” ve 5 benzer soru önerir. Yedek fotoğraflı ve fotoğrafsız.
- **5 ve 7 (ders oynatıcısı):** `anlat-*.json` üstüne; telefonun kendi Türkçe sesi, altyazı hep açık, `oku` alanı, 60-90 saniyede bir soru, `prefers-reduced-motion`. Animasyon veri olarak tanımlanır (`yaz`, `ciz`, `vurgula`, `soluklastir`, `tasi`, `renklendir`).
- **6 (arayüz):** Defter kimliği korunur; renk, boşluk, köşe değişken olur; ders renkleri ve simgeleri; yazı tipleri önden yüklenir; ana ekran “bugün ne yapacağım?” sorusuna cevap verir; bozulan seri yok. Dokunma alanı en az 44 px, karşıtlık WCAG AA.
- **Her aşamada:** hiçbir soru ve anlatım silinmez; önce ve sonra sayılır. Uygulamada başka uygulamanın adı geçmez.

## Ölçüler

| Sürüm | Kart | Konu | Havuz sorusu | Test | Çevrimdışı paket |
|---|---|---|---|---|---|
| 1.3 | 397 | 59 | 1881 | 37 | 9,39 MB |
| 1.4 | 397 | 59 | 1881 | 55 + 14 oynatma | 9,43 MB |
| 1.5 | 397 | 59 | 1881 + 50 deneme | 55 (motor değişmedi, oynatma çalıştırılmadı) | 9,53 MB |

## Sürüm notları
**1.5.1 (25 Aralık 2026):** Bugün ekranına ve Ayarlar’a “Uygulamayı paylaş” düğmesi eklendi; yalnız bağlantı gider.

**1.5 (25 Aralık 2026):** 1. denemenin sözel oturumu yazıldı: 50 özgün soru, 7 şekil, 1 resimli şık sorusu. Sayısal oturum gelene kadar öğrenciye görünmez; uygulamada başka değişiklik yok.

**1.4 (25 Aralık 2026):** Ders denemesi yenilendi: gerçek saatle işleyen süre, süreyi gizleme, son 10 ve son 1 dakika uyarısı, “sonra bak”, soru ızgarası, optik form, konu seçme. Sonuçta net tablosu, hedefe uzaklık, konu haritası, süre dökümü, yanlışlardan deneme, konudan tekrar sına, net çizgisi. İki oturumlu tam denemenin motoru hazır; soruları gelene kadar görünmez.

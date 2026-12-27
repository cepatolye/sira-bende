# İçerik kuralları (konu dosyası yazan herkes okur)

Her konu tek dosyadır: `icerik/<id>.json` (UTF-8, geçerli JSON). Hedef: 8. sınıf, 2026-2027'de okutulan (2018) program, LGS.
Okur 13-14 yaşında. Dil: sıcak, kısa, saygılı. Bebek dili yok, nutuk yok, emoji yok, "kolay" deme ("bunu herkes yapar" utandırır).
"Dikkatsizsin" deme; tuzağı anlat. Sorular ÖZGÜN: MEB ya da yayınevi sorusunu kopyalama, sayısını değiştirip kullanma.
Gerçek kişi, marka, siyaset, din, şiddet yok. İsimler çeşitli, köy/ilçe/şehir hayatı dengeli olsun. Tutarlar inandırıcı olsun.

## Metin işaretleri (yalnız bunlar; HTML ve LaTeX yasak)
- Üs: `2^{10}`, `10^{-3}`  ·  Kök: `√{12}`, `3√{2}`  ·  Kesir: `{{a|b}}` (iç içe olabilir)
- Kalın: `**metin**`  ·  Fosforlu: `==metin==`  ·  Altı çizili: `__metin__` (Türkçe sorularında)
- Satır sonu: `\n`. Çarpma `×` ya da `·`, eksi `−` (metinde), ondalık virgül (`0,25`).

## Alanlar
```json
{
 "id": "uslu", "ders": "matematik", "ad": "Üslü ifadeler",
 "soz": "Bu konu bitince ne yapabileceğini anlatan tek cümle.",
 "nerede": "Gerçek hayatta nerede işe yarar, 1-2 cümle.",
 "onkosul": ["baska-konu-id"],
 "temel": [ {"baslik":"6-7. sınıftan lazım olan şey", "metin":"en fazla 40 kelime", "ornek":"..."} ],
 "hap": [ {"baslik":"en fazla 5 kelime", "metin":"en fazla 35 kelime", "ornek":"tek satır", "tuzak":"en sık hata, 1 cümle"} ],
 "gorsel": [ {"baslik":"...", "svg":"<svg viewBox='0 0 320 200'>...</svg>",
              "balon":[ {"x":50,"y":30,"metin":"en fazla 12 kelime"} ] } ],
 "kagit": [ {"soru":"...", "satir":[ {"yaz":"kâğıda yazılan satır", "balon":"neden, en fazla 12 kelime"} ], "sonuc":"48"} ],
 "sorular": [ ... ],
 "hata": [ {"soru":"...", "satir":["1. satır","2. satır","..."], "yanlis":1, "neden":"o satır neden yanlış", "dogrusu":"satırın doğrusu ve sonuç"} ],
 "soy": [ {"cumle":[ {"t":"Cümle.", "g":true} ], "asil":"Sorunun bir cümlelik özü"} ]
}
```
Adetler: temel 1-3, hap 4-6, gorsel 1-2 (balon 2-5, x/y yüzde 0-100), kagit 2-3 (satır 3-7), hata 3, soy 2 (cümle 4-8; g=true: çözmek için gerekli).
`yanlis` 0'dan başlar. Hata sorusunda yalnız BİR satır yanlıştır (sonraki satırlar o yanlışı taşıyabilir; ilk yanlış satırı işaretle).

### sorular (konu başına tam 27)
```json
{"id":"uslu-01", "rol":"yoklama", "basamak":2,
 "metin":"(isteğe bağlı) okuma parçası ya da hikâye", "kok":"Asıl soru cümlesi?", "sekil":"(isteğe bağlı) <svg ...>",
 "sik":["A","B","C","D"], "dogru":2, "tuzak":["bu şıkkı seçen ne düşündü","...",null,"..."],
 "ipucu":["ilk küçük ipucu","daha açık ipucu, cevabı söylemez"],
 "cozum":["adım 1","adım 2"], "sure":60,
 "kontrol":{"ifade":"2**8", "sonuc":256}}
```
- `rol` dağılımı: yoklama 5 (basamak 1,1,2,3,4) · calis 12 (her basamaktan 3) · kanit7 5 (basamak 2,2,3,3,4) · kanit21 5 (2,3,3,4,4).
- Basamak: 1 anla (anlamı kavra) · 2 kuralı kullan · 3 hayata bağla (kısa hikâye) · 4 sınav seviyesi (yeni nesil, çok adımlı, gerekirse uzun metin).
- Şıklı soruda `dogru` 0'dan başlar, 4 şık, hepsi farklı; doğru şıkların yeri dengeli dağılsın; `tuzak` 4 elemanlı, doğru şıkta null.
- Matematikte basamak 1-2'nin en az yarısı şıksız olsun: `sik/dogru/tuzak` yerine `"cevap":"7"` (yalnız tam sayı; eksi için `-7`) yaz.
- `kontrol` matematikte ZORUNLU: JavaScript ifadesi soruyu verilerden hesaplar (cevabı düz sayı yazmak yasak). Ortak yardımcılar: `Math`, `ebob(a,b)`, `ekok(a,b)`, `asalMi(n)`, `aralik(a,b)` (iki uç dahil dizi). `sonuc` sayı, metin ya da true olabilir. Şıksız soruda sonuc = cevap.
- Şıklar uygulamada karıştırılır: hiçbir yerde "A şıkkı", "yukarıdaki şık", "hepsi", "hiçbiri" yazma. Türkçede "I ve II" tipi şık olabilir.
- `sure` saniye: basamak 1-2 için 30-60, 3 için 60-90, 4 için 90-150.
- `cozum` 1-6 satır; her satır bir işlem ya da tek gerekçe. Soru `metin` alanı gereksizse yazma.
- Kanıt soruları çalışma sorularının sayısı değişmiş hali OLMASIN, başka bağlamda sorsun.

## Şekil (svg) kuralları
Yalnız: svg, g, path, line, polyline, polygon, rect, circle, ellipse, text, tspan. Boyut vermeden `viewBox` yaz, genişlik 320 olsun.
Renk için yalnız sınıf: `c-cizgi` (ana çizgi, dolgusuz), `c-ince` (ince yardımcı çizgi), `c-dolu` (açık mavi dolgu+çizgi), `c-dolu2` (sarı dolgu), `c-dolu3` (yeşil dolgu), `c-yazi` (yazı), `c-vurgu` (kalın vurgu çizgisi). `style`, `fill`, `stroke`, `on*`, `href` yasak. Yazı boyu `font-size` 12-16.
Şekil sorudaki sayılarla ve oranlarla tutarlı olsun, yazılar çizgilere binmesin, kenardan taşmasın. Öznitelikleri tek tırnakla yaz.

## Türkçe konuları için ek
Okuma parçaları senin yazdığın özgün metinler olsun: basamak 1-2'de 20-60 kelime, 3'te 60-110, 4'te 110-190. Tek ve tartışmasız doğru cevap olsun; çeldiriciler metinde geçen ama soruya cevap olmayan ya da metni aşan yargılar olsun.
`tuzak` şunu söylesin: "metinde var ama ana düşünce değil", "metinde hiç yok" gibi. `kagit` bölümünde satırlar bir okurun kâğıtta yaptıklarıdır: altını çiz, tablo çiz, ele. `kontrol` yazılmaz. Dil bilgisi kuralları MEB 8. sınıf kabulüyle, yazım TDK ile uyumlu olsun; tartışmalı örnek kullanma. Bütün Türkçe soruları şıklıdır.

## Ek havuz: `icerik/havuz-<id>.json`
`{"konu":"<id>","sorular":[...]}`. Alanlar üstteki sorularla aynı, `rol` yazılmaz, id `"<id>-h01"` biçiminde. Hepsi 4 şıklı. İlk 12 soru basamak 3 (3 adet) ve 4 (9 adet); 2.4'ten sonra eklenenler basamak 2, 3 ve 4. Yazma rehberi ve çözüm anlatımı: `COZUM-ANLATIMI.md`, konu konu durum: `HAVUZ-DURUMU.md`.
İsteğe bağlı `sikSekil`: 4 svg'lik dizi; şıkkın kendisi şekil/tablo/afiş olduğunda. O zaman `sik` içindeki metin o şeklin kısa sözel betimidir (görmeyen çocuk da çözebilsin), birbirinden farklıdır.
2025-2026 LGS'de ölçülen ve bizde az olan biçimler (havuz bunları kapatır):
- Matematik: 12 sorunun en az 9'u ŞEKİLLİ. Katlama, kesme, birleştirme, iki aşamalı şekil (Şekil I / Şekil II), kapı-araç-düzenek, tablo, grafik, sayı doğrulu şık. Metin 50-110 kelime. Birkaç soru kısa ve temiz olsun, hepsi maraton olmasın.
- Türkçe: metin 40-130 kelime arasında DEĞİŞSİN (sınavda orta değer 50-60). Her konuda en az 3 soruda şıklar uzun olsun: her şık 25-55 kelimelik ayrı bir paragraf/cümle öbeği. Uygun konularda (gorsel, mantik, yapi, cumle) düzenek/yönerge okuma, tabloyu ya da grafiği metne eşleme, `sikSekil` ile tablo/şekil şıkkı.
- Dolgu cümleyle uzatma: metindeki her cümle sorunun işine yarasın ya da gerçekçi çeldirici olsun.
Kaynak kuralı aynı: hiçbir gerçek sınav ya da yayınevi sorusunu, kurgusunu, düzeneğini kopyalama ya da uyarlama. Yelken camadanı, silindirli kilit, tahterevalli, lunapark boy sınırı, gözleme, sunum tabağı, toryum, imalathane mumu, yumurta kolisi, robot halkası, fotokopi toneri, çamura batan traktör, çaydan yapılan ayıraç, sıcak su torbası, afişte biten mürekkep, şarjı biten oyuncak tren, tarlada başak sayma, ışık renkleri ve alg deneyi gibi çıkmış kurgular YASAK.
Konunun mevcut 27 sorusunu önce oku; aynı kurguyu tekrarlama.

## Baştan anlat: `icerik/anlat-<id>.json` (konular.json'da 4. değer 1 olur)
`{"konu","parca":[{"baslik","adim":[{"yaz","sekil?"}],"soru":{"kok","sik"[3],"dogru","neden"[3, doğruda null],"evet":"Evet: ..."},"yine":[...],"soru2":{...}}]}`. 5-13 parça, 2-4 adım (en çok 45 kelime), her parçada en az bir şekil.
Dört gözlü incelemeden çıkan kurallar:
- Sınavda gereken bilgi ANA adımda durur. `yine` yalnız başka bir anlatımdır; bilen çocuk onu görmez, sonraki parçalar ona gönderme yapamaz.
- `yine` ile `soru2` aynı beceriyi ele alır.
- Kısayol yalnız her durumda doğruysa verilir. İstisnası varsa istisna aynı adımda söylenir. Benzetme ters sonuç doğurmamalı (toplama çağrıştıran koli gibi).
- Önce neden, sonra kural. Daha anlatılmamış terim ya da benzetme kullanılmaz.
- `neden` suçlamaz: "çarptın" yerine "çarpılınca 6 çıkar, oysa…". Renkler tutarlı: aynı kavram hep aynı renk.
- Parça bitince konunun 1. ve 2. basamak soruları çözülebilir olmalı; son parça hepsini birleştirir.

### Baştan anlat: ayrıntı ölçüsü (sürüm 0.6)
Ölçü şudur: konuyu hiç bilmeyen, okulu yıllar önce bırakmış biri tek başına anlayabilmeli.
- Her adımda tek bilgi. İki bilgi varsa iki adım.
- Gereken eski bilgi (çarpma, eksi sayı, kesir, virgül) konunun içinde, kullanılmadan hemen önce anlatılır.
- Kural önce verilmez: açıp yazılır, sayılır, kural sonunda çıkar.
- Her parçada kâğıtta satır satır birlikte çözülen örnek (`satir`) olur; satır atlanmaz.
- Kısa yolun ne zaman çalışmadığı aynı parçada söylenir.
- Parça sayısı serbesttir (5-36), `bolum` ile kümelenir.

### Geçme kuralı (sürüm 0.7)
- Basamak: 3 soruda 2 doğru. İki turda olmazsa bir alt basamağa dönülür; geçmeden ilerlenmez.
- Sınav: çizgi hedef puana göre %50-85. Geçilmezse yeni konu açılmaz; takılınan konular 3. basamaktan, yanlış sorular tuzak defterinden geri gelir; en erken 2 gün sonra tekrar sınavı olur.
- Kapı sınavı yalnız bitirilmiş konulardan sorar. Konu anlatımı hiçbir zaman kilitlenmez.
- Dil: sonuç açık söylenir (“geçemedin”, kaç doğru, kaç gerekli, şimdi ne yapılacak). Kişiye değil işe konuşulur.

## Deneme dosyası: `icerik/deneme-NN.json` (sürüm 1.4)
Sınavın yapısı `icerik/sinav-yapisi.json` dosyasındadır: oturumlar, ders sırası, soru sayısı, süre. Soru soru tip ve şekil hedefi `DENEME-PLANI.md`'dedir.
```json
{"id":"deneme-01", "ad":"1. deneme",
 "ders":{"turkce":[ {"id":"deneme-01-turkce-01", "konu":"sozcuk", "tip":["olumsuz"], "...":"havuz sorusuyla aynı alanlar"} ], "inkilap":[]}}
```
- Alanlar havuz sorusuyla aynıdır (`metin`, `kok`, `sekil`, `sik`, `sikSekil`, `dogru`, `tuzak`, `ipucu`, `cozum`, `sure`, matematikte `kontrol`); `rol` yazılmaz, `basamak` 3 ya da 4, `konu` konular.json'daki id. İpucu ve çözüm sınavda görünmez, tuzak defterinde kullanılır.
- `tip` isteğe bağlı: `"onculu"` (I, II, III), `"olumsuz"` (olumsuz kök). Denetim plandaki sayılarla karşılaştırır.
- Hepsi 4 şıklı. Şıklar denemede **karışmaz**: dosyadaki sıra kitapçıktaki A, B, C, D sırasıdır. Ders içinde aynı harf art arda en çok 2 kez doğru olur, harfler dengeli dağılır.
- Deneme soruları günlük çalışmada çıkmaz. Yalnız çözüldükten sonra, yanlış ya da boşsa tuzak defterine girer.
- Havuzdaki bir soruya benzeyen soru giremez (`araclar/denetle.mjs` karşılaştırır).
- Dosya eksikken yayına girmez. Öğrencinin görmesi için id'si `sinav-yapisi.json` içindeki `denemeler` listesine yazılır; o anda altı dersin de sayısı tam olmalıdır.

## Oynatılan ders: `icerik/ders-<konu>.json` (sürüm 1.8)
`araclar/dersler/<konu>.py` ile yazılır, `node araclar/ders-liste.mjs` listeyi çıkarır. Tuval 320 × 230 birim kareli defterdir.
```json
{"konu":"uslu", "ad":"Üslü sayıların kuralları",
 "sahne":[{"baslik":"Üs neyi sayar?",
   "adim":[{"de":"altyazı", "oku":"sembolsüz okunuş", "yap":[["yaz","a",30,40,"2^{3}",{"b":32,"r":"mavi","h":"orta"}], ["vurgula","a","cember"]]}],
   "soru":{"kok":"", "sik":["","",""], "dogru":0, "neden":[null,"",""], "evet":""},
   "yine":[], "soru2":{}}]}
```
- İşler: `yaz` (id, x, y, metin, ayar), `ciz` (id, şekil, ayar; şekil `daire`, `dik`, `cizgi`, `ok`, `dilim` ya da yol), `vurgula` (altı çizgi ya da `cember`), `soluklastir`, `canlandir`, `tasi`, `renklendir`, `sil`, `temizle`. Birden çok parça boşlukla ayrılır.
- Altyazı en çok 26 kelime, kısa cümle. İçinde işaret (√, ×, üs) varsa `oku` zorunludur; telefon işaretleri doğru okumaz.
- Soruya kadar 45-110 saniye geçer; ders 3-5 dakikadır, en az 2 soru sorar. Soru 3 şıklıdır, her yanlış şıkkın nedeni yazılır.
- `yine`, aynı şeyi tekrar etmez: başka bir örnek ya da başka bir bakışla anlatır; `soru2` aynı bilgiyi başka sayıyla yoklar.
- Ezber cümlesi değil neden anlatılır; en sık yapılan hata adıyla söylenir. Denetim `js/ders.js` içindeki `dersDenet`tir.

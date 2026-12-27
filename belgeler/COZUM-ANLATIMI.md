# Çözüm anlatımı ve havuz sorusu yazma rehberi

Soru bitince açılan “Adım adım çözelim” kâğıdının verisi `icerik/cozum-<konu>.json` dosyasındadır (`cozum-deneme-NN.json` denemeler için). Soru dosyasına dokunulmaz; anlatım soru kimliğiyle eşleşir. Kaydı olmayan soru, `cozum` satırlarından kendiliğinden kurulur.

**Ölçü:** Soruyu yanlış yapan, konuyu yarım bilen 13 yaşındaki öğrenci yanında kimse olmadan anlasın. Bir satır “ne yaptık”, altındaki açıklama “neden yaptık” der. Adım atlanmaz.

Öğrencinin gördüğü sıra: soruyu anla (`ne`, `bak`) → satır satır çöz (`adim`) → öbür şıklar neden olmaz (sorudaki `tuzak` alanından kendiliğinden gelir, YAZMA) → bir örnek daha (`ornek`) → aklında kalsın (`akil`).

```json
{"ne":"Bizden ne isteniyor, sade dille tek cümle. (en çok 26 kelime)",
 "bak":["sorudan BİREBİR alınmış söz", "bir söz daha"],
 "adim":[{"yaz":"kâğıda yazılan satır (en çok 18 kelime)", "de":"o satırın nedeni, konuşur gibi (en çok 42 kelime)", "can":["tür", ...], "k":1}],
 "ornek":{"soru":"aynı yolu kullanan kısa bir soru (en çok 50 kelime)", "satir":["çözüm satırı"], "sonuc":"kısa sonuç"},
 "akil":"Bir dahaki soruda işe yarayacak tek cümle. (en çok 24 kelime)"}
```

## Kurallar
- `ne`: soruyu tekrar etmez, sadeleştirir: “Aynı ağırlık, farklı taban: hangisi daha çok bastırır?” Olumsuz kökte (“söylenemez”, “yanlıştır”) bunu mutlaka söyler.
- `bak`: 1-4 parça. Metin, kök ya da şıklardan harfi harfine (işaretleriyle, `**` ve `^{}` dahil) kopyalanır; ekranda altı çizilir. Yalnız çözüme yarayan söz. Kök çok kısaysa ve altı çizilecek söz yoksa boş dizi.
- `adim`: kısa soruda 2-3, uzun soruda 3-6. Her adımda tek iş. `yaz` bir işlem ya da kısa not; `de` neden öyle yapıldığını anlatır, `yaz`ı tekrar etmez. Eski bilgi gerekiyorsa (kesir çarpma, eksi sayı, tarih sırası) kullanılmadan hemen önce kendi adımında hatırlatılır.
- Son adım cevaba bağlanır: sonuç hangi şıktaki sözse onu söyler. Şık harfi (A, B…) YAZILMAZ, şıklar karışır.
- Metin sorularında kanıt sözle gösterilir: “Metinde ‘…’ diyor, bu da … demek.” Tırnak içindeki söz metinde birebir vardır.
- `ornek`: aynı yolu başka bağlamda, daha küçük sayılarla ya da kısa cümleyle kullanır. Sorunun sayısı değişmiş kopyası olmaz. Kendi içinde tam ve doğrudur, okuyan çözebilir.
- Dil: sen diliyle, kısa cümle, sıcak ve saygılı. “Kolay”, “dikkatsiz”, “hatırlarsan” yok. Emoji, uzun çizgi (—, –), HTML, LaTeX yok. Yazım TDK, kesme işareti ’ (kıvrık). Çarpma ×  ya da ·, eksi −, ondalık virgül. Üs `2^{3}`, kök `√{5}`, kesir `{{a|b}}`, kalın `**x**`, fosforlu `==x==`, kırmızı `!!x!!`.
- İngilizce konularında açıklama Türkçedir; İngilizce söz olduğu gibi yazılır, anlamı yanında verilir.
- Cevap anahtarı ile anlatım çelişirse ya da soruda hata görürsen anlatımı uydurma; soruyu olduğu gibi bırak ve raporunda söyle.

## Canlı şekiller (`can`)
Şekil kendi kendine çizilir. Koordinat değil veri yazılır. **Anlamaya yaradığı yerde** kullan: işlem, süreç, sıra, karşılaştırma, geometri, cümle çözümleme, yargı sınama. Süs için koyma. Aynı şekil üst üste her soruda tekrar etmesin.
Bir adımın `can` alanı şekli getirir; sonraki adımlar `k` ile parça parça açar. Şekli getiren adımda `k:1`, sonrakinde `k:3` yazılırsa ilk adımda 1, sonrakinde 3 parça görünür. Hiç `k` yazılmazsa şekil o adımda bütünüyle, sırayla canlanır. Yeni `can` eskisinin yerine geçer.
Kutu, olay, hücre yazısı başına konan işaret renk verir: `"+ doğru"` yeşil, `"- yanlış"` kırmızı, `"! önemli"` sarı. Renk adları: mavi, kirmizi, yesil, turuncu, sari, soluk, yazi.

| Tür | Yazımı | Ne zaman |
|---|---|---|
| cumle | `["cumle",[["Akşam olunca","zarf tümleci"],["çocuklar","özne"],["döndü","yüklem"]]]` | Öge, fiilimsi, çatı; İngilizce cümleyi parça parça çevirme (etiket = Türkçesi). Etiketi "" olan parça etiketsiz kalır. 2-14 parça |
| akis | `["akis",["Su ısınır","! Buharlaşır"],{"ok":["ısı alır"]}]` | Neden-sonuç, süreç, besin zinciri, işlem sırası. 2-7 kutu. `"dongu":1` başa döner |
| tablo | `["tablo",[["","Pzt","Sal"],["Ali","+ sulama","budama"]],{"sira":[[1,1],[1,2]]}]` | Karşılaştırma, sözel mantık. İlk satır başlık. `sira` verilirse hücreler o sırayla dolar (satır, sütun; 0’dan) |
| zaman | `["zaman",[["19 Mayıs 1919","Samsun’a çıkış"],["22 Haziran 1919","! Amasya Genelgesi"]]]` | Olay sırası, kronoloji |
| yargi | `["yargi",[["I","Metinde “her yerde aynı” diyor.","+"],["II","Metinde hiç geçmiyor.","-"]]]` | I-II-III’lü ya da yargı sınayan sorular. Sonuç + - ? |
| esle | `["esle",[["recipe","yemek tarifi"],["! boil","kaynatmak"]]]` | Sözcük-anlam, kavram-örnek |
| dogru | `["dogru",[0,10,1],[["nokta",3,"A"],["sicra",3,8,"+5"],["isin",8,"sag",1],["aralik",2,5,1,0],["yaz",6,"yazı"]]]` | Sayı doğrusu [en az, en çok, adım]. isin/aralik sonundaki 1 dolu, 0 boş uç (eşitsizlik) |
| cubuk | `["cubuk",[["Ali",[[3,"3 pay"],[1,"x","sari"]]],["Toplam",[[4,"24"]]]]]` | Oran, kesir, yüzde, toplam-fark problemleri |
| sutun | `["sutun",[["Pzt",12],["Sal",18,"yesil"]],{"birim":"kg"}]` | Verileri ya da sonuçları kıyaslama |
| pasta | `["pasta",[["Kitap",90],["Spor",270]],{"birim":"°"}]` | Daire grafiği |
| bilye | `["bilye",[[3,"kirmizi","kırmızı"],[5,"mavi","mavi"]],0]` | Olasılık; son sayı istenen grup (2. parçada kesir yazılır) |
| alan | `["alan",["x","3"],["x","2"],[["x^{2}","3x"],["2x","6"]]]` | Özdeşlik, cebirsel çarpma, alan (üst kenar, yan kenar, hücreler) |
| denge | `["denge",[["3x + 5","=","20"],["3x","=","15","iki yandan 5 çıkar"]]]` | Denklem ve eşitsizlik satırları; 4. öge yapılan işlem |
| bolme | `["bolme",[24,36],"ebob"]` | Asal çarpan algoritması; hesabı kendi yapar. "ebob", "ekok", "iki" ya da tek sayı |
| carpan | `["carpan",24]` | Çarpan çiftleri |
| kok | `["kok",72]` | Kök dışına çıkarma (3 parça) |
| tekrar | `["tekrar",3,4]` | 3 · 3 · 3 · 3, altında ara çarpım |
| kaydir | `["kaydir","0,00045",4]` | Virgül kaydırma, bilimsel gösterim (+ sağa, − sola; 2 parça) |
| kareli | `["kareli",[-4,4,-3,3],[["nokta",2,1,"A"],["cokgen",[[1,1],[3,1],[1,3]],"mavi"],["otele",[[1,1],[3,1],[1,3]],-4,-2],["yansit",[[1,1],[3,1],[1,3]],"y"],["dogru",-2,-1,2,3],["ok",0,0,2,1],["yaz",1,2,"m"]]]` | Koordinat sistemi, dönüşüm (öteleme ve yansıma gerçekten hareket eder), doğru grafiği |
| sekil | `["sekil",[["cember",100,50,20],["cizgi",10,10,90,10],["ok",200,20,160,40],["alan",[[0,0],[40,0],[0,40]],"sari"],["dik",10,10,60,30],["nokta",50,50],["yaz",240,20,"9 cm"]]]` | **Sorunun kendi şeklinin üstüne** çizer. Ölçüler sorudaki svg’nin birimidir; svg’yi oku, yerini ondan al. Yazı ve çizgi şekildeki yazıya binmesin |
| grafik | `["grafik",[0,10,2,"dakika"],[0,100,20,"sıcaklık (°C)"],[["cizgi",[[0,20],[4,100]]],["bolge",4,8,"kaynama"],["nokta",4,100,"100 °C"]]]` | Çizgi grafiği; eksen [en az, en çok, adım, ad] |
| ucgen | `["ucgen",[{"k":[8,10,6],"yaz":["8","10","x"]}],[["kenar",0,"AC","kirmizi"],["aci",0,"B","50°"],["yaz","6^{2} + 8^{2} = 10^{2}"]]]` | k = [BC, AC, AB] uzunlukları; ölçekli çizer, dik açıyı kendi koyar. En çok 2 üçgen (benzerlik); kenar ve açı adları hep A, B, C ile, üçgen sırası 0 ya da 1. `"ad":["D","E","F"]` köşe yazısını değiştirir |
| kaldirac | `["kaldirac",[60,2,"taş"],[40,3,"el"]]` | [ağırlık, desteğe uzaklık, ad]; 2. parçada çarpar, dengeyi gösterir |
| blok | `["blok",[["K",60,3],["L",60,6]],["N","m^{2}"]]` | Katı basıncı: [ad, ağırlık, alan]; 2. parçada böler |
| kap | `["kap",[["K",10,"su"],["L",20,"su"]],"cm"]` | Sıvı basıncı: [ad, yüzeyden derinlik, sıvı] |
| dna | `["dna","ATGCA"]` | Karşı zinciri kendi yazar (2 parça) |
| punnett | `["punnett","Aa","Aa",{"A":"mor","a":"beyaz"}]` | Çaprazlama karesi ve oranı (3 parça) |
| ph | `["ph",[[2,"limon suyu"],[12,"çamaşır suyu"]]]` | pH ölçeği |
| dunya | `["dunya","haziran"]` | Mevsimler: haziran, aralik, mart, eylul (2 parça) |
| ciz | `["ciz",[[["ciz","a",["dik",40,30,90,60],{"r":"mavi","d":"acikmavi"}],["yaz","t",85,60,"12 cm",{"h":"orta"}]],[["ciz","o",["ok",140,60,190,60]]]],120]` | Hiçbiri uymuyorsa serbest çizim: 320 birim genişlik, son sayı boy. İşler oynatılan derslerdeki gibidir (ICERIK-KURALLARI, son bölüm) |

Hedef: Matematik ve Fen anlatımlarının en az %60’ında, öbür derslerin en az %40’ında canlı şekil. Yazılar kısa olsun, telefonda 320 piksele sığacak.

## Yeni havuz sorusu
`araclar/soru/ortak.py` ile yazılır (başındaki örneğe bak). Doğru şık hep ilk yazılır, yerini betik dağıtır. Alanlar ve yasak kurgular `ICERIK-KURALLARI.md`’dedir; ayrıca:
- **Özgün kurgu.** Konunun bütün eski sorularını önce oku; aynı kurguyu, aynı şemayı, sayısı değişmiş hâlini yazma. Yeni sorular kendi aralarında da farklı beceri ve bağlam taşısın: her soru için önce “hangi kazanım, hangi tuzak, hangi bağlam” listesi çıkar, listede tekrar varsa değiştir.
- **Zorluk.** Eski sorular gerçek sınavdan kolay kalıyor. 4. basamak sorusu en az iki adım düşündürsün; çeldiricinin her biri belirli ve inandırıcı bir yanlıştan çıksın; cevap, metindeki bir sözü bulup işaretlemekle çıkmasın. 3. basamak tek adımlı ama bağlamlı; 2. basamak kuralı doğrudan kullandıran ısınma sorusu.
- **Tek doğru cevap.** Her yanlış şık için “bunu savunan biri haklı çıkabilir mi?” diye sor; çıkabiliyorsa şıkkı değiştir.
- **Doğru şık kendini belli etmesin:** en uzun, en ayrıntılı, tek “bazı/genellikle” içeren şık olmasın. Şıklar aynı yapıda ve yakın uzunlukta.
- **Bilgi doğru olsun.** İnkılap ve Din’de yalnız 8. sınıf ders kitabı düzeyinde, kesin bildiğin bilgi; emin olmadığın tarih, söz, ayet ve hadis kullanma. Gerçek kişiye söz uydurma. Fen’de MEB terimi kullan.
- **Şekil:** Matematikte yeni soruların en az yarısı, Fen’de en az üçte biri şekilli. `python3 araclar/soru/bak.py <konu>` ile resme çevirip gözünle bak: yazı çizgiye binmesin, kenardan taşmasın, ölçü ve oran sorudaki sayıya uysun. Şekilsiz çözülebilen soruya süs şekil koyma.
- Matematikte (ve sayısal Fen sorularında) `kontrol` ifadesi cevabı verilerden hesaplar.
- `tuzak`: o şıkkı seçenin yaptığı işi anlatır, suçlamaz. `ipucu`: ilki yol gösterir, ikincisi bir adım daha açar, cevabı söylemez. `cozum`: 2-5 kısa satır.

## Denetim
`node araclar/soru/denet.mjs <konu>` hata bırakmayana kadar düzelt. Sonra cevap anahtarı görülmeden ikinci kez çözülür; uyuşmayan soru düzeltilir ya da atılır. Anlatımın görünüşü: `araclar/cozum-bak.html?k=<konu>&a=0&b=8`.

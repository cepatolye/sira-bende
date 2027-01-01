# Sıra Bende

LGS yolunda altı ders: basamak basamak, kâğıt üzerinde, kendi hızında. **Sürüm 2.3, deneme.**

Uygulama: https://cepatolye.github.io/sira-bende/

- 59 konu, altı ders (Matematik 12, Türkçe 12, Fen 13, İnkılap 7, Din 5, İngilizce 10), 3081 özgün soru, her konuda sıfırdan “Baştan anlat” dersi, hap bilgi, balonlu görsel, adım adım canlanan, örnekli çözüm
- “Soru çöz”: konuyu, düzeyi ve soru sayısını seç; çözmediklerin ya da yanlışların ayrı gelir
- Yoklama → hap → kâğıt → 4 basamak → hatayı bul → soruyu soy → 7. ve 21. gün kanıtı
- “Soruyu tanı”: 397 kart; soruda hangi sözü görünce ne yapılacak, aranacak söz kırmızı ve altı çizili
- İki tam deneme: her birinde 90 özgün soru, iki oturum, gerçek sınavdaki sıra ve süre; ekranda ya da kâğıtta (A4 kitapçık yazdırılır, cevaplar optik formdan işlenir)
- Ders denemesi: sınavdaki soru sayısı ve süreyle; gerçek saatle işleyen süre, “sonra bak”, soru ızgarası, optik form, konu haritası, süre dökümü
- Soru defterim: takıldığın soruyu fotoğrafla ya da yaz; 1, 3 ve 7 gün sonra geri gelir, birine tek görselle sorulur. Bitirdiğin konudan kendi sorunu yaz
- Deneme netlerinden son beş yılın (2022-2026) katsayılarıyla yaklaşık puan; denemeden denemeye net çizgisi
- Hedef puan: kalan güne göre günlük süre ve konu sırası; geçilemeyen sınavda takılınan konu ve sorular geri gelir, tekrar sınavı geçilmeden yeni konu açılmaz
- Kayıt yalnız telefonda; hesap, reklam, sunucu yok; adsız kullanım sayısı GoatCounter'a gider (kapatılabilir); bir kez açılınca internetsiz çalışır

## Dosyalar
`js/motor.js` öğrenme kuralları · `js/hedef.js` hedef puan ve sınav kapısı · `js/deneme.js` deneme motoru · `js/deneme-ekran.js` deneme ekranları · `js/kitapcik.js` kitapçık ve optik form · `js/sorum.js`, `js/sorum-ekran.js` soru defterim · `js/foto.js` fotoğraf deposu ve kırpma · `js/kart.js` paylaşılan görsel · `js/bugun-ekran.js` Bugün sayfası · `js/cozum.js`, `js/cozum-ekran.js` adım adım çözüm · `js/canli.js` canlı şekiller · `js/havuz.js`, `js/havuz-ekran.js` soru çöz · `js/yonetici.js`, `js/yonetici-ekran.js` yönetici görünümü · `js/app.js` öbür ekranlar · `js/bicim.js` metin dili · `icerik/` konular · `belgeler/` anayasa ve içerik kuralları · `GELISTIRME.md` yol haritası

## Denetim
```
npm test                       # motor testleri + bütün içerik
npm run oyna                   # denemeyi baştan sona oynatır (önce: npm i --no-save --no-package-lock jsdom)
python3 araclar/tara.py        # her parçayı 320 px ekranda tarar
python3 araclar/uctan.py       # telefonda baştan sona oynatır
node araclar/paket.mjs         # değişiklikten sonra: çevrimdışı paket (sw.js)
```
Soruların hesapları kodla sınandı; tamamı ayrıca cevap anahtarını görmeyen ikinci bir çözümle karşılaştırıldı. İkisi de yapay zekâyla yapıldı; herkese açılmadan önce bir öğretmen gözü önerilir.

© cepatolye. Kod ve sorular incelenebilir; izin alınmadan kopyalanamaz ya da ticari kullanılamaz.

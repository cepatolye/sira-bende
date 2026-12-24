# Sıra Bende

LGS yolunda altı ders: basamak basamak, kâğıt üzerinde, kendi hızında. **Sürüm 1.3, deneme.**

Uygulama: https://cepatolye.github.io/sira-bende/

- 59 konu, altı ders (Matematik 12, Türkçe 12, Fen 13, İnkılap 7, Din 5, İngilizce 10), 1881 özgün soru, her konuda sıfırdan “Baştan anlat” dersi, hap bilgi, balonlu görsel, satır satır yazılan çözüm
- Yoklama → hap → kâğıt → 4 basamak → hatayı bul → soruyu soy → 7. ve 21. gün kanıtı
- “Soruyu tanı”: 397 kart; soruda hangi sözü görünce ne yapılacak, aranacak söz kırmızı ve altı çizili
- Deneme netlerinden son beş yılın (2022-2026) katsayılarıyla yaklaşık puan
- Hedef puan: kalan güne göre günlük süre ve konu sırası; geçilemeyen sınavda takılınan konu ve sorular geri gelir, tekrar sınavı geçilmeden yeni konu açılmaz
- Kayıt yalnız telefonda; hesap, reklam, sunucu, dış istek yok; bir kez açılınca internetsiz çalışır

## Dosyalar
`js/motor.js` öğrenme kuralları · `js/hedef.js` hedef puan ve sınav kapısı · `js/app.js` ekranlar · `js/bicim.js` metin dili · `icerik/` konular · `belgeler/` anayasa ve içerik kuralları

## Denetim
```
npm test                       # motor testleri + bütün içerik
python3 araclar/tara.py        # her parçayı 320 px ekranda tarar
python3 araclar/uctan.py       # telefonda baştan sona oynatır
node araclar/paket.mjs         # değişiklikten sonra: çevrimdışı paket (sw.js)
```
Soruların hesapları kodla sınandı; tamamı ayrıca cevap anahtarını görmeyen ikinci bir çözümle karşılaştırıldı. İkisi de yapay zekâyla yapıldı; herkese açılmadan önce bir öğretmen gözü önerilir.

© cepatolye. Kod ve sorular incelenebilir; izin alınmadan kopyalanamaz ya da ticari kullanılamaz.

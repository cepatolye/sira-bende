# Sıra Bende

LGS yolunda Matematik, Türkçe ve Fen: basamak basamak, kâğıt üzerinde, kendi hızında. **Sürüm 1.0, deneme.**

Uygulama: https://cepatolye.github.io/sira-bende/

- 37 konu (12 Matematik, 12 Türkçe, 13 Fen), 1287 özgün soru, her konuda sıfırdan “Baştan anlat” dersi, hap bilgi, balonlu görsel, satır satır yazılan çözüm
- Yoklama → hap → kâğıt → 4 basamak → hatayı bul → soruyu soy → 7. ve 21. gün kanıtı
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

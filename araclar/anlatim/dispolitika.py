from ortak import *
import textwrap
def tablo(sat,ust=None,w=(150,150),f=14):
    o=[];y=6;x0=(320-sum(w))/2
    for r in ([ust] if ust else [])+sat:
        W=[textwrap.wrap(c,int((w[j]-8)/(f*.52))) for j,c in enumerate(r)];n=max(map(len,W));h=n*(f+4)+12;x=x0
        for j,c in enumerate(W):
            o.append(R(x,y,w[j],h,'c-dolu' if r is ust else 'c-cizgi',0));o+=[T(x+w[j]/2,y+h/2+5+(k-(len(c)-1)/2)*(f+4),t,f) for k,t in enumerate(c)];x+=w[j]
        y+=h
    return S(y+6,*o)
def akis(*x):
    # yukarıdan aşağı neden-sonuç: kutu, ok, kutu
    o=[];y=6
    for i,m in enumerate(x):
        m,c=m if isinstance(m,tuple) else (m,[B1,B2,B3][i%3])
        s=textwrap.wrap(m,35);h=len(s)*20+12;o.append(R(20,y,280,h,c));o+=[T(160,y+21+k*20,t,14) for k,t in enumerate(s)];y+=h
        if i<len(x)-1:o+=[L(160,y+2,160,y+16),L(155,y+11,160,y+17),L(165,y+11,160,y+17)];y+=20
    return S(y+6,*o)
def zaman(*x):
    # yukarıdan aşağı zaman şeridi: (tarih, olay)
    o=[];y=8;ys=[]
    for t,m in x:
        s=textwrap.wrap(m,26);h=len(s)*19+11;o.append(R(108,y,206,h,'c-cizgi'));o+=[T(116,y+20+k*19,z,14,a='start') for k,z in enumerate(s)]
        ys.append(y+h/2);o.append(T(76,y+h/2+5,t,14,a='end'));y+=h+8
    return S(int(y),L(92,ys[0],92,ys[-1]),*[f"<circle class='c-dolu2' cx='92' cy='{v:g}' r='6'/>" for v in ys],*o)
def harita(orta,*x):
    # kavram haritası: solda başlık, sağda dallar
    ks=[textwrap.wrap(m,25) for m in x];hs=[len(k)*19+11 for k in ks];top=sum(hs)+8*(len(hs)-1);m0=8+top/2
    bs=textwrap.wrap(orta,12);o=[];y=8
    for i,(k,h) in enumerate(zip(ks,hs)):
        o+=[L(106,m0,122,y+h/2),R(122,y,192,h,[B1,B3][i%2])]+[T(130,y+20+j*19,z,14,a='start') for j,z in enumerate(k)];y+=h+8
    H=len(bs)*19+16;o.append(R(4,m0-H/2,102,H,B2));o+=[T(55,m0-H/2+22+j*19,z,14) for j,z in enumerate(bs)]
    return S(int(max(y,m0+H/2+6)),*o)
B1_,B2_,B3_,B4_='İlkeler','Lozan’dan kalan sorunlar','Barış için adımlar','Hepsi birlikte'
parca=[
P(B1_,'Dış politika ne demek?',[
 a('Bir evin içinde düzen vardır: Kim ne iş yapacak? Bir de komşularla ilişki vardır: selam, yardım, bazen sınır tartışması.'),
 a('Devletler de böyledir. Bir devletin **başka devletlerle ilişkilerine** ve bu ilişkilerde izlediği yola **dış politika** denir.'),
 a('Yeni Türkiye’nin dış ilişkilerinin temeli **Lozan Barış Antlaşması**’dır. 24 Temmuz 1923’te imzalandı. Türkiye bu antlaşmayla bağımsız bir devlet olarak tanındı.'),
 a('**Antlaşma**, devletlerin yazılı olarak anlaşıp imza attığı belgedir.'),
 a('Lozan çoğu sorunu çözdü ama bazıları sonraya kaldı ya da uygulanırken yeniden sorun çıkardı.',harita('Lozan’dan sonra konuşulanlar','Musul: Irak sınırı','Nüfus mübadelesi','Yabancı okullar','Boğazlar'))],
 q('Hangisi dış politika konusudur?',['İki devletin sınır görüşmesi yapması','Bir ilde yeni okul açılması','Belediyenin park yapması'],0,['Okul açmak ülkenin kendi içindeki bir iştir.','Park yapmak bir şehrin kendi işidir.'],'Evet: işin içinde başka bir devlet var.'),
 [b('Kendine tek soru sor: İşin içinde başka devlet var mı?','varsa: dış politika','yoksa: iç politika')],
 q('Lozan Barış Antlaşması Türkiye için ne sağladı?',['Türkiye’nin başka bir devlete bağlanmasını','Bağımsız Türkiye’nin tanınmasını','Bütün dış sorunların bitmesini'],1,['Tersine, Türkiye bağımsız bir devlet olarak kabul edildi.','Musul gibi bazı konular sonraya kaldı.'],'Evet: tanındı ama bazı sorunlar sonraya kaldı.')),
P(B1_,'Dış politikanın ilkeleri',[
 a('**İlke**, davranırken hep uyulan temel kuraldır. Atatürk’ün dış politikasında birkaç ilke vardı.'),
 a('**Barışçılık:** Sorunları savaşla değil görüşmeyle çözmek. Atatürk’ün sözü bunu özetler: “Yurtta sulh, cihanda sulh.” Sulh barış, cihan dünya demektir.'),
 a('**Tam bağımsızlık:** Kararları başka devletin baskısı olmadan kendin almak.'),
 a('**Gerçekçilik:** Gücünü bilerek hareket etmek, hayal peşinde koşmamak.'),
 a('**Karşılıklılık (mütekabiliyet):** Bir devlet sana nasıl davranırsa sen de ona öyle davranırsın. Haklar iki taraf için de eşit olur.'),
 a('**Millî çıkar:** Ülkenin yararını gözetmek. Ayrıca **uluslararası hukuka** uymak, yani devletler arasındaki kurallara bağlı kalmak.'),
 a('Hepsini bir arada gör.',harita('Dış politika ilkeleri','Barışçılık','Tam bağımsızlık','Gerçekçilik','Karşılıklılık','Millî çıkar','Uluslararası hukuka uyma'))],
 q('Bir sorunu savaşmadan, görüşerek çözmek hangi ilkeye uyar?',['Karşılıklılık','Tam bağımsızlık','Barışçılık'],2,['Karşılıklılık, iki tarafın birbirine eşit davranmasıdır.','Tam bağımsızlık, kararı kendi başına alabilmektir.'],'Evet: yurtta sulh, cihanda sulh.'),
 [b('İlkeyi kısa bir cümleye çevir.','barışçılık: önce konuşalım','bağımsızlık: kararı ben veririm','gerçekçilik: gücümü bilirim','karşılıklılık: sen nasılsan ben de öyle')],
 q('“Siz vatandaşımızdan vize isterseniz biz de sizinkinden isteriz.” Bu hangi ilkedir?',['Karşılıklılık','Gerçekçilik','Barışçılık'],0,['Gerçekçilik, gücünü bilerek davranmaktır.','Barışçılık, sorunu savaşsız çözmektir.'],'Evet: iki taraf birbirine aynı biçimde davranır.')),
P(B2_,'Nüfus mübadelesi',[
 a('**Mübadele**, karşılıklı değiştirme demektir. Nüfus mübadelesi ise iki ülkenin insanları karşılıklı olarak yer değiştirmesidir.'),
 a('Lozan görüşmeleri sırasında Türkiye ile Yunanistan anlaştı: Türkiye’deki Rumlar Yunanistan’a, Yunanistan’daki Türkler Türkiye’ye göç edecekti.'),
 a('İki grup bunun **dışında** tutuldu, yerlerinde kaldı: **İstanbul’daki Rumlar** ve **Batı Trakya’daki Türkler**. Batı Trakya, Yunanistan’ın Türkiye’ye komşu bölgesidir.',tablo([['Göç edenler','Anadolu’daki Rumlar, Yunanistan’daki Türkler'],['Yerinde kalanlar','İstanbul Rumları, Batı Trakya Türkleri']],w=(110,190))),
 a('Sonra bir anlaşmazlık çıktı: “İstanbul’da **yerleşik** sayılacak kişi kimdir?” Yunanistan daha çok Rum’un kalmasını istedi.'),
 a('Sorun yıllarca sürdü. 1930’da iki ülke anlaştı ve konu kapandı. Bundan sonra Türk-Yunan ilişkileri **dostça** ilerledi.')],
 q('Nüfus mübadelesinin dışında tutulan Türkler nerede yaşıyordu?',['Batı Trakya’da','Musul’da','Hatay’da'],0,['Musul, Irak sınırıyla ilgili başka bir konudur.','Hatay, Suriye sınırıyla ilgili başka bir konudur.'],'Evet: karşılığında İstanbul Rumları da yerinde kaldı.'),
 [a('Terazi gibi düşün. Bir kefede İstanbul’da kalan Rumlar, öbür kefede Batı Trakya’da kalan Türkler var. İkisi birbirinin karşılığı.')],
 q('Nüfus mübadelesi hangi iki ülke arasındaydı?',['Türkiye ile Fransa','Türkiye ile Yunanistan','Türkiye ile İran'],1,['Fransa ile yabancı okullar ve Hatay konuşuldu.','İran ile sonra Sadabat Paktı imzalandı.'],'Evet: anlaşmazlık 1930’da çözüldü.')),
P(B2_,'Yabancı okullar',[
 a('Osmanlı döneminde başka devletler ülkemizde okul açmıştı. Bu okulların bir kısmı denetlenmiyor, kendi devletinin çıkarına çalışıyordu.'),
 a('Lozan’da bu okulların **Türk kanunlarına uyması** kabul edildi.'),
 a('Türkiye kurallar koydu: Türkçe, tarih ve coğrafya dersleri **Türkçe** ve **Türk öğretmenlerce** okutulacaktı. Okullar denetlenecekti.'),
 a('Başta **Fransa** olmak üzere bazı devletler itiraz etti, konuyu Türkiye ile görüşmek istedi.'),
 a('Türkiye görüşmeyi kabul etmedi, konuyu kendi **iç işi** saydı. Kurala uymayan okullar kapatıldı.',akis('Yabancı okullar denetimsizdi','Türkiye kural koydu','Fransa itiraz etti','Türkiye konuyu iç işi saydı')),
 a('Bu tutum hangi ilkeye uyar? **Tam bağımsızlık**. Kendi ülkendeki okulun kuralını sen koyarsın.')],
 q('Türkiye yabancı okullar konusunu başka devletlerle görüşmeyi niçin reddetti?',['Okulların sayısı az olduğu için','Konuyu iç işi saydığı için','Bütün okulları kapattığı için'],1,['Neden sayı değildi; asıl konu egemenlikti.','Kurallara uyan okullar eğitime devam etti.'],'Evet: ülke içindeki okulun kuralını o ülke koyar.'),
 [a('Evine gelen misafir “Şu odanın kuralını birlikte koyalım.” dese ne dersin? “Ev benim, kuralı ben koyarım.” Türkiye’nin cevabı buna benzer.')],
 q('Yabancı okullar konusunda en çok hangi devletle sorun yaşandı?',['Afganistan','Romanya','Fransa'],2,['Afganistan ile sorun değil, dostluk paktı vardı.','Romanya, Balkan Antantı’nda ortağımızdı.'],'Evet: Fransa itiraz etti, Türkiye geri adım atmadı.')),
P(B2_,'Musul sorunu',[
 a('Musul, Misakımillî sınırları içindeydi. **Misakımillî**, Kurtuluş Savaşı sırasında kabul edilen, vatanın sınırlarını belirleyen kararlardır.'),
 a('Musul o sırada **İngiltere**’nin elindeydi. İngiltere, Irak’ı yönetiyordu ve petrol nedeniyle Musul’u bırakmak istemiyordu.'),
 a('Lozan’da anlaşma olmadı. Konu, Türkiye ile İngiltere’nin aralarında görüşmesine bırakıldı. Oradan da sonuç çıkmadı.'),
 a('İngiltere konuyu **Milletler Cemiyeti**’ne götürdü. Bu, devletler arası sorunlara bakan bir örgüttü. Türkiye o zaman üye değildi. Karar Irak lehine çıktı.'),
 a('1925’te Şeyh Sait İsyanı da çıkınca Türkiye’nin gücü bölündü.'),
 a('5 Haziran 1926’da **Ankara Antlaşması** imzalandı: Musul Irak’a bırakıldı. Türkiye’ye 25 yıl süreyle Musul petrol gelirinden yüzde 10 pay verilecekti.',akis('Lozan’da çözülemedi','İkili görüşmeden sonuç çıkmadı','Milletler Cemiyeti Irak’tan yana','1926: Musul Irak’a bırakıldı')),
 a('Sonuç: Bugünkü **Irak sınırımız** çizildi. Ama Misakımillî’den **ödün** verildi.')],
 q('Musul sorunu hangi devletle yaşandı?',['İngiltere','Yunanistan','İtalya'],0,['Yunanistan ile nüfus mübadelesi konuşuldu.','İtalya Akdeniz’de tehditti ama Musul’da taraf değildi.'],'Evet: Irak’ı o sırada İngiltere yönetiyordu.'),
 [b('Kısa kart hazırla.','yer: Musul','karşı taraf: İngiltere (Irak adına)','yıl: 1926','sonuç: Irak’a bırakıldı')],
 q('1926 Ankara Antlaşması’nın sonucu hangisidir?',['Musul Türkiye’ye katıldı','Boğazlar Türkiye’ye bırakıldı','Musul Irak’a bırakıldı'],2,['Tersi oldu; Türkiye Musul’u alamadı.','Boğazlar 1936’daki Montrö ile düzenlendi.'],'Evet: Irak sınırımız da böylece belli oldu.')),
P(B3_,'Milletler Cemiyeti’ne üyelik',[
 a('I. Dünya Savaşı çok can aldı. Savaşın yeniden çıkmasını önlemek için 1920’de **Milletler Cemiyeti** kuruldu. Cemiyet burada “topluluk” demektir.'),
 a('Türkiye başta üye olmadı. Cemiyette İngiltere gibi büyük devletlerin sözü geçiyordu; Musul kararında da bu görüldü.'),
 a('1930’a gelindiğinde Türkiye komşularıyla sorunlarını büyük ölçüde çözmüştü. Barışçı tutumu herkesçe görülüyordu.'),
 a('1932’de Türkiye, başvurması beklenmeden **davet edildi** ve üye oldu.',akis('Komşularla sorunlar çözüldü','Türkiye’nin barışçı tutumu görüldü','1932: davet ve üyelik')),
 a('Davet edilmek önemlidir: Türkiye’nin dünyadaki **saygınlığını** gösterir. Üye olması da barışı desteklediğini gösterir.')],
 q('Türkiye’nin Milletler Cemiyeti’ne davet edilmesi neyi gösterir?',['Savaşa hazırlandığını','Saygın ve barışçı görüldüğünü','Bağımsızlığını kaybettiğini'],1,['Örgütün amacı savaşı önlemekti.','Üye devletler bağımsızdır; üyelik bağımsızlığı bitirmez.'],'Evet: davet, dünyadaki güvenin göstergesidir.'),
 [a('Sınıfta bir “kavga önleme kulübü” kurulmuş. Kulüp sana gelip “Sen de katıl.” diyor. Neden seni seçtiler? Çünkü uzlaşmacı olduğunu gördüler.')],
 q('Türkiye Milletler Cemiyeti’ne ne zaman üye oldu?',['1932','1923','1945'],0,['1923 Lozan’ın yılıdır; o sırada üyelik yoktu.','1945’te başka bir örgüt kuruldu: Birleşmiş Milletler.'],'Evet: 1932, Musul kararından altı yıl sonra.')),
P(B3_,'Balkan Antantı: batıda güvenlik',[
 a('1930’larda Avrupa yeniden gerildi. Almanya ve İtalya topraklarını genişletmek istiyordu. Buna **yayılmacılık** denir.'),
 a('Küçük devletler tek başına zayıftı. Bir araya gelirlerse daha güçlü olurlardı.'),
 a('9 Şubat 1934’te dört ülke anlaştı: **Türkiye, Yunanistan, Yugoslavya, Romanya**. Bu anlaşmaya **Balkan Antantı** denir. Antant, “anlaşma” demektir.',harita('Balkan Antantı 1934','Türkiye','Yunanistan','Yugoslavya','Romanya')),
 a('Amaç: Birbirinin sınırına saygı göstermek ve **batı sınırımızı** güvene almak.'),
 a('**Bulgaristan** ve Arnavutluk katılmadı. Bulgaristan’ın komşularından toprak isteği vardı.'),
 a('Akılda tutmak için ilk harfler: **T**ürkiye, **Y**unanistan, **Y**ugoslavya, **R**omanya.')],
 q('Hangisi Balkan Antantı’nın üyesi değildir?',['Yunanistan','Romanya','Bulgaristan'],2,['Yunanistan üyeydi; 1930’dan sonra ilişkiler düzelmişti.','Romanya dört üyeden biriydi.'],'Evet: Bulgaristan, toprak isteği yüzünden katılmadı.'),
 [a('Haritayı aklına getir. Balkanlar Türkiye’nin **batısında**. Demek ki Balkan Antantı batı tarafını korur.')],
 q('Balkan Antantı ile Türkiye en çok neyi amaçladı?',['Batı sınırının güvenliğini','Musul’u geri almayı','Doğu sınırının güvenliğini'],0,['Musul konusu 1926’da kapanmıştı.','Doğu için 1937’de başka bir pakt imzalandı.'],'Evet: Balkan ülkeleri batımızdadır.')),
P(B3_,'Boğazlar ve Montrö Sözleşmesi',[
 a('İstanbul ve Çanakkale boğazları Karadeniz’i Ege Denizi’ne bağlar. Oradan geçmek isteyen her gemi bu kapıdan geçer.'),
 a('Lozan’da iki sınırlama konmuştu. Geçişleri uluslararası bir **komisyon**, yani kurul yönetiyordu. Türkiye, Boğazların iki yanında asker bulunduramıyordu.'),
 a('Bu durum egemenliğimizi eksiltiyordu. Kendi kapında nöbetçin yok gibi düşün.'),
 a('1930’larda savaş tehlikesi arttı. Türkiye ilgili devletlere başvurup durumun değişmesini istedi. Zor kullanmadı, **hukuk yolunu** seçti.'),
 a('20 Temmuz 1936’da İsviçre’nin Montrö kentinde **Montrö Boğazlar Sözleşmesi** imzalandı.',tablo([['Komisyon yönetir','Türkiye yönetir'],['Türk askeri yok','Türk askeri var']],['Lozan (1923)','Montrö (1936)'])),
 a('Sonuç: Boğazlar’da **tam egemenlik** sağlandı. Savaş gemilerinin geçişine de sınır getirildi.')],
 q('Montrö Sözleşmesi’nin en önemli sonucu hangisidir?',['Boğazlar’da Türk egemenliğinin tam sağlanması','Hatay’ın Türkiye’ye katılması','Boğazların bütün gemilere kapatılması'],0,['Hatay ayrı bir konudur, 1939’da katıldı.','Boğazlar kapanmadı; geçiş kurallara bağlandı.'],'Evet: komisyon kalktı, Türk askeri geldi.'),
 [a('Evinin kapısı var ama anahtarı mahalle kurulunda. Montrö ile anahtar ev sahibine geçti. Misafir yine gelebilir ama kuralı ev sahibi uygular.')],
 q('Türkiye Boğazlar’daki durumu hangi yolla değiştirdi?',['Savaşarak','Görüşme ve sözleşmeyle','Bölgeyi satın alarak'],1,['Hiç savaş olmadı; devletler toplantıya çağrıldı.','Boğazlar zaten Türk toprağıydı.'],'Evet: hukuk yoluyla ve barışla.')),
P(B3_,'Sadabat Paktı: doğuda güvenlik',[
 a('İtalya, 1935’te Afrika’daki Habeşistan’a saldırdı. Bu ülke bugünkü Etiyopya’dır. Yayılma tehlikesi Doğu Akdeniz’de ve çevresinde de hissedildi.'),
 a('Türkiye batıda Balkan Antantı’nı kurmuştu. Sıra **doğu** sınırına geldi.'),
 a('8 Temmuz 1937’de Tahran’daki Sadabat Sarayı’nda dört ülke anlaştı: **Türkiye, İran, Irak, Afganistan**. Adı saraydan gelir: **Sadabat Paktı**.'),
 a('**Pakt** da antlaşma demektir. İki paktı yan yana koyalım.',tablo([['1934','1937'],['batı sınırı','doğu sınırı'],['Yunanistan, Yugoslavya, Romanya','İran, Irak, Afganistan']],['Balkan Antantı','Sadabat Paktı'])),
 a('Türkiye ikisinde de var. Bu, Türkiye’nin bölgede **barışın öncülerinden** biri olduğunu gösterir.')],
 q('Hangi ülke Sadabat Paktı’na üyedir?',['Yugoslavya','Romanya','İran'],2,['Yugoslavya batımızdaydı, Balkan Antantı’nda yer aldı.','Romanya batımızdadır, Balkan Antantı’nda yer aldı.'],'Evet: İran, Irak ve Afganistan ile imzalandı.'),
 [b('Ülkeyi yönüne göre kutuya koy.','batıda mı? Balkan Antantı','doğuda mı? Sadabat Paktı','Afganistan doğuda: Sadabat')],
 q('Sadabat Paktı hangi sınırın güvenliği için yapıldı?',['Doğu','Batı','Kuzey'],0,['Batı için 1934’te Balkan Antantı kurulmuştu.','Kuzeyimizde Karadeniz var; üyeler orada değil.'],'Evet: üyeler doğu ve güneydoğu yönündedir.')),
P(B3_,'Hatay’ın anavatana katılması',[
 a('Hatay, Misakımillî içindeydi. 1921’de Fransa ile yapılan Ankara Antlaşması’nda Suriye tarafında kaldı ama orada yaşayan Türklere **özel haklar** tanındı.'),
 a('Suriye’yi o yıllarda **Fransa** yönetiyordu. 1936’da Fransa, Suriye’ye bağımsızlık vermeye hazırlandı. “Hatay ne olacak?” sorusu çıktı.'),
 a('Türkiye konuyu Milletler Cemiyeti’ne taşıdı. Hatay’a ayrı bir yönetim tanındı. Atatürk bu işi **kendi meselesi** saydı, hasta olduğu hâlde ilgilendi.'),
 a('1938’de **Hatay Devleti** kuruldu. Bir yıl kadar yaşadı.'),
 a('1939’da Hatay Meclisi Türkiye’ye katılma kararı aldı ve Hatay **anavatana katıldı**.',zaman(('1921','Ankara Antlaşması: özel haklar'),('1936','Suriye’nin bağımsızlığı gündemde'),('1938','Hatay Devleti kuruldu'),('1939','Hatay Türkiye’ye katıldı'))),
 a('Dikkat: Atatürk 10 Kasım 1938’de vefat etti. Katılma 1939’da oldu, yani Atatürk bunu **göremedi**.')],
 q('Hatay Türkiye’ye ne zaman katıldı?',['1926’da','1939’da','1936’da'],1,['1926, Musul’un Irak’a bırakıldığı yıldır.','1936, Montrö’nün yılıdır; Hatay sorunu da o yıl öne çıktı.'],'Evet: Atatürk’ün vefatından sonra.'),
 [a('Hatay iki basamak çıktı. Önce kendi devleti oldu, 1938. Sonra Türkiye’ye katıldı, 1939. İkisini birbirine karıştırma.')],
 q('Hatay sorunu hangi devletle görüşülerek çözüldü?',['İngiltere','Yunanistan','Fransa'],2,['İngiltere ile Musul görüşüldü.','Yunanistan ile nüfus mübadelesi görüşüldü.'],'Evet: Suriye’yi o sırada Fransa yönetiyordu.')),
P(B4_,'Hangi sorun, hangi devlet?',[
 a('Sınavda en çok karışan şey budur: sorun ile karşısındaki devlet. Tek tabloda toplayalım.',tablo([['Musul','İngiltere','Irak’a bırakıldı'],['Mübadele','Yunanistan','1930’da çözüldü'],['Okullar','Fransa','iç işimiz sayıldı'],['Hatay','Fransa','1939’da katıldı']],['Sorun','Devlet','Sonuç'],w=(86,92,128),f=13)),
 a('Fransa’nın iki kez geçtiğine dikkat et: hem okullar hem Hatay.'),
 a('Musul ile Hatay’ı da ayır. İkisi de Misakımillî içindeydi. **Musul alınamadı, Hatay alındı.**'),
 b('Neden biri olmadı da öteki oldu?','Musul: 1926, yeni devlet, içeride isyan','Hatay: 1936 sonrası, güçlü ve saygın Türkiye','Avrupa gerginken Fransa Türkiye’yi yanında istiyordu')],
 q('Misakımillî içinde olup Türkiye’ye **katılamayan** yer hangisidir?',['Hatay','Musul','İstanbul'],1,['Hatay 1939’da katıldı.','İstanbul zaten Türkiye’nin içindedir.'],'Evet: 1926’da Irak’a bırakıldı.'),
 [b('Eşleme oyunu.','M ile Musul: İngiltere','H ile Hatay: Fransa','mübadele: Yunanistan')],
 q('Fransa ile yaşanan iki sorun hangileridir?',['Hatay ve yabancı okullar','Musul ve mübadele','Montrö ve Musul'],0,['Musul İngiltere ile, mübadele Yunanistan ile ilgilidir.','Montrö birçok devletle imzalandı; Musul İngiltere ile ilgilidir.'],'Evet: ikisinde de karşımızda Fransa vardı.')),
P(B4_,'Hepsi zaman şeridinde',[
 a('Yılları tek tek ezberlemek zor. İki döneme ayır: önce **eski sorunları çözme**, sonra **barış için birleşme**.'),
 a('Şerit bu.',zaman(('1923','Lozan Barış Antlaşması'),('1926','Musul: Ankara Antlaşması'),('1930','Mübadele sorunu bitti'),('1932','Milletler Cemiyeti üyeliği'),('1934','Balkan Antantı'),('1936','Montrö Sözleşmesi'),('1937','Sadabat Paktı'),('1939','Hatay katıldı'))),
 a('1930’a kadar olanlar **Lozan’dan kalan** işler. 1932’den sonrakiler çoğunlukla yaklaşan savaşa karşı **güvenlik** adımları.'),
 b('Batıdan doğuya sırala.','1934 batı: Balkan Antantı','1936 ortada: Boğazlar, Montrö','1937 doğu: Sadabat')],
 q('Hangisi ötekilerden önce olmuştur?',['Balkan Antantı','Sadabat Paktı','Musul’un Irak’a bırakılması'],2,['1934’te kuruldu; daha önce olan var.','1937’de imzalandı; üçünün en sonuncusu.'],'Evet: 1926, Lozan’dan kalan bir konuydu.'),
 [a('Merdiveni düşün: 1932 örgüte üyelik, 1934 batı, 1936 Boğazlar, 1937 doğu. İlk üç basamak ikişer yıl arayla geliyor.')],
 q('Montrö ile Sadabat Paktı arasında kaç yıl vardır?',['1','5','10'],0,['Montrö 1936, Sadabat 1937.','Montrö 1936’da, yani Sadabat’a çok yakın bir tarihte imzalandı.'],'Evet: 1936 ve 1937.')),
P(B4_,'Sınavdaki gibi: Hangi ilkeye örnek?',[
 a('Sınavda bir olay anlatılır, “Bu tutum hangi ilkeyle açıklanır?” diye sorulur. Olaydaki **davranışa** bak.'),
 a('Örnek metin: “Türkiye, Boğazlar’ın durumunu tek başına değiştirmek yerine ilgili devletlere yazı gönderdi ve bir konferans toplanmasını istedi.”'),
 b('Davranışı bul.','tek başına değiştirmedi','yazı gönderdi, konferans istedi','görüşerek çözmek istiyor','ilke: barışçılık ve hukuka bağlılık'),
 a('Bir tane daha: “Türkiye, okullar konusunda başka devletin görüşme isteğini geri çevirdi.”'),
 b('Davranışı bul.','başkasını kendi işine karıştırmadı','kararı kendi verdi','ilke: tam bağımsızlık'),
 a('Yol hep aynı.',akis('Olayda kim, ne yaptı?','Davranışı üç sözcükle yaz','Uyan ilkeyi seç'))],
 q('“Türkiye, gücünü aşan bir savaşa girmek yerine 1926’da anlaşmayı seçti.” Bu tutum en çok hangi ilkeye uyar?',['Yayılmacılık','Gerçekçilik','Karşılıklılık'],1,['Yayılmacılık toprak genişletme isteğidir; Türkiye’nin ilkesi değildir.','Metinde iki tarafın aynı davranışı göstermesi yok.'],'Evet: gücünü ve şartları bilerek davrandı.'),
 [b('İpucu sözler:','görüştü, konferans: barışçılık','kendi karar verdi: tam bağımsızlık','şartları tarttı: gerçekçilik','o ne yaptıysa aynısı: karşılıklılık')],
 q('“Türkiye komşularıyla pakt kurdu, sınırlara saygı sözü verdi.” Hangi ilke öndedir?',['Barışçılık','Karşı koymadan boyun eğme','Yalnız kalma'],0,['Pakt eşit devletler arasında kurulur, boyun eğme değildir.','Komşularla birleşmek yalnızlığın tersidir.'],'Evet: amaç barışı korumak.')),
]

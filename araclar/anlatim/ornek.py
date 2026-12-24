from ortak import *
import textwrap
_n=[0]
def Q(kok,dogru,y1,y2,evet,sekil=None):
    # doğru şık ve iki (yanlış, açıklama); doğru şıkkın yeri sırayla döner
    d=[1,0,2,2,1,0][_n[0]%6];_n[0]+=1
    s=[y1[0],y2[0]];s.insert(d,dogru);return q(kok,s,d,[y1[1],y2[1]],evet,sekil)
def par(*x,w=37):
    # her öğe kendi kutusunda: 'metin' ya da ('metin',renk)
    o=[];y=6
    for m in x:
        m,c=(m,BY) if isinstance(m,str) else m
        s=textwrap.wrap(m,w);h=len(s)*22+12;o.append(R(4,y,312,h,c));o+=[T(14,y+22+i*22,t,15,a='start') for i,t in enumerate(s)];y+=h+6
    return S(y,*o)
def akis(*x):
    # yukarıdan aşağı: kutu, ok, kutu. Öğe: (yazı, renk, sağdaki not)
    o=[];y=6
    for i,(m,c,n) in enumerate(x):
        s=textwrap.wrap(m,24 if n else 34);h=len(s)*20+12;w=196 if n else 280;X=6 if n else 20
        o.append(R(X,y,w,h,c));o+=[T(X+w/2,y+21+k*20,t,14) for k,t in enumerate(s)]
        if n:
            ns=textwrap.wrap(n,14);o+=[T(210,y+h/2+5-(len(ns)-1)*8+k*16,t,13,a='start') for k,t in enumerate(ns)]
        y+=h
        if i<len(x)-1:m_=X+w/2;o+=[L(m_,y+2,m_,y+16),L(m_-5,y+11,m_,y+17),L(m_+5,y+11,m_,y+17)];y+=20
    return S(int(y+6),*o)
def dal(orta,*x):
    # ortadaki kavramdan inen dallar: (ad, açıklama, renk)
    o=[R(80,6,160,32,BY),T(160,27,orta,15)];n=len(x);w=(320-8*(n+1))/n
    for i,(u,d,c) in enumerate(x):
        X=8+i*(w+8);o+=[L(160,38,X+w/2,64),R(X,64,w,32,c),T(X+w/2,85,u,14 if len(u)*7.4<w-4 else 12)];o+=[T(X+w/2,115+k*17,t,13) for k,t in enumerate(textwrap.wrap(d,int(w/7.2)))]
    m=max(len(textwrap.wrap(d,int(w/7.2))) for _,d,_ in x);return S(106+m*17,*o)
def tablo(sat,ust=None,w=(150,150)):
    # ortak.py tablosunun satır kıran hâli
    o=[];y=6;x0=(320-sum(w))/2
    for r in ([ust] if ust else [])+sat:
        W=[textwrap.wrap(c,int((w[j]-8)/7.4)) for j,c in enumerate(r)];n=max(map(len,W));h=n*18+12;x=x0
        for j,c in enumerate(W):
            o.append(R(x,y,w[j],h,'c-dolu' if r is ust else 'c-cizgi',0));o+=[T(x+w[j]/2,y+h/2+5+(k-(len(c)-1)/2)*18,t,14) for k,t in enumerate(c)];x+=w[j]
        y+=h
    return S(y+6,*o)
X1,X2,X3='Örnek bir insan','Birlikte yaşarken','Kureyş suresi ve sınav'
parca=[
P(X1,'Neden örnek alınır?',[
 a('Bisiklete binmeyi kitaptan okuyarak öğrenmek zordur. Binen birini **görünce** iş değişir. Örnek olmak budur.'),
 a('**Peygamber**, Allah’ın mesajını insanlara ulaştırmak için seçtiği kişidir. Müslümanlar, Hz. Muhammed’in son peygamber olduğuna inanır.'),
 a('O, mesajı yalnız söylemedi, **yaşayarak gösterdi**. Kur’an’da onda güzel bir örnek olduğu bildirilir.'),
 a('Bu derste altı özelliğini göreceğiz.',tablo([['güvenilirlik','cesaret'],['merhamet','hakkı gözetme'],['istişare','insana değer']])),
 b('Her özelliği aynı yolla işleyeceğiz.','önce bir olay','sonra soru: Ne yaptı?','sonra adı: Bu özelliğe ne denir?','en son: Biz ne yapabiliriz?'),
 a('İki sözcük lazım olacak. **Hadis**: onun sözleri. **Sahabe**: onu görüp ona inanmış kişiler.')],
 Q('“Sahabe” kimlere denir?','Hz. Muhammed’i görüp ona inananlara',('Onun sözlerine','Sözlerine hadis denir. Sahabe, kişilerdir.'),('Bugünkü bütün Müslümanlara','Bugün yaşayanlar onu görmedi.'),'Evet: Hz. Ali de bir sahabedir.'),
 [a('Hadis bir **söz**, sahabe bir **kişi**. “Kim?” diye sorabiliyorsan sahabe, “Ne demiş?” diye soruyorsan hadis.')],
 Q('“Güler yüz sadakadır.” anlamındaki söz Hz. Muhammed’e aittir. Bu sözün adı nedir?','Hadis',('Sahabe','Sahabe bir kişidir, söz değil.'),('Sure','Sure, Kur’an’ın bölümlerine denir.'),'Evet: onun sözlerine hadis denir.')),
P(X1,'Güvenilir insan: el-Emîn',[
 a('Uzun bir yolculuğa çıkıyorsun. Evinin anahtarını kime bırakırsın? Aklına gelen kişi, senin için **güvenilir** olandır.'),
 a('Mekkeliler değerli eşyalarını Hz. Muhammed’e bırakırdı. Ona **el-Emîn** derlerdi. “Güvenilir kişi” demektir.'),
 a('Bu adı ona **peygamber olmadan önce** verdiler. Yani güveni, yıllarca davranışıyla kazandı.'),
 a('Sonra ona karşı çıkanlar oldu. Ama eşyalarını yine onda tuttular! Mekke’den Medine’ye göç ederken bu eşyaları, yani **emanetleri**, geri vermesi için Hz. Ali’yi bıraktı.'),
 b('Olayı çözelim.','emanetler kimin? bir kısmı ona karşı çıkanların','ne yaptı? hepsini geri gönderdi','ilke: emanet, sahibine bakılmadan korunur'),
 a('Bir başka olay: Kâbe onarılırken kabileler, duvardaki değerli taşı kimin yerine koyacağında anlaşamadı. Onu hakem seçtiler.',akis(('Kabileler tartışıyor',B2,'sorun'),('Taşı bir örtüye koydu',B1,'fikir'),('Her kabile bir ucundan tuttu',B1,'ortaklık'),('Taşı yerine o koydu',B3,'barış'))),
 a('Bu taşın adı **Hacerülesved**’dir. Hakem, iki taraf arasında karar veren kişidir. Güvenilmeyen birini hakem seçer miydin?')],
 Q('“El-Emîn” adı ona ne zaman verildi?','Peygamber olmadan önce',('Medine’ye göç edince','Göçten çok önce Mekke’de verilmişti.'),('Mekke fethedilince','Fetih, hayatının son yıllarındadır.'),'Evet: güveni gençliğinden beri kazanmıştı.'),
 [a('Güven bir kumbara gibidir. Her doğru söz bir demir para atar. Tek bir yalan kumbarayı kırabilir.')],
 Q('Hangi davranış **emaneti korumaya** örnektir?','Ödünç kitabı temiz geri vermek',('Ödünç kitabı başkasına satmak','Kitap sana ait değil, sahibi güvenerek verdi.'),('Ödünç kitabı geri vermeyi unutmak','Unutmak da emanetin zarar görmesidir.'),'Evet: aldığın gibi geri veriyorsun.')),
P(X1,'Merhamet',[
 a('Yağmurda titreyen bir kedi gördün, içeri aldın. İçindeki o acıma ve iyilik isteğine **merhamet** denir.'),
 a('Kur’an, Hz. Muhammed’in **âlemlere rahmet** olarak gönderildiğini bildirir. Âlemler, bütün varlıklar demektir. Rahmet de merhametle aynı köktendir.'),
 a('Bir yolculukta yavruları alınan bir kuş çırpınıyordu. Hz. Muhammed yavruların annelerine geri verilmesini istedi.'),
 a('Tâif şehrinde taşlandı, ayakları kanadı. Yine de o insanlara **beddua etmedi**. Beddua, birinin kötülüğünü istemektir.'),
 a('Yıllar sonra Mekke’ye büyük bir güçle girdi. Kendisini yurdundan çıkaranlar karşısındaydı. Onları **affetti**.'),
 a('Merhameti kimlere ulaştı?',dal('Merhamet',('Hayvanlar','yavruları alınan kuş',B1),('Çocuklar','azarlanmayan Enes',B2),('Karşı çıkanlar','Mekke ve Tâif halkı',B3))),
 b('Ortadaki dalı açalım.','Enes, çocukken onun yanında on yıl kaldı','hiç azar işitmediğini anlattı')],
 Q('Mekke’nin fethindeki af neden **çok değerli** bir merhamettir?','Ceza verecek gücü varken bağışladığı için',('Mekkelilerden korktuğu için','Güçlü olan oydu, korkan Mekkelilerdi.'),('Yapılanları unuttuğu için','Yapılanlar biliniyordu, yine de bağışladı.'),'Evet: güçlüyken affetmek zordur.'),
 [a('Merhameti bir güneş gibi düşün. Yalnız kendi bahçesini değil, komşunun bahçesini de ısıtır.')],
 Q('Merhametin hayvanları da kapsadığını gösteren olay hangisidir?','Kuş yavrularının annesine geri verilmesi',('Hacerülesved’in yerine konması','O olay güvenilirlik ve akıllıca çözüm örneğidir.'),('Mekke halkının affedilmesi','Orada merhamet insanlara gösterildi.'),'Evet: acı çeken bir kuştu.')),
P(X2,'İstişare: Danışarak karar vermek',[
 a('Okul gezisi için öğretmen herkese “Nereye gidelim?” diye sordu. Bu, danışmaktır. Dindeki adı **istişare**.'),
 a('İstişare karardan **önce** yapılır. Karar verdikten sonra anlatmak istişare değildir.'),
 a('Hz. Muhammed peygamberdi, yine de arkadaşlarına danışırdı. Kur’an da işlerin danışılarak yapılmasını öğütler.'),
 a('Üç savaş, üç danışma.',tablo([['Bedir','kuyuların yeri için bir arkadaşının önerisine uydu'],['Uhud','şehir dışında savaşmak isteyen çoğunluğa uydu'],['Hendek','Selmân-ı Fârisî’nin hendek önerisini uyguladı']],['Savaş','Danışma'],(80,225))),
 b('Uhud’a yakından bakalım.','onun görüşü: şehirde kalmak','gençlerin ve çoğunluğun görüşü: dışarı çıkmak','sonuç: çoğunluğa uydu'),
 a('Sonra bazıları vazgeçmek istedi. O, alınan karardan dönmedi. Demek ki istişarenin son basamağı **kararlılıktır**.'),
 a('Yararı ne? Hendek kazmayı Araplar bilmiyordu. Danışılmasaydı bu fikir **ortaya çıkmayacaktı**.')],
 Q('Hangisi istişareye örnektir?','Karardan önce arkadaşlarının fikrini sormak',('Kararı verip arkadaşlarına duyurmak','Karar verilmiş, fikir sorulmamış.'),('Herkesin kendi başına davranması','Ortada danışma yok.'),'Evet: önce sormak, sonra karar vermek.'),
 [a('Bir fili karanlıkta yoklayan insanları düşün. Biri hortumunu, biri ayağını tutar. Konuşurlarsa fili bulurlar. İstişare, parçaları birleştirir.')],
 Q('Uhud öncesinde Hz. Muhammed’in çoğunluğa uyması neyi gösterir?','Farklı görüşe değer verdiğini',('Kendi görüşünün hiç olmadığını','Görüşü vardı: şehirde kalmak.'),('Kararı kimseye sormadığını','Arkadaşlarını toplayıp sordu.'),'Evet: kendi görüşünde diretmedi.')),
P(X2,'Cesaret',[
 a('Cesur insan hiç korkmaz mı? Hayır. Cesaret, korksan da **doğru olanı yapmaktır**.'),
 a('Hz. Muhammed Mekke’de alay edildi, tehdit edildi. Çağrısından **vazgeçmedi**.'),
 a('Bir gece Medine’de ürkütücü bir ses duyuldu. Herkes toplanırken o çoktan gidip bakmış, geri dönüyordu. “Korkmayın.” dedi.'),
 a('Huneyn Savaşı’nda ilk anda birçok kişi dağıldı. O **yerinde kaldı**, dağılanları yeniden topladı.'),
 a('Cesaret ile düşüncesizlik aynı değildir.',tablo([['haksızlığa “Dur.” demek','gösteriş için yüksekten atlamak'],['yanlışını kabul etmek','tehlikeyi hiç hesaplamamak']],['Cesaret','Düşüncesizlik'])),
 b('Olayda cesareti nasıl tanırım?','tehlike ya da baskı var mı?','geri çekilmiyor mu?','amacı doğru bir iş mi?','üçü de evet → cesaret')],
 Q('Hangisi cesarettir?','Zorbalık görüp öğretmene haber vermek',('İddiaya girip nehre atlamak','Amacı doğru bir iş değil, hayatını tehlikeye atmak.'),('Zorbalığı görüp uzaklaşmak','Baskı karşısında geri çekilmek var.'),'Evet: çekinse de doğru olanı yapıyor.'),
 [a('Cesaret bir köprüdür. Bir ucunda korku, öteki ucunda doğru iş vardır. Cesur kişi köprüden geçendir.')],
 Q('Huneyn’de hangi davranışı cesaretine örnektir?','Zor anda yerinden ayrılmaması',('Hendek kazma önerisini dinlemesi','Bu Hendek’te oldu ve istişaredir.'),('Emanetleri geri göndermesi','Bu, göç sırasında oldu ve güvenilirliktir.'),'Evet: dağılanları yeniden topladı.')),
P(X2,'Hakkı gözetmek',[
 a('**Hak**, bir kişiye ait olan şeydir. Emeğinin karşılığı, sıradaki yerin, eşyan senin hakkındır.'),
 a('**Hakkı gözetmek**, herkese kendine ait olanı vermek ve kimseyi kayırmamaktır. Buna **adalet** de denir.'),
 a('Hz. Muhammed işçinin ücretinin **alın teri kurumadan** verilmesini istedi. Yani geciktirilmeden.'),
 a('Bir gün soylu bir kadın hırsızlık yaptı. Bazıları “Affedilsin, o soylu.” diye araya girdi. O, suçu kendi kızı işlese bile aynı kuralın geçerli olacağını söyledi.'),
 b('Bu olayı çözelim.','istenen: soylu olduğu için ayrıcalık','cevap: kızım bile olsa aynı kural','ilke: adalette ayrım yok'),
 a('Gençliğinde de **Hilfü’l-Fudûl** adlı topluluğa katılmıştı. Bu topluluk, haksızlığa uğrayanların hakkını arardı.'),
 a('Merhametle karıştırma.',tablo([['acıyı paylaşmak','hakkı sahibine vermek'],['bağışlamak','eşit davranmak'],['kuşun yavruları','işçinin ücreti']],['Merhamet','Hakkı gözetmek']))],
 Q('Hangisi **hakkı gözetmeye** örnektir?','Hakemin kendi kardeşine de faul çalması',('Düşen çocuğu teselli etmek','Bu, merhamettir. Ortada bir kural ya da hak yok.'),('Gezi yerini arkadaşlara sormak','Bu, istişaredir.'),'Evet: kural kardeşi için de aynı.'),
 [a('Gözü bağlı bir tartıcı düşün. Kefeye kimin malını koyduğunu görmez, yalnız doğru tartar. Hakkı gözetmek böyledir.')],
 Q('“Kızım bile olsa” sözü neyi reddeder?','Yakınlara ayrıcalık yapılmasını',('Kızların sevilmesini','Söz sevgiyle ilgili değil, kuralla ilgili.'),('Kuralların uygulanmasını','Tersine, kural herkese uygulanır diyor.'),'Evet: kural herkes için aynıdır.')),
P(X2,'İnsana değer vermek',[
 a('Okulda müdüre gülümseyip temizlik görevlisini görmezden gelen biri, insana değil **makama** değer veriyordur.'),
 a('Hz. Muhammed’in mescidini temizleyen bir kişi vardı. Görünmeyince onu sordu. Ölmüştü, kimse haber vermemişti. Üzüldü, mezarına gidip dua etti.'),
 a('Ötekiler “önemsiz” sanmıştı. Onun gözünde ise her insan **değerliydi**.'),
 a('Çocuklara selam verir, konuşanı sözünü kesmeden dinler, hastaları ziyaret ederdi.'),
 a('Veda Hutbesi’nde insanların soy ve renkle birbirinden üstün olmadığını söyledi. **Hutbe**, topluluğa yapılan dinî konuşmadır.'),
 b('İslam’a göre üstünlük nerede?','soyda mı? hayır','renkte mi? hayır','takvada, yani Allah’a karşı sorumlu davranmakta'),
 a('Günlük hayattaki karşılığı şöyle.',tablo([['sözünü kesmeden dinlemek','yarıda bırakmak'],['adıyla seslenmek','lakap takmak'],['yeni geleni oyuna almak','dışlamak']],['Değer verir','Değer vermez']))],
 Q('Mescidi temizleyen kişiyle ilgili olay neyi gösterir?','İşine bakmadan insana değer verdiğini',('Önemli kararlarda danıştığını','Olayda alınacak bir karar yok.'),('Savaşta geri çekilmediğini','Olayda savaş yok.'),'Evet: herkesin yokluğunu fark ederdi.'),
 [a('Bir yapbozda küçük parça da büyük parça da resmi tamamlar. Biri eksikse yeri boş kalır. İnsanlar da böyledir.')],
 Q('Veda Hutbesi’ndeki eşitlik düşüncesine **uymayan** hangisidir?','Birini geldiği yere göre küçümsemek',('Herkese aynı saygıyı göstermek','Bu, düşünceye uyar.'),('Yeni gelen komşuya selam vermek','Bu, insana değer vermektir.'),'Evet: kişi soyuna ve yerine göre ölçülmez.')),
P(X2,'Bugün ben ne yapabilirim?',[
 a('Örnek almak, olayı ezberlemek değildir. Olaydaki **davranışı** kendi gününe taşımaktır.'),
 a('Bir köprü kuralım: Bir yanda o günün olayı, öteki yanda senin günün.',tablo([['emanetleri geri vermesi','ödünç aldığın kalemi geri vermek'],['kuşu düşünmesi','kapıdaki kediye su koymak'],['arkadaşlarına danışması','proje konusunu birlikte seçmek'],['ücreti geciktirmemesi','borcunu gününde ödemek']],['O gün','Bugün'])),
 b('Köprüyü birlikte kuralım: Mescidi temizleyen kişiyi sorması.','olaydaki davranış: yokluğunu fark etmek','bugün: derse gelmeyen arkadaşı aramak','ortak olan: insana değer vermek'),
 a('Dikkat: Olaydaki **eşya** değil, **davranış** taşınır. Hendek olayından “Hendek kazmalıyız.” dersi çıkmaz. “Danışmalıyız.” dersi çıkar.'),
 a('Sınavda da böyle sorulur: “Bu olaydan bugün için hangi ders çıkar?” Eşyaya takılan şıkkı ele.')],
 Q('Hacerülesved olayından bugün için hangi ders çıkar?','Tartışmada herkesi çözüme katmak',('Ağır taşları örtüyle taşımak','Taş ve örtü olayın eşyası. Davranış neydi?'),('Tartışmalara hiç karışmamak','O, hakem oldu ve çözüm buldu.'),'Evet: her kabile örtünün ucundan tutmuştu.'),
 [a('Bir tarifi düşün. Ninenin tenceresi sende olmayabilir ama aynı yemeği kendi tencerende yaparsın. Tencere değişir, tarif kalır.')],
 Q('Tâif olayından bugün için hangi ders çıkar?','Kötü söze kötülükle karşılık vermemek',('Tanımadığın şehirlere gitmemek','Şehir olayın yeri. Oradaki davranışına bak.'),('Üzüldüğünde hemen vazgeçmek','O üzüldü ama umudunu korudu.'),'Evet: taşlandı, yine de beddua etmedi.')),
P(X3,'Kureyş suresi ne anlatır?',[
 a('Musluğu açınca su akıyor. Bunu her gün fark ediyor musun? Alıştığımız iyilikleri çoğu zaman **görmeyiz**.'),
 a('**Kureyş**, Hz. Muhammed’in de içinden geldiği, Mekke’de yaşayan kabilenin adıdır. Sure dört ayettir.'),
 a('Mekke’de tarım yapmak zordu. Kabile **kışın** Yemen’e, **yazın** Şam’a ticaret yolculuğu yapardı.'),
 a('Kâbe’nin bulunduğu şehirden geldikleri için saygı görürlerdi, yollarda **güvendeydiler**.'),
 a('Sure bu iyilikleri, yani **nimetleri** hatırlatır ve bir şey ister.',akis(('Güvenli yaz ve kış yolculuğu',B1,'1. nimet'),('Açlıktan doyurulmak',B1,'2. nimet'),('Korkudan güvene kavuşmak',B1,'3. nimet'),('Kâbe’nin Rabb’ine kulluk',B3,'istenen'))),
 b('Genel mesajı kuralım.','nimeti fark et','onu vereni tanı','kulluk ederek şükret'),
 a('**Şükür**, verilen iyiliğin değerini bilip teşekkür etmektir. Sure yolculuğa çağırmaz, yolculuğu nimet olarak anar.')],
 Q('Kureyş suresinin genel mesajı hangisidir?','Nimetleri verene kulluk ve şükretmek',('Çok yolculuk yapıp zengin olmak','Yolculuk bir nimet örneğidir, istenen bu değildir.'),('Yalnız Mekke’de yaşamak','Surede böyle bir istek yok.'),'Evet: nimet hatırlatılır, kulluk istenir.'),
 [a('Biri sana her gün ekmek getirse sonunda onu tanımak, teşekkür etmek istersin. Sure de “Bu iyiliği veren kim, düşün.” der.')],
 Q('Surede sayılan nimetlerden biri hangisidir?','Korkudan güvene kavuşmak',('Uzun bir ömür sürmek','Surede ömür uzunluğundan söz edilmez.'),('Kalabalık bir kabile olmak','Surede sayıca çokluk geçmez.'),'Evet: güven, büyük bir nimettir.')),
P(X3,'Özellikleri birbirinden ayırmak',[
 a('Sınavda olay verilir, senden **özelliğin adı** istenir. Karıştırmamak için her özelliğe bir soru yapıştıralım.'),
 a('İşte soru anahtarın.',tablo([['Emanet, doğru söz var mı?','güvenilirlik'],['Acı paylaşılıyor, affediliyor mu?','merhamet'],['Başkasına soruluyor mu?','istişare'],['Tehlike var, duruyor mu?','cesaret'],['Hak ya da kural var mı?','hakkı gözetme']],['Soru','Özellik'],(180,125))),
 b('Birlikte: “Savaş öncesi bir arkadaşının önerisini uyguladı.”','savaş var, cesaret mi? tehlike anlatılmıyor','öneri var, soruluyor mu? evet','cevap: istişare'),
 a('Tuzak buydu: “Savaş” sözü cesareti çağrıştırır. Sen **yapılan işe** bak, olayın geçtiği yere değil.'),
 b('Bir tane daha: “Yetimin malını koruyup büyüyünce ona verdi.”','acıma mı var, emanet mi?','mal onun hakkı, geri veriliyor','cevap: güvenilirlik ve hakkı gözetme')],
 Q('“Oylamada kendi istediği çıkmadı ama sonuca uydu.” Hangi özelliğe uygundur?','İstişareye önem vermeye',('Merhamete','Acı paylaşılmıyor. Oylama, fikir sormaktır.'),('Cesarete','Tehlike ya da baskı yok.'),'Evet: ortak görüşe değer veriyor.'),
 [a('Özellikleri birer etiket, olayı da bir kavanoz say. Kavanozun **içine** bak, sonra etiketi yapıştır. Kapağına bakıp yapıştırma.')],
 Q('“Savaştan sonra kendisine kötülük edenleri bağışladı.” Hangi özellik?','Merhamet',('Cesaret','“Savaş” sözüne takılma. Yapılan iş ne?'),('İstişare','Kimseye danışılmıyor.'),'Evet: yapılan iş, bağışlamak.')),
P(X3,'Sınavdaki gibi: Metinden çıkarmak',[
 a('Şimdi sınavdaki gibi bir metin.',par('Fırıncı Halis Usta, iki çırağından biri olan yeğeni unu döktüğünde ona da ötekine verdiği cezayı verdi: yerleri süpürmek.','Akşam ikisine de sıcak pide uzattı.','Yeni fırının yeri için de çıraklara “Siz ne dersiniz?” diye sordu.')),
 a('Soruya nereden başlarım? Metni **olaylara böl**, her birinin yanına özelliği yaz.'),
 b('Notlarımız.','yeğene de aynı ceza → hakkı gözetme','sıcak pide → merhamet','“Siz ne dersiniz?” → istişare'),
 a('Soru şöyle olsun: “Bu metinde hangi özelliğe örnek **yoktur**?” Üçünü bulduk. Kalan özelliklere bak.'),
 a('Tehlike karşısında durmak var mı? Hayır. Öyleyse **cesaret** bu metinde yoktur.'),
 a('Kökteki “yoktur” sözünü daire içine almazsan, bulduğun ilk özelliği işaretlersin. En sık yapılan yanlış budur.')],
 Q('Halis Usta’nın yeğenine de aynı cezayı vermesi hangi olaya benzer?','“Kızım bile olsa” denilen olaya',('Hendek kazılmasına','O olay istişareydi. Burada kural eşitliği var.'),('Kuş yavrularının geri verilmesine','O olay merhametti.'),'Evet: ikisinde de yakına ayrıcalık yok.'),
 [a('Metni üç renkli kalemle boya. Her renk bir özellik olsun. Boyanmamış özellik, “yoktur” sorusunun cevabıdır.')],
 Q('“Komşusunun anahtarını aylarca sakladı, evine hiç girmedi.” Hangi özellik vardır?','Güvenilirlik',('İstişare','Kimseye fikir sorulmuyor.'),('Cesaret','Tehlike anlatılmıyor.'),'Evet: anahtar bir emanettir.')),
]
parca+=[
P(X3,'Sınavdaki gibi: Sırayla eşleştirmek',[
 a('Bazı sorular “sırasıyla” der. Olaylar numaralıdır, özellikleri **aynı sırayla** istenir.',tablo([['1','Tâif’te beddua etmedi.'],['2','Gece sesin geldiği yere tek başına gitti.'],['3','Hendek için öneri aldı.']],None,(36,265))),
 a('Hepsini birden çözmeye çalışma. Önce **en emin olduğundan** başla.'),
 b('Sırayla yazalım.','3 → öneri var: istişare','2 → tehlikeye gitmek: cesaret','1 → kötülük istememek: merhamet'),
 b('Şimdi numara sırasına diz.','1: merhamet','2: cesaret','3: istişare'),
 a('Şıklarda aynı sözcükler **farklı sırada** durur. Bulduğunu sıraya koymadan şıklara bakma.'),
 a('Emin olduğun tek satır bile işe yarar: Sonu istişare olmayan şıkları hemen elersin.')],
 Q('1: Emanetleri geri verdi. 2: İşçinin ücreti gecikmesin dedi. Sırasıyla hangisi?','güvenilirlik, hakkı gözetme',('hakkı gözetme, güvenilirlik','Sözcükler doğru ama sıra ters.'),('güvenilirlik, cesaret','İlki doğru. Ücret bir haktır, tehlike değil.'),'Evet: emanet, sonra hak.'),
 [a('Ayakkabı dolabını düşün: Her rafın numarası var. Doğru ayakkabıyı yanlış rafa koyarsan yine bulamazsın.')],
 Q('1: Bedir’de öneriye uydu. 2: Mekke halkını affetti. Sırasıyla hangisi?','istişare, merhamet',('merhamet, istişare','Sıra ters. Birinci olayda öneri var.'),('cesaret, merhamet','Bedir savaş ama yapılan iş öneriye uymak.'),'Evet: önce danışma, sonra bağışlama.')),
]

from ortak import *
B1_,B2_,B3_,B4_,B5_='Isı ve sıcaklık','Isınmayı ne belirler?','Hâl değişimi','Grafik okumak','Son adımlar'
_n=[0]
def Q(kok,d,y1,y2,evet,sekil=None):
    i=[1,0,2,2,1,0][_n[0]%6];_n[0]+=1;s=[y1[0],y2[0]];s.insert(i,d);return q(kok,s,i,[y1[1],y2[1]],evet,sekil)
def ok(x,y,X,Y,c='c-cizgi',u=7):
    g=math.atan2(Y-y,X-x);h=[(X-u*math.cos(g+t),Y-u*math.sin(g+t)) for t in(.5,-.5)]
    return L(x,y,X,Y,c)+f"<polyline class='{c}' points='{h[0][0]:.1f},{h[0][1]:.1f} {X:g},{Y:g} {h[1][0]:.1f},{h[1][1]:.1f}'/>"
def graf(ser,xt,yt,xl,yl,et=(),h=206):
    """ser: [(noktalar, sınıf)], et: [(x,y,yazı)] veri koordinatıyla"""
    x0,x1,y0,y1=48,298,h-38,28;mx,my,ny=max(xt),max(yt),min(yt)
    X=lambda v:x0+(x1-x0)*v/mx;Y=lambda v:y0-(y0-y1)*(v-ny)/(my-ny)
    o=[T(6,14,yl,12,a='start'),T(314,h-4,xl,12,a='end')]
    for v in yt:o+=[L(x0,Y(v),x1,Y(v),'c-ince'),T(x0-6,Y(v)+4,str(v).replace('-','−'),12,a='end')]
    for v in xt:o+=[L(X(v),y0,X(v),y0+4),T(X(v),y0+18,str(v),12)]
    o+=[L(x0,y1-6,x0,y0),L(x0,y0,x1+6,y0)]
    for p_,c in ser:o.append(f"<polyline class='{c}' points='"+' '.join(f'{X(a_):g},{Y(b_):g}' for a_,b_ in p_)+"'/>")
    for a_,b_,s in et:o.append(T(X(a_),Y(b_),s,13))
    return S(h,*o)
def kap(x,y,w,h,dol,ic,alt=(),isi=True,c='c-dolu'):
    """beherglas: ağız üstte açık, dol 0-1 arası doluluk, altında ısıtıcı"""
    o=[R(x,y+h*(1-dol),w,h*dol,c,2),f"<polyline class='c-cizgi' points='{x:g},{y:g} {x:g},{y+h:g} {x+w:g},{y+h:g} {x+w:g},{y:g}'/>",T(x+w/2,y+h*(1-dol/2)+5,ic,13)]
    yy=y+h
    if isi:o+=[R(x+4,yy+5,w-8,15,'c-dolu2',3),T(x+w/2,yy+16.5,'ısıtıcı',12)];yy+=20
    for i,s in enumerate(alt):o.append(T(x+w/2,yy+17+i*16,s,12))
    return ''.join(o)
def haller(ustu,alti,renk=('c-dolu','c-dolu3','c-dolu2')):
    o=[]
    for i,(k,c) in enumerate(zip(('katı','sıvı','gaz'),renk)):o+=[R(8+i*112,44,80,40,c),T(48+i*112,69,k,16)]
    for i in(0,1):
        x=90+i*112;o+=[ok(x,56,x+28,56),ok(x+28,74,x,74),T(x+14,34,ustu[i],13),T(x+14,106,alti[i],13)]
    return S(140,*o,T(160,14,'→ ısı alır',13),T(160,132,'← ısı verir',13))
OZ=tablo([['su','4,18'],['zeytinyağı','1,96'],['kum','0,84'],['demir','0,46']],['madde','öz ısı (J/g °C)'],(120,150))
ISIN=graf([([(0,-20),(2,0),(6,0),(14,100),(18,100)],'c-vurgu')],[0,2,6,14,18],[-20,0,20,40,60,80,100],'zaman (dk)','sıcaklık (°C)',[(4,10,'erime'),(15.8,88,'kaynama')])
parca=[
P(B1_,'Sıcaklık: termometrenin söylediği',[
 a('Çaya parmağını değdirsen yanarsın, ayrana değdirsen serinlersin. Birine sıcak, ötekine soğuk deriz.'),
 a('Her madde gözle göremeyeceğimiz kadar küçük **taneciklerden** oluşur. Bu tanecikler durmadan kıpırdar.'),
 a('Sıcak maddede tanecikler ortalama olarak daha hızlı, soğuk maddede daha yavaş hareket eder.'),
 a('**Sıcaklık**, bu hareketin ne kadar canlı olduğunun göstergesidir. **Termometre** ile ölçülür, birimi **derece Celsius**’tur: °C',tablo([['çay','70 °C'],['oda','22 °C'],['ayran','6 °C']],['ne','termometre'],(110,130))),
 a('Sıcaklık bir enerji değildir. Yalnız “ne kadar sıcak” sorusunun cevabıdır.')],
 Q('Bir maddenin ne kadar sıcak olduğunu ne ile ölçeriz?','Termometre ile',('Terazi ile','Terazi kütleyi ölçer; ne kadar ağır geldiğini söyler, sıcaklığı söylemez.'),('Cetvel ile','Cetvel uzunluk ölçer. Hastalanınca koltuk altına konan aleti düşün.'),'Evet: termometre sıcaklığı °C olarak gösterir.'),
 [a('Kalabalık bir bahçe düşün. Çocuklar koşuyorsa bahçe “sıcak”, ağır ağır yürüyorsa “soğuk”. Sıcaklık, ortalama koşma hızını anlatır.')],
 Q('Aynı maddenin tanecikleri hangi sıcaklıkta ortalama daha hızlı hareket eder?','60 °C',('10 °C','Soğudukça tanecikler yavaşlar. Daha sıcak olanı ara.'),('30 °C','30 °C’de 10 °C’dekinden hızlıdır ama daha sıcak bir seçenek var.'),'Evet: en sıcak olanda tanecikler en hızlıdır.')),
P(B1_,'Isı: sıcaktan soğuğa geçen enerji',[
 a('Sıcak çayın içine soğuk kaşık koy. Biraz sonra kaşık ısınır, çay da biraz soğur.'),
 a('Çaydan kaşığa bir şey geçti: **enerji**. Sıcaklıkları farklı iki madde arasında aktarılan bu enerjiye **ısı** denir.',S(96,R(20,24,100,46,'c-dolu2'),T(70,44,'çay',14),T(70,62,'70 °C',13),ok(130,47,190,47,'c-vurgu',10),T(160,34,'ısı',14),R(200,24,100,46),T(250,44,'kaşık',14),T(250,62,'20 °C',13),T(160,90,'sıcak olandan soğuk olana',13))),
 a('Isı kendiliğinden hep **sıcak olandan soğuk olana** geçer. Sıcaklıklar eşitlenince net geçiş durur.'),
 a('Isı bir enerji olduğu için birimi **joule**’dür. “Jul” diye okunur, kısaca **J** yazılır. Kalori de kullanılır.'),
 b('İkisini ayıralım.','sıcaklık: ne kadar sıcak, birimi °C','ısı: aktarılan enerji, birimi J','sıcaklık ölçülür, ısı alınır ya da verilir')],
 Q('20 °C’lik su ile 80 °C’lik demir bir araya gelirse ısı hangi yöne akar?','Demirden suya',('Sudan demire','Su daha soğuk. Isı, sıcaklığı yüksek olandan düşük olana geçer.'),('Hiç akmaz','Sıcaklıklar farklı olduğu sürece ısı geçişi olur. Hangisi daha sıcak?'),'Evet: ısı 80 °C’den 20 °C’ye doğru akar.'),
 [a('Elin buzdan “soğuk” almaz. Elin daha sıcaktır; ısı **elinden buza** gider. Isı kaybeden elin üşür.')],
 Q('Kar topunu tutunca elin neden üşür?','Elinden kara ısı geçer',('Kardan ele soğukluk geçer','Soğukluk diye geçen bir şey yok. Geçen şey ısıdır; sıcak olandan çıkar.'),('El ile kar arasında ısı geçmez','El daha sıcak, kar daha soğuk. Fark varsa geçiş vardır.'),'Evet: el ısı kaybeder ve üşür.')),
P(B2_,'Az su mu çabuk ısınır, çok su mu?',[
 a('Bir bardak su ile bir tencere suyu aynı iki ocağa koy. Hangisi önce ısınır? Bardaktaki su.'),
 a('**Kütle**, maddenin miktarıdır; gram (g) ya da kilogram (kg) ile ölçülür. Bardaktaki suyun kütlesi az, tenceredekinin çoktur.'),
 a('İki **özdeş** ısıtıcı kullanalım. Özdeş “tıpatıp aynı” demektir: eşit sürede eşit ısı verirler.',S(150,kap(50,20,70,70,.4,'100 g',('5 dk: 60 °C',)),kap(200,20,70,70,.8,'200 g',('5 dk: 40 °C',)),T(160,14,'ikisi de 20 °C’de başladı',13))),
 b('Kaç derece arttılar?','100 g su: 60 − 20 = 40 °C arttı','200 g su: 40 − 20 = 20 °C arttı','aldıkları ısı eşitti'),
 a('Isı çok sayıda taneciğe bölününce her birine az düşer. **Eşit ısı alan aynı maddelerden kütlesi az olan daha çok ısınır.**'),
 a('Tersinden bak: ikisi de aynı dereceye çıksın istersek kütlesi **iki kat** olana **iki kat ısı** vermeliyiz.')],
 Q('Özdeş ocaklarda aynı sıcaklıktaki 1 litre ve 3 litre su var. Aynı sürede hangisinin sıcaklığı daha çok artar?','1 litre su',('3 litre su','Su çoksa ısı daha çok taneciğe paylaşılır, her birine az düşer.'),('İkisi de aynı artar','Aldıkları ısı aynı ama su miktarları farklı. Az olana odaklan.'),'Evet: kütlesi az olan daha çabuk ısınır.'),
 [a('12 simidi 3 kişiye paylaştır: kişi başı 4. Aynı 12 simidi 6 kişiye paylaştır: kişi başı 2. Isı simit, tanecikler kişi gibi.')],
 Q('100 g suyu 10 °C ısıtmak için bir miktar ısı gerekiyor. 300 g suyu 10 °C ısıtmak için ne kadar gerekir?','3 katı',('Aynısı','Su üç katına çıktı; ısınacak tanecik de üç kat.'),('Üçte biri','Daha çok madde daha az değil, daha çok ısı ister.'),'Evet: kütle 3 kat, gereken ısı da 3 kat.')),
P(B2_,'Kaç derece artacak?',[
 a('Banyo suyunu ılıtmak az, kaynar hâle getirmek çok yakıt harcar. Su aynı su, fark kaç derece ısıttığında.'),
 a('**Sıcaklık değişimi**, son sıcaklık ile ilk sıcaklık arasındaki farktır.'),
 b('Birlikte bulalım: su 20 °C’den 50 °C’ye çıktı.','son sıcaklık: 50','ilk sıcaklık: 20','değişim: 50 − 20 = 30 °C'),
 a('Aynı suyu daha çok derece ısıtmak daha çok ısı ister. Değişim iki katına çıkarsa gereken ısı da iki katına çıkar.',tablo([['20 → 30','10 °C','4180 J'],['20 → 40','20 °C','8360 J'],['20 → 50','30 °C','12.540 J']],['100 g su','değişim','ısı'],(100,90,100))),
 a('Dikkat: bakılacak olan son sıcaklık değil, **aradaki farktır**. 70’ten 80’e çıkmak 10 derecedir, 10’dan 40’a çıkmak 30 derece.')],
 Q('Eşit kütleli sulardan hangisi daha çok ısı almıştır?','10 °C’den 40 °C’ye çıkan',('70 °C’den 80 °C’ye çıkan','Son sıcaklığı büyük ama farkı 80 − 70 = 10 °C. Farklara bak.'),('50 °C’den 70 °C’ye çıkan','Farkı 20 °C. Daha büyük fark olan var.'),'Evet: fark 30 °C, en büyük değişim bu.'),
 [a('Merdiven gibi düşün. 7. kattan 8. kata çıkan 1 kat, zeminden 3. kata çıkan 3 kat yorulur. Kaçıncı katta olduğun değil, kaç kat çıktığın önemli.')],
 Q('Bir miktar su 15 °C’den 35 °C’ye ısıtıldı. Sıcaklık değişimi kaçtır?','20 °C',('35 °C','35, son sıcaklık. İlk sıcaklığı bundan çıkar.'),('50 °C','İki sıcaklık toplanınca 50 çıkar. Değişim için çıkarma yap.'),'Evet: 35 − 15 = 20 °C.')),
P(B2_,'Kum yakar, deniz serinletir: öz ısı',[
 a('Yazın öğlen plajdasın. Kum ayağını yakıyor, deniz ise serin. Oysa ikisi de aynı Güneş’in altında.'),
 a('Demek ki ısınmayı yalnız kütle belirlemiyor. Maddenin **cinsi** de, yani ne olduğu da önemli.'),
 a('1 gram suyu 1 °C ısıtmak için 4,18 J gerekir. 1 gram kumu 1 °C ısıtmak için 0,84 J yeter.',S(104,T(50,30,'1 g kum',13),R(95,14,28,24,'c-dolu2',2),T(130,31,'0,84 J',13,a='start'),T(50,72,'1 g su',13),R(95,56,139,24,'c-dolu',2),T(242,73,'4,18 J',13,a='start'),T(160,98,'1 °C ısınmak için gereken ısı',13))),
 a('Bir maddenin **1 gramının sıcaklığını 1 °C artırmak için gereken ısıya öz ısı** denir. Birimi J/g °C’tur.'),
 a('Kumun öz ısısı küçük: azıcık ısı onu hemen ısıtır. Suyun öz ısısı büyük: ısınması için çok ısı ister.'),
 a('Öz ısı **ayırt edici** bir özelliktir. Aynı koşullarda saf maddeler öz ısılarıyla birbirinden ayrılabilir.')],
 Q('Öz ısısı küçük olan madde için ne söylenir?','Az ısıyla çok ısınır',('Isınmak için çok ısı ister','Bu, suyun durumu; suyun öz ısısı büyüktür. Küçük olan az ister.'),('Hiç ısınmaz','Her madde ısı alınca ısınabilir. Küçük öz ısı “az ısı yeter” demektir.'),'Evet: öz ısı küçükse az ısı yeter.'),
 [a('Öz ısıyı “iştah” gibi düşün. Suyun iştahı büyük: 1 derece ısınmak için çok ısı yer. Kumunki küçük: az ısıyla doyar.')],
 Q('Öğlen plajda kumun denizden sıcak olmasının nedeni nedir?','Kumun öz ısısı daha küçüktür',('Kum Güneş’e daha yakındır','Uzaklık farkı yok denecek kadar az. Maddelerin cinsine bak.'),('Kumun öz ısısı daha büyüktür','Büyük öz ısı zor ısınmak demek. Kum çabuk ısınıyor.'),'Evet: küçük öz ısı, çabuk ısınma demek.')),
P(B2_,'Öz ısı tablosunu okumak',[
 a('Sınavda öz ısılar tabloyla verilir, ezberlemen gerekmez. Okumayı bilmen yeter.',OZ),
 a('Kütleleri eşit, ilk sıcaklıkları aynı dört maddeye eşit ısı verelim. En çok hangisi ısınır? Öz ısısı **en küçük** olan: demir.'),
 a('Çabuk ısınan **çabuk da soğur**. Aynı sıcaklıkta, eşit kütledeki su ve demirden demir daha az ısı vererek soğur.'),
 b('Birlikte sıralayalım: en çok ısınandan en az ısınana.','öz ısılar: 0,46 < 0,84 < 1,96 < 4,18','en küçük en çok ısınır','demir, kum, zeytinyağı, su'),
 a('Bu yüzden sıcak su torbasına su konur: su çok ısı depolar, yavaş yavaş verir.'),
 a('Kısayolun şartı var: **kütleler ve alınan ısılar eşitse** öz ısıya bakıp sıralarsın. Kütleler farklıysa yalnız öz ısı yetmez.')],
 Q('Tabloda K 0,9, L 2,4, M 0,4 yazıyor. Eşit kütlede, eşit ısı alınca hangisi en çok ısınır?','M',('L','L’nin öz ısısı en büyük, en zor ısınan odur. En küçüğü ara.'),('K','K’den daha küçük öz ısılı bir madde var.'),'Evet: 0,4 en küçük, en çok M ısınır.'),
 [b('Kuralı iki satırda tut.','öz ısı küçük: çabuk ısınır, çabuk soğur','öz ısı büyük: geç ısınır, geç soğur')],
 Q('Aynı sıcaklıkta, eşit kütlede üç sıvı aynı ortamda soğuyor. Öz ısısı en büyük olan nasıl davranır?','En geç soğur',('En çabuk soğur','Çabuk soğuyan, öz ısısı küçük olandır.'),('Soğurken ısınır','Soğuyan madde ısı verir, sıcaklığı artmaz.'),'Evet: öz ısı büyükse verecek ısısı çoktur, geç soğur.')),
P(B2_,'Deneyde ne değişiyor, ne aynı kalıyor?',[
 a('Kütlenin etkisini merak ettin. Bir kaba az su, ötekine çok yağ koyarsan sonucun nedeni belli olmaz: iki şey birden değişti.'),
 a('Kural: **yalnız bir şeyi değiştir**, geri kalanı aynı tut. Değiştirdiğin şeye **bağımsız değişken** denir.'),
 a('Sonucunu ölçtüğün şeye **bağımlı değişken** denir. Aynı tuttuklarına **kontrol edilen değişken** denir.'),
 a('Düzeneğe bak. Kütleler, ısıtıcılar, süre aynı. Yalnız sıvının cinsi farklı.',S(150,kap(50,20,70,70,.6,'su',('100 g, 20 °C',)),kap(200,20,70,70,.6,'yağ',('100 g, 20 °C',),c='c-dolu2'),T(160,14,'özdeş ısıtıcılar, 5 dakika',13))),
 b('Değişkenleri bulalım.','değiştirdiğim: sıvının cinsi (bağımsız)','ölçtüğüm: son sıcaklık (bağımlı)','aynı tuttuğum: kütle, süre, ısıtıcı (kontrol edilen)'),
 a('Bu deneyi evde deneme; ısıtıcıyla çalışmak okulda, öğretmeninle yapılır.')],
 Q('100 g ve 300 g su özdeş ısıtıcılarda 5 dakika ısıtılıp sıcaklıkları ölçülüyor. Bağımsız değişken hangisidir?','Suyun kütlesi',('Son sıcaklık','Son sıcaklık ölçülen sonuçtur, yani bağımlı değişken.'),('Isıtma süresi','Süre iki kapta da 5 dakika; aynı tutulmuş.'),'Evet: yalnız kütle bilerek değiştirilmiş.'),
 [b('Üç soru sor.','Bilerek neyi değiştirdim? Bağımsız.','Neyi ölçtüm? Bağımlı.','Neyi aynı tuttum? Kontrol edilen.')],
 Q('Eşit kütleli su ve alkolün aynı sürede kaç derece ısındığı ölçülüyor. Bağımlı değişken hangisidir?','Sıcaklık artışı',('Sıvının cinsi','Cinsi biz seçip değiştirdik; bu bağımsız değişken.'),('Sıvının kütlesi','Kütleler eşit tutulmuş; bu kontrol edilen değişken.'),'Evet: ölçülen sonuç bağımlı değişkendir.')),
P(B3_,'Katı, sıvı, gaz ve geçişler',[
 a('Buz, su ve su buharı aynı maddedir. Yalnız **hâlleri** farklıdır: katı, sıvı, gaz.'),
 a('Bir hâlden ötekine geçmeye **hâl değişimi** denir. Isı alarak olanlar: katıdan sıvıya **erime**, sıvıdan gaza **buharlaşma**.'),
 a('Tersine geçişlerde madde ısı **verir**: sıvıdan katıya **donma**, gazdan sıvıya **yoğuşma**.',haller(('erime','buharlaşma'),('donma','yoğuşma'))),
 a('Isı alınca tanecikler birbirinden ayrılır, serbestleşir. Isı verince birbirine sokulur, düzenli durur.'),
 b('Günlük hayattan bakalım.','dondurma akıyor: erime, ısı alır','su buzlukta buz oluyor: donma, ısı verir','soğuk cam buğulanıyor: yoğuşma, buhar ısı verir'),
 a('Bazı katılar sıvı olmadan gaza geçer; buna **süblimleşme** denir. Naftalin böyledir.')],
 Q('Hangisi olurken madde çevresine ısı verir?','Donma',('Erime','Eriyen buz çevresinden ısı alır; bu yüzden içeceği soğutur.'),('Buharlaşma','Buharlaşan madde ısı alır. Tersi yöndeki geçişi ara.'),'Evet: su donarken çevresine ısı verir.'),
 [a('Katıdan gaza doğru gitmek “özgürleşmek”tir, enerji ister: ısı alır. Gazdan katıya doğru gitmek “toplanmak”tır, enerji bırakır: ısı verir.')],
 Q('Banyoda aynanın buğulanması hangi olaydır?','Yoğuşma',('Erime','Erime katıdan sıvıya geçiştir. Burada havadaki buhar sıvı oldu.'),('Buharlaşma','Buharlaşma sıvıdan gaza geçiştir. Aynada bunun tersi oldu.'),'Evet: su buharı soğuk aynada sıvıya döndü.')),
P(B3_,'Isı veriyorum, sıcaklık neden artmıyor?',[
 a('Bir kap buzu ısıtıyorsun. Buz erirken termometreye bakıyorsun: hep 0 °C. Ocak yanıyor ama sıcaklık yerinde sayıyor.'),
 a('Isı boşa gitmiyor. Tanecikleri bir arada tutan çekimi yenmeye, yani onları **birbirinden ayırmaya** harcanıyor.'),
 a('Tanecikler hızlanmadığı için **sıcaklık değişmiyor**. Saf bir madde hâl değiştirirken sıcaklığı **sabit** kalır (basınç değişmedikçe).',tablo([['buz ısınıyor','artar'],['buz eriyor','sabit: 0 °C'],['su ısınıyor','artar'],['su kaynıyor','sabit: 100 °C']],['ne oluyor','sıcaklık'],(140,140))),
 a('Suyun 0 °C’de erimesi ve 100 °C’de kaynaması deniz düzeyindeki basınç içindir. Yükseğe çıktıkça su daha düşük sıcaklıkta kaynar.'),
 b('Sonucu yazalım.','sıcaklık artıyor: hâl değişmiyor','sıcaklık sabit, ısı alıyor: hâl değişiyor')],
 Q('Saf bir katı erirken ısıtmaya devam ediyoruz. Sıcaklığı ne olur?','Sabit kalır',('Sürekli artar','Isı veriliyor ama tanecikleri ayırmaya harcanıyor, hızlandırmaya değil.'),('Azalır','Isı alan maddenin sıcaklığı erirken düşmez.'),'Evet: ısı hâl değişimine harcanır.'),
 [a('Taşınma günü gibi: bütün gücün eşyaları birbirinden ayırıp taşımaya gider, koşmaya güç kalmaz. İş bitince yeniden hızlanabilirsin.')],
 Q('Tenceredeki su kaynıyor. Altını iyice açarsan ne olur?','Daha çabuk buharlaşır, sıcaklık aynı kalır',('Suyun sıcaklığı yükselir','Kaynayan suyun sıcaklığı sabittir. Fazla ısı neye harcanır?'),('Su kaynamayı bırakır','Daha çok ısı kaynamayı durdurmaz, hızlandırır.'),'Evet: yemek aynı sıcaklıkta pişer, su çabuk biter.')),
P(B3_,'Erime ısısı ve donma ısısı',[
 a('Erime sıcaklığına gelmiş 1 gram buzu eritmek için 334 J gerekir. 1 gram kurşunu eritmek için ise yaklaşık 23 J yeter.'),
 a('Erime sıcaklığındaki **1 gram katıyı sıvı yapmak için gereken ısıya erime ısısı** denir. Birimi J/g’dır. Ayırt edici bir özelliktir.'),
 a('Aynı su donarken aynı ısıyı geri verir. Bu yüzden bir madde için **donma ısısı erime ısısına eşittir**.',S(100,R(14,30,90,40),T(59,55,'1 g buz',14),R(216,30,90,40,'c-dolu3'),T(261,55,'1 g su',14),ok(112,42,208,42),ok(208,60,112,60),T(160,32,'334 J alır',13),T(160,80,'334 J verir',13),T(160,14,'ikisi de 0 °C',13))),
 b('Kütle artarsa ısı da artar. 0 °C’de 3 gram buzu eritelim.','1 g için: 334 J','3 g için: 3 × 334','1002 J'),
 b('Eriyen buz, verilen ısıyı da gösterir. Eşit kütleli iki sıcak bilyeyi 0 °C’deki buza koyalım; ikisi de 0 °C’ye soğusun.','A 20 g, B 60 g buz eritti','B daha çok ısı vermiş','kütle ve sıcaklık değişimi aynı: B’nin öz ısısı büyük'),
 a('Kütle neyi değiştirmez? **Erime sıcaklığını.** Bir küp buz da bir kova buz da 0 °C’de erir. Kova yalnız daha uzun sürer.')],
 Q('Erime ısısı 100 J/g olan bir katının 5 gramı erime sıcaklığında. Tamamen erimesi için kaç J gerekir?','500 J',('100 J','100 J yalnız 1 gram içindir. Burada 5 gram var.'),('20 J','100, 5’e bölünmüş. Kütle artınca gereken ısı artar.'),'Evet: 5 × 100 = 500 J.'),
 [a('Bir kişilik bilet 100 lira. Beş kişi girecekse 500 lira gerekir. Erime ısısı da “1 gramın bilet parası” gibidir.')],
 Q('Bir maddenin donma ısısı 80 J/g. Aynı maddenin erime ısısı kaçtır?','80 J/g',('160 J/g','İkiye katlamaya gerek yok. Aldığı ısı ile verdiği ısı aynıdır.'),('0 J/g','Erimek için ısı gerekir; sıfır olamaz.'),'Evet: erime ve donma ısısı eşittir.')),
P(B3_,'Buharlaşma ısısı ve serinlik',[
 a('Eline kolonya dök: elin serinler. Kolonya buharlaşırken gereken ısıyı **elinden** alır.'),
 a('Kaynama sıcaklığındaki **1 gram sıvıyı gaz yapmak için gereken ısıya buharlaşma ısısı** denir. Birimi J/g’dır.'),
 a('Buhar yoğuşurken aynı ısıyı geri verir: **yoğuşma ısısı buharlaşma ısısına eşittir**.'),
 a('Suyu buharlaştırmak, buzu eritmekten çok daha fazla ısı ister.',S(92,T(76,28,'1 g buzu erit',13),R(134,12,20,24,'c-dolu',2),T(162,29,'334 J',13,a='start'),T(70,66,'1 g suyu buharlaştır',12),R(134,50,135,24,'c-dolu2',2),T(201,67,'2257 J',13))),
 a('Terlemek de böyle serinletir: ter buharlaşırken derinden ısı alır. Toprak testinin suyu serin tutması da aynı nedenledir.'),
 b('Kaynama ile buharlaşmayı karıştırma.','buharlaşma: her sıcaklıkta, yüzeyden','kaynama: belli sıcaklıkta, sıvının her yerinden')],
 Q('Denizden çıkınca rüzgârda üşürsün. Neden?','Tenindeki su buharlaşırken senden ısı alır',('Su buharlaşırken sana ısı verir','Buharlaşma ısı ister. Isı veren, tersi olan yoğuşmadır.'),('Deniz suyu tenini dondurur','Hava sıcakken su donmaz. Tendeki su nereye gidiyor?'),'Evet: buharlaşan su ısıyı tenden alır.'),
 [b('Yönü bir kez daha izle.','su sıvıdan gaza geçecek','bunun için ısı gerekir','en yakındaki sıcak yer: tenin','tenin ısı verir, serinler')],
 Q('Yere su serpilen avlu neden serinler?','Su buharlaşırken çevreden ısı alır',('Su yoğuşurken ısı alır','Yoğuşma ısı verir. Üstelik su burada gaza dönüşüyor.'),('Su donarken çevreyi soğutur','Yazın avluda su donmaz. Serpilen su bir süre sonra nereye gidiyor?'),'Evet: buharlaşma avludan ısı çeker.')),
P(B4_,'Isınma grafiği: yokuş ve düzlük',[
 a('Bir katıyı ısıtıp her dakika sıcaklığını yazalım, sonra noktaları birleştirelim. Çıkan çizgiye **ısınma grafiği** denir.'),
 a('Altta zaman, solda sıcaklık var. Bu grafik −20 °C’deki buzun ısınmasıdır; süreler örnektir.',ISIN),
 a('Çizgi **yokuş** çıkıyorsa sıcaklık artıyor: madde tek hâlde. Çizgi **düz** ise sıcaklık sabit: madde hâl değiştiriyor.'),
 b('Soldan sağa okuyalım.','0 ile 2. dakika: katı ısınıyor','2 ile 6. dakika: eriyor, katı ve sıvı bir arada','6 ile 14. dakika: sıvı ısınıyor','14 ile 18. dakika: kaynıyor, sıvı ve gaz bir arada'),
 a('Düzlüğün hizasındaki sıcaklık önemlidir. İlk düzlük **erime sıcaklığını** (0 °C), ikincisi **kaynama sıcaklığını** (100 °C) verir.'),
 a('Düzlükte de ısı alınır. Isıtıcı hiç kapanmadı.')],
 Q('Saf bir katı ısıtılıyor: sıcaklık 5. dakikaya kadar artıyor, 5 ile 9. dakika arasında 40 °C’de kalıyor. Bu arada madde hangi hâldedir?','Katı ve sıvı bir arada',('Yalnız katı','5. dakikada erime başladı; sıvı da oluşuyor.'),('Yalnız sıvı','Hepsi sıvı olsaydı sıcaklık yeniden artmaya başlardı.'),'Evet: düzlükte erime sürüyor, ikisi bir arada.'),
 [b('Bir küçük tabloyla dene: 10, 20, 30, 30, 30, 40 °C','10, 20, 30: artıyor, katı ısınıyor','30, 30, 30: sabit, eriyor','sonra 40: hepsi eridi, sıvı ısınıyor','erime sıcaklığı 30 °C')],
 Q('Saf bir katının dakikalık sıcaklıkları: 20, 45, 70, 70, 70, 85 °C. Erime sıcaklığı kaçtır?','70 °C',('20 °C','20, başlangıç sıcaklığı. Tekrar eden sıcaklığı ara.'),('85 °C','85’te madde artık sıvı ve ısınıyor. Sabit kalan sayı hangisi?'),'Evet: sıcaklık 70 °C’de sabit kalmış.')),
P(B4_,'Soğuma grafiği: aynı yolu geri in',[
 a('Şimdi sıcak bir sıvıyı soğumaya bırakalım. Isı **veriyor**, sıcaklığı düşüyor. Çizgi aşağı iner.'),
 a('Yine bir düzlük çıkıyor. Bu kez sıvı **donuyor**.',graf([([(0,80),(3,50),(7,50),(10,20)],'c-vurgu')],[0,3,7,10],[0,20,50,80],'zaman (dk)','sıcaklık (°C)',[(5,57,'donma')])),
 b('Soldan sağa okuyalım.','0 ile 3. dakika: sıvı soğuyor','3 ile 7. dakika: donuyor, sıvı ve katı bir arada','7 ile 10. dakika: katı soğuyor'),
 a('Düzlük 50 °C’de: **donma sıcaklığı** 50 °C. Aynı saf maddenin erime sıcaklığı da 50 °C’dir. İkisi eşittir.'),
 a('Donarken sıcaklık sabit ama madde ısı **vermeyi sürdürür**. Düzlük “ısı alışverişi yok” demek değildir.')],
 Q('Sıvı soğurken sıcaklığı 30 °C’de bir süre sabit kaldı, sonra düştü. Erime sıcaklığı kaçtır?','30 °C',('60 °C','İkiyle çarpmaya gerek yok. Donma ve erime aynı sıcaklıkta olur.'),('Bulunamaz','Donma sıcaklığını biliyoruz; erime sıcaklığı da ona eşittir.'),'Evet: donma ve erime sıcaklığı eşittir.'),
 [a('Aynı kapıdan girip çıkmak gibi. Katı olurken de sıvı olurken de kapı aynı sıcaklıktadır; yalnız yürüdüğün yön değişir.')],
 Q('Su 0 °C’de donarken ısı bakımından ne yapar?','Çevreye ısı verir',('Çevreden ısı alır','Isı alarak olan erimedir. Donma onun tersi.'),('Isı alıp vermez','Sıcaklık sabit ama donma sürüyor; bunun için ısı kaybetmesi gerekir.'),'Evet: donarken ısı verir, sıcaklık sabittir.')),
P(B4_,'İki çizgiyi karşılaştırmak',[
 a('Sınavda çoğu kez aynı grafikte iki çizgi olur. Önce neyin **aynı** olduğunu oku: kütle mi, madde mi?'),
 a('Burada madde aynı, ısıtıcılar özdeş. 1. örnek 100 g, 2. örnek 200 g.',graf([([(0,20),(2,60),(5,60),(6,80)],'c-vurgu'),([(0,20),(4,60),(10,60),(12,80)],'c-cizgi')],[0,2,4,5,10,12],[0,20,40,60,80],'zaman (dk)','sıcaklık (°C)',[(5,75,'1'),(10.3,75,'2')])),
 b('Karşılaştıralım.','erime sıcaklığı: ikisi de 60 °C, madde aynı','60 °C’ye varış: 2 dk ve 4 dk','düzlük: 3 dk ve 6 dk, 200 g iki kat sürdü'),
 a('Demek ki kütle artınca düzlük **uzar** ama **yükselmez**.'),
 a('Madde farklı, kütle eşit olsaydı ne olurdu? Dik çıkan çizginin öz ısısı **küçük**, yatık çıkanın öz ısısı **büyük** olurdu.')],
 Q('Aynı katının 50 g ve 150 g’lık örnekleri özdeş ısıtıcılarda ısıtılıyor. Hangisi iki örnekte aynıdır?','Erime sıcaklığı',('Erime süresi','Çok olan daha uzun sürede erir; süre aynı olmaz.'),('Erirken alınan ısı','Üç kat kütle üç kat ısı ister. Kütleye bağlı olmayanı ara.'),'Evet: erime sıcaklığı kütleye bağlı değildir.'),
 [b('Kütleyi iki katına çıkar, bak ne değişir.','erime sıcaklığı: aynı','öz ısı: aynı','gereken toplam ısı: iki kat','özdeş ısıtıcıda geçen süre: iki kat')],
 Q('Eşit kütleli iki sıvıdan özdeş ısıtıcıda K 5 dakikada 40 °C, L 20 °C ısınıyor. Öz ısısı büyük olan hangisi?','L',('K','K daha çabuk ısındı; bu küçük öz ısı demektir.'),('Eşittir','Eşit olsaydı aynı sürede aynı kadar ısınırlardı.'),'Evet: zor ısınan L’nin öz ısısı büyüktür.')),
P(B5_,'Türkiye’de kimya endüstrisi',[
 a('Sabun, boya, gübre, ilaç, deterjan, plastik… Bunları üreten fabrikaların hepsine birden **kimya endüstrisi** denir. Endüstri “sanayi” demektir.'),
 a('Bir ürünü yapmak için başta gereken maddeye **ham madde** denir. Ekmeğin ham maddesi un, plastiğin çoğunlukla petroldür.'),
 a('Yurt dışından mal almaya **ithalat**, yurt dışına mal satmaya **ihracat** denir.',S(100,R(110,30,100,40,'c-dolu3'),T(160,55,'Türkiye',14),ok(10,50,102,50),ok(218,50,310,50),T(56,40,'ithalat',13),T(56,68,'alırız',13),T(264,40,'ihracat',13),T(264,68,'satarız',13))),
 a('Türkiye’nin kimya endüstrisi birçok ürün üretip satar. Yine de ham maddenin önemli bölümü dışarıdan gelir; kimyasal ürünlerde **ithalat ihracattan fazladır**.'),
 a('Bu farkı azaltmanın yolu yerli ham maddeyi değerlendirmek, araştırma yapmak ve işlenmiş ürün satmaktır. Örneğin Türkiye bor mineralleri bakımından zengindir.'),
 a('Bu alanda kimyager, kimya mühendisi, kimya teknisyeni gibi meslekler çalışır.')],
 Q('Bir boya fabrikası, ham maddesini yurt dışından alıyor. Bu işe ne denir?','İthalat',('İhracat','İhracat yurt dışına satmaktır. Burada satın alma var.'),('Ham madde','Ham madde alınan şeyin adıdır; soruda yapılan iş soruluyor.'),'Evet: dışarıdan almak ithalattır.'),
 [a('“İhraç” ile “hariç” sözcükleri akrabadır; ikisi de **dışarıyı** anlatır. Öyleyse ihracat dışarı satmak, ithalat içeri almaktır.')],
 Q('Kimya endüstrisinde dışa bağımlılığı azaltan adım hangisidir?','Yerli ham maddeyi işleyip ürüne dönüştürmek',('Bütün ham maddeyi dışarıdan almak','Bu, dışa bağımlılığı artırır.'),('Araştırma çalışmalarını bırakmak','Araştırma olmadan yeni ürün geliştirilemez.'),'Evet: yerli üretim dışarıdan alımı azaltır.')),
P(B5_,'Hepsi birlikte: soruya nereden başlarım?',[
 a('Önce **neler eşit**, ona bak: kütle mi, madde mi, süre mi? Sonra **ne farklı**, onu bul. Farklı olan şey sonucun nedenidir.'),
 a('Bir örnek: kütleleri eşit K ve L katıları özdeş ısıtıcılarla ısıtılıyor.',graf([([(0,20),(2,60),(8,60),(9,80)],'c-vurgu'),([(0,20),(4,40),(6,40),(12,70)],'c-cizgi')],[0,2,4,6,8,12],[0,20,40,60,80],'zaman (dk)','sıcaklık (°C)',[(8,76,'K'),(11,75,'L')])),
 b('Erime sıcaklıklarını oku.','K’nin düzlüğü 60 °C hizasında','L’nin düzlüğü 40 °C hizasında','erime sıcaklıkları farklı: farklı maddeler'),
 b('Erime ısılarını karşılaştır.','K’nin düzlüğü: 8 − 2 = 6 dakika','L’nin düzlüğü: 6 − 4 = 2 dakika','kütleler eşit, K daha çok ısı aldı','K’nin erime ısısı daha büyük'),
 b('Katı hâldeki öz ısıları karşılaştır.','K: 2 dakikada 40 °C arttı','L: 4 dakikada 20 °C arttı','L zor ısındı: öz ısısı daha büyük'),
 a('Üç soru yetti: Düzlük hangi hizada? Düzlük ne kadar uzun? Yokuş ne kadar dik?')],
 Q('Eşit kütleli iki katıdan birincinin düzlüğü 3, ikincinin 9 dakika sürüyor. Isıtıcılar özdeş. Ne söylenir?','İkincinin erime ısısı daha büyüktür',('İkincinin erime sıcaklığı daha büyüktür','Erime sıcaklığını düzlüğün uzunluğu değil, hizası gösterir.'),('Birinci daha çok ısı almıştır','Kısa süre, özdeş ısıtıcıda az ısı demektir.'),'Evet: uzun düzlük, eşit kütlede daha büyük erime ısısı.'),
 [b('Üç bilgiyi eşleştir.','düzlüğün hizası: erime sıcaklığı','düzlüğün uzunluğu: erirken alınan ısı','yokuşun dikliği: öz ısı (dikse küçük)')],
 Q('Eşit kütleli iki sıvının çizgilerinden biri daha dik çıkıyor. Isıtıcılar özdeş. Dik çizgi neyi gösterir?','Öz ısının küçük olduğunu',('Öz ısının büyük olduğunu','Dik çizgi çabuk ısınma demek; büyük öz ısı yavaşlatırdı.'),('Kütlenin büyük olduğunu','Kütleler eşit verilmiş; fark maddenin cinsinden geliyor.'),'Evet: çabuk ısınan sıvının öz ısısı küçüktür.')),
]

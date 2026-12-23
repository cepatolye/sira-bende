from ortak import *
A1,A2,A3,A4,A5='Asit ve baz nedir?','pH ölçeği','Ayıraçlar','Eşyaya ve çevreye etkisi','Sınavdaki gibi'
def ph(isaret=(),alt=None):
    """0-14 pH ölçeği; isaret: (değer, yazı) üstte ok ile gösterilir. Üst üste binmesin diye satır satır dizilir."""
    X=lambda v:20+v*20;o=[];n=len(isaret);y0=10+n*20
    for i,(v,t) in enumerate(isaret):
        y=14+i*20;an='start' if v<7 else 'end';o+=[L(X(v),y-4,X(v),y0+8,'c-ince'),T(X(v)+(5 if v<7 else -5),y,t,13,a=an),f"<path class='c-vurgu' d='M{X(v)-4:g} {y0+3} L{X(v):g} {y0+9} L{X(v)+4:g} {y0+3}'/>"]
    o+=[R(10,y0+12,140,22,'c-dolu2',0),R(150,y0+12,20,22,'c-cizgi',0),R(170,y0+12,140,22,'c-dolu',0)]
    for v in range(15):o+=[L(X(v),y0+34,X(v),y0+39),T(X(v),y0+53,str(v),12)]
    o+=[T(78,y0+28,'asit',13),T(242,y0+28,'baz',13),T(160,y0+72,'7: nötr',13)]
    H=y0+80
    if alt:o.append(T(160,H+12,alt,13));H+=20
    return S(H,*o)
def kap(*k,alt=None):
    """k: (üst yazı, sıvı sınıfı, sıvı içi yazı, alt yazı)"""
    n=len(k);g=320/n;o=[]
    for i,(u,c,ic,d) in enumerate(k):
        x=i*g+g/2;o+=[T(x,16,u,13),R(x-32,54,64,46,c,3),L(x-32,28,x-32,100),L(x+32,28,x+32,100),L(x-32,100,x+32,100),T(x,82,ic,13),T(x,120,d,13)]
    if alt:o.append(T(160,142,alt,13))
    return S(150 if alt else 128,*o)
def turnusol(*k):
    o=[]
    for i,(once,sonra,siv) in enumerate(k):
        y=8+i*52;o+=[R(10,y,74,30,'c-dolu' if 'mavi' in once else 'c-cizgi'),T(47,y+20,once,13),L(90,y+15,190,y+15,'c-vurgu'),T(140,y+9,siv,13),f"<path class='c-vurgu' d='M182 {y+9} L190 {y+15} L182 {y+21}'/>",R(198,y,112,30,'c-dolu' if 'mavi' in sonra else 'c-cizgi'),T(254,y+20,sonra,13)]
    return S(8+len(k)*52-12,*o)
def tb(sat,ust,w,f=13):
    o=[];y=6;x0=(320-sum(w))/2
    for r in [ust]+sat:
        x=x0
        for j,c in enumerate(r):o.append(R(x,y,w[j],30,'c-dolu' if r is ust else 'c-cizgi',0));o.append(T(x+w[j]/2,y+20,c,f));x+=w[j]
        y+=30
    return S(y+6,*o)
def yagmur():
    return S(170,R(10,100,34,52,'c-dolu',0),R(20,70,12,30,'c-dolu',0),T(40,166,'baca, egzoz',12),L(30,66,108,46,'c-ince'),T(84,76,'gazlar',12),"<path class='c-dolu2' d='M112 52 Q104 26 134 28 Q146 8 170 22 Q198 12 204 34 Q222 40 208 56 L118 56 Q112 56 112 52 Z'/>",T(160,46,'su buharı',12),*[L(130+i*18,64,122+i*18,84,'c-vurgu') for i in range(5)],T(214,82,'asit yağmuru',12,a='start'),L(110,152,310,152),R(128,112,30,40,'c-cizgi',0),T(143,166,'mermer',12),L(214,152,214,124),"<circle class='c-dolu3' cx='214' cy='114' r='14'/>",T(214,166,'orman',12),R(256,146,48,8,'c-dolu',2),T(280,166,'göl',12))
def birlikte(*s,c='c-dolu2'):
    o=[];y=6
    for a_ in s:o+=[R(20,y,280,34,c),T(160,y+22,a_,14)];y+=42
    return S(y,*o)
parca=[
P(A1,'Limon neden ekşi?',[
 a('Limonu, sirkeyi, yoğurdu düşün. Üçünün ortak bir tarafı var: **ekşi**.'),
 a('Bu ekşiliği veren maddelere **asit** denir. Limonda sitrik asit, sirkede asetik asit, yoğurtta laktik asit bulunur.',tablo([['limon','sitrik asit'],['sirke','asetik asit'],['yoğurt','laktik asit'],['gazoz','karbonik asit']],['yiyecek','içindeki asit'],w=(110,140))),
 a('Midemizde de asit var. Mide özsuyundaki asit, besinlerin sindirilmesine yardım eder.'),
 a('**Çok önemli:** Laboratuvardaki ya da temizlik dolabındaki hiçbir maddenin **tadına bakılmaz**. Bazı asitler deriyi bile yakar.'),
 b('Birlikte: süt mü daha asitli, yoğurt mu?','sütün tadı hafif','yoğurt belirgin biçimde ekşi','yoğurtta daha çok asit var')],
 q('Hangisi asitli bir besindir?',['Limon suyu','Sabunlu su','Karbonatlı su'],0,['Sabun ekşi bir besin değildir; bazlarda göreceğiz.','Karbonat ekşi değildir; bazlarda göreceğiz.'],'Evet: limonda sitrik asit var.'),
 [a('Ağzını buruşturan yiyecekleri say: erik, turşu, sirke, limon. Hepsinde asit var.',tablo([['ekşi erik','asit var'],['turşu','asit var'],['sirke','asit var']],w=(120,120)))],
 q('Bilinmeyen bir sıvının asit olup olmadığını nasıl anlamak **yanlıştır**?',['Öğretmene sormak','Etiketini okumak','Tadına bakmak'],2,['Öğretmene sormak güvenlidir.','Etiket okumak güvenlidir.'],'Evet: bilinmeyen madde asla tadılmaz.')),
P(A1,'Sabun neden kayar?',[
 a('Ellerini sabunla: parmakların **kayar**. Diş macununu, bulaşık deterjanını, çamaşır suyunu düşün.'),
 a('Bu maddeler **baz** içerir. Bazlar asitlerin karşısında duran öteki büyük gruptur.',tablo([['sabun','baz'],['diş macunu','baz'],['karbonatlı su','baz'],['çamaşır suyu','baz']],['madde','grubu'],w=(130,90))),
 a('Bazların sulu çözeltileri ele **kayganlık** verir, tatları **acıdır**. Yine de dokunarak ya da tadarak denenmez.'),
 a('Kuvvetli bazlar da en az asitler kadar tehlikelidir. Lavabo açıcı deriyi ve gözü yakar.'),
 b('Karşılaştıralım.','asit: ekşi (limon, sirke)','baz: acı, kaygan (sabun)','ikisinin kuvvetlisi de yakıcı')],
 q('Hangisi baz özelliği gösterir?',['Sirke','Sabun','Gazoz'],1,['Sirke ekşidir, asit içerir.','Gazozda karbonik asit bulunur.'],'Evet: sabunlu su kaygandır, bazdır.'),
 [a('Mutfak rafı çoğunlukla asit tarafı, temizlik rafı çoğunlukla baz tarafıdır. İstisna: kireç çözücü ve tuz ruhu asittir.',tablo([['limon, sirke','asit'],['sabun, deterjan','baz'],['tuz ruhu','asit']],w=(150,90)))],
 q('Ele kayganlık veren madde grubu hangisidir?',['Asitler','Bazlar','Nötr maddeler'],1,['Asitlerin belirgin özelliği ekşiliktir.','Saf su nötrdür, kaygan değildir.'],'Evet: sabun bunun en bilinen örneği.')),
P(A1,'İçlerinde ne var: H⁺ ve OH⁻',[
 a('Asit ve bazı birbirinden ayıran, suya karışınca ortaya çıkardıkları küçük taneciklerdir.'),
 a('Elektrik yüklü taneciğe **iyon** denir. Artı yüklüyse sağ üstüne +, eksi yüklüyse − yazılır.'),
 a('Asitler suda **hidrojen iyonu** (H⁺) verir. Bazlar suda **hidroksit iyonu** (OH⁻) verir.',kap(('asit','c-dolu2','H⁺ çok','ekşi'),('baz','c-dolu','OH⁻ çok','kaygan'))),
 b('Formülden ipucu:','HCl: H ile başlıyor, asit','NaOH: OH ile bitiyor, baz'),
 a('Ama formül her zaman yetmez. **NH₃** (amonyak) içinde OH görünmez ama **bazdır**. Bunu ezberle. Su (H₂O) da H ile başlar ama **nötrdür**.'),
 a('İyonlar hareket edebildiği için asit ve baz çözeltilerinin ikisi de **elektrik akımını iletir**.')],
 q('Suda OH⁻ iyonu veren maddeye ne denir?',['Asit','Nötr madde','Baz'],2,['Asitler H⁺ verir.','Nötr maddede iki taraf da baskın değildir.'],'Evet: hidroksit iyonu bazı gösterir.'),
 [a('Kısa ezber: **H**⁺ **a**sidin, **OH**⁻ **b**azın taneciği. HCl’nin başına, NaOH’nin sonuna bak.',tablo([['HCl','H⁺','asit'],['NaOH','OH⁻','baz']],['formül','verdiği iyon','grubu'],w=(90,110,80)))],
 q('Asit çözeltisi elektrik akımını iletir mi?',['İletir','İletmez','Yalnız bazlar iletir'],0,['İçindeki iyonlar hareket eder ve akımı taşır.','Asitlerde de iyon vardır.'],'Evet: hem asit hem baz çözeltisi iletir.')),
P(A1,'Tanınması gereken asit ve bazlar',[
 a('Sınavda formül ya da günlük ad çıkabilir. En çok kullanılanları iki listeye ayırıyoruz.'),
 a('Asitler:',tablo([['HCl','hidroklorik asit','tuz ruhu'],['H₂SO₄','sülfürik asit','zaç yağı'],['HNO₃','nitrik asit','kezzap']],['formül','adı','günlük ad'],w=(76,124,104))),
 a('Bazlar:',tablo([['NaOH','sodyum hidroksit','sud kostik'],['KOH','potasyum hidroksit','potas kostik'],['Ca(OH)₂','kalsiyum hidroksit','sönmüş kireç'],['NH₃','amonyak','amonyak']],['formül','adı','günlük ad'],w=(76,136,104))),
 a('Araba aküsünde sülfürik asit, sabun yapımında sodyum hidroksit, badanada sönmüş kireç kullanılır.'),
 b('Birlikte ayıralım: HNO₃, KOH, NH₃','HNO₃: H ile başlıyor, asit','KOH: OH ile bitiyor, baz','NH₃: istisna, baz')],
 q('Hangisi bazdır?',['H₂SO₄','NH₃','HCl'],1,['Sülfürik asit, adı üstünde.','Hidroklorik asit, adı üstünde.'],'Evet: amonyak, OH görünmese de bazdır.'),
 [a('Adına bak: “asit” geçiyorsa asit, “hidroksit” geçiyorsa baz. Tek ezber amonyak.',birlikte('… asit → asit','… hidroksit → baz','amonyak → baz'))],
 q('Kalsiyum hidroksit hangi gruptandır?',['Baz','Asit','Nötr'],0,['Adında “asit” yok, “hidroksit” var.','Hidroksit iyonu veren madde nötr değildir.'],'Evet: sönmüş kireç bir bazdır.')),
P(A2,'Ne kadar asit? pH ölçeği',[
 a('Limon da süt de asit tarafında. Ama biri çok ekşi, öteki neredeyse hiç. Bunu **sayıyla** söylemek gerekir.'),
 a('Bu sayının adı **pH**. 0’dan 14’e kadar uzanan bir ölçektir.',ph()),
 a('pH **7’den küçükse** madde asittir. pH **7’den büyükse** bazdır.'),
 a('pH tam **7** ise madde ne asit ne bazdır; buna **nötr** denir. Saf su nötrdür.'),
 b('Birlikte: limon 2, sabunlu su 10, saf su 7.','2 < 7: limon asit','10 > 7: sabunlu su baz','7 = 7: saf su nötr')],
 q('pH değeri 5 olan sıvı nedir?',['Baz','Nötr','Asit'],2,['Baz için 7’den büyük olmalı.','Nötr için tam 7 olmalı.'],'Evet: 5, 7’den küçük.'),
 [a('Cetvelin ortasına 7 yaz. Solunda kalan asit, sağında kalan baz. Sayıyı koy, hangi yanda diye bak.',ph(((5,'burada'),)))],
 q('pH değeri 9 olan sıvı nedir?',['Asit','Baz','Nötr'],1,['Asit için 7’den küçük olmalı.','Nötr için tam 7 olmalı.'],'Evet: 9, 7’den büyük.')),
P(A2,'Hangisi daha asidik?',[
 a('İki sıvı da asit olabilir. Hangisi **daha asidik**? Yanıt, 7’den ne kadar uzak olduğunda.'),
 a('**0’a yaklaştıkça** asitlik artar. **14’e yaklaştıkça** bazlık artar.',ph(((2,'limon'),(6,'süt'),(12,'çamaşır suyu'),(10,'sabunlu su')),'değerler yaklaşıktır')),
 b('Limon (2) ile süt (6):','ikisi de 7’den küçük: asit','2, 0’a daha yakın','limon daha asidik'),
 b('Sabunlu su (10) ile çamaşır suyu (12):','ikisi de 7’den büyük: baz','12, 14’e daha yakın','çamaşır suyu daha bazik'),
 a('Dikkat: **pH küçülünce asitlik büyür.** Büyük sayı, çok asit demek değildir.')],
 q('pH değerleri 1, 4 ve 6 olan sıvılardan en asidik olanı hangisidir?',['pH’si 6 olan','pH’si 4 olan','pH’si 1 olan'],2,['6, 7’ye en yakın; asitliği en az olan.','4 asittir ama 0’a daha yakın olan var.'],'Evet: 0’a en yakın olan 1.'),
 [a('Bir binada zemin kat 7 olsun. Aşağı indikçe asit, yukarı çıktıkça baz. En alttaki kat en asidik.',ph(((1,'en asidik'),(13,'en bazik'))))],
 q('pH değerleri 8, 10 ve 13 olan sıvılardan en bazik olanı hangisidir?',['pH’si 13 olan','pH’si 8 olan','pH’si 10 olan'],0,['8, 7’ye en yakın; bazlığı en az.','10 bazdır ama 14’e daha yakın olan var.'],'Evet: 14’e en yakın olan 13.')),
P(A2,'Su eklenirse pH ne olur?',[
 a('Limonatayı çok ekşi yaptın, üstüne su ekledin. Ekşiliği **azaldı**. Yani asitliği azaldı.'),
 a('Bir çözeltiye su eklemeye **seyreltmek** denir. Asit seyreltilince pH, 7’ye doğru **yükselir**.'),
 a('Baz seyreltilince pH, 7’ye doğru **düşer**. İkisi de nötre **yaklaşır**.',S(120,L(20,60,300,60),*[L(20+v*20,54,20+v*20,66) for v in(0,7,14)],T(20,84,'0',13),T(160,84,'7',13),T(300,84,'14',13),L(50,40,140,40,'c-vurgu'),"<path class='c-vurgu' d='M132 34 L140 40 L132 46'/>",L(270,40,180,40,'c-vurgu'),"<path class='c-vurgu' d='M188 34 L180 40 L188 46'/>",T(94,26,'aside su ekle',13),T(228,26,'baza su ekle',13),T(160,110,'ikisi de 7’ye yaklaşır',13))),
 a('Yalnız su eklemekle asit, baza **dönüşmez**. 7’yi geçip öbür tarafa atlamaz.'),
 a('Asitliği azaltmanın başka yolu **baz eklemektir**: pH yükselir. Çok asitli tarla toprağına bu yüzden ölçülü sönmüş kireç (baz) karıştırılır.'),
 a('Derişik (çok yoğun) asidin üstüne su dökmek tehlikelidir, sıçrar. Bu işi yalnız öğretmen, kurallarıyla yapar.'),
 b('Birlikte: pH’si 3 olan limonataya su eklendi. Yeni pH?','asit, 7’ye doğru gider','3’ten büyük olur','7’den küçük kalır','örneğin 4')],
 q('pH’si 11 olan sabunlu suya saf su eklenirse pH değeri nasıl değişir?',['11’den büyük olur','11’den küçük, 7’den büyük olur','7’nin altına iner'],1,['Su eklemek bazlığı artırmaz, azaltır.','Su, bazı aside çevirmez.'],'Evet: nötre yaklaşır ama baz kalır.'),
 [a('Koyu çaya su kattıkça açılır, ama ayrana dönmez. Asit de su eklenince zayıflar, baza dönmez.',tablo([['asit + su','artar'],['baz + su','azalır']],['ne yaptık','pH'],w=(120,100)))],
 q('pH’si 2 olan çözeltiye saf su ekleniyor. Yeni pH hangisi olabilir?',['3','1','9'],0,['1 daha asidik demektir. Su asitliği azaltır.','9 bazdır. Su, asidi baza çevirmez.'],'Evet: 2’den büyük, 7’den küçük.')),
P(A3,'Ayıraç nedir? Turnusol kâğıdı',[
 a('Tadamıyorsak, dokunamıyorsak nasıl anlayacağız? Renk değiştiren yardımcılar var.'),
 a('Asit ya da bazla karşılaşınca **renk değiştiren** maddeye **ayıraç** denir. En tanınmışı **turnusol**.'),
 a('**Asit**, mavi turnusolu **kırmızıya** çevirir.',turnusol(('mavi','kırmızı','asit'))),
 a('**Baz**, kırmızı turnusolu **maviye** çevirir.',turnusol(('kırmızı','mavi','baz'))),
 a('Kâğıt zaten o renkteyse değişiklik görmezsin. Asit, kırmızı turnusolu değiştirmez. Nötr madde ikisini de değiştirmez.'),
 b('Ezber yardımı:','asit: kırmızı','baz: mavi')],
 q('Mavi turnusol bir sıvıda kırmızıya dönüyor. Sıvı nedir?',['Asit','Baz','Nötr'],0,['Bazda mavi turnusol mavi kalır.','Nötr sıvı turnusolun rengini değiştirmez.'],'Evet: asitte turnusol kırmızı olur.'),
 [a('Sonuç rengine bak: kâğıt sonunda **kırmızıysa** ve değiştiyse asit, sonunda **maviyse** ve değiştiyse baz.',turnusol(('mavi','kırmızı','limon'),('kırmızı','mavi','sabun')))],
 q('Sabunlu suya kırmızı turnusol batırılıyor. Ne olur?',['Kırmızı kalır','Maviye döner','Renksiz olur'],1,['Kırmızı kalması için sıvının asit ya da nötr olması gerekirdi.','Turnusol renksiz olmaz; o başka bir ayıracın özelliği.'],'Evet: sabunlu su bazdır.')),
P(A3,'Tek kâğıt yetmeyebilir',[
 a('Kırmızı turnusolu bir sıvıya batırdık, **renk değişmedi**. Bu sıvı kesin asit mi?'),
 b('Düşünelim.','asit olsaydı: kırmızı kalırdı','nötr olsaydı: yine kırmızı kalırdı','baz olsaydı: maviye dönerdi','sonuç: asit ya da nötr'),
 a('Demek ki yalnız “baz değil” diyebiliriz. Kesin karar için **mavi** turnusolu da denemek gerekir.',tb([['asit','kırmızı','kırmızı'],['nötr','mavi','kırmızı'],['baz','mavi','mavi']],['sıvı','mavi kâğıt','kırmızı kâğıt'],(70,100,120))),
 a('Tablodan oku: iki kâğıt da kendi renginde kaldıysa sıvı **nötrdür**.')],
 q('Mavi turnusol mavi kaldı. Bu sıvı için ne söylenir?',['Kesin bazdır','Kesin nötrdür','Baz ya da nötrdür'],2,['Nötr sıvıda da mavi, mavi kalır.','Baz da mavi turnusolu değiştirmez.'],'Evet: yalnız asit olmadığını biliyoruz.'),
 [a('Kapıyı çalan kişi “ben Ali değilim” dedi. Kim olduğunu hâlâ bilmiyorsun. Değişmeyen kâğıt da yalnız “şu değilim” der.',tablo([['mavi, mavi kaldı','asit değil'],['kırmızı, kırmızı kaldı','baz değil']],w=(170,110)))],
 q('Mavi kâğıt mavi, kırmızı kâğıt kırmızı kaldı. Sıvı nedir?',['Nötr','Asit','Baz'],0,['Asit mavi kâğıdı kırmızı yapardı.','Baz kırmızı kâğıdı mavi yapardı.'],'Evet: hiçbiri değişmedi, sıvı nötr.')),
P(A3,'Fenolftalein, metil oranj, lahana suyu',[
 a('Laboratuvarda damlayla kullanılan ayıraçlar da var. İkisini bilmen yeter.'),
 a('**Fenolftalein** asitte **renksiz**, bazda **pembe** görünür.',kap(('asit','c-cizgi','renksiz','fenolftalein'),('baz','c-cizgi','pembe','fenolftalein'))),
 a('**Metil oranj** asitte **kırmızı**, bazda **sarı** görünür.',kap(('asit','c-cizgi','kırmızı','metil oranj'),('baz','c-dolu2','sarı','metil oranj'))),
 a('Mutfaktan bir ayıraç: **kırmızı lahana suyu**. Asitte kırmızı ya da pembe, bazda yeşil ya da sarıya döner. Çilek ve gül yaprağı gibi bitkilerden de ayıraç yapılır.'),
 b('Üçünü yan yana yaz.','turnusol: asitte kırmızı, bazda mavi','fenolftalein: asitte renksiz, bazda pembe','metil oranj: asitte kırmızı, bazda sarı')],
 q('Bir sıvıya fenolftalein damlatılınca pembe oldu. Sıvı nedir?',['Asit','Baz','Saf su'],1,['Fenolftalein asitte renksiz kalır.','Fenolftalein saf suda da renksizdir.'],'Evet: pembe, bazı gösterir.'),
 [a('Kart hazırla: önüne ayıracın adını, arkasına iki rengi yaz. Günde bir kez karıştırıp bak.',tb([['turnusol','kırmızı','mavi'],['fenolftalein','renksiz','pembe'],['metil oranj','kırmızı','sarı']],['ayıraç','asitte','bazda'],(110,90,90)))],
 q('Metil oranj bazda hangi renktedir?',['Kırmızı','Mavi','Sarı'],2,['Kırmızı, asitteki rengidir.','Mavi, turnusolun bazdaki rengidir.'],'Evet: metil oranj bazda sarıdır.')),
P(A3,'pH kâğıdı ve pH metre',[
 a('Turnusol yalnız “asit mi, baz mı” der. **Ne kadar** asit olduğunu söylemez.'),
 a('**pH kâğıdı** birçok renge girebilir. Rengini kutunun üstündeki renk listesiyle karşılaştırıp pH değerini okursun.'),
 a('**pH metre** ise değeri ekranda sayı olarak gösteren alettir.',tb([['turnusol','asit mi, baz mı'],['pH kâğıdı','yaklaşık pH değeri'],['pH metre','sayı olarak pH']],['araç','ne söyler'],(110,170))),
 b('Birlikte: iki asitten hangisi daha asidik, neyle anlarım?','turnusol: ikisinde de kırmızı, ayırt edemez','pH metre: biri 2, öteki 5','2 olan daha asidik')],
 q('İki asitli sıvıdan hangisinin daha asidik olduğunu hangisi gösterir?',['pH metre','Mavi turnusol','Kırmızı turnusol'],0,['İkisinde de kırmızıya döner, fark görünmez.','Asitte zaten kırmızı kalır.'],'Evet: pH metre sayı verir, sayılar karşılaştırılır.'),
 [a('El ile “sıcak” dersin, termometreyle “38 derece”. Turnusol el gibi, pH metre termometre gibidir.',tablo([['el','termometre'],['turnusol','pH metre']],['kabaca','sayıyla'],w=(110,120)))],
 q('Turnusol kâğıdı hangisini söyleyemez?',['Sıvının baz olduğunu','Sıvının asit olduğunu','Sıvının pH değerini'],2,['Kırmızı turnusol maviye dönerse baz olduğunu söyler.','Mavi turnusol kırmızıya dönerse asit olduğunu söyler.'],'Evet: değer için pH kâğıdı ya da pH metre gerekir.')),
P(A4,'Asit ve bazların eşyaya etkisi',[
 a('Mermer tezgâha limon sıkılırsa parlaklığı gider, orada mat bir iz kalır. Neden?'),
 a('Asitler **mermeri** ve birçok **metali aşındırır**. Mermer ile asit tepkimeye girer, gaz çıkar.',tb([['asit','mermer, birçok metal'],['kuvvetli baz','cam, porselen, bazı metaller']],['madde','neyi aşındırır'],(100,205))),
 a('Kuvvetli bazlar ise **cam** ve **porselende** zamanla matlaşma yapar. Bardakların bulaşıkta donuklaşması buna örnektir.'),
 a('Bu yüzden turşu, salça ve limon gibi asitli yiyecekler **cam** kapta saklanır; metal kapta uzun süre bekletilmez.'),
 b('Birlikte: mermer tezgâh neyle silinmemeli?','sirke: asit','tuz ruhu: asit','ikisi de mermeri aşındırır','çok sulu arap sabunu uygundur')],
 q('Limon suyunu uzun süre saklamak için hangi kap uygundur?',['Demir kap','Cam kap','Mermer kap'],1,['Asit demiri aşındırır.','Asit mermeri aşındırır.'],'Evet: limon suyu cama zarar vermez.'),
 [a('Kısa eşleşme: asidin düşmanı olduğu şeyler **m** ile başlıyor: **m**ermer ve **m**etal.',birlikte('asit → mermer, metal','kuvvetli baz → cam, porselen'))],
 q('Sirke hangi yüzeye zarar verir?',['Cam sürahi','Porselen tabak','Mermer basamak'],2,['Sirke asittir; cam ona dayanır.','Porselen sirkeye dayanır.'],'Evet: mermer asitle tepkimeye girer.')),
P(A4,'Asit yağmuru',[
 a('Fabrika bacalarından, araba egzozlarından, soba dumanından havaya gazlar karışır.'),
 a('Kömür ve petrol gibi **fosil yakıtlar** yanınca kükürt dioksit ve azotlu gazlar çıkar. Bunlar havadaki **su buharıyla** birleşip asit oluşturur.',yagmur()),
 a('Bu asit yağmur, kar ya da sisle yere iner. Buna **asit yağmuru** denir.'),
 a('Temiz yağmur da hafif asidiktir, pH’si yaklaşık 5,6’dır. Asit yağmurunun pH’si bundan **daha küçüktür**.'),
 a('Zararları: ağaçların yaprağını yakar, toprağı ve gölleri asitlendirir, balıkları öldürebilir, mermer heykelleri ve metal köprüleri aşındırır.'),
 b('Azaltmak için ne yaparız?','bacalara filtre takılır','toplu taşıma, bisiklet kullanılır','rüzgâr ve güneş enerjisi seçilir','ağaçlandırma yapılır')],
 q('Asit yağmurunun başlıca nedeni hangisidir?',['Fosil yakıtların yakılması','Rüzgâr türbinlerinin çalışması','Denizlerin buharlaşması'],0,['Türbin çalışırken yakıt yakmaz, bu gazları çıkarmaz.','Buharlaşan su temizdir; asit için o gazlar gerekir.'],'Evet: kükürt ve azotlu gazlar yakıtlardan çıkar.'),
 [b('Zinciri sırayla oku.','yakıt yanar','gazlar havaya çıkar','su buharıyla birleşir, asit olur','yağmurla yere iner')],
 q('Hangisi asit yağmurlarını azaltır?',['Kömür kullanımını artırmak','Bacalara filtre takmak','Tek kişiyle araba kullanmak'],1,['Kömür yandıkça kükürtlü gaz artar.','Daha çok araba, daha çok egzoz gazı demektir.'],'Evet: filtre gazların bir kısmını tutar.')),
P(A4,'Temizlik malzemesi güvenliği',[
 a('Bu parça sınavdan da önemli. “İkisini karıştırayım, daha iyi temizler” düşüncesi her yıl insanları zehirler.'),
 a('**Çamaşır suyu** ile **tuz ruhu** karışınca zehirli **klor gazı** çıkar. Bu ikisi asla karıştırılmaz.',birlikte('çamaşır suyu + tuz ruhu','↓','zehirli gaz çıkar')),
 a('Çamaşır suyu; kireç çözücü, sirke ya da amonyaklı ürünlerle de karıştırılmaz. Kural basit: **hiçbir temizlik ürününü karıştırma**.'),
 a('Eldiven tak, pencereyi aç, etiketi oku. Ürünü su şişesine boşaltma; biri su sanıp içebilir.'),
 a('Etiketteki işaretler uyarır: **aşındırıcı** işareti, ürünün deriye ve eşyaya zarar verdiğini söyler.'),
 b('Deriye ya da göze sıçrarsa:','bol suyla uzun süre yıka','hemen bir büyüğe haber ver','112’yi arayın','yutulursa kusturmaya çalışmayın')],
 q('Tuz ruhu ile çamaşır suyu karışırsa ne olur?',['Daha iyi temizler','Zehirli gaz çıkar','Birbirini suya çevirir'],1,['Temizlik gücü için karıştırılmaz; çok tehlikelidir.','Yalnız su oluşmaz, solunan havayı zehirleyen gaz çıkar.'],'Evet: klor gazı solunum yolunu yakar.'),
 [a('İki ürünü yan yana dolapta görünce aklında kırmızı ışık yansın: biri biter, durulanır, öteki ancak başka zaman kullanılır.',birlikte('tek ürün','eldiven','açık pencere',c='c-dolu3'))],
 q('Eline tuz ruhu sıçrayan biri ilk ne yapmalıdır?',['Üstüne çamaşır suyu dökmeli','Bezle silip beklemeli','Bol suyla yıkamalı'],2,['Zehirli gaz çıkar, durum kötüleşir.','Silmek aside yayılma zamanı verir.'],'Evet: bol su, sonra bir büyüğe ve 112’ye haber.')),
P(A5,'Deney tablosunu okumak',[
 a('Sınavda çoğunlukla üç kap ve bir tablo verilir. Öğretmen X, Y, Z sıvılarını denemiş.',tb([['X','kırmızı','kırmızı'],['Y','mavi','mavi'],['Z','mavi','kırmızı']],['sıvı','mavi kâğıt','kırmızı kâğıt'],(70,100,120))),
 a('Önce **değişen** kâğıdı ara. Değişen kâğıt kesin bilgi verir.'),
 b('Satır satır:','X: mavi kâğıt kırmızı oldu, asit','Y: kırmızı kâğıt mavi oldu, baz','Z: ikisi de değişmedi, nötr'),
 b('Buradan pH tahmini yap.','X: 7’den küçük','Y: 7’den büyük','Z: 7'),
 b('Değişkenler:','sıvının cinsi: bağımsız','kâğıdın rengi: bağımlı','sıvı miktarı, kâğıt türü: kontrol edilen'),
 a('**Bağımsız** bizim değiştirdiğimiz, **bağımlı** gözlediğimiz sonuç, **kontrol edilen** aynı tuttuğumuzdur.')],
 q('Tablodaki Y sıvısı hangisi olabilir?',['Sirke','Sabunlu su','Saf su'],1,['Sirke asittir; mavi kâğıdı kırmızı yapardı.','Saf su kırmızı kâğıdı değiştirmezdi.'],'Evet: Y bazdır, sabunlu su da baz.'),
 [b('Üç soru sor.','Mavi kâğıt değişti mi? Evetse asit','Kırmızı kâğıt değişti mi? Evetse baz','İkisi de değişmedi mi? Nötr')],
 q('Bu deneyde kâğıdın aldığı renk hangi değişkendir?',['Bağımlı','Bağımsız','Kontrol edilen'],0,['Bağımsız olan, bizim değiştirdiğimiz sıvıdır.','Renk aynı kalmıyor, sıvıya göre değişiyor.'],'Evet: renk sıvıya bağlı olarak değişti.')),
P(A5,'Hepsi birlikte',[
 a('Bir ölçekte dört madde var. Sorudaki gibi harflerle gösterilmiş.',ph(((2,'K'),(5,'L'),(13,'N'),(8,'M')))),
 a('Nereden başlarım? Önce 7’nin yerini bul, sonra her harfe **asit** ya da **baz** yaz.'),
 b('Gruplar:','K (2) ve L (5): asit','M (8) ve N (13): baz','en asidik K, en bazik N'),
 b('“L, mavi turnusolu kırmızıya çevirir” doğru mu?','L asit','asit maviyi kırmızı yapar','doğru'),
 b('“N, fenolftaleinle renksiz kalır” doğru mu?','N baz','fenolftalein bazda pembe','yanlış'),
 b('“K, mermer kapta saklanabilir” doğru mu?','K kuvvetli asidik','asit mermeri aşındırır','yanlış')],
 q('Aynı ölçekte hangisi kırmızı turnusolu maviye çevirir?',['K','L','N'],2,['K asittir, kırmızı kâğıt değişmez.','L asittir, kırmızı kâğıt değişmez.'],'Evet: N bazdır.',ph(((2,'K'),(5,'L'),(13,'N'),(8,'M')))),
 [b('Uzun soruda küçük özet çıkar.','pH < 7: asit, turnusol kırmızı','pH > 7: baz, turnusol mavi','pH = 7: nötr, turnusol değişmez')],
 q('K’ye bolca saf su eklenirse pH değeri nasıl olur?',['2’den büyük, 7’den küçük','2’den küçük','7’den büyük'],0,['2’den küçük, daha asidik demek. Su asitliği azaltır.','Su, asidi baza çevirmez.'],'Evet: 7’ye yaklaşır, geçmez.')),
]

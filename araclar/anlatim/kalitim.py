from dna import *
def pun_(ust,sol,ic,x0=78,y0=26,b_=62,h_=44,ad=('','')):
    o=[T(x0+b_,14,ad[0],12)] if ad[0] else []
    if ad[1]:o.append(coklu(4,y0+h_+10,ad[1],12,a='start'))
    for i,c in enumerate(ust):o.append(T(x0+b_*(i+.5),y0+16,c,17))
    for j,c in enumerate(sol):o.append(T(x0-14,y0+24+h_*(j+.5)+6,c,17))
    for j in range(2):
        for i in range(2):
            t=ic[j][i];k='c-ince' if t in('?','') else 'c-dolu' if t[0].isupper() else 'c-dolu2'
            o.append(R(x0+i*b_,y0+24+j*h_,b_,h_,k,0));o.append(T(x0+(i+.5)*b_,y0+24+(j+.5)*h_+6,t,17))
    return ''.join(o),y0+24+2*h_+6
def pun(ust,sol,ic,ad=('anneden','babadan'),yan=None):
    s,h=pun_(ust,sol,ic,ad=ad);return S(h,s,*([coklu(212,64,yan,13,a='start',ara=19)] if yan else []))
def kisi(x,y,cins,dolu,alt=''):
    k='c-dolu2' if dolu else 'c-cizgi'
    return (R(x-14,y-14,28,28,k,1) if cins=='E' else C(x,y,15,k))+(T(x,y+5,'H',14) if dolu else '')+(coklu(x,y+31,alt,12) if alt else '')
def aile_(ann,bab,coc,x0=0,w=320,y=22):
    m=x0+w/2;d=min(44,w/4);n=len(coc);g=w/n;X=[x0+g*(i+.5) for i in range(n)];yc=y+82
    o=[L(m-d,y,m+d,y),L(m,y,m,y+50)]
    if n>1:o.append(L(X[0],y+50,X[-1],y+50))
    o+=[L(x,y+50,x,yc-15) for x in X]
    o+=[kisi(m-d-14,y,'K',*ann),kisi(m+d+14,y,'E',*bab)]+[kisi(x,yc,*c) for x,c in zip(X,coc)]
    return ''.join(o),yc+38
def aile(*x,**k):
    s,h=aile_(*x,**k);return S(h+20,s,T(160,h+12,'daire: kadın  kare: erkek  H: hasta',12))
def cift(harf):
    # genler kromozom çiftinde
    o=[]
    for i,(p,ad) in enumerate(harf):
        x=60+i*(200/max(1,len(harf)-1)) if len(harf)>1 else 160
        for j in range(2):o+=[R(x-22+j*26,8,18,72,'c-cizgi',9),R(x-22+j*26,32,18,22,'c-dolu' if p[j].isupper() else 'c-dolu2',0),T(x-13+j*26,48,p[j],14)]
        o.append(T(x,98,ad,13))
    return S(106,*o)
E1,E2,E3,E4,E5='Özellikler nasıl geçer?','Çaprazlama','Kız mı, erkek mi?','Akraba evliliği','Sınavdaki gibi'
UU=[['Uu','Uu'],['Uu','Uu']];U2=[['UU','Uu'],['Uu','uu']];U3=[['Uu','uu'],['Uu','uu']]
parca=[
P(E1,'Kime benziyorsun?',[
 a('Bir ailenin fotoğrafına bak. Çocuğun saçı annesine, gözü babasına benzeyebilir. Bu benzerlik nereden geliyor?'),
 a('Canlının kendine ait özelliklerine **karakter** denir. Burada karakter, huy demek değil. Saç şekli, göz rengi, kan grubu birer karakterdir.'),
 a('Bu özelliklerin anne babadan yavrulara geçmesine **kalıtım** denir.',akis(['anne ve baba','genler yavruya geçer','yavruda özellik ortaya çıkar'],210)),
 a('Özelliği taşıyan şey genlerdir. Gen, DNA’nın bir özellikle ilgili bilgi taşıyan parçasıydı.'),
 b('Her benzerlik kalıtım değildir. Ayıralım.','göz rengi: genle geçer','kan grubu: genle geçer','saçını boyatmak: genle geçmez')],
 q('Hangisi kalıtımla geçen bir özelliktir?',['kan grubu','öğrenilen yabancı dil','kazada oluşan yara izi'],0,['Dil sonradan öğrenilir. Anne babanın bildiği dil genle gelmez.','Yara izi sonradan oluşur, genlerde yazılı değildir.'],'Evet: kan grubunu genler belirler.'),
 [a('Kendine şunu sor: “Bu özellik doğarken genlerimde yazılı mıydı, sonradan mı oldu?” Yazılıysa kalıtımla gelmiştir.')],
 q('Hangisi kalıtımla yavruya geçmez?',['göz rengi','boyatılmış saçın rengi','saçın doğal rengi'],1,['Göz rengi genlerde yazılıdır.','Doğal saç rengi genlerde yazılıdır. Sonradan olanı ara.'],'Evet: boya genleri değiştirmez.')),
P(E1,'Her özellik için iki gen',[
 a('Yavru oluşurken annenin üreme hücresi ile babanın üreme hücresi birleşir. **Üreme hücresi**, yavruyu oluşturan özel hücredir.'),
 a('Anneden gelen hücre o özellik için **bir gen** getirir. Babadan gelen de **bir gen** getirir.'),
 a('Böylece yavruda her özellik için genellikle **iki gen** olur. Biri anneden, biri babadan.',S(118,R(20,8,100,40,'c-dolu'),T(70,33,'anneden 1 gen',13),R(200,8,100,40,'c-dolu3'),T(250,33,'babadan 1 gen',13),ok(84,50,136,74),ok(236,50,184,74),R(100,76,120,36,'c-dolu2'),T(160,99,'yavruda 2 gen',14))),
 b('Bir ayakkabı çifti gibi düşün.','bir teki anneden','bir teki babadan','çift tamam: iki gen')],
 q('Bir yavrunun boy özelliği için taşıdığı iki gen nereden gelir?',['ikisi de anneden','biri anneden, biri babadan','ikisi de babadan'],1,['Babanın üreme hücresi de bir gen getirir.','Annenin üreme hücresi de bir gen getirir.'],'Evet: her ebeveyn bir gen verir.'),
 [a('İki kişi birlikte resim yapıyor. Biri kâğıdın sol yarısını, öteki sağ yarısını dolduruyor. Resimde ikisinin de payı var.')],
 q('Annenin üreme hücresi, bir özellik için kaç gen taşır?',['1','2','4'],0,['İki gen yavruda bulunur. Birini baba getirir.','Dört olsaydı yavruda ikiden çok gen birikirdi.'],'Evet: bir tane, öteki babadan gelir.')),
P(E1,'Baskın ve çekinik',[
 a('Bezelye bitkisinin tohumu sarı da olabilir, yeşil de. Bir yavruya anneden sarı, babadan yeşil geni gelsin. Tohum ne renk olur?'),
 a('Tohum **sarı** olur. Karışıp ara renk çıkmaz. Sarı geni kendini gösterir, yeşil geni gizli kalır.'),
 a('Yanında öteki gen varken de etkisini gösterene **baskın** gen denir. Baskın genin yanında gizli kalana **çekinik** gen denir.',tb([['Bezelyede','Baskın','Çekinik'],['tohum rengi','sarı','yeşil'],['tohum şekli','düzgün','buruşuk'],['çiçek rengi','mor','beyaz'],['bitki boyu','uzun','kısa']],(100,90,90),13)),
 a('Çekinik gen yok olmaz. Hücrede durur, yavruya da geçebilir. Yalnız etkisi görünmez.'),
 b('Çekinik özellik ne zaman görünür?','sarı + yeşil geni → sarı görünür','yeşil + yeşil geni → yeşil görünür','çekinik, ancak iki tane olunca görünür'),
 a('Baskın demek “daha iyi” ya da “daha çok bulunan” demek değildir. Yalnız “yanındakini gizleyen” demektir.')],
 q('Mor çiçek geni baskın, beyaz çekiniktir. Bir mor, bir beyaz geni olan bezelyenin çiçeği ne renktir?',['beyaz','pembe','mor'],2,['Beyaz geni çekiniktir, baskının yanında gizli kalır.','Bezelyede bu renkler karışmaz. Baskın olan görünür.'],'Evet: baskın gen kendini gösterir.'),
 [a('Kalın bir battaniyeyi ince bir çarşafın üstüne ser. Yalnız battaniye görünür. Çarşaf altta durur, yok olmaz.')],
 q('Beyaz çiçekli bir bezelyenin iki geni nasıldır?',['ikisi de beyaz','biri mor, biri beyaz','ikisi de mor'],0,['Bir tane bile mor geni olsaydı çiçek mor olurdu.','İki mor geni varsa çiçek mor olur.'],'Evet: çekinik, iki tane olunca görünür.')),
P(E1,'Genleri harfle yazalım',[
 a('Her seferinde “uzun boy geni” yazmak yorar. Onun yerine **harf** kullanırız.'),
 a('Baskın gen **büyük** harfle yazılır: uzun boy için U. Çekinik gen aynı harfin **küçüğüyle** yazılır: kısa boy için u.'),
 a('İki gen yan yana yazılır. Üç olasılık vardır: UU, Uu, uu.',cift([('UU','UU'),('Uu','Uu'),('uu','uu')])),
 a('Dikkat: kısa boy için “K” yazmayız. Aynı özelliğin iki geni **aynı harfle** gösterilir. Yoksa hangi özellik olduğu karışır.'),
 b('Birlikte: mor çiçek M olsun.','beyaz çiçek geni: m','iki mor: MM','bir mor, bir beyaz: Mm','iki beyaz: mm')],
 q('Düzgün tohum geni D ile gösteriliyor. Çekinik olan buruşuk tohum geni nasıl gösterilir?',['B','d','D'],1,['Buruşuğun ilk harfi alınmış. Aynı özellik için aynı harf kullanılır.','Büyük harf baskın gen içindir.'],'Evet: aynı harfin küçüğü.'),
 [a('Aynı ailenin iki çocuğu gibi: soyadı aynı. Biri büyük, biri küçük. Harf aynı, boyu farklı.')],
 q('Uu yazısı ne anlatır?',['iki kısa boy geni','iki uzun boy geni','bir uzun, bir kısa boy geni'],2,['İki kısa boy geni olsaydı iki küçük harf olurdu.','İki uzun boy geni olsaydı iki büyük harf olurdu.'],'Evet: U uzun, u kısa boy geni.')),
P(E1,'Saf mı, melez mi?',[
 a('İki gen birbirinin aynı olabilir ya da farklı olabilir. Buna göre iki ad var.'),
 a('İki gen **aynıysa** canlı o özellik için **saf döldür**. Öteki adı **homozigot**. UU saf, uu da saftır.'),
 a('İki gen **farklıysa** canlı o özellik için **melez döldür**. Öteki adı **heterozigot**. Uu melezdir.',tb([['Genler','Adı'],['UU','saf (homozigot) baskın'],['Uu','melez (heterozigot)'],['uu','saf (homozigot) çekinik']],(80,190),13)),
 a('Sık yapılan yanlış: “saf” deyince yalnız UU’yu düşünmek. uu da saftır, çünkü iki geni aynıdır.'),
 b('Birlikte sınıflayalım.','MM: iki harf aynı → saf','Mm: harfler farklı → melez','mm: iki harf aynı → saf')],
 q('Hangisi melezdir?',['dd','DD','Dd'],2,['İki harf aynı, ikisi de küçük. Bu saf çekiniktir.','İki harf aynı, ikisi de büyük. Bu saf baskındır.'],'Evet: harfler farklı.'),
 [a('İki çorap düşün. İkisi aynı renkse “saf”. Biri mavi biri sarıysa “melez”. Hangi renk olduğu önemli değil.')],
 q('Kısa boylu bir bezelye için hangisi doğrudur?',['Saftır.','Melezdir.','Genleri farklıdır.'],0,['Melez olsaydı bir U taşırdı ve uzun görünürdü.','Kısa boy çekiniktir, iki küçük harf gerekir.'],'Evet: uu, iki geni aynı.')),
P(E1,'Genotip ve fenotip',[
 a('Bir hediye paketi düşün. Dışarıdan paketi görürsün. İçinde ne olduğunu göremezsin.'),
 a('Canlıda da iki ayrı şey var. İçte duran **genlere** genotip, dıştan görülen **özelliğe** fenotip denir.'),
 a('**Genotip** harflerle yazılır: Uu. **Fenotip** sözle söylenir: uzun boylu.',tb([['Genotip','Fenotip'],['UU','uzun boylu'],['Uu','uzun boylu'],['uu','kısa boylu']],(110,130),14)),
 a('Tabloda dikkat et: UU ile Uu’nun genotipi **farklı**, ama fenotipi **aynı**. İkisi de uzun.'),
 b('Birlikte: M mor, m beyaz. Mm bitkisi için yazalım.','genotip: Mm','M baskın, mor görünür','fenotip: mor çiçekli'),
 a('Fenotipi yalnız genler belirlemez. Beslenme, ışık gibi çevre koşulları da görünüşü etkileyebilir.')],
 q('Hangisi genotiptir?',['buruşuk tohumlu','Dd','düzgün tohumlu'],1,['Bu dışarıdan görülen özelliktir, yani fenotip.','Gözle görüyorsun. Genler harfle yazılır.'],'Evet: genler harfle yazılır.'),
 [a('İpucu sözcüğün başında: **gen**otip, **gen**leri anlatır. Fenotip ise fotoğrafta görüneni anlatır.')],
 q('MM ve Mm bitkileri için hangisi doğrudur?',['Genotipleri aynıdır.','İkisi de beyaz çiçeklidir.','Fenotipleri aynıdır.'],2,['Harflere bak: biri MM, öteki Mm.','İkisinde de baskın mor geni var.'],'Evet: ikisi de mor çiçekli.')),
P(E1,'Görünüşten genleri bilebilir miyiz?',[
 a('Kısa boylu bir bezelye gördün. Genleri kesin: **uu**. Çünkü çekinik özellik ancak iki tane olunca görünür.'),
 a('Uzun boylu bir bezelye gördün. Bu kez kesin değil: **UU ya da Uu** olabilir.',tb([['Gördüğün','Genleri'],['kısa (çekinik)','kesin: uu'],['uzun (baskın)','UU ya da Uu']],(130,130),13)),
 a('Uzun bitkide bir genin U olduğunu biliriz. İkincisini bilmiyoruz. O yüzden **U_** diye yazılır, boşluk sonra doldurulur.'),
 b('Birlikte: buruşuk tohum ve düzgün tohum (D baskın).','buruşuk çekinik → kesin dd','düzgün baskın → D_','boşluğa D ya da d gelebilir')],
 q('Hangi bezelyenin genotipi yalnız görünüşüne bakılarak kesin söylenir?',['mor çiçekli','beyaz çiçekli','uzun boylu'],1,['Mor baskındır. MM de Mm de mor görünür.','Uzun baskındır. UU da Uu da uzun görünür.'],'Evet: beyaz çekinik, kesin mm.'),
 [a('Kapalı iki kutu düşün. Üstünde “kısa” yazanın içinde hep iki u var. “Uzun” yazanın içinde iki ayrı durum olabilir.')],
 q('Sarı tohum baskındır (S). Sarı tohumlu bezelyenin genotipi ne olabilir?',['yalnız SS','SS ya da Ss','yalnız ss'],1,['Melez de sarı görünür.','ss olsaydı tohum yeşil görünürdü.'],'Evet: ikisi de sarı görünür.')),
P(E2,'Yavruya hangi gen gider?',[
 a('Uu genli bir bitkinin iki geni var. Yavrusuna ikisini birden vermez, **birini** verir.'),
 a('Hangisini verir? U ya da u. İkisinin de şansı eşittir.',S(112,R(110,6,100,34,'c-dolu3'),T(160,28,'Uu',17),ok(140,42,92,66),ok(180,42,228,66),R(60,68,64,36,'c-dolu'),T(92,92,'U',17),R(196,68,64,36,'c-dolu2'),T(228,92,'u',17))),
 a('Yazı tura gibi düşün: para atınca yazı da gelebilir, tura da. Yarı yarıya.'),
 a('UU genli bitki ise hep U verir. Başka geni yok. uu genli bitki hep u verir.'),
 b('Toplayalım.','UU → yalnız U','uu → yalnız u','Uu → U ya da u')],
 q('MM genli bitki yavrusuna hangi geni verir?',['yalnız M','yalnız m','M ya da m'],0,['Bu bitkide hiç m yok.','m verebilmesi için m taşıması gerekir.'],'Evet: elinde yalnız M var.'),
 [a('Cebinde iki şeker var, ikisi de çilekli. Birini versen hep çilekli verirsin. Biri çilekli biri limonluysa ikisi de çıkabilir.')],
 q('Dd genli bitki yavrusuna hangi geni verir?',['yalnız D','Dd’nin ikisini birden','D ya da d'],2,['Baskın olması, hep onun verileceği anlamına gelmez.','Her ebeveyn bir gen verir, ikisini birden değil.'],'Evet: ikisinin de şansı eşit.')),
P(E2,'Kare çizelge: ilk çaprazlama',[
 a('İki canlının genlerini eşleştirip yavruları bulmaya **çaprazlama** denir. Çarpı işaretiyle yazılır: UU × uu'),
 a('Bunu dört gözlü bir kareyle yaparız. Üste bir ebeveynin iki genini, yana ötekinin iki genini yazarız.',pun('UU','uu',[['?','?'],['?','?']])),
 a('Her göze, **üstündeki** ve **yanındaki** harfi yaz. İlk göz: üstte U, yanda u → Uu',pun('UU','uu',UU,yan='4 gözün\n4’ü de Uu')),
 b('Sonucu okuyalım.','4 göz, 4’ü de Uu','genotip: hepsi melez','fenotip: hepsi uzun','kısa boylu yavru yok'),
 a('Anne kısa boylu olsa bile hiç kısa yavru çıkmadı. Kısa boy geni yok olmadı, bütün yavrularda **gizli** duruyor.')],
 q('MM × mm çaprazlamasında yavruların çiçek rengi nasıl olur?',['yarısı mor, yarısı beyaz','hepsi beyaz','hepsi mor'],2,['Dört gözün dördüne de Mm geliyor. Beyaz için mm gerekir.','Her yavruda bir M var, o baskındır.'],'Evet: hepsi Mm, mor görünür.'),
 [a('Çarpım tablosu gibi oku. Parmağını yukarıdaki harften aşağı, yandaki harften sağa kaydır. Buluştukları göze ikisini yaz.')],
 q('DD × dd çaprazlamasında yavruların genotipi nedir?',['hepsi Dd','hepsi DD','yarısı DD, yarısı dd'],0,['Bir ebeveyn yalnız d veriyor. Her yavruda bir d olur.','Ebeveynler aynen kopyalanmaz. Her biri bir gen verir.'],'Evet: birinden D, birinden d.')),
P(E2,'Yüzdeyi hatırlayalım',[
 a('Sonuçlar yüzdeyle söylenir. **%100** hepsi demektir. **%50** yarısı, **%25** dörtte biri.'),
 a('Karede dört göz var. Hepsi %100 ise bir göz %25 eder.',S(76,*[R(40+i*60,8,60,34,'c-dolu2' if i==0 else 'c-cizgi',0)+T(70+i*60,30,'%25',14) for i in range(4)],T(160,64,'dört göz birlikte %100',13))),
 b('Göz sayısından yüzdeye geçelim.','1 göz → %25','2 göz → %50','3 göz → %75','4 göz → %100'),
 a('“Bire üç” gibi **oran** da görebilirsin. 3 göz uzun, 1 göz kısa ise uzunun kısaya oranı 3 : 1 olur.')],
 q('Dört gözün üçü mor çiçekli. Mor çiçekli olma olasılığı yüzde kaçtır?',['%3','%30','%75'],2,['Göz sayısı doğrudan yüzde olmaz. Bir göz %25.','Bir göz %10 değil, %25 eder.'],'Evet: 25 + 25 + 25 = 75.'),
 [a('1 lirayı dört çeyrek olarak düşün. Bir çeyrek 25 kuruş. Üç çeyrek 75 kuruş.')],
 q('Dört gözün ikisi yeşil tohumlu. Yeşil tohum olasılığı kaçtır?',['%20','%50','%25'],1,['Bir göz %10 değil. Dört göz %100 ise bir göz kaç?','%25 tek gözdür. Burada iki göz var.'],'Evet: iki göz, yarısı.')),
P(E2,'İki melezi çaprazlarsak',[
 a('Bu kez iki ebeveyn de melez olsun: Uu × Uu. İkisi de uzun boylu görünüyor.'),
 a('Kareyi doldur. Bir göz UU, iki göz Uu, bir göz uu.',pun('Uu','Uu',U2,yan='UU: 1 göz\nUu: 2 göz\nuu: 1 göz')),
 b('Genotip yüzdeleri:','UU: %25','Uu: %50','uu: %25'),
 b('Fenotip yüzdeleri. UU ile Uu ikisi de uzun, onları topla.','uzun: 25 + 50 = %75','kısa: %25'),
 a('Şaşırtıcı değil mi? İki uzun bitkiden kısa yavru çıkabiliyor. Gizli duran iki u bir araya geldi.')],
 q('Mm × Mm çaprazlamasında beyaz çiçekli yavru olasılığı kaçtır?',['%25','%50','%0'],0,['%50, melez olma olasılığıdır. Melezler mor görünür.','İki ebeveyn de m verebilir. İkisi buluşunca mm olur.'],'Evet: dört gözden biri mm.'),
 [a('İki para at. İkisi birden tura: dört durumdan biri. İki u’nun buluşması da böyledir: dört gözden bir göz.',pun('Mm','Mm',[['MM','Mm'],['Mm','mm']]))],
 q('Dd × Dd çaprazlamasında melez yavru olasılığı kaçtır?',['%25','%75','%50'],2,['Dd iki gözde çıkıyor. İkisini de say.','%75, düzgün görünenlerin tamamı. DD saftır, onu çıkar.'],'Evet: iki göz Dd.')),
P(E2,'Melez ile saf çekinik',[
 a('Son temel durum: Uu × uu. Biri melez uzun, öteki kısa.'),
 a('Melezin genlerini üste, kısanınkini yana yazalım.',pun('Uu','uu',U3,yan='Uu: 2 göz\nuu: 2 göz')),
 b('Oku:','Uu: %50, uzun','uu: %50, kısa','yarı yarıya'),
 a('Üç temel sonucu yan yana koyalım. Ezberlemek zorunda değilsin, kareyi çizersen hep çıkar.',tb([['Çaprazlama','Baskın\ngörünen','Çekinik\ngörünen'],['UU × uu','%100','%0'],['Uu × Uu','%75','%25'],['Uu × uu','%50','%50'],['uu × uu','%0','%100']],(110,90,90),13)),
 a('Bir ebeveyn UU ise öteki ne olursa olsun, çekinik görünen yavru çıkmaz. Çünkü her yavru ondan bir U alır.')],
 q('Mm × mm çaprazlamasında mor çiçekli yavru olasılığı kaçtır?',['%75','%50','%100'],1,['%75 iki melezde çıkar. Burada bir taraf mm.','Melez ebeveyn yavrusuna m de verebilir.'],'Evet: iki göz Mm, iki göz mm.'),
 [a('Kısa ebeveyn hep u verir. O hâlde sonucu melez belirler: U verirse uzun, u verirse kısa. Yazı tura gibi.')],
 q('Hangi çaprazlamada kısa boylu yavru çıkmaz?',['Uu × uu','UU × Uu','Uu × Uu'],1,['Melez u verebilir, öteki zaten u veriyor.','İki melezden iki u buluşabilir.'],'Evet: her yavru UU’dan bir U alır.')),
P(E2,'%25, “dört yavrudan biri kesin” demek değildir',[
 a('Uu × Uu için kısa yavru olasılığı %25 dedik. Dört yavru olursa biri kesin kısa mı olur? **Hayır.**'),
 a('Para at: yazı olasılığı %50. Ama iki atışta iki kez tura gelebilir. Çaprazlama da olasılık söyler, söz vermez.'),
 a('Yavru sayısı **çoğaldıkça** sonuç beklenene yaklaşır.',tb([['Yavru sayısı','Beklenen kısa','Çıkabilecek örnek'],['4','1','0, 1, 2…'],['400','100','97, 104…']],(90,95,120),12)),
 b('Birlikte: Uu × Uu, 800 yavru. Yaklaşık kaçı kısa?','kısa olasılığı %25, yani dörtte bir','800 ÷ 4 = 200','yaklaşık 200 kısa'),
 a('Her yavru için olasılık **baştan** hesaplanır. Önceki yavrunun kısa olması, sonrakini değiştirmez.')],
 q('Mm × mm çaprazlamasından 600 yavru elde ediliyor. Yaklaşık kaçı beyaz çiçekli olur?',['150','600','300'],2,['150, dörtte bir demektir. Burada beyaz olasılığı yarı.','Melez ebeveyn M de verebilir, mor yavrular da çıkar.'],'Evet: 600’ün yarısı.'),
 [a('Zarı altı kez atınca her sayı birer kez gelmek zorunda değil. Altı bin kez atınca her biri yaklaşık bin kez gelir.')],
 q('Dd × Dd bezelyelerinden 4 tohum alındı. Kaçı buruşuk olur?',['kesin 1','kesin değil, 0 da olabilir','kesin 4'],1,['%25 bir olasılıktır, söz değildir.','Buruşuk olasılığı yalnız %25.'],'Evet: az sayıda yavruda sonuç oynar.')),
P(E2,'Yavruya bakıp ebeveyni bulmak',[
 a('Sınavda bazen tersinden sorulur: Yavrular belli, ebeveynin genleri ne?'),
 a('İpucu hep **çekinik** görünen yavrudadır. Kısa yavru uu’dur. Bir u’yu anneden, bir u’yu babadan almıştır.'),
 a('Demek ki kısa yavrusu olan **her ebeveynde en az bir u** vardır.',S(112,R(30,6,110,32,'c-dolu'),T(85,27,'uzun: U _',14),R(180,6,110,32,'c-dolu'),T(235,27,'uzun: U _',14),ok(100,40,146,70),ok(220,40,174,70),R(110,72,100,34,'c-dolu2'),T(160,94,'kısa: uu',15))),
 b('Birlikte: iki uzun bitkinin kısa yavrusu olmuş.','yavru uu','anne bir u vermiş: U_ → Uu','baba bir u vermiş: U_ → Uu','ikisi de melez')],
 q('Mor çiçekli bir bitki ile beyaz çiçekli bir bitkinin beyaz yavrusu oldu. Mor ebeveynin genotipi nedir?',['MM','Mm','mm'],1,['MM olsaydı her yavruya M verirdi, beyaz çıkmazdı.','mm olsaydı kendisi beyaz görünürdü.'],'Evet: mor görünüyor, ama m de vermiş.'),
 [b('Boşluk doldur gibi yap.','mor ebeveyn: M_','beyaz yavru: mm','yavrudaki m’lerden biri bu ebeveynden','boşluğa m yaz: Mm')],
 q('İki düzgün tohumlu bezelyeden buruşuk tohumlu yavru çıktı (D baskın). Ebeveynler nedir?',['Dd × Dd','DD × Dd','DD × DD'],0,['DD olan ebeveyn d veremez. Buruşuk yavru iki d ister.','İkisinde de d yok. Buruşuk yavru çıkamaz.'],'Evet: ikisi de d vermiş.')),
P(E3,'X ve Y kromozomları',[
 a('İnsanın vücut hücresinde 46 kromozom var. Bunları ikişer eşlersen **23 çift** eder.'),
 a('Bu çiftlerden 22’si vücut özellikleriyle ilgilidir. Kalan bir çift cinsiyeti belirler: **cinsiyet kromozomları**. Adları X ve Y.'),
 a('Kadında iki X vardır: **XX**. Erkekte bir X, bir Y vardır: **XY**.',S(110,*[R(x,10,18,64,'c-dolu',9)+T(x+9,48,h,14) for x,h in((60,'X'),(84,'X'),(218,'X'))],R(242,34,18,40,'c-dolu2',9),T(251,59,'Y',14),T(81,96,'kadın: XX',14),T(239,96,'erkek: XY',14))),
 b('Kromozomları yazışımız:','kadın: 44 + XX','erkek: 44 + XY','ikisinde de toplam 46')],
 q('Erkeklerin cinsiyet kromozomları hangisidir?',['XX','YY','XY'],2,['Bu kadınlara aittir.','Erkekte bir tane X de bulunur.'],'Evet: bir X, bir Y.'),
 [a('Y harfini erkek için aklında tut: Y yalnız erkekte bulunur. Kadında hiç Y yoktur.')],
 q('Kadının vücut hücresinde kaç tane Y kromozomu vardır?',['0','1','2'],0,['Bir Y erkekte bulunur.','Kadının iki tane olan kromozomu X’tir.'],'Evet: kadın XX’tir.')),
P(E3,'Cinsiyeti ne belirler?',[
 a('Anne XX. Çocuğuna hep X verir, başka seçeneği yok.'),
 a('Baba XY. Çocuğuna X de verebilir, Y de. Yani sonucu **babadan gelen kromozom** belirler.',pun('XX','XY',[['XX','XX'],['XY','XY']],yan='XX: kız\nXY: erkek')),
 b('Kareyi oku.','2 göz XX → kız %50','2 göz XY → erkek %50'),
 a('Baba bunu **seçemez**. Hangi kromozomun gideceği şansa bağlıdır. Kimse suçlanamaz, kimse övülemez.'),
 a('Her doğumda olasılık baştan başlar. Üç kızı olan ailenin dördüncü çocuğunda da kız %50, erkek %50.')],
 q('Bir kız çocuk babasından hangi cinsiyet kromozomunu almıştır?',['Y','X','hiçbirini'],1,['Y gelseydi çocuk erkek olurdu.','Her çocuk iki ebeveynden de birer cinsiyet kromozomu alır.'],'Evet: anneden X, babadan X.'),
 [a('Annenin torbasında iki X kartı var. Babanın torbasında bir X, bir Y. İki torbadan birer kart çek. Sonucu değiştiren baba torbasıdır.')],
 q('İki oğlu olan ailenin üçüncü çocuğunun kız olma olasılığı kaçtır?',['%25','%75','%50'],2,['Önceki doğumlar sonucu etkilemez. Kareyi yeniden çiz.','“Sıra kıza geldi” diye bir şey yok.'],'Evet: her doğumda %50.')),
P(E4,'Hasta değil ama taşıyıcı',[
 a('Bazı hastalıklar genlerle geçer. Bunlara **kalıtsal hastalık** denir. Orak hücreli anemi bunlardan biridir.'),
 a('Biz **çekinik** genle taşınanlara bakacağız. Sağlam gen A, hastalık geni a olsun.',tb([['Genotip','Durum'],['AA','sağlam'],['Aa','sağlam görünür, taşıyıcı'],['aa','hasta']],(90,180),13)),
 a('Aa olan kişi sağlam görünür, ama a genini taşır ve çocuğuna verebilir. Ona **taşıyıcı** denir. Çoğu bunu bilmez.'),
 b('İki taşıyıcının çocuğu: Aa × Aa','AA: %25 sağlam','Aa: %50 taşıyıcı','aa: %25 hasta'),
 a('Kalıtsal hastalık **bulaşmaz**. Aynı sınıfta oturmakla, el sıkışmakla geçmez. Yalnız genle geçer.')],
 q('Taşıyıcı kişi için hangisi doğrudur?',['Hastalık belirtisi gösterir.','Sağlam görünür, hastalık genini taşır.','Hastalık genini hiç taşımaz.'],1,['Çekinik gen tek başınayken gizli kalır.','Adı üstünde: geni taşıyor.'],'Evet: genotipi Aa.'),
 [a('Kısa boy genini hatırla. Uu bitki uzun görünüyordu ama u taşıyordu. Taşıyıcı da aynı: a taşır, belli olmaz.')],
 q('Çekinik bir hastalıkta hasta çocuğun genotipi nedir?',['aa','Aa','AA'],0,['Tek a ile hastalık görünmez, bu kişi taşıyıcıdır.','Hiç hastalık geni yok, bu kişi sağlamdır.'],'Evet: iki çekinik gen bir arada.')),
P(E4,'Akraba evliliği neden riskli?',[
 a('Kan bağı olan kişilerin, örneğin kuzenlerin evlenmesine **akraba evliliği** denir.'),
 a('Kuzenlerin dedesi ve ninesi ortaktır. Dedede bir hastalık geni varsa, ikisine de **aynı gen** ulaşmış olabilir.',S(178,R(110,6,100,30,'c-dolu2'),T(160,26,'dede: Aa',14),ok(140,38,92,58),ok(180,38,228,58),R(40,60,104,30,'c-cizgi'),T(92,80,'çocuğu: Aa',14),R(176,60,104,30,'c-cizgi'),T(228,80,'çocuğu: Aa',14),ok(92,92,92,112),ok(228,92,228,112),R(40,114,104,30,'c-cizgi'),T(92,134,'kuzen: Aa',14),R(176,114,104,30,'c-cizgi'),T(228,134,'kuzen: Aa',14),T(160,168,'aynı gen iki koldan da gelebilir',13))),
 a('İki taşıyıcının buluşma şansı artar. Böylece **çekinik** hastalıkların çocukta görülme olasılığı **artar**.'),
 a('Dikkat: “Kesin hasta olur” demek yanlıştır. Akraba olmayanlarda da hasta çocuk doğabilir. Akrabalıkta **olasılık** yükselir.'),
 b('Cümleleri tart.','“kesin hasta doğar”: yanlış','“olasılık artar”: doğru','“hastalık bulaşır”: yanlış')],
 q('Akraba evliliği hangi durumun olasılığını artırır?',['grip gibi hastalıkların bulaşmasının','çekinik hastalık genlerinin çocukta buluşmasının','çocuğun kız olmasının'],1,['Grip mikropla bulaşır, genle ilgisi yok.','Cinsiyet olasılığı akrabalıkla değişmez, %50’dir.'],'Evet: aynı gen iki koldan gelebilir.'),
 [a('Aynı fırından alınan iki ekmekte aynı un vardır. Aynı dededen gelen iki kuzende de aynı genlerin bulunma şansı yüksektir.')],
 q('Akraba evliliği için hangisi doğrudur?',['Çocuk kesinlikle hasta doğar.','Hiçbir etkisi yoktur.','Kalıtsal hastalık olasılığı artar.'],2,['Olasılık artar, ama kesinlik yoktur.','Ortak gen taşıma şansı yüksektir, bunun etkisi vardır.'],'Evet: olasılık artar, kesin değildir.')),
P(E4,'Soyağacı okuyalım',[
 a('Bir ailede özelliğin kimde görüldüğünü gösteren çizime **soyağacı** denir. Daire kadın, kare erkektir.'),
 a('Yatay çizgi anne ile babayı birleştirir. Aşağı inen çizgiler çocuklara gider. H yazan kişi hastadır.',aile((0,'sağlam'),(0,'sağlam'),[('K',0,'sağlam'),('E',1,'hasta'),('E',0,'sağlam')])),
 b('Hastalık çekinik olsun. Hasta çocuktan başla.','hasta çocuk: aa','bir a anneden, bir a babadan','anne sağlam ama a taşıyor: Aa','baba da öyle: Aa'),
 a('Sağlam çocuklara gelince: AA da olabilirler, Aa da. **Kesin söyleyemeyiz.**'),
 a('Bir ipucu daha: İki sağlam ebeveynin hasta çocuğu varsa hastalık **çekiniktir**. Gizli kalabilmiş demektir.')],
 q('Şekildeki ailede kesin taşıyıcı olanlar kimlerdir?',['anne ve baba','bütün çocuklar','yalnız baba'],0,['Sağlam çocuklar AA da olabilir. Hasta çocuk ise aa.','Hasta çocuk bir a’yı da annesinden aldı.'],'Evet: ikisi de a vermiş.'),
 [a('Yapboz gibi doldur. Önce kesin olanı yaz: hasta, aa. Sonra yukarı çık, her ebeveyne bir a ver. En son belirsizleri bırak.')],
 q('Annesi hasta (aa), kendisi sağlam olan çocuğun genotipi nedir?',['AA','aa','Aa'],2,['Annesi yalnız a verebilir. Çocukta bir a var.','aa olsaydı hasta olurdu.'],'Evet: anneden a, babadan A.')),
P(E5,'Seradaki iki kuşak',[
 a('Sınavdaki gibi uzun bir soru çözelim. Soru: Bir seracı **saf** mor ile beyaz çiçekli bezelyeyi çaprazlıyor. Yavrularını **kendi aralarında** çaprazlıyor. 1200 tohum alıyor.'),
 b('İlk kuşak: saf mor MM, beyaz mm','MM × mm','hepsi Mm, hepsi mor'),
 b('İkinci kuşak: yavrular kendi aralarında','Mm × Mm','mor %75, beyaz %25'),
 b('Yaklaşık kaçı beyaz çiçek açar?','%25, dörtte bir','1200 ÷ 4 = 300','yaklaşık 300 bitki'),
 a('Beyaz renk ilk kuşakta kayboldu, ikincide geri geldi. Demek ki gen yok olmamış, gizlenmiş.',akis(['mor (MM) × beyaz (mm)','hepsi mor (Mm)','3 mor : 1 beyaz'],220))],
 q('Aynı soruda 1200 bitkinin yaklaşık kaçı melez mordur?',['900','600','300'],1,['900 bütün morlardır. Saf morları ayır.','300 saf morların sayısıdır. Melez iki göz.'],'Evet: Mm iki göz, yarısı: 600.'),
 [b('Kareden oku, sonra say.','MM 1 göz: 300','Mm 2 göz: 600','mm 1 göz: 300')],
 q('Saf uzun ile kısa bezelyenin yavruları kendi aralarında çaprazlanıyor. Uzun yavru yüzdesi kaçtır?',['%100','%50','%75'],2,['%100 ilk kuşaktı. Sonra Uu × Uu yapılıyor.','%50 melezlerin oranı. Saf uzunları da ekle.'],'Evet: UU ve Uu birlikte üç göz.')),
P(E5,'Deney sorusu: tek fark kalsın',[
 a('Bazen soru bir deney anlatır: “Boyu genotip mi etkiliyor?” Bunu sınamak için genotipi farklı iki tohum ekilir.'),
 a('Bilerek **farklı** yaptığın şeye **bağımsız değişken**, sonunda **ölçtüğün** şeye **bağımlı değişken** denir. **Aynı** tuttukların ise **kontrol edilen değişkenlerdir**.',tb([['','1. saksı','2. saksı'],['genotip','UU','uu'],['toprak','aynı','aynı'],['su','aynı','aynı'],['ışık','aynı','aynı']],(90,95,95),13)),
 b('Değişkenleri yazalım.','farklı olan: genotip → bağımsız','ölçülen: boy → bağımlı','aynı olan: toprak, su, ışık → kontrol edilen'),
 a('Saksılardan biri gölgede kalsaydı iki fark olurdu: genotip ve ışık. Boy farkının **hangisinden** geldiği anlaşılmazdı.')],
 q('Genotipin boya etkisi sınanıyor. İki saksıda hangisi farklı olmalıdır?',['verilen su','genotip','toprak'],1,['Su da farklı olursa boy farkının nedeni karışır.','Toprak da farklı olursa boy farkının nedeni karışır.'],'Evet: yalnız sınanan şey farklı olur.'),
 [a('İki koşucudan hangisinin hızlı olduğunu merak ediyorsun. İkisi de aynı pistte, aynı mesafeyi koşmalı. Yoksa karşılaştırma adil olmaz.')],
 q('Aynı deneyde bir saksıya az, ötekine çok su verilmiş. Ne yapılmalı?',['Suları eşitlenmeli.','Genotipleri aynı yapılmalı.','Boy ölçülmemeli.'],0,['Genotip sınanan şey, o farklı kalmalı.','Boy, sonunda baktığımız şey. Ölçmeden sonuç çıkmaz.'],'Evet: su kontrol edilen değişkendir.')),
P(E5,'Soruya nereden başlarım?',[
 a('Kalıtım sorusunda sıra hep aynı.',akis(['1. Hangi gen baskın? Harf ver.','2. Çekinik görünenleri yaz: aa','3. Boşlukları doldur','4. Kareyi çiz, soruyu cevapla'],250)),
 a('Sonra sorunun neyi istediğine bak: **genotip** mi (harfler), **fenotip** mi (görünüş)? En çok burada karışır.'),
 b('Birlikte: Siyah tavşan (B) ile kahverengi tavşanın kahverengi yavrusu var. Bir sonraki yavrunun siyah olma olasılığı?','kahverengi ebeveyn bb, yavru bb','siyah ebeveyn B_, b vermiş: Bb','Bb × bb → yarı yarıya','siyah: %50'),
 a('Son bir uyarı: “kesin”, “olabilir”, “yaklaşık” sözlerinin altını çiz. Olasılık sorusunda “kesin” çoğunlukla tuzaktır.')],
 q('Siyah tavşan (B baskın) ile kahverengi tavşanın çok sayıda yavrusunun hepsi siyah. Siyah ebeveyn büyük olasılıkla nedir?',['Bb','BB','bb'],1,['Bb olsaydı yavruların yaklaşık yarısı kahverengi olurdu.','bb olsaydı kendisi kahverengi görünürdü.'],'Evet: her yavruya B vermiş.'),
 [b('İki durumu dene.','BB × bb → hepsi siyah','Bb × bb → yarısı kahverengi','hangisi soruya uyuyor?')],
 q('Bb × Bb tavşanlarının yavrusunun kahverengi (çekinik) olma olasılığı kaçtır?',['%25','%50','%75'],0,['%50, melez olma olasılığı. Melezler siyahtır.','%75, siyah olma olasılığı.'],'Evet: dört gözden biri bb.')),
]

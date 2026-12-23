from ortak import *
A1,A2,A3,A4='Madde nasıl değişir?','Tepkimenin içinde ne olur?','Kütleye ne olur?','Sınavdaki gibi'
RENK={'H':'c-cizgi','O':'c-dolu','N':'c-dolu3','C':'c-dolu2','S':'c-dolu3'}
YAPI={'H2':[('H',-10,0),('H',10,0)],'O2':[('O',-13,0),('O',13,0)],'N2':[('N',-13,0),('N',13,0)],'H2O':[('H',-18,8),('O',0,-4),('H',18,8)],
 'NH3':[('H',-20,6),('N',0,-5),('H',20,6),('H',0,17)],'CO2':[('O',-25,0),('C',0,0),('O',25,0)],'CH4':[('H',0,-21),('H',-21,0),('C',0,0),('H',21,0),('H',0,21)],'?':[]}
def mol(x,y,ad):
    if ad=='?':return R(x-24,y-20,48,40,'c-ince')+T(x,y+8,'?',22)
    s=''
    for e,dx,dy in YAPI[ad]:
        r=10 if e=='H' else 13;s+=f"<circle class='{RENK[e]}' cx='{x+dx:g}' cy='{y+dy:g}' r='{r}'/>"+T(x+dx,y+dy+4.5,e,12)
    return s
def tep(sol,sag,alt=None,bas=('girenler','ürünler')):
    def sira(m):
        o=[];y=[]
        for k in m:
            if k=='CO2':o.append([k])
            else:
                y.append(k)
                if len(y)==2:o.append(y);y=[]
        return o+([y] if y else [])
    n=max(len(sira(sol)),len(sira(sag)));h=n*54+6;o=[T(74,16,bas[0],13),T(246,16,bas[1],13),R(4,24,140,h,'c-ince'),R(176,24,140,h,'c-ince'),L(150,24+h/2,170,24+h/2,'c-vurgu'),f"<path class='c-vurgu' d='M164 {24+h/2-6:g} L170 {24+h/2:g} L164 {24+h/2+6:g}'/>"]
    for x0,m in((4,sol),(176,sag)):
        for i,sr in enumerate(sira(m)):
            for j,k in enumerate(sr):o.append(mol(x0+(70 if len(sr)==1 else 35+j*70),24+30+i*54,k))
    H=24+h+6
    if alt:o.append(T(160,H+14,alt,13));H+=22
    return S(H,*o)
def terazi(*k,alt=None):
    """k: (başlık, kapalı mı, gaz çıkıyor mu, değer)"""
    o=[];n=len(k);g=320/n
    for i,(bas,kap,gaz,deg,*kati) in enumerate(k):
        c=i*g+g/2;o+=[T(c,16,bas,13),R(c-26,78,52,32,'c-dolu',3),L(c-26,52,c-26,108),L(c+26,52,c+26,108)]
        if kap:o.append(R(c-31,44,62,9,'c-dolu3',2))
        if kati:o.append(R(c-26,99,52,11,'c-dolu2',2))
        if gaz:o+= [f"<circle class='c-ince' cx='{c+a_}' cy='{b_}' r='4'/>" for a_,b_ in(((-8,66),(8,62),(0,72)) if kap else ((-10,62),(6,50),(-4,36),(12,30)))]
        o+=[R(c-44,111,88,28,'c-cizgi',3),T(c,130,deg,14)]
    if alt:o.append(T(160,158,alt,13))
    return S(166 if alt else 144,*o)
def grafik(ser,ymax,adim,yad='Kütle (g)'):
    o=[T(6,14,yad,12,a='start')];Y=lambda v:170-v*140/ymax
    for v in range(0,ymax+1,adim):o+=[L(44,Y(v),262,Y(v),'c-ince'),T(38,Y(v)+4,str(v),12,a='end')]
    o+=[L(44,24,44,170),L(44,170,270,170),T(262,187,'Zaman',12)]
    for ad,v0,v1 in ser:
        o+=[f"<polyline class='c-vurgu' points='44,{Y(v0):g} 180,{Y(v1):g} 258,{Y(v1):g}'/>",T(266,Y(v1)+(4 if v1 else -4),ad,13,a='start')]
    return S(194,*o)
def kutucuk(*s):
    o=[];y=6
    for a_,c in s:o+=[R(20,y,280,34,c),T(160,y+22,a_,14)];y+=42
    return S(y,*o)
parca=[
P(A1,'Kâğıdı yırtmak: fiziksel değişim',[
 a('Bir kâğıdı ikiye yırt. Küçüldü ama elindekiler hâlâ **kâğıt**. Yazı yazabilirsin.'),
 a('Maddenin biçimi, boyu ya da görünüşü değişti; **ne olduğu** değişmedi. Buna **fiziksel değişim** denir.',kutucuk(('kâğıt → iki parça kâğıt','c-dolu'),('cam → cam kırıkları','c-dolu'),('elma → elma dilimleri','c-dolu'))),
 a('Kırılma, kesilme, yırtılma, ezilme, öğütülme fiziksel değişimdir.'),
 b('Birlikte: buğdayı öğütüp un yaptık.','önce: buğday taneleri','sonra: küçücük buğday parçaları','başka bir madde olmadı','fiziksel değişim')],
 q('Hangisi fiziksel değişimdir?',['Kâğıdın yanması','Odunun kesilmesi','Demirin paslanması'],1,['Yanan kâğıttan kül ve gaz oluşur; artık kâğıt yoktur.','Pas, demirden başka bir maddedir.'],'Evet: kesilen odun hâlâ odundur.'),
 [a('Kendine şunu sor: “Elimdeki şeyin adı değişti mi?” Cam kırığı hâlâ cam. Adı aynıysa çoğunlukla fizikseldir.',kutucuk(('bardak camı → kırık cam: ikisi de cam','c-dolu')))],
 q('Bardağın yere düşüp kırılması nasıl bir değişimdir?',['Fiziksel','Kimyasal','Hiç değişim yok'],0,['Kırıklar yine camdır, yeni madde oluşmadı.','Bardağın biçimi değişti, yani bir değişim var.'],'Evet: cam, cam olarak kaldı.')),
P(A1,'Erimek ve çözünmek de fizikseldir',[
 a('Buz eriyince su olur. Buz da su da **aynı maddedir**; yalnız biri katı, biri sıvı.'),
 a('Katı, sıvı ve gaz, maddenin **hâlleridir**. Hâl değişimi fiziksel değişimdir: erime, donma, buharlaşma, yoğuşma…',kutucuk(('buz → su → su buharı','c-dolu'),('hepsi aynı madde: su','c-cizgi'))),
 a('Şekeri suya at, karıştır. Göremezsin ama tadı duruyor. Şeker küçük taneciklere ayrılıp suya **dağıldı**.'),
 a('Bu olaya **çözünme** denir. Şeker hâlâ şekerdir, demek ki şekerin suda çözünmesi fizikseldir.'),
 b('Birlikte: tuzlu suyu güneşte bırakalım.','su buharlaşır','kapta tuz kalır','tuz hiç yok olmamış','çözünmesi fizikseldi')],
 q('Tereyağının tavada erimesi nasıl bir değişimdir?',['Kimyasal, çünkü ısı verildi','Kimyasal, çünkü görünüşü değişti','Fiziksel, çünkü yalnız hâli değişti'],2,['Isı vermek tek başına kanıt değildir. Buz da ısıyla erir.','Görünüş değişse de madde aynı kalabilir.'],'Evet: katıydı, sıvı oldu. Yine yağ.'),
 [a('Su üç kıyafet giyen biri gibidir: buz, su, buhar. Kıyafet değişir, kişi aynıdır.',kutucuk(('buz','c-dolu'),('su','c-dolu'),('su buharı','c-dolu')))],
 q('Çaya atılan şekerin görünmez olması nedir?',['Şekerin yok olması','Çözünme, fiziksel değişim','Yanma, kimyasal değişim'],1,['Yok olsaydı çay tatlı olmazdı.','Yanma için alev ve oksijen gerekir, burada yok.'],'Evet: şeker çayın içine dağıldı.')),
P(A1,'Kâğıdı yakmak: kimyasal değişim',[
 a('Bu kez kâğıdın yandığını düşün. Geriye kül kalır, duman çıkar. Külün üstüne yazı yazamazsın.'),
 a('Ortada artık kâğıt yok; **yeni maddeler** var. Maddenin kimliği değiştiyse buna **kimyasal değişim** denir.',kutucuk(('kâğıt → kül + gazlar','c-dolu2'),('demir → pas','c-dolu2'),('süt → yoğurt','c-dolu2'))),
 a('Yanma, paslanma, çürüme, ekşime, mayalanma, pişme kimyasal değişimdir.'),
 b('Birlikte: kesilen elma karardı.','kesmek: hâlâ elma, fiziksel','kararmak: yüzeyde yeni maddeler oluştu','kararmak kimyasal')],
 q('Hangisi kimyasal değişimdir?',['Sütün ekşimesi','Suyun donması','Camın kırılması'],0,['Buz da sudur, yalnız hâli değişti.','Kırık cam hâlâ camdır.'],'Evet: ekşiyen sütte yeni maddeler oluşur.'),
 [a('İki soru yan yana: “Yalnız kılık mı değişti?” fiziksel. “Bambaşka bir şey mi oldu?” kimyasal.',tablo([['yırtılan kâğıt','yanan kâğıt'],['kesilen odun','yanan odun'],['eğilen çivi','paslanan çivi']],['fiziksel','kimyasal'],w=(140,140)))],
 q('Çivinin paslanması neden kimyasaldır?',['Çivi küçüldüğü için','Çivi soğuduğu için','Yeni bir madde oluştuğu için'],2,['Küçülmek tek başına kimyasal olmaz.','Soğumak bir fiziksel değişimdir.'],'Evet: pas, demirden farklı bir maddedir.')),
P(A1,'İpuçları ve yanıltan ipuçları',[
 a('Yeni madde oluştuğunu gözle göremeyebiliriz. Ama bize ipucu veren işaretler vardır.'),
 a('Bunlar **ipucudur**, tek başına kesin kanıt değildir.',kutucuk(('renk değişimi','c-dolu2'),('gaz çıkışı (kabarcık)','c-dolu2'),('ısı ya da ışık yayılması','c-dolu2'),('çökelti: sıvıda katı oluşması','c-dolu2'))),
 a('Örnek: karbonata sirke dökülünce kabarcık çıkar. Çıkan gaz **yeni** oluşmuştur. Kimyasal.'),
 a('Ama kaynayan suda da kabarcık var. O kabarcıklar **su buharıdır**, yeni madde değil. Fiziksel.'),
 b('Işık da yanıltır.','mum alevi ışık verir: yanma, kimyasal','ampul ışık verir: tel yalnız ısınır, fiziksel'),
 a('Son karar hep aynı soruyla verilir: **Yeni bir madde oluştu mu?**')],
 q('Kaynayan sudaki kabarcıklar için hangisi doğrudur?',['Kimyasal değişimin kanıtıdır','Su buharıdır, değişim fizikseldir','Yeni oluşan bir gazdır'],1,['Kabarcık yalnız ipucudur. İçinde ne olduğuna bak.','Buhar yeni madde değil, suyun gaz hâlidir.'],'Evet: su yine sudur.'),
 [a('Duman görünce ateş sanırsın, ama bazen yalnız buhardır. İpucu görünce dur, “Yeni madde var mı?” diye sor.',tablo([['kaynayan su','yok'],['sirke + karbonat','var']],['kabarcık çıkan','yeni madde'],w=(150,110)))],
 q('Suya mürekkep damladı, renk değişti. Bu nasıl bir değişimdir?',['Kimyasal, çünkü renk değişti','Kimyasal, çünkü çökelti var','Fiziksel, mürekkep suda dağıldı'],2,['Renk yalnız ipucu. Mürekkep hâlâ mürekkep.','Dibe çöken yeni bir katı anlatılmadı.'],'Evet: yeni madde yok, yalnız dağılma var.')),
P(A1,'İkisi bir arada: mum',[
 a('Bir mum yanarken iki ayrı olay olur. Onları ayırmak sınavda çok işine yarar.'),
 a('Alevin altındaki katı mum **eriyip** akar, soğuyunca donar. Bu fizikseldir.'),
 a('Fitilin ucunda ise mum buharı **yanar**; ışık, ısı ve yeni gazlar çıkar. Bu kimyasaldır.',S(150,R(130,62,44,80,'c-dolu2',3),L(152,62,152,48),"<path class='c-dolu' d='M152 14 Q168 36 152 50 Q136 36 152 14 Z'/>",L(170,34,204,34,'c-ince'),T(208,38,'yanma: kimyasal',13,a='start'),L(126,70,104,70,'c-ince'),T(100,74,'erime: fiziksel',13,a='end'))),
 a('Fiziksel değişimleri çoğunlukla geri çevirmek mümkündür. Ama bu kesin ölçü değildir: kırılan camı geri birleştiremezsin, yine de fizikseldir.'),
 b('Birlikte: tost yapıyoruz.','ekmeği dilimlemek: fiziksel','peynirin erimesi: fiziksel','ekmeğin yanıp kararması: kimyasal')],
 q('Yanan mumda hangisi kimyasal değişimdir?',['Mumun erimesi','Akan mumun donması','Fitilin ucundaki yanma'],2,['Eriyen mum hâlâ mumdur.','Donan mum da mumdur, hâl değişti.'],'Evet: yanınca yeni gazlar oluşur.'),
 [a('Olayı adımlara böl, her adıma ayrı soru sor. “Mum değişti” deyip geçme.',tablo([['erime','fiziksel'],['yanma','kimyasal'],['donma','fiziksel']],['adım','değişim'],w=(110,130)))],
 q('Kırılan camı eski hâline getiremeyiz. Buna göre kırılma nedir?',['Yine fizikseldir','Kimyasaldır','İkisi birdendir'],0,['Geri dönmemesi kimyasal olduğunu göstermez. Yeni madde var mı, ona bak.','Tek bir olay var ve yeni madde oluşmadı.'],'Evet: kırıklar da camdır.')),
P(A2,'Atom, molekül, bağ',[
 a('Şimdi maddenin içine bakalım. Her şey **atom** denen çok küçük taneciklerden yapılmıştır.'),
 a('Atomlar birbirine tutunup gruplar kurabilir. Böyle bir gruba **molekül** denir. Şekilde bir su molekülü var.',S(76,mol(80,40,'H2O'),T(130,36,'2 hidrojen (H)',13,a='start'),T(130,56,'1 oksijen (O)',13,a='start'))),
 a('Atomları bir arada tutan kuvvete **kimyasal bağ** denir. Şekillerde atomların birbirine değmesi bağı gösterir.'),
 a('Farklı tür atomların belirli oranda bağlanmasıyla oluşan maddeye **bileşik** denir. Su bir bileşiktir.'),
 b('H₂O yazısı ne söyler?','H’nin sağ altında 2: iki hidrojen','O’nun altında sayı yok: bir oksijen','toplam 3 atom')],
 q('CO₂ molekülünde kaç atom vardır?',['3','2','1'],0,['2 yalnız oksijenlerin sayısı. Bir de C var.','C’nin yanında O’lar da var.'],'Evet: 1 karbon, 2 oksijen.',S(56,mol(160,28,'CO2'))),
 [a('Atomlar oyuncak blok, molekül o bloklardan kurulmuş küçük bir oyuncak gibidir. Bağ, blokların takıldığı yer.',S(56,mol(90,28,'O2'),mol(220,28,'H2'),T(130,33,'O₂',14),T(258,33,'H₂',14)))],
 q('H₂O molekülünde kaç hidrojen atomu vardır?',['1','2','3'],1,['1, oksijenin sayısı.','3, moleküldeki bütün atomların sayısı.'],'Evet: H’nin altındaki 2 bunu söyler.')),
P(A2,'Girenler ve ürünler',[
 a('Kimyasal değişim olurken gerçekleşen olaya **kimyasal tepkime** denir.'),
 a('Tepkimeye başlayan maddelere **girenler**, sonunda oluşanlara **ürünler** denir. Araya ok çizilir.',S(70,R(6,12,120,36),T(66,35,'girenler',14),L(134,30,182,30,'c-vurgu'),"<path class='c-vurgu' d='M174 23 L182 30 L174 37'/>",R(192,12,120,36,'c-dolu2'),T(252,35,'ürünler',14))),
 a('Ok “dönüşür” diye okunur. Solunda girenler, sağında ürünler yazılır.'),
 b('Kömürdeki karbon yanınca:','karbon + oksijen → karbondioksit','girenler: karbon ve oksijen','ürün: karbondioksit')],
 q('hidrojen + oksijen → su. Bu tepkimenin ürünü hangisidir?',['Hidrojen','Oksijen','Su'],2,['Hidrojen okun solunda, yani giren.','Oksijen okun solunda, yani giren.'],'Evet: okun sağındaki madde üründür.'),
 [a('Yemek tarifi gibi: malzemeler solda, pişen yemek sağda. Ok, tencere.',kutucuk(('malzemeler → yemek','c-dolu'),('girenler → ürünler','c-dolu2')))],
 q('demir + oksijen → pas. Girenler hangileridir?',['Yalnız pas','Demir ve oksijen','Demir ve pas'],1,['Pas okun sağında, yani ürün.','Pas ürün; solda demirin yanında ne var?'],'Evet: okun solundakiler girenlerdir.')),
P(A2,'Bağlar kırılır, yenileri kurulur',[
 a('Hidrojen ile oksijen birleşip su oluyor. İçeride ne olduğuna adım adım bakalım.'),
 a('Solda 2 hidrojen molekülü ve 1 oksijen molekülü var. Sağda 2 su molekülü.',tep(['H2','H2','O2'],['H2O','H2O'])),
 b('Sırayla olan şu:','H ile H arasındaki bağ kırılır','O ile O arasındaki bağ kırılır','H ile O arasında yeni bağ kurulur'),
 a('Demek ki kimyasal tepkimede **eski bağlar kırılır, yeni bağlar oluşur**. Atomlar yalnız yer değiştirir.'),
 a('Fiziksel değişimde molekülün içi bozulmaz. Buz eriyince su moleküllerinin dizilişi değişir ama H₂O, H₂O olarak kalır.')],
 q('Kimyasal tepkimede ne olur?',['Atomlar yok olur','Bağlar kırılır, yeni bağlar kurulur','Hiçbir bağ değişmez'],1,['Atomlar kaybolmaz, yalnız başka türlü bağlanır.','Bağlar değişmeseydi yeni madde oluşmazdı.'],'Evet: atomlar aynı, bağlar farklı.'),
 [a('Bloklardan yaptığın evi söküp aynı parçalarla araba yaptın. Parçalar aynı, takılış biçimi yeni. Tepkime de böyledir.',tep(['H2','H2','O2'],['H2O','H2O'],'aynı parçalar, yeni düzen'))],
 q('Buz erirken su molekülünün içindeki H ile O bağına ne olur?',['Kırılır','Yenisi kurulur','Olduğu gibi kalır'],2,['Kırılsaydı su, su olmaktan çıkardı.','Yeni bağ kurulması yeni madde demektir. Burada yok.'],'Evet: erime fizikseldir, molekül bozulmaz.')),
P(A2,'Atomları say: hiçbiri kaybolmaz',[
 a('Blokları söküp takarken parça kaybetmeyiz. Tepkimede de öyle mi? Sayarak görelim.',tep(['N2','H2','H2','H2'],['NH3','NH3'],'azot + hidrojen → amonyak')),
 b('Azotları say.','solda: 2 N','sağda: her molekülde 1, toplam 2 N'),
 b('Hidrojenleri say.','solda: 3 molekül, 2’şer: 6 H','sağda: 2 molekül, 3’er: 6 H'),
 a('Atomların **türü** ve her türün **sayısı** iki yanda aynı. Buna **atom sayısının korunumu** denir.'),
 a('Bu her kimyasal tepkimede geçerlidir. Atom ne yoktan oluşur ne de yok olur.')],
 q('Girenlerde 4 H ve 2 O atomu var. Ürünlerde kaç H atomu olur?',['2','4','6'],1,['2, oksijenin sayısı.','6, bütün atomların toplamı. Yalnız H soruluyor.'],'Evet: her atom türünün sayısı korunur.'),
 [b('Tablo yap, iki sütunu karşılaştır.','N: solda 2, sağda 2','H: solda 6, sağda 6','eşitse sayım doğru'),a('Eşit çıkmazsa bir molekülü atlamışsındır; her saydığının üstüne nokta koy.')],
 q('Girenlerde toplam 9 atom var. Ürünlerde toplam kaç atom olur?',['9','Daha az','Daha çok'],0,['Atom yok olmaz.','Atom yoktan oluşmaz.'],'Evet: toplam atom sayısı değişmez.')),
P(A2,'Molekül sayısı değişebilir',[
 a('Dikkat: korunan **atom** sayısıdır, **molekül** sayısı değil. Aynı şekle bir daha bak.',tep(['N2','H2','H2','H2'],['NH3','NH3'])),
 b('Bu kez molekülleri say.','solda: 1 + 3 = 4 molekül','sağda: 2 molekül','4’ten 2’ye indi'),
 a('Bazı tepkimelerde molekül sayısı aynı kalır, bazılarında değişir. Kural yok, sayman gerekir.'),
 a('Korunanlar ve değişenler listesi:',tablo([['atom türü','molekül türü'],['atom sayısı','bağlar'],['toplam kütle','(bazen) molekül sayısı']],['korunur','değişir'],w=(130,170)))],
 q('Hangisi kimyasal tepkimede değişebilir?',['Atom türü','Toplam atom sayısı','Molekül sayısı'],2,['Demir atomu tepkimede başka atoma dönüşmez.','Atom ne yok olur ne oluşur.'],'Evet: bazen değişir, bazen değişmez.'),
 [a('On iki blokla dört küçük kule de yaparsın, iki büyük kule de. Kule sayısı değişir, parça sayısı değişmez.',tep(['H2','H2','O2'],['H2O','H2O'],'molekül: 3 → 2 · atom: 6 → 6'))],
 q('Şekilde moleküller nasıl değişmiştir?',['3’ten 3’e, aynı kaldı','3’ten 2’ye indi','6’dan 6’ya, aynı kaldı'],1,['Sağdaki molekülleri yeniden say.','6, atomların sayısı. Molekül soruluyor.'],'Evet: atomlar aynı, molekül sayısı farklı.',tep(['H2','H2','O2'],['H2O','H2O']))),
P(A3,'Kütle korunur',[
 a('**Kütle**, terazide ölçtüğümüz madde miktarıdır; gram (g) ile söyleriz.'),
 a('Atomlar kaybolmuyorsa toplam kütle de değişmez. Tartıp görelim.',terazi(('önce',True,False,'150 g'),('sonra',True,True,'150 g'),alt='Kapalı kap: tepkime oldu, kütle aynı')),
 a('**Girenlerin toplam kütlesi, ürünlerin toplam kütlesine eşittir.** Buna **kütlenin korunumu** denir.'),
 b('Birlikte: 7 g demir ile 4 g kükürt tamamen birleşti.','girenler: 7 + 4 = 11 g','ürün: demir sülfür','ürünün kütlesi: 11 g')],
 q('12 g karbon ile 32 g oksijen tamamen birleşirse kaç gram karbondioksit oluşur?',['20 g','32 g','44 g'],2,['Bu, ikisinin farkı. Birleşince toplanır.','Karbonun kütlesi de ürüne geçer.'],'Evet: 12 + 32 = 44.'),
 [a('10 blokla ev yaptın, tarttın. Söküp araba yaptın, yine tarttın. Parçalar aynıysa terazi aynı sayıyı gösterir.',terazi(('girenler',True,False,'60 g'),('ürünler',True,False,'60 g')))],
 q('Kapalı kapta tepkimeden önce 80 g madde var. Tepkimeden sonra kapta kaç gram madde olur?',['80 g','40 g','160 g'],0,['Yarıya inmesi için madde dışarı çıkmalıydı.','İki katına çıkması için dışarıdan madde gelmeliydi.'],'Evet: kapalı kapta kütle değişmez.')),
P(A3,'Bilinmeyen kütleyi bulmak',[
 a('Kütle korunduğu için eksik bir sayıyı bulabiliriz. Terazinin iki kefesi gibi: sol toplam, sağ toplama eşit.'),
 b('16 g X ile kaç gram Y birleşip 25 g Z yapar?','X + Y = Z','16 + Y = 25','Y = 25 − 16 = 9 g'),
 b('Bir madde ayrışırsa da kural aynı. 50 g madde ikiye ayrıldı, biri 28 g.','28 + öteki = 50','öteki = 50 − 28 = 22 g'),
 a('Bazen girenin bir kısmı **artar**, yani tepkimeye girmeden kalır. Örnek tabloda K’den 5 g artmış.',tablo([['K','20','5'],['L','10','0'],['M','0','?']],['madde','önce (g)','sonra (g)'],w=(80,100,110))),
 b('Bütün maddeleri topla.','önce: 20 + 10 + 0 = 30','sonra: 5 + 0 + M = 30','M = 25 g'),
 a('Üründen kapta baştan biraz varsa yalnız **artan** kısım yeni oluşmuştur. Z başta 5 g, sonda 20 g ise oluşan Z: 20 − 5 = 15 g.')],
 q('18 g A ile bir miktar B tamamen birleşip 30 g C oluyor. B kaç gramdır?',['48 g','12 g','30 g'],1,['Toplamak yerine çıkarmalısın: C zaten toplamdır.','30, ürünün tamamı. A’nın payını çıkar.'],'Evet: 30 − 18 = 12.'),
 [b('Kumbara gibi düşün: önceki para, sonraki paraya eşit.','önce: 40 g','sonra: 25 g + ?','? = 15 g')],
 q('Önce: P 10 g, R 30 g. Sonra: P 0 g, R 5 g ve yeni oluşan S. S kaç gramdır?',['40 g','25 g','35 g'],2,['R’den 5 g artmış; onu toplamdan çıkar.','25, tepkimeye giren R. P de ürüne geçti.'],'Evet: 40 − 5 = 35.')),
P(A3,'Açık kap neden yanıltır?',[
 a('Açık bardakta karbonata sirke döktük. Terazi yavaş yavaş **düştü**. Kütle korunmadı mı?',terazi(('açık kap: önce',False,False,'200 g'),('açık kap: sonra',False,True,'196 g'))),
 a('Kabarcıkları hatırla: gaz oluştu ve bardaktan **uçup gitti**. Gazın da kütlesi vardır.'),
 b('Kaçanı bulalım.','200 − 196 = 4 g','4 g gaz havaya karıştı','196 + 4 = 200: kütle korunmuş'),
 a('Kabın ağzı kapalı olsaydı gaz içeride kalır, terazi yine 200 g gösterirdi.',terazi(('kapalı: önce',True,False,'200 g'),('kapalı: sonra',True,True,'200 g'))),
 a('Kütle **her zaman korunur**. Açık kapta değişen, yalnız terazinin üstünde kalan kısımdır.')],
 q('Açık kapta gaz çıkan bir tepkimede terazinin gösterdiği değer neden azalır?',['Atomlar yok olduğu için','Kap soğuduğu için','Gaz kaptan çıktığı için'],2,['Atomlar yok olmaz, yer değiştirir.','Soğumak maddeyi eksiltmez.'],'Evet: gaz da bir maddedir ve kütlesi vardır.'),
 [a('Tartıda dururken cebinden bozuk para düşürürsen tartı azalır. Para yok olmadı, yalnız tartının dışına çıktı.',terazi(('açık',False,True,'196 g'),('kapalı',True,True,'200 g')))],
 q('Aynı tepkime ağzı kapalı kapta yapılırsa terazi ne gösterir?',['Aynı değeri','Daha azını','Sıfırı'],0,['Gaz çıkamıyor, içeride kalıyor.','Maddeler hâlâ kabın içinde.'],'Evet: hiçbir madde kaçamadı.')),
P(A3,'Yanma ve paslanma: oksijeni unutma',[
 a('Odun yandı, geriye bir avuç kül kaldı. Kalanı nerede? Çoğu **gaz** olup havaya karıştı.'),
 a('Yanma, maddenin **oksijenle** verdiği tepkimedir. Yani havadaki oksijen de bir **girendir**.'),
 a('Demir paslanırken tersi görünür: paslı çivi, eski hâlinden **ağır** gelir. Çünkü oksijen demire eklenmiştir.',tablo([['odun yanar','azalır: gaz çıkar'],['demir paslanır','artar: oksijen eklenir']],['açık havada','tartılan katı'],w=(120,180))),
 b('Birlikte: 40 g demir tozu 44 g pas oldu.','eklenen: 44 − 40 = 4 g','bu 4 g oksijen','40 + 4 = 44: kütle korundu')],
 q('Paslanan çivinin kütlesi neden artar?',['Atomları büyüdüğü için','Oksijenle birleştiği için','Ağırlaşan demir atomu oluştuğu için'],1,['Atomlar büyümez.','Yeni demir atomu oluşmaz.'],'Evet: havadaki oksijen de tepkimeye girdi.'),
 [a('Hava boş değildir. İçinde oksijen var; yanan ve paslanan şeyler onu kullanır.',kutucuk(('odun + oksijen → gazlar + kül','c-dolu2'),('demir + oksijen → pas','c-dolu2')))],
 q('Yanma olması için havadaki hangi gaz gerekir?',['Karbondioksit','Helyum','Oksijen'],2,['Karbondioksit çoğunlukla yanmanın ürünüdür.','Helyum tepkimeye girme isteği çok az bir gazdır.'],'Evet: yanma, oksijenle tepkimedir.')),
P(A3,'Kütle grafiğini okumak',[
 a('Tepkime ilerledikçe **girenler azalır, ürünler artar**. Grafik bunu çizgiyle gösterir.',grafik([('X',30,0),('Y',20,10),('Z',0,40)],50,10)),
 a('Çizgisi **aşağı inen** girendir. Burada X ve Y inmiş.'),
 a('Çizgisi **yukarı çıkan** üründür. Burada Z çıkmış.'),
 b('Sonunu oku, toplamı denetle.','başta: 30 + 20 + 0 = 50','sonda: 0 + 10 + 40 = 50','kütle korunmuş'),
 a('Çizgiler yatay olunca tepkime bitmiştir. X bitti, Y’nin 10 gramı ise tepkimeye girmeden kaldı.')],
 q('Bir grafikte M maddesinin çizgisi 0’dan 24’e çıkıyor. M nedir?',['Giren','Ürün','Tepkimeye katılmayan madde'],1,['Girenlerin çizgisi aşağı iner.','Katılmasaydı çizgisi hep yatay olurdu.'],'Evet: başta yoktu, tepkimeyle oluştu.'),
 [a('Mum yandıkça boyu kısalır, çıkan gaz çoğalır. Azalan giren, çoğalan ürün.',grafik([('giren',40,0),('ürün',0,40)],50,10))],
 q('K çizgisi 35’ten 15’e iniyor. K’nin kaç gramı tepkimeye girmiştir?',['20 g','15 g','35 g'],0,['15 g, tepkimeye girmeden kalandır.','35 g, baştaki miktardır.'],'Evet: 35 − 15 = 20 g harcandı.')),
P(A4,'Deneyde değişken bulmak',[
 a('Sınav sorusu: “Kabın açık ya da kapalı olması, tartılan kütleyi etkiler mi?”'),
 a('Aynı miktar sirke ve karbonat iki kapta birleştiriliyor. Biri açık, biri kapalı.',terazi(('açık kap',False,True,'?'),('kapalı kap',True,True,'?'))),
 b('Üç soruyu sor.','Neyi değiştirdim? kabın kapağı: bağımsız değişken','Neyi ölçtüm? kütle: bağımlı değişken','Neyi aynı tuttum? miktarlar: kontrol edilen'),
 a('**Bağımsız** bizim seçtiğimiz, **bağımlı** ona göre değişen, **kontrol edilen** hiç değiştirmediğimizdir.')],
 q('Bu deneyde kullanılan sirke miktarı nasıl bir değişkendir?',['Bağımsız','Bağımlı','Kontrol edilen'],2,['Bağımsız olan bilerek değiştirilendir. Sirke iki kapta aynı.','Bağımlı olan ölçülen sonuçtur.'],'Evet: iki kapta da aynı tutuldu.'),
 [a('Yalnız bir şeyi değiştir ki farkın nedenini bilesin. Hem kapağı hem sirkeyi değiştirsen, hangisi etkiledi bilemezsin.',tablo([['kapak','bağımsız'],['tartılan kütle','bağımlı'],['sirke miktarı','kontrol edilen']],w=(130,150)))],
 q('Bağımlı değişken hangisidir?',['Kapağın olup olmaması','Terazinin gösterdiği kütle','Karbonat miktarı'],1,['Bunu deneyi yapan seçiyor.','Bu iki kapta da aynı.'],'Evet: ölçülen sonuç budur.')),
P(A4,'Hepsi birlikte',[
 a('Şimdi sınavdaki gibi bir şekil. Doğalgazın içindeki metan (CH₄) yanıyor.',tep(['CH4','O2','O2'],['CO2','H2O','H2O'],'metan + oksijen → karbondioksit + su')),
 a('Nereden başlarım? Önce atomları say, sonra molekülleri, en son cümlelere bak.'),
 b('Atomlar:','C: solda 1, sağda 1','H: solda 4, sağda 2 + 2 = 4','O: solda 4, sağda 2 + 1 + 1 = 4'),
 b('Moleküller:','solda 1 + 2 = 3','sağda 1 + 2 = 3','bu tepkimede aynı kaldı'),
 b('Cümleler:','“Yeni bağlar oluştu.” doğru','“Toplam kütle azaldı.” yanlış','“Değişim fizikseldir.” yanlış')],
 q('Bu tepkime için hangisi yanlıştır?',['Atom sayısı korunmuştur','Metan ürünlerden biridir','Yeni maddeler oluşmuştur'],1,['Saydık: C, H ve O iki yanda eşit.','Karbondioksit ve su başta yoktu.'],'Evet: metan okun solunda, yani giren.'),
 [b('Uzun soruda kısa liste yap.','korunur: atom türü, atom sayısı, kütle','değişir: bağlar, moleküller','sayılır: molekül sayısı')],
 q('16 g metan 64 g oksijenle tamamen yanıyor ve 36 g su oluşuyor. Karbondioksit kaç gramdır?',['80 g','28 g','44 g'],2,['80 g, bütün ürünlerin toplamı. Suyu çıkar.','Metan ile oksijeni önce topla: 16 + 64.'],'Evet: 80 − 36 = 44.')),
]

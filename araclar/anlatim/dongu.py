from ortak import *
B1_,B2_,B3_,B4_,B5_='Su döngüsü','Karbon, oksijen, azot','Atmosfer ve iklim','Sürdürülebilir yaşam','Son adımlar'
_n=[0]
def Q(kok,d,y1,y2,evet,sekil=None):
    i=[1,0,2,2,1,0][_n[0]%6];_n[0]+=1;s=[y1[0],y2[0]];s.insert(i,d);return q(kok,s,i,[y1[1],y2[1]],evet,sekil)
def ok(x,y,X,Y,c='c-cizgi',u=7):
    g=math.atan2(Y-y,X-x);h=[(X-u*math.cos(g+t),Y-u*math.sin(g+t)) for t in(.5,-.5)]
    return L(x,y,X,Y,c)+f"<polyline class='{c}' points='{h[0][0]:.1f},{h[0][1]:.1f} {X:g},{Y:g} {h[1][0]:.1f},{h[1][1]:.1f}'/>"
def C(x,y,r,c='c-dolu'):return f"<circle class='{c}' cx='{x:g}' cy='{y:g}' r='{r:g}'/>"
def kutu(x,y,s,c='c-dolu',w=80,h=30):
    p_=s.split('|');return R(x-w/2,y-h/2,w,h,c)+''.join(T(x,y+5+(j-(len(p_)-1)/2)*15,z,13) for j,z in enumerate(p_))
def bulut(x,y):return f"<path class='c-cizgi' d='M{x-34} {y+14} A14 14 0 0 1 {x-30} {y-12} A20 20 0 0 1 {x+6} {y-18} A16 16 0 0 1 {x+32} {y-6} A11 11 0 0 1 {x+34} {y+14} Z'/>"
def su(e):
    """e: buharlaşma, terleme, yoğuşma, yağış etiketleri"""
    return S(200,R(8,164,120,26,'c-dolu',2),T(68,182,'deniz',13),f"<polygon class='c-dolu3' points='128,190 128,166 312,150 312,190'/>",T(252,178,'kara',13),bulut(120,44),bulut(236,44),
     ok(56,158,56,82),T(50 if len(e[0])<3 else 64,118,e[0],13,a='end' if len(e[0])<3 else 'start'),
     f"<polygon class='c-dolu3' points='182,158 168,130 196,130'/>",C(182,118,18,'c-dolu3'),ok(182,96,182,72),T(190,90,e[1],13,a='start') if len(e[1])<3 else T(176,94,e[1],13,a='end'),
     ok(56,72,80,54),T(48,40,e[2],13) if len(e[2])<3 else T(44,34,e[2],13),
     *[ok(222+i*16,68,216+i*16,128) for i in range(3)],T(266,106,e[3],13,a='start'))
def karbon(e):
    """havadaki CO2'ye giren/çıkan: e[0] fotosentez, e[1] solunum, e[2] çürüme, e[3] yakıt"""
    o=[R(10,10,300,32),T(160,31,'havadaki karbondioksit',14)]
    for i,(ad,c) in enumerate((('bitki','c-dolu3'),('canlılar','c-dolu'),('ölü|canlılar','c-dolu2'),('odun,|kömür','c-dolu2'))):
        x=46+i*76;o+=[kutu(x,140,ad,c,64,40),ok(x,48,x,116) if i==0 else ok(x,116,x,48)]
        for j,z in enumerate(e[i].split('|')):o.append(T(x+6,78+j*15,z,12,a='start'))
    return S(168,*o)
def azot(e=('1','2','3','4','5')):
    """1 yıldırım/bakteriyle bağlanma, 2 bitki alır, 3 hayvan yer, 4 ayrıştırma, 5 havaya dönüş"""
    return S(212,R(10,8,300,30),T(160,28,'havadaki azot',14),kutu(66,188,'topraktaki|azotlu maddeler','c-dolu2',120,40),kutu(104,108,'bitki','c-dolu3',60),kutu(212,108,'hayvan','c-dolu',70),kutu(236,188,'ayrıştırıcı','c-dolu',84),
      ok(16,42,16,164),T(21,74,e[0],13,a='start'),ok(104,166,104,126),T(111,150,e[1],13,a='start'),ok(136,108,175,108),T(155,100,e[2],13),ok(218,126,232,170),T(234,146,e[3],13,a='start'),ok(192,188,130,188),
      ok(48,166,48,42),T(54,74,e[4],13,a='start'))
def cubuk(ver,birim,mx):
    o=[T(6,14,birim,12,a='start'),L(40,150,310,150)];n=len(ver);g=262/n
    for i,(ad,v) in enumerate(ver):
        x=44+i*g+g/2;h=112*v/mx;o+=[R(x-20,150-h,40,h,'c-dolu',0),T(x,144-h,str(v).replace('.',','),13)]+[T(x,167+j*15,z,12) for j,z in enumerate(ad.split('|'))]
    return S(190,*o)
def sera():
    return S(170,C(36,34,25,'c-dolu2'),T(36,39,'Güneş',12),f"<path class='c-vurgu' d='M96 88 Q200 46 308 88'/>",T(206,56,'sera gazları',13),f"<path class='c-dolu3' d='M80 160 Q200 118 316 160 Z'/>",T(200,155,'Dünya',13),ok(58,46,150,128),ok(176,130,140,44),T(134,30,'bir kısmı',12,a='end'),T(134,44,'kaçar',12,a='end'),f"<polyline class='c-cizgi' points='214,130 236,76 252,130'/>",ok(248,117,252,131),T(258,110,'geri döner',12,a='start'))
parca=[
P(B1_,'Dünya’ya yeni su gelmiyor',[
 a('Bugün içtiğin su, belki yıllar önce bir gölde, bir bulutta, bir ağacın yaprağındaydı. Dünya aynı suyu tekrar tekrar kullanır.'),
 a('Bir maddenin canlılar, hava, su ve toprak arasında dolaşıp yeniden kullanılmasına **madde döngüsü** denir. “Döngü” dönüp başa gelmek demektir.'),
 a('Döngü olmasaydı bitkilerin aldığı maddeler bir gün **biterdi**. Yaşam bu dolaşım sayesinde sürer.',S(128,kutu(160,22,'hava'),kutu(262,64,'canlılar','c-dolu3'),kutu(160,106,'toprak ve su','c-dolu2',100),kutu(58,64,'yeniden|kullanım','c-dolu',88,40),ok(204,26,246,46),ok(246,82,214,98),ok(106,98,74,87),ok(74,41,116,26))),
 b('Sekizinci sınıfta dört döngü var.','su döngüsü','karbon döngüsü','oksijen döngüsü','azot döngüsü'),
 a('Enerji ise farklıdır: canlılar arasında tek yönde akar, başa dönmez. **Madde döner, enerji akar.**')],
 Q('Madde döngüsü ne demektir?','Maddelerin doğada dolaşıp yeniden kullanılması',('Maddelerin kullanılıp yok olması','Madde yok olmaz; başka bir yere, başka bir hâle geçer.'),('Her yıl uzaydan yeni madde gelmesi','Canlıların kullandığı madde Dünya’da dolaşır.'),'Evet: aynı maddeler tekrar tekrar kullanılır.'),
 [a('Mahallede elden ele dolaşan bir kitap düşün. Kitap bitmez; biri okur, ötekine verir. Madde de doğada böyle elden ele dolaşır.')],
 Q('Hangisi doğada döngüye katılır?','Su',('Güneş’ten gelen enerji','Enerji canlılar arasında tek yönde akar, başa dönmez.'),('Hiçbir madde','Su, karbon, oksijen ve azot dolaşır.'),'Evet: su dolaşır, yeniden kullanılır.')),
P(B1_,'Su nasıl yükselir, nasıl iner?',[
 a('Çamaşır ipte kurur: su nereye gitti? Isı alıp **buharlaştı**, havaya karıştı. Denizler, göller de Güneş’le buharlaşır.'),
 a('Bitkiler de yapraklarından su buharı verir. Buna **terleme** denir. İnsan ve hayvanlar da solunum ve terlemeyle su buharı verir.'),
 a('Yükselen buhar soğur, küçük su damlacıklarına döner. Bu **yoğuşmadır**. Bulutlar böyle oluşur.'),
 a('Damlalar büyüyünce yağmur, kar, dolu olarak düşer. Bunların hepsine **yağış** denir.',su(('buharlaşma','terleme','yoğuşma','yağış'))),
 a('Düşen suyun bir bölümü akarsularla denize döner. Bir bölümü toprağa sızar, **yer altı suyu** olur. Sonra her şey yeniden başlar.'),
 b('Isıyı hatırlayalım.','buharlaşma: su ısı alır','yoğuşma: su buharı ısı verir')],
 Q('Bulutların oluşmasını sağlayan olay hangisidir?','Yoğuşma',('Buharlaşma','Buharlaşma suyu havaya çıkarır; bulut için buharın yeniden damlacık olması gerekir.'),('Yağış','Yağış, bulut oluştuktan sonra gelir.'),'Evet: buhar soğuyup damlacık olur.'),
 [a('Çaydanlığı düşün. Su ısınır, buhar çıkar. Buhar soğuk kapağa değince damla olur, damla büyüyünce düşer. Deniz çaydanlık, gökyüzü kapaktır.')],
 Q('Yapraklardan havaya su buharı verilmesine ne denir?','Terleme',('Yoğuşma','Yoğuşma, buharın sıvıya dönmesidir.'),('Fotosentez','Fotosentez besin yapımıdır.'),'Evet: bitkiler de terler.')),
P(B2_,'Karbon: havadan bitkiye',[
 a('Ekmekte, odunda, kömürde, senin vücudunda ortak bir madde var: **karbon**. Canlıların yapısının önemli bir parçasıdır.'),
 a('Karbon havada en çok **karbondioksit** gazı olarak bulunur. Kısaca CO₂ yazılır. Hayvanlar onu doğrudan kullanamaz.'),
 a('Bitki kullanır: **fotosentezle** karbondioksidi alır, besin yapar. Karbon artık besindedir.'),
 a('Otu koyun yer, karbon koyuna geçer. Koyunun etini, sütünü insan tüketir, karbon insana geçer.',S(60,*[kutu(36+i*83,24,s_,c_,62)+(ok(69+i*83,24,86+i*83,24) if i<3 else '') for i,(s_,c_) in enumerate((('CO₂','c-dolu'),('bitki','c-dolu3'),('koyun','c-dolu'),('insan','c-dolu')))])),
 b('Havadaki karbondioksidi azaltan olay:','fotosentez','ışık varken, klorofilli canlılarda','ormanlar bu yüzden önemlidir')],
 Q('Havadaki karbondioksidi kullanarak azaltan olay hangisidir?','Fotosentez',('Solunum','Solunumda karbondioksit çıkar, azalmaz.'),('Odunun yanması','Yanma havaya karbondioksit verir.'),'Evet: bitki karbondioksitten besin yapar.'),
 [a('Karbonu bir misafir gibi izle: önce havada, sonra yaprakta, sonra koyunda, sonra senin bardağındaki sütte.')],
 Q('Karbon hayvanlara nasıl geçer?','Beslenmeyle',('Havadaki karbondioksidi soluyarak','Hayvan karbondioksidi besine çeviremez; tersine onu dışarı verir.'),('Güneş ışığıyla','Işık enerjidir, karbon taşımaz.'),'Evet: bitkiyi ya da başka hayvanı yiyerek alır.')),
P(B2_,'Karbon: canlıdan yeniden havaya',[
 a('Karbon canlıda sonsuza kadar kalmaz. Havaya başlıca üç yoldan döner.'),
 a('Birincisi **solunum**. Bitkiler de içinde, canlılar solunumla karbondioksit verir.'),
 a('İkincisi **ayrıştırma**. Ölü canlıları parçalayan bakteri ve mantarlar da karbondioksit çıkarır.'),
 a('Üçüncüsü **yanma**. Kömür, petrol ve doğal gaza **fosil yakıt** denir; milyonlarca yıl önce yaşamış canlılardan oluşmuştur. Yanınca içindeki karbon havaya geçer.',karbon(('foto-|sentez','solunum','ayrış-|tırma','yanma'))),
 b('Okları sayalım.','havadan alan: 1 yol, fotosentez','havaya veren: 3 yol','solunum, ayrıştırma, yanma'),
 a('İnsan çok yakıt yakar ve ormanları azaltırsa **verilen artar, alınan azalır**. Havadaki karbondioksit çoğalır.')],
 Q('Hangisi havadaki karbondioksidi artırır?','Kömür yakılması',('Fidan dikilmesi','Fidan büyürken karbondioksit alır.'),('Ormanların korunması','Ormanlar fotosentezle karbondioksit kullanır.'),'Evet: yanan yakıtın karbonu havaya geçer.'),
 [a('Bir havuz düşün: üç musluk dolduruyor, bir gider boşaltıyor. Muslukları açar, gideri daraltırsan havuz taşar. Musluklar yakıt, gider ormandır.')],
 Q('Düşen yapraklar çürürken karbon döngüsüne nasıl katkı olur?','Ayrıştırıcılar karbondioksit çıkarır',('Yapraklar fotosentez yapmayı sürdürür','Ölmüş yaprak fotosentez yapmaz.'),('Karbon toprakta yok olur','Madde yok olmaz; bir bölümü havaya döner.'),'Evet: karbon yeniden havaya geçer.')),
P(B2_,'Oksijen döngüsü',[
 a('Her nefeste oksijen alıyorsun. Milyarlarca canlı da alıyor. Neden bitmiyor?'),
 a('Çünkü üreticiler **fotosentezle** havaya oksijen verir. Suda yaşayan küçük su yosunlarının payı da çok büyüktür.'),
 a('Oksijeni kullanan olaylar: **oksijenli solunum** ve **yanma**. Ateşin yanması için de oksijen gerekir.',S(118,R(80,8,160,30),T(160,28,'havadaki oksijen',14),kutu(70,94,'fotosentez','c-dolu3',90),kutu(172,94,'solunum','c-dolu',80),kutu(268,94,'yanma','c-dolu2',74),ok(84,76,110,44),ok(168,44,172,74),ok(214,44,254,74))),
 b('Karbondioksitle yan yana koyalım.','fotosentez: CO₂ alır, oksijen verir','solunum: oksijen alır, CO₂ verir','yanma: oksijen alır, CO₂ verir'),
 a('Demek ki karbon ve oksijen döngüleri birbirine **bağlıdır**. Birini bozan, ötekini de etkiler.')],
 Q('Atmosfere oksijen kazandıran olay hangisidir?','Fotosentez',('Yanma','Yanma oksijen kullanır.'),('Oksijenli solunum','Adında oksijen var ama onu kullanır.'),'Evet: oksijenin kaynağı üreticilerdir.'),
 [a('Mumun üstüne bardak kapatırsan söner; içerideki oksijen azalır, yanma süremez. Yanma oksijen harcar.')],
 Q('Yanma sırasında hangi gaz kullanılır?','Oksijen',('Karbondioksit','Karbondioksit yanma sonunda oluşur.'),('Azot','Havada çoktur ama yakıtın yanması için gereken oksijendir.'),'Evet: yanma için oksijen gerekir.')),
P(B2_,'Azot: havada çok, alması zor',[
 a('Havanın yaklaşık **%78’i azottur**. Yani 100 kutu havanın 78’i azot, 21’i oksijen, kalan 1’i öteki gazlar.',tablo([['azot','%78'],['oksijen','%21'],['öteki gazlar','%1']],['gaz','havadaki payı'],(130,130))),
 a('Canlılar **protein** yapmak için azota ihtiyaç duyar. Kas, saç, tırnak protein içerir.'),
 a('Ama bitkiler ve hayvanlar havadaki azotu **doğrudan kullanamaz**. Nefesle girer, aynen çıkar.'),
 a('Azot önce toprağa, bitkinin alabileceği bir hâle geçmelidir. Bunu iki şey yapar: **yıldırım ve şimşek** ile **azot bağlayan bakteriler**.'),
 a('Bu bakterilerin bir bölümü fasulye, nohut, mercimek, yonca gibi **baklagillerin köklerinde** yaşar.'),
 b('Sırayı yazalım.','havadaki azot','yıldırım ya da bakteri bağlar','topraktaki azotlu maddeler','bitki kökleriyle alır')],
 Q('Bitkiler ihtiyaç duydukları azotu nereden alır?','Topraktan, kökleriyle',('Havadan, yapraklarıyla','Havada çok azot var ama bitki onu doğrudan kullanamaz.'),('Güneş ışığından','Işık enerjidir; içinde azot yoktur.'),'Evet: topraktaki azotlu maddeleri kökleri alır.'),
 [a('Havadaki azot kilitli bir sandık gibidir. Anahtar yıldırımda ve bazı bakterilerde. Sandık açılınca bitki içindekini alabilir.')],
 Q('Havadaki gazların en çoğu hangisidir?','Azot',('Oksijen','Oksijen yaklaşık %21’dir.'),('Karbondioksit','Karbondioksit %1’den bile azdır.'),'Evet: yaklaşık %78’i azottur.')),
P(B2_,'Azot: toprağa ve havaya dönüş',[
 a('Bitki azotla protein yapar. Hayvan bitkiyi yer, azot hayvana geçer. İnsan da ikisinden alır.'),
 a('Canlılar ölünce ya da dışkı bırakınca **ayrıştırıcılar** devreye girer. Azotlu maddeleri toprağa geri kazandırır.'),
 a('Topraktaki başka bazı bakteriler de azotlu maddeleri **azot gazına** çevirip havaya verir. Döngü kapanır.',azot()),
 b('Şekildeki okları okuyalım.','1: yıldırım ve bakteriler azotu toprağa bağlar','2: bitki kökleriyle alır','3: hayvan bitkiyi yer','4: ölü canlılar, atıklar ayrıştırılır','5: bazı bakteriler azotu havaya verir'),
 a('Çiftçi bir yıl buğday, ertesi yıl nohut eker. Nohut köklerindeki bakteriler toprağı azotça **zenginleştirir**; daha az yapay gübre gerekir.')],
 Q('Ölü canlılardaki azotun toprağa dönmesini kim sağlar?','Ayrıştırıcılar',('Otçullar','Otçullar canlı bitki yer; ölüleri parçalayan başka bir gruptur.'),('Yıldırımlar','Yıldırım havadaki azotu bağlar.'),'Evet: bakteriler ve mantarlar parçalar.'),
 [b('Kim ne yapıyor?','baklagil kökündeki bakteri: havadan toprağa','ayrıştırıcı: ölü canlıdan toprağa','başka bazı bakteriler: topraktan havaya')],
 Q('Tarlaya buğdaydan sonra mercimek ekmek neden yararlıdır?','Kökündeki bakteriler toprağa azot bağlar',('Mercimek toprağa hiç dokunmadan büyür','Mercimeğin de kökü topraktadır; yararı o köklerdedir.'),('Mercimek havadaki azotu bitirir','Havada çok azot var; bitmez. Yarar toprakta.'),'Evet: toprak azotça zenginleşir.')),
P(B3_,'Ozon tabakası: gökteki güneş gözlüğü',[
 a('Güneş’ten yalnız ışık ve ısı gelmez. Gözle görmediğimiz **mor ötesi** (ultraviyole, kısaca UV) ışınlar da gelir.'),
 a('Mor ötesi ışınların fazlası zararlıdır: cilt kanserine, göz hastalıklarına yol açabilir, bitkilere zarar verebilir.'),
 a('Atmosferin üst kısmında **ozon** gazının çok bulunduğu bir bölge vardır: **ozon tabakası**. Zararlı ışınların büyük bölümünü tutar.',S(136,C(38,30,25,'c-dolu2'),T(38,34,'Güneş',12),"<path class='c-vurgu' d='M60 78 Q180 40 306 78'/>",T(236,46,'ozon tabakası',13),"<path class='c-dolu3' d='M50 130 Q180 92 312 130 Z'/>",T(182,124,'Dünya',13),ok(63,41,130,60),ok(142,66,158,104),T(82,20,'zararlı UV: çoğu tutulur',12,a='start'),T(160,88,'azı geçer',12,a='start'))),
 a('Bazı sprey ve eski soğutucularda kullanılmış **CFC** gibi gazlar (kloroflorokarbon) ozonu parçalar. Tabaka **incelir**, zararlı ışın daha çok gelir.'),
 a('Ülkeler anlaşıp bu gazları büyük ölçüde bıraktı. Ozon tabakası yavaş yavaş toparlanıyor. Ortak karar işe yarar.'),
 b('Tek cümlede:','ozon tabakası: zararlı ışını süzer','incelirse: zararlı ışın artar','bu, Dünya’nın ısınmasından ayrı bir konudur')],
 Q('Ozon tabakasının yararı nedir?','Zararlı mor ötesi ışınların çoğunu tutar',('Yeryüzüne yağmur yağdırır','Yağış su döngüsünün işidir, daha alçakta olur.'),('Fotosentez için oksijen üretir','Fotosentezi canlılar yapar.'),'Evet: canlıları zararlı ışından korur.'),
 [a('Güneş gözlüğünün camı incelip delinirse göze zararlı ışın girer. Ozon tabakası Dünya’nın gözlük camı gibidir.')],
 Q('Ozon tabakasını hangisi inceltir?','CFC gazları',('Su buharı','Su buharı doğal olarak bulunur; ozonu inceltmesiyle bilinen gaz değildir.'),('Ağaç dikmek','Ağaç dikmek ozona zarar vermez.'),'Evet: CFC gazları ozonu parçalar.')),
P(B3_,'Sera etkisi: Dünya’nın yorganı',[
 a('Seranın camı ışığı içeri alır, ısının kaçmasını zorlaştırır. Bu yüzden içerisi dışarıdan sıcaktır. Güneşte kalan araba da öyle.'),
 a('Dünya’nın camı yoktur ama gazları vardır. Güneş yeryüzünü ısıtır, yeryüzü ısı yayar. Bazı gazlar bu ısının bir bölümünü **tutar**.',sera()),
 a('Bu gazlara **sera gazları** denir: su buharı, karbondioksit, metan gibi. Olaya **sera etkisi** denir.'),
 a('Sera etkisi doğaldır ve **gereklidir**. Hiç olmasaydı Dünya ortalama −18 °C kadar, çok soğuk bir yer olurdu.'),
 b('Deneyle görelim: içinde toprak olan iki özdeş kavanoz, aynı lamba. Birinin ağzı saydam filmle kapalı; o daha çok ısınır.','değiştirdiğim: ağzın kapalı olup olmaması (bağımsız değişken)','ölçtüğüm: sıcaklık (bağımlı değişken)','aynı tuttuğum: toprak, ışık, süre (kontrol edilen değişken)'),
 b('Sorun nerede?','sera etkisi: doğal, yararlı','sera gazları çoğalırsa: fazla ısı tutulur','Dünya normalden çok ısınır')],
 Q('Sera etkisi için hangisi doğrudur?','Dünya’nın yaşanacak sıcaklıkta kalmasını sağlar',('Tamamen zararlıdır, hiç olmamalıdır','Hiç olmasaydı Dünya donardı. Sorun aşırısıdır.'),('Ozon tabakasının delinmesidir','Ozon incelmesi ayrı bir olaydır.'),'Evet: doğal hâli yaşam için gereklidir.'),
 [a('Kış gecesi bir yorgan iyidir, üşütmez. Üstüne beş yorgan daha koyarsan terlersin. Sera gazı yorgandır: kararında yararlı, fazlası bunaltır.')],
 Q('Hangisi sera gazıdır?','Karbondioksit',('Azot','Azot havada çok bulunur ama sera gazı sayılmaz.'),('Oksijen','Oksijen sera gazı sayılmaz.'),'Evet: karbondioksit ısının bir bölümünü tutar.')),
P(B3_,'Küresel ısınma: nedenler ve sonuçlar',[
 a('Yaklaşık son 150 yılda insanlar çok kömür, petrol, doğal gaz yaktı. Havadaki karbondioksit arttı, Dünya’nın **ortalama sıcaklığı** yükseldi.'),
 a('Buna **küresel ısınma** denir. “Küresel”, bütün Dünya’yı ilgilendiren demektir.'),
 b('Başlıca nedenler:','fosil yakıtların yakılması','ormanların azalması','çöplerden ve büyük hayvancılıktan çıkan metan'),
 b('Başlıca sonuçlar:','buzullar erir, deniz seviyesi yükselir','kuraklık ve sel gibi aşırı hava olayları artar','bazı canlıların yaşam alanı daralır'),
 a('**Küresel iklim değişikliği**, bu ısınmayla birlikte yağışların, rüzgârların, mevsim özelliklerinin uzun sürede değişmesidir.'),
 a('İki olayı ayır. Sınavda en çok bu karışır.',tablo([['neden','CFC gazları','CO₂ gibi gazlar'],['sonuç','zararlı ışın','ısınma']],['','ozon incelmesi','küresel ısınma'],(94,106,112)))],
 Q('Hangisi küresel ısınmayı azaltmaya yardım eder?','Ormanları çoğaltmak',('Kömür kullanımını artırmak','Kömür yanınca karbondioksit çıkar.'),('Her yere arabayla gitmek','Benzin ve mazot fosil yakıttan elde edilir.'),'Evet: ağaçlar karbondioksit kullanır.'),
 [b('Zinciri tek tek kur.','çok yakıt yanar','havada karbondioksit artar','daha çok ısı tutulur','Dünya ısınır, buzul erir')],
 Q('Karalardaki buzulların erimesi neye yol açar?','Deniz seviyesinin yükselmesine',('Deniz seviyesinin düşmesine','Eriyen su denize akar; su azalmaz, artar.'),('Ozon tabakasının kalınlaşmasına','Buzulla ozon arasında böyle bir bağ yoktur.'),'Evet: eriyen su denizlere karışır.')),
P(B4_,'Sürdürülebilir yaşam ne demek?',[
 a('Bir bahçen var. Bütün meyveyi toplayıp ağacı da kesersen bu yıl çok yersin, seneye aç kalırsın.'),
 a('Bugünün ihtiyacını karşılarken **gelecek kuşakların** hakkını da korumaya **sürdürülebilir yaşam** denir. Kuşak, aynı dönemde yaşayan insanlardır.'),
 a('Doğadan aldığımız ve kullandığımız şeylere **doğal kaynak** denir: su, toprak, orman, rüzgâr, petrol.'),
 a('Bazıları kendini kısa sürede yeniler: **yenilenebilir**. Bazıları milyonlarca yılda oluşur, biter: **yenilenemez**.',tablo([['güneş','kömür'],['rüzgâr','petrol'],['akarsu','doğal gaz'],['jeotermal','nükleer yakıt']],['yenilenebilir','yenilenemez'],(140,140))),
 a('Jeotermal, yer altındaki sıcak su ve buhardır. Türkiye’de de kullanılır.'),
 b('Ayırmak için sor.','Kullandıkça hemen yerine geliyor mu?','Evet: yenilenebilir (rüzgâr yine eser)','Hayır: yenilenemez (petrol yanar, biter)')],
 Q('Hangisi yenilenebilir enerji kaynağıdır?','Rüzgâr',('Petrol','Petrol milyonlarca yılda oluşur, kullandıkça azalır.'),('Doğal gaz','Adında “doğal” var ama fosil yakıttır, biter.'),'Evet: rüzgâr kullanınca tükenmez.'),
 [a('Kumbara ile harçlık gibi. Petrol kumbaradır: harcadıkça boşalır. Rüzgâr her gün gelen harçlıktır.')],
 Q('Sürdürülebilir balıkçılık için hangisi uygundur?','Üreme döneminde avlanmamak',('Yavru balıkları da toplamak','Yavrular büyüyemezse ileride balık kalmaz.'),('Gölde ne varsa bir yılda avlamak','Gelecek yıl için balık kalmaz.'),'Evet: balıklar çoğalabilirse kaynak sürer.')),
P(B4_,'Tasarruf: aynı iş, daha az kaynak',[
 a('**Tasarruf**, hiç kullanmamak değil, **boşa harcamamaktır**. Aynı işi daha az su ve enerjiyle yapmaktır.'),
 b('Dişini fırçalarken musluk açık kalsın. Musluk dakikada 6 litre akıtsın.','2 dakika × 6 = 12 litre boşa gider','günde iki kez: 24 litre','30 günde: 24 × 30 = 720 litre'),
 a('Elektrik için: gereksiz ışığı kapatmak, tasarruflu ampul, enerji sınıfı iyi olan araç seçmek. Isı için: evi yalıtmak.'),
 a('Elektriğin bir bölümü fosil yakıtlardan üretilir. Az elektrik harcamak **havaya daha az karbondioksit** verilmesini de sağlar.'),
 a('**Ekolojik ayak izi**, bir insanın tükettiklerini üretmek ve atıklarını gidermek için gereken doğa alanıdır. Çok tüketenin ayak izi büyüktür.',S(104,"<ellipse class='c-dolu2' cx='84' cy='46' rx='54' ry='30'/>","<ellipse class='c-dolu3' cx='240' cy='46' rx='26' ry='15'/>",T(84,51,'çok tüketim',13),T(240,50,'az',13),T(84,96,'büyük ayak izi',13),T(240,96,'küçük ayak izi',13)))],
 Q('Hangisi ekolojik ayak izini küçültür?','Kısa yolları yürümek',('Kısa yola arabayla gitmek','Araba yakıt harcar, ayak izi büyür.'),('Kullanılmayan odada ışığı açık bırakmak','Boşa harcanan enerji ayak izini büyütür.'),'Evet: yakıt harcanmaz, ayak izi küçülür.'),
 [a('Altı delik kovayla su taşımak gibi. Daha çok su taşımak yerine deliği kapat. Tasarruf, deliği kapatmaktır.')],
 Q('Damlatan musluk günde 20 litre su kaybettiriyor. 30 günde kaç litre boşa gider?','600',('50','Toplanmış. Her gün 20 litre: 30 kez 20.'),('60','Sıfırlardan biri eksik kalmış: 30 × 20’yi yeniden yap.'),'Evet: 30 × 20 = 600 litre.')),
P(B4_,'Geri dönüşüm: çöp değil ham madde',[
 a('Cam şişe çöpe giderse doğada çok uzun yıllar kalır. Geri dönüşüm kutusuna giderse eritilip yeniden cam olur.'),
 a('Kullanılmış maddelerin işlenip **yeniden ham madde ya da ürün** hâline getirilmesine **geri dönüşüm** denir.'),
 a('Geri dönüştürülebilenler: **kâğıt, cam, plastik, metal**. Pil ve elektronik atıklar da ayrı toplanır, çünkü zehirli maddeler içerir.',S(104,*[kutu(44+i*78,34,s_,c_,68,36) for i,(s_,c_) in enumerate((('kâğıt','c-dolu'),('cam','c-dolu3'),('plastik','c-dolu2'),('metal','c-dolu')))],kutu(160,84,'atık pil: ayrı kutu','c-dolu2',150))),
 b('Ne kazandırır?','ham madde az kullanılır','enerji çoğunlukla azalır','çöp alanı küçülür','ağaç, maden korunur'),
 a('**Yeniden kullanım** farklıdır: cam kavanozu yıkayıp turşu kurarsan şeklini değiştirmeden bir daha kullanmış olursun. İşleme gerekmez.'),
 a('Yemek artıkları ve kabuklar da işe yarar: ayrıştırıcılar onları gübreye (**kompost**) çevirir. Sıralama şu: önce az tüket, sonra yeniden kullan, sonra geri dönüştür.')],
 Q('Hangisi geri dönüşümdür?','Eski gazeteden yeni kâğıt yapılması',('Kavanoza düğme konması','Kavanoz işlenmeden kullanılmış; bu yeniden kullanım.'),('Gazetenin sobada yakılması','Yakınca yeni ürün oluşmaz, havaya gaz karışır.'),'Evet: atık işlenip yeni ürüne dönmüş.'),
 [a('Eski kazağı küçük kardeşine vermek yeniden kullanımdır. Söküp ipinden atkı örmek geri dönüşüme benzer: önce ham maddeye dönmüştür.')],
 Q('Biten pil nereye atılmalıdır?','Atık pil kutusuna',('Sebze artıklarının yanına','Pildeki zehirli maddeler toprağa ve suya karışabilir.'),('Cam kutusuna','Pil cam değildir; ayrı toplanması gerekir.'),'Evet: zehirli madde içerdiği için ayrı toplanır.')),
P(B5_,'Hepsi birlikte: soruya nereden başlarım?',[
 a('Önce sor: Soru **hangi madde** hakkında? Su mu, karbon mu, oksijen mi, azot mu? Sonra: madde **nereden nereye** gidiyor?'),
 a('Bir bölgede bir yılda havaya verilen ve havadan alınan karbondioksit şöyle olsun:',tablo([['fotosentez','alınan','90 ton'],['solunum','verilen','50 ton'],['ayrıştırma','verilen','35 ton'],['yakıt','verilen','15 ton']],['olay','yön','miktar'],(110,90,90))),
 b('Hesaplayalım.','verilen: 50 + 35 + 15 = 100 ton','alınan: 90 ton','fark: 100 − 90 = 10 ton artış'),
 b('Yakıt hiç yakılmasaydı?','verilen: 50 + 35 = 85 ton','alınan: 90 ton','havadaki karbondioksit 5 ton azalırdı'),
 a('Bu örnekte doğal olaylar havadakini azaltırken, yakıtın eklediği miktar sonucu artışa çeviriyor.'),
 a('Tablo ya da grafik sorusunda **yalnız gördüğünü** söyle. Bu tabloda ozon yok; ozonla ilgili bir yargı doğru bile olsa bu tablodan çıkarılamaz.'),
 a('Şıklarda iki tuzağa bak: ozon incelmesini küresel ısınmayla karıştıran cümle ve “bitki azotu yaprağıyla havadan alır” diyen cümle.')],
 Q('Bir bölgede fotosentez 60 ton CO₂ alıyor; solunum, ayrıştırma ve yanma toplam 70 ton veriyor. Havadaki CO₂ ne olur?','10 ton artar',('10 ton azalır','Verilen, alınandan büyük; havada birikir.'),('130 ton artar','İkisi toplanmış; biri alıyor, öteki veriyor. Farkı bul.'),'Evet: 70 − 60 = 10 ton artış.'),
 [b('Cüzdan hesabı gibi.','giren para: havaya verilen','çıkan para: havadan alınan','giren çoksa cüzdan kabarır')],
 Q('Aynı bölgede ağaçlandırma yapılırsa hangi miktar artar?','Fotosentezle alınan CO₂',('Yakıttan çıkan CO₂','Ağaç dikmek yakıt yakmaz.'),('Havadaki azot oranı','Ağaçlandırmanın doğrudan etkisi karbondioksit üzerinedir.'),'Evet: daha çok yaprak, daha çok fotosentez.')),
]

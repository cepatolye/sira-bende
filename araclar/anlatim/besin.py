from ortak import *
B1_,B2_,B3_,B4_,B5_='Kim nasıl beslenir?','Zincir ve enerji','Fotosentez','Solunum','Son adımlar'
_n=[0]
def Q(kok,d,y1,y2,evet,sekil=None):
    i=[1,0,2,2,1,0][_n[0]%6];_n[0]+=1;s=[y1[0],y2[0]];s.insert(i,d);return q(kok,s,i,[y1[1],y2[1]],evet,sekil)
def ok(x,y,X,Y,c='c-cizgi',u=7):
    g=math.atan2(Y-y,X-x);h=[(X-u*math.cos(g+t),Y-u*math.sin(g+t)) for t in(.5,-.5)]
    return L(x,y,X,Y,c)+f"<polyline class='{c}' points='{h[0][0]:.1f},{h[0][1]:.1f} {X:g},{Y:g} {h[1][0]:.1f},{h[1][1]:.1f}'/>"
def kutu(x,y,s,c='c-dolu',w=68,h=30):return R(x-w/2,y-h/2,w,h,c)+T(x,y+5,s,13)
def zincir(ad,alt=None):
    n=len(ad);w=(308-(n-1)*20)/n;o=[]
    for i,s in enumerate(ad):
        x=6+i*(w+20);o+=[R(x,10,w,34,'c-dolu3' if i==0 else 'c-dolu'),*([T(x+w/2,32,s,13)] if '|' not in s else [T(x+w/2,24+j*15,z,12) for j,z in enumerate(s.split('|'))])]
        if i<n-1:o.append(ok(x+w+2,27,x+w+18,27))
        if alt:o+=[T(x+w/2,62+j*15,z,12) for j,z in enumerate(alt[i].split('|'))]
    return S(88 if alt and any('|' in z for z in alt) else 70 if alt else 54,*o)
def piramit(kat,yan=None,h=36):
    """kat: aşağıdan yukarıya adlar; yan: (yukarı ok yazısı, aşağı ok yazısı)"""
    n=len(kat);cx=132 if yan else 160;W=232;H=n*h;g=lambda y:W*(1-y/(H+26));o=[]
    for i,s in enumerate(kat):
        a_,b_=g(i*h)/2,g((i+1)*h)/2;y=10+H-i*h
        o+=[f"<polygon class='{'c-dolu3' if i==0 else 'c-dolu'}' points='{cx-a_:.1f},{y} {cx+a_:.1f},{y} {cx+b_:.1f},{y-h} {cx-b_:.1f},{y-h}'/>",T(cx,y-h/2+5,s,13 if i<n-1 else 12)]
    if yan:o+=[ok(262,H,262,20,'c-vurgu'),*[T(272,H/2+4+j*15,z,12,a='start') for j,z in enumerate(yan.split('|'))]]
    return S(H+22,*o)
def egri(tur,xl,yl='fotosentez hızı',et=()):
    d={'doy':'M50 150 L130 72 Q148 54 176 54 L290 54','tepe':'M50 140 Q120 118 160 62 Q178 40 196 62 Q222 104 236 150','iki':'M50 150 L120 100 Q134 90 156 90 L290 90'}
    o=[L(50,20,50,150),L(50,150,304,150),T(6,14,yl,12,a='start'),T(306,168,xl,12,a='end')]
    for t in tur:o.append(f"<path class='{'c-cizgi' if t=='iki' else 'c-vurgu'}' d='{d[t]}'/>")
    return S(176,*o,*[T(*e) for e in et])
def olay(ust,sol,ad,sag,yer):
    return S(128,R(112,36,96,54,'c-dolu3'),T(160,60,ad,13),T(160,78,yer,12),*[ok(82,46+i*32,110,46+i*32)+T(78,50+i*32,s,13,a='end') for i,s in enumerate(sol)],*[ok(210,46+i*32,238,46+i*32)+T(242,50+i*32,s,13,a='start') for i,s in enumerate(sag)],*([ok(160,20,160,34)+T(160,14,ust,13)] if ust and ust[0]!='-' else [ok(160,92,160,108)+T(160,122,ust[1:],13)] if ust else []))
FOTO=olay('ışık enerjisi',['karbondioksit','su'],'fotosentez',['besin','oksijen'],'kloroplast')
SOL=olay('-enerji (ATP)',['besin','oksijen'],'solunum',['karbondioksit','su'],'mitokondri')
parca=[
P(B1_,'Üretici: besinini kendi yapan',[
 a('Sen acıkınca mutfağa gidersin. Bahçedeki domates fidesi bir yere gitmez, ağzı da yoktur. Peki nasıl büyür?'),
 a('Fide **kendi besinini kendisi yapar**. Bunun için Güneş ışığını kullanır. Böyle canlılara **üretici** denir.'),
 a('Üreticiler: yeşil bitkiler, su yosunları (algler) ve kendi besinini yapabilen bazı bakteriler.',S(98,kutu(60,30,'Güneş','c-dolu2'),ok(98,30,140,30),kutu(186,30,'üretici','c-dolu3',86),T(119,20,'ışık',12),T(186,64,'bitki, su yosunu,',13),T(186,82,'bazı bakteriler',13))),
 a('**Enerji**, canlının büyümesi, hareket etmesi, ısınması için gerekendir. Besinlerdeki enerjinin ilk kaynağı çoğunlukla **Güneş**’tir.'),
 a('Dikkat: mantar bitkiye benzer ama üretici **değildir**. Kendi besinini yapamaz.')],
 Q('Hangisi üreticidir?','Su yosunu',('Şapkalı mantar','Bitkiye benzer ama kendi besinini yapamaz.'),('Çekirge','Çekirge ot yer; besinini hazır alır.'),'Evet: su yosunu ışıkla kendi besinini yapar.'),
 [a('Evde yemeği pişiren ve hazır yiyen vardır. Üretici, mutfağı içinde olan canlıdır; ocağı da Güneş’tir.')],
 Q('Yonca neden üreticidir?','Kendi besinini yaptığı için',('Hareket etmediği için','Hareketsizlik yetmez; mantar da yer değiştirmez ama üretici değildir.'),('Topraktan hazır besin aldığı için','Kök, su ve mineral alır; besini yaprak yapar.'),'Evet: ışıkla besinini kendi üretir.')),
P(B1_,'Tüketici: hazır besin yiyen',[
 a('Koyun ot yer, kurt koyun yer. İkisi de besinini kendisi yapamaz, başka canlılardan alır. Bunlara **tüketici** denir.'),
 a('Yalnız bitkisel besin yiyenlere **otçul** denir: koyun, tavşan, çekirge.'),
 a('Hayvansal besinle beslenenlere **etçil** denir: kurt, yılan, kartal.'),
 a('Hem bitkisel hem hayvansal besin yiyenlere **hepçil** denir: insan, ayı, karga.',tablo([['otçul','bitki','koyun, tavşan'],['etçil','hayvan','kurt, yılan'],['hepçil','ikisi de','insan, ayı']],['ad','ne yer','örnek'],(80,90,130))),
 b('Bir canlıyı yerleştirelim: serçe.','tohum yer: bitkisel','böcek de yer: hayvansal','ikisi de var: hepçil')],
 Q('Ayı hem balık hem böğürtlen yer. Ayı nasıl beslenir?','Hepçil',('Etçil','Yalnız balık yeseydi doğru olurdu. Böğürtlen de yiyor.'),('Otçul','Yalnız böğürtlen yeseydi doğru olurdu.'),'Evet: ikisini de yiyen hepçildir.'),
 [b('Tabağa bak.','tabakta yalnız bitki: otçul','tabakta yalnız hayvan: etçil','ikisi birden: hepçil')],
 Q('Besinini başka canlılardan hazır alan canlılara ne denir?','Tüketici',('Üretici','Üretici besinini kendisi yapar.'),('Klorofil','Klorofil bir canlı değil, yapraktaki yeşil maddedir.'),'Evet: tüketiciler besini hazır alır.')),
P(B1_,'Ayrıştırıcı: doğanın temizlikçisi',[
 a('Ormana her yıl binlerce yaprak düşer, hayvanlar ölür. Neden dağ gibi birikmez?'),
 a('Çünkü bazı canlılar ölü bitki ve hayvanları, dışkıları **parçalar**. Bunlara **ayrıştırıcı** (çürükçül) denir.'),
 a('Ayrıştırıcılar: **bazı bakteriler** ve **mantarların çoğu**. Çoğunu gözle göremeyiz.'),
 a('Parçalanan maddeler toprağa mineral olarak döner. Bitki bu mineralleri kökleriyle alır.',S(134,kutu(80,24,'ölü yaprak','c-dolu2',92),ok(128,24,184,24),kutu(236,24,'ayrıştırıcı','c-dolu',96),ok(236,42,236,86),kutu(236,104,'toprakta mineral','c-dolu2',124),ok(172,104,122,104),kutu(80,104,'bitki','c-dolu3',76),ok(80,86,80,42))),
 a('Ayrıştırıcılar her halkadaki ölü canlıyla beslenir. Bu yüzden besin zincirinin **her basamağında** iş görürler.')],
 Q('Bütün ayrıştırıcılar yok olsa ilk ne beklenir?','Ölü bitki ve hayvanlar birikir',('Toprak minerallerle dolar','Mineralleri toprağa geri kazandıran ayrıştırıcılardır; onlar yoksa mineral azalır.'),('Hiçbir şey değişmez','Parçalama işini yapan kalmaz. Yapraklara ne olur?'),'Evet: atıklar parçalanamaz, birikir.'),
 [a('Sökülen bir kazağın ipiyle yeni kazak örülür. Ayrıştırıcı kazağı söken, bitki ise ipi yeniden kullanan gibidir.')],
 Q('Bayat ekmekte üreyen küf ne yapar?','Ekmeği parçalayarak beslenir',('Işıkla kendi besinini yapar','Küf bir mantardır; üretici değildir.'),('Ekmeği taze tutar','Küf ekmeği bozar, parçalar.'),'Evet: küf mantarı bir ayrıştırıcıdır.')),
P(B2_,'Besin zinciri ve okun yönü',[
 a('Çekirge otu yer, kurbağa çekirgeyi, yılan kurbağayı. Canlıların beslenme sırasını gösteren bu dizilişe **besin zinciri** denir.',zincir(['ot','çekirge','kurbağa','yılan'])),
 a('Ok, “yer” demek değildir. Ok **besinin ve enerjinin gittiği yönü** gösterir: ottan çekirgeye.'),
 a('Zincir **üreticiyle** başlar. Sonra gelenler tüketicidir ve sırayla adlandırılır.',zincir(['ot','çekirge','kurbağa','yılan'],['üretici','birincil|tüketici','ikincil|tüketici','üçüncül|tüketici'])),
 b('Sırayı karıştırma.','1. halka: üretici','2. halka: birincil tüketici, otla beslenir','3. halka: ikincil tüketici, birincil tüketiciyi yer'),
 a('Bir canlı birden çok şey yediği için zincirler birbirine karışır. İç içe geçmiş zincirlere **besin ağı** denir.')],
 Q('Buğday → fare → baykuş zincirinde birincil tüketici hangisidir?','Fare',('Buğday','Buğday üreticidir; zincir onunla başlar.'),('Baykuş','Baykuş fareyi yer; ikincil tüketicidir.'),'Evet: üreticiyi yiyen ilk tüketici fare.'),
 [a('Ok, tabaktaki yemeğin gittiği yeri gösterir. Yemek ottan çekirgenin midesine gider: ot → çekirge.')],
 Q('“Havuç → tavşan” okunun anlamı nedir?','Besin ve enerji havuçtan tavşana geçer',('Havuç tavşanı yer','Ok “yer” anlamına gelmez; enerjinin gittiği yönü gösterir.'),('Enerji tavşandan havuca geçer','Okun ucu nereyi gösteriyor? Enerji oraya gider.'),'Evet: ok enerjinin gittiği canlıyı gösterir.')),
P(B2_,'Bir halka azalırsa ne olur?',[
 a('Köyde yılanlar azalınca fareler çoğaldı, ambardaki buğday azaldı. Tek değişiklik bütün zinciri etkiledi.'),
 a('Bir canlı azalınca iki şeye bak: onu **yiyen** ve onun **yediği**.',zincir(['buğday','fare','yılan','kartal'])),
 b('Yılan azalsın.','fareyi yiyen azaldı: fare artar','fare çok yer: buğday azalır','kartalın besini azaldı: kartal azalır'),
 a('Kısa kural: bir canlı azalınca **yediği artar**, **onu yiyen azalır**. Artınca tersi olur.'),
 a('Bu, ilk anda beklenen sonuçtur. Besin ağında başka besin bulan canlı daha az etkilenebilir. Soruda “öncelikle” yazıyorsa ilk etkiyi ararsın.')],
 Q('Ot → çekirge → kurbağa zincirinde kurbağalar azalırsa çekirge sayısı öncelikle ne olur?','Artar',('Azalır','Çekirgeyi yiyen azaldı; çekirge daha rahat çoğalır.'),('Değişmez','Zincirdeki canlılar birbirine bağlıdır.'),'Evet: avcısı azalan çekirge çoğalır.'),
 [a('Kedi evden gidince farelere gün doğar. Fare çoğalınca da kilerdeki peynir azalır.')],
 Q('Aynı zincirde çekirgeler ilaçlanıp azalırsa kurbağalar öncelikle ne olur?','Azalır',('Artar','Kurbağanın besini azaldı; besini azalan canlı çoğalamaz.'),('Ota dönüşür','Canlı türü böyle değişmez; besini azalan canlının sayısına bak.'),'Evet: besini azalan kurbağa azalır.')),
P(B2_,'Enerji yolda azalır',[
 a('Bir inek yılda tonlarca ot yer ama o kadar büyümez. Yediği otun enerjisi nereye gider?'),
 a('Enerjinin çoğunu yürürken, ısınırken, yaşarken **harcar**; bir kısmı ısı olarak çevreye yayılır. Yenmeyen, sindirilmeyen kısımlar da kalır.'),
 a('Bir sonraki halkaya enerjinin yaklaşık **onda biri**, yani **%10**’u geçer. Onda bir, 10 eşit parçanın 1 tanesidir.',zincir(['ot','çekirge','kurbağa','yılan'],['10.000 J','1000 J','100 J','10 J'])),
 b('Birlikte hesaplayalım. Üreticide 50.000 J enerji var.','birincil tüketici: 50.000 ÷ 10 = 5000 J','ikincil tüketici: 5000 ÷ 10 = 500 J','üçüncül tüketici: 500 ÷ 10 = 50 J'),
 a('Demek ki enerji **üreticide en çok**, son tüketicide **en azdır**. Enerji zincirde geri dönmez, tek yönde akar.')],
 Q('Üreticide 20.000 J enerji varsa birincil tüketiciye yaklaşık kaç J aktarılır?','2000',('20.000','Hepsi geçmez; çoğu harcanır ya da ısı olarak yayılır.'),('200','İki kez 10’a bölünmüş; bu ikincil tüketiciye geçen miktar.'),'Evet: 20.000 ÷ 10 = 2000 J.'),
 [a('Kovayla su taşıyorsun ama kova delik. Her elden ele geçişte suyun onda dokuzu dökülüyor, onda biri kalıyor.')],
 Q('Enerji aktarımı neden her halkada azalır?','Canlılar enerjinin çoğunu yaşarken harcar',('Enerji havada yok olur','Enerji yok olmaz; harcanır ve ısı olarak yayılır.'),('Büyük hayvanlar enerji kullanmaz','Bütün canlılar enerji kullanır.'),'Evet: harcanan enerji sonraki halkaya geçmez.')),
P(B2_,'Enerji piramidi',[
 a('Zinciri dik koy: üreticiler en altta, son tüketici en üstte. Çıkan üçgene **enerji piramidi** (besin piramidi) denir.',piramit(['üretici','birincil tüketici','ikincil','üçüncül'])),
 a('Taban geniştir çünkü enerji en çok üreticidedir. Yukarı çıkıldıkça katlar daralır: **enerji azalır**.'),
 a('Yukarı doğru çoğunlukla **birey sayısı** da azalır. Tarlada milyonlarca ot, binlerce çekirge, birkaç kartal vardır.'),
 a('**Biyokütle**, bir basamaktaki canlıların toplam kütlesidir. O da yukarı doğru çoğunlukla azalır.'),
 b('Yukarı çıkarken ne azalır?','aktarılan enerji','birey sayısı, çoğunlukla','biyokütle, çoğunlukla'),
 a('Yukarı doğru artan bir şey de var. Bir sonraki parçada onu göreceğiz.')],
 Q('Enerji piramidinin en altında kimler bulunur?','Üreticiler',('Etçiller','Etçiller üst katlarda, enerjinin az olduğu yerdedir.'),('Otçullar','Otçullar ikinci kattadır; onların da yediği bir şey var.'),'Evet: en çok enerji üreticidedir.'),
 [a('Pazardaki paran gibi: maaş günü çok, her alışverişten sonra biraz daha az. Piramidin tabanı maaş günüdür.')],
 Q('Piramitte aşağıdan yukarı çıkıldıkça aktarılan enerji ne olur?','Azalır',('Artar','Canlının büyük olması değil, ona ulaşan enerji önemli; o küçülür.'),('Aynı kalır','Her basamakta yaklaşık onda biri geçer.'),'Evet: her katta yaklaşık onda bire iner.')),
P(B2_,'Biyolojik birikim: zehir yukarı çıkar',[
 a('Tarım ilacı ya da cıva gibi bazı zehirli maddeler vücutta **parçalanamaz** ve kolay atılamaz. Canlının dokularında birikir.'),
 a('Çekirge ilaçlı otu yer, zehir çekirgede kalır. Kurbağa çok çekirge yer: hepsinin zehri kurbağada toplanır.'),
 a('Zararlı maddelerin zincirde yukarı doğru **artarak** birikmesine **biyolojik birikim** denir.',piramit(['üretici: en az','birincil','ikincil','en çok'],'zehirli|madde|artar')),
 b('Küçük bir hesap.','her çekirgede 1 birim zehir olsun','kurbağa 10 çekirge yesin: 10 birim','yılan 5 kurbağa yesin: 50 birim'),
 a('Enerji yukarı doğru azalır, biyolojik birikim yukarı doğru **artar**. İkisi ters yöndedir. Sınavda en çok bu ikisi karıştırılır.')],
 Q('Yosun → küçük balık → büyük balık → martı zincirinde cıva en çok nerede birikir?','Martıda',('Yosunda','Yosunda enerji en çoktur; zehir ise yukarı doğru artar.'),('Küçük balıkta','Büyük balık çok sayıda küçük balık yer; zehir onda daha çok toplanır.'),'Evet: son halkada birikim en çoktur.'),
 [a('Elma kasalarını düşün: her elmada bir etiket. Elmayı yersin ama etiketi atamazsın, cebinde kalır. Çok elma yiyenin cebi etiketle dolar.')],
 Q('Zincirde yukarı doğru hangisi artar?','Dokulardaki zehirli madde',('Aktarılan enerji','Enerji her halkada yaklaşık onda bire iner.'),('Biyokütle','Biyokütle yukarı doğru çoğunlukla azalır.'),'Evet: parçalanamayan madde birikerek artar.')),
P(B3_,'Fotosentez: bitkinin mutfağı',[
 a('Üretici besinini nasıl yapıyor? Bir yemek tarifi gibi bakalım: malzeme, ocak, çıkan yemek.'),
 a('Malzeme iki tane: havadan **karbondioksit**, topraktan **su**. Karbondioksit, nefes verirken çıkardığımız gazdır.'),
 a('Ocak: **ışık enerjisi**. Bitki bu enerjiyi yaptığı besinin içine depolar.'),
 a('Çıkan iki şey var: **besin** (şeker, yani glikoz) ve **oksijen**. Bu olaya **fotosentez** denir.',FOTO),
 a('Fotosentez **klorofil** denen yeşil maddeyle olur. Bitkide klorofil, hücrenin **kloroplast** adlı parçasındadır.'),
 b('Tek satırda yazalım.','karbondioksit + su','ışık ve klorofil varken','besin + oksijen')],
 Q('Fotosentezde bitki dışarıdan hangilerini alır?','Karbondioksit ve su',('Oksijen ve besin','Bunlar fotosentezin sonunda oluşur.'),('Oksijen ve su','Su doğru; alınan gaz oksijen değil, karbondioksittir.'),'Evet: malzemeler karbondioksit ve su.'),
 [a('Yaprağı bir fırın say. Kapıdan karbondioksit ve su girer, fırını ışık yakar, tepside şeker çıkar, bacadan oksijen çıkar.')],
 Q('Fotosentezde hangi gaz açığa çıkar?','Oksijen',('Karbondioksit','Karbondioksit kullanılan gazdır.'),('Azot','Azot havada çok bulunur ama fotosentezde kullanılmaz, çıkmaz.'),'Evet: soluduğumuz oksijenin kaynağı fotosentezdir.')),
P(B3_,'Işık ve karbondioksit artarsa',[
 a('Bitkinin bir dakikada yaptığı besin miktarına **fotosentez hızı** diyelim. Bu hız koşullara göre değişir.'),
 a('Işık artınca fotosentez hızlanır. Ama bir yerden sonra artık hızlanmaz, **sabit** kalır.',egri(['doy'],'ışık şiddeti',et=[(228,44,'artık değişmiyor',13)])),
 a('Neden? Fırın en yüksek hızına ulaşmıştır; ocağı daha da açsan yemek daha çabuk çıkmaz. Başka bir malzeme eksiktir.'),
 a('**Karbondioksit miktarı** ve **su** için de benzer: arttıkça hız artar, sonra sabitlenir.'),
 a('İki özdeş bitkiden K’ye daha çok karbondioksit verelim. İkisi de sabitlenir ama K daha yüksekte. L’yi sınırlayan ışık değil, **karbondioksidin azlığıdır**.',egri(['doy','iki'],'ışık şiddeti',et=[(278,46,'K',14),(278,108,'L',14)])),
 b('Grafiği okuyalım.','çizgi çıkıyor: ışık arttıkça hız artıyor','çizgi düz: ışık artıyor, hız aynı','düz olması fotosentez durdu demek değildir')],
 Q('Işık şiddeti artıyor ama fotosentez hızı artık değişmiyor. Ne söylenir?','Fotosentez sabit hızla sürüyor',('Fotosentez durmuştur','Durmuş olsaydı hız sıfır olurdu. Çizgi yüksekte ve düz.'),('Hız azalmaktadır','Azalsaydı çizgi aşağı inerdi.'),'Evet: düz çizgi, aynı hız demektir.'),
 [a('Çeşmenin altına kova koydun. Musluğu açtıkça kova çabuk dolar. Musluk sonuna kadar açılınca vanayı zorlasan da akış aynıdır; ama su akmaya devam eder.')],
 Q('Seraya biraz karbondioksit verilmesi bitkileri neden hızlı büyütebilir?','Fotosentez hızını artırabildiği için',('Bitkiler karbondioksidi besin olarak yediği için','Karbondioksit besin değil, besin yapımının malzemesidir.'),('Karbondioksit bitkiyi suladığı için','Su ayrı bir malzemedir.'),'Evet: malzeme artınca üretim, belli bir sınıra kadar artar.')),
P(B3_,'Sıcaklık ve ışığın rengi',[
 a('Sıcaklık farklı davranır. Çok soğukta fotosentez yavaştır. Isındıkça hızlanır, en uygun sıcaklıkta tepeye çıkar.',egri(['tepe'],'sıcaklık',et=[(176,34,'en uygun',13)])),
 a('Daha da ısınırsa hız **düşer**, çünkü bu işi yapan maddeler çok sıcakta bozulur. Çizgi bu yüzden tepe gibidir.'),
 a('Beyaz ışık birçok rengin karışımıdır. Bitki en çok **mor** ve **kırmızı** ışığı kullanır.'),
 a('**Yeşil** ışığı az kullanır; çoğunu geri yansıtır. Yaprağı yeşil görmemizin nedeni de budur.',S(146,*[R(48+i*92,134-v,60,v,c,0)+T(78+i*92,126-v,s,13) for i,(v,s,c) in enumerate(((84,'mor','c-dolu'),(22,'yeşil','c-dolu3'),(78,'kırmızı','c-dolu2')))],L(30,134,300,134),T(160,14,'fotosentez hızı (yaklaşık karşılaştırma)',12))),
 b('Deneyle sınayalım: üç özdeş bitki, üç renk ışık.','değiştirdiğim: ışığın rengi (bağımsız)','ölçtüğüm: çıkan oksijen (bağımlı)','aynı tuttuğum: su, sıcaklık, karbondioksit')],
 Q('Yeşil bir bitki hangi ışıkta en yavaş fotosentez yapar?','Yeşil',('Kırmızı','Kırmızı ışık iyi kullanılır; hız yüksektir.'),('Mor','Mor ışık da iyi kullanılır.'),'Evet: yeşil ışığın çoğu geri yansıtılır.'),
 [a('Yemekten kalan tabağa bak: sevilen yenmiş, sevilmeyen tabakta kalmış. Yaprak yeşili “yemez”, geri bırakır; biz de o yeşili görürüz.')],
 Q('En uygun sıcaklık aşılırsa fotosentez hızı ne olur?','Azalır',('Artmaya devam eder','Çok sıcakta fotosentezi yürüten maddeler bozulur.'),('Hep aynı kalır','Sabit kalan, ışık şiddeti grafiğiydi. Sıcaklıkta tepe var.'),'Evet: tepeden sonra çizgi aşağı iner.')),
P(B4_,'Oksijenli solunum: besinden enerji',[
 a('Ekmek yedin. Ekmekteki enerji kasına nasıl ulaşır? Besin, hücrelerinde parçalanır ve enerjisi açığa çıkar. Buna **solunum** denir.'),
 a('Nefes almak ile aynı şey değildir. Nefes, oksijeni içeri taşır; solunum hücrenin **içinde** olur.'),
 a('**Oksijenli solunumda** besin oksijenle parçalanır. Karbondioksit, su ve bol **enerji** çıkar.',SOL),
 a('Çıkan enerji, **ATP** denen küçük enerji paketlerinde tutulur. Hücre bu enerjiyi harcar.'),
 a('Hayvan ve bitki hücrelerinde oksijenli solunum büyük ölçüde **mitokondri** adlı parçada tamamlanır. Bazı bakterilerin mitokondrisi yoktur ama onlar da oksijenli solunum yapabilir.'),
 b('Tek satırda:','besin + oksijen','karbondioksit + su + enerji')],
 Q('Oksijenli solunumda hangisi açığa çıkar?','Enerji',('Işık','Işık fotosentezde kullanılır; solunumda çıkmaz.'),('Oksijen','Oksijen burada kullanılan gazdır.'),'Evet: amaç besindeki enerjiyi açığa çıkarmak.'),
 [a('Odun sobada oksijenle yanar; ısı, karbondioksit ve su buharı çıkar. Hücrede de benzer bir şey olur ama alevsiz ve yavaş yavaş.')],
 Q('Oksijenli solunumda hangi ikisi kullanılır?','Besin ve oksijen',('Karbondioksit ve su','Bunlar solunumun sonunda oluşur.'),('Işık ve klorofil','Bunlar fotosentez için gereklidir.'),'Evet: besin oksijenle parçalanır.')),
P(B4_,'Oksijensiz solunum: az enerji',[
 a('Hamuru yoğurup ılık yerde bekletirsin, kabarır. İçindeki **maya** besini oksijen kullanmadan parçalar ve gaz çıkarır.'),
 a('Oksijen kullanmadan enerji elde etmeye **oksijensiz solunum** denir. Besin tam parçalanmaz, bu yüzden **az enerji** çıkar.'),
 a('Maya hücreleri **etil alkol ve karbondioksit** oluşturur. Hamuru kabartan bu karbondioksittir.'),
 a('Çok hızlı koşunca kaslarına yeterince oksijen yetişemez. Kas hücreleri oksijensiz solunuma da başvurur; **laktik asit** oluşur.',tablo([['oksijen','kullanılır','kullanılmaz'],['enerji','çok','az'],['oluşan','CO₂ + su','etil alkol + CO₂'],['','','ya da laktik asit']],['','oksijenli','oksijensiz'],(74,100,136))),
 b('Hangisi olduğunu nasıl anlarım?','maya, hamur: etil alkol + karbondioksit','çok yorulan kas: laktik asit','laktik asitte karbondioksit çıkmaz'),
 a('Yoğurt yapan bakteriler de laktik asit oluşturur; yoğurdun ekşiliği bundandır.')],
 Q('Mayalı hamurun kabarmasını sağlayan nedir?','Karbondioksit gazı',('Oksijen gazı','Maya burada oksijen çıkarmaz.'),('Laktik asit','Laktik asit kasta ve yoğurtta oluşur; gaz değildir.'),'Evet: çıkan karbondioksit hamuru şişirir.'),
 [a('Oksijenli solunum cevizi kırıp içini tamamen yemek gibidir. Oksijensizde cevizin çoğu kabukta kalır; kazandığın enerji azdır.')],
 Q('Oksijensiz solunum için hangisi doğrudur?','Oksijenliye göre az enerji sağlar',('Oksijenliye göre çok enerji sağlar','Besin tam parçalanmadığı için enerjinin çoğu içinde kalır.'),('Hiç enerji sağlamaz','Az da olsa enerji çıkar; maya bununla yaşar.'),'Evet: besin tam parçalanmaz, enerji azdır.')),
P(B4_,'Bitki gece ne yapar?',[
 a('“Bitkiler gündüz fotosentez, gece solunum yapar” sözünü duymuşsundur. Bu söz **eksiktir**.'),
 a('Bitki de canlıdır, her an enerji ister. Bu yüzden **solunumu gece gündüz sürer**.'),
 a('Fotosentez için ise ışık gerekir: **yalnız ışık varken** olur. Lamba ışığı da işe yarar.',tablo([['fotosentez','var','yok'],['solunum','var','var']],['','ışıkta','karanlıkta'],(110,90,100))),
 a('Güçlü ışıkta fotosentez solunumdan hızlıdır. Bitki o zaman dışarıya **oksijen** verir, karbondioksit alır.'),
 a('Karanlıkta yalnız solunum vardır: bitki **oksijen alır, karbondioksit verir**.'),
 b('Kapalı kavanozda bir bitki düşün.','güçlü ışıkta: karbondioksit azalır, oksijen artar','karanlıkta: karbondioksit artar, oksijen azalır')],
 Q('Yeşil bitki ne zaman solunum yapar?','Gece ve gündüz',('Yalnız gece','Gündüz de enerjiye ihtiyacı var.'),('Yalnız gündüz','Yalnız ışıkta olan fotosentezdir.'),'Evet: solunum hiç durmaz.'),
 [a('Fırıncı düşün. Yalnız elektrik varken ekmek yapar (fotosentez). Ama günün her saatinde karnı acıkır, yer (solunum).')],
 Q('Karanlıktaki bitki hangi gazı dışarı verir?','Karbondioksit',('Oksijen','Oksijen fotosentezle çıkar; karanlıkta fotosentez yoktur.'),('Azot','Fotosentez de solunum da azot çıkarmaz.'),'Evet: karanlıkta yalnız solunum vardır.')),
P(B4_,'İki olay birbirini tamamlar',[
 a('Fotosentezin çıkardıklarına bak: besin ve oksijen. Solunumun kullandıklarına bak: besin ve oksijen. Biri ötekinin malzemesini hazırlar.',S(146,R(108,8,104,34,'c-dolu3'),T(160,30,'fotosentez',14),R(108,104,104,34),T(160,126,'solunum',14),"<path class='c-cizgi' d='M214 26 Q268 72 218 118'/>"+ok(226,111,216,120),"<path class='c-cizgi' d='M106 120 Q52 72 102 28'/>"+ok(94,35,104,26),T(250,68,'besin,',13,a='start'),T(250,84,'oksijen',13,a='start'),T(6,68,'karbon-',12,a='start')+T(6,83,'dioksit, su',12,a='start'))),
 b('Yan yana koyalım.','fotosentez: enerji depolanır','solunum: enerji açığa çıkar','fotosentez: yalnız klorofili olanlar','solunum: bütün canlılar'),
 a('Bütün canlılar solunum yapar ama hepsi **oksijenli** yapmaz. Kimi canlılar oksijensiz solunumla yaşar.'),
 a('Enerjinin yolu da belli oldu: ışık enerjisi önce **besindeki kimyasal enerjiye**, solunumla da canlının kullandığı enerjiye dönüşür.')],
 Q('Hangisi hem fotosentezde hem solunumda yer alır?','Su',('Klorofil','Klorofil yalnız fotosentezde görev alır.'),('Işık','Işık yalnız fotosentez için gereklidir.'),'Evet: fotosentezde kullanılır, oksijenli solunumda oluşur.'),
 [a('Biri paketler, öteki paketi açar. Fotosentez enerjiyi besine koyup kapağı kapatır; solunum kapağı açıp enerjiyi kullanır.')],
 Q('Besindeki enerji hangi olayla açığa çıkar?','Solunum',('Fotosentez','Fotosentez enerjiyi besine depolar.'),('Terleme','Terleme, su buharının dışarı verilmesidir.'),'Evet: solunum enerjiyi açığa çıkarır.')),
P(B5_,'Hepsi birlikte: soruya nereden başlarım?',[
 a('Göl kenarındaki bir köy düşün. Göle fabrikadan cıva karışıyor. Canlılar şöyle besleniyor:',zincir(['yosun','küçük|balık','büyük|balık','balıkçıl'])),
 b('Önce herkesi yerine koy.','yosun: üretici','küçük balık: birincil tüketici','büyük balık: ikincil tüketici','balıkçıl kuşu: üçüncül tüketici'),
 b('Sonra iki oku çiz.','enerji: sağa doğru azalır','cıva: sağa doğru artar'),
 b('Yosunda 80.000 J enerji varsa balıkçıla ne kalır?','küçük balık: 8000 J','büyük balık: 800 J','balıkçıl: 80 J'),
 a('Bir de deney gelsin: yosun ışıkta oksijen kabarcığı çıkarır. Karanlıkta kabarcık durur ama yosun **solunuma devam eder**.'),
 a('Soruya başlarken sor: Bu soru **beslenme sırasını** mı, **enerjiyi** mi, **birikimi** mi, yoksa **fotosentez ve solunumu** mu anlatıyor?')],
 Q('Bu göldeki köylülerin en çok hangisini yemekten kaçınması beklenir?','Büyük balık',('Küçük balık','Onda da cıva olabilir ama yukarı halkada daha çok birikir.'),('Yosun','Zincirin başında birikim en azdır.'),'Evet: yenen canlılardan en üstteki, en çok cıva taşır.'),
 [b('İki listeyi yan yana tut.','yukarı doğru azalan: enerji, sayı, biyokütle','yukarı doğru artan: zehirli madde')],
 Q('Aynı zincirde en çok enerji hangi canlı grubundadır?','Yosunlarda',('Balıkçıllarda','Son halkada enerji en azdır.'),('Büyük balıklarda','Oraya gelene kadar enerji iki kez onda bire iner.'),'Evet: enerji en çok üreticidedir.')),
]

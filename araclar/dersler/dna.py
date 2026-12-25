from ortak import *
d=Ders('dna','DNA kendini nasıl eşler?')
R={'A':'kirmizi','T':'mavi','G':'yesil','C':'turuncu'};E={'A':'T','T':'A','G':'C','C':'G'}
# Yatay zincir: harfler kutuda, kutular bir çizgiyle bağlı
def zincir(on,x,y,s,yon=1,r='yazi',ad=None):
    l=[cizgi(on+'c',x-12,y-17*yon,x+(len(s)-1)*34+12,y-17*yon,k=4,r=r)]
    for i,h in enumerate(s):
        l+=[dik(f'{on}k{i}',x+i*34-13,y-13,26,26,5,r=R[h],d='beyaz'),ort(f'{on}h{i}',x+i*34,y,h,24,R[h])]
    return l
def kim(on,s):return ' '.join([on+'c']+[f'{on}k{i} {on}h{i}' for i in range(len(s))])
s=d.sahne('Her harfin bir eşi var')
Z='ATGGC'
s.a('DNA, karşı karşıya duran iki zincirdir. Zincirin tuğlasına nükleotit denir. Dört çeşidi var: A, T, G, C.',*zincir('u',50,60,Z),oku='DNA, karşı karşıya duran iki zincirdir. Zincirin tuğlasına nükleotit denir. Dört çeşidi var. Adenin, timin, guanin, sitozin.')
s.a('Kilit ile anahtar gibi: **A yalnız T ile**, **G yalnız C ile** eşleşir. Başka eşleşme yok.',yaz('k1',232,48,'A = T',28,'kirmizi'),yaz('k2',232,84,'G = C',28,'yesil'),oku='Kilit ile anahtar gibi. Adenin yalnız timin ile, guanin yalnız sitozin ile eşleşir. Başka eşleşme yok.')
s.a('Öyleyse bir zinciri bilen, karşısını yazabilir. Harf harf gidelim.',vur('uk0','cember'))
s.a('A’nın karşısına T, T’nin karşısına A, G’lerin karşısına C, C’nin karşısına G.',*zincir('v',50,128,''.join(E[h] for h in Z),-1),*[cizgi(f'b{i}',50+i*34,75,50+i*34,113,kesik=1,r='soluk') for i in range(5)],oku='Adeninin karşısına timin, timinin karşısına adenin, guaninlerin karşısına sitozin, sitozinin karşısına guanin.')
s.a('Demek ki A ile T sayısı hep eşit, G ile C sayısı da hep eşit.',yaz('s1',30,176,'A sayısı = T sayısı',26,'kirmizi'),yaz('s2',30,206,'G sayısı = C sayısı',26,'yesil'),oku='Demek ki adenin ile timin sayısı hep eşit, guanin ile sitozin sayısı da hep eşit.')
s.a('Tuzak: A ile G’nin eşit olması gerekmez. Eşitlik yalnız **karşılıklı** duranlardadır.',vur('s1 s2'),oku='Tuzak şurada. Adenin ile guaninin eşit olması gerekmez. Eşitlik yalnız karşılıklı duranlardadır.')
s.soru('Bir zincirin sırası T A C G ise karşı zincir hangisidir?',['T A C G','A T G C','G C T A'],1,['Aynı zincir yazılmış. Her harfin karşısına kendisi değil, eşi gelir.','A’nın eşi T, G’nin eşi C’dir; burada eşler karışmış.'],'Evet: T’ye A, A’ya T, C’ye G, G’ye C.')
s.a('Eşleri iki çift eldiven gibi düşün. A ile T bir çift.',yaz('a',40,50,'A  ve  T   bir çift',28,'kirmizi'),oku='Eşleri iki çift eldiven gibi düşün. Adenin ile timin bir çift.')
s.a('G ile C öteki çift. Çiftler birbirine karışmaz.',yaz('b',40,92,'G  ve  C   bir çift',28,'yesil'),oku='Guanin ile sitozin öteki çift. Çiftler birbirine karışmaz.')
s.a('Şimdi zinciri sırayla oku ve her harfin altına eldivenin tekini koy.',*zincir('m',60,150,'GAT'),*zincir('n',60,200,'CTA',-1))
s.soru2('Bir zincirin sırası G G A T ise karşı zincir hangisidir?',['C C T A','C C A T','G G T A'],0,['A’nın karşısına yine A yazılmış; T olmalı.','G’lerin karşısına yine G yazılmış; C olmalı.'],'Evet: G’lere C, A’ya T, T’ye A geldi.')

s=d.sahne('Açıl, eşini bul, iki DNA ol')
s.a('Dizin sıyrılınca yeni hücreler oluşur. Her yeni hücreye aynı bilgi gerekir. Bu yüzden DNA **önce** kendini kopyalar.',ort('t',160,28,'hücre bölünmeden önce',25,'soluk'))
s.a('Bir: iki zincir, fermuar gibi bir uçtan açılır.',*zincir('u',70,75,'ATG'),*zincir('v',70,130,'TAC',-1),yaz('n1',190,75,'1. açılır',27),tasi(kim('u','ATG'),0,-12),tasi(kim('v','TAC'),0,30))
s.a('İki: serbest dolaşan nükleotitler gelir. Her açık harfin karşısına eşi yerleşir.',*zincir('x',70,98,'TAC',-1,r='kirmizi'),*zincir('y',70,126,'ATG',r='kirmizi'),yaz('n2',190,110,'2. eşler gelir',27))
s.a('Üç: bir DNA’dan **iki DNA** oluştu. İkisi de baştakinin aynısı.',yaz('n3',190,145,'3. iki DNA olur',27,'yesil'))
s.a('Şimdi en çok sorulan yer. Koyu zincirler eski, kırmızı çizgililer yeni.',yaz('n4',190,185,'koyu: eski',23),yaz('n5',190,210,'kırmızı: yeni',23,'kirmizi'))
s.a('Bak: oluşan **her** DNA’da bir eski, bir yeni zincir var. Biri tamamen eski, öteki tamamen yeni olmaz!',vur('n4 n5'))
s.soru('DNA kendini bir kez eşledi. Oluşan iki DNA için hangisi doğrudur?',['İkisinde de bir eski, bir yeni zincir vardır.','Biri eski iki zinciri, öteki yeni iki zinciri taşır.','İkisinde de bütün zincirler yenidir.'],0,['Eski zincirler ayrıldıktan sonra yeniden birleşmez; her biri yeni eşiyle kalır.','Eski zincirler yok olmaz, kalıp olarak kullanılır.'],'Evet: her eski zincir kendine yeni bir eş yaptı.')
s.a('Bir çift çorabı ayır. Bir teki sen al, öbür teki kardeşin alsın.',dik('p',50,40,30,60,8,d='acikmavi'),dik('q',90,40,30,60,8,d='acikmavi'),tasi('q',130,0))
s.a('İkiniz de yanına yeni bir tek örün. Şimdi iki çift çorap var.',dik('p2',90,40,30,60,8,d='acikkirmizi'),dik('q2',260,40,30,60,8,d='acikkirmizi'))
s.a('Her çiftte bir eski, bir yeni tek var. DNA’da da aynısı olur.',ort('e',85,130,'eski + yeni',25),ort('f',255,130,'eski + yeni',25),oku='Her çiftte bir eski, bir yeni tek var. DNA’da da aynısı olur.')
s.soru2('Eski DNA’nın iki zincirine eşlenme sonunda ne olur?',['Yok olurlar.','Yeniden birbirine bağlanırlar.','Her biri ayrı bir yeni DNA’nın içinde kalır.'],2,['Yok olmazlar; yeni zincir onlara bakılarak yapılır.','Ayrılan zincirler yeni eşleriyle kalır.'],'Evet: eski zincirlerin biri bir DNA’da, öteki öbür DNA’da.')

s=d.sahne('Say ve onar')
s.a('Bir DNA’da 20 nükleotit olsun. Kendini eşlerken ortamdan kaç nükleotit alır?',yaz('a',24,36,'DNA: 20 nükleotit',28))
s.a('Bir zincirde 10 var. İki yeni zincir yapılacak: 10 daha 10, yirmi.',yaz('b',24,76,'yeni iki zincir: 10 + 10 = 20',26,'kirmizi'),oku='Bir zincirde on var. İki yeni zincir yapılacak. On daha on, yirmi.')
s.a('Kural çıktı: DNA’da kaç nükleotit varsa ortamdan o kadar alınır.',vur('b'))
s.a('Bir de hesap: 20 nükleotidin 6’sı A olsun. T de 6. Geriye 8 kalır.',yaz('c',24,122,'A = 6, T = 6,  kalan 8',26),oku='Bir de hesap yapalım. Yirmi nükleotidin altısı adenin olsun. Timin de altı. Geriye sekiz kalır.')
s.a('Kalan 8’i G ile C eşit paylaşır: dörder tane. İkiye bölmeyi unutma, en sık hata bu!',yaz('e',24,160,'G = 4, C = 4',28,'yesil'),vur('e','cember'),oku='Kalan sekizi guanin ile sitozin eşit paylaşır. Dörder tane. İkiye bölmeyi unutma, en sık hata bu!')
s.a('Son bilgi: bir zincirden bir harf koparsa karşısına bakılıp onarılır. Karşılıklı ikisi birden koparsa onarılamaz.',yaz('f',24,204,'tek kopuk onarılır, karşılıklı kopuk onarılmaz',21,'mavi'))
s.soru('30 nükleotitlik bir DNA’da 9 adenin var. Kaç guanin vardır?',['12','6','21'],1,['12, guanin ile sitozinin toplamıdır; ikiye bölünmeli.','21, yalnız adenin çıkarılınca kalan sayıdır; timin de 9 tanedir.'],'Evet: 9 + 9 = 18, kalan 12, yarısı 6.')
s.a('Dört kutu çiz: A, T, G, C.',*[dik(f'k{i}',30+i*68,40,56,50,6,r=R[h]) for i,h in enumerate('ATGC')],*[ort(f'h{i}',58+i*68,108,h,25,R[h]) for i,h in enumerate('ATGC')],oku='Dört kutu çiz. Adenin, timin, guanin, sitozin.')
s.a('Verilen sayıyı kutusuna yaz, aynısını eşinin kutusuna da yaz.',ort('n0',58,65,'9',28,'kirmizi'),ort('n1',126,65,'9',28,'mavi'))
s.a('İkisini toplamdan çıkar, kalanı öteki iki kutuya eşit paylaştır.',yaz('z',30,150,'30 − 18 = 12',27),ort('n2',194,65,'6',28,'yesil'),ort('n3',262,65,'6',28,'turuncu'))
s.soru2('40 nükleotitlik bir DNA’da 12 sitozin var. Kaç timin vardır?',['16','28','8'],2,['16, adenin ile timinin toplamıdır; ikiye bölünmeli.','28, yalnız sitozin çıkarılınca kalan sayıdır; guanin de 12 tanedir.'],'Evet: 12 + 12 = 24, kalan 16, yarısı 8.')

s=d.sahne('Aklında kalsın')
s.a('A ile T, G ile C eşleşir. Eşler eşit sayıdadır.',yaz('a',24,40,'A = T      G = C',31,'kirmizi'),oku='Adenin ile timin, guanin ile sitozin eşleşir. Eşler eşit sayıdadır.')
s.a('Eşlenme: açılır, eşler gelir, iki DNA olur.',yaz('b',24,92,'açılır, eşler gelir, iki DNA olur',25))
s.a('Her yeni DNA’da bir eski, bir yeni zincir vardır.',yaz('c',24,140,'1 eski + 1 yeni zincir',28,'mavi'),vur('c'))
s.a('Sayı sorusunda çıkar, sonra ikiye böl.',yaz('e',24,192,'çıkar, sonra ikiye böl',28,'yesil'))
d.kaydet()

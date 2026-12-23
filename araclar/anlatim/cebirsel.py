from ortak import *
B1_,B2_,B3_,B4_,B5_='Harfli yazının dili','Parantezleri çarpmak','Hep işe yarayan üç kalıp','Çarpanlarına geri ayırmak','Sınavdaki gibi sorular'
def alan(ust,sol,ic,gw,gh,renk=None,alt=None,f=15):
    x0=166-sum(gw)/2;o=[];y=26
    x=x0
    for u,w in zip(ust,gw):o.append(T(x+w/2,18,u,f));x+=w
    for j,h in enumerate(gh):
        x=x0;o.append(T(x0-9,y+h/2+5,sol[j],f,a='end'))
        for i,w in enumerate(gw):
            c=renk[j][i] if renk else ['c-dolu','c-dolu2'][(i+j)%2]
            o.append(R(x,y,w,h,c,0));o.append(T(x+w/2,y+h/2+5,ic[j][i],f));x+=w
        y+=h
    if alt:o.append(T(160,y+18,alt,14));y+=22
    return S(y+6,*o)
def kutup(satir,alt=None):
    # satır: ('x' ya da '1') kutucukları
    o=[];W=[34 if c=='x' else 22 for c in satir];x=160-(sum(W)+4*(len(W)-1))/2
    for c,w in zip(satir,W):o.append(R(x,8,w,30,'c-dolu' if c=='x' else 'c-dolu2',4));o.append(T(x+w/2,28,c,15));x+=w+4
    if alt:o.append(T(160,58,alt,14))
    return S(66 if alt else 46,*o)
def oklu():
    return S(100,T(70,62,'3',22),T(88,60,'·',22),T(104,62,'(',22),T(124,62,'x',22),T(150,62,'+',20),T(176,62,'2',22),T(192,62,')',22),
      "<path class='c-vurgu' d='M70 42 Q97 14 124 44'/>","<path class='c-vurgu' d='M70 72 Q123 108 176 70'/>",T(206,26,'1. çarpım: 3x',13,a='start'),T(206,94,'2. çarpım: 6',13,a='start'))
def lsekil(ad):
    # a=105, b=40 : 1 kesilmiş kare, 2 iki parçaya ayrılmış, 3 dikdörtgen
    a_,b_=105,40;d=a_-b_;x,y=112,30
    if ad<3:
        o=[R(x,y+b_,a_,d,'c-dolu',0),R(x,y,d,b_,'c-dolu2' if ad==2 else 'c-dolu',0),R(x+d,y,b_,b_,'c-ince',0),T(x+d+b_/2,y+25,'b²',14),T(x+a_/2,y+a_+18,'a',15),T(x-10,y+a_/2+5,'a',15,a='end'),T(x+a_+10,y+25,'b',15,a='start')]
        if ad==2:o+=[T(x+d/2,y-8,'a − b',13),T(x+a_+10,y+b_+d/2+5,'a − b',13,a='start')]
        if ad==1:o[1]=R(x,y,d,b_,'c-dolu',0);o.append(f"<rect x='{x+1.5}' y='{y+b_-3}' width='{d-3}' height='6' class='c-dolu' style='stroke:none'/>")
        return S(y+a_+26,*o)
    x=90;y=20
    return S(y+d+28,R(x,y,a_,d,'c-dolu',0),R(x+a_,y,b_,d,'c-dolu2',0),T(x+a_/2,y+d+18,'a',15),T(x+a_+b_/2,y+d+18,'b',15),T(x-8,y+d/2+5,'a − b',13,a='end'),T(x+(a_+b_)/2,14,'a + b',14))
def cerceve():
    return S(172,R(95,6,136,136,'c-dolu2',0),R(113,24,100,100,'c-dolu',0),T(163,79,'x',16),T(104,79,'2',13),T(222,79,'2',13),T(163,20,'2',13),T(163,138,'2',13),T(163,162,'dış kenar: 2 + x + 2 = x + 4',14))
def platform():
    x,y=90,8
    return S(178,R(x,y,100,40,'c-dolu2',0),R(x+100,y,40,100,'c-dolu3',0),R(x+40,y+100,100,40,'c-dolu2',0),R(x,y+40,40,100,'c-dolu3',0),R(x+40,y+40,60,60,'c-dolu',0),T(x+50,y+25,'a',15),T(x+120,y+25,'b',15),T(x+70,y+75,'boşluk',13),T(160,168,'dış kenar a + b, boşluğun kenarı a − b',13))
K1,K2,K3='c-dolu','c-dolu2','c-dolu3'
def poly(p,c='c-dolu'):return f"<polygon class='{c}' points='{' '.join(f'{x:g},{y:g}' for x,y in p)}'/>"
def yarim(u,v):
    return S(118,R(75,8,150,84,'c-dolu',0),poly([(75,92),(225,92),(225,8)],'c-dolu2'),T(150,111,u,14),T(233,54,v,14,a='start'))
def kose():
    # kare 9 birim: dik kenarlar 3 ve 6 (x, x + 3)
    b=14;X,Y=97,24;n=9*b;p=3*b
    return S(176,R(X,Y,n,n,'c-dolu2',0),poly([(X+p,Y),(X+n,Y+p),(X+n-p,Y+n),(X,Y+n-p)]),T(X+p/2,18,'x',14),T(X+p+3*b,18,'x + 3',14),T(X+n+7,Y+p/2+5,'x',14,a='start'),T(X+n+7,Y+p+3*b+5,'x + 3',14,a='start'),T(X+n/2,Y+n/2+5,'kalan',14),T(160,170,'sarılar kesilen dört üçgen',13))
def kutu():
    X,Y,n,k=98,24,124,24;o=[R(X,Y+k,n,n-2*k,'c-dolu2',0),R(X+k,Y,n-2*k,n,'c-dolu2',0),R(X+k,Y+k,n-2*k,n-2*k,'c-dolu',0)]
    o+=[R(u,v,k,k,'c-ince',0) for u in(X,X+n-k) for v in(Y,Y+n-k)]
    return S(170,*o,T(160,18,'x',14),T(X+k/2,18,'2',14),T(X+n-k/2,18,'2',14),T(160,Y+n/2+5,'taban',14),T(X-8,Y+n/2+5,'x',14,a='end'),T(X-8,Y+k/2+5,'2',14,a='end'),T(X-8,Y+n-k/2+5,'2',14,a='end'),T(160,165,'sarılar yukarı katlanır',13))
parca=[
P(B1_,'Harf ne arıyor burada?',[
 a('Bir kutuda kaç şeker var, bilmiyoruz. Kutuyu açana kadar sayıya bir ad verelim: **x**.'),
 a('Demek ki x bir gizem değil. Yalnızca “şimdilik bilmediğimiz bir sayı” demek. Başka harf de olur: a, b, n…'),
 a('Kutunun yanına 2 şeker daha koyduk. Hepsi kaç? x + 2.',kutup('x11','x + 2')),
 a('x ile 2’yi birleştirip tek sayı yazamayız, çünkü kutuda kaç şeker olduğunu bilmiyoruz. Öyle bırakırız: **x + 2**.'),
 a('İçinde harf ve işlem bulunan böyle yazılara **cebirsel ifade** denir.'),
 b('Kutuyu açtık, 5 şeker çıktı. Artık hesaplayabiliriz.','x + 2','x yerine 5 yaz: 5 + 2','= 7')],
 q('Bir otobüste x yolcu vardı. 4 yolcu indi. Kalan yolcu sayısı hangisidir?',['x + 4','4 − x','x − 4'],2,['İnince yolcu azalır, artı olmaz.','Sıra ters olmuş. Baştaki yolculardan 4 çıkar.'],'Evet: baştaki x’ten 4 eksildi.'),
 [a('Harf seni durdurursa yerine bir sayı koy. Otobüste 10 yolcu olsun. 4’ü indi: 10 − 4. Şimdi 10’u sil, x yaz.'),
  a('Harfle yapılan iş sayıyla yapılanın aynısıdır. Yalnız sonucu hesaplamadan bırakırsın.')],
 q('Elif’in x lirası var. Ağabeyi ona 10 lira verdi. Elif’in kaç lirası oldu?',['10x','x + 10','x − 10'],1,['10x, x’in 10 katıdır. Burada üstüne eklendi.','Para arttı, eksilmedi.'],'Evet: x’in üstüne 10 eklendi.')),
P(B1_,'3x: üç tane x',[
 a('Aynı kutudan üç tane var. x + x + x. Kısa yazılışı **3x**.',kutup('xxx','3x')),
 a('3x, “3 çarpı x” demektir. Sayı ile harf yan yanaysa arada **görünmeyen bir çarpı** vardır.'),
 a('Çarpı işareti × ile x harfi karışmasın diye bu konuda çarpıyı **nokta** ile yazacağız: 3 · 4 = 12.'),
 b('Birlikte: x = 4 ise 3x + 2 kaç?','3x, 3 · x demek','x yerine 4: 3 · 4 = 12','12 + 2 = 14'),
 a('Dikkat: x = 4 iken 3x, 34 **değildir**. Yan yana yazıp okumuyoruz, çarpıyoruz.'),
 a('x’in önünde sayı yoksa orada **1** vardır: x = 1x. “Bir tane kutu” demek.')],
 q('x = 5 için 2x + 1 kaçtır?',['11','26','12'],0,['2 ile 5 yan yana yazılıp 25 okunmuş. Arada çarpı var.','Önce 5 + 1 yapılmış. 2x + 1’de önce çarpma yapılır.'],'Evet: 2 · 5 = 10, 10 + 1 = 11.'),
 [a('Şekildeki her kutuya 5 şeker koy. İki kutu ve dışarıda bir şeker var. Hepsini say.',kutup('xx1','2x + 1'))],
 q('x = 6 için 4x − 3 kaçtır?',['43','12','21'],2,['4 ile 6 yan yana okunmuş: 46 − 3. Oysa 4 · 6.','Önce 6 − 3 yapılmış. Önce çarp, sonra çıkar.'],'Evet: 4 · 6 = 24, 24 − 3 = 21.')),
P(B1_,'x² ile 2x aynı değil',[
 a('Aynı sayıyı kendisiyle çarpmanın kısa yazılışı vardı: 5 · 5 = 5^{2}. Üstteki küçük 2’ye **üs** denir: “iki tane 5’i çarp”.'),
 a('x için de aynı: x · x = x^{2}. “x kare” diye okunur. İki tane x **çarpılmış**.'),
 a('2x ise x + x demek. İki tane x **toplanmış**.'),
 a('Kareye “kare” denmesi şekilden gelir. Kenarı x olan karenin içini kaplayan yer x · x = x^{2}’dir. Bu yere **alan** denir.',alan(['x'],['x'],[['x²']],[80],[80],[[K1]])),
 b('x = 5 koyup farkı görelim.','x^{2} = 5 · 5 = 25','2x = 2 · 5 = 10'),
 b('Bir de 3x^{2} var. Üs yalnız x’indir, 3’ün değil. x = 2 için:','önce kare: 2 · 2 = 4','sonra 3 ile çarp: 3 · 4 = 12'),
 a('Toplarken de fark eder: x^{2} + x^{2} = 2x^{2}. İki tane kare var. Kareler toplanınca üs büyümez.')],
 q('x = 3 için x^{2} + 2x kaçtır?',['12','15','18'],1,['x^{2} yerine 2 · 3 alınmış. x^{2} = 3 · 3.','2x yerine de 3 · 3 alınmış. 2x = 2 · 3.'],'Evet: 9 + 6 = 15.'),
 [a('Kare fayansla döşenmiş bir yer düşün. 4 sıra, her sırada 4 fayans: 4 · 4 = 16 fayans. Bu 4^{2}.',kare(4)),
  a('2 · 4 = 8 ise yalnız iki sıra fayans. x^{2} dolu bir kare, 2x iki sıradır.')],
 q('x · x · 5 ifadesinin kısa yazılışı hangisidir?',['5x^{2}','10x','7x'],0,['x’ler toplanmış gibi alınmış. x · x = x^{2}.','x ile 5 toplanmış. Aralarında çarpı var.'],'Evet: x · x = x^{2}, sayı öne yazılır.')),
P(B1_,'Terim, katsayı, sabit terim',[
 a('4x^{2} − 7x + 2 uzun görünüyor. Onu artı ve eksilerin **önünden** parçalara keselim.',tablo([['4x²','−7x','+2']],w=(90,90,90))),
 a('Her parçaya **terim** denir. Burada 3 terim var.'),
 a('Terimin önündeki işaret o terime **aittir**. İkinci terim 7x değil, **−7x**. İşareti cebinde taşır.'),
 a('Harfin önündeki sayıya **katsayı** denir. 4x^{2}’nin katsayısı 4, −7x’in katsayısı −7.'),
 a('Yanında harf olmayan terime **sabit terim** denir. x ne olursa olsun değişmez. Burada 2.'),
 a('“Bütün **katsayılar**” denirse sabit terim de sayılır. Burada katsayılar 4, −7 ve 2.'),
 b('Birlikte: 6a − b + 9','terimler: 6a, −b, 9','a’nın katsayısı 6','b’nin katsayısı −1, çünkü −b = −1b','sabit terim 9')],
 q('5x − 3y + 8 ifadesinde y’li terimin katsayısı kaçtır?',['3','−3','8'],1,['İşaret unutulmuş. Eksi, 3y’ye ait.','8, yanında harf olmayan sabit terim.'],'Evet: terim −3y, katsayı −3.'),
 [a('Makasla kes gibi düşün. Makas hep işaretin **soluna** girer. İşaret sağdaki parçada kalır.',tablo([['5x','−3y','+8']],w=(90,90,90)))],
 q('x^{2} − 6x − 4 ifadesinin sabit terimi kaçtır?',['−4','4','−6'],0,['İşaret unutulmuş. 4’ün önünde eksi var.','−6, x’in katsayısı. Yanında harf olmayanı ara.'],'Evet: harfsiz terim −4.')),
P(B1_,'Eksi sayılarla toplama ve çıkarma',[
 a('Terimleri toplarken eksi sayılar çıkacak. Önce onu hatırlayalım. Artıyı **para**, eksiyi **borç** gibi düşün.'),
 b('Borç borca eklenirse büyür: −8 − 5','8 lira borç, 5 lira daha borç','13 lira borç: −13'),
 b('Borcun var, eline para geçti: −8 + 5','8 borcun 5’ini ödedin','3 lira borç kaldı: −3'),
 b('Para borçtan çoksa: −5 + 8','5 borcu ödedin','3 lira arttı: 3'),
 b('Paran yetmezse: 3 − 7','3’ünü verdin','4 lira borç kaldı: −4'),
 a('Kısası: işaretler **aynıysa** sayıları topla, işareti koru. **Farklıysa** büyükten küçüğü çıkar, büyüğün işaretini al.',tablo([['−8 − 5','aynı','−13'],['−8 + 5','farklı','−3'],['−5 + 8','farklı','3']],w=(90,80,80)))],
 q('−15 − 4 kaçtır?',['−11','19','−19'],2,['15’ten 4 çıkarılmış. İkisi de eksi: borç borca eklenir.','İki eksi yan yana değil, artı olmaz. Toplam borcu bul.'],'Evet: 15 borç, 4 borç daha: 19 borç.'),
 [a('Merdiveni düşün. Yer 0. 15 basamak aşağıdasın. 4 basamak daha **aşağı** in. Kaç basamak aşağıdasın?'),
  a('Artı görsen yukarı çıkardın. Eksi hep aşağı yürümek demek.')],
 q('−12 + 7 kaçtır?',['−19','−5','5'],1,['İki borç gibi toplanmış. 7’nin işareti artı, borcu azaltır.','Büyüklük doğru. Borç daha çok, sonuç hâlâ borç.'],'Evet: 12 borcun 7’si ödendi, 5 kaldı.')),
P(B1_,'Benzer olanları bir araya topla',[
 a('3 elma, 2 armut, 4 elma daha. Toplam 7 elma, 2 armut dersin. Elma ile armutu karıştırıp “9 elma” demezsin.'),
 a('İfadede de öyle. x’ler bir tür, x^{2}’ler başka bir tür, harfsiz sayılar başka bir tür.',tablo([['x²’li','x’li','harfsiz'],['4x²','3x','5'],['2x²','−7x','−1']],w=(90,90,90))),
 a('Harfi de harfin üssü de aynı olan terimlere **benzer terim** denir. Yalnız benzer terimler toplanır.'),
 b('Birlikte: 3x + 5 + 4x − 2','x’liler: 3x + 4x = 7x','harfsizler: 5 − 2 = 3','sonuç: 7x + 3'),
 b('İşareti terimle birlikte taşı: 6x^{2} − 8x + 3x','x^{2}’li bir tane: 6x^{2}','x’liler: −8x + 3x = −5x','sonuç: 6x^{2} − 5x'),
 a('7x + 3’ü 10x yapamazsın. Biri kutu, biri tek şeker. x^{2} + x de birleşmez. Türleri ayrı.')],
 q('5x + 2 + 3x ifadesinin en sade hâli hangisidir?',['10x','8x^{2} + 2','8x + 2'],2,['2 de x’lere katılmış. Yanında harf yok, ayrı tür.','Toplarken üs değişmez. 5 kutu, 3 kutu daha: 8 kutu.'],'Evet: 5x + 3x = 8x, 2 ayrı kaldı.'),
 [a('Kutuları ve tek şekerleri ayrı say.',kutup('xx1x1','3x + 2')),
  a('Kutuların içinde kaç şeker var bilmiyorsun. O yüzden tek şekerleri kutulara ekleyemezsin.')],
 q('2x^{2} + 7x − 3x ifadesinin en sade hâli hangisidir?',['6x^{2}','2x^{2} + 4x','2x^{2} + 10x'],1,['x^{2} ile x karışmış. Türleri farklı, ayrı kalır.','3x’in önünde eksi var: 7x’ten 3x çıkar.'],'Evet: 7x − 3x = 4x, kare ayrı.')),
P(B2_,'Eksiyle çarpma, harfle çarpma',[
 a('Çarpmada işaret kuralı ayrıdır. İşaretler **aynıysa** sonuç artı, **farklıysa** eksi.',tablo([['(+) · (+)','artı'],['(−) · (−)','artı'],['(+) · (−)','eksi'],['(−) · (+)','eksi']],w=(120,90))),
 a('“İki eksi neden artı?” Eksi, **tersine çevir** demektir. İki kez ters çevirirsen ilk hâline dönersin.'),
 b('Harfli terimleri çarparken üç iş yap: işaret, sayı, harf. 3x · 2x','işaret: artı','sayılar: 3 · 2 = 6','harfler: x · x = x^{2}','sonuç: 6x^{2}'),
 b('Bir de eksili: −4x · 5','işaretler farklı: eksi','sayılar: 4 · 5 = 20','harf: bir tane x','sonuç: −20x'),
 b('İkisi de eksi: (−2x) · (−7)','işaretler aynı: artı','2 · 7 = 14','sonuç: 14x'),
 a('Toplama ile çarpmayı karıştırma. 3x + 2x = 5x, ama 3x · 2x = 6x^{2}. Toplarken üs değişmez, çarparken x’ler çoğalır.')],
 q('−3x · 4x kaçtır?',['−12x^{2}','−12x','12x^{2}'],0,['İki tane x var: x · x = x^{2}.','İşaretler farklı, sonuç eksi olur.'],'Evet: eksi, 12, x^{2}.'),
 [a('Kâğıda üç kutu çiz ve sırayla doldur.',tablo([['−','12','x²']],['işaret','sayı','harf'],w=(80,80,80))),
  a('Her kutuya tek başına bak. İşaretlerde sayıyı, sayılarda harfi düşünme.')],
 q('(−5) · (−2x) kaçtır?',['−10x','−7x','10x'],2,['İki işaret de eksi. Aynıysa sonuç artı.','Toplanmış. Burada çarpma var: 5 · 2.'],'Evet: iki eksi artı, 5 · 2 = 10.')),
P(B2_,'Alan ve çevre farkı',[
 a('Bu konuda çok sayıda dikdörtgen göreceğiz. İki ölçüyü ayıralım: **alan** ve **çevre**.'),
 a('**Alan**, içini kaplayan yerdir. 5 cm’ye 3 cm dikdörtgende 3 sıra, her sırada 5 küçük kare var: 5 · 3 = 15 cm^{2}.',S(104,*[R(85+i*30,8+j*30,30,30,'c-dolu',0) for i in range(5) for j in range(3)])),
 a('cm^{2} “santimetrekare” diye okunur. Kenarı 1 cm olan küçük kareden kaç tane sığdığını söyler.'),
 a('**Çevre**, dışından bir tur dönünce yürüdüğün yoldur: 5 + 3 + 5 + 3 = 16 cm. Kısası 2 · (5 + 3).'),
 a('Halı, boya, ekim sorarsa alan. Tel, şerit, saçak sorarsa çevre.'),
 b('Harfle de aynı. Kenarlar x ve x + 3 olsun. Önce çevre.','iki kenarı topla: x + x + 3 = 2x + 3','iki tane var: 2x + 3 + 2x + 3','= 4x + 6'),
 a('Karede dört kenar da eşittir. Kenarı x olan karenin çevresi x + x + x + x = 4x, alanı x^{2}.')],
 q('Kenarları 6 m ve 4 m olan dikdörtgen bahçenin etrafı telle çevrilecek. Kaç metre tel gerekir?',['24','20','10'],1,['24 alan. Tel içini kaplamaz, etrafını dolanır.','Yalnız iki kenar toplanmış. Dört kenarın hepsini dolan.'],'Evet: 6 + 4 + 6 + 4 = 20.'),
 [a('Parmağını köşeye koy, kenarlardan yürüt. Dört kenar geçince başladığın yere dönersin.',S(118,R(100,24,120,70,'c-cizgi',0),T(160,16,'6',15),T(160,112,'6',15),T(88,64,'4',15),T(232,64,'4',15)))],
 q('Bir kenarı x cm olan karenin çevresi kaç santimetredir?',['x^{2}','2x','4x'],2,['x^{2} alandır, içini kaplayan yer.','Yalnız iki kenar sayılmış. Karenin dört kenarı var.'],'Evet: dört tane x.')),
P(B2_,'Parantezin önündeki herkesle çarpılır',[
 a('3 paket var. Her pakette bir kutu ve 2 tek şeker var. Bir paket x + 2, üç paket 3 · (x + 2).'),
 a('Paketleri açalım.',S(130,*[R(92,6+j*40,136,34,'c-cizgi') for j in range(3)],*[R(100,10+j*40,42,26,'c-dolu') for j in range(3)],*[T(121,28+j*40,'x',15) for j in range(3)],*[R(160+i*30,10+j*40,24,26,'c-dolu2') for j in range(3) for i in range(2)],*[T(172+i*30,28+j*40,'1',14) for j in range(3) for i in range(2)])),
 a('3 kutu ve 6 tek şeker çıktı: 3 · (x + 2) = 3x + 6. Demek ki 3, içerideki **iki terimle de** çarpıldı.',oklu()),
 a('Buna **dağılma özelliği** denir. Dıştaki, içeridekilerin **her birine** ayrı ayrı gider.'),
 b('İçeride eksi varsa işaret de gelir: 4 · (x − 3)','4 · x = 4x','4 · (−3) = −12','4x − 12'),
 b('Dışarıda x de olabilir: 2x · (3x + 5)','2x · 3x = 6x^{2}','2x · 5 = 10x','6x^{2} + 10x'),
 a('En sık yanlış yalnız ilk terimi çarpmaktır: 3 · (x + 2) = 3x + 2 değildir. O zaman iki paketin tek şekerleri kaybolur.')],
 q('5 · (x + 3) ifadesi hangisine eşittir?',['5x + 3','5x + 15','8x'],1,['3 çarpılmadan kalmış. 5 paketin hepsinde 3 şeker var.','5 ile 3 toplanmış. Dıştaki, içeridekilerle çarpılır.'],'Evet: 5 · x ve 5 · 3.'),
 [a('Bunu alanla da görebilirsin. Yüksekliği 5, genişliği x + 3 olan dikdörtgeni ikiye böl.',alan(['x','3'],['5'],[['5x','15']],[110,60],[60]))],
 q('x · (x − 4) ifadesi hangisine eşittir?',['x^{2} − 4x','x^{2} − 4','2x − 4'],0,['x, −4 ile çarpılmamış. x · (−4) = −4x.','x · x toplanmış gibi alınmış. x · x = x^{2}.'],'Evet: x · x = x^{2}, x · (−4) = −4x.')),
P(B2_,'Parantezin önünde eksi varsa',[
 a('Öndeki sayı eksiyse içerideki **her** terim eksiyle çarpılır. İçerideki işaretlerin **hepsi** değişir.'),
 b('−2 · (x − 3) ile başlayalım.','−2 · x = −2x','−2 · (−3) = 6, iki eksi artı','−2x + 6'),
 a('Bazen parantezin önünde yalnız eksi durur: 10 − (x + 4). Bu, −1 ile çarpmak demektir.'),
 a('Neden? 10 liran var. Önce x, sonra 4 lira harcadın. **İkisi de** eksilir: 10 − x − 4.'),
 b('Birlikte: 9x − (2x − 5)','−(2x − 5) = −2x + 5','9x − 2x + 5','7x + 5'),
 b('Uzunu da aynı: 2x · (3x − 4) − x · (6x − 5)','ilk parça: 6x^{2} − 8x','ikinci parça: −6x^{2} + 5x','kareler: 6x^{2} − 6x^{2} = 0','kalan: −8x + 5x = −3x'),
 a('Kısaca görelim.',tablo([['−(x + 4)','−x − 4'],['−(x − 4)','−x + 4'],['−3 · (x − 2)','−3x + 6']],['önce','sonra'],w=(120,120)))],
 q('8x − (3x + 2) ifadesinin en sade hâli hangisidir?',['5x + 2','11x + 2','5x − 2'],2,['Eksi yalnız ilk terime uygulanmış. 2’nin işareti de değişir.','3x eklenmiş. Parantezin önünde eksi var, çıkar.'],'Evet: 8x − 3x − 2 = 5x − 2.'),
 [a('Kapıda bir bekçi var: eksi. Parantezden çıkan **herkesin** şapkasını ters çevirir. Artı eksi olur, eksi artı.'),
  b('Bir örnek: −(5 − x)','5 artıydı: −5','−x eksiydi: +x','−5 + x')],
 q('−4 · (x − 2) ifadesi hangisine eşittir?',['−4x + 8','−4x − 8','−4x − 2'],0,['İki eksinin çarpımı artı olur: −4 · (−2).','−2 olduğu gibi kalmış. O da −4 ile çarpılmalı.'],'Evet: −4 · x = −4x, −4 · (−2) = 8.')),
P(B2_,'İki parantezin çarpımı',[
 a('Bir odanın kenarları x + 5 ve x + 2 metre. Alanı (x + 5) · (x + 2). Nasıl açacağız? Odayı çizip bölelim.',alan(['x','5'],['x','2'],[['x²','5x'],['2x','10']],[90,60],[80,36],[[K1,K2],[K2,K3]])),
 a('Oda 4 parçaya ayrıldı. Alan, dört parçanın toplamı: x^{2} + 5x + 2x + 10.'),
 b('5x ile 2x benzer terim, topla.','5x + 2x = 7x','x^{2} + 7x + 10'),
 a('Çizmeden de olur. Birinci parantezin **her** terimini, ikincinin **her** terimiyle çarp. İki terim, iki terim: **4 çarpım**.'),
 b('Birlikte: (x + 3) · (x + 4)','x · x = x^{2}','x · 4 = 4x','3 · x = 3x','3 · 4 = 12','topla: x^{2} + 7x + 12'),
 a('En sık yanlış yalnız x · x ve 3 · 4 yapıp x^{2} + 12 yazmaktır. O zaman iki dikdörtgen unutulur.')],
 q('(x + 1) · (x + 6) hangisine eşittir?',['x^{2} + 6','x^{2} + 7x + 6','x^{2} + 6x + 7'],1,['Yalnız iki çarpım yapılmış. 6x ile 1x unutulmuş.','Orta ile son karışmış. 1 · 6 = 6 sona, 6x + 1x ortaya.'],'Evet: 6x + x = 7x, 1 · 6 = 6.'),
 [a('Sofrada iki aile tanışıyor. Bu aileden iki kişi, karşıdan iki kişi. Herkes karşıdakilerin **hepsiyle** tokalaşır: 4 tokalaşma.'),
  a('Tabloyla sayarsan hiçbirini atlamazsın.',tablo([['x','x²','6x'],['1','x','6']],['·','x','6'],w=(70,80,80)))],
 q('(x + 2) · (x + 8) açılınca ortadaki x’li terim ne olur?',['16x','8x','10x'],2,['2 ile 8 çarpılmış. O, harfsiz son terim olur.','Yalnız 8x alınmış. Bir de 2x var.'],'Evet: 8x + 2x = 10x.')),
P(B2_,'Eksili parantezleri çarpmak',[
 a('(3x − 2) · (x + 4). Yol aynı, 4 çarpım. Yalnız **işaretler terimle birlikte** gelir.'),
 a('Birinci parantezin terimleri 3x ve **−2**. Tabloya öyle yaz.',tablo([['3x','3x²','12x'],['−2','−2x','−8']],['·','x','4'],w=(70,80,80))),
 b('Dördünü topla.','3x^{2} + 12x − 2x − 8','benzer terimler: 12x − 2x = 10x','3x^{2} + 10x − 8'),
 b('İki eksi birden: (x − 3) · (x − 5)','x · x = x^{2}','x · (−5) = −5x','(−3) · x = −3x','(−3) · (−5) = 15'),
 b('Topla.','−5x − 3x = −8x','x^{2} − 8x + 15'),
 a('Son terim artı çıktı, çünkü iki eksi çarpıldı. Orta terim eksi, çünkü iki eksi **toplandı**. İkisi ayrı kural.')],
 q('(x − 4) · (x + 6) hangisine eşittir?',['x^{2} + 2x − 24','x^{2} + 10x − 24','x^{2} − 24'],0,['−4x’in işareti artı alınmış. 6x − 4x olmalı.','Ortadaki iki çarpım unutulmuş: 6x ve −4x.'],'Evet: 6x − 4x = 2x, −4 · 6 = −24.'),
 [a('Tablonun kenarlarına işaretleriyle yaz, sonra her kutuyu tek başına doldur.',tablo([['x','x²','6x'],['−4','−4x','−24']],['·','x','6'],w=(70,80,80))),
  a('Emin değilsen x yerine 10 koy. (10 − 4) · (10 + 6) = 6 · 16 = 96. Açılım da 96 vermeli.')],
 q('(x − 2) · (x − 7) hangisine eşittir?',['x^{2} − 9x − 14','x^{2} − 5x + 14','x^{2} − 9x + 14'],2,['(−2) · (−7) iki eksi: artı olur.','−7x − 2x toplanırken 7’den 2 çıkarılmış. İkisi de eksi.'],'Evet: −7x − 2x = −9x, son terim +14.')),
P(B3_,'Özdeşlik: her sayıda tutan eşitlik',[
 a('x + 3 = 10 eşitliği yalnız x = 7 iken doğrudur. Başka sayıda tutmaz.'),
 a('2 · (x + 3) = 2x + 6 ise farklı. Hangi sayıyı koyarsan koy tutar.',tablo([['1','2 · 4 = 8','2 + 6 = 8'],['5','2 · 8 = 16','10 + 6 = 16'],['10','2 · 13 = 26','20 + 6 = 26']],['x','2 · (x + 3)','2x + 6'],w=(50,120,120))),
 a('x ne olursa olsun doğru olan eşitliğe **özdeşlik** denir. İki yanı aynı şeyin iki ayrı yazılışıdır.'),
 a('Bunun sana büyük bir yararı var: bir açılımdan emin değilsen **sayı koyup dene**.'),
 b('“(x + 3)^{2} = x^{2} + 9” doğru mu? x = 1 koyalım.','sol: (1 + 3)^{2} = 4 · 4 = 16','sağ: 1 + 9 = 10','eşit değil, demek ki yanlış'),
 a('Bir sayıda **tutmaması** yanlış olduğunu gösterir. Bir sayıda tutması ise yetmez, rastlantı olabilir. İkinci bir sayı da dene. 0 ile 1’i seçmezsen daha güvenli.')],
 q('Hangisi özdeşliktir?',['x + 2 = 5','3x = x + 4','3 · (x + 1) = 3x + 3'],2,['Yalnız x = 3 iken doğru. x = 1 koy, tutmaz.','Yalnız x = 2 iken doğru. x = 1 koy: 3 ile 5.'],'Evet: hangi sayıyı koysan iki yan eşit.'),
 [a('“Yirmi” ile “20” aynı şeyin iki yazılışı. Özdeşlik böyledir, hep aynıdır. “Cebimdeki para 20” ise bazen doğrudur, bazen değil.')],
 q('x = 2 koyarak dene. (x + 1)^{2} hangisine eşit **olamaz**?',['x^{2} + 2x + 1','x^{2} + 1','(x + 1) · (x + 1)'],1,['x = 2 için 4 + 4 + 1 = 9. (2 + 1)^{2} de 9, tutuyor.','Karenin anlamı bu: kendisiyle çarpımı. 3 · 3 = 9.'],'Evet: 4 + 1 = 5, ama 3^{2} = 9.')),
P(B3_,'Toplamın karesi',[
 a('(x + 3)^{2}, (x + 3) · (x + 3) demektir. Kenarı x + 3 olan bir **kare** çizelim.',alan(['x','3'],['x','3'],[['x²','3x'],['3x','9']],[96,48],[96,48],[[K1,K2],[K2,K3]])),
 a('Dört parça var: x^{2}, 3x, 3x, 9. İki dikdörtgen birbirinin **aynı**.'),
 b('Topla.','x^{2} + 3x + 3x + 9','x^{2} + 6x + 9'),
 a('Kalıp hep böyledir: birincinin karesi, ikisinin çarpımının **iki katı**, ikincinin karesi.'),
 a('Harflerle: (a + b)^{2} = a^{2} + 2ab + b^{2}. Buradaki ab, “a çarpı b” demek. Buna **tam kare** özdeşliği denir.'),
 b('Birlikte: (x + 7)^{2}','birincinin karesi: x^{2}','çarpımın iki katı: 2 · x · 7 = 14x','ikincinin karesi: 49','x^{2} + 14x + 49'),
 a('En sık yanlış x^{2} + 49 yazmaktır. İki dikdörtgen unutulmuş olur. Ortadaki terim dikdörtgenlerdir.')],
 q('(x + 4)^{2} hangisine eşittir?',['x^{2} + 16','x^{2} + 8x + 16','x^{2} + 4x + 16'],1,['Köşedeki iki kare sayılmış, iki dikdörtgen unutulmuş.','Dikdörtgenlerden biri unutulmuş. İki tane 4x var.'],'Evet: 2 · x · 4 = 8x, 4 · 4 = 16.'),
 [a('Kareyi çiz, kenarlara x ve 4 yaz. Her parçanın alanını içine yaz, sonra hepsini topla.',alan(['x','4'],['x','4'],[['x²','4x'],['4x','16']],[90,54],[90,54],[[K1,K2],[K2,K3]]))],
 q('(x + 10)^{2} açılınca x’in katsayısı kaç olur?',['10','100','20'],2,['İki dikdörtgenden yalnız biri alınmış.','100, son terim: 10 · 10.'],'Evet: 2 · 10 = 20.')),
P(B3_,'x’in önünde sayı varsa',[
 a('(2x + 3)^{2}. Kalıp değişmez. Yalnız “birinci” artık x değil, **2x**.'),
 b('Önce birincinin karesi. Dikkat, 2’nin de karesi alınır.','(2x)^{2} = 2x · 2x','2 · 2 = 4, x · x = x^{2}','4x^{2}'),
 b('Sonra çarpımın iki katı ve ikincinin karesi.','2 · 2x · 3 = 12x','3 · 3 = 9','4x^{2} + 12x + 9'),
 a('Şekilde de aynı: iki dikdörtgenin her biri 2x · 3 = 6x.',alan(['2x','3'],['2x','3'],[['4x²','6x'],['6x','9']],[110,44],[110,44],[[K1,K2],[K2,K3]])),
 b('x = 1 koyup doğrula.','sol: (2 + 3)^{2} = 25','sağ: 4 + 12 + 9 = 25','tuttu'),
 a('Sık yapılan yanlış (2x)^{2} yerine 2x^{2} yazmaktır. Kenarı 2x olan karede dört tane x^{2} vardır.')],
 q('(3x)^{2} hangisine eşittir?',['9x^{2}','3x^{2}','6x'],0,['Yalnız x’in karesi alınmış. 3x · 3x yap.','2 ile çarpılmış. Kare, kendisiyle çarpmaktır.'],'Evet: 3 · 3 = 9, x · x = x^{2}.'),
 [a('Kenarı 3x olan kareyi x’lik karelere böl. Her sırada 3 tane, 3 sıra. Say.',alan(['x','x','x'],['x','x','x'],[['x²']*3]*3,[44]*3,[44]*3,[[K1]*3]*3))],
 q('(3x + 2)^{2} açılınca ortadaki terim ne olur?',['6x','5x','12x'],2,['3x · 2 = 6x doğru, ama bundan iki tane var.','3 ile 2 toplanmış. Çarp, sonra iki katını al.'],'Evet: 2 · 3x · 2 = 12x.')),
P(B3_,'Farkın karesi',[
 a('Şimdi (x − 5)^{2}. Yine kendisiyle çarp: (x − 5) · (x − 5)'),
 b('Dört çarpım yapalım.','x · x = x^{2}','x · (−5) = −5x','(−5) · x = −5x','(−5) · (−5) = 25'),
 b('Topla.','−5x − 5x = −10x','x^{2} − 10x + 25'),
 a('Toplamın karesine çok benziyor. Yalnız **ortadaki** terim eksi oldu. Son terim **artı**, çünkü iki eksi çarpıldı.',tablo([['(x + 5)²','x² + 10x + 25'],['(x − 5)²','x² − 10x + 25']],w=(100,150))),
 a('Harflerle: (a − b)^{2} = a^{2} − 2ab + b^{2}.'),
 b('Birlikte: (5x − 2)^{2}','birincinin karesi: 25x^{2}','çarpımın iki katı: 2 · 5x · 2 = 20x, eksi','ikincinin karesi: 4','25x^{2} − 20x + 4'),
 b('x = 6 ile (x − 4)^{2} = x^{2} − 8x + 16’yı deneyelim.','sol: (6 − 4)^{2} = 4','sağ: 36 − 48 + 16 = 4, tuttu')],
 q('(x − 3)^{2} hangisine eşittir?',['x^{2} − 9','x^{2} − 6x + 9','x^{2} − 6x − 9'],1,['Ortadaki terim unutulmuş. Dört çarpım yap.','Son terim iki eksinin çarpımı: (−3) · (−3).'],'Evet: orta −6x, son terim +9.'),
 [a('Kenarı x olan kareden iki şerit kesip küçük bir kare bırakıyorsun. Kalan kare (x − 3)^{2}.',alan(['x − 3','3'],['x − 3','3'],[['kalan',''],['','9']],[100,40],[100,40],[[K1,K2],[K2,K3]],f=14)),
  a('Üstten 3x, yandan 3x çıkarınca köşedeki 9’u **iki kez** çıkarmış olursun. Bir tanesini geri ekle: x^{2} − 6x + 9.')],
 q('(2x − 5)^{2} açılınca x’in katsayısı kaç olur?',['−20','−10','20'],0,['2x · 5 = 10x doğru, iki tane var. İki katını al.','Büyüklük doğru. Orta terimin işareti eksi.'],'Evet: 2 · 2x · 5 = 20x, eksi.')),
P(B3_,'Biri artı biri eksi: orta kaybolur',[
 a('Bu kez iki parantez **neredeyse** aynı: (x + 3) · (x − 3). Biri toplam, biri fark.'),
 b('Dört çarpım yapalım.','x · x = x^{2}','x · (−3) = −3x','3 · x = 3x','3 · (−3) = −9'),
 a('Ortadakilere bak: −3x + 3x = 0. Biri 3 adım geri, öteki 3 adım ileri. **Birbirini götürdüler.**'),
 b('Kalan iki terim:','x^{2} − 9','yani x^{2} − 3^{2}'),
 a('Harflerle: (a − b) · (a + b) = a^{2} − b^{2}. Adı **iki kare farkı**. İki kare var, aralarında eksi.'),
 b('Birlikte: (2x − 5) · (2x + 5)','birincinin karesi: (2x)^{2} = 4x^{2}','ikincinin karesi: 25','aralarına eksi: 4x^{2} − 25'),
 a('Üç kalıbı ayır. Orta terim yalnız **işaretler farklıysa** kaybolur.',tablo([['(x + 3)²','x² + 6x + 9'],['(x − 3)²','x² − 6x + 9'],['(x + 3)(x − 3)','x² − 9']],w=(125,130)))],
 q('(x − 8) · (x + 8) hangisine eşittir?',['x^{2} − 64','x^{2} − 16x + 64','x^{2} + 64'],0,['Bu (x − 8)^{2}. Burada parantezlerin biri artı.','−8 · 8 farklı işaretli, sonuç eksi.'],'Evet: orta gitti, x^{2} − 8^{2}.'),
 [a('Kendin doldur, ortadaki iki kutuya bak.',tablo([['x','x²','8x'],['−8','−8x','−64']],['·','x','8'],w=(70,80,80))),
  a('8x ile −8x toplanınca sıfır eder.')],
 q('Kenarı x olan karenin bir kenarı 5 uzatılıyor, öteki kenarı 5 kısaltılıyor. Alan nasıl değişir?',['Değişmez','25 artar','25 azalır'],2,['Çevre aynı kalır ama alan değişir. (x + 5) · (x − 5) çarpımını yap.','Büyüklük doğru. x^{2} − 25, x^{2}’den büyük mü küçük mü?'],'Evet: x^{2} − 25, 25 daha az.')),
P(B3_,'İki kare farkını makasla görelim',[
 a('Kenarı a olan kare karton al. Köşesinden kenarı b olan küçük kareyi kes at. Kalan: a^{2} − b^{2}.',lsekil(1)),
 a('Kalan parçayı yatay kes. Altta geniş bir dikdörtgen, üstte küçük bir dikdörtgen olur.',lsekil(2)),
 a('Sarı parçayı çevir, mavinin yanına koy. Tam oturur, çünkü ikisinin de bir kenarı a − b.',lsekil(3)),
 a('Yeni dikdörtgenin kenarları a + b ve a − b. Karton aynı karton: a^{2} − b^{2} = (a − b) · (a + b)'),
 b('Sayıyla dene. a = 7, b = 3 olsun.','a^{2} − b^{2} = 49 − 9 = 40','(7 − 3) · (7 + 3) = 4 · 10','o da 40, tuttu'),
 a('Bir şey daha: yeni dikdörtgenin çevresi 2 · (a + b + a − b) = 4a. Yani büyük karenin çevresiyle **aynı**. Alan değişse de çevre değişmemiş.')],
 q('Kenarı 10 cm olan kareden, kenarı 4 cm olan kare kesiliyor. Kalan parça hangi dikdörtgene dönüşür?',['6 cm’ye 10 cm','6 cm’ye 14 cm','6 cm’ye 6 cm'],1,['Bu yalnız alttaki parça. Kesilen üst parça da yanına eklenir.','Bir kenar fark, öteki toplam: 10 + 4.'],'Evet: 10 − 4 = 6 ve 10 + 4 = 14.'),
 [b('Alanla kontrol et. Kalan alan belli.','10 · 10 = 100','4 · 4 = 16','100 − 16 = 84','hangi iki kenarın çarpımı 84?'),
  a('6 · 10 = 60 ve 6 · 6 = 36 az kalır.')],
 q('9^{2} − 1^{2} hangisine eşittir?',['8 · 8','8 · 9','8 · 10'],2,['İkisi de fark alınmış. Çarpanlardan biri toplam olmalı.','İkinci çarpan 9 değil, 9 + 1.'],'Evet: (9 − 1) · (9 + 1) = 80, 81 − 1 de 80.')),
P(B3_,'Kalıplarla kısa hesap',[
 a('52 · 48 kâğıtsız yapılabilir mi? İkisi de 50’ye **2 uzaklıkta**. Biri 50 + 2, öteki 50 − 2.',S(66,L(40,30,280,30),*[L(x,24,x,36) for x in (80,160,240)],T(80,54,'48',15),T(160,54,'50',15),T(240,54,'52',15),T(120,20,'2',14),T(200,20,'2',14))),
 b('İki kare farkı kalıbına oturdu.','(50 + 2) · (50 − 2) = 50^{2} − 2^{2}','2500 − 4 = 2496'),
 b('Tersi de işe yarar: 37^{2} − 27^{2}','(37 − 27) · (37 + 27)','10 · 64 = 640'),
 b('Tam kareyle: 51^{2} = (50 + 1)^{2}','kareler: 2500 ve 1','çarpımın iki katı: 2 · 50 · 1 = 100','topla: 2601'),
 a('Sınavda harfle sorarlar: a + b = 12, a − b = 5 ise a^{2} − b^{2} kaç? a ile b’yi bulmana **gerek yok**.'),
 b('Kalıbı yaz, yerine koy.','a^{2} − b^{2} = (a − b) · (a + b)','5 · 12 = 60')],
 q('a + b = 9 ve a − b = 4 ise a^{2} − b^{2} kaçtır?',['65','36','13'],1,['81’den 16 çıkarılmış. Verilenler a ile b değil, toplam ve fark. İkisini çarp.','İkisi toplanmış. Kalıpta çarpma var.'],'Evet: 4 · 9 = 36.'),
 [a('Kesip birleştirdiğin dikdörtgeni hatırla. Kenarları toplam ve farktı. Alanı için kenarları çarparsın.',lsekil(3))],
 q('31 · 29 hangisine eşittir?',['30^{2} − 1^{2}','30^{2} + 1^{2}','31^{2} − 29^{2}'],0,['(30 + 1) · (30 − 1) çarpımında son terim eksi olur.','31^{2} − 29^{2}, 2 · 60 eder. 31 · 29 değil.'],'Evet: (30 + 1) · (30 − 1) = 899.')),
P(B4_,'Ortak çarpanı paranteze almak',[
 a('3 · 5 = 15. Çarpılan 3 ile 5’e **çarpan** denir. 15’i 3 · 5 diye yazmak, onu **çarpanlarına ayırmaktır**.'),
 a('İfadelerde de geriye gideceğiz. 3 · (x + 2) = 3x + 6 yapıyorduk. Şimdi 3x + 6’dan 3 · (x + 2)’ye döneceğiz.'),
 b('6x + 10. İki terimi de **artansız** bölen sayı var mı?','6 = 2 · 3, 10 = 2 · 5','ikisinde de 2 var','2’yi öne al: 2 · (3x + 5)'),
 a('Parantezin içini bulmak için her terimi öne aldığın sayıya **böl**: 6x ÷ 2 = 3x, 10 ÷ 2 = 5.',alan(['3x','5'],['2'],[['6x','10']],[110,70],[50])),
 b('Birlikte: 12x − 18','ikisini de bölen en büyük sayı: 6','12x ÷ 6 = 2x','−18 ÷ 6 = −3','6 · (2x − 3)'),
 a('Kontrolü hazır: geri çarp. 6 · 2x = 12x, 6 · (−3) = −18. İlk ifadeye dönüyorsan doğru.'),
 a('**En büyük** ortak böleni al. 2 alsan 2 · (6x − 9) olur. Yanlış değil ama yarım kalmış: içeride hâlâ ortak 3 var.')],
 q('10x + 15 ifadesinin çarpanlarına ayrılmış hâli hangisidir?',['5 · (2x + 15)','10 · (x + 5)','5 · (2x + 3)'],2,['15 bölünmeden kalmış. Onu da 5’e böl.','15, 10’a artansız bölünmez. Geri çarp: 10x + 50 çıkar.'],'Evet: 10x ÷ 5 = 2x, 15 ÷ 5 = 3.'),
 [a('10 elma ve 15 armutu eş tabaklara böl, hepsi aynı olsun. En çok 5 tabak olur. Her tabakta 2 elma, 3 armut.'),
  a('Tabak sayısı parantezin önü, bir tabağın içi parantezin içi.')],
 q('8x − 20 ifadesinin çarpanlarına ayrılmış hâli hangisidir?',['4 · (2x − 20)','4 · (2x − 5)','4 · (4x − 5)'],1,['20 bölünmeden kalmış. 20 ÷ 4 yap.','8x ÷ 4 = 2x eder. 8’den 4 çıkarılmaz.'],'Evet: 8x ÷ 4 = 2x, 20 ÷ 4 = 5.')),
P(B4_,'Ortak çarpan harf de olabilir',[
 a('x^{2} + 5x. Sayılarda ortak yok (1 ve 5). Ama iki terimde de **x** var.'),
 b('x^{2}’yi aç, x’i gör.','x^{2} = x · x','5x = x · 5','ortak x’i öne al: x · (x + 5)'),
 a('x^{2} ÷ x = x olur. İki tane x’ten biri öne çıktı, biri içeride kaldı.',alan(['x','5'],['x'],[['x²','5x']],[80,90],[80])),
 b('Hem sayı hem harf: 6x^{2} + 9x','sayılar: 6 ile 9’un ortağı 3','harf: ikisinde de x var','ortak çarpan: 3x','içeri: 6x^{2} ÷ 3x = 2x, 9x ÷ 3x = 3'),
 a('Sonuç: 6x^{2} + 9x = 3x · (2x + 3). Geri çarp: 3x · 2x = 6x^{2}, 3x · 3 = 9x. Tuttu.'),
 b('Terimin kendisi öne çıkarsa yerine **1** kalır: 4x^{2} + x','ortak: x','4x^{2} ÷ x = 4x, x ÷ x = 1','x · (4x + 1)'),
 a('Bir terimde harf yoksa harf ortak olamaz: 4x^{2} + 6 = 2 · (2x^{2} + 3).')],
 q('5x^{2} + 10x ifadesinin çarpanlarına ayrılmış hâli hangisidir?',['5x · (x + 2)','5x · (x + 10)','5 · (x^{2} + 10)'],0,['10x bölünmemiş. 10x ÷ 5x = 2.','10x’teki x kaybolmuş. İki terimde de x var, onu da öne al.'],'Evet: 5x^{2} ÷ 5x = x, 10x ÷ 5x = 2.'),
 [b('Her terimi en küçük parçalarına aç.','5x^{2} = 5 · x · x','10x = 5 · 2 · x','ikisinde de olanlar: 5 ve x','kalanlar: x ve 2'),
  a('İkisinde de olanlar parantezin önüne, kalanlar içine.')],
 q('6x^{2} − 8x ifadesinin çarpanlarına ayrılmış hâli hangisidir?',['2x · (3x − 8)','2x · (3x − 4)','2x · (4x − 8)'],1,['8x bölünmemiş. 8x ÷ 2x = 4.','6’dan 2 çıkarılmış. 6x^{2} ÷ 2x yap.'],'Evet: 3x ve −4 içeride kaldı.')),
P(B4_,'İki kare farkını tanımak',[
 a('x^{2} − 49’da ortak çarpan yok. Ama tanıdık bir hâli var: iki terim, arada **eksi**, ikisi de **kare**.'),
 a('49 = 7 · 7 = 7^{2}. “49, neyin karesi?” diye sorunca cevap 7’dir. Bu 7’ye 49’un **karekökü** denir. Yazılışı √{49} = 7.'),
 b('Kalıbı tersten yaz: bir fark, bir toplam.','x^{2} − 7^{2}','(x − 7) · (x + 7)'),
 a('Sık çıkan kareler. Şimdilik buraya bak, zamanla aklında kalır.',tablo([['1','4','9','16','25','36'],['1','2','3','4','5','6'],['49','64','81','100','121','144'],['7','8','9','10','11','12']],w=(48,48,48,48,48,48))),
 b('x’in önünde sayı varsa: 16x^{2} − 9','16x^{2} neyin karesi? 4x · 4x','9 neyin karesi? 3','(4x − 3) · (4x + 3)'),
 b('Birinci bir parantez de olabilir: (x + 5)^{2} − 3^{2}','fark: x + 5 − 3 = x + 2','toplam: x + 5 + 3 = x + 8','(x + 2) · (x + 8)'),
 a('Arada **artı** varsa bu kalıp olmaz: x^{2} + 49 böyle ayrılmaz. x^{2} − 49 ile (x − 7)^{2} de aynı değildir.')],
 q('x^{2} − 81 ifadesinin çarpanlarına ayrılmış hâli hangisidir?',['(x − 9) · (x − 9)','(x − 9) · (x + 9)','x · (x − 81)'],1,['Bu (x − 9)^{2}, ortada −18x çıkar. Biri artı olmalı.','81’de x yok, x öne alınamaz.'],'Evet: 81 = 9^{2}, bir fark bir toplam.'),
 [a('Üç soru sor. İki terim mi? Arada eksi mi? İkisi de kare mi? Üçü de evetse kalıp budur.'),
  b('x^{2} − 81 için:','x^{2}, x’in karesi','81, 9’un karesi','iki parantez aç: (x 9) (x 9)','birine eksi, ötekine artı koy')],
 q('25x^{2} − 4 ifadesinin çarpanlarına ayrılmış hâli hangisidir?',['(5x − 2) · (5x + 2)','(25x − 2) · (x + 2)','(5x − 4) · (5x + 1)'],0,['25x^{2}, 5x’in karesidir. İki parantezin başında da 5x olur.','Geri çarpınca ortada x’li terim kalıyor. İki sayı aynı olmalı.'],'Evet: (5x)^{2} − 2^{2}.')),
P(B4_,'Tam kareyi geri toplamak',[
 a('x^{2} + 10x + 25. Üç terim var. Acaba bir parantezin karesi mi?'),
 b('Sınayalım.','ilk terim x’in karesi','son terim 5’in karesi','orta: 2 · x · 5 = 10x, tuttu','demek ki (x + 5)^{2}'),
 a('Kareyi parçalardan yeniden kurduk. Ortadaki 10x iki eş dikdörtgene bölündü: 5x ve 5x.',alan(['x','5'],['x','5'],[['x²','5x'],['5x','25']],[90,50],[90,50],[[K1,K2],[K2,K3]])),
 b('Katsayılı olsun: 9x^{2} + 30x + 25','9x^{2}, 3x’in karesi','25, 5’in karesi','orta: 2 · 3x · 5 = 30x, tuttu','(3x + 5)^{2}'),
 b('Orta eksiyse parantez de eksili: 4x^{2} − 12x + 9','2x’in karesi ve 3’ün karesi','orta: 2 · 2x · 3 = 12x, tuttu','(2x − 3)^{2}'),
 a('Orta terimi **mutlaka** sına. x^{2} + 8x + 25’te uçlar kare ama orta 10x değil. Tam kare değildir.'),
 a('Karenin alanı böyle verilirse kenarı parantezin içidir. Alan (3x + 5)^{2} ise kenar 3x + 5.')],
 q('x^{2} + 12x + 36 hangisine eşittir?',['(x + 12)^{2}','(x + 36)^{2}','(x + 6)^{2}'],2,['12, orta terimin katsayısı. Yarısını al, karesi 36 mı bak.','36, zaten karesi alınmış sayı. Neyin karesi?'],'Evet: 6^{2} = 36, 2 · 6 = 12.'),
 [a('x’in önünde sayı yoksa kestirme: ortadaki katsayının **yarısını** al. Onun karesi son terimse tam karedir.'),
  b('x^{2} + 12x + 36','12’nin yarısı 6','6 · 6 = 36, son terim bu','x’e ekle, karesini al')],
 q('Alanı x^{2} − 14x + 49 cm^{2} olan karenin bir kenarı kaç santimetredir? (x > 7)',['x − 7','x + 7','x − 49'],0,['Orta terim eksi. Parantezin içi de eksili olur.','49 zaten 7’nin karesi. Kenarda 7 olur.'],'Evet: (x − 7)^{2}, kenar x − 7.')),
P(B4_,'Önce ortak çarpan, sonra kalıp',[
 a('2x^{2} − 18. 18 bir sayının karesi değil, 2x^{2} de değil. Kalıp yok gibi. Ama **ortak çarpan** var.'),
 b('Önce ortak çarpanı al.','2x^{2} − 18 = 2 · (x^{2} − 9)','içeriye bak: x^{2} − 3^{2}','2 · (x − 3) · (x + 3)'),
 a('Demek ki sıra hep aynı.',tablo([['1','Ortak çarpan var mı? Öne al.'],['2','İki terim, arada eksi: kare farkı mı?'],['3','Üç terim: tam kare mi?'],['4','Geri çarp, kontrol et.']],w=(36,264))),
 b('Birlikte: 3x^{2} + 12x + 12','ortak 3: 3 · (x^{2} + 4x + 4)','içerisi: 2 · x · 2 = 4x, tam kare','3 · (x + 2)^{2}'),
 a('Öndeki sayıyı sonuna kadar **taşı**. Sık yapılan yanlış, 2’yi yazmayı unutmaktır.'),
 a('Bir de durma yeri var. Parantezin içi hâlâ ayrılıyorsa iş bitmemiştir. x^{2} + 9 ya da x + 3 gibi kalınca durabilirsin.')],
 q('5x^{2} − 20 ifadesinin tam ayrılmış hâli hangisidir?',['5 · (x^{2} − 4)','5 · (x − 2) · (x + 2)','(x − 2) · (x + 2)'],1,['Doğru yoldasın ama içerisi hâlâ ayrılıyor: x^{2} − 2^{2}.','Öndeki 5 kaybolmuş. Onu sonuna kadar taşı.'],'Evet: önce 5, sonra iki kare farkı.'),
 [a('Paket açmak gibi. Dış ambalaj ortak çarpan. Onu açınca içinden bir paket daha çıkabilir. Bak, o da açılıyor mu?'),
  b('5x^{2} − 20','dış ambalaj: 5','içindeki: x^{2} − 4','o da açılır')],
 q('4x^{2} − 36 ifadesinin tam ayrılmış hâli hangisidir?',['4 · (x − 9) · (x + 9)','4 · (x − 3)^{2}','4 · (x − 3) · (x + 3)'],2,['36 ÷ 4 = 9. 9 neyin karesi? Parantezde o yazılır.','Bir fark bir toplam olmalı. İkisi de fark yazılmış.'],'Evet: 4 · (x^{2} − 9), 9 da 3’ün karesi.')),
P(B5_,'Çerçeve sorusu',[
 a('Şimdi sınavdaki gibi: “Kenarı x cm olan kare fotoğrafın dört yanına 2 cm genişliğinde çerçeve yapılıyor. Çerçevenin alanı kaç cm^{2}?”'),
 a('Önce çiz, ölçüleri yaz.',cerceve()),
 a('Dış kenar x + 2 **değil**. Çerçeve hem solda hem sağda var: x + 4.'),
 a('Çerçeve ortası boş bir şekil. Böyle alanlar hep şöyle bulunur: **büyük eksi küçük**.'),
 b('Hesaplayalım.','büyük: (x + 4)^{2} = x^{2} + 8x + 16','küçük: x^{2}','fark: x^{2} + 8x + 16 − x^{2}','8x + 16'),
 b('İki kare farkıyla da çıkar.','fark: x + 4 − x = 4','toplam: x + 4 + x = 2x + 4','4 · (2x + 4) = 8x + 16'),
 b('Alan verilirse x bulunur: 8x + 16 = 96. İki yana da aynısını yap.','16 çıkar: 8x = 80','8’e böl: x = 10')],
 q('Kenarı x m olan kare havuzun dört yanına 1 m genişliğinde yol yapılıyor. Yolun alanı kaç m^{2}’dir?',['4x + 4','2x + 1','4x'],0,['Yol iki yanda da var. Dış kenar x + 1 değil, x + 2.','Köşelerdeki dört küçük kare unutulmuş.'],'Evet: (x + 2)^{2} − x^{2} = 4x + 4.'),
 [a('Sayıyla dene. Havuzun kenarı 3 olsun. Yolla birlikte 5. Büyük 25, havuz 9, yol 16.',S(148,*[R(95+i*26,8+j*26,26,26,'c-dolu' if 0<i<4 and 0<j<4 else 'c-dolu2',0) for i in range(5) for j in range(5)])),
  a('Şıklara x = 3 koy, 16 vereni ara.')],
 q('Kenarı x olan kare kartonun köşesinden kenarı 5 olan kare kesiliyor. Kalan alan hangisidir?',['(x − 5)^{2}','(x − 5) · (x + 5)','x^{2} − 10'],1,['Bu, kenarı 5 kısalmış kare. Kesilen yalnız köşedeki 25.','5’in karesi 25’tir, 10 değil.'],'Evet: x^{2} − 25, iki kare farkı.')),
P(B5_,'Alan verildi, kenar soruluyor',[
 a('“Dikdörtgen bir tarlanın alanı (x^{2} − 36) m^{2}, bir kenarı (x − 6) m. Çevresi kaç metre?”'),
 a('Alan = kenar · kenar. Yani alanı **çarpanlarına ayırırsan** iki kenar karşına çıkar.'),
 b('Ayıralım.','x^{2} − 36 = (x − 6) · (x + 6)','bir kenar x − 6','öteki kenar x + 6'),
 b('Çevre için dört kenarı topla.','iki kenar: x − 6 + x + 6 = 2x','bundan iki tane: 4x'),
 a('Çok parçalı şekillerde de böyle. Aynı sıradaki kutuların **yüksekliği aynıdır**. Alanı bilinen kenara bölünce öteki kenar çıkar.',alan(['?','4'],['?','?'],[['3x²','12x'],['2x','8']],[90,64],[80,36],[[K1,K2],[K2,K3]])),
 b('Sağ üstten başla: alanı 12x, bir kenarı 4.','üst yükseklik: 12x ÷ 4 = 3x','sol genişlik: 3x^{2} ÷ 3x = x','alt yükseklik: 2x ÷ x = 2','kenarlar: x + 4 ve 3x + 2')],
 q('Alanı x^{2} + 7x olan dikdörtgenin bir kenarı x. Öteki kenarı kaçtır?',['7x','x^{2} + 7','x + 7'],2,['Yalnız ikinci terim alınmış. x’i paranteze al.','Yalnız ikinci terim x’e bölünmüş. x^{2} ÷ x yap.'],'Evet: x · (x + 7).'),
 [a('Kenarı bul demek, “alanı bu kenara böl” demek. Her terimi ayrı ayrı böl.',alan(['x','7'],['x'],[['x²','7x']],[80,100],[80])),
  a('Üstte yazan iki uzunluğu topla: öteki kenar.')],
 q('Alanı 4x^{2} − 25 olan dikdörtgenin bir kenarı 2x + 5. Öteki kenarı kaçtır?',['2x − 5','2x + 5','4x − 5'],0,['İki kenar da toplam olsaydı alan tam kare olurdu.','4x^{2}, 2x’in karesidir. Kenarda 2x olur.'],'Evet: (2x − 5) · (2x + 5).')),
P(B5_,'Dik üçgen, dikdörtgenin yarısı',[
 a('Bir dikdörtgeni köşeden köşeye kes. İki **eş** üçgen çıkar. Köşelerinden biri kitap köşesi gibi olan bu üçgene **dik üçgen** denir.',yarim('6','4')),
 a('Dik üçgenin alanı, dikdörtgenin yarısıdır. Dik köşede buluşan iki kenarı çarp, **2’ye böl**: 6 · 4 = 24, 24 ÷ 2 = 12.'),
 a('Şimdi sınavdaki gibi: “Kare tahtanın dört köşesinden, dik kenarları x ve x + 3 olan dört eş üçgen kesiliyor. Kalan alan kaç?”',kose()),
 a('Tahtanın bir kenarında bir kısa, bir uzun parça var: x + x + 3 = **2x + 3**.'),
 b('Kesilenleri bul. İki üçgen, bir dikdörtgen eder.','iki üçgen: x · (x + 3)','dört üçgen: 2x · (x + 3)','= 2x^{2} + 6x'),
 b('Tahtanın bütün alanı:','(2x + 3)^{2}','= 4x^{2} + 12x + 9'),
 b('Büyük eksi kesilen.','4x^{2} + 12x + 9 − (2x^{2} + 6x)','kareler: 4x^{2} − 2x^{2} = 2x^{2}','x’liler: 12x − 6x = 6x','kalan: 2x^{2} + 6x + 9')],
 q('Dik kenarları 2x ve x + 5 olan dik üçgenin alanı hangisidir?',['2x^{2} + 10x','x^{2} + 5x','x^{2} + 5'],1,['Bu, dikdörtgenin tamamı. Üçgen onun yarısı.','Yarısını alırken 10x’teki x kaybolmuş. İki terimi de 2’ye böl.'],'Evet: 2x · (x + 5) = 2x^{2} + 10x, yarısı x^{2} + 5x.'),
 [a('Önce üçgeni dikdörtgene tamamla. Sarı üçgenin aynısından bir tane daha koy, dikdörtgen olur.',yarim('2x','x + 5')),
  a('x = 1 ile dene. Kenarlar 2 ve 6 olur. Dikdörtgen 12, üçgen 6. Şıklardan 6 veren hangisi?')],
 q('Dik kenarları x ve 8 olan dik üçgenin alanı hangisidir?',['4x','8x','x + 4'],0,['Bu, dikdörtgenin tamamı. Yarısını al.','Toplama yapılmış. Alan için kenarlar çarpılır, sonra 2’ye bölünür.'],'Evet: x · 8 = 8x, yarısı 4x.')),
P(B5_,'Köşeleri kesip kutu yapmak',[
 a('Kare kartonun kenarı x + 4 cm. Dört köşesinden kenarı 2 cm olan kareler kesiliyor. Kenarlar yukarı katlanınca **üstü açık** bir kutu oluyor.',kutu()),
 a('Bir kenardan iki köşe gitti: x + 4 − 2 − 2 = x. Kutunun tabanı, kenarı x olan karedir.'),
 b('Dış yüzün alanı, kesimden sonra kalan kartonun alanıdır.','karton: (x + 4)^{2} = x^{2} + 8x + 16','kesilen: 4 · 2 · 2 = 16','kalan: x^{2} + 8x'),
 b('Parça parça bulunca da aynı çıkmalı.','taban: x · x = x^{2}','bir yan yüz: x · 2 = 2x','dört yan yüz: 4 · 2x = 8x','toplam: x^{2} + 8x'),
 b('Çarpanlarına ayrılmış hâli istenirse:','ortak çarpan x','x · (x + 8)'),
 a('Kutu **kapalıysa** üstte tabanın aynısı bir yüz daha vardır. O zaman 2 taban, 4 yan yüz sayarsın.'),
 b('Kapalı kutu: taban x’e x, yükseklik x + 3.','iki taban: 2x^{2}','dört yan: 4x · (x + 3) = 4x^{2} + 12x','toplam: 6x^{2} + 12x')],
 q('Tabanı kenarı x olan kare, yüksekliği 5 olan **üstü açık** kutunun dış yüzünün alanı hangisidir?',['2x^{2} + 20x','x^{2} + 5x','x^{2} + 20x'],2,['Üstte de bir yüz sayılmış. Bu kutunun üstü açık.','Yalnız bir yan yüz alınmış. Kutunun dört yanı var.'],'Evet: taban x^{2}, dört yan 4 · 5x = 20x.'),
 [a('Kutunun yüzlerini tek tek yaz, hiçbirini unutmazsın.',tablo([['taban','x · x'],['ön ve arka','2 · 5x'],['sağ ve sol','2 · 5x']],['yüz','alan'],w=(110,110))),
  a('Üst satırı var mı? Kutu kapalıysa bir de “kapak” satırı ekle, açıksa ekleme.')],
 q('Tabanı kenarı x olan kare, yüksekliği 4 olan **kapalı** kutunun bütün yüzlerinin alanı hangisidir?',['x^{2} + 16x','2x^{2} + 16x','2x^{2} + 4x'],1,['Üstteki yüz unutulmuş. Kutu kapalı.','Yalnız bir yan yüz alınmış. Dört yan var.'],'Evet: iki taban 2x^{2}, dört yan 4 · 4x = 16x.')),
P(B5_,'Dört eş dikdörtgenin sırrı',[
 a('Kenarları a ve b olan dört eş dikdörtgeni şöyle diz. Dışta büyük bir kare, ortada boş bir kare oluşur.',platform()),
 a('Bir kenarda bir uzun, bir kısa yan yana: büyük karenin kenarı **a + b**.'),
 a('Ortadaki boşlukta uzundan kısa çıkmış: kenarı **a − b**.'),
 b('Büyük kare eksi boşluk, dört dikdörtgeni verir.','(a + b)^{2} − (a − b)^{2}','dört tane ab','yani 4ab'),
 b('“Büyük kare 100, boşluk 36 m^{2}. Bir dikdörtgen kaç m^{2}?”','dördü: 100 − 36 = 64','biri: 64 ÷ 4 = 16'),
 b('Kenarları da bulalım.','a + b = 10, a − b = 6','topla: 2a = 16, a = 8','b = 10 − 8 = 2','8 · 2 = 16, tuttu')],
 q('Aynı dizilişte büyük karenin alanı 81, boşluğun alanı 25 cm^{2}. Bir dikdörtgenin alanı kaç cm^{2}’dir?',['56','14','45'],1,['Bu dört dikdörtgenin toplamı. Birini bul.','Karelerin kenarları çarpılmış: 9 · 5. Alanları çıkar, sonra 4’e böl.'],'Evet: 81 − 25 = 56, 56 ÷ 4 = 14.'),
 [a('Hiç formül düşünme. Büyük kareden ortadaki deliği çıkar. Kalan yerde kaç eş parça var? Say, o kadara böl.')],
 q('a + b = 11, a − b = 3 ise a kaçtır?',['8','4','7'],2,['11’den 3 çıkarılmış. İkisini **topla**: 2a eder.','Bu b. 11 − 7 = 4. Soru a’yı istiyor.'],'Evet: 2a = 14, a = 7.')),
P(B5_,'Karoları kareye tamamlamak',[
 a('Kenarı x olan 1 kare, kenarları x ve 1 olan 6 dikdörtgen karo var. Bunlarla büyük bir kare yapmak istiyoruz.'),
 a('6 dikdörtgeni iki kenara **eşit** paylaştır: 3 sağa, 3 alta. Köşede boşluk kalır.',alan(['x','3'],['x','3'],[['x²','3x'],['3x','?']],[96,48],[96,48],[[K1,K2],[K2,'c-cizgi']])),
 b('Köşedeki boşluk kaç tane 1’e 1 karoyla dolar?','boşluğun kenarı 3','3 · 3 = 9 karo'),
 b('Harfle yazalım.','x^{2} + 6x + 9 = (x + 3)^{2}','büyük karenin kenarı x + 3'),
 a('Demek ki eksik sayı, x’in katsayısının **yarısının karesidir**. (x^{2}’nin önünde sayı yoksa böyledir.)'),
 b('Elinde bir miktar varsa çıkar: x^{2} + 10x + 20 tam kare olsun diye kaç eklenir?','10’un yarısı 5, karesi 25','25 − 20 = 5')],
 q('x^{2} + 8x ifadesine kaç eklenirse tam kare olur?',['16','64','4'],0,['8’in kendisinin karesi alınmış. Önce yarısını al.','Yarısı alınmış, karesi alınmamış.'],'Evet: yarısı 4, karesi 16: (x + 4)^{2}.'),
 [a('8 dikdörtgeni paylaştır: 4 sağa, 4 alta. Köşede 4’e 4 bir boşluk var. Onu doldur.',alan(['x','4'],['x','4'],[['x²','4x'],['4x','?']],[90,54],[90,54],[[K1,K2],[K2,'c-cizgi']]))],
 q('x^{2} + 12x + 30 ifadesine kaç eklenirse tam kare olur?',['36','6','114'],1,['Gereken toplam 36. Elinde zaten 30 var.','12’nin karesi alınmış: 144. Önce yarısını al.'],'Evet: 36 − 30 = 6.')),
P(B5_,'Sıralı sayılara harf vermek',[
 a('Takvimde bir güne **n** diyelim. Sağındaki gün n + 1. Altındaki gün bir hafta sonradır: n + 7.',tablo([['n','n + 1','n + 2'],['n + 7','n + 8','n + 9'],['n + 14','n + 15','n + 16']],w=(80,80,80))),
 a('Sol üstteki dört kutuya bak: n, n + 1, n + 7, n + 8. **Çapraz** çarp: sağ üst · sol alt. Bundan sol üst · sağ altı çıkar.'),
 b('Harfle yapalım.','(n + 1)(n + 7) = n^{2} + 8n + 7','n · (n + 8) = n^{2} + 8n','fark: 7'),
 a('n’li terimler birbirini götürdü. Hangi günden başlarsan başla sonuç **7**. Örnek n = 3: 4 · 10 − 3 · 11 = 40 − 33 = 7.'),
 a('Büyüyen şekillerde n, **kaçıncı adım** olduğunu söyler. Kenar hep adımdan 2 fazlaysa n. adımda kenar n + 2’dir.',tablo([['adım','1','2','3','n'],['kenar','3','4','5','n + 2']],w=(70,45,45,45,65))),
 b('Bu karelerin dört köşesinden birer karo eksikse:','(n + 2)^{2} − 4','(n + 2)^{2} − 2^{2}, iki kare farkı','(n + 2 − 2) · (n + 2 + 2)','n · (n + 4)'),
 a('Bulduğun kuralı **ilk üç adımda** dene. Yalnız ilk adımda tutan bir yazı seni yanıltabilir.')],
 q('İçi dolu karelerin kenarı 1. adımda 2, 2. adımda 3, 3. adımda 4 karo. n. adımda kaç karo vardır?',['(n + 1)^{2}','n^{2} + 1','(n + 2)^{2}'],0,['Kenar n + 1 olur ama bütün kenarın karesi alınır. n = 1 koy, 4 çıkmalı.','n = 1 koy: 9 çıkar. Birinci adımda 2’ye 2, yani 4 karo var.'],'Evet: kenar n + 1, karo sayısı (n + 1)^{2}.'),
 [a('İki satırlı bir tablo yap. Üstte adım, altta kenar. Adımdan kenara nasıl gidiliyor: kaç ekleniyor?',tablo([['adım','1','2','3'],['kenar','2','3','4']],w=(80,50,50,50))),
  a('Sonra n yerine 1, 2 ve 3 koy. Üçünde de tutan yazı aradığındır.')],
 q('İçi dolu karelerin kenarı 1. adımda 4, 2. adımda 5, 3. adımda 6 karo. n. adımda kaç karo vardır?',['(n + 4)^{2}','(n + 3)^{2}','n^{2} + 9'],1,['n = 1 koy: kenar 5 çıkar. Birinci adımda kenar 4.','n = 1 koy: 10 çıkar. Birinci adımda 16 karo var.'],'Evet: kenar hep adımdan 3 fazla.')),
P(B5_,'Tam sayı deniyorsa çarpanları dene',[
 a('“Taşlarla içi dolu iki kare diziyorsun. Büyük karede 21 taş fazla var. İki karede toplam en az kaç taş vardır?”'),
 b('Kenarlardaki taş sayılarına a ve b de.','a^{2} − b^{2} = 21','(a − b) · (a + b) = 21'),
 a('Taşın yarısı olmaz: a ile b **tam sayıdır**. Çarpımı 21 olan çiftler 1 · 21 ve 3 · 7. Küçük sayı fark, büyük sayı toplamdır.'),
 b('1 · 21 olursa:','a − b = 1, a + b = 21','topla: 2a = 22, a = 11','b = 21 − 11 = 10'),
 b('3 · 7 olursa:','a − b = 3, a + b = 7','topla: 2a = 10, a = 5','b = 7 − 5 = 2'),
 b('Taşları say, az olanı seç.','11^{2} + 10^{2} = 121 + 100 = 221','5^{2} + 2^{2} = 25 + 4 = 29','en az 29 taş'),
 a('Bu yol yalnız **tam sayılarda** işler: taş, kişi, kutu. Uzunluk 2,5 gibi de olabilir, orada başka bilgi gerekir.')],
 q('a ve b sıfırdan büyük tam sayılar, a^{2} − b^{2} = 15. a hangisi **olabilir**?',['5','6','4'],2,['25 − 15 = 10. Hangi tam sayının karesi 10? Yok.','36 − 15 = 21. Hangi tam sayının karesi 21? Yok.'],'Evet: 3 · 5 = 15, a = 4 ve b = 1.'),
 [b('Çarpımı 15 olan çiftleri yaz, her birinden a’yı bul.','1 · 15: 2a = 1 + 15','3 · 5: 2a = 3 + 5','iki çift de bir a verir')],
 q('a ve b sıfırdan büyük tam sayılar. (a − b) · (a + b) = 35 ve a − b = 5 ise a kaçtır?',['6','7','1'],0,['7, a + b’dir. Fark ile toplamı topla: 2a çıkar.','Bu b. Soru a’yı istiyor.'],'Evet: a + b = 7, 2a = 12, a = 6.')),
P(B5_,'Soruya nereden başlarım?',[
 a('Uzun soruda sırayla git: **çiz**, ölçüleri **harfle yaz**, istenen **alan mı çevre mi** bak, kalıbı ara.'),
 a('“Bir terzi iki kare kumaşın etrafına toplam 60 dm şerit dikiyor. Büyüğün alanı küçükten 45 dm^{2} fazla. Küçüğün alanı kaç?”',S(118,R(50,8,84,84,'c-dolu',0),R(190,38,54,54,'c-dolu2',0),T(92,55,'a²',16),T(217,70,'b²',16),T(92,110,'kenarı a',14),T(217,110,'kenarı b',14))),
 b('Şerit **çevredir**. Kenarlara a ve b diyelim.','4a + 4b = 60','4’e böl: a + b = 15'),
 b('Alan farkı iki kare farkıdır.','a^{2} − b^{2} = 45','(a − b) · (a + b) = 45','(a − b) · 15 = 45','a − b = 3'),
 b('Toplam 15, fark 3.','topla: 2a = 18, a = 9','b = 15 − 9 = 6','küçüğün alanı: 6 · 6 = 36 dm^{2}'),
 a('Kontrol: 81 − 36 = 45, tuttu. Soru **küçüğün alanını** istedi, kenarını değil.'),
 a('Takılırsan x yerine 10 gibi bir sayı koyup şıkları dene. Ama iki şık aynı çıkarsa başka bir sayıyla yeniden bak.')],
 q('İki karenin çevreleri toplamı 40 cm, alanları farkı 20 cm^{2}. Kenarları farkı kaç santimetredir?',['20','2','6'],1,['20 alan farkı. Onu a + b’ye böl.','Bu büyük karenin kenarı. Soru farkı istiyor.'],'Evet: a + b = 10, 20 ÷ 10 = 2.'),
 [b('Çevreden toplama geç.','4a + 4b = 40','a + b = 10','fark kaçla çarpılınca 20 eder?','… · 10 = 20')],
 q('Kenarları 2x ve x + 3 olan kartondan, kenarı x olan kare kesiliyor. Kalan alan hangisidir?',['x^{2} + 3','2x^{2} + 6x','x^{2} + 6x'],2,['6x’teki x kaybolmuş. 2x · 3 = 6x.','Bu kartonun tamamı. Kesilen x^{2} çıkarılmalı.'],'Evet: 2x^{2} + 6x − x^{2} = x^{2} + 6x.')),
]

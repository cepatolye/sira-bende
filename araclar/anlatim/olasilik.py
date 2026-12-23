from ortak import *
B1_,B2_,B3_,B4_,B5_='Olası durumları saymak','Olasılığı kesirle yazmak','Kartlardan uygun olanı seçmek','0 ile 1 arasında','Sınavdaki gibi sorular'
RENK={'M':'c-dolu','S':'c-dolu2','Y':'c-dolu3','B':'c-cizgi'}
def torba(*sat,alt=None):
    o=[];n=max(len(s) for s in sat);w=n*28+16;o.append(R(160-w/2,6,w,len(sat)*28+12,'c-cizgi',12))
    for j,s in enumerate(sat):
        x0=160-len(s)*14+14
        for i,c in enumerate(s):
            x,y=x0+i*28,26+j*28;o.append(f"<circle class='{RENK[c]}' cx='{x}' cy='{y}' r='11'/>");o.append(T(x,y+4.5,c,12))
    h=len(sat)*28+24
    if alt:o.append(T(160,h+16,alt,14));h+=24
    return S(h,*o)
def kes(x,y,u,d,f=15):return T(x,y-6,u,f)+L(x-13,y,x+13,y)+T(x,y+16,d,f)
def serit(n,k,alt=None,c='c-dolu2'):
    w=240/n;o=[R(40+i*w,8,w,32,c if i<k else 'c-cizgi',0) for i in range(n)]
    return S(68 if alt else 48,*o,*([T(160,60,alt,14)] if alt else []))
def cift(n1,k1,a1,n2,k2,a2):
    o=[]
    for j,(n,k,al) in enumerate([(n1,k1,a1),(n2,k2,a2)]):
        w=220/n;y=8+j*44;o+=[R(14+i*w,y,w,30,'c-dolu2' if i<k else 'c-cizgi',0) for i in range(n)];o.append(T(246,y+20,al,14,a='start'))
    return S(90,*o)
def kart(L_,sec=(),kol=10,alt=None):
    w=30;o=[]
    for i,v in enumerate(L_):
        r,c=divmod(i,kol);m=min(kol,len(L_));x=160-m*w/2+c*w;y=6+r*34
        o.append(R(x+2,y,w-4,28,'c-dolu2' if v in sec else 'c-cizgi',4));o.append(T(x+w/2,y+19,str(v),14))
    h=6+((len(L_)-1)//kol+1)*34
    if alt:o.append(T(160,h+15,alt,14));h+=22
    return S(h,*o)
def cetvel(isaret=()):
    X=lambda v:36+248*v;o=[L(36,52,284,52,'c-vurgu')]
    for v,t in((0,'0'),(.25,'¼'),(.5,'½'),(.75,'¾'),(1,'1')):o+=[L(X(v),45,X(v),59),T(X(v),78,t,15)]
    o+=[T(36,26,'imkânsız',13),T(160,26,'yarı yarıya',13),T(284,26,'kesin',13)]
    for v in isaret:o.append(f"<circle class='c-dolu2' cx='{X(v):g}' cy='52' r='7'/>")
    return S(88,*o)
def kesirad():
    return S(92,T(150,36,'3',26),L(130,46,170,46),T(150,74,'5',26),L(176,28,206,28),T(212,33,'pay: istenen',13,a='start'),L(176,66,206,66),T(212,71,'payda: hepsi',13,a='start'))
def izgara(sut,sat,dolu,b=26,c='c-dolu2',yaz=None):
    x0=160-sut*b/2;o=[R(x0+i*b,6+j*b,b,b,c if dolu(j,i) else 'c-cizgi',0) for j in range(sat) for i in range(sut)]
    h=sat*b+12
    if yaz:o.append(T(160,h+14,yaz,14));h+=22
    return S(h,*o)
def kutular(k1,k2,a1,a2):
    o=[]
    for x,k,al in((8,k1,a1),(168,k2,a2)):
        o.append(R(x,6,144,72,'c-cizgi',10));m=5
        for i,c in enumerate(k):
            r,s=divmod(i,m);cx,cy=x+20+s*26,24+r*18
            o.append(f"<circle class='{RENK[c]}' cx='{cx}' cy='{cy}' r='7'/>")
        o.append(T(x+72,96,al,13))
    return S(104,*o)
def boya(n,mavi,sari=(),kol=8,alt=None):
    o=[];w=30
    for i in range(1,n+1):
        r,c=divmod(i-1,kol);x=160-kol*w/2+c*w;y=6+r*30
        o+=[R(x,y,w,30,'c-dolu2' if i in sari else 'c-dolu' if i in mavi else 'c-cizgi',0),T(x+15,y+20,str(i),14)]
    h=12+((n-1)//kol+1)*30
    if alt:o.append(T(160,h+13,alt,14));h+=22
    return S(h,*o)
def iki_yan(sol,sag):
    o=[];t=lambda k:sum(26 if c=='x' else 30 for c in k)+3*(len(k)-1);x=160-(t(sol)+t(sag)+40)/2
    for n,k in enumerate((sol,sag)):
        for c in k:w=26 if c=='x' else 30;o+=[R(x,8,w,30,'c-dolu2' if c=='x' else 'c-dolu3',4),T(x+w/2,28,c,15)];x+=w+3
        if n==0:o.append(T(x+17,29,'=',20));x+=37
    return S(46,*o)
parca=[
P(B1_,'Belki olur, belki olmaz',[
 a('Sabah pencereden baktın, gökyüzü bulutlu. Yağmur yağar mı? Bilmiyorsun. Yağabilir de yağmayabilir de.'),
 a('Bazı işlerin sonucu önceden **bilinmez**. Ama hangisinin daha beklenir olduğunu yine de söyleyebiliriz. Bu konu tam olarak bununla ilgili.'),
 a('Günlük dilde üç söz kullanırız: **olamaz**, **belki**, **mutlaka**.',tablo([['Buzun ateşte donması','olamaz'],['Yarın yağmur yağması','belki'],['Bugünden sonra yarın olması','mutlaka']],w=(210,90))),
 a('Olma şansını **sayıyla** söylemeye **olasılık** denir. “Belki” demek yerine “10’da 3” gibi bir sayı söyleyeceğiz.'),
 b('Birlikte bakalım. İçinde yalnız sarı top olan bir torbadan bakmadan top alıyorsun.','sarı top gelmesi: mutlaka','mavi top gelmesi: olamaz, içeride mavi yok'),
 a('Torbaya bir de mavi top koyalım. Artık sarı da gelebilir mavi de: ikisi için de “belki” deriz.',torba('SSSM'))],
 q('Kutuda yalnız kırmızı ve yeşil kalemler var. Bakmadan bir kalem alıyorsun. Yeşil gelmesi için ne dersin?',['Mutlaka','Belki','Olamaz'],1,['Kutuda kırmızı da var, elin ona da gidebilir.','Kutuda yeşil kalem var, eline gelebilir.'],'Evet: yeşil de gelebilir, kırmızı da.'),
 [a('Kendine iki şey sor. İçeride **hiç** var mı? Yoksa olamaz. İçeride **yalnız** o mu var? Öyleyse mutlaka.'),
  a('İkisi de değilse, yani hem o var hem başkası, cevap “belki”dir.')],
 q('Sepette yalnız elma ve armut var. Bakmadan bir meyve alıyorsun. Portakal gelmesi için ne dersin?',['Belki','Mutlaka','Olamaz'],2,['Elin yalnız sepettekilere değebilir. Portakal orada mı?','Mutlaka demek için sepette yalnız portakal olmalıydı.'],'Evet: sepette hiç portakal yok.')),
P(B1_,'Eline gelebilecek her şeyi say',[
 a('Bir torbada 3 mavi, 2 sarı bilye var. Bakmadan bir tane çekeceksin.',torba('MMMSS')),
 a('Soru şu: eline kaç **ayrı** bilye gelebilir? Renge değil, bilyelere bak. Tek tek say: 1, 2, 3, 4, 5.'),
 a('Eline gelebilecek her bir şeye **olası durum** denir. Burada 5 olası durum var.'),
 a('“İki renk var, demek ki 2 durum” demek sık yapılan bir yanlış. Oysa torbadan **renk** çekmiyorsun, **bilye** çekiyorsun.'),
 a('Aynı renkteki bilyelere numara yapıştırdığını düşün: mavi 1, mavi 2, mavi 3. Üçü de ayrı bilye.'),
 b('Birlikte: kutuda 4 mavi, 3 sarı, 2 yeşil düğme var. Kaç olası durum var?','her düğme bir durum','4 + 3 + 2 = 9','9 olası durum')],
 q('Bir kutuda 5 kırmızı ve 2 beyaz mum var. Bakmadan bir mum alınıyor. Kaç olası durum vardır?',['2','5','7'],2,['2, renk sayısı. Sen renk değil mum alıyorsun.','Beyaz mumlar da eline gelebilir, onları da say.'],'Evet: 5 + 2 = 7 mum, 7 durum.'),
 [a('Beş kişilik bir aileyi düşün. İkisi çocuk, üçü yetişkin. Aralarından biri seçilecek.'),
  a('Seçilebilecek kaç kişi var? “Çocuk ve yetişkin, 2” demezsin. Beş kişinin her biri seçilebilir: 5 durum.')],
 q('Bir tabakta 6 cevizli, 4 fıstıklı kurabiye var. Bakmadan bir kurabiye alınıyor. Kaç olası durum vardır?',['10','2','24'],0,['2, çeşit sayısı. Kurabiyeleri tek tek say.','6 ile 4 çarpılmış. Tabaktakileri saymak için toplarız.'],'Evet: 6 + 4 = 10 kurabiye.')),
P(B1_,'Harf kartları nasıl sayılır?',[
 a('Bazen torbada harf kartları olur. KALE kelimesinin her harfi ayrı karta yazılsa 4 kart olur: K, A, L, E.'),
 a('Aynı harf iki kez geçerse iki **ayrı kart** yazılır. ARABA’da üç tane A var, üçü de sayılır.',kart(list('ARABA'),['A'])),
 b('Birlikte: ARABA için kaç olası durum var?','kartlar: A, R, A, B, A','5 kart, 5 olası durum'),
 a('Bazı sorular **ünlü** harfi sorar. Türkçede sekiz ünlü var: a, e, ı, i, o, ö, u, ü. Öteki harflere **ünsüz** denir.'),
 b('ARABA kartlarının kaçında ünlü harf var?','ünlüler: A, A, A','3 kart, tekrar edenler de sayılır')],
 q('LALE kelimesinin her harfi ayrı karta yazılıyor. Karıştırılan kartlardan biri çekilecek. Kaç olası durum vardır?',['3','2','4'],2,['Harf çeşidi sayılmış. İki L ayrı kartlarda duruyor.','Yalnız ünlüler ya da yalnız L’ler sayılmış. Bütün kartları say.'],'Evet: L, A, L, E: 4 kart.'),
 [a('Kelimeyi harf harf söyle, her harfte masaya bir kart koy. Harf daha önce geçmiş mi diye bakma. Sonra masadaki kartları say.',kart(list('LALE')))],
 q('PAPATYA kelimesinin her harfi ayrı karta yazılıyor. Kartlardan biri çekilecek. Kaç olası durum vardır?',['7','4','3'],0,['Harf çeşidi sayılmış: P, A, T, Y. Tekrar edenler de ayrı karttır.','Yalnız ünlüler sayılmış. Soru bütün kartları istiyor.'],'Evet: P, A, P, A, T, Y, A: 7 kart.')),
P(B1_,'Numaralar nasıl sayılır?',[
 a('Bazen kartlarda numara olur: “1’den 20’ye kadar”. Burada 20 kart vardır.',kart(range(1,21))),
 a('**Dahil** kelimesi “o sayı da içinde” demektir. “1 ve 20 dahil” ise 1 de var, 20 de var.'),
 b('1’den başlamıyorsa dikkat: 10’dan 14’e kadar, 10 ve 14 dahil. Yazıp sayalım.','10, 11, 12, 13, 14','5 tane'),
 a('14 − 10 = 4 çıkıyor, ama kart 5 tane. Çünkü çıkarınca baştaki 10 sayılmıyor.'),
 b('O yüzden **büyükten küçüğü çıkar, 1 ekle**.','14 − 10 = 4','4 + 1 = 5')],
 q('Dolaplar 21’den 30’a kadar numaralı, 21 ve 30 dahil. Kaç dolap vardır?',['9','10','30'],1,['30 − 21 = 9 doğru, ama 21 numaralı dolap sayılmadı. 1 ekle.','1’den 20’ye kadar olan dolaplar burada yok.'],'Evet: 30 − 21 + 1 = 10.'),
 [a('Parmaklarını kullan. 3’ten 5’e kadar say: 3, 4, 5. Üç parmak kalktı. 5 − 3 ise 2. İlk parmak eksik kalıyor.'),
  a('Emin olamazsan sayıları yan yana yaz ve tek tek say. Uzun sürmez, yanılmazsın.',kart([21,22,23,24,25,26,27,28,29,30]))],
 q('Biletler 5’ten 12’ye kadar numaralı, 5 ve 12 dahil. Kaç bilet vardır?',['7','12','8'],2,['12 − 5 = 7 doğru, ama 5 numaralı bilet sayılmadı. 1 ekle.','1, 2, 3 ve 4 numaralı biletler burada yok.'],'Evet: 12 − 5 + 1 = 8.')),
P(B1_,'Hangisinin gelmesi daha beklenir?',[
 a('Torbada 6 mavi, 3 sarı, 3 yeşil top var. Bakmadan bir top çekeceksin. Hangi rengi beklersin?',torba('MMMMMM','SSSYYY')),
 a('En çok maviyi. Çünkü eline değebilecek mavi top daha çok.'),
 a('Aynı torbada sayısı **çok olanın** olasılığı **daha fazladır**. Sayısı **az olanınki daha azdır**.'),
 a('Sarı ile yeşil üçer tane. Sayıları aynıysa olasılıkları da **eşittir**.'),
 b('Birlikte: sepette 5 elma, 8 armut, 5 ayva var.','en çok armut var: olasılığı en fazla','elma 5, ayva 5: olasılıkları eşit'),
 a('“Daha fazla” demek “mutlaka o gelir” demek değildir. Az olan da gelebilir. Yalnız onu daha az bekleriz.')],
 q('Kutuda 7 mavi, 4 siyah, 7 kırmızı kalem var. Bakmadan bir kalem alınıyor. Hangisi doğrudur?',['Siyah gelme olasılığı en fazladır.','Mavi ile kırmızının olasılığı eşittir.','Üç rengin olasılığı da eşittir.'],1,['Siyahtan 4 tane var, ötekilerden daha az.','Üç renk var ama sayıları aynı değil: siyah daha az.'],'Evet: ikisinden de 7 tane var.'),
 [a('Bir çekiliş düşün. Senin adın 5 kâğıtta, arkadaşının adı 1 kâğıtta yazılı. Hanginizin çıkmasını beklersin?'),
  a('Seninkini, çünkü kâğıdın çok. Arkadaşın da çıkabilir ama daha az beklenir. Torbadaki toplar da o kâğıtlar gibidir.')],
 q('Bir sınıfta 14 kız, 11 erkek var. Sınıftan bakmadan bir kişi seçiliyor. Hangisi doğrudur?',['Kız seçilme olasılığı daha fazladır.','İkisinin olasılığı eşittir.','Mutlaka kız seçilir.'],0,['İki çeşit var ama sayıları aynı değil: 14 ve 11.','Sınıfta 11 erkek var, onlardan biri de seçilebilir.'],'Evet: 14, 11’den fazla.')),
P(B1_,'Olasılıkları eşitlemek',[
 a('Bir torbada 3 sarı, 5 mavi top var. İki rengin olasılığı eşit olsun istiyoruz. Ne yapabiliriz?',torba('SSS','MMMMM')),
 a('Aynı torbada olasılıkların eşit olması için **sayılar eşit** olmalı. Sarılar maviye yetişsin.'),
 b('Yetişmesi için kaç sarı eklemeli?','mavi 5, sarı 3','5 − 3 = 2','2 sarı top eklenir'),
 a('Başka yol da var: 2 mavi top **çıkarmak**. O zaman 3 sarı, 3 mavi kalır. Soru hangisini soruyorsa onu yap.'),
 b('Tersinden de sorarlar: 10 sarı, 6 mavi var. Olasılıklar eşitlenene kadar mavi ekleniyor. Son durumda torbada kaç top olur?','10 − 6 = 4 mavi eklenir','mavi de 10 olur','10 + 10 = 20 top')],
 q('Kutuda 4 beyaz, 9 siyah düğme var. İki rengin olasılığı eşit olsun diye kaç beyaz düğme eklenmelidir?',['5','9','13'],0,['Kutuda zaten 4 beyaz var. Yalnız eksik olanı ekle.','4 ile 9 toplanmış. Aradaki farkı bulmalısın.'],'Evet: 9 − 4 = 5.'),
 [a('İki çocuğa eşit ceviz vereceksin. Birinde 9, ötekinde 4 var. Azı olan kaç tane daha almalı?'),
  a('4’ten 9’a kadar say: 5, 6, 7, 8, 9. Beş tane saydın. Fark bu.')],
 q('Kutuda 12 mavi, 7 yeşil boncuk var. Olasılıklar eşit olsun diye kaç mavi boncuk **çıkarılmalıdır**?',['7','19','5'],2,['Yeşil sayısı 7. Mavi de 7 kalmalı, 7 tane çıkarılmamalı.','12 ile 7 toplanmış. Aradaki farkı bul.'],'Evet: 12 − 5 = 7, ikisi de 7 oldu.')),
P(B2_,'Kesri hatırlayalım',[
 a('Olasılığı kesirle yazacağız. O yüzden önce kesri hatırlayalım.'),
 a('Bir çikolatayı 5 eş parçaya böl, 2 parçasını al. Aldığın kısım “5’te 2”dir.',serit(5,2,'5 eş parçanın 2’si')),
 a('Bunu {{2|5}} diye yazarız. Alttaki 5, **kaç eş parça** olduğunu söyler. Üstteki 2, **kaçını aldığını** söyler.'),
 a('Kesirde üstteki sayıya **pay**, alttakine **payda** denir. Akılda kalsın: payda **aşağıda**.'),
 b('Birlikte: 8 dilim pizzanın 3 dilimi yendi. Yenen kısım kaç?','bütün 8 dilim: alta 8','yenen 3 dilim: üste 3','{{3|8}}'),
 a('Hepsi yenseydi {{8|8}} olurdu. Bu, pizzanın tamamıdır, yani **1**. Hiç yenmeseydi {{0|8}} olurdu, yani **0**.')],
 q('10 yumurtanın 3’ü kırıldı. Kırılan yumurtalar bütünün kaçta kaçıdır?',['{{3|7}}','{{3|10}}','{{10|3}}'],1,['7, sağlam yumurtalar. Alta bütün yumurtalar yazılır.','Yerleri değişmiş. Bütün alta, sorulan üste gelir.'],'Evet: bütün 10 altta, kırılan 3 üstte.'),
 [a('Önce **altını** yaz: hepsi kaç? Sonra **üstünü** yaz: sorulan kaç? Bu sırayla gidersen yerleri karışmaz.',serit(10,3,'10 kutu, 3’ü boyalı'))],
 q('Bir duvarda 9 fayans var, 4’ü mavi. Mavi fayanslar bütünün kaçta kaçıdır?',['{{4|5}}','{{9|4}}','{{4|9}}'],2,['5, mavi olmayanlar. Alta fayansların hepsini yaz.','Yerleri değişmiş. Hepsi alta yazılır.'],'Evet: hepsi 9 altta, mavi 4 üstte.')),
P(B2_,'Olasılık kesri: istenen bölü hepsi',[
 a('Torbada 3 sarı, 5 mavi bilye var. Bakmadan çekilen bilyenin sarı olma olasılığı kaçtır?',torba('SSSMMMMM')),
 a('Önce **hepsini** say: 3 + 5 = 8. Eline 8 bilyeden biri gelecek. Bu sayı alta yazılır.'),
 a('Sonra **istenenleri** say. Soru sarıyı soruyor, 3 tane sarı var. Bu sayı üste yazılır.'),
 a('Olasılık {{3|8}}. “8 bilyeden 3’ü işime yarıyor” demektir.'),
 a('Kural çıktı. Olasılık = **istenen durum sayısı** bölü **bütün durumların sayısı**.',kesirad()),
 a('Sorularda **rastgele** sözü geçer. “Bakmadan, seçmeden, gelişigüzel” demektir. Her birinin eline gelme şansı aynıdır.'),
 b('Birlikte: 2 kırmızı, 4 mavi, 5 yeşil kalemden biri rastgele alınıyor. Yeşil olma olasılığı kaç?','hepsi: 2 + 4 + 5 = 11','istenen: yeşil, 5','{{5|11}}')],
 q('Kutuda 4 vişneli, 3 limonlu şeker var. Rastgele alınan şekerin limonlu olma olasılığı kaçtır?',['{{3|4}}','{{4|7}}','{{3|7}}'],2,['Alta yalnız vişneliler yazılmış. Oysa limonlular da eline gelebilir, hepsini say.','4, vişnelilerin sayısı. Soru limonluyu istiyor.'],'Evet: hepsi 7, limonlu 3.'),
 [b('Kâğıda hep şu iki satırı aç, sonra doldur.','Hepsi: 4 + 3 = …','İstenen: limonlu, …','istenen üste, hepsi alta'),
  a('En sık yanlış, alta **öteki rengi** yazmaktır. Alt sayı, istenenleri de içine alır. Bu yüzden payda paydan küçük olamaz.')],
 q('Bir rafta 5 roman, 8 öykü kitabı var. Rastgele alınan kitabın roman olma olasılığı kaçtır?',['{{5|13}}','{{5|8}}','{{8|13}}'],0,['Alta yalnız öyküler yazılmış. Rafta kaç kitap var?','8, öykü kitapları. Soru romanı istiyor.'],'Evet: hepsi 13, roman 5.')),
P(B2_,'Tek bir şey soruluyorsa',[
 a('25 kişilik sınıfta öğretmen rastgele bir kişi seçecek. **Senin** seçilme olasılığın kaç?'),
 b('Kural aynı.','hepsi: 25 kişi','istenen: yalnız sen, 1 kişi','{{1|25}}'),
 a('Sınıftaki herkes için aynı kesir çıkar. Herkesin şansı eşittir. Hepsi eşit şanslı n tane durum varsa her birinin olasılığı {{1|n}} olur. n burada “kaç taneyse o” demek.'),
 a('Şöyle düşünen çok olur: “Ya seçilirim ya seçilmem. İki ihtimal var, demek ki {{1|2}}.” Bu **yanlış**.'),
 a('Seçilmen için 1 kişi var, seçilmemen için 24 kişi. Bu ikisi eşit şanslı değil.',izgara(5,5,lambda j,i:(j,i)==(2,2),20,yaz='25 kişiden biri sensin')),
 a('İki sonuç, ancak **şansları eşitse** {{1|2}} olur. Düzgün bir paranın yazı ya da tura gelmesi böyledir.'),
 b('Zar da böyledir. Zar, yüzlerinde 1’den 6’ya kadar noktalar olan küçük küptür. 4 gelme olasılığı kaç?','yüzler: 1, 2, 3, 4, 5, 6','hepsi 6, istenen 1 tane','{{1|6}}')],
 q('1’den 30’a kadar numaralı 30 eş karttan biri rastgele çekiliyor. 17 numaralı kartın gelme olasılığı kaçtır?',['{{17|30}}','{{1|2}}','{{1|30}}'],2,['17, kartın üstündeki yazı. O karttan kaç tane var?','“Gelir ya da gelmez” iki eşit şans değil. 29 kart gelmemesi için var.'],'Evet: 30 karttan yalnız biri 17.'),
 [a('Büyük bir çekilişte bir biletin var. “Ya çıkar ya çıkmaz, yarı yarıya” diyebilir misin? Hayır, binlerce bilet var.'),
  a('Senin biletin 1 tane. Bütün biletler alta yazılır. Bilet çoksa şansın küçük olur.')],
 q('Bir apartmanda 12 daire var. Yönetici bir daireyi rastgele seçiyor. 5 numaralı dairenin seçilme olasılığı kaçtır?',['{{1|12}}','{{5|12}}','{{1|5}}'],0,['5, dairenin adı gibi. 5 numaralı daireden bir tane var.','Alta bütün daireler yazılır: 12.'],'Evet: 12 daireden yalnız biri.')),
P(B2_,'Kesri sadeleştirmek',[
 a('Torbada 4 sarı, 6 mor top var. Sarı olasılığı {{4|10}}. Ama şıklarda {{4|10}} yok, {{2|5}} var. Yanlış mı yaptın?'),
 a('Hayır. {{4|10}} ile {{2|5}} aynı büyüklükte. Şeritlere bak.',cift(10,4,'4/10',5,2,'2/5')),
 a('10 parçayı ikişer ikişer birleştirdik. 10 parça 5 oldu, boyalı 4 parça 2 oldu. Boyalı yer değişmedi.'),
 a('Kural: üstü ve altı **aynı sayıya bölersen** kesrin değeri değişmez. Buna **sadeleştirme** denir.'),
 b('Birlikte: {{12|30}}','ikisi de 2’ye bölünür: {{6|15}}','ikisi de 3’e bölünür: {{2|5}}','başka ortak bölen yok, bitti'),
 a('Sırayla **2, 3, 5** dene. İkisi de bölünüyorsa böl, yeniden dene. Bölünmüyorsa sonrakine geç. Yetmezse 7 ile 11’i de dene.'),
 a('Yalnız üstü ya da yalnız altı bölersen kesir değişir. Üstten ve alttan **çıkarma** yapmak da olmaz: {{4|10}} ile {{3|9}} aynı değildir.')],
 q('{{6|15}} kesrinin sadeleşmiş hâli hangisidir?',['{{2|5}}','{{3|5}}','{{2|15}}'],0,['6’yı 3’e bölünce 2 olur. Üst ve alt aynı sayıya bölünmeli.','Yalnız üst bölünmüş. 15’i de 3’e böl.'],'Evet: ikisini de 3’e böldün.'),
 [b('Küçük adımlarla: {{8|20}}','ikisi de çift, 2’ye böl: {{4|10}}','yine ikisi de çift: {{2|5}}','2 ile 5’in ortak böleni yok'),
  a('Çift sayı 2’ye bölünür. Sonu 0 ya da 5 olan 5’e bölünür. Rakamlarının toplamı 3’e bölünen sayı 3’e bölünür: 15 için 1 + 5 = 6.')],
 q('Bir kutuda 9 mavi, 3 beyaz çorap var. Rastgele alınan çorabın mavi olma olasılığının en sade hâli hangisidir?',['{{1|3}}','{{1|4}}','{{3|4}}'],2,['Beyaz, maviye bölünmüş. İstenen mavi, alta da hepsi yazılır: {{9|12}}.','Bu, beyaz çorabın olasılığı. Soru maviyi istiyor.'],'Evet: {{9|12}}, ikisini 3’e böldün.')),
P(B2_,'Söylenmeyen sayıyı önce bul',[
 a('Bazen soru istediğin sayıyı vermez, onu senin bulmanı bekler.'),
 a('“40 kitabın 16’sı öykü, **kalanı** roman.” Roman sayısı yazmıyor. “Kalanı” sözü sana çıkarma yap diyor.'),
 b('Seçilen kitabın roman olma olasılığı kaç?','roman: 40 − 16 = 24','hepsi: 40','{{24|40}}: ikisini 8’e böl, {{3|5}}'),
 a('8’e böldük, çünkü 8 ikisini de bölüyor. Göremeseydin üç kez 2’ye bölerdin. Sonuç aynı çıkar.')],
 q('24 saksının 9’u domates, 5’i biber, kalanı patlıcan. Rastgele alınan saksının patlıcan olma olasılığı kaçtır?',['{{7|12}}','{{5|12}}','{{5|7}}'],1,['{{14|24}} bulunmuş. 14, domates ile biberin toplamı. Kalanı bul: 24 − 14.','10, 14’e bölünmüş. Alta bütün saksılar yazılır: 24.'],'Evet: 24 − 9 − 5 = 10, {{10|24}} = {{5|12}}.'),
 [b('Verilenleri bir liste yap, eksik yeri doldur.','domates 9','biber 5','patlıcan ?','hepsi 24'),
  a('9 + 5 = 14. 14’ten 24’e kaç var? İşte patlıcan sayısı o. Sonra istenen üste, hepsi alta.')],
 q('18 balonun 7’si mavi, 5’i sarı, kalanı yeşil. Rastgele alınan balonun yeşil olma olasılığı kaçtır?',['{{1|3}}','{{2|3}}','{{1|2}}'],0,['{{12|18}} bulunmuş. 12, mavi ile sarının toplamı. Yeşili bul: 18 − 12.','Yeşil, ötekilere bölünmüş: {{6|12}}. Alta bütün balonlar yazılır.'],'Evet: 18 − 7 − 5 = 6, {{6|18}} = {{1|3}}.')),
P(B2_,'Bir sayının kesrini bulmak',[
 a('“48 dolabın {{1|3}}’ü dolu.” Kaç dolap dolu, yazmıyor. Onu da önce sen bulacaksın.'),
 a('{{1|3}}, “3 eş parçanın 1’i” demekti. Öyleyse 48 dolabı 3 eş parçaya böleceğiz.',dilim(3)),
 b('Hesaplayalım.','48 ÷ 3 = 16','dolu: 16 dolap'),
 b('Üstte 1’den büyük sayı varsa: 60’ın {{2|5}}’i kaç?','önce alttakine böl: 60 ÷ 5 = 12','bu bir parça, 2 parça al','12 × 2 = 24'),
 a('Bulduğun sayı neyin sayısı, yanına yaz. 48 dolabın 16’sı **dolu**. Soru boş olanı istiyorsa bir adım daha var: 48 − 16 = 32.')],
 q('35 çocuğun {{3|5}}’i yüzme biliyor. Kaç çocuk yüzme biliyor?',['7','21','14'],1,['7, beş eş parçadan biri. Üç parça alacaksın.','14, yüzme bilmeyenler. Soru bilenleri istiyor.'],'Evet: 35 ÷ 5 = 7, 7 × 3 = 21.'),
 [a('Çocukları 5 eş gruba ayır. Bir grupta kaç çocuk olur? Boyalı üç grubu topla.',serit(5,3,'hepsi 35 çocuk, 3 grup boyalı'))],
 q('30 koltuğun {{2|5}}’i dolu. Rastgele seçilen koltuğun **boş** olma olasılığı kaçtır?',['{{2|5}}','{{12|18}}','{{3|5}}'],2,['Bu dolu olma olasılığı: 12 koltuk dolu. Boşlar kaç tane?','Dolu, boşa bölünmüş. İstenen boş üste, hepsi alta: 30.'],'Evet: 12 dolu, 18 boş, {{18|30}} = {{3|5}}.')),
P(B2_,'İki özelliği olanlar: tablo kur',[
 a('Bir otobüste 50 yolcu var: 20 öğrenci, 30 yetişkin. Öğrencilerin 8’i, yetişkinlerin 6’sı ayakta. Bir yolcu rastgele seçilecek.'),
 a('Her yolcunun iki özelliği var: öğrenci mi yetişkin mi, ayakta mı oturuyor mu? Böyle işlerde **tablo** çiz, bilinenleri yerleştir.',tablo([['öğrenci','8','?','20'],['yetişkin','6','?','30']],['','ayakta','oturan','hepsi'],w=(84,70,70,70))),
 b('Boş yerleri çıkararak doldur.','oturan öğrenci: 20 − 8 = 12','oturan yetişkin: 30 − 6 = 24'),
 a('Tablo doldu. Artık soru ne sorarsa kutusuna bakarız.',tablo([['öğrenci','8','12','20'],['yetişkin','6','24','30']],['','ayakta','oturan','hepsi'],w=(84,70,70,70))),
 b('Seçilen yolcunun **oturan bir yetişkin** olma olasılığı kaç?','istenen kutu: 24','bütün yolcular: 50','{{24|50}} = {{12|25}}'),
 a('Alta 30 yazmadık. Seçim bütün yolcular arasından yapılıyor. “**Yetişkinlerden** biri seçiliyor” deseydi alta 30 yazardık. Seçim nereden yapılıyorsa alta o yazılır.')],
 q('Aynı otobüste 50 yolcudan biri rastgele seçiliyor. Seçilenin **ayakta** olma olasılığı kaçtır? (Ayakta: 8 öğrenci, 6 yetişkin.)',['{{7|25}}','{{4|25}}','{{7|18}}'],0,['Yalnız 8 öğrenci sayılmış. Ayakta duran yetişkinler de var.','Alta oturanlar yazılmış: 36. Seçim 50 kişiden yapılıyor.'],'Evet: 8 + 6 = 14, {{14|50}} = {{7|25}}.'),
 [a('Tabloda sorulan kutuya parmağını koy: o **üst** sayı. Sonra seçimin nereden yapıldığına bak: o **alt** sayı.'),
  a('“Ayakta” sorulunca iki kutu birden uygundur, ikisini topla.',tablo([['öğrenci','8'],['yetişkin','6'],['hepsi','14']],['','ayakta'],w=(100,80)))],
 q('Bir kafede 12 çay, 8 kahve siparişi var. Çayların 5’i, kahvelerin 2’si şekersiz. Rastgele seçilen siparişin **şekerli çay** olma olasılığı kaçtır?',['{{7|12}}','{{7|20}}','{{1|4}}'],1,['Alta yalnız çaylar yazılmış. Seçim bütün siparişler arasından.','{{5|20}} bulunmuş. 5, şekersiz çay. Şekerli çay: 12 − 5.'],'Evet: şekerli çay 7, hepsi 20.')),
P(B3_,'Tek, çift ve katlar',[
 a('Numaralı kartlarda soru renk değil **sayı özelliği** sorar. En çok sorulanları hatırlayalım.'),
 a('**Çift sayı** 2’ye tam bölünür: sonu 0, 2, 4, 6, 8. **Tek sayının** sonu 1, 3, 5, 7, 9 olur.'),
 a('**Kat**, o sayıyı arka arkaya ekleyince çıkan sayılardır. 3’ün katları: 3, 6, 9, 12… İlk kat sayının **kendisidir**.'),
 b('Birlikte: 1’den 20’ye kadar numaralı kartlar var, 1 ve 20 dahil. 3’ün katı gelme olasılığı kaç?','listele: 3, 6, 9, 12, 15, 18','sonraki 21, kart yok, dur','6 kart uygun','{{6|20}} = {{3|10}}'),
 a('Uygun kartları işaretledik.',kart(range(1,21),range(3,21,3))),
 b('Günler de böyle listelenir. Ayın 1’i cumartesiyse öteki cumartesiler? Hafta 7 gün, hep 7 ekle.','1, 8, 15, 22, 29','sonraki 36, ayda yok, dur'),
 a('Listeyi akıldan sayma, **yaz**. En sık unutulan, listenin **ucundaki** sayıdır. Son sayı da kat mı diye ayrıca bak.')],
 q('1’den 12’ye kadar numaralı 12 karttan biri rastgele çekiliyor. 4’ün katı gelme olasılığı kaçtır?',['{{1|6}}','{{1|3}}','{{1|4}}'],2,['{{2|12}} bulunmuş. Listeyi yaz: 4, 8, … Uçtaki sayıya da bak.','{{4|12}} bulunmuş. 4 kartın adı. Kaç tane kat var, say.'],'Evet: 4, 8, 12: {{3|12}} = {{1|4}}.'),
 [a('Kartları önüne dizdiğini düşün. Her dördüncü karta bir işaret koy. Sonra işaretleri say.',kart(range(1,13),[4,8,12],kol=6))],
 q('1’den 15’e kadar numaralı 15 karttan biri rastgele çekiliyor. 5’in katı gelme olasılığı kaçtır?',['{{1|3}}','{{1|5}}','{{2|15}}'],1,['{{5|15}} bulunmuş. 5’in katlarını listele, kaç tane?','Yalnız iki kat sayılmış. 5 ile 10’dan sonra bir tane daha var.'],'Evet: 5, 10, 15: {{3|15}} = {{1|5}}.')),
P(B3_,'Bölen ve asal sayı',[
 a('12 cevizi eş gruplara ayıracaksın, hiç artmayacak. 3’erli olur: 12 ÷ 3 = 4. 5’erli olmaz, 2 tane artar.'),
 a('Bir sayıyı **artansız** bölen sayılara onun **böleni** denir. 12’nin bölenleri: 1, 2, 3, 4, 6, 12.'),
 a('Şimdi 7’ye bak. 7 ceviz ya tek tek ayrılır ya da 7’si bir arada. Başka yolu yok. Bölenleri yalnız 1 ve 7.'),
 a('Yalnız **iki** böleni olan (1 ve kendisi) sayılara **asal sayı** denir. 7 asaldır, 12 değildir.'),
 a('İki tuzak var. **1 asal değildir**, çünkü tek böleni var. **2 asaldır**, tek çift asal odur.'),
 a('30’a kadar asallar işaretli. Şimdilik bakarak kullan, sınava kadar aklında kalsın.',kart(range(1,31),[2,3,5,7,11,13,17,19,23,29])),
 b('Unutursan dene: 21 asal mı?','2’ye bölünmez','3’e bölünür: 21 ÷ 3 = 7','1 ve 21’den başka böleni var, asal değil')],
 q('1’den 10’a kadar numaralı 10 karttan biri rastgele çekiliyor. Asal sayı gelme olasılığı kaçtır?',['{{1|2}}','{{3|10}}','{{2|5}}'],2,['1 ya da 9 da asal sayılmış. 1’in tek böleni var, 9 ise 3’e bölünür.','2 unutulmuş. 2 çift ama asaldır.'],'Evet: 2, 3, 5, 7: {{4|10}} = {{2|5}}.'),
 [a('Sayı kadar taşı dikdörtgen diz. 6 taş 2 sıra 3’erli dizilir: asal değil.',izgara(3,2,lambda j,i:True,22)),
  a('5 taşı yalnız tek sıra dizebilirsin. Tek sıradan başka yolu olmayan sayılar asaldır. 1 bunun dışında kalır.')],
 q('Hangisi asal sayıdır?',['15','2','1'],1,['15, 3’e ve 5’e bölünür. 1 ve kendisinden başka böleni var.','1’in yalnız bir böleni var. Asal için iki bölen gerekir.'],'Evet: 2’nin bölenleri yalnız 1 ve 2.')),
P(B3_,'Tam kare sayılar',[
 a('Aynı sayıyı kendisiyle çarp: 3 × 3 = 9. 9 kareyi 3 sıra, 3 sütun dizersin, ortaya tam bir kare çıkar.',izgara(3,3,lambda j,i:True,24)),
 a('Böyle sayılara **tam kare** denir. Bir sayının kendisiyle çarpımıdır.'),
 b('Sırayla yazalım.','1 × 1 = 1','2 × 2 = 4','3 × 3 = 9','4 × 4 = 16','5 × 5 = 25'),
 a('Devamı 36, 49, 64, 81, 100 diye gider. **1 de tam karedir**, onu atlama.'),
 b('Birlikte: 1’den 20’ye kadar numaralı 20 karttan biri çekiliyor. Tam kare gelme olasılığı kaç?','listele: 1, 4, 9, 16','sonraki 25, kart yok','{{4|20}} = {{1|5}}'),
 a('“Tam kare” ile “2’nin katı” karışmasın. 6, 2’nin katıdır ama hiçbir sayının kendisiyle çarpımı değildir.')],
 q('1’den 40’a kadar numaralı 40 karttan biri çekiliyor. Kaç kart tam karedir?',['5','6','20'],1,['Listede bir eksik var. 1’den başla: 1, 4, 9, … 6 × 6 kaç?','Çift sayılar sayılmış. Tam kare, bir sayının kendisiyle çarpımıdır.'],'Evet: 1, 4, 9, 16, 25, 36.'),
 [a('Taşlarla dene. 4 taş 2’ye 2 kare olur. 9 taş 3’e 3 olur. 6 taşla kare yapamazsın, ya eksik kalır ya artar.'),
  a('Listeyi çarpım tablosundan çıkar: 1 × 1, 2 × 2, 3 × 3… Sonuç kart sayısını geçince dur.')],
 q('1’den 25’e kadar numaralı 25 karttan biri çekiliyor. Tam kare gelme olasılığı kaçtır?',['{{1|5}}','{{4|25}}','{{12|25}}'],0,['Uçlardan biri unutulmuş. 1 ve 25 de tam karedir.','Çift sayılar sayılmış: 12 tane. Tam kare başka bir şey.'],'Evet: 1, 4, 9, 16, 25: {{5|25}} = {{1|5}}.')),
P(B3_,'İki şart birden varsa',[
 a('Bazen soru iki şart koyar: “Hem çift hem 10’dan büyük.” İkisini de sağlayan kartlar sayılır.'),
 a('Yol şu: önce **bir** şarta göre listele. Sonra listeden öteki şarta **uymayanları çiz**.'),
 b('Birlikte: 1’den 20’ye kadar kartlardan “çift ve 3’ün katı” olanlar','3’ün katları: 3, 6, 9, 12, 15, 18','tek olanları çiz: 3, 9, 15','kalan: 6, 12, 18','{{3|20}}'),
 a('Şartta **olmayan** da geçebilir: “4’ün katı olmayan çift sayılar”. Yine aynı yol: çiftleri yaz, 4’ün katlarını çiz.'),
 b('1’den 12’ye kadar deneyelim.','çiftler: 2, 4, 6, 8, 10, 12','4’ün katlarını çiz: 4, 8, 12','kalan: 2, 6, 10','{{3|12}} = {{1|4}}'),
 a('Sarı kalanlar cevap.',kart(range(1,13),[2,6,10],kol=6)),
 a('Üç şart varsa yol değişmez. Kalan listeye üçüncü şartla bir kez daha bakar, uymayanları yine çizersin.')],
 q('1’den 10’a kadar numaralı 10 karttan biri çekiliyor. Hem tek hem 5’ten büyük gelme olasılığı kaçtır?',['{{1|5}}','{{1|2}}','{{3|10}}'],0,['Yalnız bir şarta bakılmış. Listeden öteki şarta uymayanları çiz.','5 de sayılmış. 5’ten **büyük** diyor, 5’in kendisi olmaz.'],'Evet: 7 ve 9: {{2|10}} = {{1|5}}.'),
 [a('Kapıda iki görevli var. Birincisi “tek misin?” diye soruyor, ikincisi “5’ten büyük müsün?” diye. İkisinden de geçen içeri girer.'),
  b('Sırayla geçir.','birinciden geçen: 1, 3, 5, 7, 9','ikinciden geçen: 7, 9')],
 q('1’den 20’ye kadar numaralı kartlardan kaç tanesi hem 5’in katı hem tektir?',['4','2','10'],1,['5, 10, 15, 20 yazılmış ama çift olanlar çizilmemiş.','Bütün tek sayılar sayılmış. 5’in katı olmayanları çiz.'],'Evet: 5 ve 15.')),
P(B4_,'Hiç olmaz: 0, mutlaka olur: 1',[
 a('Kutuda yalnız 6 mavi kalem var. Rastgele birini alacaksın. Kırmızı gelme olasılığını yazalım.'),
 b('Kural aynı.','hepsi 6','kırmızı 0 tane','{{0|6}} = 0'),
 a('Hiç gerçekleşemeyen olaya **imkânsız olay** denir. Olasılığı **0**’dır.'),
 b('Peki mavi gelme olasılığı?','hepsi 6','mavi 6 tane','{{6|6}} = 1'),
 a('Mutlaka gerçekleşen olaya **kesin olay** denir. Olasılığı **1**’dir.'),
 a('Öteki bütün olasılıklar bu ikisinin arasındadır. 0’a yakınsa az beklenir, 1’e yakınsa çok beklenir.',cetvel((.25,.75))),
 a('Demek ki olasılık 0’dan küçük, 1’den büyük **olamaz**. {{5|4}} bulduysan bir yanlış var: 4 bilyenin 5’i sarı olamaz. Büyük olasılıkla pay ile payda yer değiştirmiştir.')],
 q('Hangi sayı bir olayın olasılığı **olamaz**?',['0','{{7|5}}','{{5|7}}'],1,['0 olabilir. İmkânsız olayın olasılığı budur.','5, 7’den küçük. Bu sayı 0 ile 1 arasında, olabilir.'],'Evet: 7, 5’ten büyük. Sayı 1’i geçiyor.'),
 [a('Bir şişeyi düşün. Boşsa 0, tam doluysa 1. Şişe boştan daha boş, doludan daha dolu olmaz.'),
  a('Olasılık da böyledir. Kesirde üstteki, alttakini geçerse şişe taşmış demektir: olmaz.',serit(4,3,'4’te 3: şişe tam dolu değil'))],
 q('Yüzlerinde 1’den 6’ya kadar sayılar olan bir küp atılıyor. Hangisi **kesin** olaydır?',['Çift sayı gelmesi','6 gelmesi','7’den küçük gelmesi'],2,['1, 3 ya da 5 gelirse olmaz. Kesin demek, her durumda olmak.','Altı yüzden yalnız biri 6. Başka sayı da gelebilir.'],'Evet: altı sayının hepsi 7’den küçük.')),
P(B4_,'Kesirden yüzdeye',[
 a('“Yüzde 50 indirim” deriz. **Yüzde**, “100’de kaç” demektir. Yüzde 50 = {{50|100}}. Kısa işareti %50.'),
 a('Bazı sorular olasılığı yüzde ister. O zaman kesrin altını **100 yapacağız**.'),
 a('Sadeleştirirken bölüyorduk. Tersi de olur: üstü ve altı **aynı sayıyla çarparsan** değer değişmez. Buna **genişletme** denir.',cift(5,2,'2/5',10,4,'4/10')),
 b('Birlikte: olasılık {{2|5}} ise yüzde kaç?','5’i 100 yapan sayı: 100 ÷ 5 = 20','üstü de 20 ile çarp: 2 × 20 = 40','{{40|100}}, yani yüzde 40'),
 a('Alttaki sayı 100’ü bölmüyorsa önce sadeleştir: {{6|8}} = {{3|4}} = {{75|100}}, yüzde 75.'),
 a('Olasılık virgüllü de yazılır. {{75|100}}, 100 kuruşun 75’idir: 0,75 lira. Yani {{75|100}} = 0,75.'),
 b('Virgüllü sayıyı yüzdeye çevirirken de kuruş gibi oku.','0,25: 25 kuruş, yüzde 25','0,3: 30 kuruş, yüzde 30')],
 q('Bir olayın olasılığı {{3|10}} ise bu yüzde kaçtır?',['3','30','13'],1,['Alt sayı 10 iken okunmuş. Önce altı 100 yap.','3 ile 10 toplanmış. Üstü ve altı 10 ile çarp.'],'Evet: {{3|10}} = {{30|100}}.'),
 [a('Yarım ekmek, ekmeğin yüzde 50’sidir. Çeyreği yüzde 25’idir. Üç çeyreği yüzde 75’idir.',serit(4,3,'her parça 25, üç parça 75')),
  a('Bütünü hep 100 say. Kaç parçaysa 100’ü o kadara böl. Sonra aldığın parça kadar topla.')],
 q('20 öğrencinin 5’i gözlüklü. Rastgele seçilen öğrencinin gözlüklü olma olasılığı yüzde kaçtır?',['5','20','25'],2,['5, kişi sayısı. Kesri yaz: {{5|20}}, sonra altı 100 yap.','20, sınıftaki kişi sayısı. Kesri yaz, altı 100 yap.'],'Evet: {{5|20}} = {{25|100}}.')),
P(B4_,'Olmama olasılığı',[
 a('8 bilyenin 3’ü sarı. Sarı **gelme** olasılığı {{3|8}}. Peki sarı **gelmeme** olasılığı?',torba('SSSMMMMM')),
 a('Sarı olmayanlar 5 tane. Demek ki gelmeme olasılığı {{5|8}}.'),
 a('İkisini yan yana koy: 3 parça ile 5 parça bütünü doldurdu. {{3|8}} + {{5|8}} = {{8|8}} = 1',serit(8,3,'3 parça gelme, 5 parça gelmeme')),
 a('Bir olay ya olur ya olmaz, üçüncüsü yok. Bu yüzden olma ile olmamanın toplamı **her zaman 1’dir**.'),
 a('Öyleyse olmama olasılığını bulmak için 1’den çıkar. 1’i, kesrin altındaki sayıyla yaz: altı 8 ise 1 = {{8|8}}.'),
 b('Birlikte: gelme olasılığı {{2|7}}. Gelmeme olasılığı kaç?','1 = {{7|7}}','altlar aynı, üstleri çıkar: 7 − 2 = 5','{{5|7}}'),
 b('Virgüllüyse: olma olasılığı 0,3. Olmama kaç? Lira gibi düşün.','1 lira 100 kuruş, 0,3 lira 30 kuruş','100 − 30 = 70 kuruş','0,7')],
 q('Bir olayın olma olasılığı {{4|9}}. Olmama olasılığı kaçtır?',['{{9|4}}','{{5|9}}','−{{4|9}}'],1,['Kesir ters çevrilmiş. 1’den büyük oldu, olasılık böyle olamaz.','Önüne eksi konmuş. Olasılık 0’dan küçük olamaz. 1’den çıkar.'],'Evet: {{9|9}} − {{4|9}} = {{5|9}}.'),
 [a('9 dilim börekten 4’ü yendi. Yenmeyen kaç dilim? 5. Yani 9’da 5.',serit(9,4,'yenen 4, yenmeyen 5')),
  a('Alt sayı değişmez, çünkü börek aynı börek. Yalnız üst, kalan dilime döner.')],
 q('Yarın yağmur yağma olasılığı yüzde 35. Yağmama olasılığı yüzde kaçtır?',['65','35','135'],0,['Olma ile olmama ancak yüzde 50’de eşit olur. Toplam 100 etmeli.','100 ile 35 toplanmış. 100’den çıkarmalısın.'],'Evet: 100 − 35 = 65.')),
P(B4_,'İki torbadan hangisi?',[
 a('Birinci torbada 3 mavi, 2 sarı top var. İkinci torbada 4 mavi, 6 sarı. Mavi istiyorsan elini hangisine uzatırsın?',kutular('MMMSS','MMMMSSSSSS','1. torba','2. torba')),
 a('“İkincide 4 mavi var, daha çok” demek yanıltır. Orada sarı da çok. Torbalar **farklıysa** sayıya değil **olasılığa** bak.'),
 b('Kesirleri yazalım.','1. torba: {{3|5}}','2. torba: {{4|10}}'),
 a('Kesirleri karşılaştırmak için **altlarını eşitle**. Altlar aynıyken üstü büyük olan büyüktür.'),
 b('5’i 10 yapabiliriz.','{{3|5}} = {{6|10}}','{{6|10}}, {{4|10}}’dan büyük','1. torba daha iyi'),
 b('Altlar birbirine denk gelmezse ikisini çarp: {{3|5}} ile {{4|7}}','ortak alt: 5 × 7 = 35','{{3|5}} = {{21|35}}','{{4|7}} = {{20|35}}','{{3|5}} biraz daha büyük')],
 q('A kutusunda 2 kırmızı, 2 beyaz; B kutusunda 3 kırmızı, 5 beyaz top var. Kırmızı gelme olasılığı hangisinde fazladır?',['A kutusunda','B kutusunda','İkisinde eşit'],0,['B’de kırmızı daha çok ama beyaz da çok: {{3|8}}. A’da {{2|4}}.','Kesirleri aynı alta getir: {{2|4}} = {{4|8}}, öteki {{3|8}}.'],'Evet: {{4|8}}, {{3|8}}’den büyük.'),
 [a('Altlar aynı olunca parçaların boyu da aynı olur. Artık yalnız kaç parça boyalı, ona bakarsın.',cift(8,4,'A: 4/8',8,3,'B: 3/8'))],
 q('Hangi kesir en büyüktür?',['{{1|2}}','{{3|10}}','{{3|5}}'],2,['Hepsini 10’luk yap: {{1|2}} = {{5|10}}. Ötekine bak.','Üstü 3 ama altı büyük, parçaları küçük. Hepsini 10’luk yap.'],'Evet: {{3|5}} = {{6|10}}, en büyüğü.')),
P(B5_,'Olasılıktan sayıya dönmek',[
 a('Bu kez soru tersten geliyor. Olasılık belli, **sayı** soruluyor.'),
 a('Kutuda 28 kalem var. Kurşun kalem gelme olasılığı {{2|7}}. Kaç kurşun kalem var? {{2|7}}, “her 7 kalemden 2’si” demek.'),
 b('Altı 28 olana kadar genişlet.','7’yi 28 yapan sayı: 28 ÷ 7 = 4','üstü de 4 ile çarp: 2 × 4 = 8','{{2|7}} = {{8|28}}: 8 kurşun kalem'),
 a('Yedişerli 4 paket düşün. Her pakette 2 kurşun kalem var: 4 × 2 = 8.',S(76,*[R(8+i*78,8,70,34,'c-cizgi') for i in range(4)],*[f"<circle class='{'c-dolu2' if j<2 else 'c-cizgi'}' cx='{16+i*78+j*9}' cy='25' r='4'/>" for i in range(4) for j in range(7)],T(160,64,'4 paket, her birinde 2 tane',14))),
 a('Sorunun son cümlesini iyi oku. “Kurşun kalem **olmayan** kaç kalem var?” derse iş bitmedi: 28 − 8 = 20.')],
 q('Bir sınıfta 30 kişi var. Rastgele seçilen kişinin solak olma olasılığı {{1|10}}. Kaç solak vardır?',['10','3','20'],1,['10, kesrin altındaki sayı. 10’u 30 yapan sayıyla üstü de çarp.','30’dan 10 çıkarılmış. Kesri genişletmelisin: 10 kaç ile çarpılınca 30 olur?'],'Evet: {{1|10}} = {{3|30}}.'),
 [b('Paylaştırarak da bulunur: 30’un {{1|10}}’u','30’u 10 eş gruba böl: 3','1 grup al: 3 kişi')],
 q('Bir torbada 24 bilye var. Mavi gelme olasılığı {{3|8}}. Mavi **olmayan** kaç bilye vardır?',['9','16','15'],2,['Bu mavi sayısı. Soru mavi olmayanı istiyor.','{{3|8}}’i genişlet: 8’i 24 yapan sayı 3. Mavi 9 olur, sonra çıkar.'],'Evet: mavi 9, kalan 24 − 9 = 15.')),
P(B5_,'Toplam bilinmiyorsa',[
 a('Şimdi de toplam yazmıyor. Torbada 6 sarı ve birkaç mor bilye var. Sarı gelme olasılığı {{3|8}}. Kaç mor bilye var?'),
 a('Toplama bir harf verelim: T. Harf, “şimdilik bilmediğimiz sayı” demek. Sarı olasılığı {{6|T}} olur. Bu, {{3|8}} ile aynı.'),
 b('Bu kez **üstlere** bak.','3, 6 olmuş: 2 ile çarpılmış','alt da 2 ile çarpılır: 8 × 2 = 16','T = 16'),
 b('T, bilyelerin **hepsi**. Mor için sarıları çıkar.','16 − 6 = 10','10 mor bilye','kontrol: {{6|16}} = {{3|8}}, tuttu'),
 a('En sık yanlış 16’da durmaktır. Toplamı mı soruyor, moru mu? Son cümleye dön bak.')],
 q('Sepette 4 turuncu top ve başka renkte toplar var. Turuncu gelme olasılığı {{1|5}}. Sepette **toplam** kaç top vardır?',['20','16','5'],0,['Bu, turuncu olmayanlar. Soru toplamı istiyor.','5, kesrin altı. 1’i 4 yapan sayıyla 5’i de çarp.'],'Evet: {{1|5}} = {{4|20}}.'),
 [a('{{1|5}} demek, her turuncu topa karşılık 5’li bir grup var demek. 4 turuncu top varsa 4 grup var.',S(76,*[R(12+i*75,8,71,34,'c-cizgi') for i in range(4)],*[f"<circle class='{'c-dolu2' if j<1 else 'c-cizgi'}' cx='{21.5+i*75+j*13}' cy='25' r='5'/>" for i in range(4) for j in range(5)],T(160,64,'4 grup, her birinde 5 top',14))),
  a('4 grup, her birinde 5 top: 4 × 5. Turuncu olmayanlar için de her grupta 4 tane.')],
 q('Kutuda 6 mavi kalem ve birkaç siyah kalem var. Mavi gelme olasılığı {{2|5}}. Kaç **siyah** kalem vardır?',['15','9','3'],1,['15, kalemlerin hepsi. Mavileri çıkar.','2’yi 6 yapan sayı 3. Bu sayıyla altı çarp, sonra mavileri çıkar.'],'Evet: {{2|5}} = {{6|15}}, 15 − 6 = 9.')),
P(B5_,'Bir şey eklenir ya da çıkarsa',[
 a('Sepette 18 beyaz, 12 kahverengi yumurta vardı. 3 beyaz çatladı, ayrıldı. Sepetten rastgele alınan yumurtanın kahverengi olma olasılığı kaç?'),
 a('Bir şey değiştiyse eski sayılarla işin bitti. **Yeni durumu baştan yaz.**',tablo([['beyaz','18','15'],['kahverengi','12','12'],['hepsi','30','27']],['','önce','sonra'],w=(110,80,80))),
 b('Şimdi yalnız “sonra” sütununa bak.','istenen: 12','hepsi: 27','{{12|27}} = {{4|9}}'),
 a('Kahverengi sayısı değişmedi ama olasılığı değişti. Çünkü **toplam** değişti. {{12|30}} yazan, toplamı eski bırakmış olur.'),
 a('Bazen toplam değişmez. Bir kulüpten ötekine **geçiş** ya da birini söküp yerine başkasını koyma böyledir. Biri azalır, öteki aynı kadar artar.'),
 b('Birlikte: 40 çocuktan 16’sı yüzücü, 10’u voleybolcu. 4 yüzücü voleybola geçti. Yüzücü olma olasılığı kaç oldu?','yüzücü: 16 − 4 = 12','toplam yine 40','{{12|40}} = {{3|10}}')],
 q('Torbada 5 sarı, 7 mavi bilye var. Torbaya 3 sarı bilye ekleniyor. Rastgele çekilen bilyenin sarı olma olasılığı kaçtır?',['{{2|3}}','{{1|3}}','{{8|15}}'],2,['Üst yenilenmiş ama alt eski: {{8|12}}. Eklenen bilyeler toplama da girer.','Üst eski kalmış: {{5|15}}. Sarılar da arttı.'],'Evet: sarı 8, hepsi 15.'),
 [a('Eski sayıların üstünü çiz, yenilerini yaz. Sonra soruyu yeni sayılarla ilk kez görüyormuş gibi çöz.'),
  b('sarı: 5 → 8','mavi: 7 → 7','hepsi: 12 → 15')],
 q('Kutuda 9 kırmızı, 6 mavi kalem var. Kutudan 5 kırmızı kalem alınıp götürülüyor. Sonra rastgele alınan kalemin mavi olma olasılığı kaçtır?',['{{3|5}}','{{2|5}}','{{6|9}}'],0,['Toplam eski kalmış: {{6|15}}. Kutuda artık 10 kalem var.','Alta eski kırmızılar yazılmış. Yeni toplamı bul: 4 + 6.'],'Evet: kırmızı 4, mavi 6, {{6|10}} = {{3|5}}.')),
P(B5_,'Olasılık sana sayıyı söyler',[
 a('İki kutulu sorular uzun görünür. Ama her seferinde **bir kutuya** bakarsan sadeleşir.'),
 a('1. kutuda 8 sarı, 12 mavi; 2. kutuda 5 sarı, 6 mavi bilye var. 1. kutudan bir miktar mavi alınıp 2. kutuya konuyor.',tablo([['sarı','8','5'],['mavi','12','6']],['','1. kutu','2. kutu'],w=(90,90,90))),
 a('Sonra 1. kutudan sarı gelme olasılığı {{1|2}} oluyor. Bu bize ne söyler? {{1|2}} demek, **yarısı sarı** demek.'),
 b('1. kutuya bak. Sarıya dokunulmadı.','sarı 8, yarısı sarıysa mavi de 8','12 mavi vardı, 8 kaldı','12 − 8 = 4 mavi taşındı'),
 b('Şimdi 2. kutuya bak. Sarı gelme olasılığı kaç?','mavi: 6 + 4 = 10','sarı: 5, hepsi: 15','{{5|15}} = {{1|3}}'),
 a('Kural olsun: olasılık verildiyse önce onu **sayıya çevir**. Olasılıklar eşitse sayılar eşittir. {{1|2}} ise istenen, ötekilerin toplamı kadardır.')],
 q('Torbada 9 sarı bilye ve mavi bilyeler var. Mavi gelme olasılığı {{1|2}} ise kaç mavi bilye vardır?',['18','9','2'],1,['18, bilyelerin hepsi olur. Yarısı mavi.','{{1|2}} iki bilye demek değil, yarısı demek.'],'Evet: yarısı mavi, yarısı sarı: 9 ve 9.'),
 [a('Bir ekmeği ortadan böldün. Bir yarısı 9 sarı. Öteki yarısı ondan büyük ya da küçük olamaz.',S(66,R(40,8,120,32,'c-dolu2',0),R(160,8,120,32,'c-dolu',0),T(100,29,'9 sarı',14),T(220,29,'? mavi',14),T(160,58,'iki eş yarı',14)))],
 q('Kutuda 7 mavi, 13 siyah kalem var. Bir miktar siyah kalem alınınca siyah gelme olasılığı {{1|2}} oluyor. Kaç siyah kalem alınmıştır?',['7','3','6'],2,['7, kutuda kalan siyah kalem. Alınanı bul.','Toplam 20’nin yarısı 10 diye düşünülmüş. Ama kalem alınınca toplam da azalır.'],'Evet: siyah 7 kaldı, 13 − 7 = 6.')),
P(B5_,'Çark, pano ve kareli şekiller',[
 a('Şekilli sorularda da kural aynı: **istenen bölme sayısı** bölü **bütün bölmeler**.'),
 a('Bir şart var: bölmeler **eş**, yani aynı büyüklükte olmalı. Soru “eş bölme” ya da “eş kare” diyorsa sayman yeter.'),
 b('Birlikte: 12 eş karelik panonun 5 karesi boyalı. Rastgele seçilen karenin boyalı olma olasılığı kaç?','hepsi: 4 × 3 = 12 kare','boyalı: 5','{{5|12}}'),
 a('Şekli bu. Kareleri tek tek sayma, bir sıradaki sayıyı sıra sayısıyla çarp.',izgara(4,3,lambda j,i:(j,i) in [(0,0),(0,1),(1,2),(2,0),(2,3)])),
 a('Bölmeler eş **değilse** saymak yanıltır. Şu çubukta 3 bölme var ama sarı bölme yarısı kadar yer tutuyor: {{1|3}} değil {{1|2}}.',S(48,R(40,8,120,32,'c-dolu2',0),R(160,8,60,32,'c-dolu',0),R(220,8,60,32,'c-dolu3',0)))],
 q('5 sıra, her sırada 4 eş kare olan panoda 8 kare boyalı. Rastgele seçilen karenin boyalı olma olasılığı kaçtır?',['{{8|9}}','{{2|5}}','{{2|3}}'],1,['5 ile 4 toplanmış. 5 sıranın her birinde 4 kare var: çarp.','Alta boyasız kareler yazılmış: 12. Bütün kareleri yaz.'],'Evet: 5 × 4 = 20, {{8|20}} = {{2|5}}.'),
 [a('Önce alt sayıyı bul: panoda kaç kare var? Bir sırayı say, sıra sayısıyla çarp.',izgara(4,5,lambda j,i:j<2,22,yaz='8 boyalı, 20 kare')),
  a('Boyalı 2 tam sıra gibi toplansa 5 sıranın 2’si eder. Kesir gözünün önünde.')],
 q('8 eş bölmeli çarkın 2 bölmesi sarı, 3’ü mavi, kalanı yeşil. Ok bir bölmede duruyor. Yeşilde durma olasılığı kaçtır?',['{{1|3}}','{{5|8}}','{{3|8}}'],2,['“Üç renk var” diye düşünülmüş. Renkleri değil bölmeleri say.','5, sarı ile mavinin toplamı. Yeşil: 8 − 5.'],'Evet: 8 − 2 − 3 = 3 yeşil bölme.')),
P(B5_,'Üst üste boyanırsa',[
 a('Bir panoda kareler 1’den 24’e kadar numaralı. Önce 3’ün katları **maviye** boyanıyor.',boya(24,range(3,25,3))),
 a('Boya kuruyunca 4’ün katları **sarıya** boyanıyor. Sarı, altındaki maviyi kapatıyor.',boya(24,range(3,25,3),range(4,25,4))),
 a('Demek ki **son boya görünür**. İki listede de olan sayılar sarıdır, onları mavi listeden çiz.'),
 b('Mavi görünme olasılığı kaç?','3’ün katları: 3, 6, 9, 12, 15, 18, 21, 24','4’ün de katı olanlar: 12, 24','8 − 2 = 6 kare mavi kalır','{{6|24}} = {{1|4}}'),
 a('Soru rengi değil, **boyalı** kareyi de sorabilir. Mavi görünen 6, sarı görünen 6 kare var: 12 boyalı kare.'),
 b('Listelerden de bulunur. İki listede de olanı bir kez say.','mavi liste 8, sarı liste 6','ortak olan 2','8 + 6 − 2 = 12'),
 a('Saydam kâğıt katlanınca da böyle olur. Üst üste gelen iki boyalı kare **tek yer** sayılır.')],
 q('1’den 12’ye kadar numaralı karelerde önce 2’nin katları maviye, sonra 3’ün katları sarıya boyanıyor. Kaç kare **mavi** görünür?',['6','4','2'],1,['Bütün çift sayılar sayılmış. Bazıları sonradan sarıya döndü.','2, sarıya dönen karelerin sayısı. Mavi kalanları say.'],'Evet: 2, 4, 8, 10.'),
 [b('İki listeyi alt alta yaz.','mavi: 2, 4, 6, 8, 10, 12','sarı: 3, 6, 9, 12','sarıda da olanı maviden çiz','kalanları say')],
 q('1’den 20’ye kadar numaralı karelerde önce 5’in katları maviye, sonra 2’nin katları sarıya boyanıyor. Rastgele seçilen karenin mavi görünme olasılığı kaçtır?',['{{1|5}}','{{1|2}}','{{1|10}}'],2,['{{4|20}} bulunmuş. 5’in katlarından çift olanlar sarıya döndü.','{{10|20}} bulunmuş. Bu, sarı görünenlerin sayısı.'],'Evet: 5 ve 15 mavi kalır, {{2|20}} = {{1|10}}.')),
P(B5_,'Bilinmeyene harf koymak',[
 a('Zor sorularda sayılar birbirine bağlanır: “Mavi, sarının 2 katı.” Bilmediğimiz sayıya **x** deriz. x, yerini tuttuğu sayıdır.'),
 a('x + 2x ne eder? Bir kutu elma, iki kutu daha elma: **üç kutu**. Yani 3x.',S(66,*[R(56+i*72,8,64,32,'c-dolu2' if i==0 else 'c-dolu') for i in range(3)],*[T(88+i*72,30,'x',16) for i in range(3)],T(160,60,'x + 2x = 3x',14))),
 b('Toplam belliyse x bulunur. Sarı x, mavi 2x, hepsi 18 top.','x + 2x = 3x','3 tane x 18 ediyor','x = 18 ÷ 3 = 6','sarı 6, mavi 12'),
 a('Başka bir soru: “M beden, S’nin 2 katı. L beden, M’den 6 **eksik**.” S’ye x de. M 2x olur, L de 2x − 6.',tablo([['S','x'],['M','2x'],['L','2x − 6']],['beden','sayısı'],w=(80,110))),
 b('Hepsi kaç? x’leri bir araya topla.','x + 2x + 2x − 6','1 + 2 + 2 = 5 tane x','hepsi: 5x − 6'),
 a('5x ile 6’yı birleştirme. Biri “5 kutu”, öteki 6 tek parça. Kutunun içini bilmeden 5x − 6 öylece kalır.')],
 q('Sarı top x tane, mavi top 3x tane. Başka top yok. Hepsi kaç toptur?',['3x','4x','x + 3'],1,['Yalnız maviler yazılmış. Sarıları da ekle.','Mavi, sarının 3 **katı**. 3 fazlası değil.'],'Evet: x + 3x = 4x.'),
 [a('x yerine küçük bir sayı koy, bak. Sarı 2 olsun. Mavi 3 katı: 6. Hepsi 8, yani 2’nin 4 katı.'),
  a('Sarı 5 olsaydı mavi 15, hepsi 20: yine 4 katı. Demek ki hep 4x.')],
 q('Sarı x tane, mavi 2x tane. Hepsi 15 top. Kaç **sarı** top vardır?',['10','3','5'],2,['Bu mavi sayısı: 2x. Soru sarıyı istiyor.','15, 5’e bölünmüş. Kaç tane x var? x + 2x = 3x.'],'Evet: 3x = 15, x = 5.')),
P(B5_,'İki kesir eşitse çapraz çarp',[
 b('Torbada x sarı, 2x mavi, 3 beyaz top var. Sarı gelme olasılığı {{1|4}}. Kesri yazalım.','hepsi: x + 2x + 3 = 3x + 3','{{x|3x + 3}} = {{1|4}}'),
 a('Eşit iki kesirde **çapraz çarpımlar** da eşittir: birinin üstü ile ötekinin altı. {{2|3}} = {{4|6}} ile dene: 2 × 6 = 12, 4 × 3 = 12.'),
 b('Bizimkinde çaprazları çarpalım. 4 tane x, kısaca 4x yazılır.','x ile 4 çarpılır: 4x','3x + 3 ile 1 çarpılır: 3x + 3','4x = 3x + 3'),
 a('Eşitlik, dengedeki **terazi** gibidir. İki yandan aynı şeyi alırsan denge bozulmaz. İki yandan da 3 tane x al: x = 3.',iki_yan('xxxx',['x','x','x','3'])),
 b('Yerine koyup kontrol et.','sarı 3, mavi 6, beyaz 3: hepsi 12','{{3|12}} = {{1|4}}, tuttu'),
 a('Alttaki yazı 1’den büyük bir sayıyla çarpılıyorsa sayı **her parçaya** gider. 5x − 6’nın 2 katı: 10x − 12.'),
 b('Formalarda S gelme olasılığı {{2|9}} olsun: {{x|5x − 6}} = {{2|9}}','çapraz çarp: 9x = 10x − 12','iki yandan 9x al: 0 = x − 12','12 çıkınca 0 kalıyor: x = 12')],
 q('Torbada x sarı, 6 mavi top var. Sarı gelme olasılığı {{1|3}}. x kaçtır?',['2','6','3'],2,['6, 3’e bölünmüş. Kesrin altı mavi değil, hepsi: x + 6.','2x = 6 bulunup durulmuş. Bu iki tane x, birini bul.'],'Evet: 3x = x + 6, 2x = 6, x = 3.'),
 [a('Harfsiz de bulunur. Olasılık {{1|3}} ise her 3 topun 1’i sarı, 2’si mavidir.',torba('SMM')),
  a('Mavileri böyle ikişer ikişer gruplara dağıt. Kaç grup oldu? Her grupta bir sarı var.')],
 q('Torbada x sarı, 10 mavi top var. Sarı gelme olasılığı {{2|7}}. x kaçtır?',['4','20','5'],0,['5x = 20 bulunup durulmuş. Bir tane x’i bul.','10, 2’ye bölünmüş. Çapraz çarp: 7x = 2x + 20.'],'Evet: 7x = 2x + 20, 5x = 20, x = 4.')),
P(B5_,'En büyük eş kareler: EBOB',[
 a('Bazı sorularda olasılık son adımdır. Asıl iş, parçaları **saymaktır**. Örnek: 48 cm’ye 60 cm bir karton, hiç artmadan **en büyük** eş karelere kesiliyor.'),
 a('Karenin kenarı 10 cm olsa? 60’a 6 kere sığar. Ama 48’de 8 cm artar, olmaz. Kenar, ikisini de **artansız** bölmeli.'),
 a('1, 2, 3, 4, 6 ve 12 ikisini de böler. Soru en büyüğünü istiyor: 12. Buna **en büyük ortak bölen**, kısaca **EBOB** denir.'),
 b('Listelemeden de bulunur. İkisini **birlikte** bölen sayılara böl.','48 ve 60, 2’ye böl: 24 ve 30','yine 2’ye böl: 12 ve 15','3’e böl: 4 ve 5','4 ile 5’i birlikte bölen yok, dur'),
 b('Böldüğün sayıları çarp.','2 × 2 × 3 = 12','EBOB 12: karenin kenarı 12 cm'),
 b('Şimdi kareleri say.','48 ÷ 12 = 4 sıra','60 ÷ 12 = 5 kare her sırada','4 × 5 = 20 kare'),
 a('EBOB kare sayısı **değildir**, kenar uzunluğudur. Yanına “kenar 12 cm” diye yaz, karışmasın.')],
 q('12 cm’ye 18 cm bir kâğıt, hiç artmadan en büyük eş karelere kesiliyor. Kaç kare çıkar?',['6','36','216'],0,['36, 12 ile 18’in ortak katı. İkisini de **bölen** en büyük sayıyı bul, sonra kareleri say.','1 cm’lik karelere bölünmüş. En büyük kare isteniyor.'],'Evet: kenar 6 cm, 2 × 3 = 6 kare.'),
 [b('Bölenleri iki satıra yaz.','12: 1, 2, 3, 4, 6, 12','18: 1, 2, 3, 6, 9, 18','ikisinde de olanların en büyüğünü seç'),
  a('Karenin kenarını bulunca kâğıdın iki kenarını da ona böl. Çıkan iki sayıyı çarp.')],
 q('20 cm’ye 30 cm bir karton, hiç artmadan en büyük eş karelere kesiliyor. Kaç kare çıkar?',['10','6','24'],1,['10, karenin kenarı. 20 ile 30’u ona böl, çıkanları çarp.','Kenar 5 cm alınmış. 5 ikisini de böler ama daha büyüğü var.'],'Evet: kenar 10 cm, 2 × 3 = 6 kare.')),
P(B5_,'Kenara değmeyen kareler',[
 a('Aynı karton: 4 sıra, her sırada 5 kare. Kesmeden önce dört kenarına şerit yapıştırılmıştı. Hangi karelerde şerit **yok**?',izgara(5,4,lambda j,i:False)),
 a('Üst sıra ile alt sırada şerit var. İkisini çıkar: 4 − 2 = 2 sıra kaldı.'),
 a('Kalan sıraların en solundaki ve en sağındaki karede de şerit var: 5 − 2 = 3 kare kaldı.',izgara(5,4,lambda j,i:0<j<3 and 0<i<4,yaz='sarılar kenara değmiyor')),
 b('Artık bildiğin iş. Seçilen karede şerit olmama olasılığı:','istenen: 2 × 3 = 6','hepsi: 4 × 5 = 20','{{6|20}} = {{3|10}}'),
 a('Her yönden **2** çıkar, 1 değil. Kenar iki tarafta da var.')],
 q('Karelere ayrılmış bir karton 5 sıra, her sırada 6 kare. Kenara değmeyen kaç kare vardır?',['20','12','30'],1,['Her yönden yalnız bir sıra eksiltilmiş. Hem üstten hem alttan gider: 5 − 2 = 3.','30 karenin hepsi. Kenardakileri çıkar.'],'Evet: 3 × 4 = 12.'),
 [a('Çiz ve boya. Üst sıra, alt sıra, sol sütun, sağ sütun kenara değer. Geriye ortadaki dikdörtgen kalır.',izgara(6,5,lambda j,i:0<j<4 and 0<i<5,22))],
 q('5 sıra, her sırada 5 kare olan kartondan rastgele bir kare seçiliyor. Kenara **değmeme** olasılığı kaçtır?',['{{16|25}}','{{4|5}}','{{9|25}}'],2,['16, kenara değen karelerin sayısı. Ortada kalanları say.','{{20|25}} bulunmuş. Yalnız bir sıra çıkarılmış; dört kenarı da düşün.'],'Evet: 3 × 3 = 9 kare ortada kalır.')),
P(B5_,'Soruya nereden başlarım?',[
 a('Uzun bir soru gelince hepsini birden anlamaya çalışma. Dört işi sırayla yap.',tablo([['1','Ne seçiliyor? Nereden?'],['2','Hepsi kaç? (alta)'],['3','İstenen kaç? (üste)'],['4','Sadeleştir, soruya dön']],w=(40,230))),
 a('Örnek: “Bir köy okulunda 45 öğrenci var. 12’si satranç, 15’i robotik, kalanlar tiyatro kulübünde. Okulun bahçesinde 8 ağaç var. Bir öğrenci rastgele seçiliyor.”'),
 a('Soru: seçilen öğrencinin tiyatro kulübünden **olmama** olasılığı kaç? 8 ağaç işimize yaramıyor, onu çiz.'),
 b('Sırayla yapalım.','seçilen: öğrenci, 45 kişiden','hepsi: 45','tiyatroda **olmayan**: 12 + 15 = 27','{{27|45}}: ikisini 9’a böl, {{3|5}}'),
 b('Başka yoldan da bakalım, aynı çıkmalı.','tiyatro: 45 − 27 = 18','olma: {{18|45}} = {{2|5}}','olmama: 1 − {{2|5}} = {{3|5}}'),
 a('Son bir kontrol: cevap 0 ile 1 arasında mı? Soru “olma” mı “olmama” mı diyordu? İkisi de tamamsa işaretle.')],
 q('36 yolcunun 9’u öğrenci, 15’i emekli, kalanı çalışan. Rastgele seçilen yolcunun çalışan olma olasılığı kaçtır?',['{{1|3}}','{{2|3}}','{{1|2}}'],0,['{{24|36}} bulunmuş. 24, öğrenci ile emeklilerin toplamı. Kalanı bul.','Çalışan, ötekilere bölünmüş: {{12|24}}. Alta bütün yolcular yazılır.'],'Evet: 36 − 24 = 12, {{12|36}} = {{1|3}}.'),
 [b('Dört satırı doldur.','seçilen: yolcu','hepsi: 36','istenen: 36 − 9 − 15 = 12','{{12|36}}: ikisini 12’ye böl')],
 q('20 ekmeğin 6’sı kepekli, 4’ü çavdarlı, kalanı beyaz. Rastgele alınan ekmeğin beyaz **olmama** olasılığı kaçtır?',['{{3|10}}','{{1|5}}','{{1|2}}'],2,['Yalnız kepekliler sayılmış. Çavdarlılar da beyaz değil.','Yalnız çavdarlılar sayılmış. Kepekliler de beyaz değil.'],'Evet: 6 + 4 = 10, {{10|20}} = {{1|2}}.')),
P(B5_,'Uzun soruyu birlikte çözelim',[
 a('“Bir bahçeye çam, meşe ve ceviz olmak üzere 60 fidan dikildi. Rastgele seçilen fidanın çam olma olasılığı {{1|4}}, meşe olma olasılığı {{2|5}}.”'),
 a('“Kışın 3 çam, 5 meşe kurudu. Yerlerine birer ceviz dikildi. Şimdi rastgele seçilen fidanın ceviz olma olasılığı kaçtır?”'),
 b('**1.** Olasılıkları sayıya çevir.','çam: 60 ÷ 4 = 15','meşe: 60 ÷ 5 = 12, 12 × 2 = 24','ceviz: 60 − 15 − 24 = 21'),
 b('**2.** Değişikliği işle.','sökülen: 3 + 5 = 8','yerine 8 ceviz: 21 + 8 = 29','toplam değişmedi: 60'),
 a('Yeni durumu tabloda görelim.',tablo([['çam','15','12'],['meşe','24','19'],['ceviz','21','29'],['hepsi','60','60']],['','önce','sonra'],w=(90,90,90))),
 b('**3.** Kesri yaz.','istenen 29, hepsi 60','{{29|60}}','29 asal, 60’ı bölmez: sadeleşmez'),
 a('Uzun soru, art arda dizilmiş kısa sorulardır. Her adımda yalnız bir sayı bul, yanına adını yaz. Bu derste gördüklerin bunun için yeter.')],
 q('Aynı bahçede son durumda çam 12, meşe 19, ceviz 29 fidan var. Rastgele seçilen fidanın çam olma olasılığı kaçtır?',['{{1|4}}','{{1|5}}','{{3|13}}'],1,['Bu eski olasılık. Çam sayısı 15’ten 12’ye indi.','Toplam 52 alınmış. Sökülen 8 fidanın yerine ceviz dikildi, toplam yine 60.'],'Evet: {{12|60}} = {{1|5}}.'),
 [a('Tablonun “sonra” sütununa parmağını koy. Çam satırı üste, hepsi satırı alta gider. Kalanını sadeleştirme halleder.'),
  b('{{12|60}}','2’ye böl: {{6|30}}','2’ye böl: {{3|15}}','3’e böl')],
 q('50 kolinin {{2|5}}’i cam, kalanı plastik doluydu. 5 cam koli götürülüp yerine 5 plastik koli kondu. Cam koli seçilme olasılığı kaç oldu?',['{{2|5}}','{{1|3}}','{{3|10}}'],2,['Bu ilk durumdaki olasılık. Cam kolilerden 5’i gitti.','Toplam 45 alınmış. Giden kadar yenisi kondu, toplam yine 50.'],'Evet: cam 20 − 5 = 15, {{15|50}} = {{3|10}}.')),
]

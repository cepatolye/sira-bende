from ortak import *
B1_,B2_,B3_,B4_,B5_='İş ve kazanç','Makaralar','Kaldıraç','Eğim ve dönenler','Son adımlar'
_n=[0]
def Q(kok,d,y1,y2,evet,sekil=None):
    i=[1,0,2,2,1,0][_n[0]%6];_n[0]+=1;s=[y1[0],y2[0]];s.insert(i,d);return q(kok,s,i,[y1[1],y2[1]],evet,sekil)
def ok(x,y,X,Y,c='c-cizgi',u=7):
    g=math.atan2(Y-y,X-x);h=[(X-u*math.cos(g+t),Y-u*math.sin(g+t)) for t in(.5,-.5)]
    return L(x,y,X,Y,c)+f"<polyline class='{c}' points='{h[0][0]:.1f},{h[0][1]:.1f} {X:g},{Y:g} {h[1][0]:.1f},{h[1][1]:.1f}'/>"
def C(x,y,r,c='c-dolu'):return f"<circle class='{c}' cx='{x:g}' cy='{y:g}' r='{r:g}'/>"
def yol(d,c='c-cizgi'):return f"<path class='{c}' d='{d}'/>"
def tavan(x,X,y=10):return L(x,y,X,y)+''.join(L(i,y,i+6,y-7,'c-ince') for i in range(int(x)+3,int(X)-5,10))
def teker(x,y,r):return C(x,y,r,'c-dolu')+C(x,y,2.5,'c-cizgi')
def yuk(x,y,s,w=52):return R(x-w/2,y,w,26,'c-dolu2',3)+T(x,y+18,s,13)
def sabit(x,s='yük',f='F',r=17):
    return tavan(x-32,x+32)+L(x,10,x,44)+teker(x,44,r)+L(x-r,44,x-r,104)+yuk(x-r,104,s)+ok(x+r,44,x+r,116,'c-vurgu')+T(x+r+8,112,f,13,a='start')
def hareketli(x,s='yük',f='F',r=17):
    return tavan(x-42,x+4)+L(x-r,10,x-r,78)+teker(x,78,r)+ok(x+r,78,x+r,16,'c-vurgu')+T(x+r+8,28,f,13,a='start')+L(x,78,x,104)+yuk(x,104,s)
def palanga(x,s='yük',f='F',r=15):
    return tavan(x-32,x+3*r+10)+L(x-r,10,x-r,82)+teker(x,82,r)+L(x+r,82,x+r,38)+L(x+2*r,10,x+2*r,38)+teker(x+2*r,38,r)+ok(x+3*r,38,x+3*r,116,'c-vurgu')+T(x+3*r+8,112,f,13,a='start')+L(x,82,x,104)+yuk(x,104,s)
def kaldirac(n,yx,dx,fx,ys,fs,asagi=True,kol=True):
    """n eşit bölmeli çubuk; yük, destek, kuvvet bölme numarası"""
    g=264/n;X=lambda i:28+i*g;y=72;o=[R(28,y-4,264,8,'c-dolu',1)]+[L(X(i),y-4,X(i),y+4) for i in range(n+1)]
    o+=[f"<polygon class='c-dolu3' points='{X(dx):g},{y+4} {X(dx)-12:g},{y+26} {X(dx)+12:g},{y+26}'/>",T(X(dx),y+42,'destek',12)]
    o+=[yuk(X(yx),y-31,ys,54)]
    o+=[ok(X(fx),y-46,X(fx),y-7,'c-vurgu') if asagi else ok(X(fx),y+46,X(fx),y+8,'c-vurgu'),T(X(fx)+(-9 if fx==n else 9),y-34 if asagi else y+42,fs,13,a='end' if fx==n else 'start')]
    h=128
    if kol:
        for (i,s,yy) in((yx,'yük kolu',h),(fx,'kuvvet kolu',h if (yx<dx)!=(fx<dx) else h+24)):
            a_,b_=sorted((X(i),X(dx)));o+=[L(a_,yy,b_,yy,'c-cizgi'),L(a_,yy-4,a_,yy+4),L(b_,yy-4,b_,yy+4),T((a_+b_)/2,yy+17,s if b_-a_>60 or s=='kuvvet kolu' else 'yük kolu',12)]
        h+=24 if (yx<dx)==(fx<dx) else 0
        return S(h+24,*o)
    return S(124,*o)
def egik(x,w,hh,y=112,boy=None,yk=None,s='yük',f='F'):
    X=x+w;e=math.atan2(hh,w);t=.42;px,py=x+w*t,y-hh*t;co,si=math.cos(e),math.sin(e);b_=26
    P_=[(px,py),(px+b_*co,py-b_*si),(px+b_*co-18*si,py-b_*si-18*co),(px-18*si,py-18*co)]
    o=[f"<polygon class='c-dolu' points='{x:g},{y:g} {X:g},{y:g} {X:g},{y-hh:g}'/>","<polygon class='c-dolu2' points='"+' '.join(f'{a_:.1f},{c_:.1f}' for a_,c_ in P_)+"'/>"]
    sx,sy=px+b_*co-9*si,py-b_*si-9*co;o.append(ok(sx,sy,sx+34*co,sy-34*si,'c-vurgu'))
    if f:o.append(T(sx+30*co-16*si,sy-30*si-12*co,f,13))
    if yk:o.append(T(X+6,y-hh/2+4,yk,12,a='start'))
    if boy:o.append(T(x+w/2,y+17,boy,12))
    return ''.join(o)
def cikrik(x,y,r,Rr,s='yük'):
    return C(x,y,Rr,'c-dolu')+C(x,y,r,'c-dolu3')+C(x,y,2.5,'c-cizgi')+L(x-r,y,x-r,y+Rr+16)+yuk(x-r,y+Rr+16,s)+ok(x+Rr,y,x+Rr,y+Rr+12,'c-vurgu')+T(x+Rr+8,y+Rr+8,'F',13,a='start')
def disli(x,y,r,n,s,c='c-dolu'):
    o=[]
    for i in range(n):
        t=2*math.pi*(i+.5)/n;o.append(L(x+r*math.cos(t),y+r*math.sin(t),x+(r+5)*math.cos(t),y+(r+5)*math.sin(t)))
    return ''.join(o)+C(x,y,r,c)+T(x,y+5,s,14)
def don(x,y,r,saat=True):
    """dönme yönü oku, dairenin üstünde"""
    A,B=(-.5,.5) if saat else (.5,-.5);p=lambda t:(x+r*math.sin(t),y-r*math.cos(t));(a1,b1),(a2,b2)=p(A),p(B)
    g=B+(0 if saat else math.pi);h=[(a2-7*math.cos(g+t),b2-7*math.sin(g+t)) for t in(.5,-.5)]
    return yol(f'M{a1:.1f} {b1:.1f} A{r:g} {r:g} 0 0 {1 if saat else 0} {a2:.1f} {b2:.1f}')+f"<polyline class='c-cizgi' points='{h[0][0]:.1f},{h[0][1]:.1f} {a2:.1f},{b2:.1f} {h[1][0]:.1f},{h[1][1]:.1f}'/>"
def kayis(a_,r1,b_,r2,y,capraz=False):
    d=b_-a_;s=(r1+r2)/d if capraz else (r1-r2)/d;c=math.sqrt(1-s*s);k=-1 if capraz else 1
    return ''.join(L(a_+r1*s,y-u*r1*c,b_+k*r2*s,y-u*k*r2*c) for u in(1,-1))
parca=[
P(B1_,'Aynı iş, daha az zorlanarak',[
 a('Ağır bir dolabı kamyona kaldırmak zordur. Kamyona bir kalas dayayıp iterek çıkarmak daha rahattır. O kalas bir **basit makinedir**.'),
 a('**Basit makine**, bir ya da birkaç parçadan oluşan, iş yapmayı **kolaylaştıran** araçtır. Makas, kalas, kuyu çıkrığı, makara gibi.'),
 a('Bir şeyi itmek ya da çekmek için **kuvvet** uygularız. Kuvvetin birimi **newton**’dır, kısaca N.'),
 a('Dünya her cismi kendine çeker. Bu çekme kuvvetine **ağırlık** denir; onun birimi de N’dur. Yaklaşık 1 kg’lık bir paketin ağırlığı 10 N’dur.',S(112,R(130,10,60,34,'c-dolu2'),T(160,32,'1 kg',14),ok(160,46,160,90,'c-vurgu',10),T(172,76,'ağırlık: yaklaşık 10 N',13,a='start'))),
 a('Basit makinede kaldırdığımız cisme **yük**, bizim uyguladığımıza **kuvvet** diyeceğiz. Şekillerde kuvvet F harfiyle gösterilir.')],
 Q('Basit makinelerin amacı nedir?','İşi yapmayı kolaylaştırmak',('Cisimlerin ağırlığını yok etmek','Ağırlık yerinde durur. Makine onu taşımamızı rahatlatır.'),('Hiç kuvvet uygulamadan iş yapmak','Kuvvet yine gerekir; büyüklüğü ya da yönü değişir.'),'Evet: basit makine iş yapma kolaylığı sağlar.'),
 [a('Konserveyi elle açamazsın, açacakla açarsın. Konserve aynı konserve, sen aynı sensin. Değişen, kuvvetini kullanma biçimin.')],
 Q('Kuvvetin birimi hangisidir?','Newton',('Metre','Metre uzunluk birimidir.'),('Kilogram','Kilogram kütle birimidir; kuvvet N ile ölçülür.'),'Evet: newton, kısaca N.')),
P(B1_,'İş: kuvvet çarpı yol',[
 a('Fen dilinde **iş**, bir cisme kuvvet uygulayıp onu kuvvet yönünde hareket ettirmektir.'),
 a('İşin miktarı şöyle bulunur: **iş = kuvvet × yol**. Yol metre (m) ile ölçülür. İşin birimi **joule**’dür (J).'),
 b('100 N’luk yükü doğrudan 2 m yukarı kaldıralım.','kuvvet: 100 N','yol: 2 m','iş = 100 × 2 = 200 J'),
 b('Şimdi aynı yükü bir makineyle 50 N kuvvetle kaldıralım. Yapılacak iş yine 200 J.','50 × yol = 200','yol = 200 ÷ 50','yol = 4 m'),
 a('Kuvvet yarıya indi ama yol iki katına çıktı.',tablo([['elle','100 N','2 m','200 J'],['makineyle','50 N','4 m','200 J']],['','kuvvet','yol','iş'],(90,75,65,75))),
 a('**Hiçbir basit makine işten kazanç sağlamaz.** Burada sürtünmeyi yok sayıyoruz. Gerçekte sürtünme yüzünden biraz daha fazla iş yaparız.')],
 Q('20 N kuvvetle bir cisim kuvvet yönünde 3 m çekiliyor. Yapılan iş kaç J’dür?','60',('23','İki sayı toplanmış. İş, kuvvet ile yolun çarpımıdır.'),('17','İki sayı çıkarılmış. İş için çarpma yapılır.'),'Evet: 20 × 3 = 60 J.'),
 [a('12 kilo elmayı eve taşıyacaksın. Bir seferde 12 kilo ya da iki seferde 6’şar kilo. Yükün hafifler, yolun uzar; taşınan elma aynıdır.')],
 Q('Bir işte kuvvet 3 kat azalırsa, iş aynı kaldığına göre yol ne olur?','3 kat artar',('3 kat azalır','İkisi birden azalırsa iş de azalır. İş aynı kalmalı.'),('Değişmez','Kuvvet azalıp yol aynı kalsaydı iş azalırdı.'),'Evet: biri küçülürse öteki aynı oranda büyür.')),
P(B1_,'Kuvvetten kazanç, yoldan kazanç',[
 a('100 N’luk yükü 25 N ile kaldırabiliyorsan **kuvvetten kazancın** var: yükten **küçük** kuvvet uyguluyorsun.'),
 a('Bunun bedeli var: ipi ya da kolu daha uzun çekersin. Buna **yoldan kayıp** denir.'),
 a('Bazı makineler tersini yapar: yükten **büyük** kuvvet uygularsın ama elin az hareket eder, yük çok yol alır. Bu **yoldan kazançtır**.',tablo([['yükten küçük','kuvvetten kazanç, yoldan kayıp'],['yüke eşit','kazanç yok, kayıp yok'],['yükten büyük','kuvvetten kayıp, yoldan kazanç']],['kuvvet','sonuç'],(96,212))),
 b('Kaç kat kazanç? Yük 100 N, kuvvet 25 N.','100 ÷ 25 = 4','kuvvetten 4 kat kazanç','yoldan 4 kat kayıp','yük 1 m yükselir, el 4 m çeker'),
 a('Aynı makinede **hem kuvvetten hem yoldan kazanç olmaz**. Bu, sınavda en çok sorulan noktadır.')],
 Q('Yük 60 N, uygulanan kuvvet 20 N. Ne söylenir?','Kuvvetten 3 kat kazanç var',('Yoldan 3 kat kazanç var','Kuvvet yükten küçük; kazanç kuvvette, kayıp yolda.'),('İşten 3 kat kazanç var','İşten kazanç hiçbir basit makinede yoktur.'),'Evet: 60 ÷ 20 = 3, bedeli yoldan 3 kat kayıp.'),
 [b('Tek soruya bak: Kuvvet yükten küçük mü?','küçükse: kuvvetten kazanç, yoldan kayıp','eşitse: ikisi de yok','büyükse: kuvvetten kayıp, yoldan kazanç')],
 Q('10 N’luk yükü tutmak için 30 N kuvvet uygulanıyor. Bu araç ne sağlar?','Yoldan kazanç',('Kuvvetten kazanç','Kuvvet yükten büyük; burada kuvvetten kayıp var.'),('İşten kazanç','İşten kazanç hiçbir basit makinede olmaz.'),'Evet: kuvvetten kayıp, yoldan kazanç.')),
P(B2_,'Sabit makara: yalnız yönü değiştirir',[
 a('Bayrak direğini düşün. Sen ipi **aşağı** çekersin, bayrak **yukarı** çıkar. Tepede küçük bir tekerlek vardır.'),
 a('Çevresinden ip geçen, dönebilen tekerleğe **makara** denir. Yeri değişmeyen, yalnız dönen makara **sabit makaradır**.',S(140,sabit(150))),
 a('Yükü tek ip tutuyor. Bu yüzden uyguladığın kuvvet **yüke eşittir**. Kuvvetten kazanç yok.'),
 b('50 N’luk yükü 3 m kaldıralım.','kuvvet = yük = 50 N','ipi 3 m çekersin, yük 3 m yükselir','kazanç yok, kayıp yok'),
 a('O zaman ne işe yarar? **Kuvvetin yönünü değiştirir.** Aşağı çekmek, yukarı kaldırmaktan rahattır; ağırlığınla asılabilirsin.')],
 Q('40 N’luk yükü sabit makarayla dengelemek için kaç N kuvvet gerekir?','40',('20','Yarıya indiren sabit değil, birazdan göreceğimiz hareketli makaradır.'),('80','Sabit makarada kuvvet yükten büyük olmaz; eşittir.'),'Evet: kuvvet yüke eşit, 40 N.'),
 [a('Sabit makara bir “köşe dönme” aracıdır: çekişin yönünü çevirir, büyüklüğüne dokunmaz. Tek kişi aşağı çeker, yük yukarı gider.')],
 Q('Sabit makarada ipi 5 m çekersen yük ne kadar yükselir?','5 m',('10 m','Yoldan kazanç yok; çekilen ip kadar yükselir.'),('2,5 m','Yoldan kayıp da yok. Kuvvet yüke eşitse yollar da eşittir.'),'Evet: çekilen ip kadar, 5 m.')),
P(B2_,'Hareketli makara: yükü iki ip taşır',[
 a('Bu kez makara tavana değil, **yüke** bağlı. İp çekilince makara da yükle birlikte yükselir. Buna **hareketli makara** denir.',S(140,hareketli(160,'60 N','30 N'))),
 a('Şekilde makaranın iki yanındaki ipleri say: 2 tane. Yükü ikisi **paylaşır**. Birini tavan tutar, ötekini sen.'),
 b('Yük 60 N. Makaranın ağırlığını yok sayalım.','yükü taşıyan ip: 2','60 ÷ 2 = 30','kuvvet 30 N, 2 kat kazanç'),
 a('Bedeli: yük 1 m yükselsin diye **iki ipin ikisi de** 1 m kısalmalı. Sen ipi 2 m çekersin.'),
 a('Makaranın kendi ağırlığı verilirse yükle toplanır, sonra ikiye bölünür. Soruda “önemsiz” deniyorsa hiç katılmaz.')],
 Q('Ağırlığı önemsiz hareketli makarayla 100 N’luk yük kaç N kuvvetle dengelenir?','50',('100','100, sabit makaranın cevabı. Burada yükü iki ip taşıyor.'),('200','Hareketli makara kuvveti büyütmez, yarıya indirir.'),'Evet: iki ip paylaşır, 100 ÷ 2 = 50 N.'),
 [a('Ağır bir poşeti arkadaşınla iki kulpundan tut. Her birinize yarısı düşer. Hareketli makarada arkadaşının yerinde tavan var.')],
 Q('Hareketli makarayla yükü 3 m yükseltmek için ip kaç m çekilir?','6',('3','Sabit makarada 3 olurdu. Burada iki ip birden kısalmalı.'),('1,5','Kuvvet yarıya indi; yol ise iki katına çıkar.'),'Evet: 2 × 3 = 6 m.')),
P(B2_,'Palanga: ikisi bir arada',[
 a('Sabit makara yönü değiştirir, hareketli makara kuvveti azaltır. İkisini birlikte kullanırsan **palanga** olur.',S(140,palanga(140,'80 N','40 N'))),
 a('Bu palangada ipi aşağı çekersin: rahat yön. Kuvvet de yarıya iner: hareketli makarayı taşıyan 2 ip var.'),
 a('Makara sayısı arttıkça yükü taşıyan ip artar, gereken kuvvet azalır. Vinçlerde bu yüzden çok makara bulunur.'),
 b('Yükü 4 ip taşıyan bir palanga düşünelim. Yük 80 N, makaralar önemsiz.','80 ÷ 4 = 20 N kuvvet','kuvvetten 4 kat kazanç','yük 1 m yükselir, ip 4 m çekilir'),
 a('Dikkat: yalnız **hareketli makaraları taşıyan** ipler sayılır. Sabit makaradan aşağı inip senin çektiğin uç yükü taşımaz.')],
 Q('Palangada hareketli makaraları 4 ip taşıyor. 200 N’luk yük kaç N kuvvetle dengelenir? (Makaralar önemsiz.)','50',('200','200, yalnız sabit makara olsaydı olurdu.'),('800','Kuvvet yükten büyük çıkmaz; palanga kuvvetten kazandırır.'),'Evet: 200 ÷ 4 = 50 N.'),
 [b('Üçünü yan yana koyalım.','sabit makara: yön değişir, kuvvet = yük','hareketli makara: kuvvet = yükün yarısı','palanga: kuvvet azalır, yön de değişebilir')],
 Q('Palanga hangi makaralardan oluşur?','Sabit ve hareketli makaralardan',('Yalnız sabit makaralardan','Yalnız sabit makara kuvvetten kazanç sağlamaz.'),('Yalnız dişli çarklardan','Dişli çark ayrı bir basit makinedir.'),'Evet: ikisi birlikte palangayı oluşturur.')),
P(B3_,'Kaldıraç: çubuk ve destek',[
 a('Toprağa gömülü bir taşı elle çıkaramıyorsun. Altına demir bir çubuk sokup öteki ucuna bastırınca taş kalkıyor.'),
 a('Bir **destek noktası** etrafında dönebilen çubuğa **kaldıraç** denir. Destek, çubuğun dayandığı ve döndüğü yerdir.'),
 a('Üç yeri bul: **yük** nerede, **destek** nerede, **kuvvet** nerede.',kaldirac(6,0,2,6,'yük','F')),
 a('Yük ile destek arasındaki uzaklığa **yük kolu** denir.'),
 a('Kuvvet ile destek arasındaki uzaklığa **kuvvet kolu** denir. İkisi de **desteğe kadar** ölçülür.'),
 b('Şekilden okuyalım. Çubuk 6 eşit bölme.','yük kolu: yükten desteğe 2 bölme','kuvvet kolu: destekten kuvvete 4 bölme')],
 Q('Kuvvet kolu neresidir?','Kuvvet ile destek arası',('Kuvvet ile yük arası','Bu bazen bütün çubuktur. Kollar desteğe kadar ölçülür.'),('Yük ile destek arası','Bu yük koludur.'),'Evet: iki kol da destekten başlar.'),
 [a('Desteği bir kapının menteşesi gibi düşün. Bütün uzaklıkları menteşeden ölçersin.')],
 Q('Çubukta yük 0’da, destek 3’te, kuvvet 9’da. Kuvvet kolu kaç bölmedir?','6',('9','9, yükten kuvvete kadar. Destekten başla.'),('3','3, yük kolu: 0’dan 3’e.'),'Evet: 9 − 3 = 6 bölme.')),
P(B3_,'Uzun kol, küçük kuvvet',[
 a('Kapıyı menteşenin dibinden itmeyi dene: zorlanırsın. Kolundan itince hemen açılır. Destekten uzaklaştıkça iş rahatlar.'),
 a('Kaldıraçta da öyle. **Kuvvet kolu uzadıkça gereken kuvvet azalır.** Dengede bir eşitlik vardır:'),
 a('**kuvvet × kuvvet kolu = yük × yük kolu**. Çubuğun ağırlığını yok sayıyoruz.',kaldirac(6,0,2,6,'60 N','F')),
 b('Şekildeki kuvveti bulalım.','yük tarafı: 60 × 2 = 120','kuvvet tarafı: F × 4 = 120','F = 120 ÷ 4 = 30 N'),
 a('Desteği yüke **yaklaştırırsan** yük kolu kısalır, kuvvet kolu uzar. Kuvvet daha da azalır.'),
 a('Kuvvet kolu yük kolundan uzunsa kuvvetten kazanç, kısaysa yoldan kazanç, eşitse kazanç yoktur.')],
 Q('Yük 40 N, yük kolu 1 m, kuvvet kolu 4 m. Dengeleyen kuvvet kaç N’dur?','10',('160','40 × 1 = 40. Bunu 4 ile çarpma, 4’e böl.'),('40','Kollar eşit olsaydı 40 olurdu; kuvvet kolu 4 kat uzun.'),'Evet: 40 × 1 = F × 4, F = 10 N.'),
 [b('Terazi gibi iki tarafı eşitle.','bir taraf: yük × kolu','öteki taraf: kuvvet × kolu','kol 3 kat uzunsa kuvvet 3 kat küçük')],
 Q('Yük 30 N, yük kolu 2 m, kuvvet kolu 3 m. Kuvvet kaç N’dur?','20',('45','30 × 3 yapılıp 2’ye bölünmüş; kollar yer değiştirmiş.'),('60','30 × 2 = 60 doğru. Şimdi bunu kuvvet koluna böl.'),'Evet: 60 ÷ 3 = 20 N.')),
P(B3_,'Kaldıracın üç çeşidi',[
 a('Kaldıraçlar, ortada ne olduğuna göre üçe ayrılır. Ortadakini bulursan gerisi kendiliğinden gelir.'),
 a('**Destek ortada:** makas, pense, keser ile çivi sökme, eşit kollu terazi. Kuvvetten kazanç kolların uzunluğuna bağlıdır.',kaldirac(6,0,2,6,'yük','F',kol=False)),
 a('**Yük ortada:** el arabası, ceviz kıracağı, gazoz açacağı. Kuvvet kolu hep daha uzundur: **her zaman kuvvetten kazanç** var.',kaldirac(6,2,0,6,'yük','F',asagi=False)),
 a('**Kuvvet ortada:** cımbız, maşa, olta. Kuvvet kolu hep daha kısadır: **kuvvetten kayıp, yoldan kazanç** var.',kaldirac(6,6,0,2,'yük','F',asagi=False)),
 b('El arabasını inceleyelim.','destek: tekerlek, en uçta','yük: kasa, ortada','kuvvet: kulplar, öteki uçta','yük ortada: kuvvetten kazanç')],
 Q('Cımbızda ortada ne vardır?','Kuvvet',('Yük','Yük, cımbızın ucunda tuttuğun kıldır.'),('Destek','Destek, iki kolun birleştiği arka uçtur.'),'Evet: parmakların ortaya bastırır, yoldan kazanç olur.'),
 [a('Eline hayalî bir ceviz kıracağı al. Menteşe uçta, ceviz ortada, elin öteki uçta. Ortada **ceviz**, yani yük var.')],
 Q('Hangisinde her zaman kuvvetten kazanç vardır?','El arabası',('Maşa','Maşada kuvvet ortada: kuvvetten kayıp vardır.'),('Eşit kollu terazi','Kollar eşit; ne kazanç ne kayıp var.'),'Evet: yük ortada, kuvvet kolu daha uzun.')),
P(B4_,'Eğik düzlem: uzun yol, az kuvvet',[
 a('Dik merdiveni tırmanmak yorar, uzun rampada yürümek daha rahattır. İkisi de seni aynı yüksekliğe çıkarır.'),
 a('Bir ucu yukarıda olan düz yüzeye **eğik düzlem** denir. Rampa, kalas, kaydırak böyledir.',S(134,egik(50,190,70,boy='uzunluk eğik yüzey boyunca ölçülür',yk='yükseklik'))),
 a('Denge eşitliği şudur: **kuvvet × rampa uzunluğu = yük × yükseklik**. Sürtünmeyi yok sayıyoruz.'),
 b('Yük 300 N, yükseklik 1 m, rampa 3 m olsun.','yük tarafı: 300 × 1 = 300','kuvvet tarafı: F × 3 = 300','F = 100 N, 3 kat kazanç'),
 a('Aynı yüksekliğe çıkan rampa **uzadıkça eğim azalır, gereken kuvvet küçülür**. Bedeli: yol uzar. İş değişmez.'),
 b('Rampayı deneyle sınayalım. Kuvveti **dinamometre** ile, yani kuvvet ölçen araçla okuruz.','değiştirdiğim: rampa uzunluğu (bağımsız değişken)','ölçtüğüm: gereken kuvvet (bağımlı değişken)','aynı tuttuğum: yük, yükseklik (kontrol edilen değişken)'),
 a('Dağ yollarının kıvrıla kıvrıla çıkması bundandır. Vida da silindire sarılmış bir eğik düzlemdir. Balta ve bıçak ağzı da eğik yüzeylerden oluşur.')],
 Q('Aynı yüksekliğe çıkan 2 m ve 5 m’lik sürtünmesiz iki rampadan hangisinde daha az kuvvet gerekir?','5 m’lik',('2 m’lik','Kısa rampa daha diktir, daha çok kuvvet ister.'),('İkisinde eşit','Eşit olan yapılan iştir. Yol uzunsa kuvvet küçülür.'),'Evet: uzun rampada kuvvet küçük, yol uzun.'),
 [a('Kâğıttan bir üçgen kes, kaleme sar. Üçgenin eğik kenarı kalemin çevresinde dolanan bir çizgi olur: işte vida. Uzun bir rampayı küçük yere sığdırdın.')],
 Q('Yük 200 N, yükseklik 2 m, rampa 4 m. Sürtünme yoksa kuvvet kaç N’dur?','100',('400','200 × 2 = 400 doğru. Şimdi 4’e böl.'),('200','Yük doğrudan kaldırılsa 200 olurdu; rampa kuvveti azaltır.'),'Evet: 400 ÷ 4 = 100 N.')),
P(B4_,'Çıkrık: kolu uzun olan rahat çevirir',[
 a('Köy kuyusunda bir silindir, ucunda da kol vardır. Kolu çevirirsin, ip silindire sarılır, kova yükselir. Bu **çıkrıktır**.'),
 a('Çıkrıkta aynı eksende **birlikte dönen** iki daire var: biri büyük, elinin çizdiği. Öteki küçük, ipin sarıldığı.',S(166,cikrik(150,56,18,46,'yük'))),
 a('Dairenin merkezinden kenarına kadar olan uzaklığa **yarıçap** denir. Büyük dairenin yarıçapı kuvvet kolu, küçüğünki yük kolu gibidir.'),
 b('Yük 120 N, küçük yarıçap 10 cm, kol 40 cm.','120 × 10 = 1200','F × 40 = 1200','F = 30 N, 4 kat kazanç'),
 a('Kol uzarsa ya da silindir incelirse kuvvet azalır. Elinin aldığı yol ise artar.'),
 a('Kapı kolu, direksiyon, tornavida, el matkabı, musluk başı da aynı düşünceyle çalışır. Kuvvet küçük daireye uygulanırsa durum tersine döner: yoldan kazanç olur.')],
 Q('Kuyu çıkrığında kolu daha uzun yaparsak gereken kuvvet ne olur?','Azalır',('Artar','Kol uzadıkça kuvvet kolu uzar; kaldıracı hatırla.'),('Değişmez','Yük aynı ama kuvvet kolu değişti; kuvvet de değişir.'),'Evet: uzun kol, küçük kuvvet.'),
 [a('Çıkrığı “dönen kaldıraç” gibi düşün. Destek ortadaki eksen. Elin eksenden ne kadar uzaksa o kadar rahat çevirirsin.')],
 Q('Yük 60 N, küçük yarıçap 5 cm, kol 30 cm. Kuvvet kaç N’dur?','10',('360','60 × 30 yapılıp 5’e bölünmüş; yarıçaplar yer değiştirmiş.'),('60','Yarıçaplar eşit olsaydı 60 olurdu.'),'Evet: 60 × 5 = 300, 300 ÷ 30 = 10 N.')),
P(B4_,'Dişli çarklar: komşular ters döner',[
 a('Çevresinde diş denen çıkıntılar olan tekerleğe **dişli çark** denir. Dişler birbirine geçer, biri dönünce öteki de döner.'),
 a('Yan yana iki dişli **birbirine ters yönde** döner. Üçüncüsü yine ilkiyle aynı yöne döner.',S(136,disli(102,82,42,20,'20 diş'),disli(174,82,21,10,'10 diş','c-dolu3'),don(102,82,54),don(174,82,33,False))),
 a('Saat akrebinin döndüğü yöne **saat yönü** denir. Biri saat yönünde dönerse komşusu saat yönünün tersine döner.'),
 b('Kaç tur? Her diş, ötekinin bir dişini iter.','büyük 1 tur: 20 diş geçer','küçükten de 20 diş geçmeli','20 ÷ 10 = 2 tur döner'),
 a('Kural: **diş sayısı az olan daha çok döner**. Bir dişlide diş × tur ne çıkıyorsa ötekinde de o çıkar.'),
 a('Dişliler kuvvetin büyüklüğünü, dönme hızını ve yönünü değiştirebilir. Saatte ve mikserde bulunur.')],
 Q('30 dişli çark 2 tur dönerse ona geçmiş 15 dişli çark kaç tur döner?','4',('1','Diş sayısı az olan daha az değil, daha çok döner.'),('2','Diş sayıları farklı; tur sayıları eşit olmaz.'),'Evet: 30 × 2 = 60, 60 ÷ 15 = 4 tur.'),
 [a('Uzun bacaklı baba ile küçük çocuk yan yana yürüyor. Aynı yolu almak için çocuk daha çok adım atar. Küçük dişli de çocuk gibidir.')],
 Q('K, L’ye; L de M’ye geçmiş. K saat yönünde dönüyor. M hangi yöne döner?','Saat yönünde',('Saat yönünün tersine','Tersine dönen L’dir. M, L’nin de tersine döner.'),('Dönmez','Dişler birbirine geçmişse hareket M’ye kadar iletilir.'),'Evet: iki kez ters, yine aynı yön.')),
P(B4_,'Kasnaklar: kayışla bağlanan tekerler',[
 a('Kenarındaki oluktan kayış ya da ip geçen tekerleğe **kasnak** denir. İki kasnak birbirine değmez, **kayışla** bağlanır.'),
 a('Kayış düz bağlıysa iki kasnak **aynı yönde** döner.',S(118,kayis(100,34,220,17,70),C(100,70,34),C(220,70,17,'c-dolu3'),T(100,75,'K',14),T(220,75,'L',14),don(100,70,46),don(220,70,29))),
 a('Kayış çapraz bağlıysa, yani ortada kesişiyorsa, **ters yönde** dönerler.',S(118,kayis(100,34,220,17,70,True),C(100,70,34),C(220,70,17,'c-dolu3'),T(100,75,'K',14),T(220,75,'L',14),don(100,70,46),don(220,70,29,False))),
 b('Kaç tur? K’nin yarıçapı 20 cm, L’ninki 10 cm.','K 3 tur dönsün: 20 × 3 = 60','L: 10 × tur = 60','L 6 tur döner'),
 a('Dişlideki gibi: **küçük kasnak daha çok döner**. Dişlide diş sayısına, kasnakta yarıçapa bakılır.'),
 a('Aynı mile takılı, yani birbirine yapışık tekerler farklıdır: boyları ne olursa olsun **aynı yönde ve aynı sayıda** dönerler.')],
 Q('İki kasnak düz kayışla bağlı. Biri saat yönünde dönerse öteki hangi yöne döner?','Saat yönünde',('Saat yönünün tersine','Ters dönen, çapraz bağlı kasnaklardır.'),('Önce bir yöne, sonra öteki yöne','Kayış hep aynı yöne akar; dönme yönü değişmez.'),'Evet: düz kayış yönü korur.'),
 [b('Yön için üç hatırlatma.','değen dişliler: ters','düz kayış: aynı','çapraz kayış: ters')],
 Q('Yarıçapı 30 cm olan kasnak 1 tur dönünce, ona bağlı 10 cm’lik kasnak kaç tur döner?','3',('1','Yarıçaplar farklıysa tur sayıları da farklıdır.'),('Üçte bir','Küçük kasnak daha az değil, daha çok döner.'),'Evet: 30 × 1 = 10 × 3.')),
P(B5_,'Hangisi hangi makine?',[
 a('Büyük makineler, basit makinelerin birleşmesinden oluşur. Buna **bileşik makine** denir. Bisiklet iyi bir örnektir.'),
 a('Bisiklette pedal kolu bir çıkrık gibidir. Zincir dişlileri birbirine bağlar. Fren kolu kaldıraçtır. Vidalar eğik düzlemdir.'),
 a('Zincirle bağlı dişliler birbirine değmez. Bu yüzden düz kayışlı kasnak gibi **aynı yönde** dönerler.'),
 a('Sık sorulan araçları toplayalım.',tablo([['bayrak direği','sabit makara'],['vinç','palanga'],['makas, el arabası','kaldıraç'],['rampa, vida','eğik düzlem'],['kuyu, direksiyon','çıkrık'],['saatin içi','dişli çark']],['araç','basit makine'],(140,140))),
 b('Tanımadığın bir araçta şunları sor.','Destek etrafında dönen kol mu? Kaldıraç.','Eğik yüzey mi? Eğik düzlem.','İp ve teker mi? Makara.','Birlikte dönen iki daire mi? Çıkrık.')],
 Q('Tornavidanın sapını çevirince ucu vidayı döndürüyor. Bu hangi makineye benzer?','Çıkrık',('Palanga','Palangada ip ve makaralar olur.'),('Eğik düzlem','Eğik düzlem olan vidanın kendisidir; tornavida döner.'),'Evet: kalın sap büyük daire, uç küçük dairedir.'),
 [a('Direksiyonu gözünde canlandır: büyük çemberi tutarsın, ortadaki ince mil onunla birlikte döner. Kuyu kolu da, tornavida da aynı düşünce.')],
 Q('Engelli rampası hangi basit makinedir?','Eğik düzlem',('Kaldıraç','Kaldıraçta destek etrafında dönen kol olur. Rampa dönmez.'),('Kasnak','Kasnakta kayışla dönen tekerler olur.'),'Evet: yolu uzatır, kuvveti azaltır.')),
P(B5_,'Hepsi birlikte: soruya nereden başlarım?',[
 a('Önce makineyi tanı. Sonra **kuvvet yükten küçük mü** diye bak. En son yolu bul. İş hep aynı kalır.'),
 a('Bir işçi 200 N’luk kutuyu 2 m yukarı çıkaracak. İki yolu var: hareketli makara ya da 5 m’lik rampa.',S(140,hareketli(70,'200 N','F₁'),egik(160,108,46,y=118,s='',f='F₂',yk='2 m',boy='rampa 5 m'))),
 b('Hareketli makara ile (makara önemsiz):','kuvvet: 200 ÷ 2 = 100 N','ip: 2 × 2 = 4 m','iş: 100 × 4 = 400 J'),
 b('Rampa ile (sürtünme yok):','200 × 2 = 400','F × 5 = 400, F = 80 N','yol: 5 m','iş: 80 × 5 = 400 J'),
 a('Rampada kuvvet daha küçük, yol daha uzun. **İş ikisinde de 400 J.** Hangi makine olursa olsun bu değişmez.'),
 a('Şıklarda “işten kazanç” ya da “hem kuvvetten hem yoldan kazanç” görürsen o yargı yanlıştır.')],
 Q('Bir palangada 300 N’luk yük 100 N ile kaldırılıyor. Yük 2 m yükselirse ip kaç m çekilir? (Kayıp yok.)','6',('2','Yollar ancak kuvvet yüke eşitse eşit olur.'),('3','3, kazanç katıdır. Yükselme 2 m; onu 3 ile çarp.'),'Evet: 3 kat kazanç, 3 kat yol: 3 × 2 = 6 m.'),
 [b('İşten git.','yükün işi: 300 × 2 = 600 J','kuvvetin işi: 100 × yol = 600','yol = 600 ÷ 100 = 6 m')],
 Q('Sürtünmesiz iki rampayla aynı kutu aynı yüksekliğe çıkarılıyor. Hangisi eşittir?','Yapılan iş',('Uygulanan kuvvet','Uzun rampada kuvvet daha küçüktür.'),('Alınan yol','Rampaların boyları farklı.'),'Evet: kuvvet ve yol değişir, iş değişmez.')),
]

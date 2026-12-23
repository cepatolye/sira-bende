from ortak import *
import math
def C(x,y,r,c='c-dolu'):return f"<circle class='{c}' cx='{x:.1f}' cy='{y:.1f}' r='{r:g}'/>"
def OK(x,y,X,Y,c='c-vurgu',h=7):
    t=math.atan2(Y-y,X-x);u=[(X-h*math.cos(t+s),Y-h*math.sin(t+s)) for s in(.5,-.5)]
    return f"<path class='{c}' d='M{x:.1f} {y:.1f} L{X:.1f} {Y:.1f} M{u[0][0]:.1f} {u[0][1]:.1f} L{X:.1f} {Y:.1f} L{u[1][0]:.1f} {u[1][1]:.1f}'/>"
def TB(sat,w,f=13,h=28,bas=True):
    o=[];y=5;x0=160-sum(w)/2
    for i,r in enumerate(sat):
        x=x0;n=max(str(c).count('|') for c in r)+1;H=h+(n-1)*16
        for j,c in enumerate(r):
            o.append(R(x,y,w[j],H,'c-dolu' if bas and i==0 else 'c-cizgi',0));z=str(c).split('|')
            for k,s in enumerate(z):o.append(T(x+w[j]/2,y+H/2+4.5+(k-(len(z)-1)/2)*16,s,f))
            x+=w[j]
        y+=H
    return S(int(y+5),*o)
def GR(xs,ys,mx,st,lab,cub=True,mn=0,alt=None):
    X0,Y0,H=46,160,124;Y=lambda v:Y0-(v-mn)/(mx-mn)*H;o=[T(6,16,lab,12,a='start')];v=mn
    while v<=mx+1e-9:o+=[L(X0,Y(v),312,Y(v),'c-ince'),T(X0-6,Y(v)+4,f'{v:g}'.replace('.',',').replace('-','−'),12,a='end')];v+=st
    o.append(L(X0,30,X0,Y0));o.append(L(X0,Y0,312,Y0));g=(312-X0)/len(xs);pt=[]
    for i,(x,y) in enumerate(zip(xs,ys)):
        cx=X0+g*(i+.5);o.append(T(cx,Y0+17,x,12));pt.append((cx,Y(y)))
        if cub:o.append(R(cx-min(17,g*.32),Y(y),2*min(17,g*.32),Y0-Y(y),'c-dolu',0))
    if not cub:o.append("<polyline class='c-vurgu' points='"+' '.join(f'{x:.1f},{y:.1f}' for x,y in pt)+"'/>");o+=[C(x,y,4) for x,y in pt]
    if alt:o.append(T(180,Y0+35,alt,12))
    return S(Y0+(42 if alt else 24),*o)
def ZN(k,h=44,f=12,ust=None):
    n=len(k);g=20;w=(312-(n-1)*g)/n;o=[];y=4 if not ust else 24
    if ust:o.append(T(160,16,ust,13))
    for i,s in enumerate(k):
        x=4+i*(w+g);z=s.split('|');o.append(R(x,y,w,h,['c-dolu','c-dolu2','c-dolu3'][i%3]))
        for j,t in enumerate(z):o.append(T(x+w/2,y+h/2+4+(j-(len(z)-1)/2)*15,t,f))
        if i<n-1:o.append(OK(x+w+2,y+h/2,x+w+g-3,y+h/2,h=6))
    return S(y+h+6,*o)
E_=math.radians(23.45)
def glob(cx,cy,r,yon=0,ek=True,don=True):
    # yon: Güneş ne tarafta (-1 sol, 1 sağ, 0 gölgesiz)
    n=(math.sin(E_),-math.cos(E_));e=(math.cos(E_),math.sin(E_));o=[]
    if yon:
        s0=0 if yon<0 else 1
        o+=[f"<path class='c-dolu2' d='M{cx} {cy-r} A{r} {r} 0 0 {s0} {cx} {cy+r} Z'/>",f"<path class='c-dolu' d='M{cx} {cy-r} A{r} {r} 0 0 {1-s0} {cx} {cy+r} Z'/>"]
    else:o.append(C(cx,cy,r))
    def par(f,c):
        m=math.radians(f);x,y=cx+n[0]*r*math.sin(m),cy+n[1]*r*math.sin(m);k=r*math.cos(m)
        return L(round(x-k*e[0],1),round(y-k*e[1],1),round(x+k*e[0],1),round(y+k*e[1],1),c)
    if don:o+=[par(23.45,'c-cizgi'),par(-23.45,'c-cizgi')]
    o.append(par(0,'c-vurgu' if r>30 else 'c-cizgi'))
    if ek:o.append(L(round(cx-n[0]*r*1.3,1),round(cy-n[1]*r*1.3,1),round(cx+n[0]*r*1.3,1),round(cy+n[1]*r*1.3,1),'c-cizgi'))
    return ''.join(o)
def nok(cx,cy,r,f,ucu):
    m=math.radians(f);n=(math.sin(E_),-math.cos(E_));e=(math.cos(E_),math.sin(E_));return cx+n[0]*r*math.sin(m)+ucu*r*math.cos(m)*e[0],cy+n[1]*r*math.sin(m)+ucu*r*math.cos(m)*e[1]
def gunduz(yon,et=('Yengeç Dönencesi','Ekvator','Oğlak Dönencesi'),h=176):
    # yon -1: Güneş solda (21 Aralık), 1: Güneş sağda (21 Haziran)
    r=60;cy=86;cx=140 if yon<0 else 180;o=[glob(cx,cy,r,yon)]
    for y in(-44,-22,0,22,44):
        k=math.sqrt(r*r-y*y);X=cx+yon*(k+3);o.append(OK(12 if yon<0 else 308,cy+y,X,cy+y))
    for f,t in zip((23.45,0,-23.45),et):
        x,y=nok(cx,cy,r,f,-yon)
        if t:o.append(T(x-yon*6,y+4,t,12,a='start' if yon<0 else 'end'))
    o.append(T(8 if yon<0 else 312,h-6,'Güneş ışınları',12,a='start' if yon<0 else 'end'));return S(h,*o)
def yoru(et,h=214):
    # et: sol, alt, sağ, üst etiketleri (sol 21 Haziran, alt 23 Eylül, sağ 21 Aralık, üst 21 Mart)
    cx,cy,A,B=160,104,112,60;o=[f"<ellipse class='c-ince' cx='{cx}' cy='{cy}' rx='{A}' ry='{B}'/>",C(cx,cy,19,'c-dolu2'),T(cx,cy+4,'Güneş',12)]
    for (x,y),t,ty in zip([(cx-A,cy),(cx,cy+B),(cx+A,cy),(cx,cy-B)],et,(38,38,38,-26)):
        o.append(glob(x,y,16,0,True,False));o.append(T(x,y+ty,t,12) if len(t)<3 or x==cx else T(3 if x<cx else 317,y+ty+2,t,12,a='start' if x<cx else 'end'))
    o+=[OK(76,146,92,153),OK(230,152,246,145),OK(245,62,229,55),OK(90,55,74,62)]
    return S(h,*o)
def isin(et=('dik gelen ışık','eğik gelen ışık'),alt=('dar alan','geniş alan')):
    o=[L(10,112,310,112)]
    for x in(50,64,77,90):o.append(OK(x,14,x,109,'c-cizgi',6))
    for i in range(4):o.append(OK(108+i*23.3,54.6,186.5+i*23.3,109.5,'c-cizgi',6))
    o+=[L(50,116,90,116,'c-vurgu'),L(190,116,260,116,'c-vurgu'),T(70,136,alt[0],13),T(225,136,alt[1],13)]
    if et:o+=[T(100,24,et[0],13,a='start'),T(190,46,et[1],13,a='start')]
    return S(144,*o)
def golge(it):
    w=312/len(it);o=[L(4,96,316,96)]
    for i,(t,ac) in enumerate(it):
        x=4+i*w+(26 if len(it)>2 else 40);g=40/math.tan(math.radians(ac));u=math.radians(ac)
        o+=[L(x,96,x,56,'c-vurgu'),L(x,100,x+g,100,'c-vurgu'),L(round(x-24*math.cos(u),1),round(56-24*math.sin(u),1),round(x+g,1),96,'c-ince')]
        for j,s in enumerate(t.split('|')):o.append(T(4+(i+.5)*w,120+j*16,s,12))
    return S(126+16*max(t.count('|') for t,_ in it),*o)
def sera():
    return S(172,f"<path class='c-dolu3' d='M4 150 Q160 118 316 150 L316 168 L4 168 Z'/>","<path class='c-cizgi' d='M4 66 Q160 26 316 66'/>",T(160,160,'yeryüzü',12),C(34,24,15,'c-dolu2'),T(56,20,'Güneş',12,a='start'),OK(50,36,98,126),OK(150,128,192,54),OK(206,54,248,126),T(312,34,'sera gazları',12,a='end'),T(88,82,'ışık gelir',12,a='start'),T(232,84,'ısının bir',12,a='start'),T(240,99,'kısmı döner',12,a='start'))
def bas_():
    return S(136,R(14,20,120,70,'c-dolu'),R(186,20,120,70,'c-dolu2'),T(74,46,'yüksek basınç',13),T(74,66,'soğuk hava, alçalır',12),T(246,46,'alçak basınç',13),T(246,66,'sıcak hava, yükselir',12),OK(100,108,222,108),T(160,130,'rüzgârın yönü',13))
B1_,B2_,B3_,B4_,B5_='Dünya nasıl hareket eder?','Işık dik mi, eğik mi?','Dört özel tarih','Hava olayı ve iklim','Değişen iklim ve tekrar'
parca=[
P(B1_,'Önce pencereden bakalım',[
 a('Yazın öğle vakti gölgen kısacıktır, kışın ise upuzun. Yazın akşam geç olur, kışın erkenden kararır.'),
 a('Bunların hepsi aynı şeyin sonucu: Dünya’nın Güneş’e göre duruşu yıl boyunca değişir.'),
 a('Bir yılda dört **mevsim** yaşarız.',ZN(['ilkbahar','yaz','sonbahar','kış'],34)),
 a('Yaz ile kışı ayıran iki şey var. Aralarındaki farkı yan yana koyalım.',TB([['','Yaz','Kış'],['Öğle gölgesi','kısa','uzun'],['Gündüz','uzun','kısa'],['Hava','sıcak','soğuk']],(110,90,90))),
 a('Bu derste “neden?” sorusunu çözeceğiz. Önce Dünya’nın hareketlerinden başlıyoruz.')],
 q('Bir çocuk aynı ağacın öğle gölgesini iki ayrı ayda ölçüyor. Hangi gölge kıştan kalmadır?',['En uzun olan','En kısa olan','İkisi eşit olur'],0,['Kısa gölge, Güneş gökyüzünde yüksekteyken oluşur; o zaman yazdır.','Güneş’in öğle vaktindeki yüksekliği yıl içinde değişir, gölge de değişir.'],'Evet: kışın Güneş alçaktadır, gölge uzar.'),
 [a('Masa lambasını düşün. Lamba kalemin tam üstündeyken gölge kısadır. Lambayı yana indirince gölge uzar.',golge([('ışık yüksekte',70),('ışık alçakta',28)]))],
 q('Ülkemizde temmuz ayında öğle vakti gölgeler ocak ayına göre nasıldır?',['Daha uzun','Aynı boyda','Daha kısa'],2,['Uzun gölge, Güneş alçaktayken olur. Temmuzda Güneş öğle vakti yüksektedir.','Güneş’in yüksekliği iki ayda aynı değildir; gölge de aynı kalmaz.'],'Evet: temmuzda Güneş yüksekte, gölge kısadır.')),
P(B1_,'Dünya iki iş yapar: döner ve dolanır',[
 a('Dünya bir topaç gibi **kendi çevresinde** döner. Buna **dönme** denir. Bir dönüş 1 gün sürer ve **gece ile gündüzü** oluşturur.'),
 a('Dünya bir yandan da **Güneş’in çevresinde** yürür. Buna **dolanma** denir. Bir tur 1 yıl sürer.'),
 a('İkisini tabloda ayıralım.',TB([['Hareket','Süre','Sonucu'],['Dönme|(kendi çevresinde)','1 gün','gece ve gündüz'],['Dolanma|(Güneş çevresinde)','1 yıl','mevsimlerde payı var']],(118,62,134),12)),
 a('Dolanma tek başına mevsimleri açıklamaz. Bir şey daha gerekiyor: Dünya’nın eğik durması. Ona birazdan geleceğiz.')],
 q('Gece ile gündüz neden art arda gelir?',['Dünya Güneş’in çevresinde dolandığı için','Dünya kendi çevresinde döndüğü için','Güneş, Dünya’nın çevresinde döndüğü için'],1,['Dolanmanın bir turu 1 yıl sürer. Gece gündüz ise her gün değişiyor.','Güneş bize dolaşıyormuş gibi görünür; dönen aslında Dünya’dır.'],'Evet: Dünya kendi çevresinde bir günde döner.'),
 [a('Bir portakalı lambanın önünde olduğun yerde çevir. Lambaya bakan yarısı aydınlık, öteki yarısı karanlık olur. Çevirdikçe yer değiştirirler. Bu dönmedir.'),
  a('Portakalı lambanın etrafında gezdirirsen bu dolanmadır.')],
 q('Dünya’nın Güneş çevresindeki bir turu ne kadar sürer?',['1 gün','1 ay','1 yıl'],2,['1 gün, Dünya’nın kendi çevresindeki dönüşünün süresidir.','1 ay bu iki hareketten hiçbirinin süresi değildir.'],'Evet: bir dolanma 1 yıldır.')),
P(B1_,'Ekvator ve iki yarım küre',[
 a('Dünya’nın tam ortasından geçtiğini düşündüğümüz çizgiye **Ekvator** denir. Gerçekte yerde böyle bir çizgi yoktur, biz hayal ederiz.'),
 a('Ekvator Dünya’yı ikiye böler. Üstteki yarı **Kuzey Yarım Küre**, alttaki yarı **Güney Yarım Küre**.',S(150,C(110,75,58),L(52,75,168,75,'c-vurgu'),T(110,52,'Kuzey',14),T(110,104,'Güney',14),T(178,79,'Ekvator',13,a='start'),T(178,50,'Yengeç Dönencesi',12,a='start'),T(178,108,'Oğlak Dönencesi',12,a='start'),L(56.8,52,163.2,52,'c-ince'),L(56.8,98,163.2,98,'c-ince'))),
 a('Türkiye Kuzey Yarım Küre’dedir. Avustralya ve Arjantin Güney Yarım Küre’dedir.'),
 a('Ekvator’un kuzeyindeki özel çizgi **Yengeç Dönencesi**, güneyindeki **Oğlak Dönencesi**. Bu iki ad ileride çok işimize yarayacak.'),
 b('Aklında tutmanın yolu:','Kuzey: Yengeç','Güney: Oğlak','Ortada: Ekvator')],
 q('Oğlak Dönencesi nerededir?',['Güney Yarım Küre’de','Kuzey Yarım Küre’de','Ekvator’un tam üstünde'],0,['Kuzeydeki dönencenin adı Yengeç’tir.','Ekvator’un üstünde dönence yoktur; dönenceler onun iki yanındadır.'],'Evet: Oğlak güneyde, Yengeç kuzeydedir.'),
 [a('Haritayı üç kat yatay çizgi gibi düşün.',TB([['üstte','Yengeç Dönencesi'],['ortada','Ekvator'],['altta','Oğlak Dönencesi']],(90,170),bas=False))],
 q('Türkiye hangi yarım kürededir?',['Güney Yarım Küre','Kuzey Yarım Küre','Ekvator çizgisi üzerinde'],1,['Güney Yarım Küre’de örneğin Avustralya vardır. Türkiye Ekvator’un kuzeyindedir.','Ekvator, Türkiye’nin çok güneyinden geçer.'],'Evet: Türkiye Ekvator’un kuzeyindedir.')),
P(B1_,'Dünya dik durmaz, eğiktir',[
 a('Dünya’nın kendi çevresinde dönerken etrafında döndüğü hayalî çubuğa **dönme ekseni** denir. Şişe geçirilmiş bir portakal düşün; şiş eksendir.'),
 a('Bu eksen dik durmaz, yana yatıktır. Buna **eksen eğikliği** denir. Eğiklik 23° 27\' (23 derece 27 dakika) kadardır.',S(170,C(150,84,52),L(150,8,150,160,'c-ince'),L(178.7,18,121.3,150,'c-vurgu'),L(102.3,63.3,197.7,104.7),T(190,24,'dönme ekseni',13,a='start'),T(206,112,'Ekvator',13,a='start'),T(142,16,'dik doğrultu',12,a='end'))),
 a('Çok önemli bir ayrıntı: Dünya Güneş’in çevresinde dolanırken eksen **hep aynı yana** yatık kalır.',yoru(('K','L','M','N'))),
 a('Bak, dört konumda da çubuk aynı yöne eğik. Bu yüzden bir yerde kuzey yarı Güneş’e dönük olur, altı ay sonra güney yarı.')],
 q('Dünya dolanırken dönme ekseninin eğikliği için hangisi doğrudur?',['Yazın eğik, kışın dik olur','Yönü her ay tersine döner','Hep aynı yana yatık kalır'],2,['Eksen hiçbir mevsimde dikleşmez. Şekildeki dört konuma bak.','Yönü değişen eksen değil, Güneş’in Dünya’ya göre tarafıdır.'],'Evet: eğiklik ve yönü değişmez.'),
 [a('Elindeki kalemi pencereye doğru biraz yatır. Kalemi hiç oynatmadan masanın etrafında yürü. Kalem hep pencereye yatık kaldı ama masaya göre durumu değişti.')],
 q('Eksen eğikliği ne demektir?',['Dönme ekseninin yana yatık olması','Dünya’nın yuvarlak olması','Güneş’in eğik durması'],0,['Yuvarlaklık başka bir özellik. Burada hayalî çubuğun yatıklığından söz ediyoruz.','Eğik olan Dünya’nın eksenidir, Güneş değil.'],'Evet: eksen 23° 27\' kadar yatıktır.')),
P(B2_,'Aynı ışık, iki farklı alan',[
 a('El fenerini yere tam yukarıdan tut: küçük ve parlak bir leke görürsün. Feneri yana yatır: leke büyür ama solar.'),
 a('Fener aynı fener, ışık aynı ışık. Değişen, ışığın **geliş açısı** ve yayıldığı **alan**.',isin()),
 a('**Dik** gelen ışık **dar** alana toplanır. **Eğik** gelen ışık **geniş** alana yayılır.'),
 a('Bir kavanoz reçeli küçük bir dilime sürersen kalın olur, büyük bir dilime sürersen incelir. Işığın enerjisi de böyledir.'),
 b('Birlikte hesaplayalım. İki alana da 12 birim enerji gelsin.','Dik: 2 kareye düşüyor, 12 ÷ 2 = 6','Eğik: 4 kareye düşüyor, 12 ÷ 4 = 3','Dik gelende bir kareye daha çok enerji düşer'),
 a('Bir kareye düşen enerjiye **birim yüzeye düşen enerji** denir. “Birim yüzey” yalnızca “eşit büyüklükte bir parça” demektir.')],
 q('Aynı ışık bir yüzeye daha eğik gelirse ne olur?',['Aydınlanan alan küçülür','Aydınlanan alan büyür','Gelen toplam ışık artar'],1,['Alanın küçülmesi, ışık dikleşince olur.','Fener aynı; toplam ışık artmadı, yalnızca daha geniş yere yayıldı.'],'Evet: alan büyür, bir kareye düşen enerji azalır.'),
 [a('Yağmurluğa su dökmek gibi düşün: hortumu tam karşıdan tutarsan tek yer ıslanır. Yandan tutarsan aynı su uzun bir şeride yayılır.')],
 q('10 birim enerji 5 eşit kareye yayılıyor. Bir kareye kaç birim düşer?',['50','5','2'],2,['Çarpma yapılırsa 50 çıkar; oysa enerji kareler arasında **paylaşılıyor**.','5, karelerin sayısı. Enerjiyi bu sayıya böl.'],'Evet: 10 ÷ 5 = 2 birim.')),
P(B2_,'Bir kareye düşen enerji, sıcaklığı belirler',[
 a('Bir yüzeyin eşit parçasına ne kadar çok enerji düşerse o parça o kadar çok ısınır.'),
 a('Bunu sınıfta denediklerini düşün. İki özdeş siyah karton, iki özdeş lamba, aynı uzaklık, aynı süre. Yalnız ışığın geliş açısı farklı.',TB([['Karton','Işık','İlk','10 dakika sonra'],['1','dik','20 °C','32 °C'],['2','eğik','20 °C','26 °C']],(60,60,60,120))),
 b('Artışları bulalım.','1. karton: 32 − 20 = 12 °C ısındı','2. karton: 26 − 20 = 6 °C ısındı','Dik ışık alan daha çok ısındı'),
 a('Deneyde bizim bilerek değiştirdiğimiz şey **bağımsız değişkendir**: ışığın geliş açısı.'),
 a('Ona bağlı olarak değişen, ölçtüğümüz şey **bağımlı değişkendir**: sıcaklık artışı.'),
 a('Aynı tuttuklarımız **kontrol edilen değişkenlerdir**: karton, lamba, uzaklık, süre.')],
 q('Bu deneyde bağımsız değişken hangisidir?',['Işığın geliş açısı','Sıcaklık artışı','Lambanın uzaklığı'],0,['Sıcaklık artışını biz ayarlamadık, ölçtük. O bağımlı değişkendir.','Uzaklık iki kartonda da aynı tutuldu; kontrol edilen değişkendir.'],'Evet: bilerek değiştirilen geliş açısıdır.'),
 [b('Üç soru sor, karışmaz.','Neyi ben değiştirdim? Bağımsız','Neyi ölçtüm? Bağımlı','Neleri aynı tuttum? Kontrol edilen')],
 q('Aynı deneyde “10 dakika” süresi neden iki kartonda da aynıdır?',['Sıcaklıklar eşit çıksın diye','Yalnız geliş açısının etkisi görülsün diye','Deney daha çabuk bitsin diye'],1,['Amaç eşit sonuç almak değil; farkın neden çıktığını bilmek.','Süreyi aynı tutmanın nedeni hız değil, adil karşılaştırmadır.'],'Evet: öteki her şey aynıysa fark açıdan gelir.')),
P(B2_,'Yaz, Güneş’e yaklaştığımız için gelmez',[
 a('Çok kişi böyle düşünür: “Yazın Güneş’e yakınız, o yüzden sıcak.” Akla yatkın görünür ama yanlıştır.'),
 a('Dünya’nın Güneş’e en yakın olduğu günler **ocak ayının başıdır**. O günlerde Türkiye’de kış vardır.'),
 a('Bir kanıt daha: aynı gün Türkiye’de kış yaşanırken Avustralya’da yaz yaşanır. İkisi de aynı Dünya’nın üstünde.',TB([['Ocak ayı','Mevsim'],['Türkiye','kış'],['Avustralya','yaz']],(120,110))),
 a('Mevsimi uzaklık belirleseydi bütün Dünya aynı anda yaz, aynı anda kış yaşardı. Demek ki neden bu değil.'),
 b('Asıl nedenler ikisi birlikte:','1) Dönme ekseninin eğik olması','2) Dünya’nın Güneş çevresinde dolanması')],
 q('Mevsimlerin oluşma nedeni hangisidir?',['Dünya’nın yazın Güneş’e yaklaşması','Dünya’nın kendi çevresinde dönmesi','Eksen eğikliği ve dolanma'],2,['En yakın olduğumuz günler ocak başıdır; o sırada bizde kış var.','Kendi çevresinde dönmesi gece ile gündüzü oluşturur.'],'Evet: eğik eksenle dolanmak mevsimleri getirir.'),
 [a('Sobanın yanında iki kişi aynı uzaklıkta otursun. Biri yüzünü sobaya dönsün, öteki yan dursun. Uzaklık aynı, ısınma farklı. Önemli olan nasıl durduğun.')],
 q('Ocak ayında Avustralya’da yaz olması neyi gösterir?',['Mevsimi Güneş’e uzaklığın belirlemediğini','Avustralya’nın Güneş’e çok yakın olduğunu','Dünya’nın ocakta durduğunu'],0,['Dünya’daki iki ülkenin Güneş’e uzaklık farkı, bu büyük uzaklığın yanında yok denecek kadar azdır.','Dünya hiç durmaz, dolanmayı sürdürür.'],'Evet: aynı anda iki farklı mevsim yaşanıyor.')),
P(B3_,'21 Haziran: kuzeyde yaz başlar',[
 a('21 Haziran’da Kuzey Yarım Küre Güneş’e dönüktür. Şekilde sarı taraf gündüz, mavi taraf gece.',gunduz(1)),
 a('Güneş ışınları öğle vakti **Yengeç Dönencesi’ne dik** gelir. Kuzeyde birim yüzeye düşen enerji artar.'),
 b('21 Haziran’da Kuzey Yarım Küre’de:','Yaz başlar','En uzun gündüz, en kısa gece yaşanır','Bu günden sonra gündüzler kısalmaya başlar'),
 a('Güney Yarım Küre’de her şey tersidir: **kış** başlar, en uzun **gece** yaşanır.'),
 a('Dikkat: gündüzler kısalmaya başlasa da geceden hemen kısa olmaz. 23 Eylül’e kadar gündüz geceden uzundur.')],
 q('21 Haziran’da Güney Yarım Küre’de hangi mevsim başlar?',['Yaz','Kış','İlkbahar'],1,['Yaz, o gün kuzeyde başlar. Güney onun tersini yaşar.','İlkbahar başlangıcı 21 Haziran’a değil, başka bir tarihe denk gelir.'],'Evet: kuzeyde yaz, güneyde kış.'),
 [a('Tek bilgiyi ezberle, ötekini çevir.',TB([['21 Haziran','Kuzey','Güney'],['başlayan mevsim','yaz','kış'],['en uzun olan','gündüz','gece']],(120,85,85)))],
 q('21 Haziran’da ışınlar öğle vakti nereye dik gelir?',['Ekvator’a','Oğlak Dönencesi’ne','Yengeç Dönencesi’ne'],2,['Ekvator’a dik geldiği tarihler ilkbahar ve sonbahardadır.','Oğlak güneydedir. Haziranda Güneş’e dönük olan kuzeydir.'],'Evet: kuzeydeki dönence Yengeç’tir.')),
P(B3_,'21 Aralık: kuzeyde kış başlar',[
 a('Altı ay sonra Dünya yolunun öteki ucundadır. Eksen aynı yana yatık ama Güneş artık öbür tarafta.',gunduz(-1)),
 a('Bu kez ışınlar **Oğlak Dönencesi’ne dik** gelir. Güneş’e dönük olan yarı güneydir.'),
 b('21 Aralık’ta Kuzey Yarım Küre’de:','Kış başlar','En uzun gece, en kısa gündüz yaşanır','Bu günden sonra gündüzler uzamaya başlar'),
 a('Güney Yarım Küre’de **yaz** başlar ve en uzun **gündüz** yaşanır.'),
 a('Kuzeye ışınlar bu tarihte daha eğik gelir. Enerji geniş alana yayılır, hava bu yüzden soğuktur.')],
 q('21 Aralık’tan sonra Türkiye’de ne olur?',['Gündüzler uzamaya başlar','Geceler uzamaya devam eder','Gece ile gündüz hemen eşitlenir'],0,['En uzun gece 21 Aralık’tır. Ondan daha uzunu gelmez, geceler kısalır.','Eşitlenme hemen olmaz; üç ay sonra, 21 Mart’ta olur.'],'Evet: en uzun gece geçti, gündüzler uzar.'),
 [a('Merdiven gibi düşün: 21 Aralık en alt basamak, 21 Haziran en üst basamak. Aralıktan sonra gündüz süresi yalnız yukarı çıkabilir.',ZN(['21 Aralık|en kısa','21 Mart|eşit','21 Haziran|en uzun'],44,ust='Türkiye’de gündüz süresi'))],
 q('21 Aralık’ta Güney Yarım Küre’de hangisi yaşanır?',['En uzun gece','En uzun gündüz','Gece gündüz eşitliği'],1,['En uzun gece o gün kuzeyde yaşanır. Güney tersidir.','Eşitlik 21 Mart ve 23 Eylül’de olur.'],'Evet: güneyde yaz başlar, gündüz en uzundur.')),
P(B3_,'21 Mart ve 23 Eylül: gece gündüz eşit',[
 a('Bu iki tarihte Dünya’nın iki yarısı da Güneş’e eşit derecede dönüktür. Işınlar öğle vakti **Ekvator’a dik** gelir.'),
 a('Bu yüzden Dünya’nın her yerinde gece ile gündüz birbirine **eşittir**: yaklaşık 12 saat, 12 saat.'),
 a('Ekvator çizgisi üzerindeki bir yer ise özeldir: orada gündüz yılın **her günü** yaklaşık 12 saattir.'),
 a('Ama başlayan mevsimler iki yarım kürede yine zıttır.',TB([['Tarih','Kuzey','Güney'],['21 Mart','ilkbahar','sonbahar'],['23 Eylül','sonbahar','ilkbahar']],(90,100,100))),
 b('21 Mart’tan sonra Türkiye’de:','Gündüzler geceden uzun olur','Bu, 23 Eylül’e kadar sürer','23 Eylül’den sonra geceler daha uzundur')],
 q('23 Eylül’de Türkiye’de hangi mevsim başlar?',['İlkbahar','Yaz','Sonbahar'],2,['İlkbahar o gün Güney Yarım Küre’de başlar. Türkiye kuzeyde.','Yaz 21 Haziran’da başlamıştı; eylülde biter.'],'Evet: kuzeyde sonbahar, güneyde ilkbahar.'),
 [a('Takvimi dolaş: mart ilkbahar, haziran yaz, eylül sonbahar, aralık kış. Bu Türkiye’nin sırası. Güney için her birinin karşısındakini al.',ZN(['21 Mart|ilkbahar','21 Haz.|yaz','23 Eyl.|sonbahar','21 Ara.|kış'],44,ust='Kuzey Yarım Küre'))],
 q('Hangi tarihte Dünya’nın her yerinde gece ile gündüz eşittir?',['21 Mart','21 Haziran','21 Aralık'],0,['21 Haziran’da kuzeyde gündüz en uzundur, eşitlik yoktur.','21 Aralık’ta kuzeyde gece en uzundur, eşitlik yoktur.'],'Evet: 21 Mart ve 23 Eylül eşitlik günleridir.')),
P(B3_,'Dört tarihi tek resimde oku',[
 a('Sınavda en çok bu resim çıkar. Ezberlemek yerine okumayı öğrenelim.',yoru(('21 Haziran','23 Eylül','21 Aralık','21 Mart'))),
 a('**Birinci adım:** Eksenin üst ucuna bak. Üst uç **Güneş’e doğru** yatıksa kuzey Güneş’e dönüktür. Orası 21 Haziran.'),
 a('**İkinci adım:** Üst uç **Güneş’ten uzağa** yatıksa kuzey sırtını dönmüştür. Orası 21 Aralık.'),
 a('**Üçüncü adım:** Arada kalan iki konum 21 Mart ve 23 Eylül’dür. Ok yönünde ilerle: Aralık’tan sonra Mart, Haziran’dan sonra Eylül gelir.'),
 a('Dikkat: resimde Haziran bazen sağda, bazen solda çizilir. Yerini değil, eksenin **yatış yönünü** oku.')],
 q('Eksenin üst (kuzey) ucu Güneş’e doğru yatıksa Kuzey Yarım Küre’de ne başlar?',['Kış','Yaz','Sonbahar'],1,['Kış, üst uç Güneş’ten uzağa yatıkken başlar.','Sonbahar ara konumlardan birinde, 23 Eylül’de başlar.'],'Evet: kuzey Güneş’e dönük, 21 Haziran.'),
 [b('Kısa hâli:','Üst uç Güneş’e yatık: Haziran','Üst uç Güneş’ten uzağa: Aralık','Aralıktan sonraki: Mart','Hazirandan sonraki: Eylül')],
 q('Dünya 21 Aralık konumundan ok yönünde ilerliyor. Sıradaki özel tarih hangisidir?',['23 Eylül','21 Haziran','21 Mart'],2,['Eylül, Aralık’tan **önce** gelir.','Haziran’a varmadan önce bir durak daha var.'],'Evet: Aralık, Mart, Haziran, Eylül diye gider.')),
P(B3_,'Gölge boyu ve gündüz süresi',[
 a('Işık ne kadar dik gelirse gölge o kadar kısa olur. Türkiye’de bir çubuğun öğle gölgesine bakalım.',golge([('21 Haziran|en kısa',73),('21 Mart ve|23 Eylül',50),('21 Aralık|en uzun',27)])),
 a('Işık Haziran’da dike en yakın gelir ama Türkiye’ye **hiçbir gün tam dik gelmez**. Çünkü Türkiye Yengeç Dönencesi’nin kuzeyindedir.'),
 a('Güneş ışınlarını tam dik alabilen yerler yalnız iki dönencenin arası ve dönencelerin kendisidir.'),
 b('Türkiye’de 21 Aralık’tan 21 Haziran’a giderken:','Gündüz uzar','Öğle gölgesi kısalır','Işınlar dike yaklaşır')],
 q('Türkiye’de öğle gölgesinin en uzun olduğu tarih hangisidir?',['21 Aralık','21 Haziran','23 Eylül'],0,['Haziranda Güneş en yüksektedir, gölge en kısadır.','Eylülde gölge ortadadır; Güneş daha da alçalacak.'],'Evet: ışınlar en eğik o gün gelir.'),
 [a('Uzun gölge, uzun gece: ikisi de kışın. Kısa gölge, kısa gece: ikisi de yazın. Türkiye için bu eşleme işini görür.')],
 q('Türkiye’de bir direğin öğle gölgesi günden güne uzuyor. Hangi aralıkta olabiliriz?',['21 Ocak ile 21 Mart arası','21 Temmuz ile 21 Eylül arası','21 Mart ile 21 Haziran arası'],1,['Ocaktan marta Güneş yükselir, gölge kısalır.','Marttan hazirana gölge kısalmaya devam eder.'],'Evet: Haziran’dan Aralık’a kadar gölge uzar.')),
P(B3_,'Eksen eğik olmasaydı ne olurdu?',[
 a('Sınavın sevdiği bir soru bu. Eğikliği sıfır yapalım, Dünya dimdik dolansın.',S(130,C(52,66,17,'c-dolu2'),T(52,102,'Güneş',12),C(210,66,34),L(210,18,210,114),L(176,66,244,66,'c-vurgu'),OK(80,66,170,66),T(254,70,'Ekvator',12,a='start'))),
 a('O zaman ışınlar yıl boyunca hep **Ekvator’a dik** gelirdi.'),
 b('Sonuçları:','Öğle ışığının açısı yıl boyu aynı kalırdı','Mevsim değişimi yaşanmazdı','Gece ve gündüz her gün eşit olurdu'),
 a('Ama Dünya’nın her yeri aynı sıcaklıkta olmazdı. Ekvator yine sıcak, kutuplar yine soğuk olurdu; çünkü Dünya yuvarlaktır.')],
 q('Eksen eğikliği olmasaydı hangisi yaşanmazdı?',['Gece ve gündüz','Yılın 365 gün sürmesi','Mevsim değişimi'],2,['Gece gündüz dönmeyle oluşur; Dünya yine dönerdi.','Yılın süresi dolanmaya bağlıdır; Dünya yine dolanırdı.'],'Evet: ışığın açısı değişmez, mevsim de değişmez.'),
 [a('Ayrı ayrı eşle: dönme varsa gece gündüz var. Dolanma varsa yıl var. Eğiklik de eklenirse mevsimler var.')],
 q('Eksen dik olsaydı Türkiye’de gündüz süresi yıl boyunca nasıl olurdu?',['Hep 12 saat kadar','Yazın uzun, kışın kısa','Hep 24 saat'],0,['Yaz kış farkı eğiklikten gelir. Eğiklik yoksa fark da yok.','Dünya dönmeye devam eder; gece yine olur.'],'Evet: her gün gece ile gündüz eşit olurdu.')),
P(B4_,'Hava olayı: bugün, burada',[
 a('“Bugün Trabzon’da yağmur var.” Bu bir **hava olayıdır**: belli bir yerde, kısa sürede yaşanır.'),
 a('Yağmur, kar, dolu, sis, çiy, kırağı, rüzgâr, fırtına birer hava olayıdır.'),
 a('Yağışlar havadaki su buharından oluşur. Su buharının soğuyup su damlasına dönmesine **yoğuşma** denir. Olayların farkına bakalım.',TB([['Olay','Nasıl oluşur?'],['yağmur','bulutta su damlaları büyür, düşer'],['kar','su buharı bulutta buz kristali olur'],['dolu','bulutta damlalar donar, düşer'],['sis','su buharı yere yakın yoğuşur'],['çiy','su buharı yüzeyde damla olur'],['kırağı','su buharı yüzeyde buz olur']],(66,240),13,26)),
 a('Hava olaylarını inceleyen bilim **meteoroloji**, bu işin uzmanı **meteorologdur**.'),
 a('Hava olayları çabuk değişir. Bu yüzden hava tahmini kesin değildir: “yağış bekleniyor” denir.')],
 q('Hangisi bir hava olayını anlatır?',['Akdeniz kıyılarında yazlar kurak geçer','Yarın öğleden sonra Van’da kar bekleniyor','Ekvator çevresi yıl boyu sıcaktır'],1,['“Yazlar” diyor: her yıl olanı anlatıyor, tek günü değil.','“Yıl boyu” diyor: uzun süreyi anlatıyor.'],'Evet: tek yer, kısa süre.'),
 [a('Pencereden bakıp görebildiğin şey hava olayıdır: “şu an rüzgârlı” gibi. Yıllarca kayıt tutmadan söyleyemeyeceğin şey hava olayı değildir.')],
 q('Sabah otların üstünde görülen su damlacıklarına ne denir?',['Dolu','Kırağı','Çiy'],2,['Dolu buluttan düşen buz parçasıdır.','Kırağı buz hâlindedir. Burada damla var.'],'Evet: su buharı soğuk yüzeyde yoğuşmuştur.')),
P(B4_,'Rüzgâr nereden nereye eser?',[
 a('Hava altındaki yere bastırır. Bu baskıya **hava basıncı** denir. Hava haberlerinde birimi **milibar** olarak geçer; sayı büyükse baskı çoktur.'),
 a('Hava ısınınca genleşir, hafifler ve **yükselir**. Yükseldiği yerde yere yapılan basınç azalır: **alçak basınç alanı** oluşur.'),
 a('Hava soğuyunca sıkışır, ağırlaşır ve **alçalır**. Orada **yüksek basınç alanı** oluşur.'),
 a('Hava, yüksek basınçtan alçak basınca doğru akar. Bu yatay hava hareketine **rüzgâr** denir.',bas_()),
 b('Birlikte: yazın gündüz deniz kenarındayız.','Kara çabuk ısınır: alçak basınç','Deniz serin kalır: yüksek basınç','Rüzgâr denizden karaya eser'),
 a('Gece tersi olur: kara çabuk soğur, rüzgâr çoğunlukla karadan denize eser.'),
 a('İki yer arasındaki basınç farkı büyükse rüzgâr da güçlü olur.')],
 q('Rüzgâr hangi yönde eser?',['Yüksek basınçtan alçak basınca','Alçak basınçtan yüksek basınca','Her zaman kuzeyden güneye'],0,['Yön ters. Hava, çok sıkıştığı yerden az sıkıştığı yere gider.','Yönü pusula değil, basınç farkı belirler.'],'Evet: yüksekten alçağa.'),
 [a('Şişirilmiş balonun ağzını aç. İçeride basınç yüksek, dışarıda düşük. Hava içeriden dışarı çıkar. Rüzgâr da böyledir.')],
 q('K’de basınç 1020, L’de 1005 birim. Rüzgâr nasıl eser?',['L’den K’ye','K’den L’ye','Rüzgâr oluşmaz'],1,['L’nin basıncı daha küçük; hava oraya doğru gider.','Basınçlar farklı olduğu için hava hareket eder.'],'Evet: 1020 büyük, K’den L’ye.')),
P(B4_,'İklim: yıllar boyu, geniş bölge',[
 a('“Karadeniz kıyıları her mevsim yağışlıdır.” Bu cümle bir günü değil, uzun yılları anlatır. Bu **iklimdir**.'),
 a('**İklim**, geniş bir bölgede uzun yıllar (yaklaşık 30-35 yıl) boyunca gözlenen hava olaylarının **ortalamasıdır**.'),
 a('İklimi inceleyen bilim **iklim bilimi (klimatoloji)**, uzmanı **iklim bilimcidir (klimatolog)**.'),
 a('İkisini yan yana koyalım.',TB([['Hava olayı','İklim'],['dar alan','geniş bölge'],['kısa süre','uzun yıllar'],['çabuk değişir','çok yavaş değişir'],['meteoroloji','iklim bilimi']],(140,150))),
 a('İpucu kelimeler: “bugün, yarın, bu hafta” hava olayına; “genellikle, her yıl, yazları” iklime götürür.')],
 q('Hangi cümle iklimle ilgilidir?',['Bu sabah yollarda sis vardı','Hafta sonu fırtına bekleniyor','İç Anadolu’da kışlar soğuk ve kar yağışlı geçer'],2,['“Bu sabah” tek bir günü anlatıyor.','“Hafta sonu” kısa bir süre.'],'Evet: geniş bölge, her yıl yinelenen durum.'),
 [a('Bir arkadaşın bugün üzgün olabilir; bu hava olayı gibidir. Ama yıllardır neşeli biri olarak tanınır; bu da iklim gibidir.')],
 q('Bir bölgenin iklimini söyleyebilmek için ne gerekir?',['Uzun yılların kayıtları','Bir haftalık ölçüm','Yalnız en sıcak günün sıcaklığı'],0,['Bir hafta, yalnız o haftanın havasını anlatır.','Tek gün ortalamayı göstermez.'],'Evet: 30-35 yılın ortalamasına bakılır.')),
P(B5_,'Sera etkisi ve ısınan Dünya',[
 a('Güneşte bekleyen arabanın içi dışarıdan sıcak olur. Işık camdan girer, ısı kolay çıkamaz.'),
 a('Dünya’yı saran hava tabakasına **atmosfer** denir. Atmosferdeki bazı gazlar da buna benzer iş görür. Karbondioksit, metan ve su buharı gibi gazlara **sera gazları** denir.',sera()),
 a('**Sera etkisi** doğaldır ve gereklidir. Hiç olmasaydı Dünya çok soğuk olurdu.'),
 a('Sorun, bu gazların **artmasıdır**. Kömür, petrol, doğal gaz gibi **fosil yakıtlar** yanınca karbondioksit çıkar. Ormanlar azalınca karbondioksidi kullanan ağaç da azalır.'),
 a('Artan gazlar daha çok ısı tutar; Dünya’nın ortalama sıcaklığı yükselir. Buna **küresel ısınma** denir. İklimlerin bu yüzden değişmesi **küresel iklim değişikliğidir**.'),
 b('Zinciri kuralım:','Fosil yakıt yanar','Karbondioksit artar','Daha çok ısı tutulur','Ortalama sıcaklık yükselir')],
 q('Sera etkisi için hangisi doğrudur?',['Tamamen zararlıdır, hiç olmamalıdır','Doğaldır; sera gazları artınca sorun olur','Yalnız kışın görülür'],1,['Hiç olmasaydı Dünya yaşam için çok soğuk kalırdı.','Sera gazları her mevsim atmosferdedir.'],'Evet: sorun etkinin kendisi değil, güçlenmesi.'),
 [a('Yorgan gibi düşün. İnce bir yorgan seni üşümekten korur. Üstüne beş yorgan daha atarsan bunalırsın. Sera gazları da böyle.')],
 q('Hangisi atmosferdeki karbondioksidi artırır?',['Fidan dikmek','Rüzgârdan elektrik üretmek','Kömür yakmak'],2,['Bitkiler fotosentezde karbondioksidi kullanır, azaltır.','Rüzgâr santrali çalışırken yakıt yakmaz.'],'Evet: fosil yakıt yanınca karbondioksit çıkar.')),
P(B5_,'İklim değişince ne olur, ne yaparız?',[
 a('Bir yerde bir yaz çok sıcak geçti diye “iklim değişti” denmez. Uzun yılların gidişine bakılır.',GR(['1990','2000','2010','2020'],[14.2,14.4,14.6,15.0],15.2,.2,'Ortalama sıcaklık (°C), örnek veri',False,14)),
 a('Sıcaklık arttıkça **buzullar erir**, **deniz seviyesi yükselir**. Alçak kıyılar su altında kalabilir.'),
 a('Bazı yerlerde kuraklık, bazı yerlerde sel ve fırtına artabilir. Canlıların yaşam alanları daralır.'),
 b('Azaltmak için yapılabilecekler:','Fosil yakıt yerine rüzgâr, güneş enerjisi','Toplu taşıma, bisiklet, yürüme','Enerji tasarrufu ve geri dönüşüm','Ormanları korumak, ağaçlandırmak')],
 q('Hangisi küresel ısınmanın sonucudur?',['Buzulların erimesi','Dünya’nın eksen eğikliği','Gece ile gündüzün oluşması'],0,['Eksen eğikliği ısınmadan bağımsızdır, mevsimlerin nedenidir.','Gece gündüz, dönmenin sonucudur.'],'Evet: buzullar erir, deniz seviyesi yükselir.'),
 [a('Neden ile sonucu ayır. Fosil yakıt **nedendir**. Buzulların erimesi **sonuçtur**. Ağaç dikmek **önlemdir**.',ZN(['neden|fosil yakıt','sonuç|buzul erimesi','önlem|ağaçlandırma'],44))],
 q('Hangisi küresel ısınmayı azaltmaya yardım eder?',['Tek kişilik araç kullanımını artırmak','Toplu taşımayı yaygınlaştırmak','Orman alanlarını tarlaya çevirmek'],1,['Araç arttıkça yanan yakıt da artar.','Ağaç azalınca karbondioksidi kullanan da azalır.'],'Evet: kişi başına yanan yakıt azalır.')),
P(B5_,'Hepsi birlikte: bir soruyu çözelim',[
 a('Soru: Türkiye’de bir öğrenci aynı direğin öğle gölgesini üç tarihte ölçüyor.',TB([['Tarih','I','II','III'],['Gölge (cm)','200','84','31']],(100,60,60,60))),
 a('Tarihler 21 Mart, 21 Haziran ve 21 Aralık’tır ama hangisinin hangisi olduğu yazılmamış.'),
 b('Önce gölgeyi oku.','En uzun gölge 200: I, 21 Aralık','En kısa gölge 31: III, 21 Haziran','Ortada kalan 84: II, 21 Mart'),
 b('Sonra istenenleri yaz.','En uzun gece: I','Gece gündüz eşit: II','Birim yüzeye en çok enerji: III'),
 a('Aynı gün güneydeki bir ülke sorulursa mevsimi **ters çevir**: III numaralı tarihte orada kış başlar.'),
 b('Soruya nereden başlarım?','Yarım küreyi bul: kuzey mi, güney mi?','Tarihi ya da eksenin yönünü bul','Mevsimi, gündüzü, gölgeyi sırayla yaz')],
 q('Aynı öğrencinin I numaralı tarihinde Güney Yarım Küre’de ne başlar?',['Kış','İlkbahar','Yaz'],2,['Kış, o gün kuzeyde başlar.','İlkbahar güneyde 23 Eylül’de başlar.'],'Evet: I, 21 Aralık; güneyde yaz başlar.'),
 [b('Yeniden, tek çizgide:','Uzun gölge: eğik ışık','Eğik ışık: kuzeyde kış','Kuzeyde kış: güneyde yaz')],
 q('Ankara’da gündüz 12 saat ve günden güne uzuyor. Hangi tarihteyiz?',['21 Mart','23 Eylül','21 Haziran'],0,['23 Eylül’de de eşitlik var ama sonrasında gündüzler **kısalmaya** devam eder.','21 Haziran’da gündüz 12 saatten uzundur.'],'Evet: eşitlik var ve gündüz uzuyor, 21 Mart.')),
]

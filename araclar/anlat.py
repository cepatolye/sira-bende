# "Baştan anlat" derslerini şekilleriyle üretir: python3 araclar/anlat.py
import json,math
import os
K=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'icerik','')
def us(a,b):return f"{a}<tspan font-size='11' dy='-7'>{b}</tspan>"
def T(x,y,s,f=14,c='c-yazi',a='middle'):return f"<text class='{c}' x='{x:g}' y='{y:g}' font-size='{f}' text-anchor='{a}'>{s}</text>"
def R(x,y,w,h,c='c-dolu',r=5):return f"<rect class='{c}' x='{x:g}' y='{y:g}' width='{w:g}' height='{h:g}' rx='{r}'/>"
def L(x,y,X,Y,c='c-cizgi'):return f"<line class='{c}' x1='{x:g}' y1='{y:g}' x2='{X:g}' y2='{Y:g}'/>"
def S(h,*p):return f"<svg viewBox='0 0 320 {h}'>"+''.join(p)+'</svg>'
def a(yaz,sekil=None):return {'yaz':yaz,**({'sekil':sekil} if sekil else {})}
def q(kok,sik,dogru,neden,evet,sekil=None):
    n=list(neden);n.insert(dogru,None);return {'kok':kok,'sik':sik,'dogru':dogru,'neden':n,'evet':evet,**({'sekil':sekil} if sekil else {})}
def p(baslik,adim,soru,yine,soru2):return {'baslik':baslik,'adim':adim,'soru':soru,'yine':yine,'soru2':soru2}
# ---------- ÜSLÜ ----------
def katla(n):
    o=[]
    for i in range(n+1):
        w=72/2**i if i<3 else 12;k=2**i;x=8+i*80
        o.append(T(x+36,24,'düz kâğıt' if i==0 else f'{i}. katlama',13))
        for j in range(k):o.append(R(x+36-w/2,96-j*7,w,6,'c-dolu' if j%2 else 'c-dolu2',1))
        o.append(T(x+36,124,f'{k} kat',15))
    return S(134,*o)
def kare(n):
    b=24;x0=160-n*b/2;return S(n*b+36,*[R(x0+i*b,6+j*b,b,b,'c-dolu',0) for i in range(n) for j in range(n)],T(160,n*b+28,f'{n} sıra, her sırada {n} kare',14))
def dogru(ad):
    D0=[52,30,0][ad-1];X=lambda v:34+(v+8)*21;o=[L(20,92,306,92)]
    for v in range(-8,5):
        o.append(L(X(v),87,X(v),97));
        if v%2==0 or v==1:o.append(T(X(v),114,str(v).replace('-','−'),13))
    y=[1,-2,4,-8];o.append(f"<circle class='c-dolu2' cx='{X(1):g}' cy='92' r='6'/>")
    for i in range(ad):
        u,v=y[i],y[i+1];h=[34,52,74][i];o.append(f"<path class='c-vurgu' d='M{X(u):g} 88 Q{(X(u)+X(v))/2:g} {92-h*1.35:g} {X(v):g} 88'/>");o.append(f"<circle class='c-dolu2' cx='{X(v):g}' cy='92' r='6'/>")
    import re
    s=S(122-D0,*o);kay_=lambda m:m.group(1)+f"{float(m.group(2))-D0:g}'"
    s=re.sub(r"( (?:y|y1|y2|cy)=')([\d.]+)'",kay_,s)
    return re.sub(r"d='M([\d.]+) 88 Q([\d.]+) ([\d.-]+) ([\d.]+) 88'",lambda m:f"d='M{m[1]} {88-D0} Q{m[2]} {float(m[3])-D0:g} {m[4]} {88-D0}'",s)
def merdiven(n):
    et=['2³','2²','2¹','2⁰','2⁻¹','2⁻²'];us_=[3,2,1,0,'−1','−2'];dg=['8','4','2','1','½','¼'];h=[96,48,24,12,6,3];o=[]
    for i in range(n):
        x=10+i*52;o.append(R(x,112-h[i],36,h[i],'c-dolu2' if i>2 else 'c-dolu',2));o.append(T(x+18,132,dg[i],15));o.append(T(x+16,160,us('2',us_[i]),16))
        if i:o.append(T(x-8,104 if i<4 else 98,'÷2',12))
    return S(168,*o)
def ciplar(gr,alt,w=26):
    top=sum(len(g) for g in gr)*(w+4)+(len(gr)-1)*22;x=160-top/2;o=[]
    for i,g in enumerate(gr):
        x1=x
        for t in g:o.append(R(x,10,w,32,['c-dolu','c-dolu2','c-dolu3'][i%3]));o.append(T(x+w/2,32,t,16));x+=w+4
        o.append(T((x1+x-4)/2,62,alt[i],15))
        if i<len(gr)-1:o.append(T(x+8,33,'×',18))
        x+=22
    return S(72,*o)
def bolme():
    o=[T(26,30,'pay',12)]
    for i in range(5):o.append(R(56+i*42,8,32,32,'c-dolu'));o.append(T(72+i*42,30,'2',16))
    o.append(L(48,50,272,50));o.append(T(26,80,'payda',12))
    for i in range(3):o.append(R(56+i*42,60,32,32,'c-dolu2'));o.append(T(72+i*42,82,'2',16));o.append(L(54+i*42,96,90+i*42,4,'c-vurgu'))
    o.append(T(214,82,'2 tane kaldı',13));return S(102,*o)
def tablo(sat,ust=None,w=(110,170),bas=None):
    o=[];y=6;x0=(320-sum(w))/2
    for r in ([ust] if ust else [])+sat:
        x=x0
        for j,c in enumerate(r):o.append(R(x,y,w[j],30,'c-dolu' if r is ust else 'c-cizgi',0));o.append(T(x+w[j]/2,y+20.5,c,14));x+=w[j]
        y+=30
    return S(y+6,*o)
def kay(sayi,yaz):
    o=[]
    for i,(s,t) in enumerate(zip(sayi,yaz)):o.append(T(150,28+i*32,s,19,a='end'));o.append(T(166,28+i*32,t,14,a='start'))
    return S(16+32*len(sayi),*o)
def b(yaz,*satir):return {'yaz':yaz,'satir':list(satir)}
def gruplar(k,n,alt=None):
    o=[];w=14 if n<6 else 11;gw=n*w+12;top=k*gw+(k-1)*12;x=160-top/2
    for i in range(k):
        o.append(R(x,8,gw,34,'c-cizgi'));o+= [f"<circle class='c-dolu2' cx='{x+6+w/2+j*w:g}' cy='25' r='{w*.36:.1f}'/>" for j in range(n)];x+=gw+12
    return S(70 if alt else 50,*o,*([T(160,63,alt,14)] if alt else []))
def tabanus():
    return S(96,T(150,66,'2',46),T(176,40,'3',26),L(188,34,222,24),T(228,28,'üs: kaç tane',13,a='start'),L(134,58,104,66),T(98,70,'taban: hangi sayı',13,a='end'))
def dilim(n):
    w=240/n;return S(72,*[R(40+i*w,10,w,34,'c-dolu2' if i==0 else 'c-cizgi',0) for i in range(n)],T(160,64,f'{n} eş parçanın 1 tanesi',14))
B1_,B2_,B3_,B4_='Kuvvet ne demek?','Sıfır ve eksi üs','Kuvvetlerle işlem','10’un kuvvetleri'
def P(bol,*x):return {'bolum':bol,**p(*x)}
uslu=[
P(B1_,'Önce çarpmayı hatırlayalım',[
 a('Bu konunun tamamı çarpma üstüne kurulu. O yüzden en baştan, çarpmadan başlıyoruz.'),
 a('3 tabak var. Her tabakta 2 kurabiye duruyor.',gruplar(3,2)),
 a('Hepsini sayalım: 2 + 2 + 2 = 6. Üç tane 2’yi **topladık**.'),
 a('Aynı sayıyı tekrar tekrar toplamanın kısa yolu **çarpmadır**: 3 × 2 = 6'),
 b('Birlikte yapalım. 4 tabak, her birinde 5 kurabiye olsun.','5 + 5 + 5 + 5','4 tane 5 var','4 × 5 = 20'),
 a('Sıra değişse de sonuç değişmez: 3 × 2 de 6, 2 × 3 de 6. İkisine de “üç tane 2” diyebilirsin.')],
 q('7 + 7 + 7 hangi çarpmayla aynıdır?',['7 × 7','3 × 7','3 + 7'],1,['7’den kaç tane yazılmış, say. Üç tane var.','Burada 3 ile 7 toplanmaz. Üç tane 7 var, bu 3 × 7 demek.'],'Evet: üç tane 7 var, 3 × 7 = 21.'),
 [a('Parmağınla say. 7 bir, 7 iki, 7 üç. Kaç tane 7 saydın? Üç tane.',gruplar(3,7,'3 tane 7')),
  a('“Üç tane 7” demenin kısa yolu 3 × 7.')],
 q('6 + 6 + 6 + 6 hangi çarpmayla aynıdır?',['4 × 6','6 × 6','4 + 6'],0,['6’dan kaç tane var, say. Dört tane.','Dört tane 6 var; bu 4 × 6 demek, 4 + 6 değil.'],'Evet: dört tane 6, yani 4 × 6 = 24.')),
P(B1_,'Bu kez aynı sayıyı çarpalım',[
 a('Aynı sayıyı tekrar tekrar toplamıştık. Peki tekrar tekrar **çarparsak** ne olur?'),
 a('Bir kâğıdı ikiye katla: 2 kat oldu. Bir daha katla: 4 kat. Bir daha: 8 kat.',katla(3)),
 a('Her katlayışta kat sayısı **2 ile çarpılıyor**. Üç kez katladık: 2 × 2 × 2'),
 b('Bunu birlikte hesaplayalım. Hepsini bir anda yapma, **ikişer ikişer** git.','2 × 2 × 2','önce ilk ikisi: 2 × 2 = 4','sonra kalan 2 ile: 4 × 2 = 8'),
 b('Bir tane daha: üç tane 5 çarpalım.','5 × 5 × 5','5 × 5 = 25','25 × 5 = 125')],
 q('3 × 3 × 3 kaç eder?',['9','27','6'],1,['3 × 3 = 9 doğru, ama bir 3 daha kaldı. 9’u da 3 ile çarp.','3 ile 3 çarpılınca 9 eder, 6 değil. Sonra bir 3 daha var.'],'Evet: 3 × 3 = 9, sonra 9 × 3 = 27.'),
 [b('Yavaş yavaş gidelim. Bulduğunu kenara yaz, kalanla çarp.','4 × 4 × 4','4 × 4 = 16 (bunu yaz)','16 × 4 = 64'),
  a('Kaç tane sayı varsa hepsini kullanmalısın. Kullandığının altını çiz, unutmazsın.')],
 q('2 × 2 × 2 × 2 kaç eder?',['8','16','4'],1,['8’e kadar doğru geldin, bir tane 2 daha var: 8 × 2.','4, yalnız ilk iki 2’nin sonucu. İki tane 2 daha var.'],'Evet: 2, 4, 8, 16.')),
P(B1_,'Uzun yazmayalım: üslü sayı',[
 a('2 × 2 × 2 yazmak kolay. Ama yirmi tane 2 çarpacak olsan? Yazması bile yorar.'),
 a('Bunun kısa yazılışı var. 2’yi bir kez yaz, kaç tane olduğunu **sağ üstüne küçük** yaz: 2^{3}',tabanus()),
 a('Büyük yazılan 2’ye **taban** denir. Hangi sayıyı çarptığını söyler.'),
 a('Üstteki küçük 3’e **üs** denir. O sayıdan **kaç tane** çarptığını söyler.'),
 a('2^{3} “iki üssü üç” diye okunur. Buna “2’nin 3. kuvveti” de denir. İkisi aynı şey.'),
 b('Birlikte açalım: 5^{2} ne demek?','taban 5, üs 2','2 tane 5 yaz: 5 × 5','5 × 5 = 25')],
 q('4 × 4 × 4 × 4 × 4 kısaca nasıl yazılır?',['5^{4}','4^{5}','4 × 5'],1,['Yerleri değişmiş. Çarpılan sayı 4, o büyük yazılır. Kaç tane olduğu üste gider.','4 × 5, beş tane 4’ün **toplamıdır**. Burada 4’ler çarpılıyor.'],'Evet: çarpılan sayı 4, beş tane var.'),
 [a('İki soru sor. **Hangi sayı çarpılıyor?** Onu büyük yaz. **Kaç tane var?** Onu üste küçük yaz.'),
  b('Deneyelim: 6 × 6 × 6','Hangi sayı? 6','Kaç tane? 3','Yazılışı: 6^{3}')],
 q('7 × 7 × 7 kısaca nasıl yazılır?',['3^{7}','7^{3}','7 × 3'],1,['Çarpılan sayı 7. O altta büyük yazılır.','7 × 3, üç tane 7’nin toplamıdır. Burada 7’ler çarpılıyor.'],'Evet: 7’den üç tane, 7^{3}.')),
P(B1_,'2³, 2 × 3 değildir',[
 a('En çok yapılan yanlış bu: 2^{3} görünce 2 ile 3’ü çarpmak. Neden olmadığına bakalım.'),
 a('2 × 3 = 6, üç tane 2’nin **toplamıdır**. 2^{3} ise üç tane 2’nin **çarpımıdır**.',tablo([['2 + 2 + 2 = 6','2 × 3'],['2 × 2 × 2 = 8','2³']],w=(150,90))),
 a('Demek ki üsteki sayıyla çarpma yapılmaz. O yalnız **sayaçtır**: kaç tane yazacağını söyler.'),
 b('Birlikte: 3^{4} kaç?','3 × 3 × 3 × 3','3 × 3 = 9','9 × 3 = 27','27 × 3 = 81')],
 q('5^{3} kaç eder?',['15','125','25'],1,['5 ile 3 çarpılmış. Oysa üç tane 5 yaz: 5 × 5 × 5.','İki tane 5’i çarptın. Üs 3, bir tane 5 daha var.'],'Evet: 5 × 5 = 25, 25 × 5 = 125.'),
 [a('4^{2}’yi karelerle görelim. 4 sıra ve her sırada 4 kare var. Toplam 4 × 4 = 16.',kare(4)),
  a('4 × 2 yapsaydık 8 bulurduk. Kareleri say: 16 tane. Doğrusu 4 × 4.')],
 q('6^{2} kaç eder?',['12','36','8'],1,['6 ile 2 çarpılmış. İki tane 6 yazıp çarp: 6 × 6.','6 ile 2 toplanmış. İki tane 6 yazıp çarp: 6 × 6.'],'Evet: 6 × 6 = 36.')),
P(B1_,'Kolay olanlar: üs 1, taban 1, taban 10',[
 a('Bazı kuvvetler için uzun uzun çarpmana gerek yok. Üç kolay durum var.'),
 a('**Üs 1 ise** o sayıdan bir tane vardır, sayı aynen kalır: 7^{1} = 7. Üssü yazılmamış her sayının üssü 1’dir: 5 = 5^{1}'),
 a('**Taban 1 ise** sonuç hep 1’dir. 1 × 1 × 1 yine 1. Yani 1^{9} = 1'),
 b('**Taban 10 ise** bak ne oluyor.','10 × 10 = 100: iki tane 10, iki sıfır','100 × 10 = 1000: üç tane 10, üç sıfır'),
 a('Demek ki üs kaçsa 1’in yanına **o kadar sıfır** konur.',tablo([['10²','100'],['10³','1000'],['10⁶','1.000.000']],w=(80,130)))],
 q('10^{4} kaç eder?',['40','10.000','1000'],1,['10 ile 4 çarpılmış. Üs 4: 1’in yanına dört sıfır koy.','Üç sıfır var. Üs 4, bir sıfır daha gerekli.'],'Evet: 1’in yanına dört sıfır.'),
 [b('Sıfırları sayarak yaz: 10^{5}','önce 1 yaz','yanına beş sıfır: 100000','okunsun diye nokta koy: 100.000')],
 q('1^{7} kaç eder?',['7','1','8'],1,['1 ile 7 çarpılmış. Yedi tane 1’i çarp: 1 × 1 × 1…','1 ile 7 toplanmış. Yedi tane 1’i çarp.'],'Evet: 1’i kaç kez çarparsan çarp 1.')),
P(B1_,'Eksi sayıları çarpmayı hatırlayalım',[
 a('Bazen taban eksi olur. Eksi sayı, **sıfırın altındaki** sayıdır. Hava −3 derece: sıfırın 3 altı.'),
 a('Önünde işaret olmayan sayı **artıdır**: 6 demek +6 demek. Eksi sayıyı paranteze alırız ki çarpı ile eksi yan yana karışmasın: 6 × (−3)'),
 a('Eksi sayıları iki işe ayırarak çarpacağız. Önce işaretlere bakmadan sayıları çarp. Sonra işarete karar ver.'),
 a('İşaretler **aynıysa** sonuç artı, **farklıysa** sonuç eksi olur.',tablo([['(+) × (+)','artı'],['(−) × (−)','artı'],['(+) × (−)','eksi'],['(−) × (+)','eksi']],w=(120,90))),
 a('“İki eksi neden artı?” Eksi, **tersine çevir** demektir. Bir şeyi iki kez ters çevirirsen ilk hâline döner.'),
 b('Birlikte: (−4) × (−5)','sayılar: 4 × 5 = 20','işaretler aynı: artı','sonuç: 20'),
 b('Bir de şu: 6 × (−3)','sayılar: 6 × 3 = 18','6 artı, 3 eksi: işaretler farklı','sonuç: −18')],
 q('(−3) × (−2) kaç eder?',['−6','6','−5'],1,['Sayılar doğru. İşaretler aynı, ikisi de eksi. Aynıysa sonuç artı.','Sayılar toplanmış. Burada çarpma var: 3 × 2.'],'Evet: 3 × 2 = 6, işaretler aynı, sonuç artı.'),
 [a('Işık düğmesini düşün. Her eksi, düğmeye bir kez basmak. Bir kez basarsan ışık değişir. İki kez basarsan eski hâline döner.'),
  a('(−3) × (−2)’de iki eksi var: iki kez bastın, artıya döndün. Sonuç 6.')],
 q('(−4) × 2 kaç eder?',['8','−8','−2'],1,['Sayılar doğru. Ama yalnız bir eksi var, işaretler farklı.','Toplanmış. Burada çarpma var: 4 × 2 = 8, sonra işaret.'],'Evet: 4 × 2 = 8, işaretler farklı, sonuç −8.')),
P(B1_,'Taban eksi olunca',[
 a('(−2)^{3} ne demek? Üç tane (−2) yaz ve çarp. Kural aynı, yalnız işarete dikkat edeceğiz.'),
 b('İki tane ile başlayalım: (−2)^{2}','(−2) × (−2)','iki eksi, sonuç artı','= 4'),
 b('Bir tane daha ekleyelim: (−2)^{3}','(−2) × (−2) × (−2)','ilk ikisi: 4','4 × (−2) = −8'),
 b('Bir tane daha: (−2)^{4}','bir önceki sonuç: −8','(−8) × (−2) = 16'),
 a('İşaret hep değişti: artı, eksi, artı. Her (−2) seni sıfırın öbür tarafına atıyor.',dogru(3)),
 a('Kural çıktı. Eksi tabanın üssü **çift** sayıysa sonuç **artı**, **tek** sayıysa sonuç **eksi**.')],
 q('(−1)^{6} kaç eder?',['−1','1','−6'],1,['6 tane (−1) var. 6 çift sayı, eksiler ikişer ikişer artıya döner.','(−1) ile 6 çarpılmış. Oysa altı tane (−1) çarpılacak.'],'Evet: üs çift, sonuç artı 1.'),
 [a('Eksileri ikişer ikişer eşleştir. Her çift eksi artı olur. Eşi olmayan eksi kalırsa sonuç eksidir.',ciplar([['−','−'],['−']],['artı','eksi kaldı'])),
  b('(−3)^{3} için deneyelim.','üç eksi: bir çift, bir tek kaldı → eksi','3 × 3 × 3 = 27','sonuç: −27')],
 q('(−5)^{2} kaç eder?',['−25','25','−10'],1,['Sayı doğru. İki eksi bir çift oluşturur, sonuç artı.','(−5) ile 2 çarpılmış. Oysa (−5) × (−5) yazmalısın.'],'Evet: iki eksi eşleşti, sonuç 25.')),
P(B1_,'Parantez varsa, yoksa',[
 a('(−3)^{2} ile −3^{2} birbirine çok benziyor. Ama sonuçları farklı. Farkı yaratan tek şey **parantez**.'),
 a('Kural kısa: üs, yalnız **hemen solunda duran** şeyi çoğaltır.'),
 b('(−3)^{2}: üssün solunda parantez var. İçindeki her şey, eksi de dâhil, iki kez yazılır.','(−3) × (−3)','iki eksi, sonuç artı','= 9'),
 b('−3^{2}: üssün solunda yalnız 3 var. Eksi bir kez yazılır, başta bekler.','−(3 × 3)','3 × 3 = 9','eksiyi önüne koy: −9'),
 a('Yan yana görelim.',tablo([['(−3)²','(−3) × (−3) = 9'],['−3²','−(3 × 3) = −9']]))],
 q('−5^{2} kaç eder?',['25','−25','−10'],1,['Parantez olsaydı doğruydu. Burada üs yalnız 5’i görüyor, eksi dışarıda.','5 ile 2 çarpılmış. Önce 5 × 5, sonra eksiyi koy.'],'Evet: 5 × 5 = 25, eksiyi önüne koyduk: −25.'),
 [a('Parantezi bir kutu gibi düşün. Eksi kutunun içindeyse kutuyla birlikte çoğalır. Dışındaysa bir tane kalır.'),
  b('4 ile bakalım.','(−4)^{2} = (−4) × (−4) = 16','−4^{2} = −(4 × 4) = −16')],
 q('Hangisinin sonucu artıdır?',['−2^{4}','(−2)^{3}','(−2)^{4}'],2,['Eksi dışarıda, bir tane. 16’nın önünde kalır: −16.','Eksi içeride ama üs tek. Bir eksi eşsiz kalır, sonuç −8.'],'Evet: dört eksi, ikişer ikişer eşleşti: 16.')),
P(B2_,'Üs sıfır olursa',[
 a('2^{0} ne demek? “Sıfır tane 2” deyince insanın aklına 0 geliyor. Ama cevap 0 değil. Neden, birlikte bulalım.'),
 a('8’den başla. 8 = 2^{3}. Şimdi her adımda **2’ye böl**.',merdiven(3)),
 a('Sayılara bak: 8, 4, 2. Üslere bak: 3, 2, 1. Sayı 2’ye bölündükçe **üs 1 azalıyor**.'),
 b('Aynı yolda bir adım daha atalım.','2’yi 2’ye böl: 2 ÷ 2 = 1','üs 1 azalsın: 1’den 0’a','demek ki 2^{0} = 1'),
 a('Merdivende yeri burası.',merdiven(4)),
 a('5’le de 100’le de denesen hep 1 çıkar. Taban 0 olmadıkça, **sıfırıncı kuvvet her zaman 1’dir**.'),
 b('Parantez burada da önemli.','(−5)^{0} = 1','−5^{0}: üs yalnız 5’i görür, 5^{0} = 1','eksiyi önüne koy: −1')],
 q('7^{0} kaç eder?',['0','7','1'],2,['Akla ilk 0 geliyor. Ama merdiveni hatırla: 7^{1} = 7, bir adım in: 7 ÷ 7.','7, 7^{1} demek. Bir adım daha in: 7 ÷ 7.'],'Evet: 7 ÷ 7 = 1.'),
 [a('10 ile daha kolay görünür. Her inişte bir sıfır gidiyor.',tablo([['10³','1000'],['10²','100'],['10¹','10'],['10⁰','?']],w=(90,110))),
  a('10’dan da bir sıfır gitsin. Geriye 1 kalır. 10^{0} = 1')],
 q('5^{0} + 3 kaç eder?',['3','4','8'],1,['5^{0} sıfır değil 1’dir. 1 + 3 yap.','5 ile 3 toplanmış. Oysa 5^{0} = 1.'],'Evet: 1 + 3 = 4.')),
P(B2_,'Merdiven 1’in altına iner',[
 a('Merdivende 1’e geldik. Durmak zorunda değiliz, 1’i de 2’ye bölebiliriz.'),
 a('1 ekmeği 2’ye böl: **yarım** ekmek. Bunu {{1|2}} diye yazarız. Üstteki 1 aldığın parça, alttaki 2 kaça böldüğün.',dilim(2)),
 a('Üs yine 1 azaldı. 0’dan 1 eksiltince −1 olur: 2^{−1} = {{1|2}}',merdiven(5)),
 a('Yarımı da 2’ye böl: **çeyrek**. Ekmeğin 4 eş parçasından biri: {{1|4}}. Üs −2 oldu: 2^{−2} = {{1|4}}',dilim(4)),
 a('Merdivenin tamamı bu. Sağa indikçe sayı küçülüyor ama **eksiye düşmüyor**.',merdiven(6)),
 a('Demek ki üssün eksi olması sayıyı eksi yapmaz. **Bölündüğünü** söyler. Yarım ekmek az ekmektir, eksi ekmek değildir.')],
 q('Çeyrekten sonra bir adım daha inelim. 2^{−3} kaç eder?',['−8','{{1|8}}','{{1|6}}'],1,['Üsteki eksi sayıyı eksi yapmaz. Çeyreği 2’ye böl: ekmeğin 8 eş parçasından biri.','Çeyreği 2’ye bölünce alttaki 4, 2 ile çarpılır: 8.'],'Evet: çeyreğin yarısı sekizde bir.'),
 [a('Ekmeği üç kez ortadan kes: 2 parça, 4 parça, 8 parça. Birini al: {{1|8}}',dilim(8)),
  a('Üç kez kestin, üs −3. Bir kez kesseydin −1 olurdu.')],
 q('2^{−2} hangisidir?',['−4','{{1|4}}','{{1|2}}'],1,['Eksi üs sayıyı eksi yapmaz, böler. Ekmeği iki kez ortadan kes.','Bu bir kez kesmek, yani 2^{−1}. İki kez kes.'],'Evet: iki kez kestin, dörtte biri.')),
P(B2_,'Eksi üssün kısa yolu',[
 a('Her seferinde merdiven çizmeyelim. Merdivenden çıkan kısa bir yol var.'),
 a('**1.** Üssün eksisini görmezden gel, kuvveti hesapla. **2.** Bulduğunu {{1|…}} kesrinin **altına** yaz. Hepsi bu.'),
 b('Birlikte: 3^{−2} kaç?','eksiyi görmezden gel: 3^{2}','3 × 3 = 9','altına yaz: {{1|9}}'),
 b('Bir tane daha: 5^{−1}','eksiyi görmezden gel: 5^{1} = 5','altına yaz: {{1|5}}'),
 a('10’da sonuç virgüllü de yazılır. 1 lirayı 10’a böl: 10 kuruş, yani 0,10 lira. Sondaki 0 yazılmasa da olur: **0,1**'),
 b('1 lirayı 100’e bölersen 1 kuruş, yani 0,01 lira. Demek ki:','10^{−1} = {{1|10}} = 0,1','10^{−2} = {{1|100}} = 0,01')],
 q('4^{−2} kaç eder?',['−16','{{1|16}}','−8'],1,['Eksi üs sayıyı eksi yapmaz. 16’yı bulmuşsun, 1’in altına yaz.','4 ile −2 çarpılmış. Önce 4 × 4 = 16, sonra 1’in altına yaz.'],'Evet: 4 × 4 = 16, altına yazdın.'),
 [a('İki işi ayır. Üsteki **sayı** kaç tane yazacağını, önündeki **eksi** aşağı ineceğini söyler.'),
  b('6^{−2} için:','sayı 2: 6 × 6 = 36','eksi: aşağı in, {{1|36}}')],
 q('10^{−1} kaç eder?',['0,1','−10','−1'],0,['Eksi üs sayıyı eksi yapmaz. 10’u 1’in altına yaz.','Merdivende 1 çıkarmıyoruz, 10’a bölüyoruz: 1 ÷ 10.'],'Evet: {{1|10}} = 0,1.')),
P(B2_,'Eksi üs kesrin altındaysa',[
 a('Bazen eksi üs zaten kesrin altında durur: {{1|2^{−3}}}. Ne yapacağız?'),
 a('Alttakini biliyoruz: 2^{−3} = {{1|8}}. Yani soru şu: 1’in içinde kaç tane **sekizde bir** var?',dilim(8)),
 a('Şekle bak, bir bütün 8 parça. Demek ki 8 tane var. {{1|2^{−3}}} = 8 = 2^{3}'),
 a('Kısası: eksi üs **karşı tarafa geçince artı olur**. Üstteyse alta iner, alttaysa üste çıkar.'),
 b('Birlikte: {{1|5^{−2}}}','alttaki eksi üs üste çıkar, artı olur','5^{2} = 25')],
 q('{{1|3^{−2}}} kaç eder?',['{{1|9}}','9','−9'],1,['Bu 3^{−2}’nin kendisi. Burada 3^{−2} altta, üste çıkınca üssü artı olur.','Eksi üs sayıyı eksi yapmaz. Üste çıkar: 3^{2}.'],'Evet: üste çıktı, 3^{2} = 9.'),
 [a('Bir bütünde kaç yarım var? 2 tane. Yarım 2^{−1} idi. Öyleyse {{1|2^{−1}}} = 2',dilim(2)),
  a('Kaç çeyrek var? 4 tane. {{1|2^{−2}}} = 4 = 2^{2}')],
 q('{{1|10^{−2}}} kaç eder?',['0,01','100','20'],1,['0,01, 10^{−2}’nin kendisi. Burada altta duruyor, üste çıkar.','10 ile 2 çarpılmış. 10^{2} iki sıfırlı sayıdır.'],'Evet: 10^{2} = 100.')),
P(B2_,'Hem taban hem üs eksiyse',[
 a('(−2)^{−3} karışık görünüyor çünkü iki eksi var. Ama bu iki eksinin **işi farklı**.'),
 a('**Üsteki** eksi “kesrin altına in” der. **Tabandaki** eksi sonucun işaretine karışır. Sırayla yapalım.'),
 b('Birlikte: (−2)^{−3}','üssün eksisini görmezden gel: (−2)^{3}','üs tek, sonuç eksi: −8','altına yaz: {{1|−8}}','eksiyi en öne al: −{{1|8}}'),
 a('Eksi neden öne geçti? 1 artı, 8 eksi. **İşaretler farklı**, bölmede de sonuç eksidir. O eksiyi başa yazarız.'),
 b('Bir de çift üs: (−2)^{−2}','üssün eksisini görmezden gel: (−2)^{2}','üs çift, sonuç artı: 4','altına yaz: {{1|4}}'),
 a('Üs −2 de olsa −4 de olsa **çift** sayılır. İşaret için yalnız tek mi çift mi, ona bak.')],
 q('(−3)^{−2} kaç eder?',['−{{1|9}}','{{1|9}}','−9'],1,['Taban eksi ama üs çift. İki eksi eşleşir, sonuç artı.','Üsteki eksi kesrin altına indirir. Üs çift, işaret de artı.'],'Evet: (−3)^{2} = 9, altına yazdın.'),
 [b('Kâğıda hep şu iki satırı yaz, karışmaz.','1. satır: eksisiz üsle hesapla','2. satır: 1’in altına yaz'),
  b('(−5)^{−1} için:','(−5)^{1} = −5','altına yaz: {{1|−5}}','eksiyi en öne al: −{{1|5}}')],
 q('(−10)^{−3} kaç eder?',['{{1|1000}}','−{{1|1000}}','−30'],1,['Üs 3, tek. Taban eksi olduğu için sonuç eksi kalır.','(−10) ile 3 çarpılmış. Üç tane (−10) çarp: −1000, sonra altına yaz.'],'Evet: (−10)^{3} = −1000, altına yazdın.')),
P(B3_,'Aynı tabanlar çarpılırsa',[
 a('2^{3} × 2^{2} yapacağız. Kural ezberlemeyelim. Açıp yazalım, kural kendisi çıkacak.'),
 a('2^{3} üç tane 2, 2^{2} iki tane 2 demek. Aralarında da çarpı var.',ciplar([['2']*3,['2']*2],[us('2','3'),us('2','2')])),
 b('Hepsini yan yana yazıp sayalım.','2 × 2 × 2 × 2 × 2','5 tane 2 var','yani 2^{5}'),
 a('Üç taneye iki tane daha ekledik: 3 + 2 = 5. Demek ki tabanlar aynıysa çarparken **üsler toplanır**, taban aynı kalır.'),
 b('Birlikte: 7^{4} × 7^{5}','tabanlar aynı mı? Evet, 7','üsleri topla: 4 + 5 = 9','sonuç: 7^{9}'),
 a('Üssü yazılmayan sayının üssü 1’di. O yüzden 3 × 3^{4} = 3^{1} × 3^{4} = 3^{5}')],
 q('5^{4} × 5^{2} hangisine eşittir?',['25^{6}','5^{6}','5^{8}'],1,['Üsler doğru toplanmış. Ama taban değişmez: yan yana duranlar hâlâ 5.','Üsler çarpılmış. Dört tane 5’in yanına iki tane 5 koy ve say.'],'Evet: 4 + 2 = 6 tane 5 var.'),
 [a('Taşları dizelim. Hepsinde 3 yazıyor.',ciplar([['3']*4,['3']*3],[us('3','4'),us('3','3')])),
  a('Say: 7 taş. Üstlerindeki sayı değişti mi? Hayır, hâlâ 3. Sonuç 3^{7}.')],
 q('2^{6} × 2 hangisine eşittir?',['2^{6}','4^{6}','2^{7}'],2,['Sondaki 2 de bir tane 2. Altı tanenin yanına bir tane daha geldi.','Taban değişmez. Altı tane 2’ye bir tane 2 daha eklendi.'],'Evet: 6 + 1 = 7 tane 2.')),
P(B3_,'Kural ne zaman çalışmaz?',[
 a('Üsleri toplamak için iki şart var: **tabanlar aynı** olacak ve aralarında **çarpı** olacak.'),
 b('Tabanlar farklıysa: 2^{3} × 3^{2}. Üsler toplanmaz, ayrı ayrı hesapla.','2^{3} = 8','3^{2} = 9','8 × 9 = 72'),
 b('Arada artı varsa: 2^{3} + 2^{2}. Tabanlar aynı ama yine toplanmaz. Hesapla.','2^{3} = 8','2^{2} = 4','8 + 4 = 12'),
 a('2^{5} ise 32 eder. 12 ile 32 aynı değil. Yani artıda üsleri toplayan **yanlış** bulur.'),
 b('Aynı sayıdan birkaç tane varsa kısa yol olur: 2^{4} + 2^{4}','iki tane 2^{4} var: 2 × 2^{4}','2 = 2^{1}: 2^{1} × 2^{4}','üsleri topla: 2^{5}'),
 a('Bu, taban da 2 olduğu için oldu. 3^{4} + 3^{4} = 2 × 3^{4}. Burada 2 ile 3 farklı taban, **birleşmez**, öyle kalır.')],
 q('3^{2} + 3^{1} kaç eder?',['27','12','9'],1,['Üsler toplanıp 3^{3} yapılmış. Arada artı var, ayrı ayrı hesapla: 9 ve 3.','9, yalnız 3^{2}. Yanına 3^{1} = 3 gelecek.'],'Evet: 9 + 3 = 12.'),
 [a('Taş örneğine dön. Taşlar yan yana **çarpılıyordu**, o yüzden sayıp tek üs yazabildik. Artıda taşlar birleşmez.'),
  b('Artı görünce hep aynı iş:','her birini ayrı hesapla','sonra topla')],
 q('2^{3} + 2^{3} kaç eder?',['64','16','12'],1,['2^{6} yapılmış. Arada artı var: 8 + 8.','2^{3}, 6 değil 8’dir. 8 + 8 yap.'],'Evet: 8 + 8 = 16.')),
P(B3_,'Aynı tabanlar bölünürse',[
 a('Bölme, kesir çizgisiyle de yazılır: 6 ÷ 2 = {{6|2}}. Üstteki sayıya **pay**, alttakine **payda** denir.'),
 a('6’yı 2 × 3 diye yaz: {{2 × 3|2}}. 2 ile çarpıp 2’ye bölersen başa dönersin, 3 kalır. Yani üstte ve altta **çarpılan** aynı sayıyı çizebilirsin.'),
 a('2^{5} ÷ 2^{3} için üste beş tane 2, alta üç tane 2 yaz. Eşleri çiz.',bolme()),
 b('Ne kaldı, bakalım.','üstte 5 tane vardı','3 tanesi gitti','2 tane kaldı: 2^{2} = 4'),
 a('5 − 3 = 2 yaptık. Demek ki tabanlar aynıysa bölerken **üsler çıkarılır**, taban aynı kalır.'),
 b('Birlikte: 7^{9} ÷ 7^{4}','tabanlar aynı mı? Evet, 7','üsleri çıkar: 9 − 4 = 5','sonuç: 7^{5}')],
 q('3^{6} ÷ 3^{2} hangisine eşittir?',['3^{3}','3^{4}','1^{4}'],1,['Üsler bölünmüş. Altı tane 3’ten iki tanesini sil, kaç kaldı?','Tabanlar da bölünmüş. Geriye kalanlar hâlâ 3.'],'Evet: 6 tane 3’ten 2’si gitti, 4 kaldı.'),
 [b('Açıp silelim: 3^{4} ÷ 3^{2}','üst: 3 × 3 × 3 × 3','alt: 3 × 3','altta iki tane var, üstten iki tane sil','üstte 3 × 3 kaldı: 3^{2}'),
  a('Silmek eksiltmektir: 4 − 2 = 2.')],
 q('{{10^{7}|10^{3}}} hangisine eşittir?',['10^{10}','10^{4}','1^{4}'],1,['Üsler toplanmış, o çarpmanın kuralı. Bölerken çıkar.','Taban aynı kalır: 10. Yalnız üsler çıkarılır.'],'Evet: 7 − 3 = 4.')),
P(B3_,'Yarısı, çeyreği, iki katı',[
 a('Sınavda çok çıkar: “2^{10}’un yarısı kaçtır?” Akla hemen 2^{5} gelir. Yanlış. Bakalım neden.'),
 b('Yarısını almak **2’ye bölmektir**.','2^{10} ÷ 2','2 = 2^{1}: 2^{10} ÷ 2^{1}','üsleri çıkar: 10 − 1 = 9','sonuç: 2^{9}'),
 a('Üs yarıya inmedi, yalnız **1 azaldı**. Küçük sayıyla dene: 2^{3} = 8. Yarısı 4, yani 2^{2}.'),
 b('Çeyreği almak 4’e bölmektir.','4 = 2^{2}','2^{10} ÷ 2^{2} = 2^{8}'),
 b('İki katı ise 2 ile çarpmaktır.','2^{10} × 2^{1}','üsleri topla: 2^{11}')],
 q('2^{20}’nin yarısı hangisidir?',['2^{10}','2^{19}','1^{20}'],1,['Üs yarıya bölünmüş. Sayıyı 2’ye bölmek, bir tane 2 eksiltmektir.','Taban bölünmüş. Taban 2 kalır, yirmi tane 2’den biri gider.'],'Evet: bir tane 2 gitti, 19 tane kaldı.'),
 [a('Kâğıt katlamayı hatırla. Her katlayış iki katına çıkarıyordu. Yarısına dönmek için **bir kat** açarsın, katların yarısını değil.',katla(3))],
 q('2^{6}’nın iki katı hangisidir?',['2^{12}','4^{6}','2^{7}'],2,['Üs iki katına çıkmış. Sayıyı 2 ile çarpmak, bir tane 2 eklemektir.','Taban iki katına çıkmış. Taban 2 kalır.'],'Evet: bir tane 2 eklendi.')),
P(B3_,'Eksi sayılarla toplama, çıkarma',[
 a('Az sonra üslerde 3 − 5 gibi işlemler çıkacak. Önce onu hatırlayalım. Bir sayı doğrusu çiz: sıfırın solu eksi, sağı artı.'),
 a('Kural: **toplarken sağa**, **çıkarırken sola** yürü.'),
 b('3 − 5 için 3’te dur, 5 adım sola git.','2, 1, 0, −1, −2','sonuç: −2'),
 b('−2 + 6 için −2’de dur, 6 adım sağa git.','−1, 0, 1, 2, 3, 4','sonuç: 4'),
 b('İki eksi toplanırsa borç gibi düşün: −2 + (−3)','2 lira borcun vardı','3 lira borç daha geldi','5 lira borç: −5'),
 b('En şaşırtanı: 3 − (−2). Eksi sayıyı **çıkarırken** yön ters döner, sağa yürürsün.','3 + 2','sonuç: 5'),
 a('Bu yalnız iki eksi **yan yana** gelince olur. −3 − 2’de yan yana değiller. Orada sola yürürsün: −5')],
 q('2 − 6 kaç eder?',['4','−4','−8'],1,['Sıra ters olmuş. 2’de dur, 6 adım sola git: sıfırı geçersin.','2 artıydı. 2’den başla, −2’den değil.'],'Evet: 1, 0, −1, −2, −3, −4.'),
 [a('Asansörü düşün. 2. kattasın, 6 kat aşağı iniyorsun. Zemin 0. Bodrum katlar −1, −2… Kaçıncı kattasın?'),
  a('1, 0, −1, −2, −3, −4. Bodrumun 4. katındasın: −4')],
 q('4 − (−1) kaç eder?',['3','5','−5'],1,['Eksi sayıyı çıkarırken yön ters döner. Yan yana iki eksi artı olur: 4 + 1.','Büyüklük doğru, işaret değil. 4’ten 1 adım sağa git.'],'Evet: 4 + 1 = 5.')),
P(B3_,'Üsler eksiyken de aynı',[
 a('Ya altta daha çok varsa? 2^{3} ÷ 2^{5}. Üstte üç tane, altta beş tane 2 var.'),
 b('Silelim.','üstteki 3 tanenin hepsi gitti, yerinde 1 kaldı','altta 2 tane 2 kaldı','sonuç: {{1|2^{2}}} = {{1|4}}'),
 b('Kuralla da aynısı çıkar.','üsleri çıkar: 3 − 5 = −2','2^{−2} = {{1|4}}'),
 a('Kural hiç değişmiyor: çarparken üsleri **topla**, bölerken **çıkar**.'),
 b('Birlikte: 5^{−2} × 5^{6}','üsleri topla: −2 + 6','−2’den 6 adım sağa: 4','sonuç: 5^{4}'),
 b('Dikkat isteyen: 5^{3} ÷ 5^{−2}','üsleri çıkar: 3 − (−2)','iki eksi yan yana, artı olur: 3 + 2 = 5','sonuç: 5^{5}')],
 q('5^{3} ÷ 5^{4} hangisine eşittir?',['5^{−1}','5^{1}','5^{7}'],0,['Sıra önemli. Öndekinden sonrakini çıkar: 3 − 4.','Üsler toplanmış. Bölmede çıkarılır: 3 − 4.'],'Evet: 3 − 4 = −1, yani beşte bir.'),
 [a('Sayı doğrusunda yürü gibi düşün. Çıkarmak sola yürümektir. 3’ten 4 adım sola: 2, 1, 0, −1.'),
  b('2^{−3} × 2^{5} için toplamaktır, sağa yürü.','−3’ten 5 adım sağa','−2, −1, 0, 1, 2','sonuç: 2^{2}')],
 q('2^{4} ÷ 2^{−1} hangisine eşittir?',['2^{3}','2^{5}','2^{−4}'],1,['4 − 1 yapılmış. Ama üs −1: 4 − (−1). İki eksi yan yana, artı olur.','Üsler çarpılmış. Bölerken çıkarılır: 4 − (−1).'],'Evet: 4 − (−1) = 4 + 1 = 5.')),
P(B3_,'Üssün de üssü varsa',[
 a('(2^{3})^{2} ne demek? Parantezin içini bir **paket** say. Pakette üç tane 2 var.'),
 a('Dışarıdaki 2 “bu paketten iki tane yaz ve çarp” diyor.',ciplar([['2']*3,['2']*3],['1. paket','2. paket'])),
 b('Sayalım.','2 paket var','her pakette 3 tane 2','2 × 3 = 6 tane 2: 2^{6}'),
 a('Demek ki üssün üssü varsa **üsler çarpılır**.'),
 b('Birlikte: (5^{4})^{3}','3 paket, her birinde 4 tane 5','4 × 3 = 12','sonuç: 5^{12}'),
 b('Üs eksi de olsa aynı: (2^{−3})^{2}','−3 × 2 = −6','sonuç: 2^{−6}'),
 a('Şununla karıştırma: 2^{3} × 2^{2} yan yana iki sayı, üsleri **topla**. (2^{3})^{2} üst üste iki üs, üsleri **çarp**.')],
 q('(5^{2})^{4} hangisine eşittir?',['5^{6}','5^{8}','5^{16}'],1,['Üsler toplanmış. Burada 4 paket var, her birinde iki tane 5.','4 paket × 2 tane kaç eder? Bir daha çarp.'],'Evet: 4 paket, her birinde 2 tane: 8.'),
 [b('Paketleri açıp yazalım: (3^{4})^{2}','3^{4} × 3^{4}','çarpmada üsler toplanır: 4 + 4 = 8','3^{8}'),
  a('4 + 4 demek 2 tane 4 demek: 2 × 4. Çarpma buradan geliyor.')],
 q('(7^{3})^{3} hangisine eşittir?',['7^{6}','7^{9}','7^{27}'],1,['Üsler toplanmış. 3 paket var, her birinde 3 tane 7.','3 × 3 = 9 eder. 3 paket, her birinde 3 tane.'],'Evet: 3 × 3 = 9 tane 7.')),
P(B3_,'Farklı tabanları aynı yapmak',[
 a('8 × 2^{4} sorulsa? Tabanlar farklı görünüyor: 8 ve 2. Ama 8’in içinde 2’ler saklı.'),
 a('8 = 2 × 2 × 2, yani 8 = 2^{3}. En çok çıkanlar bunlar. Şimdilik buraya bak; sınavda tablo olmayacak, o güne kadar aklında kalsınlar.',tablo([['4','2²'],['8','2³'],['16','2⁴'],['32','2⁵'],['64','2⁶'],['9','3²'],['27','3³'],['81','3⁴'],['25','5²'],['125','5³']],['sayı','üslü hâli'],w=(90,110))),
 b('Birlikte: 8 × 2^{4}','8 yerine 2^{3} yaz: 2^{3} × 2^{4}','üsleri topla: 3 + 4 = 7','sonuç: 2^{7}'),
 b('Bir adım zoru: 8^{4} kaç tane 2’dir?','8 yerine 2^{3} yaz, parantezi unutma: (2^{3})^{4}','üsleri çarp: 3 × 4 = 12','sonuç: 2^{12}'),
 b('Tabloyu unutursan sayıyı hep aynı sayıya **böl**. Önce 2’yi dene, bölünmezse 3’ü, sonra 5’i.','81: 2’ye bölünmez, 3’ü dene','81 → 27 → 9 → 3 → 1','4 kez böldün: 81 = 3^{4}')],
 q('9^{2} hangisine eşittir?',['3^{4}','3^{2}','6^{2}'],0,['3^{2} yalnız bir tane 9 eder. Burada iki tane 9 var.','9 = 3 × 3, yani 3^{2}. 3 × 2 değil.'],'Evet: (3^{2})^{2} = 3^{4}.'),
 [b('Açarak gidelim: 9^{2}','9 × 9','her 9’u aç: 3 × 3 × 3 × 3','4 tane 3: 3^{4}'),
  a('Kısa yol da aynı yere çıkar: (3^{2})^{2}, üsleri çarp, 2 × 2 = 4.')],
 q('4 × 2^{5} hangisine eşittir?',['8^{5}','2^{7}','2^{10}'],1,['Tabanlar çarpılmış. Önce 4 yerine 2^{2} yaz.','Yan yana iki sayı var, üsler toplanır: 2 + 5.'],'Evet: 2^{2} × 2^{5} = 2^{7}.')),
P(B3_,'Hangisi daha büyük?',[
 a('2^{10} mu büyük, 8^{3} mü? Tabanlar farklıyken göz kararı bakmak yanıltır.'),
 b('Önce **tabanları aynı yap**.','8 = 2^{3}','8^{3} = (2^{3})^{3} = 2^{9}','şimdi 2^{10} ile 2^{9}’a bak'),
 a('Hangisinde daha çok 2 çarpılmış? 2^{10}’da. Taban 1’den büyük ve aynıysa **üssü büyük olan büyüktür**.'),
 b('Üsler eksi olunca da aynı: 2^{−2} ile 2^{−3}','−2, −3’ten büyüktür','yani 2^{−2} büyük','kontrol: çeyrek, sekizde birden büyük'),
 b('Taban eşitlenmiyorsa **üsleri** eşitle: 2^{30} ile 3^{20}','2^{30} = (2^{3})^{10} = 8^{10}','3^{20} = (3^{2})^{10} = 9^{10}','9, 8’den büyük: 3^{20} büyük')],
 q('Hangisi en büyüktür?',['4^{3}','2^{5}','8^{1}'],0,['Hepsini 2’nin kuvveti yap. 4^{3} = 2^{6}. 5 ile 6’yı karşılaştır.','8’in kendisi 2^{3}. Taban büyük ama üs çok küçük.'],'Evet: 4^{3} = 2^{6}, ötekiler 2^{5} ve 2^{3}.'),
 [b('Küçük sayılarda hesaplayıp bakabilirsin.','4^{3} = 64','2^{5} = 32','8^{1} = 8'),
  a('Sayılar büyüyünce hesaplamak zor olur. O zaman tabanları aynı yapıp yalnız üslere bak.')],
 q('Hangisi en büyüktür?',['3^{−4}','3^{−1}','3^{−2}'],1,['−4 en küçük üs. 3^{−4} = {{1|81}}, minicik bir parça.','−1, −2’den büyük. {{1|3}} ile {{1|9}}’u karşılaştır.'],'Evet: {{1|3}}, {{1|9}} ve {{1|81}}’den büyük.')),
P(B3_,'Üsler aynı, tabanlar farklıysa',[
 a('2^{3} × 5^{3}. Tabanlar farklı ama bu kez **üsler aynı**. Bunun da kolay bir yolu var.'),
 a('Üç tane 2, üç tane 5 var. Çarpmada sıra önemli değil, onları **eşleştirelim**. Her çift 2 × 5 = 10.',ciplar([['2','5']]*3,['10','10','10'])),
 b('Üç çift oldu.','10 × 10 × 10','yani 10^{3}','= 1000'),
 a('Demek ki üsler aynıysa **tabanlar çarpılır, üs aynı kalır**.'),
 b('Bölmede de öyle: 6^{5} ÷ 3^{5}','üsler aynı: 5','tabanları böl: 6 ÷ 3 = 2','sonuç: 2^{5}'),
 a('Kendine hep sor: **Aynı olan ne?** Aynı olana dokunma, öbürüyle işlem yap.',tablo([['taban aynı','üsleri topla','üsleri çıkar'],['üs aynı','tabanları çarp','tabanları böl']],['','çarpma','bölme'],w=(90,108,108)))],
 q('4^{3} × 5^{3} hangisine eşittir?',['20^{6}','20^{3}','9^{3}'],1,['Tabanlar doğru. Ama üs aynı kalır: üç tane 4 × 5 çifti var.','Tabanlar toplanmış. Her çift 4 × 5 = 20 eder.'],'Evet: üç çift 20, yani 20^{3}.'),
 [a('Üç arkadaş var. Her birinin elinde bir 2, bir 3. Herkes kendi elindekini çarpsın: 6, 6, 6.',ciplar([['2','3']]*3,['6','6','6'])),
  a('Şimdi üçünü çarp: 6 × 6 × 6 = 6^{3}. Demek ki 2^{3} × 3^{3} = 6^{3}')],
 q('12^{4} ÷ 4^{4} hangisine eşittir?',['3^{0}','3^{4}','8^{4}'],1,['Üsler de çıkarılmış. Aynı olana dokunma, üs 4 kalsın.','Tabanlar çıkarılmış. Bölme var: 12 ÷ 4.'],'Evet: 12 ÷ 4 = 3, üs 4 kaldı.')),
P(B4_,'10 ile çarpınca virgül sağa',[
 a('10’un kuvvetlerinde uzun uzun çarpmaya gerek yok. Virgülü yürütmek yeter.'),
 a('3,2 lirayı 10 ile çarp: 32 lira. Rakamlar aynı kaldı, virgül **bir adım sağa** gitti.',kay(['3,2','32','320','3200'],['','× 10','× 10 × 10','× 10 × 10 × 10'])),
 a('Rakam bitince boş kalan yere **0** yazılır. 32’den sonra 320 böyle oldu.'),
 b('Birlikte: 4,56 × 10^{3}','üs 3: üç adım sağa','45,6 → 456 → 4560','sonuç: 4560'),
 a('Virgülü görünmeyen sayıda virgül **en sondadır**: 7 = 7,0'),
 b('Öyleyse 7 × 10^{4}:','üs 4: dört adım sağa','dört tane 0 gelir','sonuç: 70.000')],
 q('4,5 × 10^{2} kaç eder?',['0,045','4500','450'],2,['Virgül sola gitmiş. 10’la çarpınca sayı büyür, virgül sağa gider.','Bir adım fazla. Birinci adım 45, ikinci adım 450.'],'Evet: 45, sonra 450.'),
 [a('Kalemini virgülün üstüne koy. Üs kaçsa o kadar kez sağa atlat. Her atlayışta bir rakamı geç.'),
  b('2,75 × 10^{2} için:','1. atlayış: 27,5','2. atlayış: 275')],
 q('0,6 × 10^{3} kaç eder?',['600','60','0,0006'],0,['İki adım gitmişsin. Üs 3: 6, 60, 600.','Virgül sola gitmiş. Üs artı, sayı büyümeli.'],'Evet: 6, 60, 600.')),
P(B4_,'Eksi üste virgül sola',[
 a('10^{−2} ne demekti? {{1|100}}. Yani 10^{−2} ile çarpmak, 100’e **bölmek** demek.'),
 a('Bölünce sayı küçülür, virgül bu kez **sola** gider.',kay(['3,2','0,32','0,032'],['','÷ 10','÷ 10 ÷ 10'])),
 b('Birlikte: 45 × 10^{−3}','45’in virgülü en sonda: 45,0','üç adım sola: 4,5 → 0,45 → 0,045','sonuç: 0,045'),
 a('Rakam bitince yine 0 yazılır. Virgülün solu boş kalırsa oraya da 0 konur: ,45 değil **0,45**.'),
 a('Akılda kalsın. Üs **artı**: sayı büyür, sağa. Üs **eksi**: sayı küçülür, sola.')],
 q('6 × 10^{−3} kaç eder?',['0,006','6000','−6000'],0,['Sayı büyümüş. Üs eksi, küçülmeliydi: virgül sola.','Üsteki eksi sayıyı eksi yapmaz, küçültür.'],'Evet: 0,6 sonra 0,06 sonra 0,006.'),
 [a('Parayla düşün. 7 lirayı 100’e bölersen 7 kuruş olur: 0,07 lira. İşte 7 × 10^{−2} budur.'),
  b('Adım adım:','7,0','1. adım: 0,7','2. adım: 0,07')],
 q('25 × 10^{−1} kaç eder?',['250','2,5','0,25'],1,['Sağa gitmiş. Üs eksi, sola gitmeli.','İki adım gitmiş. Üs −1, bir adım yeter.'],'Evet: bir adım sola, 2,5.')),
P(B4_,'Sayıyı basamaklarına ayırmak',[
 a('347 sayısında 3, aslında 300 demek. 4, 40 demek. 7 ise 7 demek. Her rakamın değeri **yerine** bağlı.'),
 b('Bunu 10’un kuvvetleriyle yazalım.','300 = 3 × 100 = 3 × 10^{2}','40 = 4 × 10 = 4 × 10^{1}','7 = 7 × 1 = 7 × 10^{0}'),
 a('Hepsini toplayınca: 347 = 3 × 10^{2} + 4 × 10^{1} + 7 × 10^{0}. Buna **çözümleme** denir.'),
 a('Virgülün sağında üs eksiye geçer: onda birler 10^{−1}, yüzde birler 10^{−2}, binde birler 10^{−3}.',tablo([['4','0','7','5'],['10¹','10⁰','10⁻¹','10⁻²']],['onlar','birler','onda bir','yüzde bir'],w=(70,70,75,80))),
 b('Tablodaki sayı 40,75. Yazalım.','4 onluk: 4 × 10^{1}','birler 0, yazmaya gerek yok','7 onda bir: 7 × 10^{−1}','5 yüzde bir: 5 × 10^{−2}','topla: 4 × 10^{1} + 7 × 10^{−1} + 5 × 10^{−2}'),
 b('Tersini de sorarlar: 3 × 10^{2} + 6 × 10^{−1}','yüzler 3, onda birler 6','aradaki onlar ve birler yok: 0 yaz','sonuç: 300,6')],
 q('5 × 10^{1} + 2 × 10^{−2} hangi sayıdır?',['50,2','50,02','52'],1,['10^{−2} yüzde birler basamağıdır. Onda birlere 0 yaz.','10^{−2} virgülün sağındadır. 2, birler basamağına gelmez.'],'Evet: onlar 5, birler 0, onda birler 0, yüzde birler 2.'),
 [a('Kutu çiz. Üstlerine kuvvetleri yaz, rakamı kendi kutusuna koy, boş kutuya 0 yaz.',tablo([['5','0','0','2']],['10¹','10⁰','10⁻¹','10⁻²'],w=(60,60,60,60))),
  a('Virgül hep 10^{0} ile 10^{−1} arasındadır. Oku: 50,02')],
 q('3,08 sayısında 8 hangi kuvvetle çarpılır?',['10^{−1}','10^{2}','10^{−2}'],2,['Virgülden sonra ilk rakam 0. 8 ikinci sırada.','Virgülün sağındaki üsler eksidir.'],'Evet: 8 ikinci sırada, yüzde birlerde.')),
P(B4_,'Bilimsel gösterim nedir?',[
 a('Güneş bize yaklaşık 150.000.000 kilometre uzakta. Bu sıfırları saymak bile zor. Kısa yazmanın bir yolu olsa…'),
 a('Var: 1,5 × 10^{8}. Buna **bilimsel gösterim** denir. Bir sayı, çarpı, 10’un bir kuvveti.'),
 a('Öndeki sayının bir şartı var: **1 ya da 1’den büyük, 10’dan küçük** olacak.'),
 a('Kolay sınaması: virgülün solunda **tek rakam** olacak, o rakam da **0 olmayacak**.',tablo([['15 × 10⁷','iki rakam: olmaz'],['0,15 × 10⁹','solda 0: olmaz'],['1,5 × 10⁸','uygun']],w=(120,150))),
 a('Üçü de aynı uzaklık. Ama kurala uyan yalnız biri. Herkes aynı biçimde yazsın diye böyle anlaşılmış.'),
 b('Birlikte bakalım: 9 × 10^{4} uygun mu?','9 = 9,0','solda tek rakam var, 0 değil','uygun')],
 q('Hangisi bilimsel gösterimdir?',['37 × 10^{4}','0,37 × 10^{6}','3,7 × 10^{5}'],2,['37’de virgülün solunda iki rakam var. Tek olmalı.','Virgülün solunda 0 var. O rakam 0 olamaz.'],'Evet: solda tek rakam var, o da 3.'),
 [a('Öndeki sayıyı kapıdan geçir. 10 ve üstü giremez. 1’den küçük giremez. 1 girer. 10’un altındaki 9,9 da, 9,999 da girer.'),
  b('Deneyelim.','12,4: büyük, giremez','0,8: küçük, giremez','6,05: girer')],
 q('Hangisi bilimsel gösterim **değildir**?',['1 × 10^{3}','10 × 10^{2}','9,9 × 10^{7}'],1,['1 olabilir. Şart “1 ya da daha büyük” diyordu.','9,9 sayısı 10’dan küçük, uygun.'],'Evet: 10 olmaz, 10’dan küçük olmalı.')),
P(B4_,'Büyük sayıyı bilimsel yazmak',[
 a('52.000’i bilimsel gösterimle yazalım. Virgül görünmüyor, demek ki en sonda.'),
 b('Virgülü **ilk rakamın arkasına** kadar götür, adımları say.','52.000 → 5200 → 520 → 52 → 5,2','4 adım gittik','5,2 × 10^{4}'),
 a('Neden 10^{4}? Virgülü 4 adım sola götürünce sayıyı küçülttük. Eski değerine dönsün diye 10^{4} ile çarptık.'),
 b('Birlikte: 306.000','ilk rakam 3, virgül onun arkasına','5 adım: 3,06000','sondaki sıfırları at: 3,06','sonuç: 3,06 × 10^{5}'),
 a('Sıfırı ne zaman atarsın? **Virgülün sağında ve en sondaysa.** 3,50 lira ile 3,5 lira aynı para. Ama 3,06’daki 0 ortada, o kalır. 300’ün sıfırları da kalır, orada virgül yok.')],
 q('7400’ün bilimsel gösterimi hangisidir?',['74 × 10^{2}','7,4 × 10^{3}','7,4 × 10^{2}'],1,['Değeri doğru ama 74, 10’dan büyük. Bir adım daha git.','Adımları yeniden say: 740, 74, 7,4. Kaç adım?'],'Evet: üç adım gittin, 10^{3}.'),
 [a('İlk rakamdan sonra **virgüle kadar** kaç rakam var, say. O sayı üstür. Virgül görünmüyorsa en sondadır. 7400’de 7’den sonra 4, 0, 0: 3 tane.'),
  b('90.000 için:','9’dan sonra 4 rakam var','9 × 10^{4}'),
  b('352,4 için:','3’ten virgüle kadar 5 ve 2 var: 2 rakam','3,524 × 10^{2}')],
 q('250.000’in bilimsel gösterimi hangisidir?',['2,5 × 10^{5}','25 × 10^{4}','2,5 × 10^{4}'],0,['Değeri doğru ama öndeki 25, 10’dan büyük.','2’den sonra kaç rakam var, say: 5, 0, 0, 0, 0.'],'Evet: 2’den sonra 5 rakam var.')),
P(B4_,'Küçük sayıyı bilimsel yazmak',[
 a('Şimdi çok küçük bir sayı: 0,0052. Bu kez virgül **sağa** gidecek.'),
 b('Virgülü, 0 olmayan **ilk rakamın arkasına** götür.','0,0052 → 0,052 → 0,52 → 5,2','3 adım gittik','5,2 × 10^{−3}'),
 a('Neden eksi? Virgülü sağa götürünce sayıyı büyüttük. Eski küçük değerine dönsün diye 10^{−3} ile çarptık.'),
 b('Birlikte: 0,00091','ilk rakam 9, virgül onun arkasına','4 adım sağa: 9,1','sonuç: 9,1 × 10^{−4}'),
 a('Kontrolü kolay. Asıl sayı 1’den küçükse üs **eksi**, 10 ya da daha büyükse **artı** çıkar. Arada kalan sayı zaten hazırdır, üs 0’dır: 5,2 = 5,2 × 10^{0}')],
 q('0,008’in bilimsel gösterimi hangisidir?',['8 × 10^{3}','8 × 10^{−3}','0,8 × 10^{−2}'],1,['Bu 8000 eder. 0,008 çok küçük, üs eksi olmalı.','Değeri doğru ama solda 0 var. Virgülü bir adım daha götür.'],'Evet: üç adım sağa gittin, 10^{−3}.'),
 [b('Parmağını virgüle koy, 8’in arkasına kadar atlat.','0,008','1: 0,08','2: 0,8','3: 8'),
  a('Üç atlayış. Sayı 1’den küçüktü, üs eksi: 8 × 10^{−3}')],
 q('0,06’nın bilimsel gösterimi hangisidir?',['6 × 10^{−1}','6 × 10^{2}','6 × 10^{−2}'],2,['Adımları say: 0,6 sonra 6. İki adım.','Bu 600 eder. Sayı 1’den küçük, üs eksi olmalı.'],'Evet: iki adım sağa, 10^{−2}.')),
P(B4_,'Öndeki sayı değişirse üs de değişir',[
 a('Aynı sayı birkaç biçimde yazılabilir. Hepsinin değeri aynıdır, bak.',tablo([['3,7','10⁵'],['37','10⁴'],['370','10³']],['öndeki sayı','çarpı'],w=(120,90))),
 a('Aşağı indikçe öndeki sayı 10 kat **büyüyor**, üs 1 **azalıyor**. Biri artınca öteki azalıyor ki değer değişmesin.'),
 a('Tahterevalli gibi: bir uç çıkarsa öteki iner. Öndeki 10 kat **küçülürse** üs 1 **artar**.'),
 b('Bununla yarım yazılmışları düzelt: 37 × 10^{4}','37 büyük, 3,7 olmalı','10 kat küçüldü, üs 1 artsın','3,7 × 10^{5}'),
 b('Tersi de olur: 0,4 × 10^{6}','0,4 küçük, 4 olmalı','10 kat büyüdü, üs 1 azalsın','4 × 10^{5}')],
 q('24 × 10^{−5} bilimsel gösterimle nasıl yazılır?',['2,4 × 10^{−6}','2,4 × 10^{−4}','24 × 10^{−4}'],1,['Öndeki küçüldü, üs artmalı. −5’ten 1 adım sağa git.','24 hâlâ 10’dan büyük. Önce onu 2,4 yap.'],'Evet: −5 + 1 = −4.'),
 [b('Emin olamazsan öndeki sayıyı açıp üsleri topla.','24 = 2,4 × 10^{1}','2,4 × 10^{1} × 10^{−5}','1 + (−5) = −4','2,4 × 10^{−4}')],
 q('0,5 × 10^{8} bilimsel gösterimle nasıl yazılır?',['5 × 10^{9}','5 × 10^{7}','0,5 × 10^{7}'],1,['Öndeki 10 kat büyüdü. Denge için üs azalmalı.','Öndeki hâlâ 0,5. Virgülün solunda 0 olamaz.'],'Evet: öndeki büyüdü, üs 7’ye indi.')),
]
# ---------- FİİLİMSİ ---------- (renk: sıfat-fiil sarı, isim-fiil yeşil, zarf-fiil mavi, yüklem çerçeve)
def cum(sat,alt=14):
    o=[];y=8
    for s in sat:
        W=[max(len(k)*8.4+14,(len(b)*6.6+4) if b else 0) for k,c,b in s];bos=6;top=sum(W)+bos*(len(s)-1);x=160-top/2;var=any(b for _,_,b in s)
        for (k,c,b),w in zip(s,W):
            if c:o.append(R(x,y,w,30,c))
            o.append(T(x+w/2,y+20,k,15))
            if b:o.append(T(x+w/2,y+46,b,12))
            x+=w+bos
        y+=56 if var else 38
    return S(y+2,*o)
B1,B2,B3,BY='c-dolu','c-dolu2','c-dolu3','c-cizgi'
def uc():
    o=[R(110,6,100,34,BY),T(160,28,'gül-',16)]
    for i,(k,s,r) in enumerate([('gülen','sıfat gibi',B2),('gülmeyi','ad gibi',B3),('gülünce','zarf gibi',B1)]):
        x=8+i*105;o+=[L(160,40,x+47,70),R(x,70,94,34,r),T(x+47,92,k,16),T(x+47,122,s,13)]
    return S(130,*o)
fiil=[
p('Önce fiili tanı',[
 a('Fiil bir iş, oluş ya da durum anlatır. Kolay sınaması var: sonuna **-mak / -mek** getir, anlamlı oluyor mu?',tablo([['koş-','koşmak: olur, fiil'],['uyu-','uyumak: olur, fiil'],['masa','masamak: olmaz']],w=(80,190))),
 a('Sözcük ek almış olabilir. Ekleri **sondan** soy, -mak getirebildiğin yerde dur: koştular → koş- → koşmak. başlayınca → başla- → başlamak.')],
 q('Hangisinin içinde fiil **yoktur**?',['yazdık','kitaplık','beklerken'],1,['Eklerini soy: yaz- → yazmak. Fiil var.','Eklerini soy: bekle- → beklemek. Fiil var.'],'Evet: kitap → “kitapmak” olmaz.'),
 [a('Sözcüğü ekiyle birlikte ezberleme, içindeki parçaya bak. “Gidiyoruz” → git- → gitmek: olur. “Simitçi” → simit → “simitmek”? Öyle bir iş yok, olmaz.'),
  a('Bulduğun -mak’lı söz, ilk sözcükle **aynı anlamı** taşımalı. Taşıyorsa içinde fiil var.')],
 q('Hangisinin içinde fiil vardır?',['denizci','sabahleyin','anlatınca'],2,['Kökü deniz. “Denizmek” olmaz.','Kökü sabah. “Sabahmak” olmaz.'],'Evet: anlat- → anlatmak.')),
p('Yüklem: yargıyı söyleyen söz',[
 a('Her cümle bir yargı söyler: ne oldu, ne yapıldı ya da nasıldır? Bunu söyleyen söze **yüklem** denir.',cum([[('Kuşlar',None,None),('yuvaya',None,None),('döndü',BY,'ne oldu?')]])),
 a('Yüklem çoğu zaman sondadır ama şart değil: “**Geldi** annem.” Bir cümlede birden çok da olabilir: “**Koştu**, **terledi**, su **içti**.” Üçü de yüklem.'),
 a('“Geldi, geliyor, gelmeli” gibi yargıyı söyleyip bitiren fiile **çekimli fiil** denir. Az sonra kılık değiştirmiş fiilleri arayacağız. O zaman ilk iş, çekimli fiilleri kenara koymak.')],
 q('“Annem akşam erkenden eve geldi.” cümlesinin yüklemi hangisidir?',['geldi','erkenden','annem'],0,['“Erkenden” ne zaman geldiğini söylüyor. Ne olduğunu söyleyen söz hangisi?','“Annem” işi yapan kişi. Ne yaptığını söyleyen söz hangisi?'],'Evet: ne oldu? Geldi.'),
 [a('Cümleyi tek sözcüğe indir. Birine yalnız “Geldi.” dersen bir şey anlatmış olursun.'),
  a('“Erkenden.” ya da “Annem.” deyince karşındaki “Ee, ne olmuş?” der. O soruyu kapatan söz yüklemdir.',cum([[('Annem',None,None),('erkenden',None,None),('geldi',BY,'soruyu kapatan')]]))],
 q('“Kırıldı dün bahçedeki eski salıncak.” cümlesinin yüklemi hangisidir?',['salıncak','dün','kırıldı'],2,['En sonda duruyor ama yargıyı söylemiyor. Salıncağa ne olmuş?','“Dün” zamanı söylüyor. Ne olduğunu söyleyen söz hangisi?'],'Evet: başta duruyor ama ne olduğunu o söylüyor.')),
p('Fiil kılık değiştirirse',[
 a('Şu cümleye bak. İki yerde fiil var: gül- ve gel-. Ama yargıyı yalnız biri söylüyor.',cum([[('Gülen',B2,'gül-'),('çocuk',None,None),('yanımıza',None,None),('geldi',BY,'yüklem')]])),
 a('“Gülen” deyip durursan söz yarım kalır. Kökü fiil ama işi değişmiş: çocuğu anlatıyor. Fiilden gelen, özel bir ek alan ama çekimli olmayan bu sözlere **fiilimsi** denir.'),
 a('Bir fiil üç kılığa girer. **Sıfat gibi**: bir adı anlatır (gülen çocuk). **Ad gibi**: işin adı olur (gülmeyi sevmek). **Zarf gibi**: ne zaman, nasıl olduğunu söyler (gülünce).',uc())],
 q('“Koşan kedi ağaca tırmandı.” cümlesinde fiilimsi hangisidir?',['tırmandı','koşan','ağaca'],1,['Bu çekimli fiil: zamanı da kişiyi de söylüyor. Onu kenara koymuştuk.','Kökü ağaç; içinde fiil yok.'],'Evet: koş- fiilinden geliyor ama çekimli değil, kediyi anlatıyor.'),
 [a('İki soruluk bir süzgeç kur. **1)** İçinde fiil var mı? **2)** Çekimli fiil mi? İlkine evet, ikincisine hayır diyorsan büyük ihtimalle fiilimsi buldun.'),
  a('“Uyuyan bebek uyandı.” Uyuyan: fiil var, çekimli değil → fiilimsi. Uyandı: çekimli → değil.',cum([[('Uyuyan',B2,'fiilimsi'),('bebek',None,None),('uyandı',BY,'çekimli fiil')]]))],
 q('“Kapıyı açıp dışarı baktı.” cümlesinde fiilimsi hangisidir?',['açıp','baktı','kapıyı'],0,['“Baktı” çekimli fiil: geçmişte, o baktı.','Kökü kapı; içinde fiil yok.'],'Evet: aç- fiilinden geliyor, çekimli değil.')),
p('1. kılık: “Hangi?” sorusuna cevap verir',[
 a('“Hangi çocuk?” diye sor. “**Gülen** çocuk.” Bir adı anlatan fiilimsiye **sıfat-fiil** denir.',cum([[('gülen',B2,None),('çocuk',None,None)],[('solmuş',B2,None),('yaprak',None,None)],[('gelecek',B2,None),('hafta',None,None)],[('bitmez',B2,None),('yol',None,None)]])),
 a('Eklerini tek sözle hatırla: **an-ası-mez-ar-dik-ecek-miş**. Gül-**en** çocuk, öpül-**esi** el, bit-**mez** yol, gül-**er** yüz, tanı-**dık** yüz, gel-**ecek** hafta, sol-**muş** yaprak. Harfleri sözcüğe göre değişir.'),
 a('Ek tek başına yetmez, göreve de bak. “Babam yarın **gelecek**.” çekimli fiil, yüklem. “**Gelecek** hafta” derken hangi hafta olduğunu söylüyor: sıfat-fiil.')],
 q('Hangisinde altı çizili söz sıfat-fiildir?',['Babam yarın __gelecek__.','__Bekleyen__ yolcular içeri girdi.','__Beklemek__ onu yordu.'],1,['Burada yargıyı o söylüyor, yüklem. “Gelecek hafta” deseydik sıfat-fiil olurdu.','“Hangi?” sorusuna cevap vermiyor. Yoran şey bir iş: beklemek.'],'Evet: hangi yolcular? Bekleyen yolcular.'),
 [a('Parmağınla bir kalabalıktan birini gösterdiğini düşün. “Şu **şarkı söyleyen** kız, şu **düşen** çocuk…” Hangisi olduğunu tarif ediyorsun.'),
  a('Sıfat-fiil bu tariftir. Tarif ettiği ad çoğu zaman hemen ardında durur: düşen **çocuk**, yanmış **ekmek**.')],
 q('“Kırılmış bardağı annem çöpe attı.” cümlesinde sıfat-fiil hangisidir?',['attı','çöpe','kırılmış'],2,['Bu çekimli fiil, cümlenin yüklemi.','Kökü çöp; içinde fiil yok.'],'Evet: hangi bardak? Kırılmış bardak.')),
p('Sıfat-fiilin iki sürprizi',[
 a('**Ad düşebilir.** “Geciken kişiler içeri alınmadı.” yerine “**Gecikenler** içeri alınmadı.” deriz. Kişiler sözü gitti, ama anlam duruyor. Bu yine sıfat-fiildir; adına adlaşmış sıfat-fiil denir.',cum([[('geciken',B2,None),('kişiler',None,None)],[('gecikenler',B2,'ad düştü')]])),
 a('**-dik eki kılığını değiştirir.** Üstüne -im, -imiz gibi iyelik eki gelince -diğ- olur: “**okuduğum** kitap”, “**gittiğimiz** köy”. “Okuduğum…” deyip durursan yargı bitmez; demek ki çekimli fiil değil. Hangi kitap? Okuduğum kitap: sıfat-fiil.')],
 q('Hangisinde sıfat-fiil vardır?',['Dün çok yorulduk.','Kitap okumayı seviyor.','Seçtiğim renk maviydi.'],2,['“Yorulduk” çekimli fiil, cümlenin yüklemi.','“Neyi seviyor?” sorusuna cevap veriyor; bir adı tarif etmiyor.'],'Evet: hangi renk? Seçtiğim renk.'),
 [a('“Seçtiğim renk maviydi.” Hangi renk? **Seçtiğim** renk. İçinde seç- var ve rengi tarif ediyor: sıfat-fiil.'),
  a('Bir de düşen adı geri koymayı dene. “Kazananlar alkışlandı.” → “Kazanan **kişiler** alkışlandı.” Oturuyorsa sıfat-fiil.',cum([[('kazananlar',B2,None)],[('kazanan',B2,None),('kişiler',None,'geri koyduk')]]))],
 q('“Bilenler elini kaldırdı.” cümlesinde “bilenler” nedir?',['yüklem','sıfat-fiil','fiilimsi değil'],1,['Yargıyı söyleyen “kaldırdı”.','İçinde bil- fiili var ve “bilen kişiler” demek.'],'Evet: “bilen kişiler”den kişiler düşmüş.')),
p('2. kılık: Bir işin adı',[
 a('“Neyi seviyorsun?” diye sorunca “**Yüzmeyi**.” dersin. Burada yüzmek bir işin **adı** olmuş. Buna **isim-fiil** denir.',cum([[('Kardeşim',None,None),('yüzmeyi',B3,'neyi?'),('seviyor',BY,'yüklem')]])),
 a('Üç eki var: **-ma, -ış, -mak**. Oku-**ma**, gül-**üş**, koş-**mak**. Üstüne başka ek de gelebilir: okuma-yı, gülüş-ün, koşmak-tan.'),
 a('İki şeye birden bak: bu eklerden birini almış mı ve **yapılan işi** mi anlatıyor? İkisi de evetse isim-fiildir.')],
 q('Hangisinde altı çizili söz isim-fiildir?',['Ablam resim __yapmayı__ öğrendi.','Resim __yapan__ ablam gülümsedi.','Ablam resim __yaptı__.'],0,['“Hangi ablam?” sorusuna cevap veriyor: sıfat-fiil.','Çekimli fiil, cümlenin yüklemi.'],'Evet: neyi öğrendi? Yapma işini.'),
 [a('Bir hobi listesi yaz: **okumak**, **koşmak**, **yüzme**… Her satır bir işin adı. İsim-fiiller bu listeye yazılabilir.'),
  a('“Okuyan” ya da “okuyunca” hobi listesine yazılmaz. Onlar başka kılıkta.')],
 q('“Erken kalkmak ona zor geliyor.” cümlesinde isim-fiil hangisidir?',['geliyor','kalkmak','erken'],1,['Çekimli fiil, cümlenin yüklemi.','İçinde fiil yok; ne zaman kalktığını söylüyor.'],'Evet: ne zor geliyor? Kalkma işi.')),
p('3. kılık: “Ne zaman, nasıl?”',[
 a('“Ne zaman eve gittik?” diye sorunca “Yağmur **başlayınca**.” dersin. İşin ne zaman ya da nasıl yapıldığını söyleyen fiilimsi **zarf-fiildir**.',cum([[('Yağmur',None,None),('başlayınca',B1,'ne zaman?'),('eve',None,None),('gittik',BY,'yüklem')]])),
 a('Sık gördüklerin: gel-**ince**, uyur-**ken**, koş-**arak**, al-**ıp**, dur-**madan**, gül-**dükçe**, gel-**eli**, gel-**ir** gel-**mez**. “-ıp” iki işi art arda da bağlar: “Kalk**ıp** gitti.”'),
 a('Soruyu çoğu zaman yükleme sorarsın: “Nasıl geldi?” “**Koşarak** geldi.” “Durmadan”daki -ma seni şaşırtmasın; ek bütün olarak **-madan**.')],
 q('Hangisinde altı çizili söz zarf-fiildir?',['__Koşan__ çocuk düştü.','__Koşmayı__ çok seviyor.','Okula __koşarak__ gitti.'],2,['“Hangi çocuk?” sorusuna cevap veriyor: sıfat-fiil.','“Neyi seviyor?” sorusuna cevap veriyor: isim-fiil.'],'Evet: nasıl gitti? Koşarak gitti.'),
 [a('Cümleyi bir film sahnesi say. Asıl olay yüklem. Zarf-fiil o olayın ne zaman ve nasıl olduğunu gösterir: “Kapı **çalınca** kalktı. **Gülerek** açtı.”'),
  a('Zarf-fiili, ona bağlı sözlerle birlikte çıkar; asıl olay yerinde durur: “Kalktı. Açtı.” Yalnız ne zaman ve nasıl olduğu eksilir.')],
 q('“Yemeğini bitirmeden sofradan kalktı.” cümlesinde zarf-fiil hangisidir?',['kalktı','bitirmeden','sofradan'],1,['Çekimli fiil, cümlenin yüklemi.','Kökü sofra; içinde fiil yok.'],'Evet: nasıl kalktı? Bitirmeden. Ek bütün olarak -meden.')),
p('Tuzak 1: İşi bırakmış, ad olmuş',[
 a('Dondurma, çakmak, dolma, danışma… Hepsi fiilden doğmuş. Ama artık bir işi değil, **bir şeyin ya da yerin yerleşmiş adını** söylüyorlar. Bunlara **kalıcı isim** denir, fiilimsi sayılmazlar.'),
 a('“Dondurma aldım.” derken dondurma işini almadın, yiyeceği aldın. “Danışmaya sordum.” derken bir yeri söylüyorsun.'),
 a('Aynı söz iki türlü kullanılabilir; cümle karar verir.',tablo([['Kazmayı depoya koy.','alet: kalıcı isim'],['Toprağı kazmayı bırak.','yapılan iş: isim-fiil']],w=(165,145)))],
 q('Hangisinde altı çizili söz fiilimsi **değildir**?',['__Gülmeyi__ özledim.','Cebinden __çakmak__ çıkardı.','__Dinlenmek__ istiyorum.'],1,['Neyi özledim? Gülme işini. Bu isim-fiil.','Ne istiyorum? Dinlenme işini. Bu isim-fiil.'],'Evet: yapılan bir iş değil, bir eşyanın adı.'),
 [a('Sor: **Bu söz burada bir eylemi mi, bir şeyin adını mı söylüyor?** “Gülmeyi özledim.” Gülmek bir eylem: isim-fiil. “Dolma pişti.” Dolma bir yemeğin adı: kalıcı isim.')],
 q('“Annem yaprakları sararak dolma yaptı.” cümlesinde fiilimsi hangisidir?',['dolma','yaptı','sararak'],2,['Burada bir yemeğin adı; yapılan işi anlatmıyor.','Çekimli fiil, cümlenin yüklemi.'],'Evet: nasıl yaptı? Sararak. Dolma ise yemeğin adı.')),
p('Tuzak 2: “-ma” iki ayrı iş yapar',[
 a('“Geç **kalma**!” Burada -ma işi **yasaklıyor**. Olumlusunu söyleyebilirsin: “Geç kal.” Bu olumsuzluk ekidir, “gel**me**di”deki gibi. Söz de çekimli fiil, yani yüklem.'),
 a('“Geç **kalmayı** sevmem.” Burada -ma yasaklamıyor, bir işin adını yapıyor: isim-fiil.',cum([[('Geç',None,None),('kalma!',BY,'yasak: yüklem')],[('Geç',None,None),('kalmayı',B3,'işin adı: isim-fiil'),('sevmem',BY,None)]])),
 a('Yerine değil, **anlamına** bak. “Merdivende **koşma**, düşersin.” Cümlenin ortasında ama yasaklıyor: yüklem. “**Koşma** yarışı” derken bir işin adı: isim-fiil.')],
 q('Hangisinde altı çizili söz isim-fiildir?',['Kapıyı açık __bırakma__.','Sakın __korkma__!','__Okuma__ hızım arttı.'],2,['Olumlusunu söyle: “Kapıyı açık bırak.” Oluyor, demek ki olumsuzluk.','Olumlusunu söyle: “Kork.” Oluyor, demek ki olumsuzluk.'],'Evet: kimseye bir şey yasaklamıyor, okuma işinin hızını söylüyor.'),
 [a('Sözü birine **emir** gibi söyle. “Koşma!” deyince karşındaki durur mu? Duruyorsa -ma olumsuzluk ekidir.'),
  a('“Koşma yarışına girdi.” deyince kimse durmaz; hangi eylemin yarışı olduğunu söylüyorsun. Bu isim-fiil.')],
 q('“Bana kızma, beklemeyi unuttum.” cümlesinde isim-fiil hangisidir?',['beklemeyi','kızma','unuttum'],0,['Yasaklıyor: “Kızma!” Olumlusu “Kız.” Ortada dursa da yüklem.','Çekimli fiil: geçmişte, ben unuttum.'],'Evet: neyi unuttum? Bekleme işini.')),
p('Hepsi bir cümlede',[
 a('Şimdi hepsini birlikte kullanalım. “Okuldan **çıkan** çocuklar **koşarak** top **oynamaya** gitti.” Önce çekimli fiili kenara koy: gitti.',cum([[('çıkan',B2,'hangi?'),('koşarak',B1,'nasıl?')],[('oynamaya',B3,'neye?'),('gitti',BY,'yüklem')]])),
 a('Kalanlara soru sor. **Hangi** çocuklar? Çıkan: sıfat-fiil. **Nasıl** gitti? Koşarak: zarf-fiil. **Neye** gitti? Oynamaya: isim-fiil.'),
 a('Sınavda iş sırası: çekimli fiilleri ayır, kalıcı isimleri ele, kalanlara soruyu sor.')],
 q('“Yağmur dinince balkona çıkıp toprağın kokusunu içine çekti.” cümlesinde kaç fiilimsi vardır?',['1','2','3'],1,['“Dinince”yi de “çıkıp”ı da say. İkisinin de içinde fiil var, ikisi de çekimli değil.','“Çekti” çekimli fiil, sayılmaz. “Koku” burada bir ad.'],'Evet: dinince ve çıkıp. İkisi de zarf-fiil.'),
 [a('Acele etme, tek tek yürü. “Kapıyı çalan postacı mektubu bırakıp gitti.” Gitti: çekimli, ayır. Çalan: fiil var → hangi postacı? Bırakıp: fiil var → nasıl gitti?',cum([[('çalan',B2,'sıfat-fiil'),('bırakıp',B1,'zarf-fiil'),('gitti',BY,'yüklem')]]))],
 q('“Gülümseyen kadın beklemeyi bıraktı.” cümlesindeki fiilimsiler sırasıyla hangi türdendir?',['sıfat-fiil, isim-fiil','isim-fiil, sıfat-fiil','sıfat-fiil, zarf-fiil'],0,['Soruları sor: hangi kadın? Neyi bıraktı?','“Beklemeyi” ne zaman ya da nasıl demiyor; neyi bıraktığını söylüyor.'],'Evet: hangi kadın? Gülümseyen. Neyi bıraktı? Beklemeyi.')),
]
if __name__=='__main__':
    for i,v in(('uslu',uslu),('fiilimsi',fiil)):
        json.dump({'konu':i,'parca':v},open(K+f'anlat-{i}.json','w'),ensure_ascii=False,indent=1);print(i,len(v))

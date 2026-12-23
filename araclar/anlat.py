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
uslu=[
p('Kâğıdı katla, sayıyı gör',[
 a('Eline bir kâğıt al ve ikiye katla. Her katlayışta kat sayısı **2 katına** çıkar.',katla(3)),
 a('3 kez katladın: 2 × 2 × 2 = 8 kat. Aynı sayıyı yan yana yazmak uzun sürer. Kısası: 2^{3} = 8'),
 a('Alttaki 2’ye **taban** denir: çarpılan sayı. Üstteki küçük 3’e **üs** denir: kaç tane 2’yi çarptığını söyler.')],
 q('3^{2} kaça eşittir?',['6','9','5'],1,['3 ile 2 çarpılınca 6 çıkar. Ama üs çarpan değil, sayaç: 3’ten iki tane yazıp çarp.','3 ile 2 toplanınca 5 çıkar. Üs ise 3’ten kaç tane çarpılacağını söyler.'],'Evet: iki tane 3, yani 3 × 3 = 9.'),
 [a('Bir de karelerle bak. 4 sıra ve her sırada 4 kare var. Toplam 4 × 4 = 16 kare. Bunu 4^{2} diye yazarız.',kare(4)),
  a('Üstteki 2, “4’ten iki tane yaz ve çarp” demek. “4 kere 2” demek değil.')],
 q('2^{4} kaça eşittir?',['8','6','16'],2,['2 × 4 = 8 olur ama burada dört tane 2 çarpılacak: 2 × 2 × 2 × 2.','2 + 4 = 6 olur ama burada dört tane 2 çarpılacak: 2 × 2 × 2 × 2.'],'Evet: 2 × 2 × 2 × 2 = 16.')),
p('Eksiyle çarpmak karşıya geçirir',[
 a('Sayı doğrusunda 1’de duruyorsun. (−2) ile çarpmak iki iş yapar: uzaklığını 2 katına çıkarır ve seni **0’ın öbür tarafına** geçirir. Bir tane (−2) çarptık: (−2)^{1} = −2',dogru(1)),
 a('Bir kez daha (−2) ile çarp: yine karşıya geçtin, 4’e geldin. İki tane (−2) çarptık: (−2)^{2} = 4',dogru(2)),
 a('Üçüncü kez çarp: yine karşıya, −8’e. (−2)^{3} = −8. Eksi taban çift üste **artı**, tek üste **eksi** çıkar.',dogru(3))],
 q('(−1)^{6} kaça eşittir?',['−1','1','−6'],1,['6 tane (−1) var. 6 çift sayı: 6 kez karşıya geçince artı tarafa dönersin.','Üs ile taban çarpılınca −6 çıkar. Oysa altı tane (−1) çarpılacak; kaç kez karşıya geçtiğini say.'],'Evet: üs çift, sonuç artı.'),
 [a('Işık düğmesini düşün. Bir kez basarsan ışık değişir, iki kez basarsan eski hâline döner. Eksi de öyle: her eksi çarpanda işaret değişir.'),
  a('(−3)^{2} = (−3) × (−3): iki eksi, işaret iki kez değişti, sonuç artı 9. (−3)^{3} için bir eksi daha var, sonuç −27.')],
 q('(−2)^{3} kaça eşittir?',['8','−6','−8'],2,['Büyüklük doğru. Üç eksi var: işaret üç kez değişti, eksi kaldı.','(−2) ile 3 çarpılınca −6 çıkar. Oysa üç tane (−2) çarpılacak.'],'Evet: üç eksi çarpan var, sonuç eksi: −8.')),
p('Parantez kimi koruyor?',[
 a('Üs, yalnız **hemen solundakine** bakar. Solunda parantez varsa içindekilerin hepsini alır.'),
 a('(−3)^{2}: üssün solunda parantez var. Eksi de içeride, o da iki kez yazılır: (−3) × (−3) = 9'),
 a('−3^{2}: üssün solunda yalnız 3 var. Önce 3 × 3 = 9, sonra dışarıda bekleyen eksi: −9',tablo([['(−3)²','(−3) × (−3) = 9'],['−3²','−(3 × 3) = −9']]))],
 q('−5^{2} kaça eşittir?',['25','−25','−10'],1,['Parantez olsaydı doğruydu. Burada üs yalnız 5’i görüyor, eksi dışarıda bekliyor.','5 ile 2 çarpılmış. Önce 5 × 5, sonra eksi.'],'Evet: 5 × 5 = 25, eksi dışarıda bekledi: −25.'),
 [a('Üssü açıp yazarken kopyala-yapıştır yaptığını düşün. (−4)^{2} için parantezi olduğu gibi iki kez yapıştırırsın: (−4) × (−4) = 16'),
  a('−4^{2} için yalnız 4’ü kopyalarsın. Eksi bir tane ve en başta duruyor: −(4 × 4) = −16')],
 q('Hangisinin sonucu artı bir sayıdır?',['−2^{4}','(−2)^{3}','(−2)^{4}'],2,['Burada üs yalnız 2’yi görüyor. 16’nın önündeki eksi kalır.','Eksi parantezin içinde ama üs tek. Eksi taban, tek üs: sonuç eksi.'],'Evet: dört eksi çarpan var, sonuç +16.')),
p('2⁰ neden 1?',[
 a('8’den başlayalım ve her adımda **2’ye bölelim**: 8, 4, 2… Üs de her adımda 1 azalıyor: 3, 2, 1… Bu bir merdiven gibi.',merdiven(3)),
 a('Bir basamak daha in. 2’yi 2’ye böl: 1. Üs de 1’den 0’a iner. Demek ki 2^{0} = 1',merdiven(4)),
 a('5’le, 10’la, hangi sayıyla denersen dene aynı yere varırsın. Taban 0 değilse **sıfırıncı kuvvet 1’dir**.')],
 q('7^{0} kaça eşittir?',['0','7','1'],2,['Sıfır tane 7 “hiç yok” gibi geliyor. Ama 7^{2} = 49, 7^{1} = 7. Bir kez daha 7’ye böl: 1.','7, 7^{1} demek. Bir basamak daha inip 7’yi 7’ye böl.'],'Evet: 7 ÷ 7 = 1, merdivenin o basamağı hep 1.'),
 [a('10’la inelim: 10^{3} = 1000, 10^{2} = 100, 10^{1} = 10. Her inişte bir sıfır gidiyor.',tablo([['10³','1000'],['10²','100'],['10¹','10'],['10⁰','?']],w=(90,110))),
  a('10’dan da bir sıfır gidince geriye 1 kalır. 10^{0} = 1')],
 q('5^{0} + 3^{1} kaça eşittir?',['3','4','8'],1,['5^{0} sıfır değil, 1’dir: 1 + 3.','5 ile 3 toplanmış. Oysa 5^{0} = 1 ve 3^{1} = 3.'],'Evet: 1 + 3 = 4.')),
p('Merdivenden inmeye devam: eksi üs',[
 a('1’de durmak zorunda değiliz. 1’i de 2’ye böl: yarım, yani {{1|2}}. Üs 0’dan −1’e iner: 2^{−1} = {{1|2}}',merdiven(5)),
 a('Yarımı da 2’ye böl: çeyrek, yani {{1|4}}. Üs −2 oldu: 2^{−2} = {{1|4}} = {{1|2^{2}}}',merdiven(6)),
 a('Yolu şu: üssün eksisini at, **1’i çıkan sayıya böl**. 10^{−1} = {{1|10}} = 0,1 ve 10^{−2} = {{1|100}} = 0,01'),
 a('Eksi üs sonucu eksi yapmaz. Taban eksiyse yine önce üssün eksisini at: (−2)^{3} = −8, öyleyse (−2)^{−3} = −{{1|8}}. (−2)^{2} = 4, öyleyse (−2)^{−2} = {{1|4}}')],
 q('3^{−2} kaça eşittir?',['−9','{{1|9}}','−6'],1,['Üsteki eksi sonucu eksi yapmaz. Üssün eksisini at: 3^{2} = 9. Sonra 1’i 9’a böl.','3 ile −2 çarpılınca −6 çıkar. Oysa üssün eksisini atıp 1’i 3^{2}’ye böleceksin.'],'Evet: 3^{2} = 9, sonra 1’i 9’a böldün.'),
 [a('Elinde bir pasta olsun. 2^{−1}: pastayı 2’ye böl, bir dilimi al. 2^{−3}: üç kez yarıla, 8 eş dilim olur, birini al: {{1|8}}'),
  a('Dilim küçücük ama “eksi pasta” diye bir şey yok. Taban 1’den büyük bir sayıysa sonuç 0 ile 1 arasındadır.')],
 q('10^{−1} kaça eşittir?',['0,1','−10','−1'],0,['Eksi üs sonucu eksi yapmaz. 1’i 10’a böl.','10^{0} = 1’den 1 çıkarmak gibi düşünme; merdivende 10’a bölüyoruz: 1 ÷ 10.'],'Evet: 1 ÷ 10 = 0,1.')),
p('Çarparken say',[
 a('2^{3} × 2^{2} yazalım. Birinde üç tane 2 var, ötekinde iki tane. Hepsi çarpım olduğuna göre yan yana dizilir.',ciplar([['2']*3,['2']*2],[us('2','3'),us('2','2')])),
 a('Say: çarpılan toplam 5 tane 2 var. Demek ki 2^{3} × 2^{2} = 2^{5}. **Üsleri topladık**, çünkü 2’leri saydık. Taban hâlâ 2.'),
 a('İki uyarı. Tabanlar aynı değilse bu yol çalışmaz: 2^{3} × 3^{2} için üsler toplanmaz. Araya **+** gelirse de çalışmaz: 2^{3} + 2^{2} = 8 + 4 = 12, 2^{5} değil.')],
 q('5^{4} × 5^{2} hangisine eşittir?',['25^{6}','5^{6}','5^{8}'],1,['Üsler doğru toplanmış ama taban da çarpılmış. Yan yana duranlar hâlâ 5.','Üsler çarpılmış. Dört tane 5 ile iki tane 5’i yan yana diz ve say.'],'Evet: 4 + 2 = 6 tane 5 çarpılıyor.'),
 [a('Taşları yan yana dizelim. Hepsinde 3 yazıyor ve aralarında hep **çarpı** var: 4 taş, sonra 3 taş daha.',ciplar([['3']*4,['3']*3],[us('3','4'),us('3','3')])),
  a('Taşın üstündeki sayı değişmedi, yalnız çarpılan taş sayısı arttı: 3^{4} × 3^{3} = 3^{7}')],
 q('2^{4} + 2^{4} kaça eşittir?',['2^{8}','32','16'],1,['Üsler ancak çarpmada toplanır. Burada artı var: 16 + 16.','2^{4} = 16. Ondan iki tane var.'],'Evet: arada + var, o yüzden hesapladık: 16 + 16 = 32.')),
p('Bölerken sil',[
 a('2^{5} ÷ 2^{3} yazalım. Alttaki her 2, üstteki bir 2’yi götürür. Geriye 2 tane 2 kalır: 2^{2}. **Üsleri çıkardık**: 5 − 3 = 2',bolme()),
 a('Alttaki daha çoksa? 2^{3} ÷ 2^{5}: üstte hiç 2 kalmaz, altta iki tane kalır: {{1|2^{2}}}. Çıkarma da aynısını söyler: 3’ten 5 adım geri git (2, 1, 0, −1, −2): 2^{−2}'),
 a('Üs eksi olsa da kural değişmez. 5^{−2} × 5^{6} için topla: −2 + 6 = 4, sonuç 5^{4}')],
 q('3^{6} ÷ 3^{2} hangisine eşittir?',['3^{3}','3^{4}','1^{4}'],1,['Üsler bölünmüş. Alttaki iki tane 3, üstteki iki tane 3’ü götürür: 6 − 2.','Tabanlar da bölünmüş. Geriye kalanlar hâlâ 3.'],'Evet: 6 tane 3’ten 2’si gitti, 4 tane kaldı.'),
 [a('Kesir gibi yaz: üstte 3 × 3 × 3 × 3, altta 3 × 3. Alttaki her 3 için üstten bir 3 sil. Üstte 3 × 3 kalır.'),
  a('Yani 3^{4} ÷ 3^{2} = 3^{2}. Kaç tane kaldığını bulmak için çıkarırsın: 4 − 2')],
 q('5^{3} ÷ 5^{4} hangisine eşittir?',['5^{−1}','5^{1}','5^{7}'],0,['Sıra önemli: üstteki üsten alttakini çıkar. 3 − 4 = −1','Üsler toplanmış, o çarpmanın kuralı. Bölmede çıkar: 3 − 4'],'Evet: 3 − 4 = −1, yani beşte bir.')),
p('Paket içinde paket',[
 a('(2^{3})^{2} ne demek? Parantezin içi bir paket: üç tane 2. Dışarıdaki üs “bu paketten 2 tane çarp” diyor.',ciplar([['2']*3,['2']*3],['1. paket','2. paket'])),
 a('2 pakette 3’er tane 2 var: 2 × 3 = 6 tane. (2^{3})^{2} = 2^{6}. Üsleri **çarptık**. Üs eksi olsa da aynı: (2^{−3})^{2} = 2^{−6}'),
 a('Bu fikir farklı görünen tabanları **eşitler**. 8 aslında bir paket: 8 = 2^{3}. Öyleyse 8^{4} = (2^{3})^{4} = 2^{12}. Sınavda en çok bu işe yarar.'),
 a('Karıştırma: 2^{3} × 2^{2} iki ayrı gruptu, üsleri topladık. (2^{3})^{2} aynı paketin tekrarı, üsleri çarptık.')],
 q('(5^{2})^{4} hangisine eşittir?',['5^{6}','5^{8}','5^{16}'],1,['Üsler toplanmış. Burada 4 paket var, her birinde iki tane 5.','Dört tane 2 çarpılıp 16 bulunmuş. 4 paket, her pakette 2 tane: 4 × 2'],'Evet: 4 paket × 2 tane = 8 tane 5.'),
 [a('Paketleri açıp yazalım: (3^{4})^{2} = 3^{4} × 3^{4}. Bunu biliyorsun, üsleri topla: 4 + 4 = 8, sonuç 3^{8}'),
  a('Toplamak yerine kısadan git: 2 tane 4, yani 2 × 4 = 8. Çarpma buradan geliyor.')],
 q('9^{2} hangisine eşittir? (9 = 3^{2})',['3^{4}','3^{2}','6^{2}'],0,['3^{2} yalnız bir tane 9 eder. Burada 9’dan iki tane var.','9, 3 × 2 değil; 9 = 3 × 3, yani 3^{2}.'],'Evet: 9^{2} = (3^{2})^{2} = 3^{4}.')),
p('Üsler aynıysa tabanlar birleşir',[
 a('2^{3} × 5^{3} için üç tane 2 ve üç tane 5 var. Onları **eşleştir**: her çift 2 × 5 = 10 eder.',ciplar([['2','5']]*3,['10','10','10'])),
 a('Üç tane 10 oldu: 2^{3} × 5^{3} = 10^{3}. Üs aynıysa **tabanları çarp, üsse dokunma**.'),
 a('Bölmede de öyle: 6^{5} ÷ 3^{5} = 2^{5}, çünkü 6 ÷ 3 = 2. Kısaca: taban aynıysa üslerle, üs aynıysa tabanlarla uğraş.')],
 q('4^{3} × 5^{3} hangisine eşittir?',['20^{6}','20^{3}','9^{3}'],1,['Tabanlar doğru çarpılmış ama üsler de toplanmış. Kaç çift 4 × 5 var? Üç.','Tabanlar toplanmış. Her çift 4 × 5 = 20 eder.'],'Evet: üç tane 4 × 5 çifti var, yani 20^{3}.'),
 [a('Üç arkadaş, her birinin elinde bir 2 bir de 3 olsun. Her biri kendi elindekileri çarpsın: 6, 6, 6.',ciplar([['2','3']]*3,['6','6','6'])),
  a('Sonra üçü çarpılır: 6 × 6 × 6 = 6^{3}. Demek ki 2^{3} × 3^{3} = 6^{3}')],
 q('12^{4} ÷ 4^{4} hangisine eşittir?',['3^{0}','3^{4}','8^{4}'],1,['Üsler de çıkarılmış. Üs aynıyken yalnız tabanları böl, üs kalsın.','Tabanlar çıkarılmış. Bölme var: 12 ÷ 4'],'Evet: 12 ÷ 4 = 3, üs 4 kaldı.')),
p('10’un kuvvetleri virgülü yürütür',[
 a('3,2’yi 10 ile çarp: 32. Bir daha: 320. Her 10, sayıyı 10 kat büyütür ve virgül **bir adım sağa** gider.',kay(['3,2','32','320','3200'],['','× 10','× 10 × 10','× 10 × 10 × 10'])),
 a('3,2 × 10^{3} demek “virgülü 3 adım sağa götür” demek: 3200. Rakam bitince boş yerlere 0 yazılır.'),
 a('Eksi üs bölmekti, yani ters yöne gider: 3,2 × 10^{−2} için virgül 2 adım **sola** gider: 0,032',kay(['3,2','0,32','0,032'],['','÷ 10','÷ 10 ÷ 10'])),
 a('Virgülü görünmeyen sayıda virgül **en sondadır**: 6 = 6,0. Sola yürütürken oradan başla.')],
 q('4,5 × 10^{2} kaça eşittir?',['0,045','4500','450'],2,['Virgül sola gitmiş. Üs artı: sayı büyümeli, virgül sağa.','Virgülün ilk adımı 4,5’i 45 yapar; ikinci adım bir tane 0 ekler.'],'Evet: 45, sonra 450.'),
 [a('Parayla düşün. 7 lirayı 10^{2} ile çarparsan 100 katı olur: 700 lira. 10^{−2} ile çarparsan yüzde biri kalır: 7 kuruş, yani 0,07 lira.'),
  a('Yönü şaşırırsan sor: sayı büyümeli mi, küçülmeli mi? Üs artıysa büyür, eksiyse küçülür.')],
 q('6 × 10^{−3} kaça eşittir?',['0,006','6000','−6000'],0,['Sayı büyümüş. Üs eksi, küçülmesi gerekirdi.','Üsteki eksi, sayıyı eksi yapmaz; küçültür.'],'Evet: 6,0 → 0,6 → 0,06 → 0,006.')),
p('Sayıyı basamaklarına ayır: çözümleme',[
 a('Her basamağın bir 10 kuvveti vardır. Birler 10^{0}, onlar 10^{1}, yüzler 10^{2}. Virgülün sağı eksiye geçer: onda birler 10^{−1}, yüzde birler 10^{−2}',tablo([['4','0','7','5'],['10¹','10⁰','10⁻¹','10⁻²']],['onlar','birler','onda bir','yüzde bir'],w=(70,70,75,80))),
 a('40,75 = 4 × 10^{1} + 7 × 10^{−1} + 5 × 10^{−2}. Rakamı basamağının kuvvetiyle çarpıp topladık. Birler basamağı 0 olduğu için yazılmadı.'),
 a('Tersini sorarlarsa rakamları yerine koy, **yazılmayan basamağa 0** yaz: 3 × 10^{2} + 6 × 10^{−1} = 300,6')],
 q('5 × 10^{1} + 2 × 10^{−2} hangi sayıdır?',['50,2','50,02','52'],1,['2’nin kuvveti 10^{−2}, yani yüzde birler. Onda birlere 0 yaz.','10^{−2} virgülün sağındadır; 2 birler basamağına gelmez.'],'Evet: onlar 5, birler 0, onda birler 0, yüzde birler 2.'),
 [a('Parayla düşün: 50 lira 2 kuruş. 5 tane onluk var, 2 tane de liranın yüzde biri. Aradaki boş yerler 0: 50,02'),
  a('Şaşırınca basamak tablosu çiz: … 10^{1}, 10^{0}, virgül, 10^{−1}, 10^{−2}. Rakamı kendi kutusuna koy, boş kutulara 0.')],
 q('3,08 sayısında 8 hangi kuvvetle çarpılır?',['10^{−1}','10^{2}','10^{−2}'],2,['Virgülden sonraki ilk basamakta 0 var. 8 ikinci basamakta.','Virgülün sağındaki basamakların üssü eksidir.'],'Evet: 8 yüzde birler basamağında.')),
p('Uzun sayılara kısa ad: bilimsel gösterim',[
 a('Güneş bize yaklaşık 150.000.000 km uzakta. Kısası: 1,5 × 10^{8}. Kural: öndeki sayı **1 ya da daha büyük, 10’dan küçük** olacak. Yani virgülün solunda, 0 olmayan tek rakam kalacak.',tablo([['15 × 10⁷','15 büyük: olmaz'],['0,15 × 10⁹','0,15 küçük: olmaz'],['1,5 × 10⁸','uygun']],w=(120,170))),
 a('**Büyük sayı:** 52.000’de virgül en sonda. 5’in arkasına gelene kadar **4 adım** sola gitti: 5,2. Öndeki sayı küçüldü, 10^{4} ile dengele: 5,2 × 10^{4}'),
 a('**Küçük sayı:** 0,0052’de virgül 5’in arkasına **3 adım** sağa gitti: 5,2. Bu kez öndeki sayı büyüdü, 10^{−3} ile dengele: 5,2 × 10^{−3}'),
 a('**Düzeltme:** 37 × 10^{4} uygun değil. 37’yi 3,7 yap: 10 kat küçüldü. Üssü 1 artırıp dengele: 3,7 × 10^{5}')],
 q('Hangisi bilimsel gösterimdir?',['37 × 10^{4}','0,37 × 10^{6}','3,7 × 10^{5}'],2,['Üçünün değeri aynı ama 37, 10’dan büyük. Virgülün solunda tek rakam olmalı.','Üçünün değeri aynı ama 0,37, 1’den küçük. Virgülün solundaki rakam 0 olmamalı.'],'Evet: virgülün solunda tek rakam var ve 0 değil.'),
 [a('Tahterevalli gibi düşün. Öndeki sayı 10 kat inerse üs 1 çıkar; öndeki 10 kat çıkarsa üs 1 iner. Değer hep aynı kalır.',tablo([['3700','10²'],['370','10³'],['37','10⁴'],['3,7','10⁵']],['öndeki','kuvvet'],w=(110,110))),
  a('Sonunda kontrol et: asıl sayı 1’den küçükse üs eksi, 10 ya da daha büyükse üs artı çıkar.')],
 q('0,008’in bilimsel gösterimi hangisidir?',['8 × 10^{3}','8 × 10^{−3}','0,8 × 10^{−2}'],1,['Bu 8000 eder. 0,008 çok küçük; üs eksi olmalı.','Değer doğru ama öndeki 0,8, 1’den küçük. Virgülü bir adım daha götür.'],'Evet: öndeki sayı 1000 kat büyüdü, 10^{−3} onu dengeledi.')),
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

from ortak import *
B1_,B2_,B3_,B4_='İşaretler ve sayı doğrusu','Eşitsizliği çözmek','Sözden eşitsizliğe','Sınavdaki gibi'
_s=[0]
def Q(kok,d,y1,n1,y2,n2,evet,sekil=None):
    # doğru şıkkın yeri sırayla değişir
    k=[1,0,2,0,2,1,2,1,0][_s[0]%9];_s[0]+=1
    s=[y1,y2];s.insert(k,d);return q(kok,s,k,[n1,n2],evet,sekil)
def e(v):return str(v).replace('-','−').replace('.',',')
def cizgi(x,y,lo,hi,s,ns=None,dolu=True,yon=0,bit=None,bdolu=True,adim=1,yazi=True,vur=()):
    # sayı doğrusu: ns sınır, yon 1 sağa -1 sola, bit ikinci sınır
    X=lambda v:x+(v-lo)*s;o=[];bos=[X(v) for v,d in((ns,dolu),(bit,bdolu)) if v is not None and not d]
    p=x-12
    for c in sorted(bos):o.append(L(p,y,c-6,y));p=c+6
    o.append(L(p,y,X(hi)+12,y))
    for v in range(lo,hi+1):
        if X(v) not in bos:o.append(L(X(v),y-5,X(v),y+5))
        if yazi and (v-lo)%adim==0:o.append(T(X(v),y+24,e(v),13))
    if ns is not None:
        a0=X(ns)+(6*yon if not dolu else 0);z=X(hi)+10 if yon>0 else x-10
        if bit is not None:z=X(bit)-(0 if bdolu else 6)
        o.append(L(a0,y,z,y,'c-vurgu'))
        if bit is None:o.append(f"<path class='c-vurgu' d='M{z-7*yon:g} {y-7} L{z:g} {y} L{z-7*yon:g} {y+7}'/>")
        for v,d in((ns,dolu),(bit,bdolu)):
            if v is not None:o.append(f"<circle class='{'c-yazi' if d else 'c-cizgi'}' cx='{X(v):g}' cy='{y}' r='6'/>")
    for v in vur:o.append(f"<circle class='c-dolu2' cx='{X(v):g}' cy='{y}' r='6'/>")
    return ''.join(o)
def sd(lo,hi,ns=None,dolu=True,yon=0,**k):
    s=272/(hi-lo);return S(50,cizgi(24,16,lo,hi,s,ns,dolu,yon,**k))
def atla(lo,hi,u,v):
    s=272/(hi-lo);X=lambda t:24+(t-lo)*s;o=[cizgi(24,48,lo,hi,s,vur=(u,v))];d=1 if v>u else -1
    for t in range(u,v,d):o.append(f"<path class='c-vurgu' d='M{X(t):g} 40 Q{(X(t)+X(t+d))/2:g} 18 {X(t+d):g} 40'/>")
    return S(80,T((X(u)+X(v))/2,14,f"{abs(v-u)} adım {'sağa' if d>0 else 'sola'}",13),*o)
def terazi(sol,sag,eg=1,w=(70,70)):
    # eg 1: sol ağır
    y1,y2=(78,54) if eg>0 else ((54,78) if eg<0 else (66,66));o=[L(80,y1,240,y2),L(160,66,160,112),L(125,112,195,112)]
    for x,y,t,ww,c in((80,y1,sol,w[0],B1),(240,y2,sag,w[1],B2)):o+=[L(x-46,y,x+46,y,'c-vurgu'),R(x-ww/2,y-36,ww,32,c),T(x,y-15,t,16)]
    return S(120,*o)
def isaret():
    return S(100,f"<path class='c-vurgu' d='M130 20 L190 50 L130 80'/>",T(92,60,'8',34),T(222,60,'5',34),T(92,92,'geniş ağız',13),T(226,92,'sivri uç',13))
def cevizler():
    o=[]
    for y,ad,n in((20,'Ece',8),(56,'Can',5)):
        o.append(T(44,y+5,ad,15))
        for i in range(n):o.append(f"<circle class='c-dolu2' cx='{92+i*26}' cy='{y}' r='9'/>")
    return S(76,*o)
def ayna():
    X=lambda v:160+v*24;o=[cizgi(16,70,-6,6,24,vur=(-5,-2,2,5)),L(160,14,160,60,'c-vurgu')]
    for v,h in((2,44),(5,20)):o.append(f"<path class='c-ince' d='M{X(v)} 62 Q160 {h-24} {X(-v)} 62'/>")
    return S(100,*o,T(232,20,'2 solda, 5 sağda',12),T(84,20,'−5 solda, −2 sağda',12))
def serit(par,ust=None,w=290,h=34):
    # par: (pay, yazı, sınıf)
    t=sum(x[0] for x in par);x=160-w/2;o=[];y=26 if ust else 8
    if ust:o+=[T(160,16,ust,14)]
    for n,yz,c in par:o.append(R(x,y,n/t*w,h,c,3));o.append(T(x+n/t*w/2,y+22,yz,13));x+=n/t*w
    return S(y+h+8,*o)
def kutu(n,yz,alt):
    o=[];w=54;x=160-(n*(w+8)-8)/2
    for i in range(n):o+=[R(x+i*(w+8),8,w,40),T(x+i*(w+8)+w/2,33,yz,16)]
    return S(76,*o,T(160,68,alt,14))
def okl(*k):
    # ok ile bağlı kutular
    n=len(k);w=(304-(n-1)*22)/n;o=[]
    for i,t in enumerate(k):
        x=8+i*(w+22);o+=[R(x,8,w,36,B1 if i%2==0 else B2),T(x+w/2,31,t,14)]
        if i<n-1:o.append(f"<path class='c-cizgi' d='M{x+w+4:g} 26 H{x+w+17:g} M{x+w+12:g} 21 L{x+w+17:g} 26 L{x+w+12:g} 31'/>")
    return S(52,*o)
def paket():
    o=[]
    for i in range(2):
        x=18+i*148;o+=[R(x,8,136,50,BY),R(x+8,17,62,32,B1),T(x+39,38,'x',16),R(x+80,17,48,32,B2),T(x+104,38,'3',16)]
    return S(84,*o,T(160,78,'2 defter ve 2 kalem: 2x + 6',14))
def ortak_():
    s=272/12
    return S(178,T(160,14,'x > 7',14),cizgi(24,30,3,15,s,7,False,1),T(160,74,'x ≤ 12',14),cizgi(24,90,3,15,s,12,True,-1),T(160,134,'ikisi birden',14),cizgi(24,150,3,15,s,7,False,1,bit=12))
def liste(*k):
    o=[]
    for i,t in enumerate(k):o+=[R(10,6+i*36,30,28,B2),T(25,26+i*36,str(i+1),15),T(52,26+i*36,t,14,a='start')]
    return S(8+36*len(k),*o)
def bahce():
    # eni 8 birim, boyu 13 birim oranı
    x,y,w,h=62,24,195,120
    return S(178,R(x,y,w,h,B3,0),L(x+80,y+h,x+110,y+h,'c-vurgu'),T(x+95,y+h-9,'kapı 2 m',12),T(160,16,'x + 5',15),T(160,164,'x + 5',15),T(46,y+h/2+5,'x',15),T(274,y+h/2+5,'x',15))
def raf():
    x=12;s=296/200;o=[R(x,30,35*s,44,B2,2),T(x+35*s/2,57,'saat',13)]
    for i in range(7):o+=[R(x+(35+22*i)*s,42,22*s,32,B1,2),T(x+(46+22*i)*s,63,'22',13)]
    return S(112,*o,L(x,75,x+296,75,'c-vurgu'),T(x+35*s/2,22,'35 cm',13),T(160,98,'raf: 2 metre = 200 cm',14))
parca=[
P(B1_,'Hangisi büyük? İki işaret',[
 a('Ece’nin 8 cevizi, Can’ın 5 cevizi var. Ece’ninki daha çok.',cevizler()),
 a('Bunu kısa yazmak için bir işaret var: 8 > 5. “8, 5’ten büyüktür” diye okunur.'),
 a('İşaretin iki yanı farklı. Bir yanı **geniş ağız**, öbür yanı **sivri uç**. Geniş ağız hep büyük sayıya bakar.',isaret()),
 a('Sayıların yerini değiştirirsen işaret de döner: 5 < 8. “5, 8’den küçüktür” diye okunur. İkisi aynı bilgiyi söyler.'),
 b('Birlikte: 12 ile 19’un arasına hangi işaret gelir?','büyük olan 19, sağda duruyor','geniş ağız sağa baksın: <','12 < 19'),
 a('Arasında bu işaretlerden biri olan yazıya **eşitsizlik** denir. Konumuzun adı buradan geliyor.')],
 Q('7 ile 3 için hangisi doğrudur?','7 > 3','7 < 3','Burada geniş ağız 3’e bakıyor. Büyük olan 7’ye bakmalı.','7 = 3','Eşittir işareti iki sayı aynıysa konur. 7 ile 3 aynı değil.','Evet: geniş ağız büyük olana, 7’ye bakıyor.'),
 [a('Aç bir balık düşün. Ağzını hep yemi **çok** olan tarafa açar. Yem 9 ve 2 olsun: balık 9’a döner, 9 > 2.'),
  a('Yemlerin yerini değiştir: 2 solda, 9 sağda. Balık bu kez sağa döner: 2 < 9.')],
 Q('4 ile 9 için hangisi doğrudur?','4 < 9','9 < 4','Bu “9, 4’ten küçüktür” der. Geniş ağız 9’a bakmalı.','4 > 9','Bu “4, 9’dan büyüktür” der. Geniş ağız 9’a bakmalı.','Evet: 4 küçük, geniş ağız 9’a bakıyor.')),
P(B1_,'Eksi sayılarda hangisi büyük?',[
 a('Bu konuda eksi sayılar da çıkacak. Eksi sayı, **sıfırın altındaki** sayıdır. Hava −3 derece: sıfırın 3 altı.'),
 a('Sayıları bir çizgiye dizelim. Buna **sayı doğrusu** denir. Sıfırın sağı artı, solu eksi sayılardır.',sd(-6,6)),
 a('Kural tek: **sağda duran sayı büyüktür**. 4, 1’in sağında: 4 > 1.'),
 b('Eksilerde de çizgiye bak: −2 ile −5','−2 daha sağda','−2 büyük','−2 > −5'),
 a('Şaşırtıcı gelebilir, çünkü 5, 2’den büyük. Havayı düşün: −5 derece, −2 dereceden daha soğuktur. Yani daha **küçüktür**.'),
 a('Demek ki eksi sayılarda **sıfıra yakın** olan büyüktür. Artı sayılar ve sıfır ise bütün eksi sayılardan büyüktür.')],
 Q('Hangisi doğrudur?','−4 > −9','−9 > −4','9, 4’ten büyük ama başlarında eksi var. Çizgide hangisi daha sağda?','−4 > 1','−4 sıfırın solunda, 1 sağında. Sağdaki büyüktür.','Evet: −4 sıfıra daha yakın, daha sağda.'),
 [a('Asansörü düşün. Zemin kat 0. Bodrum katlar −1, −2, −3 diye aşağı iner. Daha **yukarıdaki** kat daha büyük sayıdır.',tablo([['1','üst kat'],['0','zemin'],['−1','bodrum'],['−2','daha aşağı']],w=(70,130))),
  a('−1, −2’nin üstünde. Öyleyse −1 > −2.')],
 Q('Hangi sayı en büyüktür?','−1','−8','−8 çizgide en solda. En solda olan en küçüktür.','−6','−6, sıfıra −1’den daha uzak. Eksilerde yakın olan büyüktür.','Evet: sıfıra en yakın olan −1.')),
P(B1_,'Eşit de olabilir: ≤ ve ≥',[
 a('Bir oyun odasının kapısında “En çok 6 kişi” yazıyor. 5 kişi girer. 7 kişi giremez. Tam 6 kişi? O da girer.'),
 a('Yani kişi sayısı 6’dan küçük **ya da 6’ya eşit** olabilir. İkisini birden söyleyen işaret: ≤'),
 a('Alttaki küçük çizgi, eşittir işaretinden kalmadır. “Eşit de olur” der.',tablo([['<','küçük'],['≤','küçük ya da eşit'],['>','büyük'],['≥','büyük ya da eşit']],['işaret','okunuşu'],w=(80,170))),
 b('6 ≤ 6 doğru mu? İki şeyi sor.','6, 6’dan küçük mü? Hayır','6, 6’ya eşit mi? Evet','biri yeter: doğru'),
 b('Peki 6 < 6 doğru mu?','6, 6’dan küçük mü? Hayır','altta çizgi yok, eşitlik sayılmaz','yanlış')],
 Q('Hangisi **yanlıştır**?','4 > 4','4 ≥ 4','Altında çizgi var, eşitlik de kabul. 4 ile 4 eşit, yani bu doğru.','3 ≤ 4','3, 4’ten küçük. Biri yettiği için bu doğru.','Evet: 4, 4’ten büyük değil; altta çizgi de yok.'),
 [a('Çizgiyi açık bir kapı say. Kapı varsa (≤, ≥) sınırdaki sayı içeri girer. Kapı yoksa (<, >) dışarıda kalır.'),
  b('9 sayısıyla dene.','9 ≥ 9: kapı var, doğru','9 > 9: kapı yok, yanlış')],
 Q('Hangisi doğrudur?','−2 ≥ −2','−2 > −2','Altta çizgi yok, eşitlik sayılmaz. −2 kendinden büyük değildir.','−2 ≥ 0','−2, sıfırın solunda. Ne büyük ne de eşit.','Evet: iki sayı eşit, alttaki çizgi buna izin veriyor.')),
P(B1_,'Harf, bilmediğimiz sayının yeridir',[
 a('Bir otobüse kaç kişi bineceğini bilmiyorsun. O sayıya geçici bir ad verirsin: **x**. x, “henüz bilmediğim sayı” demektir.'),
 a('Başka harf de olur: k, t, n. Harf değişince iş değişmez.'),
 a('x > 4 şunu söyler: “Sayım 4’ten büyük.” Tek bir sayı söylemez, **bir sürü sayıya** izin verir.'),
 b('Hangi sayılar uyar? x yerine sırayla yazıp deneyelim.','5 yaz: 5 > 4, doğru','9 yaz: 9 > 4, doğru','4 yaz: 4 > 4, yanlış','2 yaz: 2 > 4, yanlış'),
 a('Doğru çıkaran sayılar eşitsizliği **sağlar**. 5 sağlar, 2 sağlamaz.'),
 a('Virgüllü sayılar da olur. 4,1 de 4’ten büyüktür, o da sağlar.')],
 Q('Hangi sayı x ≤ 7 eşitsizliğini sağlar?','7','8','x yerine 8 yaz: 8 ≤ 7. 8, 7’den küçük ya da eşit mi?','10','x yerine 10 yaz: 10 ≤ 7. 10 sınırı aşıyor.','Evet: 7 ≤ 7 doğru, eşitlik kabul.'),
 [a('x’i boş bir kutu gibi düşün. İçine bir sayı koy, cümleyi oku, doğru mu yanlış mı karar ver.'),
  b('Kutu ≥ 3 için:','kutuya 2 koy: 2 ≥ 3, yanlış','kutuya 3 koy: 3 ≥ 3, doğru','kutuya 6 koy: 6 ≥ 3, doğru')],
 Q('Hangi sayı x > −3 eşitsizliğini sağlar?','−1','−3','−3 > −3 yanlış. Altta çizgi yok, eşitlik sayılmaz.','−6','−6, −3’ün solunda. Solda olan küçüktür.','Evet: −1, −3’ün sağında.')),
P(B1_,'En az, en çok, fazla, az',[
 a('Sorularda işaret değil, çoğu zaman **söz** verilir. Sözü işarete çevirmeyi öğrenelim.'),
 a('“Cebinde **en az** 50 lira olsun.” 50 olur. 60 olur. 40 olmaz. Demek ki 50 ve üstü: p ≥ 50'),
 a('“Çantan **en çok** 8 kilo olsun.” 8 olur. 5 olur. 9 olmaz. Demek ki 8 ve altı: k ≤ 8. “En fazla” da aynı şeydir.'),
 a('“8 kilodan **fazla**” denirse 8’in kendisi dışarıda kalır: k > 8. “8 kilodan **az**” denirse yine dışarıda: k < 8'),
 a('Dördü yan yana.',tablo([['en az 8','k ≥ 8'],['en çok 8','k ≤ 8'],['8’den fazla','k > 8'],['8’den az','k < 8']],w=(130,100))),
 a('En sık şaşılan yer: “en **az**” duyunca < yazmak. Sözcüğe değil, uyan sayılara bak. En az 50 dendiğinde 60 uyuyor.'),
 b('Birlikte: “13 yaşından küçükler giremez.” Girenin yaşı y olsun.','12 olur mu? Olmaz','13 olur mu? Olur','20 olur mu? Olur','13 ve üstü: y ≥ 13')],
 Q('“Bu kurs için en az 10 kişi gerekir.” Kişi sayısı k ise hangisi yazılır?','k ≥ 10','k ≤ 10','Bu 10 ve altı demek. 15 kişi gelse kurs açılır mı, düşün.','k > 10','Tam 10 kişi gelirse de kurs açılır. 10 içeride olmalı.','Evet: 10 olur, 10’dan fazlası da olur.'),
 [a('Üç sayı dene: sınırın kendisi, bir altı, bir üstü. Uyanları işaretle. “En çok 20 kişi” için:',tablo([['19','uyar'],['20','uyar'],['21','uymaz']],['sayı','uyar mı?'],w=(90,110))),
  a('Uyanlar 20 ve altı: ≤ 20. Sınırın kendisi uyuyorsa işaretin altına çizgi gelir.')],
 Q('“Salonda 30’dan az kişi var.” Kişi sayısı s ise hangisi yazılır?','s < 30','s ≤ 30','Tam 30 kişi olsaydı “30’dan az” denmezdi. 30 dışarıda.','s > 30','Bu 30’dan fazla demek. 29 kişi uymalı.','Evet: 29 uyar, 30 uymaz.')),
P(B1_,'Sayı doğrusunda göstermek',[
 a('x > 2 eşitsizliğini sağlayan sayılar bitmez: 3, 4, 100, 2,5… Hepsini yazamayız ama **çizebiliriz**.'),
 a('Önce sınırı bul: 2. Sınırın yerine bir yuvarlak koy. 2 sağlıyor mu? 2 > 2 yanlış. O zaman yuvarlağın **içi boş** kalır.'),
 a('2’den büyük sayılar sağda. Kalın çizgiyi sağa doğru sür. Ok, “böyle devam eder” demektir.',sd(-3,7,2,False,1)),
 a('x ≥ 2 olsaydı 2 de sağlardı. O zaman yuvarlağın **içini doldur**.',sd(-3,7,2,True,1)),
 b('Birlikte: x < −1','sınır: −1','altta çizgi yok: içi boş','küçük sayılar solda: ok sola'),
 a('Çizimi böyle olur.',sd(-6,4,-1,False,-1)),
 a('Kısası: ≤ ve ≥ için **dolu**, < ve > için **boş** yuvarlak. Büyükse sağa, küçükse sola.')],
 Q('Şekilde hangi eşitsizlik gösterilmiştir?','x ≤ 1','x < 1','Yön doğru. Yuvarlağın içine bak: dolu, yani 1 de dahil.','x ≥ 1','Yuvarlak doğru okundu. Ok ise sola, küçük sayılara gidiyor.','Evet: dolu yuvarlak ve ok sola.',sd(-4,6,1,True,-1)),
 [a('Yuvarlağı bir tabak gibi düşün. Tabak **doluysa** sayı orada duruyor, onu da alırsın. Tabak **boşsa** o sayı yok.'),
  a('Sonra oku izle. Ok hangi sayıların üstünden geçiyorsa onlar sağlar. Burada 4 sağlıyor, 0 sağlamıyor.',sd(-2,7,3,True,1))],
 Q('Şekilde hangi eşitsizlik gösterilmiştir?','x > −2','x ≥ −2','Yön doğru. Yuvarlağın içi boş, −2 dahil değil.','x < −2','Yuvarlak doğru okundu. Ok sağa, büyük sayılara gidiyor.','Evet: boş yuvarlak ve ok sağa.',sd(-5,4,-2,False,1))),
P(B1_,'Tam sayı, doğal sayı, pozitif sayı',[
 a('Sorular “kaç tane tam sayı”, “kaç doğal sayı” diye sorar. Bu adları ayıralım.'),
 a('**Tam sayı**: kesirsiz, virgülsüz sayı. Eksisi de olur, sıfır da olur: …, −2, −1, 0, 1, 2, …'),
 a('**Doğal sayı**: 0’dan başlar, birer birer artar: 0, 1, 2, 3, … Eksisi yoktur.'),
 a('**Pozitif** artı, **negatif** eksi demektir. Pozitif tam sayılar 1’den başlar: 1, 2, 3, … Sıfır ne pozitif ne negatiftir.'),
 b('Birlikte: x ≤ 3 eşitsizliğini sağlayan kaç doğal sayı var?','0’dan başla: 0, 1, 2, 3','3 de dahil, çünkü ≤ var','say: 4 tane'),
 a('Bir de şu: x > −4 eşitsizliğini sağlayan **en küçük tam sayı** kaç? −4 dahil değil. Sağındaki ilk tam sayı: −3',sd(-6,3,-4,False,1))],
 Q('x < 5 eşitsizliğini sağlayan kaç **doğal sayı** vardır?','5','4','0 unutulmuş. Doğal sayılar 0’dan başlar, onu da say.','6','5’in kendisi de sayılmış. Altta çizgi yok, 5 dahil değil.','Evet: 0, 1, 2, 3, 4. Beş tane.'),
 [a('Hepsini tek tek yaz, sonra parmağınla say. x ≤ 2 için doğal sayılar: 0, 1, 2. Üç tane.',sd(-3,6,2,True,-1)),
  a('Ok sola devam ediyor ama doğal sayı arıyorsan **0’da dur**. Solda eksiler var, onlar doğal sayı değil.')],
 Q('x ≥ −2 eşitsizliğini sağlayan en küçük **tam sayı** kaçtır?','−2','−1','Altta çizgi var. −2 ≥ −2 doğru, sınır da dahil.','0','Tam sayılar 0’dan başlamaz, eksileri de vardır.','Evet: −2 dahil ve en solda.')),
P(B1_,'Sınır virgüllü çıkarsa',[
 a('Bir kutu en çok 7,6 kilo taşıyor. İçine 1’er kiloluk paketler koyacaksın. 7 paket olur. 8 paket olmaz.'),
 a('Yani x ≤ 7,6 ve x bir tam sayı. Sınırı aşmayan son tam sayı 7’dir.',S(66,cizgi(40,36,5,10,48,7.6,True,-1),T(40+2.6*48,18,'7,6',14))),
 a('7,6 sayısı 8’e daha yakın ama burada **yuvarlama yapmayız**. 8 paket kutunun sınırını aşar.'),
 a('Tersi de olur. En az 7,2 kilo gerekiyorsa 7 paket yetmez, 8 gerekir. x ≥ 7,2 için ilk uygun tam sayı 8’dir.'),
 b('Eksi tarafta çizgiye bak: x ≥ −2,5','−2,5 sayısı −3 ile −2 arasında','sağındaki ilk tam sayı: −2','en küçük tam sayı −2'),
 a('Kısası: “en çok kaç” için sınırdan küçük olan ilk tam sayıya in. “En az kaç” için sınırdan büyük olan ilk tam sayıya çık.')],
 Q('x ≤ 9,8 ve x bir tam sayı. x en çok kaç olabilir?','9','10','Yuvarlanmış. 10, 9,8’den büyük, sınırı aşar.','8','8 uyar ama en büyüğü değil. 8 ile 9,8 arasında bir tam sayı daha var.','Evet: 9 uyar, 10 aşar.'),
 [a('Parayla düşün. 9 lira 80 kuruşun var, tanesi 1 lira olan şekerden alacaksın. 80 kuruşla bir şeker daha alınmaz.'),
  a('Bir de tersi: 4 lira 30 kuruş borcunu yalnız 1 liralıklarla ödeyeceksin. 4 tane yetmez, bir tane daha gerekir.')],
 Q('x ≥ 6,1 ve x bir tam sayı. x en az kaç olabilir?','7','6','6, 6,1’den küçük. Sınıra ulaşmıyor.','8','8 uyar ama daha küçüğü var. 6,1’den sonraki ilk tam sayıya bak.','Evet: 6 yetmez, ilk uygun olan 7.')),
P(B2_,'İki tarafa aynı sayıyı eklemek',[
 a('Eşitsizliği bir terazi gibi düşün. Bir kefe ağır, öbürü hafif: 8 > 5',terazi('8','5')),
 a('İki kefeye de 2 ekle: 10 ve 7. Ağır taraf yine ağır: 10 > 7',terazi('8 + 2','5 + 2')),
 a('İki kefeden de 3 al: 5 ve 2. Ağır taraf yine ağır: 5 > 2'),
 a('Demek ki iki tarafa **aynı sayıyı eklemek ya da çıkarmak** işaretin yönünü değiştirmez.'),
 b('x + 3 > 10 için x’i yalnız bırakalım.','yanındaki +3 gitsin: iki taraftan 3 çıkar','x + 3 − 3 > 10 − 3','x > 7'),
 b('x’in yanında eksi varsa ekleriz: x − 4 ≤ 6','iki tarafa 4 ekle','x − 4 + 4 ≤ 6 + 4','x ≤ 10'),
 a('x’i yalnız bırakmaya **eşitsizliği çözmek** denir. Bulduğun x > 7 gibi yazıya da **çözüm** denir.')],
 Q('x + 6 < 15 eşitsizliğinin çözümü hangisidir?','x < 9','x < 21','15’e 6 eklenmiş. x’in yanındaki +6 gitsin diye iki taraftan çıkar.','x > 9','Sayı doğru. Çıkarma yönü değiştirmez, işaret aynı kalır.','Evet: 15 − 6 = 9, yön aynı.'),
 [a('Bir torbada bilmediğin kadar bilye ve yanında 4 bilye var. Hepsi 9’dan fazla. 4’ünü kenara koy: torbada 5’ten fazla var.',terazi('x + 4','9')),
  b('Aynısını yazalım: x + 4 > 9','iki taraftan 4 çıkar','x > 5')],
 Q('x − 5 ≥ 2 eşitsizliğinin çözümü hangisidir?','x ≥ 7','x ≥ −3','2’den 5 çıkarılmış. −5’i yok etmek için iki tarafa 5 eklenir.','x ≤ 7','Sayı doğru. Ekleme yönü değiştirmez.','Evet: 2 + 5 = 7, yön aynı.')),
P(B2_,'Sonuç sıfırın altına düşerse',[
 a('Bazen çıkarınca eksi sayı çıkar. Sayı doğrusunda **toplarken sağa**, **çıkarırken sola** yürürüz. 3 − 5 = −2',atla(-4,5,3,-2)),
 b('x + 7 ≥ 4','iki taraftan 7 çıkar: x ≥ 4 − 7','4’ten 7 adım sola: −3','x ≥ −3'),
 a('Sonuç eksi çıktı diye işaret **dönmez**. Yalnız çıkarma yaptık.'),
 b('x − 2 < −6','iki tarafa 2 ekle: x < −6 + 2','−6’dan 2 adım sağa: −4','x < −4'),
 a('Bunun kısa yolu var: sayı öbür tarafa **geçerken işareti değişir**. Soldaki +7 sağda −7, soldaki −2 sağda +2 olur.'),
 b('Kısa yolla: x + 2 > −6','+2 sağa −2 olarak geçer: x > −6 − 2','−6’dan 2 adım sola: −8','x > −8'),
 a('Buna “karşıya geçirmek” deriz. Aslında yapılan iş aynı: iki taraftan aynı sayıyı çıkarmak ya da iki tarafa eklemek.')],
 Q('x + 9 > 4 eşitsizliğinin çözümü hangisidir?','x > −5','x < −5','Sayı doğru. Sonucun eksi olması yönü değiştirmez.','x > 13','+9 karşıya işareti değişmeden geçmiş. Karşıda −9 olur.','Evet: 4 − 9 = −5, yön aynı.'),
 [a('Asansörle düşün. 1. kattasın, 4 kat iniyorsun: 1 − 4 = −3. Bodrumun üçüncü katı.',atla(-5,4,1,-3)),
  b('x + 4 ≥ 1 için de aynı yürüyüş var.','x ≥ 1 − 4','x ≥ −3')],
 Q('x − 3 ≤ −8 eşitsizliğinin çözümü hangisidir?','x ≤ −5','x ≤ −11','−3 karşıya +3 olarak geçer. −8’den 3 adım sağa yürü.','x ≥ −5','Sayı doğru. Ekleme yaptık, yön aynı kalır.','Evet: −8 + 3 = −5, yön aynı.')),
P(B2_,'x’in önündeki sayı ne demek?',[
 a('3 eş kutu var, her biri x kilo. Üçü birlikte 3 × x kilo eder. Kısaca **3x** yazılır, çarpı işareti yazılmaz.',kutu(3,'x','üçü birlikte: 3x')),
 a('x’in önündeki sayıya **katsayı** denir. “Kaç tane x var?” sorusunun cevabıdır. Yalnız x yazıyorsa 1 tane var.'),
 a('Üç kutu birlikte 12 kilodan ağırsa 3x > 12. Bir kutuyu bulmak için 12’yi 3’e böleriz.'),
 b('Yazalım: 3x > 12','iki tarafı 3’e böl','3x ÷ 3 > 12 ÷ 3','x > 4'),
 a('**Artı** bir sayıya bölmek yönü değiştirmez. Ağır tarafın üçte biri, hafif tarafın üçte birinden yine ağırdır.'),
 b('Sağda eksi olabilir: 5x ≤ −20','iki tarafı 5’e böl','−20 ÷ 5: işaretler farklı, sonuç eksi: −4','böldüğümüz 5 artı, yön aynı','x ≤ −4')],
 Q('4x < 28 eşitsizliğinin çözümü hangisidir?','x < 7','x < 24','28’den 4 çıkarılmış. 4x, 4 tane x demek; 4’e bölünür.','x > 7','Sayı doğru. 4 artı bir sayı, yön değişmez.','Evet: 28 ÷ 4 = 7.'),
 [a('2 eş kutu, 14 kilodan hafif olsun. Bir kutu, 14’ün yarısından hafiftir: 7’den.',terazi('2x','14',-1)),
  b('2x < 14','iki tarafı 2’ye böl','x < 7')],
 Q('2x ≥ −10 eşitsizliğinin çözümü hangisidir?','x ≥ −5','x ≤ −5','−10 eksi ama böldüğümüz sayı 2, yani artı. Yön aynı kalır.','x ≥ −12','−10’dan 2 çıkarılmış. 2x, 2 tane x demek; 2’ye bölünür.','Evet: −10 ÷ 2 = −5, yön aynı.')),
P(B2_,'x bölünmüşse çarparız',[
 a('x kilo pirinci 4 torbaya eşit bölüyorsun. Bir torbaya {{x|4}} kilo düşer. Kesir çizgisi **bölme** demektir: x ÷ 4',kutu(4,'x ÷ 4','dört torba birlikte: x')),
 a('Her torbada 2 kilodan fazla pirinç varsa {{x|4}} > 2. Hepsini bulmak için 4 torbayı bir araya getiririz.'),
 b('Yazalım: {{x|4}} > 2','bölmenin tersi çarpmak: iki tarafı 4 ile çarp','x > 2 × 4','x > 8'),
 a('**Artı** bir sayıyla çarpmak da yönü değiştirmez.'),
 b('Eksi sayıyla: {{x|3}} ≤ −5','iki tarafı 3 ile çarp','−5 × 3 = −15','x ≤ −15')],
 Q('{{x|5}} < 3 eşitsizliğinin çözümü hangisidir?','x < 15','x < 8','3 ile 5 toplanmış. Bölmenin tersi çarpmadır.','x < {{3|5}}','3, bir kez daha 5’e bölünmüş. x zaten bölünmüş, kurtarmak için çarp.','Evet: 3 × 5 = 15, yön aynı.'),
 [a('Yarım ekmek 10 liradan pahalıysa bütün ekmek 20 liradan pahalıdır. {{x|2}} > 10 ise x > 20'),
  a('Yarımı bütüne çevirirken 2 ile çarptın. Üçte bir olsaydı 3 ile çarpardın.')],
 Q('{{x|2}} ≥ −4 eşitsizliğinin çözümü hangisidir?','x ≥ −8','x ≥ −2','−4, 2’ye bölünmüş. Bölmenin tersi çarpma: −4 × 2.','x ≤ −8','Sayı doğru. 2 artı bir sayı, yön aynı kalır.','Evet: −4 × 2 = −8, yön aynı.')),
P(B2_,'İki adımlı eşitsizlik',[
 a('Önce çorabı, sonra ayakkabıyı giyersin. Çıkarırken tersini yaparsın: önce ayakkabı. Eşitsizlikte de **son yapılanı önce** geri alırız.'),
 a('2x + 3 için x önce 2 ile çarpılmış, sonra 3 eklenmiş.',okl('x','2x','2x + 3')),
 b('2x + 3 < 13. Önce +3’ü, sonra 2’yi götürelim.','+3 karşıya −3 olarak geçer','2x < 13 − 3','2x < 10','2’ye böl: x < 5'),
 b('Bir tane daha: 4x − 7 ≥ 9','−7 karşıya +7 olarak geçer','4x ≥ 16','4’e böl: x ≥ 4'),
 b('Kesirli olursa: {{x|2}} + 6 ≥ 1','+6 karşıya geçer: {{x|2}} ≥ 1 − 6','{{x|2}} ≥ −5','2 ile çarp: x ≥ −10'),
 b('Soru tam sayı isterse bir adım daha at. 3x − 2 < 16 için en büyük tam sayı?','3x < 18','x < 6','6 dahil değil: en büyük tam sayı 5')],
 Q('5x − 4 ≤ 21 eşitsizliğinin çözümü hangisidir?','x ≤ 5','x ≤ {{17|5}}','−4 karşıya işareti değişmeden geçmiş. Karşıda +4 olur: 21 + 4.','x ≥ 5','Sayı doğru. 5 artı, yön aynı kalır.','Evet: 5x ≤ 25, sonra x ≤ 5.'),
 [a('Hediye paketini aç: önce kurdele, sonra kâğıt, en içte x. +3 kurdeledir, 2 ile çarpma kâğıttır.',okl('2x + 3','2x','x')),
  b('3x + 1 > 7 için:','kurdele: 3x > 6','kâğıt: x > 2')],
 Q('2x + 5 > 17 eşitsizliğini sağlayan en küçük tam sayı kaçtır?','7','6','x > 6 buldun. 6 dahil mi, işaretin altına bak.','13','12, 2x’in sınırı. Bir adım daha var: 2’ye böl.','Evet: x > 6, ilk tam sayı 7.')),
P(B2_,'Eksi bir sayıyla çarpınca ne olur?',[
 a('Önce işaretleri hatırla. Çarparken ve bölerken işaretler aynıysa sonuç artı, farklıysa eksidir.',tablo([['aynı: (−) ve (−)','artı'],['farklı: (+) ve (−)','eksi']],w=(170,80))),
 a('2 < 5 doğru bir cümle. İki tarafı −1 ile çarpalım: −2 ve −5 oldu. Şimdi hangisi büyük?'),
 a('Sıfır bir ayna gibi. Sayılar öbür yana geçti ve sıraları **ters döndü**.',ayna()),
 a('−2, −5’in sağında duruyor. Yani −2 > −5. İşaret < iken > oldu.'),
 b('Bir de −2 ile deneyelim: 3 > 1','3 × (−2) = −6','1 × (−2) = −2','−6 < −2, işaret yine döndü'),
 a('Kural çıktı: iki tarafı **eksi** bir sayıyla çarpar ya da bölersen **işaret ters döner**.'),
 a('Bu yalnız çarpma ve bölmede olur. Ekleyip çıkarırken işaret dönmez.')],
 Q('4 < 7 eşitsizliğinin iki tarafı −1 ile çarpılırsa ne olur?','−4 > −7','−4 < −7','İşaret dönmemiş. Sayı doğrusunda −4 mü daha sağda, −7 mi?','4 > 7','Sayıların işareti değişmemiş. Önce 4 × (−1) ve 7 × (−1) yap.','Evet: −4 daha sağda, işaret döndü.'),
 [a('Para gibi düşün. 3 liran olması, 1 liran olmasından iyidir. Ama 3 lira borç, 1 lira borçtan **kötüdür**.'),
  a('Parayı borca çevirmek −1 ile çarpmaktır. Sıra ters döner: 3 > 1 iken −3 < −1.')],
 Q('−6 < 8 eşitsizliğinin iki tarafı −2’ye bölünürse ne olur?','3 > −4','3 < −4','Bölmeler doğru. Eksi sayıya bölündü, işaret dönmeli.','−3 > 4','−6 ÷ (−2): işaretler aynı, sonuç artı. 8 ÷ (−2): farklı, eksi.','Evet: 3, −4’ten büyük.')),
P(B2_,'x’in önünde eksi varsa',[
 b('Kuralı kullanalım: −2x < 6','iki tarafı −2’ye böl','6 ÷ (−2) = −3','eksiye böldük: < döner, > olur','x > −3'),
 a('Doğru mu, **bir sayı deneyelim**. x > −3 ise 0 uymalı. Yerine yaz: −2 × 0 = 0 ve 0 < 6 doğru. Yön tamam.',sd(-6,4,-3,False,1)),
 a('Sınır sayıyı deneme, yönü göstermez. Çözümün **içinden** bir sayı seç. 0 içerideyse en rahatı odur.'),
 b('Birlikte: −5x ≥ −15','−15 ÷ (−5) = 3','eksiye böldük: ≥ döner, ≤ olur','x ≤ 3','0 dene: 0 ≥ −15 doğru'),
 b('Yalnız eksi varsa önünde gizli bir 1 vardır: −x > 4','−x, −1 × x demek','iki tarafı −1 ile çarp, işaret döner','x < −4'),
 b('Kesirde de aynı: −{{x|4}} ≥ 3','iki tarafı −4 ile çarp','3 × (−4) = −12, işaret döner','x ≤ −12')],
 Q('−4x > 20 eşitsizliğinin çözümü hangisidir?','x < −5','x > −5','Sayı doğru. −4 eksi, işaret dönmeli. 0 dene: 0 > 20 doğru mu?','x < 5','İşaret döndü. 20 ÷ (−4) için işaretler farklı, sonuç eksi.','Evet: −5 ve işaret ters döndü.'),
 [a('Emin olamadıysan iki yönü de dene. −3x < 9 için sınır −3. Bir sağından, bir solundan sayı al.'),
  b('0 ve −4 ile deneyelim.','0: 0 < 9 doğru','−4: 12 < 9 yanlış','0’ın olduğu taraf: x > −3')],
 Q('−3x ≤ −12 eşitsizliğinin çözümü hangisidir?','x ≥ 4','x ≤ 4','Sayı doğru. −3’e bölündü, işaret dönmeli. 0 dene: 0 ≤ −12?','x ≥ −4','İşaret döndü. −12 ÷ (−3): işaretler aynı, sonuç artı.','Evet: 4 ve işaret ters döndü.')),
P(B2_,'Ne zaman döner, ne zaman dönmez?',[
 a('Hepsi tek tabloda.',tablo([['ekle, çıkar','aynı'],['artıyla çarp, böl','aynı'],['eksiyle çarp, böl','ters döner']],['yaptığın iş','işaretin yönü'],w=(150,120))),
 a('7 − 3x < 1 ifadesine bak. 7’nin önünde işaret yok, o **artı 7**’dir. Eksi, 3x’e aittir ve onunla kalır.'),
 b('Çözelim.','+7 karşıya −7 geçer: −3x < 1 − 7','−3x < −6','−3’e böl, işaret döner','x > 2'),
 a('Kontrol: 3 deneyelim. 7 − 9 = −2 ve −2 < 1 doğru.'),
 b('Karşılaştır: 3x < −6','böldüğümüz 3, artı','işaret dönmez','x < −2'),
 a('Sağda eksi sayı görünce işareti çevirmek sık yapılan bir yanlış. Tek soru sor: “**Eksi bir sayıya mı böldüm ya da eksiyle mi çarptım?**”')],
 Q('9 − 2x ≤ 3 eşitsizliğinin çözümü hangisidir?','x ≥ 3','x ≤ 3','−2x ≤ −6’ya kadar doğru. −2’ye bölünce işaret döner.','x ≥ −3','−6 ÷ (−2): işaretler aynı, sonuç artı.','Evet: −2x ≤ −6, sonra x ≥ 3.'),
 [b('Eksiyle uğraşmak istemezsen 2x’i karşıya geçir, artı olsun: 11 − 2x > 5','11 − 5 > 2x','6 > 2x','3 > x, yani x < 3'),
  a('3 > x ile x < 3 aynı şeydir. Geniş ağız iki yazılışta da 3’e bakıyor.')],
 Q('Hangisini çözerken işaret ters döner?','−x < 5','x − 4 < −9','Burada iki tarafa 4 eklenir. Eklemede işaret dönmez.','2x < −8','Burada 2’ye bölünür. 2 artı, işaret dönmez.','Evet: x’i bulmak için −1 ile çarpılır.')),
P(B2_,'x iki tarafta da varsa',[
 a('5x + 1 > 3x + 9. İki kefede de kutu var. Kutuları bir tarafa, sayıları öbür tarafa toplayacağız.',terazi('5x + 1','3x + 9')),
 a('İki kefeden de 3 kutu alırsan ağır taraf değişmez. 5 kutudan 3’ü gidince 2 kutu kalır: 5x − 3x = 2x'),
 b('Yazalım: 5x + 1 > 3x + 9','iki taraftan 3x çıkar: 2x + 1 > 9','+1 karşıya geçer: 2x > 8','2’ye böl: x > 4'),
 a('Demek ki x’li parça da karşıya geçerken **işaret değiştirir**: 3x öbür tarafta −3x olur.'),
 b('Şimdi 2x + 3 ≥ 6x − 5. x’leri sağa toplayalım, orada 6 tane var.','2x sağa, −5 sola geçsin','3 + 5 ≥ 6x − 2x','8 ≥ 4x','2 ≥ x'),
 a('2 ≥ x, tersinden okununca x ≤ 2’dir. Taraflar yer değişti, geniş ağız yine 2’ye bakıyor.'),
 a('İpucu: x’leri, x’in **daha çok** olduğu tarafa topla. Böylece eksiye bölmen gerekmez.')],
 Q('7x − 2 < 4x + 10 eşitsizliğinin çözümü hangisidir?','x < 4','x > 4','3x < 12’ye kadar doğru. 3 artı, işaret dönmez.','x < {{12|11}}','4x karşıya geçerken işaret değiştirir: 7x − 4x olur, 7x + 4x değil.','Evet: 3x < 12, sonra x < 4.'),
 [b('Kutuları çizerek düşün: 4x + 2 ≥ x + 8','iki kefeden 1 kutu al: 3x + 2 ≥ 8','iki kefeden 2 kilo al: 3x ≥ 6','3 kutuya paylaştır: x ≥ 2')],
 Q('3x + 4 > 5x − 6 eşitsizliğinin çözümü hangisidir?','x < 5','x > 5','10 > 2x, yani 5 > x çıkar. Geniş ağız 5’e bakmalı.','x < −5','−6 karşıya +6 olarak geçer: 4 + 6 = 10. 2 de artı.','Evet: 10 > 2x, 5 > x.')),
P(B2_,'Parantez varsa önce aç',[
 a('Bir pakette x liralık bir defter ve 3 liralık bir kalem var: x + 3. İki paket alırsan 2 defter, 2 kalem alırsın.',paket()),
 a('Yani 2(x + 3) = 2x + 6. Parantezin önündeki sayı, **içeridekilerin hepsiyle** çarpılır.'),
 b('Birlikte: 2(x + 3) ≤ 14','parantezi aç: 2x + 6 ≤ 14','2x ≤ 8','x ≤ 4'),
 b('Önündeki sayı eksiyse işaretlere dikkat: −3(x − 2)','−3 × x = −3x','−3 × (−2) = +6','sonuç: −3x + 6'),
 b('Hepsi bir arada: 5x − 2(x + 4) > 1','−2’yi dağıt: 5x − 2x − 8 > 1','3x − 8 > 1','3x > 9','x > 3'),
 a('En sık yanlış: −2(x + 4) açılırken yalnız x’i çarpmak. 4 de −2 ile çarpılır, −8 olur.')],
 Q('3(x − 2) < 9 eşitsizliğinin çözümü hangisidir?','x < 5','x < 1','3x − 6 < 9 doğru. −6 karşıya +6 olarak geçer: 9 + 6.','x < {{11|3}}','3 yalnız x ile çarpılmış. İçerideki 2 de 3 ile çarpılmalı.','Evet: 3x − 6 < 9, 3x < 15, x < 5.'),
 [a('Postacı gibi düşün. Dışarıdaki sayı, parantezin içindeki **her eve** uğrar. Hiçbirini atlamaz.'),
  b('4(x + 1) için:','x’e uğra: 4x','1’e uğra: 4','sonuç: 4x + 4')],
 Q('4x − 2(x − 5) ≥ 16 eşitsizliğinin çözümü hangisidir?','x ≥ 3','x ≥ 13','−2 × (−5): işaretler aynı, +10 olur, −10 değil.','x ≤ 3','2x ≥ 6 doğru. Böldüğün 2 artı, işaret dönmez.','Evet: 2x + 10 ≥ 16, x ≥ 3.')),
P(B2_,'Kesirleri yok etmek',[
 a('{{x + 1|2}} yazısında x + 1’in **tamamı** 2’ye bölünür. Üst taraf gizli bir parantez içinde gibidir.'),
 b('Tek kesir: {{x + 1|2}} ≥ 5','iki tarafı 2 ile çarp','x + 1 ≥ 10','x ≥ 9'),
 a('İki tarafta da kesir varsa, alttaki **iki sayıya da tam bölünen** bir sayı ara. 2 ve 5 için en küçüğü 10’dur.'),
 b('{{x + 1|2}} > {{x + 7|5}}. İki tarafı 10 ile çarpalım.','10 ÷ 2 = 5 ve 10 ÷ 5 = 2','5(x + 1) > 2(x + 7)','5x + 5 > 2x + 14','3x > 9','x > 3'),
 a('**Ortalama** da böyle bir kesirdir: sayıları topla, kaç tane olduğuna böl. 4 ile 8’in ortalaması {{4 + 8|2}} = 6'),
 b('İki sınavın ortalaması en az 70 olacak. İlki 64, ikincisi p.','{{64 + p|2}} ≥ 70','2 ile çarp: 64 + p ≥ 140','p ≥ 76')],
 Q('{{x − 3|4}} < 2 eşitsizliğinin çözümü hangisidir?','x < 11','x < 5','2, 4 ile çarpılmamış. Önce kesri yok et: x − 3 < 8.','x < 8','x − 3 < 8’e geldin. −3 daha karşıya geçecek.','Evet: x − 3 < 8, x < 11.'),
 [a('Önce kesri yok et, sonra bildiğin yoldan git. Çarpma, alttaki sayıyı götürür.',okl('kesri yok et','sayıyı taşı','x kaldı')),
  b('{{x + 2|3}} > 4 için:','3 ile çarp: x + 2 > 12','x > 10')],
 Q('{{x|2}} ≤ {{x + 4|3}} eşitsizliğinin çözümü hangisidir?','x ≤ 8','x ≤ 4','Sağda 2 yalnız x ile çarpılmış. 2(x + 4) = 2x + 8 olur.','x ≥ 8','Sayı doğru. 6 ile çarptık, 6 artı; işaret dönmez.','Evet: 3x ≤ 2x + 8, x ≤ 8.')),
P(B3_,'Cümleyi parça parça çevir',[
 a('Uzun cümleler ürkütmesin. Baştan oku, her sözü sırayla yaz. Bilmediğin sayıya x de.'),
 a('Sık geçen sözler bunlar.',tablo([['3 fazlası','x + 3'],['3 eksiği','x − 3'],['3 katı','3x'],['yarısı','x ÷ 2'],['üçte biri','x ÷ 3']],['söz','yazılışı'],w=(120,120))),
 b('“Bir sayının 4 katının 7 fazlası en çok 31’dir.”','sayı: x','4 katı: 4x','7 fazlası: 4x + 7','en çok 31: 4x + 7 ≤ 31'),
 b('Çözmesi bildiğin gibi.','4x ≤ 24','x ≤ 6','bu sayı en çok 6 olabilir'),
 a('Sıra önemli. “4 katının 7 fazlası” 4x + 7’dir. “7 fazlasının 4 katı” ise **4(x + 7)**. Önce hangisi yapılmışsa onu yaz.'),
 a('“Yarısının 6 eksiği” {{x|2}} − 6’dır. 6 − {{x|2}} değil. Eksilen şey başta, çıkarılan sayı sonda durur.')],
 Q('“Bir sayının 3 katının 2 eksiği 10’dan büyüktür.” Hangisi doğrudur?','3x − 2 > 10','3(x − 2) > 10','Burada önce 2 çıkarılmış. Cümlede önce 3 katı alınıyor.','2 − 3x > 10','2’den çıkarılmış. 3 katından 2 çıkacak, 3x başta durur.','Evet: önce 3x, sonra −2.'),
 [a('Cümleyi kendi başına bir sayıyla yaşa. Sayı 5 olsun. 3 katı 15. 2 eksiği 13. Demek ki önce çarpıp sonra çıkardın.',okl('5','15','13')),
  a('Şimdi 5 yerine x yaz: x, 3x, 3x − 2.')],
 Q('“Bir sayının 5 fazlasının yarısı en az 8’dir.” Hangisi doğrudur?','{{x + 5|2}} ≥ 8','{{x|2}} + 5 ≥ 8','Burada önce yarısı alınmış. Cümlede önce 5 ekleniyor.','{{x + 5|2}} ≤ 8','Sol taraf doğru. “En az 8”, 8 ve üstü demektir.','Evet: önce +5, sonra yarısı, sonra ≥ 8.')),
P(B3_,'Bir kez ödenen, her seferinde ödenen',[
 a('Bisiklet kiralıyorsun. Başta **bir kez** 40 lira, sonra **her saat** için 25 lira. Yanında 200 lira var.',serit([(40,'40',B2)]+[(25,'25',B1)]*6+[(10,'',BY)],'200 lira')),
 a('Saat sayısını bilmiyoruz: s olsun. Saatlerin ücreti 25s eder. 40 lira bir kez ödenir, s ile çarpılmaz.'),
 a('Toplam 40 + 25s. Yanındaki parayı geçemez: 40 + 25s ≤ 200'),
 b('Çözelim.','25s ≤ 160','160 ÷ 25 = 6,4','s ≤ 6,4','tam saat: en çok 6'),
 a('Kontrol: 6 saat 40 + 150 = 190 lira. 7 saat 215 lira eder, para yetmez.'),
 a('Soruda iki tür sayı ara: **bir kez** olan ve **her biri için** olan. Harf yalnız ikincinin yanına gelir.')],
 Q('Taksi açılışta 50 lira, her kilometrede 30 lira yazıyor. 230 liran var. k kilometre için hangisi doğrudur?','50 + 30k ≤ 230','80k ≤ 230','Açılış ücreti her kilometrede yeniden sayılmış. 50 lira bir kez.','50 + 30k ≥ 230','Bu, ücret 230’u aşsın der. Ücret paranı geçmemeli.','Evet: 50 bir kez, 30 her kilometrede.'),
 [a('Boş bir sepeti düşün. Sepetin ağırlığı bir kez sayılır. İçine koyduğun her elma ise ayrı ayrı eklenir.',serit([(30,'sepet',B2),(20,'1',B1),(20,'2',B1),(20,'3',B1),(20,'4',B1)])),
  a('Sepet 1 kilo, her paket 2 kilo ise p paketle toplam 1 + 2p kilo olur.')],
 Q('Boş sandık 3 kilo, her paket 2 kilo. Hepsi en çok 20 kilo olacak. En çok kaç paket konur?','8','9','p ≤ 8,5 çıkar. 9 paketle 21 kilo olur, sınır aşılır.','10','Sandığın 3 kilosu sayılmamış. Paketlere 17 kilo kalıyor.','Evet: 3 + 16 = 19 kilo, bir paket daha sığmaz.')),
P(B3_,'Azalan şey, en az kalan',[
 a('Depoda 100 litre su var. Her gün 12 litre gidiyor. Depoda **en az 30 litre** kalsın isteniyor.',serit([(12,'12',B1)]*5+[(10,'',BY),(30,'kalsın: 30',B3)],'100 litre')),
 a('g gün sonra giden su 12g litredir. Kalan su: 100 − 12g'),
 b('Kalan en az 30 olsun: 100 − 12g ≥ 30','12g’yi sağa, 30’u sola geçir','100 − 30 ≥ 12g','70 ≥ 12g','70 ÷ 12 = 5,83…'),
 a('5,83… sonundaki üç nokta “rakamlar sürüyor” demektir. Bize yalnız 5 ile 6 arasında olduğu gerekiyor.'),
 a('g ≤ 5,83… olduğu için en çok 5 tam gün.'),
 a('Kontrol: 5 gün sonra 100 − 60 = 40 litre kalır. 6 gün sonra 28 litre kalır, bu 30’dan az.')],
 Q('Telefonun şarjı 90 birim. Her saat 8 birim azalıyor. s saat sonra en az 20 birim kalsın. Hangisi doğrudur?','90 − 8s ≥ 20','90 − 8s ≤ 20','Bu “20 ve altı kalsın” der. En az 20 isteniyor.','90 + 8s ≥ 20','Şarj artıyormuş gibi yazılmış. Azalıyor, çıkar.','Evet: kalan 90 − 8s, en az 20.'),
 [a('Önce **harcanabilecek** miktarı bul. 100 litreden 30’u ayır, dokunma. Harcayabileceğin 70 litre.'),
  b('Sonra günlere böl.','70 ÷ 12 = 5,83…','6. gün 70 litreyi aşar','en çok 5 gün')],
 Q('150 liran var, her gün 20 lira harcıyorsun. En az 40 liran kalsın istiyorsun. En çok kaç gün harcayabilirsin?','5','6','110 ÷ 20 = 5,5 çıkar. 6 günde 120 lira gider, 30 lira kalır.','7','Ayırman gereken 40 lira unutulmuş. Harcanabilecek para 110 lira.','Evet: 5 günde 100 gider, 50 lira kalır.')),
P(B3_,'İki seçenekten hangisi ucuz?',[
 a('Havuzda tek giriş 60 lira. Üye olursan bir kez 200 lira, sonra her giriş 20 lira. Üyelik ne zaman ucuza gelir?'),
 a('Birkaç sayıyla deneyelim.',tablo([['1','60','220'],['3','180','260'],['5','300','300'],['6','360','320']],['giriş','üye değil','üye'],w=(70,100,100))),
 a('5 girişte ikisi **eşit**. Eşit, ucuz demek değildir. 6 girişte üyelik ucuz oldu.'),
 b('Tablo çizmeden: g giriş için üyelik daha az tutsun.','200 + 20g < 60g','200 < 60g − 20g','200 < 40g','5 < g, yani g > 5','en az 6 giriş'),
 a('“Daha ucuz”, “daha az”, “daha uzun” sözlerinde eşitlik yoktur. Altında çizgi **olmayan** işareti kullan.')],
 Q('Birinci kurye 30 lira artı kilometrede 5 lira, ikinci kurye kilometrede 8 lira istiyor. Birinci daha ucuz olsun. Hangisi doğrudur?','30 + 5k < 8k','30 + 5k > 8k','Bu, birinci daha pahalı olsun der. Küçük olması istenen birinci.','35k < 8k','30 lira bir kez ödenir, k ile çarpılmaz.','Evet: birincinin tutarı küçük tarafta.'),
 [a('Üyelik baştan 200 lira geride başlar. Her girişte 60 − 20 = 40 lira **kazandırır**. Kaç girişte 200’ü kapatır?'),
  b('Hesaplayalım.','200 ÷ 40 = 5: ancak eşitlenir','bir giriş daha: öne geçer','6 giriş')],
 Q('Birinci tarife 100 lira artı dakikası 2 lira. İkinci tarifede dakika 4 lira. Birinci en az kaç dakikada daha ucuz olur?','51','50','50 dakikada ikisi de 200 lira. Eşit, daha ucuz değil.','17','2 ile 4 toplanmış. Karşıya geçince fark alınır: 4d − 2d.','Evet: 100 < 2d, d > 50, ilk tam sayı 51.')),
P(B3_,'İki şart birden',[
 a('“Yaşı 7’den büyük, ama en çok 12 olanlar.” İki şart var: x > 7 ve x ≤ 12'),
 a('İkisi tek satıra yazılabilir: 7 < x ≤ 12. x ortada, sınırlar iki yanda.'),
 a('Cevap, **ikisinin de** boyadığı yerdir.',ortak_()),
 a('Bu aradaki tam sayılar: 8, 9, 10, 11, 12. 7 dahil değil, 12 dahil. 5 tane.'),
 a('Çok sayı varsa kısa yolu: **son − ilk + 1**. Burada 12 − 8 + 1 = 5. +1, ilk sayı da sayılsın diye.'),
 b('İki eşitsizlik verilirse ayrı ayrı çöz: 2x > 6 ve x + 1 < 9','birinci: x > 3','ikinci: x < 8','ortak tam sayılar: 4, 5, 6, 7','4 tane')],
 Q('3 < x ≤ 9 eşitsizliğini sağlayan kaç tam sayı vardır?','6','7','3 de sayılmış. 3’ün yanındaki işarette alt çizgi yok.','5','9 unutulmuş olabilir. 9’un yanındaki işarette alt çizgi var, dahil.','Evet: 4’ten 9’a, 9 − 4 + 1 = 6.'),
 [a('Neden +1? Parmaklarınla 3’ten 5’e say: 3, 4, 5. Üç parmak kalktı. Ama 5 − 3 = 2. Baştaki 3 sayılmamıştı.',S(60,*[R(100+i*42,8,34,34,B2)+T(117+i*42,31,str(3+i),16) for i in range(3)])),
  a('O yüzden farka 1 eklersin: 2 + 1 = 3.')],
 Q('x ≥ −2 ve x < 3 şartlarının ikisini de sağlayan kaç tam sayı vardır?','5','6','3 de sayılmış. x < 3 olduğu için 3 dışarıda.','4','0 ya da −2 atlanmış olabilir. −2’den başla, tek tek yaz.','Evet: −2, −1, 0, 1, 2. Beş tane.')),
P(B3_,'Toplamı belli olan iki çeşit',[
 a('10 kutun var. Bir kısmı büyük, kalanı küçük. Büyük sayısı değişince küçük sayısı da değişir.',tablo([['3','7'],['4','6'],['x','10 − x']],['büyük','küçük'],w=(100,110))),
 a('Büyük sayısı x ise küçük sayısı **10 − x** olur. İkinci bir harfe gerek yok.'),
 a('Büyük kutu 5 kilo, küçük kutu 2 kilo. Büyükler 5x, küçükler 2(10 − x) kilo eder.'),
 b('Toplam en çok 38 kilo olsun: 5x + 2(10 − x) ≤ 38','parantezi aç: 5x + 20 − 2x ≤ 38','3x + 20 ≤ 38','3x ≤ 18','x ≤ 6'),
 a('En çok 6 büyük kutu olur. O zaman **en az** 10 − 6 = 4 küçük kutu olur. Biri en çokken öteki en azdır.'),
 b('Yarışmada da aynı. 12 soru var; doğru 4 puan kazandırıyor, yanlış 1 puan götürüyor.','doğru d, yanlış 12 − d','puan: 4d − (12 − d)','parantezin önünde eksi: 4d − 12 + d','puan: 5d − 12')],
 Q('15 sorunun hepsi cevaplandı. d tanesi doğru. Yanlış sayısı nasıl yazılır?','15 − d','d − 15','Yerler ters. Toplamdan doğruları çıkarırız.','15d','Çarpılmış. Doğrular gidince kaç soru kalır, onu yaz.','Evet: toplamdan doğruları çıkardın.'),
 [a('Bir sınıfta 25 kişi var. 11’i gelmişse gelmeyen 25 − 11 = 14. Gelen x kişiyse gelmeyen 25 − x.',serit([(11,'gelen: x',B1),(14,'gelmeyen: 25 − x',B2)],'25 kişi'))],
 Q('8 biletin x tanesi tam, kalanı öğrenci bileti. Tam 10 lira, öğrenci 6 lira. Toplam tutar hangisidir?','10x + 6(8 − x)','10x + 6x','Öğrenci bileti sayısı x değil, 8’den kalan kadardır.','10x + 8 − 6x','6, parantezin tamamıyla çarpılmalı. 8 öğrenci sayısının içinde.','Evet: öğrenci sayısı 8 − x, her biri 6 lira.')),
P(B3_,'İlki farklı, sonra hep aynı artış',[
 a('Zeynep ilk gün 10 sayfa okuyor. Sonra her gün bir öncekinden 3 sayfa fazla okuyor.',tablo([['1. gün','10','artış yok'],['2. gün','13','1 artış'],['3. gün','16','2 artış'],['4. gün','19','3 artış']],w=(90,70,100))),
 a('Artış sayısı, gün sayısının hep **1 eksiği**. Çünkü ilk gün artış yok. n. günde n − 1 artış olur.'),
 a('n. gün okuduğu sayfa: 10 + 3(n − 1)'),
 b('30 sayfadan fazla okuduğu ilk gün hangisi?','10 + 3(n − 1) > 30','3(n − 1) > 20','n − 1 > 6,66…','n − 1 en az 7 olur','n en az 8'),
 a('Kontrol: 7. gün 10 + 18 = 28 sayfa. 8. gün 10 + 21 = 31 sayfa. Doğru, 8. gün.')],
 Q('Berk ilk hafta 20 lira, sonra her hafta öncekinden 5 lira fazla biriktiriyor. n. hafta kaç lira biriktirir?','20 + 5(n − 1)','20 + 5n','n = 1 yaz: 25 çıkar. Oysa ilk hafta 20 lira.','25n','20 lira her hafta yeniden eklenmez. Artan yalnız 5 lira.','Evet: ilk haftada artış yok, n − 1 artış var.'),
 [a('Merdiven gibi düşün. 4. basamaktayım dediğinde 1. basamaktan 3 adım çıkmışsındır. Adım sayısı basamak numarasının 1 eksiğidir.',S(104,*[R(60+i*50,90-i*20,50,14+i*20,B1,0)+T(85+i*50,82-i*20,str(i+1)+'.',14) for i in range(4)]))],
 Q('Berk ilk hafta 20 lira, sonra her hafta 5 lira fazla biriktiriyor. İlk kez kaçıncı hafta 36 liradan fazla biriktirir?','5','4','4 artış gerekiyor. 4 artış kaçıncı haftada olur?','3','16 ÷ 5 = 3,2 çıkar, aşağı alınmış. 3 artış yetmez.','Evet: 20, 25, 30, 35, 40. 5. hafta.')),
P(B4_,'Soruya nereden başlarım?',[
 a('Uzun bir soru gelince hep aynı sırayı izle.',liste('Ne soruluyor? Altını çiz.','Bilinmeyene harf ver.','Birimler aynı mı, bak.','Sınırı bul, eşitsizliği yaz.','Çöz, tam sayıyı seç, dene.')),
 a('Soru: “2 metrelik rafın başında 35 cm genişliğinde bir saat var. Kalan yere 22 cm’lik kutular yan yana dizilecek. En çok kaç kutu sığar?”',raf()),
 a('**Sorulan**: kutu sayısı. Adı k olsun.'),
 a('**Birim**: raf metre, kutular santimetre. 1 metre 100 santimetredir. Raf 200 cm oldu.'),
 a('**Sınır**: saat bir kez, kutular k kez yer kaplar. Toplam 200’ü geçemez: 35 + 22k ≤ 200'),
 b('**Çöz**.','22k ≤ 165','165 ÷ 22 = 7,5','k ≤ 7,5','en çok 7 kutu'),
 a('**Dene**: 35 + 7 × 22 = 189 cm, sığıyor. 8 kutuyla 211 cm olur, sığmaz.')],
 Q('1 metrelik rafın 10 cm’si dolu. Kalınlığı 4 cm olan k kitap dizilecek. Hangi eşitsizlik doğrudur?','10 + 4k ≤ 100','10 + 4k ≤ 1','Raf metre, kitap santimetre kalmış. Önce rafı santimetreye çevir.','14k ≤ 100','10 cm bir kez dolu. Her kitapla yeniden eklenmez.','Evet: 1 metre 100 cm, 10 cm bir kez.'),
 [a('Hikâyeyi bir şeride çiz. Tamamı sınırdır. Bir kez olan parçayı koy, kalanını eş parçalarla doldur.',serit([(35,'35',B2)]+[(22,'22',B1)]*7+[(11,'',BY)],'200 cm')),
  a('Sonda kalan boşluk bir parçadan küçükse yeni parça sığmaz. Cevap, tam sığan parça sayısıdır.')],
 Q('3 metrelik duvarda 45 cm’lik bir dolap var. Yanına 40 cm’lik sandalyeler dizilecek. En çok kaç sandalye sığar?','6','7','Dolabın yeri ayrılmamış ya da yukarı yuvarlanmış. 255 ÷ 40’a bak.','8','300 ÷ 40 yuvarlanmış. Önce dolabın 45 cm’sini ayır, sonra aşağı in.','Evet: 45 + 240 = 285 cm, bir tane daha sığmaz.')),
P(B4_,'Birlikte: şekilli bir soru',[
 a('Önce iki hatırlatma. **Çevre**, bütün kenarların toplamıdır. Dikdörtgenin **alanı** ise en × boydur; metrekare (m^{2}) ile söylenir.'),
 a('Soru: “Eni x, boyu x + 5 metre olan bahçe telle çevrilecek. 2 metrelik kapıya tel çekilmeyecek. 40 metre tel var. x tam sayı. Alan en çok kaç?”',bahce()),
 a('Dört kenarı topla: x + x + (x + 5) + (x + 5) = 4x + 10'),
 a('Kapıya tel yok, 2 metre düş: 4x + 8. Eldeki teli geçemez: 4x + 8 ≤ 40'),
 b('Çöz.','4x ≤ 32','x ≤ 8','x en çok 8'),
 b('Bitmedi! Sorulan x değil, **alan**.','en: 8 metre','boy: 8 + 5 = 13 metre','alan: 8 × 13 = 104 m^{2}'),
 a('x büyüdükçe iki kenar da uzar, alan da büyür. O yüzden en büyük x’i kullandık.')],
 Q('Bir kenarı x metre olan karenin çevresi en çok 36 metre. Alanı en çok kaç metrekaredir?','81','36','36 çevredir. Önce bir kenarı bul: 4x ≤ 36.','18','İki kenar toplanmış. Alan için iki kenar çarpılır.','Evet: x en çok 9, alan 9 × 9 = 81.'),
 [a('Sorunun sonunu iki kez oku. “x kaç?” mı diyor, “alan kaç?” mı? x’i bulmak çoğu zaman yarı yoldur.'),
  b('Kenarı x olan karenin çevresi en çok 20 ise:','4x ≤ 20, x en çok 5','alan sorulursa: 5 × 5 = 25')],
 Q('Eni x, boyu x + 2 olan dikdörtgenin çevresi en çok 28. x en çok kaç olabilir?','6','13','Yalnız iki kenar toplanmış. Dikdörtgende her kenardan iki tane var.','7','Boydaki +2’ler unutulmuş. Çevre 4x + 4 eder.','Evet: 4x + 4 ≤ 28, x ≤ 6.')),
P(B4_,'Birlikte: yüzdeli uzun hikâye',[
 a('**Yüzde** “100 parçadan kaçı” demektir. 50 litrenin %10’u: 50 × 10 ÷ 100 = 5 litre'),
 a('Soru: “50 litrelik deponun %60’ı dolu. Yolda 45 litre yakıt gidecek. Yol sonunda deponun en az %10’u kalsın. En az kaç litre eklenmeli?”'),
 b('Önce yüzdeleri litreye çevir.','baştaki: 50 × 60 ÷ 100 = 30 litre','sonda kalacak: 50 × 10 ÷ 100 = 5 litre'),
 a('Eklenen miktar e olsun. Hikâyeyi sırayla yaz: baştaki, artı eklenen, eksi harcanan.',okl('30','30 + e','30 + e − 45')),
 a('Bu kalan, en az 5 olacak: 30 + e − 45 ≥ 5'),
 b('Çöz.','30 − 45 = −15: e − 15 ≥ 5','e ≥ 20','en az 20 litre'),
 a('Dene: 30 + 20 − 45 = 5 litre kaldı. Tam sınırda, “en az 5” bunu kabul eder.')],
 Q('80 litrelik deponun %25’i doluysa içinde kaç litre vardır?','20','25','25 yüzdedir, litre değil. 80 × 25 ÷ 100 yap.','60','Bu boş kalan kısım. Dolu kısım soruluyor.','Evet: 80 × 25 ÷ 100 = 20.'),
 [a('Hikâyeyi para gibi anlat. Kumbarada 30 lira var. Bir miktar daha koyuyorsun. 45 lira harcıyorsun. En az 5 lira kalsın istiyorsun.'),
  a('Harcama ve kalan birlikte 45 + 5 = 50 lira tutar. 30’un var, 20 daha gerekir. Yol farklı, sonuç aynı.')],
 Q('Depoda 18 litre var. e litre eklenecek, yolda 40 litre gidecek. Sonunda en az 6 litre kalsın. Hangisi doğrudur?','18 + e − 40 ≥ 6','18 + e − 40 ≤ 6','Bu “en çok 6 kalsın” der. En az 6 isteniyor.','18 − e − 40 ≥ 6','e ekleniyor, çıkarılmıyor. Önüne artı gelir.','Evet: baştaki, artı eklenen, eksi giden, en az 6.')),
]

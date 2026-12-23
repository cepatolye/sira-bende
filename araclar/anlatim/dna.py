from ortak import *
# Fen şekilleri (kalitim.py ve mutasyon.py de buradan alır)
RB={'A':'c-dolu','T':'c-dolu2','G':'c-dolu3','C':'c-cizgi'}
def C(x,y,r,c='c-dolu2'):return f"<circle class='{c}' cx='{x:g}' cy='{y:g}' r='{r:g}'/>"
def G(dx,dy,*s):
    # Kaydırmayı transform ile değil sayılarla yapar; anlat_bak.py çakışmayı doğru ölçsün
    s=''.join(s);assert '<path' not in s
    s=re.sub(r"( (?:x|x1|x2|cx)=')(-?[\d.]+)'",lambda m:f"{m[1]}{float(m[2])+dx:g}'",s)
    s=re.sub(r"( (?:y|y1|y2|cy)=')(-?[\d.]+)'",lambda m:f"{m[1]}{float(m[2])+dy:g}'",s)
    return re.sub(r"points='([^']*)'",lambda m:"points='"+' '.join(f"{float(q_.split(',')[0])+dx:g},{float(q_.split(',')[1])+dy:g}" for q_ in m[1].split())+"'",s)
def ok(x,y,X,Y,c='c-cizgi'):
    u=math.hypot(X-x,Y-y);a_,b_=(X-x)/u,(Y-y)/u;k=7
    return L(x,y,X,Y,c)+f"<polyline class='{c}' points='{X-k*a_+k*.6*b_:.1f},{Y-k*b_-k*.6*a_:.1f} {X:g},{Y:g} {X-k*a_-k*.6*b_:.1f},{Y-k*b_+k*.6*a_:.1f}'/>"
def coklu(x,y,s,f=12,a='middle',ara=15):
    return ''.join(T(x,y+i*ara,t,f,a=a) for i,t in enumerate(s.split('\n')))
def tb_(sat,w,f=12):
    o=[];y=4;x0=(320-sum(w))/2
    for n,r in enumerate(sat):
        h=12+15*max(c.count('\n')+1 for c in r);x=x0
        for j,c in enumerate(r):
            m=c.count('\n')+1;o.append(R(x,y,w[j],h,'c-dolu' if n==0 else 'c-cizgi',0));o.append(coklu(x+w[j]/2,y+h/2+4.5-(m-1)*7.5,c,f));x+=w[j]
        y+=h
    return ''.join(o),y+4
def tb(sat,w,f=12):
    s,h=tb_(sat,w,f);return S(math.ceil(h),s)
def mer_(ust,alt=None,adlar=('1. zincir','2. zincir')):
    n=len(ust);w=min(32,284/n);x0=160-n*w/2;o=[T(160,13,adlar[0],12)] 
    def sira(d,y,yc):
        var=[i for i,c in enumerate(d) if c!=' ']
        if var:o.append(L(x0+var[0]*w,yc,x0+(var[-1]+1)*w,yc,'c-vurgu'))
        for i,c in enumerate(d):
            if c==' ':continue
            o.append(R(x0+i*w+2,y,w-4,26,RB.get(c,'c-ince'),3));o.append(T(x0+i*w+w/2,y+18.5,c,15))
    sira(ust,24,21)
    if alt is not None:
        for i in range(n):
            if ust[i]!=' ' and alt[i]!=' ':o.append(L(x0+i*w+w/2,50,x0+i*w+w/2,60,'c-ince'))
        sira(alt,60,89);o.append(T(160,106,adlar[1],12))
    return ''.join(o),(112 if alt is not None else 56)
def mer(*x,**k):
    s,h=mer_(*x,**k);return S(h,s)
def bes(x,y,r=15,c='c-dolu3'):
    return f"<polygon class='{c}' points='"+' '.join(f"{x+r*math.sin(2*math.pi*i/5):.1f},{y-r*math.cos(2*math.pi*i/5):.1f}" for i in range(5))+"'/>"
def nuk(x,y,baz):return L(x+11,y,x+30,y)+L(x+54,y,x+66,y)+C(x,y,12)+T(x,y+5,'F',13)+bes(x+42,y+1)+T(x+42,y+6,'Ş',13)+R(x+66,y-13,34,26,RB.get(baz,'c-dolu'),3)+T(x+83,y+5,baz,15)
def akis(ad,w=200,c='c-cizgi'):
    o=[];y=4
    for i,s in enumerate(ad):
        m=s.count('\n')+1;h=12+15*m;o.append(R(160-w/2,y,w,h,c));o.append(coklu(160,y+20,s,13));y+=h
        if i<len(ad)-1:o.append(ok(160,y+1,160,y+15));y+=18
    return S(y+4,*o)
def huni(ad):
    o=[];n=len(ad)
    for i,s in enumerate(ad):
        w=290-i*34;o.append(R(160-w/2,4+i*34,w,30,['c-dolu','c-dolu3','c-dolu2'][i%3]));o.append(T(160,24+i*34,s,14))
    return S(8+34*n,*o)
def hucre():
    return S(172,"<ellipse class='c-dolu' cx='110' cy='86' rx='98' ry='76'/>",C(110,90,42,'c-dolu2'),
     "<path class='c-vurgu' d='M88 78 q8 10 0 22 M100 74 q-8 12 2 24 M118 76 q10 10 0 24 M132 80 q-8 10 0 20'/>",
     L(196,50,226,40),T(230,44,'hücre',14,a='start'),L(150,80,226,84),T(230,88,'çekirdek',14,a='start'),L(132,98,226,130),T(230,134,'kromozom',14,a='start'))
def sut_(bas,ad,dg,adim,mx,h=130,tur=0,f=12):
    y0=26+h;o=[T(6,14,bas,12,a='start')];k=h/mx;n=len(ad);g=266/n
    for v in range(0,mx+1,adim):o+=[L(44,y0-v*k,310,y0-v*k,'c-ince'),T(38,y0-v*k+4,str(v),12,a='end')]
    o+=[L(44,20,44,y0),L(44,y0,310,y0)];X=[44+g*(i+.5) for i in range(n)]
    if tur:o.append("<polyline class='c-vurgu' points='"+' '.join(f"{x:.1f},{y0-v*k:.1f}" for x,v in zip(X,dg))+"'/>");o+=[C(x,y0-v*k,4,'c-dolu') for x,v in zip(X,dg)]
    else:
        b_=min(40,g*.6);o+=[R(x-b_/2,y0-v*k,b_,v*k,'c-dolu',0) for x,v in zip(X,dg) if v]
    o+=[coklu(x,y0+17,s,f,ara=14) for x,s in zip(X,ad)]
    return ''.join(o),y0+10+14*max(s.count('\n')+1 for s in ad)+4
def sut(*x,**k):
    s,h=sut_(*x,**k);return S(math.ceil(h),s)
def kart(ks,sut_say=None):
    n=sut_say or len(ks);w=(312-(n-1)*8)/n;o=[];y=4
    for r in range(0,len(ks),n):
        g=ks[r:r+n];m=max(s.count('\n')+1 for _,s in g);h=34+15*m
        for i,(b_,s) in enumerate(g):
            x=4+i*(w+8);o+=[R(x,y,w,h,'c-cizgi'),R(x,y,w,24,'c-dolu'),T(x+w/2,y+17,b_,13),coklu(x+w/2,y+41,s,12)]
        y+=h+8
    return S(y,*o)
def esles():
    o=[]
    u,v='ATGC','TACG'
    def cift(x,y,a_,b_,ya,yb):
        for i in range(4):o.extend([R(x,y+i*28,30,24,RB[a_[i]],3),T(x+15,y+17+i*28,a_[i],14),L(x+30,y+12+i*28,x+38,y+12+i*28,'c-ince'),R(x+38,y+i*28,30,24,RB[b_[i]],3),T(x+53,y+17+i*28,b_[i],14)])
        o.append(coklu(x+13,y+126,ya,12));o.append(coklu(x+55,y+126,yb,12))
    cift(10,22,u,v,'eski','eski');o.append(ok(92,78,118,78));cift(134,22,u,v,'eski','yeni');cift(236,22,u,v,'yeni','eski')
    o+=[T(44,14,'başta',12),T(168,14,'1. DNA',12),T(270,14,'2. DNA',12)]
    return S(154,*o)
def fermuar():
    o=[];u,v='ATGCA','TACGT'
    for i in range(5):
        d=[34,20,8,0,0][i];y=10+i*30
        o+=[R(120-d,y,32,24,RB[u[i]],3),T(136-d,y+17,u[i],14),R(168+d,y,32,24,RB[v[i]],3),T(184+d,y+17,v[i],14)]
        if not d:o.append(L(152,y+12,168,y+12,'c-ince'))
    o+=[T(160,176,'zincirler bir uçtan açılıyor',13)];return S(184,*o)
D1,D2,D3,D4,D5='DNA nerede?','DNA neden yapılmış?','Karşılıklı eşleşme','DNA kendini eşler','Sınavdaki gibi'
parca=[
P(D1,'Canlının içinde bir yönetici var',[
 a('Bir kedi yavrusu büyüyünce kedi olur, tavuk olmaz. Buğday ekersen buğday çıkar. Demek ki canlının içinde “ne olacağını” söyleyen bir bilgi var.'),
 a('Bu bilgi nerede duruyor? Önce canlıya yakından bakalım. Ev tuğlalardan yapılır. Canlılar da **hücre** denen çok küçük parçalardan yapılır.'),
 a('Senin hücrelerinin çoğunda, ortalarda yuvarlak bir bölüm bulunur: **çekirdek**. Hücrenin yönetim odası gibidir.',hucre()),
 a('Çekirdeğin içinde, canlıya ait bilgileri taşıyan bir madde vardır. Adı **DNA**. Hücrede olup biteni DNA yönetir.'),
 b('Yolu bir kez birlikte yazalım.','canlı, hücrelerden oluşur','hücrenin içinde çekirdek var','çekirdeğin içinde DNA var')],
 q('Hücredeki olayları yöneten bilgi hangi maddede bulunur?',['DNA’da','su molekülünde','hücre zarında'],0,['Su hücrede çok bulunur ama bilgi taşımaz. Yönetim odasındaki maddeyi düşün.','Hücre zarı hücreyi sarar, giriş çıkışı denetler. Bilgi çekirdekteki maddede durur.'],'Evet: canlıya ait bilgiyi DNA taşır.'),
 [a('Bir okul düşün. Okul hücre olsun, müdür odası çekirdek olsun. Odadaki yönetmelik defteri de DNA. Okul o deftere göre işler.')],
 q('İnsan hücresinde DNA’nın büyük bölümü nerededir?',['hücrenin dışında','çekirdekte','kanın suyunda'],1,['Yönetim defteri binanın dışında durmaz. Hücrenin içindeki yönetim odasını düşün.','DNA kanın suyunda değil, hücrelerin içindedir.'],'Evet: çekirdeğin içindedir.')),
P(D1,'Kromozom: sarılmış DNA',[
 a('DNA çok uzun, ipe benzeyen bir moleküldür. Küçücük çekirdeğe nasıl sığıyor?'),
 a('Uzun bir ipi makaraya sararsan az yer kaplar. DNA da özel **proteinlerin** çevresine sarılır, kısalıp kalınlaşır.'),
 a('DNA ile proteinin birlikte oluşturduğu bu pakete **kromozom** denir.',S(120,"<path class='c-vurgu' d='M14 60 q10 -26 20 0 t20 0 t20 0 t20 0'/>",T(54,100,'uzun DNA',13),ok(108,60,136,60),*[C(156+i*18,60,8,'c-dolu3') for i in range(3)],"<path class='c-vurgu' d='M142 60 q14 -28 28 0 t28 0 t14 0'/>",T(176,100,'proteine sarılı',13),ok(222,60,246,60),R(264,24,13,60,'c-dolu',6),R(281,24,13,60,'c-dolu',6),T(279,102,'kromozom',13))),
 a('Yani kromozom DNA’dan ayrı bir bilgi değildir. DNA’nın paketlenmiş hâlidir.'),
 b('Aklında iki satır kalsın.','kromozom = DNA + özel protein','insanın vücut hücresinde 46 kromozom var')],
 q('Kromozom nelerden oluşur?',['yalnız şekerden','su ve yağdan','DNA ve proteinden'],2,['Şeker, DNA’nın yapısında bulunan küçük bir parçadır. Paketin tamamını düşün: ip ve makara.','Su ve yağ hücrede bulunur ama kromozomu oluşturmaz. İp ve makarayı düşün.'],'Evet: DNA, özel proteinlere sarılıdır.'),
 [a('Dikiş ipliğini düşün. Tek başına duran iplik DNA, makara protein. İplik sarılı makaranın tamamı kromozom.')],
 q('Hangisi doğrudur?',['DNA kromozomun yapısında bulunur.','Kromozom DNA’nın içinde bulunur.','Kromozomda DNA yoktur.'],0,['Tersi olmuş. Makara dolusu iplik, ipliğin içinde olamaz.','Kromozom zaten DNA’nın paketlenmiş hâlidir.'],'Evet: kromozomun içinde DNA var.')),
P(D1,'Kromozom sayısı neyi söylemez?',[
 a('Her türün hücresinde belli sayıda kromozom vardır. Birkaç canlıya bakalım.',tb([['Canlı','Kromozom sayısı'],['Bezelye','14'],['Soğan','16'],['İnsan','46'],['Moli balığı','46'],['Köpek','78'],['Güvercin','80']],(120,140),13)),
 a('İnsan 46, güvercin 80. Güvercin insandan daha gelişmiş diyebilir miyiz? Hayır. **Kromozom sayısı gelişmişliği göstermez.**'),
 a('Boyu da göstermez: köpeğin kromozomu bizden çok, ama köpek bizden küçük olabilir.'),
 a('İnsan ile moli balığı ikisi de 46. Ama aynı tür değiller. **Sayı aynı olabilir, içindeki bilgi farklıdır.**'),
 b('Tabloyu okurken üç soruyu ayır.','sayı büyük: daha gelişmiş mi? söylenemez','sayı eşit: aynı tür mü? söylenemez','bilgi farklı mı? evet, türler farklı')],
 q('Bir canlının 78, ötekinin 46 kromozomu var. Hangisi söylenebilir?',['78 olan daha gelişmiştir.','78 olanın kromozomu daha çoktur.','78 olan daha büyüktür.'],1,['Sayı gelişmişliği göstermez. Güvercin 80, insan 46 örneğini hatırla.','Sayı canlının boyunu göstermez. Yalnız sayının kendisini söyleyebiliriz.'],'Evet: sayı yalnız sayıyı söyler.'),
 [a('İki kitap düşün, ikisi de 46 sayfa. Biri yemek kitabı, öteki atlas. Sayfa sayısı aynı ama içindeki bilgi başka.')],
 q('İki canlının da kromozom sayısı 46. Aynı türden olduklarına karar verebilir miyiz?',['Evet, sayı aynı.','Evet, ikisi de insandır.','Hayır, sayı yetmez.'],2,['Sayfa sayısı aynı olan iki kitap aynı kitap olmak zorunda değil.','Moli balığının da 46 kromozomu var.'],'Evet: moli balığı da 46 kromozomlu.')),
P(D1,'Gen: DNA’nın anlamlı parçası',[
 a('DNA’yı kalın bir yemek kitabı gibi düşün. Kitapta yüzlerce tarif var. Her tarif bir yemeği anlatır.'),
 a('DNA’da da her bölüm başka bir işi anlatır. Göz rengiyle ilgili bölüm, kan grubuyla ilgili bölüm gibi.'),
 a('DNA’nın bir özellikle ilgili bilgi taşıyan bu bölümlerine **gen** denir.',S(92,R(10,28,300,30,'c-cizgi',3),R(40,28,70,30,'c-dolu',0),R(150,28,46,30,'c-dolu2',0),R(230,28,60,30,'c-dolu3',0),T(75,48,'gen 1',13),T(173,48,'gen 2',13),T(260,48,'gen 3',13),T(160,18,'DNA’nın bir parçası',13),T(160,80,'her gen başka bir özellikle ilgili',13))),
 a('Gen, DNA’nın dışında ayrı bir şey değildir. DNA’nın bir **parçasıdır**. Bir DNA’da çok sayıda gen bulunur.'),
 b('Kitaba benzetelim.','kitabın tamamı: DNA','kitaptaki bir tarif: gen')],
 q('Gen için hangisi doğrudur?',['DNA’dan daha büyüktür.','DNA’nın bir bölümüdür.','Her DNA’da bir tane bulunur.'],1,['Tarif kitaptan büyük olamaz. Gen, DNA’nın içinden bir bölümdür.','Kitapta tek tarif yoktu. Bir DNA’da çok sayıda gen vardır.'],'Evet: gen, DNA’nın bir parçasıdır.'),
 [a('Uzun bir tren düşün. Trenin tamamı DNA. Her vagonda başka bir yük var. Vagonlar da genler. Vagon trenin parçasıdır.')],
 q('Göz rengiyle ilgili bilgiyi taşıyan DNA bölümüne ne denir?',['çekirdek','protein','gen'],2,['Çekirdek, DNA’nın durduğu yerdir.','Protein, DNA’nın sarıldığı makaraydı. Bilgi bölümünü soruyoruz.'],'Evet: özellikle ilgili bölüm gendir.')),
P(D2,'DNA’nın tuğlası: nükleotit',[
 a('Duvar tuğladan, DNA ise **nükleotit** denen küçük birimlerden yapılır. Sözcüğü hecele: nük-le-o-tit.'),
 a('Her nükleotitte **üç parça** vardır: fosfat, şeker ve organik baz.',S(84,nuk(110,30,'baz'),T(110,68,'fosfat',12),T(152,68,'şeker',12),T(196,68,'organik baz',12,a='start'))),
 a('Buradaki şeker çaya attığın şeker değildir. Adı **deoksiriboz**. DNA’nın “D”si de buradan gelir.'),
 a('Sıra hep böyledir: fosfat şekere, şeker organik baza bağlıdır. Şeker **ortadadır**.'),
 b('Bir nükleotidi sayalım.','1 fosfat','1 şeker','1 organik baz')],
 q('Aşağıdakilerden hangisi bir nükleotidin parçası değildir?',['fosfat','protein','şeker'],1,['Fosfat nükleotidin üç parçasından biridir. Üç parçayı tek tek say.','Deoksiriboz adlı şeker nükleotitte bulunur. Üç parçayı tek tek say.'],'Evet: protein kromozomda bulunur, nükleotitte değil.'),
 [a('Üç vagonlu bir oyuncak tren düşün. İlk vagon fosfat, orta vagon şeker, son vagon baz.',S(60,nuk(110,30,'baz')))],
 q('Nükleotitte ortadaki parça hangisidir?',['organik baz','fosfat','şeker'],2,['Baz uçtadır, karşı zincire bakar.','Fosfat uçtadır. Ortada hem fosfata hem baza bağlı olan parça var.'],'Evet: şeker, ikisinin arasındadır.')),
P(D2,'Dört baz, dört nükleotit',[
 a('Bütün nükleotitlerde fosfat ve şeker aynıdır. Farkı yaratan **organik bazdır**.'),
 a('DNA’da dört çeşit baz var: **adenin** (A), **timin** (T), **guanin** (G), **sitozin** (C). Bazı kaynaklar sitozini S ile gösterir.',S(136,*[nuk(110,20+i*32,x) for i,x in enumerate('ATGC')])),
 a('Nükleotit adını bazından alır. Bazı adenin olan nükleotide “adenin nükleotidi” denir.'),
 a('Baz dört çeşit olduğu için DNA’daki nükleotit de **dört çeşittir**. Sayısı milyonlarca olabilir, çeşidi dörttür.'),
 b('Birlikte ad koyalım.','fosfat + şeker + guanin','bazı: guanin','adı: guanin nükleotidi')],
 q('Bir nükleotidin adını belirleyen parça hangisidir?',['organik baz','fosfat','şeker'],0,['Fosfat bütün nükleotitlerde aynıdır, ayırt ettirmez.','Şeker bütün nükleotitlerde aynıdır, ayırt ettirmez.'],'Evet: farklı olan tek parça bazdır.'),
 [a('Dört arkadaş aynı ceketi ve aynı pantolonu giymiş, şapkaları farklı. Onları şapkasından tanırsın. Baz, nükleotidin şapkasıdır.')],
 q('DNA’da kaç çeşit nükleotit bulunur?',['3','4','46'],1,['3, bir nükleotidin parça sayısıdır. Çeşidi baz belirler, bazları say.','46, insanın kromozom sayısıydı. Baz çeşitlerini say.'],'Evet: A, T, G, C.')),
P(D2,'Birini say, hepsini bil',[
 a('Her nükleotitte 1 fosfat, 1 şeker, 1 baz vardı. Bundan işe yarar bir kural çıkar.'),
 a('Üç nükleotit yan yana gelsin. Parçaları say: 3 fosfat, 3 şeker, 3 baz.',S(112,*[nuk(110,20+i*34,x) for i,x in enumerate('AGT')])),
 a('Demek ki DNA’da **nükleotit sayısı = fosfat sayısı = şeker sayısı = baz sayısı**.'),
 b('Birlikte: bir DNA parçasında 40 şeker var.','her nükleotitte 1 şeker','40 şeker → 40 nükleotit','40 nükleotit → 40 fosfat, 40 baz'),
 a('Dikkat: Bu kural **toplam** baz için. Yalnız adeninin sayısı fosfata eşit olmak zorunda değil.')],
 q('Bir DNA parçasında 24 fosfat var. Kaç nükleotit vardır?',['8','72','24'],2,['Üçe bölmeye gerek yok. Her nükleotitte bir fosfat var.','Üçle çarpınca bütün parçaların sayısı bulunur. Bir nükleotitte bir fosfat var.'],'Evet: bir fosfat, bir nükleotit demek.'),
 [a('Her çocuğun bir şapkası, bir atkısı var. 24 şapka saydıysan 24 çocuk var. Atkı da 24.')],
 q('50 nükleotitlik DNA parçasında toplam kaç organik baz vardır?',['50','4','150'],0,['4, baz çeşididir. Burada baz sayısı soruluyor.','150, bütün parçaların toplamıdır. Yalnız bazlar soruluyor.'],'Evet: her nükleotitte bir baz var.')),
P(D2,'Büyükten küçüğe sıralayalım',[
 a('Şimdiye kadar dört yapı öğrendik: kromozom, DNA, gen, nükleotit. Hangisi hangisinin içinde?'),
 a('Kromozomun içinde DNA var. DNA’nın bir bölümü gen. Gen de nükleotitlerden oluşuyor.',huni(['kromozom','DNA','gen','nükleotit'])),
 a('Büyükten küçüğe: **kromozom, DNA, gen, nükleotit**. Ezberleme, “hangisi hangisinin içinde” diye sor.'),
 a('Nükleotitten de küçüğü var: nükleotidin parçası olan organik baz, şeker ve fosfat.'),
 b('Kitaba benzetelim.','ciltli kitap: kromozom','yazının tamamı: DNA','bir tarif: gen','bir harf: nükleotit')],
 q('Hangisi küçükten büyüğe doğru sıralanmıştır?',['gen, nükleotit, DNA','nükleotit, gen, DNA','DNA, gen, nükleotit'],1,['Gen nükleotitlerden oluşur. O yüzden nükleotit genden küçüktür.','Bu sıra büyükten küçüğe. Soru tersini istiyor.'],'Evet: harf, tarif, yazının tamamı.'),
 [a('İç içe kutular düşün. En dışta kromozom, onun içinde DNA, onun içinde gen, en içte nükleotit var.')],
 q('Hangisi genden büyüktür?',['nükleotit','organik baz','DNA'],2,['Gen nükleotitlerden oluşur, nükleotit daha küçüktür.','Baz, nükleotidin bir parçasıdır. En küçüklerden biridir.'],'Evet: gen, DNA’nın bir parçasıdır.')),
P(D3,'DNA iki zincirden oluşur',[
 a('Nükleotitler alt alta dizilip bir **zincir** oluşturur. DNA’da böyle **iki zincir** karşı karşıya durur.'),
 a('Merdiven düşün. İki yan direk şeker ve fosfattan yapılır. Basamaklar ise karşılıklı bazlardır.',S(168,*[G(0,y,nuk(40,16,x),L(140,16,172,16,'c-ince'),R(172,3,34,26,RB[z],3),T(189,21,z,15),L(206,16,218,16),bes(230,17),T(230,22,'Ş',13),L(242,16,261,16),C(272,16,12),T(272,21,'F',13)) for y,x,z in [(0,'A','T'),(36,'G','C'),(72,'T','A')]],T(156,130,'ortada bazlar, kenarlarda şeker ve fosfat',12),T(156,150,'F: fosfat  Ş: şeker',12))),
 a('Bu merdiven düz durmaz, kendi çevresinde kıvrılır. Döner merdivene benzer. Buna **ikili sarmal** yapı denir.'),
 b('Merdiveni parçala.','yan direkler: şeker ve fosfat','basamaklar: karşılıklı iki baz')],
 q('DNA merdiveninin basamaklarını hangisi oluşturur?',['fosfatlar','organik bazlar','proteinler'],1,['Fosfatlar kenarda, yan direktedir. Ortada karşı karşıya gelenleri düşün.','Protein DNA’nın sarıldığı maddeydi. Merdivenin içinde değil.'],'Evet: bazlar ortada karşı karşıya durur.'),
 [a('Fermuarı düşün. İki kenardaki kumaş şerit şeker ve fosfat. Ortada birbirine geçen dişler ise bazlar.')],
 q('Bir DNA molekülü kaç zincirden oluşur?',['1','2','4'],1,['Tek direkle merdiven olmaz. Karşısında bir zincir daha var.','4, baz çeşididir. Merdivenin yan direklerini say.'],'Evet: karşılıklı iki zincir.')),
P(D3,'Kim kiminle eşleşir?',[
 a('Karşı karşıya gelen bazlar rastgele değildir. Kilit ile anahtar gibi, her bazın belli bir eşi var.'),
 a('**Adenin timinle** eşleşir. **Guanin sitozinle** eşleşir. Başka eşleşme olmaz.',S(90,R(30,14,50,40,RB['A']),T(55,40,'A',20),L(80,34,100,34),R(100,14,50,40,RB['T']),T(125,40,'T',20),R(172,14,50,40,RB['G']),T(197,40,'G',20),L(222,34,242,34),R(242,14,50,40,RB['C']),T(267,40,'C',20),T(90,76,'adenin, timin',13),T(232,76,'guanin, sitozin',13))),
 a('Sıra değişse de olur. Bir zincirde T varsa karşısına A gelir. C varsa karşısına G gelir.'),
 b('Birlikte bakalım.','bu zincirde A → karşıda T','bu zincirde T → karşıda A','bu zincirde G → karşıda C','bu zincirde C → karşıda G')],
 q('Bir zincirde guanin var. Karşısındaki zincirde ne bulunur?',['guanin','timin','sitozin'],2,['Baz kendisiyle eşleşmez. Guaninin belli bir eşi var.','Timinin eşi adenindir. Guaninin eşini düşün.'],'Evet: G ile C eşleşir.'),
 [a('Aklında tutmak için iki ikili ezberle: “A ile T”, “G ile C”. Birini görünce ötekini söyle.')],
 q('Hangi ikili DNA’da karşı karşıya gelir?',['T ve A','A ve G','C ve T'],0,['A’nın eşi T, G’nin eşi C. İkilileri tekrar söyle.','C’nin eşi G, T’nin eşi A.'],'Evet: A ile T, sırası fark etmez.')),
P(D3,'Karşı zinciri yazalım',[
 a('Bir zinciri bilirsen ötekini yazabilirsin. Her harfin karşısına eşini koymak yeter.'),
 b('Birinci zincir: A T G C. Karşısını harf harf yazalım.','A’nın karşısına T','T’nin karşısına A','G’nin karşısına C','C’nin karşısına G'),
 a('Yan yana koyunca böyle görünür. Harflerin **sırasını bozma**, her biri tam karşısına gelsin.',mer('ATGC','TACG')),
 b('Biraz daha uzunu: G G A C T','G G → C C','A → T','C → G, T → A','karşı zincir: C C T G A'),
 a('En sık yanlış, aynı zinciri kopyalamaktır. Karşı zincir kopya değil, **eşlerin** sırasıdır.')],
 q('T A C zincirinin karşısındaki zincir hangisidir?',['T A C','A T G','C A T'],1,['Bu aynısının kopyası. Her harfin eşini yazmalısın.','Harfler ters sırada yazılmış. T’den başla, eşini tam karşısına yaz.'],'Evet: T→A, A→T, C→G.'),
 [a('Parmağını ilk harfe koy, eşini yaz. Sonra ikinciye geç. Hepsini bir anda yazmaya çalışma.',mer('CGA','G??'))],
 q('C G A zincirinin karşısındaki zincir hangisidir?',['G C T','C G A','G C A'],0,['Bu aynı zincirin kopyası. Eşlerini yaz.','İlk ikisi doğru. A’nın karşısına A değil, eşi gelir.'],'Evet: C→G, G→C, A→T.')),
P(D3,'Eşler eşit sayıdadır',[
 a('Her A’nın karşısında bir T var. O zaman DNA’nın tamamında **A sayısı T sayısına eşittir**.'),
 a('Her G’nin karşısında da bir C var. Yani **G sayısı C sayısına eşittir**.',mer('AAGCT','TTCGA')),
 b('Şekildeki bütün harfleri, iki zincirde birden sayalım.','A: 3 tane, T: 3 tane','G: 2 tane, C: 2 tane','toplam 3 + 3 + 2 + 2 = 10'),
 b('Birlikte: 100 nükleotitlik DNA’da 30 A var. G kaç tane?','T de 30','A ve T toplamı 60','kalan 100 − 60 = 40','G ile C eşit: 40 ÷ 2 = 20'),
 a('Dikkat: Eşitlik **iki zincirin toplamı** için geçerli. Tek bir zincirde A ile T eşit olmayabilir.')],
 q('Bir DNA’da 12 adenin, 8 guanin var. Toplam kaç nükleotit vardır?',['20','40','32'],1,['Yalnız A ve G toplanmış. T ve C de var, onların sayısını eşlerinden bul.','Eşlerden birinin sayısı eksik kalmış. A, T, G, C sayılarını tek tek yaz.'],'Evet: 12 + 12 + 8 + 8 = 40.'),
 [a('Eldivenleri düşün. 12 sol tekin varsa 12 sağ tek vardır. 8 mavi solun varsa 8 mavi sağın vardır. Hepsini topla.')],
 q('Bir DNA’da 15 sitozin var. Hangisi kesindir?',['15 adenin var.','15 timin var.','15 guanin var.'],2,['Adenin sitozinin eşi değil. Sayısı hakkında bilgi yok.','Timin sitozinin eşi değil. Sayısı hakkında bilgi yok.'],'Evet: sitozinin eşi guanindir.')),
P(D3,'Dört harfle bunca farklı canlı',[
 a('İnsanda, kedide, buğdayda DNA var. Hepsinde aynı dört nükleotit var. Peki neden bu kadar farklılar?'),
 a('Alfabeyi düşün. “KAL” ile “LAK” aynı harflerle yazılır ama aynı şey değildir. Farkı yaratan **harflerin sırasıdır**.'),
 a('DNA’da da farkı nükleotitlerin **sayısı ve dizilişi** yaratır. Çeşit hep dörttür.',tb([['Canlı','DNA zincirinden parça'],['1. canlı','A T G C'],['2. canlı','G C T A']],(100,170),14)),
 a('Nükleotitlerin bu dizilişi canlıya özgü bir şifre gibidir. Buna **genetik kod** ya da genetik şifre denir.'),
 b('İki insanı karşılaştıralım.','nükleotit çeşidi: aynı, dört','kromozom sayısı: çoğunlukla aynı, 46','nükleotit dizilişi: farklı'),
 a('Bir istisna var: **tek yumurta ikizleri**. Onların dizilişi neredeyse aynıdır.')],
 q('Kedi ile köpeğin DNA’sında hangisi aynıdır?',['nükleotitlerin dizilişi','nükleotit çeşitleri','genlerin tamamı'],1,['Diziliş aynı olsaydı aynı canlı olurlardı. Harfleri düşün, sırayı değil.','Genler dizilişe bağlıdır. Bütün canlılarda ortak olan harfleri düşün.'],'Evet: hepsinde A, T, G, C var.'),
 [a('Aynı dört renk boncuktan iki kolye yap. Renkler aynı, dizilişleri farklı. İki farklı kolye çıkar.')],
 q('İnsanların birbirinden farklı olmasında hangisi etkilidir?',['DNA’daki şekerin farklı olması','bazılarında DNA olmaması','nükleotit dizilişinin farklı olması'],2,['Şeker bütün nükleotitlerde aynıdır: deoksiriboz.','Her insanın hücrelerinde DNA vardır.'],'Evet: ikizler dışında diziliş kişiden kişiye değişir.')),
P(D4,'DNA neden kopyalanır?',[
 a('Dizindeki yara nasıl kapanır? Hücreler bölünür, yeni hücreler oluşur. Büyürken de böyle olur.'),
 a('Bir hücre ikiye bölününce iki hücre çıkar. İkisinin de yönetim bilgisine ihtiyacı var.'),
 a('Bu yüzden hücre bölünmeden **önce** DNA kendinin aynısını yapar. Buna DNA’nın **kendini eşlemesi** denir.',akis(['1 hücre, DNA’sı 1 takım','DNA kendini eşler: 2 takım','hücre bölünür: 2 hücre,\nher birinde 1 takım'],230)),
 b('Sırayı aklında tut.','önce DNA eşlenir','sonra hücre bölünür','iki hücrede de aynı bilgi olur')],
 q('DNA kendini ne zaman eşler?',['hücre bölünmesinden önce','hücre öldükten sonra','yalnız doğumdan önce'],0,['Ölen hücrenin bilgi aktaracağı yeni hücre yoktur.','Yaran şimdi de kapanıyor. Hücreler hayat boyu bölünür.'],'Evet: önce kopya, sonra bölünme.'),
 [a('Bir defteri iki kardeşe vereceksin. Ortadan yırtarsan ikisinde de yarım bilgi kalır. Önce fotokopi çekersin, sonra dağıtırsın.')],
 q('DNA eşlenmeseydi ne olurdu?',['Yeni hücrelerde bilgi eksik kalırdı.','Hücreler daha hızlı büyürdü.','Hiçbir şey değişmezdi.'],0,['Bilgi eksikken hücre düzgün çalışamaz. Yırtılan defteri düşün.','Tek takım bilgi iki hücreye yetmez.'],'Evet: her hücreye tam bilgi gerekir.')),
P(D4,'Eşlenme adım adım',[
 a('Karşı zinciri yazmayı biliyorsun. DNA da kendini aynen bu kuralla kopyalar.'),
 a('**1.** İki zincir, fermuar gibi bir uçtan açılmaya başlar.',fermuar()),
 a('**2.** Çekirdekte serbest dolaşan nükleotitler gelir. Açılan bazların karşısına eşleri yerleşir: A’ya T, G’ye C.'),
 a('**3.** İş bitince bir DNA’dan **iki DNA** oluşur. İkisi de başlangıçtakinin aynısıdır.',esles()),
 b('Üç sözcükle hatırla.','açıl','eşini bul','iki DNA ol')],
 q('Eşlenme başlarken ilk ne olur?',['Yeni nükleotitler bağlanır.','İki zincir birbirinden ayrılmaya başlar.','Hücre ikiye bölünür.'],1,['Fermuar kapalıyken yeni diş takamazsın. Önce ne olmalı?','Hücre bölünmesi eşlenmeden sonradır.'],'Evet: önce fermuar açılır.'),
 [a('Kapalı fermuarı aç. Elinde iki yarım kaldı. Her yarıma eksik dişlerini tak. Şimdi iki tam fermuarın var.')],
 q('Açılan zincirde A var. Karşısına hangi nükleotit gelir?',['adenin','guanin','timin'],2,['Baz kendisiyle eşleşmez. A ile T, G ile C.','Guanin sitozinin eşidir.'],'Evet: A’nın eşi T.')),
P(D4,'Yeni DNA: yarısı eski, yarısı yeni',[
 a('Eski DNA’nın iki zinciri ayrılmıştı. Her biri kendine **yeni** bir eş zincir yaptı.'),
 a('O zaman oluşan her DNA’da **bir eski, bir yeni zincir** vardır. Biri tamamen eski, öteki tamamen yeni değildir.',esles()),
 b('Birlikte sayalım: DNA 20 nükleotitli olsun.','her zincirde 10 nükleotit','iki eski zincir, iki yeni zincir ister','ortamdan 10 + 10 = 20 nükleotit alınır'),
 a('Yani eşlenirken DNA’daki nükleotit sayısı **kadar** yeni nükleotit gerekir. Bu yüzden ortamdaki serbest nükleotitler azalır.')],
 q('Eşlenme sonunda oluşan iki DNA için hangisi doğrudur?',['Biri eski, biri yenidir.','İkisinde de bir eski, bir yeni zincir vardır.','İkisi de tamamen yenidir.'],1,['Eski zincirler birlikte kalmaz, birbirinden ayrılır. Şekle tekrar bak.','Eski zincirler yok olmaz. Kalıp olarak kullanılır.'],'Evet: her DNA’nın bir zinciri eskidir.'),
 [a('Bir çift eldivenin tekleri ayrı düşsün. Her tek için yeni bir eş ör. İki çift olur: her çiftte bir eski, bir yeni tek.')],
 q('30 nükleotitlik DNA kendini bir kez eşliyor. Ortamdan kaç nükleotit alınır?',['30','15','60'],0,['15, bir zincirdeki sayı. Yeni zincirlerin ikisini de say.','60, sondaki iki DNA’nın toplamı. Bunun 30’u zaten vardı.'],'Evet: 15 + 15 = 30 yeni nükleotit.')),
P(D4,'Bir parça koparsa ne olur?',[
 a('DNA bazen zarar görür. Bir zincirden bir nükleotit kopabilir.',mer('ATGCA','TA GT',adlar=('sağlam zincir','eksik zincir'))),
 a('Hücre bunu çoğunlukla **onarabilir**. Çünkü karşı zincir sağlam. Karşıdaki harf, eksik olanı söyler.'),
 b('Birlikte onaralım.','eksik yerin karşısında G var','G’nin eşi C','oraya C gelir'),
 a('Ama karşılıklı iki nükleotit birden koparsa bakılacak kopya kalmaz. Bu hasar **onarılamaz**.',mer('AT CA','TA GT',adlar=('eksik','eksik'))),
 a('Demek ki önemli olan hasarın **karşılıklı** olup olmadığıdır. Farklı yerlerdeki eksikler ayrı ayrı onarılabilir.')],
 q('DNA’daki hangi hasar onarılabilir?',['karşılıklı iki nükleotidin kopması','tek zincirde bir nükleotidin kopması','karşılıklı üç çiftin kopması'],1,['Karşısı da yoksa neyin eksik olduğunu gösteren kalmaz.','Üç yerde de karşılıklı kopma var. Bakılacak sağlam harf kalmıyor.'],'Evet: karşı zincir eksik harfi söyler.'),
 [a('Yapbozda bir parça kayıp. Yanındaki parçalar duruyorsa şeklini anlarsın. Karşılıklı iki parça gidince ne olduğunu bilemezsin.')],
 q('Eksik nükleotidin karşısında timin duruyor. Boşluğa ne gelmeli?',['adenin','timin','sitozin'],0,['Baz kendisiyle eşleşmez.','Sitozinin eşi guanindir. Timinin eşini düşün.'],'Evet: T’nin eşi A.')),
P(D5,'Model kuran öğrenciler',[
 a('Sınavda DNA çoğunlukla bir **modelle** sorulur. Boncuk, düğme, kâğıt parçaları nükleotidin yerine geçer. Birlikte çözelim.'),
 a('Soru: Selin 10 nükleotitlik iki zincirli DNA modeli yapıyor. Modelde 3 adenin var. Kaç guanin gerekir?',tb([['Parça','Neyin yerine'],['pembe düğme','fosfat'],['beyaz düğme','şeker'],['renkli kâğıt','organik baz']],(130,130),13)),
 b('Harfleri yazarak başla.','A = 3, o hâlde T = 3','3 + 3 = 6','kalan 10 − 6 = 4','G ile C eşit: 4 ÷ 2 = 2'),
 b('Selin’e kaç pembe düğme gerekir?','pembe düğme fosfat demek','nükleotit sayısı 10','fosfat da 10: 10 pembe düğme')],
 q('16 nükleotitlik modelde 5 timin var. Kaç sitozin vardır?',['3','5','6'],0,['5, timin ve adeninin sayısıdır. Kalanı bul, ikiye böl.','6, sitozin ve guaninin toplamıdır. İkisi eşit.'],'Evet: 16 − 10 = 6, 6 ÷ 2 = 3.'),
 [b('Dört kutu çiz, sırayla doldur.','T = 5, eşi A = 5','ikisi 10 eder','16’dan 10 çıkar: 6','6’yı G ve C paylaşır')],
 q('Bir modelde 14 nükleotit var. Kaç şeker parçası kullanılmıştır?',['7','14','28'],1,['7, bir zincirdeki sayı. İki zincirin toplamı soruluyor.','Her nükleotitte iki değil, bir şeker var.'],'Evet: her nükleotitte bir şeker.')),
P(D5,'Soruya nereden başlarım?',[
 a('DNA sorusu görünce önce kendine şunu sor: **Soru neyi istiyor?** Dört tür var.',tb([['Soruda ne var?','Ne yaparsın?'],['yapılar','“hangisi hangisinin\niçinde” diye sor'],['harfler','A ile T, G ile C yaz'],['sayılar','eşleri eşitle,\nkalanı ikiye böl'],['eşlenme','bir eski, bir yeni\nzincir çiz']],(120,170),13)),
 b('Birlikte: “Bir zincir A A G T. Bütün molekülde kaç timin var?”','karşı zincir: T T C A','üstte timin: 1','altta timin: 2','toplam 3'),
 a('Tuzak burada: yalnız verilen zinciri sayarsan 1 bulursun. **“Molekülde”** diyorsa iki zinciri de say.'),
 a('Bir de şu sözlere dikkat et: “kesinlikle”, “sayısı”, “çeşidi”, “dizilişi”. Çeşit hep dört, sayı ve diziliş değişir.')],
 q('Bir zinciri G G A T olan DNA’nın tamamında kaç guanin vardır?',['3','4','2'],2,['Karşı zinciri yaz: C C T A. Orada guanin yok.','4, guanin ile sitozinin toplamı. Yalnız guanin soruluyor.'],'Evet: üstte 2, altta hiç yok.'),
 [a('Önce karşı zinciri yaz, sonra istenen harfin altını çiz, sonra say.',mer('GGAT','CCTA'))],
 q('Bir zinciri C A C G olan DNA’nın tamamında kaç guanin vardır?',['1','3','2'],1,['Yalnız verilen zincir sayılmış. Karşı zinciri de yaz: G T G C.','Karşı zincirdeki iki guanine, üstteki guanini de ekle.'],'Evet: üstte 1, altta 2.')),
]

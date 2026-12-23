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
def sunger(it,h=128,der=None):
    # der: her cismin görünen derinliği (eğik çizim); taban alanı böyle anlaşılır
    # it: (genişlik, yükseklik, çökme, etiket, üst yazı)
    n=len(it);w=312/n;o=[];y=70;d='M4 70'
    for i,(a_,b_,c_,e,u) in enumerate(it):
        cx=4+(i+.5)*w
        if der:
            k=der[i];x1,x2,u1,u2=cx-a_/2,cx+a_/2,y+c_-b_,y+c_;o+=[f"<path class='c-dolu' d='M{x1:.1f} {u1} L{x1+k:.1f} {u1-k} L{x2+k:.1f} {u1-k} L{x2:.1f} {u1} Z'/>",f"<path class='c-dolu3' d='M{x2:.1f} {u1} L{x2+k:.1f} {u1-k} L{x2+k:.1f} {u2-k} L{x2:.1f} {u2} Z'/>"]
        o.append(R(cx-a_/2,y+c_-b_,a_,b_,'c-dolu',0));d+=f' L{cx-a_/2:.1f} 70 L{cx-a_/2:.1f} {70+c_} L{cx+a_/2:.1f} {70+c_} L{cx+a_/2:.1f} 70'
        if u:o.append(T(cx,y+c_-b_/2+5,u,12))
        o.append(T(cx,h-8,e,12))
    o.append(f"<path class='c-dolu2' d='{d} L316 70 L316 106 L4 106 Z'/>");return S(h,*o)
def kap(x,y,w,h,dol,nk=(),c='c-dolu'):
    # nk: (dx, derinlik, ad)
    o=[f"<rect class='{c}' x='{x}' y='{y+h-dol}' width='{w}' height='{dol}'/>",f"<path class='c-cizgi' d='M{x} {y} L{x} {y+h} L{x+w} {y+h} L{x+w} {y}'/>"]
    for dx,de,ad in nk:o+=[C(x+dx,y+h-dol+de,3,'c-cizgi'),T(x+dx+7,y+h-dol+de+5,ad,13,a='start')]
    return ''.join(o)
def uckap(ad=('K','L','M'),alt=None):
    # aynı yükseklikte sıvı, farklı biçimli üç kap; taban genişliği eşit
    y0,y1,yt=20,34,110;o=[]
    for cx,u in((56,0),(160,34),(264,-14)):
        g=30;ust=g+u;k=(yt-y1)/(yt-y0);um=g+u*k
        o+=[f"<path class='c-dolu' d='M{cx-um:.1f} {y1} L{cx-g} {yt} L{cx+g} {yt} L{cx+um:.1f} {y1} Z'/>",f"<path class='c-cizgi' d='M{cx-ust} {y0} L{cx-g} {yt} L{cx+g} {yt} L{cx+ust} {y0}'/>",C(cx,yt-7,3,'c-cizgi')]
    for cx,t in zip((56,160,264),ad):o+=[T(cx+8,yt-3,t,13,a='start')]
    o.append(L(4,34,316,34,'c-ince'));o.append(T(160,130,alt or 'su yüksekliği eşit',12));return S(136,*o)
def hidro(k='küçük piston',b_='büyük piston'):
    return S(150,"<path class='c-dolu' d='M50 60 L50 126 L280 126 L280 60 L180 60 L180 100 L80 100 L80 60 Z'/>",R(50,50,30,10,'c-dolu3',0),R(180,50,100,10,'c-dolu3',0),L(50,30,50,60),L(80,30,80,60),L(180,30,180,60),L(280,30,280,60),OK(65,14,65,46),OK(230,46,230,14),T(74,16,k,12,a='start'),T(240,26,b_,12,a='start'),T(130,117,'sıvı',12),T(160,144,'itme küçük pistondan, kaldırma büyük pistondan',12))
def baro(h=76,et=True):
    return S(176,f"<path class='c-dolu' d='M90 130 L230 130 L230 158 L90 158 Z'/>",R(150,46,20,96,'c-dolu',0),L(90,112,90,158),L(90,158,230,158),L(230,158,230,112),"<path class='c-cizgi' d='M150 142 L150 14 L170 14 L170 142'/>",OK(112,92,112,126),OK(208,92,208,126),L(182,46,204,46,'c-ince'),L(196,48,196,128,'c-ince'),T(210,74,f'{h} cm' if h else 'h',14,a='start'),T(178,34,'boşluk',12,a='start'),L(160,30,175,30,'c-ince'),T(78,96,'hava iter',12,a='end'),T(120,150,'cıva',12))
def siringa(it):
    o=[];n=len(it)
    for i,(d,e) in enumerate(it):
        y=8+i*46;o+=[R(70,y,180,26,'c-cizgi',0),R(70,y,d,26,'c-dolu',0),R(70+d,y,8,26,'c-dolu3',0),L(78+d,y+13,290,y+13),L(290,y+4,290,y+22),R(58,y+8,12,10,'c-dolu2',0),T(8,y+18,e,13,a='start')]
    o.append(T(64,8+n*46,'ucu kapalı',12));return S(n*46+14,*o)
def kup(gr):
    # gr: (ad, [alt sıra adedi, üst sıra adedi...])
    o=[L(4,92,316,92)];w=312/len(gr);k=26
    for i,(ad,s) in enumerate(gr):
        cx=4+(i+.5)*w
        for j,m in enumerate(s):
            for t in range(m):o.append(R(cx-m*k/2+t*k,92-(j+1)*k,k,k,'c-dolu',0))
        o.append(T(cx,112,ad,13))
    return S(118,*o)
def GR2(xs,A,B_,mx,st,lab,ea,eb,alt):
    X0,Y0,H=46,160,124;Y=lambda v:Y0-v/mx*H;X=lambda v:X0+v/xs[-1]*220;o=[T(6,16,lab,12,a='start')];v=0
    while v<=mx:o+=[L(X0,Y(v),290,Y(v),'c-ince'),T(X0-6,Y(v)+4,v,12,a='end')];v+=st
    o+=[L(X0,30,X0,Y0),L(X0,Y0,290,Y0),T(168,196,alt,12)]
    for x in xs:o.append(T(X(x),Y0+17,x,12))
    for ys,e,c in((A,ea,'c-vurgu'),(B_,eb,'c-cizgi')):
        o.append(f"<polyline class='{c}' points='"+' '.join(f'{X(x):.1f},{Y(y):.1f}' for x,y in zip(xs,ys))+"'/>");o.append(T(X(xs[-1])+8,Y(ys[-1])+5,e,14,a='start'))
    return S(202,*o)
def sise():
    o=[kap(120,14,70,116,104),T(154,150,'delikli şişe',12)]
    for y,e in((50,'zayıf'),(80,'orta'),(112,'güçlü')):o+=[C(190,y,2.5,'c-cizgi'),OK(193,y,193+(y-26)*.62,y,h=6),T(256,y+4,e,12,a='start')]
    return S(156,*o)
def kare2(n,m,F):
    b_=30;x=160-n*b_/2;return S(m*b_+66,*[OK(x+(i+.5)*b_,24,x+(i+.5)*b_,40,h=5) for i in range(n)],T(160,15,f'toplam kuvvet: {F} N',13),*[R(x+i*b_,44+j*b_,b_,b_,'c-dolu',0) for i in range(n) for j in range(m)],T(160,m*b_+61,f'{n*m} eş kare',13))
B1_,B2_,B3_,B4_,B5_='Basınç ne demek?','Katıların basıncı','Sıvıların basıncı','Gazların basıncı','Hepsi birlikte'
parca=[
P(B1_,'Karda neden batarız?',[
 a('Taze karda botla yürürsen ayağın gömülür. Ayağına geniş kar ayakkabısı takarsan daha az batarsın.'),
 a('Ağırlığın değişmedi. Değişen tek şey, karın üstüne bastığın **alan**.',sunger([(34,40,20,'bot: dar taban',''),(96,30,6,'kar ayakkabısı: geniş','')])),
 a('Demek ki bir şeyin yüzeye etkisi yalnız ağırlığa bağlı değil. Ağırlığın **ne kadar alana yayıldığı** da önemli.'),
 a('İşte bu etkiye **basınç** diyeceğiz. Önce içindeki iki parçayı, kuvveti ve alanı, ayrı ayrı tanıyalım.')],
 q('Aynı kişi hangi durumda kara daha az batar?',['Tek ayak üstünde durunca','Geniş kar ayakkabısı giyince','İnce topuklu ayakkabı giyince'],1,['Tek ayakta basılan alan yarıya iner, batma artar.','İnce topuk çok dar bir alana basar, daha çok batar.'],'Evet: alan genişledi, ağırlık yayıldı.'),
 [a('Parmağının ucuyla ve avucunun içiyle aynı kuvvette hamura bastır. Parmak derin iz bırakır, avuç sığ iz bırakır.')],
 q('Aynı kuvvetle hamura bastırınca hangisi daha derin iz bırakır?',['Avuç içi','Düz bir tabak','Parmak ucu'],2,['Avuç geniştir, kuvvet yayılır.','Tabak çok geniş; kuvvet iyice yayılır.'],'Evet: en dar alan parmak ucu.')),
P(B1_,'İki parça: kuvvet ve alan',[
 a('**Kuvvet**, itme ya da çekmedir. Birimi **newton**, kısaca **N**. 100 gramlık bir cismin ağırlığı yaklaşık 1 N’dur.'),
 a('**Ağırlık** da bir kuvvettir: Dünya’nın cismi aşağı çekmesi. Masada duran kitap, ağırlığı kadar masayı aşağı iter.'),
 a('**Yüzey alanı**, basılan yerin kaç eş kareden oluştuğudur. Birimi metrekare, m². Küçük yüzeylerde santimetrekare, cm² de kullanılır.',kare2(4,2,24)),
 b('Birlikte alan bulalım. Taban 4 kareye 2 kare.','Bir sırada 4 kare var','2 sıra var','4 × 2 = 8 kare')],
 q('Taban ayrıtları 3 cm ve 5 cm olan bir kutunun taban alanı kaç cm²dir?',['15','8','30'],0,['3 ile 5 toplanınca 8 çıkar. Kareleri saymak için sıra sayısıyla çarpılır.','30, alanın iki katı. Tek tabanı bul: 3 sıra, her sırada 5 kare.'],'Evet: 3 × 5 = 15 kare.'),
 [a('Kareli defterde 3’e 5’lik bir dikdörtgen boya ve içindeki kareleri say.',S(100,*[R(85+i*30,6+j*30,30,30,'c-dolu',0) for i in range(5) for j in range(3)]))],
 q('Bir cismin ağırlığı ne tür bir büyüklüktür?',['Alan','Kuvvet','Uzunluk'],1,['Alan, basılan yerin büyüklüğüdür; cm² ile ölçülür.','Uzunluk cm ya da m ile ölçülür. Ağırlık newton ile.'],'Evet: ağırlık bir kuvvettir, birimi newton.')),
P(B1_,'Basınç: bir kareye düşen kuvvet',[
 a('24 N’luk bir kutu 8 kareye oturuyor. Her kareye ne kadar kuvvet düşer? Paylaştıralım.',kare2(4,2,24)),
 b('Birlikte:','Toplam kuvvet 24 N','8 kare paylaşıyor','24 ÷ 8 = 3','Her kareye 3 N düşer'),
 a('Birim yüzeye (bir kareye) **dik olarak** etki eden kuvvete **basınç** denir.'),
 a('Demek ki: **basınç = dik kuvvet ÷ yüzey alanı**'),
 a('Alan m² ile yazılınca basıncın birimi N/m² olur. Bunun özel adı **pascal**, kısaca **Pa**: 1 Pa = 1 N/m².'),
 a('Dikkat: basınç kuvvetle aynı şey değildir. Aynı 24 N, 2 kareye düşse basınç 12 olurdu.')],
 q('40 N ağırlığındaki kutu 5 m² alana oturuyor. Basınç kaç pascaldır?',['200','35','8'],2,['Çarpılınca 200 çıkar; oysa kuvvet kareler arasında paylaşılıyor.','Çıkarılınca 35 çıkar. Paylaştırmak için bölme yapılır.'],'Evet: 40 ÷ 5 = 8 Pa.'),
 [a('24 cevizi 8 çocuğa eşit dağıtırsan her birine 3 düşer. Ceviz kuvvet, çocuk kare, payına düşen basınç.')],
 q('30 N kuvvet 10 m² yüzeye dik etki ediyor. Basınç kaç pascaldır?',['3','20','300'],0,['20, farkıdır. Kuvveti alana paylaştır.','300, çarpımıdır. Kareler kuvveti paylaşır, bölme gerekir.'],'Evet: 30 ÷ 10 = 3 Pa.')),
P(B2_,'Ağırlık artarsa basınç artar',[
 a('Yumuşak bir süngere bir tuğla koy, biraz çöker. Üstüne aynısından bir tane daha koy, daha çok çöker.',sunger([(70,24,8,'1 tuğla',''),(70,48,20,'2 tuğla üst üste','')])),
 a('Taban alanı aynı kaldı. **Ağırlık arttı, basınç arttı.** Süngerin çökmesi basıncın büyüklüğünü gözle gösterir.'),
 b('Sayıyla bakalım. Tuğla 20 N, tabanı 2 kare.','1 tuğla: 20 ÷ 2 = 10','2 tuğla: 40 ÷ 2 = 20','Ağırlık 2 katı, basınç 2 katı'),
 a('Kural: Yüzey alanı aynıysa ağırlık artınca basınç da artar.')],
 q('Boş bir bavulun içine kitap dolduruluyor. Yere yaptığı basınç nasıl değişir?',['Azalır','Artar','Değişmez'],1,['Azalması için ağırlık azalmalı ya da taban genişlemeliydi.','Taban aynı ama ağırlık arttı; basınç aynı kalmaz.'],'Evet: taban aynı, ağırlık arttı.'),
 [a('Sırtında çantan yokken ve doluyken ıslak kumda yürüdüğünü düşün. Çanta doluyken izlerin daha derin olur. Ayakkabın aynı, ağırlığın fazla.')],
 q('Bir masanın üstündeki eşyalar kaldırılıyor. Ayakların yere yaptığı basınç için ne denir?',['Artar','Değişmez','Azalır'],2,['Artması için yük eklenmesi gerekirdi.','Yük azaldı; ayakların alanı aynı kaldı.'],'Evet: ağırlık azalınca basınç azalır.')),
P(B2_,'Alan küçülürse basınç artar',[
 a('Şimdi tek bir tuğla alalım. Onu üç türlü koyabiliriz: yatık, yan, dik. Ağırlığı hiç değişmez.',sunger([(60,15,6,'yatık',''),(60,30,12,'yan',''),(30,60,24,'dik','')],der=(16,8,8))),
 a('En çok **dik** duran çöktü. Çünkü aynı ağırlık en dar tabana sıkıştı.'),
 b('Sayıyla: tuğla 24 N.','Yatık, taban 8 kare: 24 ÷ 8 = 3','Yan, taban 4 kare: 24 ÷ 4 = 6','Dik, taban 2 kare: 24 ÷ 2 = 12'),
 a('Kural: Ağırlık aynıysa **alan küçüldükçe basınç artar**. Alan yarıya inerse basınç 2 katına çıkar.'),
 a('Bu deneyde bağımsız değişken yüzey alanı, bağımlı değişken basınçtır. Ağırlık aynı tutulmuştur.')],
 q('Bir kitap yatık dururken dik konuma getirilirse ne olur?',['Basıncı artar','Ağırlığı artar','Basıncı azalır'],0,['Kitap aynı kitap; ağırlığı değişmez.','Azalması için taban genişlemeliydi. Dik durunca taban daralır.'],'Evet: taban küçüldü, basınç arttı.'),
 [a('Aynı pastayı 8 kişi yerine 2 kişi paylaşırsa kişi başına düşen dilim büyür. Kare azalınca kareye düşen kuvvet de böyle büyür.')],
 q('Aynı cismin üç konumundan hangisinde basınç en küçüktür?',['Tabanı en dar olanda','Tabanı en geniş olanda','En yüksek duranda'],1,['Dar tabanda kuvvet sıkışır, basınç büyür.','En yüksek duran çoğu zaman en dar tabanlıdır; basıncı büyük olur.'],'Evet: geniş taban kuvveti yayar.')),
P(B2_,'İkisi birden değişirse: böl ve bak',[
 a('Bazen hem ağırlık hem alan değişir. O zaman tahmin etme, **böl**.',TB([['Cisim','Ağırlık (N)','Alan (m²)','Basınç'],['K','60','3','?'],['L','80','8','?'],['M','40','2','?']],(60,86,80,70))),
 b('Birlikte bölelim.','K: 60 ÷ 3 = 20','L: 80 ÷ 8 = 10','M: 40 ÷ 2 = 20'),
 a('En ağır olan L ama basıncı en küçük. K ile M’nin ağırlıkları farklı ama basınçları eşit.'),
 a('Sık sorulan bir durum: düzgün bir tahta takozu **dikine** ortadan ikiye kesip yarısını alırsak ne olur?',S(104,R(30,20,100,56,'c-dolu',0),L(80,8,80,88,'c-vurgu'),R(220,20,50,56,'c-dolu',0),OK(146,48,204,48),T(80,102,'bütün',12),T(245,102,'yarısı',12))),
 b('24 N’luk takozun tabanı 8 kare olsun.','Bütün: 24 ÷ 8 = 3','Yarısı: 12 N, 4 kare','12 ÷ 4 = 3, basınç değişmedi'),
 a('Ama **yatay** kesip üst yarıyı alırsak taban aynı kalır, ağırlık yarıya iner; basınç da yarıya iner.')],
 q('K: 50 N, 5 m². L: 90 N, 10 m². Hangisi doğru?',['L’nin basıncı büyüktür','Basınçları eşittir','K’nin basıncı büyüktür'],2,['L daha ağır ama ağırlığı daha geniş alana yayılıyor. İkisini de böl.','Eşitlik için bölümler aynı çıkmalı. 50 ÷ 5 ve 90 ÷ 10’u karşılaştır.'],'Evet: K 10, L 9.'),
 [b('Kısa yöntem: iki satır yaz.','kuvvet ÷ alan','Çıkan sayıları yan yana koy','Büyük sayı, büyük basınç')],
 q('Düzgün bir tahta takoz dikine iki eş parçaya bölünüp biri kaldırılıyor. Kalanın basıncı nasıl olur?',['Değişmez','Yarıya iner','İki katına çıkar'],0,['Ağırlık yarıya iner ama taban da yarıya iner.','Taban yarıya iner ama ağırlık da yarıya iner.'],'Evet: ikisi de yarıya indi, bölüm aynı.')),
P(B2_,'Günlük hayatta: artır ya da azalt',[
 a('Bazen basıncın **büyük** olmasını isteriz. Kesmek ve delmek için uçları inceltiriz: bıçak bilemek, iğnenin sivri ucu, krampon dişleri, çivinin ucu.'),
 a('Bazen **küçük** olmasını isteriz. Batmamak, zarar vermemek için yüzeyi genişletiriz.'),
 a('İkisini ayıralım.',TB([['Basıncı artıran','Basıncı azaltan'],['bıçağı bilemek','geniş traktör lastiği'],['sivri iğne ucu','kar ayakkabısı'],['krampon dişleri','geniş çanta askısı'],['zincir takmak','iş makinesi paleti']],(145,160))),
 a('Hayvanlarda da var: devenin geniş ayağı kuma batmayı azaltır. Ağaçkakanın sivri gagası ağacı deler.'),
 a('Hepsinde yol aynı: ağırlık aynı kalır, **yüzey alanı** değiştirilir.')],
 q('Hangisinde amaç basıncı artırmaktır?',['Kamyona çok sayıda lastik takmak','Baltanın ağzını bilemek','Ağır dolabın altına geniş tabla koymak'],1,['Lastik arttıkça yere değen alan büyür, basınç azalır.','Tabla alanı genişletir; zemini korumak için basınç azaltılır.'],'Evet: ağız incelir, alan küçülür, basınç artar.'),
 [a('Kendine sor: “Batsın mı, batmasın mı?” Batsın, kessin istiyorsan sivrilt. Batmasın istiyorsan genişlet.')],
 q('Sırt çantasının askıları neden geniş yapılır?',['Çantayı hafifletmek için','Omuzdaki basıncı artırmak için','Omuzdaki basıncı azaltmak için'],2,['Askı genişleyince çantanın ağırlığı değişmez.','Artarsa omuz acır; istenen bunun tersi.'],'Evet: ağırlık geniş alana yayılır.')),
P(B3_,'Sıvı da iter: derinlik',[
 a('Havuzda dibe daldıkça kulaklarında bir baskı duyarsın. Su sana her yandan basınç yapar.'),
 a('Sıvının ağırlığı vardır; bulunduğu kabın **tabanına da yan yüzlerine de** basınç uygular.'),
 a('Bir şişeyi üç yerinden delsek su en hızlı **en alttaki** delikten fışkırır.',sise()),
 a('Çünkü alttaki deliğin üstünde daha çok su vardır. Sıvı yüzeyinden aşağı doğru ölçülen uzaklığa **derinlik** denir.'),
 a('Kural: Aynı sıvıda **derinlik arttıkça basınç artar**. Aynı derinlikteki noktalarda basınç eşittir.'),
 a('Derinliği tabandan değil, **su yüzeyinden** ölç.',S(140,kap(90,8,140,110,96,((30,24,'K'),(80,24,'L'),(56,74,'M'))),T(160,136,'K = L, M daha büyük',13)))],
 q('Aynı su havuzunda 1 m, 2 m ve 3 m derinlikte üç nokta var. Basınç en çok nerededir?',['3 m derinlikte','1 m derinlikte','Üçünde de eşit'],0,['1 m’de üstteki su en azdır, basınç da en azdır.','Eşit olması için derinlikler eşit olmalıydı.'],'Evet: en derin yer.'),
 [a('Üst üste yatan minderleri düşün. En alttaki, üstündeki hepsinin ağırlığını taşır. Derindeki su da böyledir.')],
 q('Baraj duvarları neden aşağıya doğru kalınlaşır?',['Dipteki su daha soğuk olduğu için','Derinde su basıncı fazla olduğu için','Duvar daha güzel görünsün diye'],1,['Duvarın kalınlığını sıcaklık değil, suyun itmesi belirler.','Görünüş değil, dayanıklılık önemlidir.'],'Evet: derinlik arttıkça basınç artar.')),
P(B3_,'Hangi sıvı? Yoğunluk da önemli',[
 a('Aynı kutuya pamuk ya da kum doldur. Kum daha ağırdır, çünkü daha **yoğundur**. **Yoğunluk**, 1 cm³ maddenin kütlesidir.'),
 a('Sıvılar da farklıdır. Yaklaşık yoğunluklara bak.',TB([['Sıvı','Yoğunluk (g/cm³)'],['alkol','0,8'],['zeytinyağı','0,9'],['su','1'],['cıva','13,6']],(110,150))),
 a('Aynı derinlikte, **yoğunluğu büyük olan sıvının basıncı büyüktür**.'),
 b('İki eş kapta 20 cm yükseklikte sıvı olsun.','Birinde su, ötekinde alkol','Derinlik aynı','Su daha yoğun','Tabandaki basınç suda daha büyük'),
 a('Grafikte de aynı şeyi görürüz. Aynı derinliğe, örneğin 2 m’ye bak: **üstteki çizgi** daha yoğun sıvınındır. İki çizgi de derinlikle yükselir.',GR2([0,1,2,3],[0,12,24,36],[0,8,16,24],40,10,'Sıvı basıncı (birim)','A','B','Derinlik (m)')),
 a('Tuzlu su, tatlı sudan daha yoğundur. Bu yüzden aynı derinlikte denizdeki basınç göldekinden biraz fazladır.')],
 q('Eş kaplarda eşit yükseklikte alkol, su ve cıva var. Tabana en çok basınç yapan hangisidir?',['Alkol','Su','Cıva'],2,['Alkolün yoğunluğu tablodaki en küçük sayı.','Su alkolden yoğun ama tabloda daha büyüğü var.'],'Evet: derinlik aynı, en yoğunu cıva.'),
 [a('Aynı boyda iki minder yığını düşün: biri yünden, biri kumdan. Boyları eşit ama kum yığını altındakine daha çok basar.')],
 q('Yoğunluğun etkisini görmek isteyen biri neyi aynı tutmalıdır?',['Sıvının derinliğini','Sıvının cinsini','Hiçbir şeyi'],0,['Cins aynı olursa yoğunluk değişmez, etkisi görülemez.','Her şey değişirse farkın nedenini bilemezsin.'],'Evet: yalnız sıvının cinsi değişmeli.')),
P(B3_,'Kabın şekli ve su miktarı etkilemez',[
 a('Şimdi şaşırtan bir bilgi. Üç kap farklı şekilde. Hepsinde **su yüksekliği eşit**.',uckap()),
 a('L kabında daha çok su var. Yine de K, L ve M noktalarında **basınç eşittir**.'),
 a('Çünkü sıvı basıncını iki şey belirler: **derinlik** ve **sıvının yoğunluğu**. Kabın şekli ve sıvının miktarı belirlemez.'),
 b('Birlikte kontrol edelim.','Sıvı aynı mı? Evet, su','Derinlik aynı mı? Evet','Öyleyse basınç eşit'),
 a('Dikkat: Aynı kaba su eklersen basınç artar. Bunun nedeni miktar değil, **su yüksekliğinin artmasıdır**.')],
 q('Dar bir boruda 50 cm, geniş bir havuzda 20 cm su var. Tabandaki basınç nerede büyüktür?',['Havuzda','Boruda','İkisi eşit'],1,['Havuzda su çok ama derinlik az. Miktara değil derinliğe bak.','Derinlikler farklı: 50 cm ve 20 cm. Eşit olamaz.'],'Evet: derinlik 50 cm, basınç büyük.'),
 [a('Deneyebilirsin: Çaydanlığın gövdesi geniş, ağzı dardır. Yine de su ikisinde de aynı yükseklikte durur. Geniş taraf dar tarafı itip taşıramaz.')],
 q('Sıvı basıncını etkilemeyen hangisidir?',['Sıvının derinliği','Sıvının yoğunluğu','Kabın genişliği'],2,['Derinlik arttıkça basınç artıyordu.','Yoğun sıvı daha çok basınç yapıyordu.'],'Evet: kabın şekli ve genişliği etkilemez.')),
P(B3_,'Sıvı basıncı iletir: Pascal ilkesi',[
 a('Suyla dolu, birkaç yerinden delinmiş bir poşeti sık. Su bütün deliklerden fışkırır; yalnız sıktığın yerden değil.'),
 a('Kapalı kaptaki sıvıya bir yerden basınç uygularsan sıvı bunu **her yöne, aynı büyüklükte** iletir. Buna **Pascal ilkesi** denir.'),
 a('Bu sayede küçük kuvvetle ağır yük kaldırırız.',hidro()),
 b('Küçük piston 1 kare, büyük piston 10 kare olsun.','Küçüğe 5 N uygula: basınç 5','Aynı basınç büyük pistona gider','10 karenin her birine 5 N','Toplam 10 × 5 = 50 N'),
 a('Artan basınç değil, **kuvvettir**. Basınç iki tarafta aynı iletilir. Sıvı neredeyse hiç sıkışmaz, itmeyi olduğu gibi taşır. Hava ise kolay sıkışır; itmenin bir kısmı onu sıkıştırmaya gider.'),
 a('Hidrolik fren, araç kaldırma lifti, berber koltuğu, iş makinesi kolu ve su cenderesi böyle çalışır.')],
 q('Kapalı kaptaki sıvıya uygulanan basınç nasıl iletilir?',['Her yöne aynı büyüklükte','Yalnız aşağı doğru','Yalnız itilen yöne'],0,['Delikli poşette su yana da yukarı da fışkırıyordu.','Delikli poşeti düşün: su yalnız bir yönden çıkmıyordu.'],'Evet: her yöne ve aynen iletilir.'),
 [a('Bir halkada el ele duran kişiler gibi düşün. Biri elini sıkınca herkes sırayla aynı sıkışmayı duyar.')],
 q('Hangisi sıvıların basıncı iletmesiyle çalışır?',['Kar ayakkabısı','Hidrolik fren','Bıçak'],1,['Kar ayakkabısı katı basıncını azaltır.','Bıçak, dar yüzeyle katı basıncını artırır.'],'Evet: pedaldaki basıncı fren sıvısı iletir.')),
P(B4_,'Hava da iter: açık hava basıncı',[
 a('Hava boş gibi görünür ama ağırlığı vardır. Üstümüzde kilometrelerce kalınlıkta hava durur.'),
 a('Havanın yeryüzündeki her şeye yaptığı basınca **açık hava basıncı** ya da **atmosfer basıncı** denir. Her yönden etki eder.'),
 a('Ağzına kadar su dolu bardağa kâğıt kapatıp ters çevir: su dökülmez. Hava kâğıdı **alttan yukarı** iter.',S(136,f"<path class='c-dolu' d='M134 14 L186 14 L195 88 L125 88 Z'/>",L(122,91,198,91,'c-vurgu'),OK(145,124,145,97),OK(175,124,175,97),T(160,56,'su',14),T(208,95,'kâğıt',12,a='start'),T(190,122,'hava iter',12,a='start'))),
 a('Bunu neden fark etmeyiz? Vücudumuzun içindeki basınç, dışarıdaki basıncı dengeler.'),
 b('Pipetle ayran içerken ne olur?','Pipetteki havayı çekeriz','Pipetin içinde basınç azalır','Dışarıdaki hava ayranı yukarı iter')],
 q('Pipetle içerken sıvıyı yukarı çıkaran nedir?',['Pipetin sıvıyı emmesi','Sıvının hafiflemesi','Açık hava basıncının itmesi'],2,['Biz yalnız havayı azaltırız; sıvıyı iten dışarıdaki havadır.','Sıvının ağırlığı değişmez.'],'Evet: hava dışarıdan bastırır, sıvı yükselir.'),
 [a('Camdaki vantuzu düşün. Bastırınca içindeki hava çıkar. Dışarıdaki hava onu cama doğru iter ve tutar. Vantuz “çekmez”, hava “iter”.')],
 q('Vantuz cama neden yapışık kalır?',['Dışarıdaki hava basıncı onu ittiği için','Cam vantuzu çektiği için','İçine hava dolduğu için'],0,['Cam çekmez; itme dışarıdaki havadan gelir.','İçine hava dolarsa vantuz düşer.'],'Evet: içeride basınç az, dışarıda fazla.')),
P(B4_,'Açık hava basıncını ölçmek: Toriçelli',[
 a('Bilim insanı Toriçelli bir ucu kapalı uzun cam boruyu cıvayla doldurdu, ters çevirip cıva kabına daldırdı.'),
 a('Cıvanın bir kısmı indi ama hepsi boşalmadı. Deniz seviyesinde **76 cm** yükseklikte durdu.',baro()),
 a('Neden durdu? Kaptaki cıvaya bastıran hava, borudaki cıvayı yukarıda tutuyor.'),
 a('Demek ki açık hava basıncı, 76 cm cıvanın yaptığı basınca eşittir. Bu ölçüm deniz seviyesinde ve 0 °C’ta yapılmıştır.'),
 a('Boru kalın ya da ince olsa da yükseklik değişmez. Çünkü sıvı basıncı kabın genişliğine bağlı değildi.'),
 a('Cıva yerine su kullanılsaydı yükseklik çok daha fazla olurdu, yaklaşık 10 metre. Çünkü su cıvadan çok daha az yoğundur.'),
 a('Açık hava basıncını ölçen alete **barometre** denir.')],
 q('Toriçelli deneyi aynı yerde daha geniş boruyla yapılırsa cıva yüksekliği nasıl olur?',['Azalır','Değişmez','Artar'],1,['Boru genişledi diye hava basıncı azalmaz.','Boru genişledi diye hava basıncı artmaz.'],'Evet: borunun genişliği yüksekliği etkilemez.'),
 [a('Terazi gibi düşün. Bir kefede hava, öteki kefede cıva sütunu var. Hava değişmedikçe cıvanın yüksekliği de değişmez.')],
 q('Barometre neyi ölçer?',['Sıvının derinliğini','Havanın sıcaklığını','Açık hava basıncını'],2,['Barometrede sıvı kullanılabilir ama ölçülen havanın basıncıdır.','Sıcaklığı termometre ölçer.'],'Evet: açık hava basıncını ölçer.')),
P(B4_,'Yükseğe çıkınca basınç azalır',[
 a('Dağa çıktıkça üstümüzde kalan hava azalır. Bu yüzden **yükseklere çıkıldıkça açık hava basıncı azalır**.'),
 a('Aynı deney farklı yükseklikte yapılırsa cıva farklı durur.',TB([['Yer','Yükseklik','Cıva (yaklaşık)'],['deniz kıyısı','0 m','76 cm'],['yayla','1000 m','67 cm'],['dağ','2000 m','60 cm']],(96,86,120))),
 b('Tabloyu okuyalım.','Yükseklik arttı: 0, 1000, 2000','Cıva azaldı: 76, 67, 60','Demek ki basınç azaldı'),
 a('Yaylaya çıkarken kapalı cips paketi şişer. Dışarıdaki basınç azalır, içerideki hava paketi dışarı iter.'),
 a('Sıvıda derine **indikçe** basınç artıyordu, havada yükseğe **çıktıkça** azalıyor. İkisinde de neden aynı: üstte kalan madde.')],
 q('Barometre bir yerde 76, başka bir yerde 65 cm gösteriyor. Hangi yer daha yüksektedir?',['65 cm gösteren','76 cm gösteren','İkisi aynı yükseklikte'],0,['76 cm deniz seviyesindeki değerdir; orası alçaktır.','Yükseklikler aynı olsa değerler birbirine yakın olurdu.'],'Evet: basınç az, yer yüksek.'),
 [a('On katlı binada en alt katın üstünde dokuz kat vardır, en üst katın üstünde hiç yoktur. Deniz kıyısı en alt kat gibidir; üstünde en çok hava oradadır.')],
 q('Deniz kıyısından dağa götürülen kapalı bir paket neden şişer?',['İçindeki hava çoğaldığı için','Dışarıdaki basınç azaldığı için','Dağda hava daha ağır olduğu için'],1,['Paket kapalı; içine hava girmedi.','Dağda üstümüzdeki hava daha azdır.'],'Evet: dış basınç azalınca içerideki hava genişler.')),
P(B4_,'Kapalı kaptaki gaz: topun içi',[
 a('Bisiklet lastiğine hava bastıkça lastik sertleşir. İçerideki hava tanecikleri lastiğin çeperine **çarparak** basınç yapar.'),
 a('Kapalı kaptaki gaz, basıncı kabın **her yerine aynı büyüklükte** yapar.'),
 a('Ucu kapalı bir şırıngada pistonu it: gaz sıkışır, itmek zorlaşır.',siringa([(120,'önce'),(60,'sonra')])),
 b('Piston itilince:','Hava miktarı aynı','Hacim küçüldü','Tanecikler daha sık çarpar','Basınç arttı'),
 a('Basıncı artırmanın öteki yolu daha çok gaz doldurmaktır: lastik şişirmek gibi. Sabit hacimli kapta gazı ısıtmak da basıncı artırır.'),
 a('Bu yüzden deodorant gibi basınçlı kutular ateşe atılmaz, güneşte bırakılmaz; patlayabilir.')],
 q('Ucu kapalı şırıngada piston geri çekilirse içerideki havanın basıncı nasıl olur?',['Artar','Değişmez','Azalır'],2,['Artması için havanın sıkışması gerekir; burada yeri genişledi.','Hacim değişti; tanecikler daha seyrek çarpar.'],'Evet: hacim büyüdü, basınç azaldı.'),
 [a('Küçük bir odada koşan on çocuk duvara sık sık çarpar. Aynı on çocuk spor salonunda koşarsa duvara daha seyrek çarpar.')],
 q('Basketbol topuna hava basılınca neden sertleşir?',['İçerideki gaz basıncı arttığı için','Topun ağırlığı azaldığı için','Dışarıdaki hava azaldığı için'],0,['Hava eklenince ağırlık azalmaz, çok az artar.','Pompalamak dışarıdaki hava basıncını değiştirmez.'],'Evet: tanecik çoğaldı, çarpma arttı.')),
P(B5_,'Deneyde iki düzeneği karşılaştırmak',[
 a('Sınavda sana birkaç düzenek verilir ve “Şunun etkisini görmek için hangi ikisi?” diye sorulur.',TB([['Düzenek','Sıvı','Derinlik'],['1','su','10 cm'],['2','su','20 cm'],['3','alkol','20 cm']],(90,90,100))),
 b('**Derinliğin** etkisini istiyoruz.','Derinlik farklı olmalı','Sıvı aynı olmalı','1 ve 2: ikisi de su, 10 ve 20 cm'),
 b('**Yoğunluğun** etkisini istiyoruz.','Sıvı farklı olmalı','Derinlik aynı olmalı','2 ve 3: su ve alkol, ikisi de 20 cm'),
 a('1 ile 3 karşılaştırılmaz: hem sıvı hem derinlik farklı. Fark çıksa bile nedenini bilemeyiz.')],
 q('Tuğlayla yüzey alanının etkisi araştırılıyor. Hangi iki durum seçilmelidir?',['Bir tuğla yatık, iki tuğla yatık','Bir tuğla yatık, aynı tuğla dik','Bir tuğla yatık, iki tuğla dik'],1,['Burada alan aynı, ağırlık değişiyor; ağırlığın etkisi görülür.','Hem ağırlık hem alan değişti; nedeni ayıramazsın.'],'Evet: ağırlık aynı, yalnız alan değişti.'),
 [b('Kural kısa:','İstenen şey farklı','Geri kalan her şey aynı')],
 q('Aynı kapta aynı su, önce 10 cm sonra 30 cm yükseklikte. Hangi değişkenin etkisi görülür?',['Yoğunluk','Kabın şekli','Derinlik'],2,['İkisi de su; yoğunluk değişmedi.','Kap aynı; şekli değişmedi.'],'Evet: değişen yalnız derinlik.')),
P(B5_,'Hepsi birlikte: kap ters çevrilince',[
 a('Ağzı kapalı, tamamen su dolu bir kap önce geniş tabanı üzerinde, sonra dar tabanı üzerinde duruyor.',S(126,"<path class='c-dolu' d='M30 100 L130 100 L105 24 L55 24 Z'/>","<path class='c-dolu' d='M190 24 L290 24 L265 100 L215 100 Z'/>",L(4,101,316,101),T(80,118,'1. durum',12),T(240,118,'2. durum',12))),
 a('İki ayrı soru var. Biri **suyun** kabın tabanına yaptığı basınç. Öteki **kabın** masaya yaptığı basınç.'),
 b('Önce suyun basıncı: sıvı kuralı.','Sıvı aynı','Su yüksekliği aynı, kap tam dolu','Suyun tabana basıncı değişmez'),
 b('Sonra kabın masaya basıncı: katı kuralı.','Toplam ağırlık aynı','Masaya değen alan küçüldü','Masaya yapılan basınç artar'),
 b('Soruya nereden başlarım?','Basıncı yapan ne: katı, sıvı, gaz?','Katı: ağırlık ve alan','Sıvı: derinlik ve yoğunluk','Gaz: yükseklik ya da sıkışma')],
 q('2. durumdan 1. duruma dönülürse kabın masaya yaptığı basınç nasıl olur?',['Azalır','Artar','Değişmez'],0,['Artması için masaya değen alan küçülmeliydi. Bu kez büyüdü.','Ağırlık aynı ama alan değişti.'],'Evet: taban genişledi, basınç azaldı.'),
 [a('Katı mı, sıvı mı diye sor. Masaya basan şey kabın bütünüdür: katı kuralı. Kabın içine basan şey sudur: sıvı kuralı.')],
 q('Bir kaptaki suyun yarısı boşaltılıyor. Suyun tabana yaptığı basınç nasıl olur?',['Değişmez','Azalır','Artar'],1,['Su yüksekliği azaldı; basınç aynı kalmaz.','Artması için derinlik artmalıydı.'],'Evet: derinlik azaldı, basınç da azaldı.')),
]

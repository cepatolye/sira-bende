from ortak import *
from yapi import par,bol
A1,A2,A3,A4,A5='Tablo okumak','Grafik okumak','Doğru sonuç çıkarmak','Afiş, yönerge, takvim, saat','Kroki, resim ve sınav'
def tb(baslik,ust,sat,w,notlar=()):
    o=[];y=6;x0=(320-sum(w))/2
    if baslik:o.append(T(160,y+15,baslik,14));y+=24
    for r in ([ust] if ust else [])+sat:
        x=x0
        for j,c in enumerate(r):
            k=B1 if r is ust else BY
            if isinstance(c,tuple):c,k=c
            o+=[R(x,y,w[j],30,k,0),T(x+w[j]/2,y+20.5,c,14)];x+=w[j]
        y+=30
    for n in notlar:
        y+=18;o.append(T(x0,y,n,13,a='start'))
    return S(y+10,*o)
def eksen(baslik,mx,ad,bir=''):
    """Dönen: parçalar, x(i), y(v)"""
    X0,X1,Y0,Y1=44,312,160,34;n=len(mx[1]);g=(X1-X0)/n
    X=lambda i:X0+g*(i+.5);Y=lambda v:Y0-(Y0-Y1)*v/mx[0][0]
    o=[T(178,18,baslik,14)]
    for v in range(0,mx[0][0]+1,mx[0][1]):o+=[L(X0,Y(v),X1,Y(v),'c-ince'),T(X0-6,Y(v)+4,v,12,a='end')]
    o+=[L(X0,Y0,X1,Y0),L(X0,Y0,X0,Y1-4)]+[T(X(i),Y0+18,t,13) for i,t in enumerate(mx[1])]
    return o,X,Y,g
def sutun(baslik,mx,adim,ad,*diz,acik=None,vurgu=None):
    o,X,Y,g=eksen(baslik,((mx,adim),ad),ad);k=len(diz);w=min(34,g*.7/k);C=[B1,B2]
    for i in range(len(ad)):
        for j,d in enumerate(diz):o.append(R(X(i)-k*w/2+j*w,Y(d[i]),w,160-Y(d[i]),B2 if vurgu==i else C[j],0))
    if vurgu is not None:o.append(L(44,Y(diz[0][vurgu]),X(vurgu)-w/2,Y(diz[0][vurgu]),'c-vurgu'))
    h=186
    if acik:
        x=160-len(acik)*45
        for j,t in enumerate(acik):o+=[R(x+j*90,190,14,14,C[j],0),T(x+j*90+20,202,t,13,a='start')]
        h=212
    return S(h,*o)
def cizgi(baslik,mx,adim,ad,*diz,acik=None,say=False):
    o,X,Y,g=eksen(baslik,((mx,adim),ad),ad)
    for j,d in enumerate(diz):
        o.append(f"<polyline class='{'c-vurgu' if j==0 else 'c-cizgi'}' points='{' '.join(f'{X(i):.1f},{Y(v):.1f}' for i,v in enumerate(d))}'/>")
        for i,v in enumerate(d):
            o.append(f"<circle class='{B2 if j==0 else B1}' cx='{X(i):.1f}' cy='{Y(v):.1f}' r='4.5'/>")
            if say:o.append(T(X(i)-(12 if i and d[i]>d[i-1] else 0),Y(v)-10,v,13))
    h=186
    if acik:
        for j,t in enumerate(acik):o+=[L(70+j*110,198,94+j*110,198,'c-vurgu' if j==0 else 'c-cizgi'),T(100+j*110,202,t,13,a='start')]
        h=212
    return S(h,*o)
def hik(nokta,ad,alt):
    """Sayısız çizgi: nokta (x 0-10, y 0-10)"""
    p=[(50+x*25,150-y*12) for x,y in nokta]
    return S(186,L(50,150,310,150),L(50,150,50,20),T(180,172,'zaman',13),T(50,14,ad,13,a='start'),f"<polyline class='c-vurgu' points='{' '.join(f'{x:g},{y:g}' for x,y in p)}'/>",*[T(x,y,t,13) for x,y,t in alt])
def daire(dil,r=62):
    """dil: (oran, ad, renk)"""
    o=[];a0=-math.pi/2;cx,cy=160,72
    for f,ad,c in dil:
        a1=a0+2*math.pi*f;x,y=cx+r*math.cos(a0),cy+r*math.sin(a0);X,Y=cx+r*math.cos(a1),cy+r*math.sin(a1)
        o.append(f"<path class='{c}' d='M{cx} {cy} L{x:.1f} {y:.1f} A{r} {r} 0 {1 if f>.5 else 0} 1 {X:.1f} {Y:.1f} Z'/>")
        m=(a0+a1)/2;k=r*(.55 if f>=.25 else .66);o.append(T(cx+k*math.cos(m),cy+k*math.sin(m)+5,ad,13));a0=a1
    return S(144,*o)
def nesne(baslik,sat,birim):
    o=[T(160,18,baslik,14)]
    for i,(ad,n) in enumerate(sat):
        y=46+i*34;o.append(T(76,y+5,ad,14,a='end'))
        for j in range(int(n)):o.append(f"<circle class='{B2}' cx='{100+j*30}' cy='{y}' r='11'/>")
        if n%1:
            x=100+int(n)*30;o.append(f"<path class='{B2}' d='M{x} {y-11} A11 11 0 0 0 {x} {y+11} Z'/>")
    y=46+len(sat)*34;o+=[f"<circle class='{B2}' cx='120' cy='{y}' r='11'/>",T(138,y+5,f'= {birim}',14,a='start')]
    return S(y+18,*o)
def afis(baslik,*sat):
    o=[];y=52
    for s in sat:
        for k in bol(s,40):o.append(T(160,y+14,k,14));y+=20
        y+=4
    return S(y+14,R(8,6,304,y+2,BY,10),R(8,6,304,38,B2,10),T(160,31,baslik,16),*o)
GUN=['Pzt','Sal','Çar','Per','Cum','Cmt','Paz']
def takvim(ad,ilk,n,isaret=()):
    o=[T(160,18,ad,15)];w=42
    for i,g in enumerate(GUN):o+=[R(13+i*w,26,w,24,B1,0),T(13+i*w+w/2,43,g,13)]
    son=(ilk+n-1)//7
    for h in range(son+1):
        for i in range(7):
            v=h*7+i-ilk+1;ok_=1<=v<=n;o.append(R(13+i*w,50+h*26,w,26,B2 if v in isaret and ok_ else BY,0))
            if ok_:o.append(T(13+i*w+w/2,68+h*26,v,14))
    return S(58+(son+1)*26,*o)
def okc(x,y,X,Y,c='c-cizgi'):
    q_=math.atan2(Y-y,X-x);p_=lambda d:(X-9*math.cos(q_+d),Y-9*math.sin(q_+d));u,v=p_(.5),p_(-.5)
    return L(x,y,X,Y,c)+f"<path class='{c}' d='M{u[0]:.1f} {u[1]:.1f} L{X:g} {Y:g} L{v[0]:.1f} {v[1]:.1f}'/>"
def pusula():
    return S(136,okc(160,68,160,24),okc(160,68,204,68),okc(160,68,160,112),okc(160,68,116,68),T(160,16,'Kuzey (K)',14),T(212,73,'Doğu (D)',14,a='start'),T(160,130,'Güney (G)',14),T(108,73,'Batı (B)',14,a='end'))
def koy(v=None):
    A=[['Değirmen','Okul','Çeşme'],['Fırın','Meydan','Köprü'],['Postane','Bakkal','Park']];o=[]
    for j,r in enumerate(A):
        for i,t in enumerate(r):o+=[R(8+i*88,10+j*42,82,34,B2 if t==v else BY),T(49+i*88,32+j*42,t,14)]
    return S(140,*o,okc(294,96,294,40),T(294,30,'K',15))
def yuru():
    o=[]
    for i,(yon,sag,dx,dy,sx,sy) in enumerate([('kuzeye','doğu',0,-1,1,0),('doğuya','güney',1,0,0,1),('güneye','batı',0,1,-1,0),('batıya','kuzey',-1,0,0,-1)]):
        x=80+(i%2)*160;y=46+(i//2)*116
        o+=[f"<circle class='{B2}' cx='{x}' cy='{y}' r='9'/>",okc(x+dx*10,y+dy*10,x+dx*36,y+dy*36),okc(x+sx*10,y+sy*10,x+sx*30,y+sy*30,'c-vurgu'),T(x,y+54,f'{yon} bakan: sağı {sag}',12)]
    return S(224,*o)
def sokak(w,h,nok,yol=None,k=36,alt=None,kuzey=True):
    x0=160-w*k/2;y0=20;P_=lambda x,y:(x0+x*k,y0+(h-y)*k);o=[]
    o+=[L(*P_(i,0),*P_(i,h),'c-ince') for i in range(w+1)]+[L(*P_(0,j),*P_(w,j),'c-ince') for j in range(h+1)]
    if yol:o.append(f"<polyline class='c-vurgu' points='{' '.join('%g,%g'%P_(*p_) for p_ in yol)}'/>")
    for (x,y,t,yer) in nok:
        X,Y=P_(x,y);o.append(f"<circle class='{B2}' cx='{X:g}' cy='{Y:g}' r='7'/>")
        d={'sol':(-12,5,'end'),'sag':(12,5,'start'),'alt':(0,22,'middle'),'ust':(0,-11,'middle')}[yer];o.append(T(X+d[0],Y+d[1],t,13,a=d[2]))
    if kuzey:o+=[okc(302,70,302,30),T(302,22,'K',14)]
    H=y0+h*k+28
    if alt:o.append(T(160,H+8,alt,13));H+=16
    return S(H,*o)
def cubuk(bas,son,sat):
    """saat çubukları: (ad, başlangıç, bitiş)"""
    X=lambda s:88+(s-bas)*(208/(son-bas));o=[]
    for t in range(int((son-bas)*2)+1):
        s=bas+t/2;o.append(L(X(s),26,X(s),32+len(sat)*32,'c-ince'))
        if s==int(s):o.append(T(X(s),18,f'{int(s):02}.00',13))
    for i,(ad,u,v) in enumerate(sat):o+=[T(80,53+i*32,ad,13,a='end'),R(X(u),36+i*32,X(v)-X(u),24,[B1,B2,B3][i%3],3)]
    return S(38+len(sat)*32,*o)
def damla():
    d=lambda x,y:f"<path class='{B1}' d='M{x} {y} q-7 10 0 14 q7 -4 0 -14'/>"
    return S(130,*[d(160,y) for y in (8,34,60)],f"<path class='{BY}' d='M60 122 L74 74 L138 66 L150 78 Q160 104 170 78 L182 66 L250 72 L264 122 Z'/>",T(210,102,'kaya',13),T(196,32,'damla',13),T(100,102,'oyuk →',13))
def terazi():
    return S(128,L(160,40,160,116),L(130,116,190,116),L(80,40,240,40),L(80,40,56,80),L(80,40,104,80),L(240,40,216,80),L(240,40,264,80),L(48,80,112,80),L(208,80,272,80),f"<circle class='{B2}' cx='80' cy='61' r='17'/>",*[f"<circle class='{B3}' cx='{x}' cy='{y}' r='6'/>" for x,y in [(222,73),(234,73),(246,73),(258,73),(234,61),(246,61)]],T(80,100,'bir büyük taş',13),T(240,100,'altı küçük taş',13))
def tohum():
    ag=lambda x,h,r:L(x,104,x,104-h)+f"<circle class='{B3}' cx='{x}' cy='{104-h-r*.6:g}' r='{r}'/>"
    return S(128,L(20,104,300,104),f"<circle class='{B2}' cx='50' cy='99' r='5'/>",okc(72,80,98,80),ag(130,20,9),okc(160,80,186,80),ag(246,44,30),T(50,122,'tohum',13),T(130,122,'fidan',13),T(246,122,'ağaç',13))
kir=[['1','2 kişi','900','göl'],['2','4 kişi','1400','göl'],['3','4 kişi','1000','bahçe'],['4','3 kişi','950','göl']]
BIS=afis('BİSİKLET KİRALAMA','Saati 80 lira','3 saat ve üstünde saati 60 lira','Kask 20 lira (bir kez ödenir)')
TUR=lambda:tb('Göl turları',['Tur','Kalkış','Süre','Ücret'],[['Kısa','10.00','45 dk','60'],['Ada','11.00','90 dk','100'],['Akşam','17.00','60 dk','80']],(74,74,74,74),['• 12 yaşından küçükler yarım ücret öder.','• Ada turu pazartesi günü yapılmaz.'])
UC=afis('UÇURTMA GÜNÜ','3 Mayıs Pazar, 13.00–17.00','Göl kıyısı','Çıta ve kâğıt bizden, ip sizden.','* Rüzgâr esmezse etkinlik 10 Mayıs’a kalır.')
parca=[
P(A1,'Neden tablo ve grafik var?',[
 a('Bakkal sana şöyle dedi: “Pazartesi 20 ekmek, 35 yumurta sattım. Salı 25 ekmek, 30 yumurta…” Bir süre sonra karışır.'),
 a('Aynı bilgi **tabloya** konunca karışmaz.',tb(None,['Gün','Ekmek','Yumurta'],[['Pazartesi','20','35'],['Salı','25','30']],(100,90,90))),
 a('Tablo, grafik, afiş, takvim, kroki… Hepsi bilgiyi **görerek** anlaman için çizilir. Bu konuda hepsini okumayı öğreneceğiz.'),
 a('İyi haber: Cevap ezberinde değil, **şeklin içinde**. Senin işin doğru yere bakmak.'),
 b('Birlikte bakalım: Salı kaç ekmek satılmış?','“Salı” yazan yeri bul','“Ekmek” yazan yeri bul','ikisinin buluştuğu kutu: 25')],
 q('Tabloya göre pazartesi kaç yumurta satılmış?',['20','30','35'],2,['Bu, pazartesinin ekmeği. Yumurta sütununa geç.','Bu, salının yumurtası. Pazartesi satırına geç.'],'Evet: pazartesi ile yumurtanın buluştuğu kutu.',tb(None,['Gün','Ekmek','Yumurta'],[['Pazartesi','20','35'],['Salı','25','30']],(100,90,90))),
 [a('Sol elinin parmağını “Pazartesi”ye koy, sağa kaydır. Sağ elinin parmağını “Yumurta”ya koy, aşağı kaydır. Parmakların buluştuğu kutu cevaptır.',tb(None,['Gün','Ekmek','Yumurta'],[[('Pazartesi',B2),('20',B2),('35',B3)],['Salı','25','30']],(100,90,90)))],
 q('Tabloya göre çarşamba kaç litre süt satılmış?',['12','18','10'],0,['Bu, çarşambanın ayranı. Süt sütununa geç.','Bu, perşembenin sütü. Çarşamba satırına geç.'],'Evet: çarşamba ile sütün buluştuğu kutu.',tb('Satış (litre)',['Gün','Süt','Ayran'],[['Çarşamba','12','18'],['Perşembe','10','15']],(100,90,90)))),
P(A1,'Satır, sütun ve kutunun anlamı',[
 a('Tabloda yana giden diziye **satır**, aşağı inen diziye **sütun** denir.',tb('Pazarda satış (kg)',['Gün','Domates','Biber'],[[('Pazartesi',B2),('40',B2),('25',B2)],['Salı','35','30']],(100,90,90),['Sarı olan: pazartesi satırı'])),
 a('Bir sayı tek başına bir şey anlatmaz. “30” dersem “30 ne?” diye sorarsın.'),
 b('30’un anlamını bulalım.','Solunda ne yazıyor? Salı','Üstünde ne yazıyor? Biber','Başlıkta ne yazıyor? Satış, kilogram','Salı günü 30 kilogram biber satılmış'),
 a('Demek ki bir kutunun anlamı üç yerden toplanır: **soldaki ad**, **üstteki ad**, **başlık**.'),
 a('Dikkat: “kg” sayının neyle ölçüldüğünü söyler. 30 biber değil, 30 **kilogram** biber.')],
 q('Pazar tablosunda 40 sayısı neyi gösterir?',['Pazartesi satılan domates sayısını','Pazartesi satılan domatesin kilogramını','Salı satılan domatesin kilogramını'],1,['Başlıkta kg yazıyor. Tane değil, ağırlık verilmiş.','40’ın soluna bak. Hangi gün yazıyor?'],'Evet: gün pazartesi, ürün domates, ölçü kilogram.',tb('Pazarda satış (kg)',['Gün','Domates','Biber'],[['Pazartesi','40','25'],['Salı','35','30']],(100,90,90))),
 [a('Sayıya bir etiket yaz: “… günü … kilogram …”. Boşlukları soldan, başlıktan ve üstten doldur.'),
  b('Örnek 35 için:','sol: salı','başlık: kilogram','üst: domates','Salı günü 35 kilogram domates')],
 q('Bu tabloda 15 sayısı neyi gösterir?',['Ovada mayısta yağan yağmuru','Yaylada nisanda yağan yağmuru','Yaylada mayısta yağan yağmuru'],2,['15’in soluna bak. Ova mı yazıyor?','15’in üstüne bak. Hangi ay yazıyor?'],'Evet: solunda yayla, üstünde mayıs var.',tb('Yağmur (santimetre)',['Yer','Nisan','Mayıs'],[['Ova','8','6'],['Yayla','12','15']],(100,90,90)))),
P(A1,'Önce başlığı oku',[
 a('Çoğu kişi önce sayılara atlar. Sen önce **başlığa** bak. Başlık üç şey söyler: **ne** sayılmış, **nerede ya da ne zaman**, **hangi birimle**.'),
 a('Bak.',tb('Okul kantini, mart ayı',['Ürün','Satış (adet)'],[['Tost','120'],['Ayran','90']],(120,130))),
 b('Üçünü yaz.','Ne? Satılan ürünler','Ne zaman? Yalnız mart','Birim? Adet, yani tane'),
 a('**Birim**, sayının neyle ölçüldüğüdür: adet, kilogram, litre, lira, dakika… 90 adet ile 90 kilogram aynı şey değildir.'),
 a('Tablo yalnız **martı** anlatıyor. Nisanı, bütün yılı ya da başka bir okulu söylemiyor. Bunlar hakkında bu tabloyla konuşamazsın.')],
 q('Kantin tablosuna göre hangisi söylenebilir?',['Bir yılda 120 tost satılmıştır.','Martta 90 ayran satılmıştır.','Nisanda ayran satışı azalmıştır.'],1,['Başlığa bak. Tablo bir yılı mı, bir ayı mı anlatıyor?','Nisan tabloda hiç yok. Başlıkta hangi ay yazıyor?'],'Evet: başlık mart, satır ayran, birim adet.',tb('Okul kantini, mart ayı',['Ürün','Satış (adet)'],[['Tost','120'],['Ayran','90']],(120,130))),
 [a('Başlık, kavanozun etiketi gibidir. Etikette “vişne reçeli, 2026” yazıyorsa içinde kayısı arama.')],
 q('Bu tabloya göre hangisi söylenebilir?',['8-B, cuma günü 6 kilogram atık toplamıştır.','8-B, bir haftada 6 kilogram atık toplamıştır.','8-B’de 6 öğrenci vardır.'],0,['Başlıkta bir hafta değil, tek bir gün yazıyor.','6, öğrenci sayısı değil. Sütunun adına ve birimine bak.'],'Evet: başlık cuma, birim kilogram.',tb('Cuma günü toplanan atık',['Sınıf','Atık (kg)'],[['8-A','9'],['8-B','6']],(120,130)))),
P(A1,'Karşılaştırmak: en çok, kaç fazla, toplam',[
 a('Tablo sorularının çoğu üç işten birini ister: **sırala**, **çıkar**, **topla**.',tb('Köylerdeki ev sayısı',['Köy','Ev'],[['Ağaçlı','80'],['Derebaşı','120'],['Kuzören','95']],(130,100))),
 b('“En çok ev nerede?” Sayıları karşılaştır.','80, 120, 95','en büyüğü 120','Derebaşı'),
 b('“Derebaşı’nda, Kuzören’den **kaç fazla** ev var?” Fazla olandan az olanı çıkar.','120 − 95','= 25'),
 b('“**Toplam** kaç ev var?” Hepsini topla.','80 + 120 = 200','200 + 95 = 295'),
 a('Kökteki söz ne yapacağını söyler. “**Kaç fazla, kaç az, fark**” çıkarma ister. “**Toplam, hepsi**” toplama ister.')],
 q('Kuzören’de, Ağaçlı’dan kaç fazla ev vardır?',['175','15','95'],1,['İkisi toplanınca 175 olur. “Kaç fazla” çıkarma ister.','95, Kuzören’in kendi sayısı. Ağaçlı’nınkini çıkar.'],'Evet: 95 − 80 = 15.',tb('Köylerdeki ev sayısı',['Köy','Ev'],[['Ağaçlı','80'],['Derebaşı','120'],['Kuzören','95']],(130,100))),
 [a('İki ipi yan yana koy. Biri 95, biri 80. Uçları bir hizadan başlasın. Uzun olanın **artan** parçası farktır.',S(92,R(20,14,285,22,B1,2),R(20,46,240,22,B2,2),L(260,8,260,74,'c-ince'),T(60,30,'95',14),T(60,62,'80',14),T(282,62,'fark',13)))],
 q('Derebaşı’nda, Ağaçlı’dan kaç fazla ev vardır?',['200','120','40'],2,['İkisi toplanınca 200 olur. “Kaç fazla” çıkarma ister.','120, Derebaşı’nın kendi sayısı. Ağaçlı’nınkini çıkar.'],'Evet: 120 − 80 = 40.',tb('Köylerdeki ev sayısı',['Köy','Ev'],[['Ağaçlı','80'],['Derebaşı','120'],['Kuzören','95']],(130,100)))),
P(A1,'En büyük fark nerede?',[
 a('Sınavda sık çıkar: “İki sütun arasındaki **farkın** en büyük olduğu gün hangisidir?”',tb('Terminaldeki yolcular',['Gün','Gelen','Giden'],[['Pazartesi','50','30'],['Salı','70','60'],['Çarşamba','45','10']],(110,80,80))),
 a('Göz hemen 70’e gider, çünkü en büyük sayı o. Ama soru en büyük **sayıyı** değil, en büyük **farkı** istiyor.'),
 b('Her satırın yanına farkını yaz.','pazartesi: 50 − 30 = 20','salı: 70 − 60 = 10','çarşamba: 45 − 10 = 35','en büyüğü 35: çarşamba'),
 a('Salı en kalabalık gündü. Yine de farkı en **küçük** çıktı. Göz kararı bakma, her satırı hesapla.'),
 a('Fark için yeni bir sütun çizersen hiçbir satırı atlamazsın.',tb(None,['Gün','Gelen','Giden','Fark'],[['Pazartesi','50','30',('20',B2)],['Salı','70','60',('10',B2)],['Çarşamba','45','10',('35',B3)]],(100,68,68,60)))],
 q('Elma ile armut satışı arasındaki fark en çok hangi aydadır?',['Şubat','Mart','Ocak'],1,['En büyük sayı 60 orada ama fark 15. Öbür ayların farkını da bul.','40 ile 35 birbirine çok yakın. Farkı küçük.'],'Evet: 30 − 10 = 20, en büyük fark.',tb('Satış (kg)',['Ay','Elma','Armut'],[['Ocak','40','35'],['Şubat','60','45'],['Mart','30','10']],(100,80,80))),
 [a('Her satırda iki kişi yan yana duruyor say. En uzun kişiyi değil, boyları birbirinden en **ayrı** duran ikiliyi arıyorsun.'),
  b('Hesapla.','ocak: 40 − 35 = 5','şubat: 60 − 45 = 15','mart: 30 − 10 = 20')],
 q('Yetişkin ile çocuk sayısı arasındaki fark en çok hangi köydedir?',['Ova','Kıyı','Yayla'],2,['En büyük sayı 90 orada ama fark 10. Öbürlerini de hesapla.','70 − 45 = 25. Bir köyde fark daha büyük.'],'Evet: 50 − 15 = 35, en büyük fark.',tb('Şenliğe gelenler',['Köy','Yetişkin','Çocuk'],[['Ova','90','80'],['Yayla','50','15'],['Kıyı','70','45']],(100,80,80)))),
P(A1,'Kaç dakika sürdü?',[
 a('Tabloda kalkış ve varış saati verilir, yolun **ne kadar sürdüğü** sorulur. Önce bir hatırlatma: 1 saat **60** dakikadır.'),
 a('08.40’ta kalkan minibüs 09.15’te vardı. Ne kadar sürdü?',tb(None,['Kalkış','Varış'],[['08.40','09.15']],(110,110))),
 b('Önce **tam saate** kadar git, sonra kalanı ekle.','08.40 → 09.00: 20 dakika','09.00 → 09.15: 15 dakika','20 + 15 = 35 dakika'),
 a('915 − 840 = 75 yaparsan yanılırsın. O hesap saati 100 dakika sayar. Oysa 08.59’dan sonra 09.00 gelir.'),
 a('Yolu çizerek de görebilirsin.',S(74,L(30,30,290,30),*[L(x,24,x,36) for x in(30,178,290)],T(30,54,'08.40',13),T(178,54,'09.00',13),T(290,54,'09.15',13),T(104,18,'20 dk',13),T(234,18,'15 dk',13))),
 a('Birden çok sefer varsa hepsinin süresini yanına yaz, sonra karşılaştır. En erken **kalkan**, en kısa **süren** demek değildir.')],
 q('10.50’de başlayan film 11.20’de bitti. Kaç dakika sürdü?',['70','20','30'],2,['1120 − 1050 yapılınca 70 çıkar. Oysa bir saat 60 dakikadır.','20, yalnız 11.00’den sonrası. 10.50’den 11.00’e kadar olanı da ekle.'],'Evet: 10 + 20 = 30 dakika.'),
 [a('Saat kadranını düşün. Yelkovan önce 12’ye varır, sonra devam eder.',S(74,L(30,30,290,30),*[L(x,24,x,36) for x in(30,117,290)],T(30,54,'10.50',13),T(117,54,'11.00',13),T(290,54,'11.20',13),T(73,18,'10 dk',13),T(204,18,'20 dk',13))),
  a('Tam saate kadar 10, sonra 20 dakika daha.')],
 q('13.35’te kalkan otobüs 14.10’da vardı. Yol kaç dakika sürdü?',['35','75','25'],0,['1410 − 1335 yapılınca 75 çıkar. Oysa bir saat 60 dakikadır.','25, yalnız 14.00’e kadar olanı. Sonraki 10 dakikayı da ekle.'],'Evet: 25 + 10 = 35 dakika.')),
P(A2,'Sütun grafiği',[
 a('Sayıların yerine yan yana **sütunlar** çizilirse karşılaştırmak kolaylaşır. Uzun sütun çok, kısa sütun az demektir.',sutun('Dikilen fidan',40,10,['Pt','Sa','Ça','Pe'],[20,35,10,25])),
 a('Alttaki yatay çizgide **günler** yazar: Pt pazartesi, Sa salı. Soldaki dik çizgide **sayılar** yazar. Bu çizgilere **eksen** denir.'),
 b('Pazartesi kaç fidan dikilmiş?','pazartesi sütununun tepesine bak','tepeden sola, düz bir çizgiyle git','vardığın sayı: 20'),
 a('Salının tepesi 30 ile 40’ın **tam ortasında**. Ortadaki sayı 35’tir.',sutun('Dikilen fidan',40,10,['Pt','Sa','Ça','Pe'],[20,35,10,25],vurgu=1)),
 a('Soldaki sayıların **kaçar kaçar** arttığına mutlaka bak. Burada 10’ar artıyor. Başka grafikte 5’er ya da 20’şer artabilir. O zaman orta da değişir.')],
 q('Grafiğe göre Nil kaç sayfa okumuş?',['10','15','20'],1,['Tepe 10’un üstünde kalıyor. İki çizgi arasında nerede?','Tepe 20’ye varmıyor. İki çizgi arasında nerede?'],'Evet: 10 ile 20’nin tam ortası.',sutun('Okunan sayfa',40,10,['Nil','Oya','Can'],[15,30,25])),
 [a('Cetveli sütunun tepesine yatay koy. Cetvel sola değdiği yerde sayıyı gösterir. İki sayının ortasına değiyorsa ortadakini söyle.',sutun('Okunan sayfa',40,10,['Nil','Oya','Can'],[15,30,25],vurgu=0))],
 q('Grafiğe göre Dağ köyünde kaç kuzu var?',['30','50','40'],1,['Sayılar 20’şer artıyor. Tepe 40’ı geçmiş.','Tepe 40’ın üstünde. 40 ile 60’ın ortasına bak.'],'Evet: 40 ile 60’ın tam ortası 50.',sutun('Kuzu sayısı',80,20,['Ova','Dağ','Kıyı'],[20,50,40]))),
P(A2,'Yan yana iki sütun',[
 a('Bazen her günün iki sütunu olur. Hangisinin ne olduğunu alttaki **açıklama kutusu** söyler.',sutun('Satılan içecek',40,10,['Pt','Sa','Ça'],[20,15,25],[10,30,25],acik=['çay','süt'])),
 a('Mavi çay, sarı süt. Grafiğe bakmadan önce bunu öğren. Yoksa iki ürünü ters okursun.'),
 b('Salı kaç süt satılmış?','salıyı bul: iki sütun var','süt sarıydı: sarının tepesine bak','30'),
 b('Çay ile süt hangi gün eşit?','pazartesi: 20 ve 10, değil','salı: 15 ve 30, değil','çarşamba: 25 ve 25, eşit'),
 a('İki sütunun tepesi **aynı hizadaysa** sayılar eşittir. Aradaki boşluk ne kadar çoksa fark o kadar büyüktür.')],
 q('Grafiğe göre süt, çaydan hangi gün daha çok satılmış?',['Pazartesi','Salı','Çarşamba'],1,['Pazartesi uzun olan mavi. Açıklamada mavi neydi?','Çarşamba iki tepe aynı hizada.'],'Evet: salı sarı sütun daha uzun.',sutun('Satılan içecek',40,10,['Pt','Sa','Ça'],[20,15,25],[10,30,25],acik=['çay','süt'])),
 [a('Soruyu renge çevir. “Süt, çaydan çok.” demek “**Sarı, maviden uzun.**” demektir. Şimdi yalnız renge bakarak o günü bul.')],
 q('Grafiğe göre hangi ay yumurta, peynirden daha çok satılmış?',['Mart','Ocak','Şubat'],0,['Ocakta iki tepe aynı hizada.','Şubatta uzun olan sarı. Açıklamada sarı neydi?'],'Evet: martta mavi sütun daha uzun.',sutun('Satış (koli)',40,10,['Ocak','Şubat','Mart'],[20,10,35],[20,30,15],acik=['yumurta','peynir']))),
P(A2,'Çizgi grafiği: çıkış, iniş, düz',[
 a('Zaman içinde değişen bir şey çoğu zaman **çizgi grafiğiyle** gösterilir. Her nokta bir ölçümdür, çizgi noktaları birleştirir.',cizgi('Sıcaklık (derece)',12,4,['08.00','10.00','12.00','14.00'],[4,10,10,6],say=True)),
 a('Soldan sağa yürü. Çizgi **yukarı** gidiyorsa artıyor.'),
 a('Çizgi **aşağı** gidiyorsa azalıyor.'),
 a('Çizgi **düz**, yani yatay gidiyorsa **değişmiyor**. Düz çizgi “sıfır” demek değildir. 10.00 ile 12.00 arasında sıcaklık 10’da kaldı.'),
 b('Grafiği sözle anlatalım.','08.00–10.00: 4’ten 10’a, arttı'.replace('–',' ile '),'10.00 ile 12.00: 10’da kaldı','12.00 ile 14.00: 10’dan 6’ya, azaldı')],
 q('Hangi aylar arasında satış değişmemiştir?',['Ocak ile şubat','Mart ile nisan','Şubat ile mart'],2,['Orada çizgi yukarı gidiyor: satış artmış.','Orada çizgi aşağı gidiyor: satış azalmış.'],'Evet: çizgi orada düz gidiyor.',cizgi('Satılan halı',40,10,['Oca','Şub','Mar','Nis'],[20,30,30,15])),
 [a('Çizgiyi bir yol say. Yokuş yukarı: artış. Yokuş aşağı: azalış. **Düz yol**: değişme yok. Hangi iki ay arasında düz yürüyorsun?')],
 q('Hangi aylar arasında satış azalmıştır?',['Mart ile nisan','Ocak ile şubat','Şubat ile mart'],0,['Orada çizgi düz: satış değişmemiş.','Orada çizgi yukarı gidiyor: satış artmış.'],'Evet: çizgi orada aşağı iniyor.',cizgi('Satılan kilim',40,10,['Oca','Şub','Mar','Nis'],[10,10,30,20]))),
P(A2,'En çok ne zaman arttı?',[
 a('“En çok **satış** hangi gün?” ile “Satış en çok hangi gün **artmış**?” aynı soru değildir.',cizgi('Satılan ekmek',50,10,['Pt','Sa','Ça','Pe'],[10,30,40,45],say=True)),
 a('İlkinde en **yüksek noktayı** ararsın: perşembe, 45.'),
 b('İkincisinde bir önceki günle **farkı** ararsın.','salı: 30 − 10 = 20','çarşamba: 40 − 30 = 10','perşembe: 45 − 40 = 5','en çok artış salı günü'),
 a('Perşembe en yüksek gün ama en az artan gün. En sık yanlış budur: en yüksek noktayı en büyük artış sanmak.'),
 a('Çizgiye bakarak da görürsün. Çizgi ne kadar **dikse** değişim o kadar hızlıdır. Pazartesiden salıya giden parça en dik olandır.'),
 a('İlk gün için artış söylenemez. Pazartesiden önceki gün grafikte **yok**.')],
 q('Satış, bir önceki güne göre en çok hangi gün artmıştır?',['Perşembe','Çarşamba','Salı'],1,['En yüksek gün o ama artış yalnız 5. Farklara bak.','5’ten 10’a, artış 5. Daha dik bir parça var.'],'Evet: 10’dan 30’a, artış 20.',cizgi('Satılan simit',40,10,['Pt','Sa','Ça','Pe'],[5,10,30,35],say=True)),
 [a('Merdiven çıktığını düşün. En üst basamağı değil, **en yüksek adımı** attığın yeri arıyorsun.'),
  b('Adımların boyu:','5’ten 10’a: 5','10’dan 30’a: 20','30’dan 35’e: 5')],
 q('Depodaki su, bir önceki güne göre en çok hangi gün azalmıştır?',['Salı','Perşembe','Çarşamba'],2,['40’tan 35’e, azalma 5. Daha dik bir iniş var.','En az su o gün ama azalma yalnız 5. Farklara bak.'],'Evet: 35’ten 15’e, azalma 20.',cizgi('Depodaki su (ton)',40,10,['Pt','Sa','Ça','Pe'],[40,35,15,10],say=True))),
P(A2,'Çizginin hikâyesi',[
 a('Bazı grafiklerde sayı yazmaz. Yalnız çizginin **biçimi** vardır. O zaman çizgiyi bir hikâye gibi oku.'),
 a('Yusuf evden çıktı. Yavaş yürüdü, çeşmede durdu, sonra koştu.',hik([(0,0),(4,3),(7,3),(9,9)],'evden uzaklık',[(100,104,'yürüdü'),(188,104,'durdu'),(230,64,'koştu')])),
 b('Her parçayı sözle eşleştir.','yatık çıkış: uzaklık yavaş artıyor, yürüyor','düz: uzaklık değişmiyor, duruyor','dik çıkış: uzaklık hızlı artıyor, koşuyor'),
 a('**Dik** hızlı demek, **yatık** yavaş demek. Bu hem çıkışta hem inişte geçerli.'),
 a('Bir grafikte **iki çizgi** olabilir. Çizgilerin kesiştiği yerde ikisi **eşittir**. Kesiştikten sonra üstte olan öne geçmiştir.',cizgi('Alınan yol (km)',40,10,['1. saat','2. saat','3. saat'],[10,20,40],[20,20,30],acik=['Ece','Can'])),
 a('Burada 2. saatte ikisi de 20 kilometrede. 3. saatte Ece 40’ta, Can 30’da: Ece öne geçti.')],
 q('Grafik, bir kovadaki suyu gösteriyor. Hangi hikâye uyar?',['Su yavaş doldu, bekledi, hızla boşaldı.','Su hızla doldu, bekledi, yavaşça boşaldı.','Su hızla doldu, sonra hemen boşaldı.'],1,['İlk parça dik mi, yatık mı? Dik olan hızlıdır.','Ortadaki düz parçayı atlamışsın. Orada su değişmiyor.'],'Evet: dik çıkış, düz, yatık iniş.',hik([(0,0),(2,9),(5,9),(10,2)],'su',[])),
 [a('Çizgiyi üçe böl, her parçaya bir sözcük yaz.',hik([(0,0),(2,9),(5,9),(10,2)],'su',[(126,104,'hızla doldu'),(138,32,'bekledi'),(272,64,'yavaş boşaldı')]))],
 q('Grafik, bir depodaki suyu gösteriyor. Hangi hikâye uyar?',['Su önce değişmedi, sonra hızla azaldı.','Su önce arttı, sonra değişmedi.','Su önce değişmedi, sonra hızla arttı.'],0,['İlk parça düz. Düz çizgi artış değildir.','İkinci parça aşağı mı, yukarı mı gidiyor?'],'Evet: düz, ardından dik iniş.',hik([(0,8),(6,8),(8,1)],'su',[]))),
P(A2,'Daire grafiği: bütünün parçaları',[
 a('Bir pideyi düşün. Pidenin tamamı **herkes** ya da **her şey**. Dilimler ise paylar. Büyük dilim, büyük pay.',daire([(.5,'çay',B1),(.25,'süt',B2),(.25,'su',B3)])),
 a('Dairenin **yarısı** çay. Yani ankete katılanların yarısı çay seçmiş.'),
 a('Yarımın yarısına **çeyrek** denir. Süt çeyrek, su çeyrek. Dört çeyrek bir bütün eder.'),
 b('Ankete 40 kişi katılmış olsun. Kaçar kişi?','çay yarısı: 40 ÷ 2 = 20','süt çeyreği: 40 ÷ 4 = 10','su çeyreği: 10','denetle: 20 + 10 + 10 = 40'),
 a('Çeyrek de ikiye bölünebilir. O zaman dilim, dairenin **sekizde biri** olur.',daire([(.5,'yarım',B1),(.25,'çeyrek',B2),(.125,'⅛',B3),(.125,'⅛',B3)])),
 a('Daire grafiği tek başına **sayı söylemez**, pay söyler. Toplam verilmemişse kaç kişi olduğunu bilemezsin.')],
 q('Ankete 60 kişi katıldı. Kaç kişi yüzmeyi seçti?',['30','15','20'],1,['30, yarısı eder. Yüzme dilimi yarım mı, çeyrek mi?','20, üçte biri eder. Dilim sayısına değil, büyüklüğüne bak.'],'Evet: çeyreği, 60 ÷ 4 = 15.',daire([(.5,'koşu',B1),(.25,'yüzme',B2),(.25,'güreş',B3)])),
 [a('Kâğıdı ikiye katla: 30 ve 30. Bir yarısını yeniden katla: 15 ve 15. Yüzme, o son katlanmış parçadır.',S(76,R(40,10,120,40,B1,0),R(160,10,60,40,B2,0),R(220,10,60,40,B3,0),T(100,35,'30',15),T(190,35,'15',15),T(250,35,'15',15),T(190,68,'yüzme',13)))],
 q('Bahçenin tamamı 80 metrekare. Domatese ayrılan yer kaç metrekaredir?',['20','80','40'],2,['20, çeyreği eder. Domates dilimi yarım mı, çeyrek mi?','80, bahçenin tamamı. Domates yalnız bir parçası.'],'Evet: yarısı, 80 ÷ 2 = 40.',daire([(.25,'biber',B2),(.5,'domates',B1),(.25,'soğan',B3)]))),
P(A2,'Nesne grafiği: her resim kaç?',[
 a('Bazı grafiklerde sayı yerine küçük resimler vardır. Altında mutlaka şu yazar: **bir resim kaç tanedir?**',nesne('Dikilen ağaç',[('Çam',4),('Meşe',2)],'5 ağaç')),
 b('Kaç çam dikilmiş?','çam satırında 4 daire var','her daire 5 ağaç','4 × 5 = 20 ağaç'),
 a('4 deyip geçersen yanılırsın. 4, **daire** sayısıdır. Ağaç sayısı değildir.'),
 b('Çam, meşeden kaç fazla?','daire farkı: 4 − 2 = 2','her daire 5 ağaç','2 × 5 = 10 ağaç'),
 a('**Yarım** resim, bir resmin yarısı kadardır. Bir daire 10 kitapsa yarım daire 5 kitaptır.',nesne('Okunan kitap',[('Nur',2.5)],'10 kitap')),
 b('Nur kaç kitap okumuş?','2 tam daire: 2 × 10 = 20','yarım daire: 5','20 + 5 = 25')],
 q('Elif kaç yumurta toplamış?',['5','20','9'],1,['5, daire sayısı. Her dairenin kaç yumurta olduğuna bak.','5 ile 4 toplanınca 9 olur. Oysa 5 tane 4 var.'],'Evet: 5 × 4 = 20.',nesne('Toplanan yumurta',[('Elif',5),('Anıl',3)],'4 yumurta')),
 [a('Daireleri kapalı koli say. Her kolide 4 yumurta var. Beş koliyi aç, say: 4, 8, 12, 16, 20.')],
 q('Sıla, Eren’den kaç kitap fazla okumuş?',['2','24','20'],2,['2, daire farkı. Her daire 10 kitap.','Daire farkını bul, sonra 10 ile çarp.'],'Evet: 2 daire fark, 2 × 10 = 20.',nesne('Okunan kitap',[('Sıla',6),('Eren',4)],'10 kitap'))),
P(A3,'Çıkarılır mı, çıkarılmaz mı?',[
 a('Bir komşun dondurma satıyor. Satışlarını yazmış.',tb('Dondurma satışı',['Ay','Satış'],[['Haziran','200'],['Temmuz','350'],['Ağustos','300']],(120,100))),
 a('“En çok temmuzda satılmış.” Bunu tabloda **gösterebilirsin**: 350. Verilenden kesin olarak bulunan bu sonuca **çıkarım** denir.'),
 a('“Temmuz çok sıcak geçtiği için satış artmış.” Akla yatkın. Ama tabloda sıcaklık **yok**. Bu bir **tahmindir**.'),
 a('Kural şu: Parmağını tabloda bir yere koyup “İşte burada yazıyor.” diyebiliyor musun? Diyemiyorsan **çıkarılamaz**.'),
 b('Deneyelim.','“Ağustosta satış azaldı.” 350 → 300: çıkarılır','“Eylülde de azalacak.” Eylül yok: çıkarılamaz','“Çocuklar çok aldı.” Kimin aldığı yok: çıkarılamaz'),
 a('Tablo çoğu zaman **ne olduğunu** gösterir, **neden** olduğunu göstermez.')],
 q('Bu tablodan hangisi çıkarılabilir?',['Salı günü hava güzeldi.','En çok ziyaretçi salı günü geldi.','Perşembe daha çok kişi gelecek.'],1,['Tabloda hava durumu yok. Parmağını koyacak yer bulamazsın.','Perşembe tabloda yok. Bu bir tahmin.'],'Evet: salının sayısı en büyük, tabloda duruyor.',tb('Müzeye gelen kişi',['Gün','Kişi'],[['Pazartesi','40'],['Salı','75'],['Çarşamba','60']],(120,100))),
 [a('Tabloyu tek bildiğin şey say. Dışarısı hakkında hiçbir şey bilmiyorsun. Hava nasıldı? Bilmiyorsun. Salı kaç kişi geldi? Biliyorsun.')],
 q('Bu tablodan hangisi çıkarılabilir?',['Kedi, mahallede en sevilen hayvandır.','Kuşlar pahalı olduğu için azdır.','Kedi besleyenler, kuş besleyenlerden fazladır.'],2,['Tabloda sevgi değil, besleyen kişi sayısı var. Mahalle de geçmiyor.','Tabloda fiyat yok. Bu bir tahmin.'],'Evet: 14 ile 5’i karşılaştırdın.',tb('Sınıfta hayvan besleyenler',['Hayvan','Kişi'],[['Kedi','14'],['Kuş','5'],['Balık','8']],(120,100)))),
P(A3,'“İki katı, yarısı, her, hiç”',[
 a('Yargılarda bazı sözler hesap ister. Onları görünce **dur ve hesapla**.',tablo([['iki katı','2 ile çarp'],['yarısı','2’ye böl'],['çeyreği','4’e böl'],['yüzde 50','yarısı'],['yüzde 25','çeyreği']],w=(130,130))),
 a('**Yüzde**, 100 parçada kaç parça demektir. Yüzde 50, 100’ün 50’si, yani yarısıdır.'),
 b('Köyde 20 koyun vardı, 45 oldu. “İki katını geçti.” doğru mu?','20’nin iki katı: 20 × 2 = 40','45, 40’tan büyük','doğru'),
 a('“**Her, hep, hiç, sürekli**” sözleri çok iddialıdır. Bir tek ters örnek onları yıkar.',cizgi('Satılan kova',40,10,['Oca','Şub','Mar','Nis'],[10,20,15,35],say=True)),
 b('“Satış **her ay** artmıştır.” doğru mu?','ocak → şubat: arttı','şubat → mart: 20’den 15’e azaldı','tek ters örnek yetti: yanlış'),
 a('Bir yargının içinde **iki bilgi** de olabilir: “Şubatta artmış, nisanda azalmış.” İkisi de doğru değilse yargı yanlıştır.')],
 q('Bahçede 15 fidan vardı, şimdi 35 fidan var. Hangisi doğrudur?',['Sayı tam iki katına çıktı.','Sayı iki katından az oldu.','Sayı iki katını geçti.'],2,['15’in iki katı 30. 35 ile aynı mı?','15’in iki katı 30. 35 bundan az mı?'],'Evet: iki katı 30, 35 ondan fazla.'),
 [a('15’i iki kez yan yana koy: 15 ve 15, toplam 30. Üstüne 5 fidan daha var. Demek ki iki katını geçti.',S(70,R(30,12,105,30,B1,0),R(135,12,105,30,B1,0),R(240,12,35,30,B2,0),T(82,32,'15',14),T(187,32,'15',14),T(257,32,'5',14),T(135,62,'iki katı: 30',13)))],
 q('Kursa ilk ay 40, ikinci ay 20 kişi geldi. Hangisi doğrudur?',['Sayı çeyreğine indi.','Sayı yarıya indi.','Sayı iki katına çıktı.'],1,['40’ın çeyreği 10 eder. Gelen 20.','20, 40’tan az. Sayı artmadı, azaldı.'],'Evet: 40 ÷ 2 = 20.')),
P(A3,'Koşulları tek tek ele',[
 a('Bir aile oda arıyor: En az **3 kişilik**, en çok **1000 lira** ve **göl** gören. Üç koşul var, hepsi birden sağlanacak.',tb('Pansiyon',['Oda','Yer','Lira','Bakış'],kir,(56,80,70,80))),
 a('Bütün tabloya bir anda bakma. **Tek koşul** al, uymayan satırı çiz. Sonra ikinci koşula geç.'),
 b('**1. koşul:** en az 3 kişi.','1. oda 2 kişilik ✗','kalan: 2, 3, 4'),
 b('**2. koşul:** en çok 1000 lira.','2. oda 1400 ✗','3. oda 1000: olur, tam sınırda','kalan: 3, 4'),
 b('**3. koşul:** göl görsün.','3. oda bahçeye bakıyor ✗','kalan: 4. oda','denetle: 3 kişi, 950 lira, göl'),
 a('3. oda ilk iki koşula uyuyordu. Orada dursaydın yanlış odayı seçerdin. **Son koşula** kadar git.')],
 q('Kurs hafta içi olacak ve 16.00’dan sonra başlayacak. Hangi kurs uyar?',['Ut','Ney','Keman'],0,['Salı hafta içi ama 14.00, 16.00’dan önce.','17.00 uyuyor ama cumartesi hafta içi değil.'],'Evet: perşembe hafta içi, 17.00 de uygun.',tb(None,['Kurs','Gün','Saat'],[['Ney','Salı','14.00'],['Keman','Cumartesi','17.00'],['Ut','Perşembe','17.00']],(90,110,80))),
 [b('Koşulları alt alta yaz, tek tek çiz.','hafta içi: keman ✗','16.00’dan sonra: ney ✗','kalan: ut')],
 q('Çanta en çok 2 kilogram olacak ve en çok 500 lira tutacak. Hangi çanta uyar?',['Kırmızı','Yeşil','Mavi'],2,['Fiyatı uyuyor ama 3 kilogram, ağır.','Ağırlığı uyuyor ama 600 lira, pahalı.'],'Evet: 2 kilogram ve 450 lira, ikisi de uygun.',tb(None,['Çanta','Ağırlık','Fiyat'],[['Kırmızı','3 kg','400'],['Mavi','2 kg','450'],['Yeşil','1 kg','600']],(90,90,90)))),
P(A3,'Sınırdaki sayı girer mi?',[
 a('“En az 15 kişi.” Peki tam 15 kişi olursa? Soruların çoğu tam bu **sınır** noktasında kurulur.'),
 a('**Sınır girer:** en az 15, en çok 15, 15 ve üstü, 15 dâhil. Hepsinde 15 **olur**.',tablo([['en az 15','14 ✗','15 ✓','16 ✓'],['en çok 15','14 ✓','15 ✓','16 ✗']],w=(100,60,60,60))),
 a('**Sınır girmez:** 15’ten az, 15’in altı, 15’ten fazla, 15’i geçince. Hepsinde 15 **olmaz**.',tablo([['15’in altı','14 ✓','15 ✗','16 ✗'],['15’i geçince','14 ✗','15 ✗','16 ✓']],w=(100,60,60,60))),
 a('Saatte de aynıdır. “**En geç** 17.00’de” derse 17.00 olur, 17.05 olmaz.'),
 b('Birlikte: “Sıcaklık 30’u geçince lamba yanar.” Sıcaklık tam 30.','30, 30’u geçmiş mi? Hayır','lamba yanmaz','31 olsaydı yanardı')],
 q('“Depo 40 litrenin altına inince lamba yanar.” Depoda tam 40 litre su var. Lamba ne durumdadır?',['Yanar','Sönüktür','Bilinemez'],1,['Altına inmek, 40’tan az olmak demek. 40, 40’tan az mı?','Kural da sayı da verilmiş. 40’ı kurala sor.'],'Evet: 40, 40’ın altı değildir.'),
 [a('Bir merdiven basamağı düşün, adı 40. “Altına in” dediler. Basamağın üstünde duruyorsan henüz inmedin.')],
 q('Afişte “En az 12 yaşında olanlar katılabilir.” yazıyor. Asım 12 yaşında. Katılabilir mi?',['Evet','Hayır','Bir yıl sonra'],0,['“En az 12” sözünde 12’nin kendisi de vardır.','Beklemesi gerekmez. En küçük uygun yaş kaç?'],'Evet: en az 12, 12’den başlar.')),
P(A4,'Afiş ve küçük notlar',[
 a('Afişte her satır ayrı bir soruya cevap verir. Okurken soruyu kendin sor.',UC),
 b('Satırları soruyla eşleştir.','Ne? Uçurtma günü','Ne zaman? 3 Mayıs pazar, 13.00’ten 17.00’ye','Nerede? Göl kıyısı','Ne getireceğim? İp'),
 a('En alttaki **yıldızlı satıra** dikkat et. Küçük notlar kuralı değiştirir: rüzgâr esmezse gün değişiyor.'),
 a('Notu okumayan biri rüzgârsız günde boşuna yola çıkar. Sınavda da tuzak çoğu zaman bu küçük satırdadır.'),
 a('Bazen “Afişte hangi sorunun cevabı **yok**?” derler. Şıklardaki her soruyu afişe sor. Satır gösteremediğin cevaptır.'),
 b('Deneyelim.','Kaç saat sürecek? 13.00’ten 17.00’ye: var','Nerede? Göl kıyısı: var','Kim düzenliyor? Böyle bir satır yok')],
 q('Afişe göre katılacak kişi yanında ne getirmelidir?',['Çıta','Kâğıt','İp'],2,['“Bizden” diyenler çıtayı kendileri veriyor.','“Bizden” diyenler kâğıdı kendileri veriyor.'],'Evet: “ip sizden” diyor.',UC),
 [a('Afişteki “biz” düzenleyenler, “siz” sensin. “Çıta ve kâğıt **bizden**, ip **sizden**.” Demek ki çantana yalnız bir şey koyacaksın.')],
 q('3 Mayıs’ta hiç rüzgâr esmiyor. Afişe göre ne olur?',['Etkinlik iptal olur.','Etkinlik 10 Mayıs’ta yapılır.','Etkinlik 17.00’de başlar.'],1,['Yıldızlı satır “kalır” diyor. Yani başka güne geçiyor, iptal olmuyor.','17.00 bitiş saatiydi. Rüzgârla ilgili satıra bak.'],'Evet: yıldızlı satır günü değiştiriyor.',UC)),
P(A4,'Fiyat tablosu: kuralı doğru uygula',[
 a('Fiyat sorusunda sayılar çok, kurallar küçük yazılıdır. Önce kuralları oku.',BIS),
 b('Emir 2 saat bisiklet, bir de kask kiraladı.','2 saat, 3’ten az: saati 80','2 × 80 = 160','kask bir kez: 160 + 20','= 180 lira'),
 b('Sevim 5 saat kiraladı, kask almadı.','5 saat, 3’ten çok: saati 60','5 × 60 = 300 lira'),
 a('Sevim için 5 × 80 = 400 deseydin, **“3 saat ve üstü”** kuralını atlamış olurdun.'),
 a('Kask **bir kez** ödeniyor. 5 saat kiralasan da 20 lira. “Kişi başı, saat başı, bir kez, grup için” sözlerinin altını çiz.'),
 a('Satır satır yaz. Her satıra ne için ödendiğini yaz. Tek satırda hepsini yapmaya çalışırsan bir kural kaçar.')],
 q('3 saat bisiklet kiralayan, kask almayan biri kaç lira öder?',['240','180','200'],1,['80’den hesaplanınca 240 olur. 3 saat, “3 saat ve üstü”ne girer mi?','Kask eklenmiş. Bu kişi kask almadı.'],'Evet: 3 × 60 = 180.',BIS),
 [b('Kararı iki soruda ver.','Kaç saat? 3. “3 ve üstü” 3’ü de içine alır: saati 60','Kask var mı? Yok, ekleme','3 × 60')],
 q('4 saat bisiklet ve bir kask kiralayan biri kaç lira öder?',['260','340','320'],0,['Saati 80’den hesaplanmış. 4 saat, “3 saat ve üstü”ne girer.','Kask her saat için eklenmiş. Kask bir kez ödenir.'],'Evet: 4 × 60 = 240, 240 + 20 = 260.',BIS)),
P(A4,'Yönerge: sıra, tekrar, sayı',[
 a('**Yönerge**, bir işin nasıl yapılacağını adım adım söyler. Adımların **sırası** değişmez.',par([('1','Tepsiye bir yufka ser.'),('2','Üstüne peynir serp.'),('3','Peynirin üstüne yufka ser.'),('4','2. ve 3. adımı bir kez daha yap.')])),
 b('Son adım geri dönüş ister. Alttan üste ne oluştu?','1: yufka','2 ve 3: peynir, yufka','4 (tekrar): peynir, yufka','yufka, peynir, yufka, peynir, yufka'),
 a('1. adımı tekrarlama. Yönerge yalnız **2 ve 3** diyor.'),
 a('Yönergede “**her birine**” sözü çarpma ister. “Dört bacağın **her birine** ikişer vida tak.”'),
 b('Kaç vida gerekir?','4 bacak var','her birine 2 vida','4 × 2 = 8 vida'),
 a('Parça listesi verilirse gerekeni hesapla, kutudakiyle karşılaştır. 8 gerek, kutuda 7 var: **1 eksik**.')],
 q('“Üç rafın her birine dörder vida tak.” yönergesi için kaç vida gerekir?',['7','4','12'],2,['3 ile 4 toplanmış. Her raf ayrı ayrı 4 vida istiyor.','4, yalnız tek rafa yeter.'],'Evet: 3 × 4 = 12.'),
 [a('Rafları çiz, her birine 4 nokta koy, noktaları say.',S(98,*[R(60,8+i*28,200,20,BY,2)+''.join(f"<circle class='{B2}' cx='{90+j*47}' cy='{18+i*28}' r='5'/>" for j in range(4)) for i in range(3)]))],
 q('“Beş askının her birini ikişer çiviyle tuttur.” yönergesi için kaç çivi gerekir?',['10','7','5'],0,['5 ile 2 toplanmış. Her askı ayrı ayrı 2 çivi istiyor.','Her askıya bir çivi konmuş. Yönerge “ikişer” diyor.'],'Evet: 5 × 2 = 10.')),
P(A4,'Takvimde gün bulmak',[
 a('Takvimde sütunlar haftanın günleridir: Pzt pazartesi, Paz pazar. Bir günün bütün tarihleri **aynı sütunda**, alt alta durur.',takvim('HAZİRAN',1,30,(3,10,17,24))),
 a('Sarı kutular perşembeler: 3, 10, 17, 24. Her hafta **7 gün** eklenir.'),
 b('“Ayın **ikinci** pazartesisi” hangi gün? Pazartesi sütununa in.','ilk kutu boş, sayma','ilk pazartesi: 7','ikinci pazartesi: 14'),
 a('Tuzak burada. 7, takvimin ikinci **satırında** ama ayın **ilk** pazartesisi. Satırı değil, dolu kutuları say.'),
 a('“Ayın **son** cuması” için cuma sütununun en altındaki dolu kutuya bak: 25.'),
 b('“Çarşambaları toplanır. Ayın 16’sına rastlarsa ertesi güne kalır.” 15 Haziran’dan sonraki ilk toplama?','sonraki ilk çarşamba: 16','16’ya rastladı, ertesi gün','17 Haziran')],
 q('Haziranın üçüncü pazartesisi ayın kaçıdır?',['14','21','28'],1,['İlk satırda pazartesi kutusu boş. Dolu kutuları say: 7, 14…','Boş kutu değil, dolu kutular sayılır. Baştan say: 7, 14…'],'Evet: 7, 14, 21.',takvim('HAZİRAN',1,30)),
 [a('Pazartesi sütununu tek başına çiz. Boş kutunun üstünü karala. Kalanları 1, 2, 3 diye numarala.',tb(None,['Pzt','kaçıncı'],[['boş','sayma'],['7','1.'],['14','2.'],['21',('3.',B3)]],(80,100)))],
 q('Haziranın dördüncü salısı ayın kaçıdır?',['29','15','22'],2,['29, beşinci salı. Salıları baştan say: 1, 8…','15, üçüncü salı. Salıları baştan say: 1, 8…'],'Evet: 1, 8, 15, 22.',takvim('HAZİRAN',1,30))),
P(A4,'Zaman çubukları',[
 a('Hangi işin ne zaman başlayıp bittiği **çubuklarla** da gösterilir. Çubuğun sol ucu başlangıç, sağ ucu bitiştir.',cubuk(9,12,[('ayıklama',9,10),('kaynatma',10,11.5),('kavanoz',11,11.5)])),
 a('Reçel yapılıyor. Ayıklama 09.00’da başlayıp 10.00’da bitmiş. İki dik çizginin arası **yarım saat**.'),
 b('Çubuk yazıdan nasıl çizilir? “Kaynatma, ayıklama biter bitmez başlar, bir buçuk saat sürer.”','başlangıç: 10.00','bir buçuk saat: 1 saat 30 dakika','bitiş: 11.30'),
 b('“Kavanozlar, kaynatmanın bitmesine **yarım saat kala** ısıtılır.”','kaynatma 11.30’da bitiyor','yarım saat **önce**: 11.00','çubuk 11.00’de başlar'),
 a('“**Kala**” geriye sayar, “**sonra**” ileriye sayar. En çok bu iki söz karışır.'),
 a('Çubuklar üst üste biniyorsa iki iş **aynı anda** yapılıyor demektir. 11.00 ile 11.30 arasında hem kaynatma hem kavanoz var.')],
 q('Yemek 13.00’te pişmiş olacak. Sofra, pişmenin bitmesine yarım saat kala kurulmaya başlanacak. Sofra kaçta kurulmaya başlanır?',['13.30','12.30','13.00'],1,['Yarım saat ileri gidilmiş. “Kala” geriye saydırır.','13.00 pişmenin bittiği saat. Yarım saat önceye git.'],'Evet: 13.00’ten yarım saat önce.'),
 [a('Çizgi üstünde 13.00’e dur, yarım saat **sola** git.',S(64,L(40,28,280,28),*[L(x,22,x,34) for x in(80,160,240)],T(80,52,'12.00',13),T(160,52,'12.30',13),T(240,52,'13.00',13),f"<path class='c-vurgu' d='M236 20 Q200 0 166 18'/>"))],
 q('Tören 15.00’te bitecek. Çay, törenin bitmesine 15 dakika kala demlenecek. Çay kaçta demlenir?',['15.15','15.00','14.45'],2,['15 dakika ileri gidilmiş. “Kala” geriye saydırır.','15.00 törenin bittiği saat. 15 dakika önceye git.'],'Evet: 15.00’ten 15 dakika önce.')),
P(A4,'Yetişir miyim?',[
 a('Araç değiştirme ve gezi sorularında saatleri **zincir** gibi eklersin. Her halkanın sonunu yaz, sonraki oradan başlar.'),
 a('Otobüs 08.30’da merkeze varıyor. Öbür durağa yürümek **10 dakika**.',tb('Merkezden köye',['Sefer','Kalkış','Varış'],[['1','08.35','09.00'],['2','08.50','09.20'],['3','09.10','09.40']],(80,90,90))),
 b('Hangi sefere yetişilir?','durağa varış: 08.30 + 10 dakika = 08.40','1. sefer 08.35: kaçtı ✗','2. sefer 08.50: yetişilir'),
 a('3. sefere de yetişilir. Köyde **en geç 09.30’da** olman gerekiyorsa? 3. sefer 09.40’ta varıyor, geç kalır. Cevap 2. sefer.'),
 a('Demek ki iki ucu da denetle: Başta **yetişiyor muyum**, sonda **geç kalıyor muyum**?'),
 a('Dakikalar 60’ı geçince saat bir artar. 08.50’ye 20 dakika ekle: 08.70 olmaz, **09.10** olur.')],
 q('Tren 10.40’ta geldi. Müzeye yürümek 15 dakika sürüyor. Müzenin kapısına kaçta varılır?',['10.55','10.15','11.15'],0,['15, varış saatinin kendisi değil. 10.40’ın üstüne eklenir.','Fazla eklenmiş. 40 + 15 kaç dakika eder?'],'Evet: 40 + 15 = 55, saat 10.55.'),
 [a('Saatin yelkovanı 40’ta duruyor. Beşer beşer ilerlet: 45, 50, 55. Üç kez beş dakika, 15 dakika eder.')],
 q('Tur 09.45’te bitti. Çarşıya yürümek 25 dakika sürüyor. Çarşıya kaçta varılır?',['09.70','10.10','10.25'],1,['Bir saatte 60 dakika var. 09.60 olunca 10.00 yazılır.','25’in 15’i saati 10.00 yaptı. Geriye kaç dakika kaldı?'],'Evet: 15 dakika 10.00’a, 10 dakika sonrası.')),
P(A5,'Kroki ve yönler',[
 a('**Kroki**, bir yerin üstten bakılarak çizilmiş sade resmidir. Yol bulmak için önce yönleri bilmek gerekir.',pusula()),
 a('Haritada çoğu zaman yukarısı **kuzeydir**. O zaman aşağısı güney, sağ taraf doğu, sol taraf batı olur.'),
 a('Krokide **K** harfli bir ok varsa ona bak. Ok hangi yana bakıyorsa kuzey orasıdır.',koy('Meydan')),
 b('Meydanın kuzeyinde ne var?','meydana parmağını koy','K oku yukarıyı gösteriyor','bir yukarısı: okul'),
 a('Soruda “**neyin** kuzeyi” dendiğine dikkat et. Okul, meydanın kuzeyindedir. Ama meydan, okulun **güneyindedir**. Baktığın yer değişince yön de değişir.')],
 q('Krokiye göre meydanın doğusunda ne vardır?',['Fırın','Köprü','Okul'],1,['Fırın sol tarafta. Yukarısı kuzeyken sol taraf batıdır.','Okul yukarıda, yani kuzeyde.'],'Evet: doğu sağ taraftır.',koy('Meydan')),
 [a('Pusulayı krokinin üstüne koy, ortası meydana gelsin. Doğu kolu sağa uzanır. Ucu hangi yere değiyor?',pusula())],
 q('Krokiye göre bakkalın batısında ne vardır?',['Postane','Park','Meydan'],0,['Park sağ tarafta, yani doğuda.','Meydan yukarıda, yani kuzeyde.'],'Evet: batı sol taraftır.',koy('Bakkal'))),
P(A5,'Sağa dön, sola dön',[
 a('Yol tarifinde “sağa dön” derlerse **yürüyen kişinin** sağı kastedilir. Kâğıdın sağı değil. Önce hangi yöne baktığını bul.'),
 a('Siyah ok baktığı yön, kırmızı ok sağı.',yuru()),
 a('Güneye yürüyenin sağı **batı** oluyor, yani kâğıdın solu. Şaşırırsan kâğıdı çevir. Yürüdüğün yön yukarı gelsin.'),
 a('**Sol**, sağın tam karşısıdır. Kuzeye bakanın sağı doğu, solu batıdır.'),
 b('Birlikte: Kuzeye 2 sokak yürü. Sağa dön, 1 sokak. Yeniden sağa dön, 1 sokak.','kuzeye 2','kuzeye bakanın sağı doğu: doğuya 1','doğuya bakanın sağı güney: güneye 1'),
 a('Çizince böyle olur. Her dönüşten sonra **yeni yönünü** kenara yaz.',sokak(3,3,[(2,0,'çıkış','alt'),(3,1,'varış','sag')],[(2,0),(2,2),(3,2),(3,1)]))],
 q('Doğuya doğru yürüyorsun ve sağa döndün. Artık hangi yöne gidersin?',['Kuzeye','Batıya','Güneye'],2,['Kuzey, doğuya bakanın solunda kalır.','Batı arkanda kalır. Oraya dönmek için iki kez dönmen gerekir.'],'Evet: doğuya bakanın sağı güneydir.'),
 [a('Kalk, sağ kolunu yana aç. Kapıya bak: kapı doğu olsun. Kolunun gösterdiği yer güneydir. Kâğıtta bu, aşağıdır.',S(100,f"<circle class='{B2}' cx='150' cy='40' r='9'/>",okc(160,40,200,40),okc(150,50,150,80,'c-vurgu'),T(206,45,'doğu',13,a='start'),T(150,96,'güney',13)))],
 q('Güneye doğru yürüyorsun ve sola döndün. Artık hangi yöne gidersin?',['Batıya','Doğuya','Kuzeye'],1,['Batı, güneye bakanın sağında kalır.','Kuzey arkanda kalır. Oraya dönmek için iki kez dönmen gerekir.'],'Evet: güneye bakanın solu doğudur.')),
P(A5,'Krokide yolun uzunluğu',[
 a('Kareli krokilerde her kare kenarının kaç metre olduğu yazar. Yolu bulmak için **kenar say**, sonra çarp.',sokak(3,3,[(0,0,'ev','sol'),(3,2,'okul','sag')],alt='bir kare kenarı = 50 metre')),
 a('Yalnız çizgilerin üstünden gidebilirsin. Karenin içinden **çapraz** geçemezsin.'),
 b('Evden okula en kısa yol:','sağa 3 kenar','yukarı 2 kenar','3 + 2 = 5 kenar','5 × 50 = 250 metre'),
 a('Önce yukarı, sonra sağa gitsen de 5 kenar eder. Geri dönmedikçe yolların uzunluğu **aynıdır**.',sokak(3,3,[(0,0,'ev','sol'),(3,2,'okul','sag')],[(0,0),(1,0),(1,2),(3,2)],alt='1 sağa, 2 yukarı, 2 sağa: yine 5 kenar')),
 a('Arada bir yere **uğranacaksa** yolu ikiye böl. Önce oraya, sonra oradan ötekine say. İkisini topla.')],
 q('Köprüden pazara en kısa yol kaç metredir?',['400','300','4'],0,['Yalnız sağa gidilen sayılmış. Yukarı çıkılan kenarı da ekle.','4, kenar sayısı. Her kenar 100 metre.'],'Evet: 3 + 1 = 4 kenar, 4 × 100 = 400.',sokak(3,2,[(0,0,'köprü','sol'),(3,1,'pazar','sag')],alt='bir kare kenarı = 100 metre')),
 [a('Parmağını köprüye koy, çizgiden çizgiye yürü. Her kenarda bir say: bir, iki, üç, sonra yukarı dört. Her sayışta 100 metre yürüdün.')],
 q('Çeşmeden bahçeye en kısa yol kaç metredir?',['100','4','200'],2,['Yalnız sağa ya da yalnız yukarı sayılmış. İkisini de say.','4, kenar sayısı. Her kenar 50 metre.'],'Evet: 2 + 2 = 4 kenar, 4 × 50 = 200.',sokak(2,3,[(0,0,'çeşme','sol'),(2,2,'bahçe','sag')],alt='bir kare kenarı = 50 metre'))),
P(A5,'Resim ne anlatmak istiyor?',[
 a('Bazı sorularda sayı yoktur, bir **resim** vardır. “Bu resim neyi anlatıyor?” diye sorarlar.',damla()),
 b('Önce yalnız **gördüğünü** yaz.','su damla damla düşüyor','altında kaya var','damlaların düştüğü yerde kaya oyulmuş'),
 b('Sonra aralarındaki **bağı** kur.','damla küçük ve yumuşak','kaya büyük ve sert','yine de damla kayayı oymuş, çünkü sürekli düşmüş'),
 a('En sonunda insana çevir: Küçük ama **sürekli** bir çaba, büyük engelleri aşabilir. Resmin **iletisi**, yani vermek istediği düşünce budur.'),
 a('Şıkları resme sor. Resimde **olmayan** bir şeyi anlatan şıkkı ele. “Su israf edilmemeli.” güzel bir söz ama bu resim onu göstermiyor.')],
 q('Bu resim hangi düşünceyi anlatır?',['Küçükler birleşince büyüğü dengeleyebilir.','Büyük olan hep ağır basar.','Taş toplamak zor bir iştir.'],0,['Terazinin kolu düz duruyor. Büyük taş ağır basmamış.','Resimde taş toplayan kimse yok. İki kefeyi karşılaştır.'],'Evet: altı küçük taş, bir büyük taşa eşit gelmiş.',terazi()),
 [b('Gördüğünü yaz.','sol kefe: bir büyük taş','sağ kefe: altı küçük taş','terazi düz: iki yan eşit'),
  a('Demek ki küçükler **birlikte** büyüğün ağırlığına ulaşmış.')],
 q('Bu resim hangi düşünceyi anlatır?',['Ağaçlar kesilmemelidir.','Her tohum aynı hızla büyür.','Büyük şeyler küçük bir başlangıçla doğar.'],2,['Güzel bir söz ama resimde ağaç kesen yok.','Resimde tek tohum var. Hız karşılaştırılmıyor.'],'Evet: tohum, fidan, sonra koca ağaç.',tohum())),
P(A5,'Soruya nereden başlarım?',[
 a('Şekil kalabalık olabilir. Hepsini ezberlemeye çalışma. Şu sırayı izle.'),
 b('Beş adım:','1. başlığı ve birimi oku','2. soru kökünü oku, ne istediğini çiz','3. yalnız ilgili satıra ya da sütuna git','4. küçük notları oku','5. hesabı yaz, şıkkı şekilde denetle'),
 a('Kökteki söz işini belirler.',tablo([['kaç fazla, fark','çıkar'],['en çok artmış','farkları yaz'],['çıkarılamaz','yeri olmayanı ara'],['koşullara uyan','tek tek ele'],['en az, en geç','sınıra dikkat']],w=(140,150))),
 a('“**Çıkarılamaz, yanlıştır, uyuşmaz**” gibi olumsuz sözlerin altını çiz. O zaman üç şık doğrudur, sen **uymayanı** ararsın.'),
 a('Uzun metin varsa içinden yalnız **koşulları** ve **sayıları** al, kâğıda alt alta yaz. Kalanı çoğu zaman hikâyedir.')],
 q('“Bu grafikten hangisi çıkarılamaz?” sorusunda ne ararsın?',['Grafikteki en büyük sayıyı','Grafikte yeri olmayan yargıyı','Grafiğe uyan yargıyı'],1,['Kökte sayı sorulmuyor. “Çıkarılamaz” sözüne bak.','“Çıkarılamaz” olumsuz. Uyan yargılar çıkarılabilir.'],'Evet: grafikte gösteremediğin yargı cevaptır.'),
 [a('Her şık için parmağını grafiğe koy. “İşte burada.” diyebildiklerine artı koy. Parmağının havada kaldığı şık cevaptır.')],
 q('“Satış en çok hangi ay artmıştır?” sorusunda ilk iş nedir?',['En uzun sütunu seçmek','Bütün ayları toplamak','Aylar arasındaki farkları yazmak'],2,['En uzun sütun en çok satışı gösterir, en çok artışı değil.','Kökte “toplam” sözü yok. “Artmıştır” sözüne bak.'],'Evet: artış, iki ay arasındaki farktır.')),
P(A5,'Hepsi birlikte: tablo, not, koşul',[
 a('Şimdi sınavdaki gibi bir soru çözelim. Önce tabloyu ve altındaki notları oku.',TUR()),
 a('Cemre, 10 yaşındaki oğluyla **pazartesi** günü geliyor. **En geç 12.00’de** kıyıda olmaları gerek. Hangi tura binerler, kaç lira öderler?'),
 b('**Koşulları yaz.**','gün: pazartesi','bitiş: en geç 12.00','kişiler: bir yetişkin, bir 10 yaş'),
 b('**Turları ele.**','Ada: pazartesi yok (not) ✗','Akşam: 17.00’de başlıyor, geç ✗','Kısa: 10.00 + 45 dakika = 10.45, uygun'),
 b('**Ücreti bul.**','Cemre: 60','oğlu 12’den küçük: yarısı, 60 ÷ 2 = 30','60 + 30 = 90 lira'),
 a('Notları okumasaydın Ada turunu elemek için gün bilgisini kaçırır, ücrette de 60 + 60 = 120 derdin.'),
 a('Bir soruda dört iş yaptın: tablo okudun, koşul eledin, saat topladın, fiyat hesapladın. Hepsi öğrendiğin küçük adımlar.')],
 q('Bir yetişkin ile 8 yaşındaki bir çocuk Akşam turuna biniyor. Toplam kaç lira öderler?',['160','120','80'],1,['İkisi de tam ücret saymış. Alttaki ilk nota bak.','80, yalnız yetişkinin ücreti. Çocuğunkini de ekle.'],'Evet: 80 + 40 = 120.',TUR()),
 [b('Kişileri ayrı satıra yaz.','yetişkin: Akşam turu 80','çocuk 8 yaşında, 12’den küçük: 80’in yarısı 40','topla')],
 q('Bir yetişkin ile 11 yaşındaki bir çocuk salı günü Ada turuna biniyor. Toplam kaç lira öderler?',['150','200','100'],0,['İkisi de tam ücret saymış. Alttaki ilk nota bak.','100, yalnız yetişkinin ücreti. Çocuğunkini de ekle.'],'Evet: 100 + 50 = 150.',TUR())),
]

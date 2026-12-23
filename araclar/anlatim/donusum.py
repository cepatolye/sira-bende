from ortak import *
# --- şekil yardımcıları (birimle çalışır; koordinatlar hesaplanır) ---
def H(x,y,s,f=13,a='middle'):  # zemini açılmış yazı: kareli zeminde çizgiye binmez
    return f"<text class='c-yazi' x='{x:g}' y='{y:g}' font-size='{f}' text-anchor='{a}' style='stroke:var(--yuzey);stroke-width:5;stroke-linejoin:round;paint-order:stroke'>{s}</text>"
def ok(p):
    d='M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in p);(x1,y1),(x2,y2)=p[-2:];t=math.atan2(y2-y1,x2-x1);u=8
    k=[(x2-u*math.cos(t+s),y2-u*math.sin(t+s)) for s in(.5,-.5)]
    return f"<path class='c-cizgi' d='{d} M{k[0][0]:.1f} {k[0][1]:.1f} L{x2:.1f} {y2:.1f} L{k[1][0]:.1f} {k[1][1]:.1f}'/>"
def kes(x,y,X,Y,c='c-cizgi'):return f"<line class='{c}' x1='{x:g}' y1='{y:g}' x2='{X:g}' y2='{Y:g}' stroke-dasharray='5 5'/>"
def pol(p,c='c-dolu'):return f"<polygon class='{c}' points='"+' '.join(f'{x:.1f},{y:.1f}' for x,y in p)+"'/>"
def tek(x,y,c='c-dolu2',r=5.5):return f"<circle class='{c}' cx='{x:g}' cy='{y:g}' r='{r}'/>"
# öğeler: (katman, X, Y, u) -> svg
def Nk(x,y,ad='',dx=0,dy=-10,c='c-dolu2'):
    f=lambda X,Y,u:[(4,tek(X(x),Y(y),c))]+([(5,H(X(x)+dx,Y(y)+dy,ad))] if ad else [])
    f.n=(x,y);return f
def Cg(p,c='c-dolu'):return lambda X,Y,u:[(0,pol([(X(a_),Y(b_)) for a_,b_ in p],c))]
def uzak(x,y,G):  # (x,y) merkezli yazı kutusunun doğru parçalarına en kısa uzaklığı
    e=99
    for (a1,b1),(a2,b2) in G:
        for i in range(61):
            t=i/60;e=min(e,math.hypot(max(abs(a1+(a2-a1)*t-x)-4,0),max(abs(b1+(b2-b1)*t-y)-4.5,0)))
    return e
def Ok(*p):  # uçta nokta varsa ok noktanın kenarında başlar ve biter
    def f(X,Y,u):
        w=[(X(a_),Y(b_)) for a_,b_ in p]
        def it(i,j,r):
            (x,y),(X2,Y2)=w[i],w[j];m=math.hypot(X2-x,Y2-y);w[i]=(x+(X2-x)*r/m,y+(Y2-y)*r/m)
        if p[0] in f.N:it(0,1,6)
        if p[-1] in f.N:it(-1,-2,7)
        return [(3,ok(w))]
    f.N=set();f.yol=p;return f
def Kc(*p):
    f=lambda X,Y,u:[(2,kes(X(p[0][0]),Y(p[0][1]),X(p[1][0]),Y(p[1][1])))]
    f.yol=p;return f
def Yz(x,y,s,f=13):return lambda X,Y,u:[(5,H(X(x),Y(y)+4.5,s,f))]
def Ay(x=None,y=None,ad='ayna',ara=None,yer=None):
    def g(X,Y,u):
        if x is not None:
            A,B=ara;o=[(3,L(X(x),Y(A),X(x),Y(B),'c-vurgu'))]
            return o+([(5,H(X(x),Y(B)-6,ad))] if ad else [])
        A,B=ara;return [(3,L(X(A),Y(y),X(B),Y(y),'c-vurgu'))]+([(5,H(X(B if yer is None else yer)-16,Y(y)-7,ad))] if ad else [])
    return g
def zemin(x1,x2,y1,y2,ic,u,eks,ust=10,alt=8):
    x0=160-(x2-x1)*u/2;X=lambda x:x0+(x-x1)*u;Y=lambda y:ust+(y2-y)*u;h=(y2-y1)*u+ust+alt;o=[]
    for i in range(x1,x2+1):o.append((1,L(X(i),Y(y1),X(i),Y(y2),'c-ince')))
    for j in range(y1,y2+1):o.append((1,L(X(x1),Y(j),X(x2),Y(j),'c-ince')))
    if eks:
        G=[((X(p[0]),Y(p[1])),(X(q_[0]),Y(q_[1]))) for f in ic if hasattr(f,'yol') for p,q_ in zip(f.yol,f.yol[1:]) if not(p[1]==q_[1]==0 or p[0]==q_[0]==0)]
        def yer(x,y,K):return max(K,key=lambda k:(min(uzak(x+k[0],y+k[1],G),2.5),-abs(k[0])-abs(k[1])))
        o+=[(2,ok([(X(x1),Y(0)),(X(x2)+4,Y(0))])),(2,ok([(X(0),Y(y1)),(X(0),Y(y2)-4)])),(5,H(X(x2)+13,Y(0)+4,'x',14)),(5,H(X(0)+12,Y(y2)+1,'y',14))]
        for i in range(x1,x2):
            if i and i%eks==0:k=yer(X(i),Y(0)+11,[(0,0),(9,0),(-9,0),(12,0),(-12,0)]);o.append((2,H(X(i)+k[0],Y(0)+15,str(i).replace('-','−'),12)))
        for j in range(y1,y2):
            if j and j%eks==0:k=yer(X(0)-10,Y(j),[(0,0),(0,-9),(0,9),(0,-11),(0,11)]);o.append((2,H(X(0)-6,Y(j)+4+k[1],str(j).replace('-','−'),12,'end')))
        o.append((2,H(X(0)-6,Y(0)+15,'0',12,'end')))
    N={f.n for f in ic if hasattr(f,'n')}
    for f in ic:
        if hasattr(f,'N'):f.N=N
        o+=f(X,Y,u)
    return S(round(h),*[s for _,s in sorted(o,key=lambda t:t[0])])
def KS(x1,x2,y1,y2,*ic,u=None,eks=1):
    u=u or min(28,282//(x2-x1));return zemin(x1,x2,y1,y2,ic,u,eks,14)
def KZ(w,h,*ic,u=None,ust=8):return zemin(0,w,0,h,ic,u or min(26,300//w),0,ust)
def El(x,y,mx=1,my=1,k=1):return [(x+mx*a_*k,y+my*b_*k) for a_,b_ in[(0,0),(2,0),(2,1),(1,1),(1,3),(0,3)]]
def sd(a_,b_,bas=None,son=None,yaz=None):
    g=280/(b_-a_);X=lambda v:20+(v-a_)*g;v0=bas is not None;y=58 if v0 else 20;o=[L(8,y,312,y)]
    for v in range(a_,b_+1):o+=[L(X(v),y-5,X(v),y+5),T(X(v),y+22,str(v).replace('-','−'),13)]
    if v0:
        o+=[ok([(X(bas),30),(X(son),30)]),kes(X(bas),30,X(bas),y),kes(X(son),30,X(son),y),tek(X(bas),y),tek(X(son),y,'c-dolu3'),T((X(bas)+X(son))/2,20,yaz or f"{abs(son-bas)} adım {'sağa' if son>bas else 'sola'}",13)]
    else:o.append(tek(X(0),y))
    return S(y+30,*o)
def bs(yaz,sekil,*satir):return {**b(yaz,*satir),'sekil':sekil}
def serit(boy,noktalar,izler=(),alt=None,oklar=(),olcu=()):
    k=288/boy;X=lambda v:16+v*k;o=[R(16,44,288,34,'c-dolu',0)]
    for v,ad in izler:o+=[L(X(v),36,X(v),86,'c-vurgu'),T(X(v),102,ad,12)]
    for v,ad,c in noktalar:o+=[tek(X(v),61,c,6),T(X(v),32,ad,12)]
    y=122
    for v,w,ad in olcu:o+=[L(X(v),y-5,X(v),y+5),L(X(w),y-5,X(w),y+5),L(X(v),y,X(w),y),T((X(v)+X(w))/2,y+17,ad,12)];
    return S(146 if olcu else 108,*o)
def harf(x,y,s,f=54,ters=0,c='c-yazi'):
    t=f"<text class='c-yazi' x='{x}' y='{y}' font-size='{f}' text-anchor='middle'>{s}</text>"
    return f"<g transform='translate({2*x} 0) scale(-1 1)'>{t}</g>" if ters else t
def aynayaz(s):
    o=[L(160,8,160,84,'c-vurgu'),T(160,102,'ayna',13),T(80,102,'yazı',13),T(240,102,'görüntü',13)]
    n=len(s);
    for i,h in enumerate(s):
        d=30+(n-1-i)*40;o+=[harf(160-d,64,h,48),harf(160+d,64,h,48,1)]
    return S(108,*o)
def rakam(x,y,d,w=34,h=60,ters=0):
    P={'a':((0,0),(1,0)),'b':((1,0),(1,.5)),'c':((1,.5),(1,1)),'d':((0,1),(1,1)),'e':((0,.5),(0,1)),'f':((0,0),(0,.5)),'g':((0,.5),(1,.5))}
    Z={'0':'abcdef','1':'bc','2':'abged','5':'afgcd','8':'abcdefg'}[d];o=[]
    for z in Z:
        (a1,b1),(a2,b2)=P[z]
        if ters:a1,a2=1-a1,1-a2
        o.append(L(x+a1*w,y+b1*h,x+a2*w,y+b2*h).replace('/>'," style='stroke-width:5'/>"))
    return ''.join(o)
def saatler():
    o=[L(16,82,304,82,'c-ince'),T(28,46,'saat',12),T(28,124,'ayna',12)]
    for i,h in enumerate('01825'):x=68+i*50;o+=[rakam(x,14,h,28,54),rakam(x,94,h,28,54,1)]
    return S(160,*o)
def saatayna():
    o=[L(160,8,160,82,'c-vurgu'),T(80,104,'gerçek saat',13),T(240,104,'aynada',13)]
    for k,h in zip((0,1,2.5,3.5),'1025'):x=14+k*32;o+=[rakam(x,18,h,20,46),rakam(300-(x-20)-20,18,h,20,46,1)]
    o+=[tek(14+2*32+6,64,'c-dolu2',3),tek(320-(14+2*32+6),64,'c-dolu2',3)]
    return S(112,*o)
def ucgen(x,y,b_,mx=1,my=1,c='c-dolu2'):return pol([(x,y),(x+mx*b_,y),(x,y+my*b_)],c)
def acilim():
    o=[]
    # 1: dört kat (sol üst çeyrek), 2: alt yarı açıldı, 3: sağ yarı açıldı
    o+=[R(12,26,48,48,'c-dolu',0),ucgen(20,34,18),T(36,16,'katlı',13)]
    o+=[ok([(70,74),(92,74)])]
    o+=[R(104,26,48,96,'c-dolu',0),L(104,74,152,74,'c-vurgu'),ucgen(112,34,18),ucgen(112,114,18,1,-1),T(128,16,'1. açılış',13)]
    o+=[ok([(162,74),(184,74)])]
    o+=[R(196,26,96,96,'c-dolu',0),L(244,26,244,122,'c-vurgu'),ucgen(204,34,18),ucgen(204,114,18,1,-1),ucgen(284,34,18,-1,1),ucgen(284,114,18,-1,-1),T(244,16,'2. açılış',13)]
    o+=[T(36,142,'1 kesik',13),T(128,142,'2 kesik',13),T(244,142,'4 kesik',13)]
    return S(148,*o)
def katlama():
    o=[R(12,22,96,96,'c-dolu',0),kes(60,22,60,118),ok([(92,60),(28,60)]),T(60,138,'sağı sola',13)]
    o+=[R(140,22,48,96,'c-dolu',0),kes(140,70,188,70),ok([(164,106),(164,34)]),T(164,138,'altı üste',13)]
    o+=[R(232,22,48,48,'c-dolu',0),ucgen(240,30,18),T(256,90,'kes',13),T(256,138,'4 kat',13)]
    return S(144,*o)
def fayans(n,goster=None):
    u=300/n;o=[]
    for i in range(n):
        x=10+i*u;m=i%2;z=u-14;o.append(R(x,6,u,u,'c-cizgi',0));X=lambda t:x+u-7-t*z if m else x+7+t*z
        o.append(pol([(X(0),6+7+z),(X(.75),6+7+z),(X(.75),6+7+z*.68),(X(.3),6+7+z*.68),(X(.3),6+7),(X(0),6+7)],'c-dolu3' if m else 'c-dolu'));o.append(T(x+u/2,u+24,str(i+1),14))
    return S(round(u+32),*o)
def motifler():
    k=2.9;o=[R(10,30,100*k,40,'c-cizgi',0)]
    for i in range(7):o+=[R(10+i*15*k,36,10*k,28,'c-dolu' if i==0 else 'c-dolu3',2),T(10+(i*15+5)*k,55,str(i+1),14)]
    o+=[T(10+5*k,22,'10 cm',12),L(10,86,10,96),L(10+15*k,86,10+15*k,96),L(10,91,10+15*k,91),T(10+7.5*k+6,112,'15 cm',12),T(200,112,'şeridin tamamı 100 cm',12)]
    return S(118,*o)
def uc34():
    return KZ(8,5,Cg([(2,1),(6,1),(6,4)]),Yz(4,.45,'yatay: 4'),Yz(7.1,2.5,'dikey: 3'),Yz(3.2,2.9,'eğik: ?'),u=30)
def birimkare():
    o=[R(20,20,100,100,'c-dolu',0),T(70,75,'1 birimkare',13),T(70,14,'20 cm',13),T(142,75,'20 cm',13),ok([(170,70),(196,70)])]
    o.append(T(252,64,'20 × 20',16));o.append(T(252,88,'400 cm²',16));return S(128,*o)
def boyayna():
    o=[L(160,20,160,92,'c-vurgu'),T(160,14,'ayna',13)]
    for x,c,ad in((60,'c-dolu','sen'),(260,'c-dolu3','görüntün')):o+=[f"<circle class='{c}' cx='{x}' cy='44' r='10'/>",R(x-9,56,18,34,c),T(x,16,ad,13)]
    o+=[L(60,106,260,106)]+[L(x,101,x,111) for x in(60,160,260)]+[T(110,126,'2 m',14),T(210,126,'2 m',14)]
    return S(132,*o)
B1_,B2_,B3_,B4_,B5_='Noktanın yeri','Kaydırmak: öteleme','Aynalamak: yansıma','Art arda işlemler','Sınavdaki gibi'
M='c-dolu';Y3='c-dolu3'
parca=[
P(B1_,'Sayı doğrusunda yürümek',[
 a('Bu konuda şekiller bir yerden başka yere gidecek. Önce sayıların üstünde yürümeyi hatırlayalım.'),
 a('Düz bir yol çiz, ortasına 0 yaz. Sağ tarafta **artı** sayılar, sol tarafta **eksi** sayılar durur. Buna sayı doğrusu denir.',sd(-5,5)),
 a('Sağa gitmek **toplamaktır**. 2’de dur, 3 adım sağa git: 2 + 3 = 5',sd(-5,5,2,5)),
 a('Sola gitmek **çıkarmaktır**. 2’de dur, 6 adım sola git: 2 − 6 = −4. Sıfırı geçince eksi tarafa düştün.',sd(-5,5,2,-4)),
 b('Eksi taraftan sağa gidelim: −3 + 5','−3’te dur','5 adım sağa: −2, −1, 0, 1, 2','sonuç: 2'),
 b('Eksi taraftayken sola gidersen sıfırdan daha da uzaklaşırsın: −2 − 3','−2’de dur','3 adım sola: −3, −4, −5','sonuç: −5')],
 q('−4’te duruyorsun. 6 adım sağa gittin. Hangi sayıdasın?',['2','−10','10'],0,['Bu, sola 6 adım gitmek olurdu. Sağa giderken önce sıfıra yaklaşırsın.','Baştaki eksi unutulmuş. Yola 4’ten değil, −4’ten başla.'],'Evet: −3, −2, −1, 0, 1, 2.'),
 [a('Bir binayı düşün. Zemin kat 0, bodrumlar eksi. Bodrumun 4. katındasın: −4. Asansörle 6 kat çıkıyorsun.'),
  b('Katları say.','4 kat çıkınca zemindesin: 0','6 kattan 2 kat kaldı','2 kat daha çık: 2. kat')],
 q('3’te duruyorsun. 5 adım sola gittin. Hangi sayıdasın?',['8','2','−2'],2,['Bu, sağa gitmek olurdu. Sola giderken sayı küçülür.','Büyükten küçük çıkarılmış. 3’ten başla: 2, 1, 0… iki adım daha var.'],'Evet: 2, 1, 0, −1, −2.')),
P(B1_,'Bir noktanın adresi',[
 a('Sinemada yerini iki bilgiyle bulursun: sıra ve koltuk. Kâğıttaki bir noktanın yeri de iki sayıyla söylenir.'),
 a('Bir sayı doğrusunu yatay, birini dikey koy. Sıfırları üst üste gelsin. Yatay olana **x ekseni**, dikey olana **y ekseni** denir.',KS(-4,5,-3,4)),
 a('İkisinin kesiştiği yer **başlangıç noktasıdır**. Bir noktayı bulmak için yola hep oradan çıkarız.'),
 a('A noktasına gidelim. Başlangıçtan 3 sağa, sonra 2 yukarı. A’nın adresi **(3, 2)** olur.',KS(-1,6,-1,4,Ok((0,0),(3,0)),Ok((3,0),(3,2)),Nk(3,2,'A(3, 2)',22,-9),u=30)),
 a('İlk sayının adı **apsis**: sağa ya da sola gidiş. İkinci sayının adı **ordinat**: yukarı ya da aşağı gidiş. İkisine birden **koordinat** denir.'),
 a('Sıra önemli: önce sağ-sol, sonra yukarı-aşağı. (3, 2) ile (2, 3) farklı yerlerdir.',KS(-1,6,-1,5,Nk(3,2,'(3, 2)',24,5),Nk(2,3,'(2, 3)',0,-10,Y3),u=28)),
 b('Birlikte: (4, 1) noktasını bulalım.','başlangıçta dur','ilk sayı 4: dört sağa git','ikinci sayı 1: bir yukarı çık')],
 q('Şekildeki K noktasının adresi hangisidir?',['(4, 1)','(1, 5)','(1, 4)'],2,['Sayılar yer değiştirmiş. İlk yazılan sağa gidiştir: kaç kare sağda?','Sağa gidiş doğru. Yukarı çıkarken çizgileri yeniden say.'],'Evet: 1 sağa, 4 yukarı.',KS(-1,6,-1,6,Nk(1,4,'K',14,-6),u=26)),
 [a('Noktadan aşağı düz in. x ekseninde hangi sayıya geldin? Onu ilk yaz. Sonra noktadan sola git. y ekseninde hangi sayıya geldin? Onu ikinci yaz.',KS(-1,6,-1,4,Kc((5,3),(5,0)),Kc((5,3),(0,3)),Nk(5,3,'(5, 3)',0,-10),u=30))],
 q('Bir nokta için başlangıçtan 2 sağa, 6 yukarı gittin. Adresi nedir?',['(2, 6)','(6, 2)','(8, 0)'],0,['Sıra ters. Önce sağ-sol, sonra yukarı-aşağı yazılır.','İki sayı toplanmaz, ikisi ayrı yöndür. İkisini de yaz.'],'Evet: önce 2, sonra 6.')),
P(B1_,'Sol ve aşağı: eksi sayılar',[
 a('Nokta her zaman sağda ve yukarıda olmaz. **Sola** gidersen ilk sayı eksi olur. **Aşağı** inersen ikinci sayı eksi olur.'),
 a('B için 3 sola, 2 yukarı gittik: **(−3, 2)**. C için 4 sağa, 1 aşağı gittik: **(4, −1)**.',KS(-5,6,-3,4,Ok((0,0),(-3,0)),Ok((-3,0),(-3,2)),Ok((0,0),(4,0)),Ok((4,0),(4,-1)),Nk(-3,2,'B(−3, 2)',0,-10),Nk(4,-1,'C(4, −1)',0,20,Y3))),
 b('Birlikte: (−4, −2) nerede?','ilk sayı −4: dört sola','ikinci sayı −2: iki aşağı','yani sol altta'),
 a('Sayılardan biri 0 olursa o yönde **hiç yürümedin** demektir. (0, 3) noktası y ekseninin üstündedir. (−4, 0) noktası x ekseninin üstündedir.',KS(-5,4,-2,4,Nk(0,3,'(0, 3)',26,4),Nk(-4,0,'(−4, 0)',4,-10,Y3)))],
 q('Başlangıçtan 5 sola, 3 aşağı gittin. Neredesin?',['(−5, 3)','(−5, −3)','(−3, −5)'],1,['Sola gidiş doğru yazılmış. Aşağı inmek de eksi yöndür.','Sıra ters. Önce sağ-sol, sonra yukarı-aşağı yazılır.'],'Evet: sol eksi, aşağı eksi.'),
 [a('Kâğıda bir artı işareti çiz. Sağ kola +, sol kola −, üst kola +, alt kola − yaz. Noktan hangi taraftaysa işaretini oradan oku.',S(130,L(100,64,220,64),L(160,12,160,116),T(236,70,'+',20),T(84,70,'−',20),T(178,26,'+',20),T(178,118,'−',20)))],
 q('(2, −4) noktasına gitmek için ne yaparsın?',['2 sola, 4 yukarı','4 sağa, 2 aşağı','2 sağa, 4 aşağı'],2,['İşaretler ters okunmuş. 2’nin önünde eksi yok, 4’ün önünde var.','Sıra ters. İlk sayı sağ-sol gidiştir.'],'Evet: 2 artı, sağa. −4 eksi, aşağı.')),
P(B1_,'Uzaklığı kare sayarak bulmak',[
 a('İki nokta aynı hizadaysa aradaki **kareleri** say. Her kare 1 birimdir. Noktanın durduğu çizgiyi değil, attığın adımı sayarsın.',KZ(9,3,Ok((2,1),(7,1)),Nk(2,1,'A'),Nk(7,1,'B',0,-10,Y3),Yz(4.5,1.6,'5 kare: 5 birim'),u=30)),
 bs('Kare çizili değilse sağdakinden soldakini çıkar. Biri −2’de, öbürü 4’te olsun.',sd(-5,5,-2,4,'6 birim'),'4 − (−2)','iki eksi yan yana gelince artı olur: 4 + 2','6 birim'),
 a('Uzaklık bir boydur, **eksi çıkmaz**. Sola da gitsen 6 adım 6 adımdır.'),
 a('Noktanın bir **doğruya** uzaklığı ise dik ölçülür. Doğruya eğik değil, dümdüz git.',KZ(9,4,Ay(x=7,ara=(0,4),ad=''),Ok((2,2),(7,2)),Kc((2,2),(7,.3)),Nk(2,2,'P'),Yz(4.4,2.55,'dik yol'),Yz(4.2,.5,'eğik yol: olmaz',12),u=30)),
 bs('(−4, 3) noktası eksenlere ne kadar uzak?',KS(-5,3,-1,4,Ok((-4,3),(0,3)),Ok((-4,3),(-4,0)),Nk(-4,3,'(−4, 3)',0,-10),Yz(-2,3.5,'4'),Yz(-3.6,1.5,'3'),u=30),'y eksenine git: 4 birim','x eksenine in: 3 birim')],
 q('Biri −3’te, öbürü 5’te duran iki nokta arası kaç birimdir?',['2','8','−8'],1,['Bu 5 − 3 olur. Biri sıfırın solunda: önce sıfıra kadar, sonra öbürüne kadar say.','Sayı doğru ama uzaklık bir boydur, eksi olmaz.'],'Evet: sıfıra 3, sonra 5 daha. 3 + 5 = 8.'),
 [a('Sıfırı bir köprü gibi düşün. Önce soldaki noktadan köprüye yürü, sonra köprüden sağdakine. İki yolu topla.',sd(-5,5,-1,4,'1 + 4 = 5 birim'))],
 q('(2, −5) noktasının **x eksenine** uzaklığı kaç birimdir?',['5','2','−5'],0,['2, y eksenine uzaklıktır. x ekseni yatay çizgidir, ona yukarı-aşağı gidilir.','Uzaklık eksi olmaz. Kaç kare gittiğini söyle.'],'Evet: nokta x ekseninin 5 birim altında.')),
P(B2_,'Öteleme ne demek?',[
 a('Masadaki bir bardağı kaldırmadan, çevirmeden itersen ne olur? Yeri değişir. Bardak aynı bardaktır.'),
 a('Bir şekli böyle kaydırmaya **öteleme** denir. Aşağıda mavi şekil 6 birim sağa ötelendi, yeşil şekil oldu.',KZ(11,5,Cg(El(1,1)),Cg(El(7,1),Y3),Ok((3.3,2.5),(6.7,2.5)))),
 a('Yeni şekle **görüntü** denir. Köşenin adı A ise görüntüdeki eşi **A′** yazılır, “A üssü” diye okunur.',KZ(11,5,Cg(El(1,1)),Cg(El(7,1),Y3),Nk(1,4,'A',-10,-4),Nk(7,4,'A′',-11,-4,Y3))),
 a('Şeklin **her noktası** aynı yöne, aynı miktarda gider. Bir köşe 6 birim sağa gittiyse öbür köşeler de 6 birim sağa gider.',KZ(11,5,Cg(El(1,1)),Cg(El(7,1),Y3),Ok((1,4),(7,4)),Ok((1,1),(7,1)),Ok((3,2),(9,2)))),
 a('Bu yüzden şekil ters dönmez, yan yatmaz, büyümez, küçülmez. Kenarı 7 birimse kaydıktan sonra da 7 birimdir.'),
 b('Bir şekil ötelenmiş mi diye bakarken iki şeyi sor.','duruşu aynı mı?','boyu aynı mı?','ikisi de evetse ötelenmiş olabilir')],
 q('Mavi şeklin ötelenmiş hâli hangisidir?',['1','2','3'],1,['Kısa kolu sola geçmiş, yani şekil ters dönmüş. Ötelemede duruş değişmez.','Duruşu aynı ama boyu küçülmüş. Ötelemede boy değişmez.'],'Evet: hem duruşu hem boyu aynı.',KZ(13,5,Cg(El(0,1)),Cg(El(6,1,-1),Y3),Cg(El(7,1),Y3),Cg(El(11,1,1,1,.6),Y3),Yz(1,.4,'mavi'),Yz(5,.4,'1'),Yz(8,.4,'2'),Yz(11.6,.4,'3'),u=23)),
 [a('Şekli kâğıttan kestiğini düşün. Parmağını üstüne koy, çevirmeden sür. Nereye varırsa varsın aynı parça, aynı duruş.',KZ(11,5,Cg([(1,1),(4,1),(1,3)]),Cg([(6,2),(9,2),(6,4)],Y3),Ok((1,3),(6,4)),Ok((4,1),(9,2))))],
 q('Bir üçgenin bir kenarı 9 birim. Üçgen 4 birim sağa öteleniyor. O kenar kaç birim olur?',['13','5','9'],2,['4 birim, gidilen yoldur. Kenarın boyuna eklenmez.','4 birim, gidilen yoldur. Kenarın boyundan çıkarılmaz.'],'Evet: yer değişir, boy değişmez.')),
P(B2_,'Kaç birim ötelendi?',[
 a('Öteleme miktarını bulmak için **aynı köşeleri** eşleştir. Mavi şeklin sol alt köşesine bak, sonra yeşilin sol alt köşesine.'),
 bs('Bir köşeden öbürüne kadar olan kareleri say.',KZ(11,5,Cg(El(1,1)),Cg(El(8,1),Y3),Ok((1,1),(8,1)),Nk(1,1),Nk(8,1,'',c=Y3),Yz(5.4,.5,'7 kare')),'sol alt köşe 1. çizgide','yeşilin sol alt köşesi 8. çizgide','8 − 1 = 7 birim sağa'),
 a('En sık yapılan yanlış, iki şeklin **arasındaki boşluğu** saymaktır. Burada boşluk 5 kare. Ama şekil 7 birim gitti.',KZ(11,5,Cg(El(1,1)),Cg(El(8,1),Y3),Ok((3,1.5),(8,1.5)),Yz(5.4,2.1,'boşluk: 5'))),
 a('Neden farklı? Boşluk, mavinin **sağ** ucundan yeşilin **sol** ucuna kadardır. Bunlar aynı köşeler değil.'),
 a('Şekil hem yana hem yukarı gitmiş olabilir. O zaman iki yönü **ayrı ayrı** say.',KZ(11,6,Cg([(1,1),(3,1),(1,2)]),Cg([(6,4),(8,4),(6,5)],Y3),Ok((1,1),(6,1)),Ok((6,1),(6,4)),Yz(4.3,.5,'5 sağa'),Yz(7.3,2.5,'3 yukarı')))],
 q('Mavi şekil kaç birim sağa ötelenince yeşil şekil oluşur?',['6','3','9'],0,['Bu, aradaki boşluk. Aynı köşeleri eşleştir: sol alttan sol alta say.','Bu, mavinin sol ucundan yeşilin sağ ucuna kadar. Sol uçtan sol uca say.'],'Evet: sol alt köşeden sol alt köşeye 6 kare.',KZ(11,4,Cg([(1,1),(4,1),(4,2),(1,2)]),Cg([(7,1),(10,1),(10,2),(7,2)],Y3))),
 [a('Trenin ön tekerine bak. Tren kaç metre gitti diye sorarlarsa **ön tekerin eski yerinden ön tekerin yeni yerine** ölçersin. Arka tekerden ön tekere ölçmezsin.'),
  a('Şekilde de öyle. Bir köşe seç, yeni yerini bul, arayı say.',KZ(11,4,Cg([(1,1),(3,1),(3,3)]),Cg([(6,1),(8,1),(8,3)],Y3),Ok((3,3),(8,3)),Nk(3,3),Nk(8,3,'',c=Y3),Yz(5.5,3.5,'5')))],
 q('Mavi şekil kaç birim sağa ötelenmiştir?',['7','3','5'],2,['Mavinin sol ucundan yeşilin sağ ucuna sayılmış. Aynı uçları eşleştir.','Bu, aradaki boşluk. Sol uçtan sol uca say.'],'Evet: sol uçtan sol uca 5 kare.',KZ(11,4,Cg([(2,1),(4,1),(4,3),(2,3)]),Cg([(7,1),(9,1),(9,3),(7,3)],Y3)))),
P(B2_,'Noktayı sağa sola ötelemek',[
 a('Şimdi çizmeden yapalım. A(1, 2) noktası 4 birim sağa ötelensin.',KS(-1,7,-1,4,Ok((1,2),(5,2)),Nk(1,2,'A(1, 2)',0,-10),Nk(5,2,'A′(5, 2)',0,-10,Y3),u=30)),
 a('Neler değişti? İlk sayı 1’den 5’e çıktı. İkinci sayı 2 kaldı, çünkü nokta ne yükseldi ne alçaldı.'),
 a('Demek ki sağa gidince **apsis artar**, sola gidince **apsis azalır**. Ordinat, yani ikinci sayı, aynı kalır.'),
 b('Birlikte: B(−3, 5) noktası 7 birim sağa.','yalnız ilk sayıya bak: −3','sağa, topla: −3 + 7 = 4','ikinci sayı aynı: 5','B′(4, 5)'),
 b('Bir de sola: C(2, −1) noktası 6 birim sola.','yalnız ilk sayıya bak: 2','sola, çıkar: 2 − 6 = −4','ikinci sayı aynı: −1','C′(−4, −1)')],
 q('(−2, 3) noktası 5 birim sağa ötelenirse nereye gelir?',['(−2, 8)','(3, 3)','(−7, 3)'],1,['5, ikinci sayıya eklenmiş. Sağa gidiş ilk sayıyı değiştirir.','Bu, 5 birim sola gitmek olurdu. Sağa giderken topla: −2 + 5.'],'Evet: −2 + 5 = 3, ordinat aynı.'),
 [a('Uzun bir rafta yana doğru yürüyen bir kutu düşün. Rafın yüksekliği değişmez. Değişen yalnız sağ-sol yeridir, yani ilk sayı.',KS(-5,5,-1,3,Ok((-4,2),(1,2)),Nk(-4,2),Nk(1,2,'',c=Y3),Yz(-1.5,2.5,'5 sağa')))],
 q('(4, −6) noktası 9 birim sola ötelenirse nereye gelir?',['(−5, −6)','(4, −15)','(13, −6)'],0,['9, ikinci sayıdan çıkarılmış. Sola gidiş ilk sayıyı değiştirir.','Bu, sağa gitmek olurdu. Sola giderken çıkar: 4 − 9.'],'Evet: 4 − 9 = −5, ordinat aynı.')),
P(B2_,'Yukarı aşağı ötelemek',[
 a('Asansöre bindin. Sağa sola gitmiyorsun, yalnız yüksekliğin değişiyor. Koordinatta yükseklik **ikinci sayıdır**.'),
 a('Yukarı çıkınca **ordinat artar**, aşağı inince **ordinat azalır**. Apsis aynı kalır.',KS(-1,6,-3,5,Ok((2,1),(2,4)),Ok((5,1),(5,-2)),Nk(2,1,'(2, 1)',24,5),Nk(2,4,'(2, 4)',24,5,Y3),Nk(5,1,'(5, 1)',0,-10),Nk(5,-2,'(5, −2)',-28,5,Y3),u=26)),
 b('Birlikte: D(3, 4) noktası 6 birim aşağı.','yalnız ikinci sayıya bak: 4','aşağı, çıkar: 4 − 6 = −2','D′(3, −2)'),
 a('Çoğu soruda ikisi birden olur: hem yana hem yukarı ya da aşağı. İki yönü ayrı satıra yaz.'),
 bs('E(−2, 3) noktası 6 birim sağa, 4 birim aşağı ötelensin.',KS(-4,6,-3,4,Ok((-2,3),(4,3)),Ok((4,3),(4,-1)),Nk(-2,3,'E',-12,-4),Nk(4,-1,'E′',14,12,Y3)),'sağ-sol: −2 + 6 = 4','yukarı-aşağı: 3 − 4 = −1','E′(4, −1)')],
 q('(5, −1) noktası 3 birim sola, 4 birim yukarı ötelenirse nereye gelir?',['(9, −4)','(2, −5)','(2, 3)'],2,['4 ilk sayıya eklenmiş, 3 ikinciden çıkarılmış. Sol ilk sayıya, yukarı ikinci sayıya yazılır.','İlk sayı doğru. Yukarı çıkınca toplanır: −1 + 4.'],'Evet: 5 − 3 = 2 ve −1 + 4 = 3.'),
 [a('İki sütunlu küçük bir çizelge yap. Her hareketi kendi sütununa yaz. Karışacak yer kalmaz.',tablo([['başta','1','−2'],['2 sola','1 − 2 = −1','aynı'],['5 yukarı','aynı','−2 + 5 = 3'],['son','−1','3']],['','sağ-sol','yukarı-aşağı'],w=(80,110,110)))],
 q('(−4, 2) noktası 1 birim sağa, 5 birim aşağı ötelenirse nereye gelir?',['(−3, −3)','(−9, 3)','(−3, 7)'],0,['5 ilk sayıdan çıkarılmış. Aşağı iniş ikinci sayıyı değiştirir.','İlk sayı doğru. Aşağı inince çıkarılır: 2 − 5.'],'Evet: −4 + 1 = −3 ve 2 − 5 = −3.')),
P(B2_,'Hangi öteleme yapılmış?',[
 a('Bazen iki yeri verip yolu sorarlar. Nokta P(−3, 4)’ten P′(2, 1)’e gelmiş. Hangi yoldan gitmiş?',KS(-4,4,-1,5,Ok((-3,4),(2,4)),Ok((2,4),(2,1)),Nk(-3,4,'P',-10,-6),Nk(2,1,'P′',14,12,Y3),u=30)),
 a('Yol, **son yerden ilk yeri çıkararak** bulunur. Önce apsisler, sonra ordinatlar.'),
 b('Birlikte yapalım.','apsis: 2 − (−3) = 2 + 3 = 5','artı çıktı: 5 birim sağa','ordinat: 1 − 4 = −3','eksi çıktı: 3 birim aşağı'),
 a('İşaret yönü söyler. Apsiste artı **sağ**, eksi **sol** demektir. Ordinatta artı **yukarı**, eksi **aşağı** demektir.'),
 a('Dönüş yolu istenirse yönleri ters çevir. 5 sağa, 3 aşağı gittiyse dönüşte **5 sola, 3 yukarı** gider. Sayılar aynı kalır.')],
 q('Nokta (1, 6)’dan (−3, 8)’e ötelenmiş. Hangi yoldan gitmiş?',['4 sola, 2 yukarı','4 sağa, 2 aşağı','2 sola, 2 yukarı'],0,['Bu, dönüş yolu. Son yerden ilk yeri çıkar: −3 − 1.','Eksi gözden kaçmış, 1 ile 3’ün farkı alınmış. 1’den −3’e kaç adım var?'],'Evet: −3 − 1 = −4 ve 8 − 6 = 2.'),
 [a('Sayı doğrusunda yürüyerek de bulursun. Önce yalnız ilk sayılara bak: 3’ten −2’ye git.',sd(-5,5,3,-2)),
  a('Sonra yalnız ikinci sayılara bak. 1’den 5’e gitmek 4 adım yukarıdır. İkisini yan yana yaz: 5 sola, 4 yukarı.')],
 q('Nokta (−2, −1)’den (4, −5)’e ötelenmiş. Hangi yoldan gitmiş?',['2 sağa, 4 aşağı','6 sola, 4 yukarı','6 sağa, 4 aşağı'],2,['Eksi gözden kaçmış. −2’den 4’e kaç adım var, say.','Bu, dönüş yolu. Başlangıç (−2, −1).'],'Evet: 4 − (−2) = 6 ve −5 − (−1) = −4.')),
P(B3_,'Yansıma ne demek?',[
 a('Bir kâğıdın sol yarısına mürekkep damlat. Kâğıdı ortadan katla, bastır ve aç. Sağ yarıda bir leke daha görürsün.',S(126,R(60,8,200,96,M,0),L(160,8,160,104,'c-vurgu'),tek(110,56,'c-dolu2',9),tek(210,56,Y3,9),T(110,36,'leke',13),T(210,36,'izi',13),T(160,118,'kat izi',13))),
 a('Kat izi bir **ayna** gibi davrandı. Soldaki sağa, sağdaki sola geçti. Buna **yansıma** denir.'),
 a('Aynanın durduğu çizgiye **simetri doğrusu** da denir. “Doğruya göre yansıması” ile “doğruya göre simetriği” aynı şeydir.'),
 a('Lekeyi kat izine 5 cm uzağa damlatırsan izi de öbür yanda 5 cm uzağa çıkar. Kâğıt katlanınca ikisi üst üste geliyordu, **başka yere düşemez**.',S(116,R(20,8,280,70,M,0),L(160,8,160,78,'c-vurgu'),ok([(69,43),(156,43)]),ok([(251,43),(164,43)]),tek(60,43,'c-dolu2',8),tek(260,43,Y3,8),T(108,34,'5 cm',13),T(212,34,'5 cm',13),T(160,96,'kat izi',13))),
 b('Yani yansımanın iki şartı var.','aynaya **dik** git','öbür yanda **aynı uzaklıkta** dur')],
 q('Bir leke kat izine 3 cm uzakta. Katlayıp açınca izi kat izine kaç cm uzakta çıkar?',['6','3','0'],1,['6, lekeyle izi arasındaki uzaklık olur. Soru kat izine uzaklığı istiyor.','0 olsaydı iz tam kat izinin üstünde olurdu. Leke kat izinden uzakta.'],'Evet: iki yanda da 3 cm.'),
 [a('Kâğıdı gerçekten katlayıp iğneyle del. Açınca iki delik görürsün. İkisinin kat izine uzaklığını parmağınla ölç: aynı çıkar.',S(100,R(40,8,240,64,M,0),L(160,8,160,72,'c-vurgu'),tek(120,40,'c-dolu2',5),tek(200,40,Y3,5),kes(126,40,194,40),T(160,92,'kat izi',13)))],
 q('Bir delik kat izine 7 cm uzakta. Açılan kâğıtta öbür delik kat izine kaç cm uzaktadır?',['14','0','7'],2,['14, iki deliğin arası olur. Soru kat izine uzaklığı istiyor.','0 olsaydı delik kat izinin üstünde olurdu.'],'Evet: ayna iki yanı eşit tutar.')),
P(B3_,'Bir noktayı aynalamak',[
 a('Kareli zeminde nokta aynalamak için üç iş yap: aynaya dik git, kareleri say, öbür yanda o kadar daha git.'),
 bs('A noktasının d doğrusuna göre yansımasını bulalım. d burada ayna.',KZ(11,4,Ay(x=5,ara=(0,4),ad='d'),Ok((1,2),(5,2)),Ok((5,2),(9,2)),Nk(1,2,'A'),Nk(9,2,'A′',0,-10,Y3),Yz(3,2.55,'4'),Yz(7,2.55,'4'),ust=22),'A’dan d’ye dik git: 4 kare','durma, 4 kare daha git','orası A′'),
 a('A ile A′ arası kaç birim? 4 + 4 = **8 birim**. Yani aynaya uzaklığın **iki katı**.'),
 b('Bu tersten de sorulur: B ile B′ arası 10 birim. B aynaya kaç birim uzak?','ayna tam ortada','10 ÷ 2 = 5 birim'),
 a('Ayna yatay da olabilir. O zaman yukarı ya da aşağı sayarsın.',KZ(9,6,Ay(y=3,ara=(0,9)),Ok((4,5),(4,3)),Ok((4,3),(4,1)),Nk(4,5,'C',14,2),Nk(4,1,'C′',16,6,Y3),Yz(3.4,4,'2'),Yz(3.4,2,'2'))),
 a('Nokta tam aynanın **üstündeyse** uzaklığı 0’dır. Görüntüsü de aynı yerdedir, kıpırdamaz.')],
 q('Bir nokta d doğrusuna 6 birim uzakta. Nokta ile görüntüsü arası kaç birimdir?',['6','3','12'],2,['6, yalnız aynaya kadar olan yol. Öbür yanda bir o kadar daha var.','Yarıya bölünmüş. Uzaklık aynanın iki yanında ayrı ayrı var, topla.'],'Evet: 6 + 6 = 12.'),
 [a('Aynayı bir köprünün ortası gibi düşün. Bir uçtan ortaya 3 adım varsa ortadan öbür uca da 3 adım vardır. Köprünün tamamı 6 adımdır.',KZ(9,3,Ay(x=4,ara=(0,3),ad='orta'),Ok((1,1),(4,1)),Ok((4,1),(7,1)),Nk(1,1),Nk(7,1,'',c=Y3),Yz(2.5,1.55,'3'),Yz(5.5,1.55,'3'),ust=22))],
 q('Bir nokta ile görüntüsü arası 14 birim. Nokta aynaya kaç birim uzaktadır?',['7','14','28'],0,['14, iki noktanın arası. Ayna bunun tam ortasında duruyor.','İki katı alınmış. Burada arası verilmiş, ayna ortada: ikiye böl.'],'Evet: 14 ÷ 2 = 7.')),
P(B3_,'Bir şekli köşe köşe aynalamak',[
 a('Bir şekli aynalamak için bütün noktalarıyla uğraşma. **Köşeleri** aynala, sonra köşeleri aynı sırayla birleştir.'),
 bs('Bu üçgenin üç köşesi var. Her birinin aynaya uzaklığını say.',KZ(12,5,Ay(x=6,ara=(0,5)),Cg([(1,1),(5,1),(1,4)]),Nk(1,1,'P',-11,5),Nk(5,1,'R',0,18),Nk(1,4,'S',-11,2),ust=22,u=24),'P: 5 kare','R: 1 kare','S: 5 kare'),
 a('Şimdi öbür yana aynı uzaklıkları koy: 5, 1, 5. Birleştir.',KZ(12,5,Ay(x=6,ara=(0,5)),Cg([(1,1),(5,1),(1,4)]),Cg([(11,1),(7,1),(11,4)],Y3),Kc((1,4),(11,4)),Nk(1,1,'P',-11,5),Nk(5,1,'R',0,18),Nk(1,4,'S',-11,2),Nk(11,1,'P′',12,5,Y3),Nk(7,1,'R′',0,18,Y3),Nk(11,4,'S′',12,2,Y3),ust=22,u=24)),
 a('Aynaya **yakın olan yakın**, uzak olan uzak kaldı. R aynanın dibindeydi, R′ de aynanın dibinde.'),
 a('Şimdi iki işi yan yana gör. Soldakinde şekil **kaydı**, duruşu aynı. Sağdakinde şekil **aynalandı**, sağı soluna geçti.',S(126,*[pol([(x+a_*17,96-b_*17) for a_,b_ in p],c) for x,p,c in((12,El(0,0),M),(92,El(0,0),Y3),(178,El(0,0),M),(296,El(0,0,-1),Y3))],ok([(52,50),(86,50)]),L(237,30,237,104,'c-vurgu'),T(72,120,'öteleme',13),T(237,120,'yansıma',13),T(237,24,'ayna',13))),
 a('Ayna yataysa bu kez alt ile üst yer değiştirir. Sağ-sol olduğu gibi kalır.',KZ(8,8,Ay(y=4,ara=(0,8)),Cg(El(2,5)),Cg(El(2,3,1,-1),Y3),u=22))],
 q('Mavi şeklin aynaya göre yansıması hangisi gibi durur?',['Aynı duruşta','Sağı soluna geçmiş','Altı üstüne geçmiş'],1,['Bu, öteleme olurdu. Aynada şekil olduğu gibi kaymaz.','Alt-üst, ayna yatay olunca değişir. Bu ayna dikey duruyor.'],'Evet: dikey ayna sağ ile solu değiştirir.',KZ(11,5,Ay(x=5,ara=(0,5)),Cg(El(1,1)),Yz(8,2.5,'?',22),ust=22)),
 [a('Dikey bir aynanın karşısına geç, sağ elini kaldır. Görüntün aynanın içinde öbür taraftaki elini kaldırmış gibi durur. Ama başın yine yukarıdadır.'),
  a('Yere bir ayna koyup üstüne basarsan bu kez baş aşağı görünürsün. Dikey ayna sağ-sol, yatay ayna alt-üst değiştirir.')],
 q('Bir bayrak direğinin üstünde duruyor. Direğin altına **yatay** bir ayna çiziliyor. Görüntüde bayrak nerededir?',['Direğin altında','Direğin üstünde','Direğin ortasında'],0,['Bu, kaydırmak olurdu. Yatay aynada alt ile üst yer değiştirir.','Aynaya uzak olan uzak kalır. Bayrak uçtaysa görüntüsü de uçtadır.'],'Evet: alt ile üst yer değiştirir.')),
P(B3_,'Ayna şeklin içinden geçerse',[
 a('Ayna her zaman şeklin dışında durmaz, bazen **içinden** geçer. Kural değişmez: her köşe öbür yana, aynı uzaklığa gider.'),
 bs('Bu dikdörtgenin sol kenarı aynaya 4, sağ kenarı 2 birim uzakta.',KZ(10,4,Ay(x=5,ara=(0,4)),Cg([(1,1),(7,1),(7,3),(1,3)]),Yz(3,2,'4'),Yz(6,2,'2'),ust=22,u=28),'sol kenarın görüntüsü: aynanın sağında 4','sağ kenarın görüntüsü: aynanın solunda 2'),
 a('Şekil ile görüntüsü ortada **üst üste** gelir. Şekilde bu ortak bölge sarı.',KZ(10,4,Ay(x=5,ara=(0,4)),Cg([(1,1),(7,1),(7,3),(1,3)]),Cg([(3,1),(9,1),(9,3),(3,3)],Y3),Cg([(3,1),(7,1),(7,3),(3,3)],'c-dolu2'),Yz(2,2,'mavi',12),Yz(8,2,'görüntü',12),Yz(4,2,'ortak',12),ust=22,u=28)),
 b('İkisinin birlikte kapladığı yerin eni kaç birim?','aynanın solunda en uzak: 4','aynanın sağında en uzak: 4','4 + 4 = 8'),
 b('Dış kenarının uzunluğu, yani çevresi kaç? Boyu 2.','eni ile boyu: 8 + 2 = 10','iki katı: 2 × 10 = 20 birim'),
 a('En sık yanlış, iki eni toplamaktır: 6 + 6 = 12. O zaman ortadaki sarı bölgeyi iki kez saymış olursun.')],
 q('Ayna bir dikdörtgenin içinden geçiyor. Sol kenar aynaya 6, sağ kenar 1 cm uzakta. Dikdörtgen ile görüntüsü birlikte kaç cm en kaplar?',['12','7','14'],0,['7, yalnız dikdörtgenin eni. Görüntü aynanın sağında 6 cm’ye kadar uzanır.','İki en toplanmış: 7 + 7. Ortak bölge iki kez sayılmış.'],'Evet: iki yanda da en uzak 6, 6 + 6 = 12.'),
 [a('Bir kâğıt şeridi ortasından değil, bir ucuna yakın bir yerden katla. Uzun yan, kısa yanı örtüp geçer. İki yanda da **uzun yanın** boyu görünür.'),
  b('Bir yan 5, öbür yan 3 ise:','görüntüyle sol yan 5 olur','görüntüyle sağ yan da 5 olur','toplam 5 + 5 = 10')],
 q('Ayna bir şeridin içinden geçiyor. Sol uç aynaya 3, sağ uç 8 cm uzakta. Şerit ile görüntüsü birlikte kaç cm en kaplar?',['11','16','22'],1,['11, yalnız şeridin eni. Görüntü solda 8 cm’ye kadar uzanır.','İki en toplanmış: 11 + 11. Ortak bölge iki kez sayılmış.'],'Evet: iki yanda da en uzak 8, 8 + 8 = 16.')),
P(B3_,'Aynadaki harfler',[
 a('Bazı şekillerin ortasından bir çizgi geçirip katlarsan iki yarı tam üst üste gelir. Bu şekiller aynada **değişmez**.'),
 a('A ve T’yi dikey çizgiden katlayabilirsin, iki yarı eş. K’yi katlayamazsın, sağı solu farklı.',S(114,*[x for i,h in enumerate('ATK') for x in(harf(60+i*100,76,h,64),kes(60+i*100,14,60+i*100,92,'c-vurgu'))],T(60,106,'eş',13),T(160,106,'eş',13),T(260,106,'eş değil',13))),
 a('Bu yüzden A ile T aynada aynı görünür, K ters görünür. Kelimede bir şey daha olur: aynaya yakın harf yakın kalır, yani **harflerin sırası da döner**.',aynayaz('AK')),
 b('Demek ki bir kelimenin aynada aynı görünmesi için iki şart var.','tersten okununca aynı olacak','her harfi tek başına aynada aynı kalacak'),
 b('Birlikte: ATA ile KEK','ikisi de tersten aynı okunur','A ve T aynada aynı kalır: ATA uygun','K ve E ters döner: KEK uygun değil')],
 q('Hangi kelime dikey aynada **aynı** görünür?',['SOS','OTO','EGE'],1,['Tersten aynı okunuyor ama S aynada ters döner. Harfleri tek tek katla.','Tersten aynı okunuyor ama E ve G aynada ters döner.'],'Evet: O ve T’nin iki yarısı eş, sıra da tersten aynı.'),
 [a('Harfi kâğıda yaz, ortasından dikey katla. İki yarı üst üste gelirse harf aynada değişmez. O ve M’de gelir, S’de gelmez.',S(110,*[x for i,h in enumerate('OMS') for x in(harf(60+i*100,72,h,60),kes(60+i*100,12,60+i*100,86,'c-vurgu'))],T(60,102,'gelir',13),T(160,102,'gelir',13),T(260,102,'gelmez',13)))],
 q('Hangi harf dikey aynada **ters** döner?',['M','A','E'],2,['M’yi ortadan dikey katla: iki bacak üst üste gelir.','A’yı ortadan dikey katla: iki yan üst üste gelir.'],'Evet: E’nin kolları sağda, aynada sola geçer.')),
P(B3_,'Aynadaki dijital saat',[
 a('Dijital saatin rakamları düz çubuklardan oluşur. Üstte rakamlar, altta aynadaki hâlleri var.',saatler()),
 a('**0, 1 ve 8** aynada yine 0, 1 ve 8 okunur. **2 ile 5** birbirine dönüşür: 2 aynada 5 gibi, 5 aynada 2 gibi görünür.'),
 a('Öbür rakamlar (3, 4, 6, 7, 9) aynada bir rakama benzemez, ters durur.'),
 a('Harflerdeki gibi **sıra da döner**. Aynada en sağda gördüğün rakam, gerçekte en soldadır.'),
 bs('Aynada saat 25.01 gibi görünüyor. Gerçek saat kaç?',saatayna(),'sırayı ters çevir: 1, 0, 5, 2','2 ile 5’i değiştir: 1, 0, 2, 5','gerçek saat 10.25'),
 a('Bulduğunu denetle. Saat kısmı 23’ü, dakika kısmı 59’u geçemez. 10.25 olabilir, 25.01 olamazdı.'),
 b('Soru kalan süreyi isterse son adımı unutma. Film 11.00’de başlıyor.','10.25’ten 11.00’e','60 − 25 = 35 dakika')],
 q('Aynada dijital saat 12.01 gibi görünüyor. Gerçek saat kaçtır?',['10.21','15.01','10.51'],2,['Sıra çevrilmiş ama 2 olduğu gibi kalmış. 2 aynada neye dönüşür?','2 değişmiş ama sıra çevrilmemiş. Sağdan sola oku.'],'Evet: ters sıra 1, 0, 2, 1. 2’nin gerçeği 5: 10.51.'),
 [a('Saati saydam bir kâğıda çiz, kâğıdı çevirip arkasından bak. Hem rakamların sırası hem de her rakamın sağı solu değişir. Ayna da bunu yapar.')],
 q('Aynada dijital saat 05.11 gibi görünüyor. Gerçek saat kaçtır?',['11.20','11.50','02.11'],0,['Sıra çevrilmiş ama 5 olduğu gibi kalmış. 5 aynada neye dönüşür?','5 değişmiş ama sıra çevrilmemiş. Sağdan sola oku.'],'Evet: ters sıra 1, 1, 5, 0. 5’in gerçeği 2: 11.20.')),
P(B3_,'Nesne yürürse görüntüsü de yürür',[
 a('Bir boy aynasının karşısındasın, aynaya 2 m uzaktasın. Görüntün de aynanın ardında 2 m uzakta görünür.',boyayna()),
 b('Seninle görüntün arası kaç metre?','senden aynaya: 2 m','aynadan görüntüne: 2 m','2 + 2 = 4 m'),
 a('Aynaya doğru yarım metre yürü. Görüntün yerinde kalmaz, o da aynaya **yarım metre** yaklaşır.'),
 b('Yeni uzaklığı bulalım. Önce hep aynaya uzaklık.','aynaya: 2 − 0,5 = 1,5 m','görüntüye: 1,5 + 1,5 = 3 m','4 m’den 3 m’ye indi: 1 m azaldı'),
 a('Yana doğru giderken de öyle. Şekildeki A, aynadan **uzaklaşıp** 2 birim sola gidiyor. A′ de aynadan uzaklaşır, yani sağa gider.',KZ(12,4,Ay(x=6,ara=(0,4)),Ok((4,2),(2,2)),Ok((8,2),(10,2)),Nk(4,2,'A'),Nk(8,2,'A′',0,-10,Y3),ust=22,u=24)),
 a('Birimlere dikkat et. Bir yol metre, öbürü santimetre verilmişse önce aynı birime çevir: 100 cm = 1 m, 50 cm = 0,5 m.')],
 q('Aynaya 3 m uzaktasın. Aynaya doğru 1 m yürüdün. Görüntünle aran kaç metre oldu?',['5','4','2'],1,['6 m’den yalnız 1 m eksilmiş. Görüntün de 1 m yaklaştı.','2, aynaya uzaklığın. Görüntün aynanın öbür yanında bir o kadar uzakta.'],'Evet: aynaya 2 m, görüntüye 2 + 2 = 4 m.'),
 [a('Bir arkadaşınla karşılıklı durun, ortaya bir çizgi çizin. Sen ne yaparsan o da aynısını yapsın. Sen çizgiye bir adım atınca o da atar: aranız iki adım kapanır.')],
 q('Aynaya 4 m uzaktasın. Aynadan 1 m **uzaklaştın**. Görüntünle aran kaç metre oldu?',['9','5','10'],2,['8 m’ye yalnız 1 m eklenmiş. Görüntün de 1 m uzaklaştı.','5, aynaya uzaklığın. Öbür yanda bir o kadar daha var.'],'Evet: aynaya 5 m, görüntüye 5 + 5 = 10 m.')),
P(B3_,'Ayna y ekseni olursa',[
 a('Koordinat sisteminde eksenler hazır birer aynadır. Önce dikey duran **y eksenini** ayna yapalım.'),
 a('A(3, 2) noktasını aynala. A, y eksenine 3 birim uzakta. Görüntüsü öbür yanda 3 birim uzakta olacak.',KS(-5,5,-1,4,Ay(x=0,ara=(-1,4),ad=''),Ok((3,2),(0,2)),Ok((0,2),(-3,2)),Nk(3,2,'A(3, 2)',10,-10),Nk(-3,2,'A′(−3, 2)',-6,-10,Y3))),
 a('Yükseklik değişmedi, ikinci sayı 2 kaldı. Sağdan sola geçti, ilk sayının **işareti** değişti: 3 iken −3 oldu.'),
 b('Birlikte: B(−5, −1) noktasını y eksenine göre yansıt.','ordinat aynı: −1','apsisin işareti değişir: −5 → 5','B′(5, −1)'),
 a('İşaret değişir demek “eksi olur” demek değildir. **Artıysa eksi, eksiyse artı** olur.')],
 q('(4, −3) noktasının y eksenine göre yansıması hangisidir?',['(−4, −3)','(4, 3)','(−4, 3)'],0,['Yukarı-aşağı değişmiş. Dikey ayna sağ ile solu değiştirir, yükseklik kalır.','İki işaret de değişmiş. Dikey aynada yalnız sağ-sol değişir.'],'Evet: yükseklik aynı, sağdan sola geçti.'),
 [a('y eksenini kat izi say. Kâğıdı oradan katla. Sağdaki nokta sola düşer ama ne yukarı kayar ne aşağı.',KS(-5,5,-3,2,Ay(x=0,ara=(-3,2),ad=''),Kc((-4,-2),(4,-2)),Nk(4,-2,'(4, −2)',0,-10),Nk(-4,-2,'(−4, −2)',0,-10,Y3)))],
 q('(−7, 5) noktasının y eksenine göre yansıması hangisidir?',['(−7, −5)','(7, 5)','(7, −5)'],1,['Yükseklik değişmiş. y ekseni dikey durur, sağ-solu değiştirir.','İki işaret de değişmiş. Yükseklik aynı kalmalı.'],'Evet: 5 aynı, −7 iken 7 oldu.')),
P(B3_,'Ayna x ekseni olursa',[
 a('Şimdi yatay duran **x ekseni** ayna olsun. Göl kıyısındaki ağacı düşün: suda baş aşağı görünür. Alt ile üst yer değiştirir.',KS(-2,6,-4,4,Ay(y=0,ara=(-2,6),ad=''),Ok((3,3),(3,0)),Ok((3,0),(3,-3)),Nk(3,3,'A(3, 3)',30,4),Nk(3,-3,'A′(3, −3)',36,4,Y3),u=26)),
 a('Sağ-sol yeri değişmedi, ilk sayı 3 kaldı. Yukarıdan aşağı geçti, **ikinci sayının** işareti değişti.'),
 b('Birlikte: C(−2, −6) noktasını x eksenine göre yansıt.','apsis aynı: −2','ordinatın işareti değişir: −6 → 6','C′(−2, 6)'),
 a('Akılda tutmanın yolu: **adı geçen aynı kalır**. x ekseni deniyorsa x aynı, y eksi-artı değişir. y ekseni deniyorsa y aynı.',tablo([['x ekseni','(5, 2)','(5, −2)'],['y ekseni','(5, 2)','(−5, 2)']],['ayna','nokta','görüntü'],w=(90,90,100))),
 a('En sık yanlış bunun tersidir: “x ekseni” duyunca x’in işaretini değiştirmek. Emin olamazsan iki çizgi çizip bak.'),
 a('0’ın işareti olmaz. (4, 0) noktası x ekseninin üstündedir, x eksenine göre yansıması yine (4, 0) olur.')],
 q('(−3, 8) noktasının **x eksenine** göre yansıması hangisidir?',['(3, 8)','(−3, −8)','(3, −8)'],1,['x’in işareti değişmiş. Adı geçen aynı kalır, öbürü değişir.','İki işaret de değişmiş. Yalnız biri değişmeli.'],'Evet: x aynı, 8 iken −8 oldu.'),
 [a('x ekseni yatay bir çizgi, yani su yüzeyi. Suyun üstündeki kuşun görüntüsü tam altındadır. Kuş 5 birim yukarıdaysa görüntüsü 5 birim aşağıdadır.',KS(-4,3,-3,3,Ay(y=0,ara=(-4,3),ad=''),Kc((-2,2),(-2,-2)),Nk(-2,2,'(−2, 2)',-28,4),Nk(-2,-2,'(−2, −2)',-32,4,Y3)))],
 q('(6, −1) noktasının **x eksenine** göre yansıması hangisidir?',['(−6, −1)','(−6, 1)','(6, 1)'],2,['Bu, y eksenine göre olurdu. Adı geçen harf aynı kalır.','İki işaret de değişmiş. x eksenine göre yalnız ordinat değişir.'],'Evet: 6 aynı, −1 iken 1 oldu.')),
P(B3_,'Ne değişir, ne değişmez?',[
 a('Kâğıttan kestiğin bir üçgeni kaydır ya da ters çevir. Üçgen aynı üçgendir. Ne makas değdi ne lastik gibi uzadı.'),
 a('Ölçüleri tıpatıp aynı olan şekillere **eş şekiller** denir. Ötelemede de yansımada da görüntü ilk şekle eştir.',KZ(12,5,Ay(x=6,ara=(0,5)),Cg([(1,1),(5,1),(1,4)]),Cg([(11,1),(7,1),(11,4)],Y3),Yz(3,.5,'4'),Yz(9,.5,'4'),Yz(.6,2.5,'3'),Yz(11.4,2.5,'3'),Yz(3.4,3.1,'5'),Yz(8.6,3.1,'5'),ust=22,u=24)),
 a('Eş şekillerin kenarları aynı, açıları aynıdır. Kenarların toplamı olan **çevre** de aynıdır.'),
 a('**Alan**, şeklin içini kaplayan karelerin sayısıdır. Bir kareye **birimkare** denir. Bu üçgen, eni 4 boyu 3 olan dikdörtgenin yarısıdır.'),
 b('İki üçgenin alanını karşılaştıralım.','dikdörtgen 4 × 3 = 12, üçgen onun yarısı','mavi: 4 × 3 ÷ 2 = 6 birimkare','yeşil: 4 × 3 ÷ 2 = 6 birimkare'),
 a('Peki ne değişir? İkisinde de **yer** değişir. Yansımada bir de **yön** değişir: köşeleri saat yönünde okuyorsan görüntüde ters yönde okursun.',S(116,pol([(30,90),(110,90),(30,30)]),pol([(290,90),(210,90),(290,30)],Y3),L(160,14,160,100,'c-vurgu'),T(20,96,'A',13),T(20,30,'B',13),T(118,96,'C',13),T(302,96,'A′',13),T(302,30,'B′',13),T(200,96,'C′',13),ok([(42,80),(42,54),(68,74)]),ok([(278,80),(278,54),(252,74)]))),
 a('Hepsini bir tabloda toplayalım.',tablo([['kenar, açı','aynı','aynı'],['çevre, alan','aynı','aynı'],['yer','değişir','değişir'],['yön','aynı','değişir']],['','öteleme','yansıma'],w=(110,90,90)))],
 q('Alanı 15 birimkare olan bir şekil y eksenine göre yansıtılıyor. Görüntünün alanı kaç birimkaredir?',['15','30','−15'],0,['30, şekil ile görüntüsünün toplamı olurdu. Yalnız görüntü soruluyor.','Alan eksi olmaz. İşareti değişen, noktaların yeridir.'],'Evet: görüntü eştir, alan aynı kalır.'),
 [a('Eldiveni ters yüz et. Sağ el eldiveni sol ele uyar oldu, yönü değişti. Ama parmakların boyu ve kumaşın miktarı aynı.'),
  a('Yansıma da böyledir. Yön döner, ölçü kalır.')],
 q('Bir üçgen bir doğruya göre yansıtılıyor. Aşağıdakilerden hangisi değişir?',['Açıları','Çevresi','Yönü'],2,['Üçgen esnemiyor, açıları olduğu gibi kalır.','Kenarlar aynı kalınca toplamları da aynı kalır.'],'Evet: ölçüler aynı, yön döner.')),
P(B4_,'İki işlem: ara noktayı yaz',[
 a('Bazen bir noktaya arka arkaya iki işlem yapılır. İkinci işlem, ilk noktaya değil, **birincinin sonucuna** uygulanır.'),
 a('O yüzden birinci işlemden sonra çıkan noktayı mutlaka yaz. Ona **ara nokta** diyelim.'),
 bs('A(2, 3) önce y eksenine göre yansıtılsın, sonra 1 birim sola, 4 birim aşağı ötelensin.',KS(-5,4,-3,5,Nk(2,3,'A',12,-6),Kc((2,3),(-2,3)),Nk(-2,3,'ara',0,-10),Ok((-2,3),(-3,3)),Ok((-3,3),(-3,-1)),Nk(-3,-1,'son',-4,20,Y3)),'başta: (2, 3)','yansıt: (−2, 3), bu ara nokta','sola 1: −2 − 1 = −3','aşağı 4: 3 − 4 = −1','son: (−3, −1)'),
 b('İki kez de yansıtılabilir. (3, 1) önce x eksenine, sonra y eksenine göre yansısın.','başta: (3, 1)','x eksenine göre: (3, −1)','y eksenine göre: (−3, −1)')],
 q('(−1, 4) önce x eksenine göre yansıtılıyor, sonra 5 birim sağa öteleniyor. Son nokta nedir?',['(6, 4)','(4, −4)','(4, 4)'],1,['Önce y eksenine göre yansıtılmış. x ekseninde x aynı kalır.','Öteleme doğru ama ilk noktaya yapılmış. Önce yansımayı yaz.'],'Evet: (−1, −4), sonra (4, −4).'),
 [a('Yemek tarifi gibi düşün. Önce hamuru yoğurursun, sonra **yoğrulmuş hamuru** fırına atarsın. Unu fırına atmazsın.'),
  b('Tarifi satır satır yaz: (5, −2), önce 3 yukarı, sonra y eksenine göre yansıt.','başta (5, −2)','3 yukarı: (5, 1)','y ekseni: (−5, 1)')],
 q('(3, −2) önce 4 birim sola öteleniyor, sonra x eksenine göre yansıtılıyor. Son nokta nedir?',['(−1, −2)','(1, −2)','(−1, 2)'],2,['Öteleme doğru, orada durulmuş. Ara nokta (−1, −2), sırada yansıma var.','y eksenine göre yansıtılmış. x ekseninde x aynı kalır.'],'Evet: (−1, −2), sonra (−1, 2).')),
P(B4_,'Sıra değişirse sonuç değişir mi?',[
 a('Çorabını giyip sonra ayakkabını giymekle, önce ayakkabını sonra çorabını giymek aynı değil. Burada da sıra önemli olabilir.'),
 b('(1, 2) noktası: **önce** y eksenine göre yansıt, **sonra** 3 sağa.','yansıt: (−1, 2)','3 sağa: −1 + 3 = 2','son: (2, 2)'),
 b('Şimdi ters sıra: önce 3 sağa, sonra yansıt.','3 sağa: 1 + 3 = 4, yani (4, 2)','yansıt: (−4, 2)','son: (−4, 2)'),
 a('Aynı iki işlem, iki ayrı son nokta. Demek ki işlemleri **sana verilen sırayla** yapmalısın.',KS(-5,5,-1,4,Nk(1,2,'başta',6,-10),Nk(2,2,'1. sıra',10,22,Y3),Nk(-4,2,'2. sıra',4,-10,Y3))),
 a('Bazen sıra sonucu değiştirmez. Örneğin x eksenine göre yansıyıp sağa kaymak: biri ikinci sayıya, biri ilk sayıya karışır. Birbirlerine dokunmazlar.'),
 a('Bunu ezberleme. Emin olmadığında iki sırayı da yazıp bak.')],
 q('(2, 5) önce 1 birim sola öteleniyor, **sonra** y eksenine göre yansıtılıyor. Son nokta nedir?',['(−3, 5)','(1, −5)','(−1, 5)'],2,['Sıra ters yapılmış: önce yansıyıp sonra sola gidilmiş. Önce sola git.','x eksenine göre yansıtılmış. y ekseninde y aynı kalır.'],'Evet: (1, 5), sonra (−1, 5).'),
 [a('Aynanın önünde sağa bir adım atan birini düşün. Görüntüsü bakana göre öbür yana gider. Yansıdıktan sonra atılan adım ile önce atılan adım bu yüzden farklıdır.'),
  b('Küçük sayıyla dene: 1’den başla.','önce 2 sağa, sonra işaret değiştir: 3 → −3','önce işaret değiştir, sonra 2 sağa: −1 → 1')],
 q('(4, 1) önce y eksenine göre yansıtılıyor, **sonra** 2 birim sağa öteleniyor. Son nokta nedir?',['(−2, 1)','(−6, 1)','(6, 1)'],0,['Sıra ters yapılmış: önce sağa gidilmiş. Önce yansıt.','Yansıma atlanmış, yalnız sağa gidilmiş.'],'Evet: (−4, 1), sonra −4 + 2 = −2.')),
P(B4_,'Geriye doğru gitmek',[
 a('Bazen son noktayı verip baştakini sorarlar. Filmi **geri sar**: en son yapılanı en önce geri al.'),
 a('Ötelemeyi geri almak için **ters yöne** aynı kadar git. 4 sağa gittiyse 4 sola dön.'),
 a('Yansımayı geri almak için **aynı aynaya göre bir daha yansıt**. Aynadan iki kez geçen nokta başladığı yere döner.',KZ(10,3,Ay(x=5,ara=(0,3)),Ok((2,2),(8,2)),Ok((8,1),(2,1)),Yz(3.4,2.5,'gidiş'),Yz(6.6,.5,'dönüş'),ust=22)),
 b('Birlikte: bir nokta önce x eksenine göre yansıdı, sonra 2 sağa gitti. Son yeri (5, −3). Baştaki yeri neresi?','son: (5, −3)','2 sağayı geri al, 2 sola: (3, −3)','yansımayı geri al: (3, 3)'),
 b('Bulduğunu ileri doğru dene, yanlışı hemen yakalarsın.','(3, 3)','x eksenine göre: (3, −3)','2 sağa: (5, −3), tuttu')],
 q('Bir nokta önce y eksenine göre yansıdı, sonra 3 birim yukarı gitti. Son yeri (4, 7). Baştaki yeri neresi?',['(−4, 10)','(−4, 4)','(4, 4)'],1,['Yukarı bir daha çıkılmış. Geri alırken aşağı in.','Yukarı çıkış geri alınmış. Yansıma da geri alınmalı.'],'Evet: 3 aşağı (4, 4), sonra yansıt (−4, 4).'),
 [a('Paketi açarken önce en dıştaki kâğıdı çıkarırsın, en son o sarılmıştı. Burada da en son yapılan işlem en dıştaki kâğıttır.'),
  b('Listeyi yaz, sonra alttan yukarı oku.','1. yansıt','2. üç sola git','geri dönüş: önce 3 sağa, sonra yansıt')],
 q('Bir nokta önce x eksenine göre yansıdı, sonra 6 birim sola gitti. Son yeri (−2, 1). Baştaki yeri neresi?',['(−8, −1)','(4, 1)','(4, −1)'],2,['Sola bir daha gidilmiş. Geri alırken sağa git.','Sola gidiş geri alınmış. Yansıma da geri alınmalı.'],'Evet: 6 sağa (4, 1), sonra yansıt (4, −1).')),
P(B4_,'Katlanan şeritte uzaklık',[
 a('Kâğıt şerit sorularında iki farklı uzaklık vardır: **uca** uzaklık ve **kat izine** uzaklık. Bunlar karışınca soru yanlış çıkar.'),
 bs('20 cm’lik şeritte leke soldan 3 cm’de, kat izi soldan 8 cm’de. Katlayıp açınca iz nerede çıkar?',serit(20,[(3,'leke','c-dolu2'),(13,'iz',Y3)],[(8,'kat izi')],olcu=[(3,8,'5 cm'),(8,13,'5 cm')]),'lekenin kat izine uzaklığı: 8 − 3 = 5','iz öbür yanda 5 cm uzakta','soldan yeri: 8 + 5 = 13 cm'),
 b('Soru sağ uca uzaklığı isterse şeridin boyundan çıkar.','şerit 20 cm','iz soldan 13 cm’de','sağ uca: 20 − 13 = 7 cm'),
 bs('Şimdi iz, soldan 15 cm’deki yeni bir kat izinden bir daha katlansın.',serit(20,[(13,'ilk iz','c-dolu2'),(17,'yeni iz',Y3)],[(15,'2. kat izi')]),'ilk izin 2. kat izine uzaklığı: 15 − 13 = 2','yeni iz: 15 + 2 = 17 cm')],
 q('Bir şeritte kat izi soldan 10 cm’de, leke soldan 4 cm’de. Katlayıp açınca iz soldan kaç cm’de olur?',['14','16','6'],1,['4 cm uca uzaklıktır, kat izine değil. Kat izine uzaklık 10 − 4.','6, lekenin kat izine uzaklığı. İz kat izinin öbür yanında: 10’a ekle.'],'Evet: 10 − 4 = 6, sonra 10 + 6 = 16.'),
 [a('Kat izinin üstüne sıfır yaz ve oradan iki yana say. Leke solda kaçtaysa iz sağda o sayıdadır.',serit(12,[(2,'4','c-dolu2'),(10,'4',Y3)],[(6,'0')])),
  a('En sonda kat izinin soldan yerini ekle. Burada kat izi 6 cm’de, iz soldan 6 + 4 = 10 cm’de.')],
 q('Bir şeritte kat izi soldan 9 cm’de, leke soldan 7 cm’de. Katlayıp açınca iz soldan kaç cm’de olur?',['11','2','16'],0,['2, lekenin kat izine uzaklığı. Bunu kat izinin yerine ekle.','İki uzaklık toplanmış. Önce lekenin kat izine uzaklığını bul: 9 − 7.'],'Evet: 9 − 7 = 2, sonra 9 + 2 = 11.')),
P(B4_,'Katlı kâğıdı delmek',[
 a('Kâğıdı ortadan bir kez katla ve bir yerinden del. Delgeç iki katı birden deler. Açınca kat izinin **iki yanında**, aynı uzaklıkta birer delik görürsün.'),
 a('Bu kez katlı kâğıda iki delik aç. Kat izine 2 cm ve 6 cm uzakta olsunlar. Açınca dört delik olur.',S(118,R(20,14,280,56,M,0),L(160,14,160,70,'c-vurgu'),*[tek(160+k*15,42,'c-dolu2' if k<0 else Y3,5) for k in(-6,-2,2,6)],*[T(160+k*15,90,s,13) for k,s in((-6,'6'),(-2,'2'),(2,'2'),(6,'6'))],T(160,112,'kat izine uzaklıklar (cm)',12))),
 b('Soldan 1. delik ile 3. delik arası kaç cm?','1. delik kat izinin 6 cm solunda','3. delik kat izinin 2 cm sağında','ayrı yandalar, topla: 6 + 2 = 8 cm'),
 b('Peki 1. delik ile 2. delik arası?','ikisi de solda: 6 cm ve 2 cm','aynı yandalar, çıkar: 6 − 2 = 4 cm'),
 a('Soldan sayarken dikkat et. En soldaki delik, kat izine en **uzak** olandır.')],
 q('Bir kez katlanan kâğıt, kat izine 4 cm uzaktan deliniyor. Açılınca iki delik arası kaç cm olur?',['8','4','2'],0,['4, bir deliğin kat izine uzaklığı. Öbür yanda bir o kadar daha var.','Yarıya bölünmüş. Kat izi ortada, iki yanda da 4 cm var.'],'Evet: 4 + 4 = 8.'),
 [a('Kat izine 0 yaz, solunu eksi say. Delikler −6, −2, 2 ve 6’da. 1. delikten 3. deliğe yürü ve adımları say.',sd(-6,6,-6,2,'8 adım: 8 cm'))],
 q('Kâğıt bir kez katlandı. Kat izine 1 cm ve 5 cm uzakta iki delik açıldı. Açılınca soldan 1. ile 3. delik arası kaç cm’dir?',['4','10','6'],2,['Çıkarılmış. 1. delik solda, 3. delik sağda: ayrı yandalar.','10, 1. ile 4. delik arası. 3. delik kat izine 1 cm uzakta.'],'Evet: solda 5, sağda 1, 5 + 1 = 6.')),
P(B4_,'Damga ve baskı: sağ sola geçer',[
 a('Damganın boyalı yüzüne bak, sonra kâğıda bas. Kâğıttaki iz, gördüğün yüzün **sağ-sol yansımasıdır**. Damga yüzü üstüne kapandığı için böyle olur.'),
 a('Üst kenarı yukarıda tutarak bastıysan alt-üst değişmez. Yalnız sağ ile sol yer değiştirir.',S(122,R(20,14,110,80,'c-cizgi',2),R(190,14,110,80,'c-cizgi',2),pol([(40+a_*18,82-b_*18) for a_,b_ in El(0,0)]),pol([(280-a_*18,82-b_*18) for a_,b_ in El(0,0)],Y3),ok([(140,54),(180,54)]),T(75,114,'damganın yüzü',13),T(245,114,'kâğıttaki iz',13))),
 bs('20 cm’lik kâğıtta 6 cm’lik resim, soldan 3 cm sonra başlıyor. Kâğıt ters çevrilip kumaşa basılıyor.',S(146,R(16,12,288,34,'c-cizgi',0),R(16+3*14.4,12,6*14.4,34,M,0),T(16+1.5*14.4,33,'3',13),T(16+6*14.4,33,'6',13),T(16+14.5*14.4,33,'11',13),T(160,64,'kâğıtta',13),R(16,84,288,34,'c-cizgi',0),R(16+11*14.4,84,6*14.4,34,Y3,0),T(16+5.5*14.4,105,'11',13),T(16+14*14.4,105,'6',13),T(16+18.5*14.4,105,'3',13),T(160,136,'kumaşta',13)),'kâğıtta sağdaki boşluk: 20 − 3 − 6 = 11','çevrilince sağdaki boşluk sola geçer','kumaşta soldan 11 cm sonra başlar'),
 a('Resmin genişliğini çıkarmayı unutma. Yalnız 20 − 3 yaparsan resmin bittiği yeri bulursun, başladığı yeri değil.')],
 q('15 cm’lik kâğıtta 4 cm’lik resim soldan 2 cm sonra başlıyor. Kâğıt ters çevrilip basılınca resmin **solunda** kaç cm boşluk olur?',['9','2','13'],0,['2, kâğıdın solundaki boşluk. Kâğıt dönünce o sağa geçer, sağdaki sola gelir.','Resmin eni unutulmuş. 15’ten hem 2’yi hem 4’ü çıkar.'],'Evet: 15 − 2 − 4 = 9, sağdaki boşluk sola geçti.'),
 [a('Avucunu boyayıp duvara bas. Başparmak sana göre soldaysa duvara basınca öbür tarafa geçer. Kâğıdın solu ile sağı da böyle değişir.'),
  a('Bir şerit çiz, boşlukları yaz: 2, resim 4, 9. Çevirince sıra tersten okunur: 9, resim 4, 2.')],
 q('30 cm’lik kâğıtta 10 cm’lik resim soldan 5 cm sonra başlıyor. Kâğıt ters çevrilip basılınca resmin **solunda** kaç cm boşluk olur?',['25','5','15'],2,['Resmin eni unutulmuş. 30’dan hem 5’i hem 10’u çıkar.','Kâğıt dönünce soldaki boşluk sağa geçer.'],'Evet: 30 − 5 − 10 = 15.')),
P(B4_,'İki kez katlanıp kesilen kâğıt',[
 a('Kare bir kâğıdı önce sağdan sola, sonra alttan üste katla. Dört kat oldu. Bir köşesinden küçük bir üçgen kes.',katlama()),
 a('Açarken **son katladığını ilk aç**. Her kat izi bir ayna. Açtıkça kesikler o aynaya göre yansır.',acilim()),
 b('Adım adım bakalım.','1. açılış: ayna yatay, kesik alta yansır','2 kesik oldu','2. açılış: ayna dikey, ikisi sağa yansır','4 kesik oldu'),
 a('Kesikler hep aynı duruşta **olmaz**. Alttakiler baş aşağı, sağdakiler ters yöne bakar. Şıkta dördü de aynı duruşta çizilmişse o yanlıştır.'),
 a('Kesiğin kat izine uzaklığı da korunur. Kat izlerinden uzak kesik, açınca kâğıdın köşelerine düşer. Kat izlerinin birleştiği köşedeki kesik, kâğıdın ortasında toplanır.')],
 q('Kâğıt iki kez ortadan katlandı, kat izlerinden uzak bir yerinden delindi. Açılınca kaç delik görünür?',['2','4','1'],1,['Bu, bir kez katlanınca olurdu. İkinci katlama sayıyı yine ikiye katlar.','Delgeç bütün katları deler. Kâğıt kaç kattı?'],'Evet: kâğıt 4 kattı, 4 delik çıkar.'),
 [a('Peçeteyi düşün. Katlı peçeteyi ısırırsan açınca birden çok iz çıkar. Bir kez katlıysa 2 iz, iki kez katlıysa 4 iz.'),
  a('Her açışta gördüğün kadar iz daha gelir: 1, 2, 4.')],
 q('Kâğıt sağdan sola **bir kez** katlanıp iki yerinden delindi. Delikler kat izinin üstünde değil. Açılınca kaç delik görünür?',['2','8','4'],2,['Her deliğin aynada bir eşi olur. Kâğıt 2 kattı.','8, iki kez katlansaydı çıkardı. Kâğıt bir kez katlanmış.'],'Evet: 2 deliğin 2 de görüntüsü var.')),
P(B4_,'Tekrar eden desen: kaç motif var?',[
 a('Duvar şeridine aynı motif basılıyor. Her motif, bir öncekinin 15 cm sağa ötelenmişi. Motifin eni 10 cm, şerit 100 cm.',motifler()),
 a('15 cm, bir motifin **başından** öbürünün **başına** kadardır. İçinde hem motif hem boşluk var.'),
 b('Kaç motif var? **İlk motifi ayrı tut.**','ilk motif 10 cm yer kaplar','kalan: 100 − 10 = 90 cm','her yeni motif 15 cm ilerletir: 90 ÷ 15 = 6','ilkini ekle: 6 + 1 = 7 motif'),
 a('6, motif sayısı değil **öteleme** sayısıdır. 7 motifin arasında 6 kayma var. Bir elin parmaklarına bak: 5 parmak, 4 aralık.')],
 q('Motifin eni 5 cm. Her motif bir öncekinin 8 cm sağa ötelenmişi. Şerit 45 cm ve motifle bitiyor. Kaç motif var?',['6','5','9'],0,['5, kayma sayısı: 40 ÷ 8. İlk motifi de say.','45 ÷ 5 yapılmış, boşluklar sayılmamış.'],'Evet: 45 − 5 = 40, 40 ÷ 8 = 5, ilkiyle 6.'),
 [b('Az motifle dene. En 5 cm, kayma 8 cm.','1 motif: 5 cm’de biter','2 motif: 5 + 8 = 13 cm’de biter','3 motif: 13 + 8 = 21 cm’de biter'),
  a('3 motif için 8’i yalnız 2 kez ekledin. Motif sayısı hep kaymadan bir fazla.')],
 q('Motifin eni 20 cm. Her motif bir öncekinin 30 cm sağa ötelenmişi. Şerit 140 cm ve motifle bitiyor. Kaç motif var?',['4','5','7'],1,['4, kayma sayısı: 120 ÷ 30. İlk motifi de say.','140 ÷ 20 yapılmış, boşluklar sayılmamış.'],'Evet: 140 − 20 = 120, 120 ÷ 30 = 4, ilkiyle 5.')),
P(B4_,'Tek yansıma, çift yansıma',[
 a('Fayanslar yan yana diziliyor. Her fayans, solundakinin ortak kenara göre yansıması olsun.',fayans(5)),
 a('1. fayans düz, 2. ters, 3. yine düz. Bir kez yansıyınca ters döner, **bir daha yansıyınca eski hâline döner**.'),
 a('Yani yansıma sayısı **çiftse** fayans ilkiyle aynı durur, **tekse** ters durur.'),
 b('Birlikte: 8. fayans nasıl durur?','1. fayanstan 8.’ye 8 − 1 = 7 yansıma','7 tek sayı','8. fayans ilkinin tersi'),
 a('Duvarda bir de aşağı doğru yansıma olabilir. İki yönü **ayrı ayrı** say. Sağa giderken sağ-sol, aşağı inerken alt-üst değişir.'),
 b('4. satır, 7. sütundaki fayans nasıl durur?','sağa: 7 − 1 = 6, çift, sağ-sol aynı','aşağı: 4 − 1 = 3, tek, alt-üst ters','ilkinin alt-üst yansıması gibi durur')],
 q('Her fayans solundakinin yansıması. 12. fayans, 1. fayansa göre nasıl durur?',['Aynı durur','Sağ-sol ters durur','Baş aşağı durur'],1,['12 çift ama yansıma sayısı 12 değil. 1. fayanstan 12.’ye kaç yansıma var?','Alt-üst, aşağı doğru yansıyınca değişir. Burada yana gidiliyor.'],'Evet: 12 − 1 = 11 yansıma, tek sayı.'),
 [a('Yazısı üstte duran bir parayı çevir: tura. Bir daha çevir: yine yazı. Çift sayıda çevirirsen başladığın yüze dönersin.'),
  b('Fayansta da çevirişleri say.','2. fayans: 1 çeviriş, ters','3. fayans: 2 çeviriş, düz','4. fayans: 3 çeviriş, ters')],
 q('Her fayans solundakinin yansıması. Hangi fayans 1. fayansla **aynı** durur?',['10.','6.','9.'],2,['10 − 1 = 9 yansıma var. 9 tek sayı.','6 − 1 = 5 yansıma var. 5 tek sayı.'],'Evet: 9 − 1 = 8 yansıma, çift sayı.')),
P(B4_,'Uzayan işlemde turu bul',[
 a('Bir robotun iki tuşu var. S: 2 birim sağa ötele. Y: x eksenine göre yansıt. Tuşlara hep S, S, Y düzeniyle basılıyor.'),
 bs('Robot (0, 3)’te. İlk turu tek tek yazalım.',KS(-1,8,-4,4,Ok((0,3),(2,3)),Ok((2,3),(4,3)),Ok((4,3),(4,-3)),Nk(0,3,'başta',22,-9),Nk(4,-3,'tur sonu',36,5,Y3),u=26),'S: (2, 3)','S: (4, 3)','Y: (4, −3)'),
 a('Bir tur 3 basış. Turda apsis **4 artıyor**, ordinatın **işareti değişiyor**. Bir tur daha yazarsan aynısını görürsün.'),
 b('13 basıştan sonra nerede? Önce turları ayır.','13’ün içinde 3 dört kez var: 12 basış','artan 1 basış var','yani 4 tur ve 1 basış'),
 b('Şimdi yerini bul.','4 turda apsis 4 × 4 = 16 artar','işaret 4 kez değişti, çift: ordinat yine 3','4 tur sonra (16, 3)','artan basış S: (18, 3)'),
 a('Artan basışları unutma. Turun içinde öteleme yukarı-aşağı da varsa kuralı uydurma, **iki turu tek tek yaz**, ne tekrar ediyor gör.')],
 q('Aynı robot (0, 3)’ten başladı, S, S, Y düzeniyle **9 kez** basıldı. Nerededir?',['(12, 3)','(18, −3)','(12, −3)'],2,['Apsis doğru. 3 tur var, işaret 3 kez değişti: tek sayı.','Her basışta 2 sağa gidilmiş. Y tuşunda sağa gidilmez.'],'Evet: 3 tur. Apsis 12, işaret 3 kez değişti: −3.'),
 [a('Haftanın günleri gibi düşün. 10 gün sonra hangi gün? 7’lik bir haftayı ayırır, artan 3 günü sayarsın. Burada hafta yerine tur var.'),
  b('9 basış için:','9 ÷ 3 = 3 tur, artan yok','1. tur sonu (4, −3)','2. tur sonu (8, 3)','3. tur sonunu sen yaz')],
 q('Aynı robot (0, 3)’ten başladı, S, S, Y düzeniyle **6 kez** basıldı. Nerededir?',['(12, 3)','(8, 3)','(8, −3)'],1,['Her basışta 2 sağa gidilmiş. Y tuşunda sağa gidilmez.','Apsis doğru. 2 tur var, işaret iki kez değişti: eski hâline döner.'],'Evet: 2 tur, apsis 8, ordinat yine 3.')),
P(B5_,'Krokide 1 birim kaç santim?',[
 a('Krokide 1 kare gerçekte başka bir boydur. Soruda “1 birim 20 cm’dir” yazıyorsa her birimi 20 ile çarparsın.'),
 b('Uzunlukta iş kısa: 6 birimlik yol, 1 birim 20 cm ise kaç cm?','6 × 20','120 cm'),
 a('Alanda dikkat! 1 birimkarenin **iki kenarı** da 20 cm’dir. Alanı 20 değil 20 × 20 = 400 cm² olur.',birimkare()),
 bs('Birlikte: (1, 1), (4, 1), (4, 3), (1, 3) köşeli dikdörtgenin gerçek alanı kaç cm^{2}? 1 birim 20 cm.',KS(-1,6,-1,4,Cg([(1,1),(4,1),(4,3),(1,3)]),Yz(2.5,2,'6 birimkare'),u=30),'eni: 4 − 1 = 3 birim','boyu: 3 − 1 = 2 birim','3 × 2 = 6 birimkare','6 × 400 = 2400 cm^{2}'),
 a('Şekil bir de yansıyıp görüntüsüyle birlikte tek şekil oluyorsa ve üst üste gelmiyorlarsa alan **iki katına** çıkar. Üst üste gelirlerse ortak bölgeyi iki kez sayma.')],
 q('1 birim 10 cm’dir. Krokide alanı 5 birimkare olan şeklin gerçek alanı kaç cm^{2} olur?',['50','500','5000'],1,['Yalnız 10 ile çarpılmış. 1 birimkare 10 × 10 cm^{2} eder.','Bir sıfır fazla. 10 × 10 = 100, sonra 5 ile çarp.'],'Evet: 5 × 100 = 500.'),
 [a('1 metre 100 cm. Peki 1 metrekarelik halının içinde kaç tane 1 cm’lik kare var? 100 değil: 100 sıra, her sırada 100 kare. Alan iki yönde büyür.'),
  b('1 birim 3 cm olsun, küçük küçük çizelim.','1 birimkare: 3 sıra, her sırada 3 kare','3 × 3 = 9 cm^{2}')],
 q('1 birim 5 m’dir. Krokide alanı 4 birimkare olan bahçenin gerçek alanı kaç m^{2} olur?',['100','20','400'],0,['Yalnız 5 ile çarpılmış. 1 birimkare 5 × 5 m^{2} eder.','4 × 5 de karelenmiş. Yalnız 1 birimin karesini al: 25, sonra 4 ile çarp.'],'Evet: 5 × 5 = 25, 4 × 25 = 100.')),
P(B5_,'Eğik uzaklığı bulmak',[
 a('Eğik giden bir çizgiyi kare sayarak ölçemezsin. Ama yanına bir **dik üçgen** çizersen boyunu hesaplarsın.',uc34()),
 a('Kural: iki dik kenarın kareleri toplamı, eğik kenarın karesine eşittir. Bir sayının **karesi**, kendisiyle çarpımıdır.'),
 b('Şekildeki için yapalım.','4 × 4 = 16 ve 3 × 3 = 9','16 + 9 = 25','hangi sayının karesi 25? 5','eğik kenar 5 birim'),
 b('İki nokta verilmişse dik kenarları koordinatlardan bul: (−4, 1) ile (5, 13).','yatay: 5 − (−4) = 9','dikey: 13 − 1 = 12','kareleri topla: 81 + 144 = 225','15 × 15 = 225: uzaklık 15 birim'),
 a('En sık yanlış, 9 ile 12’yi toplamaktır. Bu, köşeden dolaşan yoldur. Eğik yol **kestirmedir**, 21’den kısa çıkmalı.')],
 q('Bir dik üçgenin dik kenarları 5 ve 12 birim. Eğik kenarı kaç birimdir?',['17','13','7'],1,['İki kenar toplanmış. Önce karelerini al, sonra topla.','Kenarlar çıkarılmış. Karelerini topla: 25 + 144.'],'Evet: 25 + 144 = 169, 13 × 13 = 169.'),
 [b('Kareleri küçük bir listeye yaz, tersten okursun.','6 × 6 = 36, 8 × 8 = 64','36 + 64 = 100','listede 100’ü ara: 10 × 10'),
  a('Eğik kenar hep en uzun kenardır. Ama iki dik kenarın toplamından kısadır, çünkü kestirme yoldur.',S(146,pol([(80,122),(240,122),(240,2)]),T(160,140,'8',13),T(252,66,'6',13),T(148,54,'10',13)))],
 q('Bir nokta (0, 0)’dan (3, 4)’e dümdüz gidiyor. Kaç birim yol alır?',['7','25','5'],2,['Önce sağa sonra yukarı gidilmiş. Dümdüz yol daha kısadır.','25, karelerin toplamı. Karesi 25 olan sayıyı bul.'],'Evet: 9 + 16 = 25, 5 × 5 = 25.')),
P(B5_,'Dereye uğrayan en kısa yol',[
 a('Çoban A’da. Dereye uğrayıp B’deki ağıla gidecek. Dere x ekseninin üstünde. Dereye **nerede** uğrarsa yol en kısa olur?',KS(-4,6,-3,5,Ay(y=0,ara=(-4,6),ad=''),Nk(-3,2,'A',0,-10),Nk(5,4,'B',0,-10,Y3),Ok((-3,2),(2,0)),Ok((2,0),(5,4)),Yz(3.4,-1.5,'dere: x ekseni'))),
 a('Burada ayna işe yarar. A’yı dereye göre yansıt, A′ olsun. Derenin her noktası A ile A′’ye **eşit uzaklıktadır**, çünkü dere kat izidir.',KS(-4,6,-3,5,Ay(y=0,ara=(-4,6),ad=''),Ok((-3,2),(2,0)),Kc((-3,-2),(2,0)),Nk(-3,2,'A',0,-10),Nk(-3,-2,'A′',-14,4,Y3))),
 a('Öyleyse yola A yerine A′’den başlayabilirsin, uzunluk değişmez. A′’den B’ye en kısa yol ise **düz çizgidir**.',KS(-4,6,-3,5,Ay(y=0,ara=(-4,6),ad=''),Kc((-3,2),(-1/3,0)),Ok((-3,-2),(5,4)),Nk(-3,2,'A',0,-10),Nk(-3,-2,'A′',-14,4,Y3),Nk(5,4,'B',0,-10,Y3))),
 a('Bu çizginin dereyi kestiği yer, çobanın uğrayacağı yerdir. Bize çoğu zaman yalnız yolun boyu sorulur.'),
 b('A(−3, 2) ise A′(−3, −2). B(5, 4). Boyunu bul.','yatay: 5 − (−3) = 8','dikey: 4 − (−2) = 6','kareleri topla: 64 + 36 = 100','10 × 10 = 100: yol 10 birim'),
 b('Krokide 1 birim 100 metre ise:','10 × 100','1000 metre'),
 a('En sık yanlış, A ile B’nin arasını ölçmektir. O yol dereye hiç uğramaz. Önce **yansıt**, sonra ölç.')],
 q('Dere x ekseni. A(0, 3)’ten çıkıp dereye uğrayarak B(8, 3)’e gidilecek. En kısa yol kaç birimdir?',['8','10','14'],1,['8, A ile B’nin arası. Bu yol dereye uğramaz. Önce A’yı yansıt.','Dereye inilip kıyıdan yürünmüş: 3 + 8 + 3. Çapraz yol daha kısa.'],'Evet: A′(0, −3). Yatay 8, dikey 6: 64 + 36 = 100, 10 birim.'),
 [a('Krokiyi dere boyunca katlanan bir kâğıt say. A’yı öbür yana düşür. Şimdi A′ ile B arasına ip ger: ip düz durur, dereyi de kendiliğinden keser.'),
  b('A(0, 1), B(3, 3) olsun, dere x ekseni.','yansıt: A′(0, −1)','yatay 3, dikey 3 − (−1) = 4','9 + 16 = 25: yol 5 birim')],
 q('Dere x ekseni. A(1, 4)’ten çıkıp dereye uğrayarak B(6, 8)’e gidilecek. En kısa yol kaç birimdir?',['13','17','9'],0,['Yatay 5 ile dikey 12 toplanmış. Karelerini al, sonra topla.','A yansıtılmamış, 5 ile 4 toplanmış. Önce A′’yü bul.'],'Evet: A′(1, −4). Yatay 5, dikey 12: 25 + 144 = 169, 13 birim.')),
P(B5_,'Koordinatta harf varsa',[
 a('Bazen koordinatta sayı yerine harf olur: K(2m + 1, 5). Harf, bilmediğimiz bir sayının yerini tutar. 2m demek 2 × m demektir.'),
 a('Yansıma kuralını yine uygula. Sonra iki yazılışı **eşitle**, çünkü ikisi aynı noktayı anlatıyor.'),
 b('K(2m + 1, 5) noktasının y eksenine göre yansıması (−9, 5). m kaç?','y ekseninde apsisin işareti değişir','görüntüde −9 ise başta 9’du','2m + 1 = 9'),
 b('Şimdi m’yi bul. Terazinin iki yanından aynı şeyi eksilt.','iki yandan 1 çıkar: 2m = 8','iki yanı 2’ye böl: m = 4','kontrol: 2 × 4 + 1 = 9'),
 bs('Bir de şu tür: P(a, 3) y eksenine göre yansıyor, sonra 10 sağa gidip **P’nin üstüne** dönüyor. a kaç?',KS(-6,6,-1,4,Kc((5,3),(-5,3)),Nk(5,3,'P',0,-10),Nk(-5,3,'P′',0,-10,Y3),Ok((-5,2),(5,2)),Yz(0,1.5,'10 birim',13),eks=5,u=23),'P′ ile P arası 10 birim','ayna tam ortada: 10 ÷ 2 = 5','P sağda: a = 5')],
 q('A(m + 2, 3) noktasının y eksenine göre yansıması (−6, 3). m kaçtır?',['4','−8','8'],0,['m + 2 = −6 yazılmış. Bu, görüntünün apsisi. Baştaki nokta 6’daydı.','2 eklenmiş. m + 2 = 6 ise iki yandan 2 çıkar.'],'Evet: m + 2 = 6, m = 4.'),
 [a('Harfin olduğu yeri elinle kapat, yerine kutu koy: A(□, 3). Yansıması (−6, 3) ise kutuda 6 vardı.'),
  a('Şimdi elini kaldır: kutunun içinde m + 2 yazıyor. Hangi sayıya 2 eklersen 6 olur?')],
 q('B(5, n − 1) noktasının x eksenine göre yansıması (5, −7). n kaçtır?',['−6','6','8'],2,['n − 1 = −7 yazılmış. Bu, görüntünün ordinatı. Baştaki 7’ydi.','1 çıkarılmış. n − 1 = 7 ise iki yana 1 ekle.'],'Evet: n − 1 = 7, n = 8.')),
P(B5_,'Soruya nereden başlarım?',[
 a('Sınavda bu konu çoğu zaman bir hikâyeyle gelir. Hikâyeden **üç şey** ara: ilk yer, ayna ya da yön, istenen şey.'),
 a('Ayna başka adlarla gizlenir: orta çizgi, dere, yol, kat izi, “simetriği”. Öteleme de öyle: kaydı, yürüdü, itildi, taşındı.',tablo([['kat izi, dere, orta çizgi','ayna'],['kaydı, itildi, taşındı','öteleme'],['kaç metre, cm²','birimi çevir']],['soruda geçen','sana dediği'],w=(180,110))),
 b('Birlikte: “Krokide yol y ekseni üzerinde. Durak (−5, 2)’de. Yeni durak bunun yola göre simetriğine, sonra 3 birim aşağıya kuruluyor.”','ilk yer: (−5, 2)','ayna y ekseni: (5, 2)','3 aşağı: 2 − 3 = −1','yeni durak: (5, −1)'),
 a('Şıklara bakınca ara noktayı görürsen şaşırma. **Yarıda bırakılmış** sonuçlar şıklarda çoğu zaman vardır. Bütün işlemleri bitirdin mi, kontrol et.'),
 a('“Hangi komut yapılmış?” diye sorarlarsa her şıkkı dene. İki nokta verilmişse ikisinde de dene, çünkü yanlış şık birine uyup öbürüne uymayabilir.')],
 q('Sahnenin orta çizgisi y ekseni. Işık (3, 4)’te. Eşi, orta çizgiye göre simetriğine konup 2 birim sola itiliyor. Eşi nerededir?',['(−1, 4)','(−5, 4)','(−3, 4)'],1,['Simetriği doğru, sonra sağa itilmiş. Sola giderken çıkar: −3 − 2.','Bu, ara nokta. Bir de 2 birim sola itilecek.'],'Evet: (−3, 4), sonra (−5, 4).'),
 [b('Hikâyeyi at, kalanı yaz: “Işık (3, 4), ayna y ekseni, sonra 2 sola.”','(3, 4)','ayna: ordinat aynı, apsis işaret değiştirir','sola: ilk sayıdan çıkar'),
  a('Her satırda tek iş yap. Üç satır, üç nokta.')],
 q('Kayık (2, 5)’te. Dere x ekseni. Kayığın dereye göre simetriği, sonra 4 birim yukarı kaydırılıyor. Son yer neresidir?',['(2, −9)','(2, −5)','(2, −1)'],2,['Aşağı gidilmiş. Yukarı çıkınca topla: −5 + 4.','Bu, ara nokta. Bir de 4 birim yukarı kaydırılacak.'],'Evet: (2, −5), sonra (2, −1).')),
P(B5_,'Hepsi birlikte: iki renkli cam',[
 a('Soru: “Mavi cam krokide x’te 1 ile 4, y’de 1 ile 3 arasında. y eksenine göre yansıtılıp 4 sağa, 1 yukarı ötelenince yeşil camın yeri bulunuyor. 1 birim 10 cm.”',KS(-5,5,-1,5,Cg([(1,1),(4,1),(4,3),(1,3)]),Yz(2.5,2,'mavi'))),
 a('İstenen: iki camın üst üste geldiği bölgenin gerçek alanı. İstenenin altını çizdik, şimdi sırayla gidelim.'),
 bs('Önce yansıt. Soldaki kenar sağa, sağdaki sola geçer.',KS(-5,5,-1,5,Cg([(1,1),(4,1),(4,3),(1,3)]),Cg([(-4,1),(-1,1),(-1,3),(-4,3)],'c-dolu2'),Yz(2.5,2,'mavi'),Yz(-2.5,2,'ara')),'x: 1 ile 4 arası, −4 ile −1 arası oldu','y: 1 ile 3 arası, aynı'),
 bs('Sonra ötele: 4 sağa, 1 yukarı.',KS(-5,5,-1,5,Cg([(1,1),(4,1),(4,3),(1,3)]),Cg([(0,2),(3,2),(3,4),(0,4)],Y3),Cg([(1,2),(3,2),(3,3),(1,3)],'c-dolu2'),Yz(2,2.5,'ortak')),'x: −4 + 4 = 0 ve −1 + 4 = 3','y: 1 + 1 = 2 ve 3 + 1 = 4'),
 a('Ortak bölge iki camın da kapladığı yerdir. x’te 1 ile 3, y’de 2 ile 3 arası. Şekilde kareleri say.'),
 b('Son iş gerçek alan.','ortak bölge: 2 × 1 = 2 birimkare','1 birimkare: 10 × 10 = 100 cm^{2}','2 × 100 = 200 cm^{2}')],
 q('Krokide 1 birim 5 m. Depo (−2, 3)’te. İkinci depo x eksenine göre simetriğine kuruluyor. İki depo arası kaç metredir?',['6','30','15'],1,['6 birim bulunmuş. Bir de metreye çevir: her birim 5 m.','Yalnız eksene kadar olan yol. Öbür yanda bir o kadar daha var.'],'Evet: 3 + 3 = 6 birim, 6 × 5 = 30 m.'),
 [b('Üç küçük soruya böl.','depo aynaya kaç birim uzak? 3','görüntüsüne kaç birim uzak? 3 + 3','bir birim kaç metre?'),
  a('Son satırı yapmadan bırakırsan elinde birim kalır, metre değil.')],
 q('Krokide 1 birim 2 m. Ağaç (4, 1)’de. İkinci ağaç y eksenine göre simetriğine dikiliyor. İki ağaç arası kaç metredir?',['8','16','4'],1,['8 birim bulunmuş ya da tek yan alınmış. Arası 8 birim, her birim 2 m.','Ayna x ekseni alınmış. y eksenine uzaklık ilk sayıdan okunur.'],'Evet: 4 + 4 = 8 birim, 8 × 2 = 16 m.')),
]

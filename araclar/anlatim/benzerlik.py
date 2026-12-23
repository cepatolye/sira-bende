from ortak import *
_s=[0]
def Q(kok,d,y1,n1,y2,n2,evet,sekil=None):
    # doğru şıkkın yeri sırayla değişir
    k=[2,0,1,1,2,0,0,1,2][_s[0]%9];_s[0]+=1
    s=[y1,y2];s.insert(k,d);return q(kok,s,k,[n1,n2],evet,sekil)
# --- geometri: noktalar matematik düzleminde verilir, kutuya ölçekle sığdırılır ---
def yer(P,H=160,px=40,py=24,x0=0,W=320):
    X=[p[0] for p in P.values()];Y=[p[1] for p in P.values()];w=max(X)-min(X) or 1;h=max(Y)-min(Y) or 1
    s=min((W-2*px)/w,(H-2*py)/h);ox=x0+(W-s*w)/2;oy=(H+s*h)/2
    return {k:(ox+(a-min(X))*s,oy-(b_-min(Y))*s) for k,(a,b_) in P.items()}
def cok(D,k,c='c-dolu'):return f"<polygon class='{c}' points='{' '.join(f'{D[i][0]:.1f},{D[i][1]:.1f}' for i in k)}'/>"
def dg(D,k,c='c-cizgi'):return L(*[round(v,1) for i in k for v in D[i]],c)
def _b(x,y):
    n=math.hypot(x,y) or 1;return x/n,y/n
def ort(D,k):return sum(D[i][0] for i in k)/len(k),sum(D[i][1] for i in k)/len(k)
def koz(D,k,m=None,f=15,ad=None):
    # köşe harfleri: m merkezinden dışarı doğru
    m=m or ort(D,k);o=[]
    for i in k:
        u,v=_b(D[i][0]-m[0],D[i][1]-m[1]);o.append(T(D[i][0]+u*13,D[i][1]+v*13+5,(ad or {}).get(i,i),f))
    return ''.join(o)
def nok(D,k,yaz,dx=0,dy=0,f=15):return T(D[k][0]+dx,D[k][1]+dy+5,yaz,f)
def kn(D,k,yaz,uz,f=14,ek=0,t=.5):
    # kenar yazısı: uz noktasından (ya da harfinden) uzak tarafa
    a_,b_=D[k[0]],D[k[1]];uz=D[uz] if isinstance(uz,str) else uz
    mx,my=a_[0]+(b_[0]-a_[0])*t,a_[1]+(b_[1]-a_[1])*t;u,v=_b(-(b_[1]-a_[1]),b_[0]-a_[0])
    if (mx-uz[0])*u+(my-uz[1])*v<0:u,v=-u,-v
    d=abs(u)*len(yaz)*f*.27+abs(v)*f*.5+5+ek;return T(mx+u*d,my+v*d+f*.35,yaz,f)
def dk(D,k,s=10):
    p,o,r=D[k[0]],D[k[1]],D[k[2]];u=_b(p[0]-o[0],p[1]-o[1]);v=_b(r[0]-o[0],r[1]-o[1])
    return f"<path class='c-cizgi' d='M{o[0]+u[0]*s:.1f} {o[1]+u[1]*s:.1f} L{o[0]+(u[0]+v[0])*s:.1f} {o[1]+(u[1]+v[1])*s:.1f} L{o[0]+v[0]*s:.1f} {o[1]+v[1]*s:.1f}'/>"
def yay(D,k,r=20,yaz='',ek=0,f=13,c='c-vurgu'):
    p,o,q_=D[k[0]],D[k[1]],D[k[2]];u=_b(p[0]-o[0],p[1]-o[1]);v=_b(q_[0]-o[0],q_[1]-o[1]);sw=1 if u[0]*v[1]-u[1]*v[0]>0 else 0
    s=f"<path class='{c}' d='M{o[0]+u[0]*r:.1f} {o[1]+u[1]*r:.1f} A{r} {r} 0 0 {sw} {o[0]+v[0]*r:.1f} {o[1]+v[1]*r:.1f}'/>"
    if yaz:
        m=_b(u[0]+v[0],u[1]+v[1]);d=r+abs(m[0])*len(yaz)*f*.27+abs(m[1])*f*.5+4+ek;s+=T(o[0]+m[0]*d,o[1]+m[1]*d+f*.35,yaz,f)
    return s
def es(D,k,n=1):
    # eşit uzunluk çentiği
    a_,b_=D[k[0]],D[k[1]];mx,my=(a_[0]+b_[0])/2,(a_[1]+b_[1])/2;t=_b(b_[0]-a_[0],b_[1]-a_[1]);o=[]
    for i in range(n):
        c=(i-(n-1)/2)*5;x,y=mx+t[0]*c,my+t[1]*c;o.append(L(round(x-t[1]*6,1),round(y+t[0]*6,1),round(x+t[1]*6,1),round(y-t[0]*6,1)))
    return ''.join(o)
def aci(B,C,h=1):
    # taban açıları B ve C olan üçgen, yüksekliği h
    r=math.radians;x=h/math.tan(r(B));return {'A':(x,h),'B':(0,0),'C':(x+h/math.tan(r(C)),0)}
def dik3(a_,b_):return {'A':(0,b_),'B':(0,0),'C':(a_,0)}
def liste(*k):
    o=[]
    for i,t in enumerate(k):o+=[R(10,6+i*36,30,28,B2),T(25,26+i*36,str(i+1),15),T(52,26+i*36,t,14,a='start')]
    return S(8+36*len(k),*o)
E1,E2,E3,E4,E5='Eş şekiller','Benzer şekiller','Oranla hesap','Benzer üçgeni bulmak','Sınavdaki gibi'
def ucg(a_,b_,c_):
    x=(c_*c_-b_*b_+a_*a_)/(2*a_);return {'A':(x,math.sqrt(c_*c_-x*x)),'B':(0,0),'C':(a_,0)}
def ikili(k3,k=1,y1=None,y2=None,ad='DEF',H=150,ters=0,ara=.35,ek=lambda D:'',harf=1,py=26):
    # k3: (|BC|,|AC|,|AB|); ikinci üçgen k katı
    P=ucg(*k3);w=max(p[0] for p in P.values());u=w+ara*w*max(1,k)
    for h,g in zip('def','ABC'):
        x,y=P[g];P[h]=(u+(w-x if ters else x)*k,y*k)
    D=yer(P,H,30,py);A_={'a':'A'};m1,m2=ort(D,'ABC'),ort(D,'def')
    return S(H,cok(D,'ABC'),cok(D,'def',B2),*([koz(D,'ABC',m1),koz(D,'def',m2,ad=dict(zip('def',ad)))] if harf else []),*(kn(D,q_,t,m1) for q_,t in (y1 or {}).items()),*(kn(D,q_,t,m2) for q_,t in (y2 or {}).items()),ek(D))
def ic(t,yan,H=190,x=3.2,h=7,w=9,ek=lambda D:'',ust='D',harf='ABCDE'):
    # [DE] // [BC]; t = |AD| / |AB|
    A_=(x,h);P={'A':A_,'B':(0,0),'C':(w,0),'D':(x*(1-t),h*(1-t)),'E':(x+(w-x)*t,h*(1-t))};D=yer(P,H,60,26);m=ort(D,'ABC')
    o=[cok(D,'ABC'),cok(D,'ADE',B2)]
    for k,t_ in yan.items():o.append(kn(D,k,t_,D['A'] if k=='DE' else m))
    return S(H,*o,nok(D,'A','A',0,-13),nok(D,'B','B',-12,4),nok(D,'C','C',12,4),nok(D,'D','D',-13,0),nok(D,'E','E',13,0),ek(D))
def dort(w,h,s,yw,yh,x,y,c=B1):return R(x,y,w*s,h*s,c,0)+T(x+w*s/2,y+h*s+17,yw,14)+T(x-len(yh)*4-6,y+h*s/2+5,yh,14)
def foto(*L_,s=9,H=130):
    # (en, boy, sınıf)
    top=sum(w*s for w,_,_ in L_)+44*(len(L_)-1);x=(320-top)/2+8;o=[]
    for w,h,c in L_:o.append(dort(w,h,s,str(w),str(h),x,H-26-h*s,c));x+=w*s+44
    return S(H,*o)
def yonde():
    # iki paralel, bir kesen; yöndeş açılar
    D={'a':(40,40),'b':(280,40),'c':(40,110),'d':(280,110),'p':(214,8),'q':(104,146)}
    sl=(104-214)/(146-8);D['K']=(214+sl*(40-8),40);D['L']=(214+sl*(110-8),110)
    return S(156,dg(D,'ab'),dg(D,'cd'),dg(D,'pq'),yay(D,'bKp',16,'50°'),yay(D,'dLp',16,'50°'),T(56,32,'paralel',13),T(56,102,'paralel',13))
def ters_():
    D={'a':(60,20),'b':(260,100),'c':(60,100),'d':(260,20),'O':(160,60)}
    return S(120,dg(D,'ab'),dg(D,'cd'),yay(D,'aOc',20,'44°'),yay(D,'dOb',20,'44°'))
def kelebek(w1=6,w2=4,h=5,yan=None,H=190,harf='ABCDO'):
    c=max(w1,w2)/2;P={'A':(c-w1/2,h),'B':(c+w1/2,h),'C':(c-w2/2,0),'D':(c+w2/2,0),'O':(c,h*w2/(w1+w2))};D=yer(P,H,60,28)
    y={'AB':'O','CD':'O','AO':'B','OD':'C','BO':'A','OC':'D'}
    return S(H,cok(D,'ABO'),cok(D,'CDO',B2),*(kn(D,k,t,D[y[k]]) for k,t in(yan or {}).items()),nok(D,'A','A',-12,-4),nok(D,'B','B',12,-4),nok(D,'C','C',-12,4),nok(D,'D','D',12,4),nok(D,'O','O',15,0))
def dere():
    P={'A':(0,28),'B':(0,0),'C':(20,0),'D':(25,0),'E':(25,-7)};D=yer(P,220,60,27)
    return S(220,cok(D,'ABC'),cok(D,'CDE',B2),dk(D,'ABC'),dk(D,'CDE',6),nok(D,'A','A',0,-11),nok(D,'B','B',-11,8),nok(D,'C','C',-4,13),nok(D,'D','D',8,-9),nok(D,'E','E',11,4),kn(D,'AB','?',D['C']),kn(D,'BC','20',D['A'],t=.45),kn(D,'CD','5',D['E']),kn(D,'DE','7',D['C']))
def lamba():
    P={'L':(0,6),'T':(0,0),'U':(9,0),'S':(12,0),'K':(9,1.5)};D=yer(P,170,40,26);m=(D['T'][0],D['T'][1])
    return S(170,dg(D,'LT'),dg(D,'TS'),dg(D,'LS','c-ince'),dg(D,'KU','c-vurgu'),dk(D,'LTS',8),kn(D,'LT','6 m',D['S']),kn(D,'TU','9 m',D['L']),kn(D,'US','g',D['L']),T(D['K'][0]-24,D['K'][1]+18,'1,5 m',13),T(D['L'][0]+28,D['L'][1]+1,'lamba',13))
def goz():
    P={'G':(0,1.5),'g':(0,0),'S':(2,2.5),'s':(2,0),'m':(2,1.5),'K':(12,7.5),'k':(12,0),'n':(12,1.5)};D=yer(P,190,34,24)
    return S(190,dg(D,'gk'),dg(D,'Gg','c-vurgu'),dg(D,'Ss','c-vurgu'),dg(D,'Kk','c-vurgu'),dg(D,'GK'),dg(D,'Gn','c-ince'),kn(D,'mn','göz hizası',D['K'],13,t=.55),kn(D,'gs','2 m',D['K'],13),kn(D,'sk','10 m',D['K'],13),T(D['K'][0]+16,(D['K'][1]+D['n'][1])/2+5,'?',15),T(D['G'][0]-17,D['G'][1]+14,'1,5',13),T(D['S'][0]+2,D['S'][1]-9,'2,5',13))
def donuk():
    P={'A':(0,8),'B':(0,0),'C':(6,0),'E':(0,3),'D':(2.4,4.8)};D=yer(P,210,70,24)
    return S(210,cok(D,'ABC'),cok(D,'ADE',B2),dk(D,'ABC',9),dk(D,'ADE',9),nok(D,'A','A',0,-12),nok(D,'B','B',-11,6),nok(D,'C','C',12,4),nok(D,'E','E',-12,0),nok(D,'D','D',11,-5),kn(D,'BC','6',D['A']),kn(D,'AD','4',D['E']),T(D['A'][0]-30,(D['A'][1]+D['B'][1])/2-14,'|AB| = 8',13,a='end'))
def cati_():
    P={'A':(6,6),'B':(0,0),'C':(12,0),'p':(4,0),'q':(8,0),'r':(8,4),'s':(4,4)};D=yer(P,170,40,26)
    return S(170,cok(D,'ABC'),cok(D,'Asr',B2),cok(D,'pqrs',B3),kn(D,'sr','4',D['A']),T(D['A'][0],D['p'][1]-20,'pencere',13),T(D['A'][0],D['p'][1]+18,'taban 12, yükseklik 6',13))
def karek():
    P={'A':(0,6),'B':(0,0),'C':(12,0),'F':(0,4),'E':(4,4),'D':(4,0)};D=yer(P,160,40,26)
    return S(160,cok(D,'ABC'),cok(D,'AFE',B2),cok(D,'BDEF',B3),koz(D,'ABC'),nok(D,'E','E',9,-8),nok(D,'F','F',-12,0),kn(D,'AF','6 − x',D['C']),kn(D,'FE','x',D['A']),kn(D,'BC','12',D['A'],t=.7),nok(D,'D','D',0,14))
def ipler():
    P={'A':(0,12),'B':(0,0),'C':(8,0),'D':(8,4),'K':(6,3),'H':(6,0)};D=yer(P,220,60,24)
    return S(220,dg(D,'BC'),dg(D,'AB','c-vurgu'),dg(D,'CD','c-vurgu'),dg(D,'AC'),dg(D,'BD'),dg(D,'KH','c-ince'),dk(D,'KHB',8),nok(D,'K','K',0,-15),nok(D,'A','A',0,-12),nok(D,'B','B',-12,4),nok(D,'C','C',12,4),nok(D,'D','D',12,-4),nok(D,'H','H',0,14),kn(D,'AB','12',D['C']),kn(D,'CD','4',D['B']))
def levha():
    P={'P':(0,0),'A':(0,8),'B':(6,0),'R':(14,0),'C':(14,6)};D=yer(P,190,50,24)
    return S(190,cok(D,'ABC'),cok(D,'APB',B2),cok(D,'BRC',B3),dk(D,'APB',8),dk(D,'BRC',8),dk(D,'ABC',9),nok(D,'A','A',0,-12),nok(D,'B','B',0,14),nok(D,'C','C',0,-12),nok(D,'P','P',-10,10),nok(D,'R','R',10,10),kn(D,'AP','8',D['C']),kn(D,'CR','6',D['A']))
def kagit2():
    x=100;h=100;w=141
    return S(148,R(x-10,16,w,h,B1,0),L(x-10+w/2,16,x-10+w/2,16+h),T(x-28,70,'10',14),T(x-10+w/4,70,'yarı',13),T(x-10+3*w/4,70,'yarı',13),T(x-10+w/2,136,'uzun kenar x',14))
def dortpar():
    return S(134,*[R(60+i*50,8,50,100,B2 if i%2 else B1,0)+T(85+i*50,62,'5',14) for i in range(4)],T(160,128,'20',14),T(44,62,'10',14))
def isik():
    P={'L':(0,0),'a':(3,.5),'b':(3,-.5),'A':(9,1.5),'B':(9,-1.5),'e':(3,0),'f':(9,0)};D=yer(P,130,44,16)
    return S(130,dg(D,'LA','c-ince'),dg(D,'LB','c-ince'),dg(D,'Lf','c-ince'),dg(D,'ab','c-vurgu'),dg(D,'AB'),f"<circle class='c-dolu2' cx='{D['L'][0]:.1f}' cy='{D['L'][1]:.1f}' r='6'/>",T(D['L'][0],D['L'][1]+24,'lamba',13),T(D['a'][0],D['a'][1]-8,'karton',13),T(D['A'][0]+22,D['f'][1]+5,'gölge',13))
parca=[
P(E1,'Kenar, açı ve 180°',[
 a('Bu konuda hep üçgenlerin kenarları ve açılarıyla uğraşacağız. Önce adlarını hatırlayalım.'),
 a('Köşelere büyük harf verilir. A ile B arasındaki kenar **[AB]** diye, onun uzunluğu **|AB|** diye yazılır.',(lambda D:S(150,cok(D,'ABC'),kn(D,'AB','5',ort(D,'ABC')),kn(D,'AC','6',ort(D,'ABC')),kn(D,'BC','7',ort(D,'ABC')),koz(D,'ABC')))(yer(ucg(7,6,5),150,40,26))),
 a('**Açı**, bir köşede iki kenarın arasındaki açıklıktır. Derece ile ölçülür: 60°. Kapı gibi dimdik duran açı 90°’dir, adı **dik açıdır**.'),
 a('Bir üçgenin üç açısının toplamı **180°**’dir. Üçgen büyük de olsa küçük de olsa böyledir.'),
 b('İki açı belliyse üçüncüsü bulunur. A = 50°, B = 60° ise C kaç?','50 + 60 = 110','180 − 110 = 70','C = 70°')],
 Q('A = 45°, B = 75° ise C açısı kaç derecedir?','60°','120°','Bu, iki açının toplamı. 180’den çıkar.','30°','İki açı birbirinden çıkarılmış. Topla, sonra 180’den çıkar.','Evet: 180 − 120 = 60.'),
 [a('Kâğıttan üçgen kes, üç köşesini kopar, uçlarını yan yana koy. Hep düz bir çizgi çıkar. Düz çizgi 180°’dir.')],
 Q('Bir üçgenin açılarından biri 90°, biri 40° ise üçüncüsü kaç derecedir?','50°','130°','Bu, iki açının toplamı. 180’den çıkar.','40°','Eşit diye varsayılmış. 180 − 90 − 40 yap.','Evet: 180 − 130 = 50.')),
P(E1,'Eş ne demek?',[
 a('Aynı kalıptan iki kurabiye kestin. Birini ötekinin üstüne koydun. Kenarları tam çakıştı, hiçbir yer taşmadı.'),
 a('Üst üste konunca **tam çakışan** şekillere **eş** denir. Biçimleri de boyları da aynıdır.',ikili((5,4,3.2),1,harf=0)),
 a('Birini çevirsen ya da ters döndürsen yine eştir. Kurabiyeyi çevirince büyümez, küçülmez.',ikili((5,4,3.2),1,harf=0,ters=1)),
 a('Eş üçgenlerde üst üste gelen kenarlar **eşit**, üst üste gelen açılar da **eşittir**. Üst üste gelenlere **karşılıklı** denir.'),
 b('Birlikte: iki üçgenin kenarları 3, 4, 5 ve 5, 3, 4. Eş mi?','ikisini de küçükten büyüğe diz','3, 4, 5 ve 3, 4, 5','kenarlar bire bir aynı: eş'),
 a('Biçimin aynı olması yetmez. Küçük ve büyük iki kare aynı biçimdedir ama çakışmaz, eş değildir.')],
 Q('Hangi iki şekil kesinlikle eştir?','Üst üste konunca tam çakışan iki üçgen','Biri büyük, biri küçük iki kare','Biçim aynı ama boy farklı. Üst üste konunca büyük olan taşar.','Alanları eşit iki dikdörtgen','2’ye 6 ile 3’e 4’ün alanı aynı, 12. Ama çakışmazlar.','Evet: tam çakışma eşliktir.'),
 [a('İki elini avuç içleri birbirine bakacak biçimde birleştir. Parmaklar üst üste gelir. Biri ötekinin tersidir ama boyları aynıdır.')],
 Q('Bir üçgeni kâğıttan kesip ters çevirdin. Yeni duruşu eski hâline eş midir?','Eştir, boyu ve açısı değişmedi','Eş değildir, çünkü yönü değişti','Yön, uzunlukları değiştirmez. Geri çevirsen tam çakışır.','Eş değildir, çünkü açıları küçüldü','Çevirmek açıları değiştirmez. Köşeler aynı kalır.','Evet: çevirmek eşliği bozmaz.')),
P(E1,'Harf sırası eşleri söyler',[
 a('Eşlik işareti ≅ biçimindedir. ABC ≅ DEF, “ABC üçgeni DEF üçgenine eştir” diye okunur.'),
 a('Harflerin **sırası** önemlidir. Birinci harf birinciyle, ikinci ikinciyle, üçüncü üçüncüyle eşleşir.',tablo([['1. harf','A','D'],['2. harf','B','E'],['3. harf','C','F']],w=(100,70,70))),
 a('Kenarları da bu sıradan buluruz. [AB] ilk iki harf. Öteki üçgenin ilk iki harfi [DE]. Demek ki |AB| = |DE|.'),
 b('ABC ≅ DEF ve |AC| = 7 ise 7 cm olan öteki kenar hangisi?','A 1. harf, C 3. harf','öteki üçgende 1. ve 3.: D ve F','|DF| = 7 cm'),
 a('Şekil dönmüş ya da ters çizilmiş olabilir. Göze değil, **harf sırasına** güven.',ikili((6,5,4),1,{'AC':'7'},{'df':'7'},ters=1)),
 b('Açılar da öyle: ABC ≅ KLM ve B = 80° ise?','B ikinci harf','ikinci harf L','L açısı 80°')],
 Q('ABC ≅ PRS ise [BC] kenarının karşılığı hangisidir?','[RS]','[PR]','P ve R ilk iki harf. B ve C ise ikinci ve üçüncü.','[PS]','P ve S birinci ve üçüncü harf. B ve C ikinci ve üçüncü.','Evet: ikinci ve üçüncü harfler.'),
 [a('Sinemada sıra gibi. İki sıra koltuk var. Birinci sıranın 2 numarası, ikinci sıranın 2 numarasının tam arkasındadır. Harfleri alt alta yaz, eşler görünür.',tablo([['K','L','M'],['X','Y','Z']],w=(60,60,60)))],
 Q('KLM ≅ XYZ ve K açısı 35° ise hangi açı 35°’dir?','X','Y','Y ikinci harf, L ile eşleşir. K birinci harf.','Z','Z üçüncü harf, M ile eşleşir. K birinci harf.','Evet: birinci harf birinciyle.')),
P(E1,'Eş üçgenlerle hesap',[
 a('Eş üçgenlerin bütün kenarları eşit. Öyleyse **çevreleri** de eşittir. Çevre, kenarların toplamıdır.'),
 b('ABC ≅ DEF. ABC’nin çevresi 24, |AB| = 7, |EF| = 9. |DF| kaç?','|DE| = |AB| = 7','DEF’nin çevresi de 24','24 − 7 − 9 = 8','|DF| = 8'),
 b('ABC ≅ DEF, A = 70°, E = 50°. C açısı kaç?','E ile B eşleşir: B = 50°','180 − 70 − 50 = 60','C = 60°'),
 a('Bilgiler iki üçgene dağıtılmış olabilir. Hepsini **tek üçgenin üstüne** taşı, sonra hesapla.'),
 a('Eş iki dik üçgeni uzun kenarlarından birleştirirsen **dikdörtgen** olur. Duvar kaplama soruları buradan çıkar.',(lambda D:S(130,cok(D,'ABC'),cok(D,'ACD',B2),dk(D,'ABC'),dk(D,'ADC'),kn(D,'AB','20',D['C']),kn(D,'BC','30',D['A'])))(yer({'A':(0,20),'B':(0,0),'C':(30,0),'D':(30,20)},130,50,22))),
 b('Bu üçgenlerle 90’a 60’lık yüzey kaplanırsa?','yan yana 90 ÷ 30 = 3 dikdörtgen','üst üste 60 ÷ 20 = 3','3 × 3 = 9 dikdörtgen','her birinde 2 üçgen: 18')],
 Q('ABC ≅ KLM. ABC’nin çevresi 30, |AB| = 12, |LM| = 10. |KM| kaçtır?','8','18','Yalnız 12 çıkarılmış. |KL| = 12 ve |LM| = 10, ikisini de çıkar.','10','10, |LM|’dir. Çevreden bilinen iki kenarı çıkar.','Evet: 30 − 12 − 10 = 8.'),
 [a('İkiz kardeşlerden birinin boyunu ölçtün, ötekinin kilosunu. Tıpatıp aynılarsa ikisinin de hem boyunu hem kilosunu biliyorsun demektir.')],
 Q('ABC ≅ DEF, B = 65°, D = 45° ise C açısı kaç derecedir?','70°','110°','Bu, iki açının toplamı. 180’den çıkar.','45°','D, A ile eşleşir; C ile değil. Önce A’yı yaz.','Evet: A = 45, 180 − 45 − 65 = 70.')),
P(E2,'Benzer ne demek?',[
 a('Telefonda bir fotoğrafı iki parmağınla büyüttün. Yüz büyüdü ama **biçimi bozulmadı**. İşte benzerlik budur.'),
 a('Biçimi aynı, boyu farklı olabilen şekillere **benzer** denir. İşareti ~.',ikili((4,5,3),2,{'AB':'3','BC':'4','AC':'5'},{'de':'6','ef':'8','df':'10'},H=170,harf=0)),
 a('Kenarlara bak: 3, 6 oldu. 4, 8 oldu. 5, 10 oldu. **Hepsi 2 ile çarpıldı**.'),
 a('Açılara bak: köşelerin açıklığı değişmedi. Benzer şekillerde **karşılıklı açılar eşittir**.'),
 b('Birlikte: 40°’lik açısı olan üçgeni 3 katına büyüttük.','kenarlar 3 ile çarpılır','açılar çarpılmaz','o açı yine 40°'),
 a('Eş şekiller de benzerdir. Onlarda çarpılan sayı 1’dir.')],
 Q('Kenarları 2 katına çıkarılan bir üçgenin 55°’lik açısı kaç derece olur?','55°','110°','Açı da çarpılmış. Büyüyen kenarlardır, açı aynı kalır.','27,5°','Açı ikiye bölünmüş. Büyütmek açıyı değiştirmez.','Evet: benzerlikte açılar değişmez.'),
 [a('Pizza dilimini düşün. Büyük pizzanın sekizde biri ile küçük pizzanın sekizde biri farklı boydadır. Ama uçlarındaki açı aynıdır.')],
 Q('Kenarları 2, 3, 4 olan üçgen 5 katına büyütülürse kenarları ne olur?','10, 15, 20','7, 8, 9','5 eklenmiş. Büyütürken her kenar 5 ile çarpılır.','10, 3, 4','Yalnız bir kenar büyümüş. Hepsi aynı sayıyla çarpılır.','Evet: üç kenar da 5 ile çarpıldı.')),
P(E2,'Çarp, ekleme',[
 a('Bu konunun en sık yanlışı: “Bir kenar 2 arttı, öteki de 2 artar.” Olmaz. Bakalım neden.'),
 a('4’e 2’lik bir dikdörtgen. Boyu eninin 2 katı.',foto((4,2,B1),(8,4,B2),(6,4,B3),s=11,H=80)),
 a('Ortadaki, her kenarı 2 ile **çarpılmış** hâli: 8’e 4. Boy yine enin 2 katı. Biçim aynı.'),
 a('Sağdaki, her kenara 2 **eklenmiş** hâli: 6’ya 4. Boy artık enin 2 katı değil. Daha tombul, biçim **bozuldu**.'),
 b('6’ya 10’luk fotoğrafın kısa kenarı 18 oluyor. Uzun kenar?','18 ÷ 6 = 3: üç katı olmuş','uzun kenar da 3 katı','10 × 3 = 30'),
 a('Kendine “kaç **arttı**?” diye değil, “kaç **katı** oldu?” diye sor.')],
 Q('5’e 8’lik fotoğraf kırpılmadan büyütülüyor. Kısa kenar 10 oldu. Uzun kenar kaç olur?','16','13','5 eklenmiş. 5’ten 10’a 2 katı oldu, 8’i de 2 ile çarp.','8','Uzun kenar değişmemiş. Büyütmede bütün kenarlar büyür.','Evet: 2 katı, 8 × 2 = 16.'),
 [a('Limonata yapıyorsun: 1 bardak limona 3 bardak su. İki kat yapmak için 2 limon, 6 su koyarsın. İkisine de 1 eklesen 2 limon, 4 su olur, tadı değişir.')],
 Q('Hangisi 3’e 5’lik dikdörtgene benzerdir?','9’a 15','6’ya 8','İki kenara da 3 eklenmiş. Aynı sayıyla **çarpılmış** olanı ara.','3’e 10','Yalnız bir kenar çarpılmış. İkisi de çarpılmalı.','Evet: ikisi de 3 ile çarpıldı.')),
P(E2,'Oran: iki sayının bölümü',[
 a('“Kaç katı?” sorusunun cevabını bölmeyle buluruz. 12, 4’ün kaç katı? 12 ÷ 4 = 3 katı.'),
 a('Bölmeyi kesir çizgisiyle de yazarız: {{12|4}}. İki sayının bölümüne **oran** denir.'),
 b('Bazen kat tam sayı çıkmaz. 6, 4’ün kaç katı?','6 ÷ 4 = 1,5','bir buçuk katı','kontrol: 4 × 1,5 = 6'),
 a('Kesrin üstünü ve altını **aynı sayıya bölersen** değeri değişmez. Buna **sadeleştirme** denir. {{6|9}} = {{2|3}}, ikisini de 3’e böldük.',S(92,*[R(35+i*250/9,6,250/9,26,B2 if i<6 else BY,0) for i in range(9)],*[R(35+i*250/3,40,250/3,26,B2 if i<2 else BY,0) for i in range(3)],T(160,86,'9’da 6 ile 3’te 2 aynı yer',14))),
 b('Birlikte: {{15|25}}','ikisi de 5’e bölünür','15 ÷ 5 = 3 ve 25 ÷ 5 = 5','{{3|5}}'),
 a('İki oranın eşit olup olmadığını böyle anlarız: ikisini de en sade hâle getir, bak.')],
 Q('{{8|12}} oranının en sade hâli hangisidir?','{{2|3}}','{{4|8}}','İkisinden de 4 çıkarılmış. Sadeleştirirken aynı sayıya **bölünür**.','{{3|2}}','Üst ile alt yer değiştirmiş. 8 üstteydi, üstte kalmalı.','Evet: ikisini de 4’e böldün.'),
 [a('12 dilimlik pastanın 8’ini almak ile 6 dilimliğin 4’ünü almak aynıdır. Dilimler büyüdü, sayıları azaldı, aldığın pay değişmedi.')],
 Q('10, 4’ün kaç katıdır?','2,5','6','Çıkarma yapılmış. Kat için 10’u 4’e böl.','0,4','Ters bölünmüş: 4 ÷ 10. 10’u 4’e böl.','Evet: 10 ÷ 4 = 2,5.')),
P(E2,'Benzer mi, değil mi?',[
 a('Elinde iki üçgenin kenarları var. Benzer olup olmadıklarını üç adımda anlarsın: **sırala, eşle, böl**.'),
 b('Kenarlar 10, 6, 8 ve 9, 15, 12.','sırala: 6, 8, 10 ve 9, 12, 15','eşle: 6 ile 9, 8 ile 12, 10 ile 15'),
 b('Şimdi böl.','9 ÷ 6 = 1,5','12 ÷ 8 = 1,5','15 ÷ 10 = 1,5','üçü de aynı: **benzer**'),
 b('Bir de şu: 4, 5, 6 ve 8, 10, 13','8 ÷ 4 = 2','10 ÷ 5 = 2','13 ÷ 6 = 2,16…','biri farklı: benzer değil'),
 a('Sıralamadan eşleme. Kısa kenar kısayla, ortanca ortancayla, uzun uzunla eşleşir.',tablo([['en kısa','6','9'],['ortanca','8','12'],['en uzun','10','15']],['','1. üçgen','2. üçgen'],w=(90,90,90)))],
 Q('Hangisi kenarları 3, 5, 6 olan üçgene benzer bir üçgenin kenarlarıdır?','12, 6, 10','5, 7, 8','Her kenara 2 eklenmiş. Aynı sayıyla çarpılmış olanı ara.','6, 10, 18','6 ÷ 3 = 2, 10 ÷ 5 = 2 ama 18 ÷ 6 = 3. Biri farklı.','Evet: sıralayınca 6, 10, 12; hepsi 2 katı.'),
 [a('Bir aileyi boy sırasına diz: çocuk, anne, baba. Öteki aileyi de diz. Sonra çocukla çocuğu, babayla babayı karşılaştır.')],
 Q('8, 12, 16 ile 2, 3, 4 kenarlı üçgenler için hangisi doğrudur?','Benzerdir, büyük olan küçüğün 4 katı','Benzer değildir, farklar eşit değil','Farka değil kata bakılır. 8 ÷ 2, 12 ÷ 3, 16 ÷ 4 kaç?','Benzerdir, büyük olan küçüğün 6 katı','8 − 2 = 6 fark. Kat için böl: 8 ÷ 2.','Evet: üç bölme de 4 verdi.')),
P(E2,'Benzerlikte harf sırası',[
 a('ABC ~ KLM, “ABC üçgeni KLM üçgenine benzerdir” diye okunur. Harf sırası burada da eşleri söyler.'),
 a('Yan yana diz: A ile K, B ile L, C ile M.',ikili((6,5,4),1.5,ad='KLM',H=160)),
 a('Kenarları da sıradan yaz. Hepsinin oranı aynıdır: {{AB|KL}} = {{BC|LM}} = {{AC|KM}}'),
 b('ABC ~ KLM. A = 30°, B = 80°. M açısı kaç?','M üçüncü harf, C ile eşleşir','C = 180 − 30 − 80 = 70','M = 70°'),
 b('ABC ~ KLM. [AC]’nin karşılığı?','A birinci, C üçüncü','birinci K, üçüncü M','[KM]'),
 a('Kenarın hangisinin hangisine bölüneceğini buradan bilirsin. Yanlış eşlersen hesap doğru olsa da sonuç yanlış çıkar.')],
 Q('ABC ~ PRS ise {{AB|PR}} oranı hangisine eşittir?','{{BC|RS}}','{{BC|PS}}','[PS] birinci ve üçüncü harf. [BC] ikinci ve üçüncü.','{{AC|RS}}','[RS] ikinci ve üçüncü harf. [AC] birinci ve üçüncü.','Evet: ikinci ve üçüncü harfler eşleşti.'),
 [a('Harfleri alt alta yaz, parmağınla sütunları izle. Aynı sütunlardakiler eştir.',tablo([['A','B','C'],['P','R','S']],w=(60,60,60)))],
 Q('DEF ~ XYZ, D = 50°, E = 60° ise Z açısı kaç derecedir?','70°','60°','60°, E’nin açısı ve Y ile eşleşir. Z, F ile eşleşir.','50°','50°, D’nin açısı ve X ile eşleşir. Z, F ile eşleşir.','Evet: F = 180 − 110 = 70, Z = F.')),
P(E2,'Benzerlik oranı',[
 a('Karşılıklı iki kenarın bölümüne **benzerlik oranı** denir. Bütün kenar çiftlerinde aynı çıkar.'),
 a('Küçük üçgenin kenarı 4, büyüğünki 10. Oran hangisi? {{4|10}} mu, {{10|4}} mü? İkisi de olabilir. **Söyleniş sırasına** bak.'),
 a('Önce söylenen **üste** yazılır.',tablo([['küçüğün büyüğe','4 / 10 = 2 / 5'],['büyüğün küçüğe','10 / 4 = 5 / 2']],['istenen','oran'],w=(140,140))),
 b('Kenarlar 9, 6, 12 ve 8, 16, 12. Küçüğün büyüğe oranı?','sırala: 6, 9, 12 ve 8, 12, 16','en kısalar: {{6|8}} = {{3|4}}','kontrol: {{12|16}} = {{3|4}}'),
 a('Kolay kontrol: küçüğün büyüğe oranı 1’den **küçük**, büyüğün küçüğe oranı 1’den **büyük** çıkar.')],
 Q('Karşılıklı kenarlar 6 ve 15. Büyük üçgenin küçüğe benzerlik oranı kaçtır?','{{5|2}}','{{2|5}}','Küçük üste yazılmış. Önce “büyük” dendi, o üste gelir.','9','Fark alınmış. Oran bölmedir: 15 ÷ 6.','Evet: {{15|6}} = {{5|2}}.'),
 [a('“Ali’nin parasının Can’ın parasına oranı” dersek Ali üstte olur. İlk duyduğun ad üste, ikinci ad alta.')],
 Q('Kenarları 5, 7, 9 ve 27, 15, 21 olan üçgenler benzerdir. Küçüğün büyüğe oranı kaçtır?','{{1|3}}','{{5|27}}','En kısa ile en uzun eşlenmiş. Önce sırala: 15, 21, 27.','3','Büyük üste yazılmış. Küçük önce söylendi, o üste gelir.','Evet: {{5|15}} = {{1|3}}.')),
P(E3,'Bilinmeyen kenar: kaç katı?',[
 a('ABC ~ DEF. |AB| = 4, |BC| = 6, |DE| = 12. |EF| kaç? Önce şekle yazalım.',ikili((6,5,4),1.9,{'AB':'4','BC':'6'},{'de':'12','ef':'?'},H=170)),
 a('İki ucu da belli olan çifti bul: |AB| = 4 ve |DE| = 12. **Anahtar çift** budur.'),
 b('Katı bul, ötekine uygula.','12 ÷ 4 = 3 katı','|EF| = 6 × 3','|EF| = 18'),
 b('Kat virgüllü çıkabilir: 4’ün karşılığı 10, 6’nın karşılığı?','10 ÷ 4 = 2,5 katı','6 × 2,5 = 15'),
 b('Büyükten küçüğe gidiyorsan **bölersin**. Kat 3, büyükteki kenar 21 ise küçükteki?','büyükten küçüğe: böl','21 ÷ 3 = 7'),
 a('Sonuca bak: büyük üçgende aradıysan sayı büyümüş, küçükte aradıysan küçülmüş olmalı.')],
 Q('ABC ~ DEF, |AB| = 5, |DE| = 20, |AC| = 7. |DF| kaçtır?','28','22','Fark eklenmiş: 15. Kat bul: 20 ÷ 5.','11','7’ye 4 eklenmiş. 4 katı demek, 4 ile çarpmak demek.','Evet: 4 katı, 7 × 4 = 28.'),
 [a('Tarif 2 kişilik, sen 6 kişiye yapıyorsun: 3 katı. Un 5 bardaksa 15 bardak olur. Kişi sayısı anahtar çift, un aradığın kenardır.')],
 Q('Benzer iki üçgende 6’nın karşılığı 9, 8’in karşılığı kaçtır?','12','11','3 eklenmiş. Kat bul: 9 ÷ 6 = 1,5.','16','2 katı alınmış. 9, 6’nın 1,5 katıdır.','Evet: 8 × 1,5 = 12.')),
P(E3,'Çapraz çarpma',[
 a('Kat her zaman güzel çıkmaz. 6’nın karşılığı 8 ise 8 ÷ 6 = 1,33… Yorucu. Bunun için başka bir yol var.'),
 a('İki oranı eşit yazarız: {{6|8}} = {{9|x}}. Buna **orantı** denir. x, bilmediğimiz kenar.'),
 a('Eşit iki kesirde **çapraz** çarpımlar eşittir. Bildiğin kesirle dene: {{1|2}} = {{3|6}}. 1 × 6 = 6 ve 2 × 3 = 6.',tablo([['1 × 6','6'],['2 × 3','6']],['çapraz','sonuç'],w=(100,80))),
 b('Şimdi {{6|8}} = {{9|x}} için:','6 × x = 8 × 9','6x = 72','72 ÷ 6 = 12','x = 12'),
 a('6x, “6 tane x” demektir. Bir tanesini bulmak için 6’ya böldük.'),
 a('Yazarken düzen önemli: iki kesirde de **üstte aynı üçgen**, altta öteki üçgen olsun. Karışırsa sonuç bozulur.'),
 b('Kontrol et.','{{6|8}} = {{3|4}}','{{9|12}} = {{3|4}}','eşit, doğru')],
 Q('{{4|6}} = {{10|x}} ise x kaçtır?','15','12','4’ten 10’a 6 arttı diye 6 eklenmiş. Farka değil orana bak, çapraz çarp.','60','Çapraz çarpım bulunmuş. Bir de 4’e böl.','Evet: 4x = 60, x = 15.'),
 [a('Üç simit 24 lira ise beş simit kaç lira? {{3|24}} = {{5|x}}. Üstte simitler, altta liralar.'),
  b('Çapraz çarp.','3x = 24 × 5 = 120','x = 40 lira')],
 Q('{{x|12}} = {{5|15}} ise x kaçtır?','4','60','Yalnız çarpım bulunmuş. 15x = 60, 15’e de böl.','36','Yanlış çift çarpılmış: 12 × 15. Çaprazdakiler x ile 15 ve 12 ile 5.','Evet: 15x = 60, x = 4.')),
P(E3,'Çevre de aynı katla büyür',[
 a('Kenarları 3, 4, 5 olan üçgenin çevresi 12. Her kenarı 2 katına çıkaralım: 6, 8, 10. Çevre 24.'),
 a('Her kenar 2 katı olunca toplamları da **2 katı** oldu. Çevre, kenarlarla aynı oranda büyür.',tablo([['3, 4, 5','12'],['6, 8, 10','24'],['9, 12, 15','36']],['kenarlar','çevre'],w=(130,90))),
 b('Kenarları 4, 6, 9 olan üçgene benzer üçgenin en kısa kenarı 20. Çevresi?','20 ÷ 4 = 5 katı','küçük çevre: 4 + 6 + 9 = 19','19 × 5 = 95'),
 b('Dörtgende de böyle: ABCD ~ KLMN, |AB| = 9, |KL| = 6, ABCD’nin çevresi 60.','oran {{6|9}} = {{2|3}}','60’ın üçte biri 20','üçte ikisi 40: çevre 40'),
 a('Bütün kenarları tek tek bulmana gerek kalmadı. Çevreyi doğrudan katla çarptın.')],
 Q('Kenarları 2, 5, 6 olan üçgene benzer üçgenin en kısa kenarı 8. Çevresi kaçtır?','52','13','Bu küçük üçgenin çevresi. 8 ÷ 2 = 4 katını al.','31','Her kenara 6 eklenmiş. Kat bul ve çarp.','Evet: 4 katı, 13 × 4 = 52.'),
 [a('Bir oda küçük, bir oda aynı biçimde 3 kat büyük. Duvar dibinden yürüyüşün de 3 kat uzun sürer.')],
 Q('Benzer iki dörtgende karşılıklı kenarlar 4 ve 12. Büyüğün çevresi 90 ise küçüğün çevresi kaçtır?','30','82','Fark çıkarılmış: 90 − 8. Çevre 3’e bölünür.','270','3 ile çarpılmış. Küçüğe gidiyorsun, böl.','Evet: 90 ÷ 3 = 30.')),
P(E3,'Alan aynı katla büyümez',[
 a('Bir tuzak: kenarlar 2 katı olunca **alan** da 2 katı olur mu? Sayalım.'),
 a('3’e 2’lik dikdörtgende 6 kare var. Kenarları 2 katı: 6’ya 4. İçinde 24 kare var.',S(120,*[R(24+i*20,48+j*20,20,20,B1,0) for i in range(3) for j in range(2)],*[R(130+i*20,8+j*20,20,20,B2,0) for i in range(6) for j in range(4)],T(54,110,'6 kare',14),T(190,110,'24 kare',14))),
 a('24, 6’nın **4 katı**. Çünkü hem en 2 katına, hem boy 2 katına çıktı: 2 × 2 = 4.'),
 a('Demek ki kenar oranı alana doğrudan uygulanmaz.'),
 a('Şaşırmamanın yolu: önce **yeni kenarları bul**, sonra alanı baştan hesapla.'),
 b('Dik kenarları 3 ve 4 olan dik üçgen 3 katına büyüdü. Yeni alan?','yeni kenarlar: 9 ve 12','üçgenin alanı: taban × yükseklik ÷ 2','9 × 12 ÷ 2 = 54')],
 Q('Kenarı 5 cm olan kare 2 katına büyütülüyor. Yeni alanı kaç santimetrekaredir?','100','50','Eski alan 25, 2 ile çarpılmış. Önce yeni kenarı bul: 10.','40','Bu yeni karenin çevresi. Alan için kenarı kendisiyle çarp.','Evet: yeni kenar 10, 10 × 10 = 100.'),
 [a('Bir karonun yanına bir karo koyunca eni 2 katı olur. Boyu da 2 katı olsun diye üstüne bir sıra daha koyarsın. Toplam 4 karo.',S(76,R(60,34,34,34,B1,0),*[R(180+i*34,0+j*34,34,34,B2,0) for i in range(2) for j in range(2)]))],
 Q('2’ye 3’lük dikdörtgenin kenarları 3 katına çıkıyor. Yeni alan kaçtır?','54','18','Eski alan 6, 3 ile çarpılmış. Yeni kenarlar 6 ve 9.','30','Bu yeni dikdörtgenin çevresi. Alan için 6 × 9 yap.','Evet: 6 × 9 = 54.')),
P(E3,'Art arda büyütme ve küçültme',[
 a('Fotokopi makinesinde yüzde seçilir. **Yüzde**, 100 parçadan kaçı demektir. %100 aynı boy, %200 iki katı, %50 yarısı.'),
 a('Yüzdeyi 100’e bölersen katı bulursun.',tablo([['%150','1,5'],['%120','1,2'],['%80','0,8'],['%50','0,5']],['ayar','kat'],w=(90,90))),
 b('10 cm’lik kenar önce %150, sonra %80 basılıyor.','10 × 1,5 = 15','ikinci baskı 15’ten başlar','15 × 0,8 = 12 cm'),
 a('%50 büyüttüm, %20 küçülttüm, demek ki %30 büyüdü deme. İkinci iş, **yeni boya** uygulanır. 10, 13 değil 12 oldu.'),
 b('Katları tek seferde birleştirebilirsin.','1,5 × 0,8 = 1,2','10 × 1,2 = 12','çevre de 1,2 katı olur'),
 b('Aynı oran tekrarlanabilir: 27 → 18 → ?','18 ÷ 27 = {{2|3}}','18’in üçte ikisi: 12')],
 Q('20 cm’lik kenar önce %50, sonra %200 ayarıyla basılıyor. Son boyu kaç santimetredir?','20','50','Yüzdeler ayrı ayrı 20’ye uygulanıp toplanmış. İkinci iş yeni boydan başlar.','40','İlk baskı atlanmış. Önce 20 × 0,5 = 10.','Evet: 20, 10, 20.'),
 [a('100 liralık mont önce 150 lira oldu, sonra %20 indi. İndirim 150’den yapılır: 30 lira. Son fiyat 120, 130 değil.')],
 Q('40 cm’lik kenar %120, sonra yine %50 ile basılıyor. Son boyu kaç santimetredir?','24','28','%20 artıp %50 azaldı, %30 azaldı sanılmış. Sırayla çarp.','48','Yalnız ilk baskı yapılmış. 48’in yarısını al.','Evet: 48, sonra 24.')),
P(E4,'Eşit açıları tanımak',[
 a('Soruda “benzerdir” denmeyebilir. Benzerliği **açılardan** sen görürsün. Hangi açılar eşit olur, bakalım.'),
 a('**Paralel** çizgiler tren rayı gibidir, uzasalar da kesişmezler. İşareti //. Üçüncü bir çizgi ikisini de aynı eğimle keser.',yonde()),
 a('Aynı yöne bakan bu iki açı eşittir. Adları **yöndeş açılar**.'),
 a('İki çizgi çarpı gibi kesişirse **karşı karşıya** duran açılar eşittir. Adları **ters açılar**.',ters_()),
 b('Birlikte: iki doğru kesişiyor, açılardan biri 65°. Karşısındaki kaç?','karşı karşıya: ters açılar','ters açılar eşit','65°'),
 a('Bir de **ortak açı** var. İki üçgen aynı köşeyi paylaşıyorsa o açı ikisinde de aynıdır.')],
 Q('Kesişen iki doğruda bir açı 35°. Tam karşısındaki açı kaç derecedir?','35°','145°','145° yanındaki açıdır. Tam karşıdaki, ters açıdır.','55°','90’a tamamlanmış. Ters açılar birbirine eşittir.','Evet: ters açılar eşittir.'),
 [a('Makası aç. Kolların arasındaki açı ile uçların arasındaki açı aynı anda açılır, aynı anda kapanır. Bunlar ters açılardır.')],
 Q('Paralel iki doğruyu bir doğru kesiyor. Üsttekinde sağ üst açı 70° ise alttakinde sağ üst açı kaçtır?','70°','110°','Bu yandaki açıdır. Aynı yöne bakanlar yöndeştir.','20°','90’a tamamlanmış. Yöndeş açılar eşittir.','Evet: yöndeş açılar eşit.')),
P(E4,'İki açı yeter',[
 a('Bir üçgende 50° ve 60° var. Başka bir üçgende de 50° ve 60° var. Üçüncü açılar?'),
 b('Hesaplayalım.','180 − 50 − 60 = 70','ikisinde de 70°','üç açı da aynı'),
 a('Üç açısı aynı olan üçgenlerin **biçimi aynıdır**. Yani benzerdirler.',ikili((5,4.4,4),1.7,H=160,harf=0,ek=lambda D:yay(D,'ABC',12)+yay(D,'def',12)+yay(D,'ACB',14)+yay(D,'dfe',14))),
 a('Kural: iki üçgenin **ikişer açısı** eşitse üçgenler benzerdir. Kenarlara bakmadan söyleyebilirsin.'),
 a('Dik üçgenlerde daha rahat: 90° zaten ortak bilgi. **Bir açı daha** eşitse yeter.'),
 b('Birlikte: biri 90° ve 35°, öteki 90° ve 55°. Benzer mi?','ilkinin üçüncüsü: 180 − 90 − 35 = 55','ikisi de 90, 55, 35','benzer')],
 Q('Açıları 40° ve 80° olan üçgen hangisine benzerdir?','Açıları 60° ve 80° olan','Açıları 40° ve 70° olan','Bunun üçüncüsü 70°. İlkinin açıları 40, 80, 60.','Açıları 80° ve 50° olan','Bunun üçüncüsü 50°. İlkinin açıları 40, 80, 60.','Evet: ikisinde de 40, 60, 80 var.'),
 [a('Parmak izi gibi düşün. Üç açı, üçgenin biçiminin izidir. İki açı eşleşirse üçüncüsü kendiliğinden eşleşir, çünkü toplam hep 180.')],
 Q('İki dik üçgenin birer açısı da 25°. Bu üçgenler için hangisi doğrudur?','Benzerdir','Kesinlikle eştir','Açılar biçimi söyler, boyu söylemez. Biri büyük olabilir.','Benzer değildir','90 ve 25 ikisinde de var. İki açı eşit.','Evet: 90° ve 25° ortak, iki açı yeter.')),
P(E4,'Üçgenin içinde paralel çizgi',[
 a('ABC üçgeninde [BC]’ye paralel [DE] çizgisi var. Tepede küçük bir üçgen ayrıldı: ADE.',ic(.5,{'AD':'3','DB':'3','DE':'4','BC':'?'})),
 a('A açısı iki üçgende de **ortak**. D açısı ile B açısı **yöndeş**, eşit. İki açı yetti: ADE ~ ABC.'),
 a('Şimdi iki üçgeni ayır, yan yana düşün. Küçüğün sol kenarı |AD| = 3. Büyüğün sol kenarı **tamamı**: 3 + 3 = 6.'),
 b('Kat bul, uygula.','|AB| ÷ |AD| = 6 ÷ 3 = 2 katı','|BC| = 4 × 2','|BC| = 8'),
 a('Eşleşmeler hep aynı.',tablo([['AD','AB'],['AE','AC'],['DE','BC']],['küçük','büyük'],w=(90,90))),
 a('Paralellik yoksa bu yol çalışmaz. Soruda // işaretini ya da “paralel” sözünü ara.')],
 Q('[DE] // [BC], |AD| = 5, |AB| = 15, |DE| = 6. |BC| kaçtır?','18','16','Fark eklenmiş: 10. Kat bul: 15 ÷ 5.','12','2 katı alınmış. |AB| zaten bütün: 15 ÷ 5 = 3 katı.','Evet: 3 katı, 6 × 3 = 18.'),
 [a('Açık bir merdiveni yandan düşün. Ayakların arasındaki kısa çıta tepeye yakın, uzun çıta aşağıda. Tepeden 2 kat uzaktaki çıta 2 kat uzundur.')],
 Q('[DE] // [BC], |AE| = 4, |AC| = 16, |AD| = 3. |AB| kaçtır?','12','15','12 eklenmiş. Kat bul: 16 ÷ 4 = 4.','7','4 eklenmiş. 4 katı, 4 ile çarpmaktır.','Evet: 4 katı, 3 × 4 = 12.')),
P(E4,'Tuzak: alttaki parça, kenarın tamamı değil',[
 a('En çok yanlış burada yapılır. |AD| = 4, |DB| = 6, |DE| = 6 verilmiş.',ic(.4,{'AD':'4','DB':'6','DE':'6','BC':'?'})),
 a('6, büyük üçgenin kenarı **değildir**. Yalnız alttaki parçadır. Büyük üçgenin kenarı tepeden tabana kadar gider.'),
 b('Önce **bütünü** bul.','|AB| = 4 + 6 = 10','{{4|10}} = {{6|x}}','4x = 60','x = 15'),
 b('Tersi de sorulur: |AD| = 9, |AB| = 12, |AC| = 20. |EC| kaç?','{{9|12}} = {{3|4}}','|AE| = 20’nin dörtte üçü = 15','|EC| = 20 − 15 = 5'),
 a('Rampada da öyle: yüksekliği, rampanın **yere değen ucundan** ölçülen uzunlukla karşılaştır.'),
 a('Kendine sor: “Ölçtüğüm iki uzunluk da **aynı köşeden** mi başlıyor?”')],
 Q('[DE] // [BC], |AD| = 2, |DB| = 6, |DE| = 3. |BC| kaçtır?','12','9','{{2|6}} kullanılmış. 6 alt parça; bütün 2 + 6 = 8.','7','4 eklenmiş gibi. Bütün 8, 8 ÷ 2 = 4 **katı**.','Evet: 4 katı, 3 × 4 = 12.'),
 [a('Küçük üçgeni ve büyük üçgeni ayrı ayrı çiz. Büyüğün üstüne kendi kenarını yaz: 4 + 6 = 10. Alt parça diye bir kenar artık yok.',ikili((6,6,4),1.9,{'AB':'4','BC':'6'},{'de':'10','ef':'x'},ad='ABC',H=170,harf=0))],
 Q('Yere değen ucundan 2 m ileride rampanın yüksekliği 40 cm. Rampa 10 m uzunlukta. En yüksek yeri kaç santimetredir?','200','160','Kalan 8 metre kullanılmış. Uçtan ölçülen bütün uzunluk 10.','400','10 ile çarpılmış. 40 cm, 1 metrede değil 2 metrede oluştu.','Evet: 10 ÷ 2 = 5 katı, 40 × 5 = 200.')),
P(E4,'Bütün de bilinmiyorsa',[
 a('Lamba 6 m, çocuk 1,5 m, aralarında 9 m var. Çocuğun gölgesi g metre. g kaç?',lamba()),
 a('Lamba ve çocuk yere dik, yani paralel. Gölgenin ucundaki açı ortak. Küçük üçgen: çocuk ve gölgesi. Büyük üçgen: lamba ve yerin **tamamı**.'),
 a('Büyüğün yerdeki kenarı, uçtan lambaya kadardır: **g + 9**. 9 değil.'),
 b('Oranı boylardan bul.','6 ÷ 1,5 = 4 katı','yani g + 9, g’nin 4 katı','g + 9 = 4g'),
 b('Çöz. 4g’nin içinde bir g zaten var.','9 = 4g − g','9 = 3g','g = 3 metre'),
 a('Kontrol: gölge 3, bütün 3 + 9 = 12. 12 ÷ 3 = 4 katı. Tuttu.')],
 Q('Lamba 6 m, çocuk 2 m, aralarında 8 m var. Gölge g ise hangi eşitlik doğrudur?','g + 8 = 3g','8 = 3g','Büyük üçgenin kenarı 8 değil, gölgeyle birlikte g + 8.','g + 8 = 4g','4 fark: 6 − 2. Kat bul: 6 ÷ 2.','Evet: 3 katı ve bütün g + 8.'),
 [a('Şerit çiz. Büyük kenar 4 eş parça, küçüğü bunun 1 parçası. Kalan 3 parça 9 metre. Bir parça 3 metre.',S(76,R(40,8,60,30,B2,0),*[R(100+i*60,8,60,30,B1,0) for i in range(3)],T(70,28,'g',15),T(190,60,'3 parça = 9 m',14)))],
 Q('g + 10 = 6g ise g kaçtır?','2','10','g’ler toplanmamış. 6g’den bir g çıkar: 5g = 10.','5','5, kalan g sayısıdır. 10’u ona böl.','Evet: 5g = 10, g = 2.')),
P(E4,'Çarpı biçimi',[
 a('[AB] // [CD] ve uçlar çaprazlama bağlanmış. Ortada O noktasında kesişiyorlar. Kelebeğe benziyor.',kelebek(6,4,5,{'AB':'6','CD':'4'})),
 a('O’daki açılar **ters açı**, eşit. Paralellik yüzünden A açısı ile D açısı da eşittir. Üstteki ve alttaki üçgen benzerdir.'),
 a('Eşler **çaprazdır**. A’nın eşi, [AD] çizgisinin öbür ucundaki D’dir. B’nin eşi de C. Yani OAB ~ ODC.'),
 a('Kenarlar: [AB] ile [DC], [OA] ile [OD], [OB] ile [OC] eşleşir.',tablo([['[AB]','[DC]'],['[OA]','[OD]'],['[OB]','[OC]']],['üst','alt'],w=(90,90))),
 b('|AB| = 6, |CD| = 4, |OD| = 8. |OA| kaç?','6 ÷ 4 = 1,5 katı','|OA| = 8 × 1,5','|OA| = 12'),
 a('Dere genişliği sorusunda da bu biçim çıkar. B ve D dik köşeler. C’deki açılar ters açı. İki üçgen benzer.',dere()),
 b('|BC| = 20, |CD| = 5, |DE| = 7. |AB| kaç?','[BC] ile [CD] eşleşir: 20 ÷ 5 = 4 katı','[AB] ile [DE] eşleşir','|AB| = 7 × 4 = 28')],
 Q('[AB] // [CD], çizgiler O’da kesişiyor. |AB| = 10, |CD| = 5, |OC| = 4. |OB| kaçtır?','8','9','5 eklenmiş. Kat bul: 10 ÷ 5 = 2.','2','Bölünmüş. [OB] büyük üçgende, 2 ile çarp.','Evet: 2 katı, 4 × 2 = 8.'),
 [a('Kâğıdı O noktasından yarım tur döndür. Küçük üçgen, büyüğün içine oturur ve bildiğin “içte paralel” şekline döner. O tepe olur.')],
 Q('Bu şekilde [OA] kenarının karşılığı hangisidir?','[OD]','[OC]','[OC], B’den gelen çizginin devamıdır ve [OB] ile eşleşir.','[OB]','[OB] aynı üçgenin kenarı. Eş, öteki üçgende olur.','Evet: aynı çizginin iki yanı.')),
P(E4,'Toplamı paylara bölmek',[
 a('Bazen yalnız **toplam** verilir. 100 cm’lik ayak, vidada iki parçaya ayrılıyor. Parçaların oranı {{3|2}}. Büyük parça kaç?'),
 a('Oranı eş **paylar** gibi düşün: biri 3 pay, öteki 2 pay. Toplam 5 pay.',S(78,*[R(40+i*48,8,48,34,B1 if i<3 else B2,0) for i in range(5)],T(112,64,'3 pay',14),T(232,64,'2 pay',14))),
 b('Bir payı bul.','3 + 2 = 5 pay','100 ÷ 5 = 20: bir pay','büyük: 3 × 20 = 60','küçük: 2 × 20 = 40'),
 a('Kontrol: 60 + 40 = 100. Toplam tuttu.'),
 a('**Ayna** sorusunda da böyledir. Işığın gelişi ve gidişi yerle eşit açı yapar. İki dik üçgen benzerdir.'),
 b('Göz 1,5 m, direk 6 m, aralarında 10 m. Ayna direkten ne kadar uzakta?','6 ÷ 1,5 = 4 katı','bir yanda 1 pay, öbür yanda 4 pay','10 ÷ 5 = 2 metre bir pay','direğe: 4 × 2 = 8 metre')],
 Q('84 cm’lik çubuk, oranı {{4|3}} olan iki parçaya ayrılıyor. Büyük parça kaç santimetredir?','48','36','Bu küçük parça. Büyük olan 4 pay.','42','İkiye bölünmüş. Paylar eşit değil: 4 ve 3.','Evet: 84 ÷ 7 = 12, 4 × 12 = 48.'),
 [a('5 kişilik masaya 100 lira hesap geldi. Bir aile 3 kişi, öteki 2 kişi. Kişi başı 20 lira. Aileler 60 ve 40 lira öder.')],
 Q('İki parçadan biri ötekinin 3 katı, toplamları 24. Büyük parça kaçtır?','18','8','24, 3’e bölünmüş. Toplam pay 3 + 1 = 4.','6','Bu küçük parça, yani 1 pay. Büyük olan 3 pay.','Evet: 24 ÷ 4 = 6, 3 × 6 = 18.')),
P(E4,'Gölgeyle boy ölçmek',[
 a('Ağacın tepesine çıkmadan boyunu bulabilirsin. Güneş ışınları birbirine **paralel** gelir. Aynı anda herkesin gölgesi aynı eğimle düşer.'),
 a('Boy, gölge ve ışın bir dik üçgen yapar. İki üçgende 90° var, ışının yerle açısı da aynı. Benzerler.',(lambda D:S(160,cok(D,'ABC'),cok(D,'def',B2),dk(D,'ABC',7),dk(D,'def'),kn(D,'AB','1 m',D['C']),kn(D,'BC','2 m',D['A']),kn(D,'de','?',D['f']),kn(D,'ef','10 m',D['d']),T(D['d'][0]+30,D['d'][1]+2,'ağaç',13),T(D['A'][0]+18,D['A'][1]-10,'çubuk',13)))(yer({'A':(0,1),'B':(0,0),'C':(2,0),'d':(4.4,5),'e':(4.4,0),'f':(14.4,0)},160,36,24))),
 b('Gölgeyi gölgeyle, boyu boyla eşle.','gölgeler: 10 ÷ 2 = 5 katı','boy da 5 katı','1 × 5 = 5 metre'),
 b('Virgüllü örnek: 1,2 m çocuk, gölgesi 1,5 m. Binanın gölgesi 30 m.','30 ÷ 1,5 = 20 katı','1,2 × 20 = 24 metre'),
 a('Bölerken **aynı tür** iki şeyi böl. Ölçüler farklı birimdeyse önce aynı yap: 1 metre = 100 santimetre.'),
 a('Kontrol: çubuğun boyu gölgesinden kısaysa ağacın boyu da gölgesinden kısa çıkmalı.')],
 Q('2 m’lik direğin gölgesi 3 m iken kulenin gölgesi 21 m. Kule kaç metredir?','14','20','1 eksiltilmiş: 3 − 2 = 1. Farka değil kata bak: 21 ÷ 3.','31,5','Ters eşlenmiş. Direğin boyu gölgesinden kısa, kuleninki de öyle olmalı.','Evet: 7 katı, 2 × 7 = 14.'),
 [a('Tablo yap, eksik kutuyu doldur. Sütundan sütuna aynı kat uygulanır.',tablo([['boy','1','?'],['gölge','2','10']],['','çubuk','ağaç'],w=(80,80,80)))],
 Q('1,5 m’lik çocuğun gölgesi 1 m iken ağacın gölgesi 6 m. Ağaç kaç metredir?','9','6,5','0,5 eklenmiş. Gölge 6 katı, boy da 6 katı olur.','4','Bölünmüş. 6 ÷ 1 = 6 katı, 1,5 ile çarp.','Evet: 1,5 × 6 = 9.')),
P(E4,'Üçgen yerden başlamıyorsa',[
 a('Bir izci ağaca bakıyor. Gözü yerden 1,5 m yukarıda. 2 m önünde 2,5 m’lik bir sırık, 10 m daha ileride ağaç var.',goz()),
 a('Bakış çizgisi **gözden** başlıyor. Üçgenler de oradan başlar. Göz hizasından yere paralel bir çizgi çek.'),
 a('Çizginin **altındaki** 1,5 m’yi şimdilik kenara koy. Üstünde iki benzer dik üçgen kaldı.'),
 b('Üst parçalarla hesapla.','sırığın üstte kalanı: 2,5 − 1,5 = 1','yataylar: 2 ve 2 + 10 = 12','12 ÷ 2 = 6 katı','ağacın üst parçası: 1 × 6 = 6'),
 b('Kenara koyduğunu geri ekle.','üst parça 6, alt parça 1,5','6 + 1,5 = 7,5 metre'),
 a('İki sık unutma: yatayı 10 almak (gözden ağaca 12) ve sonda 1,5’i eklememek.'),
 a('Gölgenin bir kısmı duvara düşerse de böyle yap. Duvardaki parçayı ayır, kalanı yerdeki gölgeyle bul, sonra ekle.')],
 Q('Göz 1,6 m yüksekte. Göz hizasının üstünde ağacın 7 m’si kalıyor. Ağaç kaç metredir?','8,6','5,4','Çıkarılmış. Göz hizasının altındaki parça da ağacın, eklenir.','7','Alttaki 1,6 m unutulmuş. Ağaç yerden başlar.','Evet: 7 + 1,6 = 8,6.'),
 [a('Masanın üstünde duran bir kutunun yerden yüksekliğini düşün. Önce kutuyu ölçersin, sonra masanın boyunu eklersin. Göz hizası bizim masamızdır.')],
 Q('Gözü 1,5 m’de olan kişi, 3 m öndeki 2 m’lik sırığa bakıyor. Ağaç gözden 30 m uzakta. Boyu kaç metredir?','6,5','5','Üst parça bulunmuş. Göz yüksekliğini de ekle.','20','Sırığın tamamı 10 ile çarpılmış. Üst parçası 0,5 m.','Evet: 0,5 × 10 = 5, 5 + 1,5 = 6,5.')),
P(E4,'Dönmüş üçgen: açıya göre eşle',[
 a('ABC’de B dik. [AC] üstündeki D’den, [AC]’ye dik bir çizgi çekilmiş. [AB]’yi E’de kesiyor. |AB| = 8, |BC| = 6, |AD| = 4.',donuk()),
 a('[DE], [BC]’ye paralel **değil**. Ama A açısı ortak. ADE’de D dik, ABC’de B dik. İki açı yetti, benzerler.'),
 a('Eşleme gözle değil **açıyla** yapılır: A ile A, dik D ile dik B, kalan E ile kalan C. Yani ADE ~ ABC.'),
 b('Önce |AC| gerek. **Pisagor**: iki dik kenarı kendileriyle çarp, topla. Sonra “hangi sayının kendisiyle çarpımı bu?” diye sor.','8 × 8 = 64 ve 6 × 6 = 36','64 + 36 = 100','10 × 10 = 100: |AC| = 10'),
 b('Şimdi eşle.','[AD] ile [AB]: {{4|8}} = {{1|2}}','|DE| = 6’nın yarısı = 3','|AE| = 10’un yarısı = 5'),
 b('Kalan parçalar bütünden çıkarılır.','|EB| = 8 − 5 = 3','|DC| = 10 − 4 = 6'),
 b('Kareli kâğıtta eğik kenarları da Pisagor’la bul. Biri √{5}, öteki √{20} çıkarsa kaç kat?','√: “hangi sayının kendisiyle çarpımı?”','20 = 4 × 5, √{4} = 2 dışarı çıkar','√{20} = 2√{5}: 2 katı')],
 Q('ADE ve ABC’de A ortak, D ve B dik. [AD] hangi kenarla eşleşir?','[AB]','[AC]','[AC] dik köşe B’den geçmiyor. [AD], A ile dik köşe arasındadır.','[BC]','[BC]’de A yok. [AD], A’dan başlıyor.','Evet: ikisi de A’dan dik köşeye gider.'),
 [a('Küçük üçgeni kâğıttan kes, çevir, dik köşesini büyüğün dik köşesine oturt. O zaman kenarlar üst üste düzgün gelir.',ikili((3,5,4),2,{'BC':'3','AB':'4','AC':'5'},{'ef':'6','de':'8','df':'10'},H=180,harf=0))],
 Q('ADE ~ ABC, D ve B dik. |AD| = 6, |AB| = 18, |BC| = 24. |DE| kaçtır?','8','12','12 çıkarılmış. Kat bul: 18 ÷ 6 = 3, sonra böl.','72','3 ile çarpılmış. [DE] küçük üçgende, bölünür.','Evet: 24 ÷ 3 = 8.')),
P(E4,'Yükseklikler de aynı oranda',[
 a('Üçgen büyürse yüksekliği de aynı katla büyür. **Yükseklik**, tepeden tabana dik inen uzunluktur.'),
 a('Çatı üçgeninin içine 4 m genişliğinde pencere yapılıyor. Pencerenin üst kenarı tabana paralel.',cati_()),
 a('Üst kenarın üstünde küçük bir üçgen kaldı. Tabanı 4. Büyük üçgenin tabanı 12. İkisi benzer.'),
 b('Pencerenin boyu kaç?','oran {{4|12}} = {{1|3}}','küçük üçgenin yüksekliği: 6 ÷ 3 = 2','pencere: 6 − 2 = 4 metre'),
 a('İçteki şekil **kare** ise kenarına x de. Dik kenarlar 6 ve 12. Sarı üçgen, büyük üçgene benzer.',karek()),
 b('Sarı üçgenin dik kenarları 6 − x ve x.','{{6 − x|6}} = {{x|12}}','çapraz çarp: 12 × (6 − x) = 6 × x','72 − 12x = 6x','72 = 18x','x = 4')],
 Q('Tabanı 20, yüksekliği 10 olan üçgende, tabana paralel çizgi 4 uzunluğunda. Üstteki küçük üçgenin yüksekliği kaçtır?','2','4','Taban uzunluğu yazılmış. Oran {{4|20}}, yüksekliğe uygula.','8','Bu altta kalan parça: 10 − 2. Üstteki soruluyor.','Evet: 10 ÷ 5 = 2.'),
 [a('Külah biçimindeki kum yığınını tepeden kes. Kopan küçük külah, büyüğün biçimindedir. Eni üçte biriyse boyu da üçte biridir.')],
 Q('Tabanı 15, yüksekliği 9 olan üçgende, tabana paralel çizgi 5 uzunluğunda. Çizginin tabana uzaklığı kaçtır?','6','3','Bu üstteki üçgenin yüksekliği. Bütünden çıkar.','4','9’dan 5 çıkarılmış. Önce oranı bul: {{5|15}}.','Evet: 9 − 3 = 6.')),
P(E4,'Yere değen dik köşe',[
 a('Dik köşesi yere değen bir levha iki duvar arasında duruyor. İki yanda birer dik üçgen oluştu.',levha()),
 a('B’deki üç açı yan yana, düz bir çizgi yapar: toplam 180°. Ortadaki 90°. Demek ki yandaki ikisinin toplamı **90°**.'),
 a('Soldaki üçgende de P dik. Öteki iki açının toplamı yine 90°. Bu yüzden A’daki açı, B’nin **sağındaki** açıya eşittir.'),
 b('Sayıyla gör: B’nin solundaki açı 50° olsun.','B’nin sağındaki: 90 − 50 = 40','A’daki: 90 − 50 = 40','iki üçgen: 90, 50, 40, **benzer**'),
 a('Bir de |AB| = |BC| verilirse hipotenüsler aynı boyda olur. Kat 1’dir: üçgenler **eş**.'),
 b('Duvardaki yükseklikler 8 ve 6 ise?','eşlikten |PB| = |CR| = 6','|AB|: 64 + 36 = 100, |AB| = 10','levhanın alanı: 10 × 10 ÷ 2 = 50')],
 Q('B noktasında yan yana üç açı düz çizgi yapıyor. Ortadaki 90°, soldaki 35°. Sağdaki kaç derecedir?','55°','145°','90° hesaba katılmamış. Üçünün toplamı 180.','35°','Eşit sanılmış. 180 − 90 − 35 yap.','Evet: 180 − 125 = 55.'),
 [a('Kartvizitin köşesini masanın kenarına dik köşesiyle değdir. Bir yanı yatırdıkça öteki yan kalkar. İki açının toplamı hep 90 kalır.')],
 Q('Yukarıdaki gibi eş iki üçgende duvar yükseklikleri 12 ve 5. |AB| kaçtır?','13','17','Toplanmış. |PB| = 5; Pisagor’la bul: 144 + 25.','7','Çıkarılmış. |AB| hipotenüs, en uzun kenardır.','Evet: 144 + 25 = 169, 13 × 13.')),
P(E5,'İki benzerlik art arda',[
 a('12 m ve 4 m’lik iki direk arasında 8 m var. Her tepeden ötekinin dibine ip gerili. İpler K’de kesişiyor. K ne kadar yüksekte?',ipler()),
 a('Direkler paralel. **Çarpı biçimi** var: oran 12 ÷ 4 = 3. K, uzun direğe 3 pay, kısa direğe 1 pay uzaktadır.'),
 b('8 metreyi paylaştır.','3 + 1 = 4 pay','8 ÷ 4 = 2 metre bir pay','kısa direğe uzaklık: |HC| = 2'),
 a('Şimdi C köşesine bak. K’den inen dikme, uzun direğe paralel. **İçte paralel**: CHK ile CBA benzer.'),
 b('İkinci benzerlik.','yatay: {{2|8}} = {{1|4}}','yükseklik: 12’nin dörtte biri','K, 3 metre yüksekte'),
 a('Bir şekilde iki benzerlik olabilir. Birinden çıkan sayı, ötekine girer.')],
 Q('9 m ve 3 m’lik direklerin arası 12 m, ipler aynı biçimde gerili. K, kısa direğe yatayda kaç metre uzaktadır?','3','9','Bu uzun direğe olan uzaklık, 3 pay. Kısa olana 1 pay.','4','12, 3’e bölünmüş. Toplam pay 3 + 1 = 4.','Evet: 12 ÷ 4 = 3 metre.'),
 [a('İki aşamalı yolculuk gibi. Önce şehre varırsın (yatay yeri bulursun), sonra oradan köye geçersin (yüksekliği bulursun). Tek adımda bitirmeye çalışma.')],
 Q('Yatayda C’den 3 m ileride, 12 m’lik tabanın dörtte birindeyiz. Uzun direk 8 m. İpin oradaki yüksekliği kaçtır?','2','4','Yarısı alınmış. Oran {{3|12}} = {{1|4}}.','3','Yatay uzaklık yazılmış. 8’in dörtte birini al.','Evet: 8 ÷ 4 = 2.')),
P(E5,'Kâğıdı benzer parçalara ayırmak',[
 a('10’a 20’lik kartondan, **kendisine benzer** küçük kartlar kesilecek. Kartın uzun kenarı 10 olacak. Kısa kenarı kaç?'),
 b('Uzunu uzunla eşle.','20’den 10’a: yarısı','kısa kenar da yarısı: 10 ÷ 2 = 5','20 ÷ 5 = 4 kart çıkar'),
 a('Kartlar yan döndü. Kartonun kısa kenarı, kartın **uzun** kenarı oldu.',dortpar()),
 a('Daha zoru: kısa kenarı 10 olan kâğıdı ortadan ikiye bölüyoruz. Her yarı, bütün kâğıda benzer. Uzun kenar x kaç?',kagit2()),
 b('Bütünde uzun x, kısa 10. Yarıda uzun 10, kısa {{x|2}}.','{{x|10}} = 10 ÷ {{x|2}}','çapraz çarp: x × {{x|2}} = 100','iki tarafı 2 ile çarp: x × x = 200','x = √{200}'),
 a('x × x, kısaca x^{2} yazılır. **√** işareti “hangi sayının kendisiyle çarpımı bu?” diye sorar.'),
 b('√{200} sadeleşir.','200 = 100 × 2','100’ün karekökü 10 dışarı çıkar','x = 10√{2}')],
 Q('8’e 16’lık karton, uzun kenarı 8 olan benzer kartlara ayrılıyor. Kartın kısa kenarı kaçtır?','4','8','8 kartın uzun kenarı. Kısa kenar da yarıya iner.','2','Dörtte bir alınmış. 16’dan 8’e yarısı oldu.','Evet: 16’dan 8’e yarı, 8’den 4’e yarı.'),
 [a('Defterini ikiye katla. Yarısı dik durunca bütün deftere benziyor mu, bak. Benzesin diye uzun kenarın özel bir boyda olması gerekir. Biz o boyu bulduk.')],
 Q('x × x = 48 ise x hangisidir?','4√{3}','24','48 ikiye bölünmüş. Kendisiyle çarpılınca 48 eden sayı aranıyor.','16√{3}','48 = 16 × 3. Dışarı 16 değil, karekökü çıkar.','Evet: 16’nın karekökü 4, 4√{3}.')),
P(E5,'Soruya nereden başlarım?',[
 a('Benzerlik sorusunda hep aynı sırayı izle.',liste('Ne soruluyor? Altını çiz.','İki üçgeni bul, ayrı çiz.','Eşit açılarla köşeleri eşle.','Anahtar çiftten katı bul.','Katı uygula, soruya dön.')),
 a('Soru: “Planda kenarları 5, 12, 13 cm olan tarlanın en kısa kenarı gerçekte 40 m. Çevresine 3 sıra tel çekilecek. Kaç metre tel?”'),
 a('Plan ile tarla **benzerdir**. Plan, tarlanın küçültülmüş hâlidir.'),
 b('Anahtar çift: 5 cm ile 40 m.','40 ÷ 5 = 8','planda 1 cm, gerçekte 8 metre'),
 b('Çevre de aynı katla büyür.','planda: 5 + 12 + 13 = 30','gerçekte: 30 × 8 = 240 metre'),
 b('Soruya dön: 3 sıra.','bir sıra 240 metre','240 × 3 = 720 metre'),
 a('240 bulunca durmak kolay bir yanlıştır. Altını çizdiğin yere her seferinde geri bak.')],
 Q('Planda 3 cm olan kenar gerçekte 60 m. Planda 7 cm olan kenar gerçekte kaç metredir?','140','64','Fark eklenmiş. 1 cm kaç metre, onu bul: 60 ÷ 3.','420','60 ile 7 çarpılmış ama 3’e bölünmemiş.','Evet: 1 cm 20 metre, 7 × 20 = 140.'),
 [a('Şekle göre hangi yolu seçeceğini buradan bul.',tablo([['iç içe, paralel','kenarın tamamı'],['çarpı biçimi','çapraz eşle'],['gölge','boy boyla'],['göz, sırık','göz hizası çizgisi']],['ne görüyorsun?','ne yap?'],w=(140,140)))],
 Q('Tarlanın planda çevresi 20 cm. 1 cm gerçekte 5 m. Çevresine 2 sıra tel için kaç metre gerekir?','200','100','Bu bir sıra. Soru iki sıra istiyor.','40','Planın çevresi 2 ile çarpılmış. Önce gerçek uzunluğa çevir.','Evet: 100 metre, iki sıra 200.')),
P(E5,'Birlikte: ışık ve gölge',[
 a('Soru: “Lamba duvardan 90 cm uzakta. Kenarı 10 cm olan kare karton lambadan 30 cm uzakta. Karton 15 cm duvara yaklaşırsa gölgenin **alanı** kaç cm^{2} azalır?”'),
 a('Yandan bakalım. Işıklar lambadan çıkıyor. Karton ile gölge paralel: **içte paralel** biçimi, tepe lamba.',isik()),
 b('İlk durum. Uzaklıkları lambadan ölç.','duvar 90, karton 30: 3 katı','gölgenin kenarı: 10 × 3 = 30','alan: 30 × 30 = 900'),
 b('İkinci durum. Karton lambadan uzaklaştı.','30 + 15 = 45','90 ÷ 45 = 2 katı','kenar: 10 × 2 = 20','alan: 20 × 20 = 400'),
 b('Soruya dön: ne kadar azaldı?','önce 900, sonra 400','900 − 400 = 500 cm^{2}'),
 a('Üç bilgiyi birlikte kullandık: uzaklığı tepeden ölçtük, kenarı katla çarptık, alanı **yeni kenarla** baştan hesapladık.')],
 Q('Lamba perdeden 2 m uzaktayken görüntü 80 cm. Görüntünün 200 cm olması için lamba perdeden kaç metre uzakta olmalıdır?','5','2,5','Bu kat. 2 metreye uygula.','3','Bu geri çekilme miktarı. Perdeye olan uzaklık soruluyor.','Evet: 2,5 katı, 2 × 2,5 = 5.'),
 [a('El feneriyle dene. Elini fenere yaklaştırınca duvardaki gölge büyür, uzaklaştırınca küçülür. Çünkü duvarın uzaklığı, elinin uzaklığının kaç katı, o değişir.')],
 Q('Lamba duvardan 100 cm, kenarı 6 cm olan kare karton lambadan 20 cm uzakta. Gölgenin alanı kaç santimetrekaredir?','900','180','Eski alan 36, 5 ile çarpılmış. Önce yeni kenarı bul: 30.','30','Bu gölgenin kenarı. Alan için kendisiyle çarp.','Evet: 5 katı, kenar 30, alan 900.')),
]

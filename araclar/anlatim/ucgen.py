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
E1,E2,E3,E4,E5='Açılar ve kenarlar','Üçgenin özel çizgileri','Kenarlar ne kadar olabilir?','Pisagor bağıntısı','Sınavdaki gibi'
def uc(P,H=160,yan=None,ek=lambda D:'',px=40,py=24,ad='ABC',c='c-dolu'):
    D=yer(P,H,px,py);return S(H,cok(D,'ABC',c),*(kn(D,k,t,ort(D,'ABC')) for k,t in (yan or {}).items()),koz(D,ad,ort(D,'ABC')),ek(D))
GEN=aci(65,50)
def acilar3():
    o=[]
    for x,g,ad in((10,50,'dar'),(116,90,'dik'),(222,125,'geniş')):
        D={'P':(x+30+64*math.cos(math.radians(g)) if g<=90 else x+44+52*math.cos(math.radians(g)),78-64*math.sin(math.radians(g))),'O':(x+30 if g<=90 else x+44,78),'R':(x+88,78)}
        o+=[dg(D,'PO'),dg(D,'OR'),dk(D,'POR',12) if g==90 else yay(D,'POR',16),T(x+48,102,ad,14),T((D['O'][0]+(34 if g!=125 else 22)),58 if g<=90 else 50,f'{g}°',13)]
    return S(108,*o)
def yarim():
    # üç köşe yan yana: 50, 60, 70
    o=[];a0=0;c=(160,118);r=92
    for g,cl in((50,B1),(60,B2),(70,B3)):
        p=[(c[0]-r*math.cos(math.radians(t)),c[1]-r*math.sin(math.radians(t))) for t in(a0,a0+g)]
        o.append(f"<path class='{cl}' d='M{c[0]} {c[1]} L{p[0][0]:.1f} {p[0][1]:.1f} A{r} {r} 0 0 1 {p[1][0]:.1f} {p[1][1]:.1f} Z'/>")
        m=math.radians(a0+g/2);o.append(T(c[0]-58*math.cos(m),c[1]-58*math.sin(m)+5,f'{g}°',15));a0+=g
    return S(146,*o,T(160,138,'yan yana: düz çizgi, 180°',14))
def ozel(tur):
    P=aci(65,38);ax=P['A'][0];cx=P['C'][0]
    P['D']=((cx/2,0) if tur=='D' else (ax,0) if tur=='H' else (ax+math.tan(math.radians(38.5-25)),0))
    D=yer(P,160,40,24);e={'D':es(D,'BD')+es(D,'DC'),'H':dk(D,'ADC'),'E':yay(D,'BAD',26)+yay(D,'DAC',32)}[tur]
    return S(160,cok(D,'ABC'),dg(D,'AD','c-vurgu'),e,koz(D,'ABC'),nok(D,'D',tur,0,14))
def genis_yuk():
    P={'A':(0,0),'C':(5,0),'B':(-2,3.2),'K':(-2,0)};D=yer(P,150,36,26)
    return S(150,cok(D,'ABC'),dg(D,'KA','c-ince'),dg(D,'BK','c-vurgu'),dk(D,'BKA'),nok(D,'A','A',4,14),nok(D,'B','B',0,-13),nok(D,'C','C',12,0),nok(D,'K','K',-4,14))
def dik_yuk():
    P=dik3(5,3);t=9/34;P['H']=(5*t,3*(1-t));D=yer(P,150,40,24)
    return S(150,cok(D,'ABC'),dg(D,'BH','c-vurgu'),dk(D,'ABC'),dk(D,'BHC'),koz(D,'ABC'),nok(D,'H','H',10,-9))
def dikdortgen_yari():
    P={'A':(3,6),'B':(0,0),'C':(10,0),'E':(0,6),'F':(10,6),'H':(3,0)};D=yer(P,160,40,24)
    return S(160,cok(D,'BCFE',BY),cok(D,'ABC'),dg(D,'AH','c-vurgu'),dk(D,'AHC'),kn(D,'BC','taban 10',ort(D,'ABC')),kn(D,'AH','6',D['B'],ek=2),nok(D,'A','A',0,-12))
def ort_alan(h=8):
    P={'A':(4,h),'B':(0,0),'C':(12,0),'D':(6,0),'H':(4,0)};D=yer(P,180,40,30)
    return S(180,cok(D,'ABD',B2),cok(D,'ADC',B1),dg(D,'AH','c-ince'),dk(D,'AHB',8),es(D,'BD'),es(D,'DC'),koz(D,'ABC'),nok(D,'D','D',0,14),nok(D,'H','H',0,14))
def zincir():
    P={'A':(4,8),'B':(0,0),'C':(12,0),'D':(6,0),'E':(5,4)};D=yer(P,190,36,30)
    return S(190,cok(D,'ABC',B1),cok(D,'ABE',B2),dg(D,'AD'),dg(D,'BE'),dg(D,'EC'),koz(D,'ABC'),nok(D,'D','D',0,14),nok(D,'E','E',13,-6),*(T(*[v+(5 if j else 0) for j,v in enumerate(ort(D,k))],'10',14) for k in('ABE','BED','AEC','DEC')))
def ikiz_iz():
    P=aci(60,40);ax=P['A'][0];P['H']=(ax,0);P['E']=(ax+math.tan(math.radians(10)),0);D=yer(P,200,30,24)
    return S(200,cok(D,'ABC'),dg(D,'AH'),dg(D,'AE','c-vurgu'),dk(D,'AHB'),koz(D,'ABC'),nok(D,'H','H',-3,14),nok(D,'E','E',8,14),yay(D,'ABC',18,'60°'),yay(D,'ACB',18,'40°'))
def kapanma(x,y,z):
    # iki kısa kenar tabana yatmış, uçlar buluşuyor mu
    s=270/max(z,x+y);x0=(320-s*z)/2;o=[L(x0,60,x0+z*s,60,'c-cizgi'),L(x0,42,x0+x*s,42,'c-vurgu'),L(x0+(z-y)*s,42 if x+y<=z else 30,x0+z*s,42 if x+y<=z else 30,'c-vurgu')]
    o+=[T(x0+z*s/2,82,str(z),15),T(x0+x*s/2,(34 if x+y<=z else 56),str(x),14),T(x0+(z-y/2)*s,34 if x+y<=z else 22,str(y),14)]
    if x+y<z:o.append(T(x0+(x+(z-x-y)/2)*s,34,'boşluk',12))
    return S(90,*o)
def makas():
    o=[]
    for x,g,t in((62,40,'dar açı'),(214,110,'geniş açı')):
        r=78;h=math.radians(g/2);D={'A':(x+20,16),'B':(x+20-r*math.sin(h),16+r*math.cos(h)),'C':(x+20+r*math.sin(h),16+r*math.cos(h))}
        o+=[cok(D,'ABC'),dg(D,'BC','c-vurgu'),yay(D,'BAC',14,f'{g}°',ek=11 if g<90 else 2,c='c-cizgi'),T(x+20,110,t,13)]
    return S(118,*o)
def kare3():
    P={'O':(0,0),'A':(0,3),'B':(4,0),'a':(-3,0),'b':(-3,3),'c':(0,-4),'d':(4,-4),'e':(7,4),'f':(3,7)};D=yer(P,264,20,8)
    g=[]
    m=lambda p:(D['O'][0]+(D['B'][0]-D['O'][0])/4*p[0],D['O'][1]-(D['B'][0]-D['O'][0])/4*p[1])
    for i in range(1,3):g+=[L(*m((-i,0)),*m((-i,3)),'c-ince'),L(*m((-3,i)),*m((0,i)),'c-ince')]
    for i in range(1,4):g+=[L(*m((i,0)),*m((i,-4)),'c-ince'),L(*m((0,-i)),*m((4,-i)),'c-ince')]
    return S(264,cok(D,['O','A','b','a'],B2),cok(D,['O','B','d','c'],B3),cok(D,['A','B','e','f'],B1),*g,cok(D,'OAB',BY),dk(D,'AOB'),T(m((-1.5,1.5))[0],m((-1.5,1.5))[1]+6,'9',20),T(m((2,-2))[0],m((2,-2))[1]+6,'16',20),T(m((3.5,3.5))[0],m((3.5,3.5))[1]+6,'25',20),T(m((.55,1.2))[0]+3,m((.55,1.2))[1]+5,'3',14),T(m((1.6,.35))[0],m((1.6,.35))[1]+3,'4',14))
def dikuc(a_,b_,sa,sb,sc,H=150,ek=lambda D:''):
    P=dik3(a_,b_);D=yer(P,H,46,24);m=ort(D,'ABC')
    return S(H,cok(D,'ABC'),dk(D,'ABC'),kn(D,'AB',sb,m),kn(D,'BC',sa,m),kn(D,'AC',sc,m),ek(D))
def yukhip():
    P={'B':(0,0),'C':(10,0),'A':(3.6,4.8),'H':(3.6,0)};D=yer(P,170,40,28);m=ort(D,'ABC')
    return S(170,cok(D,'ABC'),dg(D,'AH','c-vurgu'),dk(D,'BAC'),dk(D,'AHC'),kn(D,'AB','6',m),kn(D,'AC','8',m),kn(D,'BC','10',m,t=.7),nok(D,'H','H',0,14),kn(D,'AH','h',D['B'],ek=1),koz(D,'ABC'))
def yuruyus():
    P={'A':(0,0),'B':(3,0),'C':(3,8),'D':(6,8),'K':(6,0)};D=yer(P,220,60,24);m=D['B']
    return S(220,dg(D,'AB','c-vurgu'),dg(D,'BC','c-vurgu'),dg(D,'CD','c-vurgu'),dg(D,'AD'),dg(D,'BK','c-ince'),dg(D,'KD','c-ince'),dk(D,'AKD'),kn(D,'AB','3',D['C']),kn(D,'CD','3',D['B']),kn(D,'BC','8',D['D'],t=.75),kn(D,'KD','8',D['A']),kn(D,'BK','3',D['C']),nok(D,'A','başla',-22,0,13),nok(D,'D','bitir',20,0,13))
def merdiven_():
    P={'A':(0,8),'B':(0,0),'C':(6,0),'U':(0,9),'Y':(7.5,0)};D=yer(P,210,60,26)
    return S(210,dg(D,'UB'),dg(D,'BY'),dg(D,'AC','c-vurgu'),dk(D,'ABC'),kn(D,'AC','10',D['B']),kn(D,'BC','6',D['A']),kn(D,'AB','?',D['C']),nok(D,'U','duvar',26,2,13))
def direkler():
    P={'A':(0,3),'B':(0,0),'C':(12,0),'D':(12,8),'K':(12,3)};D=yer(P,190,48,20)
    return S(190,dg(D,'BC'),dg(D,'AB','c-vurgu'),dg(D,'CD','c-vurgu'),dg(D,'AD'),dg(D,'AK','c-ince'),dk(D,'AKD'),kn(D,'AB','3',D['C']),kn(D,'BC','12',D['A']),kn(D,'KD','5',D['A']),kn(D,'CK','3',D['A']),kn(D,'AD','?',D['K']))
def kareli():
    s=26;x0,y0=69,136;o=[]
    for i in range(8):o.append(L(x0+i*s,y0-4*s-13,x0+i*s,y0,'c-ince'))
    for j in range(5):o.append(L(x0-13,y0-j*s,x0+7*s+13,y0-j*s,'c-ince'))
    D={'A':(x0+s,y0),'B':(x0+5*s,y0-3*s),'K':(x0+5*s,y0)}
    return S(160,*o,dg(D,'AK'),dg(D,'KB'),dg(D,'AB','c-vurgu'),dk(D,'AKB'),nok(D,'A','A',-11,-9),nok(D,'B','B',9,-10),kn(D,'AK','4',D['B']),kn(D,'KB','3',D['A']))
def duvarlar():
    P={'a':(0,0),'b':(3,0),'c':(8,0),'d':(8,7),'e':(3,7),'f':(0,7),'P':(0,.5),'L':(8,6.5),'K':(8,.5)};D=yer(P,200,50,12)
    return S(200,cok(D,'abef',B2),cok(D,'bcde',B1),dg(D,'PL','c-vurgu'),dg(D,'PK','c-ince'),dk(D,'PKL'),nok(D,'P','P',-12,0),nok(D,'L','L',12,0),kn(D,'PK','3 + 5 = 8',D['a'],t=.6),kn(D,'KL','6',D['P']))
def katla_():
    y=8/3;P={'A':(0,6),'D':(10,6),'B':(0,0),'C':(10,0),'E':(8,0),'F':(10,y)};D=yer(P,176,40,24)
    return S(176,cok(D,'ABCD',BY),cok(D,'AEF',B2),cok(D,'ABE',B1),cok(D,'ECF',B3),dk(D,'ABE'),dk(D,'ECF',7),koz(D,'ABCD'),nok(D,'E','E',0,14),nok(D,'F','F',12,0),kn(D,'AB','6',D['C']),kn(D,'AE','10',D['B']))
def kat2():
    P={'A':(0,0),'B':(0,4),'C':(8,0),'D':(3,0)};D=yer(P,150,40,24)
    return S(150,cok(D,'ABC'),cok(D,'ABD',B2),dg(D,'BD','c-vurgu'),dk(D,'BAC'),koz(D,'ABC'),nok(D,'D','D',0,14),kn(D,'AB','4',D['C']),kn(D,'AD','x',D['B']),es(D,'BD'),es(D,'DC'))
def ucurtma():
    # AB=5, AD=7, BC=4, CD=6, BD=8
    def u(p,q_,d):x=(p*p-q_*q_+d*d)/(2*d);return x,math.sqrt(p*p-x*x)
    x,h=u(5,7,8);X,k=u(4,6,8);P={'B':(0,0),'D':(8,0),'A':(x,h),'C':(X,-k)};D=yer(P,210,40,28)
    return S(210,cok(D,'ABD',B1),cok(D,'BCD',B2),dg(D,'BD','c-vurgu'),koz(D,'ABCD'),kn(D,'AB','5',D['D']),kn(D,'AD','7',D['B']),kn(D,'BC','4',D['D']),kn(D,'CD','6',D['B']))
def halat():
    P={'T':(0,12),'O':(0,0),'S':(-9,0),'G':(9,0)};D=yer(P,190,40,24)
    return S(190,dg(D,'SG'),dg(D,'TO','c-vurgu'),dg(D,'TS'),dg(D,'TG'),dk(D,'TOG'),kn(D,'SO','9 m',D['T']),kn(D,'OG','9 m',D['T']),T(D['O'][0]-20,D['O'][1]-40,'12 m',14))
def ortak():
    # BC ortak kenarı olmayan, AC ortak iki üçgen: ABC 60-70-50, ACD 45-75-60
    r=math.radians;P={'A':(0,0),'C':(5,0)}
    ab=5*math.sin(r(50))/math.sin(r(70));P['B']=(ab*math.cos(r(60)),ab*math.sin(r(60)))
    ad=5*math.sin(r(75))/math.sin(r(60));P['D']=(ad*math.cos(r(45)),-ad*math.sin(r(45)))
    D=yer(P,280,40,28);return S(280,cok(D,'ABC',B1),cok(D,'ACD',B2),koz(D,'ABCD'),yay(D,'BAC',18,'60°'),yay(D,'ABC',16,'70°'),yay(D,'CAD',22,'45°'),yay(D,'ACD',14,'75°'))
parca=[
P(E1,'Köşe, kenar ve harfler',[
 a('Üç düz çubuğu uç uca kapatınca bir **üçgen** olur. Çatının önü, dilim pizza, uyarı levhası hep üçgendir.'),
 a('Çubukların birleştiği noktaya **köşe** denir. Köşelere büyük harf verilir: A, B, C. Düz çubuklar ise **kenardır**.',uc(GEN)),
 a('Kenarın adı, iki ucundaki harftir. B ile C arasındaki kenar [BC] diye yazılır.'),
 a('Uzunluğundan söz ederken iki yanına düz çizgi koyarız: |BC| = 7 cm. “BC’nin uzunluğu 7 santimetre” demektir.'),
 b('Birlikte bakalım: ABC üçgeninde kaç kenar var, adları ne?','A ile B arası: [AB]','B ile C arası: [BC]','A ile C arası: [AC]'),
 a('Harflerin sırası önemsizdir. [AB] ile [BA] aynı kenardır.')],
 Q('A ile C köşeleri arasındaki kenarın adı nedir?','[AC]','[AB]','Burada uçlardan biri B. Adın içinde iki ucun harfi olur.','[BC]','Bu kenar B’den C’ye gider. A’dan başlayanı ara.','Evet: uçları A ve C.'),
 [a('Köşeleri ev, kenarları yol say. A evinden C evine giden yolun adı AC yoludur. C’den A’ya dönsen yol yine aynı yoldur.')],
 Q('|AB| = 9 cm yazısı ne söyler?','[AB] kenarının uzunluğu 9 cm’dir','A açısı 9 derecedir','Derece işareti yok. Düz çizgiler uzunluğu gösterir.','Üçgenin çevresi 9 cm’dir','Çevre üç kenarın toplamıdır. Burada yalnız bir kenar var.','Evet: düz çizgiler “uzunluğu” demektir.')),
P(E1,'Açı ve derece',[
 a('Kitabın kapağını arala. Kapak ile sayfa arasındaki açıklığa **açı** denir. Kapağı açtıkça açı büyür.'),
 a('Açı **derece** ile ölçülür, işareti küçük bir yuvarlaktır: 50°. Çizgilerin uzunluğu değil, **aradaki açıklık** ölçülür.'),
 a('Kapı ile duvar gibi dimdik duran açı 90°’dir. Adı **dik açı**. Şekilde küçük bir kare ile gösterilir.',acilar3()),
 a('90°’den küçükse **dar açı**, 90°’den büyükse **geniş açı** denir.'),
 a('Kitabı masaya dümdüz açarsan 180° olur. Buna **düz açı** denir, artık düz bir çizgidir.'),
 b('Birlikte: 35°, 90°, 140° hangileri?','35, 90’dan küçük: dar','90: dik','140, 90’dan büyük: geniş')],
 Q('110°’lik açının adı nedir?','geniş açı','dar açı','Dar açı 90°’den küçüktür. 110’u 90 ile karşılaştır.','dik açı','Dik açı tam 90°’dir. 110 onu geçmiş.','Evet: 110, 90’dan büyük.'),
 [a('Bir kâğıdın köşesi tam 90°’dir. O köşeyi açının üstüne koy. Açı kâğıttan dar kalırsa dar, taşarsa geniştir.')],
 Q('Şekilde bir köşeye küçük bir kare çizilmiş. O açı kaç derecedir?','90°','45°','45° dik açının yarısıdır. Küçük kare, dimdik açıyı gösterir.','180°','180° düz çizgidir. Küçük kare, dimdik açıyı gösterir.','Evet: küçük kare dik açı demektir.')),
P(E1,'Üç açının toplamı 180°',[
 a('Kâğıttan bir üçgen kes. Üç köşesini kopar. Uçlarını yan yana koy.'),
 a('Hangi üçgeni kesersen kes, köşeler **düz bir çizgi** oluşturur. Düz çizgi 180° idi.',yarim()),
 a('Demek ki üçgenin içindeki üç açının toplamı **180°**’dir.'),
 b('İki açı belliyse üçüncü bulunur. A = 50°, B = 70° olsun. C kaç?','50 + 70 = 120','180 − 120 = 60','C = 60°'),
 b('Dik üçgende bir açı zaten 90°’dir. Bir açı da 25° ise?','90 + 25 = 115','180 − 115 = 65°'),
 a('Dik üçgende öteki iki açının toplamı hep 90° kalır. Yukarıda 25 + 65 = 90.')],
 Q('İki açısı 40° ve 80° olan üçgenin üçüncü açısı kaç derecedir?','60°','120°','Bu, verilen ikisinin toplamı. 180’den çıkar.','40°','Eşit diye varsayılmış. 40 + 80’i 180’den çıkar.','Evet: 180 − 120 = 60.'),
 [a('180 liran var. Bir işe 40, bir işe 80 harcadın. Kalan para üçüncü açıdır.'),
  b('Başka sayıyla: 30° ve 100°','30 + 100 = 130','180 − 130 = 50°')],
 Q('Bir dik üçgenin bir açısı 35°. Kalan açı kaç derecedir?','55°','145°','90° hesaba katılmamış. Dik üçgende iki açı belli: 90° ve 35°.','35°','Eşit diye varsayılmış. 90 + 35’i 180’den çıkar.','Evet: 180 − 125 = 55.')),
P(E1,'Açının karşısındaki kenar',[
 a('Bu konuda sık sık “A açısının **karşısındaki** kenar” denecek. Hangisi olduğunu bulalım.'),
 a('A köşesinde dur, üçgenin içine bak. Yüzünün baktığı kenar [BC]’dir. A’nın karşısı odur.',uc(GEN,ek=lambda D:dg(D,'BC','c-vurgu')+yay(D,'BAC',18))),
 a('A’dan çıkan [AB] ve [AC] kenarları ise A açısının **kollarıdır**. Karşısında değiller.'),
 a('Kısa yolu: karşı kenarın adında **o köşenin harfi yoktur**.',tablo([['A','[BC]'],['B','[AC]'],['C','[AB]']],['açı','karşı kenar'],w=(90,130))),
 b('Birlikte: KLM üçgeninde L açısının karşısı?','harfler: K, L, M','L’yi at: K ve M kaldı','karşı kenar [KM]')],
 Q('ABC üçgeninde C açısının karşısındaki kenar hangisidir?','[AB]','[AC]','Bu kenar C’den çıkıyor, koludur. Karşıda C harfi olmaz.','[BC]','Bu kenar C’den çıkıyor, koludur. Karşıda C harfi olmaz.','Evet: C’yi attın, A ve B kaldı.'),
 [a('Kaleci gibi düşün. C köşesinde duruyorsun. Yanındaki iki çizgi kollarındır. Uzaktaki çizgi karşındadır.',uc(GEN,ek=lambda D:dg(D,'AB','c-vurgu')+yay(D,'ACB',18)))],
 Q('DEF üçgeninde [DF] kenarı hangi açının karşısındadır?','E','D','D, bu kenarın ucunda. Uçtaki açının karşısı olmaz.','F','F, bu kenarın ucunda. Uçtaki açının karşısı olmaz.','Evet: adında olmayan harf E.')),
P(E2,'Kenarortay: kenarı ortalar',[
 a('Üçgenin bir köşesinden karşı kenara çizgi çekilebilir. Üç özel çizgi var. İlki **kenarortay**.'),
 a('Adı işini söylüyor: köşeden çıkar, karşı **kenarın ortasına** gider.',ozel('D')),
 a('D noktası [BC]’nin tam ortası. Yani |BD| = |DC|. Şekildeki küçük çentikler “bu iki parça eşit” demektir.'),
 b('Birlikte: [AD] kenarortay, |BC| = 18 cm. |BD| kaç?','D tam ortada','18 ÷ 2 = 9','|BD| = 9 cm'),
 b('Tersi de sorulur: |DC| = 5 cm ise |BC| kaç?','iki eş parça var','5 + 5 = 10 cm'),
 a('Kenarortay açıyı ikiye böler sanma. Çoğu zaman bölmez, o yalnız kenarı ortalar.')],
 Q('[AD] kenarortay ve |BC| = 26 cm ise |DC| kaç santimetredir?','13','26','26, kenarın tamamı. D onu ikiye ayırıyor.','52','İki katı alınmış. Parça, bütünden küçük olmalı.','Evet: 26 ÷ 2 = 13.'),
 [a('Bir ekmeği tam ortasından kesiyorsun. İki parça eşit olur. D noktası bıçağın değdiği yerdir.',S(60,R(40,12,120,30,B2),R(160,12,120,30,B2),T(100,32,'BD',14),T(220,32,'DC',14),T(160,56,'D',14)))],
 Q('[AD] kenarortay ve |BD| = 8 cm ise |BC| kaç santimetredir?','16','8','8, yalnız yarısı. Öteki yarıyı da ekle.','4','Yarının yarısı alınmış. Bütün, parçadan büyüktür.','Evet: 8 + 8 = 16.')),
P(E2,'Açıortay: açıyı ortalar',[
 a('İkinci özel çizgi **açıortay**. Köşeden çıkar ve o köşedeki **açıyı ikiye** böler.',ozel('E')),
 a('Açıyı üç harfle de yazarız. **BAE açısı**: B’den gel, A’da dön, E’ye git. Açı, **ortadaki harfte** durur.'),
 b('Birlikte: [AE] açıortay, A açısı 60°. BAE açısı kaç?','açı iki eş parçaya ayrıldı','60 ÷ 2 = 30°'),
 a('Çizgi çekilince üçgenin içinde iki yeni üçgen oluşur: ABE ve AEC. **Her birinin** açıları da toplam 180° eder.'),
 b('B = 50°, C = 70° ve [AE] açıortay. AEC açısı kaç?','A = 180 − 50 − 70 = 60°','EAC = 60 ÷ 2 = 30°','AEC üçgeni: 180 − 70 − 30 = 80°'),
 a('Kenarortay kenarı, açıortay açıyı böler. İkisi çoğu üçgende **farklı** çizgilerdir.')],
 Q('[AE] açıortay ve A açısı 84° ise EAC açısı kaç derecedir?','42°','84°','84° açının tamamı. Açıortay onu ikiye ayırır.','48°','Toplam 90 sanılmış. İki eş parçaya bölmen yeter.','Evet: 84 ÷ 2 = 42.'),
 [a('Pizza dilimini ucundan başlayıp ortadan ikiye kes. İki ince dilimin uç açıları eşit olur. Bıçağın izi açıortaydır.')],
 Q('B = 40°, C = 80° ve [AE] açıortay. AEC açısı kaç derecedir?','70°','30°','Bu EAC açısı. AEC üçgeninde 80 ve 30’u 180’den çıkar.','60°','Bu A açısının tamamı. Önce yarısını al.','Evet: A 60, yarısı 30; 180 − 80 − 30 = 70.')),
P(E2,'Yükseklik: dik iner',[
 a('Boyun ölçülürken cetvel eğri tutulmaz, yere **dik** tutulur. Üçgenin yüksekliği de böyledir.'),
 a('**Yükseklik**: köşeden çıkar, karşı kenara **dik** iner. Orada 90° yapar.',ozel('H')),
 a('Yazarken [AH] ⊥ [BC] deriz. ⊥ işareti “diktir” diye okunur. H, dikmenin değdiği noktadır.'),
 a('Bir noktadan bir çizgiye **en kısa yol** da budur. Eğik gidersen yol uzar.'),
 b('Dik üçgen açar, açı bulmaya yarar. B = 65° ise BAH kaç?','ABH üçgeninde H = 90°','180 − 90 − 65 = 25°'),
 a('Üçünü ayırt et.',tablo([['kenarortay','kenarı ikiye böler'],['açıortay','açıyı ikiye böler'],['yükseklik','kenara dik iner']],w=(110,160)))],
 Q('[AH] ⊥ [BC] ne demektir?','[AH], [BC]’ye dik iner','H, [BC]’nin tam ortasıdır','Bu kenarortayın işi. ⊥ ortayı değil, dikliği söyler.','[AH], A açısını ikiye böler','Bu açıortayın işi. ⊥ işareti 90° demektir.','Evet: H’de 90° var.'),
 [a('Tavana asılı bir ipin ucuna taş bağla. İp hep yere dik durur. Köşeden sarkan bu ip yüksekliktir.')],
 Q('[AH] yükseklik ve B açısı 70°. BAH açısı kaç derecedir?','20°','110°','H’deki 90° unutulmuş. ABH üçgeninde üç açıyı topla.','35°','70 ikiye bölünmüş. Yükseklik açıyı ortalamaz.','Evet: 180 − 90 − 70 = 20.')),
P(E2,'Yükseklik nereye düşer?',[
 a('Her üçgende üç köşe var, yani **üç yükseklik** var. Hepsi üçgenin içinde kalır mı? Üçgenin çeşidine bağlı.'),
 a('**Dar açılı** üçgende üç açı da 90°’den küçüktür. Üç yükseklik de içeride kalır.',ozel('H')),
 a('**Dik üçgende** bir açı 90°’dir. [AB] zaten [BC]’ye dik. Yani dik kenarların ikisi de yüksekliktir. Yalnız [BH] içeridedir.',dik_yuk()),
 a('**Geniş açılı** üçgende bir açı 90°’den büyüktür. B’den dik inmek istersen [AC]’nin üstüne denk gelmez.'),
 a('Kenarı A’dan öteye uzatırız, dikme oraya iner. [BK] yüksekliği **dışarıda** kaldı.',genis_yuk()),
 a('C’den inen de dışarıda kalır. Geniş açının köşesinden, A’dan inen ise içeridedir. Yani **ikisi dışarıda, biri içeride**.')],
 Q('Açıları 100°, 50°, 30° olan üçgenin kaç yüksekliği dışarıda kalır?','2','0','Bu dar açılı üçgende olur. Burada 100° var, geniş açı.','3','Geniş açının köşesinden inen yükseklik içeride kalır.','Evet: geniş açılı üçgende ikisi dışarıda.'),
 [a('Eğik duran bir direk düşün. Tepesinden taş bıraksan direğin dibine değil, yanına düşer. Geniş açıda dikme de böyle yana düşer.')],
 Q('Açıları 60°, 70°, 50° olan üçgenin kaç yüksekliği içeride kalır?','3','1','Bu geniş açılı üçgende olur. Burada açıların hepsi 90’dan küçük.','2','İki tane dışarıda kalmaz, dar açılı üçgen bu. Hepsine bak.','Evet: dar açılı, üçü de içeride.')),
P(E2,'Üçgenin alanı',[
 a('**Alan**, şeklin kapladığı yerdir. Kenarı 1 cm olan karelerden kaç tane sığdığını söyler. Birimi santimetrekaredir: cm^{2}'),
 a('10’a 6’lık dikdörtgene 10 × 6 = 60 kare sığar. İçine bir üçgen çizelim.',dikdortgen_yari()),
 a('Yükseklik çizgisi dikdörtgeni ikiye ayırdı. Her parçanın yarısı üçgenin içinde. Demek ki üçgen, dikdörtgenin **yarısı**.'),
 a('Kural: **taban × yükseklik ÷ 2**. Taban, yüksekliğin dik indiği kenardır.'),
 b('Yazalım.','10 × 6 = 60','60 ÷ 2 = 30','alan 30 cm^{2}'),
 a('Eğik kenarı yükseklik yerine koyma. Yanlış en çok burada olur: yükseklik, tabana **dik** olandır.'),
 a('Dik üçgende iki dik kenar birbirine dik olduğu için biri taban, öteki yüksekliktir. Doğrudan çarpıp 2’ye böl.')],
 Q('Tabanı 14 cm, bu tabana ait yüksekliği 5 cm olan üçgenin alanı kaç santimetrekaredir?','35','70','2’ye bölünmemiş. 70, dikdörtgenin alanı.','19','Toplanmış. Alan için çarpılır, sonra 2’ye bölünür.','Evet: 14 × 5 ÷ 2 = 35.'),
 [a('Bir kartonu köşeden köşeye kes. İki eş dik üçgen çıkar. Her biri kartonun yarısıdır.',(lambda D:S(130,cok(D,'ABC'),cok(D,'ACD',B2)))(yer({'A':(0,4),'B':(0,0),'C':(8,0),'D':(8,4)},130,50,14)))],
 Q('Dik kenarları 6 cm ve 9 cm olan dik üçgenin alanı kaç santimetrekaredir?','27','54','2’ye bölünmemiş. Üçgen, dikdörtgenin yarısıdır.','15','Kenarlar toplanmış. Alan için çarp, 2’ye böl.','Evet: 6 × 9 ÷ 2 = 27.')),
P(E2,'Kenarortay alanı da ikiye böler',[
 a('[AD] kenarortay olsun. Üçgen iki parçaya ayrılır: ABD ve ADC. Hangisi daha büyük?',ort_alan()),
 a('Tabanları eşit, çünkü |BD| = |DC|. Yükseklikleri de aynı: ikisinin tepesi A, dikme de aynı [AH].'),
 a('Taban aynı, yükseklik aynı. Öyleyse **alanları da eşittir**. Biçimleri farklı olsa bile.'),
 b('|BC| = 12, |AH| = 8 olsun.','bütün: 12 × 8 ÷ 2 = 48','ABD: 6 × 8 ÷ 2 = 24','ADC: 6 × 8 ÷ 2 = 24'),
 a('Art arda da kullanılır. E, [AD]’nin ortasıysa [BE] de ABD’nin kenarortayıdır. Onu da ikiye böler.'),
 a('[EC] de ADC’yi böler. Bütün alan 40 ise önce 20 ve 20, sonra dört tane 10 olur.',zincir())],
 Q('Alanı 60 cm^{2} olan ABC üçgeninde [AD] kenarortaydır. ADC’nin alanı kaç santimetrekaredir?','30','60','60 bütün üçgenin alanı. Kenarortay onu iki eş alana böler.','15','Bir kez fazla bölünmüş. Tek kenarortay var.','Evet: 60 ÷ 2 = 30.'),
 [a('İki çadır düşün. Tabanları eşit, tepeleri aynı yükseklikte. Biri yana yatık olsa da kapladıkları yer aynıdır.')],
 Q('ABC’nin alanı 80 cm^{2}. [AD] kenarortay, E ise [AD]’nin ortası. ABE’nin alanı kaç santimetrekaredir?','20','40','Bu ABD’nin alanı. [BE] onu bir kez daha ikiye böler.','10','Bir kez fazla bölünmüş. Önce 40, sonra bir daha yarısı.','Evet: 80, 40, 20.')),
P(E2,'Katlama izi hangi çizgidir?',[
 a('Sınavda kâğıt katlatırlar. Katlayıp açınca bir iz kalır. İz, bildiğimiz çizgilerden biridir.'),
 a('A’dan geçen izle [AB] kenarını [AC]’nin **üstüne** getir. İki yandaki açı üst üste bindi, demek ki eşit. İz **açıortaydır**.'),
 a('A’dan geçen izle [BC]’yi **kendi üstüne** katla. İzin iki yanındaki açılar eşit olur. Toplamları 180°, her biri 90°. İz **yüksekliktir**.'),
 a('İkisini aynı üçgende çizelim. H yüksekliğin, E açıortayın ayağı. B = 60°, C = 40°.',ikiz_iz()),
 b('Aradaki HAE açısı kaç?','A = 180 − 60 − 40 = 80°','BAE = 80 ÷ 2 = 40°','BAH = 180 − 90 − 60 = 30°','HAE = 40 − 30 = 10°'),
 a('İkisini de B tarafından ölçtük. Biri ötekinin içinde olduğu için **farkı** aldık.')],
 Q('[AB] kenarı [AC]’nin üstüne gelecek biçimde katlanan kâğıtta iz hangi çizgidir?','A’dan çıkan açıortay','A’dan inen yükseklik','Yükseklikte [BC] kendi üstüne katlanır. Burada iki kol üst üste geldi.','A’dan çıkan kenarortay','Kenarortay [BC]’nin ortasına gider. Burada açının iki yanı çakıştı.','Evet: iki açı üst üste bindi, eşitler.'),
 [a('Defterinden bir üçgen kes, iki katlamayı da yap. İlkinde köşedeki açı ikiye bölünür. İkincisinde tabanın iki parçası aynı çizgide kalır.')],
 Q('BAE = 45°, BAH = 25° ve H, B ile E arasında. HAE açısı kaç derecedir?','20°','70°','Açılar toplanmış. BAH, BAE’nin içinde duruyor.','25°','Bu BAH açısı. Sorulan, ondan sonraki parça.','Evet: 45 − 25 = 20.')),
P(E3,'Üç çubuk ne zaman üçgen olur?',[
 a('Elinde 3, 4 ve 10 cm’lik üç çubuk var. Üçgen yapabilir misin? Deneyelim.'),
 a('10’luğu masaya yatır. Ötekileri iki ucuna koy ve birbirine doğru yatır. 3 + 4 = 7. **Yetişemediler**.',kapanma(3,4,10)),
 a('Çubuklar 4, 6 ve 10 olsa? 4 + 6 = 10. Uçlar değer ama dümdüz yatarak. Yine üçgen olmaz.',kapanma(4,6,10)),
 a('Çubuklar 5, 7 ve 10 olsa? 5 + 7 = 12. Fazlalık var, uçlar yukarı kalkıp buluşur. **Üçgen olur**.',uc({'B':(0,0),'C':(10,0),'A':(3.8,math.sqrt(25-3.8**2))},130,{'AB':'5','AC':'7','BC':'10'})),
 a('Kural: **iki kısa kenarın toplamı, en uzun kenardan büyük** olmalı. Eşit olması yetmez.'),
 b('Birlikte: 6, 9, 14','en uzun: 14','kısalar: 6 + 9 = 15','15 > 14, üçgen olur')],
 Q('Hangi üçlüden üçgen olur?','5, 6, 10','3, 5, 8','3 + 5 = 8, tam eşit. Kenarlar düz çizgi olur, üçgen kapanmaz.','2, 4, 7','2 + 4 = 6, 7’ye yetişmiyor.','Evet: 5 + 6 = 11, 10’dan büyük.'),
 [a('Kolunu düşün: omuz, dirsek, el. Dirseğini **bükersen** bu üç nokta bir üçgenin köşeleri olur. Kolun dümdüzken yalnız bir çizgi vardır, üçgen yoktur.')],
 Q('7 ve 8 cm’lik iki çubukla hangi üçüncü çubuk üçgen yapar?','14','15','7 + 8 = 15, tam eşit. Üçgen kapanmaz, çizgi olur.','16','7 + 8 = 15, 16’ya yetişmiyor.','Evet: 15, 14’ten büyük.')),
P(E3,'Üçüncü kenar hangi aralıkta?',[
 a('İki kenar 5 ve 8 olsun. Üçüncü kenar x. En çok ne kadar olabilir, en az ne kadar?'),
 a('**Çok uzun** olamaz: 5 ile 8 ona yetişmeli. x, 5 + 8 = 13’ten kısa olmalı.'),
 a('**Çok kısa** da olamaz: x = 2 dene. 2 + 5 = 7, 8’e yetişmez. x, 8 − 5 = 3’ten uzun olmalı.'),
 a('Bir araya getirelim: 3 < x < 13. x, iki sayının **arasında** demektir. < işaretinin geniş yanı büyük sayıya bakar.',S(76,L(30,32,290,32),L(80,32,250,32,'c-vurgu'),*[f"<circle class='c-dolu2' cx='{x}' cy='32' r='6'/>"+T(x,58,t,14) for x,t in((80,'3 (fark)'),(250,'13 (toplam)'))],T(165,20,'x burada',14))),
 a('Kural: üçüncü kenar, öbür ikisinin **farkından uzun, toplamından kısa** olur. Uçlardaki 3 ve 13’ün kendisi olmaz.'),
 b('Birlikte: iki kenar 6 ve 11','fark: 11 − 6 = 5','toplam: 11 + 6 = 17','5 < x < 17')],
 Q('İki kenarı 4 ve 9 olan üçgende üçüncü kenar x için hangisi doğrudur?','5 < x < 13','4 < x < 9','Verilen kenarlar yazılmış. Farklarını ve toplamlarını al.','x < 13','Üst sınır doğru. Alt sınır da var: fark.','Evet: fark 5, toplam 13.'),
 [a('Kollarını makas gibi düşün, biri 4, biri 9. Kapatınca uçların arası 9 − 4 = 5’e iner. Dümdüz açınca 9 + 4 = 13’e çıkar. Üçgen, ikisinin arasındadır.')],
 Q('İki kenarı 10 ve 7 olan üçgenin üçüncü kenarı hangisi **olamaz**?','3','4','Fark 3. 4, 3’ten büyük; olabilir.','16','Toplam 17. 16, 17’den küçük; olabilir.','Evet: 3 tam fark, üçgen kapanmaz.')),
P(E3,'Kaç farklı tam sayı olur?',[
 a('**Tam sayı**, virgülsüz ve kesirsiz sayıdır: 4, 5, 6 gibi. Sorular “üçüncü kenar kaç farklı tam sayı olabilir” der.'),
 b('İki kenar 3 ve 7 olsun.','aralık: 4 < x < 10','tam sayılar: 5, 6, 7, 8, 9','5 tane'),
 a('4 ve 10 listeye girmedi, çünkü uçlar olmaz. En sık yanlış, onları da saymaktır.'),
 a('Uzun listede kısa yol: **son − ilk + 1**. Burada 9 − 5 + 1 = 5. +1, ilk sayı da sayılsın diyedir.'),
 b('**Çevre**, üç kenarın toplamıdır. Bu üçgenin çevresi en az kaç?','en küçük x: 5','3 + 7 + 5 = 15'),
 b('Çevresi en çok kaç?','en büyük x: 9','3 + 7 + 9 = 19')],
 Q('İki kenarı 5 ve 6 olan üçgenin üçüncü kenarı kaç farklı tam sayı olabilir?','9','11','1 ve 11 de sayılmış. Uçlar olmaz: 1 < x < 11.','10','2’den 10’a kadar tek tek say. Uçlardan biri sayılmış.','Evet: 2’den 10’a, 10 − 2 + 1 = 9.'),
 [a('Sıradaki koltukları say: 5, 6, 7, 8, 9 numaralı koltuklar. 9 − 5 = 4 çıkar ama koltuk 5 tane. İlk koltuğu da eklersin.',S(54,*[R(62+i*40,8,34,34,B2)+T(79+i*40,31,str(5+i),16) for i in range(5)]))],
 Q('İki kenarı 6 ve 10 olan üçgenin üçüncü kenarı tam sayı. Çevresi en az kaç olur?','21','20','Üçüncü kenar 4 alınmış. 4 tam fark, üçgen kapanmaz.','22','Üçüncü kenar 6 alınmış. Daha küçüğü de olur.','Evet: üçüncü kenar en az 5, 6 + 10 + 5 = 21.')),
P(E3,'Büyük açının karşısı uzundur',[
 a('Bir makası arala. Kolları aynı kalır ama açtıkça **uçların arası** uzar.',makas()),
 a('Üçgende de böyle: açı büyürse **karşısındaki** kenar uzar.'),
 a('Kural: en büyük açının karşısında **en uzun** kenar, en küçük açının karşısında **en kısa** kenar vardır.'),
 b('Birlikte: A = 80°, B = 60°, C = 40°. En uzun kenar hangisi?','en büyük açı A','karşısında A harfi yok: [BC]','en uzun kenar [BC]'),
 b('Hepsini sıralayalım.','açılar: C < B < A','karşıları: [AB], [AC], [BC]','|AB| < |AC| < |BC|'),
 a('Dik ya da geniş açı varsa en büyük açı odur. En uzun kenar hep onun karşısındadır.')],
 Q('A = 30°, B = 100°, C = 50° ise en uzun kenar hangisidir?','[AC]','[BC]','Bu 30°’nin karşısı, en kısa kenar. En büyük açıyı bul.','[AB]','Bu kenar B’nin kolu. B’nin karşısında B harfi olmaz.','Evet: en büyük açı B, karşısı [AC].'),
 [a('Ağzını az aç, dişlerinin arası dar. Çok aç, aralık büyük. Açı ağız köşesinde, uzayan şey **karşısındaki** açıklıktır.')],
 Q('A = 45°, B = 75°, C = 60° ise en **kısa** kenar hangisidir?','[BC]','[AC]','Bu 75°’nin karşısı, en uzun kenar. En küçük açıya bak.','[AB]','Bu 60°’nin karşısı, ortanca kenar.','Evet: en küçük açı A, karşısı [BC].')),
P(E3,'Önce eksik açıyı bul',[
 a('Çoğu soruda iki açı verilir. Hemen sıralama. Verilmeyen açı en büyüğü olabilir. **Önce üçüncüyü bul**.'),
 b('A = 50°, B = 60° olsun.','C = 180 − 50 − 60 = 70°','en büyük açı C','en uzun kenar [AB]'),
 a('Bir de **ortak kenarlı** iki üçgen sorulur. [AC] iki üçgenin de kenarı. Beş kenardan en uzunu hangisi?',ortak()),
 b('Üstteki üçgen: ABC','A 60°, B 70°, C = 50°','en büyük açı B','en uzun kenar [AC]'),
 b('Alttaki üçgen: ACD','A 45°, C 75°, D = 60°','en büyük açı C','en uzun kenar [AD]'),
 a('[AD], [AC]’den uzun. [AC] de üstteki kenarlardan uzun. Demek ki beşinin en uzunu **[AD]**. Ortak kenar **köprü** oldu.')],
 Q('A = 40°, B = 65° olan ABC üçgeninde en uzun kenar hangisidir?','[AB]','[AC]','65°’nin karşısı seçilmiş. Önce C’yi bul: 180 − 40 − 65.','[BC]','Bu 40°’nin karşısı, en kısa kenar.','Evet: C = 75° en büyük, karşısı [AB].'),
 [a('Boy sırası gibi. Ali, Can’dan uzun. Can, Ece’den uzun. Ali ile Ece’yi yan yana getirmeden Ali’nin uzun olduğunu bilirsin. Can köprüdür.')],
 Q('ABC’de en uzun kenar [AC], bitişik ACD’de en uzun kenar [CD]. Beş kenarın en uzunu hangisidir?','[CD]','[AC]','[AC], ACD üçgeninin de kenarı. Orada ondan uzunu var.','[AB]','[AB], ilk üçgende [AC]’den kısa. En uzun olamaz.','Evet: [CD] köprüyü geçti, köprü de ötekileri.')),
P(E3,'İki kenarı eşit üçgen',[
 a('İki kenarı eşit olan üçgene **ikizkenar üçgen** denir. İkiz kardeş gibi iki kenar.',uc({'B':(0,0),'C':(5,0),'A':(2.5,6)},170,None,lambda D:es(D,'AB')+es(D,'AC'))),
 a('Eşit kenarların karşısındaki açılar da eşittir. Üç kenarı da eşitse **eşkenar üçgen** olur, açıları 60’ar derecedir.'),
 a('İkizkenar üçgende tepeden inen yükseklik, **tabanın ortasına** düşer. Aynı çizgi hem yükseklik hem kenarortaydır.'),
 a('Soru: “İkizkenar üçgenin iki kenarı 3 ve 8. Çevresi kaç?” Üçüncü kenar ya 3 ya 8. İkisini de dene.'),
 b('Üçüncü kenar 3 olsa?','3, 3, 8','3 + 3 = 6, 8’e yetişmez','olmaz'),
 b('Üçüncü kenar 8 olsa?','3, 8, 8','3 + 8 = 11, 8’den büyük: olur','çevre: 3 + 8 + 8 = 19')],
 Q('İkizkenar bir üçgenin iki kenarı 5 ve 12. Çevresi kaçtır?','29','22','5, 5, 12 alınmış. 5 + 5 = 10, 12’ye yetişmez.','17','Yalnız iki kenar toplanmış. Üçüncüyü de ekle.','Evet: 5 + 12 + 12 = 29.'),
 [a('Her seferinde çubuklarla dene. İki kısa çubuk uzun çubuğu kapatamıyorsa o seçenek elenir.',kapanma(3,3,8))],
 Q('İkizkenar bir üçgenin iki kenarı 2 ve 7. Üçüncü kenarı kaçtır?','7','2','2 + 2 = 4, 7’ye yetişmez. Üçgen kapanmaz.','5','İkizkenarda üçüncü kenar verilenlerden birine eşit olur.','Evet: 2, 7, 7 kapanır.')),
P(E4,'Kare ve karekök',[
 a('Birazdan çok işimize yarayacak iki işlem var. İlki **karesini almak**: sayıyı kendisiyle çarpmak. 5^{2} = 5 × 5 = 25'),
 a('Neden “kare”? Kenarı 5 olan karede 5 sıra, her sırada 5 küçük kare vardır. Toplam 25.',kare(5)),
 a('5^{2}, 5 × 2 değildir. Küçük 2, “iki tane 5’i çarp” der.'),
 a('İkincisi tersi: **karekök**, işareti √{25}. “Hangi sayının karesi 25?” diye sorar. Cevap 5.'),
 b('Birlikte: √{81} kaç?','8 × 8 = 64, küçük','9 × 9 = 81, tamam','√{81} = 9'),
 a('Şu kareler sık çıkar. Ezberin yoksa çarparak bulabilirsin.',tablo([['10² = 100','15² = 225'],['12² = 144','17² = 289'],['13² = 169','20² = 400'],['14² = 196','25² = 625']],w=(130,130)))],
 Q('√{64} kaçtır?','8','32','64’ün yarısı alınmış. Kendisiyle çarpılınca 64 eden sayıyı ara.','16','64, 4’e bölünmüş. 16 × 16 çok daha büyük olur.','Evet: 8 × 8 = 64.'),
 [a('Yerde 36 kare fayans var, hepsi büyük bir kare oluşturuyor. Bir kenarda kaç fayans var? 6. İşte √{36} = 6.',kare(6))],
 Q('11^{2} kaçtır?','121','22','2 ile çarpılmış. İki tane 11’i birbiriyle çarp.','111','Yan yana yazılmış. 11 × 11’i hesapla: 110 + 11.','Evet: 11 × 11 = 121.')),
P(E4,'Dik üçgenin sırrı',[
 a('Bir açısı 90° olan üçgen **dik üçgendir**. 90°’yi yapan iki kenara **dik kenar** denir.'),
 a('90°’nin **karşısındaki** kenarın özel adı var: **hipotenüs**. Dik üçgenin en uzun kenarı odur.',dikuc(4,3,'dik kenar','dik','hipotenüs')),
 a('Dik kenarları 3 ve 4 olan üçgenin her kenarına, o kenar kadar kare çizelim. Küçük karelerde 9 ve 16 kutu var.',kare3()),
 a('Hipotenüsün üstündeki karede ise 25 kutuluk yer var. 9 + 16 = 25!'),
 a('Bu bütün dik üçgenlerde böyledir. Adı **Pisagor bağıntısı**: dik kenarların karelerinin toplamı, hipotenüsün karesine eşittir.'),
 b('Denetleyelim: 3, 4, 5','3^{2} + 4^{2} = 9 + 16 = 25','5^{2} = 25','eşit'),
 a('Bağıntı yalnız **dik** üçgende geçerli. Kenarların kendisini değil, **karelerini** toplarsın. 3 + 4, 5 etmez.')],
 Q('Dik üçgende hipotenüs hangi kenardır?','90°’lik açının karşısındaki','90°’lik açının kolu olan','Kollar dik kenarlardır. Hipotenüs o açıya değmez, karşısındadır.','Şekilde en altta duran','Şekil dönebilir. Alta üste değil, dik açının karşısına bak.','Evet: dik açının karşısı, en uzun kenar.'),
 [a('Duvara dayalı bir merdiven düşün. Duvar ve yer dik kenarlardır. Eğik duran merdiven hipotenüstür.',merdiven_())],
 Q('ABC üçgeninde C açısı 90°. Hipotenüs hangisidir?','[AB]','[AC]','Bu kenar C’den çıkıyor, dik kenardır. Karşıda C harfi olmaz.','[BC]','Bu kenar C’den çıkıyor, dik kenardır. Karşıda C harfi olmaz.','Evet: C’nin karşısı [AB].')),
P(E4,'Hipotenüsü bulmak',[
 a('Dik kenarlar 5 ve 12. Hipotenüse x diyelim. x, “henüz bilmediğim uzunluk” demektir.',dikuc(12,5,'12','5','x',130)),
 b('Sırayla gidelim.','x^{2} = 5^{2} + 12^{2}','x^{2} = 25 + 144','x^{2} = 169','x = √{169} = 13'),
 a('Son satırı atlama. 169, x’in **karesidir**. x’in kendisi için karekök alırız.'),
 a('Toplayıp bırakma: 5 + 12 = 17 değil. Eğik yol, köşeden dolanmaktan **kısadır**.'),
 a('Kontrol: hipotenüs iki dik kenardan da uzun, toplamlarından kısa olmalı. 13, 12’den büyük ve 17’den küçük. Uygun.')],
 Q('Dik kenarları 6 ve 8 olan dik üçgenin hipotenüsü kaçtır?','10','14','Kenarlar toplanmış. Kareleri topla: 36 + 64.','100','Bu hipotenüsün karesi. Bir de karekök al.','Evet: 36 + 64 = 100, √{100} = 10.'),
 [b('Üç iş yap, sırası hep aynı: **kare al, topla, karekök al**. 3 ve 4 için:','kare al: 9 ve 16','topla: 25','karekök al: 5')],
 Q('Dik kenarları 8 ve 15 olan dik üçgenin hipotenüsü kaçtır?','17','23','Kenarlar toplanmış. Kareleri topla: 64 + 225.','289','Bu karesi. Bir de karekök al.','Evet: 64 + 225 = 289, √{289} = 17.')),
P(E4,'Dik kenarı bulmak',[
 a('Bu kez hipotenüs belli, dik kenarlardan biri eksik: hipotenüs 10, dik kenar 6.',dikuc(8,6,'x','6','10')),
 a('Büyük kare 100 kutu. Bir parçası 36 kutu. Öteki parça **kalan** kadardır. Yani çıkarırız.'),
 b('Yazalım.','6^{2} + x^{2} = 10^{2}','x^{2} = 100 − 36','x^{2} = 64','x = √{64} = 8'),
 a('Karar cümlesi: **hipotenüs aranıyorsa topla, dik kenar aranıyorsa çıkar**. Büyükten küçüğü çıkar.'),
 a('Önce 90°’yi bul, karşısındaki sayıya bak. O sayı **belli mi**? Belliyse çıkaracaksın.'),
 a('Kontrol: bulduğun dik kenar hipotenüsten kısa olmalı. 8, 10’dan kısa. Uygun.')],
 Q('Hipotenüsü 13, bir dik kenarı 5 olan dik üçgenin öbür dik kenarı kaçtır?','12','8','Kenarlar çıkarılmış. Karelerini çıkar: 169 − 25.','√{194}','Kareler toplanmış. 13 hipotenüs; dik kenar ararken çıkar.','Evet: 169 − 25 = 144, √{144} = 12.'),
 [a('Bütçe gibi düşün. Toplam 25 lira. 9’u bir işe gitti. Kalan 16. Büyük karedeki kutular da böyle paylaşılır.'),
  b('Hipotenüs 5, dik kenar 3:','25 − 9 = 16','√{16} = 4')],
 Q('Hipotenüsü 25, bir dik kenarı 7 olan dik üçgenin öbür dik kenarı kaçtır?','24','18','Kenarlar çıkarılmış. Karelerini çıkar: 625 − 49.','√{674}','Kareler toplanmış. 25 hipotenüs, çıkarma gerekir.','Evet: 625 − 49 = 576, 24 × 24 = 576.')),
P(E4,'Tanıdık üçlüler',[
 a('Bazı dik üçgenler hep karşına çıkar. Tanırsan uzun hesaptan kurtulursun.',tablo([['3','4','5'],['5','12','13'],['8','15','17'],['7','24','25']],['dik','dik','hipotenüs'],w=(80,80,110))),
 a('Üç kenarı da **aynı sayıyla çarparsan** yine dik üçgen olur: 3, 4, 5 → 6, 8, 10 → 30, 40, 50.'),
 b('Birlikte: dik kenarlar 18 ve 24','18 = 3 × 6 ve 24 = 4 × 6','3-4-5’in 6 katı','hipotenüs: 5 × 6 = 30'),
 b('Virgüllü sayıda da işe yarar: 2,5 ve 6','iki katını al: 5 ve 12','hipotenüs 13','yarısını al: 6,5'),
 a('Dikkat: **en büyük sayı hipotenüstür**. Dik kenarları 4 ve 5 olan üçgenin hipotenüsü 3 değildir.'),
 a('Üçlüyü tanımadıysan üzülme. Kare al, topla, karekök al yolu her dik üçgende çalışır.')],
 Q('Dik kenarları 12 ve 16 olan dik üçgenin hipotenüsü kaçtır?','20','28','Kenarlar toplanmış. 12 = 3 × 4, 16 = 4 × 4; üçlüyü tanı.','13','5-12-13 sanılmış. O üçlüde öbür dik kenar 5’tir.','Evet: 3-4-5’in 4 katı, 5 × 4 = 20.'),
 [a('Bir fotoğrafı büyütmek gibi. Bütün kenarlar aynı kata çıkar, köşedeki dik açı bozulmaz.',tablo([['3','4','5'],['6','8','10'],['9','12','15']],['1. kenar','2. kenar','hipotenüs'],w=(80,90,100)))],
 Q('Dik kenarları 50 ve 120 olan dik üçgenin hipotenüsü kaçtır?','130','170','Kenarlar toplanmış. 10’a bölünce tanıdık bir üçlü çıkar.','100','3-4-5’in katı sanılmış. 50 = 5 × 10, 120 = 12 × 10.','Evet: 5-12-13’ün 10 katı.')),
P(E4,'Karekök tam çıkmazsa',[
 b('Dik kenarlar 2 ve 3 olsun.','x^{2} = 4 + 9 = 13','hangi sayının karesi 13?','tam sayı yok','x = √{13} diye bırak'),
 a('√{13} yaklaşık kaç? 3 × 3 = 9 küçük, 4 × 4 = 16 büyük. Demek ki √{13}, **3 ile 4 arasında**.',S(66,L(30,24,290,24),*[L(x,18,x,30)+T(x,50,t,13) for x,t in((60,'√9 = 3'),(260,'√16 = 4'))],f"<circle class='c-dolu2' cx='181' cy='24' r='6'/>",T(181,50,'√13',14))),
 a('Sayı doğrusunda −1’den sağa √{13} kadar gidersen? 3 ile 4 arası bir adım. −1 + 3 = 2, −1 + 4 = 3. **2 ile 3 arasına** düşersin.'),
 b('Bazen kök sadeleşir. √{20} için içinde kare olan bir çarpan ara.','20 = 4 × 5','√{4} = 2 dışarı çıkar','√{20} = 2√{5}'),
 a('2√{5}, “2 çarpı √{5}” demektir. Şıklarda böyle yazılmış olabilir, şaşırma.')],
 Q('Dik kenarları 4 ve 5 olan dik üçgenin hipotenüsü kaçtır?','√{41}','9','Kenarlar toplanmış. Karelerini topla: 16 + 25.','41','Bu hipotenüsün karesi. Karekök işaretini koy.','Evet: 16 + 25 = 41, √{41}.'),
 [a('Tam çıkmayan kök yanlış yaptığını göstermez. √{41} de bir uzunluktur: 6’dan biraz büyük, 7’den küçük. Cetvelde yeri vardır.')],
 Q('√{30} hangi iki tam sayının arasındadır?','5 ile 6','6 ile 7','6 × 6 = 36, 30’u geçti. Daha küçük bir sayıdan başla.','29 ile 31','30’un komşuları yazılmış. Karesi 30’a yakın sayıları ara.','Evet: 25 < 30 < 36.')),
P(E4,'Bu üçgen dik mi?',[
 a('Pisagor tersine de çalışır. Üç kenarı biliyorsan üçgenin dik olup olmadığını ölçmeden anlarsın.'),
 b('Kenarlar 9, 12, 15.','en uzun 15: 15^{2} = 225','ötekiler: 81 + 144 = 225','eşit: **dik üçgen**'),
 a('Dik açı, en uzun kenarın **karşısındadır**.'),
 b('Kenarlar 6, 7, 10 olsa?','10^{2} = 100','36 + 49 = 85','100 daha büyük: eşit değil'),
 a('En uzun kenar gereğinden uzun çıktı. Karşısındaki açı 90°’den fazla açılmış: **geniş açı**. Karesi küçük çıksaydı dar açı olurdu.',tablo([['eşit','dik açı'],['daha büyük','geniş açı'],['daha küçük','dar açı']],['en uzunun karesi','karşısındaki açı'],w=(150,130))),
 a('Önce kenarlar kapanıyor mu, ona da bak. 5, 9, 14 zaten üçgen değildir.')],
 Q('Hangi kenarlar bir dik üçgene aittir?','7, 24, 25','5, 6, 7','25 + 36 = 61, 7’nin karesi 49. Eşit değil.','4, 8, 10','16 + 64 = 80, 10’un karesi 100. Eşit değil.','Evet: 49 + 576 = 625 = 25^{2}.'),
 [a('Ustalar duvarın köşesini böyle denetler. Bir yandan 3, öbür yandan 4 metre işaretler. İki işaretin arası tam 5 metreyse köşe diktir.')],
 Q('Kenarları 5, 7, 10 olan üçgenin en büyük açısı nasıldır?','geniş açı','dik açı','10^{2} = 100, 25 + 49 = 74. Eşit olsaydı dik olurdu.','dar açı','100, 74’ten büyük. En uzun kenar gereğinden uzun.','Evet: 100 > 74, açı 90°’den büyük.')),
P(E4,'Hipotenüse inen yükseklik',[
 a('Dik kenarları 6 ve 8 olan üçgende, dik köşeden hipotenüse yükseklik iniyor. Boyu h olsun. Kaç?',yukhip()),
 a('Aklımızda tek fikir var: üçgenin **alanı bir tanedir**. Hangi kenarı taban alırsan al, değişmez.'),
 b('Önce dik kenarlarla.','hipotenüs: √{36 + 64} = 10','alan: 6 × 8 ÷ 2 = 24'),
 b('Şimdi taban hipotenüs, yükseklik h.','10 × h ÷ 2 = 24','10 × h = 48','h = 4,8'),
 a('Kısa yazılışı: **dik kenarların çarpımı ÷ hipotenüs**. 48 ÷ 10 = 4,8'),
 a('Bu kısa yol yalnız dik üçgende geçerlidir. Yükseklik iki dik kenardan da kısa çıkmalı: 4,8 < 6. Uygun.')],
 Q('Dik kenarları 3 ve 4, hipotenüsü 5 olan üçgende hipotenüse ait yükseklik kaçtır?','2,4','2,5','Hipotenüs ikiye bölünmüş. Alanı iki yoldan yaz: 3 × 4 = 5 × h.','1,2','Bir kez fazla 2’ye bölünmüş. 3 × 4 = 5 × h yaz.','Evet: 12 ÷ 5 = 2,4.'),
 [a('Aynı kilimi iki türlü ölçüyorsun. Biri kısa kenarlardan, biri uzun kenardan. Kilim aynı, alan aynı. Yalnız bakış değişti.')],
 Q('Dik kenarları 30 ve 40 olan dik üçgende hipotenüse ait yükseklik kaçtır?','24','25','Hipotenüsün yarısı alınmış. Çarpımı hipotenüse böl.','35','Dik kenarların ortalaması alınmış. Yükseklik ikisinden de kısadır.','Evet: 30 × 40 = 1200, 1200 ÷ 50 = 24.')),
P(E5,'Gizli dik üçgeni bul',[
 a('Sorularda “dik üçgen” yazmaz. Sen bulursun. İpucu sözler: duvar ile yer, köşegen, doğu ile kuzey, direk, merdiven.'),
 b('Merdiven 10 metre, ayağı duvardan 6 metre uzakta. Tepesi ne kadar yüksekte?','merdiven eğik: hipotenüs 10','x^{2} = 100 − 36 = 64','x = 8 metre'),
 a('**Köşegen**, dikdörtgenin bir köşesinden karşı köşesine giden çizgidir. Dikdörtgeni iki dik üçgene ayırır.'),
 a('Yürüyüş sorusu: 3 km doğu, 8 km kuzey, 3 km doğu. Başladığın yere **düz çizgiyle** uzaklığın kaç? Buna kuş uçuşu da denir.',yuruyus()),
 b('Aynı yöndeki yolları birleştir.','doğuya toplam: 3 + 3 = 6','kuzeye toplam: 8','x^{2} = 36 + 64 = 100','x = 10 km')],
 Q('9 m’ye 12 m’lik bahçede iki kenardan dolaşmak yerine köşegenden gidersen yol kaç metre kısalır?','6','15','Bu köşegenin boyu. Eski yoldan çıkar: 9 + 12.','3','Kenarların farkı alınmış. İki yolu ayrı bul, sonra çıkar.','Evet: 21 − 15 = 6.'),
 [a('Kendine sor: “Şekilde **yatay** ne var, **düşey** ne var, **eğik** ne var?” Yatay ile düşey dik kenar, eğik olan hipotenüstür.',dikuc(4,3,'yatay','düşey','eğik'))],
 Q('2 km doğuya, 5 km kuzeye, 10 km doğuya giden biri başladığı yere kuş uçuşu kaç km uzaktadır?','13','17','Bütün yollar toplanmış. Kuş uçuşu düz çizgidir.','√{125}','İlk 2 km unutulmuş. Doğuya toplam 12 km gidildi.','Evet: 12 ve 5, hipotenüs 13.')),
P(E5,'Yatay fark, düşey fark',[
 a('Kareli kâğıtta iki nokta arasını nasıl ölçersin? Yatay kaç kare, düşey kaç kare gittiğini say. Dik üçgen çıkar.',kareli()),
 b('A’dan B’ye:','4 sağa, 3 yukarı','x^{2} = 16 + 9 = 25','x = 5 birim'),
 a('İki direk 3 m ve 8 m. Araları 12 m. Tepeden tepeye ip kaç metre? Düşey kenar 8 değil, **boyların farkıdır**.',direkler()),
 b('Hesap:','düşey: 8 − 3 = 5','yatay: 12','x^{2} = 25 + 144 = 169','x = 13 m'),
 a('Kablo iki duvardan geçiyorsa duvarları köşeden **açıp düz yüzey yap**. Yataylar toplanır. En kısa yol düz çizgidir.',duvarlar()),
 b('P’den L’ye: yatay 3 ve 5, düşey fark 6.','yatay: 3 + 5 = 8','x^{2} = 64 + 36 = 100','x = 10')],
 Q('4 m ve 10 m’lik iki direğin arası 8 m. Tepeden tepeye gergin ip kaç metredir?','10','14','Fark ile uzaklık toplanmış: 6 + 8. Karelerini topla.','8','Yatay uzaklık yazılmış. İp eğik, ondan uzundur.','Evet: fark 6, yatay 8, ip 10.'),
 [a('Kısa direğin tepesinden yere paralel bir çizgi çek. Altta bir dikdörtgen, üstte bir dik üçgen kalır. Bize yalnız **üstteki** gerekir.')],
 Q('Kareli kâğıtta B noktası, A’dan 12 kare sağda ve 5 kare yukarıda. |AB| kaç birimdir?','13','17','Kareler toplanmış. Eğik uzunluk için karelerini topla.','7','Farkları alınmış. Pisagor kullan: 144 + 25.','Evet: 144 + 25 = 169, √{169} = 13.')),
P(E5,'Katlanan kenarın boyu değişmez',[
 a('Kâğıdı katlayınca parça yer değiştirir ama **boyu ve açısı aynı kalır**. Katlama sorularının anahtarı budur.'),
 a('6’ya 10’luk ABCD kâğıdında D köşesi [BC] üstündeki E’ye geldi. Kat izi [AF].',katla_()),
 a('[AD] katlanınca [AE] oldu. Demek ki |AE| = |AD| = 10.'),
 b('ABE dik üçgeninde |BE| kaç?','hipotenüs 10, dik kenar 6','100 − 36 = 64','|BE| = 8'),
 a('[BC]’nin tamamı 10 idi. Kalan: |EC| = 10 − 8 = 2'),
 b('ECF’nin çevresi kaç? [DF] de katlanıp [EF] oldu.','|EF| = |DF|','|EF| + |FC| = |DF| + |FC| = |DC| = 6','çevre: 2 + 6 = 8'),
 a('[EF] ile [FC]’yi ayrı ayrı bulmadık. Toplamları kâğıdın bir kenarına eşitti, bu yetti.')],
 Q('Kâğıt katlanınca 15 cm’lik [AD] kenarı [AE] oldu. |AE| kaç santimetredir?','15','7,5','Kenar ikiye katlanmadı, yalnız yer değiştirdi.','30','İki kat alınmış. Katlama boyu değiştirmez.','Evet: yer değişti, boy aynı kaldı.'),
 [a('Bir cetvelin üstüne kâğıdın kenarını koy, boyunu işaretle. Sonra kâğıdı katla, aynı kenarı yeniden ölç. İşaret aynı yerdedir.')],
 Q('5’e 13’lük kâğıtta yukarıdaki gibi katlama yapılıyor: |AB| = 5, |AE| = 13. |EC| kaçtır?','1','12','Bu |BE|. [BC]’nin tamamı 13; kalanı bul.','8','Kenarlar çıkarılmış. Önce |BE|’yi Pisagor ile bul.','Evet: |BE| = 12, 13 − 12 = 1.')),
P(E5,'İki kenar da bilinmiyorsa',[
 a('Dik kenarları 4 ve 8 olan kâğıtta C köşesi B’nin üstüne katlanıyor. İz [AC]’yi D’de kesiyor. |AD| kaç?',kat2()),
 a('[DC] katlanınca [DB]’nin üstüne geldi. Yani |DB| = |DC|.'),
 a('|AD| = x olsun. [AC]’nin tamamı 8. Kalan |DC| = 8 − x. Öyleyse |DB| = 8 − x.'),
 a('ABD dik üçgen: dik kenarlar x ve 4, hipotenüs 8 − x. Yani x^{2} + 16 = (8 − x)^{2}'),
 a('En rahat yol **denemek**. x yerine sırayla sayı koy, iki tarafı karşılaştır.',tablo([['1','1 + 16 = 17','7² = 49'],['2','4 + 16 = 20','6² = 36'],['3','9 + 16 = 25','5² = 25']],['x','x² + 16','(8 − x)²'],w=(50,120,110))),
 b('x = 3’te eşitlendi.','|AD| = 3, |DB| = 5','ABD’nin alanı: 3 × 4 ÷ 2 = 6'),
 a('Sınavda şıklar varsa onları dene. Tam sayı çıkmazsa araya virgüllü sayı da gelebilir.')],
 Q('|AC| = 18 ve |AD| = x ise [DC]’nin uzunluğu nasıl yazılır?','18 − x','x − 18','Yerler ters. Bütünden bilinen parça çıkarılır.','18x','Çarpılmış. İki parça birleşince 18 eder, kalanı yaz.','Evet: bütünden x’i çıkardın.'),
 [a('3-4-5 üçlüsünü arayabilirsin. Bir dik kenar 4. Öteki 3 olsa hipotenüs 5. 3 + 5 = 8, bütün kenarı verdi. Tuttu.')],
 Q('x^{2} + 36 = (18 − x)^{2} eşitliğini hangi x sağlar?','8','6','36 + 36 = 72 ama 12 × 12 = 144. Eşit değil, büyüğünü dene.','9','81 + 36 = 117 ama 9 × 9 = 81. Eşit değil, küçüğünü dene.','Evet: 64 + 36 = 100 ve 10^{2} = 100.')),
P(E5,'İki şartı birlikte kullan',[
 a('ABD ve BCD üçgenlerinde [BD] ortak. |BD| tam sayı. C açısı, BCD’nin en büyük açısı. |BD| kaç farklı değer alır?',ucurtma()),
 b('Her üçgen kendi aralığını söyler.','ABD: 7 − 5 = 2, 7 + 5 = 12','2 < |BD| < 12','BCD: 6 − 4 = 2, 6 + 4 = 10','2 < |BD| < 10'),
 a('İkisine de uymalı: üst sınırlardan **küçüğü**, alt sınırlardan **büyüğü** geçer. Yani 2 < |BD| < 10.'),
 a('Üçüncü bilgi: C en büyük açı. Karşısındaki [BD], BCD’nin en uzun kenarı olmalı. 6’dan uzun olacak.'),
 b('Birleştir.','6 < |BD| < 10','7, 8, 9','3 farklı değer'),
 b('Dik açı da sınır olur. Kollar 6 ve 8, aradaki açı **geniş** ise karşı kenar x?','90° olsaydı: √{36 + 64} = 10','açı daha büyük: x > 10','toplam sınırı: x < 14','11, 12, 13'),
 b('Açılar sınır olabilir: A = 40°, C > B ve B > 40°.','B + C = 140','C, yarısından büyük: C > 70','B > 40 ise C < 100','71’den 99’a: 99 − 71 + 1 = 29 değer')],
 Q('x için iki şart var: 3 < x < 11 ve 5 < x < 14. İkisine birden uyan aralık hangisidir?','5 < x < 11','3 < x < 14','En geniş uçlar alınmış. 4, ikinci şarta uymaz.','3 < x < 11','Yalnız ilk şart kullanılmış. 4’ü ikinci şartta dene.','Evet: iki aralığın ortak yeri.'),
 [a('İki arkadaşla buluşacaksın. Biri 3 ile 11 arası boş, öteki 5 ile 14 arası. Ortak vakit 5’te başlar, 11’de biter.',S(98,*[R(20+(u-2)*21,y,(v-u)*21,20,c)+T(20+((u+v)/2-2)*21,y+15,t,13) for u,v,y,c,t in((3,11,8,B1,'3 ile 11'),(5,14,36,B2,'5 ile 14'),(5,11,66,B3,'ortak: 5 ile 11'))]))],
 Q('Kolları 3 ve 4 olan üçgende aradaki açı geniş. Karşı kenar tam sayıysa kaçtır?','6','5','5, açı tam 90° iken olur. Geniş açıda daha uzundur.','7','3 + 4 = 7, üçgen kapanmaz.','Evet: 5’ten büyük, 7’den küçük.')),
P(E5,'Soruya nereden başlarım?',[
 a('Uzun bir üçgen sorusunda hep aynı sırayı izle.',liste('Şekli çiz, sayıları yaz.','Ne soruluyor? Altını çiz.','90° var mı? Pisagor.','Açı mı? Toplam 180°.','“Kaç değer”? Fark, toplam.','Cevap uygun mu, bak.')),
 a('Soru: “12 metrelik direğin tepesinden, dibine 9’ar metre uzaktaki iki kazığa halat gerilecek. Metresi 20 lira. Kaç lira tutar?”',halat()),
 a('**90°**: direk yere dik. İki yanda birer dik üçgen var. Eğik halat hipotenüs.'),
 b('Bir halat:','9^{2} + 12^{2} = 81 + 144 = 225','√{225} = 15 metre'),
 a('Dur, iş bitmedi. Halat **iki tane**: 2 × 15 = 30 metre. Soru da metre değil, **lira** istiyor.'),
 b('Son adım:','30 × 20 = 600 lira','kontrol: 15, 12’den uzun ve 21’den kısa')],
 Q('“Üçüncü kenar kaç farklı tam sayı değeri alır?” sorusunda ilk iş hangisidir?','Verilen iki kenarın farkını ve toplamını bulmak','İki kenarın karelerini toplamak','Bu dik üçgen içindir. Soruda 90° geçmiyor.','Kenarları çarpıp 2’ye bölmek','Bu alan içindir. Soru kenarın aralığını istiyor.','Evet: aralık fark ile toplam arasında.'),
 [a('Sorudaki bir sözcük sana aracı seçtirir.',tablo([['dik, köşegen, duvar','Pisagor'],['orta nokta','kenarortay'],['en kısa uzaklık','yükseklik'],['en uzun kenar','en büyük açı']],['söz','araç'],w=(150,120)))],
 Q('5 metrelik direğin tepesinden, dibine 12 metre uzaktaki iki kazığa birer ip gerilecek. Toplam kaç metre ip gerekir?','26','13','Bu bir ipin boyu. İki ip var.','34','5 ile 12 toplanıp iki katı alınmış. Önce hipotenüsü bul.','Evet: bir ip 13, iki ip 26.')),
P(E5,'Birlikte: iki adımlı sınav sorusu',[
 a('Soru: “12 m’lik makaradan 20 m halat, yerdeki arabaya uzanıyor. Halat 5 m kısalınca araba kaç metre yaklaşır?”',(lambda D:S(170,dg(D,'PO'),dg(D,'OA'),dg(D,'PA'),dg(D,'PK','c-vurgu'),dk(D,'POA'),nok(D,'P','P',0,-12),nok(D,'O','O',0,14),nok(D,'K','K',0,14),nok(D,'A','A',0,14),kn(D,'PO','12',D['A']),kn(D,'PA','20',D['O']),))(yer({'P':(0,12),'O':(0,0),'K':(9,0),'A':(16,0)},170,46,24))),
 a('Makara P, tam altı O. Araba önce A’da, sonra K’de. Yükseklik 12 hiç değişmiyor. **İki ayrı dik üçgen** var.'),
 b('İlk durum: POA üçgeni','hipotenüs 20, dik kenar 12','400 − 144 = 256','|OA| = 16'),
 b('İkinci durum: halat 20 − 5 = 15 metre','hipotenüs 15, dik kenar 12','225 − 144 = 81','|OK| = 9'),
 a('Araba 16’dan 9’a geldi: 16 − 9 = **7 metre** yaklaştı.'),
 a('Dikkat: halat 5 metre kısaldı ama araba 7 metre gitti. Eğik ile yatay aynı miktarda değişmez. O yüzden **iki kez** Pisagor yaptık.')],
 Q('10 m’lik merdivenin ayağı duvardan 6 m uzakta. Ayak 8 m uzağa kayarsa tepe kaç metre alçalır?','2','6','Bu yeni yükseklik. Eski yükseklikten farkını bul.','8','Bu eski yükseklik. Yeni yüksekliği de bul, farkını al.','Evet: 8’den 6’ya indi.'),
 [a('Önce ve sonra diye iki resim çiz, yan yana koy. Değişmeyeni bul: burada merdivenin boyu. Her resimde bir Pisagor yap, sonra farkı al.',(lambda D,E:S(150,cok(D,'ABC'),dk(D,'ABC'),kn(D,'AC','10',D['B']),kn(D,'BC','6',D['A']),cok(E,'ABC',B2),dk(E,'ABC'),kn(E,'AC','10',E['B']),kn(E,'BC','8',E['A'])))(yer(dik3(6,8),150,30,24,0,150),{k:(v[0]+0,v[1]) for k,v in yer(dik3(8,6),150,25,33,160,160).items()}))],
 Q('8 m yükseklikteki makaradan arabaya 17 m halat var. Halat 10 metreye inerse araba kaç metre yaklaşır?','9','7','Halatın kısalması yazılmış. Yatay uzaklıkları ayrı ayrı bul.','6','Bu yeni uzaklık. Eskisi 15 idi, farkını al.','Evet: 15’ten 6’ya, 9 metre.')),
]

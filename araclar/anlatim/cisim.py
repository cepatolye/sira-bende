from ortak import *
# --- şekil yardımcıları: 3 boyutlu noktalar tek kamerayla kâğıda düşürülür ---
sn,cs,pi=math.sin,math.cos,math.pi
def H(x,y,s,f=13,a='middle'):
    return f"<text class='c-yazi' x='{x:g}' y='{y:g}' font-size='{f}' text-anchor='{a}' style='stroke:var(--yuzey);stroke-width:4;stroke-linejoin:round;paint-order:stroke'>{s}</text>"
def pol(p,c='c-dolu'):return f"<polygon class='{c}' points='"+' '.join(f'{x:.1f},{y:.1f}' for x,y in p)+"'/>"
def kes(x,y,X,Y,c='c-cizgi'):return f"<line class='{c}' x1='{x:.1f}' y1='{y:.1f}' x2='{X:.1f}' y2='{Y:.1f}' stroke-dasharray='4 4' style='stroke-width:1.4;stroke-opacity:.75'/>"
def cb(x,y,r,c='c-dolu2'):return f"<circle class='{c}' cx='{x:.1f}' cy='{y:.1f}' r='{r:.1f}'/>"
def yol(d,c='c-dolu'):return f"<path class='{c}' d='{d}'/>"
def ok(x,y,X,Y):
    t=math.atan2(Y-y,X-x);u=8;k=[(X-u*cs(t+s),Y-u*sn(t+s)) for s in(.5,-.5)]
    return yol(f'M{x:.1f} {y:.1f} L{X:.1f} {Y:.1f} M{k[0][0]:.1f} {k[0][1]:.1f} L{X:.1f} {Y:.1f} L{k[1][0]:.1f} {k[1][1]:.1f}','c-cizgi')
def olc(x,y,X,Y,s,dx=0,dy=0,f=13):  # iki ucu tırnaklı ölçü çizgisi
    m=math.hypot(X-x,Y-y);nx,ny=-(Y-y)/m*4,(X-x)/m*4
    return ''.join([L(x,y,X,Y),L(x-nx,y-ny,x+nx,y+ny),L(X-nx,Y-ny,X+nx,Y+ny),H((x+X)/2+dx,(y+Y)/2+dy,s,f)])
class C3:
    def __init__(s,V,F,ox,oy,k=1,az=.5,el=.35,renk=None):
        ca,sa,ce,se=cs(az),sn(az),cs(el),sn(el);s.V=V
        s.p=lambda q:(ox+k*(q[0]*ca+q[1]*sa),oy-k*(q[2]*ce+(-q[0]*sa+q[1]*ca)*se));g=(sa*ce,-ca*ce,se)
        M=[sum(v[i] for v in V)/len(V) for i in range(3)];gor,E,o=[],{},[]
        for i,f in enumerate(F):
            A,B,D=(V[j] for j in f[:3]);u=[B[j]-A[j] for j in range(3)];w=[D[j]-A[j] for j in range(3)]
            n=[u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]]
            if sum(n[j]*(A[j]-M[j]) for j in range(3))<0:n=[-t for t in n]
            v=sum(n[j]*g[j] for j in range(3))>1e-9
            if v:o.append(pol([s.p(V[j]) for j in f],(renk or {}).get(i,'c-dolu')))
            for j in range(len(f)):
                e=tuple(sorted((f[j],f[(j+1)%len(f)])));E[e]=E.get(e,0) or v
        o+=[kes(*s.p(V[a_]),*s.p(V[b_])) for (a_,b_),v in E.items() if not v]
        s.svg=''.join(o);s.kose=len(V);s.ayrit=len(E);s.yuz=len(F)
def cok(n,r,z,f0=0):return [(r*cs(f0+2*pi*i/n),r*sn(f0+2*pi*i/n),z) for i in range(n)]
def prizma(n,r,h,ox,oy,az=.5,el=.35,f0=0,renk=None):
    V=cok(n,r,0,f0)+cok(n,r,h,f0);F=[list(range(n)),list(range(n,2*n))]+[[i,(i+1)%n,(i+1)%n+n,i+n] for i in range(n)];return C3(V,F,ox,oy,1,az,el,renk)
def piramit(n,r,h,ox,oy,az=.5,el=.35,f0=0,renk=None):
    V=cok(n,r,0,f0)+[(0,0,h)];F=[list(range(n))]+[[i,(i+1)%n,n] for i in range(n)];return C3(V,F,ox,oy,1,az,el,renk)
def kutu(w,d,h,ox,oy,az=.5,el=.35,renk=None):
    V=[(x,y,z) for z in(0,h) for x,y in((0,0),(w,0),(w,d),(0,d))];F=[[0,1,2,3],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]];return C3(V,F,ox,oy,1,az,el,renk)
def nk(c,v,r=4.5,k='c-dolu2'):x,y=c.p(v);return cb(x,y,r,k)
def cz(c,u,v,k='c-vurgu'):return L(*[round(t,1) for t in(*c.p(u),*c.p(v))],k)
Q=.28
def sil(cx,ust,r,h,c='c-dolu',arka=1,kap=None,acik=0):
    q=r*Q;a_=ust+h;o=yol(f'M{cx-r:.1f} {ust:.1f} L{cx-r:.1f} {a_:.1f} A{r:.1f} {q:.1f} 0 0 0 {cx+r:.1f} {a_:.1f} L{cx+r:.1f} {ust:.1f} Z',c)
    if arka:o+=f"<path class='c-cizgi' d='M{cx-r:.1f} {a_:.1f} A{r:.1f} {q:.1f} 0 0 1 {cx+r:.1f} {a_:.1f}' stroke-dasharray='4 4' style='stroke-width:1.3;stroke-opacity:.6'/>"
    return o+f"<ellipse class='{kap or c}' cx='{cx:.1f}' cy='{ust:.1f}' rx='{r:.1f}' ry='{q:.1f}'/>"
def kap_su(cx,ust,r,h,su,c='c-dolu'):  # h yüksek kap, dipte su kadar su
    a_=ust+h;q=r*Q
    return sil(cx,a_-su,r,su,c)+yol(f'M{cx-r:.1f} {ust:.1f} L{cx-r:.1f} {a_:.1f} A{r:.1f} {q:.1f} 0 0 0 {cx+r:.1f} {a_:.1f} L{cx+r:.1f} {ust:.1f}','c-cizgi')+f"<ellipse class='c-cizgi' cx='{cx:.1f}' cy='{ust:.1f}' rx='{r:.1f}' ry='{q:.1f}'/>"
def koni(cx,ust,r,h,c='c-dolu'):
    a_=ust+h;q=r*Q
    return yol(f'M{cx-r:.1f} {a_:.1f} A{r:.1f} {q:.1f} 0 0 0 {cx+r:.1f} {a_:.1f} L{cx:.1f} {ust:.1f} Z',c)+f"<path class='c-cizgi' d='M{cx-r:.1f} {a_:.1f} A{r:.1f} {q:.1f} 0 0 1 {cx+r:.1f} {a_:.1f}' stroke-dasharray='4 4' style='stroke-width:1.3;stroke-opacity:.6'/>"
def bs(yaz,sekil,*satir):return {**b(yaz,*satir),'sekil':sekil}
def adli():
    c=kutu(110,60,64,52,118,.45,.4);o=[c.svg,nk(c,(110,0,64))]
    x,y=c.p((110,0,64));m=c.p((55,0,0));f=c.p((50,0,30))
    o+=[H(f[0],f[1]+4,'yüz',14),cz(c,(0,0,0),(110,0,0)),L(m[0],m[1]+6,m[0]-14,m[1]+24),T(m[0]-16,m[1]+38,'ayrıt',14),L(x+4,y-4,248,y-24),T(252,y-22,'köşe',14,a='start')]
    return S(176,*o)
def uclu(tur):  # üçgen, kare, altıgen tabanlı
    o=[]
    for cx,n,ad,f0,az in((56,3,'üçgen',.35,.2),(162,4,'kare',pi/4,.5),(266,6,'altıgen',0,.2)):
        c=tur(n,38,70 if tur is prizma else 82,cx,104,az,.35,f0,{1:'c-dolu2'} if tur is prizma else None);o+=[c.svg,T(cx,142,ad,13)]
    return S(150,*o)
def kutu_ac():
    k=26;w,d,h=3,2,1.5;x,y=112,8;P=lambda a_,b_,W,D,c,s:R(x+a_*k,y+b_*k,W*k,D*k,c,0)+T(x+(a_+W/2)*k,y+(b_+D/2)*k+5,s,12)
    o=[P(0,0,w,h,'c-dolu','arka'),P(0,h,w,d,'c-dolu2','alt'),P(0,h+d,w,h,'c-dolu','ön'),P(-h,h,h,d,'c-dolu','yan'),P(w,h,h,d,'c-dolu','yan'),P(0,2*h+d,w,d,'c-dolu2','üst')]
    return S(round(y+(2*h+2*d)*k+10),*o)
def ucgen_ac(yaz=1):
    # taban 6, eş kenar 5, yükseklik 4, boy 10
    k=11;x,y=72,52;o=[]
    for a_,w,s in((0,5,'yan'),(5,6,'alt'),(11,5,'yan')):o+=[R(x+a_*k,y,w*k,10*k,'c-dolu',0)]+([T(x+(a_+w/2)*k,y+5*k+5,s,13)] if yaz else [])
    for Y,s in((y,-1),(y+10*k,1)):o.append(pol([(x+5*k,Y),(x+11*k,Y),(x+8*k,Y+s*4*k)],'c-dolu2'))
    return S(y+14*k+8,*o)
def cadir():
    # ön yüz üçgen (taban 6, yükseklik 4), boy 10
    V=[(0,0,0),(6,0,0),(3,0,4),(0,10,0),(6,10,0),(3,10,4)];c=C3(V,[[0,1,2],[3,4,5],[0,1,4,3],[1,4,5,2],[0,3,5,2]],60,140,16,.95,.3,{0:'c-dolu2'})
    e=lambda u,v,t=.5:c.p([u[i]+(v[i]-u[i])*t for i in range(3)]);t=e(V[0],V[1]);y=e(V[1],V[4]);z=e(V[2],(3,0,0),.62)
    k=e(V[1],V[2],.42)
    return S(184,c.svg,kes(*c.p(V[2]),*c.p((3,0,0))),H(t[0]-6,t[1]+20,'6'),H(y[0]+12,y[1]+18,'10'),H(z[0]-9,z[1]+4,'4'),H(k[0]+12,k[1]-2,'5')),c
def kupler():
    k=26;az,el=.5,.42;c=kutu(4*k,3*k,2*k,64,126,az,el);o=[c.svg]
    for i in range(1,4):o+=[cz(c,(i*k,0,0),(i*k,0,2*k),'c-ince'),cz(c,(i*k,0,2*k),(i*k,3*k,2*k),'c-ince')]
    for j in range(1,3):o+=[cz(c,(4*k,j*k,0),(4*k,j*k,2*k),'c-ince'),cz(c,(0,j*k,2*k),(4*k,j*k,2*k),'c-ince')]
    o+=[cz(c,(0,0,k),(4*k,0,k),'c-ince'),cz(c,(4*k,0,k),(4*k,3*k,k),'c-ince')]
    a_=c.p((2*k,0,0));b_=c.p((4*k,1.5*k,0));d=c.p((0,0,k));o+=[T(a_[0]-6,a_[1]+22,'4',14),T(b_[0]+12,b_[1]+16,'3',14),T(d[0]-12,d[1]+5,'2',14)]
    return S(180,*o)
def karton():
    k=5;x,y=16,18;o=[R(x,y,30*k,20*k,'c-dolu',0)]
    for a_ in(0,25):
        for b_ in(0,15):o.append(R(x+a_*k,y+b_*k,5*k,5*k,'c-dolu2',0)),
    o+=[kes(x+5*k,y+5*k,x+25*k,y+5*k),kes(x+5*k,y+15*k,x+25*k,y+15*k),kes(x+5*k,y+5*k,x+5*k,y+15*k),kes(x+25*k,y+5*k,x+25*k,y+15*k),T(x+15*k,y+10*k+5,'20 × 10',13),T(x+15*k,13,'30',13),T(x+2.5*k,y+2.5*k+5,'5',13),ok(172,68,194,68)]
    p=lambda X,Y,Z:(204+4.1*(X+.45*Y),112-4.1*(Z+.38*Y));A=p(0,0,0);o+=[pol([p(0,10,0),p(20,10,0),p(20,10,5),p(0,10,5)]),pol([p(0,0,0),p(0,10,0),p(0,10,5),p(0,0,5)]),pol([p(0,0,0),p(20,0,0),p(20,10,0),p(0,10,0)],'c-dolu3'),pol([p(20,0,0),p(20,10,0),p(20,10,5),p(20,0,5)]),pol([p(0,0,0),p(20,0,0),p(20,0,5),p(0,0,5)]),T(p(10,0,0)[0],p(0,0,0)[1]+16,'20',13),T(p(20,5,0)[0]+10,p(20,5,0)[1]+12,'10',13),T(p(0,0,2.5)[0]-7,p(0,0,2.5)[1]+5,'5',13)]
    return S(136,*o)
def cember():
    return S(136,cb(82,64,52,'c-dolu'),L(82,64,134,64,'c-vurgu'),cb(82,64,3.5),H(108,56,'yarıçap'),T(82,132,'merkezden kenara',13),cb(238,64,52,'c-dolu'),L(186,64,290,64,'c-vurgu'),cb(238,64,3.5),H(238,54,'çap'),T(238,132,'baştan başa',13))
def acilcevre():
    r=26;d=2*r;x=60;o=[cb(x,36,r,'c-dolu'),L(x-r,36,x+r,36,'c-vurgu'),H(x,30,'çap',12)]
    for i in range(3):o+=[olc(34+i*d,92,34+(i+1)*d,92,'çap',0,18)]
    X=34+3*d;Y=34+pi*d;o+=[L(34,76,Y,76,'c-vurgu'),kes(X,92,Y,92),L(Y,87,Y,97),T(Y+8,80,'çevre, düz serildi',12,a='start'),T(Y+8,97,'biraz artıyor',12,a='start')];return S(118,*o)
def film():
    r=30;o=[yol(f'M100 {54-r} L{100+2*r} {54-r} A{r} {r} 0 0 1 {100+2*r} {54+r} L100 {54+r} A{r} {r} 0 0 1 100 {54-r} Z','c-vurgu')]
    o+=[cb(100,54,r-3,'c-dolu'),cb(160,54,r-3,'c-dolu'),kes(100,24,100,84),kes(160,24,160,84),cb(100,54,2.5),cb(160,54,2.5),T(130,16,'düz: 6',13),T(130,102,'düz: 6',13),T(64,20,'yarım',12,a='end'),T(196,20,'yarım',12,a='start'),T(248,58,'yarıçap 3 cm',13)]
    return S(108,*o)
def dilimle():
    n=12;R_=44;t=2*pi/n;o=[];cx,cy=54,60
    for i in range(n):
        a0,a1=i*t,(i+1)*t;o.append(yol(f'M{cx} {cy} L{cx+R_*cs(a0):.1f} {cy+R_*sn(a0):.1f} A{R_} {R_} 0 0 1 {cx+R_*cs(a1):.1f} {cy+R_*sn(a1):.1f} Z','c-dolu' if i%2 else 'c-dolu2'))
    o.append(ok(106,60,128,60));s=R_*sn(t/2);h=R_*cs(t/2);x=152
    for i in range(n):
        X=x+i*s
        if i%2==0:o.append(yol(f'M{X:.1f} {60-h/2:.1f} L{X-s:.1f} {60+h/2:.1f} A{R_} {R_} 0 0 0 {X+s:.1f} {60+h/2:.1f} Z','c-dolu2'))
        else:o.append(yol(f'M{X:.1f} {60+h/2:.1f} L{X-s:.1f} {60-h/2:.1f} A{R_} {R_} 0 0 1 {X+s:.1f} {60-h/2:.1f} Z','c-dolu'))
    m=x+5.5*s;o+=[T(m,102,'çevrenin yarısı: π × r',13),T(x+12*s+4,65,'r',14,a='start'),T(54,124,'12 dilim',13)];return S(130,*o)
def silad():
    return S(166,sil(120,34,52,96,kap='c-dolu2'),L(120,34,172,34,'c-vurgu'),H(146,30,'r',14),T(120,14,'üst taban: daire',13),olc(192,34,192,130,'h',12,5,14),T(214,80,'yükseklik',13,a='start'),H(120,92,'yan yüz',13),T(120,162,'alt taban: eş daire',13))
def silac(r=2,h=5,k=13,yaz=1):
    w=6*r*k;x=302-w;y=20+2*r*k if yaz else 8+2*r*k;H_=h*k;cx=x+w*.5;o=[]
    o+=[cb(cx,y-r*k,r*k),cb(cx,y+H_+r*k,r*k),R(x,y,w,H_,'c-dolu3',0)]
    X=12+r*k*1;o+=[sil(X,y,r*k,H_,'c-dolu3',kap='c-dolu2'),ok(X+r*k+10,y+H_/2,x-10,y+H_/2)]
    return x,y,w,H_,cx,o
def silac1():
    x,y,w,h,cx,o=silac(2,5,13);return S(round(y+h+56),*o,H(cx,y+h/2+5,'yan yüz',13),T(cx,y-22,'taban',13),T(cx,y+h+30,'taban',13))
def silac2():
    x,y,w,h,cx,o=silac(2,5,13);return S(round(y+h+56),*o,H(cx,y+h-8,'tabanın çevresi',13),olc(x+12,y+3,x+12,y+h-3,'h',11,5,14),L(cx,y-26,cx+26,y-26,'c-vurgu'),H(cx+13,y-31,'r',13))
def etiket():
    o=[]
    for i,t in enumerate((0,.5,1)):
        cx=(34,112,216)[i];o.append(sil(cx,26,20,62,'c-dolu',kap='c-dolu2') if t<1 else '')
        if t==0:o.append(yol(f'M{cx-20} 38 L{cx-20} 76 A20 5.6 0 0 0 {cx+20} 76 L{cx+20} 38 A20 5.6 0 0 1 {cx-20} 38 Z','c-dolu3'))
        if t==.5:o.append(yol(f'M{cx-20} 38 L{cx-20} 76 A20 5.6 0 0 0 {cx} 81.6 L{cx+44} 81.6 L{cx+44} 43.6 L{cx} 43.6 A20 5.6 0 0 1 {cx-20} 38 Z','c-dolu3'))
        if t==1:o.append(R(182,40,2*pi*20,38,'c-dolu3',0))
    return S(118,*o,T(34,112,'sarılı',13),T(120,112,'açılıyor',13),T(245,112,'düz dikdörtgen',13))
def parcalar():
    return S(104,R(12,20,132,54,'c-dolu3',0),T(78,44,'yan yüz',13),T(78,62,'çevre × h',13),T(162,54,'+',20),cb(204,47,27),T(204,52,'taban',12),T(242,54,'+',20),cb(284,47,27),T(284,52,'taban',12),T(78,96,'dikdörtgen',13),T(244,96,'iki eş daire',13))
def turler():
    o=[sil(52,26,30,64,'c-dolu3',kap='c-dolu2'),T(52,120,'kapaklı',13),T(52,137,'yan + 2 taban',12)]
    o+=[sil(160,26,30,64,'c-dolu3'),"<ellipse cx='160' cy='26' rx='30' ry='8.4' class='c-cizgi' style='fill:var(--yuzey)'/>",T(160,120,'üstü açık',13),T(160,137,'yan + 1 taban',12)]
    o+=[sil(268,26,30,64,'c-dolu3',arka=0),"<ellipse cx='268' cy='26' rx='30' ry='8.4' class='c-cizgi' style='fill:var(--yuzey)'/>",T(268,120,'boru, etiket',13),T(268,137,'yalnız yan',12)]
    return S(144,*o)
def kutuk():
    r,h=28,92;q=r*Q;o=[sil(48,30,r,h,'c-dolu',kap='c-dolu2'),kes(20,30,76,30),ok(92,76,118,76)]
    # yarım silindir: kesim yüzü öne bakar
    for cx in(164,):
        o+=[yol(f'M{cx-r} 30 A{r} {q:.1f} 0 0 1 {cx+r} 30 Z','c-dolu2'),R(cx-r,30,2*r,h,'c-dolu3',0),H(cx,76,'kesim',12),H(cx,91,'yüzü',12)]
    o+=[T(208,54,'eni: çap',13,a='start'),T(208,76,'boyu: yükseklik',13,a='start'),T(208,98,'iki parçada',13,a='start'),T(208,114,'iki tane',13,a='start')]
    return S(148,*o)
def bozuk():
    o=[]
    for i in range(6):o.append(sil(70,112-i*16-4,44,14,'c-dolu',arka=0,kap='c-dolu2'))
    o+=[sil(236,28,44,94,kap='c-dolu2'),T(70,152,'eş daireler üst üste',13),T(236,152,'silindir',13),ok(130,74,176,74),L(236,28,280,28,'c-vurgu'),H(258,24,'r',13),olc(292,28,292,122,'h',10,5,14)];return S(158,*o)
def dortkat():
    o=[sil(60,40,22,44,kap='c-dolu2'),sil(200,40,44,44,kap='c-dolu2'),L(60,40,82,40,'c-vurgu'),L(200,40,244,40,'c-vurgu'),H(71,28,'2',13),H(222,28,'4',13),T(60,116,'taban: 12 cm²',13),T(200,116,'taban: 48 cm²',13)]
    return S(122,*o)
def borular():
    k=3.2;o=[R(10,20,30*k,18*k,'c-dolu3',0),T(10+15*k,15,'30',13),T(10+15*k,20+9*k+5,'levha',13),T(10+30*k+10,20+9*k+5,'18',13)]
    for cx,r,h,s in((180,5,18,'geniş'),(272,3,30,'ince')):o+=[sil(cx,120-h*k,r*k,h*k,'c-dolu3',kap='c-dolu2'),T(cx,146,s,13),T(cx+r*k+6,120-h*k/2+5,str(h),13,a='start')]
    return S(152,*o)
def tas():
    o=[kap_su(76,22,42,96,48),kap_su(236,22,42,96,66),cb(222,108,9,'c-dolu3'),cb(246,110,8,'c-dolu3'),kes(34,70,278,70),ok(292,70,292,54),T(300,66,'',12),T(76,146,'taştan önce',13),T(236,146,'taştan sonra',13),T(156,60,'yükselen',12)]
    return S(152,*o)
def kaplar():
    k=7;o=[sil(66,24,4*k,9*k,'c-dolu3'),kap_su(210,16,6*k,10*k,4*k,'c-dolu3'),ok(112,58,150,58),H(66,64,'9 cm',13),H(210,76,'?',15),T(66,122,'yarıçap 4',13),T(210,122,'yarıçap 6',13)];return S(128,*o)
def bilesik():
    k=26;a_=122;o=[]
    for cx,r,su,ad in((62,2,1.6,'A'),(150,1,1.6,'B')):o+=[kap_su(cx,a_-3*k,r*k*.9,3*k,su*k,'c-dolu3'),T(cx,a_-3*k-14 if r==1 else a_-3*k-20,ad,14)]
    o+=[L(110,a_-4,126,a_-4,'c-vurgu'),T(196,70,'su yüzeyleri',13,a='start'),T(196,87,'aynı yükseklikte',13,a='start')];return S(140,*o)
def cubuklu():
    a_=128;o=[kap_su(74,38,48,90,54,'c-dolu3'),sil(74,14,24,114,'c-dolu2',arka=0)]
    o+=[cb(226,72,48,'c-dolu3'),cb(226,72,24),T(226,77,'çubuk',12),T(226,113,'su',13),T(74,162,'yandan',13),T(226,162,'üstten',13)];return S(168,*o)
def egik():  # yarıçap 4, boy 12, su alçak yanda 6: eğim 6/8, ölçekli
    k=8;t=math.atan2(6,8);P=lambda x,y:(166+k*(x*cs(t)+y*sn(t)),136+k*(x*sn(t)-y*cs(t)))
    A,B,C,D,E=(P(*v) for v in((-8,0),(0,0),(0,12),(-8,12),(-8,6)))
    return A,B,C,D,E
def egik1():  # eğilmiş bardak: su yüzeyi yatay
    A,B,C,D,E=egik();K=[C,B,A,D]
    # ağız C-D; su C'ye değer, E'de alçak kalır
    assert abs(C[1]-E[1])<.01
    m=(E[0]+C[0])/2;return S(174,pol([A,B,C,E],'c-dolu3'),yol('M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in(D,A,B,C)),'c-cizgi'),L(40,136,290,136,'c-ince'),kes(E[0]-34,E[1],E[0],E[1]),kes(C[0],C[1],C[0]+26,C[1]),T(E[0]-38,E[1]+4,'su yüzeyi',12,a='end') if E[0]>100 else '',H(m,C[1]+30,'su',13),T(160,162,'eğik bardak, düz su yüzeyi',13))
def egik2():  # aynı bardak aklında düz çevrilince
    x,y,k=112,14,10;w,h,u=8*k,12*k,6*k;return S(168,pol([(x,y+h),(x+w,y+h),(x+w,y),(x,y+u)],'c-dolu3'),yol(f'M{x} {y} L{x} {y+h} L{x+w} {y+h} L{x+w} {y}','c-cizgi'),kes(x,y+u,x+w,y+u),H(x+22,y+22,'boş',12),H(x+w-24,y+46,'dolu',12),H(x+w/2,y+u+34,'hep dolu',12),olc(x-16,y,x-16,y+u,'üst: 6',-26,5),olc(x-16,y+u,x-16,y+h,'alt: 6',-26,5),olc(x+w+16,y,x+w+16,y+h,'12',16,5),T(x+w/2,y+h+22,'yandan görünüş',13))
def grafik():  # alt yarıçap 10 (300 cm², 20 cm, 5 dk), üst yarıçap 5 (75 cm², 32 cm, 2 dk): dakikada 1200 cm³
    k=2;a_=130;cx=58;o=[sil(cx,a_-20*k,10*k,20*k,'c-dolu'),sil(cx,a_-52*k,5*k,32*k,'c-dolu3',arka=0),T(cx,154,'depo',13),T(cx+26,a_-34*k,'dar',12,a='start'),T(cx+26,a_-10*k+8,'geniş',12,a='start')]
    X=lambda t:166+t*17;Y=lambda v:a_-v*k
    o+=[ok(X(0),a_,X(8),a_),ok(X(0),a_,X(0),16),kes(X(5),a_,X(5),Y(20)),kes(X(0),Y(20),X(5),Y(20)),kes(X(7),a_,X(7),Y(52)),kes(X(0),Y(52),X(7),Y(52)),L(X(0),a_,X(5),Y(20),'c-vurgu'),L(X(5),Y(20),X(7),Y(52),'c-vurgu')]
    o+=[T(X(0)-7,Y(20)+4,'20',12,a='end'),T(X(0)-7,Y(52)+4,'52',12,a='end'),T(X(5),a_+16,'5',12),T(X(7),a_+16,'7',12),T(X(3.6),a_+32,'dakika',12),T(X(0)+8,14,'yükseklik (cm)',12,a='start')]
    return S(170,*o)
def dik34(a_,b_,c,k=18):
    x=160-a_*k/2;y=16+b_*k;return S(round(y+26),pol([(x,y),(x+a_*k,y),(x+a_*k,y-b_*k)]),yol(f'M{x+a_*k-12} {y} L{x+a_*k-12} {y-12} L{x+a_*k} {y-12}','c-cizgi'),T(160,y+18,str(a_),14),T(x+a_*k+12,y-b_*k/2+5,str(b_),14),H(x+a_*k/2-14,y-b_*k/2-6,c,14))
def ikiyuk(h='h',y='y',m='yarısı',z=112):
    a_=130 if z>100 else 108;c=C3([(-65,-65,0),(65,-65,0),(65,65,0),(-65,65,0),(0,0,z)],[[0,1,2,3],[0,1,4],[1,2,4],[2,3,4],[3,0,4]],150,140 if z>100 else 116,.98,.42,.3)
    O,Tp,K=(0,0,0),(0,0,z),(65,0,0);p=c.p;e=lambda u,v,t=.5:p([u[i]+(v[i]-u[i])*t for i in range(3)])
    A,B_,D=e(Tp,O,.6),e(Tp,K,.5),e(O,K,.42 if len(m)>1 else .55)
    return S(196 if z>100 else 172,c.svg,cz(c,Tp,O),cz(c,Tp,K,'c-cizgi'),kes(*p(O),*p(K)),cb(*p(O),3.5),cb(*p(K),3.5),cb(*p(Tp),3.5),H(A[0]-12,A[1]+4,h,14),H(B_[0]+13,B_[1]-2,y,14),H(D[0]+(2 if len(m)>1 else 0),D[1]-6,m,13 if len(m)<2 else 12))
def pir_ac(t=12,y=10,k=5.6,yaz=1):
    c=160;m=(t/2+y)*k+10;a_=t*k/2;o=[]
    for dx,dy in((0,-1),(1,0),(0,1),(-1,0)):
        px,py=-dy,dx;o.append(pol([(c+dx*a_+px*a_,m+dy*a_+py*a_),(c+dx*a_-px*a_,m+dy*a_-py*a_),(c+dx*(a_+y*k),m+dy*(a_+y*k))]))
    o.append(R(c-a_,m-a_,2*a_,2*a_,'c-dolu2',0))
    if yaz:o+=[T(c,m+5,str(t),14),kes(c,m-a_,c,m-a_-y*k),H(c+12,m-a_-y*k*.4,str(y),13),kes(c-a_-y*k,m,c-a_,m),kes(c+a_,m,c+a_+y*k,m),H(c-a_-y*k*.4,m-5,str(y),13),H(c+a_+y*k*.4,m-5,str(y),13)]
    return S(round(2*m),*o)
def koniad(r='r',h='h',l='ana doğru',R_=58,z=110):
    a_=16+z;x=150+R_;return S(round(a_+R_*Q+16),koni(150,16,R_,z),L(150,16,150,a_,'c-vurgu'),L(150,a_,x,a_),L(150,16,x,a_),cb(150,a_,3.5),cb(x,a_,3.5),cb(150,16,3.5),H(138,16+z*.62,h,14),H(150+R_*.45,a_-5,r,14),T(150+R_*.42+18,16+z*.42,l,14,a='start'))
def koni_ac(r=6,l=12,k=7.4):
    th=r/l*pi;cx,cy=212,16;R_=l*k;x1,y1=cx-R_*sn(th),cy+R_*cs(th);x2=cx+R_*sn(th);o=[koni(56,24,r*k*.8,math.sqrt(l*l-r*r)*k*.8,'c-dolu3'),ok(104,60,124 if th>1.5 else 132,60)]
    o+=[yol(f'M{cx} {cy} L{x1:.1f} {y1:.1f} A{R_:.1f} {R_:.1f} 0 0 0 {x2:.1f} {y1:.1f} Z','c-dolu3'),yol(f'M{x1:.1f} {y1:.1f} A{R_:.1f} {R_:.1f} 0 0 0 {x2:.1f} {y1:.1f}','c-vurgu'),cb(cx,cy+R_+r*k*.0+r*k,r*k)]
    o+=[H(cx,cy+R_*.5,'yan yüz',13),H(cx+R_*.55*sn(th)+(0 if th>1.5 else 30),cy-3 if th>1.5 else cy+R_*.35,'ana doğru',12),H(cx,cy+R_-7,'yay',13),H(cx,cy+R_+r*k+5,'taban',13)]
    return S(round(cy+R_+2*r*k+10),*o)
def dilimler():
    o=[]
    for cx,f,s1,s2 in((58,.5,'yarım daire','180°'),(160,1/3,'üçte bir','120°'),(262,.25,'çeyrek','90°')):
        t=2*pi*f;R_=42;X,Y=cx+R_*cs(-t),58+R_*sn(-t);o+=[f"<circle class='c-ince' cx='{cx}' cy='58' r='{R_}'/>",yol(f'M{cx} 58 L{cx+R_} 58 A{R_} {R_} 0 0 0 {X:.1f} {Y:.1f} Z'),T(cx,120,s1,13),T(cx,138,s2,13)]
    return S(144,*o)
def enkisa(r=4,h=5,k=8):
    w=6*r*k;x=304-w;y=30;b_=y+h*k;q=r*k*Q;o=[sil(50,y,r*k,h*k,'c-dolu3'),R(x,y,w,h*k,'c-dolu3',0),kes(x+w/2,y,x+w/2,b_),L(x,b_,x+w/2,y,'c-vurgu'),cb(x,b_,4.5),cb(x+w/2,y,4.5),cb(50-r*k,b_,4.5),cb(50+r*k,y,4.5),T(50-r*k-1,b_+20,'A',13),T(50+r*k+2,y-10,'B',13),T(x,b_+20,'A',13),T(x+w/2,y-10,'B',13),T(x+w/4+4,b_+20,'çevrenin yarısı',12),H(x+w/2+12,y+h*k/2+5,'h',13)]
    return S(round(b_+28),*o)
def rulo2():  # 3 birim = 1 cm: çap 8, boy 20, çevre 24
    return S(112,yol('M28 42 L88 42 A4 12 0 0 1 88 66 L28 66 Z'),"<ellipse class='c-dolu2' cx='28' cy='54' rx='4' ry='12'/>",L(28,42,28,66,'c-vurgu'),T(34,32,'çap 8 cm',13),T(58,86,'20 cm',13),ok(106,54,134,54),R(150,24,72,60,'c-dolu3',0),T(186,59,'1 tur',13),T(186,103,'çevre: 24 cm',13),T(230,59,'20 cm',13,a='start'))
def koli():
    k=5.4;x,y=20,14;o=[R(x,y,30*k,20*k,'c-dolu',0)]+[cb(x+(5+10*i)*k,y+(5+10*j)*k,5*k) for i in range(3) for j in range(2)]
    o+=[olc(x,y+20*k+12,x+30*k,y+20*k+12,'3 × 10 = 30 cm',0,18),olc(x+30*k+12,y,x+30*k+12,y+20*k,'2 × 10 = 20 cm',56,5)];return S(156,*o)
def boru():
    o=[cb(76,64,50),f"<circle cx='76' cy='64' r='20' class='c-cizgi' style='fill:var(--yuzey)'/>",L(76,64,126,64,'c-vurgu'),L(76,64,76-14.1,64-14.1),cb(76,64,3),T(76,134,'üstten',13)]
    o+=[T(160,46,'büyük daire',13,a='start'),T(160,66,'eksi küçük daire',13,a='start'),T(160,86,'= sarı halka',13,a='start')];return S(140,*o)
def evcik():
    c=kutu(60,60,50,60,132,.5,.32);d=C3([(0,0,50),(60,0,50),(60,60,50),(0,60,50),(30,30,100)],[[0,1,2,3],[0,1,4],[1,2,4],[2,3,4],[3,0,4]],60,132,1,.5,.32,{i:'c-dolu3' for i in range(5)})
    x,y=c.p((60,30,50));return S(158,c.svg,d.svg,nk(d,(30,30,100)),ok(x+72,y,x+10,y),T(x+78,y-4,'ortak yüz:',13,a='start'),T(x+78,y+13,'bir kez say',13,a='start'))
cad,cad3=cadir()
B1_,B2_,B3_,B4_,B5_='Cismi tanıyalım','Daire','Silindir','Piramit ve koni','Sınavdaki gibi'
# çizilen cisimler sayılan yüz/köşe/ayrıtla aynı mı
for n in range(3,9):
    c=prizma(n,9,9,0,0);assert(c.yuz,c.kose,c.ayrit)==(n+2,2*n,3*n)
    c=piramit(n,9,9,0,0);assert(c.yuz,c.kose,c.ayrit)==(n+1,n+1,2*n)
parca=[
P(B1_,'Yüz, ayrıt, köşe',[
 a('Kâğıda çizdiğin kare düzdür, eline alamazsın. Ayakkabı kutusunu ise alırsın, içine bir şey koyarsın. Yer kaplayan bu şekillere **cisim** denir.'),
 a('Kutunun düz yerlerine **yüz** denir. İki yüzün birleştiği çizgi **ayrıttır**. Ayrıtların buluştuğu sivri uç **köşedir**.',adli()),
 a('Kesik kesik çizgiler, arkada kalıp görünmeyen ayrıtlardır. Onları da sayacağız.'),
 b('Yüzleri sayalım. Karşılıklı say, arkadakini unutmazsın.','alt ve üst: 2','ön ve arka: 2','iki yan: 2','toplam 6 yüz'),
 b('Ayrıtları kat kat sayalım.','altta 4 çizgi','üstte 4 çizgi','ayakta duran 4 çizgi','4 + 4 + 4 = 12 ayrıt'),
 b('Köşeler de kat kat.','altta 4, üstte 4','toplam 8 köşe')],
 q('Bir kibrit kutusunun kaç **köşesi** vardır?',['12','6','8'],2,['12, ayrıt sayısı. Köşe, çizgilerin buluştuğu sivri uçtur.','6, yüz sayısı. Sivri uçları say: altta kaç, üstte kaç?'],'Evet: altta 4, üstte 4.'),
 [a('Kutuyu bir oda gibi düşün. Duvarlar, taban ve tavan **yüzdür**. Duvarların birleştiği çizgiler **ayrıttır**. Örümceğin ağ kurduğu uçlar **köşedir**.'),
  a('Odada tavanda 4 uç, yerde 4 uç vardır.')],
 q('Bir oyun zarının kaç **yüzü** vardır?',['6','8','12'],0,['8, zarın köşe sayısı. Yüz, üstünde nokta olan düz yerdir.','12, ayrıt sayısı. Düz yerleri say.'],'Evet: üstünde 1’den 6’ya kadar noktalar olan 6 yüz.')),
P(B1_,'Dik prizma ve kısa sayma',[
 a('Altı ile üstü **eş** (tıpatıp aynı), yanları dikdörtgen olan cisimlere **dik prizma** denir. Alttaki ve üstteki yüzün adı **tabandır**.',uclu(prizma)),
 a('Prizma adını **tabanından** alır. Tabanı üçgense üçgen prizma, altıgense altıgen prizma. Yandaki dikdörtgenlere **yan yüz** denir.'),
 a('Dikkat: taban yere değen yüz demek değildir. Çadır yan yatmış bir üçgen prizmadır. Tabanları öndeki ve arkadaki üçgenlerdir.',cad),
 b('Altıgen prizmayı sayalım. Tabanın 6 kenarı var.','yüz: 6 yan + 2 taban = 8','köşe: altta 6 + üstte 6 = 12','ayrıt: altta 6 + üstte 6 + ayakta 6 = 18'),
 a('Taban kaç kenarlıysa kural aynı. Kenar sayısına **n** diyelim: yüz n + 2, köşe 2 × n, ayrıt 3 × n.',tablo([['üçgen','3 + 2 = 5','2 × 3 = 6','3 × 3 = 9'],['dörtgen','4 + 2 = 6','2 × 4 = 8','3 × 4 = 12'],['altıgen','6 + 2 = 8','2 × 6 = 12','3 × 6 = 18']],['taban','yüz','köşe','ayrıt'],w=(66,78,82,84))),
 a('En sık yanlış, yüz sayarken iki tabanı unutmaktır. Önce yanları say, sonra **alt ve üstü ekle**.')],
 q('Beşgen dik prizmanın kaç **ayrıtı** vardır?',['10','15','7'],1,['Yalnız alttakiler ve üsttekiler sayılmış. Ayakta duranlar da var.','7, yüz sayısı. Ayrıtları kat kat say.'],'Evet: 5 alt, 5 üst, 5 ayakta.'),
 [a('Çubuklarla kendin yaptığını düşün. Önce altta bir beşgen çevir: 5 çubuk. Üstüne aynısını yap: 5 çubuk. Sonra köşeleri birbirine bağlayan direkleri dik: 5 çubuk.',(lambda c:S(130,c.svg))(prizma(5,52,70,160,98,.2,.35,.3)))],
 q('Sekizgen dik prizmanın kaç **ayrıtı** vardır?',['16','10','24'],2,['Alt ve üst sayılmış. Ayakta duran 8 tane daha var.','10, yüz sayısı. Ayrıtları alt, üst, ayakta diye say.'],'Evet: 8 + 8 + 8 = 24.')),
P(B1_,'Açınım: cismi açıp düzlemek',[
 a('Bir karton kutunun ayrıtlarını bıçakla kes, yere yay. Ortaya çıkan düz şekle **açınım** denir. Kapatınca kutu geri gelir.',kutu_ac()),
 a('Açınımda hiçbir yüz kaybolmaz. Kutunun 6 yüzü vardı, açınımda da 6 parça var.'),
 a('Üçgen prizmanın açınımında 3 dikdörtgen ve 2 üçgen vardır. Dikdörtgenler yanlar, üçgenler tabanlardır.',ucgen_ac()),
 b('Açınıma bakıp cismi tanıyalım.','dikdörtgen olmayan parçaya bak: üçgen','üçgenden iki tane var, tabanlar bunlar','cisim üçgen prizma'),
 a('Parçaların **ölçüsü** de tutmalı. Üçgenin kenarı, katlanınca değeceği dikdörtgenin kenarıyla aynı boyda olur. Değilse kapanmaz.')],
 q('Açınımında 2 beşgen ve 5 dikdörtgen olan cisim hangisidir?',['Beşgen prizma','Dikdörtgenler prizması','Yedigen prizma'],0,['Dikdörtgenler yan yüzler. Adı, iki tane olan öbür parça verir.','Parça sayısı 7, ama ad parça sayısından değil tabandan gelir.'],'Evet: taban beşgen, beş yan yüz.'),
 [a('Bir hediye kutusu yapacağını düşün. Yanları tek uzun şerit gibi sararsın, sonra altını ve üstünü kapatırsın. Altı ile üstü hangi şekilse kutunun adı odur.')],
 q('Açınımında 2 altıgen ve 6 dikdörtgen olan cisim hangisidir?',['Sekizgen prizma','Altıgen prizma','Dörtgen prizma'],1,['Parça sayısı 8, ama ad tabandan gelir. İki tane olan parçaya bak.','Dikdörtgenler yan yüz. Taban, iki tane olan öbür parça.'],'Evet: taban altıgen.')),
P(B1_,'Dikdörtgenin ve üçgenin alanı',[
 a('Bir yüzü boyayacaksan ne kadar yer kapladığını bilmen gerekir. Buna **alan** denir. Alanı küçük karelerle ölçeriz.'),
 a('Eni ve boyu 1 cm olan karenin alanı **1 cm²** diye yazılır, “santimetrekare” diye okunur. Buradaki 2, alan olduğunu gösterir.',S(128,*[R(80+i*32,8+j*32,32,32,'c-dolu',0) for i in range(5) for j in range(3)],T(160,118,'5 kare',13),T(62,60,'3 sıra',13))),
 b('Bu dikdörtgende kaç kare var?','her sırada 5 kare, 3 sıra','5 × 3 = 15','alan 15 cm^{2}'),
 a('**Üçgen**, dikdörtgenin yarısıdır. Şekle bak: çapraz çizginin iki yanı eş.',S(130,R(80,8,160,100,'c-cizgi',0),pol([(80,108),(240,108),(80,8)],'c-dolu2'),T(160,126,'8',14),T(66,63,'5',14))),
 b('Öyleyse çarp, sonra **2’ye böl**.','8 × 5 = 40','40 ÷ 2 = 20','üçgenin alanı 20 cm^{2}'),
 a('Üçgende yükseklik, tepeden tabana **dik** inen çizgidir. Eğik kenarı yükseklik diye kullanma.',S(118,pol([(60,92),(260,92),(130,12)]),L(130,12,130,92,'c-vurgu'),yol('M130 82 L140 82 L140 92','c-cizgi'),H(130+34,62,'yükseklik'),T(160,112,'taban',13)))],
 q('Tabanı 10 cm, bu tabana inen yüksekliği 6 cm olan üçgenin alanı kaç cm^{2} olur?',['60','16','30'],2,['Bu, dikdörtgenin alanı. Üçgen onun yarısı.','Sayılar toplanmış. Alanda çarpılır, sonra ikiye bölünür.'],'Evet: 10 × 6 = 60, yarısı 30.'),
 [a('Bir kâğıdı köşeden köşeye kes. Elinde iki eş üçgen kalır. Birinin alanı, kâğıdın alanının yarısıdır.'),
  b('Küçük bir kâğıtla dene: 4’e 2.','kâğıt: 4 × 2 = 8','bir üçgen: 8 ÷ 2 = 4')],
 q('Tabanı 12 cm, bu tabana inen yüksekliği 5 cm olan üçgenin alanı kaç cm^{2} olur?',['30','60','17'],0,['Bu, dikdörtgenin alanı. Üçgen onun yarısı.','Sayılar toplanmış. Çarpıp ikiye böl.'],'Evet: 12 × 5 = 60, yarısı 30.')),
P(B1_,'Prizmanın yüzey alanı',[
 a('Bir cismin **yüzey alanı**, bütün yüzlerinin alanlarının toplamıdır. Yani cismi kaplayacak kâğıdın miktarıdır.'),
 a('Yol hep aynı: açınımı düşün, parçaları listele, alanlarını topla. Çadırı deneyelim. Ön yüz üçgen: tabanı 6, yüksekliği 4, yan kenarları 5. Boyu 10.',cad),
 a('Açınımda hangi parçalar var? 2 üçgen, 2 yan dikdörtgen, 1 zemin.',ucgen_ac()),
 b('Üçgenlerden başla.','bir üçgen: 6 × 4 ÷ 2 = 12','iki üçgen: 24'),
 b('Şimdi dikdörtgenler. Hepsinin boyu 10.','yan: 5 × 10 = 50, iki tane: 100','zemin: 6 × 10 = 60'),
 b('Topla.','24 + 100 + 60','yüzey alanı 184'),
 a('Yandaki dikdörtgenin eni **5**, çünkü üçgenin eğik kenarı kıvrılıp ona değiyor. Yükseklik olan 4’ü oraya yazma.'),
 a('Soruyu dikkatle oku: çadırın zemini kumaştan yapılmıyorsa zeminin 60’ını ekleme.')],
 q('Bir kutunun eni 2, boyu 3, yüksekliği 4 cm. Yüzey alanı kaç cm^{2} olur?',['26','52','24'],1,['Üç farklı yüz toplanmış. Her yüzün karşısında bir eşi daha var.','Üç sayı çarpılmış, bu içine sığan yer. Yüzleri tek tek bulup topla.'],'Evet: 6 + 8 + 12 = 26, eşleriyle 52.'),
 [b('Yüzleri çift çift yaz. Kutunun ölçüleri 1, 2 ve 5 olsun.','alt ve üst: 1 × 2 = 2, ikisi 4','ön ve arka: 1 × 5 = 5, ikisi 10','iki yan: 2 × 5 = 10, ikisi 20','4 + 10 + 20 = 34')],
 q('Bir kutunun eni 2, boyu 5, yüksekliği 3 cm. Yüzey alanı kaç cm^{2} olur?',['31','30','62'],2,['Üç farklı yüz toplanmış. Karşıdaki eşlerini de ekle.','Üç sayı çarpılmış. Yüzey için yüzleri tek tek bul.'],'Evet: 10 + 6 + 15 = 31, eşleriyle 62.')),
P(B1_,'Hacim: içine ne kadar sığar?',[
 a('Yüzey alanı kutunun **dışını** kaplar. **Hacim** ise cismin ne kadar yer kapladığıdır, yani içine ne kadar sığdığıdır.'),
 a('Hacmi küçük küplerle ölçeriz. Her kenarı 1 cm olan küpün hacmi **1 cm³** diye yazılır, “santimetreküp” diye okunur.'),
 bs('Bu kutuya kaç küp sığar? Önce alt katı doldur.',kupler(),'bir katta 4 × 3 = 12 küp','2 kat var','12 × 2 = 24 küp, 24 cm^{3}'),
 a('Alt kat, taban alanıdır. Kat sayısı ise yükseklik. Demek ki hacim = **taban alanı × yükseklik**.'),
 b('Bu kural bütün dik prizmalarda çalışır. Tabanı 12 cm^{2} olan üçgen prizmanın yüksekliği 10 cm olsun.','taban alanı: 12','12 × 10 = 120 cm^{3}'),
 a('Alan **kare** birimle, hacim **küp** birimle yazılır. Boyada cm², suda cm³. Sorudaki birime bakıp ne istendiğini anlayabilirsin.')],
 q('Eni 5, boyu 4, yüksekliği 3 cm olan kutunun hacmi kaç cm^{3} olur?',['12','60','20'],1,['Sayılar toplanmış. Bir kattaki küpleri bul, kat sayısıyla çarp.','20, yalnız alt kat. Kaç kat var?'],'Evet: bir katta 20 küp, 3 kat.'),
 [a('Bir tepsiye 20 lokum diziyorsun. Üst üste 3 tepsi koyarsan 60 lokum olur. Tepsi tabandır, tepsi sayısı yüksekliktir.')],
 q('Taban alanı 15 cm^{2}, yüksekliği 6 cm olan prizmanın hacmi kaç cm^{3} olur?',['90','21','30'],0,['Toplanmış. Her katta 15 küp var, 6 kat.','Yalnız iki kat sayılmış. Kat sayısı yüksekliktir.'],'Evet: 15 × 6 = 90.')),
P(B1_,'Litre ve birim çevirme',[
 a('1 litrelik süt kutusunu düşün. İçine 1 cm’lik küplerden tam 1000 tane sığacak kadar yer vardır: **1 litre = 1000 cm³**'),
 b('cm^{3}’ü litreye çevirmek için 1000’e böl.','2500 cm^{3}','2500 ÷ 1000 = 2,5 litre'),
 a('Bir de metreküp var. Eni, boyu, yüksekliği 1 m olan koca bir kutu. İçine **1000 litre** su sığar: 1 m³ = 1000 litre',tablo([['1 litre','1000 cm³'],['1 m³','1000 litre'],['1 m','100 cm'],['1 cm','10 mm']],w=(110,130))),
 b('m^{3}’ü litreye çevirmek için 1000 ile çarp.','3,2 m^{3}','3,2 × 1000 = 3200 litre'),
 a('Çarpmadan önce bütün uzunluklar **aynı birimde** olmalı. Biri metre, öbürü santimetreyse çarpım bir şey anlatmaz.'),
 b('Birlikte: taban alanı 3 m^{2}, su yüksekliği 50 cm. Kaç litre?','50 cm = 0,5 m','3 × 0,5 = 1,5 m^{3}','1,5 × 1000 = 1500 litre')],
 q('4500 cm^{3} su kaç litredir?',['45','4,5','450'],1,['100’e bölünmüş. 1 litre 1000 cm^{3} eder.','10’a bölünmüş. 1 litre 1000 cm^{3} eder.'],'Evet: 4500 ÷ 1000 = 4,5.'),
 [a('Yarım litrelik şişe 500 cm³ alır, 1 litrelik şişe 1000. O zaman 3000 cm³ için kaç tane 1 litrelik şişe gerekir? Üç tane.'),
  a('Yani içinde kaç tane 1000 var diye sorarsın.')],
 q('7250 cm^{3} su kaç litredir?',['72,5','725','7,25'],2,['100’e bölünmüş. 1000’e böl, virgül üç adım sola.','10’a bölünmüş. 1000’e böl, virgül üç adım sola.'],'Evet: 7250 ÷ 1000 = 7,25.')),
P(B1_,'Kartondan üstü açık kutu',[
 a('Bir kartonun dört köşesinden eş kareler kes, kenarları yukarı kıvır. Üstü açık bir kutu olur.',karton()),
 a('Sarı kareler gitti. Kıvrılan parçanın boyu, kesilen karenin kenarı kadar. Demek ki kutunun **yüksekliği 5 cm**.'),
 b('Kutunun tabanını bulalım. Kare **iki uçtan da** kesildi.','uzun kenar: 30 − 5 − 5 = 20','kısa kenar: 20 − 5 − 5 = 10'),
 b('Hacim artık bildiğin iş.','taban: 20 × 10 = 200','200 × 5 = 1000 cm^{3}','yani 1 litre'),
 a('En sık yanlış, kareyi bir kez çıkarmaktır. Kartonun iki ucu var, **iki kez** çıkar.')],
 q('40 cm’ye 30 cm kartonun köşelerinden 5 cm’lik kareler kesilip kutu yapılıyor. Hacmi kaç cm^{3} olur?',['3000','4375','6000'],0,['Kareler yalnız birer uçtan çıkarılmış: 35 ve 25. İki uçtan da çıkar.','Karton kesilmemiş gibi 40 ve 30 alınmış. Köşeler gitti.'],'Evet: 30 × 20 × 5 = 3000.'),
 [a('Kartonun uzun kenarı boyunca parmağını yürüt. Önce kesik köşe, sonra taban, sonra yine kesik köşe. Taban ortada kalan parçadır.',S(76,R(16,18,288,26,'c-dolu',0),R(16,18,48,26,'c-dolu2',0),R(256,18,48,26,'c-dolu2',0),T(40,36,'5',13),T(160,36,'taban: 20',13),T(280,36,'5',13),T(160,66,'kartonun kenarı: 30',13)))],
 q('50 cm’ye 40 cm kartonun köşelerinden 10 cm’lik kareler kesilip kutu yapılıyor. Hacmi kaç cm^{3} olur?',['12 000','6000','20 000'],1,['Kareler yalnız birer uçtan çıkarılmış: 40 ve 30. İki uçtan da çıkar.','Karton kesilmemiş gibi 50 ve 40 alınmış. Köşeler gitti.'],'Evet: 30 × 20 × 10 = 6000.')),
P(B2_,'Yarıçap, çap ve çevre',[
 a('Silindire geçmeden daireyi tanıyalım, çünkü silindirin altı ve üstü dairedir.'),
 a('Dairenin ortasındaki noktaya **merkez** denir. Merkezden kenara kadar olan yol **yarıçaptır**, r ile gösterilir. Merkezden geçip baştan başa giden yol **çaptır**.',cember()),
 a('Çap, iki yarıçaptır. Yarıçapı 5 cm ise çapı 10 cm. Çapı 8 cm ise yarıçapı 4 cm.'),
 a('Bir tabağın kenarına ip sar, sonra ipi düz ser. İpin boyu **çevredir**. Çap bu ipe 3 kez sığar, biraz da artar.',acilcevre()),
 a('Bu “üçten biraz fazla” sayıya **pi** denir, π diye yazılır. Aşağı yukarı 3,14’tür. Soru çoğu zaman “π yerine 3 alınız” der.'),
 b('Yani çevre = **çap × π**. Çap 2 × r olduğu için 2 × π × r de aynıdır. Yarıçap 5 cm, π = 3 olsun.','çap: 2 × 5 = 10','çevre: 10 × 3 = 30 cm'),
 a('Yarıçapı 3 cm olan iki kutu yan yana. Çevrelerine gergin bir ip sarılsın. İp uçlarda **yarım çember** döner, arada düz gider.',film()),
 b('İpin boyunu bulalım, π = 3.','iki yarım = bir tam çember: 6 × 3 = 18 cm','bir düz parça iki merkezin arası: 3 + 3 = 6','iki düz parça: 12 cm','ip: 18 + 12 = 30 cm')],
 q('Yarıçapı 4 cm olan dairenin çevresi kaç cm’dir? (π yerine 3 alınız.)',['12','24','48'],1,['Yarıçap ile 3 çarpılmış. Çevre için çap gerekir: 2 × 4.','48, dairenin içini kaplayan alan olur. Çevre: çap × 3.'],'Evet: çap 8, 8 × 3 = 24.'),
 [a('Bisiklet tekerini düşün. Teker bir tam dönünce yerde çevresi kadar yol alır. Çapı 1 m ise yaklaşık 3 m gider.'),
  b('Yarıçap 2 cm için:','önce çap: 2 + 2 = 4','üç çap boyu: 4 + 4 + 4 = 12 cm')],
 q('**Çapı** 10 cm olan dairenin çevresi kaç cm’dir? (π yerine 3 alınız.)',['60','15','30'],2,['Çap bir daha ikiyle çarpılmış. 10 zaten çap.','Yarıçap ile 3 çarpılmış. Çevre çap × 3’tür.'],'Evet: 10 × 3 = 30.')),
P(B2_,'Dairenin alanı',[
 a('Çevre, kenardaki ipin boyuydu. **Alan** ise dairenin içini kaplayan yer. Pizzanın kenarı çevre, üstündeki malzeme alandır.'),
 a('Daireyi ince dilimlere böl, dilimleri bir ters bir düz yan yana diz. Neredeyse bir **dikdörtgen** çıkar.',dilimle()),
 b('Bu dikdörtgenin alanı, dairenin alanıdır.','boyu: çevrenin yarısı, π × r','eni: yarıçap, r','alan: π × r × r'),
 a('r × r kısaca r² yazılır, “r’nin karesi” denir. Dairenin alanı: **π × r²**'),
 b('Birlikte: yarıçap 5 cm, π = 3.','önce karesi: 5 × 5 = 25','3 × 25 = 75 cm^{2}'),
 a('r² demek r × 2 demek **değildir**. 5² = 25, 10 değil. Çap verilmişse de önce ikiye böl, sonra karesini al.')],
 q('Yarıçapı 4 cm olan dairenin alanı kaç cm^{2} olur? (π yerine 3 alınız.)',['48','24','144'],0,['4’ün karesi yerine 4 × 2 alınmış. 4 × 4 yap.','3 de karelenmiş. Yalnız yarıçapın karesi alınır.'],'Evet: 4 × 4 = 16, 3 × 16 = 48.'),
 [a('Dairenin yanına kenarı r olan bir kare çiz. Bu kareden yaklaşık 3 tane, dairenin içini doldurur.',S(118,cb(62,60,44,'c-dolu'),L(62,60,106,60,'c-vurgu'),H(84,54,'r',13),*[R(160+i*48,38,44,44,'c-dolu2',0) for i in range(3)],T(182,30,'r',13),T(150,65,'r',13),T(230,106,'3 kare: 3 × r × r',13))),
  b('r = 2 için:','bir kare: 2 × 2 = 4','üç kare: 12 cm^{2}')],
 q('**Çapı** 6 cm olan dairenin alanı kaç cm^{2} olur? (π yerine 3 alınız.)',['108','27','18'],1,['6’nın karesi alınmış. 6 çaptır, önce yarıçapı bul.','18, dairenin çevresi. Alan için yarıçapın karesini al.'],'Evet: r = 3, 3 × 3 × 3 = 27.')),
P(B3_,'Silindiri tanıyalım',[
 a('Konserve kutusu, pil, su borusu, mum… Altı ve üstü eş daire, yanı kıvrık olan bu cisme **silindir** denir.',silad()),
 a('Alttaki ve üstteki dairelere **taban** denir. İkisi birbirine eştir. Taban dairesinin yarıçapı, silindirin yarıçapıdır.'),
 a('İki taban arasındaki dik uzaklık **yüksekliktir**, h ile gösterilir. Yandaki kıvrık yere **yan yüz** denir.'),
 b('Bir konserve kutusunun ağzı baştan başa 10 cm, boyu 12 cm. Ölçülerini yazalım.','ağız baştan başa: çap 10','yarıçap: 10 ÷ 2 = 5','yükseklik: 12'),
 a('Silindir yan yatmış olabilir. Yatan bir boruda yükseklik, borunun **boyudur**. İki daire arasını ölç.',S(94,yol('M70 22 L250 22 A9 26 0 0 1 250 74 L70 74 Z'),"<ellipse class='c-dolu2' cx='70' cy='48' rx='9' ry='26'/>",ok(120,48,78,48),ok(200,48,256,48),H(160,53,'yükseklik'),L(70,48,70,22,'c-vurgu'),T(54,38,'r',14)))],
 q('Bir kutunun ağzı baştan başa 8 cm, boyu 11 cm. Yarıçapı ve yüksekliği kaçtır?',['r = 8, h = 11','r = 11, h = 4','r = 4, h = 11'],2,['8, ağzın baştan başa ölçüsü, yani çap. Yarıçap onun yarısı.','Yerler karışmış. Yükseklik, iki taban arasıdır.'],'Evet: çap 8, yarıçap 4, boy 11.'),
 [a('Kutunun üstünden bak, bir daire görürsün: r oradan gelir. Yandan bak, boyunu görürsün: h oradan gelir.',S(120,cb(84,50,36),L(84,50,120,50,'c-vurgu'),H(102,45,'r',13),T(84,112,'üstten',13),R(200,14,72,76,'c-dolu',0),olc(290,14,290,90,'h',12,5,14),T(236,112,'yandan',13)))],
 q('Çapı 14 cm, boyu 5 cm olan silindirin yarıçapı ve yüksekliği kaçtır?',['r = 7, h = 5','r = 14, h = 5','r = 5, h = 7'],0,['14 çap. Yarıçap onun yarısı.','Yerler karışmış. Boy, iki taban arasıdır: h.'],'Evet: 14 ÷ 2 = 7, boy 5.')),
P(B3_,'Silindirin açınımı',[
 a('Konserve kutusunun etiketini boydan boya kes ve sök. Kıvrık duran kâğıt düzleşince ne oldu? **Dikdörtgen**.',etiket()),
 a('Demek ki yan yüz aslında kıvrılmış bir dikdörtgen. Altını ve üstünü de ayırırsan açınım tamam: 1 dikdörtgen, 2 eş daire.',silac1()),
 a('Dikdörtgenin bir kenarı silindirin **yüksekliğidir**. Peki öbür kenarı? O kenar dairenin etrafını tam bir tur sarıyordu.'),
 a('Öyleyse öbür kenar **tabanın çevresidir**: 2 × π × r. Çap değil, yarıçap değil, çevre.',silac2()),
 b('Birlikte: r = 2, h = 5, π = 3. Yan yüz nasıl bir dikdörtgen?','çevre: 2 × 3 × 2 = 12','yükseklik: 5','12 cm’ye 5 cm bir dikdörtgen'),
 a('Bir açınımın doğru olup olmadığına bakarken iki şeyi dene: iki daire eş mi, dikdörtgenin sarılan kenarı dairenin çevresi kadar mı?')],
 q('r = 3 cm, h = 10 cm olan silindirin yan yüzü açılınca nasıl bir dikdörtgen olur? (π yerine 3 alınız.)',['6 cm’ye 10 cm','18 cm’ye 10 cm','9 cm’ye 10 cm'],1,['Kenar çap alınmış. Kâğıt daireyi baştan başa geçmiyor, etrafını sarıyor.','Yarım tur alınmış. Kâğıt tam bir tur sarar: 2 × 3 × 3.'],'Evet: çevre 18, yükseklik 10.'),
 [a('Bileğine bir şerit sar, ucunu işaretle, sonra aç. Şeridin boyu bileğinin kalınlığı değil, **etrafıdır**.'),
  b('r = 1, h = 4 için:','etrafı: 2 × 3 × 1 = 6','boyu: 4','6’ya 4 bir dikdörtgen')],
 q('**Çapı** 6 cm, yüksekliği 9 cm olan silindirin yan yüzü nasıl bir dikdörtgendir? (π yerine 3 alınız.)',['36 cm’ye 9 cm','6 cm’ye 9 cm','18 cm’ye 9 cm'],2,['6 yarıçap sanılmış. 6 zaten çap, 3 ile çarp.','Kenar çap alınmış. Daireyi saran kenar çevredir.'],'Evet: 6 × 3 = 18, yükseklik 9.')),
P(B3_,'Yan yüzün alanı',[
 a('Yan yüz açılınca dikdörtgen oluyordu. Dikdörtgenin alanını biliyorsun: iki kenarını çarp.'),
 bs('r = 2, h = 5, π = 3 için yapalım.',S(108,R(76,10,168,70,'c-dolu3',0),T(160,50,'60 cm²',15),T(160,100,'çevre: 12',13),T(58,50,'h: 5',13)),'çevre: 2 × 3 × 2 = 12','12 × 5 = 60 cm^{2}'),
 a('Demek ki yan yüz alanı = **çevre × yükseklik**. Harflerle 2 × π × r × h yazılır. Harfleri ezberleme, etiketi hatırla.'),
 a('Etiketin yapışması için bir ucu öbürünün üstüne biner. Soruda “1 cm biniyor” yazıyorsa etiket çevreden **1 cm uzun** kesilir.',S(116,R(30,22,252,67,'c-dolu3',0),R(282,22,8.4,67,'c-dolu2',0),T(156,60,'çevre: 30',13),T(286,16,'1',13),T(20,60,'8',13),T(160,110,'kesilen boy: 31',13))),
 b('Birlikte: r = 5, h = 8, uçlar 1 cm biniyor.','çevre: 2 × 3 × 5 = 30','etiketin boyu: 30 + 1 = 31','alan: 31 × 8 = 248 cm^{2}'),
 a('Biniş yalnız sarılan kenara eklenir. Yüksekliğe ekleme.')],
 q('r = 4 cm, h = 5 cm olan silindirin yan yüz alanı kaç cm^{2} olur? (π yerine 3 alınız.)',['120','60','240'],0,['Çevre yerine 3 × 4 alınmış. Tam tur 2 × 3 × 4.','Çevre yerine taban alanı 48 ile çarpılmış. Sarılan kenar çevredir.'],'Evet: çevre 24, 24 × 5 = 120.'),
 [a('Etiketi masaya düz yaydığını düşün. Cetvelle iki kenarını ölç: biri kutunun boyu, öbürü kutunun etrafı. İkisini çarp.'),
  b('r = 1, h = 10 için:','etrafı: 6','6 × 10 = 60 cm^{2}')],
 q('r = 3 cm, h = 4 cm olan silindirin yan yüz alanı kaç cm^{2} olur? (π yerine 3 alınız.)',['36','108','72'],2,['Çevre yerine 3 × 3 alınmış. Tam tur 2 × 3 × 3.','Çevre yerine taban alanı 27 ile çarpılmış. Sarılan kenar çevredir.'],'Evet: çevre 18, 18 × 4 = 72.')),
P(B3_,'Kapalı silindirin yüzey alanı',[
 a('Bütün silindiri kaplayacaksan açınımdaki **üç parçayı** toplarsın: bir dikdörtgen, iki daire.',parcalar()),
 b('Birlikte: r = 3, h = 10, π = 3. Önce yan yüz.','çevre: 2 × 3 × 3 = 18','18 × 10 = 180'),
 b('Sonra bir taban.','3 × 3 × 3 = 27','iki taban: 27 + 27 = 54'),
 b('Topla.','180 + 54','234 cm^{2}'),
 a('Çevrede 2 × 3 × r, alanda 3 × r × r var. Karışmasın diye yanlarına “çevre” ve “taban” yaz.'),
 a('En sık yanlış, tabanı bir kez eklemektir. Kapalı kutunun **altı da üstü de** var.')],
 q('r = 2 cm, h = 5 cm olan **kapalı** silindirin yüzey alanı kaç cm^{2} olur? (π yerine 3 alınız.)',['72','84','60'],1,['Bir taban eklenmiş. Kapalı kutuda alt da üst de var.','Yalnız yan yüz. İki tabanı da ekle.'],'Evet: 60 + 12 + 12 = 84.'),
 [a('Kutuya elbise dikiyorsun. Gövdesine bir kumaş, altına bir yuvarlak, üstüne bir yuvarlak kes. Üç parçanın alanını topla.'),
  b('r = 1, h = 4 için:','gövde: 6 × 4 = 24','bir yuvarlak: 3 × 1 × 1 = 3','24 + 3 + 3 = 30')],
 q('r = 1 cm, h = 10 cm olan **kapalı** silindirin yüzey alanı kaç cm^{2} olur? (π yerine 3 alınız.)',['63','60','66'],2,['Bir taban eklenmiş. Altı da üstü de say.','Yalnız yan yüz. İki tabanı da ekle.'],'Evet: 60 + 3 + 3 = 66.')),
P(B3_,'Kapağı var mı, açık mı?',[
 a('Her soruda iki taban toplanmaz. Önce sor: **hangi yüzler kaplanıyor?**',turler()),
 a('Saksının, bardağın, kovanın üstü açıktır: yan yüz + **1 taban**. Etikette ve iki ucu açık boruda taban yoktur: yalnız yan yüz.'),
 b('Birlikte: üstü açık kova, r = 10, h = 20, π = 3.','yan yüz: 60 × 20 = 1200','alt taban: 3 × 10 × 10 = 300','toplam: 1500 cm^{2}'),
 a('Cisim **kesilirse** yeni yüzler çıkar. Bir kütüğü ortadan boyuna yar. Kesilen yer düz bir dikdörtgendir: eni çap, boyu yükseklik.',kutuk()),
 b('r = 5, h = 20 kütük boyuna ikiye yarıldı. Boyanacak yer ne kadar arttı?','bir kesim yüzü: 10 × 20 = 200','iki parçada iki tane: 400 cm^{2}'),
 a('Kesilince eski yüzler kaybolmaz, yalnız ikiye bölünür. Toplama eski yüzey alanını da yaz.')],
 q('Üstü açık bir bardakta r = 5 cm, h = 10 cm. Dış yüzü ve altı boyanıyor. Boyanan alan kaç cm^{2} olur? (π yerine 3 alınız.)',['375','450','300'],0,['İki taban eklenmiş. Bardağın üstü açık, orada yüz yok.','Yalnız yan yüz. Alt taban da boyanıyor.'],'Evet: 300 + 75 = 375.'),
 [a('Bardağı eline al, boya fırçasını gezdir. Yanı boyadın. Altını çevirip boyadın. Üste gelince fırça boşluğa düştü, orada bir şey yok.')],
 q('Üstü açık bir kovada r = 2 cm, h = 10 cm. Dış yüzü ve altı boyanıyor. Boyanan alan kaç cm^{2} olur? (π yerine 3 alınız.)',['144','120','132'],2,['İki taban eklenmiş. Kovanın üstü açık.','Yalnız yan yüz. Alt taban da boyanıyor.'],'Evet: 120 + 12 = 132.')),
P(B3_,'Silindirin hacmi',[
 a('Bozuk paraları üst üste diz. Paralar eş dairelerdir, yığın bir silindir olur.',bozuk()),
 a('Prizmada ne yapmıştık? Taban alanını yükseklikle çarpmıştık. Burada da aynı: **taban alanı × yükseklik**. Yalnız taban bu kez daire.'),
 b('Birlikte: r = 2, h = 9, π = 3.','taban alanı: 3 × 2 × 2 = 12','hacim: 12 × 9 = 108 cm^{3}'),
 a('Harflerle: π × r² × h. Sırayla git: önce yarıçapın karesi, sonra 3 ile çarp, en son yükseklik.'),
 b('Soru çapı vermişse ilk satır hep yarıçap olsun. Çap 20, h 40, π = 3.','r = 20 ÷ 2 = 10','taban: 3 × 10 × 10 = 300','300 × 40 = 12 000 cm^{3}','12 000 ÷ 1000 = 12 litre'),
 a('Hacimde **çevre kullanılmaz**. Çevre etiket içindir, taban alanı su içindir.')],
 q('r = 5 cm, h = 4 cm olan silindirin hacmi kaç cm^{3} olur? (π yerine 3 alınız.)',['120','300','100'],1,['Çevre ile yükseklik çarpılmış, bu yan yüz alanı. Hacim için taban alanını bul.','3 ile çarpmak unutulmuş. Taban alanı 3 × 5 × 5.'],'Evet: 75 × 4 = 300.'),
 [a('Yuvarlak bir tepsiye 1 cm kalınlığında su koy. Bir kat su, taban alanı kadar küp yer kaplar. Kaç cm yükselirse o kadar kat olur.'),
  b('r = 3, h = 2 için:','bir kat: 3 × 3 × 3 = 27','2 kat: 27 × 2 = 54 cm^{3}')],
 q('r = 4 cm, h = 10 cm olan silindirin hacmi kaç cm^{3} olur? (π yerine 3 alınız.)',['240','160','480'],2,['Çevre ile yükseklik çarpılmış. Taban alanı 3 × 4 × 4.','3 ile çarpmak unutulmuş.'],'Evet: 48 × 10 = 480.')),
P(B3_,'Yarıçap büyürse hacim ne olur?',[
 a('Aynı boyda iki bardak: birinin yarıçapı 2 cm, öbürününki 4 cm. Geniş bardak iki kat mı su alır?',dortkat()),
 b('Hesaplayalım. İkisinin de yüksekliği 5 cm, π = 3.','dar taban: 3 × 2 × 2 = 12','dar hacim: 12 × 5 = 60','geniş taban: 3 × 4 × 4 = 48','geniş hacim: 48 × 5 = 240','240 ÷ 60 = 4'),
 a('Yarıçap 2 katına çıktı ama hacim **4 katına** çıktı. Çünkü yarıçap kendisiyle çarpılıyor: 2 × 2 = 4.'),
 a('Yükseklik ise bir kez çarpılır. Yükseklik 2 katına çıkarsa hacim de **2 katına** çıkar.'),
 b('İkisi birden değişirse sırayla çarp. Yarıçap 2 katı, yükseklik yarısı olsun.','yarıçaptan: 4 katı','yükseklikten: yarısı','4 ÷ 2 = 2 katı')],
 q('Yükseklik aynı kalıyor, yarıçap 3 katına çıkıyor. Hacim kaç katına çıkar?',['3','6','9'],2,['Yarıçap hacimde bir kez değil iki kez çarpılır.','3 ile 2 çarpılmış. Kare, kendisiyle çarpmaktır: 3 × 3.'],'Evet: 3 × 3 = 9.'),
 [a('Kare bir masa örtüsünün kenarını iki katına çıkar. Eskisinden kaç tane sığar? 4 tane: ikisi yan yana, ikisi altta.',S(118,*[R(110+i*50,8+j*50,48,48,'c-dolu2' if i+j==0 else 'c-dolu',0) for i in range(2) for j in range(2)])),
  a('Daire de iki yöne birden büyür. O yüzden sayı iki kez çarpılır.')],
 q('Yükseklik aynı kalıyor, yarıçap 5 katına çıkıyor. Hacim kaç katına çıkar?',['25','10','5'],0,['5 ile 2 çarpılmış. Kare, kendisiyle çarpmaktır: 5 × 5.','Yarıçap hacimde iki kez çarpılır.'],'Evet: 5 × 5 = 25.')),
P(B3_,'Hacimden geriye gitmek',[
 a('Bazen hacmi verip yüksekliği sorarlar. Çarpmayı geri almak **bölmektir**.'),
 b('Birlikte: hacim 84 cm^{3}, r = 2, π = 3. Yükseklik kaç?','taban alanı: 3 × 2 × 2 = 12','12 × h = 84','h = 84 ÷ 12 = 7 cm'),
 b('Yarıçap da sorulabilir: hacim 750, h = 10, π = 3.','taban alanı: 750 ÷ 10 = 75','r × r = 75 ÷ 3 = 25','hangi sayının karesi 25? r = 5'),
 b('Çevre verilmişse yarıçap daha kısa yoldan bulunur. Çevre 24, π = 3.','2 × 3 = 6, yani 6 × r = 24','r = 24 ÷ 6 = 4'),
 a('Önce sana ne verildiğine bak. **Çevre** verilmişse 6’ya böl. **Taban alanı** verilmişse 3’e böl, sonra karesini ara. Birim ipucu verir: çevre cm, alan cm².',tablo([['çevre, cm','6’ya böl','r'],['taban alanı, cm²','3’e böl','r × r']],['verilen','π = 3 iken','çıkan'],w=(120,95,75)))],
 q('Hacmi 300 cm^{3}, yarıçapı 5 cm olan silindirin yüksekliği kaç cm’dir? (π yerine 3 alınız.)',['4','10','20'],0,['Hacim çevreye (30) bölünmüş. Taban alanına böl: 3 × 5 × 5.','Hacim 15’e bölünmüş, yarıçapın karesi alınmamış.'],'Evet: taban 75, 300 ÷ 75 = 4.'),
 [a('Her katında 48 lokum olan bir kutuda toplam 144 lokum var. Kaç kat? 144’ün içinde kaç tane 48 var diye bakarsın: 3. Kat yüksekliktir.')],
 q('Hacmi 480 cm^{3}, yarıçapı 4 cm olan silindirin yüksekliği kaç cm’dir? (π yerine 3 alınız.)',['20','10','40'],1,['Hacim çevreye (24) bölünmüş. Taban alanına böl: 3 × 4 × 4.','Hacim 12’ye bölünmüş, yarıçapın karesi alınmamış.'],'Evet: taban 48, 480 ÷ 48 = 10.')),
P(B3_,'Levhayı kıvırıp boru yapmak',[
 a('30 cm’ye 18 cm bir levhayı iki türlü kıvırabilirsin. 30’u sararsan kısa ve geniş, 18’i sararsan uzun ve ince boru olur.',borular()),
 a('Kural: **sarılan kenar çevre**, öbür kenar yükseklik olur.'),
 b('Geniş boru, π = 3:','çevre 30: r = 30 ÷ 6 = 5','yükseklik 18','hacim: 75 × 18 = 1350 cm^{3}'),
 b('İnce boru:','çevre 18: r = 18 ÷ 6 = 3','yükseklik 30','hacim: 27 × 30 = 810 cm^{3}'),
 a('Aynı levha, farklı hacim. Yan yüzleri aynı, 540 cm². Ama içlerine sığan aynı **değil**. Geniş olan daha çok alır, çünkü yarıçapın karesi alınıyor.')],
 q('24 cm’ye 10 cm levhanın 24 cm’lik kenarı sarılıp boru yapılıyor. Hacmi kaç cm^{3} olur? (π yerine 3 alınız.)',['240','1920','480'],2,['24 × 10 levhanın alanı. Hacim için önce yarıçapı bul.','r = 8 alınmış, bu çap. 24’ü 6’ya böl.'],'Evet: r = 4, 48 × 10 = 480.'),
 [a('Kâğıdı gerçekten kıvır. Masaya değen yuvarlak, sardığın kenarın ta kendisi. Ayakta duran kenar yükseklik.'),
  b('Sarılan 12, öbürü 5 ise:','çevre 12, r = 12 ÷ 6 = 2','taban 3 × 2 × 2 = 12','hacim 12 × 5 = 60')],
 q('36 cm’ye 10 cm levhanın 36 cm’lik kenarı sarılıp boru yapılıyor. Hacmi kaç cm^{3} olur? (π yerine 3 alınız.)',['1080','360','4320'],0,['36 × 10 levhanın alanı. Hacim için önce yarıçapı bul.','r = 12 alınmış, bu çap. 36’yı 6’ya böl.'],'Evet: r = 6, 108 × 10 = 1080.')),
P(B3_,'İçi boş boru ve rulo bant',[
 a('Kalın bir borunun içi boştur. Borunun **kendisi** ne kadar yer kaplar? Önce içi doluymuş gibi hesapla, sonra içteki boşluğu çıkar.',boru()),
 b('Dış yarıçap 5, iç yarıçap 2, boy 10, π = 3.','büyük: 75 × 10 = 750','içteki boşluk: 12 × 10 = 120','borunun hacmi: 750 − 120 = 630 cm^{3}'),
 a('Dikkat: önce 5 − 2 = 3 yapıp yarıçapı 3 olan silindir hesaplama. Yarıçaplar değil, **hacimler** çıkarılır.'),
 a('Rulo bant da kalın bir boru gibidir. Bandı açıp düzlersen upuzun, incecik bir kutu olur. Bant aynı bant, **hacmi değişmez**.'),
 b('Dış yarıçap 5, göbeğin yarıçapı 3, bandın eni 5 cm. Bandın hacmi, π = 3:','büyük: 75 × 5 = 375','göbek: 27 × 5 = 135','bant: 375 − 135 = 240 cm^{3}'),
 b('Bandın kalınlığı 0,1 cm ise boyu kaç?','ince kutu: boy × 5 × 0,1 = 240','5 × 0,1 = 0,5','boy: 240 ÷ 0,5 = 480 cm')],
 q('Dış yarıçapı 5, iç yarıçapı 3, boyu 10 cm olan borunun kendi hacmi kaç cm^{3} olur? (π yerine 3 alınız.)',['750','480','120'],1,['İçteki boşluk çıkarılmamış. İç silindiri de hesapla.','Yarıçaplar önce çıkarılmış: 2. Hacimleri ayrı ayrı bul, sonra çıkar.'],'Evet: 750 − 270 = 480.'),
 [a('Simidi düşün. Ortasındaki delik simit değildir. Önce deliksiz koca bir çörek say, sonra deliği çıkar.'),
  b('Dış yarıçap 2, iç yarıçap 1, boy 10:','büyük: 12 × 10 = 120','delik: 3 × 10 = 30','kalan: 90')],
 q('Dış yarıçapı 4, iç yarıçapı 2, boyu 10 cm olan borunun kendi hacmi kaç cm^{3} olur? (π yerine 3 alınız.)',['120','480','360'],2,['Yarıçaplar önce çıkarılmış ya da yalnız boşluk bulunmuş. İki hacmi ayrı bul, çıkar.','İçteki boşluk çıkarılmamış.'],'Evet: 480 − 120 = 360.')),
P(B3_,'Suya taş atınca',[
 a('Dolu bir küvete girince su yükselir. Çünkü sen yer kaplarsın, su yukarı çıkar. Kaba taş atınca da öyle olur.',tas()),
 a('Taş tamamen suya batıyorsa taşın hacmi, **yükselen suyun hacmidir**. Yükselen su da ince bir silindirdir.'),
 b('Birlikte: kabın yarıçapı 10 cm, su 3 cm yükseldi, π = 3.','taban alanı: 3 × 10 × 10 = 300','yükselen: 300 × 3 = 900 cm^{3}','taşın hacmi 900 cm^{3}'),
 a('Kapta baştan ne kadar su olduğu önemli değil. Önemli olan **ne kadar yükseldiği**. Taş sorusunda ilk su yüksekliği verilmişse hesaba katma.'),
 b('Eş 5 taş birlikte 900 cm^{3} yükselttiyse biri kaç cm^{3}?','900 ÷ 5','180 cm^{3}'),
 a('Yağmurda da böyledir. “30 mm yağdı” demek, düz zeminde 30 mm yüksekliğinde su birikti demektir. Suyun hacmi, **zeminin alanı × 30 mm**.'),
 b('5 m’ye 4 m çatıdaki 30 mm yağmur, tabanı 3 m^{2} olan depoya akıyor.','30 mm = 3 cm = 0,03 m','su: 5 × 4 × 0,03 = 0,6 m^{3}','yükselme: 0,6 ÷ 3 = 0,2 m = 20 cm')],
 q('Yarıçapı 5 cm olan kaba bir taş atılınca su 4 cm yükseliyor. Taşın hacmi kaç cm^{3} olur? (π yerine 3 alınız.)',['120','300','75'],1,['Çevre ile çarpılmış. Yükselen su bir silindir: taban alanı × 4.','75, taban alanı. Bir de yükselme miktarı var.'],'Evet: 75 × 4 = 300.'),
 [a('Taş yerine biraz daha su ekleseydin kap yine aynı çizgiye kadar dolabilirdi. Demek ki taş, o eklenen ince su tabakası kadar yer kaplıyor.')],
 q('Yarıçapı 4 cm olan kaba bir taş atılınca su 2 cm yükseliyor. Taşın hacmi kaç cm^{3} olur? (π yerine 3 alınız.)',['48','32','96'],2,['48, taban alanı. Bir de yükselme miktarı var.','3 ile çarpmak unutulmuş. Taban alanı 3 × 4 × 4.'],'Evet: 48 × 2 = 96.')),
P(B3_,'Su kap değiştirince',[
 a('Suyu bardaktan tencereye boşalt. Yüksekliği azalır, ama **su aynı sudur**. Hacmi değişmez.',kaplar()),
 b('Birlikte: r = 4, h = 9 dolu kabı r = 6 olan boş kaba dökelim, π = 3.','suyun hacmi: 48 × 9 = 432','yeni taban: 3 × 6 × 6 = 108','yeni yükseklik: 432 ÷ 108 = 4 cm'),
 b('“Kaç bardak doldurur?” sorusu da bölmedir. Sürahi 1200 cm^{3}, bardak 150 cm^{3} olsun.','1200 ÷ 150','8 bardak'),
 a('Yalnız yarıçapa bakıp “iki kat geniş, yarı yükseklik” deme. Yarıçap 2 katıysa taban 4 katıdır, yükseklik **dörtte bire** iner.')],
 q('r = 2 cm, h = 12 cm dolu bardak, r = 4 cm olan boş kaba dökülüyor. Su kaç cm yükselir? (π yerine 3 alınız.)',['3','6','12'],0,['Yarıçap 2 katı diye yükseklik yarıya bölünmüş. Taban kaç katına çıktı?','Yükseklik aynı kalmaz, yeni kap daha geniş.'],'Evet: 144 cm^{3}, 144 ÷ 48 = 3.'),
 [a('Hamuru düşün. Dar kalıptan çıkarıp geniş tepsiye yay. Hamur aynı hamur, ama incelir. Tepsi 4 kat genişse kalınlık dörtte bir olur.')],
 q('r = 3 cm, h = 8 cm dolu bardak, r = 6 cm olan boş kaba dökülüyor. Su kaç cm yükselir? (π yerine 3 alınız.)',['4','2','8'],1,['Yükseklik yarıya bölünmüş. Taban alanları 27 ve 108, kaç katı?','Yükseklik aynı kalmaz, yeni kap daha geniş.'],'Evet: 216 cm^{3}, 216 ÷ 108 = 2.')),
P(B3_,'Boruyla bağlı iki depo',[
 a('İki depo yan yana, altlarında ince bir boru var. A’da su var, B boş. Boruyu açınca su A’dan B’ye akar.'),
 a('Akış ne zaman durur? İki yanda su **aynı yüksekliğe** gelince. Miktarlar eşit olmaz, yükseklikler eşit olur.',bilesik()),
 a('Yükseklik ortak olunca iki depo tek bir büyük kap gibi davranır. Bu büyük kabın tabanı, iki tabanın **toplamıdır**.'),
 b('A’nın tabanı 12, B’nin tabanı 3 m^{2}. A’da 2 m yüksekliğinde su vardı.','toplam su: 12 × 2 = 24 m^{3}','ortak taban: 12 + 3 = 15 m^{2}','ortak yükseklik: 24 ÷ 15 = 1,6 m'),
 b('B’ye geçen su, şimdi B’de duran sudur.','3 × 1,6 = 4,8 m^{3}','4,8 × 1000 = 4800 litre'),
 a('En sık yanlış, yüksekliği hemen ikiye bölmektir. Bu yalnız iki taban **eşse** doğru çıkar.')],
 q('A’nın tabanı 6 m^{2}, B’nin 2 m^{2}. A’da 4 m su var, B boş. Aradaki boru açılınca su kaç metrede durur?',['2','3','4'],1,['Yükseklik ikiye bölünmüş. Tabanlar eş değil: önce toplam suyu bul.','A’daki su hiç inmemiş gibi. Suyun bir kısmı B’ye geçer.'],'Evet: 24 m^{3} su, ortak taban 8, 24 ÷ 8 = 3.'),
 [a('Leğenin ortasına bir bölme koy, bir yanına su doldur. Bölmeyi kaldırınca su bütün leğene yayılır. Boruyu açmak da bölmeyi kaldırmak gibidir.'),
  b('Tabanlar 3 ve 1, ilk yükseklik 8 olsun.','su: 3 × 8 = 24','bütün leğen: 3 + 1 = 4','yükseklik: 24 ÷ 4 = 6')],
 q('A’nın tabanı 8 m^{2}, B’nin 2 m^{2}. A’da 5 m su var, B boş. Aradaki boru açılınca su kaç metrede durur?',['4','2,5','20'],0,['Yükseklik ikiye bölünmüş. Bu yalnız eş tabanlarda olur.','Su yalnız B’nin tabanına bölünmüş. İki tabanı topla.'],'Evet: 40 m^{3} su, ortak taban 10, 40 ÷ 10 = 4.')),
P(B3_,'Suya dik çubuk sokunca',[
 a('Suya dik bir çubuk soktun, dibe değdi, üst ucu dışarıda kaldı. Su artık yalnız çubuğun **etrafında** durabilir. Suyun tabanı daraldı.',cubuklu()),
 a('Taştan farkı ne? Taş tamamen batar. Çubuğun ise ne kadarının suda kaldığını baştan bilmezsin. O yüzden çubuğa değil, **suya kalan yere** bak.'),
 b('Kap tabanı 300, çubuk tabanı 75 cm^{2}. Kapta 9 cm yüksekliğinde su vardı.','suyun hacmi: 300 × 9 = 2700','suya kalan taban: 300 − 75 = 225','yeni yükseklik: 2700 ÷ 225 = 12 cm'),
 b('Soru “kaç cm **yükselir**” diyorsa bir adım daha var.','yeni yükseklik 12, eskisi 9','12 − 9 = 3 cm yükseldi'),
 a('Sonra denetle: su yüksekliği çubuğun boyundan az mı? Fazla çıkarsa çubuk tamamen batmıştır. O zaman çubuğu taş gibi hesapla.')],
 q('Tabanı 200 cm^{2} olan kapta 6 cm su var. Tabanı 50 cm^{2} olan uzun bir çubuk dik sokuluyor, ucu dışarıda. Suyun yeni yüksekliği kaç cm’dir?',['8','24','6'],0,['Su yalnız çubuğun tabanına bölünmüş. Su çubuğun dışında kalan yerde durur.','Su yer değiştirir. Çubuk yer kaplayınca yükselir.'],'Evet: 1200 ÷ 150 = 8.'),
 [a('Kalabalık bir asansör düşün. İçeri kocaman bir dolap girerse insanlar dolabın çevresine sıkışır. Su da çubuğun çevresine sıkışır, yer daralınca yukarı çıkar.')],
 q('Tabanı 100 cm^{2} olan kapta 12 cm su var. Tabanı 40 cm^{2} olan uzun bir çubuk dik sokuluyor, ucu dışarıda. Suyun yeni yüksekliği kaç cm’dir?',['30','12','20'],2,['Su çubuğun tabanına bölünmüş. Su çubuğun dışındaki 60 cm^{2}’de durur.','Çubuk yer kaplar, su yükselir.'],'Evet: 1200 ÷ 60 = 20.')),
P(B3_,'Eğilen bardaktan dökülen su',[
 a('Ağzına kadar dolu bardağı yavaşça eğ, biraz su dökülsün. Bardak eğik durur ama kalan suyun yüzeyi masa gibi **düz** kalır.',egik1()),
 a('Şimdi bardağı aklında dik çevir, suyu donmuş say. Su yüzeyi eğik görünür: bir yanda ağza değer, öbür yanda aşağıda kalır.',egik2()),
 a('Suyun en alçak olduğu yerden düz bir çizgi çek. Çizginin **altı** hep doludur. **Üstü** ise boyu kısa bir silindirdir.'),
 a('Eğik yüzey bu üst silindiri **iki eş parçaya** böler: biri dolu, biri boş. Boş olan, dökülen sudur.'),
 b('Taban 48 cm^{2}, bardak 12 cm. Su alçak yanda 6 cm’de. Ne kadar döküldü?','üst bölümün boyu: 12 − 6 = 6','üst bölüm: 48 × 6 = 288','yarısı boş: 144 cm^{3} döküldü'),
 b('Kalan suyu istiyorsa bütünden çıkar.','dolu bardak: 48 × 12 = 576','576 − 144 = 432 cm^{3} kaldı'),
 a('Yarılama, su yüzeyi bir yanda **ağza**, öbür yanda **yan duvara** değerken çalışır. Bardak çok eğilir de dibi görünürse bu yolu kullanma.')],
 q('Tabanı 30 cm^{2}, boyu 10 cm dolu bardak eğildi. Su bir yanda ağza değiyor, öbür yanda 6 cm’de. Kaç cm^{3} döküldü?',['120','60','90'],1,['Üst bölümün tamamı alınmış. Yarısı hâlâ dolu.','Alttaki 6 cm’nin yarısı alınmış. Alt bölüm hep dolu, üstteki 4 cm’ye bak.'],'Evet: üst bölüm 30 × 4 = 120, yarısı 60.'),
 [a('Salatalıktan düz bir parça kes. Sonra o parçayı bir kenarından karşı kenarına çapraz kes. Elindeki iki parça eştir. Üst bölümde su ile boşluk da böyle paylaşır.'),
  b('Üst bölümün boyu 2, taban 10 olsun.','üst bölüm: 10 × 2 = 20','dökülen: 20 ÷ 2 = 10')],
 q('Tabanı 20 cm^{2}, boyu 15 cm dolu bardak eğildi. Su bir yanda ağza değiyor, öbür yanda 5 cm’de. Kaç cm^{3} döküldü?',['200','50','100'],2,['Üst bölümün tamamı alınmış. Yarısı hâlâ dolu.','Alttaki 5 cm’nin yarısı alınmış. Üstte kalan 10 cm’ye bak.'],'Evet: üst bölüm 20 × 10 = 200, yarısı 100.')),
P(B3_,'Sabit akan musluk ve grafik',[
 a('Musluğun açıklığı hiç değişmiyorsa her dakika **aynı miktarda** su akar. Soruda “sabit hızla” ya da “hızı değişmeyen” diye geçer.'),
 b('Tabanı 300 cm^{2} olan bölümde su 5 dakikada 20 cm yükseldi. Dakikada kaç cm^{3} giriyor?','giren su: 300 × 20 = 6000','6000 ÷ 5 = 1200 cm^{3}'),
 a('Bu depo iki bölümlü: altı geniş, üstü dar. Musluk aynı akar, ama su dar bölümde **daha çabuk** yükselir.',grafik()),
 a('Grafikte sağa gittikçe zaman geçer, yukarı çıktıkça su yükselir. Çizginin kırıldığı yerde su dar bölüme geçmiştir. Oradan sonra çizgi **dikleşir**.'),
 b('Üst bölüm için grafikten iki şey oku.','süre: 7 − 5 = 2 dakika','boyu: 52 − 20 = 32 cm'),
 b('Üst bölümün tabanını bulalım.','giren su: 2 × 1200 = 2400 cm^{3}','taban: 2400 ÷ 32 = 75 cm^{2}'),
 b('Yarıçapı istenirse geri git, π = 3.','r × r = 75 ÷ 3 = 25','r = 5 cm')],
 q('Tabanı 400 cm^{2} olan depoya sabit hızla su akıyor. Su 6 dakikada 30 cm yükseliyor. Dakikada kaç cm^{3} su giriyor?',['12 000','80','2000'],2,['Bu, 6 dakikada giren su. Bir dakikayı bul.','400, dakikadaki yükselme olan 5’e bölünmüş. Taban, yükseklikle çarpılır.'],'Evet: 400 × 30 = 12 000, 12 000 ÷ 6 = 2000.'),
 [a('Aynı bardakla önce leğene, sonra şişeye su dök. Leğende su zor yükselir, şişede birden yükselir. Döktüğün su aynı, kapların genişliği farklı.'),
  b('Dakikada 60 cm^{3} su aksın.','taban 30 ise: 60 ÷ 30 = 2 cm yükselir','taban 10 ise: 60 ÷ 10 = 6 cm yükselir')],
 q('Dakikada 900 cm^{3} su giriyor. Deponun dar bölümünde taban 100 cm^{2}. Bu bölümde su dakikada kaç cm yükselir?',['9','800','90'],0,['Çıkarılmış. Bir dakikada giren suyu tabana böl.','Bir sıfır fazla. 100 ile neyi çarparsan 900 olur?'],'Evet: 900 ÷ 100 = 9.')),
P(B4_,'Dik piramidi tanıyalım',[
 a('Prizmada altta da üstte de taban vardı. **Piramitte** taban bir tanedir. Yanlardaki üçgenler yukarıda tek bir noktada, **tepede** birleşir.',uclu(piramit)),
 a('Adını yine tabanından alır. Tepe, tabanın ortasının tam üstündeyse **dik piramit** denir. Tabanı kare ise kare dik piramit.'),
 b('Kare piramidi sayalım. Tabanın 4 kenarı var.','yüz: 4 üçgen + 1 taban = 5','köşe: tabanda 4 + tepe 1 = 5','ayrıt: tabanda 4 + tepeye giden 4 = 8'),
 a('Taban n kenarlıysa: yüz n + 1, köşe n + 1, ayrıt 2 × n. Prizmayla karıştırma, burada üst taban yok.',tablo([['prizma','n + 2','2 × n','3 × n'],['piramit','n + 1','n + 1','2 × n']],['','yüz','köşe','ayrıt'],w=(80,70,70,70))),
 b('İskeleti telden yapılıyorsa ayrıtların boyunu topla. Kare piramit: taban kenarı 10, tepeye giden ayrıtlar 15 cm.','tabanda: 4 × 10 = 40','tepeye: 4 × 15 = 60','tel: 100 cm'),
 bs('İki cisim yapıştırılırsa değen yüzün ayrıt ve köşelerini **bir kez** say.',evcik(),'kutu: 12 ayrıt, 8 köşe','çatıdan eklenen: 4 ayrıt, 1 tepe','toplam: 16 ayrıt, 9 köşe')],
 q('Altıgen dik piramidin kaç **köşesi** vardır?',['6','7','12'],1,['Tabandakiler sayılmış. Bir de tepe var.','12, prizmanın köşe sayısı. Piramitte üst taban yok, tek tepe var.'],'Evet: tabanda 6, tepede 1.'),
 [a('Çadır direği dikip iplerini yere çaktığını düşün. Yerdeki kazıklar tabanın köşeleri, direğin ucu tepe. Kazıkları say, bir de ucu ekle.')],
 q('Sekizgen dik piramidin kaç **köşesi** vardır?',['16','8','9'],2,['16, prizmanın köşe sayısı. Piramitte üst taban yok.','Tabandakiler sayılmış. Tepeyi de ekle.'],'Evet: tabanda 8, tepede 1.')),
P(B4_,'Dik üçgende eğik kenarı bulmak',[
 a('Piramidin ve koninin içinde gizli bir **dik üçgen** vardır. Dik üçgenin bir köşesi, duvarla yerin birleştiği köşe gibi diktir, yani 90 derecedir.',dik34(4,3,'?',26)),
 a('Dik köşeyi yapan iki kenara **dik kenar** denir. Karşılarındaki eğik ve en uzun kenara **hipotenüs** denir.'),
 b('Kural: dik kenarların karelerini topla, hipotenüsün karesini bulursun.','3 × 3 = 9 ve 4 × 4 = 16','9 + 16 = 25','karesi 25 olan sayı: 5'),
 a('“Karesi 25 olan sayı” kısaca √{25} yazılır, “karekök 25” diye okunur. √{25} = 5'),
 b('Bazen hipotenüs verilir, dik kenar sorulur. O zaman **çıkar**. Hipotenüs 13, bir dik kenar 5:','kareleri: 169 ve 25','169 − 25 = 144','√{144} = 12'),
 a('Şu üçlüler sık çıkar, görünce tanırsın. Son sayı hep hipotenüstür.',tablo([['3, 4','5'],['6, 8','10'],['9, 12','15'],['5, 12','13'],['8, 15','17']],['dik kenarlar','hipotenüs'],w=(120,110)))],
 q('Dik kenarları 9 ve 12 olan dik üçgenin hipotenüsü kaçtır?',['21','15','3'],1,['Kenarlar toplanmış. Önce karelerini al, sonra topla.','Kenarlar çıkarılmış. Kareleri topla: 81 + 144.'],'Evet: 81 + 144 = 225, √{225} = 15.'),
 [a('Tarlanın köşesinden köşesine çapraz yürürsen, kenarlardan dolaşmaktan kısa sürer. Ama tek bir kenardan uzundur. Hipotenüs hep bu ikisinin arasındadır.'),
  b('Kontrol et: 6 ve 8','6 + 8 = 14, bundan kısa olmalı','8’den uzun olmalı','36 + 64 = 100, √{100} = 10')],
 q('Dik kenarları 8 ve 15 olan dik üçgenin hipotenüsü kaçtır?',['23','7','17'],2,['Kenarlar toplanmış. Karelerini topla: 64 + 225.','Kenarlar çıkarılmış. Karelerini topla.'],'Evet: 64 + 225 = 289, √{289} = 17.')),
P(B4_,'Piramidin iki yüksekliği',[
 a('Piramitte iki ayrı yükseklik vardır. Karışırlarsa sonuç bozulur. Şekilde ikisini de gör.',ikiyuk()),
 a('**Cisim yüksekliği** (h): tepeden tabanın **ortasına** dimdik iner. Piramidin içindedir, dışarıdan göremezsin.'),
 a('**Yan yüz yüksekliği** (y): tepeden taban **kenarının ortasına** iner. Yandaki üçgenin üstünde kayar gibi gider, eğiktir.'),
 a('Bu iki çizgi, tabanın ortasından kenara giden kısa çizgiyle birleşince dik üçgen olur. O kısa çizgi, kare tabanda kenarın **yarısıdır**.'),
 bs('Birlikte: taban kenarı 6, cisim yüksekliği 4. Yan yüz yüksekliği kaç?',ikiyuk('4','?','3',65*4/3),'kenarın yarısı: 6 ÷ 2 = 3','karelerin toplamı: 9 + 16 = 25','√{25} = 5'),
 a('En sık yanlış, 3 yerine 6 yazmaktır. Ortadan kenara giderken kenarın tamamını değil **yarısını** yürürsün. Eğik olan y, h’den hep uzundur.')],
 q('Kare dik piramidin taban kenarı 16, cisim yüksekliği 6 cm. Yan yüz yüksekliği kaç cm’dir?',['14','22','10'],2,['8 ile 6 toplanmış. Karelerini topla, sonra karekök al.','16 ile 6 toplanmış. Kenarın yarısını al, sonra kareleri topla.'],'Evet: 8 × 8 + 6 × 6 = 100, √{100} = 10.'),
 [a('Çadır direği çadırın ortasında dimdik durur: h. Çadırın dışında, kumaşın üstünden kayan yağmur damlası ise eğik yoldan iner: y. Damla daha uzun yol gider.'),
  b('Direk 8, ortadan kenara 6 olsun.','8 × 8 + 6 × 6 = 100','damlanın yolu 10')],
 q('Kare dik piramidin taban kenarı 18, cisim yüksekliği 12 cm. Yan yüz yüksekliği kaç cm’dir?',['15','21','30'],0,['9 ile 12 toplanmış. Karelerini topla, sonra karekök al.','18 ile 12 toplanmış. Kenarın yarısını al, sonra kareleri topla.'],'Evet: 81 + 144 = 225, √{225} = 15.')),
P(B4_,'Piramidin açınımı ve geri hesap',[
 a('Kare piramidi aç: ortada bir kare, dört yanında dört eş üçgen. Üçgenleri yukarı kaldırıp uçlarını birleştirirsen piramit kapanır.',pir_ac()),
 a('Şekilde üçgenlerin boyu 10. Bu, piramidin **yan yüz yüksekliğidir**. Katlayınca eğik durur, dimdik değil. Cisim yüksekliği ondan kısa olur.'),
 b('Bu açınım kare bir kâğıttan kesilse kâğıdın boyu ne olur?','üçgen + kare + üçgen','10 + 12 + 10 = 32'),
 b('Tersi de sorulur: kâğıt 32, ortadaki kare 12. Üçgenin boyu kaç?','32 − 12 = 20','iki üçgen var: 20 ÷ 2 = 10'),
 b('Şimdi cisim yüksekliği. Hipotenüs belli, **çıkaracağız**.','kenarın yarısı: 6','kareleri çıkar: 100 − 36 = 64','√{64} = 8')],
 q('Kare dik piramidin taban kenarı 8, yan yüz yüksekliği 5 cm. Cisim yüksekliği kaç cm’dir?',['13','3','9'],1,['8 ile 5 toplanmış. Kenarın yarısını al, sonra kareleri çıkar.','9, yüksekliğin karesi. Bir de karekökünü al.'],'Evet: 25 − 16 = 9, √{9} = 3.'),
 [a('Merdiveni duvara yasla. Merdiven eğik kenar, yani yan yüz yüksekliği. Merdivenin dibinin duvara uzaklığı, kenarın yarısı. Duvarda ulaştığı yer, cisim yüksekliği.'),
  b('Merdiven 10, dibi duvardan 6 uzakta.','100 − 36 = 64','duvarda 8’e ulaşır')],
 q('Kare dik piramidin taban kenarı 24, yan yüz yüksekliği 13 cm. Cisim yüksekliği kaç cm’dir?',['5','25','1'],0,['25, yüksekliğin karesi. Bir de karekökünü al.','13’ten 12 çıkarılmış. Önce kareler: 169 − 144.'],'Evet: 169 − 144 = 25, √{25} = 5.')),
P(B4_,'Dik koni ve ana doğru',[
 a('Dondurma külahını ters çevir: altı daire, üstü tek bir tepe. Bu cisme **koni** denir. Tepe, dairenin tam ortasının üstündeyse **dik koni** olur.',koniad()),
 a('**Yükseklik** (h) tepeden dairenin merkezine dimdik iner, içeridedir. **Yarıçap** (r) merkezden kenara gider.'),
 a('**Ana doğru** tepeden dairenin kenarına, dıştaki yüzeyin üstünden iner. Eğiktir. Külahın kenarında parmağını kaydırırsan ana doğruyu çizersin.'),
 a('Bu üçü bir dik üçgendir. Dik kenarlar h ile r, hipotenüs **ana doğru**. Kareyle uğraşırken yarıya bölmek yok, yarıçap zaten hazır.'),
 bs('Birlikte: r = 6, h = 8. Ana doğru kaç?',koniad('6','8','?',75,100),'karelerin toplamı: 36 + 64 = 100','√{100} = 10'),
 b('Ters soru: ana doğru 13, r = 5. Yükseklik kaç?','169 − 25 = 144','√{144} = 12')],
 q('r = 9 cm, h = 12 cm olan dik koninin ana doğrusu kaç cm’dir?',['21','15','13'],1,['9 ile 12 toplanmış. Karelerini topla, sonra karekök al.','5 ve 12’nin üçlüsüyle karışmış. Hesapla: 81 + 144.'],'Evet: 81 + 144 = 225, √{225} = 15.'),
 [a('Kum tepeciğini düşün. Tepesinden batırdığın çubuk yere dik iner: h. Tepeden yuvarlanan taş yamaçtan iner: ana doğru. Taşın yolu daha uzundur.')],
 q('r = 3 cm, h = 4 cm olan dik koninin ana doğrusu kaç cm’dir?',['7','25','5'],2,['3 ile 4 toplanmış. Karelerini topla, sonra karekök al.','25, ana doğrunun karesi. Karekökünü al.'],'Evet: 9 + 16 = 25, √{25} = 5.')),
P(B4_,'Koninin açınımı',[
 a('Kâğıt külahı yandan kesip aç. Yan yüz bir **daire dilimi** olur. Altındaki taban da tam bir daire.',koni_ac(4,12,6.6)),
 a('Dilimin iki düz kenarı, külahın tepesinden kenarına iniyordu. Yani dilimin yarıçapı **ana doğrudur**. Koninin yarıçapı değil.'),
 a('Dilimin kıvrık kenarına **yay** denir. Kapanınca yay, tabanın etrafını tam sarar. Yani **yay = tabanın çevresi**.'),
 a('Dilim, tam dairenin ne kadarı? Tam dönüş 360 derecedir. 180° yarısı, 120° üçte biri, 90° çeyreği.',dilimler()),
 b('Birlikte: yarıçapı 12 cm olan **yarım daireden** külah yapalım, π = 3.','tam çember: 2 × 3 × 12 = 72','yay onun yarısı: 36','taban çevresi 36: r = 36 ÷ 6 = 6 cm'),
 b('Açı bildik biri değilse kesir yaz. Dilim 216°, yarıçap 10 olsun.','{{216|360}} = {{3|5}}, ikisini de 72’ye böldük','tam çember: 2 × 3 × 10 = 60','yay: 60’ın {{3|5}}’i = 36','r = 36 ÷ 6 = 6 cm'),
 b('Bu külahın yüksekliği kaç? Ana doğru 10, r = 6.','100 − 36 = 64','√{64} = 8 cm'),
 a('Dikkat: soru bazen kesilip **atılan** dilimin açısını verir. Külah kalan parçadan yapılır. Önce 360’tan çıkar: 144° atıldıysa 216° kalır.')],
 q('Yarıçapı 16 cm olan **çeyrek** daireden külah yapılıyor. Taban yarıçapı kaç cm olur? (π yerine 3 alınız.)',['16','8','4'],2,['16, ana doğru olur. Tabanın çevresi yaya eşittir, önce yayı bul.','Yarısı alınmış. Çeyrek, dörtte birdir.'],'Evet: 96 ÷ 4 = 24, 24 ÷ 6 = 4.'),
 [a('Tam daire yarım daireye inince külahın ağzı da yarıya iner. Çeyreğe inince ağız dörtte bire iner. Dilim ne kadarsa taban yarıçapı, dilimin yarıçapının o kadarıdır.'),
  b('Çeyrek daire, yarıçap 8:','8’in dörtte biri','taban yarıçapı 2')],
 q('Yarıçapı 10 cm olan **yarım** daireden külah yapılıyor. Taban yarıçapı kaç cm olur? (π yerine 3 alınız.)',['5','10','20'],0,['10, ana doğru olur. Yay tam çemberin yarısı: 30 cm.','İki katı alınmış. Yarım dairenin yayı kısadır, taban küçülür.'],'Evet: 60 ÷ 2 = 30, 30 ÷ 6 = 5.')),
P(B4_,'Yüzeyde en kısa yol',[
 a('Bir karınca kutunun dışında A’dan B’ye yürüyecek. Kutunun içinden geçemez. En kısa yolu nasıl buluruz?'),
 a('Yan yüzü **aç, düzle**. Düz kâğıtta en kısa yol cetvelle çizilen **düz çizgidir**.',enkisa()),
 a('B, A’nın tam karşı tarafında ve üst kenardaysa karınca **yarım tur** döner. Yatay yol çevrenin tamamı değil yarısıdır.'),
 b('Birlikte: r = 4, h = 5, π = 3.','çevre: 2 × 3 × 4 = 24, yarısı 12','dik üçgen: 12 ve 5','144 + 25 = 169, √{169} = 13'),
 a('B, A’nın tam üstündeyse ve ip **bir tam tur** dolanıyorsa bu kez yatay yol çevrenin tamamıdır. Kaç tur döndüğüne bak.')],
 q('r = 3, h = 12 cm. A altta, B üstte ve tam karşı tarafta. Yüzeyden en kısa yol kaç cm’dir? (π yerine 3 alınız.)',['15','21','12'],0,['Önce yatay sonra dik gidilmiş: 9 + 12. Çapraz yol daha kısa.','12, dümdüz yukarı çıkış. B karşı tarafta, yarım tur da var.'],'Evet: yarım çevre 9, 81 + 144 = 225, 15.'),
 [a('Kâğıt rulonun üstüne çapraz bir çizgi çiz, sonra ruloyu aç. Kıvrılarak dolanan çizgi, düz kâğıtta dümdüz görünür.')],
 q('r = 2, h = 8 cm. A altta, B üstte ve tam karşı tarafta. Yüzeyden en kısa yol kaç cm’dir? (π yerine 3 alınız.)',['14','10','8'],1,['Önce yatay sonra dik gidilmiş: 6 + 8. Çapraz yol daha kısa.','8, dümdüz yukarı çıkış. Yarım tur da var.'],'Evet: yarım çevre 6, 36 + 64 = 100, 10.')),
P(B5_,'Soruya nereden başlarım?',[
 a('Uzun bir hikâye gelince önce tek şeyi sor: **ne isteniyor?** Yüzey mi, içi mi, kenar mı?',tablo([['doldurmak, su, litre','hacim'],['boya, etiket, kumaş','yüzey alanı'],['tel, çubuk, kenar bandı','ayrıtlar']],['soruda geçen','aradığın'],w=(180,110))),
 b('Sonra verilenleri bu sırayla yokla.','çap mı, yarıçap mı?','birimler aynı mı?','kapağı var mı?','π için ne denmiş?'),
 a('Küçük bir şekil çiz, ölçüleri üstüne yaz. Hikâyedeki fiyat, kutu sayısı, renk gibi işe yaramayanları çizme.'),
 b('“**En az kaç** sefer, kaç kutu?” sorularında sonuç virgüllü çıkarsa **yukarı** tamamla. 100 kova su, 30 kovalık tankla taşınacak.','100 ÷ 30 = 3,3…','3 sefer 90 eder, yetmez','4 sefer gerekir'),
 b('“Hacmi %25 artıyor” derse önce artışı bul, sonra ekle. %25, çeyrek demektir.','40’ın çeyreği: 10','40 + 10 = 50'),
 a('Birden çok kutu karşılaştırılıyorsa önce **şartı sağlamayanı ele**, sonra kalanları istenen şeye göre sırala.')],
 q('“Silindir bir direğin yalnız yanı boyanacak.” Hangisini hesaplarsın?',['Hacmini','Taban alanını','Yan yüz alanını'],2,['Hacim, içine sığanı söyler. Boya dışarıya sürülür.','Taban, alttaki ve üstteki dairedir. Soruda yalnız yanı denmiş.'],'Evet: çevre × yükseklik.'),
 [a('Elini cismin neresine koyacağını düşün. İçine mi daldırıyorsun? Hacim. Dışında mı gezdiriyorsun? Alan. Kenarında mı yürütüyorsun? Ayrıt.')],
 q('“Silindir bir varile kaç litre yağ sığar?” Hangisini hesaplarsın?',['Hacmini','Yüzey alanını','Çevresini'],0,['Yüzey, varilin dışını kaplar. Yağ içeride.','Çevre bir uzunluktur. Litre, içine sığanı ölçer.'],'Evet: taban alanı × yükseklik, sonra litreye çevir.')),
P(B5_,'Hepsi birlikte: boya rulosu',[
 a('Boya rulosu bir silindirdir. Duvarda **bir tam tur** dönünce yan yüzünü duvara basar. İz, açılmış yan yüz kadar bir dikdörtgendir.',rulo2()),
 b('Rulonun çapı 8, boyu 20 cm, π = 3. Bir turda ne kadar boyar?','çevre: 8 × 3 = 24','24 × 20 = 480 cm^{2}'),
 a('Duvar 3 m eninde, 2 m yüksekliğinde. İçinde 60 cm’ye 200 cm bir kapı var, boyanmayacak. Rulo santimetreyle verildi, duvarı da **santimetreye çevir**.'),
 b('Boyanacak alan:','duvar: 300 × 200 = 60 000','kapı: 60 × 200 = 12 000','kalan: 60 000 − 12 000 = 48 000 cm^{2}'),
 b('Rulo kaç tur döner? Bir batırışta 10 tur boyarsa kaç kez batırılır?','48 000 ÷ 480 = 100 tur','100 ÷ 10 = 10 kez'),
 a('Bak, yeni hiçbir şey yoktu. Yan yüz alanı, dikdörtgenin alanı, birim çevirme, bölme. Uzun soru, kısa işlerin art arda dizilmesidir.')],
 q('Çapı 10 cm, boyu 20 cm olan rulo bir tam turda kaç cm^{2} boyar? (π yerine 3 alınız.)',['200','600','1200'],1,['Çap ile boy çarpılmış. Rulo dönünce çevresi kadar yol alır.','10 yarıçap sanılmış. 10 zaten çap, çevre 30.'],'Evet: çevre 30, 30 × 20 = 600.'),
 [a('Rulonun üstüne kâğıt sar, kâğıdı aç, duvara yapıştır. Bir turun izi işte o kâğıttır.'),
  b('Çap 2, boy 5 için:','etrafı: 2 × 3 = 6','6 × 5 = 30 cm^{2}')],
 q('Çapı 5 cm, boyu 10 cm olan rulo bir tam turda kaç cm^{2} boyar? (π yerine 3 alınız.)',['300','50','150'],2,['5 yarıçap sanılmış. 5 zaten çap, çevre 15.','Çap ile boy çarpılmış. Çevreyi kullan.'],'Evet: çevre 15, 15 × 10 = 150.')),
P(B5_,'Hepsi birlikte: aradaki boşluk',[
 a('Bir koliye 6 kavanoz diziliyor: yan yana 3, arka arkaya 2. Kavanozların çapı 10, boyu 12 cm. Kavanozlar birbirine ve koliye değiyor. Boş kalan yer ne kadar?',koli()),
 a('Boşluğun şekli tuhaf, doğrudan hesaplanmaz. Ama **bütünden doluyu çıkarabilirsin**.'),
 b('Bütün: koli.','3 × 10 = 30, 2 × 10 = 20, yükseklik 12','30 × 20 × 12 = 7200 cm^{3}'),
 b('Dolu: kavanozlar, π = 3.','r = 5, bir kavanoz: 75 × 12 = 900','6 kavanoz: 6 × 900 = 5400'),
 b('Boşluk:','7200 − 5400','1800 cm^{3}')],
 q('Kenarı 10 cm olan küp kutuya, çapı 10 ve boyu 10 cm olan silindir mum tam giriyor. Boş yer kaç cm^{3} olur? (π yerine 3 alınız.)',['250','750','1000'],0,['750, mumun hacmi. Kutudan bunu çıkar.','1000, kutunun hacmi. Mumun kapladığı yeri çıkar.'],'Evet: 1000 − 75 × 10 = 1000 − 750 = 250.'),
 [a('Kurabiye hamurunu açıp yuvarlaklar kesiyorsun. Arada kalan hamuru parça parça ölçmezsin. Bütün hamurdan kestiğin yuvarlakları çıkarırsın.'),
  b('Hamur 100, her yuvarlak 20, 4 tane kestin.','yuvarlaklar: 4 × 20 = 80','kalan: 100 − 80 = 20')],
 q('Eni 8, boyu 4, yüksekliği 10 cm kutuya, çapı 4 ve boyu 10 cm olan 2 kavanoz tam giriyor. Boş yer kaç cm^{3} olur? (π yerine 3 alınız.)',['200','80','240'],1,['Yalnız bir kavanoz çıkarılmış. Kutuda iki tane var.','240, iki kavanozun hacmi. Kutudan bunu çıkar.'],'Evet: kutu 320, kavanozlar 2 × 120 = 240, fark 80.')),
]

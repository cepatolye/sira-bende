# "Baştan anlat" derslerinin ortak yardımcıları (metin ve şekil).
import json,math,re
def us(a,b):return f"{a}<tspan font-size='11' dy='-7'>{b}</tspan>"
def T(x,y,s,f=14,c='c-yazi',a='middle'):return f"<text class='{c}' x='{x:g}' y='{y:g}' font-size='{f}' text-anchor='{a}'>{s}</text>"
def R(x,y,w,h,c='c-dolu',r=5):return f"<rect class='{c}' x='{x:g}' y='{y:g}' width='{w:g}' height='{h:g}' rx='{r}'/>"
def L(x,y,X,Y,c='c-cizgi'):return f"<line class='{c}' x1='{x:g}' y1='{y:g}' x2='{X:g}' y2='{Y:g}'/>"
def S(h,*p):return f"<svg viewBox='0 0 320 {h}'>"+''.join(p)+'</svg>'
def a(yaz,sekil=None):return {'yaz':yaz,**({'sekil':sekil} if sekil else {})}
def q(kok,sik,dogru,neden,evet,sekil=None):
    n=list(neden);n.insert(dogru,None);return {'kok':kok,'sik':sik,'dogru':dogru,'neden':n,'evet':evet,**({'sekil':sekil} if sekil else {})}
def p(baslik,adim,soru,yine,soru2):return {'baslik':baslik,'adim':adim,'soru':soru,'yine':yine,'soru2':soru2}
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
def P(bol,*x):return {'bolum':bol,**p(*x)}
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

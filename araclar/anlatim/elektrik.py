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
AR,EK='+','−'
def IS(x,y,s,k=5):
    # işareti çizgiyle çizer; y orta nokta
    return L(round(x-k,1),round(y,1),round(x+k,1),round(y,1))+(L(round(x,1),round(y-k,1),round(x,1),round(y+k,1)) if s=='+' else '')
def yuk(cx,cy,r,p,n,c='c-cizgi'):
    # p artı, n eksi: iki sütunda dizilir
    o=[C(cx,cy,r,c)]
    for m,s,dx in((p,AR,-1),(n,EK,1)):
        k=2 if m>3 else 1
        for i in range(m):
            sa=(m+k-1)//k;o.append(IS(cx+dx*(r*.24+(i%k)*r*.36),cy+(i//k-(sa-1)/2)*r*.42,s,r*.13))
    return ''.join(o)
def cisim(it,h=116,alt=True):
    w=312/len(it);o=[]
    for i,(p,n,ad) in enumerate(it):
        cx=4+(i+.5)*w;o.append(yuk(cx,46,40,p,n,['c-cizgi','c-cizgi','c-cizgi'][i%3]));o.append(T(cx,106,ad,13))
    return S(h,*o)
def sarkac(it):
    # it: (işaret1, işaret2, durum -1 çeker 1 iter 0 düz, yazı)
    w=312/len(it);o=[]
    for i,(s,t,d,y) in enumerate(it):
        cx=4+(i+.5)*w;o.append(L(cx-46,10,cx+46,10));x=[(-18,-18-d*12),(18,18+d*12)]
        if d==-1:x=[(-30,-15),(30,15)]
        for (a0,a1),z,c in zip(x,(s,t),('c-dolu','c-dolu2')):o+=[L(cx+a0,10,cx+a1,64),C(cx+a1,74,12,c if s!=t else 'c-dolu'),T(cx+a1,79.5,z,15)]
        o.append(T(cx,110,y,13))
    return S(116,*o)
def cubuk(x,y,w,isa,ad=None,c='c-dolu2',n=4):
    o=[R(x,y,w,20,c)];o+=[T(x+w*(j+.5)/n,y+15.5,isa,16) for j in range(n)]
    if ad:o.append(T(x+w/2,y-6,ad,12))
    return ''.join(o)
def elek(cx,aci,top='',yap='',ad=None,y=0):
    u=math.radians(aci);o=[R(cx-46,y+50,92,66,'c-cizgi'),C(cx,y+24,10,'c-dolu'),L(cx,y+34,cx,y+66,'c-cizgi')]
    for s in(-1,1):
        X,Y_=cx+s*max(34*math.sin(u),1.5),y+66+34*math.cos(u);o.append(L(round(cx,1),y+66,round(X,1),round(Y_,1),'c-vurgu'))
        if yap:o.append(T(X+s*9,Y_+2,yap,16))
    if top:o.append(T(cx,y+29.5,top,15))
    if ad:
        for j,s in enumerate(ad.split('|')):o.append(T(cx,y+133+j*15,s,12))
    return ''.join(o)
def etki(c1='−',yk='+',uz='−',ad=None,alt='nötr küre'):
    o=[cubuk(10,46,120,c1,'yüklü çubuk'),C(220,56,38,'c-cizgi')]
    for y in(38,56,74):o+=[IS(196 if y!=56 else 191,y,yk),IS(244 if y!=56 else 249,y,uz)]
    o.append(T(220,112,alt,12));return S(118,*o)
def ikikure():
    o=[cubuk(8,46,96,'−','− yüklü çubuk',n=4),C(170,56,32,'c-dolu'),C(234,56,32,'c-dolu3'),T(170,61,'K',15),T(234,61,'L',15),L(170,88,170,116),L(234,88,234,116),L(140,116,264,116),T(202,134,'yalıtkan ayaklar',12)]
    return S(140,*o)
def toprak():
    def g(cx,s,yon,al):
        o=[C(cx,38,26,'c-cizgi'),IS(cx-9,30,s),IS(cx+9,30,s),IS(cx,48,s),L(cx,64,cx,112),L(cx-18,112,cx+18,112),L(cx-11,118,cx+11,118),L(cx-5,124,cx+5,124)]
        o.append(OK(cx+16,72,cx+16,104) if yon else OK(cx+16,104,cx+16,72));o.append(T(cx+26,92,'elektron',12,a='start'));o.append(T(cx,144,al,12));return ''.join(o)
    return S(150,g(76,EK,1,'− yüklü: elektron verir'),g(236,AR,0,'+ yüklü: elektron alır'))
def prz():
    return TB([['Güvenli','Tehlikeli'],['kuru elle fişe dokunmak','ıslak elle dokunmak'],['fişi gövdesinden çekmek','kablosundan çekmek'],['topraklı priz','çatlak, açık kablo'],['tek prize tek ağır alet','çok fişli üst üste priz']],(156,152),12,28)
B1_,B2_,B3_,B4_,B5_='Elektrik yükleri','Cisimler nasıl yüklenir?','Elektroskop ve topraklama','Elektrik enerjisi neye dönüşür?','Üretim, tasarruf, güvenlik'
parca=[
P(B1_,'Kazaktan gelen çıtırtı',[
 a('Kuru bir kış günü yün kazağını çıkarırken çıtırtı duyarsın, saçların havaya kalkar.'),
 a('Plastik tarağı saçına sürtüp küçük kâğıt parçalarına yaklaştır. Kâğıtlar tarağa doğru sıçrar.',S(96,R(30,16,150,16,'c-dolu2'),*[L(40+i*10,32,40+i*10,44) for i in range(14)],*[R(x,y,12,7,'c-dolu',1) for x,y in((60,80),(92,74),(118,82),(146,76),(80,64),(130,62))],OK(200,82,200,52),T(212,70,'kâğıtlar tarağa',12,a='start'),T(212,85,'çekilir',12,a='start'))),
 a('Tarak, sürtmeden önce bunu yapmıyordu. Sürtününce **elektriklendi**, yani **yük** kazandı.'),
 a('Bu derste önce yükün ne olduğunu, sonra elektrik enerjisinin evde ne işe yaradığını göreceğiz.')],
 q('Tarak kâğıtları neden çekmeye başladı?',['Isındığı için','Sürtününce elektriklendiği için','Ağırlaştığı için'],1,['Sıcak bir kaşık kâğıtları çekmez. Neden ısı değil.','Tarağın ağırlığı kâğıtları çekmeye yetmez, zaten değişmedi.'],'Evet: sürtünme tarağı yüklü hâle getirdi.'),
 [a('Balonu yün kazağına sürtüp duvara değdir. Balon düşmeden durur. Sürtmeden denersen kayıp düşer. Fark, sürtünmeyle gelen yük.')],
 q('Hangi olay elektriklenmeyle ilgilidir?',['Buzun erimesi','Taşın suda batması','Sürtülen balonun duvara tutunması'],2,['Erime ısı ile ilgilidir.','Batma yoğunlukla ilgilidir.'],'Evet: balon sürtünerek yüklenmiştir.')),
P(B1_,'İki tür yük: artı ve eksi',[
 a('Her madde **atom** denen çok küçük taneciklerden oluşur. Atomun içinde de daha küçük parçalar vardır.'),
 a('**Proton**: atomun ortasındaki çekirdektedir, yükü **artıdır (+)**.'),
 a('**Elektron**: çekirdeğin çevresindedir, yükü **eksidir (−)**.',S(130,"<circle class='c-ince' cx='110' cy='64' r='52'/>",C(110,64,18,'c-dolu2'),T(104,60,'+',14),T(117,60,'+',14),T(110,76,'+',14),*[C(110+52*math.cos(t),64+52*math.sin(t),9) for t in(.4,2.5,4.6)],*[T(110+52*math.cos(t),69+52*math.sin(t),'−',15) for t in(.4,2.5,4.6)],T(182,42,'elektron (−)',13,a='start'),T(182,64,'çekirdekte proton (+)',12,a='start'),T(182,96,'ölçekli değildir',12,a='start'))),
 a('Çok önemli: Cisimler elektriklenirken **yalnız elektronlar** yer değiştirir. Protonlar çekirdekte sıkıca durur, bir cisimden ötekine geçmez.'),
 b('Aklında kalsın:','proton: +, yerinde durur','elektron: −, geçebilir')],
 q('Sürtünme sırasında bir cisimden ötekine ne geçer?',['Elektron','Proton','Çekirdek'],0,['Proton çekirdektedir, yerinden ayrılmaz.','Çekirdek atomun merkezidir, taşınmaz.'],'Evet: yalnız elektronlar geçer.'),
 [a('Atomu bir ev gibi düşün. Protonlar evin duvarı, elektronlar evden çıkabilen kişiler. Eve giren çıkan hep elektrondur.')],
 q('Protonun yükü hangisidir?',['Eksi','Artı','Yüksüz'],1,['Eksi yüklü olan elektrondur.','Protonun bir yükü vardır.'],'Evet: proton artı, elektron eksi.')),
P(B1_,'Say ve karar ver: nötr mü, yüklü mü?',[
 a('Bir cisimde artı ve eksi yükleri sayıp karşılaştırırız.',cisim([(3,3,'eşit: nötr'),(4,2,'+ fazla'),(2,4,'− fazla')])),
 a('Artı ile eksi sayısı **eşitse** cisim **nötrdür**. Dikkat: Nötr, “içinde yük yok” demek değildir. Yük var ama dengede.'),
 a('Artı fazlaysa cisim **pozitif (+) yüklüdür**. Bu, cisim **elektron kaybetmiş** demektir.'),
 a('Eksi fazlaysa cisim **negatif (−) yüklüdür**. Bu, cisim **elektron kazanmış** demektir.'),
 b('Birlikte: 10 protonu, 7 elektronu olan cisim.','+ : 10, − : 7','+ daha fazla: 10 − 7 = 3','Cisim pozitif yüklü','3 elektron kaybetmiş')],
 q('8 protonu ve 11 elektronu olan cisim nasıldır?',['Pozitif yüklü','Nötr','Negatif yüklü'],2,['Pozitif olması için proton sayısı daha büyük olmalıydı.','Nötr olması için sayılar eşit olmalıydı.'],'Evet: 3 elektron fazla, cisim negatif.'),
 [a('Halat çekme oyunu gibi: Bir yanda artılar, öbür yanda eksiler var. Sayılar eşitse berabere, yani nötr. Hangisi çoksa cisim onun adını alır.')],
 q('Nötr bir cisim için hangisi doğrudur?',['Artı ve eksi yük sayısı eşittir','İçinde hiç yük yoktur','Yalnız artı yükü vardır'],0,['Nötr cismin içinde de proton ve elektron bulunur.','Yalnız artı olsa cisim pozitif yüklü olurdu.'],'Evet: yük var ama dengede.')),
P(B1_,'Aynılar iter, zıtlar çeker',[
 a('İki küçük topu iple yan yana asalım ve yükleyelim.',sarkac([('+','+',1,'iter'),('−','−',1,'iter'),('+','−',-1,'çeker')])),
 a('**Aynı** cins yükler birbirini **iter**: + ile +, − ile −.'),
 a('**Zıt** cins yükler birbirini **çeker**: + ile −.'),
 b('Birlikte: K topu +. K, L’yi itiyor. L, M’yi çekiyor. M de yüklü.','K +, itiyor: L de +','L +, çekiyor: M ters, yani −'),
 a('Uyarı: Yüklü bir cisim **nötr** bir cismi de çeker; tarağın kâğıdı çekmesi gibi. Bu yüzden “çekiyorsa zıt yüklüdür” demek için ikisinin de yüklü olduğunu bilmelisin.'),
 a('**İtme** ise kesin kanıttır: Birbirini itiyorlarsa ikisi de yüklüdür ve yükleri aynı cinstir.')],
 q('Negatif yüklü bir balon, yüklü bir çubuğu itiyor. Çubuğun yükü nedir?',['Artı','Eksi','Çubuk nötrdür'],1,['Artı olsaydı çekerdi. Burada itme var.','Nötr cisim itilmez.'],'Evet: itiyorsa aynı cins, yani eksi.'),
 [a('Mıknatısı hatırla: aynı uçlar iter, farklı uçlar çeker. Yüklerde de kural buna benzer; yalnız burada uç değil, artı ve eksi var.')],
 q('Hangi ikili birbirini çeker?',['+ ile +','− ile −','+ ile −'],2,['İkisi de artı: aynı cins, iterler.','İkisi de eksi: aynı cins, iterler.'],'Evet: zıt yükler çeker.')),
P(B2_,'Birinci yol: sürtünme ile',[
 a('İki nötr cismi birbirine sürtersek birinden ötekine **elektron** geçer.'),
 a('Elektron **veren** cisim pozitif, **alan** cisim negatif olur. İkisi **zıt** cins yüklenir.',cisim([(3,2,'veren: +'),(3,4,'alan: −')])),
 b('Birlikte say. İkisi de başta 3 artı, 3 eksi. 1 elektron geçti.','Veren: 3 artı, 2 eksi','Alan: 3 artı, 4 eksi','Kaç elektron verildiyse o kadar alındı'),
 a('Kitaplarda hep geçen iki örnek var. Hangisinin elektron aldığını tablodan öğren.',TB([['Sürtülenler','Elektron veren (+)','Elektron alan (−)'],['cam ile ipek','cam','ipek'],['ebonit ile yün','yün','ebonit']],(94,112,106),12)),
 a('**Ebonit**, sert ve siyah bir plastik gibidir. Aynı şekilde yüne ya da saça sürtülen plastik balon da negatif yüklenir.'),
 a('Dikkat: “Cam artı yük kazandı” demek yanlıştır. Cam **eksi yük kaybetti**, bu yüzden artısı fazla kaldı.')],
 q('Cam çubuk ipeğe sürtülünce ne olur?',['Cam elektron verir, + yüklenir','Cam proton alır, + yüklenir','Cam ve ipek − yüklenir'],0,['Proton yerinden ayrılmaz. Cam artıyı almadı, eksiyi verdi.','Sürtünmede ikisi aynı cins yüklenmez; biri verir, öteki alır.'],'Evet: ipek de o elektronları alıp − olur.'),
 [a('İki kişinin cebinde eşit para ve borç olduğunu düşün. Biri borcunu ötekine verirse kendisi artıya geçer, öteki eksiye. Eksi yük, borç gibidir.')],
 q('Ebonit çubuk yüne sürtülüyor. Yünün yükü ne olur?',['Negatif','Pozitif','Nötr kalır'],1,['Negatif olan elektron alandır; burada ebonit alır.','Yün elektron verdi; dengesi bozuldu.'],'Evet: yün elektron verir, + olur.')),
P(B2_,'İkinci yol: dokunma ile',[
 a('Yüklü bir küreyi nötr bir küreye **dokundurursak** yük paylaşılır.'),
 a('Dokunduktan sonra ikisi de **aynı cins** yüklenir.',S(130,yuk(50,42,30,0,4),yuk(120,42,30,0,0),T(50,92,'− yüklü',12),T(120,92,'nötr',12),OK(162,42,188,42),C(226,42,26,'c-cizgi'),C(284,42,26,'c-cizgi'),IS(217,42,'−'),IS(235,42,'−'),IS(275,42,'−'),IS(293,42,'−'),T(255,92,'ikisi de −',12),T(160,120,'yalnız fazla olan yükler çizildi',12))),
 a('Küreler **özdeşse** (aynı büyüklükte, aynı maddeden) toplam yükü **eşit** paylaşırlar.'),
 b('Özdeş küreler: biri +8, öteki −2.','Önce topla: +8 ile −2 birleşir, +6 kalır','İkiye böl: 6 ÷ 2 = 3','Her biri +3 olur'),
 a('Yüklerin büyüklüğü eşit ve cinsleri zıtsa, örneğin +5 ile −5, birbirini dengeler; ikisi de nötr olur.')],
 q('Yükü −10 olan küre, özdeşi nötr küreye dokundurulup ayrılıyor. Her birinin yükü ne olur?',['−10','+5','−5'],2,['Yük çoğalmaz; −10 iki küreye paylaşılır.','İşaret değişmez; paylaşılan yük eksidir.'],'Evet: −10 ikiye bölündü.'),
 [a('Bir sürahi suyu boş bir eş sürahiyle paylaşırsan ikisinde de yarım kalır. Su çoğalmaz, yalnız paylaşılır.')],
 q('Pozitif yüklü küre nötr bir küreye dokundurulursa nötr olan nasıl yüklenir?',['Pozitif','Negatif','Yine nötr kalır'],0,['Dokunmada zıt değil, aynı cins yük oluşur.','Yük paylaşılır; nötr küre artık yüklüdür.'],'Evet: dokunmada ikisi aynı cins olur.')),
P(B2_,'Üçüncü yol: etki ile',[
 a('Bu kez **dokundurmuyoruz**, yalnız yaklaştırıyoruz. Negatif çubuğu nötr bir metal küreye yaklaştıralım.',etki()),
 a('Çubuktaki eksiler küredeki elektronları **iter**. Elektronlar kürenin uzak tarafına kaçar. Yakın tarafta artı fazla kalır.'),
 a('Kürenin toplam yükü değişmedi, hâlâ nötr. Yalnız yükler **ayrıldı**. Çubuk uzaklaşınca eski hâline döner.'),
 b('Yaklaşan cisim + olsaydı:','Elektronları çekerdi','Yakın taraf −, uzak taraf + olurdu','Kural: yakın taraf hep zıt'),
 a('Kâğıdın tarağa çekilmesi de buna benzer: yakın taraf zıt yüklü olduğu için çekilir.'),
 a('İki küre birbirine değerken çubuk yaklaştırılıp küreler **çubuk yakındayken** ayrılırsa, yakındaki çubuğa zıt, uzaktaki çubukla aynı cins yüklü kalır.')],
 q('+ yüklü çubuk nötr metal küreye yaklaştırılıyor. Kürenin çubuğa yakın tarafı nasıl olur?',['+ yüklü','− yüklü','Hiç yük kalmaz'],1,['Aynı cins yük yakında toplanmaz.','Yükler kaybolmaz, yalnız yer değiştirir.'],'Evet: elektronlar + çubuğa doğru toplanır.'),
 [a('Sınıfta sevmediğin bir ses arkadan gelirse öne kaçarsın. Kişi sayısı değişmez, yalnız yerler değişir. Elektronlar da böyle yer değiştirir.')],
 q('Etki ile elektriklenmede cisimler nasıldır?',['Birbirine sürtülür','Birbirine dokunur','Birbirine yalnız yaklaştırılır'],2,['Sürtmek birinci yoldu.','Dokunmak ikinci yoldu.'],'Evet: dokunma yok, yalnız yaklaştırma var.')),
P(B3_,'Elektroskop: yük var mı?',[
 a('**Elektroskop**, bir cismin yüklü olup olmadığını anlamaya yarayan alettir. Üstte metal **topuz**, altta iki ince metal **yaprak** vardır.',S(150,elek(110,0,ad='nötr: yapraklar kapalı'),T(132,28,'topuz',12,a='start'),L(114,92,166,92,'c-ince'),T(170,96,'yapraklar',12,a='start'))),
 a('Yüklü bir cismi topuza dokundurursak yük yapraklara da yayılır. İki yaprak **aynı** cins yüklenir.'),
 a('Aynı cins yükler birbirini iter. Bu yüzden yapraklar **açılır**.',S(152,elek(80,24,'−','−','az yük: az açık'),elek(236,50,'−','−','çok yük: çok açık'))),
 b('Okuması:','Kapalı: elektroskop nötr','Açık: elektroskop yüklü','Çok açık: yükü daha fazla'),
 a('Dikkat: Açık yapraklar yükün **cinsini söylemez**. Artıyla da eksiyle de aynı biçimde açılır.')],
 q('Elektroskobun yaprakları açık duruyor. Kesin olarak ne söylenir?',['Elektroskop yüklüdür','Yükü artıdır','Yükü eksidir'],0,['Artı yükle de eksi yükle de açılır; cinsini bu görüntüden bilemeyiz.','Eksi yükle de artı yükle de açılır; cinsini bu görüntüden bilemeyiz.'],'Evet: açıksa yük var, cinsi belli değil.'),
 [a('Birbirine küsmüş iki kişi yan yana durmaz, uzaklaşır. Aynı cins yüklenen yapraklar da birbirinden uzaklaşır.')],
 q('Yapraklar neden açılır?',['Isınıp genleştikleri için','Aynı cins yüklenip birbirini ittikleri için','Zıt yüklenip çekiştikleri için'],1,['Burada ısı yok, yük var.','Zıt yükler çekerdi; yapraklar kapanırdı.'],'Evet: aynı cins yükler iter.')),
P(B3_,'Elektroskop: yükün cinsi ne?',[
 a('Cinsi bulmak için yükünü **bildiğimiz** bir elektroskop gerekir. Negatif yüklü bir elektroskop alalım, yüklü bir çubuğu **dokundurmadan** yaklaştıralım.'),
 a('**− çubuk yaklaşırsa** topuzdaki elektronları aşağı iter. Yapraklarda eksi artar, yapraklar **daha çok açılır**.',S(176,elek(80,26,'','−','önce',26),elek(236,54,'','−','− çubuk yaklaşınca',26),cubuk(186,6,100,'−'))),
 a('**+ çubuk yaklaşırsa** elektronları yukarı, topuza çeker. Yapraklarda eksi azalır, yapraklar **biraz kapanır**.',S(176,elek(80,40,'','−','önce',26),elek(236,14,'','−','+ çubuk yaklaşınca',26),cubuk(186,6,100,'+'))),
 b('Kural, yüklü çubuklar için:','Açıklık arttı: aynı cins','Açıklık azaldı: zıt cins'),
 a('Nötr bir elektroskoba yüklü cisim yaklaştırılırsa yapraklar açılır, uzaklaştırılınca yeniden kapanır. Bu, etki ile elektriklenmedir.')],
 q('+ yüklü elektroskoba yaklaştırılan yüklü çubuk yaprakları daha çok açıyor. Çubuğun yükü nedir?',['Eksi','Bilinemez','Artı'],2,['Eksi olsaydı yapraklar kapanmaya başlardı.','Elektroskobun yükü verilmiş; değişime bakarak bulunur.'],'Evet: açıklık arttı, aynı cins.'),
 [a('Aynı cins gelince yaprakların yükü güçlenir, zıt cins gelince zayıflar. Yalnız “arttı mı, azaldı mı” diye bak.',TB([['Elektroskop','Çubuk','Yapraklar'],['−','−','daha açık'],['−','+','daha kapalı'],['+','+','daha açık'],['+','−','daha kapalı']],(100,80,120)))],
 q('− yüklü elektroskoba + yüklü çubuk yaklaştırılırsa yapraklar ne yapar?',['Biraz kapanır','Daha çok açılır','Hiç değişmez'],0,['Daha çok açılması için aynı cins gerekirdi.','Çubuk yüklü; yapraklardaki yükü etkiler.'],'Evet: zıt cins yaklaşınca açıklık azalır.')),
P(B3_,'Topraklama: fazla yükü boşaltmak',[
 a('Yüklü bir cismi iletken bir telle toprağa bağlarsak cisim nötrleşir. Buna **topraklama** denir.'),
 a('Dünya o kadar büyüktür ki elektron alsa da verse de durumu değişmez.',toprak()),
 a('**Negatif** cisim fazla elektronlarını **toprağa verir**. **Pozitif** cisim eksik elektronlarını **topraktan alır**.'),
 a('Sık yapılan yanlış: “Pozitif cisim artılarını toprağa verir.” Hayır, artılar hareket etmez. Hareket eden hep elektrondur.'),
 b('Birlikte: + yüklü metal küre toprağa bağlandı.','Artısı fazla, elektronu eksik','Topraktan elektron gelir','Artı ile eksi eşitlenir: nötr')],
 q('Negatif yüklü küre topraklanınca ne olur?',['Topraktan küreye proton geçer','Küreden toprağa elektron geçer','Topraktan küreye elektron geçer'],1,['Protonlar bir cisimden ötekine geçmez.','Kürede zaten elektron fazlası var, almasına gerek yok.'],'Evet: fazla elektronlar toprağa akar.'),
 [a('Dünyayı bir deniz gibi düşün. Dolu bardağı denize boşaltırsın ya da boş bardağı denizden doldurursun. Denizin seviyesi değişmiş görünmez.')],
 q('Topraklanan yüklü küre sonunda nasıl olur?',['Daha çok yüklü','Toprakla zıt yüklü','Nötr'],2,['Topraklama yükü artırmaz, dengeler.','Yük dengelendiği için cismin fazlası kalmaz.'],'Evet: artı ile eksi eşitlenir.')),
P(B3_,'Yıldırım, paratoner ve tanker',[
 a('Bulutlar hareket ederken yüklenir. Bulut ile yer arasında büyük bir yük akışı olursa buna **yıldırım** denir. Bulutlar arasında ya da bulutun içinde olursa **şimşektir**.'),
 a('**Paratoner (yıldırımsavar)**, binanın en üstündeki sivri metal çubuktur. Yıldırımın yükünü bir iletkenle toprağa aktarır.',S(140,R(110,60,80,66,'c-dolu'),L(150,60,150,30,'c-vurgu'),L(150,60,196,60,'c-vurgu'),L(196,60,196,132,'c-vurgu'),L(40,126,290,126),T(160,30,'paratoner',12,a='start'),T(204,96,'iletken tel',12,a='start'),T(204,111,'toprağa gider',12,a='start'),T(150,98,'bina',13))),
 a('Yakıt tankerleri yolda sürtünmeyle yüklenir. Kıvılcım çıkarsa yakıt tutuşabilir. Yere değen metal zincir ya da topraklama kablosu yükü toprağa boşaltır.'),
 a('Evdeki **topraklı prizler** de aynı işi görür: aletin gövdesine kaçan akımı toprağa yönlendirir.'),
 b('Yıldırımlı havada:','Tek ağacın altına girme','Açık alanda, denizde kalma','Kapalı bir binaya ya da arabaya gir')],
 q('Paratonerin görevi nedir?',['Yıldırımın yükünü toprağa aktarmak','Yıldırımı tamamen önlemek','Elektrik üretmek'],0,['Yıldırım yine düşebilir; paratoner onu zararsız yoldan indirir.','Paratoner elektrik üretmez, yükü iletir.'],'Evet: binayı topraklama ile korur.'),
 [a('Çatıdaki yağmur oluğu yağmuru durdurmaz ama suyu duvara zarar vermeden yere indirir. Paratoner de yıldırım için böyledir.')],
 q('Tankerin yere değen zinciri ne işe yarar?',['Tankeri yavaşlatır','Biriken yükü toprağa aktarır','Tankeri dengede tutar'],1,['Zincir fren değildir.','İnce bir zincir koca tankeri dengeleyemez.'],'Evet: topraklama yapar, kıvılcımı önler.')),
P(B4_,'Elektrik ısıya dönüşür',[
 a('Şimdi prizdeki elektriğe geçiyoruz. Elektrik enerjisi bir alete girince başka bir enerjiye **dönüşür**.'),
 a('Ütü, elektrik sobası, fırın, tost makinesi, su ısıtıcısı ve saç kurutma makinesinde elektrik **ısıya** dönüşür.',ZN(['elektrik|enerjisi','direnç teli','ısı|enerjisi'])),
 a('Bu işi içerideki **direnç teli** yapar. **Direnç**, elektrik akımına gösterilen zorluktur. Akım bu telden geçerken tel ısınır.'),
 a('Deneyelim: iki kapta eşit su, aynı direnç teli, aynı süre. Yalnız **pil sayısı** farklı. Çok pilli kaptaki su daha çok ısındı.',TB([['Pil sayısı','İlk','Son'],['1','20 °C','22 °C'],['2','20 °C','28 °C']],(110,80,80))),
 a('Bilerek değiştirdiğimiz pil sayısı **bağımsız değişkendir**. Ölçtüğümüz sıcaklık artışı **bağımlı değişkendir**. Aynı tuttuğumuz su miktarı, ilk sıcaklık, tel ve süre **kontrol edilen değişkenlerdir**.'),
 a('**Sigorta** da ısıdan yararlanır. Eriyen telli sigortada akım çok artarsa ince tel erir ve akımı keser. Böylece ev ve alet korunur.'),
 b('Birlikte: su ısıtıcısı.','Giren: elektrik enerjisi','Dönüşen yer: direnç','Çıkan: ısı enerjisi, su ısınır')],
 q('Hangi alette elektrik enerjisi asıl olarak ısıya dönüşür?',['Vantilatör','Çamaşır makinesinin motoru','Ütü'],2,['Vantilatörün asıl işi pervaneyi döndürmek.','Motor hareket üretir.'],'Evet: ütünün tabanı direnç teliyle ısınır.'),
 [a('Ellerini hızla birbirine sürtersen ısınırlar. Elektronlar da telde ilerlerken zorlanır ve teli ısıtır.')],
 q('Sigortanın görevi nedir?',['Akım aşırı artınca devreyi kesmek','Elektriği depolamak','Işık vermek'],0,['Elektriği depolayan araç bataryadır.','Işık veren ampuldür.'],'Evet: aşırı akımda evi ve aletleri korur.')),
P(B4_,'Elektrik ışığa dönüşür',[
 a('Ampul, floresan lamba ve LED’de elektrik enerjisi **ışığa** dönüşür. Ama hepsi enerjiyi aynı iyi kullanmaz.'),
 a('Eski tip telli (akkor) ampulde ince bir tel ısınıp parlar. Enerjinin çoğu ışığa değil, **ısıya** gider.'),
 a('**LED lamba** aynı ışığı çok daha az enerjiyle verir. Yaklaşık değerlere bak.',TB([['Aynı parlaklıkta','1 saniyede harcanan'],['akkor ampul','60 birim'],['LED lamba','9 birim']],(150,150))),
 b('Okuyalım:','Verilen ışık aynı','60 ile 9’u karşılaştır','LED çok daha az harcıyor: tasarruf')],
 q('Akkor ampul yanınca neden elini yakacak kadar ısınır?',['İçinde ateş olduğu için','Enerjinin çoğu ısıya dönüştüğü için','Güneş ışığını topladığı için'],1,['Ampulün içinde alev yoktur, parlayan teldir.','Ampul gece de ısınır; Güneş’le ilgisi yok.'],'Evet: ışık için verilen enerjinin çoğu ısı olur.'),
 [a('İki işçi aynı duvarı örüyor. Biri 9 tabak, öteki 60 tabak yemekle. Aynı işi az yemekle yapan daha verimlidir. LED de öyle.')],
 q('Aynı ışığı daha az elektrikle veren hangisidir?',['Akkor ampul','İkisi de aynı','LED lamba'],2,['Akkor ampulde enerjinin çoğu ısıya gider.','Tablodaki sayılar farklı: 60 ve 9.'],'Evet: LED daha verimlidir.')),
P(B4_,'Elektrik harekete dönüşür',[
 a('Vantilatör, mikser, çamaşır makinesi, matkap, asansör ve elektrikli otomobilde **elektrik motoru** vardır.'),
 a('Elektrik motoru, elektrik enerjisini **hareket enerjisine** dönüştürür.',ZN(['elektrik|enerjisi','elektrik|motoru','hareket|enerjisi'])),
 a('Bazı aletler birden çok dönüşüm yapar. Saç kurutma makinesinin direnci ısıtır, motoru havayı üfler.',TB([['Alet','Asıl dönüşüm'],['ütü, ısıtıcı','elektrik → ısı'],['lamba','elektrik → ışık'],['mikser, vantilatör','elektrik → hareket'],['saç kurutma','elektrik → ısı ve hareket']],(130,170),12)),
 b('Karar vermek için sor:','Bu aleti ne için kullanıyorum?','Isınsın diye mi, aydınlatsın diye mi?','Dönsün, hareket etsin diye mi?')],
 q('Elektrik motoru hangi dönüşümü yapar?',['Elektrikten harekete','Hareketten elektriğe','Elektrikten ışığa'],0,['Bu, elektrik üreten jeneratörün işidir; motorun tersi.','Işık veren lambadır.'],'Evet: motora elektrik girer, hareket çıkar.'),
 [a('Oyuncak arabaya pil tak, düğmeye bas: tekerlek döner. Giren elektrik, çıkan harekettir. İçindeki küçük parça elektrik motorudur.')],
 q('Hangisinde elektrik hem ısıya hem harekete dönüştürülür?',['Masa lambası','Saç kurutma makinesi','Ütü'],1,['Lambada amaç ışıktır, dönen parça yoktur.','Ütü yalnız ısıtır, motoru yoktur.'],'Evet: hem ısıtır hem hava üfler.')),
P(B5_,'Elektrik nasıl üretilir?',[
 a('Elektrik hazır bulunmaz, başka bir enerjiden üretilir. Üretildiği yere **elektrik santrali** denir.'),
 a('Santrallerin çoğunda iki parça vardır: **Türbin** su, buhar ya da rüzgârla dönen büyük çarktır. **Jeneratör** bu dönmeyi elektriğe çevirir.',ZN(['su, buhar|ya da rüzgâr','türbin|döner','jeneratör|elektrik'],44)),
 a('Jeneratör, motorun tersidir: **hareket** girer, **elektrik** çıkar.'),
 b('Baraj (hidroelektrik santral) örneği:','Yüksekte su: çekim potansiyel enerjisi','Su akar: hareket enerjisi','Türbin ve jeneratör: elektrik'),
 b('Kömürle çalışan termik santral örneği:','Kömür yanar: ısı çıkar','Su buhar olur, türbini döndürür','Jeneratör: elektrik'),
 a('Güneş panellerinde türbin yoktur. Panel, ışığı **doğrudan** elektriğe çevirir.')],
 q('Jeneratörün yaptığı dönüşüm hangisidir?',['Elektrikten harekete','Işıktan ısıya','Hareketten elektriğe'],2,['Bu, elektrik motorunun işidir.','Jeneratörün içinde dönen parçalar vardır; ışıkla ilgisi yok.'],'Evet: dönme hareketi elektriğe dönüşür.'),
 [a('Bisikletin tekerleğine bağlı küçük lambayı düşün: pedal çevirince lamba yanar, durunca söner. Dönme hareketi elektriğe dönüşmüştür.')],
 q('Hidroelektrik santralde türbini döndüren nedir?',['Akan su','Yanan kömür','Güneş ışığı'],0,['Kömür termik santralde yakılır.','Güneş ışığı panellerde kullanılır.'],'Evet: yüksekten inen su türbini çevirir.')),
P(B5_,'Santral çeşitleri: hangisi neyle çalışır?',[
 a('**Yenilenebilir** kaynak, kullanıldıkça doğada kendini yenileyen kaynaktır: su, rüzgâr, Güneş, yer altı ısısı.'),
 a('**Yenilenemez** kaynak, kullandıkça biter: kömür, petrol, doğal gaz, uranyum.'),
 a('Santralleri tabloda toplayalım.',TB([['Santral','Kaynağı','Yenilenir mi?'],['hidroelektrik','akan su','evet'],['rüzgâr','rüzgâr','evet'],['güneş','Güneş ışığı','evet'],['jeotermal','yer altı ısısı','evet'],['termik','kömür, doğal gaz','hayır'],['nükleer','uranyum','hayır']],(100,116,92),12,26)),
 a('Her birinin iyi ve zor yanı var. Termik santral havaya ve mevsime bağlı kalmadan çalışır ama havayı kirletir, karbondioksit çıkarır.'),
 a('Rüzgâr santrali çalışırken yakıt yakmaz ama rüzgâr yoksa üretemez. Baraj temiz çalışır ama geniş alan su altında kalır.'),
 a('Nükleer santral az yakıtla çok enerji verir; ama atıkları tehlikelidir, dikkatle saklanmalıdır.')],
 q('Hangisi yenilenebilir kaynakla çalışır?',['Termik santral','Jeotermal santral','Nükleer santral'],1,['Kömür ve doğal gaz kullandıkça biter.','Uranyum yer altından çıkarılır, kullandıkça biter.'],'Evet: yer altı ısısı yenilenebilir sayılır.'),
 [a('Kumbaradaki parayı harcarsan biter: yenilenemez. Her sabah doğan Güneş ise harcamakla bitmez: yenilenebilir.')],
 q('Rüzgâr santralinin zayıf yanı hangisidir?',['Çok kömür yakması','Tehlikeli atık bırakması','Rüzgâr kesilince üretimin durması'],2,['Rüzgâr santrali yakıt yakmaz.','Tehlikeli atık sorunu nükleer santrallerle anılır.'],'Evet: üretimi rüzgâra bağlıdır.')),
P(B5_,'Elektriği tasarruflu kullanmak',[
 a('**Tasarruf**, ihtiyacından vazgeçmek değil, boşa harcamamaktır. Hem aile bütçesine hem ülkeye yarar.'),
 a('Sayaçta yazan birim **kilovatsaat** (kWh). Ne kadar çok kWh, o kadar yüksek fatura.'),
 b('Birlikte: 1 kWh 3 TL olsun. Aylık kullanım 200’den 150’ye indi.','200 − 150 = 50 kWh az','50 × 3 = 150','Ayda 150 TL tasarruf'),
 a('Yeni alet alırken **enerji etiketine** bak. A, en verimli sınıftır; G’ye doğru gidildikçe aynı iş için daha çok elektrik harcanır.',S(136,*[x for i,(h,w_) in enumerate(zip('ABCDEFG',(60,80,100,120,140,160,180))) for x in(R(20,6+i*18,w_,16,'c-dolu3' if i<3 else 'c-dolu2',2),T(32,19+i*18,h,13))],T(212,20,'az harcar',13,a='start'),T(212,128,'çok harcar',13,a='start'),OK(240,32,240,108))),
 a('Evde yapılabilecekler: LED kullanmak, boş odanın ışığını söndürmek, makineyi dolunca çalıştırmak, aletleri bekleme konumunda bırakmamak, gün ışığından yararlanmak.')],
 q('Hangisi elektrik tasarrufudur?',['Çamaşır makinesini tam dolunca çalıştırmak','Televizyonu bekleme konumunda bırakmak','Buzdolabının kapağını açık tutmak'],0,['Bekleme konumunda alet az da olsa elektrik çeker.','Kapak açık kalırsa dolap daha çok çalışır.'],'Evet: yarım yıkamalar yerine tek yıkama yapılır.'),
 [a('Damlayan musluğu düşün. Bir damla azdır ama bütün gece damlarsa kova dolar. Açık unutulan lamba da böyledir.')],
 q('1 kWh 3 TL ise ayda 40 kWh az kullanan aile kaç TL tasarruf eder?',['43','120','37'],1,['40 ile 3 toplanınca 43 çıkar. Her kWh için 3 TL var, çarp.','40’tan 3 çıkarılınca 37 çıkar. Her kWh için 3 TL var, çarp.'],'Evet: 40 × 3 = 120 TL.')),
P(B5_,'Elektrikle güvenli yaşamak',[
 a('Vücudumuz elektriği iletir. Musluk suyu da iletir. Bu yüzden **ıslak el ve elektrik** çok tehlikelidir.'),
 a('Güvenli ve tehlikeli davranışları ayıralım.',prz()),
 a('Elektrik çarpan birine **çıplak elle dokunma**. Önce akım kesilir: sigorta kapatılır. Sonra 112 aranır ve büyüklere haber verilir.'),
 a('**Kaçak akım rölesi**, akım istenmeyen bir yoldan kaçarsa elektriği çok hızlı keser ve insanı çarpılmaya karşı korur.'),
 b('Üç koruyucuyu ayır:','Sigorta: aşırı akımda keser','Kaçak akım rölesi: kaçakta keser','Topraklama: kaçağı toprağa yollar'),
 a('Sigorta atıyorsa bu bir uyarıdır: kablodan fazla akım geçiyor. Yerine daha yüksek akımda atan sigorta **takılmaz**; kablo aşırı ısınıp yangın çıkarabilir. Ağır aletler ayrı prizlere takılır.'),
 a('Prizle, şehir elektriğiyle deney yapılmaz. Okuldaki deneyler pille ve öğretmeninle yapılır. Arızayı elektrikçi onarır.')],
 q('Elektrik çarpan birini görünce ilk ne yapılmalıdır?',['Elinden tutup çekmek','Üstüne su dökmek','Sigortadan akımı kesmek'],2,['Dokunursan akım sana da geçer.','Su elektriği iletir, tehlikeyi büyütür.'],'Evet: önce akım kesilir, sonra 112 aranır.'),
 [a('Yangında önce gazı kapatmak gibi düşün: önce kaynağı kes, sonra yardım et. Elektrikte kaynak sigortadan kesilir.')],
 q('Tek prize üst üste çok sayıda alet takmak neden tehlikelidir?',['Kablo aşırı ısınıp yangın çıkarabilir','Aletler yavaş çalıştığı için','Prizin rengi solduğu için'],0,['Asıl tehlike hız değil, kablodan geçen akımın artmasıdır.','Renk değişimi tehlikenin nedeni değildir.'],'Evet: çok akım kabloyu ısıtır.')),
P(B5_,'Hepsi birlikte: adım adım bir soru',[
 a('Soru: Nötr K ve L cisimleri birbirine sürtülüyor. Sonra K, **negatif** yüklü elektroskoba yaklaştırılıyor ve yapraklar **daha çok açılıyor**. L’nin yükü nedir?',S(176,elek(80,26,'','−','önce',26),elek(236,54,'','−','K yaklaşınca',26),R(186,6,100,20,'c-dolu2'),T(236,21,'K',14))),
 b('Önce K’yi bul.','Açıklık arttı: aynı cins','Elektroskop −, öyleyse K de −'),
 b('Sonra L’yi bul.','Sürtünmede ikisi zıt yüklenir','K −, öyleyse L +','L elektron vermiş, K almış'),
 b('L topraklanırsa?','L’de elektron eksik','Topraktan L’ye elektron gelir','L nötr olur'),
 b('Soruya nereden başlarım?','Yükü verilen cismi bul','Olayı bul: sürtünme, dokunma, etki','Sürtünme: zıt. Dokunma: aynı','Hareket eden yalnız elektron')],
 q('Aynı soruda yapraklar biraz kapansaydı K’nin yükü ne olurdu?',['Eksi','Artı','Nötr'],1,['Eksi olsaydı açıklık artardı.','K sürtünerek yüklendi, nötr değil.'],'Evet: açıklık azaldı, zıt cins.'),
 [a('Tek tek ilerle ve her bulduğunu yaz.',TB([['Olay','Sonuç'],['sürtünme','iki cisim zıt yüklü'],['dokunma','iki cisim aynı yüklü'],['etki','yakın taraf zıt'],['topraklama','cisim nötr']],(110,170)))],
 q('M ile N sürtülüyor, M elektron veriyor. Sonra ikisi yaklaştırılıyor. Ne olur?',['Birbirini çekerler','Birbirini iterler','İkisi de nötr kalır'],0,['İtmek için aynı cins yüklenmeleri gerekirdi.','Elektron geçtiği için ikisinin de dengesi bozuldu.'],'Evet: M +, N −; zıtlar çeker.')),
]

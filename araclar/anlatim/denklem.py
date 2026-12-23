from ortak import *
B1_,B2_,B3_,B4_,B5_='Bilinmeyeni bulmak','Sözden denkleme','Noktalar ve doğrular','Eğim: ne kadar dik?','Sınavdaki gibi sorular'
def terazi(sol,sag,alt=None):
    # kefelerde: 'x' paket, sayı ağırlık
    o=[L(70,64,250,64,'c-vurgu'),"<path class='c-dolu' d='M160 64 L142 96 L178 96 Z'/>",L(28,56,142,56),L(178,56,292,56),L(85,56,85,64),L(235,56,235,64)]
    for m,k in((85,sol),(235,sag)):
        W=[26 if c=='x' else 30 for c in k];x=m-(sum(W)+3*(len(W)-1))/2
        for c,w in zip(k,W):o.append(R(x,28,w,27,'c-dolu2' if c=='x' else 'c-dolu3',4));o.append(T(x+w/2,47,c,15));x+=w+3
    if alt:o.append(T(160,116,alt,14))
    return S(124 if alt else 100,*o)
def cubuk(par,alt=None):
    top=sum(p[1] for p in par);x=20;o=[]
    for t,w,c in par:
        g=280*w/top;o.append(R(x,8,g,34,c,0));o.append(T(x+g/2,30,t,14));x+=g
    if alt:o.append(T(160,62,alt,14))
    return S(70 if alt else 50,*o)
def koord(xa,xb,ya,yb,b=26,nok=(),dog=(),ek=(),yaz=True,adx=1,ady=1):
    w=(xb-xa)*b;X0=160-w/2-xa*b;Y0=28+yb*b;X=lambda v:X0+v*b;Y=lambda v:Y0-v*b;o=[]
    for i in range(xa,xb+1):o.append(f"<line class='c-ince' x1='{X(i):g}' y1='{Y(yb):g}' x2='{X(i):g}' y2='{Y(ya):g}' style='opacity:.45'/>")
    for j in range(ya,yb+1):o.append(f"<line class='c-ince' x1='{X(xa):g}' y1='{Y(j):g}' x2='{X(xb):g}' y2='{Y(j):g}' style='opacity:.45'/>")
    o+=[L(X(xa)-6,Y(0),X(xb)+8,Y(0)),L(X(0),Y(ya)+6,X(0),Y(yb)-8),T(X(xb)+18,Y(0)+5,'x',14),T(X(0)+11,Y(yb)-9,'y',14)]
    if yaz:
        for i in range(xa,xb+1):
            if i and i%adx==0:o.append(T(X(i),Y(0)+15,str(i).replace('-','−'),12))
        for j in range(ya,yb+1):
            if j and j%ady==0:o.append(T(X(0)-5,Y(j)+4,str(j).replace('-','−'),12,a='end'))
    for x,y,u,v in dog:o.append(L(X(x),Y(y),X(u),Y(v),'c-vurgu'))
    for k in ek:o.append(k(X,Y))
    for n in nok:
        x,y,ad=n[:3];dx,dy=n[3:] if len(n)>3 else (9,-8);o.append(f"<circle class='c-dolu2' cx='{X(x):g}' cy='{Y(y):g}' r='5'/>")
        if ad:o.append(T(X(x)+dx,Y(y)+dy,ad,13,a='start' if dx>0 else 'end' if dx<0 else 'middle'))
    return S(Y(ya)+(20 if ya==0 else 12),*o)
def ucgen(yat,dik,b,ya,da,ters=False):
    w,h=yat*b,dik*b;x=160-w/2;y=14
    pts=f"{x:g},{y+h:g} {x+w:g},{y+h:g} {(x if ters else x+w):g},{y:g}"
    return S(h+42,f"<polygon class='c-dolu2' points='{pts}'/>",T(x+w/2,y+h+18,ya,14),T(x-8 if ters else x+w+8,y+h/2+5,da,14,a='end' if ters else 'start'))
def ok(x,y,u,v):return lambda X,Y:f"<path class='c-vurgu' d='M{X(x):g} {Y(y):g} L{X(u):g} {Y(v):g}' stroke-dasharray='5 4'/>"
def yz(x,y,s,a='middle',dx=0,dy=0):return lambda X,Y:T(X(x)+dx,Y(y)+dy,s,13,a=a)
def grafik(xm,ym,xt,yt,ciz,nok=(),ax='',ay='',et=()):
    X=lambda v:56+v/xm*220;Y=lambda v:150-v/ym*118;o=[L(56,150,292,150),L(56,150,56,24)]
    for t in xt:o+=[L(X(t),147,X(t),153),T(X(t),168,str(t),12)]
    for t in yt:o+=[L(53,Y(t),59,Y(t)),T(48,Y(t)+4,str(t),12,a='end')]
    for c,p_ in ciz:
        o.append(f"<polyline class='{c}' points='{' '.join(f'{X(x):g},{Y(y):g}' for x,y in p_)}' style='fill:none'/>")
    for x,y in nok:o.append(f"<circle class='c-dolu2' cx='{X(x):g}' cy='{Y(y):g}' r='5'/>")
    for x,y,s in et:o.append(T(X(x),Y(y),s,13))
    o+=[T(60,15,ay,13,a='start'),T(292,186,ax,13,a='end')]
    return S(192,*o)
def depo():
    o=[]
    for i,v in enumerate([20,25,30,35]):
        x=20+i*75;h=v*1.7;o+=[R(x,8,54,72,'c-cizgi',3),R(x,80-h,54,h,'c-dolu',3),T(x+27,75,f'{v} L',14),T(x+27,98,f'{i}. dk',13)]
    return S(106,*o)
def cati():
    # yatay 5, dikey 2 birim eğimli çatı; birim 22
    b=22;x=50;y=14+2*b
    return S(150,f"<polygon class='c-dolu2' points='{x},{y} {x+5*b},14 {x+10*b},{y}'/>",R(x,y,10*b,60,'c-dolu',0),L(x+5*b,14,x+5*b,y,'c-vurgu'),T(x+5*b+8,y-10,'?',14,a='start'),T(x+2.5*b,y+18,'yarısı',13),T(x+7.5*b,y+18,'yarısı',13),T(x+10*b+8,y+35,'duvar',13,a='start'),T(160,y+78,'binanın genişliği',13))
parca=[
P(B1_,'Terazide saklı sayı',[
 a('Bir terazi düşün, iki kefesi dengede. Solda kapalı bir paket ve 3 kilo var. Sağda 8 kilo. Paket kaç kilo?',terazi(['x','3'],['8'])),
 a('Dengede olmak “iki taraf **eşit**” demektir. Bunu yazıyla da söyleriz. Paketin kilosuna **x** diyelim.'),
 a('x + 3 = 8. İçinde bilinmeyen bir sayı olan böyle eşitliğe **denklem** denir. x’e de **bilinmeyen** denir.'),
 b('Paketi yalnız bırakalım. Soldaki 3 kiloyu alsak denge bozulur. O yüzden sağdan da 3 alırız.','sol: x','sağ: 8 − 3 = 5','x = 5'),
 a('Kuralın tamamı bu: bir tarafa ne yaparsan **öteki tarafa da** aynısını yap.',terazi(['x'],['5'])),
 a('Bulduğunu yerine koy, kontrol et: 5 + 3 = 8. Tuttu. Denklemde yanlış yaptığını kendin görebilirsin, bu büyük rahatlık.')],
 q('x + 6 = 14 denkleminde x kaçtır?',['20','8','6'],1,['İki taraftan 6 **çıkarmalısın**. Yerine koy: 20 + 6 = 14 olur mu?','6, x’in yanındaki sayı. İki taraftan onu çıkar.'],'Evet: 14 − 6 = 8, kontrol 8 + 6 = 14.'),
 [a('Kutunun içinde gizli bir sayı var. Ona 6 ekleyince 14 oluyor. Geri dönmek için 6’yı geri al.',terazi(['x','6'],['14']))],
 q('x − 4 = 9 denkleminde x kaçtır?',['5','36','13'],2,['9’dan 4 çıkarılmış. x’ten 4 gitmiş; geri getirmek için iki tarafa 4 **ekle**.','Çarpılmış. x’ten 4 çıkmış, tersi 4 eklemektir.'],'Evet: 9 + 4 = 13, kontrol 13 − 4 = 9.')),
P(B1_,'3x = 15: kaç tane paket?',[
 a('Bu kez solda üç eş paket var, sağda 15 kilo. Üç tane x, kısaca **3x** yazılır. 3x, “3 çarpı x” demektir.',terazi(['x','x','x'],['15'])),
 b('Bir paketi bulmak için iki tarafı 3 eş parçaya böl.','3x = 15','3x ÷ 3 = x','15 ÷ 3 = 5','x = 5'),
 a('Neden böldük? x, 3 ile **çarpılmıştı**. Çarpmanın tersi bölmedir. Toplamanın tersi çıkarmadır.',tablo([['x + 3','3 çıkar'],['x − 3','3 ekle'],['3x','3’e böl'],['x bölü 3','3 ile çarp']],['görünen','tersi'],w=(110,110))),
 b('Bölme olunca: {{x|4}} = 6. Kesir çizgisi bölme demek.','x, 4’e bölünmüş','iki tarafı 4 ile çarp','x = 6 · 4 = 24'),
 a('Buradaki nokta “çarpı” demek. × işareti x harfine çok benzediği için çarpıyı nokta ile yazıyoruz.')],
 q('5x = 40 denkleminde x kaçtır?',['35','8','200'],1,['40’tan 5 çıkarılmış. x, 5 ile çarpılmış; tersi bölmek.','Bir daha çarpılmış. Çarpmayı geri almak için böl.'],'Evet: 40 ÷ 5 = 8.'),
 [a('5 kişi 40 lirayı eşit paylaştı. Bir kişiye ne düşer? 5x = 40 tam olarak bunu sorar.',cubuk([('x',1,'c-dolu2')]*5,'hepsi 40'))],
 q('{{x|3}} = 7 denkleminde x kaçtır?',['21','4','10'],0,['7’den 3 çıkarılmış. x, 3’e bölünmüş; tersi çarpmak.','3 eklenmiş. Bölmenin tersi çarpmadır.'],'Evet: 7 · 3 = 21, 21 ÷ 3 = 7.')),
P(B1_,'İki adımlı denklem',[
 a('Terazinin solunda üç paket ve 2 kilo, sağında 17 kilo var: 3x + 2 = 17.',terazi(['x','x','x','2'],['17'])),
 a('Önce paketlerin yanındaki **tek duran sayıyı** kaldır. Sonra paketleri paylaştır.'),
 b('Adım adım.','iki taraftan 2 çıkar: 3x = 15','iki tarafı 3’e böl: x = 5'),
 a('Neden önce 2? Ayakkabıyla çorap gibi. Giyerken önce çorap, çıkarırken önce ayakkabı. **En son yapılan ilk geri alınır.**'),
 b('Birlikte: 4x − 3 = 21','iki tarafa 3 ekle: 4x = 24','iki tarafı 4’e böl: x = 6','kontrol: 4 · 6 − 3 = 24 − 3 = 21'),
 a('Sayı solda yalnız kalmak zorunda değil. 17 = 3x + 2 de aynı denklem. İki tarafın yeri değişince eşitlik bozulmaz.')],
 q('2x + 7 = 19 denkleminde x kaçtır?',['13','12','6'],2,['7 eklenmiş. Solda +7 var, iki taraftan 7 çıkar.','2x = 12’de durulmuş. Bu iki paket, birini bul.'],'Evet: 2x = 12, x = 6.'),
 [a('Çubuğa bak: iki x ve bir 7, toplam 19.',cubuk([('x',6,'c-dolu2'),('x',6,'c-dolu2'),('7',7,'c-dolu3')],'hepsi 19')),
  a('7’yi kes at, 12 kaldı. İki eş x’e böl.')],
 q('5x − 4 = 26 denkleminde x kaçtır?',['6','30','22'],0,['5x = 30’da durulmuş. Bir adım daha var.','26’dan 4 çıkarılmış. x’lerden 4 eksilmiş, geri eklemelisin.'],'Evet: 5x = 30, x = 6.')),
P(B1_,'Karşıya geçerken işaret değişir',[
 a('Uzun denklemlerde her seferinde “iki taraftan çıkar” yazmak yorar. Bir kısa yol var. Nereden geldiğine bakalım.'),
 a('x + 5 = 12 denkleminde iki taraftan 5 çıkarınca: x = 12 − 5. Solda **+5** vardı, sağda **−5** oldu.',tablo([['x + 5 = 12','x = 12 − 5'],['x − 5 = 12','x = 12 + 5']],['önce','sonra'],w=(130,130))),
 a('Demek ki bir terim eşittirin öteki yanına geçince **işareti değişir**. Terim, artı ya da eksiyle ayrılan her parçadır.'),
 b('Birlikte: 6x − 8 = 22','−8 karşıya +8 olarak geçer','6x = 22 + 8','6x = 30, x = 5'),
 a('Dikkat: x’in önündeki **çarpan** böyle geçmez. 6x = 30’da 6 karşıya bölme olarak gider: x = 30 ÷ 6. 30 − 6 değil.'),
 a('Aynı tarafta kalan terimin işareti **değişmez**. Yalnız eşittirin üstünden atlayan değişir.')],
 q('3x + 10 = 31 denkleminin bir sonraki satırı hangisidir?',['3x = 31 + 10','3x = 31 − 10','3x = 31 ÷ 10'],1,['10, karşıya geçti ama işareti değişmedi.','10 toplanmıştı, çarpılmamıştı. Tersi çıkarmaktır.'],'Evet: +10 karşıda −10 oldu.'),
 [a('Eşittirin bir kapı olduğunu düşün. Kapıdan geçen, ceketini ters giyer: artı eksi olur, eksi artı.'),
  b('Emin olmazsan uzun yolu yaz.','3x + 10 − 10 = 31 − 10','3x = 21')],
 q('7x = 42 denkleminin bir sonraki satırı hangisidir?',['x = 42 − 7','x = 42 + 7','x = 42 ÷ 7'],2,['7, x ile çarpılmış. Çarpmanın tersi bölmedir.','İşaret değiştirme yalnız toplanan terimler içindir. 7 burada çarpan.'],'Evet: x = 6.')),
P(B1_,'Eksi sayıları hatırlayalım',[
 a('Denklemlerde eksi sayılar çıkar. Toplarken artıyı **para**, eksiyi **borç** gibi düşün.'),
 b('Birlikte bakalım.','3 − 8: 3 liran var, 8 borcun','3’ünü ödedin, 5 borç kaldı: −5','−4 − 6: borca borç eklendi: −10','−4 + 9: borcu ödedin, 5 arttı: 5'),
 a('Yan yana iki eksi artı olur: 5 − (−2) = 5 + 2 = 7. Birinin 2 liralık borcunu silersen 2 lira kazanmış olur.'),
 a('Çarpma ve bölmede kural ayrıdır: işaretler **aynıysa** artı, **farklıysa** eksi.',tablo([['(−3) · (−4)','aynı','12'],['(−3) · 4','farklı','−12'],['−12 ÷ 3','farklı','−4'],['−12 ÷ (−3)','aynı','4']],w=(110,80,60))),
 b('Denklemde görelim: −3x = 12','iki tarafı −3’e böl','12 ÷ (−3): işaretler farklı','x = −4'),
 b('Başında yalnız eksi varsa: −x = 7','−x, −1 · x demek','iki tarafı −1’e böl','x = −7')],
 q('−5x = 20 denkleminde x kaçtır?',['4','−4','25'],1,['Sayı doğru. 20 artı, 5 eksi: işaretler farklı.','5 eklenmiş. −5, x ile çarpılmış; −5’e böl.'],'Evet: 20 ÷ (−5) = −4.'),
 [b('Kontrol et, kendin gör. x = 4 olsaydı:','−5 · 4 = −20','bize 20 lazım, tutmadı','x = −4: −5 · (−4) = 20, tuttu')],
 q('x + 9 = 2 denkleminde x kaçtır?',['7','11','−7'],2,['9’dan 2 çıkarılmış. Sıra 2 − 9 olmalı.','9 karşıya işaret değiştirmeden geçmiş.'],'Evet: 2 − 9 = −7.')),
P(B1_,'İki tarafta da x varsa',[
 a('Terazinin iki kefesinde de paket var: 4x = x + 6. Ne yapacağız?',terazi(['x','x','x','x'],['x','6'])),
 a('İki kefeden de **birer paket** al. Denge bozulmaz. Solda 3 paket, sağda yalnız 6 kilo kalır: 3x = 6, x = 2.',terazi(['x','x','x'],['6'])),
 a('Yani x’lileri bir yana, sayıları öteki yana topluyoruz. Karşıya geçen işaret değiştirir.'),
 b('Birlikte: 5x − 4 = 2x + 11','2x sola, −4 sağa geçsin','5x − 2x = 11 + 4','3x = 15','x = 5'),
 b('Kontrol: iki tarafı ayrı ayrı hesapla.','sol: 5 · 5 − 4 = 21','sağ: 2 · 5 + 11 = 21, tuttu'),
 a('x’ler sağda daha çoksa sağa toplayabilirsin. Eksiyle uğraşmazsın.'),
 b('Örnek: 2x + 9 = 5x − 3','x’ler sağa, sayılar sola','9 + 3 = 5x − 2x','12 = 3x','x = 4')],
 q('7x + 2 = 4x + 17 denkleminde x kaçtır?',['5','15','19'],0,['3x = 15’te durulmuş. 3’e böl.','17 ile 2 toplanmış. +2 karşıya −2 olarak geçer, sonra 3’e bölünür.'],'Evet: 3x = 15, x = 5.'),
 [a('Defterini ikiye böl. Sol sütuna x’liler, sağ sütuna sayılar. Eşittirin üstünden geçen, işaretini değiştirerek yazılır.',tablo([['7x − 4x','17 − 2'],['3x','15']],['x’liler','sayılar'],w=(120,120)))],
 q('4x − 5 = x + 7 denkleminde x kaçtır?',['12','4','2'],1,['3x = 12’de durulmuş. Bir adım daha var.','3x = 7 − 5 yazılmış. −5 karşıya +5 olarak geçer.'],'Evet: 3x = 12, x = 4.')),
P(B1_,'Parantezi açmak',[
 a('3(x − 2) = x + 8. Sayı ile parantez yan yanaysa arada **çarpı** vardır.'),
 a('3 paketin her birinde bir x var, 2 de eksik. Üç pakette üç x olur, 6 eksik: 3x − 6.'),
 a('Demek ki dıştaki sayı **içerideki her terimle** çarpılır.',tablo([['3 · x','3x'],['3 · (−2)','−6']],w=(100,100))),
 b('Çözelim.','3x − 6 = x + 8','3x − x = 8 + 6','2x = 14','x = 7'),
 a('Dıştaki sayı eksiyse içerideki **bütün** işaretler değişir: −2(x − 5) = −2x + 10. Çünkü −2 · (−5) = 10.'),
 b('Birlikte: −2(x − 5) = 3x − 15','−2x + 10 = 3x − 15','10 + 15 = 3x + 2x','25 = 5x','x = 5'),
 a('Önünde sayı değil yalnız eksi varsa da öyle: −(x + 4) = −x − 4. En sık yanlış, ikinci terimi unutmaktır.')],
 q('4(x + 3) ifadesi hangisine eşittir?',['4x + 3','4x + 12','4x + 7'],1,['3 çarpılmadan kalmış. 4, ikisine de gider.','4 ile 3 toplanmış. Çarpılacaktı.'],'Evet: 4 · x ve 4 · 3.'),
 [a('4 poşet, her birinde bir x ve 3 bozukluk var. Poşetleri boşalt: 4 tane x, 12 bozukluk.',S(64,*[R(12+i*76,8,68,34,'c-cizgi') for i in range(4)],*[T(46+i*76,30,'x + 3',14) for i in range(4)],T(160,59,'4 poşet',13)))],
 q('2(x − 1) = 10 denkleminde x kaçtır?',['5,5','5','6'],2,['−1 çarpılmamış: 2x − 1 = 10 yazılmış. 2 · (−1) = −2.','10, 2’ye bölünmüş ama parantezdeki −1 unutulmuş: x − 1 = 5.'],'Evet: 2x − 2 = 10, 2x = 12, x = 6.')),
P(B1_,'Kesirli denklem',[
 a('{{x|2}} + {{x|3}} = 10. “Bir sayının yarısı ile üçte birinin toplamı 10.” Kesirlerle uğraşmak yerine onlardan **kurtulacağız**.'),
 a('Altta 2 ve 3 var. İkisine de bölünen en küçük sayı: 6. Buna **en küçük ortak kat**, kısaca ekok denir.'),
 b('Bulmak için büyük olanın katlarını say.','3: ikiye bölünür mü? Hayır','6: ikiye bölünür mü? Evet','ekok 6'),
 a('İki tarafı 6 ile çarp. Bir şeyin yarısının 6 katı, 3 katıdır: 6 ÷ 2 = 3. Üçte birinin 6 katı, 2 katıdır: 6 ÷ 3 = 2.',cubuk([('yarım',1,'c-dolu2')]*6,'6 tane yarım = 3 bütün')),
 b('Sağdaki 10 da çarpılır.','3x + 2x = 60','5x = 60','x = 12','kontrol: yarısı 6, üçte biri 4, toplam 10'),
 a('Kısa yol: ekoku her alta böl, çıkanla üstü çarp. **Kesirsiz sayıyı da** ekokla çarp. Onu unutmak en sık yanlıştır.'),
 b('Birlikte: {{x|2}} − 3 = {{x|5}}','ekok 10','5x − 30 = 2x','5x − 2x = 30, 3x = 30','x = 10')],
 q('{{x|3}} + 2 = {{x|2}} denklemini 6 ile çarpınca ne olur?',['2x + 2 = 3x','3x + 12 = 2x','2x + 12 = 3x'],2,['2 çarpılmadan kalmış. İki taraftaki **her terim** çarpılır.','6 ÷ 3 = 2 ve 6 ÷ 2 = 3. Yerleri karışmış.'],'Evet: 2x + 12 = 3x, yani x = 12.'),
 [a('Üç kutu çiz: her terim bir kutuda. Üçünün de üstüne “· 6” yaz. Boş kutu kalmasın.',tablo([['x/3 · 6','2 · 6','x/2 · 6'],['2x','12','3x']],w=(90,90,90)))],
 q('{{x|2}} + {{x|4}} = 9 denkleminde x kaçtır?',['12','36','27'],0,['3x = 36 bulunmuş. Bir adım daha: 3’e böl.','Üstler ve altlar toplanmış: {{2x|6}}. Kesir böyle toplanmaz. Ekok 4 ile çarp.'],'Evet: 2x + x = 36, x = 12.')),
P(B1_,'Kesrin üstünde parantez saklı',[
 a('{{x + 2|4}} kesrinde çizgi, üstteki **her şeyi** birden böler. Yani üstte görünmeyen bir parantez vardır: (x + 2).'),
 a('O yüzden ekokla çarparken üstü **parantezle** yaz.'),
 b('Birlikte: {{x + 1|2}} + {{x|3}} = 8. Ekok 6.','3(x + 1) + 2x = 48','3x + 3 + 2x = 48','5x = 45','x = 9'),
 a('Kesrin önünde **eksi** varsa parantez çok daha önemli olur. Eksi, üstteki her terimi değiştirir.'),
 b('{{2x − 1|3}} − {{x + 2|4}} = 5. Ekok 12.','4(2x − 1) − 3(x + 2) = 60','8x − 4 − 3x − 6 = 60','5x − 10 = 60','5x = 70, x = 14'),
 b('Kontrol edelim.','(28 − 1) ÷ 3 = 9','(14 + 2) ÷ 4 = 4','9 − 4 = 5, tuttu'),
 a('Şuna bak: −3(x + 2) = −3x − 6. Parantez yazmayan −3x + 2 bulur ve yanılır.',tablo([['−3(x + 2)','−3x − 6'],['−3(x − 2)','−3x + 6']],w=(110,110)))],
 q('{{x − 1|2}} = 5 denkleminde x kaçtır?',['11','6','9'],0,['5’e 1 eklenmiş ama 2 ile çarpma unutulmuş.','10’dan 1 çıkarılmış. −1 karşıya +1 olarak geçer.'],'Evet: x − 1 = 10, x = 11.'),
 [a('İçten dışa giyinmiş gibi: önce 1 çıkmış, sonra hepsi 2’ye bölünmüş. Soyarken tersten: önce 2 ile çarp, sonra 1 ekle.')],
 q('{{x + 4|3}} − {{x|6}} = 3 denklemini 6 ile çarpınca ne olur?',['2x + 4 − x = 18','2(x + 4) − x = 3','2(x + 4) − x = 18'],2,['2 yalnız x’i çarpmış. Üstte saklı parantez var.','Sağdaki 3 de 6 ile çarpılmalı.'],'Evet: 2x + 8 − x = 18, x = 10.')),
P(B2_,'Cümleyi denkleme çevirmek',[
 a('Sınavda denklem hazır gelmez, cümle gelir. Cümleyi parça parça harfe çevireceğiz.'),
 a('Önce bilinmeyene **x** de. Sonra her sözün karşılığını yaz.',tablo([['4 katı','4x'],['3 fazlası','x + 3'],['3 eksiği','x − 3'],['yarısı','x bölü 2'],['üçte ikisi','2x bölü 3']],['söz','yazılışı'],w=(120,120))),
 b('“Bir sayının 4 katının 3 eksiği 21’dir.” Soldan sağa git.','bir sayı: x','4 katı: 4x','3 eksiği: 4x − 3','21’dir: 4x − 3 = 21'),
 a('“**-dir**, eder, olur, tutar” gibi sözler **eşittir** demektir.'),
 a('Sıra önemli. “4 katının 3 eksiği” 4x − 3’tür. “3 **eksiğinin** 4 katı” ise önce eksilir, sonra çarpılır: 4(x − 3).'),
 b('Birlikte: “3 eksiğinin 4 katı 20 olan sayı”','4(x − 3) = 20','4x − 12 = 20','4x = 32, x = 8')],
 q('“Bir sayının 2 katının 5 fazlası 17’dir.” Denklemi hangisidir?',['2(x + 5) = 17','2x + 5 = 17','2x = 17 + 5'],1,['Bu, “5 fazlasının 2 katı” olur. Önce kat alınmış.','5 sağa eklenmiş. Fazlalık sayının yanında, solda.'],'Evet: önce 2 kat, sonra 5 fazla.'),
 [a('Cümleyi yüksek sesle söyle, her durakta yaz. “Bir sayının” x. “2 katının” 2x. “5 fazlası” 2x + 5. “17’dir” = 17.')],
 q('“Bir sayının 4 fazlasının 3 katı 30’dur.” Bu sayı kaçtır?',['6','10','26'],0,['3’e bölünmüş ama 4 çıkarılmamış: x + 4 = 10.','30’dan yalnız 4 çıkarılmış. Önce 3 katı geri al: 3(x + 4) = 30.'],'Evet: x + 4 = 10, x = 6.')),
P(B2_,'Bir kez alınan ve her seferinde alınan',[
 a('“Bisiklet kiralarken bir kez 40 lira kayıt, sonra her saat için 25 lira ödüyorsun.” Burada iki çeşit para var.'),
 a('40 lira **bir kez** ödenir, saatle değişmez. 25 lira **her saat** yeniden ödenir.',tablo([['1','40 + 25','65'],['2','40 + 25 + 25','90'],['3','40 + 25 + 25 + 25','115']],['saat','hesap','ödenen'],w=(50,160,70))),
 a('x saat kiralarsan 25’ten x tane olur: 25x. Hepsi: **25x + 40**.'),
 b('“165 lira ödedim. Kaç saat?”','25x + 40 = 165','25x = 125','x = 5 saat'),
 a('Kelimelerle dene: “her, başına, birim” sözü geçen sayı x ile çarpılır. “Bir kez, başlangıçta, sabit” olan tek başına durur.'),
 b('Azalan da olur: “600 litre su var, dakikada 15 litre çekiliyor. Ne zaman 150 litre kalır?”','600 − 15x = 150','600 − 150 = 15x','450 = 15x','x = 30 dakika')],
 q('Taksi açılışta 30 lira, kilometre başına 20 lira yazıyor. x km için ödenecek para hangisidir?',['30x + 20','50x','20x + 30'],2,['Yerleri karışmış. Her kilometrede yeniden alınan hangisi?','Açılış parası her kilometrede alınmaz, bir kez alınır.'],'Evet: 20’den x tane, bir kez 30.'),
 [a('1 km için hesapla: 30 + 20 = 50. 2 km için: 30 + 20 + 20 = 70. Değişen ne? 20’lerin sayısı.'),
  a('Şıklara x = 2 koy. 70 veren doğru olandır.')],
 q('Kurye bir kez 15 lira, paket başına 10 lira alıyor. 75 lira ödeyen kaç paket göndermiştir?',['60','6','7,5'],1,['60, paketler için ödenen para. Bir paket 10 lira, kaç paket eder?','15 hiç düşülmemiş. Önce bir kez alınanı çıkar.'],'Evet: 10x = 60, x = 6.')),
P(B2_,'İki şeyin eşitlendiği an',[
 a('Ela’nın 90 lirası var, her hafta 35 lira ekliyor. Baran’ın 420 lirası var, her hafta 20 lira harcıyor. Ne zaman eşitlenirler?'),
 a('İkisini de x hafta sonrası için **ayrı ayrı** yaz.',tablo([['Ela','90 + 35x'],['Baran','420 − 20x']],['','x hafta sonra'],w=(90,150))),
 b('Eşitlendikleri an, iki yazı eşittir.','90 + 35x = 420 − 20x','35x + 20x = 420 − 90','55x = 330','x = 6 hafta'),
 b('Kontrol.','Ela: 90 + 210 = 300','Baran: 420 − 120 = 300'),
 a('Aynı yol uzunlukta da çalışır: “5 uzun karo, 3 uzun ve 4 kısa karoya eşit.” İki tarafı yaz, araya eşittir koy.'),
 b('Kısa karo, uzundan 12 cm kısaysa uzun kaç cm?','uzun x, kısa x − 12','5x = 3x + 4(x − 12)','5x = 7x − 48','48 = 2x, x = 24')],
 q('Birinde 100 litre su var, her dakika 5 litre azalıyor. Ötekinde 40 litre var, her dakika 10 litre artıyor. Kaç dakikada eşitlenir?',['12','4','28'],1,['Fark 60, yalnız 5’e bölünmüş. İkisi birbirine dakikada kaç litre yaklaşıyor?','100 ile 40 toplanmış. Denklemi yaz: 100 − 5x = 40 + 10x.'],'Evet: 60 = 15x, x = 4.'),
 [a('Aradaki fark 60 litre. Biri 5 iniyor, öteki 10 çıkıyor. Fark her dakika 15 kapanıyor. 60’ta kaç tane 15 var?')],
 q('Bir mum 20 cm, saatte 2 cm kısalıyor. Öteki 14 cm, saatte 1 cm kısalıyor. Kaç saat sonra boyları eşit olur?',['6','2','34'],0,['İkisi de kısalıyor. Hızlar toplanmaz, fark saatte 1 cm kapanır.','Boylar toplanmış. 20 − 2x = 14 − x yaz.'],'Evet: 20 − 14 = 2x − x, x = 6.')),
P(B2_,'Bütünün parçaları',[
 a('“Esma kitabın {{1|3}}’ini ilk hafta, {{2|5}}’sini ikinci hafta okudu. 64 sayfa kaldı. Kitap kaç sayfa?”'),
 a('Bilinmeyen **bütün**: kitap x sayfa. Parçaları toplayınca kitabın tamamı çıkmalı.',cubuk([('x/3',5,'c-dolu'),('2x/5',6,'c-dolu2'),('64',4,'c-dolu3')],'hepsi x')),
 b('Denklemi yaz, ekok 15 ile çarp.','{{x|3}} + {{2x|5}} + 64 = x','5x + 6x + 960 = 15x','960 = 15x − 11x','4x = 960, x = 240'),
 a('64 de, sağdaki x de 15 ile çarpıldı. Kesri olmayanı unutma.')],
 q('Bir sepet elmanın {{1|2}}’si satıldı, {{1|3}}’ü dağıtıldı, 5 elma kaldı. Başta kaç elma vardı?',['25','6','30'],2,['5’in 5 katı alınmış. Satılan ve dağıtılan 6’da 5’tir, kalan 6’da 1.','6, ekok. Denklemi yaz: {{x|2}} + {{x|3}} + 5 = x.'],'Evet: 3x + 2x + 30 = 6x, x = 30.'),
 [a('Sepeti 6 eş parçaya böl. Yarısı 3 parça, üçte biri 2 parça. Geriye 1 parça kaldı, o da 5 elma.',cubuk([('',1,'c-dolu')]*3+[('',1,'c-dolu2')]*2+[('5',1,'c-dolu3')],'6 parçanın biri 5 elma'))],
 q('Bir ipin {{1|4}}’ü kesildi, {{1|2}}’si satıldı, 6 m ip kaldı. Başta ip kaç metreydi?',['18','24','12'],1,['18, giden parçaların uzunluğu. Kalan 6 metreyi de kat.','Kalan, ipin yarısı sanılmış. Dörtte üçü gitti, kalan dörtte biri.'],'Evet: x + 2x + 24 = 4x, x = 24.')),
P(B2_,'Kalanın kesri',[
 a('Şu iki söz farklı: “**kitabın** {{2|5}}’si” bütünden alınır. “**Kalanın** {{2|5}}’si” ise geriye kalandan alınır.'),
 a('120 km’lik yolun {{1|4}}’ünü gittin: 30 km. Geriye 90 km kaldı.',cubuk([('30',1,'c-dolu')]+[('30',1,'c-dolu2')]*3,'mavi gidilen, sarılar kalan')),
 b('Sonra **kalanın** {{2|3}}’ünü gittin. Bu 90’dan alınır.','90 ÷ 3 = 30','30 · 2 = 60 km'),
 a('Yolun uzunluğu bilinmiyorsa x de. Şekil aynı: 4 eş parçadan 3’ü kaldı. Kalanın {{2|3}}’ü, bu 3 parçanın 2’sidir.'),
 a('4 parçanın 2’si, bütün yolun **yarısı** eder: {{x|2}}.',cubuk([('',1,'c-dolu')]+[('',1,'c-dolu3')]*2+[('',1,'c-cizgi')],'yeşiller ikinci gidilen: yarısı')),
 b('Şekilsiz de olur: üstleri çarp, altları çarp.','kalan: {{4|4}} − {{1|4}} = {{3|4}}','{{2|3}} · {{3|4}} = {{6|12}}','6’ya böl: {{1|2}}'),
 b('Sonunda 15 km kaldıysa yol kaç km?','{{x|4}} + {{x|2}} + 15 = x','4 ile çarp: x + 2x + 60 = 4x','60 = 4x − 3x','x = 60')],
 q('120 sayfalık kitabın {{1|4}}’ü okundu, sonra **kalanın** {{1|3}}’ü okundu. İkinci seferde kaç sayfa okundu?',['30','40','60'],0,['{{1|3}}, bütün kitaptan alınmış. Kalandan alınmalı: önce 120 − 30.','60, en sonda kalan sayfa. İkinci seferde okunanı soruyor.'],'Evet: kalan 90, üçte biri 30.'),
 [a('120’yi 4 eş parçaya böl, birini boya. Boyasız kaç parça kaldı? Şimdi yalnız **onlara** bak.',cubuk([('okundu',1,'c-dolu')]+[('30',1,'c-cizgi')]*3,'hepsi 120'))],
 q('Paranın {{1|3}}’ü harcandı. Sonra **kalanın** {{1|2}}’si harcandı. İkinci harcama, bütün paranın kaçta kaçıdır?',['{{1|2}}','{{1|6}}','{{1|3}}'],2,['Bu, kalanın yarısı. Kalan ise paranın tamamı değil, {{2|3}}’ü.','{{1|3}} ile {{1|2}} çarpılmış. Harcananın değil, **kalanın** yarısını al.'],'Evet: {{1|2}} · {{2|3}} = {{2|6}} = {{1|3}}.')),
P(B3_,'Noktanın adresi',[
 a('Sinemada yerini iki bilgiyle bulursun: sıra ve koltuk. Bir kâğıttaki noktanın yeri de **iki sayıyla** söylenir.'),
 a('Yatay ve dikey iki sayı doğrusu çiz. Yatay olan **x ekseni**, dikey olan **y ekseni**. Kesiştikleri yer **orijin**: sıfır noktası.',koord(-4,4,-3,3,30)),
 a('Sağ artı, sol eksi. Yukarı artı, aşağı eksi.'),
 b('(3, 2) noktasını bulalım. Orijinden başla.','ilk sayı 3: 3 birim sağa','ikinci sayı 2: 2 birim yukarı'),
 a('Yolu ve noktayı gör. İlk sayı **hep** sağ-sol, ikinci sayı **hep** yukarı-aşağıdır.',koord(-4,4,-3,3,30,[(3,2,'(3, 2)',-8,-8),(-3,-2,'(−3, −2)',8,16)],(),[ok(0,0,3,0),ok(3,0,3,2)])),
 a('Sıra değişirse nokta değişir: (3, 2) ile (2, 3) aynı yer değil. İlk sayıya **apsis**, ikinciye **ordinat** da denir.'),
 a('Eksenin üstündeki noktada sayılardan biri 0’dır. (4, 0) x ekseninde, (0, 3) y eksenindedir. Hiç sağa sola gitmediysen y eksenindesin.'),
 a('“Apsisi, ordinatından 2 fazla” denirse ilk sayı ikinciden 2 büyüktür: (5, 3) gibi. Harfle: x = y + 2.')],
 q('Orijinden 4 birim sola, 1 birim yukarı gidince hangi noktaya varırsın?',['(4, 1)','(−4, 1)','(1, −4)'],1,['Sola gitmek eksidir.','Sıra değişmiş. Önce sağ-sol yazılır.'],'Evet: sol −4, yukarı 1.'),
 [a('Apartmana girer gibi düşün: önce **koridorda** yürürsün (sağ-sol), sonra **merdiven** çıkarsın (yukarı-aşağı).',koord(-4,2,-1,3,30,[(-4,1,'?',9,-8)],(),[ok(0,0,-4,0),ok(-4,0,-4,1)]))],
 q('Hangi nokta **y ekseninin** üstündedir?',['(5, 0)','(−2, 2)','(0, −3)'],2,['Bu 5 sağda, x ekseninde. y ekseninde sağa sola gidilmez.','Bu 2 solda, 2 yukarıda. Eksenlerin üstünde değil.'],'Evet: ilk sayı 0, yalnız aşağı gidildi.')),
P(B3_,'Eşit adımla değişmek',[
 a('Bir depoda 20 litre su var. Musluk açılınca dakikada 5 litre doluyor. Dakika dakika bakalım.',depo()),
 a('Aynı şeyi tabloya yazalım.',tablo([['dakika (x)','0','1','2','3'],['su (y)','20','25','30','35']],w=(100,50,50,50,50))),
 a('x hep 1 artıyor, y hep 5 artıyor. **Eşit adıma eşit değişim** varsa ilişkiye **doğrusal** denir.'),
 a('Değişim azalma da olabilir: 24, 21, 18, 15. Her adımda 3 azalıyor, bu da doğrusal.'),
 b('Doğrusal olmayanı da gör: 2, 4, 8, 16','2’den 4’e: 2 arttı','4’ten 8’e: 4 arttı','adımlar eşit değil'),
 b('Tabloda x’ler de atlayabilir. x: 2, 5, 8 ve y: 10, 22, 34. Bir adım kaç?','x 3 artınca y 12 artıyor','x 1 artınca: 12 ÷ 3 = 4')],
 q('x: 0, 1, 2, 3 iken y: 7, 10, 13, ? oluyor. İlişki doğrusal. “?” kaçtır?',['14','16','20'],1,['1 eklenmiş. y’nin adımına bak: 7’den 10’a kaç?','20 = 13 + 7. Eklenecek olan ilk sayı değil, adım.'],'Evet: her adım 3, 13 + 3 = 16.'),
 [a('Sayıların arasına küçük oklar çiz, üstüne değişimi yaz: +3, +3, … Sonraki ok da +3.',tablo([['7','10','13','?'],['','+3','+3','+3']],w=(60,60,60,60)))],
 q('Bir bitki 4 günde 12 cm uzadı, hep aynı hızla uzuyor. Günde kaç santimetre uzar?',['8','48','3'],2,['12’den 4 çıkarılmış. 12 cm’yi 4 güne paylaştır.','Çarpılmış. Bir günlük, 4 günlükten küçük olmalı.'],'Evet: 12 ÷ 4 = 3.')),
P(B3_,'Tabloyu tek satırla yazmak',[
 a('Depoyu 100. dakikaya kadar tabloda yazmak uzun sürer. Tek satırlık bir kural bulalım.'),
 b('Dakikaları açalım.','0. dakika: 20','1. dakika: 20 + 5 · 1','2. dakika: 20 + 5 · 2','3. dakika: 20 + 5 · 3'),
 a('x. dakikada: y = 20 + 5x. Çoğu kez x’li olan başa yazılır: **y = 5x + 20**.'),
 a('İki sayının işi ayrı. **5, bir adımdaki değişim**. **20, başlangıç**, yani x = 0 iken olan.',tablo([['y = 5x + 20','5 artar','20’den'],['y = −3x + 24','3 azalır','24’ten']],['kural','her adım','başlar'],w=(120,80,80))),
 b('Kuralı kullanalım: 12. dakikada kaç litre?','x yerine 12: y = 5 · 12 + 20','60 + 20 = 80 litre'),
 b('Tersini de sorarlar: ne zaman 95 litre olur?','y yerine 95: 95 = 5x + 20','75 = 5x','x = 15. dakika'),
 b('Başlangıç tabloda yoksa geri git: x = 2 iken 10, adım 4.','x = 1: 10 − 4 = 6','x = 0: 6 − 4 = 2','y = 4x + 2')],
 q('30 cm’lik mum saatte 2 cm kısalıyor. x saat sonraki boyu y hangisidir?',['y = 30x − 2','y = 2x + 30','y = 30 − 2x'],2,['Yerleri karışmış. Her saat değişen 2, başlangıç 30.','Mum kısalıyor, boyu azalmalı.'],'Evet: 30’dan başlar, her saat 2 eksilir.'),
 [b('Kuralı iki sayıyla sına.','x = 0: boy 30 olmalı','x = 1: boy 28 olmalı','ikisini de veren şık doğrudur')],
 q('x = 1 iken y = 8, x = 2 iken y = 11, x = 3 iken y = 14. Kural hangisidir?',['y = 3x + 5','y = 3x + 8','y = 8x + 3'],0,['8, x = 1’deki değer. Başlangıç için bir adım geri git.','Adım 3. x’in önüne adım yazılır.'],'Evet: adım 3, x = 0 iken 8 − 3 = 5.')),
P(B3_,'Kuraldan çizgiye: grafik',[
 a('y = 2x + 2 kuralını resme çevirelim. Birkaç x seç, y’lerini bul.',tablo([['x','0','1','2'],['y','2','4','6']],w=(50,60,60,60))),
 a('Her sütun bir **nokta**: (0, 2), (1, 4), (2, 6). Bunları işaretle.',koord(-2,4,-2,7,20,[(0,2,'(0, 2)'),(1,4,'(1, 4)'),(2,6,'(2, 6)')],ady=2)),
 a('Noktalar aynı hizada. Cetvelle birleştir: bir **doğru** çıkar. “Doğrusal” sözü buradan gelir.',koord(-2,4,-2,7,20,[(0,2,''),(1,4,''),(2,6,'')],[(-1,0,2.5,7)],ady=2)),
 a('Doğrunun üstündeki **her** nokta kurala uyar. Üstünde olmayan uymaz.'),
 b('(5, 12) bu doğrunun üstünde mi? Yerine koy.','x = 5: y = 2 · 5 + 2','y = 12, tuttu','evet, üstünde'),
 b('(a, 7) noktası y = 3x − 5 doğrusunun üstünde. a kaç?','x yerine a, y yerine 7','7 = 3a − 5','12 = 3a, a = 4'),
 a('Doğru çizmek için **iki nokta yeter**. Üçüncüyü kontrol için bul.')],
 q('Hangi nokta y = 4x − 1 doğrusunun üstündedir?',['(2, 7)','(7, 2)','(2, 8)'],0,['x ile y yer değişmiş. İlk sayı x’tir.','−1 unutulmuş: 4 · 2 = 8, sonra 1 çıkar.'],'Evet: 4 · 2 − 1 = 7.'),
 [a('Doğru bir yol, kural da kapıdaki görevli. Noktanın ilk sayısını kurala ver. Çıkan sayı ikinci sayıysa içeridesin.')],
 q('(3, b) noktası y = 2x + 5 doğrusunun üstündedir. b kaçtır?',['−1','11','10'],1,['3, y yerine konmuş. İlk sayı x’tir.','3, 2 ve 5 toplanmış. 2x çarpmadır: 2 · 3.'],'Evet: 2 · 3 + 5 = 11.')),
P(B3_,'Eksenleri nerede keser?',[
 a('Doğruyu çizmenin en rahat yolu, eksenleri kestiği iki noktayı bulmaktır. Örnek: 2x + 3y = 12.'),
 a('y ekseninin üstünde sağa sola gidilmez, yani **x = 0**. x ekseninin üstünde yukarı aşağı gidilmez, yani **y = 0**.'),
 b('x = 0 yaz.','2 · 0 + 3y = 12','3y = 12, y = 4','nokta (0, 4): y ekseninde'),
 b('y = 0 yaz.','2x + 3 · 0 = 12','2x = 12, x = 6','nokta (6, 0): x ekseninde'),
 a('İki noktayı birleştir.',koord(-1,7,-1,5,28,[(0,4,'(0, 4)'),(6,0,'(6, 0)',4,-10)],[(-.5,13/3,6.4,-4/15)])),
 a('En sık yanlış noktayı ters eksene koymaktır. x = 0 yazınca bulduğun **y’dir**, y eksenine konur.'),
 a('y = 2x gibi sayısı olmayan doğruda ikisi de (0, 0) çıkar: doğru orijinden geçer. O zaman x = 1 yazıp bir nokta daha bul: (1, 2).')],
 q('3x + 5y = 30 doğrusu **x eksenini** hangi noktada keser?',['(6, 0)','(0, 6)','(10, 0)'],2,['x = 0 yazılmış: 5y = 30. x ekseninde y = 0’dır.','Bu y eksenini kestiği nokta. x ekseninde ikinci sayı 0 olur.'],'Evet: y = 0, 3x = 30, x = 10.'),
 [a('Parmağınla ört. “y = 0” deyince 5y’yi ört. Kalan: 3x = 30. “x = 0” deyince 3x’i ört. Kalan: 5y = 30.'),
  a('Hangi harfi örttüysen o 0’dır. Bulduğun sayı öteki harfin yerine yazılır.')],
 q('y = 3x − 9 doğrusu y eksenini hangi noktada keser?',['(0, −9)','(3, 0)','(0, 9)'],0,['Bu x eksenini kestiği nokta. y ekseninde x = 0’dır.','İşaret kaybolmuş: 3 · 0 − 9.'],'Evet: x = 0 yazınca y = −9.')),
P(B3_,'y’yi yalnız bırakmak',[
 a('2y − 6x = 8 de bir doğrudur. Ama her adımda y ne kadar değişiyor, bu yazılıştan görünmez. **y’yi yalnız** bırakalım.'),
 b('Denklem çözer gibi. Bu kez y yalnız kalacak.','2y − 6x = 8','2y = 6x + 8','her terimi 2’ye böl','y = 3x + 4'),
 a('Bölerken **üç terim de** bölünür: 2y, 6x ve 8. Yalnız birini bölmek dengeyi bozar.'),
 b('Tam bölünmezse kesir kalsın: 3y − 2x = 12','3y = 2x + 12','3’e böl: y = {{2|3}}x + 4'),
 a('{{2|3}}x, “x’in üçte ikisi” demek. x yerine 3 koy: {{2|3}} · 3 = 2. Yani 3’e böl, 2 ile çarp.',tablo([['x','0','3','6'],['y','4','6','8']],w=(50,60,60,60))),
 b('y eksiliyse: 4x − y = 7','−y sağa, 7 sola geçsin','4x − 7 = y','y = 4x − 7')],
 q('2y = 10x + 6 denkleminde y yalnız kalınca ne olur?',['y = 5x + 6','y = 5x + 3','y = 10x + 3'],1,['6 bölünmemiş. Her terim 2’ye bölünür.','10x bölünmemiş. Her terim 2’ye bölünür.'],'Evet: 10x ÷ 2 = 5x, 6 ÷ 2 = 3.'),
 [a('İki y, 10 tane x ve 6 bozukluk ediyor. Yarısını al: bir y, 5 tane x ve 3 bozukluk eder.',cubuk([('y',1,'c-dolu2'),('y',1,'c-dolu2')],'hepsi 10x + 6'))],
 q('y + 3x = 5 denkleminde y yalnız kalınca ne olur?',['y = 3x + 5','y = 3x − 5','y = −3x + 5'],2,['3x karşıya geçerken işareti değişmeli.','3x’in işareti değişmeli, 5 yerinde duruyor, onunki değişmez.'],'Evet: +3x karşıda −3x oldu.')),
P(B4_,'Rampa ne kadar dik?',[
 a('İki rampa düşün. Birinde 5 metre yürüyünce 1 metre yükseliyorsun. Ötekinde 5 metre yürüyünce 4 metre. Hangisi zor? İkincisi, çünkü daha **dik**.'),
 a('Dikliği sayıyla söyleriz. Adı **eğim**. İki uzunluk ister: ne kadar **yatay** gittin, ne kadar **dikey** çıktın.',ucgen(6,3,28,'yatay 6 m','dikey 3 m')),
 a('Eğim = **dikey bölü yatay**. “1 metre ileri gidince kaç metre çıkıyorum?” sorusunun cevabıdır.'),
 b('Şekildeki rampa için:','dikey 3, yatay 6','{{3|6}} = {{1|2}}','1 metre ilerleyince yarım metre çıkıyor'),
 a('Yatay, rampanın **eğik uzunluğu değildir**. Yerdeki düz mesafedir. Soru ikisini de verirse yatayı seç.'),
 b('Karşılaştırırken böl ya da altları eşitle: {{3|4}} ile {{4|5}}','ortak alt 20: {{15|20}} ve {{16|20}}','{{4|5}} biraz daha dik')],
 q('Bir rampa yatayda 8 m, dikeyde 2 m. Eğimi kaçtır?',['4','{{1|4}}','{{1|5}}'],1,['Yatay, dikeye bölünmüş. Dikey üstte olacak.','Alta 8 + 2 yazılmış. Alta yalnız yatay yazılır.'],'Evet: {{2|8}} = {{1|4}}.'),
 [a('Merdiven basamağı gibi bak. Basamak yüksekse zordur: yükseklik **üste**. Basamak genişse rahattır: genişlik **alta**.',ucgen(8,2,24,'yatay 8','dikey 2'))],
 q('Bir rampa yatayda 10 m, dikeyde 4 m. Eğimi kaçtır?',['{{5|2}}','{{2|7}}','{{2|5}}'],2,['Yatay, dikeye bölünmüş. Dikey üstte olacak.','Alta 10 + 4 yazılmış. Alta yalnız yatay yazılır.'],'Evet: {{4|10}} = {{2|5}}.')),
P(B4_,'Eğim belli, uzunluk soruluyor',[
 b('Rampanın eğimi {{1|12}}, yüksekliği 45 cm. Yatay uzunluğu kaç cm?','{{1|12}}: 1 yukarı için 12 ileri','45 yukarı için 45 · 12','540 cm'),
 b('Üstte 1 yoksa kesri genişlet: eğim {{3|4}}, yükseklik 9 m.','3 kaç ile çarpılınca 9 olur? 3','altı da 3 ile çarp: 4 · 3 = 12','{{3|4}} = {{9|12}}: yatay 12 m'),
 a('Şimdi tersi: yatay belli, yükseklik soruluyor. Eğim {{2|5}} ise 1 metre ilerleyince {{2|5}} metre çıkarsın.',ucgen(5,2,30,'5 ileri','2 yukarı')),
 b('6 metre ilerleyince 6 tane {{2|5}} çıkarsın.','6 · 2 = 12','12 ÷ 5 = 2,4 m'),
 a('Kısası: **dikey = yatay · eğim**.'),
 a('Çatı ortadan iki yana iniyorsa yatay, genişliğin **yarısıdır**. Tepenin yerden yüksekliği sorulursa duvarı da ekle.',cati()),
 b('Genişlik 20 m, duvar 3 m, çatının eğimi {{2|5}}. Tepe yerden kaç metre yüksekte?','yatay: 20 ÷ 2 = 10','çatının yükselişi: 10 · {{2|5}} = 4','yerden: 3 + 4 = 7 m')],
 q('Eğimi {{1|3}} olan rampanın yüksekliği 5 m. Yatay uzunluğu kaç metredir?',['15','8','3'],0,['5 ile 3 toplanmış. Her 1 yukarı için 3 ileri gidilir.','3, 1 metre yükseklik için gereken yatay. Yükseklik 5.'],'Evet: 5 · 3 = 15.'),
 [a('Bir basamak çiz: 1 yukarı, 3 ileri. 5 metre çıkmak için bu basamaktan 5 tane koyacaksın. Kaç metre ileri gittin?',ucgen(3,1,40,'3 ileri','1 yukarı'))],
 q('Eğimi {{3|5}} olan rampanın yatay uzunluğu 20 m. Yüksekliği kaç metredir?',['12','60','4'],0,['20 · 3 yapılmış ama 5’e bölünmemiş.','20’de kaç tane 5 olduğu bulunmuş. Her birinde 3 metre çıkılır.'],'Evet: 20 ÷ 5 = 4, 4 · 3 = 12.')),
P(B4_,'Doğrunun eğimi ve işareti',[
 a('Koordinattaki doğrunun da eğimi vardır. Doğru üstünden **iki nokta** seç, soldakinden sağdakine yürü.'),
 a('Burada (1, 1)’den (3, 5)’e gidiyoruz: 2 sağa, 4 yukarı.',koord(-1,5,-1,6,24,[(1,1,'(1, 1)',8,16),(3,5,'(3, 5)',8,14)],[(0,-1,3.5,6)],[ok(1,1,3,1),ok(3,1,3,5)])),
 b('Eğim:','dikey 4, yatay 2','4 ÷ 2 = 2','1 sağa, 2 yukarı'),
 a('Doğru sağa giderken **iniyorsa** eğim **eksi** olur. Çünkü yukarı değil aşağı gittin.',koord(-1,4,-1,5,26,[(0,4,'(0, 4)'),(2,0,'(2, 0)',8,-8)],[(-.25,4.5,2,0)],[ok(0,4,0,0),ok(0,0,2,0)])),
 b('Bu doğruda 2 sağa, 4 **aşağı** gidiliyor.','dikey −4, yatay 2','−4 ÷ 2 = −2'),
 b('Çizmeden de olur: y’lerin farkı bölü x’lerin farkı. (−4, 1) ile (2, 4)','y’ler: 4 − 1 = 3','x’ler: 2 − (−4) = 2 + 4 = 6','{{3|6}} = {{1|2}}'),
 a('İki farkta da **aynı noktadan** başla. Yatay düz doğruda hiç çıkılmaz, eğim **0**. Dimdik doğruda yatay 0’dır, 0’a bölünmez: eğimi **yoktur**.')],
 q('(1, 2) ve (4, 8) noktalarından geçen doğrunun eğimi kaçtır?',['{{1|2}}','6','2'],2,['Yatay, dikeye bölünmüş. y farkı üstte olmalı.','Yalnız y farkı alınmış. x farkına da böl: 3.'],'Evet: 6 ÷ 3 = 2.'),
 [b('Küçük bir tablo aç.','x: 1’den 4’e, 3 sağa','y: 2’den 8’e, 6 yukarı','3 adımda 6 çıktı, 1 adımda kaç?')],
 q('(0, 6) ve (3, 0) noktalarından geçen doğrunun eğimi kaçtır?',['2','−2','−{{1|2}}'],1,['Büyüklük doğru. Doğru sağa giderken iniyor.','Kesir ters. Dikey 6, yatay 3.'],'Evet: 3 sağa, 6 aşağı: −2.')),
P(B4_,'Eğimi denklemden okumak',[
 a('y = 2x + 3 doğrusunda x 1 artınca y kaç artar? Deneyelim.',tablo([['x','0','1','2'],['y','3','5','7']],w=(50,60,60,60))),
 a('Her adımda 2 artıyor. “1 sağa gidince kaç çıkıyorum?” sorusu da eğimdi. Demek ki eğim, **x’in önündeki sayıdır**.'),
 a('Genel yazılışı y = mx + n. **m eğim**, **n y eksenini kestiği yer**. Çünkü x = 0 yazınca geriye n kalır.'),
 a('Ama bu okuma yalnız **y yalnızken** çalışır. 2y = 6x + 4’te eğim 6 değildir.'),
 b('Önce y’yi yalnız bırak.','2y = 6x + 4','2’ye böl: y = 3x + 2','eğim 3'),
 b('Birlikte: 3x + 4y = 24','4y = −3x + 24','y = −{{3|4}}x + 6','eğim −{{3|4}}, y eksenini 6’da keser'),
 a('x’in önünde sayı yoksa 1 vardır: y = x − 5’in eğimi 1. x hiç yoksa, y = 4 gibi, doğru yataydır, eğimi 0.')],
 q('y = −4x + 7 doğrusunun eğimi kaçtır?',['−4','7','4'],0,['7, y eksenini kestiği yer. Eğim x’in önündeki sayı.','Eksi unutulmuş. İşaret sayıya aittir.'],'Evet: x’in önündeki −4.'),
 [b('İki değer koyup bak.','x = 0: y = 7','x = 1: y = −4 + 7 = 3','7’den 3’e: 4 **azaldı**')],
 q('2y − 8x = 10 doğrusunun eğimi kaçtır?',['8','4','−8'],1,['y yalnız değil, önünde 2 var. Önce 2’ye böl.','8x karşıya artı geçer, sonra her terim 2’ye bölünür.'],'Evet: y = 4x + 5.')),
P(B4_,'Çizgiden denkleme dönmek',[
 a('Bu kez doğru çizilmiş, denklemi soruluyor. İki şey gerek: **y eksenini nerede kesiyor** ve **eğim kaç**.',koord(-3,4,-1,5,28,[(0,1,'',9,14),(2,4,'(2, 4)',-8,-6)],[(-2/3,0,8/3,5)],[ok(0,1,2,1),ok(2,1,2,4),yz(1,1,'2',dy=14),yz(2,2.5,'3','start',dx=8,dy=4)])),
 b('Şekle bak.','y eksenini 1’de kesiyor: n = 1','2 sağa, 3 yukarı: m = {{3|2}}','y = {{3|2}}x + 1'),
 b('Bulduğunu sına: (2, 4) kurala uyuyor mu?','{{3|2}} · 2 = 3','3 + 1 = 4, tuttu'),
 b('Şekil yoksa: eğimi 2, (3, 10)’dan geçen doğru.','y = 2x + n','10 = 2 · 3 + n','10 = 6 + n, n = 4','y = 2x + 4'),
 b('Yalnız iki nokta varsa: (1, 5) ile (3, 11)','eğim: 6 ÷ 2 = 3','5 = 3 · 1 + n, n = 2','y = 3x + 2'),
 a('Eğim ve n’yi karıştırma. n’yi doğrunun **y ekseninin** üstündeki yerinden okursun. x eksenini kestiği sayı n değildir.')],
 q('Doğru y eksenini 6’da kesiyor. 1 sağa gidince 2 aşağı iniyor. Denklemi hangisidir?',['y = 6x − 2','y = 2x + 6','y = −2x + 6'],2,['Yerleri karışmış. x’in önüne eğim yazılır.','İniyorsa eğim eksi olur.'],'Evet: eğim −2, kestiği yer 6.'),
 [a('İki boşluk doldur: y = □x + □. İlk kutu “bir adımda ne oluyor”, ikinci kutu “nereden başlıyor”.',koord(-1,4,-1,6,20,[(0,6,'6',-9,4),(1,4,'')],[(0,6,3.5,-1)],[ok(0,6,1,6),ok(1,6,1,4)],yaz=False))],
 q('Eğimi 3 olan doğru (2, 7) noktasından geçiyor. Denklemi hangisidir?',['y = 3x + 1','y = 3x + 7','y = 7x + 3'],0,['7, y eksenini kestiği yer değil. (2, 7)’yi yerine koy: 7 = 6 + n.','Eğim x’in önüne yazılır: 3.'],'Evet: 7 = 3 · 2 + n, n = 1.')),
P(B4_,'Grafik bir hikâye anlatır',[
 a('Sınavda eksenlerde sayılar değil, işler yazar: yatayda süre, dikeyde su, şarj, yol. **Önce eksenlerin adını oku.**'),
 a('Şarj grafiği: 0. saatte 100, 3. saatte 76.',grafik(4,110,(0,3),(76,100),[('c-vurgu',[(0,100),(4,68)])],[(0,100),(3,76)],'saat','şarj (%)')),
 b('Eğim burada **hız** demek.','3 saatte 100 − 76 = 24 azaldı','saatte 24 ÷ 3 = 8 azalır','y = 100 − 8x'),
 b('Ne zaman yüzde 20’ye düşer?','20 = 100 − 8x','8x = 80','x = 10. saat'),
 a('Çizginin hâli ne olduğunu söyler. Dik çizgi hızlı değişim, yatay çizgi **hiç değişmiyor** demektir.',grafik(10,140,(0,4,7,10),(80,110),[('c-vurgu',[(0,0),(4,80),(7,80),(10,110)])],(),'dakika','litre',[(1.1,62,'hızlı'),(5.5,92,'duruyor'),(8.9,68,'yavaş')])),
 a('Dikkat: çizgi yatayken su **bitmiş değil**, aynı kalmıştır. Musluk kapalı, su duruyor. Çizgi 0’a inmez.'),
 b('Aynı anda hem doluyor hem boşalıyorsa **farkı** al. Dakikada 20 litre giriyor, 10 litre çıkıyor.','20 − 10 = 10','depo dakikada 10 litre dolar')],
 q('Bir havuzda 0. dakikada 50 litre, 5. dakikada 90 litre su var, sabit hızla doluyor. Dakikada kaç litre doluyor?',['18','8','40'],1,['90, 5’e bölünmüş. Baştaki 50 litreyi çıkar.','40, 5 dakikadaki artış. Bir dakikayı bul.'],'Evet: 40 ÷ 5 = 8.'),
 [a('İki soru sor. Ne kadar **değişti**? 50’den 90’a. Kaç dakikada? Değişimi dakikaya paylaştır.',cubuk([('50 vardı',50,'c-dolu3'),('40 doldu',40,'c-dolu2')],'5. dakikada 90'))],
 q('Yol-süre grafiğinde çizgi 2. ile 3. saat arasında yatay. Bu ne demektir?',['Araç geri dönmüştür.','Araç hızlanmıştır.','Araç durmuştur.'],2,['Geri dönseydi çizgi aşağı inerdi.','Hızlansaydı çizgi dikleşirdi.'],'Evet: yol değişmiyor, araç yerinde.')),
P(B5_,'İki çizgi kesişirse',[
 a('A deposu boşalıyor, B doluyor. Çizgiler kesiştiği an ikisinde de **aynı miktar** su vardır.',grafik(36,240,(0,10,30),(20,80,120),[('c-vurgu',[(0,120),(30,0)]),('c-cizgi',[(0,20),(34,224)])],[(10,80)],'dakika','litre',[(24,42,'A'),(26,200,'B')])),
 a('Soru: A boşaldığı an B’de kaç litre var? Grafikten okuduklarını yaz: A 120’den başlıyor, 30. dakikada bitiyor. B 20’den başlıyor. 10. dakikada kesişiyorlar.'),
 b('Önce A. Her şeyi biliniyor.','30 dakikada 120 litre: dakikada 4','10. dakikada: 120 − 40 = 80'),
 b('Kesişmede B de 80. Şimdi B’nin hızı.','20’den 80’e: 60 litre','10 dakikada 60: dakikada 6','y = 6x + 20'),
 b('A, 30. dakikada boşaldı. B o an:','6 · 30 + 20','180 + 20 = 200 litre'),
 a('Yol hep bu: iki bilgisi olan çizgiden başla, **kesişme noktasıyla** ötekine geç.'),
 b('Denklemler verilmişse kesiştikleri yerde y’ler eşittir: y = 3x + 2 ile y = x + 8','3x + 2 = x + 8','2x = 6, x = 3','y = 3 + 8 = 11, nokta (3, 11)')],
 q('İki yazıcı 10. dakikada eşit sayıda sayfa basmış. Birincisi dakikada 6 sayfa, baştan beri basıyor. İkincisi 4. dakikada başladı. İkincisi dakikada kaç sayfa basar?',['6','15','10'],2,['Sayfalar eşit ama süreleri farklı. İkincisi 6 dakika bastı.','60, 4’e bölünmüş. 4. dakikada **başladı**; kaç dakika bastı?'],'Evet: 60 sayfa, 6 dakika: 10.'),
 [b('Birinciden bilgiyi al, ikinciye taşı.','birinci: 10 · 6 = 60 sayfa','ikinci de 60 sayfa','ikincinin süresi: 10 − 4 = 6 dakika','60 ÷ 6 = …')],
 q('A: y = 2x + 10, B: y = 5x + 1. Grafikleri hangi x değerinde kesişir?',['3','9','11'],0,['Yalnız sayılar çıkarılmış. 3x = 9’u da çöz.','10 ile 1 toplanmış. 2x + 10 = 5x + 1 yaz.'],'Evet: 9 = 3x, x = 3. İkisi de 16.')),
P(B5_,'Biri sonradan başlarsa',[
 a('İki yazıcı var. İkincisi 4 dakika **geç** başlıyor. x. dakikada birinci x dakika, ikinci x − 4 dakika çalışmıştır.',tablo([['10. dakika','10','6'],['28. dakika','28','24'],['x. dakika','x','x − 4']],['an','birinci','ikinci'],w=(100,80,80))),
 b('İkinci yazıcı dakikada 10 sayfa basıyor. 240. sayfa kaçıncı dakikada çıkar?','10(x − 4) = 240','10’a böl: x − 4 = 24','x = 28. dakika'),
 a('Hız bazen ters söylenir: “Asansör her katı 3 saniyede geçiyor.” 12 saniyede 12 ÷ 3 = 4 kat. x saniyede **{{x|3}}** kat.'),
 a('İkisi birden: A asansörü 14. kattan iniyor, her kat 2 saniye. B asansörü 3 saniye geç, 0. kattan çıkıyor, her kat 3 saniye. Nerede buluşurlar?'),
 b('x saniye sonra kaçıncı kattalar?','A iniyor: 14 − {{x|2}}','B çıkıyor: {{x − 3|3}}'),
 b('Buluştukları an katlar eşittir. Ekok 6 ile çarp.','14 − {{x|2}} = {{x − 3|3}}','84 − 3x = 2(x − 3)','84 − 3x = 2x − 6','90 = 5x, x = 18'),
 b('Kat soruluyor, x’i yerine koy.','A: 14 − 18 ÷ 2 = 14 − 9 = 5','B: (18 − 3) ÷ 3 = 5, tuttu','5. katta')],
 q('Bir musluk 5 dakika geç açılıyor, dakikada 8 litre akıtıyor. x. dakikada kaç litre akıtmış olur? (x > 5)',['8x − 5','8(x − 5)','8(x + 5)'],1,['Yalnız 5 litre eksiltilmiş. Eksilen 5 litre değil, 5 **dakika**.','Geç açılan daha az çalışır. Süre artmaz, azalır.'],'Evet: x − 5 dakika çalıştı, her dakika 8 litre.'),
 [b('Birkaç dakikayı elle say.','5. dakika: yeni açıldı, 0 litre','6. dakika: 8 litre','7. dakika: 16 litre','şıklara x = 7 koy, 16 vereni bul')],
 q('Bir makine 2 dakika geç başlıyor, dakikada 6 metre kurdele kesiyor. 48. metre kaçıncı dakikada tamamlanır?',['8','6','10'],2,['8, makinenin çalıştığı süre. Başlamadan geçen 2 dakikayı da kat.','8’den 2 çıkarılmış. Makine geç başladı, iş daha geç biter.'],'Evet: 6(x − 2) = 48, x − 2 = 8, x = 10.')),
P(B5_,'Bir de tane başına hesap',[
 a('“4 sandalyelik istif 100 cm, 7 sandalyelik istif 118 cm. 20 sandalyelik istif kaç cm?”'),
 a('Sandalyeler iç içe geçiyor. O yüzden 100 ÷ 4 yapamazsın. İlk sandalye tam boy, ötekiler yalnız **biraz ekliyor**.',S(130,*[R(120,96-i*16,80,12,'c-dolu2') for i in range(4)],R(120,108,80,14,'c-dolu',2),T(212,119,'ilk: tam boy',13,a='start'),T(212,75,'her biri aynı ek',13,a='start'))),
 b('Farka bak.','7 − 4 = 3 sandalye','118 − 100 = 18 cm','biri 18 ÷ 3 = 6 cm ekler'),
 b('Geri giderek tek sandalyeyi bul.','4 sandalyede 3 ek var','100 − 3 · 6 = 82 cm'),
 b('n sandalyede n − 1 ek olur. 20 sandalye için:','82 + 19 · 6','82 + 114 = 196 cm'),
 a('Bunun aynısı iki ölçüsü verilen her soruda çalışır: **farkı farka böl**, bir adımı bul, sonra ileri ya da geri yürü.')],
 q('3 bardaklık istif 16 cm, 5 bardaklık istif 20 cm. Her yeni bardak istife kaç santimetre ekler?',['4','2','5'],1,['4 cm, iki bardağın eklediği. Birini bul.','16, 3’e bölünmüş gibi. İlk bardak tam boydur. Farklara bak: 20 − 16 ve 5 − 3.'],'Evet: 4 cm, 2 bardak: biri 2 cm.'),
 [a('3 bardaktan 5 bardağa çıktın: iki bardak koydun. Boy 16’dan 20’ye çıktı. İki bardağın payı bu.',tablo([['3 bardak','16 cm'],['4 bardak','?'],['5 bardak','20 cm']],w=(110,100)))],
 q('Aynı istifte 10 bardak olursa boy kaç santimetre olur? (5 bardak 20 cm, her bardak 2 cm ekliyor.)',['40','22','30'],2,['Boy ikiye katlanmış. İlk bardak bir kez tam boy sayılır, ötekiler 2’şer ekler.','Yalnız bir bardak eklenmiş. 5’ten 10’a kaç bardak var?'],'Evet: 5 bardak daha, 5 · 2 = 10, 20 + 10 = 30.')),
P(B5_,'Koordinatta alan ve uzaklık',[
 a('3x + 4y = 24 doğrusu ile eksenler arasında bir üçgen kalır. Alanı kaç birimkare?'),
 b('Köşeleri bul.','y = 0: 3x = 24, x = 8','x = 0: 4y = 24, y = 6'),
 a('Üçgenin bir kenarı eksende 8, ona dik kenarı 6.',koord(0,9,0,7,24,[(8,0,'',9,-8),(0,6,'',9,-8)],[(0,6,8,0)],[lambda X,Y:f"<polygon class='c-dolu' points='{X(0):g},{Y(0):g} {X(8):g},{Y(0):g} {X(0):g},{Y(6):g}' style='opacity:.6'/>"],adx=2,ady=2)),
 a('8’e 6 dikdörtgeni köşeden köşeye kesersen iki eş üçgen çıkar. Demek ki **dik kenarları çarp, 2’ye böl**.'),
 b('Alan:','8 · 6 = 48','48 ÷ 2 = 24 birimkare'),
 a('Planın birimi varsa çevirmeyi unutma. 1 birim 10 m ise 1 birimkare 10 · 10 = **100** m^{2} eder, 10 değil.'),
 b('Aynı hizadaki noktaların arası farktır: (12, 8) ile (12, 3)','x’ler aynı, biri ötekinin üstünde','8 − 3 = 5 birim','1 birim 50 m ise 250 m')],
 q('x + y = 6 doğrusu ile eksenler arasındaki üçgenin alanı kaç birimkaredir?',['36','18','12'],1,['36, bütün karenin alanı. Üçgen onun yarısı.','6 ile 6 toplanmış. Alan için çarp, sonra 2’ye böl.'],'Evet: 6 · 6 ÷ 2 = 18.'),
 [a('6’ya 6 bir kare çiz, köşeden köşeye kes. Üçgen, karenin yarısı.',koord(0,7,0,7,20,[(6,0,''),(0,6,'')],[(0,6,6,0)],[lambda X,Y:f"<polygon class='c-dolu' points='{X(0):g},{Y(0):g} {X(6):g},{Y(0):g} {X(0):g},{Y(6):g}' style='opacity:.6'/>"],adx=2,ady=2))],
 q('Planda 1 birim 5 metredir. 3 birimkarelik bölge kaç metrekaredir?',['15','30','75'],2,['1 birimkare 5 m^{2} değil. Kenarı 5 m olan kare kaç m^{2}?','5 iki kez toplanmış. 1 birimkare 5 · 5 = 25 m^{2}.'],'Evet: 3 · 25 = 75.')),
P(B5_,'Kenarları x’li şekiller',[
 a('“Dikdörtgenin uzun kenarı kısa kenarının 2 katından 3 cm fazla. Çevresi 36 cm. Alanı kaç?”'),
 a('Kısa kenara x de. Uzun kenar: 2 katı 2x, 3 fazlası **2x + 3**. Şekli çiz, üstüne yaz.',S(112,R(80,24,160,60,'c-dolu',0),T(160,16,'2x + 3',14),T(70,58,'x',14,a='end'),T(160,102,'çevre 36',14))),
 b('Çevre, dört kenarın toplamıdır.','kısa artı uzun: 3x + 3','iki kez: 2(3x + 3) = 36','6x + 6 = 36','x = 5'),
 b('Soru alanı istiyor.','kısa 5, uzun 2 · 5 + 3 = 13','5 · 13 = 65 cm^{2}'),
 a('Köşelerden kare kesilirse her kenardan **iki kez** eksilir. 4 cm’lik kare kesince x, x − 8 olur. Bir köşe solda, biri sağda.',S(116,R(80,10,160,90,'c-dolu',0),*[R(u,v,26,26,'c-dolu3',0) for u in (80,214) for v in (10,74)],*[T(u,v,'4',13) for u in (93,227) for v in (28,92)],T(160,60,'kalan: x − 4 − 4',14))),
 a('Kenarlar yukarı katlanınca kutu olur. Kutunun içine sığan yere **hacim** denir: uzunluk · genişlik · yükseklik. Yükseklik, kesilen karenin kenarıdır.'),
 a('x’i bulunca durma. Soru x’i değil **alanı, boyu, hacmi** soruyor olabilir. Son cümleye dön.')],
 q('Uzun kenarı kısa kenarından 4 cm fazla olan dikdörtgenin çevresi 28 cm. Kısa kenar kaç santimetredir?',['5','12','9'],0,['Yalnız iki kenar 28 sayılmış: 2x + 4 = 28. Çevrede dört kenar var.','9 uzun kenar. Soru kısayı istiyor.'],'Evet: 2(2x + 4) = 28, 4x = 20, x = 5.'),
 [a('28’in yarısı bir kısa bir uzun eder: 14. Uzundaki fazla 4’ü at: 10. İkiye böl.',cubuk([('x',5,'c-dolu2'),('x',5,'c-dolu2'),('4',4,'c-dolu3')],'kısa + uzun = 14'))],
 q('Üç kenarı da eşit olan (eşkenar) üçgenin kenarı x, karenin kenarı x − 3. Çevreleri eşit. x kaçtır?',['3','12','9'],1,['3, iki kenarın farkı. Çevreleri yaz: 3x = 4(x − 3).','9, karenin kenarı. Soru üçgenin kenarını istiyor.'],'Evet: 3x = 4x − 12, x = 12.')),
P(B5_,'Soruya nereden başlarım?',[
 a('Uzun bir hikâye gördüğünde sırayla git.',tablo([['1','Ne soruluyor? Altını çiz.'],['2','Bilinmeyene x de, yanına yaz.'],['3','Başta kaç? Her adımda kaç?'],['4','Denklemi kur, çöz.'],['5','Yerine koy, soruya dön.']],w=(36,240))),
 a('“Köyde hava 18 derece, köy 900 m yüksekte. Her 200 m çıkışta 1 derece düşüyor. Yaylada 6 derece. Yayla kaç metre yüksekte?”'),
 a('Sorulan: yaylanın yüksekliği. Bilinmeyen: x tane 200 metre çıkılmış olsun.'),
 b('Denklemi kur.','başta 18, her adımda 1 azalır','18 − x = 6','x = 12 adım'),
 b('Adımı metreye çevir, köyü ekle.','12 · 200 = 2400 m çıkıldı','900 + 2400 = 3300 m'),
 a('2400’de duran, **çıkılan yolu** bulmuş olur. Soru denizden yüksekliği sordu. Beşinci adım bunun için var.')],
 q('Fırın 25 derecede açıldı, dakikada 6 derece ısınıyor. Kaç dakika sonra 205 derece olur?',['30','34','180'],0,['25 derece çıkarılmamış. Fırın sıfırdan başlamadı.','180, gereken artış. Onu 6’ya böl.'],'Evet: 6x + 25 = 205, 6x = 180, x = 30.'),
 [b('Beş adımı doldur.','sorulan: dakika, x','başta 25, her dakika 6','6x + 25 = 205','6x = 180')],
 q('Bir kitabı ilk gün 20 sayfa, sonra her gün 15 sayfa okuyarak 95 sayfaya geldin. İlk gün **dahil** kaç gün okudun?',['5','7','6'],2,['5, ilk günden sonraki günler. İlk günü de say.','İlk gün iki kez sayılmış. Sonraki günleri bul, ilk günü bir kez ekle.'],'Evet: 75 ÷ 15 = 5 gün, bir de ilk gün: 6.')),
P(B5_,'Uzun soruyu birlikte çözelim',[
 a('“Telefonun şarjı %20 iken prize takıldı. Önce hızlı, sonra normal modda doldu. 50. dakikada %85 oldu. Hızlı mod ne zaman bitti?”'),
 a('Ek bilgi: normal modda 10 dakikada 5 artıyor. Hızlı modun eğimi, normalin 3 katı.',grafik(55,100,(0,50),(20,85),[('c-vurgu',[(0,20),(40,80),(50,85)])],[(0,20),(50,85)],'dakika','şarj (%)',[(16,58,'hızlı'),(46,96,'normal')])),
 b('**1.** Hızları bul.','normal: 5 ÷ 10 = 0,5','hızlı: 3 · 0,5 = 1,5'),
 b('**2.** Bilinmeyeni koy.','hızlı süre x dakika','kalan süre 50 − x dakika','toplam artış: 85 − 20 = 65'),
 b('**3.** Denklemi kur ve çöz.','1,5x + 0,5(50 − x) = 65','1,5x + 25 − 0,5x = 65','x + 25 = 65','x = 40. dakika'),
 b('**4.** Kontrol et.','hızlıda: 1,5 · 40 = 60, şarj 80','normalde 10 dakika: 5 artar','80 + 5 = 85, tuttu'),
 a('Toplamı bilinen iki süre varsa birine x, ötekine **toplam − x** de. Bu derste öğrendiklerinin hepsi burada bir araya geldi.')],
 q('Bir araç toplam 5 saat gitti. x saatini hızlı gitti, kalanını yavaş. Yavaş gittiği süre hangisidir?',['x − 5','5 − x','5x'],1,['Ters olmuş. Toplamdan hızlıyı çıkar.','Çarpılmış. İki süre toplanınca 5 etmeli.'],'Evet: x ile 5 − x toplanınca 5 eder.'),
 [a('x yerine 2 koy. 2 saat hızlı gittiyse yavaş kaç saat? 3. Bunu nasıl buldun? 5 − 2.',cubuk([('x',2,'c-dolu2'),('?',3,'c-dolu')],'hepsi 5 saat'))],
 q('10 soruda doğruya 4, yanlışa 1 puan veriliyor. Boş yok, toplam 31 puan. Kaç doğru var? (x doğru, 10 − x yanlış)',['7','3','21'],0,['3, yanlış sayısı. Soru doğruyu istiyor.','3x = 21’de durulmuş. 3’e böl.'],'Evet: 4x + 10 − x = 31, 3x = 21, x = 7.')),
]

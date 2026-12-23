from ortak import *
B1_,B2_,B3_,B4_,B5_='Veri ve sütun grafiği','Çizgi grafiği','Daire grafiği','Hesap araçları','Hepsi birlikte'
RENK=['c-dolu','c-dolu2','c-dolu3','c-cizgi']
def eksen(son,buyuk,kucuk,bas,bir,h=130,yazma=False):
    Y=lambda v:24+h-h*(v-bas)/(son-bas);o=[T(6,13,bir,12,a='start')];v=bas
    while v<=son+1e-9:
        o.append(L(46,Y(v),310,Y(v),'c-ince'))
        if not yazma and abs((v-bas)/buyuk-round((v-bas)/buyuk))<1e-9:o.append(T(40,Y(v)+4,f'{v:g}'.replace('-','−'),12,a='end'))
        v+=kucuk
    o.append(L(46,24,46,24+h));return Y,o
def sutun(et,v,son,buyuk,kucuk,bir='',v2=None,ad=None,bas=0,oku=None,h=130):
    Y,o=eksen(son,buyuk,kucuk,bas,bir,h);n=len(et);g=264/n;w=min(34,g*.55) if not v2 else min(26,g*.36);tb=24+h
    for i,t in enumerate(et):
        c=46+g*(i+.5)
        if v2:
            for val,x,k in((v[i],c-w,'c-dolu'),(v2[i],c,'c-dolu2')):
                if val is not None:o.append(R(x,Y(val),w,tb-Y(val),k,0))
        elif v[i] is not None:o.append(R(c-w/2,Y(v[i]),w,tb-Y(v[i]),'c-dolu',0))
        else:o.append(T(c,tb-12,'?',18))
        o.append(T(c,tb+17,t,12))
        if oku==i:o.append(L(48,Y(v[i]),c-w/2,Y(v[i]),'c-vurgu'))
    o.append(L(46,tb,310,tb))
    if ad:o+=[R(90,tb+27,14,14,'c-dolu',0),T(110,tb+39,ad[0],13,a='start'),R(190,tb+27,14,14,'c-dolu2',0),T(210,tb+39,ad[1],13,a='start')]
    return S(tb+(48 if ad else 26),*o)
def cizgi(et,v,son,buyuk,kucuk,bir='',v2=None,ad=None,bas=0,h=130,oku=None,alt=None):
    Y,o=eksen(son,buyuk,kucuk,bas,bir,h);n=len(et);X=lambda i:62+i*234/(n-1);tb=24+h
    for s,k in((v,'c-vurgu'),(v2,'c-cizgi')):
        if not s:continue
        for i in range(len(s)-1):o.append(L(X(i),Y(s[i]),X(i+1),Y(s[i+1]),k))
        for i,q_ in enumerate(s):o.append(f"<circle class='{'c-dolu2' if k=='c-vurgu' else 'c-dolu'}' cx='{X(i):.1f}' cy='{Y(q_):.1f}' r='5'/>")
    if oku is not None:o+=[L(X(oku),tb,X(oku),Y(v[oku])+6),L(48,Y(v[oku]),X(oku)-6,Y(v[oku]))]
    o+= [T(X(i),tb+17,t,12) for i,t in enumerate(et)]
    if bas>=0:o.append(L(46,tb,310,tb))
    else:o.append(L(46,Y(0),310,Y(0)))
    if ad:o+=[L(80,tb+34,104,tb+34,'c-vurgu'),T(110,tb+39,ad[0],13,a='start'),L(180,tb+34,204,tb+34),T(210,tb+39,ad[1],13,a='start')]
    if alt:o.append(T(178,tb+39,alt,13))
    return S(tb+(48 if ad or alt else 26),*o)
def dai(d,cx=160,cy=92,r=82,bos=False):
    # d: [(ad, açı, alt yazı)], tepeden saat yönünde
    o=[];t=0;p=lambda a,k:(cx+k*math.sin(math.radians(a)),cy-k*math.cos(math.radians(a)))
    for i,(ad,ac,al) in enumerate(d):
        (x,y),(X,Y)=p(t,r),p(t+ac,r);o.append(f"<path class='{RENK[i%4]}' d='M{cx} {cy} L{x:.1f} {y:.1f} A{r} {r} 0 {int(ac>180)} 1 {X:.1f} {Y:.1f} Z'/>")
        u,w=p(t+ac/2,r*.62);o.append(T(u,w+(0 if al else 5),ad,12));
        if al:o.append(T(u,w+15,al,12))
        t+=ac
    return o
def daire(d):return S(186,*dai(d))
def iki_daire(a1,a2,y1,y2):return S(170,*dai(a1,82,72,64),*dai(a2,238,72,64),T(82,158,y1,13),T(238,158,y2,13))
def aci(d,yaz):
    return S(110,*[f"<path class='c-dolu2' d='M160 80 L230 80 A70 70 0 0 0 {160+70*math.cos(math.radians(d)):.1f} {80-70*math.sin(math.radians(d)):.1f} Z'/>"],T(160,104,yaz,14))
def yuz(n):
    return S(150,*[R(90+j*14,4+i*12,14,12,'c-dolu2' if i*10+j<n else 'c-cizgi',0) for i in range(10) for j in range(10)],T(160,144,f'100 kutudan {n}’i boyalı' if n==25 else f'100 kutudan {n} tanesi boyalı',14))
def denge(v,ort):
    g=280/len(v);o=[];m=max(v)
    for i,x in enumerate(v):
        X=20+g*i+g/2-18;H=90*x/m;o+=[R(X,104-H,36,H,'c-dolu',0),T(X+18,122,x,14)]
    y=104-90*ort/m;o+=[L(14,y,306,y,'c-vurgu'),L(14,104,306,104),T(160,144,f'çizgi: ortalama {ort}',14)];return S(152,*o)
def serit(p,alt,tek=False):
    top=sum(u for u,_ in p);x=20;o=[]
    for i,(u,t) in enumerate(p):w=280*u/top;o+=[R(x,10,w,34,('c-cizgi' if i else 'c-dolu2') if tek else RENK[i%4],0),T(x+w/2,32,t,13)];x+=w
    return S(74,*o,T(160,64,alt,14))
def oran(a1,b1,x,y):
    w=280/(a1+b1);return S(74,*[R(20+i*w,10,w,34,'c-dolu' if i<a1 else 'c-dolu2',0) for i in range(a1+b1)],T(20+a1*w/2,64,x,14),T(20+(a1+b1/2)*w,64,y,14))
def kap():
    return S(134,R(60,68,120,46,'c-dolu',0),R(100,18,40,50,'c-dolu2',0),T(120,48,'dar',13),T(120,96,'geniş',13),T(196,48,'su çabuk yükselir',13,a='start'),T(196,96,'su yavaş yükselir',13,a='start'),T(120,130,'altı geniş, üstü dar kap',13))
parca=[
P(B1_,'Veri nedir, nasıl toplanır?',[
 a('Sınıfta herkese “En sevdiğin meyve ne?” diye sordun. Aldığın her cevap bir bilgi. Toplanan bu bilgilere **veri** denir.'),
 a('Cevap geldikçe çentik atarsın. Dört dik çizgi, beşincisi üstlerine yatık. Böylece **beşer beşer** sayılır.',S(112,*[x for y,n in((8,7),(42,5),(76,3)) for x in [T(96,y+20,{8:'Elma',42:'Muz',76:'Kiraz'}[y],15,a='end')]+[z for i in range(n) for z in ([L(120+(i//5)*56+(i%5)*9,y+4,120+(i//5)*56+(i%5)*9,y+26)] if i%5<4 else [L(114+(i//5)*56,y+22,153+(i//5)*56,y+8)])]])),
 b('Çentikleri say.','elma: 5 + 2 = 7','muz: 5','kiraz: 3'),
 a('Çentikli tabloya **çetele tablosu**, sayıların yazıldığı tabloya **sıklık tablosu** denir. Sıklık, “kaç kez çıktı” demek.',tablo([['Elma','7'],['Muz','5'],['Kiraz','3']],['Meyve','Kişi sayısı'],w=(110,110))),
 a('Bütün sıklıkları toplarsan kaç kişiye sorduğunu bulursun: 7 + 5 + 3 = 15 kişi.'),
 a('Tablo sayıyı söyler, **grafik** ise resmini gösterir. Bu konuda üç resim öğreneceğiz: sütun, çizgi, daire.')],
 q('Tabloda çay 8, süt 6, ayran 4 kişi. Kaç kişiye sorulmuştur?',['3','8','18'],2,['3, içecek çeşidi. Kişileri bulmak için sayıları topla.','8, yalnız çay diyenler. Ötekileri de ekle.'],'Evet: 8 + 6 + 4 = 18.'),
 [a('Herkes sırayla bir çentik attı. Bütün çentikleri tek torbaya doldur ve say. Kaç çentik varsa o kadar kişi.')],
 q('Üst üste dolu iki beşlik çentik ve 3 ayrı çentik kaç kişidir?',['5','13','8'],1,['Çentik kümeleri sayılmış. Her dolu küme 5 kişidir.','Yalnız bir beşlik sayılmış. İki tane var.'],'Evet: 5 + 5 + 3 = 13.')),
P(B1_,'Sütun grafiğini tanıyalım',[
 a('Aynı meyveleri bu kez sütunlarla gösterelim. Çok olanın sütunu uzun.',sutun(['Elma','Muz','Kiraz'],[7,5,3],8,2,1,'Kişi sayısı')),
 a('Alttaki yatay çizgide **ne sayıldığı** yazar: elma, muz, kiraz. Buna yatay eksen denir.'),
 a('Soldaki dik çizgide **kaç tane** olduğu yazar. Buna düşey eksen denir. Üstündeki “Kişi sayısı” yazısını mutlaka oku.'),
 a('Bir sütunu okumak için **tepesinden sola** yürü. Vardığın sayı onun değeridir.',sutun(['Elma','Muz','Kiraz'],[7,5,3],8,2,1,'Kişi sayısı',oku=0)),
 b('Muzu birlikte okuyalım.','sütunun tepesini bul','sola yürü','4 ile 6’nın ortasına vardın: 5')],
 q('Grafiğe göre kaç kişi kedi demiştir?',['8','6','4'],1,['8 köpeğin sütunu. Alttaki adlara bak.','4 kuşun sütunu. Alttaki adlara bak.'],'Evet: kedinin tepesi 6’da.',sutun(['Köpek','Kedi','Kuş'],[8,6,4],10,2,2,'Kişi sayısı')),
 [a('Sütunu bir apartman say. En üst kata çık, pencereden sola bak. Karşındaki yazı kaçıncı katta olduğunu söyler.')],
 q('Aynı grafikte en az söylenen hayvan hangisidir?',['Köpek','Kedi','Kuş'],2,['Köpeğin sütunu en uzun. En az olanın sütunu en kısadır.','Kediden daha kısa bir sütun var.'],'Evet: en kısa sütun kuşun.',sutun(['Köpek','Kedi','Kuş'],[8,6,4],10,2,2,'Kişi sayısı'))),
P(B1_,'Çizgiler kaçar kaçar artıyor?',[
 a('Eksende her çizginin yanında sayı yazmaz. Yazmayanları **sen bulacaksın**.',sutun(['Pzt','Sal','Çar'],[30,50,40],60,20,10,'Satılan simit')),
 b('Burada 0, 20, 40, 60 yazıyor. Aralarda birer ince çizgi var.','0’dan 20’ye 2 adımda çıkılıyor','20 ÷ 2 = 10','her çizgi 10 artıyor'),
 a('Demek ki pazartesinin tepesi 20 ile 40’ın ortasında: **30** simit.'),
 b('Aradaki adım sayısı değişirse sonuç değişir. 0 ile 100 arasında 4 adım varsa:','100 ÷ 4 = 25','çizgiler: 25, 50, 75, 100'),
 a('Aradaki **çizgileri** değil, **adımları** say. İki yazılı sayı arasında 1 ince çizgi varsa 2 adım, 3 ince çizgi varsa 4 adım vardır.'),
 a('Sayılar hiç yazmıyorsa ama toplam verilmişse bütün sütunların **adımlarını topla**, toplamı ona böl. 12 adım 60 kitapsa bir adım 5 kitaptır.')],
 q('Eksende 0 ve 40 yazıyor, arada tek ince çizgi var. O çizgi kaçtır?',['1','20','10'],1,['Çizginin sırası söylenmiş. 40’ı adım sayısına böl.','Dört adım varmış gibi bölünmüş. Burada iki adım var.'],'Evet: iki adım, 40 ÷ 2 = 20.'),
 [a('Merdivene benzet. İkinci basamağın yüksekliği 40 ise ve basamaklar eşitse ilk basamak yarısı kadardır.')],
 q('Eksende 0 ve 80 yazıyor, arada 3 ince çizgi var. İlk ince çizgi kaçtır?',['20','40','27'],0,['Bu ortadaki çizgi. 4 adım var, birincisini bul.','80, 3’e bölünmüş. 3 çizgi 4 adım yapar.'],'Evet: 4 adım, 80 ÷ 4 = 20.')),
P(B1_,'Fark, toplam, kaç katı',[
 a('Sütunları okuyunca iş dört işleme kalır. Şu grafiğe bakalım: üç sınıfın okuduğu kitaplar.',sutun(['8-A','8-B','8-C'],[40,20,30],50,10,10,'Kitap sayısı')),
 b('“8-A, 8-B’den **kaç fazla**?” Bu, farktır: çıkar.','8-A: 40, 8-B: 20','40 − 20 = 20 fazla'),
 b('“Üçü **toplam** kaç?” Topla.','40 + 20 + 30','= 90 kitap'),
 b('“8-A, 8-B’nin **kaç katı**?” Büyüğü küçüğe böl.','40 ÷ 20','= 2 katı'),
 a('Bölme iki nokta ile de yazılır. 40 ÷ 20 ile 40 : 20 aynı şey. Sorularda ikisini de görürsün.'),
 a('“20 fazla” ile “2 katı” aynı şey değil. Biri çıkarma, öteki bölme. Sorudaki sözcüğe dikkat et.'),
 a('Çoğu soruda bir adım daha vardır. Kitap başına 5 puan verilse 8-A’nın puanı 40 × 5 = 200 olur. Önce **oku**, sonra **hesapla**.')],
 q('Kavun 60 kg, karpuz 20 kg satılmış. Kavun, karpuzun kaç katıdır?',['40','80','3'],2,['Fark bulunmuş. “Kaç katı” için böl.','Toplam bulunmuş. “Kaç katı” için böl.'],'Evet: 60 ÷ 20 = 3.'),
 [a('20’lik sütunu bir tuğla say. 60’lık sütunu yapmak için kaç tuğla üst üste koyarsın?',sutun(['Karpuz','Kavun'],[20,60],60,20,20,'kg'))],
 q('Pazartesi 45, salı 30 ekmek satılmış. Tanesi 10 TL. Pazartesi kaç TL fazla kazanılmıştır?',['15','150','450'],1,['15, ekmek farkı. Soru parayı istiyor.','Yalnız pazartesinin parası bulunmuş. Farkı istiyor.'],'Evet: 45 − 30 = 15, 15 × 10 = 150.')),
P(B1_,'Yan yana iki sütun',[
 a('Bazen her adın üstünde **iki sütun** olur. Biri bir yılı, öteki başka bir yılı gösterir.',sutun(['Köy','Kasaba','Şehir'],[20,40,30],60,20,10,'Dikilen fidan',[30,50,30],('2025','2026'))),
 a('Hangi renk ne demek? Alttaki küçük kutulara bak. Bu açıklamaya **lejant** da denir. **Önce onu oku.** Mavi 2025, sarı 2026.'),
 b('“2026’da toplam kaç fidan?” Yalnız sarıları oku.','30 + 50 + 30','= 110 fidan'),
 b('“Kasabada kaç artmış?” İki rengi karşılaştır.','2025: 40, 2026: 50','50 − 40 = 10 artmış'),
 a('Şehirde iki sütun eşit: 30 ve 30. Yani **değişmemiş**.'),
 a('En sık yanlış, öteki rengin sütununu okumaktır. Sorudaki yılı bul, o rengin üstüne parmağını koy, sonra oku.')],
 q('Bu grafikte 2025’te köyde kaç fidan dikilmiştir?',['20','30','50'],0,['30, 2026’nın sütunu. 2025’in rengini lejanttan bul.','İki yıl toplanmış. Yalnız 2025 soruluyor.'],'Evet: mavi sütun 20’de.',sutun(['Köy','Kasaba','Şehir'],[20,40,30],60,20,10,'Dikilen fidan',[30,50,30],('2025','2026'))),
 [a('İki takımın formaları gibi. Önce hangi takımı saydığını söyle, sonra yalnız o renk formalıları say.')],
 q('Bu grafikte 2025’teki toplam kaçtır?',['110','90','200'],1,['110, 2026’nın toplamı. Mavi sütunları topla.','İki yılın hepsi toplanmış. Yalnız maviler.'],'Evet: 20 + 40 + 30 = 90.',sutun(['Köy','Kasaba','Şehir'],[20,40,30],60,20,10,'Dikilen fidan',[30,50,30],('2025','2026')))),
P(B1_,'Eksen sıfırdan başlamıyorsa',[
 a('İki dükkânın satışına bak. İkincinin sütunu ilkinin **iki katı** boyunda.',sutun(['Birinci','İkinci'],[60,70],80,10,10,'Satış',bas=50)),
 a('Peki satışı da iki katı mı? Eksenin en altına bak: 0 değil, **50** yazıyor. Sütunların alt kısmı kesilmiş.'),
 b('Boya değil, **tepenin gösterdiği sayıya** bak.','birinci: 60','ikinci: 70','fark yalnız 10'),
 a('Aynı veriyi 0’dan başlatınca sütunlar neredeyse eşit görünür.',sutun(['Birinci','İkinci'],[60,70],80,20,10,'Satış')),
 a('İki grafik de doğru, ama ilki gözü yanıltıyor. O yüzden ilk işin hep aynı olsun: **eksen kaçtan başlıyor?**'),
 a('Sütun boylarını gözle karşılaştırmak yalnız eksen 0’dan başlıyorsa güvenlidir.')],
 q('Eksen 100’den başlıyor. A’nın tepesi 110’da, B’nin tepesi 130’da. Hangisi doğru?',['B, A’nın 3 katıdır.','B, A’dan 20 fazladır.','B 30’dur.'],1,['Sütun boyları karşılaştırılmış: 10 ve 30. Tepedeki sayılara bak.','Yalnız eksenin üstünde kalan kısım okunmuş. Tepede 130 yazıyor.'],'Evet: 130 − 110 = 20.'),
 [a('Duvarın arkasında duran iki kişiyi düşün. Yalnız başları görünüyor. Birinin görünen kısmı ötekinin iki katı olabilir, ama boyları iki kat değildir.')],
 q('Eksen 40’tan başlıyor. K’nin tepesi 50’de, L’nin tepesi 60’ta. L, K’den kaç fazladır?',['20','2','10'],2,['20, L’nin eksenin üstünde kalan kısmı. Tepeleri çıkar.','Görünen boyların kaç kat olduğu bulunmuş. Fark soruluyor.'],'Evet: 60 − 50 = 10.')),
P(B2_,'Çizgi grafiği: noktaları okumak',[
 a('Bir bebeğin kilosu her ay tartılıyor. Zamanla **değişen** böyle şeyler için çizgi grafiği çizilir.',cizgi(['1. ay','2. ay','3. ay','4. ay'],[4,5,7,8],10,2,1,'Kilo (kg)')),
 a('Her ölçüm bir **nokta**. Noktalar sırayla çizgiyle birleştirilir. Altta zaman, solda ölçülen şey yazar.'),
 a('Okumak için: alttan ayı bul, **yukarı** çık noktaya var, sonra **sola** yürü.',cizgi(['1. ay','2. ay','3. ay','4. ay'],[4,5,7,8],10,2,1,'Kilo (kg)',oku=2)),
 b('3. ayı okuduk.','noktanın yüksekliği 6 ile 8’in ortası','7 kilo'),
 b('Ters de sorulur: “Bebek ne zaman 8 kiloydu?”','bu kez soldan başla: 8','sağa yürü, noktaya var','aşağı in: 4. ay')],
 q('Bitkinin boyu 2. haftada kaç cm’dir?',['6','4','8'],0,['4, 1. haftanın noktası. Alttan 2. haftayı bul.','8, 3. haftanın noktası. Alttan 2. haftayı bul.'],'Evet: 2’den yukarı çık, sola yürü: 6.',cizgi(['1. hf','2. hf','3. hf','4. hf'],[4,6,8,12],14,2,2,'Boy (cm)')),
 [a('Asansör gibi düşün. Alttan haftana bin, noktaya kadar çık. Sonra koridorda sola yürü, kapıdaki sayıyı oku.')],
 q('Bu bitki 6 cm’den 12 cm’ye kaç haftada ulaşmıştır?',['4','6','2'],2,['12’ye 4. haftada vardı ama 6’dan başlayınca kaç hafta geçti?','6, boydaki artış. Geçen haftayı say.'],'Evet: 2. haftadan 4. haftaya, 2 hafta.',cizgi(['1. hf','2. hf','3. hf','4. hf'],[4,6,8,12],14,2,2,'Boy (cm)'))),
P(B2_,'Artış, azalış, değişmeyen',[
 a('Çizgiye soldan sağa, bir yolda yürür gibi bak. **Yokuş yukarı** artış, **yokuş aşağı** azalış, **düz** değişim yok.',cizgi(['1','2','3','4'],[20,40,40,10],50,10,10,'Su (litre)',alt='saat')),
 b('Depodaki suyu okuyalım.','1’den 2’ye: 20 → 40, arttı','2’den 3’e: 40 → 40, değişmedi','3’ten 4’e: 40 → 10, azaldı'),
 b('Ne kadar değişti? **Sonrakinden öncekini** çıkar.','40 − 20 = 20 litre arttı','10 − 40 = −30: 30 litre azaldı'),
 a('Düz çizgi “hiç su yok” demek değildir. 40 litre duruyor, yalnız değişmiyor. Yolculuk grafiğinde yolun düz gitmesi **mola** demektir.')],
 q('Sıcaklık 12, 15, 15, 9 derece diye gidiyor. Hangi arada değişmemiştir?',['1. ile 2.','2. ile 3.','3. ile 4.'],1,['12’den 15’e çıkmış, artış var.','15’ten 9’a inmiş, azalış var.'],'Evet: 15 ve 15, çizgi düz.'),
 [a('Bisikletle gidiyorsun. Yokuş çıkınca yükselirsin, inince alçalırsın, düzde aynı yükseklikte kalırsın. Yükseklik, değerin kendisi.')],
 q('Depoda 1. saatte 50, 2. saatte 35 litre su var. Bu arada ne olmuştur?',['15 litre azalmış','15 litre artmış','35 litre azalmış'],0,['Miktar doğru ama 35, 50’den küçük. Yokuş aşağı.','35, kalan su. Değişimi bulmak için iki değeri çıkar.'],'Evet: 50’den 35’e, 15 litre azaldı.')),
P(B2_,'Çizgi dikse değişim hızlıdır',[
 a('Bir depoya su doluyor. İlk iki saat yavaş, son saat hızlı.',cizgi(['0','1','2','3'],[0,10,20,50],60,20,10,'Su (litre)',alt='saat')),
 b('Her saatte ne kadar artmış?','1. saat: 10 − 0 = 10 litre','2. saat: 20 − 10 = 10 litre','3. saat: 50 − 20 = 30 litre'),
 a('Aradaki süreler eşitken çizgi ne kadar **dikse** değişim o kadar **hızlıdır**. Son parça en dik, artış en büyük.'),
 a('İnerken de böyle: dik inen çizgi hızlı azalma, yatık inen çizgi yavaş azalma demektir.'),
 a('Bir kabı aynı muslukla dolduruyorsun. Su, kabın **geniş** yerinde yavaş, **dar** yerinde çabuk yükselir.',kap()),
 b('Bu kapta su yüksekliğinin çizgisi:','önce geniş yer: yatık çizgi','sonra dar yer: dik çizgi')],
 q('Eşit aralıklarla ölçülen değerler 10, 15, 40, 45. Çizgi en çok hangi arada diktir?',['1. ile 2.','3. ile 4.','2. ile 3.'],2,['Burada yalnız 5 artmış. Farkları karşılaştır.','45 en yüksek değer ama bu arada yalnız 5 artmış.'],'Evet: 40 − 15 = 25, en büyük değişim.'),
 [a('İnce bir bardağa su dökersen hemen dolar. Aynı suyu geniş bir tepsiye dökersen yükseldiğini zor görürsün. Çabuk yükselen, dik çizgi.')],
 q('Altı **dar**, üstü **geniş** bir kap aynı muslukla dolduruluyor. Su yüksekliğinin çizgisi nasıl olur?',['Önce dik, sonra yatık','Önce yatık, sonra dik','Baştan sona aynı'],0,['Bu, altı geniş, üstü dar kabın çizgisi.','Kabın genişliği değişiyor. Suyun yükselme hızı da değişir.'],'Evet: dar yerde çabuk, geniş yerde yavaş yükselir.')),
P(B2_,'Sayaç: hep biriken sayılar',[
 a('Su sayacı, takıldığı günden beri kullanılan **bütün** suyu gösterir. Sayı hiç azalmaz, hep birikir.',cizgi(['Pzt','Sal','Çar','Per'],[10,20,50,60],70,20,10,'Sayaç (m³)',alt='akşam okunan sayı')),
 b('Çarşamba günü ne kadar kullanılmış?','çarşamba akşamı 50, salı akşamı 20','50 − 20 = 30'),
 a('Yani bu akşamki sayıdan **dünkünü çıkar**. 50 yazmak yanlış olurdu; o, baştan beri olan toplam.'),
 b('Ters yön: girenler ve çıkanlar belliyse **içeride kalanı** sen biriktirirsin.','ilk saat 40 girdi, 10 çıktı: 30 kişi','ikinci saat 20 girdi, 5 çıktı','30 + 20 − 5 = 45 kişi')],
 q('Sayaç pazartesi akşamı 250, salı akşamı 262 gösteriyor. Salı günü kaç kullanılmıştır?',['262','512','12'],2,['262, baştan beri kullanılan. Yalnız salıyı bulmak için dünkünü çıkar.','İki okuma toplanmış. Aradaki farkı bul.'],'Evet: 262 − 250 = 12.'),
 [a('Arabanın kilometre göstergesi gibi. Yola çıkarken 500, varınca 560 yazıyorsa gittiğin yol 560 değil, 60 km.')],
 q('Müzede 25 kişi vardı. 15 kişi girdi, 10 kişi çıktı. Şimdi kaç kişi var?',['5','30','50'],1,['Yalnız girenle çıkanın farkı alınmış. İçerideki 25 kişiyi de kat.','Çıkanlar da eklenmiş. Onları çıkar.'],'Evet: 25 + 15 − 10 = 30.')),
P(B2_,'En yüksek ile en çok artan ayrı şey',[
 a('İki soru birbirine çok benzer: “Hangi gün **en yüksek**?” ve “Hangi gün **en çok artmış**?”',cizgi(['Pzt','Sal','Çar','Per'],[10,30,40,50],60,10,10,'Satış')),
 b('En yüksek: en tepedeki **nokta**.','en yukarıdaki noktayı bul','aşağı in: perşembe, 50'),
 b('En yüksek için tepeye baktık. En çok artış için **farklara** bak.','salı: 30 − 10 = 20','çarşamba: 40 − 30 = 10','perşembe: 50 − 40 = 10'),
 a('En çok artan gün **salı**. Oysa salının satışı en yüksek değil.'),
 a('Pazartesi için artış söyleyemeyiz, çünkü öncesi grafikte yok. 4 noktada **3 değişim** vardır.'),
 a('“En hızlı arttığı aralık” da aynı soru: en dik **yükselen** parçayı ara. İnen parça ne kadar dik olursa olsun artış değildir.')],
 q('Haftalar: 20, 50, 40, 60. En çok artış kaçıncı haftada olmuştur?',['4.','2.','3.'],1,['4. hafta en yüksek olan. Artışlara bak: 60 − 40.','3. haftada azalmış: 50’den 40’a.'],'Evet: 50 − 20 = 30, en büyük artış.'),
 [a('Boy ölçüsü gibi. En uzun olduğun yaş ile en çok uzadığın yaş aynı olmayabilir. Bebekken çok uzarsın ama en uzun hâlin o değildir.')],
 q('Günler: 15, 20, 35, 40. En yüksek değer hangi gündedir?',['2. gün','3. gün','4. gün'],2,['2. günün değeri 20. Daha yükseği var.','3. gün **en çok artan** gün. Soru en yüksek değeri istiyor.'],'Evet: 40, son gün.')),
P(B2_,'Sıfırın altındaki değerler',[
 a('Kışın sıcaklık sıfırın altına iner. −4, “sıfırın 4 altı” demek. Grafikte eksen 0’ın altına da uzar.',cizgi(['Pzt','Sal','Çar','Per'],[2,-4,-2,6],8,2,2,'Sıcaklık (°C)',bas=-6)),
 b('En sıcak ile en soğuk arasındaki fark?','en yüksek: 6, en düşük: −4','−4’ten 0’a 4 adım','0’dan 6’ya 6 adım','4 + 6 = 10 derece'),
 a('6 − 4 = 2 demek sık yapılan yanlıştır. Sıfırın **iki yanındaysalar** uzaklıklar toplanır. Kısa yazılışı: 6 − (−4) = 6 + 4'),
 a('−4, −2’den daha soğuktur. Aşağıda olan küçüktür.')],
 q('Gündüz 5 °C, gece −3 °C. Fark kaç derecedir?',['2','8','−8'],1,['5’ten 3 çıkarılmış. Sıfırın iki yanındalar, adımları topla.','Fark, aradaki uzaklıktır; eksi yazılmaz.'],'Evet: 3 + 5 = 8 adım.'),
 [a('Asansörde 3. bodrumdasın, 5. kata çıkacaksın. Zemine 3 kat, oradan 5 kat daha. Toplam kaç kat çıktın?')],
 q('Sabah −6 °C, öğlen 3 °C. Sıcaklık kaç derece artmıştır?',['9','3','6'],0,['3, öğlenki sıcaklık ya da 6 − 3. Sıfırın iki yanındalar, adımları topla.','6, yalnız sıfıra kadar olan bölüm. 0’dan 3’e de çıktı.'],'Evet: 6 + 3 = 9 adım.')),
P(B2_,'Tek grafikte iki çizgi',[
 a('Bir grafikte **iki çizgi** de olabilir. Hangisi kimin, yine açıklamadan bak.',cizgi(['1. gün','2. gün','3. gün'],[30,50,40],60,20,10,'Kar (cm)',[20,20,30],('Yayla','Köy'))),
 b('“Fark en çok hangi gün?” **Aynı gündeki** iki noktayı çıkar.','1. gün: 30 − 20 = 10','2. gün: 50 − 20 = 30','3. gün: 40 − 30 = 10','en çok 2. gün'),
 a('Çizgilerin kesiştiği yerde ikisi **eşittir**, fark 0’dır.')],
 q('İki çizgi 4. günde kesişiyor. O gün için ne söylenir?',['İkisi de sıfırdır.','İkisinin değeri eşittir.','İkisi de en yüksek değerdedir.'],1,['Kesişme yerinden sola yürü, değeri oku. Sıfır olması gerekmez.','Kesişme yeri en tepede olmak zorunda değil.'],'Evet: aynı noktadalar, fark 0.'),
 [a('Karışıyorsa her günü alt alta yaz, sonra çıkar.',tablo([['A','10','15','20'],['B','5','12','20'],['fark','5','3','0']],['','1. gün','2. gün','3. gün'],w=(50,75,75,75))),
  a('3. günde fark 0. Grafikte çizgiler tam orada buluşur.')],
 q('A çizgisi 10, 25, 30; B çizgisi 5, 10, 25. Fark en çok hangi gündür?',['1. gün','3. gün','2. gün'],2,['10 − 5 = 5. Ötekilere de bak.','A en yüksek ama fark 30 − 25 = 5.'],'Evet: 25 − 10 = 15.')),
P(B2_,'Aynı hızla sürerse ne olur?',[
 a('Çizgi **dümdüz** gidiyorsa her saatte eşit miktar değişiyor demektir. Buna “sabit hızla” denir.',cizgi(['0','1','2','3'],[80,70,60,50],100,20,10,'Mum boyu (mm)',alt='saat')),
 b('Bir saatte ne kadar kısalıyor?','80 − 70 = 10','70 − 60 = 10','her saat 10 mm'),
 b('Aynı hızla sürerse mum başlangıçtan kaç saat sonra biter?','bitince boy 0 olacak','azalacak miktar: 80 mm','80 ÷ 10 = 8 saat'),
 b('Artan bir şeyde de aynı. Depoda 100 litre var, saatte 50 artıyor. 400’e ne zaman varır?','gereken artış: 400 − 100 = 300','300 ÷ 50 = 6 saat'),
 a('Baştaki miktarı unutma. 400’ü doğrudan 50’ye bölersen 8 çıkar, ama 100 litre zaten vardı.'),
 a('Yol sorusunda da “saatte kaç km” böyle bulunur: **yol ÷ süre**. 48 km yolu 3 saatte giden, saatte 48 ÷ 3 = 16 km gider.')],
 q('Şarj %90, saatte 20 azalıyor. %10’a kaç saatte iner?',['9','4','5'],1,['9, 90’ı 10’a bölünce çıkar. Önce kaç azalacağını bul.','100’den 0’a iniyor gibi hesaplanmış. 90’dan 10’a kaç azalır?'],'Evet: 80 azalacak, 80 ÷ 20 = 4.'),
 [b('Tek tek yaz, atlamazsın.','1 saat sonra 70','2 saat sonra 50','3 saat sonra 30','4 saat sonra 10')],
 q('Kumbarada 30 TL var, her hafta 15 TL ekleniyor. 90 TL kaç haftada olur?',['4','6','2'],0,['90, 15’e bölünmüş. Baştaki 30’u düş.','Yalnız 30 ÷ 15 yapılmış. Gereken artışı bul: 90 − 30.'],'Evet: 60 ÷ 15 = 4.')),
P(B3_,'Daire grafiği ve açı',[
 a('Bir pideyi düşün. Hepsi **bütün**. Dilimlere ayırınca her dilim birinin payı olur. Daire grafiği tam budur.',daire([('Çay',180,''),('Süt',90,''),('Ayran',90,'')])),
 a('Dilimin genişliğini **açı** ile ölçeriz. Açı, iki kenarın arasındaki açıklıktır. Birimi **derece**, işareti °.'),
 a('Dilimin sivri ucu dairenin merkezindedir. O yüzden buna **merkez açı** denir.',aci(60,'60 derecelik bir açıklık')),
 a('Merkezin çevresinde tam bir tur **360°** eder. Yani bütün dilimlerin açıları toplamı hep 360°’dir.'),
 b('Önemli parçalar.','yarısı: 360 ÷ 2 = 180°','dörtte biri: 360 ÷ 4 = 90°','üçte biri: 360 ÷ 3 = 120°'),
 a('90°’ye **dik açı** denir, defterin köşesi gibi. Şekilde küçük bir kare işaretiyle gösterilir.',S(106,L(120,86,220,86),L(120,86,120,10),R(120,70,16,16,'c-vurgu',0),T(176,60,'90°',15)))],
 q('Bir dilimin açısı 180° ise bütünün ne kadarıdır?',['Yarısı','Dörtte biri','Tamamı'],0,['Dörtte biri 90° ederdi: 360 ÷ 4.','Tamamı 360°’dir.'],'Evet: 180, 360’ın yarısı.'),
 [a('Saate bak. Uzun kol 12’den 12’ye gelince tam tur, 360°. 12’den 6’ya gelince yarım tur, 180°. 12’den 3’e gelince çeyrek tur, 90°.')],
 q('Bütünün dörtte birini gösteren dilim kaç derecedir?',['25°','45°','90°'],2,['Dörtte bir %25’tir ama derece değil. 360’ı böl.','45, 360’ın sekizde biri.'],'Evet: 360 ÷ 4 = 90.')),
P(B3_,'Eksik dilimi bulmak',[
 a('Açıların toplamı 360° dedik. Bir dilimin açısı yazılmamışsa ötekilerden bulunur.',daire([('Koyun',110,'110°'),('İnek',85,'85°'),('Tavuk',95,'95°'),('Keçi',70,'?')])),
 b('Yazılanları topla, 360’tan çıkar.','110 + 85 = 195','195 + 95 = 290','360 − 290 = 70°'),
 a('Dik açı işareti gördüysen o dilim 90°’dir. Yarım daire görüyorsan 180°’dir. Bunları da hesaba kat.'),
 b('İki eksik dilim **eşitse** kalanı ikiye böl. Yazılanlar 150° ve 90° olsun.','150 + 90 = 240','360 − 240 = 120 kaldı','120 ÷ 2 = 60: her biri 60°'),
 a('Yüzde yazıyorsa bütün 360 değil **100** olur. %40 ve %35 yazılıysa kalan 100 − 75 = 25, yani %25.')],
 q('Üç dilimden ikisi 140° ve 100°. Üçüncüsü kaç derecedir?',['240°','120°','60°'],1,['Yazılanlar toplanmış. 360’tan çıkarmak kaldı.','300’den çıkarılmış. Tam tur 360°.'],'Evet: 360 − 240 = 120.'),
 [a('360 liran var, 140 lira ve 100 lira harcadın. Kalan para üçüncü dilim.',serit([(140,'140'),(100,'100'),(120,'?')],'tamamı 360'))],
 q('Dilimler 90°, 130° ve iki eşit dilim. Eşit dilimlerin her biri kaç derecedir?',['140°','110°','70°'],2,['İkisinin toplamı bulunmuş. İkiye böl.','220 ikiye bölünmüş. Önce 360’tan çıkar.'],'Evet: 360 − 220 = 140, 140 ÷ 2 = 70.')),
P(B3_,'Pay demek kesir demek',[
 a('40 kişilik sınıfta 10 kişi çay demiş. Bu, sınıfın ne kadarı? **Parçayı üste, bütünü alta** yaz: {{10|40}}'),
 b('Kesri küçült. Üstü ve altı aynı sayıya bölersen değeri değişmez.','{{10|40}}: ikisini de 10’a böl','{{1|4}}: dörtte biri'),
 a('Şekilde gör. 40 kişi dört eş gruba ayrıldı, biri çaycılar.',serit([(10,'10'),(10,'10'),(10,'10'),(10,'10')],'40 kişinin 4 grubundan 1’i',True)),
 b('Bir sayının kesri kadarını bulmak: **alta böl, üstle çarp**. 60’ın {{2|3}}’ü?','60 ÷ 3 = 20: üçte biri','20 × 2 = 40: üçte ikisi'),
 b('Açı da bir kesirdir. 45°’lik dilim bütünün ne kadarı?','{{45|360}}','360 ÷ 45 = 8','{{1|8}}: sekizde biri'),
 a('360’ı açıya böldüğünde tam çıkıyorsa iş kısa: 72° için 360 ÷ 72 = 5, yani **beşte biri**.')],
 q('60°’lik dilim bütünün kaçta kaçıdır?',['{{1|6}}','{{1|60}}','{{6|10}}'],0,['Açı alta yazılmış. 360’ın içinde kaç tane 60 var?','Bütün 100 sanılmış. Tam tur 360°.'],'Evet: 360 ÷ 60 = 6.'),
 [a('Aynı dilimden kaç tane yan yana koyarsan daire dolar? 60’ar say: 60, 120, 180, 240, 300, 360.',daire([('1',60,''),('2',60,''),('3',60,''),('4',60,''),('5',60,''),('6',60,'')]))],
 q('80’in {{3|4}}’ü kaçtır?',['20','60','77'],1,['20, dörtte biri. Üçünü al.','80’den 3 çıkarılmış. Önce 4’e böl.'],'Evet: 80 ÷ 4 = 20, 20 × 3 = 60.')),
P(B3_,'Yüzde ne demek?',[
 a('Yüzde, “**100 parçanın kaçı**” demek. %25, 100 kutudan 25’i.',yuz(25)),
 a('Yani %25 = {{25|100}}. Üstü ve altı 25’e bölersen {{1|4}}. Dörtte bir ile %25 aynı şey.'),
 b('Bir sayının yüzdesi: **100’e böl, yüzdeyle çarp**. 200’ün %30’u?','200 ÷ 100 = 2','2 × 30 = 60'),
 b('Sayı 100’e tam bölünmüyorsa önce çarp. 80’in %35’i?','80 × 35 = 2800','2800 ÷ 100 = 28'),
 b('Ters yön: 50 kişide 20 kişi yüzde kaç eder?','{{20|50}}','altı 100 yap: ikisini de 2 ile çarp','{{40|100}} = %40'),
 a('Aklında dursun.',tablo([['1/2','%50','180°'],['1/4','%25','90°'],['3/4','%75','270°'],['1/5','%20','72°'],['1/10','%10','36°']],['kesir','yüzde','açı'],w=(80,80,80)))],
 q('300 kitabın %20’si kaçtır?',['20','15','60'],2,['Yüzde olduğu gibi yazılmış. 300’ü 100’e böl, 20 ile çarp.','300, 20’ye bölünmüş. Yüzde, 100’de demek.'],'Evet: 3 × 20 = 60.'),
 [a('Her 100 kitaptan 20 tanesini ayır. 300 kitapta kaç tane yüzlük var? Üç. 20 + 20 + 20.')],
 q('25 kişiden 5’i gözlüklü. Yüzde kaçı gözlüklüdür?',['%20','%5','%25'],0,['5 kişi, 100 kişide 5 değil. Altı 100 yap.','25, sınıfın sayısı. {{5|25}}’i 100’lük yap.'],'Evet: {{5|25}} = {{20|100}}.')),
P(B3_,'Yüzde 30, 30 derece değildir',[
 a('%30’luk dilim kaç derece? İlk akla gelen 30°. Yanlış. Çünkü bütün %100’dür ama tur **360°**.'),
 a('100 parçayı 360 dereceye yayıyoruz. Her yüzde biraz geniş yer kaplar.',daire([('%30',108,'108°'),('%70',252,'252°')])),
 b('Yöntem: 360’ın yüzdesini al.','360 × 30 = 10.800','10.800 ÷ 100 = 108°'),
 b('Kısa yolu: %10 her zaman 36°’dir.','%30: 3 × 36 = 108°','%5: yarısı, 18°','%35: 108 + 18 = 126°'),
 b('Ters yön: 72° yüzde kaç?','%10’u 36°','72 ÷ 36 = 2 tane %10','%20'),
 a('Kontrol: derece sayısı yüzde sayısından hep **büyük** çıkmalı, çünkü 360, 100’den büyük.')],
 q('%40’lık dilim kaç derecedir?',['40°','144°','160°'],1,['Yüzde ile derece karışmış. 360’ın %40’ını bul.','Bir %10’u 40° sayılmış. %10, 36° eder.'],'Evet: 4 × 36 = 144.'),
 [a('Biri 100 dilimli, öteki 360 dilimli iki eş pasta. Aynı büyüklükte parça için ikincisinden daha çok dilim almalısın.')],
 q('90° yüzde kaçtır?',['%90','%36','%25'],2,['Derece ile yüzde karışmış. 90, 360’ın kaçta kaçı?','36, %10’un derecesi. 90’ın içinde kaç tane 36 var?'],'Evet: dörtte bir, %25.')),
P(B3_,'Sayıdan açıya',[
 a('40 kişi: 18’i çay, 12’si süt, 10’u ayran demiş. Bunu daire grafiği yapalım. Kaçar derece olacaklar?'),
 a('360 derecelik pastayı 40 kişiye **eşit** bölüştür. Herkesin payı aynı olsun.'),
 b('Bir kişiye düşen açı:','360 ÷ 40','= 9°'),
 b('Şimdi kişi sayısıyla çarp.','çay: 18 × 9 = 162°','süt: 12 × 9 = 108°','ayran: 10 × 9 = 90°'),
 a('Kontrol: 162 + 108 + 90 = 360. Tutmuyorsa bir yerde hata var.',daire([('Çay',162,'162°'),('Süt',108,'108°'),('Ayran',90,'90°')])),
 a('Buna **doğru orantı** denir: kişi iki katına çıkarsa açı da iki katına çıkar.'),
 a('Toplam verilmemişse önce **toplamı bul**. 360’ı bir gruba değil, herkese bölüyorsun.')],
 q('60 kişiden 25’i futbol demiş. Futbolun açısı kaç derecedir?',['25°','150°','100°'],1,['Kişi sayısı derece diye yazılmış. Bir kişiye 6° düşüyor.','Bir kişiye 4° düşseydi olurdu. 360 ÷ 60 kaç eder?'],'Evet: 360 ÷ 60 = 6, 25 × 6 = 150.'),
 [b('Kesirle de aynı yere varırsın. 60 kişiden 15’i için:','{{15|60}} = {{1|4}}: dörtte biri','360 ÷ 4 = 90°')],
 q('Bir sepette 5 elma, 4 armut var. Armudun açısı kaç derecedir?',['160°','90°','200°'],0,['360, armut sayısına bölünmüş. Toplam 9 meyveye böl.','200°, elmanın açısı.'],'Evet: 360 ÷ 9 = 40, 4 × 40 = 160.')),
P(B3_,'Açıdan sayıya',[
 a('Şimdi ters yön. 72 kişilik ankette voleybolun açısı 110°. Kaç kişi demiş?',daire([('Voleybol',110,'110°'),('Futbol',130,'130°'),('Yüzme',120,'120°')])),
 b('Bir kişinin payını bul, sonra **kaç pay var** diye böl.','360 ÷ 72 = 5: kişi başına 5°','110 ÷ 5 = 22 kişi'),
 a('Sayıdan açıya giderken **çarp**, açıdan sayıya giderken **böl**.',tablo([['kişi → açı','× 5'],['açı → kişi','÷ 5']],w=(120,90))),
 b('Sayı 360’tan **büyükse** 1 dereceye düşeni bulmak kolaydır. 720 kg meyve, elma 150°:','720 ÷ 360 = 2: 1° için 2 kg','150 × 2 = 300 kg'),
 a('Hangisini böleceğini şaşırma: **büyüğü küçüğe** böl, çıkan sayının ne demek olduğunu yaz. “1 kişi 5°” ya da “1° 2 kg” gibi.'),
 b('Açı kolay bir kesirse en kısası kesirdir. 48.000 TL’nin 90°’lik dilimi:','90° dörtte bir','48.000 ÷ 4 = 12.000 TL'),
 a('Gösterge **yarım daire** ise bütün 360° değil **180°** olur. En çok 90 ton gösteren yarım dairede 1 tona 180 ÷ 90 = 2° düşer.')],
 q('90 kişilik ankette tiyatro dilimi 80°. Kaç kişi tiyatro demiştir?',['80','20','320'],1,['Derece, kişi sayısı sanılmış. Kişi başına 4° düşüyor.','80, 4 ile çarpılmış. Açıdan kişiye giderken böl.'],'Evet: 360 ÷ 90 = 4, 80 ÷ 4 = 20.'),
 [a('Herkesin elinde 4°’lik bir dilim var. 80°’lik yeri kaplamak için kaç kişi dilimini yan yana koymalı?')],
 q('1080 kitabın 50°’lik dilimi roman. Kaç roman vardır?',['150','50','3'],0,['Derece, kitap sayısı sanılmış. 1°’ye kaç kitap düşüyor?','3, 1°’ye düşen kitap. 50 ile çarpmak kaldı.'],'Evet: 1080 ÷ 360 = 3, 50 × 3 = 150.')),
P(B3_,'Bir dilimden bütüne',[
 a('Bu kez toplam verilmemiş. Tek ipucu: “60°’lik bağlama dilimi 14 kişi.” Kursta kaç kişi var?'),
 b('Dilim bütünün kaçta kaçı?','360 ÷ 60 = 6','bağlama, bütünün altıda biri','altı tane 14: 6 × 14 = 84 kişi'),
 a('Şekilde her kutu 60°, her kutuda 14 kişi.',serit([(1,'14')]*6,'altı kutu, 360°, 84 kişi',True)),
 b('Kesir güzel çıkmazsa 1 birimi bul. 80°’lik dilim 40 kg ise 100°’lik dilim?','80 ÷ 40 = 2: 1 kg için 2°','100 ÷ 2 = 50 kg'),
 b('**Fark** da verilebilir. “150°’lik dilim, 90°’likten 20 kişi fazla.”','açı farkı: 150 − 90 = 60°','60° 20 kişi: 1 kişi 3°','toplam: 360 ÷ 3 = 120 kişi'),
 a('Hep aynı fikir: bir açının kaç kişi ettiğini öğrendin mi, bütün dilimleri bulabilirsin.')],
 q('90°’lik dilim 15 kişidir. Toplam kaç kişidir?',['45','90','60'],2,['Kalan üç dilim sayılmış. Bu dilimi de ekle.','Derece, kişi sanılmış. 90° bütünün kaçta kaçı?'],'Evet: dörtte biri 15, tamamı 4 × 15 = 60.'),
 [a('Pastanın çeyreğinde 15 çilek var. Dört çeyreğin hepsinde aynı sayıda çilek olursa pastada kaç çilek var?',serit([(1,'15')]*4,'dört çeyrek',True))],
 q('60°’lik dilim 12 kg ise 100°’lik dilim kaç kg’dır?',['20','52','500'],0,['Açı farkı olan 40, kiloya eklenmiş. 1 kg’a düşen dereceyi bul.','100, 5 ile çarpılmış. Açıdan sayıya giderken böl.'],'Evet: 60 ÷ 12 = 5, 100 ÷ 5 = 20.')),
P(B3_,'Aynı dilim, farklı bütün',[
 a('İki okulda da satranç dilimi 90°. Satranç oynayan sayıları eşit mi?',iki_daire([('Satranç',90,''),('Öteki',270,'')],[('Satranç',90,''),('Öteki',270,'')],'A okulu: 200 kişi','B okulu: 80 kişi')),
 b('Hesaplayalım. 90° dörtte bir.','A: 200 ÷ 4 = 50 kişi','B: 80 ÷ 4 = 20 kişi'),
 a('Eşit değil. Daire **pay** gösterir, sayı göstermez. Büyük pastanın çeyreği, küçük pastanın çeyreğinden büyüktür.'),
 a('Bütünler bilinmiyorsa iki dairedeki dilimleri sayıca karşılaştıramazsın. “Verilenlerle bilinemez” dersin.')],
 q('Köyde 60 kişiden 120°’lik dilim, ilçede 300 kişiden 60°’lik dilim çiftçi. Hangisinde çiftçi çoktur?',['Köyde','Eşit','İlçede'],2,['Yalnız açıya bakılmış. Kişi sayısını hesapla.','Hesapla: köyde üçte bir, ilçede altıda bir.'],'Evet: köyde 20, ilçede 50 çiftçi.'),
 [a('Yarım karpuz mu çok, çeyrek karpuz mu? Karpuzların büyüklüğünü bilmeden söyleyemezsin. Küçük karpuzun yarısı, dev karpuzun çeyreğinden az olabilir.')],
 q('İki sınıfta da gözlüklülerin dilimi 60°. Mevcutlar 30 ve 24. Gözlüklü sayıları sırayla kaçtır?',['6 ve 6','5 ve 4','60 ve 60'],1,['Açılar eşit diye sayılar eşit sanılmış. Her sınıfı ayrı hesapla.','Derece, kişi sayısı sanılmış. 60° altıda birdir.'],'Evet: altıda biri, 30 ÷ 6 = 5 ve 24 ÷ 6 = 4.')),
P(B3_,'Bütün değişirse açı da değişir',[
 a('**Bütün değişirse** açılar da değişir. 40 kitabın 10’u şiir: 90°. Yalnız şiire 20 kitap eklensin.'),
 b('Yeni bütünle baştan hesapla.','şiir: 10 + 20 = 30','bütün: 40 + 20 = 60','{{30|60}} yarısı: 180°'),
 a('Bir de tersi sorulur: “60 kitabın 10’u şiir. **Kaç** şiir kitabı eklenirse şiir, bütünün üçte biri olur?”'),
 a('**Değişmeyene** tutun: şiir dışındaki 50 kitap aynı kalıyor. Şiir üçte birse bu 50 kitap üçte ikidir.',serit([(1,'şiir'),(1,'25'),(1,'25')],'üç eş parça; ikisi şiir olmayan 50 kitap',True)),
 b('Bir parçayı bul.','iki parça 50 kitap: bir parça 25','şiir 25 olmalı, 10 tane vardı','25 − 10 = 15 kitap eklenmeli'),
 b('Kontrol.','bütün: 60 + 15 = 75','{{25|75}} = {{1|3}}')],
 q('30 topun 10’u kırmızı. 10 kırmızı top daha eklendi. Kırmızının yeni açısı kaç derecedir?',['180°','240°','120°'],0,['Bütün 30 bırakılmış. Toplam da 40 oldu.','120°, eklemeden önceki açı.'],'Evet: 40 topun 20’si, yarısı.'),
 [a('Üç kişilik masada payın üçte bir. Biri daha oturunca dörtte bire iner. Sen aynısın, **bütün** büyüdü.')],
 q('Kutuda 6 sarı, 6 mavi bilye var. Kaç sarı eklenirse maviler bütünün dörtte biri olur?',['24','18','12'],2,['24, yeni toplam. Kutuda baştan 12 bilye vardı.','18, yeni sarı sayısı. Baştaki 6 sarıyı düş.'],'Evet: 6 dörtte birse bütün 24; 24 − 12 = 12.')),
P(B4_,'Ortalama: eşit paylaştırmak',[
 a('Üç gün 4, 6, 11 sayfa okudun. Her gün **eşit** okusaydın, toplam aynı kalsın diye kaçar sayfa okurdun?'),
 b('Hepsini birleştir, günlere eşit dağıt.','4 + 6 + 11 = 21','3 gün var: 21 ÷ 3 = 7'),
 a('7’ye **aritmetik ortalama** denir. Uzun sütundan alıp kısaya vermişsin gibi.',denge([4,6,11],7)),
 a('Kural: **toplam ÷ kaç tane**. Ortalama, en küçük ile en büyük arasında çıkar. Dışında çıktıysa hata var. Hepsi eşitse ortalama da o sayıdır.'),
 b('Ters yön çok işe yarar. Ortalama 7, 3 gün: toplam kaç?','ortalama × kaç tane','7 × 3 = 21'),
 b('Değeri 0 olan gün de sayılır: 10, 0, 5','toplam 15','3 gün: 15 ÷ 3 = 5')],
 q('Sütunlar 20, 30, 10, 40. Ortalama kaçtır?',['100','25','30'],1,['Toplam bulunmuş. Kaç sütun varsa ona böl.','Tek bir sütun okunmuş. Hepsini topla, 4’e böl.'],'Evet: 100 ÷ 4 = 25.'),
 [a('Dört bardakta farklı su var. Hepsini bir sürahiye boşalt, sonra dört bardağa eşit doldur. Her bardaktaki su ortalamadır.')],
 q('5 günün ortalaması 12. Toplam kaçtır?',['17','60','12'],1,['5 ile 12 toplanmış. Her gün 12 sayılırsa 5 günde kaç?','12, bir güne düşen. Beş gün var.'],'Evet: 5 × 12 = 60.')),
P(B4_,'Ortalama tutsun diye eksik değer',[
 a('Üç ay 120, 90 ve 100 birim elektrik kullanıldı. Dört ayın ortalaması 110 olsun isteniyor. Dördüncü ay kaç olmalı?',sutun(['Oca','Şub','Mar','Nis'],[120,90,100,None],150,50,10,'Elektrik (kWh)')),
 b('Önce dört ayın **toplamı** kaç olmalı?','ortalama × ay sayısı','110 × 4 = 440'),
 b('Şimdiye kadar kaç kullanıldı?','120 + 90 + 100','= 310'),
 b('Kalan, nisanın payı.','440 − 310','= 130'),
 a('Kontrol: 120 + 90 + 100 + 130 = 440 ve 440 ÷ 4 = 110. Tuttu.'),
 a('Üç ayın ortalamasını bulup 110 ile karşılaştırmak yetmez. Hep **toplamlarla** çalış: istenen toplam, eldeki toplam, fark.')],
 q('İlk iki sınav 60 ve 70. Üç sınavın ortalaması 70 olsun. Üçüncü kaç olmalı?',['70','80','65'],1,['Ortalama olduğu gibi yazılmış. Toplam 210 olmalı.','İlk ikisinin ortalaması bulunmuş. İstenen toplamdan eldekini çıkar.'],'Evet: 210 − 130 = 80.'),
 [a('Denge gibi düşün. Birinci sınav 70’in 10 altında, ikinci tam 70. Üçüncü, eksik 10’u kapatmak için 70’in ne kadar üstünde olmalı?')],
 q('4 haftanın ortalaması 48. Beş haftanın ortalaması 50 olsun. 5. hafta kaç olmalı?',['50','52','58'],2,['50 gelirse ortalama 50’ye varmaz, ilk haftalar düşük.','Yalnız 2 eklenmiş. Dört haftanın her birinde 2 eksik var.'],'Evet: 250 − 192 = 58.')),
P(B4_,'Yüzde kaç arttı?',[
 a('Ekimde 40 kg, kasımda 50 kg kâğıt toplandı. “10 kg arttı” demek kolay. Peki **yüzde kaç** arttı?',sutun(['Ekim','Kasım'],[40,50],60,20,10,'Kâğıt (kg)')),
 a('Yüzdeyi neye göre bulacağız? **Eski değere** göre. Artış, baştaki 40’ın ne kadarı, onu soruyoruz.'),
 b('Artışı eskiye böl, 100’lük kesir yap.','50 − 40 = 10','{{10|40}} = {{1|4}}','{{1|4}} = {{25|100}}: %25 arttı'),
 b('Azalışta da eski değere bakılır. 80’den 60’a:','80 − 60 = 20','{{20|80}} = {{1|4}}','%25 azaldı'),
 a('En sık yanlış, artışı yeni değere bölmek: {{10|50}} = %20. Altta her zaman **başlangıç** durur.')],
 q('Fiyat 50 TL’den 60 TL’ye çıktı. Yüzde kaç artmıştır?',['%10','%20','%60'],1,['10 TL arttı, ama 50’nin 10’u 100’de kaç eder?','60, yeni fiyat. Artışı eski fiyata böl.'],'Evet: {{10|50}} = {{20|100}}.'),
 [a('50 lirayı iki kez koyarsan 100 lira olur. Her 50’de 10 lira arttıysa 100’de kaç lira artar?')],
 q('Satış 40’tan 30’a indi. Yüzde kaç azalmıştır?',['%10','%33','%25'],2,['10 adet azaldı. Bunun 40’a oranını bul.','Azalış yeni değere bölünmüş. Altta eski değer durur.'],'Evet: {{10|40}} = {{25|100}}.')),
P(B4_,'Oranla paylaştırmak',[
 a('140 bilyeyi iki kardeş 4’e 3 oranında paylaşacak. Yani birine **4 pay**, ötekine **3 pay**.',oran(4,3,'4 pay','3 pay')),
 b('Bir pay kaç bilye?','4 + 3 = 7 pay','140 ÷ 7 = 20 bilye'),
 b('Payları dağıt.','birinci: 4 × 20 = 80','ikinci: 3 × 20 = 60','kontrol: 80 + 60 = 140'),
 a('Oran kesirle de yazılır: “A’nın B’ye oranı {{4|3}}” demek, A 4 pay, B 3 pay demek. **Sıra önemli**, önce söylenen üsttedir.'),
 b('Daire grafiğinde: 90° ve 150° belli. Kalan ikisi 5’e 3 oranında.','360 − 90 − 150 = 120°','5 + 3 = 8 pay: 120 ÷ 8 = 15°','5 × 15 = 75° ve 3 × 15 = 45°'),
 a('120’yi doğrudan 5’e ya da 3’e bölme. Payları önce **topla**, sonra böl.')],
 q('100° açı, iki dilime 3’e 2 oranında bölünüyor. Büyük dilim kaç derecedir?',['50°','20°','60°'],2,['İkiye eşit bölünmüş. Paylar eşit değil: 3 ve 2.','20°, bir pay. Büyük dilimde 3 pay var.'],'Evet: 100 ÷ 5 = 20, 3 × 20 = 60.'),
 [a('Beş kutu çiz, hepsine eşit yaz. Üçünü bir renge, ikisini öteki renge boya.',oran(3,2,'3 kutu','2 kutu'))],
 q('A’nın B’ye oranı {{1|4}}. Toplam 50 kişi. A kaç kişidir?',['10','40','12,5'],0,['40, B’nin sayısı. A bir paydır.','50, 4’e bölünmüş. Toplam 1 + 4 = 5 pay.'],'Evet: 50 ÷ 5 = 10.')),
P(B5_,'Hangi grafik nereye yakışır?',[
 a('Üç grafiği öğrendin. Seçerken tek soru sor: **neyi göstermek istiyorum?**'),
 a('Üç cevap, üç grafik.',tablo([['Zamanla değişim','çizgi'],['Grupları karşılaştırma','sütun'],['Bütünün içindeki pay','daire']],['Göstermek istediğim','Grafik'],w=(190,90))),
 b('Örnek örnek gidelim.','bir haftanın sıcaklıkları: çizgi','beş ilçenin nüfusu: sütun','ailenin gelirini nereye harcadığı: daire'),
 a('Daire için bir şart var: parçalar toplanınca **anlamlı bir bütün** çıkmalı. Harcamalar toplanır, aylık gelir olur.'),
 a('Pazartesi 10°, salı 12° sıcaklık toplanıp 22° “bütün” olmaz. Sıcaklık daireye uymaz.'),
 a('“**En iyi** hangisi gösterir?” denir, çünkü bir veri birden çok grafikle çizilebilir. Artıp azalmayı en açık gösteren çizgidir.')],
 q('Bir fidanın 6 ay boyunca uzamasını en iyi hangisi gösterir?',['Çizgi grafiği','Daire grafiği','Çetele tablosu'],0,['Daire, bütün içindeki payı gösterir. Boylar bir bütünün parçası değil.','Çetele saymak içindir. Burada zamanla değişim var.'],'Evet: zaman var, değişim var.'),
 [a('Fotoğraf seçer gibi düşün. Uzayan bir şeyin filmini çekersin: çizgi. Yan yana duranların boyunu ölçersin: sütun. Pastayı bölüşürsün: daire.')],
 q('Bir okulda öğrencilerin yüzde kaçının hangi kulüpte olduğunu en iyi hangisi gösterir?',['Çizgi grafiği','Çetele tablosu','Daire grafiği'],2,['Zamanla değişim yok. Bütün içindeki paylar soruluyor.','Çetele sayar ama payı göstermez.'],'Evet: bütün okul, parçaları kulüpler.')),
P(B5_,'Bir grafikten ötekine',[
 a('Sınavda sık çıkar: “Bu sütun grafiğini daire grafiğine dönüştür.” Veri aynı, yalnız kılık değişiyor.',sutun(['Elma','Armut','Nar'],[40,20,30],50,10,10,'Satış (kg)')),
 b('1. adım: sütunları oku, **topla**.','elma 40, armut 20, nar 30','40 + 20 + 30 = 90 kg'),
 b('2. adım: 1 kg’ın açısını bul.','360 dereceyi 90 kg’a bölüştür','360 ÷ 90 = 4°'),
 b('3. adım: her birini çarp.','elma: 40 × 4 = 160°','armut: 20 × 4 = 80°','nar: 30 × 4 = 120°'),
 a('Kontrol: 160 + 80 + 120 = 360. Sonuç bu.',daire([('Elma',160,'160°'),('Armut',80,'80°'),('Nar',120,'120°')])),
 a('Şıkları çabuk elemek için sıraya bak. En uzun sütun en geniş dilim, **eşit** sütunlar eşit dilim olmalı.'),
 a('İki grafik birden verilip biri bozuksa, ikisinde de sağlam olan bir veriyi bul. Onunla “1 kg kaç derece” sorusunu çöz, gerisini denetle.')],
 q('Sütunlar 10, 20, 30. En uzun sütunun daire grafiğindeki açısı kaç derecedir?',['30°','180°','120°'],1,['Sütunun değeri derece diye yazılmış. Bir birim 6° ediyor.','120°, 20’lik sütunun açısı.'],'Evet: toplam 60, 360 ÷ 60 = 6, 30 × 6 = 180.'),
 [a('10 + 20 + 30 = 60. En uzun sütun 30, 60’ın yarısı. Yarısı olan, dairenin de yarısını kaplar.',serit([(10,'10'),(20,'20'),(30,'30')],'tamamı 60'))],
 q('Sütunlar A 15, B 15, C 60. A’nın açısı kaç derecedir?',['90°','120°','60°'],2,['Dörtte biri sanılmış. Toplam 60 değil, 90.','Üç eşit dilim gibi bölünmüş. Sütunlar eşit değil.'],'Evet: 360 ÷ 90 = 4, 15 × 4 = 60.')),
P(B5_,'Birlikte: iki grafik, bir soru',[
 a('Sınavdaki gibi: “360 kg meyvenin türleri dairede, **günlük satışlar** sütunda. Hangi meyve önce biter?”',daire([('Elma',150,'150°'),('Üzüm',120,'120°'),('Nar',90,'90°')])),
 a('Günlük satışlar.',sutun(['Elma','Üzüm','Nar'],[30,20,10],40,10,10,'Günde satılan (kg)')),
 b('Daireden kilolara geç.','360 kg, 360°: 1° için 1 kg','elma 150 kg','üzüm 120 kg','nar 90 kg'),
 b('Kaç günde biter? Miktarı günlük satışa böl.','elma: 150 ÷ 30 = 5 gün','üzüm: 120 ÷ 20 = 6 gün','nar: 90 ÷ 10 = 9 gün'),
 a('Önce **elma** biter, 5. günün sonunda. En çok olan elmaydı, ama en hızlı satılan da oydu.'),
 b('O gün ötekilerden ne kalır?','üzüm: 120 − 5 × 20 = 20 kg','nar: 90 − 5 × 10 = 40 kg','toplam kalan: 20 + 40 = 60 kg'),
 b('Kalanlar için yeni daire çizilse? Bütün artık 360 kg değil, **60 kg**.','360 ÷ 60 = 6: kg başına 6°','nar: 40 × 6 = 240°')],
 q('200 kg unun 90°’lik dilimi tam buğday. Günde 10 kg satılırsa tam buğday kaç günde biter?',['5','20','9'],0,['Bütün un satılacak gibi bölünmüş. Önce 90°’lik dilimi bul.','Derece, kilo sanılmış. 90° dörtte birdir.'],'Evet: 200 ÷ 4 = 50 kg, 50 ÷ 10 = 5 gün.'),
 [b('İki soruya ayır, sırayla cevapla.','Kaç kilo var? Daireye bak.','Günde ne kadar gidiyor? Sütuna bak.','Böl: kaç gün?')],
 q('Kalan 30 kg elma ve 10 kg armut için yeni daire çiziliyor. Armut kaç derecedir?',['120°','10°','90°'],2,['10, 30’a oranlanmış. Bütün 30 + 10 = 40.','Kilo, derece diye yazılmış.'],'Evet: {{10|40}} dörtte bir, 90°.')),
P(B5_,'Soruya nereden başlarım?',[
 a('Grafik sorusu görünce sayılara atlama. Önce şu dördü.',tablo([['1','Eksende ne yazıyor, birimi ne?'],['2','Kaçtan başlıyor, kaçar artıyor?'],['3','Renkler, dilimler neyi gösteriyor?'],['4','Son cümle tam olarak ne istiyor?']],w=(28,270))),
 a('Deneyelim: “Dört günde satılan ekmekler grafikte. Tanesi 12 TL. Satışın en çok **arttığı** gün, önceki günden kaç TL fazla kazanılmıştır?”',cizgi(['Pzt','Sal','Çar','Per'],[60,80,70,110],120,20,10,'Ekmek',bas=40)),
 b('1 ve 2: ekseni oku.','birim ekmek, eksen 40’tan başlıyor','20’lik aralıkta 2 adım: çizgiler 10’ar'),
 b('Değerleri ve artışları yaz.','60, 80, 70, 110','salı: +20, çarşamba: −10','perşembe: +40: en çok bu'),
 b('4: soru TL istiyor, ekmek değil.','40 ekmek fazla','40 × 12 = 480 TL'),
 a('Şıklarda büyük ihtimalle 40 da olur, 110 × 12 de. İkisi de yarım kalmış ya da yanlış soruya verilmiş cevaplardır.'),
 a('Bulduğun sayının yanına **birimini** yaz: ekmek mi, TL mi, derece mi, yüzde mi? Birim tutmuyorsa bir adım daha var demektir.')],
 q('Günler 20, 25, 40, 45 kutu; kutusu 30 TL. En çok artan gün, önceki günden kaç TL fazla kazanılmıştır?',['15','450','1200'],1,['15, kutu farkı. Soru TL istiyor.','40 kutunun parası bulunmuş. Fark olan 15 kutuyu hesapla.'],'Evet: 40 − 25 = 15, 15 × 30 = 450.'),
 [a('Üç satır yaz: **okuduklarım**, **hesapladığım**, **istenen**. Üçüncü satırın birimi ile cevabın birimi aynı mı, bak.')],
 q('Daire grafiğinde 144° gıda, 72° kira. Aile 40.000 TL harcıyor. Gıda, kiradan kaç TL fazladır?',['72','16.000','8.000'],2,['72, açı farkı. Onu TL’ye çevir.','16.000, gıdanın tamamı. Fark isteniyor.'],'Evet: fark 72°, beşte biri: 40.000 ÷ 5 = 8.000.')),
]

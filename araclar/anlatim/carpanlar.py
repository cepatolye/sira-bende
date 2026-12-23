from ortak import *
B1_,B2_,B3_,B4_='Çarpan ve kat','Asal çarpanlar','EBOB ve EKOK','Problem çözme'
def dik(liste,b=16):
    # liste: (sıra, sütun) dikdörtgenleri alt alta; yanında çarpımı yazar
    o=[];y=8
    for r,c in liste:
        x0=20
        o+=[R(x0+j*b,y+i*b,b,b,'c-dolu',0) for i in range(r) for j in range(c)]
        o.append(T(x0+c*b+14,y+r*b/2+5,f'{r} × {c}',14,a='start'));y+=r*b+14
    return S(y,*o)
def agac(t):
    o=[];yap=[0];n=lambda t:1 if not isinstance(t,tuple) else sum(n(k) for k in t[1:])
    ar=min(66,280/n(t));x0=160-ar*(n(t)-1)/2;en=[0]
    def ciz(t,d):
        y=22+d*48;en[0]=max(en[0],y)
        if not isinstance(t,tuple):
            x=x0+yap[0]*ar;yap[0]+=1;o.append(f"<circle class='c-dolu2' cx='{x:g}' cy='{y}' r='16'/>");o.append(T(x,y+5,t,15));return x
        X=[ciz(k,d+1) for k in t[1:]];x=sum(X)/len(X)
        for k in X:o.append(L(x+(k-x)*.38,y+17,k-(k-x)*.12,y+31))
        o.append(R(x-20,y-15,40,30,'c-dolu'));o.append(T(x,y+5,t[0],15));return x
    ciz(t,0);return S(en[0]+24,*o)
def cetvel(sat,alt=None):
    n=len(sat[0])-1;o=[];cx=200 if n==2 else 160
    for i,r in enumerate(sat):
        y=26+i*28
        for j,v in enumerate(r[:-1]):o.append(T(cx-16-(n-1-j)*50,y,v,17,a='end'))
        o.append(T(cx+16,y,r[-1],17,a='start'))
    h=26+28*(len(sat)-1);o.append(L(cx,8,cx,h+8))
    if alt:o.append(T(160,h+34,alt,14))
    return S(h+(44 if alt else 16),*o)
def zipla(p,r,son):
    X=lambda v:20+v*280/son;o=[L(14,70,306,70)];Y=70
    for v in range(0,son+1,p):
        o.append(L(X(v),64,X(v),70))
        if v:o.append(f"<path class='c-vurgu' d='M{X(v-p):.1f} 64 Q{X(v-p/2):.1f} 26 {X(v):.1f} 64'/>")
    for v in range(0,son+1,r):
        o.append(L(X(v),70,X(v),76))
        if v:o.append(f"<path class='c-cizgi' d='M{X(v-r):.1f} 76 Q{X(v-r/2):.1f} 122 {X(v):.1f} 76'/>")
    for v in range(0,son+1):
        if v and v%p==0 and v%r==0:o.append(f"<circle class='c-dolu2' cx='{X(v):.1f}' cy='70' r='6'/>");o.append(T(X(v),118,v,16))
    ek={3:'3’er',4:'4’er',6:'6’şar',12:'12’şer'}
    o+= [T(160,18,f'üstte: {ek[p]} zıplayış',14),T(160,142,f'altta: {ek[r]} zıplayış',14)]
    return S(152,*o)
def serit(par,yaz,olc=None):
    # par: [uzunluklar], hepsi tek çubukta; yaz: parça yazıları
    top=sum(par);x=20;o=[]
    for i,(u,t) in enumerate(zip(par,yaz)):
        w=280*u/top;o.append(R(x,10,w,34,'c-dolu' if i%2 else 'c-dolu2',0));o.append(T(x+w/2,32,t,13));x+=w
    if olc:o.append(T(160,64,olc,14))
    return S(72 if olc else 52,*o)
def iki_ip(a1,b1,e):
    k=280/max(a1,b1);o=[]
    for n,(u,y) in enumerate([(a1,30),(b1,92)]):
        o.append(T(20,y-8,f'{u} m',14,a='start'))
        for i in range(u//e):o.append(R(20+i*e*k,y,e*k,28,'c-dolu' if n else 'c-dolu2',0));o.append(T(20+(i+.5)*e*k,y+19,e,13))
    return S(130,*o)
def izgara(sut,sira,en,boy,b=36,nokta=False):
    x0=160-sut*b/2;y0=28;o=[R(x0+i*b,y0+j*b,b,b,'c-dolu',0) for i in range(sut) for j in range(sira)]
    o.append(T(160,18,en,14));o.append(T(x0-10,y0+sira*b/2+5,boy,14,a='end'))
    if nokta:o+= [f"<circle class='c-dolu3' cx='{x0+i*b:g}' cy='{y0+j*b:g}' r='5'/>" for i in range(sut+1) for j in range(sira+1)]
    return S(y0+sira*b+12,*o)
def direk(n,ar):
    w=260/n;o=[L(30,50,290,50)]
    for i in range(n+1):o.append(R(30+i*w-4,18,8,32,'c-dolu2',1))
    for i in range(n):o.append(T(30+(i+.5)*w,70,ar,13))
    return S(80,*o)
def kume(sol,orta,sag,bas):
    f=lambda x,l,c:[R(x,30,94,24+len(l)*22,c)]+[T(x+47,54+i*22,v,15) for i,v in enumerate(l)]
    h=max(map(len,(sol,orta,sag)));o=[]
    for x,l,c,t in((8,sol,'c-dolu',bas[0]),(113,orta,'c-dolu2',bas[1]),(218,sag,'c-dolu',bas[2])):o+=f(x,l,c);o.append(T(x+47,20,t,13))
    return S(64+h*22,*o)
def cevre(sut,sira,en,boy,b=40):
    # kapalı yol: kenarlar ve üstündeki direkler
    x0=160-sut*b/2;y0=30;n=sorted({(i,j) for i in range(sut+1) for j in range(sira+1) if i in(0,sut) or j in(0,sira)})
    return S(y0+sira*b+16,T(160,18,en,14),T(x0-14,y0+sira*b/2+5,boy,14,a='end'),R(x0,y0,sut*b,sira*b,'c-cizgi',0),*[f"<circle class='c-dolu2' cx='{x0+i*b:g}' cy='{y0+j*b:g}' r='6'/>" for i,j in n])
def fayans(sut,sira,w,h,en,boy,ic):
    x0=160-sut*w/2;return S(34+sira*h,T(160,18,en,14),T(x0-10,26+sira*h/2+5,boy,14,a='end'),*[R(x0+i*w,26+j*h,w,h,'c-dolu',0) for i in range(sut) for j in range(sira)],*[T(x0+(i+.5)*w,26+(j+.5)*h+5,ic,13) for i in range(sut) for j in range(sira)])
parca=[
P(B1_,'Artmadan paylaştırmak',[
 a('Bu konu paylaştırmayla başlıyor. 12 cevizin var, bunları tabaklara eşit koyacaksın.'),
 a('3 tabak olsun. Her tabağa 4 ceviz düşer, elinde hiç ceviz kalmaz.',gruplar(3,4,'3 tabak, her birinde 4 ceviz')),
 a('Elinde hiç kalmadı ya, buna **kalansız bölünme** denir. 12, 3’e kalansız bölünür: 12 ÷ 3 = 4'),
 b('Şimdi 5 tabak olsun.','her tabağa 2 ceviz: 5 × 2 = 10','12 − 10 = 2 ceviz elinde kaldı','12, 5’e kalansız **bölünmez**'),
 a('Elinde kalana **kalan** denir. Kalan 0 ise bölünme kalansızdır.'),
 a('Cevizi kırıp yarım yarım dağıtmak yok. Bu konuda hep **tam sayılarla** çalışacağız: 1, 2, 3, 4…')],
 q('Hangisi 20’yi kalansız böler?',['3','4','6'],1,['3 × 6 = 18. 20’ye varmak için 2 eksik, yani 2 artıyor.','6 × 3 = 18. Yine 2 artıyor.'],'Evet: 4 × 5 = 20, hiç artmadı.'),
 [a('Bölme zor geliyorsa **ritmik say**. 4’er 4’er: 4, 8, 12, 16, 20. Tam 20’ye bastın, demek ki artan yok.'),
  a('3’er say: 3, 6, 9, 12, 15, 18, 21. 20’yi atladın. Demek ki 3 kalansız bölmez.')],
 q('Hangisi 21’i kalansız böler?',['7','5','4'],0,['5’er say: 15, 20, 25. 21’e basmadın.','4’er say: 16, 20, 24. 21’e basmadın.'],'Evet: 7, 14, 21. Tam bastın.')),
P(B1_,'Çarpan ne demek?',[
 a('12 kare fayansın var. Hepsini kullanıp içi dolu dikdörtgenler yapalım.',dik([(1,12),(2,6),(3,4)])),
 a('Üç dikdörtgen çıktı. Tek sıra 12’li, iki sıra 6’lı, üç sıra 4’lü. Hepsinde 12 kare var.'),
 b('Her dikdörtgen bir çarpma demek.','1 × 12 = 12','2 × 6 = 12','3 × 4 = 12'),
 a('Çarpıldığında 12’yi veren bu tam sayılara 12’nin **çarpanları** denir: 1, 2, 3, 4, 6, 12'),
 a('Dikkat et, hepsi 12’yi kalansız böler. O yüzden **bölen** de denir. Çarpan ile bölen aynı sayılardır.'),
 a('5 sıra yapabilir misin? 5 × 2 = 10, iki kare artar. 5, 12’nin çarpanı değil.')],
 q('Hangisi 15’in çarpanıdır?',['30','4','5'],2,['30, 15’ten büyük. 15’i eşit sıralara dizerken 30 sıra yapamazsın.','4 × 3 = 12, 4 × 4 = 16. Arada 15’e basmıyor.'],'Evet: 5 × 3 = 15.'),
 [a('15 kareyi diz. 3 sıra yap, her sırada 5 kare olur. Hiç artmaz.',dik([(3,5)])),
  a('Sıra sayısı da sütun sayısı da çarpandır. Burada 3 ile 5’i gördün.')],
 q('Hangisi 18’in çarpanı **değildir**?',['6','4','9'],1,['6 × 3 = 18. 6 bir çarpan.','9 × 2 = 18. 9 bir çarpan.'],'Evet: 4 × 4 = 16, 4 × 5 = 20. 18 arada kalıyor.')),
P(B1_,'Bütün çarpanları kaçırmadan bulmak',[
 a('Çarpanlar **çift çift** gelir. Birini bulunca eşini de bulmuş olursun. 2’yi buldun mu, 2 × 6’dan 6’yı da bulursun.'),
 b('18’in çarpanlarını birlikte bulalım. 1’den başla, sırayla dene.','1 × 18 = 18, ikisini yaz','2 × 9 = 18, ikisini yaz','3 × 6 = 18, ikisini yaz','4 olmuyor, 5 olmuyor'),
 a('Sıra 6’ya geldi. Ama 6’yı zaten yazmıştık. **Çiftler buluştu**, artık dur.',tablo([['1','18'],['2','9'],['3','6']],w=(80,80))),
 a('Tabloyu say: 1, 2, 3, 6, 9, 18. Yani 18’in **6 tane** çarpanı var.'),
 a('1’i ve sayının kendisini unutma. En çok onlar unutulur.'),
 b('Bazen eşi kendisidir. 16’ya bak.','1 × 16','2 × 8','4 × 4: 4’ü **bir kez** yaz','çarpanlar: 1, 2, 4, 8, 16 → 5 tane')],
 q('20’nin kaç tane çarpanı vardır?',['5','4','6'],2,['Biri eksik kalmış. Çiftleri yaz: 1 × 20, 2 × 10, 4 × 5.','1 ile 20 unutulmuş olabilir. Onlar da çarpan.'],'Evet: 1, 2, 4, 5, 10, 20.'),
 [a('Çarpanları iki uçtan yaz. Solda küçükler, sağda eşleri olsun.',tablo([['1','20'],['2','10'],['4','5']],w=(80,80))),
  a('Üç satır, her satırda iki sayı var. 3 × 2 = 6 sayı.')],
 q('9’un kaç tane çarpanı vardır?',['4','3','2'],1,['3 × 3’teki 3 iki kez sayılmış. Bir kez yaz.','1 ile 9’u buldun. Bir de 3 × 3 var.'],'Evet: 1, 3, 9.')),
P(B1_,'Kat ne demek?',[
 a('Bir kolide 6 yumurta var. Koli koli alıyorsun. Kaç yumurtan olabilir?',gruplar(3,6,'6, 12, 18… hep altışar artıyor')),
 b('Sayalım.','1 koli: 6 × 1 = 6','2 koli: 6 × 2 = 12','3 koli: 6 × 3 = 18','4 koli: 6 × 4 = 24'),
 a('6, 12, 18, 24… Bu sayılara 6’nın **katları** denir. 6’yı 1, 2, 3, 4 ile çarparak bulunur.'),
 a('Katlar hiç bitmez, hep bir koli daha alabilirsin. Çarpanlar ise biter: 6’nın çarpanları yalnız 1, 2, 3, 6.'),
 a('Yönü aklında tut: **çarpanlar sayıdan büyük olmaz**, **pozitif katlar sayıdan küçük olmaz**. Pozitif, sıfırdan büyük demektir. Sayının kendisi ikisinde de vardır.',tablo([['1, 2, 3, 6','çarpanları'],['6, 12, 18, 24…','katları']],['6 için','adı'],w=(140,110))),
 a('Bir de şu cümleye alış: “24, 6’nın katıdır” ile “6, 24’ü böler” **aynı şeyi** söyler.')],
 q('Hangisi 8’in katıdır?',['4','32','28'],1,['4, 8’i böler. Yani 4 çarpan, kat değil. Kat için 8’er say.','8’er say: 8, 16, 24, 32. 28’e basmıyorsun.'],'Evet: 8 × 4 = 32.'),
 [a('Merdiven düşün, her basamak 8. Çıktıkça 8, 16, 24, 32, 40. Bastığın her sayı 8’in katı.'),
  a('Aşağı inip 8’i eşit parçalara bölersen 4, 2, 1 bulursun. Onlar çarpan.')],
 q('Hangisi 9’un katı **değildir**?',['27','45','39'],2,['9 × 3 = 27. Bu bir kat.','9 × 5 = 45. Bu da bir kat.'],'Evet: 9, 18, 27, 36, 45. 39’a basmadın.')),
P(B1_,'2’ye, 5’e, 10’a bölünme: son rakama bak',[
 a('Büyük bir sayının neye bölündüğünü bölme yapmadan anlamanın ipuçları var. İlk üçü için yalnız **son rakama** bakacağız.'),
 a('2’şer say: 2, 4, 6, 8, 10, 12, 14… Son rakam hep 0, 2, 4, 6 ya da 8. Bunlara **çift sayı** denir.'),
 a('5’er say: 5, 10, 15, 20, 25… Son rakam hep 0 ya da 5.'),
 a('10’ar say: 10, 20, 30… Son rakam hep 0.'),
 a('Kural çıktı.',tablo([['2’ye','0, 2, 4, 6, 8'],['5’e','0, 5'],['10’a','0']],['bölünür','son rakamı'],w=(100,140))),
 b('Birlikte: 130 hangilerine bölünür?','son rakam 0','0 çift: 2’ye bölünür','0 ya da 5’ten biri: 5’e bölünür','son rakam 0: 10’a da bölünür')],
 q('Hangisi hem 2’ye hem 5’e bölünür?',['45','70','52'],1,['Son rakam 5: 5’e bölünür. Ama 5 çift değil, 2’ye bölünmez.','Son rakam 2: 2’ye bölünür. Ama 5’e bölünmesi için 0 ya da 5 gerekir.'],'Evet: son rakam 0, ikisine de uyar.'),
 [a('Paraya benzet. 5 liralıklarla ödeyebildiğin tutarlar 0 ya da 5 ile biter: 35 lira, 40 lira.'),
  a('2’şer sayınca yalnız çift sayılara basarsın. İki listede birden olanlar 0 ile bitenler: 10, 20, 30.')],
 q('Hangisi 5’e bölünür ama 2’ye **bölünmez**?',['85','90','54'],0,['Son rakam 0 çifttir. 90, 2’ye de bölünür.','Son rakam 4. 5’e bölünmek için 0 ya da 5 olmalı.'],'Evet: son rakam 5; 5’e bölünür, çift değil.')),
P(B1_,'3’e ve 9’a bölünme: rakamları topla',[
 a('3 için son rakam işe yaramaz. 13’ün sonunda 3 var ama 3’e bölünmez: 3 × 4 = 12, 1 artar.'),
 a('3’te ipucu şu: **rakamları topla**. Toplam 3’ün katıysa sayı da 3’e bölünür.'),
 b('72’yi deneyelim.','rakamları: 7 ve 2','7 + 2 = 9','9, 3’ün katı: 72 bölünür','kontrol: 3 × 24 = 72'),
 a('Neden böyle? 10’u 3’lere ayırınca 1 artar (9 + 1). 70’te 7 tane 10 var, 7 artar. Yanındaki 2 ile 9 olur. Artanların toplamı da bölünürse iş tamamdır.'),
 a('9 için de aynısı: 10’u 9’a ayırınca da 1 artar. Rakamların toplamı **9’un katıysa** sayı 9’a bölünür.'),
 b('126’ya bakalım.','1 + 2 + 6 = 9','9, 3’ün katı: 3’e bölünür','9, 9’un da katı: 9’a bölünür'),
 b('Her 3’e bölünen 9’a bölünmez. Örnek 24:','2 + 4 = 6','6, 3’ün katı: 3’e bölünür','6, 9’un katı değil: 9’a bölünmez')],
 q('Hangisi 3’e bölünür?',['43','53','51'],2,['Son rakama bakılmış olabilir. Rakamları topla: 4 + 3 = 7.','Son rakam 3 ama toplam 5 + 3 = 8. 8, 3’ün katı değil.'],'Evet: 5 + 1 = 6, 3’ün katı.'),
 [b('3’er saymak uzun sürerse sayıyı parçala. 51 için:','30 + 21 = 51','30 = 3 × 10','21 = 3 × 7','ikisi de 3’lerden oluştu, 51 de öyle')],
 q('Hangisi 9’a bölünür?',['39','81','93'],1,['Son rakamı 9 ama 3 + 9 = 12. 12, 9’un katı değil.','9 + 3 = 12. 3’ün katı ama 9’un değil.'],'Evet: 8 + 1 = 9.')),
P(B2_,'Asal sayı',[
 a('7 kareyle dikdörtgen yapmayı dene. Yalnız tek sıra çıkar. 2 sıra yapsan bir kare artar.',dik([(1,7)])),
 a('Demek ki 7’nin yalnız iki çarpanı var: 1 ve 7. Başka hiçbir sayı 7’yi kalansız bölmez.'),
 a('Yalnız 1’e ve kendisine bölünen, 1’den büyük sayılara **asal sayı** denir.'),
 a('6 asal değil. 1 ile 6’dan başka 2 ve 3’e de bölünür.',dik([(1,6),(2,3)])),
 a('**1 asal değildir.** Asal sayının tam iki çarpanı olur. 1’in ise tek çarpanı var, o da kendisi.'),
 a('**Çift olan tek asal 2’dir.** 4, 6, 8, 10… hepsi 2’ye de bölünür, asal olamaz.'),
 a('30’a kadar olan asallar bunlar. İlk altısını aklında tutman çok işine yarar.',tablo([['2','3','5','7','11'],['13','17','19','23','29']],w=(52,)*5))],
 q('Hangisi asal sayıdır?',['1','9','11'],2,['1’in tek çarpanı var. Asal için iki çarpan gerekir.','9 = 3 × 3. 1 ve 9’dan başka 3’e de bölünür.'],'Evet: 11 yalnız 1’e ve 11’e bölünür.'),
 [a('Kareleri diz oyunu oyna. Tek sıradan başka dikdörtgen çıkıyorsa sayı asal değil. 9 kareyle 3 sıra çıkar.',dik([(3,3)])),
  a('11 kareyle 2 sıra yapsan 1 artar, 3 sıra yapsan 2 artar. Yalnız tek sıra olur.')],
 q('Hangisi asal **değildir**?',['15','13','2'],0,['13 yalnız 1’e ve 13’e bölünür. Asaldır.','2 yalnız 1’e ve 2’ye bölünür. Çift ama asal.'],'Evet: 15 = 3 × 5.')),
P(B2_,'Asal gibi görünen sayılar',[
 a('Sayı büyüyünce göz yanılır. 51 asal gibi durur ama değildir. Emin olmanın yolu **sırayla denemek**.'),
 a('Sırayla küçük asallara böl: 2, 3, 5, 7… Kendisinden başka biri kalansız bölerse asal değildir. 4’ü, 6’yı denemene gerek yok; 2 bölmediyse onlar da bölmez.'),
 b('51’i deneyelim.','2: son rakam 1, olmaz','3: 5 + 1 = 6, olur','51 = 3 × 17','51 asal **değil**'),
 b('Şimdi 37.','2: son rakam 7, olmaz','3: 3 + 7 = 10, olmaz','5: son rakam 7, olmaz','7: 7 × 5 = 35, 2 artar, olmaz'),
 a('Nerede duracağız? Denediğin asalın **kendisiyle çarpımı sayıyı geçince**. 7 × 7 = 49, 37’yi geçti. Bölen olsaydı şimdiye kadar çıkardı. 37 **asal**.'),
 b('7’nin ipucu yok, bölerek bakarız. 91’e dikkat:','7 × 13 = 91','91 asal değil')],
 q('Hangisi asaldır?',['57','49','41'],2,['Rakamlarını topla: 5 + 7 = 12. 12, 3’ün katı.','7 × 7 kaç eder? Bir kontrol et.'],'Evet: 2, 3, 5 bölmüyor; 7 × 7 = 49 de 41’i geçti.'),
 [a('Sayıyı kapılardan geçir. 2 kapısı son rakama, 3 kapısı rakam toplamına, 5 kapısı son rakama bakar. 7 kapısında elle bölersin.'),
  a('10’dan büyük bir sayı bu kapılardan birine takılırsa asal değildir. 39 hangi kapıya takılıyor, 41 takılıyor mu, dene.')],
 q('Hangisi asal **değildir**?',['47','39','43'],1,['2, 3, 5 ve 7’yi dene. 47’yi hiçbiri bölmez.','4 + 3 = 7, 3’e bölünmez. Son rakam 2 ve 5’e uymaz. 7 × 6 = 42, 1 artar. Asaldır.'],'Evet: 3 + 9 = 12, yani 39 = 3 × 13.')),
P(B2_,'Kısa yazma: üs',[
 a('Az sonra aynı sayıyı tekrar tekrar çarpacağız. Bunun kısa yazılışını hatırlayalım.'),
 a('2 × 2 × 2’de üç tane 2 var. Bunu 2^{3} diye yazarız. Küçük sayıya **üs** denir, kaç tane olduğunu söyler.'),
 b('2^{3}’ü hesaplayalım.','2 × 2 × 2','2 × 2 = 4','4 × 2 = 8'),
 a('Dikkat: 2^{3}, 2 × 3 değildir. 2 × 3 = 6, oysa 2^{3} = 8.',tablo([['2³','2 × 2 × 2','8'],['3²','3 × 3','9'],['5¹','bir tane 5','5']],w=(60,120,60))),
 b('Farklı sayılar karışıksa herkes kendi grubuna: 2 × 2 × 3 × 3 × 3','iki tane 2: 2^{2}','üç tane 3: 3^{3}','yazılış: 2^{2} × 3^{3}'),
 a('Yalnız bir tane olan sayının üssünü yazmayız. 2 × 2 × 5 = 2^{2} × 5')],
 q('2 × 2 × 2 × 7 kısaca nasıl yazılır?',['2^{3} × 7','6 × 7','14^{3}'],0,['2’ler toplanmış. Oysa çarpılıyorlar; kaç tane olduğunu üste yaz.','2 ile 7 birleştirilmiş. 7’den yalnız bir tane var, ayrı durur.'],'Evet: üç tane 2, bir tane 7.'),
 [a('Aynıları bir kümeye topla, kümenin kaç kişi olduğunu üste yaz.',tablo([['2, 2, 2','3 kişi','2³'],['7','1 kişi','7']],w=(90,80,60)))],
 q('2^{2} × 3 × 5 kaç eder?',['30','60','12'],1,['2^{2} yerine 2 alınmış. İki tane 2 var: 4.','Sayılar toplanmış: 4 + 3 + 5. Aralarında çarpı var.'],'Evet: 4 × 3 = 12, 12 × 5 = 60.')),
P(B2_,'Çarpan ağacı',[
 a('Asal olmayan her sayı daha küçük sayıların çarpımıdır. Parçalayıp en dibe, yani **asallara** kadar inelim.'),
 a('12 ile başla. 12 = 2 × 6. İki dal çiz. 2 asal, o dal bitti. 6 asal değil, onu da ayır: 6 = 2 × 3',agac(('12','2',('6','2','3')))),
 a('Yuvarlakların hepsi asal. Dallar bitti. 12 = 2 × 2 × 3 = 2^{2} × 3'),
 a('Kural tek: **bir daldaki iki sayının çarpımı üstteki sayıyı verir**.'),
 a('Başka yerden başlasan ne olur? 12 = 3 × 4, 4 = 2 × 2. Asallar yine 2, 2, 3.',agac(('12','3',('4','2','2')))),
 a('Yol değişir, sonuç değişmez. 1’den büyük her sayının asalları kendine özgüdür, kimlik gibi.'),
 a('Dallara 1 yazma. 1 asal değil, 1 × 12 yazarsan sayı hiç küçülmez.')],
 q('Ağaçta soru işaretinin yerine ne gelir?',['7','18','9'],0,['21’den 3 çıkarılmış. Dalda çarpma var: 3 × ? = 21.','Dalda çarpma var. 3 × 9 = 27 eder, 21 değil.'],'Evet: 3 × 7 = 21.',agac(('42','2',('21','3','?')))),
 [a('Yukarıdan aşağı inerken böl. 21’in bir dalı 3 ise öteki 21 ÷ 3.'),
  a('Aşağıdan yukarı çıkarken çarp. Kontrol için: 3 × 7 = 21, 2 × 21 = 42.')],
 q('Ağacın tepesindeki sayı kaçtır?',['10','20','30'],2,['Asallar toplanmış: 2 + 3 + 5. Dallarda çarpma var.','2 × 5 ile durulmamalı, 3 de var. Önce 3 × 5.'],'Evet: 3 × 5 = 15, 2 × 15 = 30.',agac(('?','2',('?','3','5'))))),
P(B2_,'Çizgi çekip bölmek',[
 a('Ağaç büyük sayılarda dağılır. Daha derli toplu bir yol var: bir çizgi çek. Sola sayıyı, sağa böldüğün **asalı** yaz.'),
 b('60’ı ayıralım. Hep en küçük asaldan başla.','60 ÷ 2 = 30','30 ÷ 2 = 15','15 çift değil, 3’ü dene: 15 ÷ 3 = 5','5 asal: 5 ÷ 5 = 1'),
 a('Kâğıtta böyle görünür. **1 kalınca** iş biter.',cetvel([(60,2),(30,2),(15,3),(5,5),(1,'')],'60 = 2² × 3 × 5')),
 a('Sağdaki sayıları çarp: 2 × 2 × 3 × 5 = 60. Başladığın sayıya döndün, doğru yaptın.'),
 b('Bir de 90.','90 ÷ 2 = 45','45 ÷ 3 = 15','15 ÷ 3 = 5, sonra 5 ÷ 5 = 1','90 = 2 × 3^{2} × 5'),
 a('Bir asal bölüyorsa bırakma, **bölebildiğin kadar** böl. Bölmeyince sıradaki asala geç.'),
 a('Sağa yalnız asal yazılır. 4, 6, 9, 10 yazarsan iş yarıda kalmış olur.')],
 q('84’ün asal çarpanlarına ayrılmış hâli hangisidir?',['4 × 3 × 7','2 × 3 × 7','2^{2} × 3 × 7'],2,['Çarpım 84 ediyor ama 4 asal değil. Onu da ayır.','Çarp bakalım: 2 × 3 × 7 = 42. Bir tane 2 eksik.'],'Evet: 84, 42, 21, 7, 1.'),
 [a('Soğan soyar gibi düşün. Her bölmede bir kabuk çıkıyor.',cetvel([(28,2),(14,2),(7,7),(1,'')],'28 = 2² × 7')),
  a('Kabukları yan yana çarpınca soğan geri gelir: 2 × 2 × 7 = 28')],
 q('50’nin asal çarpanlarına ayrılmış hâli hangisidir?',['5 × 10','2 × 5^{2}','2^{2} × 5'],1,['Çarpım 50 ediyor ama 10 asal değil.','Üs yanlış yerde. Bu 4 × 5 = 20 eder.'],'Evet: 50, 25, 5, 1.')),
P(B2_,'Çarpan mı, asal çarpan mı?',[
 a('Soruda iki söz birbirine benzer: “çarpanları” ve “**asal** çarpanları”. İkisi başka şey ister.'),
 b('20’nin çarpanları:','1 × 20, 2 × 10, 4 × 5','1, 2, 4, 5, 10, 20'),
 a('Bunların içinde asal olanlar yalnız 2 ve 5. Demek ki 20’nin **asal çarpanları** 2 ve 5’tir.',tablo([['1','asal değil'],['2','asal'],['4','2 × 2, asal değil'],['5','asal'],['10','2 × 5, asal değil'],['20','2 × 10, asal değil']],w=(50,160))),
 b('Kısa yolu: asal çarpanlarına ayır, farklı olanları birer kez say.','20 = 2^{2} × 5','farklı asallar: 2 ve 5'),
 a('Bir kontrolün de var: “asal çarpanlarının çarpımı biçiminde yaz” denirse iki şeye bak. **Tabandakiler asal mı? Çarpım sayıyı veriyor mu?**'),
 b('72 = 2^{3} × 9 olur mu?','çarpım 8 × 9 = 72, tamam','ama 9 asal değil','doğrusu: 2^{3} × 3^{2}')],
 q('18’in **asal** çarpanları hangileridir?',['1, 2 ve 3','2 ve 9','2 ve 3'],2,['1 asal değildir, listeden çıkar.','9 bir çarpan ama asal değil: 3 × 3.'],'Evet: 18 = 2 × 3^{2}, farklı asallar 2 ve 3.'),
 [a('Ağacın en altındaki yuvarlaklar asal çarpanlardır. Aynısı iki kez varsa adını bir kez söylersin.',agac(('18','2',('9','3','3'))))],
 q('40’ın asal çarpanlarının çarpımı biçiminde yazılışı hangisidir?',['2^{3} × 5','2^{2} × 10','2 × 5^{2}'],0,['Çarpım 40 ediyor ama 10 asal değil.','Bu 2 × 25 = 50 eder.'],'Evet: 8 × 5 = 40, tabanlar asal.')),
P(B3_,'Ortak bölen ve EBOB',[
 a('12 elma, 18 portakal var. İçleri aynı poşetler hazırlayacaksın, hiç meyve artmayacak. Kaç poşet yapabilirsin?'),
 a('Poşet sayısı 12’yi de 18’i de kalansız bölmeli. İkisini de bölen sayılara **ortak bölen** denir.'),
 b('Çarpanları alt alta yazalım.','12: 1, 2, 3, 4, 6, 12','18: 1, 2, 3, 6, 9, 18','iki satırda da olanlar: 1, 2, 3, 6'),
 a('Ortadaki kutu ortak bölenler.',kume(['4','12'],['1','2','3','6'],['9','18'],('yalnız 12’nin','ikisinin','yalnız 18’in'))),
 a('**En çok** kaç poşet? Ortakların en büyüğü 6. Buna **en büyük ortak bölen**, kısaca **EBOB** denir. EBOB(12, 18) = 6 diye yazılır.'),
 b('Kontrol edelim: 6 poşet.','12 ÷ 6 = 2 elma','18 ÷ 6 = 3 portakal','hiç artmadı'),
 a('3 de ortak bölen ama en büyüğü değil. Bir ortak bölen bulunca durma, daha büyüğü var mı bak.')],
 q('EBOB(8, 20) kaçtır?',['2','4','8'],1,['2 ortak bölen, doğru. Ama daha büyük bir ortak var mı?','8, 20’yi bölmez: 8 × 2 = 16, 8 × 3 = 24.'],'Evet: 4 ikisini de böler, daha büyüğü yok.'),
 [a('Küçük sayının çarpanlarını **büyükten küçüğe** dene. 8’in çarpanları: 8, 4, 2, 1.'),
  b('Hangisi 20’yi de böler?','8: 20’yi bölmez','4: 20’yi böler, dur')],
 q('EBOB(15, 25) kaçtır?',['3','5','1'],1,['3, 15’i böler ama 25’i bölmez: 2 + 5 = 7.','1’den büyük ortak bölen var. İkisi de 5 ile bitiyor.'],'Evet: 15 = 5 × 3, 25 = 5 × 5.')),
P(B3_,'EBOB’u asal çarpanlarla bulmak',[
 a('Büyük sayılarda bütün çarpanları yazmak uzun sürer. Asal çarpanlar işi kısaltır.'),
 b('24 ve 36’nın EBOB’u için ikisini de ayır.','24 = 2 × 2 × 2 × 3','36 = 2 × 2 × 3 × 3'),
 a('Şimdi **eşleştir**. Üstte üç, altta iki tane 2 var: iki çift olur. Üstte bir, altta iki tane 3 var: bir çift olur.',tablo([['24','2','2','2','3',' '],['36','2','2',' ','3','3'],['ortak','2','2',' ','3',' ']],w=(70,40,40,40,40,40))),
 b('Eşleşenleri çarp.','2 × 2 × 3','= 12','EBOB(24, 36) = 12'),
 a('Üslerle bakınca: 24 = 2^{3} × 3, 36 = 2^{2} × 3^{2}. Eşleşme sayısı hep **küçük üs** kadar oldu.'),
 a('Kural: EBOB için **yalnız ortak asalları**, **küçük üssüyle** al ve çarp.'),
 b('Birlikte: 40 = 2^{3} × 5 ve 60 = 2^{2} × 3 × 5','ortak asallar: 2 ve 5 (3 ortak değil)','2’nin küçük üssü 2, 5’in üssü 1','2^{2} × 5 = 20')],
 q('A = 2^{2} × 3 × 7, B = 2 × 3^{2} ise EBOB(A, B) kaçtır?',['6','36','42'],0,['Büyük üsler alınmış: 4 × 9. EBOB’da küçük üs alınır.','7 yalnız A’da var. Ortak olmayan alınmaz.'],'Evet: 2 × 3 = 6.'),
 [a('İki çocuğun taşlarını düşün. İkisinde de olanı ortaya koyuyorlar. Birinde 3 taş, ötekinde 2 taş varsa en fazla 2 çift çıkar.'),
  a('Birinde hiç olmayan taştan çift çıkmaz. O yüzden ortak olmayan asal alınmaz.')],
 q('A = 2^{3} × 5, B = 2^{2} × 5^{2} ise EBOB(A, B) kaçtır?',['10','200','20'],2,['2’den iki tane ortak. Yalnız biri alınmış.','Büyük üsler alınmış: 8 × 25. Küçük üsleri al.'],'Evet: 2^{2} × 5 = 20.')),
P(B3_,'Ortak kat ve EKOK',[
 a('Bir musluk 4 dakikada bir, öteki 6 dakikada bir damlıyor. Şimdi ikisi birden damladı. Yeniden ne zaman birlikte damlarlar?'),
 b('Damlama dakikalarını yaz. Bunlar 4’ün ve 6’nın katları.','4: 4, 8, **12**, 16, 20, **24**…','6: 6, **12**, 18, **24**…','iki satırda da olanlar: 12, 24…'),
 a('İki listede birden olan sayılara **ortak kat** denir. Dakika 12’de, 24’te, 36’da hep birlikteler.',zipla(4,6,24)),
 a('İlk buluşma 12’de. Pozitif ortak katların en küçüğüne **en küçük ortak kat**, kısaca **EKOK** denir: EKOK(4, 6) = 12'),
 a('Sonraki buluşmalar hep EKOK’un katları: 12, 24, 36, 48…'),
 a('4 × 6 = 24 de ortak kat ama en küçüğü değil. **İki sayıyı çarpmak her zaman EKOK’u vermez.**')],
 q('EKOK(6, 9) kaçtır?',['54','18','3'],1,['54 ortak kat, ama daha önce buluşuyorlar. Katları sırayla yaz.','3 ikisini de **bölüyor**, bu EBOB. Kat, sayılardan küçük olamaz.'],'Evet: 6, 12, 18 ve 9, 18.'),
 [b('Kısa liste yolu: **büyük sayının** katlarını yaz, küçüğe bölünen ilk sayıda dur. 6 ile 8 için:','8: 6’ya bölünmez','16: bölünmez','24: 6 × 4 = 24, bölünür','EKOK = 24')],
 q('EKOK(8, 12) kaçtır?',['4','96','24'],2,['4 ikisini de böler, bu EBOB. Kat arıyoruz.','8 × 12 = 96 ortak kat ama en küçüğü değil. 12’nin katlarını dene.'],'Evet: 12 olmadı, 24 hem 8’in hem 12’nin katı.')),
P(B3_,'EKOK’u asal çarpanlarla bulmak',[
 a('EKOK iki sayının da katı olacak. Yani içinde **iki sayının da bütün asalları** bulunmalı.'),
 b('12 ile 18’e bakalım.','12 = 2^{2} × 3','18 = 2 × 3^{2}'),
 a('12’yi içermesi için iki tane 2 gerekiyor. 18’i içermesi için iki tane 3 gerekiyor. Fazlasına gerek yok.',tablo([['12','2','2','3',' '],['18','2',' ','3','3'],['EKOK','2','2','3','3']],w=(70,45,45,45,45))),
 b('Hepsini çarp.','2 × 2 × 3 × 3 = 36','kontrol: 36 ÷ 12 = 3','kontrol: 36 ÷ 18 = 2'),
 a('Kural: EKOK için görünen **bütün asalları**, **büyük üssüyle** al ve çarp.'),
 b('Birlikte: 20 = 2^{2} × 5 ve 24 = 2^{3} × 3','bütün asallar: 2, 3, 5','büyük üsler: 2^{3}, 3, 5','8 × 3 × 5 = 120'),
 a('Yan yana koyalım.',tablo([['EBOB','yalnız ortak','küçük üs'],['EKOK','hepsi','büyük üs']],['','asallar','üs'],w=(70,120,90)))],
 q('A = 2^{2} × 5, B = 2 × 3 × 5 ise EKOK(A, B) kaçtır?',['60','10','30'],0,['Bu EBOB: ortaklar küçük üsle alınmış. EKOK’ta hepsi alınır.','2’nin üssü küçük alınmış. A’da iki tane 2 var.'],'Evet: 2^{2} × 3 × 5 = 60.'),
 [a('Alet çantası gibi düşün. Bir işe 2 tornavida, ötekine 1 tornavida ve 1 çekiç gerekiyor. İki işi de ayrı ayrı yapabilen en küçük çanta: 2 tornavida, 1 çekiç.'),
  a('Tornavidaları toplayıp 3 koymazsın. **Çok isteyene yetecek kadar** koyarsın. Büyük üs bu yüzden alınır.')],
 q('EKOK(10, 15) kaçtır?',['150','30','5'],1,['10 × 15 yapılmış. 5’ten bir tane yeter, iki tane koyulmuş.','5 ikisini de böler, bu EBOB.'],'Evet: 10 = 2 × 5, 15 = 3 × 5; 2 × 3 × 5 = 30.')),
P(B3_,'İkisini birden bölmek: yıldız yöntemi',[
 a('İki sayıyı aynı çizgide birlikte bölebilirsin. Hem EBOB hem EKOK tek seferde çıkar.'),
 b('36 ile 60’ı yan yana yaz, bölmeye başla.','2 ikisini de böler: 18 ve 30, yıldız ★','2 ikisini de böler: 9 ve 15, yıldız ★','3 ikisini de böler: 3 ve 5, yıldız ★'),
 b('Devam. Artık ortak bölen yok.','3 yalnız soldakini böler: 1 ve 5','5’i **aynen indir**, yıldız koyma','5 yalnız sağdakini böler: 1 ve 1, bitti'),
 a('Kâğıtta tamamı bu.',cetvel([(36,60,'2 ★'),(18,30,'2 ★'),(9,15,'3 ★'),(3,5,'3'),(1,5,'5'),(1,1,'')])),
 b('**EBOB: yalnız yıldızlılar.** Çünkü onlar ikisini birden böldü.','2 × 2 × 3','EBOB = 12'),
 b('**EKOK: sağdakilerin hepsi.**','2 × 2 × 3 × 3 × 5','EKOK = 180')],
 q('Bu çizelgede EBOB kaçtır?',['60','2','4'],2,['Sağdakilerin hepsi çarpılmış. O EKOK. EBOB’a yalnız yıldızlılar girer.','Yıldızlı iki satır var, ikisini de çarp.'],'Evet: yıldızlılar 2 ve 2, çarpımı 4.',cetvel([(12,20,'2 ★'),(6,10,'2 ★'),(3,5,'3'),(1,5,'5'),(1,1,'')])),
 [a('Yıldız “ikisi de evet dedi” demek. Ortak karar EBOB’a girer.'),
  a('EKOK herkesin istediğini kapsar, o yüzden yıldızsızlar da girer. Bu çizelgede 2 × 3 × 7 = 42.',cetvel([(6,14,'2 ★'),(3,7,'3'),(1,7,'7'),(1,1,'')],'EBOB = 2, EKOK = 42'))],
 q('Bu çizelgede EKOK kaçtır?',['90','6','15'],0,['Yalnız yıldızlılar çarpılmış: 2 × 3. O EBOB.','Yalnız yıldızsızlar çarpılmış. Hepsini çarp.'],'Evet: 2 × 3 × 3 × 5 = 90.',cetvel([(18,30,'2 ★'),(9,15,'3 ★'),(3,5,'3'),(1,5,'5'),(1,1,'')]))),
P(B3_,'Çizelgeyi tersinden okumak',[
 a('Bazen çizelgenin üstü silinmiş olur, sen aşağıdan yukarı çıkarsın. İnerken bölüyorduk; **çıkarken çarpacağız**.'),
 a('Üstteki A ile B silinmiş. Bulalım.',cetvel([('A','B','2 ★'),('?','?','3'),(5,7,'5'),(1,7,'7'),(1,1,'')])),
 a('İkinci satırda 3’ün yıldızı yok: yalnız birini bölmüş. Hangisi? Sorunun verdiği ipucuna bakarız. Burada **soldakini** böldüğü söylensin.'),
 b('Bir satır yukarı çık.','sol: 5 × 3 = 15','sağ bölünmemişti, aynı kalır: 7'),
 b('Bir satır daha çık. 2’de yıldız var, **ikisini de** çarp.','A = 15 × 2 = 30','B = 7 × 2 = 14'),
 a('Aklında kalsın: yıldızlı satırda iki sayı da çarpılır. Yıldızsız satırda yalnız **bölünmüş olan** çarpılır, öteki aynen çıkar.')],
 q('3 ★ satırının altında 4 ile 7 yazıyor. O satırdaki sayılar kaçtır?',['12 ve 7','12 ve 21','7 ve 10'],1,['Yıldız var: 3 ikisini de bölmüş. İkisini de çarp.','3 eklenmiş. Yukarı çıkarken çarpılır.'],'Evet: 4 × 3 = 12, 7 × 3 = 21.'),
 [b('Filmi geri sar. İnerken ne yapıldıysa tersini yap.','inerken 12 ÷ 3 = 4','çıkarken 4 × 3 = 12')],
 q('Yıldızsız 2 satırının altında 5 ile 9 var; 2 yalnız soldakini bölmüş. O satırdaki sayılar kaçtır?',['10 ve 9','10 ve 18','5 ve 18'],0,['Yıldız yok. Sağdaki bölünmemişti, aynen çıkar.','Bölünen soldakiydi. Onu çarp, sağdakine dokunma.'],'Evet: 5 × 2 = 10, 9 aynen çıktı.')),
P(B3_,'Aralarında asal olmak',[
 a('8 ile 15’e bak. 8’in çarpanları 1, 2, 4, 8. 15’inkiler 1, 3, 5, 15. Ortak olan yalnız **1**.',kume(['2','4','8'],['1'],['3','5','15'],('yalnız 8’in','ikisinin','yalnız 15’in'))),
 a('1’den başka ortak böleni olmayan iki sayıya **aralarında asal** denir. EBOB’ları 1’dir.'),
 a('Dikkat: 8 asal değil, 15 de asal değil. Ama **aralarında** asallar. Söz, sayıların kendisini değil ikisinin ilişkisini anlatır.'),
 b('9 ile 21 aralarında asal mı? İkisini birden bölen ara.','2: ikisi de tek, olmaz','3: 9 bölünür, 21 bölünür','ortak bölen 3 var: aralarında asal **değil**'),
 a('Kısa yolu: asallarına ayır. **Ortak asal yoksa** aralarında asaldır. 8 = 2^{3}, 15 = 3 × 5: ortak yok.')],
 q('Hangi iki sayı aralarında asaldır?',['14 ile 21','10 ile 27','15 ile 33'],1,['7 ikisini de böler: 14 = 7 × 2, 21 = 7 × 3.','3 ikisini de böler: 1 + 5 = 6, 3 + 3 = 6.'],'Evet: 10 = 2 × 5, 27 = 3^{3}; ortak asal yok.'),
 [a('İki aileyi düşün. Aileler asalları. 10 ailesinde 2 ve 5 var. 27 ailesinde yalnız 3 var. Ortak akraba yok, demek ki aralarında asallar.')],
 q('Hangi sayı 12 ile aralarında asaldır?',['9','10','25'],2,['3 ikisini de böler: 9 = 3 × 3, 12 = 3 × 4.','İkisi de çift, 2 ikisini de böler.'],'Evet: 12’de 2 ve 3, 25’te yalnız 5 var.')),
P(B3_,'Aralarında asalsa iş kısalır',[
 b('Aralarında asal iki sayının EKOK’u doğrudan **çarpımlarıdır**. Ortak asal olmadığı için hiçbir şey eksilmez.','EKOK(8, 15) = 8 × 15','= 120'),
 a('Ortak bölen varsa bu kısa yol çalışmaz: 9 × 21 = 189, oysa EKOK(9, 21) = 63.'),
 b('Kesirde de işe yarar. Üstü ve altı EBOB’a bölersen kesir sadeleşir, değeri değişmez: {{12|18}}','EBOB(12, 18) = 6','12 ÷ 6 = 2, 18 ÷ 6 = 3: {{2|3}}','2 ile 3 artık aralarında asal'),
 b('Kesirden sayı da bulursun. {{a|b}} = {{20|28}} ve a ile b aralarında asal ise:','EBOB(20, 28) = 4','20 ÷ 4 = 5, 28 ÷ 4 = 7','a = 5, b = 7'),
 b('Bir de çarpımdan: çarpımı 40 olan, aralarında asal iki sayı?','2 × 20 ve 4 × 10: ikisi de çift, olmaz','1 × 40 olur, 5 × 8 olur','40’taki bütün 2’ler aynı sayıda kalmalı')],
 q('EKOK(7, 9) kaçtır?',['63','21','1'],0,['21, 9’un katı değil: 9 × 2 = 18, 9 × 3 = 27.','1 bunların EBOB’u. EKOK en az 9 olmalı.'],'Evet: ortak asal yok, 7 × 9 = 63.'),
 [a('Ortak asal, EKOK’ta bir kez yazılıp yer kazandıran şeydi. Ortak yoksa kazanç da yok, hepsini çarparsın.'),
  b('4 ile 9 için:','4 = 2 × 2, 9 = 3 × 3','hepsi: 2 × 2 × 3 × 3 = 36','4 × 9 da 36')],
 q('{{18|24}} en sade hâliyle hangisidir?',['{{9|12}}','{{3|4}}','{{6|8}}'],1,['Yalnız 2’ye bölünmüş. 9 ile 12’yi 3 de böler.','Yalnız 3’e bölünmüş. 6 ile 8 hâlâ çift.'],'Evet: EBOB 6; 3 ile 4 aralarında asal.')),
P(B3_,'Biri ötekinin katıysa',[
 a('6 ile 24’e bak. 24, 6’nın katı: 6 × 4 = 24. Böyle çiftlerde hesap yapmana gerek yok.'),
 b('EBOB için: ikisini de bölen en büyük sayı.','6’nın en büyük böleni 6’nın kendisi','6, 24’ü de böler','EBOB(6, 24) = 6'),
 b('EKOK için: ikisinin de katı olan en küçük sayı.','24’ün en küçük katı 24’ün kendisi','24, 6’nın da katı','EKOK(6, 24) = 24'),
 a('Demek ki biri ötekinin katıysa **EBOB küçük sayı, EKOK büyük sayıdır**.',zipla(3,12,24)),
 a('Şekilde 3 ile 12 var. 12’ler zaten 3’lerin durağına basıyor. İlk ortak durak 12.'),
 a('Kat değillerse bu yol çalışmaz. 6 ile 15 için 15, 6’nın katı değil; asallarla bulman gerekir.')],
 q('EKOK(9, 36) kaçtır?',['9','324','36'],2,['9 küçük sayı, EBOB odur.','9 × 36 çarpılmış. Ortak kat ama 36 zaten 9’un katı.'],'Evet: 36, 9’un katı.'),
 [a('Biri 5 günde, öteki 10 günde bir gelen iki misafir. 10 günde bir gelen her geldiğinde 5’lik de orada. İlk buluşma 10. gün.'),
  a('Bu yüzden EKOK(5, 10) = 10, ikisini de bölen en büyük sayı ise 5.')],
 q('EBOB(7, 28) kaçtır?',['28','7','1'],1,['28 büyük sayı, EKOK odur. 28, 7’yi bölmez.','7, 28’i de böler: 7 × 4 = 28.'],'Evet: 28, 7’nin katı; EBOB küçük sayı.')),
P(B3_,'EBOB ile EKOK’un gizli bağı',[
 a('Bir deneme yapalım. 12 ile 18’i al. EBOB’ları 6, EKOK’ları 36.'),
 b('Önce sayıları, sonra EBOB ile EKOK’u çarp.','12 × 18 = 216','6 × 36 = 216','ikisi aynı'),
 a('Tesadüf değil. Asallara bak: üslerin **küçüğü** EBOB’a, **büyüğü** EKOK’a gitti. Hiçbiri kaybolmadı, yalnız yer değiştirdi.',tablo([['12 = 2² × 3','18 = 2 × 3²'],['EBOB = 2 × 3','EKOK = 2² × 3²']],w=(135,135))),
 a('Kural: **iki sayının çarpımı = EBOB × EKOK**. Bu kural yalnız **iki** sayı için geçerlidir, üç sayıda çalışmayabilir.'),
 b('Ne işe yarar? EBOB’u 4, EKOK’u 60 olan iki sayıdan biri 12. Öteki?','çarpım: 4 × 60 = 240','öteki: 240 ÷ 12 = 20','kontrol: EBOB(12, 20) = 4')],
 q('EBOB’u 5, EKOK’u 30 olan iki sayıdan biri 10’dur. Öteki kaçtır?',['15','25','3'],0,['EKOK’tan EBOB çıkarılmış. Önce çarp: 5 × 30 = 150.','30 ÷ 10 yapılmış. EBOB da çarpıma girer.'],'Evet: 150 ÷ 10 = 15.'),
 [a('Aynı parayı iki cüzdana farklı bölüştürmek gibi. Toplam değişmez. Burada “toplam” yerine **çarpım** değişmiyor.'),
  b('Eksik cüzdanı bul: 6 × ? = 2 × 24','2 × 24 = 48','48 ÷ 6 = 8')],
 q('EBOB’u 3, EKOK’u 36 olan iki sayıdan biri 9’dur. Öteki kaçtır?',['4','33','12'],2,['36 ÷ 9 yapılmış. Önce 3 × 36’yı bul.','36 − 3 yapılmış. Burada çarpma ve bölme var.'],'Evet: 3 × 36 = 108, 108 ÷ 9 = 12.')),
P(B4_,'EBOB mu, EKOK mu?',[
 a('Problemlerde kimse “EBOB’u bul” demez. Sen anlayacaksın. Sorulacak soru şu: **elimdeki parçalanıyor mu, birikiyor mu?**'),
 a('**Parçalanıyorsa** (kesmek, poşetlemek, torbalamak, bölmek) aradığın sayı verilenlerden **büyük olamaz**. Bir **bölen** ararsın: EBOB.',serit([1]*4,['?']*4,'uzun ip, küçük eşit parçalar')),
 a('**Birikiyorsa** (yan yana dizmek, tekrar tekrar gelmek, yeniden buluşmak) aradığın sayı verilenlerden **küçük olamaz**. Bir **kat** ararsın: EKOK.',serit([1]*4,['4']*4,'küçük parçalar, büyüyen uzunluk')),
 b('Birlikte: 24 ve 30 kg pirinç, eşit ve en büyük torbalara konacak.','pirinç torbalara **bölünüyor**','torba 24 kg’dan büyük olamaz','EBOB'),
 b('Bir de: iki gemi 6 ve 8 günde bir limana uğruyor. Ne zaman buluşurlar?','günler **birikiyor**','cevap 8’den küçük olamaz','EKOK'),
 a('“En çok” görünce EKOK, “en az” görünce EBOB deme. “**En az** kaç torba gerekir?” sorusu EBOB’dur: torba az olsun diye torbayı büyük yaparsın.')],
 q('İki kurdele, hiç artmadan eşit ve en uzun parçalara kesilecek. Ne ararım?',['EKOK','EBOB','İki uzunluğun toplamı'],1,['“En uzun” sözü yanıltmasın. Parça, kurdeleden uzun olamaz.','Toplam, ortak parça boyunu söylemez. Kurdeleler ayrı ayrı kesiliyor.'],'Evet: kurdele parçalanıyor, bölen arıyoruz.'),
 [a('Cevabın büyüklüğünü tahmin et. Verilenlerin en küçüğünü geçemiyorsa EBOB, en büyüğünün altına inemiyorsa EKOK.'),
  a('12 ile 18 dakikada bir geçen otobüsler 6. dakikada buluşamaz, çünkü 6. dakikada hiçbiri gelmedi. Demek ki kat arıyorsun.')],
 q('6 ve 9 cm yüksekliğindeki kutulardan iki ayrı kule yapılıyor. Kuleler ilk kez kaç cm’de eşitlenir? Ne ararım?',['EBOB','6 ile 9’un farkı','EKOK'],2,['Kule kutudan kısa olamaz. Kutular üst üste birikiyor.','Fark, kulelerin nerede eşitleneceğini söylemez.'],'Evet: yükseklikler birikiyor, ortak kat arıyoruz.')),
P(B4_,'EBOB’dan sonra: soru ne istiyor?',[
 a('EBOB’u bulmak çoğu zaman cevap değildir. Soru parça boyunu mu, parça sayısını mı, kesim sayısını mı istiyor? Ona bak.'),
 b('24 m ve 36 m iki hortum, eşit ve en uzun parçalara kesilecek. Kaç parça olur?','EBOB(24, 36) = 12: bir parçanın **boyu**','24 ÷ 12 = 2 parça','36 ÷ 12 = 3 parça','2 + 3 = 5 parça'),
 a('Şekilde gör. 12, bir parçanın boyu. 5 ise iki hortumdan çıkan parçaların sayısı.',iki_ip(24,36,12)),
 b('Peki kaç **kesim**? 3 parça için kaç makas gerekir, şekle bak.','3 parça: 2 kesim','2 parça: 1 kesim','toplam 2 + 1 = 3 kesim'),
 a('Bir ipte kesim, parçadan **1 eksik**. Son kesim iki parçayı birden verir. İki ayrı ip varsa her birinden 1 düşersin.')],
 q('30 m’lik ip 6 m’lik parçalara ayrılıyor. Kaç kesim yapılır?',['4','5','6'],0,['5, parça sayısı. Son kesim iki parça birden verir.','6, bir parçanın boyu.'],'Evet: 5 parça, 4 kesim.'),
 [a('Parmaklarına bak. 5 parmak, aralarında 4 boşluk var. Parça parmak, kesim boşluk.')],
 q('20 m ve 30 m iki ip, 10 m’lik parçalara ayrılıyor. Toplam kaç kesim yapılır?',['5','4','3'],2,['5, parça sayısı. Her ipte kesim 1 eksiktir.','Yalnız bir kez 1 düşülmüş. İki ayrı ip var.'],'Evet: 2 parça 1 kesim, 3 parça 2 kesim.')),
P(B4_,'Direk dikmek: düz yol ve çevre',[
 a('Düz bir yolun başına, sonuna ve arasına direk dikiyorsun. 4 aralık için 5 direk gerekir, **1 fazla**. Baştaki direği unutma.',direk(4,'aralık')),
 b('30 m düz yol, 6 m arayla:','30 ÷ 6 = 5 aralık','5 + 1 = 6 direk'),
 a('Bahçenin **çevresi** ise kapalı bir yol. Son aralık baştaki direkte biter. Orada **1 eklenmez**: aralık kadar direk yeter.',cevre(4,3,'24 m','18 m')),
 a('Bu bahçede direk az olsun istiyoruz. Aralık hem 24’ü hem 18’i bölmeli ki köşelere de direk gelsin. En büyük aralık: EBOB.'),
 b('Hesaplayalım.','EBOB(24, 18) = 6 m aralık','çevre: 24 + 18 + 24 + 18 = 84 m','84 ÷ 6 = 14 direk'),
 a('Şekildeki noktaları say, 14 tane. Kenarları ayrı ayrı sayıp toplasaydın köşeleri iki kez sayardın.')],
 q('40 m’lik düz yolun başından sonuna 8 m arayla direk dikiliyor. Kaç direk gerekir?',['5','6','8'],1,['5, aralık sayısı. Baştaki direği de say.','8, iki direğin arası.'],'Evet: 5 aralık, 6 direk.'),
 [a('Elini aç. Direk parmak, aralık parmakların arası. 5 parmak, 4 boşluk: düz yolda direk 1 fazla.'),
  a('Şimdi el ele tutuşup halka olan 6 çocuğu düşün. 6 çocuk, 6 tutuşma. Kapalı yolda sayılar eşit.')],
 q('30 m’ye 20 m bahçenin çevresine, köşelere de gelecek biçimde 10 m arayla fidan dikiliyor. Kaç fidan gerekir?',['10','11','5'],0,['Baştaki için 1 eklenmiş. Çevre kapalı bir yol, gerek yok.','Çevrenin yarısı alınmış. Dört kenarı da say.'],'Evet: çevre 100 m, 100 ÷ 10 = 10.')),
P(B4_,'Dikdörtgeni karelere bölmek',[
 a('96 cm’ye 72 cm bir pano, eş ve en büyük kare kartlarla kaplanacak. Kartın kenarı iki uzunluğu da bölmeli: EBOB.'),
 b('Kenarı bulalım.','96 = 2^{5} × 3','72 = 2^{3} × 3^{2}','EBOB = 2^{3} × 3 = 24 cm'),
 b('Kaç kart? Yan yana ve alt alta say.','yan yana: 96 ÷ 24 = 4 kart','alt alta: 72 ÷ 24 = 3 sıra','4 × 3 = 12 kart'),
 a('Toplama değil **çarpma** yaptık. 3 sıra var, her sırada 4 kart.',izgara(4,3,'96 cm','72 cm')),
 a('Kartların **köşelerine** raptiye takılsa? 4 kart yan yana durunca 5 köşe çizgisi olur, 3 sırada 4 çizgi. 5 × 4 = 20 raptiye.',izgara(4,3,'yan yana 5 nokta','4 nokta',nokta=True))],
 q('60 cm’ye 40 cm bir karton, eş ve en büyük karelere bölünüyor. Kaç kare çıkar?',['5','20','6'],2,['3 ile 2 toplanmış. Sıraları çarpmalısın.','20, karenin kenarı. Soru kaç kare olduğunu istiyor.'],'Evet: kenar 20 cm, 3 × 2 = 6 kare.'),
 [a('Çikolata tableti gibi. Enine kaç parça, boyuna kaç parça, ikisini çarp.',izgara(3,2,'60 cm','40 cm'))],
 q('45 cm’ye 30 cm bir tepsi börek, eş ve en büyük karelere kesiliyor. Bir karenin kenarı kaç cm’dir?',['6','15','5'],1,['6, kare sayısı. Soru bir kenarı istiyor.','5 ikisini de böler ama daha büyük bir ortak bölen var.'],'Evet: EBOB(45, 30) = 15.')),
P(B4_,'Dikdörtgenlerden kare yapmak',[
 a('Şimdi tersi: küçük **dikdörtgen** fayansları yan yana dizip bir kare yapacaksın. Fayanslar birikiyor, kare fayanstan büyük. Bu kez EKOK.'),
 b('Fayansın eni 4, boyu 6 cm; hepsi aynı yönde duruyor.','sağa doğru: 4, 8, **12**','aşağı doğru: 6, **12**','EKOK(4, 6) = 12 cm: karenin kenarı'),
 b('Kaç fayans?','yan yana: 12 ÷ 4 = 3','alt alta: 12 ÷ 6 = 2 sıra','3 × 2 = 6 fayans'),
 a('Şekilde de öyle. En de boy da 12, yani kare.',fayans(3,2,40,60,'12 cm','12 cm','4 × 6')),
 a('12 ile 6’yı karıştırma: 12 karenin **kenarı**, 6 fayans **sayısı**. Daha büyük kareler de olur, kenarları 24, 36… “En küçük” dendiği için 12.')],
 q('Eni 6, boyu 8 cm fayanslarla, hepsi aynı yönde, en küçük kare yapılıyor. Kaç fayans gerekir?',['12','24','7'],0,['24, karenin kenarı. Kaç fayans sığdığını bul.','4 ile 3 toplanmış. Çarpmalısın.'],'Evet: kenar 24 cm, 4 × 3 = 12 fayans.'),
 [a('Sağa doğru 6, 12, 18, 24 cm. Aşağı doğru 8, 16, 24 cm. İkisi ilk kez 24’te eşitlendi. Sağa kaç adım, aşağı kaç adım attın?')],
 q('Eni 10, boyu 15 cm fayanslarla, hepsi aynı yönde, en küçük kare yapılıyor. Karenin kenarı kaç cm’dir?',['5','150','30'],2,['5, ikisinin EBOB’u. Kare, fayanstan küçük olamaz.','10 ile 15 çarpılmış. Daha önce eşitleniyorlar.'],'Evet: 10, 20, 30 ve 15, 30.')),
P(B4_,'Buluşma soruları: saat kaç?',[
 a('Buluşma sorularında EKOK sana **ne kadar süre** geçeceğini verir. Soru ise çoğu zaman **saati** ister.'),
 b('İki otobüs 24 ve 36 dakikada bir kalkıyor. 09.00’da birlikte kalktılar. Sonraki buluşma?','EKOK(24, 36) = 72 dakika','1 saat 60 dakika: 72 − 60 = 12','72 dakika = 1 saat 12 dakika','09.00 + 1 saat 12 dakika = 10.12'),
 a('Dakikayı saate çevirirken 60’a böl. 100 dakika 1 saat değil, 1 saat 40 dakikadır.'),
 a('Bazen de “kaç sefer” sorulur. O zaman EKOK’u kendi süresine böl: 24 dakikalık otobüs 72 dakikada 72 ÷ 24 = 3 sefer yapar. Dönen çarklarda tur sayısı da böyle bulunur.'),
 a('Kaçıncı buluşma sorulduğuna da bak. Birlikte başladılarsa sonraki 3. buluşma, 3 × EKOK kadar sonradır. Arada mola veriliyorsa molaları da ekle.')],
 q('İki zil 12 ve 20 dakikada bir çalıyor. 14.00’te birlikte çaldılar. Bir daha ne zaman birlikte çalarlar?',['14.32','15.00','18.00'],1,['12 ile 20 toplanmış. Ortak kat gerekir.','12 × 20 = 240 dakika alınmış. Daha önce buluşurlar.'],'Evet: EKOK 60 dakika, yani 1 saat.'),
 [b('İki satır yaz, zilleri göz önüne getir.','12, 24, 36, 48, **60**','20, 40, **60**'),
  a('İkisi de 60’a bastı. 60 dakika 1 saattir.')],
 q('İki otobüs 10 ve 25 dakikada bir kalkıyor. 08.00’de birlikte kalktılar. Sonraki **2.** ortak kalkış ne zaman?',['09.40','08.50','09.00'],0,['Bu, sonraki ilk buluşma. Soru ikincisini istiyor.','100 dakika 1 saat sanılmış. 1 saat 60 dakikadır.'],'Evet: EKOK 50, iki katı 100 dakika: 1 saat 40 dakika.')),
P(B4_,'Buluşma soruları: hangi gün?',[
 a('Kimi soru saati değil günü ister. Bir hafta 7 gün. 7 gün sonra yine **aynı gündesin**. 14 ve 21 gün sonra da.'),
 b('Biri 6, öteki 10 günde bir gelen iki kişi salı günü buluştu.','EKOK(6, 10) = 30 gün sonra','30 = 4 × 7 + 2: 4 hafta ve 2 gün','salıdan 2 gün sonra: perşembe'),
 a('Neden 7? Her 7 günde aynı güne dönersin. Tam haftalar günü değiştirmez, yalnız **artan günler** değiştirir.',tablo([['0 gün','salı'],['7 gün','salı'],['28 gün','salı'],['30 gün','perşembe']],['sonra','gün'],w=(100,120))),
 a('Demek ki gün sayısını 7’ye böl, yalnız **kalan** kadar ileri say.'),
 b('Tarih sorulursa ayın kaç gün çektiğine bak. 20 Mart’tan 15 gün sonra? (Mart 31 gün)','31 − 20 = 11 gün martta geçer','15 − 11 = 4 gün kaldı','4 Nisan')],
 q('Bugün pazartesi. 15 gün sonra hangi gündür?',['Salı','Pazar','Pazartesi'],0,['Geriye doğru sayılmış. “Sonra” dendiği için ileri git.','Pazartesiye 14. günde dönersin. Bir gün daha var.'],'Evet: 2 hafta ve 1 gün.'),
 [b('Haftaları at, kalanı say. Pazartesiden 24 gün sonra:','3 hafta 21 gün: yine pazartesi','24 − 21 = 3 gün kaldı','salı, çarşamba, **perşembe**')],
 q('4 ve 6 günde bir sulanan iki bitki cuma günü birlikte sulandı. Bir daha hangi gün birlikte sulanırlar?',['Pazartesi','Cuma','Çarşamba'],2,['4 ile 6 toplanmış: 10 gün. Ortak kat gerekiyor.','Cumaya 7. ya da 14. günde dönersin. Burada 12 gün geçiyor.'],'Evet: EKOK 12; 1 hafta ve 5 gün.')),
P(B4_,'Hep aynı sayıda artıyorsa',[
 a('“4’er de sayılsa 6’şar da sayılsa 1 ceviz artıyor.” Bu soruların tek bir hilesi var: **artanı kenara koy**.'),
 b('1 cevizi kenara koy.','kalan cevizler 4’e tam bölünür','6’ya da tam bölünür','yani kalan, ortak bir kat'),
 a('Bütün cevizler, 12’lik gruplar ve kenardaki 1 ceviz.',serit([12,12,1],['12','12','1'],'25 = 24 + 1')),
 b('EKOK(4, 6) = 12. Katları yaz, 1’i geri ekle.','katlar: 12, 24, 36, 48','1 ekle: 13, 25, 37, 49'),
 a('Bunların hepsi olur. Hangisi olduğunu sorudaki **aralık** söyler. “30’dan çok, 40’tan az” denirse cevap 37.'),
 b('Kontrol edelim.','37 = 4 × 9 + 1','37 = 6 × 6 + 1','ikisinde de 1 artıyor')],
 q('Bir sayı 6’ya da 8’e de bölününce 3 artıyor. Sayı 40 ile 60 arasında. Kaçtır?',['48','51','45'],1,['Ortak katı buldun. Kenara koyulan 3’ü geri ekle.','3 çıkarılmış. Artan geri **eklenir**.'],'Evet: 48 + 3 = 51.'),
 [a('Masaya kişi oturtmak gibi. 48 kişi masalara tam oturdu, 3 kişi ayakta kaldı. Toplam kişi 48 + 3.')],
 q('Kalemler 5’er de 6’şar da paketlenince 2 kalem artıyor. 50’den çok, 70’ten az kalem var. Kaç kalem var?',['60','58','62'],2,['60 ortak kat. Artan 2 kalemi ekle.','2 çıkarılmış. Artan kalemler fazladan duruyor, ekle.'],'Evet: EKOK 30, katı 60, 60 + 2 = 62.')),
P(B4_,'Birlikte: aynı yere düşenleri bir kez say',[
 a('Sınavdaki gibi bir iş: 120 m düz yolun bir kenarına 8 m arayla lamba, 12 m arayla bank konacak. Baş ve son da dolu. Her noktaya **bir** işaret konacak. Kaç işaret gerekir?'),
 b('Önce ayrı ayrı say. Düz yolda baştaki nokta için 1 eklenirdi.','lamba: 120 ÷ 8 = 15, 15 + 1 = 16','bank: 120 ÷ 12 = 10, 10 + 1 = 11'),
 a('16 + 11 = 27 dersek yanılırız. Bazı noktalarda lamba ile bank **aynı yerde**. Oraları iki kez saydık.',zipla(4,6,24)),
 a('Küçük bir örnek üstte: 4’erli ve 6’şarlı noktalar 12’de ve 24’te çakışıyor. Baştaki 0 noktası da ortak.'),
 b('Bizim yolda çakışanları EKOK bulur.','EKOK(8, 12) = 24: her 24 metrede bir','120 ÷ 24 = 5, 5 + 1 = 6 ortak nokta'),
 b('İki kez sayılanları bir kez çıkar.','16 + 11 = 27','27 − 6 = 21 işaret')],
 q('60 m yolda 10 m arayla lamba, 15 m arayla çöp kutusu var; baş ve son dolu. Kaç ayrı nokta vardır?',['12','9','6'],1,['7 + 5 = 12 bulunmuş. Aynı yere düşenler iki kez sayıldı.','Ortak noktalar iki kez çıkarılmış. Bir kez çıkar.'],'Evet: 7 + 5 = 12, ortak 3 nokta, 12 − 3 = 9.'),
 [b('Noktaları tek tek yaz, ortak olanları ikinci kez yazma. 24 m yol, 6 m ve 8 m aralık:','6’lılar: 0, 6, 12, 18, 24','8’liler: 0, 8, 16, 24','0 ve 24 ortak; yeni gelen 8 ve 16','5 + 2 = 7 nokta')],
 q('36 m yolda 4 m arayla fidan, 6 m arayla taş var; baş ve son dolu. Kaç ayrı nokta vardır?',['17','9','13'],2,['10 + 7 toplanmış. Ortak noktaları bir kez çıkar.','Ortak 4 nokta iki kez çıkarılmış.'],'Evet: 10 + 7 = 17, ortak 4 nokta, 17 − 4 = 13.')),
P(B4_,'Soruya nereden başlarım?',[
 a('Uzun bir hikâye görünce hemen hesaplama. Şu dört soruyu sırayla sor.',tablo([['1','Ne parçalanıyor, ne birikiyor?'],['2','Bölen mi, kat mı?'],['3','EBOB ya da EKOK kaç?'],['4','Soru tam olarak ne istiyor?']],w=(40,240))),
 a('Deneyelim: “48 kg mercimek ve 60 kg bulgur, karıştırılmadan, hiç artmadan, eşit kütleli torbalara konacak. **En az** kaç torba gerekir?”'),
 b('1. ve 2. soru.','ürün torbalara **bölünüyor**: bölen','torba az olsun, öyleyse torba büyük olsun','en büyük bölen: EBOB'),
 b('3. soru: EBOB.','48 = 2^{4} × 3','60 = 2^{2} × 3 × 5','EBOB = 2^{2} × 3 = 12 kg'),
 b('4. soru: ne isteniyor? Torba **sayısı**.','mercimek: 48 ÷ 12 = 4','bulgur: 60 ÷ 12 = 5','4 + 5 = 9 torba'),
 a('12’de durup cevap diye işaretlemek en sık yanlıştır. Şıklarda 12 mutlaka seni bekler. Son cümleyi bir kez daha oku.')],
 q('45 L ve 75 L süt, karıştırılmadan eşit ve en büyük bidonlara konuyor. Kaç bidon gerekir?',['8','15','5'],0,['15, bir bidonun aldığı süt. Soru bidon sayısını istiyor.','Yalnız 75 litre sayılmış. 45 litrenin bidonlarını da ekle.'],'Evet: 45 ÷ 15 = 3, 75 ÷ 15 = 5, toplam 8.'),
 [b('Sayıları küçültüp aynı hikâyeyi kur: 4 L ve 6 L.','en büyük bidon: 2 L','4 ÷ 2 = 2, 6 ÷ 2 = 3','2 + 3 = 5 bidon'),
  a('Küçük sayıyla kurduğun yol büyük sayıda da aynıdır.')],
 q('İki lamba 9 ve 15 saniyede bir yanıyor. Birlikte yandılar. 3 dakika içinde kaç kez **daha** birlikte yanarlar?',['45','5','4'],2,['45, iki buluşma arasındaki saniye.','Başlangıç da sayılmış. Soru “daha” diyor, başlangıç girmez.'],'Evet: 3 dakika 180 saniye, 180 ÷ 45 = 4.')),
]

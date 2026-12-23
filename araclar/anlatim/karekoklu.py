from ortak import *
B1_,B2_,B3_,B4_,B5_='Karekök ne demek?','Tam kare değilse','a√b biçimi','Köklü sayılarla işlem','Ondalıklar ve gerçek sayılar'
def alan(liste,b=20,c='c-dolu'):
    # n×n birim kareler yan yana
    top=sum(n*b for n in liste)+38*(len(liste)-1);x=160-top/2;m=max(liste)*b;o=[]
    for n in liste:
        o+=[R(x+i*b,8+(m-n*b)+j*b,b,b,c,0) for i in range(n) for j in range(n)]
        o.append(T(x+n*b/2,m+28,f'{n} × {n} = {n*n}',14));x+=n*b+38
    return S(m+38,*o)
def kutular(liste,taban=True):
    # liste: (kenar px, iç yazı, alt yazı, sınıf)
    top=sum(k[0] for k in liste)+(0 if taban=='bitisik' else 34*(len(liste)-1));x=160-top/2;m=max(k[0] for k in liste);o=[]
    for w,ic,al,c in liste:
        o.append(R(x,8+m-w,w,w,c,0));o.append(T(x+w/2,8+m-w/2+5,ic,14));o.append(T(x+w/2,m+28,al,14));x+=w+(0 if taban=='bitisik' else 34)
    return S(m+38,*o)
def sd(lo,hi,nok,ara=1,yaz=None):
    # sayı doğrusu; nok: (değer, üst yazı)
    X=lambda v:30+(v-lo)*260/(hi-lo);o=[L(14,56,306,56)];v=lo
    while v<=hi+1e-9:
        o.append(L(X(v),49,X(v),63));t=(yaz or (lambda v:f'{v:g}'.replace('-','−').replace('.',',')))(v);o.append(T(X(v),82,t,14));v+=ara
    for v,t in nok:o.append(f"<circle class='c-dolu2' cx='{X(v):.1f}' cy='56' r='6'/>");o.append(L(X(v),46,X(v),34,'c-ince'));o.append(T(X(v),27,t,15))
    return S(92,*o)
def dikd(en,boy,ic,w=170,h=80):
    return S(h+44,R(160-w/2,26,w,h,'c-dolu',0),T(160,18,en,14),T(160-w/2-10,26+h/2+5,boy,14,a='end'),T(160,26+h/2+5,ic,14))
def cerc():
    k=21;d=6*k;i=3*k;x=70;y=10;m=(d-i)/2
    return S(164,R(x,y,d,d,'c-dolu2',0),R(x+m,y+m,i,i,'c-dolu',0),T(x+d/2,y+d/2-4,'ayna',13),T(x+d/2,y+d/2+15,'3√2',14),T(x+d/2,156,'levha: 6√2',14),L(x+m+i,y+d/2,x+d,y+d/2,'c-vurgu'),T(x+d+10,y+d/2+5,'kalınlık',14,a='start'))
def bolt(sol,sag,alt):
    return S(98,R(20,10,280,40,'c-dolu',0),R(20,10,280*sol[0],40,'c-dolu2',0),T(20+140*sol[0],35,sol[1],15),T(20+280*(sol[0]+(1-sol[0])/2),35,sag,15),T(160,78,alt,14))
def kume2():
    return S(196,R(6,24,308,164,'c-cizgi',10),T(160,17,'gerçek sayılar',14),R(18,38,166,138,'c-dolu',8),T(101,58,'rasyonel',14),R(30,92,142,72,'c-dolu3',8),T(50,82,'0,4',13),T(101,82,'1/3',13),T(152,82,'−2/5',13),T(101,112,'tam sayılar',13),T(52,140,'−3',13),T(82,140,'0',13),T(112,140,'7',13),T(146,140,'√25',13),R(196,38,106,138,'c-dolu2',8),T(249,58,'irrasyonel',14),T(249,92,'√2',15),T(249,120,'√10',15),T(249,148,'π',15))
def yanyana(p,alt,renk=None):
    top=sum(p);x=20;o=[]
    for i,(u,t) in enumerate(zip(p,alt[:-1])):
        w=280*u/top;o.append(R(x,12,w,30,['c-dolu','c-dolu2','c-dolu3'][renk[i] if renk else i%3],0));o.append(T(x+w/2,32,t,14));x+=w
    o.append(T(160,64,alt[-1],14));return S(74,*o)
def ikibahce():
    b=18;x=160-4*b;w=5*b;u=3*b
    return S(134,R(x,10,w,w,'c-dolu',0),R(x+w,10+w-u,u,u,'c-dolu2',0),T(x+w/2,10+w/2+5,'50 m²',14),T(x+w+u/2,10+w-u/2+5,'18 m²',14),T(x+w/2,120,'5√2',15),T(x+w+u/2,120,'3√2',15),L(20,101,300,101))
def onluk(n):
    # 1 metrelik kare, 10'a 10 kutu; köşede n'e n boyalı
    b=12;x=100;return S(150,*[R(x+i*b,8+j*b,b,b,'c-dolu2' if i<n and j>=10-n else 'c-cizgi',0) for i in range(10) for j in range(10)],T(x-8,8+(10-n/2)*b+5,'0,6',14,a='end'),T(160,146,'kenarı 1 olan kare, 36 kutu boyalı',14))
def kokle(s):
    # şekil yazılarında kökün üst çizgisi: √50 → 50'nin üstü çizili
    return re.sub(r'√(−?\d+(?:,\d+)?|[a-z])',r"√<tspan text-decoration='overline'>\1</tspan>",s)
parca=[
P(B1_,'Kare ve alanı',[
 a('Karekök, kareyle ilgili bir konu. Önce kareyi hatırlayalım: dört kenarı da **eşit** olan şekil.'),
 a('Kenarı 3 cm olan bir kareyi 1 cm’lik küçük karelere böl. 3 sıra var, her sırada 3 kare.',alan([3],26)),
 a('İçinde kaç küçük kare varsa **alanı** odur: 3 × 3 = 9. Buna 9 santimetrekare denir, 9 cm² diye yazılır.'),
 a('Demek ki karenin alanı, **kenarın kendisiyle çarpımıdır**.'),
 b('Birlikte: kenarı 5 cm olan karenin alanı?','kenar × kenar','5 × 5 = 25','alan 25 cm²'),
 a('Bir sayıyı kendisiyle çarpmaya **karesini almak** denir. 5’in karesi 25’tir, kısaca 5^{2} = 25. Üstteki 2, “iki tane 5 çarp” demek.')],
 q('Kenarı 6 cm olan karenin alanı kaç cm²’dir?',['12','24','36'],2,['6 ile 2 çarpılmış. Kare için 6’yı kendisiyle çarp.','Dört kenar toplanmış. O **çevre**, yani etrafı. Alan içidir.'],'Evet: 6 × 6 = 36.'),
 [a('Kareli defterde kenarı 4 kare olan bir kare çiz, içini say. 4 sıra, her sırada 4: toplam 16.',alan([4],22)),
  a('Etrafında yürürsen 4 + 4 + 4 + 4 yaparsın. İçini boyarsan 4 × 4 kare boyarsın. Alan boyadığın yer.')],
 q('8’in karesi kaçtır?',['64','16','32'],0,['8 ile 2 çarpılmış. İki tane 8’i çarp.','8 ile 4 çarpılmış. O, karenin çevresi olurdu.'],'Evet: 8 × 8 = 64.')),
P(B1_,'Tam kare sayılar',[
 a('Kenarı 1, 2, 3, 4 olan kareleri yan yana koyalım.',alan([1,2,3,4],16)),
 a('Alanları 1, 4, 9, 16 çıktı. Bir doğal sayının karesi olan bu sayılara **tam kare** denir. Doğal sayı, 0, 1, 2, 3 diye giden sayılardır.'),
 a('10 tam kare mi? 3 × 3 = 9, 4 × 4 = 16. Arada 10 yok. Demek ki tam kare **değil**.'),
 a('İlk on beşi çok lazım olacak. Bir kâğıda yazıp yanında tut.',tablo([['1 → 1','6 → 36','11 → 121'],['2 → 4','7 → 49','12 → 144'],['3 → 9','8 → 64','13 → 169'],['4 → 16','9 → 81','14 → 196'],['5 → 25','10 → 100','15 → 225']],w=(90,95,100))),
 b('20 ile 50 arasında kaç tam kare var? Sırayla yaz.','4 × 4 = 16: küçük kaldı','25, 36, 49: üçü de arada','8 × 8 = 64: büyük','3 tane')],
 q('Hangisi tam karedir?',['48','81','20'],1,['7 × 7 = 49. 48 onun bir eksiği, tam kare değil.','4 × 4 = 16, 5 × 5 = 25. 20 arada kalıyor.'],'Evet: 9 × 9 = 81.'),
 [a('Elinde o kadar küçük kare olsun. Hepsini kullanıp büyük bir kare dizebiliyorsan sayı tam karedir. 12 kareyle dene: 3 × 3 yaparsın, 3 kare artar.',alan([3],24)),
  a('16 kareyle 4 × 4 olur, hiç artmaz.')],
 q('50 ile 130 arasında kaç tam kare vardır?',['4','5','3'],0,['49 da sayılmış olabilir. O 50’den küçük.','Listede 64’ten başla, 121’de dur ve say.'],'Evet: 64, 81, 100, 121.')),
P(B1_,'Alandan kenara dönmek: karekök',[
 a('Şimdi işi tersine çeviriyoruz. Kareli bir bahçenin **alanı** 49 m². Bir **kenarı** kaç metre?',kutular([(90,'alan 49','kenar ?','c-dolu')])),
 b('“Hangi sayıyı kendisiyle çarparsam 49 eder?” diye sor.','6 × 6 = 36: küçük','7 × 7 = 49: tam','kenar 7 metre'),
 a('Alandan kenara dönmeye **karekök almak** denir. İşareti √. Şöyle yazılır: √{49} = 7'),
 a('√{49}, “karekök 49” diye okunur. Anlamı: **alanı 49 olan karenin kenarı**.'),
 b('Birlikte: √{100} kaç?','hangi sayının karesi 100?','10 × 10 = 100','√{100} = 10'),
 a('Kareyi almak ile karekök almak birbirinin tersidir.',tablo([['kenar 7','→ karesi →','alan 49'],['alan 49','→ karekökü →','kenar 7']],w=(85,120,85)))],
 q('√{64} kaçtır?',['32','8','16'],1,['64 ikiye bölünmüş. Kendisiyle çarpınca 64 eden sayıyı ara.','64 dörde bölünmüş. Kendisiyle çarpınca 64 eden sayıyı ara.'],'Evet: 8 × 8 = 64.'),
 [a('√ işaretini bir soru gibi oku: “Karesi ne olan sayı?” √{36} görünce “Kimin karesi 36?” de.'),
  a('Listende sağdaki sayıyı bul, solundakini oku. 36’nın solunda 6 yazıyor.')],
 q('Alanı 144 cm² olan karenin kenarı kaç cm’dir?',['72','36','12'],2,['144 ikiye bölünmüş. Kenar × kenar 144 etmeli.','144 dörde bölünmüş. O, çevresi 144 olan karenin kenarı olurdu.'],'Evet: 12 × 12 = 144.')),
P(B1_,'Karekök, yarısı demek değil',[
 a('En sık yanlış, karekökü “yarısı” sanmaktır: √{16} için 8 demek.'),
 b('Sınayalım.','8 × 8 = 64, 16 değil','4 × 4 = 16','√{16} = 4'),
 a('Şekilde gör. Alanı 16 olan karenin kenarı 4. Kenarı 8 olsaydı alan 64 olurdu.',alan([4,8],12)),
 a('Kontrolün hep aynı: bulduğunu **kendisiyle çarp**. Kökün içindeki sayı çıkmalı.'),
 a('4’te yarısı da 2, kökü de 2. İnsan buna aldanır. Aynı sonuç yalnız 4’te ve 0’da çıkar.')],
 q('√{36} kaçtır?',['18','6','9'],1,['36’nın yarısı alınmış. 18 × 18, 36’dan çok büyük.','36 dörde bölünmüş. 9 × 9 = 81 eder.'],'Evet: 6 × 6 = 36.'),
 [a('9 küçük kareyi diz. 3 sıra olur, kenarı 3. Oysa 9’un yarısı 4,5’tir. Kök ile yarı ayrı şeyler.',alan([3],24))],
 q('√{196} kaçtır?',['14','98','49'],0,['196’nın yarısı alınmış. Kendisiyle çarpınca 196 edeni ara.','196 dörde bölünmüş. 49 × 49, 196’dan çok büyük.'],'Evet: 14 × 14 = 196.')),
P(B1_,'Eksi işareti nerede duruyor?',[
 a('(−5) × (−5) de 25 eder, çünkü iki eksinin çarpımı artıdır. Öyleyse √{25} için −5 de denir mi? **Denmez.**'),
 a('√ işareti **eksi olmayanı** ister: √{25} = 5. Kök, kenar uzunluğunu soruyordu; uzunluk eksi olamaz.'),
 b('Eksi, kökün **dışındaysa** iş başka: −√{25}','önce kökü al: √{25} = 5','sonra eksiyi önüne koy: −5'),
 a('Kökün **içinde** eksi olamaz. Artı bir sayının karesi de eksi bir sayının karesi de eksi çıkmaz. Yani karesi −25 olan sayı bulamazsın.'),
 a('Üçü yan yana.',tablo([['√25','5'],['−√25','−5'],['√−25','böyle bir sayı yok']],w=(90,160)))],
 q('√{49} kaçtır?',['−7','7 ya da −7','7'],2,['−7’nin karesi 49, doğru. Ama kök işareti eksi olmayanı ister.','Karesi 49 olan iki sayı var. Kök işareti bunlardan yalnız eksi olmayanı söyler.'],'Evet: kök işareti eksi olmayanı verir.'),
 [a('Eksiyi kapının önünde bekleyen biri say. Sen içeride kökü alırsın, çıkınca o gelip sonucun önüne geçer.'),
  b('−√{9} için:','√{9} = 3','önüne eksi: −3')],
 q('−√{36} kaçtır?',['6','−18','−6'],2,['Eksi dışarıda duruyor. Kökü aldıktan sonra onu koy.','36’nın yarısı alınmış. 6 × 6 = 36.'],'Evet: √{36} = 6, eksiyi önüne koyduk.')),
P(B1_,'Listede olmayan büyük tam kareler',[
 a('√{289} sorulsa? Listen 225’te bitti. Tek tek denemeden bulmanın yolu var.'),
 b('Önce **iki onluğun arasına** koy.','10 × 10 = 100','20 × 20 = 400','289 arada: kök 10 ile 20 arasında'),
 a('Sonra **son rakama** bak. 289’un sonu 9. Hangi rakamın karesi 9 ile biter? 3 × 3 = 9 ve 7 × 7 = 49. Demek ki 13 ya da 17.'),
 b('Dene. 13 × 13 = 169 küçük kaldı.','17 × 17','17 × 10 = 170','17 × 7 = 119','170 + 119 = 289: √{289} = 17'),
 b('Birlikte bir tane daha: √{576}','20 × 20 = 400, 30 × 30 = 900: arada','son rakam 6: 4 ya da 6, yani 24 ya da 26','24 × 24 = 576'),
 a('Son rakam yalnız adayı azaltır. Mutlaka çarpıp **kontrol et**.')],
 q('√{324} kaçtır?',['12','18','162'],1,['12 × 12 = 144. Son rakam uyuyor ama sayı küçük.','324’ün yarısı alınmış. Kendisiyle çarpınca 324 etmeli.'],'Evet: 18 × 18 = 324.'),
 [a('Tahmin oyunu gibi. 324, 100 ile 400 arasında ve 400’e yakın. Kök de 20’ye yakın. Sonu 4 olan kareler 2 ve 8 ile gelir. 20’ye yakın olan hangisi?')],
 q('√{361} kaçtır?',['19','11','21'],0,['11 × 11 = 121. Son rakam uyuyor ama küçük.','21 × 21 = 441. Son rakam uyuyor ama büyük.'],'Evet: 19 × 19 = 361.')),
P(B2_,'Kök tam çıkmıyorsa: iki sayının arası',[
 a('Alanı 30 olan bir kare düşün. Kenarı kaç? 5 × 5 = 25 az, 6 × 6 = 36 çok. Kenar 5’ten uzun, 6’dan kısa.',kutular([(70,'25','kenar 5','c-dolu'),(77,'30','kenar √30','c-dolu2'),(84,'36','kenar 6','c-dolu')])),
 a('Demek ki √{30} diye bir sayı var ama tam sayı değil. **5 ile 6 arasında** bir yerde.'),
 b('Yöntem: kökün içindeki sayının iki yanındaki **tam kareleri** bul.','25 < 30 < 36','kökleri: 5 < √{30} < 6'),
 a('< işareti “küçüktür” demek. Sivri ucu küçük olana bakar. 25 < 30: 25, 30’dan küçük.'),
 b('Birlikte: √{58} hangi iki tam sayının arasında?','49 < 58 < 64','√{49} = 7 ve √{64} = 8','7 ile 8 arasında'),
 a('Büyük kare, büyük kenar demek. O yüzden kök içi büyüdükçe **kök de büyür**.')],
 q('√{20} hangi iki tam sayının arasındadır?',['9 ile 11','4 ile 5','5 ile 6'],1,['20’nin yarısına bakılmış. Karesi 20’ye yakın olanları ara.','5 × 5 = 25 zaten 20’yi geçti.'],'Evet: 16 < 20 < 25.'),
 [a('Listene bak, 20’yi araya sok: 16, **20**, 25. Solundaki 4’ün, sağındaki 5’in karesi.',sd(3,6,[(20**.5,'√20')]))],
 q('Hangisi 8 ile 9 arasındadır?',['√{85}','√{17}','√{70}'],2,['85, 81’den büyük. Kökü 9’u geçer.','8 ile 9 toplanmış. 64 ile 81 arasındaki sayıyı ara.'],'Evet: 64 < 70 < 81.')),
P(B2_,'Hangisine daha yakın?',[
 a('√{40}, 6 ile 7 arasında. Peki 6’ya mı yakın, 7’ye mi?'),
 b('Kök içinde uzaklıklara bak.','36’dan 40’a: 4 adım','40’tan 49’a: 9 adım','36’ya yakın: √{40}, **6’ya** yakın'),
 a('Sayı doğrusunda yeri burası.',sd(5,8,[(40**.5,'√40')])),
 a('Emin olmak için **ortayı** da deneyebilirsin. √{70}, 8 ile 9 arasında; ortası 8,5. Önce 8,5’in karesini bulalım.'),
 b('8,5 × 8,5 kaç?','virgülsüz çarp: 85 × 85 = 7225','virgülün sağında birer basamak vardı','sonuçta iki basamak: 72,25'),
 b('Şimdi karşılaştır.','70 < 72,25','√{70} < 8,5: ortanın solunda','8’e yakın'),
 a('Yakın demek eşit demek değildir. √{40}, 6’ya yakın ama 6 değil. “En yakın tam sayı” sorulursa 6 dersin.')],
 q('√{60} hangi tam sayıya en yakındır?',['7','30','8'],2,['49’a 11 adım, 64’e 4 adım var. Hangisi daha az?','60’ın yarısı alınmış. Önce iki tam karenin arasına koy.'],'Evet: 60, 64’e çok yakın.'),
 [a('İki durak arasında yürüyorsun. Duraklar 49 ve 64, sen 60’tasın. Hangi durağa dönmek daha kısa?',sd(6,9,[(60**.5,'√60')]))],
 q('√{85} hangi tam sayıya en yakındır?',['10','9','8'],1,['100’e 15 adım var, 81’e 4 adım.','8’in karesi 64. 85, 81 ile 100 arasında.'],'Evet: 81’e 4 adım uzakta.')),
P(B2_,'Köklüleri karşılaştırmak ve sıralamak',[
 a('√{50} mi büyük, 7 mi? Biri köklü, biri köksüz. Karşılaştırmak için **ikisini de köklü** yaz.'),
 b('7’yi köke sok.','7 × 7 = 49','7 = √{49}','49 < 50: √{49} < √{50}','√{50} daha büyük'),
 a('Kural: iki sayı da artıysa **kök içi büyük olan büyüktür**.'),
 b('Birlikte sırala: √{17}, 4, √{12}','4 = √{16}','12 < 16 < 17','√{12} < 4 < √{17}'),
 b('Virgüllü sayıda da aynı: 3,5 ile √{12}','3,5 × 3,5 = 12,25','12,25 > 12','3,5 daha büyük'),
 a('Dikkat: önünde **eksi** varsa sıra ters döner. −√{50}, −7’den küçüktür. Çünkü sıfırın daha solundadır.',sd(-8,0,[(-(50**.5),'−√50')]))],
 q('Hangisi 6’dan büyüktür?',['√{40}','√{35}','√{12}'],0,['6 = √{36}. 35, 36’dan küçük.','6’nın iki katı 12’dir ama biz karesine bakıyoruz: 36.'],'Evet: 40 > 36.'),
 [a('Hepsini kare bahçe gibi düşün. Kenarı 6 olanın alanı 36. Alanı 40 olan bahçe daha geniş, kenarı da daha uzun.',kutular([(72,'36','kenar 6','c-dolu'),(80,'40','kenar √40','c-dolu2')]))],
 q('Hangisi en küçüktür?',['√{10}','3','√{8}'],2,['3 = √{9}. 10, 9’dan büyük.','3 = √{9}. Kök içi 9’dan küçük olan var.'],'Evet: 8 < 9 < 10.')),
P(B2_,'En az kaç metre? Yukarı yuvarlamak',[
 a('Kare bir bahçenin alanı 70 m². Bir kenara tel çekeceksin. Tel yalnız tam metre satılıyor. Kaç metre almalısın?'),
 b('Kenarı araya koy.','64 < 70 < 81','8 < √{70} < 9'),
 a('√{70}, 8’e daha yakın. Ama 8 metre tel **yetmez**, biraz açık kalır. **9 metre** alırsın.',sd(7,10,[(70**.5,'√70')])),
 a('Demek ki iki soru farklı. “En yakın tam sayı” sorulursa 8. “**En az** kaç metre gerekir” sorulursa 9.'),
 a('Tersi de var. Görüş mesafen √{70} km ise 8 km’deki tekneyi görürsün, 9 km’dekini göremezsin. Burada **aşağıda** kalırsın.'),
 b('Dört kenara tel çekilecekse, her kenar ayrı kapatılıyorsa:','bir kenar: 9 metre','4 × 9 = 36 metre')],
 q('Alanı 45 m² olan kare odanın bir duvarına şerit alınacak. Şerit tam metre satılıyor. En az kaç metre?',['6','7','23'],1,['36 < 45. 6 metre yetmez, bir parça açık kalır.','45’in yarısı alınmış. 45’i iki tam karenin arasına koy.'],'Evet: 6 yetmiyor, 7 gerekiyor.'),
 [a('Boyun 1,75 metre ise 1 metrelik yatağa sığmazsın, 2 metrelik alırsın. Tam çıkmayan uzunlukta da bir büyüğünü alırsın.')],
 q('En fazla √{90} km uzağı görebiliyorsun. Görebildiğin en uzak tekne hangisi?',['9 km’deki','10 km’deki','45 km’deki'],0,['10 × 10 = 100, 90’dan büyük. √{90}, 10’a varmaz.','90’ın yarısı alınmış. 81 < 90 < 100.'],'Evet: 9 < √{90} < 10.')),
P(B3_,'3√2 ne demek?',[
 a('Kenarı √{2} cm olan üç çubuğu uç uca koy. Toplam kaç?',yanyana([1,1,1],['√2','√2','√2','√2 + √2 + √2'],[0]*3)),
 a('Üç tane √{2} var. Kısaca **3√{2}** yazılır. Arada görünmeyen bir çarpı var: 3 × √{2}'),
 a('Öndeki 3’e **katsayı** denir. Kökten kaç tane olduğunu söyler.'),
 a('Önünde sayı yoksa **bir tane** vardır: √{2} = 1√{2}. Tıpkı “elma” deyince bir elma anlamak gibi.'),
 b('Yaklaşık değerini de bulabilirsin. √{2} yaklaşık 1,4 alınırsa:','3√{2} = 3 × √{2}','3 × 1,4 = 4,2'),
 a('Karıştırma: 3√{2} ile √{32} başka şeydir. 3 dışarıda ve büyük yazılır, köke girmez.'),
 a('Sorularda çarpı yerine **nokta** da görürsün: √{4 · 2} ile √{4 × 2} aynı şey.')],
 q('√{5} + √{5} + √{5} + √{5} kısaca nasıl yazılır?',['√{20}','5√{4}','4√{5}'],2,['Kök içleri toplanmış. Dört tane √{5} var, kaç tane olduğunu öne yaz.','Yerleri değişmiş. Kökün içinde 5, önünde tane sayısı durur.'],'Evet: dört tane √{5}.'),
 [a('√{5}’i bir kutu say. İçini açmadan kutuları say: bir, iki, üç, dört. Dört kutu, 4√{5}.',yanyana([1]*4,['√5']*4+['4 tane √5'],[0]*4))],
 q('6√{3} ne demektir?',['6 tane √{3}','√{63}','6 + √{3}'],0,['6 kökün dışında. İçerideki sayının rakamı değil.','Arada görünmeyen işaret artı değil, çarpıdır.'],'Evet: 6 × √{3}.')),
P(B3_,'Kökü ikiye ayırmak',[
 a('Bir deneme: √{36} = 6. Şimdi 36’yı 4 × 9 diye yaz, kökü ikiye ayır.'),
 b('İki yolu karşılaştır.','√{4 × 9} = √{36} = 6','√{4} × √{9} = 2 × 3 = 6','aynı sonuç'),
 a('Demek ki **çarpımın kökü, köklerin çarpımına** ayrılabilir. Geri birleştirmek de olur: √{4} × √{9} = √{36}'),
 b('Ne işe yarar? √{12}’nin içinde bir tam kare saklı.','12 = 4 × 3','√{12} = √{4} × √{3}','√{4} = 2','√{12} = 2√{3}'),
 a('Bu yol yalnız **çarpmada ve bölmede** çalışır. Toplamada çalışmaz: √{9 + 16} = √{25} = 5, oysa 3 + 4 = 7.')],
 q('√{4 × 25} kaçtır?',['10','50','7'],0,['100’ün yarısı alınmış. √{4} ile √{25}’i çarp.','2 ile 5 toplanmış. Kökler çarpılacak.'],'Evet: 2 × 5 = 10.'),
 [a('Aynı işi iki yoldan yap. Önce çarp, sonra kök al. Ya da önce kökleri al, sonra çarp.'),
  b('√{9 × 4} için:','9 × 4 = 36, √{36} = 6','√{9} = 3, √{4} = 2, 3 × 2 = 6')],
 q('√{7} × √{7} hangisine eşittir?',['√{14}','√{49}','49'],1,['7’ler toplanmış. Kökler çarpılırken içleri de çarpılır.','Çarpım kökün içinde kalmalı: √{7 × 7}.'],'Evet: √{7 × 7} = √{49}, yani 7.')),
P(B3_,'Tam kareyi kökün dışına çıkarmak',[
 a('√{12} = 2√{3} bulduk. Şekille de görelim. Alanı 12 olan kareyi dört eş kareye böl. Her birinin alanı 3, kenarı √{3}.',S(150,R(105,8,110,110,'c-dolu',0),L(160,8,160,118),L(105,63,215,63),T(132,40,'3',15),T(188,40,'3',15),T(132,95,'3',15),T(188,95,'3',15),T(132,136,'√3',14),T(188,136,'√3',14))),
 a('Büyük karenin kenarında iki tane √{3} var: 2√{3}. Kareyi hiç değiştirmedik, yalnız başka yazdık.'),
 b('Kâğıtta yolu şu: √{45}','içinde tam kare ara: 45 = 9 × 5','√{45} = √{9} × √{5}','√{9} = 3 dışarı çıkar','√{45} = 3√{5}'),
 a('Dışarı 9 değil **3** çıkar. Tam karenin kendisi değil, **kökü** çıkar.'),
 a('Tam kareyi bulmak için sayıyı sırayla 4’e, 9’a, 25’e, 49’a bölmeyi dene. 1’i sayma, 1 işe yaramaz.'),
 a('Her kök sadeleşmez. 10 = 2 × 5, 15 = 3 × 5. İçlerinde 1’den büyük tam kare yok. √{10} öylece kalır.')],
 q('√{50} hangisine eşittir?',['25√{2}','2√{5}','5√{2}'],2,['25 olduğu gibi çıkmış. Dışarı kökü çıkar.','Yerleri değişmiş. 25’in kökü dışarıya, 2 içeriye.'],'Evet: 50 = 25 × 2, √{25} = 5.'),
 [a('Kökü bir kapı gibi düşün. Kapıdan yalnız tam kareler geçer. Geçerken de kökü kadar kalır: 25 girer, 5 çıkar.'),
  b('√{18} için:','18 = 9 × 2','9 geçer, 3 olarak çıkar','2 geçemez, içeride kalır','3√{2}')],
 q('√{28} hangisine eşittir?',['4√{7}','2√{7}','7√{2}'],1,['4 olduğu gibi çıkmış. Dışarı kökü çıkar.','7 tam kare değil, dışarı çıkamaz.'],'Evet: 28 = 4 × 7, √{4} = 2.')),
P(B3_,'En büyük tam kareyi seç',[
 a('72’nin içinde birden çok tam kare var. 72 = 4 × 18, 72 = 9 × 8, 72 = 36 × 2. Hangisini seçelim?'),
 b('4 ile başlayalım.','√{72} = 2√{18}','18’in içinde hâlâ 9 var: √{18} = 3√{2}','2 × 3√{2} = 6√{2}'),
 b('Şimdi en büyüğüyle, 36 ile.','72 = 36 × 2','√{72} = 6√{2}'),
 a('İki yol da aynı yere çıktı. **En büyük tam kareyi** seçersen bir adımda biter.'),
 a('Küçüğünü seçtiysen sorun yok. Kökün içinde hâlâ tam kare var mı diye bak, varsa devam et.'),
 a('Dışarıda birden çok sayı biriktiyse onları **çarp**, toplama. Yukarıda 2 ile 3 çarpılıp 6 oldu.')],
 q('√{48} en sade hâliyle hangisidir?',['4√{3}','2√{12}','16√{3}'],0,['Doğru ama bitmemiş. 12’nin içinde hâlâ 4 var.','16 olduğu gibi çıkmış. Dışarı kökü çıkar.'],'Evet: 48 = 16 × 3.'),
 [a('Valizi boşaltır gibi: içeride çıkabilecek bir şey kaldı mı, bir daha bak.'),
  b('√{80} için:','80 = 4 × 20: 2√{20}','20 = 4 × 5: 2 daha çıkar','2 × 2√{5} = 4√{5}')],
 q('√{98} en sade hâliyle hangisidir?',['2√{7}','14√{7}','7√{2}'],2,['Yerleri değişmiş. 49’un kökü dışarı çıkar, 2 içeride kalır.','98 = 14 × 7 yazılmış ama 14 tam kare değil.'],'Evet: 98 = 49 × 2.')),

P(B3_,'Asallara ayır, çiftleri çıkar',[
 a('Tam kare gözüne çarpmıyorsa bir yol daha var: sayıyı **asallarına** ayır. Asal, yalnız 1’e ve kendisine bölünen sayıdır: 2, 3, 5, 7…'),
 b('72’yi bölebildiğin en küçük asala böle böle in.','72 → 36 → 18 → 9: üç kez 2’ye böldük','9 ÷ 3 = 3, 3 ÷ 3 = 1','72 = 2 × 2 × 2 × 3 × 3'),
 a('Aynı iki sayı bir **çift** eder. √{2 × 2} = 2 olduğu için her çift dışarıya **bir tane** olarak çıkar.',tablo([['2 × 2','3 × 3','2'],['dışarı 2','dışarı 3','içeride 2']],['çift','çift','tek'],w=(95,95,95))),
 b('Birleştir.','dışarıdakiler: 2 × 3 = 6','içeride tek kalan: 2','√{72} = 6√{2}'),
 a('Çok çıkanlar bunlar. Birkaç kez yaz, elin alışsın.',tablo([['√8 = 2√2','√12 = 2√3'],['√18 = 3√2','√27 = 3√3'],['√32 = 4√2','√48 = 4√3'],['√50 = 5√2','√75 = 5√3']],w=(130,130)))],
 q('108 = 2 × 2 × 3 × 3 × 3 olduğuna göre √{108} hangisidir?',['5√{3}','6√{3}','36√{3}'],1,['Dışarı çıkan 2 ile 3 toplanmış. Onlar çarpılır.','Çiftler olduğu gibi çıkmış. Her çiftten yalnız bir tane çıkar.'],'Evet: dışarı 2 × 3 = 6, tek kalan 3 içeride.'),
 [a('Çorap eşlemek gibi. Eşi olanlar çekmeceden çıkar, her çifti bir tane say. Eşi olmayan içeride kalır.'),
  b('√{60} için:','60 = 2 × 2 × 3 × 5','bir çift 2: dışarı 2','3 ile 5 eşsiz: içeride 3 × 5 = 15','2√{15}')],
 q('180 = 2 × 2 × 3 × 3 × 5 olduğuna göre √{180} hangisidir?',['5√{6}','30','6√{5}'],2,['Yerleri değişmiş. Eşi olmayan 5 içeride kalır.','5 de dışarı çıkarılmış. Onun eşi yok.'],'Evet: dışarı 2 × 3 = 6, içeride 5.')),
P(B3_,'Dışarıdaki sayıyı içeri almak',[
 a('Şimdi ters yön: 5√{2}’yi tek bir kök olarak yaz.'),
 b('5’i köklü yazarsan birleşir.','5 = √{25}','5√{2} = √{25} × √{2}','√{25 × 2} = √{50}'),
 a('Kural: dışarıdaki sayı içeri girerken **karesi alınır**, sonra içeridekiyle çarpılır.'),
 b('Birlikte: 2√{7}','2’nin karesi 4','4 × 7 = 28','2√{7} = √{28}'),
 b('Ne işe yarar? Karşılaştırmaya: 3√{5} mi büyük, 4√{3} mü?','3√{5} = √{9 × 5} = √{45}','4√{3} = √{16 × 3} = √{48}','4√{3} daha büyük'),
 b('Tam sayılar arasına koymaya da yarar: 2√{7}','2√{7} = √{28}','25 < 28 < 36','5 ile 6 arasında')],
 q('3√{6} = √{?} Soru işareti kaçtır?',['18','54','36'],1,['3 olduğu gibi girmiş: 3 × 6. İçeri girerken karesi alınır.','6’nın karesi alınmış. Karesi alınacak olan dışarıdaki 3.'],'Evet: 9 × 6 = 54.'),
 [a('Kapıyı hatırla: 9 çıkarken 3 oluyordu. Girerken tersine döner, 3 kapıdan geçince 9 olur.')],
 q('Hangisi en büyüktür?',['2√{5}','3√{2}','√{19}'],0,['9 × 2 = 18. Ötekileri de köke sok, karşılaştır.','19. Ama 2√{5}’i köke sokunca kaç çıkıyor?'],'Evet: √{20}, √{19} ve √{18}’den büyük.')),
P(B4_,'Köklü sayıları çarpmak',[
 a('√{3} × √{5} = √{15}. Kökler tek çatı altına girdi, içler çarpıldı. Önlerinde sayı varsa ne olur?'),
 a('2√{3} × 4√{5} demek 2 × √{3} × 4 × √{5} demek. Çarpmada sıra önemli değil, benzerleri yan yana getirelim.',tablo([['dışarıdakiler','2 × 4 = 8'],['içeridekiler','√3 × √5 = √15'],['sonuç','8√15']],w=(130,130))),
 a('Kural: **dıştakiler kendi arasında, içtekiler kendi arasında** çarpılır.'),
 b('Birlikte: 3√{2} × 5√{7}','dış: 3 × 5 = 15','iç: 2 × 7 = 14','sonuç: 15√{14}'),
 b('Sonuç sadeleşebilir, bir daha bak: 2√{3} × √{6}','dış: 2 × 1 = 2','iç: 3 × 6 = 18: 2√{18}','√{18} = 3√{2}','2 × 3√{2} = 6√{2}'),
 a('Çarpmada kök içleri **aynı olmak zorunda değil**. Bu şart toplamada gelecek.')],
 q('2√{5} × 3√{2} kaçtır?',['5√{10}','6√{7}','6√{10}'],2,['Dıştakiler toplanmış. Hepsi çarpılıyor: 2 × 3.','İçtekiler toplanmış: 5 + 2. Onlar da çarpılır.'],'Evet: 2 × 3 = 6, 5 × 2 = 10.'),
 [a('İki sepet düşün. Dış sepete dıştakileri, iç sepete içtekileri at. Her sepeti kendi içinde çarp, sonra yan yana yaz.')],
 q('√{2} × √{18} kaçtır?',['6','√{20}','18'],0,['İçler toplanmış. Çarp: 2 × 18.','36’nın yarısı alınmış. 6 × 6 = 36.'],'Evet: √{36} = 6.')),
P(B4_,'Kök, kendisiyle çarpılınca',[
 a('Kenarı √{7} olan karenin alanı kaç? Karekök zaten “alanı 7 olan karenin kenarı” demekti. Alan **7**.',kutular([(84,'alan 7','kenar √7','c-dolu2')])),
 b('Kâğıtta da aynı.','√{7} × √{7}','√{49}','7'),
 a('Demek ki aynı kök kendisiyle çarpılınca **kök kalkar**: √{7} × √{7} = 7. 49 değil!'),
 b('Önünde sayı varsa onun da karesi alınır: 3√{2} × 3√{2}','dış: 3 × 3 = 9','iç: √{2} × √{2} = 2','9 × 2 = 18'),
 a('Kısa yazılışı (3√{2})^{2} = 18. Sık yapılan yanlış yalnız 2 deyip 3’ü unutmak ya da 3’ü bir kez yazmaktır.'),
 b('Birlikte: kenarları 5√{3} ve 2√{3} olan dikdörtgenin alanı?','dikdörtgenin alanı: en × boy','dış: 5 × 2 = 10','iç: √{3} × √{3} = 3','10 × 3 = 30')],
 q('(2√{5})^{2} kaçtır?',['10','20','100'],1,['2’nin karesi alınmamış: 2 × 5. 2’den de iki tane var.','5’in karesi alınmış: 4 × 25. √{5} × √{5} yalnız 5 eder.'],'Evet: 4 × 5 = 20.'),
 [b('İki tane yazıp eşleştir: 4√{3} × 4√{3}','4 × 4 = 16','√{3} × √{3} = 3','16 × 3 = 48')],
 q('√{11} × √{11} kaçtır?',['121','√{22}','11'],2,['121 kökün içinde. Kökünü de almalısın.','İçler toplanmış. Çarpınca √{121} olur.'],'Evet: kök kalktı, 11.')),
P(B4_,'Köklü sayıları bölmek',[
 a('Bölme de çarpma gibi. √{36} ÷ √{4} = 6 ÷ 2 = 3. İçleri bölsek: √{36 ÷ 4} = √{9} = 3. Aynı.'),
 a('Kural: **dıştakiler kendi arasında, içtekiler kendi arasında** bölünür.'),
 b('Birlikte: 12√{10} ÷ 3√{2}','dış: 12 ÷ 3 = 4','iç: 10 ÷ 2 = 5','sonuç: 4√{5}'),
 a('Bölme işareti yerine iki nokta ya da kesir çizgisi de kullanılır. Üçü de aynı: √{96} ÷ √{6}, √{96} : √{6}, {{√{96}|√{6}}}'),
 b('Tam bölünmüyorsa önce köke sok: 12 ÷ √{6}','12 = √{144}','144 ÷ 6 = 24: √{24}','24 = 4 × 6: 2√{6}'),
 a('Dikdörtgende alanı kenara bölünce **öteki kenar** çıkar. Alan 30√{10}, kenar 5√{2} ise 30 ÷ 5 = 6 ve 10 ÷ 2 = 5: öteki kenar 6√{5}.',dikd('öteki kenar: 6√5','5√2','alan 30√10',170,90))],
 q('10√{15} ÷ 2√{3} kaçtır?',['5√{5}','8√{12}','5√{12}'],0,['Çıkarılmış. Dışları da içleri de böl.','Dışlar bölünmüş ama içler çıkarılmış. 15 ÷ 3 yap.'],'Evet: 10 ÷ 2 = 5, 15 ÷ 3 = 5.'),
 [b('Emin olmak için geri çarp: 6√{14} ÷ 2√{7}','dış 3, iç 2: 3√{2}','kontrol: 3√{2} × 2√{7}','6√{14}: tuttu')],
 q('√{75} ÷ √{3} kaçtır?',['25','5','√{72}'],1,['25 kökün içinde. Kökünü de al.','İçler çıkarılmış. 75’i 3’e böl.'],'Evet: √{25} = 5.')),
P(B4_,'Toplamak için aynı kök gerekir',[
 a('2 elma ile 3 elma 5 elma eder. 2 elma ile 3 armut ise 5 elma etmez. Köklü sayılar da böyle.'),
 a('2√{3} + 4√{3}: iki tane √{3}, dört tane √{3} daha. Hepsi 6 tane: **6√{3}**',yanyana([1]*6,['√3']*6+['2 tane + 4 tane = 6 tane √3'],[0,0,1,1,1,1])),
 a('Kural: kök içleri **aynıysa** öndeki sayıları topla ya da çıkar. **Kök aynen kalır.**'),
 b('Birlikte: 7√{2} − 3√{2} + √{2}','√{2} demek 1√{2} demek','7 − 3 + 1 = 5','sonuç: 5√{2}'),
 a('Kök içi değişmez: 2√{3} + 4√{3}, 6√{6} değildir. Elmaları toplayınca meyvenin adı değişmez.'),
 a('Kök içleri farklıysa birleşmez: √{2} + √{3} öylece kalır, √{5} **olmaz**.'),
 b('Eksi çıkarsa da aynı: −3√{5} + 2√{5}','−3 + 2 = −1','−1√{5}, kısaca −√{5}')],
 q('5√{7} + 2√{7} kaçtır?',['7√{14}','7√{7}','10√{7}'],1,['Kök içleri de toplanmış. Kök, meyvenin adıdır, değişmez.','5 ile 2 çarpılmış. Burada toplama var.'],'Evet: 5 + 2 = 7 tane √{7}.'),
 [a('√{7}’yi bir kutu say. 5 kutun vardı, 2 kutu daha geldi. Kutunun içi aynı, sayısı değişti.',yanyana([1]*7,['√7']*7+['7 kutu'],[0]*5+[1]*2))],
 q('6√{5} − √{5} kaçtır?',['6','6√{0}','5√{5}'],2,['√{5} silinmiş. 6 taneden 1 tane gitti, kökler duruyor.','Kök içleri çıkarılmış. İç değişmez, taneler çıkarılır.'],'Evet: 6 taneden 1 gitti, 5 tane kaldı.')),
P(B4_,'Farklı görünüyorsa önce sadeleştir',[
 a('√{8} + √{2}: kök içleri farklı. Birleşmez deyip bırakma. Önce **sadeleştirmeyi dene**.'),
 b('√{8}’in içinde 4 var.','√{8} = 2√{2}','2√{2} + 1√{2}','= 3√{2}'),
 a('Aynı meyve, farklı kılıkta saklanmış. Sadeleştirince ortaya çıktı.'),
 b('Birlikte: √{75} − √{12}','√{75} = 5√{3}, çünkü 25 × 3','√{12} = 2√{3}, çünkü 4 × 3','5√{3} − 2√{3} = 3√{3}'),
 a('Bir örnek de yerden: yan yana iki kare bahçe, alanları 50 m² ve 18 m². Yola bakan kenarların toplamı?',ikibahce()),
 b('Kenarları bul, topla.','√{50} = 5√{2}','√{18} = 3√{2}','5√{2} + 3√{2} = 8√{2} m'),
 a('50 + 18 = 68 deyip √{68} yazmak yanlış. O, iki bahçenin toplam alanı kadar **tek** bir kare olurdu.')],
 q('√{18} + √{2} kaçtır?',['√{20}','4√{2}','3√{2}'],1,['Kök içleri toplanmış. Önce √{18}’i sadeleştir.','√{18} = 3√{2} doğru. Bir tane √{2} daha var.'],'Evet: 3√{2} + 1√{2}.'),
 [a('Para gibi: bir 20’lik ile iki 10’luk. 20’liği iki 10’luğa çevirirsen dört tane 10’luk olur. Sadeleştirmek, aynı kâğıda çevirmektir.')],
 q('√{45} − √{20} kaçtır?',['√{5}','5√{5}','√{25}'],0,['Toplanmış: 3 + 2. Soruda çıkarma var.','Kök içleri çıkarılmış. √{45} = 3√{5} diye başla.'],'Evet: 3√{5} − 2√{5} = 1√{5}.')),
P(B4_,'Kökleri tek köke toplama tuzağı',[
 a('En çok puan götüren yanlış: √{9} + √{16} = √{25} demek. Bakalım.'),
 b('Doğrusunu hesapla.','√{9} = 3','√{16} = 4','3 + 4 = 7','ama √{25} = 5'),
 a('7 ile 5 aynı değil. Demek ki toplarken ve çıkarırken kökler **tek çatı altına girmez**.'),
 a('Uç uca koyunca da görünür: kenarı 3 ile kenarı 4 olan karelerin tabanı 7 yer tutar. Alanı 25 olan karenin tabanı 5.',kutular([(48,'9','3','c-dolu'),(64,'16','4','c-dolu2'),(80,'25','5','c-dolu3')])),
 a('Yan yana koyalım. Kafan karışırsa küçük tam karelerle dene, sana doğruyu söyler.',tablo([['× ve ÷','tek köke girer','√4 × √9 = √36'],['+ ve −','tek köke girmez','√9 + √16 ≠ √25']],w=(56,114,128))),
 a('Şekildeki ≠ işareti “eşit değil” demek.')],
 q('√{36} + √{64} kaçtır?',['14','48','√{100}'],0,['6 ile 8 çarpılmış. Arada artı var.','İçler toplanmış. Toplamada kökler birleşmez.'],'Evet: 6 + 8 = 14.'),
 [a('Kökün içinde hazır bir artı varsa iş başka: √{36 + 64}. Orada önce **içeriyi** topla, √{100} = 10.'),
  a('Burada iki ayrı kök var. İki ayrı sayı, önce onları bul.')],
 q('√{100} − √{36} kaçtır?',['8','4','32'],1,['100’den 36 çıkarılıp kökü alınmış. Kökleri ayrı al.','Sayıların yarısı alınmış: 50 − 18. Yarı değil, kök gerekiyor.'],'Evet: 10 − 6 = 4.')),
P(B5_,'Virgülü kesre çevirmek',[
 a('Birazdan √{0,36} bulacağız. Önce virgüllü sayıları kesre çevirmeyi hatırlayalım.'),
 a('1 lira 100 kuruştur. 36 kuruş, liranın 100 parçasından 36’sı: 0,36 = {{36|100}}. Üstteki sayıya pay, alttakine payda denir.'),
 a('Virgülün sağında kaç basamak varsa altta 1’in yanına **o kadar sıfır** gelir.',tablo([['0,4','4 / 10'],['0,36','36 / 100'],['1,44','144 / 100'],['0,007','7 / 1000']],w=(100,120))),
 b('Birlikte: 2,25','virgülün sağında 2 basamak: altta 100','virgülü kaldır: 225','{{225|100}}'),
 b('Geri dönmek de lazım: {{13|10}}','altta bir sıfır: virgülün sağında 1 basamak','1,3'),
 a('Sondaki sıfır değeri değiştirmez: 0,4 = 0,40. Yani {{4|10}} = {{40|100}}. Bu az sonra işine yarayacak.')],
 q('0,09 hangi kesirdir?',['{{9|10}}','{{9|100}}','{{9|1000}}'],1,['O 0,9’dur. Virgülün sağında iki basamak var.','Üç sıfır için üç basamak gerekir: 0,009.'],'Evet: iki basamak, iki sıfır.'),
 [a('Kuruşa çevir. 0,09 lira 9 kuruştur, 0,9 lira 90 kuruş. 9 kuruş, 100’ün 9’u.')],
 q('{{15|10}} virgüllü nasıl yazılır?',['0,15','15,10','1,5'],2,['Bu {{15|100}}. Altta tek sıfır var.','Kesir çizgisi virgüle dönmez. 15’i 10’a böl.'],'Evet: tek sıfır, virgülün sağında tek basamak.')),
P(B5_,'Virgüllü sayının karekökü',[
 a('Kesrin kökü alınırken **üstün kökü ve altın kökü** ayrı ayrı alınır. Çünkü kesir bir bölmedir.'),
 b('√{0,36} için:','0,36 = {{36|100}}','√{36} = 6, √{100} = 10','{{6|10}} = 0,6','kontrol: 0,6 × 0,6 = 0,36'),
 b('Birlikte: √{1,44}','1,44 = {{144|100}}','{{12|10}} = 1,2'),
 a('Şekilde gör. Kenarı 1 olan kare 100 kutu. 36 kutu boyalı, yani 0,36’sı. Boyalı karenin kenarı 10 parçanın 6’sı: 0,6.',onluk(6)),
 a('Şaşırtabilir: 0 ile 1 arasındaki sayının kökü **kendisinden büyüktür**. 0,6, 0,36’dan büyük.')],
 q('√{0,25} kaçtır?',['0,05','0,125','0,5'],2,['0,05 × 0,05 = 0,0025 eder. √{100} = 10’dur.','0,25’in yarısı alınmış. Kesre çevir: {{25|100}}.'],'Evet: {{5|10}} = 0,5.'),
 [a('Alanı 0,25 m² olan kare bir masa düşün. Kenarı yarım metre: 0,5. Yarımın yarısı çeyrek, yani 0,25.'),
  b('Kesirle:','√{25} = 5','√{100} = 10','{{5|10}} = 0,5')],
 q('√{1,21} kaçtır?',['1,1','0,11','11'],0,['Alt 100, kökü 10. 11’i 10’a böl.','Altı da hesaba kat: √{100} = 10.'],'Evet: {{11|10}} = 1,1.')),

P(B5_,'Virgülden sonraki basamakları say',[
 a('√{0,4} için 0,2 demek sık yapılan yanlıştır.'),
 b('Sınayalım.','0,2 × 0,2 = 0,04','0,04 ile 0,4 aynı değil','demek ki 0,2 olmaz'),
 a('Neden olmadı? 0,4 = {{4|10}}. Üstteki 4 tam kare ama alttaki **10 tam kare değil**. 100 ve 10.000 tam karedir, 10 ve 1000 değildir.'),
 b('Altı 100 yapmak için sona bir 0 ekle.','0,4 = 0,40 = {{40|100}}','40 tam kare değil','√{0,4} tam çıkmaz'),
 a('Demek ki virgülden sonra **2 ya da 4 basamak** olsun. Eksikse sona 0 ekle, sonra üste bak.',tablo([['0,09','9 / 100','√9 = 3: tam'],['0,9','90 / 100','90 tam kare değil'],['2,5','250 / 100','250 tam kare değil']],['sayı','kesir','üst'],w=(60,100,150))),
 b('Dört basamaklı bir örnek: √{0,0169}','{{169|10000}}','√{169} = 13, √{10000} = 100','{{13|100}} = 0,13')],
 q('√{0,0049} kaçtır?',['0,7','0,07','0,007'],1,['0,7 × 0,7 = 0,49 eder. Burada virgülden sonra 4 basamak var.','Altta 10000 var. Onun kökü 1000 değil, 100’dür.'],'Evet: {{7|100}} = 0,07.'),
 [a('Virgülden sonraki basamakları ikişer ikişer ayır: 00 ve 49. Her ikili, kökte **bir** basamak olur. İki ikili varsa kökte virgülden sonra iki basamak vardır.')],
 q('Hangisinin karekökü köksüz yazılabilir?',['0,16','0,9','1,6'],0,['0,9 = 0,90 = {{90|100}}. 90 tam kare değil.','1,6 = 1,60 = {{160|100}}. 160 tam kare değil.'],'Evet: √{0,16} = {{4|10}} = 0,4.')),
P(B5_,'Rasyonel ve irrasyonel sayılar',[
 a('Bazı sayılar **kesir olarak** yazılabilir. Altı ve üstü tam sayı, altı 0 değil. Bunlara **rasyonel sayı** denir.'),
 b('Örnekler.','0,4 = {{4|10}}','7 = {{7|1}}: tam sayılar da rasyonel','√{25} = 5 = {{5|1}}'),
 a('Virgülden sonra hep tekrar eden sayılar da rasyoneldir. 1’i 3’e böl: 0,333… Bitmiyor ama 3 hep tekrar ediyor. Bu tam olarak {{1|3}}. Böyle sayılara **devirli** denir.'),
 a('√{2} ise 1,41421… diye gider. Ne biter ne de düzenli tekrar eder. Hiçbir kesir ona eşit olmaz. Bunlara **irrasyonel sayı** denir.'),
 a('Kısa yolu: kökün içindeki doğal sayı **tam kareyse rasyonel, değilse irrasyoneldir**. Kök işareti görmek yetmez.',tablo([['√49 = 7','rasyonel'],['√0,16 = 0,4','rasyonel'],['√10','irrasyonel'],['3√2','irrasyonel']],w=(130,130))),
 a('Çemberde kullanılan **π** sayısı da irrasyoneldir. 3,14 onun yaklaşık değeridir.')],
 q('Hangisi irrasyoneldir?',['√{81}','√{8}','0,666…'],1,['81 tam kare. Kökü 9, kesir olarak yazılır.','6 düzenli tekrar ediyor. Devirli sayılar rasyoneldir.'],'Evet: 8 tam kare değil.'),
 [a('Üç soru sor. Kökten kurtuluyor mu? Virgülden sonrası bitiyor mu? Düzenli tekrar ediyor mu? Birine bile evet diyorsan rasyonel.')],
 q('Hangisi rasyoneldir?',['√{20}','√{0,09}','√{3}'],1,['20 tam kare değil: 16 ile 25 arasında.','3 tam kare değil: 1 ile 4 arasında.'],'Evet: √{0,09} = 0,3.')),
P(B5_,'Gerçek sayılar',[
 a('Rasyoneller ile irrasyoneller birlikte **gerçek sayıları** oluşturur. Sayı doğrusundaki her nokta bir gerçek sayıdır.',kume2()),
 a('Bir sayı aynı anda hem rasyonel hem irrasyonel olamaz. İki kutu ayrı.'),
 a('Rasyonel kutusunun içinde küçük bir kutu daha var: tam sayılar. Her tam sayı rasyoneldir. Ama her rasyonel tam sayı değildir: 0,4 gibi.'),
 b('√{36}’nın yerini bulalım.','√{36} = 6','6 tam sayı, öyleyse rasyonel','her rasyonel gibi o da gerçek sayı')],
 q('√{7} için hangisi doğrudur?',['Köklü olduğu için gerçek sayı değildir.','Hem irrasyonel hem gerçek sayıdır.','Rasyonel sayıdır.'],1,['Köklü sayının da sayı doğrusunda yeri var: √{7}, 2 ile 3 arasında.','7 tam kare değil, kökten kurtulmuyor.'],'Evet: 7 tam kare değil; irrasyoneller de gerçek sayıdır.'),
 [a('Bir okul düşün, adı Gerçek Sayılar. İki şubesi var: rasyonel ve irrasyonel. Her öğrenci bu okulda, ama yalnız **bir** şubede.')],
 q('Hangisi rasyoneldir ama tam sayı **değildir**?',['−4','√{11}','0,7'],2,['−4 de bir tam sayı. Eksi olması bunu değiştirmez.','11 tam kare değil. O, irrasyonel kutusunda.'],'Evet: 0,7 = {{7|10}}.')),
P(B5_,'Kökten kurtulan çarpım',[
 a('Köklü iki sayıyı çarpınca kök bazen kaybolur. Ne zaman? **İçerileri aynıysa.** Sadeleştirince belli olur.'),
 b('√{8} × √{50}','2√{2} × 5√{2}: içeride ikisinde de 2','dış: 2 × 5 = 10, iç: √{2} × √{2} = 2','10 × 2 = 20: doğal sayı'),
 b('√{8} × √{12}','2√{2} × 2√{3}: içerileri farklı','4√{6}: kök kaldı'),
 a('Aynı işi başka türlü de sorarlar: “√{3 · n} doğal sayı olsun.” 3 × n tam kare olmalı. Bunun için n’nin içinde bir 3 ve bir tam kare gerekir: 3, 12, 27, 48…')],
 q('√{5} hangisiyle çarpılırsa sonuç doğal sayı olur?',['√{10}','√{15}','√{20}'],2,['√{50} = 5√{2}. Kök kaldı.','√{75} = 5√{3}. Kök kaldı.'],'Evet: √{100} = 10.'),
 [a('Kökler eşini arar. √{5}, başka bir √{5} bulunca ikisi birlikte 5 olup dışarı çıkar. √{20}’yi sadeleştir, içinde √{5} saklı mı bak.')],
 q('√{2} × √{n} doğal sayı olsun. n hangisi olabilir?',['8','6','4'],0,['√{12} = 2√{3}. Kök kaldı.','√{8} = 2√{2}. 4 tam kare ama √{2} eşini bulamadı.'],'Evet: √{16} = 4.')),
P(B5_,'Köklü kenarlarla çevre ve alan',[
 a('Şekil sorularında iki iş var: **çevre** toplamadır, **alan** çarpmadır. Köklülerde ikisinin kuralı farklı, karıştırma.'),
 a('Bir dikdörtgenin kenarları √{50} ve √{8} metre olsun. İlk iş sadeleştirmek: 5√{2} ve 2√{2}.',dikd('5√2','2√2','alan ?',200,80)),
 b('Çevre: dört kenarı topla.','iki kenar: 5√{2} + 2√{2} = 7√{2}','iki katı: 14√{2} metre'),
 b('Alan: en × boy.','dış: 5 × 2 = 10','iç: √{2} × √{2} = 2','10 × 2 = 20 metrekare')],
 q('Alanı 32 m² olan kare bahçenin çevresi kaç metredir?',['4√{2}','16√{2}','8√{2}'],1,['Bu yalnız bir kenar. Karede dört kenar var.','İki kenar toplanmış. Dört kenarı da al.'],'Evet: √{32} = 4√{2}, dört katı 16√{2}.'),
 [a('Çevrede yürürsün, adımları toplarsın. Alanda halı serersin, eni boyla çarparsın.'),
  b('Alanı 18 olan karede:','kenar √{18} = 3√{2}','çevre 4 × 3√{2} = 12√{2}')],
 q('Kenarları √{27} ve √{12} olan dikdörtgenin alanı kaçtır?',['5√{3}','6√{3}','18'],2,['Kenarlar toplanmış. Alanda çarpılır.','√{3} × √{3} = 3 unutulmuş, kök bir kez yazılmış.'],'Evet: 3√{3} × 2√{3} = 6 × 3 = 18.')),

P(B5_,'İki yandan eksilen uzunluk',[
 a('Kare bir levhanın tam ortasında kare bir ayna var. Levhanın alanı 72, aynanın alanı 18. Çerçevenin **kalınlığı** ne kadar?',cerc()),
 b('Önce iki kenarı bul.','levha: √{72} = 6√{2}','ayna: √{18} = 3√{2}'),
 b('Farkı al, paylaştır.','6√{2} − 3√{2} = 3√{2}','bu fark aynanın **iki yanına** paylaşılır','kalınlık: {{3√{2}|2}}'),
 a('En sık yanlış, 3√{2}’de durmaktır. Çerçeve yalnız sağda değil, solda da var.'),
 b('Tersi de sorulur. Kenarı 8√{3} olan kartonun her köşesinden, kenarı √{3} olan kare kesiliyor. Ortada kalan kenar?','iki uçtan da √{3} gider: 2√{3}','8√{3} − 2√{3} = 6√{3}')],
 q('Kenarı 10√{2} olan levhanın ortasında kenarı 4√{2} olan ayna var. Çerçevenin kalınlığı kaçtır?',['6√{2}','3√{2}','7√{2}'],1,['Bu, toplam fark. İki yana paylaştır.','Kenarlar toplanıp ikiye bölünmüş. Önce farkı al.'],'Evet: fark 6√{2}, yarısı 3√{2}.'),
 [a('Kâğıt 20 cm, ortadaki yazı 16 cm geniş olsun. Boş kalan 4 cm. Sola 2, sağa 2 cm düşer. Kökler de böyle paylaşılır.')],
 q('9√{5} uzunluğundaki çubuğun iki ucundan 2√{5}’er kesiliyor. Kaç kalır?',['7√{5}','11√{5}','5√{5}'],2,['Yalnız bir uç düşülmüş. İki uç var.','Eklenmiş. Kesilen eksilir.'],'Evet: 9 − 2 − 2 = 5 tane √{5}.')),
P(B5_,'Birlikte: ip sorusu',[
 a('Sınavdaki gibi bir iş: “√{200} metre ipten önce √{8}, sonra √{18} metre kesiliyor. **Kalan ipten** √{2} metrelik kaç parça çıkar?”'),
 b('Hepsini aynı köke çevir.','√{200} = 10√{2}, çünkü 100 × 2','√{8} = 2√{2}','√{18} = 3√{2}'),
 a('Artık √{2}’yi bir ölçü birimi say. İp 10 birim. 2 birim ve 3 birim kesildi.',yanyana([2,3,5],['2√2','3√2','kalan','tamamı 10√2'])),
 b('Kalanı bul.','2√{2} + 3√{2} = 5√{2} kesildi','10√{2} − 5√{2} = 5√{2} kaldı'),
 b('Parçalara böl.','5√{2} ÷ √{2}','dış: 5 ÷ 1 = 5, iç: 2 ÷ 2 = 1','5 parça'),
 a('Sayı doğrusunda sıçrayan robot, cetvelde uzunluk, dört eş parça soruları da böyledir. Ortak kökü bul, sonra **tane say**.')],
 q('√{75} metre kumaştan √{12} metre kesiliyor. Kaç metre kalır?',['√{63}','3√{3}','7√{3}'],1,['Kök içleri çıkarılmış. Önce ikisini de √{3}’lü yaz.','Toplanmış. Kesilen, eksilir.'],'Evet: 5√{3} − 2√{3} = 3√{3}.'),
 [a('√{3} metreye “bir karış” de. Kumaş 5 karış, 2 karış kesildi. Kaç karış kaldı?',yanyana([2,3],['2 karış','kalan','tamamı 5 karış']))],
 q('√{98} metre ipten √{2} metrelik kaç parça çıkar?',['49','96','7'],2,['98 ÷ 2 = 49, ama bu kökün içinde. Kökünü al.','98’den 2 çıkarılmış. Burada bölme var.'],'Evet: 7√{2} ÷ √{2} = 7.')),
P(B5_,'Soruya nereden başlarım?',[
 a('Köklü bir soru görünce şu sırayı izle.',tablo([['1','Alan mı verilmiş? Kökünü al, kenarı bul'],['2','Kökleri sadeleştir'],['3','Çevre mi (topla), alan mı (çarp)?'],['4','Cevap kökle mi, tam sayıyla mı isteniyor?']],w=(26,272))),
 a('Deneyelim: “Alanı 12 m² olan kare bahçenin çevresine tel çekilecek. Tel tam metre satılıyor. En az kaç metre tel gerekir?”'),
 b('1 ve 2: kenar.','√{12}','12 = 4 × 3','2√{3} metre'),
 b('3: çevre, dört kenar.','4 × 2√{3}','8√{3} metre'),
 b('4: tam metre isteniyor. Köke sok, araya koy.','8 × 8 = 64, 64 × 3 = 192: √{192}','13 × 13 = 169: küçük','14 × 14 = 196: büyük','√{192}, 13 ile 14 arasında'),
 a('13 yetmez, **14 metre** gerekir.'),
 a('Yuvarlamayı **en sonda** yaptık. Baştan √{12}’yi 4 alsaydık 4 × 4 = 16 çıkardı: 2 metre fazla.'),
 a('Soru “her kenar ayrı ayrı kapatılacak” derse iş değişir. O zaman her kenarı ayrı yuvarlarsın.')],
 q('Alanı 5 m² olan kare masanın çevresi için, tek parça, en az kaç tam metre şerit alınmalı?',['8','9','12'],1,['Aşağı yuvarlanmış. Çevre 4√{5} = √{80}, oysa 8 × 8 = 64. Biraz açık kalır.','Kenar baştan 3’e yuvarlanmış. Şerit tek parça, sonda yuvarla.'],'Evet: çevre 4√{5} = √{80}, 9 × 9 = 81.'),
 [b('Küçük bir örnek: alanı 2 olan karenin çevresi.','kenar √{2}, çevre 4√{2}','4√{2} = √{16 × 2} = √{32}','25 < 32 < 36: 5 ile 6 arasında','en az 6')],
 q('Alanı 27 olan karenin çevresi hangisidir?',['12√{3}','6√{3}','108'],0,['İki kenar toplanmış. Karede dört kenar var.','Alan dörtle çarpılmış. Önce alanın kökünü al.'],'Evet: kenar 3√{3}, dört katı 12√{3}.')),
]
for p_ in parca:
    for a_ in [*p_['adim'],*p_['yine'],p_['soru'],p_['soru2']]:
        if a_.get('sekil'):a_['sekil']=kokle(a_['sekil'])

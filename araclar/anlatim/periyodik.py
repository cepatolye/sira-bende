from ortak import *
A1,A2,A3,A4='Tablo nasıl dizildi?','Tabloda yer bulmak','Element sınıfları','Sınavdaki gibi'
ILK={(1,1):'H',(1,8):'He',(2,1):'Li',(2,2):'Be',(2,3):'B',(2,4):'C',(2,5):'N',(2,6):'O',(2,7):'F',(2,8):'Ne',(3,1):'Na',(3,2):'Mg',(3,3):'Al',(3,4):'Si',(3,5):'P',(3,6):'S',(3,7):'Cl',(3,8):'Ar'}
NO={k:str(i) for k,i in zip([(1,1),(1,8)]+[(p_,g) for p_ in(2,3) for g in range(1,9)],range(1,19))}
METAL=[(2,1),(2,2),(3,1),(3,2),(3,3)];YARI=[(2,3),(3,4)];SOY=[(1,8),(2,8),(3,8)]
SINIF={**{k:'c-dolu3' for k in ILK},**{k:'c-dolu' for k in METAL},**{k:'c-dolu2' for k in YARI}}
def ptab(h,c={},son=3,ust=True,alt=None):
    """Tablonun A grupları: h yazılar, c sınıflar; B grupları çizilmez."""
    X=lambda g:36+(g-1)*34+(8 if g>2 else 0);y0=26 if ust else 6;o=[]
    if ust:o+=[T(X(g)+16.5,18,f'{g}A',13) for g in range(1,9)]
    for r in range(1,son+1):
        y=y0+(r-1)*32;o.append(T(17,y+21,f'{r}.',13))
        for g in([1,8] if r==1 else range(1,9)):
            o.append(R(X(g),y,33,31,c.get((r,g),'c-cizgi'),2))
            if (r,g) in h:o.append(T(X(g)+16.5,y+21,h[(r,g)],15))
    H=y0+son*32+4
    if alt:o.append(T(160,H+14,alt,13));H+=22
    return S(H,*o)
def kart(*k):
    o=[];n=len(k);x=160-(n*92-12)/2
    for s,no,ad in k:
        o+=[R(x,6,80,84),T(x+8,24,no,14,a='start'),T(x+40,56,s,26),T(x+40,80,ad,13)];x+=92
    return S(96,*o)
def devre(cubuk,yan=None,alt=None):
    o=[L(60,30,130,30),L(190,30,260,30),L(260,30,260,62),L(260,98,260,120),L(60,30,60,60),L(60,90,60,120),L(60,120,260,120),
       R(46,60,28,30,'c-dolu2',2),T(86,80,'pil',13,a='start'),f"<circle class='{'c-dolu2' if yan else 'c-cizgi'}' cx='260' cy='80' r='18'/>",L(248,68,272,92,'c-ince'),L(272,68,248,92,'c-ince'),T(234,84,'ampul',13,a='end'),
       R(130,20,60,20,'c-dolu',2),T(160,60,cubuk,13)]
    if alt:o.append(T(160,144,alt,13))
    return S(152 if alt else 128,*o)
def sutun(v,ek,bas):
    o=[T(10,16,bas,12,a='start'),L(40,24,40,140),L(40,140,310,140)];n=len(v);g=262/n
    for i,(h,e) in enumerate(zip(v,ek)):
        x=44+i*g+g/2;
        if h:o.append(R(x-20,140-h,40,h,'c-dolu',0))
        else:o.append(T(x,134,'yok',12))
        o.append(T(x,158,e,14))
    return S(166,*o)
def serit():
    o=[];x=10
    for t,c in[('metal','c-dolu'),('yarı metal','c-dolu2'),('ametal','c-dolu3')]:o+=[R(x,8,94,36,c),T(x+47,31,t,14)];x+=103
    return S(76,*o,T(160,66,'elektrik iletimi: iyi → orta → kötü',13))
parca=[
P(A1,'Element ve sembol ne demek?',[
 a('Mutfaktaki alüminyum folyoyu düşün. İçinde yalnız **bir tür atom** var: alüminyum atomu.'),
 a('Tek tür atomdan oluşan böyle saf maddeye **element** denir. Demir, altın, oksijen birer elementtir.'),
 a('Her elementin adını uzun uzun yazmak yerine kısa bir işareti var. Buna **sembol** denir.',kart(('O','8','oksijen'),('Al','13','alüminyum'))),
 a('Sembolün ilk harfi **büyük**, varsa ikinci harfi **küçük** yazılır: Al doğru, AL ya da al yanlış.'),
 b('Birlikte bakalım: Mg ve MG aynı şey mi?','Mg: ilk harf büyük, ikinci küçük','bu magnezyumun sembolü','MG: ikinci harf büyük, yazım yanlış')],
 q('Hangisi bir element sembolü olarak doğru yazılmıştır?',['NA','na','Na'],2,['İkinci harf büyük yazılmış. İkinci harf hep küçük olur.','İlk harf küçük yazılmış. İlk harf hep büyük olur.'],'Evet: ilk harf büyük, ikinci harf küçük.'),
 [a('İnsan adı gibi düşün: “Ali” yazarken yalnız ilk harf büyüktür. Semboller de öyle yazılır.',kart(('Na','11','sodyum')))],
 q('Klorun sembolü nasıl yazılır?',['Cl','CL','cl'],0,['İkinci harfin küçük olması gerekir.','İlk harfin büyük olması gerekir.'],'Evet: C büyük, l küçük.')),
P(A1,'Adına benzemeyen semboller',[
 a('Bazı semboller Türkçe ada benzemez. Semboller bütün dünyada ortaktır; böylelerinin çoğu elementin Latince adından gelir.'),
 a('Sodyumun sembolü **Na**, potasyumun sembolü **K**. Bu ikisi en çok şaşırtanlar.',tablo([['sodyum','Na'],['potasyum','K'],['fosfor','P'],['kalsiyum','Ca'],['karbon','C']],['element','sembol'],w=(120,90))),
 a('Çevremizde çok gördüğümüz bazı metaller de böyledir. Bunları kartlara yazıp ezberlemek işini görür.',tablo([['demir','Fe'],['bakır','Cu'],['çinko','Zn'],['gümüş','Ag'],['altın','Au'],['cıva','Hg'],['kurşun','Pb']],['element','sembol'],w=(120,90))),
 b('Karışanları yan yana koyalım.','K: potasyum (kalsiyum değil)','Ca: kalsiyum (karbon değil)','P: fosfor (potasyum değil)')],
 q('Potasyumun sembolü hangisidir?',['P','K','Ca'],1,['P harfi fosforun sembolüdür.','Ca kalsiyumun sembolüdür.'],'Evet: potasyum K ile gösterilir.'),
 [a('Kendi ipucunu bul. Örneğin “Altın pahalıdır, görünce **Au** diye şaşırırım.” Komik olan akılda kalır.'),b('Tek harflileri say.','H, B, C, N, O, F','P, S, K, I')],
 q('Fe hangi elementin sembolüdür?',['Flor','Fosfor','Demir'],2,['Florun sembolü tek harftir: F.','Fosforun sembolü P harfidir.'],'Evet: Fe demirdir.')),
P(A1,'Atom numarası',[
 a('Her atomun ortasında çekirdek var. Çekirdekte **proton** adı verilen artı yüklü tanecikler bulunur.'),
 a('Bir elementin bütün atomlarında proton sayısı aynıdır. Hidrojende 1, oksijende 8 proton var.'),
 a('Bu sayıya **atom numarası** denir. Elementin kimlik numarası gibidir: iki farklı elementte aynı olmaz.',kart(('H','1','hidrojen'),('O','8','oksijen'),('Na','11','sodyum'))),
 b('Birlikte: çekirdeğinde 11 proton olan element hangisi?','proton sayısı 11','atom numarası da 11','karttan bak: sodyum')],
 q('Bir atomun çekirdeğinde 12 proton var. Atom numarası kaçtır?',['6','24','12'],2,['Yarısını almaya gerek yok. Proton sayısı atom numarasının kendisidir.','İki katını almaya gerek yok. Yalnız protonlar sayılır.'],'Evet: proton sayısı ile atom numarası aynıdır.'),
 [a('Okul numaranı düşün. Adını bilmesem de numaran seni bulmaya yeter. Atom numarası da elementi buldurur.',kart(('Mg','12','magnezyum')))],
 q('Atom numarası 8 olan elementin kaç protonu vardır?',['8','16','4'],0,['Bu, atom numarasının iki katı.','Bu, atom numarasının yarısı.'],'Evet: 8 proton var.')),
P(A1,'Elementleri kim, nasıl sıraladı?',[
 a('Bugün 118 element biliniyor. Karışık dursalar aradığını bulamazdın. Bilim insanları bu yüzden düzen aradı.'),
 a('Döbereiner benzer elementleri **üçlü** gruplara ayırdı. Newlands dizdiğinde özelliklerin **sekizde bir** tekrarladığını gördü.'),
 a('Mendeleyev, elementleri **atom kütlesine** göre dizdi. Henüz bulunmamış elementler için boş yer bıraktı.'),
 a('Moseley ise **atom numarasını** ölçtü. Sıralama atom numarasına göre yapılınca düzen tam oturdu.'),
 a('Demek ki bugünkü tablo **artan atom numarasına** göre dizilidir. Adı **periyodik sistemdir**; periyodik, düzenli tekrarlanan demektir.',tablo([['Mendeleyev','atom kütlesi'],['Moseley','atom numarası'],['Bugün','atom numarası']],['kim','neye göre'],w=(120,140)))],
 q('Bugünkü periyodik sistemde elementler neye göre dizilir?',['Artan atom kütlesine göre','Artan atom numarasına göre','Bulunuş tarihine göre'],1,['Bu Mendeleyev’in ölçütüydü. Moseley’den sonra değişti.','Bulunuş tarihi tablodaki yeri belirlemez.'],'Evet: numara soldan sağa birer birer artar.'),
 [a('Sınıf listesini düşün. Boya göre de dizebilirsin, numaraya göre de. Mendeleyev kütleyi, Moseley numarayı seçti.',tablo([['1','H'],['2','He'],['3','Li'],['4','Be']],['numara','element'],w=(90,90)))],
 q('Atom kütlesine göre sıralayıp boş yer bırakan kimdir?',['Mendeleyev','Moseley','Newlands'],0,['Moseley atom numarasını kullandı.','Newlands sekizde bir tekrarı fark etti.'],'Evet: boş yerler sonradan bulunan elementlerle doldu.')),
P(A2,'Yatay sıra: periyot',[
 a('Kitap okur gibi soldan sağa git. Satır bitince alta geç. Tablo da böyle dolar.',ptab(NO,alt='Atom numaraları (ilk 18 element)')),
 a('Yatay sıraların her birine **periyot** denir. Üstten alta 1, 2, 3 diye numaralanır. Toplam **7** periyot var.'),
 a('Satırların boyu aynı değildir. 1. periyotta 2, 2. ve 3. periyotta 8’er element var.'),
 b('Birlikte: atom numarası 5 olan kaçıncı periyotta?','1. sıra: 1 ve 2','2. sıra: 3’ten 10’a kadar','5 burada: 2. periyot')],
 q('Atom numarası 12 olan element kaçıncı periyottadır?',['3. periyot','2. periyot','1. periyot'],0,['2. sıra 10 ile bitiyor. 12 bundan sonra gelir.','1. sırada yalnız 1 ve 2 var.'],'Evet: 3. sıra 11’den 18’e gider.'),
 [a('Sinema koltuğu gibi düşün: önce ilk sıra dolar, sonra ikinci. Yatay sıranın adı periyot.',ptab({(2,g):str(g+2) for g in range(1,9)},{(2,g):'c-dolu2' for g in range(1,9)},alt='Boyalı sıra: 2. periyot'))],
 q('2. periyotta kaç element vardır?',['2','8','10'],1,['2 element 1. periyotta var.','10, bu sıranın son atom numarası. Element sayısı değil.'],'Evet: 3’ten 10’a kadar 8 element.')),
P(A2,'Düşey sütun: grup',[
 a('Şimdi yukarıdan aşağıya bak. Düşey sütunların her birine **grup** denir.',ptab(ILK,{(r,1):'c-dolu2' for r in(1,2,3)},alt='Boyalı sütun: 1A grubu')),
 a('Tabloda toplam **18** grup var. Bunların 8’i **A grubu**, 10’u **B grubu** diye anılır.'),
 a('A gruplarını 1A, 2A … 8A diye okuruz. Soldaki iki sütun 1A ve 2A, sağdaki altı sütun 3A’dan 8A’ya gider.'),
 a('B grupları ortadadır ve 4. periyotta başlar. Demir, bakır, altın oradadır. Şekillerimizde yer kazanmak için onları çizmiyoruz.'),
 a('Bazı kitaplarda sütunlar 1’den 18’e numaralanır. O zaman 3A 13. grup, 8A 18. grup olur.'),
 b('Akılda tut:','yatay: periyot','düşey: grup')],
 q('Li, Na ve H alt alta duruyor. Bu üçü için ne söylenir?',['Aynı periyottalar','Aynı gruptalar','Atom numaraları aynı'],1,['Periyot yatay sıradır. Bunlar alt alta.','İki farklı elementin atom numarası aynı olmaz.'],'Evet: düşey sütun gruptur.'),
 [a('**P**eriyot **p**encere önündeki raf gibi yan yana uzanır. **G**rup ise yukarıdan aşağı akan **g**ider borusu gibi iner.',ptab({(2,7):'F',(3,7):'Cl'},{(2,7):'c-dolu2',(3,7):'c-dolu2'},alt='F ve Cl alt alta: aynı grup'))],
 q('Na ve Mg yan yana duruyor. Bu ikisi için ne söylenir?',['Aynı gruptalar','İkisi de 1A’da','Aynı periyottalar'],2,['Grup düşey sütundur. Bunlar yan yana.','Na 1A’da, Mg bir sağında.'],'Evet: yan yana olanlar aynı periyottadır.')),
P(A2,'Adres yazmak: periyot ve grup',[
 a('Bir elementin yeri iki bilgiyle bulunur: kaçıncı **satır**, hangi **sütun**. Sinemadaki sıra ve koltuk gibi.'),
 a('Silisyuma (Si) bakalım. Soldaki sayı satırı, üstteki yazı sütunu söylüyor.',ptab({(3,4):'Si'},{(3,4):'c-dolu2'})),
 b('Adresi birlikte yazalım.','soldan oku: 3. satır','yukarıdan oku: 4A','Si: 3. periyot, 4A grubu'),
 b('Tersinden: 2. periyot 6A’da kim var?','2. satıra git: Li Be B C N O F Ne','6A sütunuyla kesiştir','cevap: O (oksijen)')],
 q('Boyalı elementin adresi hangisidir?',['5. periyot, 2A','3. periyot, 5A','2. periyot, 5A'],2,['Satır ile sütun yer değiştirmiş. Önce soldaki sayıyı oku.','Satır numarasına yeniden bak: üstten kaçıncı?'],'Evet: 2. satır, 5A sütunu. Bu azottur.',ptab({(2,5):'N'},{(2,5):'c-dolu2'})),
 [a('Bir parmağını satırda sağa, öbürünü sütunda aşağı kaydır. İki parmağın buluştuğu kutu cevaptır.',ptab({(3,2):'Mg'},{**{(3,g):'c-dolu' for g in(1,)},(2,2):'c-dolu',(3,2):'c-dolu2'},alt='Mg: 3. periyot, 2A'))],
 q('Boyalı elementin adresi hangisidir?',['3. periyot, 7A','7. periyot, 3A','2. periyot, 7A'],0,['Satır ile sütun yer değiştirmiş.','Satırı yeniden say, bir alttakinde.'],'Evet: bu klordur.',ptab({(3,7):'Cl'},{(3,7):'c-dolu2'}))),
P(A2,'Atom numarasından yer bulmak',[
 a('Elimizde yalnız numara varsa tabloyu kendimiz doldururuz. Aklında satır sonları kalsın: **2, 10, 18**.'),
 a('1. satır 2’de, 2. satır 10’da, 3. satır 18’de biter. Hepsi 8A sütunundadır.',ptab({(1,8):'2',(2,8):'10',(3,8):'18'},{k:'c-dolu2' for k in SOY})),
 b('Atom numarası 15 nerede?','15, 10’dan büyük, 18’den küçük: 3. satır','3. satır 11 ile başlar','11, 12, 13, 14, 15: beşinci','3. periyot, 5A'),
 a('1. satır farklıdır: 1 numara (H) 1A’da, 2 numara (He) **8A**’da durur. Helyumu 2A’ya koyma.'),
 a('Bu sayma yolu ilk 20 element için geçerlidir. Sonra araya B grupları girer.')],
 q('Atom numarası 9 olan element nerededir?',['2. periyot, 7A','2. periyot, 9A','3. periyot, 1A'],0,['9 atom numarasıdır. 3’ten başlayarak say: 3, 4, 5…','3. satır 11 ile başlar, 9 ondan önce.'],'Evet: 3’ten 9’a kadar sayınca yedinci.'),
 [b('Çıkarma da olur. Numaradan önceki satırın sonunu çıkar.','13 numara: önceki satır 10’da bitti','13 − 10 = 3','3. periyot, 3A')],
 q('Atom numarası 16 olan element nerededir?',['2. periyot, 6A','3. periyot, 6A','3. periyot, 8A'],1,['2. satır 10’da bitti, 16 bir alt satırda.','16 − 10 kaç eder, hesapla.'],'Evet: 16 − 10 = 6. Bu kükürttür.')),
P(A2,'Aynı grup, benzer davranış',[
 a('Elementleri neden alt alta koyuyoruz? Çünkü aynı gruptakilerin **kimyasal özellikleri** birbirine benzer.'),
 a('Kimyasal özellik, bir maddenin başka maddelerle nasıl **tepkimeye girdiğidir**. Örneğin suyla ya da oksijenle ne yaptığıdır.'),
 a('Lityum ve sodyum alt altadır; ikisi de suyla tepkime verir. Aynı satırdaki sodyum ile klor ise çok farklıdır.',ptab({(2,1):'Li',(3,1):'Na',(3,7):'Cl',(2,7):'F'},{(2,1):'c-dolu',(3,1):'c-dolu',(3,7):'c-dolu3',(2,7):'c-dolu3'})),
 a('İstisna: **hidrojen** 1A’dadır ama altındaki metallere benzemez. O bir ametaldir.'),
 b('Birlikte: magnezyuma en çok hangisi benzer: Na, Be, Al?','Mg’nin grubu: 2A','2A’da olan: Be','cevap: berilyum')],
 q('Floru (F) en çok hangisine benzetirsin?',['Oksijen (O)','Neon (Ne)','Klor (Cl)'],2,['Oksijen florun yanında. Aynı periyot, benzerlik için yetmez.','Neon florun öbür yanında, o da aynı periyotta.'],'Evet: flor ve klor 7A’da alt alta.'),
 [a('Bir ailenin çocukları gibi: aynı sütun aynı aile. Yandaki komşu ne kadar yakın otursa da aileden değildir.',ptab({(2,2):'Be',(3,2):'Mg',(3,3):'Al'},{(2,2):'c-dolu2',(3,2):'c-dolu2'},alt='Be ile Mg aynı aile; Al komşu'))],
 q('Oksijene (6A) kimyasal özellikçe en çok hangisi benzer?',['Azot (5A)','Kükürt (6A)','Neon (8A)'],1,['Azot başka bir sütunda.','Neon başka bir sütunda.'],'Evet: ikisi de 6A grubunda.')),
P(A2,'Özel adı olan gruplar',[
 a('Bazı grupların kendi adı var. Dördünü bilmen yeter.',tablo([['1A','alkali metaller'],['2A','toprak alkali metaller'],['7A','halojenler'],['8A','soy gazlar']],['grup','adı'],w=(70,200))),
 a('Hidrojen 1A’dadır ama **alkali metal değildir**, çünkü metal değildir.'),
 b('Birlikte: klor hangi adla anılır?','Cl: 3. periyot, 7A','7A’nın adı: halojenler','klor bir halojendir')],
 q('Sodyum (3. periyot, 1A) hangi adla anılır?',['Alkali metal','Halojen','Soy gaz'],0,['Halojenler 7A’dadır.','Soy gazlar en sağda, 8A’dadır.'],'Evet: 1A’daki metaller alkali metaldir.'),
 [a('Tabloyu bir sokak gibi düşün. Sol başta alkali metaller, sağ başta soy gazlar, onların hemen solunda halojenler oturur.',ptab({(3,1):'Na',(3,2):'Mg',(3,7):'Cl',(3,8):'Ar'},{(3,1):'c-dolu',(3,2):'c-dolu',(3,7):'c-dolu3',(3,8):'c-dolu3'}))],
 q('Halojenler hangi gruptadır?',['1A','8A','7A'],2,['1A alkali metallerin yeridir.','8A soy gazların yeridir.'],'Evet: flor ve klor 7A’dadır.')),
P(A3,'Metaller',[
 a('Tencere, çatal, elektrik kablosunun içi… Hepsi **metal**. Neden metal seçildiğine bakalım.'),
 a('Metaller **parlaktır**. Isıyı ve elektriği **iyi iletir**. Tencere bu yüzden çabuk ısınır, kablo akımı bu yüzden taşır.',devre('bakır çubuk',True,'Metal çubuk akımı iletti, ampul yandı.')),
 a('Vurunca ufalanmaz, şekil alır. **Tel** ve **levha** hâline gelir. Folyo, ince levha olmuş alüminyumdur.'),
 a('Oda sıcaklığında **katıdırlar**. Tek ünlü istisna **cıvadır**; o sıvıdır ama yine metaldir.'),
 b('Metalin karnesi:','parlak','ısıyı ve elektriği iyi iletir','tel ve levha olur','cıva dışında katı')],
 q('Hangisi metallerin özelliğidir?',['Vurunca toz olur','Yüzeyi mattır','Tel hâline getirilebilir'],2,['Toz olan, kırılgan maddelerdir. Metal şekil alır.','Mat, parlamayan demektir. Metaller parlaktır.'],'Evet: bakır tel buna örnek.'),
 [a('Evde üç metal eşyaya bak: kaşık, anahtar, folyo. Hepsi parlak. Kaşığı sıcak çorbada bırakınca sapı ısınır; ısıyı iletir.',devre('demir çubuk',True))],
 q('Oda sıcaklığında sıvı olan metal hangisidir?',['Cıva','Demir','Alüminyum'],0,['Demir oda sıcaklığında katıdır.','Alüminyum oda sıcaklığında katıdır.'],'Evet: cıva sıvı bir metaldir.')),
P(A3,'Ametaller',[
 a('Şimdi kükürt parçasına bakalım: sarı, mat. Çekiçle vurunca dağılır. Bu bir **ametal**.'),
 a('Ametallerin yüzeyi **mattır**. Isıyı ve elektriği çoğunlukla **iyi iletmez**.',devre('kükürt çubuk',False,'Ametal çubuk akımı iletmedi, ampul yanmadı.')),
 a('Katı olanları **kırılgandır**, tel ve levha yapılamaz.'),
 a('Oda sıcaklığında katı, sıvı ya da gaz olabilirler: karbon katı, **brom sıvı**, oksijen gaz.'),
 a('Bir istisna: karbonun **grafit** hâli (kurşun kalem ucu) ametal olduğu hâlde elektriği iletir.'),
 b('Yan yana koyalım.','metal: parlak, iletir, şekil alır','ametal: mat, iyi iletmez, kırılır')],
 q('Mat ve kırılgan, elektriği iletmeyen bir katı büyük olasılıkla nedir?',['Metal','Ametal','Cıva'],1,['Metal parlaktır ve iletir. Bu ikisinin tersi verilmiş.','Cıva sıvıdır, ayrıca iletir.'],'Evet: üç özellik de ametali gösteriyor.'),
 [a('Metalin özelliklerini yaz, her birinin tersini yanına koy: karşına ametal çıkar.',tablo([['parlak','mat'],['iyi iletir','iyi iletmez'],['şekil alır','kırılır']],['metal','ametal'],w=(120,120)))],
 q('Hangisi ametaldir?',['Demir','Magnezyum','Oksijen'],2,['Demir parlak ve iletkendir.','Magnezyum 2A’da bir metaldir.'],'Evet: oksijen gaz hâlinde bir ametaldir.')),
P(A3,'Yarı metaller',[
 a('Telefonunun içindeki çipler **silisyumdan** yapılır. Silisyum ne tam metal ne tam ametal gibi davranır.'),
 a('İki tarafın da özelliklerini taşıyan bu elementlere **yarı metal** denir. **Bor (B)** ve **silisyum (Si)** en bilinenleridir.'),
 a('Elektriği metallerden **kötü**, ametallerden **iyi** iletirler.',serit()),
 a('Parlak ya da mat olabilirler. Bu yüzden yalnız görünüşe bakıp karar verme, iletkenliğe de bak.'),
 b('Birlikte: bir çubukla ampul çok sönük yandı.','bakırla: parlak yandı','kükürtle: hiç yanmadı','bununla: ikisinin arası','çubuk yarı metal olabilir')],
 q('Yarı metallerin elektrik iletimi nasıldır?',['Metallerden iyi','Metal ile ametal arasında','Ametallerden kötü'],1,['En iyi iletenler metallerdir.','Ametaller çoğunlukla hiç iyi iletmez, yarı metal onlardan iyidir.'],'Evet: ortada dururlar.'),
 [a('Ilık su gibi: ne sıcak ne soğuk. Yarı metal de iki uçtan birer parça taşır.',serit())],
 q('Hangisi yarı metaldir?',['Silisyum','Sodyum','Klor'],0,['Sodyum 1A’da bir metaldir.','Klor 7A’da bir ametaldir.'],'Evet: silisyum çiplerde ve güneş panellerinde kullanılır.')),
P(A3,'Soy gazlar',[
 a('Uçan balonlara **helyum** konur. Helyum yanmaz; başka maddelerle neredeyse hiç işi olmaz.'),
 a('8A grubundaki bu elementlere **soy gaz** denir: helyum (He), neon (Ne), argon (Ar) ve altındakiler.',ptab({k:ILK[k] for k in SOY},{k:'c-dolu3' for k in SOY},alt='Soy gazlar: 8A')),
 a('Hepsi oda sıcaklığında **gazdır**. Tepkimeye girme istekleri yok denecek kadar **azdır**; buna **kararlı** olmak denir.'),
 a('Bu yüzden ampulün içine argon konur: sıcak tel, oksijen olmadığı için yanıp kopmaz.'),
 a('Soy gazlar, genel olarak ametaller arasında sayılır. Sınavda “ametal” ve “soy gaz” ayrı verilirse en özel adı seç.'),
 b('Birlikte: neon (Ne) kimlerle benzer davranır?','Ne: 8A','8A’dakiler: He, Ar','üçü de kararlı gaz')],
 q('Soy gazların en belirgin özelliği nedir?',['Elektriği çok iyi iletmeleri','Oda sıcaklığında katı olmaları','Kolay kolay tepkimeye girmemeleri'],2,['İyi iletenler metallerdir.','Adı üstünde, hepsi gazdır.'],'Evet: kararlı oldukları için.'),
 [a('Kalabalık bir odada kimseyle konuşmayan birini düşün. Soy gaz atomları da çoğunlukla tek başına durur.',ptab({k:ILK[k] for k in SOY},{k:'c-dolu3' for k in SOY}))],
 q('Hangisi soy gazdır?',['Oksijen','Argon','Hidrojen'],1,['Oksijen 6A’dadır, maddeleri yakar.','Hidrojen 1A’dadır ve yanar.'],'Evet: argon 8A’dadır.')),
P(A3,'Sınıflar tabloda nerede?',[
 a('Metaller tablonun **sol** ve orta kısmında, ametaller **sağında** durur. Yarı metaller ikisinin **arasındadır**.',ptab(ILK,SINIF,alt='Mavi metal, sarı yarı metal, yeşil ametal')),
 a('Yarı metaller merdiven basamağı gibi iner: önce B (3A), bir altında ve bir sağında Si (4A).'),
 a('Hidrojen solda durur ama **ametaldir**. En çok unutulan istisna budur.'),
 a('Aynı grupta farklı sınıflar olabilir: 3A’da bor yarı metal, altındaki alüminyum metaldir.'),
 a('Bir periyotta soldan sağa gidince atom numarası artar, metal özelliği **azalır**.'),
 b('3. periyodu soldan sağa okuyalım.','Na, Mg, Al: metal','Si: yarı metal','P, S, Cl: ametal','Ar: soy gaz')],
 q('Hangisi metaldir?',['Hidrojen (1A)','Alüminyum (3A)','Bor (3A)'],1,['1A’da olsa da hidrojen ametaldir.','Bor 3A’nın en üstündedir ve yarı metaldir.'],'Evet: alüminyum metaldir.'),
 [a('Bir harita gibi düşün: batıda metaller, doğuda ametaller, sınırda yarı metaller. Hidrojen ise batıda duran bir ametal.',ptab(ILK,SINIF))],
 q('Tabloda en solda duran ama metal olmayan element hangisidir?',['Hidrojen','Sodyum','Lityum'],0,['Sodyum 1A’da bir metaldir.','Lityum 1A’da bir metaldir.'],'Evet: hidrojen bir ametaldir.')),
P(A4,'Deney sorusu: hangi değişken?',[
 a('Sınavda element sınıfı çoğu zaman bir deneyle sorulur. Deneyde değişen ve aynı kalan şeylere **değişken** denir.'),
 a('Üç çubuk var: bakır, silisyum, kükürt. Hepsini aynı devreye sırayla bağlıyoruz.',devre('çubuk',True)),
 a('**Bağımsız değişken**: bizim bilerek değiştirdiğimiz. Burada çubuğun cinsi.'),
 a('**Bağımlı değişken**: buna bağlı olarak değişen, gözlediğimiz sonuç. Burada ampulün parlaklığı.'),
 a('**Kontrol edilen değişken**: aynı tuttuğumuz. Burada pil, ampul, çubuğun boyu ve kalınlığı.'),
 b('Kendine üç soru sor.','Neyi değiştirdim? bağımsız','Neye baktım? bağımlı','Neyi aynı tuttum? kontrol edilen')],
 q('Bu deneyde ampulün parlaklığı hangi değişkendir?',['Bağımsız','Bağımlı','Kontrol edilen'],1,['Parlaklığı biz ayarlamadık, sonuç olarak gördük.','Parlaklık aynı kalmadı, çubuğa göre değişti.'],'Evet: çubuğa bağlı olarak değişti.'),
 [a('Çaya şeker örneği: şeker miktarını ben değiştiririm, tat ona **bağlı** değişir, çay miktarı aynı kalır.',tablo([['şeker','bağımsız'],['tat','bağımlı'],['çay','kontrol edilen']],w=(100,150)))],
 q('Üç metal çubuğun ısınması karşılaştırılıyor, hepsi aynı ateşte. Bağımsız değişken hangisidir?',['Ateşin gücü','Çubuğun ısınması','Metalin cinsi'],2,['Ateş hepsinde aynı, bu kontrol edilen değişken.','Isınma gözlenen sonuç, bu bağımlı değişken.'],'Evet: bilerek değiştirilen metalin cinsi.')),
P(A4,'Hepsi birlikte',[
 a('Şimdi sınavdaki gibi bir soru. Tabloda gerçek semboller yerine X, Y, Z var.',ptab({(2,1):'X',(3,1):'Y',(3,8):'Z'},{(2,1):'c-dolu2',(3,1):'c-dolu2',(3,8):'c-dolu2'})),
 a('Nereden başlarım? Önce her harfin **adresini** yaz. Sonra **sınıfını** yaz. Cümlelere en son bak.'),
 b('Adresler ve sınıflar:','X: 2. periyot, 1A, metal','Y: 3. periyot, 1A, metal','Z: 3. periyot, 8A, soy gaz'),
 b('“X ile Y kimyasal olarak benzer” doğru mu?','ikisi de 1A','ikisi de metal','aynı grup: doğru'),
 b('“Y’nin atom numarası Z’den büyüktür” doğru mu?','aynı satırdalar','sağa gidince numara artar','Z sağda, Z büyük: yanlış')],
 q('Aynı tabloda Y ile Z için hangisi doğrudur?',['Aynı periyottadırlar','Aynı gruptadırlar','İkisi de metaldir'],0,['Aynı grup, alt alta demek. Bunlar aynı satırda.','Z 8A’da, yani soy gaz.'],'Evet: ikisi de 3. satırda.',ptab({(2,1):'X',(3,1):'Y',(3,8):'Z'})),
 [b('Şaşırırsan harflerin yerine gerçeklerini koy.','X yerine Li','Y yerine Na','Z yerine Ar','sonra cümleyi yeniden oku')],
 q('X hangi sınıftandır?',['Ametal','Yarı metal','Metal'],2,['Ametaller sağdadır, solda tek istisna hidrojendir. X onun altında.','Yarı metaller 3A ve 4A tarafında başlar.'],'Evet: 1A’da, hidrojenin altında.',ptab({(2,1):'X'},{(2,1):'c-dolu2'}))),
]

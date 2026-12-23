from ortak import *
from yapi import par
A1,A2,A3,A4,A5='İpucunu doğru okumak','Sıraya dizmek','Tabloyla eşleştirmek','Kesin mi, olabilir mi?','Kurallar, düzenekler ve sınav'
def yan(*sira,alt=None,uc=None,no=True,w=None):
    """Yan yana kutular. sira: her biri liste; öğe 'ad' | ('ad',renk). Birden çok sıra alt alta."""
    o=[];y=8
    if uc:o+=[T(26,y+12,uc[0],13),T(294,y+12,uc[1],13)];y+=20
    for s in sira:
        et=None
        if isinstance(s,tuple):et,s=s
        n=len(s);W=w or min(70,((250 if et else 300)-(n-1)*6)/n);x=(195 if et else 160)-(n*W+(n-1)*6)/2
        if et:o.append(T(6,y+22,et,13,a='start'))
        for i,k in enumerate(s):
            ad,c=k if isinstance(k,tuple) else (k,BY)
            o+=[R(x,y,W,34,c),T(x+W/2,y+22,ad,14)]
            if no:o.append(T(x+W/2,y+50,str(i+1) if no is True else no[i],13))
            x+=W+6
        y+=60 if no else 42
    if alt:
        for q_ in (alt if isinstance(alt,list) else [alt]):o.append(T(160,y+12,q_,13));y+=18
    return S(y+4,*o)
def dik(kat,alt=None,ad='kat'):
    """Alttan üste liste."""
    n=len(kat);o=[]
    for i,k in enumerate(kat):
        t,c=k if isinstance(k,tuple) else (k,BY);y=8+(n-1-i)*36
        o+=[R(110,y,110,34,c,2),T(165,y+22,t,14),T(100,y+22,f'{i+1}. {ad}',13,a='end')]
    y=8+n*36
    if alt:o.append(T(165,y+14,alt,13));y+=20
    return S(y+4,*o)
def izgara(sut,sat,isr,alt=None):
    """isr: satır başına '+-. ' dizisi; büyük harf yok. '*' = yeni artı, '_' = yeni eksi"""
    n=len(sut);w=min(62,226/n);x0=(320-84-n*w)/2;o=[]
    for j,s in enumerate(sut):o.append(T(x0+84+j*w+w/2,20,s,13))
    for i,(ad,r) in enumerate(zip(sat,isr)):
        y=28+i*32;o.append(T(x0+76,y+21,ad,14,a='end'))
        for j,c in enumerate(r):
            o.append(R(x0+84+j*w,y,w,32,{'+':B3,'*':B3,'_':B2}.get(c,BY),0))
            if c in '+*':o.append(T(x0+84+j*w+w/2,y+23,'+',20))
            if c in '-_':o.append(T(x0+84+j*w+w/2,y+22,'−',20))
    y=28+len(sat)*32
    if alt:o.append(T(160,y+18,alt,13));y+=22
    return S(y+6,*o)
def okc(x,y,X,Y):
    a_=math.atan2(Y-y,X-x);p=lambda d:(X-9*math.cos(a_+d),Y-9*math.sin(a_+d));u,v=p(.5),p(-.5)
    return L(x,y,X,Y)+f"<path class='c-cizgi' d='M{u[0]:.1f} {u[1]:.1f} L{X:g} {Y:g} L{v[0]:.1f} {v[1]:.1f}'/>"
def ku(x,y,t,c=BY,w=74):return R(x-w/2,y-16,w,32,c)+T(x,y+5,t,14)
def lamba(sat):
    o=[]
    for i,(et,d) in enumerate(sat):
        y=26+i*46;o.append(T(8,y+5,et,13,a='start'))
        for j,k in enumerate(d):o.append(f"<circle class='{B2 if k else BY}' cx='{170+j*52}' cy='{y}' r='15'/>");o.append(T(170+j*52,y+5,j+1,13))
    return S(26+len(sat)*46-18,*o)
def sema():
    return S(214,ku(160,24,'Ezik mi?',B2,100),okc(110,24,60,62),T(66,38,'evet',13),okc(210,24,240,62),T(248,38,'hayır',13),ku(56,82,'Reçel',B3,80),ku(236,82,'Büyük mü?',B2,100),okc(210,98,176,150),T(172,124,'evet',13),okc(256,98,270,150),T(288,124,'hayır',13),ku(166,170,'Kasa',B3,80),ku(270,170,'Torba',B3,80),T(56,196,'en üstten başla',13))
def yonler():
    o=[]
    for i,(yon,sag,dx,dy,sx,sy) in enumerate([('yukarı bakan','sağa',0,-1,1,0),('sağa bakan','aşağıya',1,0,0,1),('aşağı bakan','sola',0,1,-1,0),('sola bakan','yukarıya',-1,0,0,-1)]):
        x=80+(i%2)*160;y=50+(i//2)*120
        o+=[f"<circle class='{B2}' cx='{x}' cy='{y}' r='9'/>",okc(x+dx*10,y+dy*10,x+dx*36,y+dy*36),f"<g>{okc(x+sx*10,y+sy*10,x+sx*30,y+sy*30).replace('c-cizgi','c-vurgu')}</g>",T(x,y+54,f'{yon}: sağı {sag}',13)]
    return S(234,*o)
parca=[
P(A1,'Mantık sorusu nedir?',[
 a('Mantık sorusunda ezber bilgi gerekmez. Cevap, sana verilen cümlelerin içindedir. Bu cümlelere **ipucu** diyelim.'),
 a('Üç çocuk var: Ali, Banu, Cem. Üç meyve var: elma, armut, muz. Herkes farklı bir meyve yedi.'),
 a('İki ipucu var: “Ali elma yedi.” “Banu armut yemedi.” Peki Cem ne yedi?'),
 b('Adım adım bulalım.','Ali: elma','Banu: elma gitti, armut değil → muz','Cem: geriye armut kaldı'),
 a('Kimse “Cem armut yedi.” demedi. Biz bulduk. Verilenlerden kesin bir sonuca varmaya **çıkarım** denir.',yan([('Ali',B1),('Banu',B1),('Cem',B1)],no=['elma','muz','armut'])),
 a('İki şeye dikkat et. Yazmayan bir şeyi **kendin ekleme**. Yazan her ipucunu da **kullan**.')],
 q('Süt, çay ve suyu üç kişi paylaştı, herkes farklı içti. Derya çay içti. Efe su içmedi. Efe ne içti?',['Çay','Süt','Su'],1,['Çayı Derya içti. Herkes farklı bir şey içmiş.','Efe’nin su içmediği yazıyor. Geriye ne kaldı?'],'Evet: çay gitti, su değil, süt kaldı.'),
 [a('Üç bardağı masaya koy. Derya çayı aldı, onu kaldır. Efe suya dokunmuyor. Efe’nin önünde tek bardak kaldı.',yan(['çay ✗','su ✗',('süt',B3)],no=False,w=80))],
 q('Kırmızı, mavi ve sarı şapkayı üç kişi taktı. Gül sarıyı taktı. Hasan kırmızıyı takmadı. Hasan hangi şapkayı taktı?',['Sarı','Kırmızı','Mavi'],2,['Sarıyı Gül taktı. Bir şapkayı iki kişi takamaz.','Hasan’ın kırmızıyı takmadığı yazıyor. Geriye ne kaldı?'],'Evet: sarı gitti, kırmızı değil, mavi kaldı.')),
P(A1,'Önce, sonra ve “hemen”',[
 a('“Ece, Can’dan önce geldi.” Sırada Ece önde, Can arkada. Ama **aralarında biri olabilir**.',yan(['Ece','Can','?'],['Ece','?','Can'],['?','Ece','Can'],alt='üçü de ipucuna uyar')),
 a('“Ece, Can’dan **hemen** önce geldi.” Şimdi arada kimse yok. “Hemen” sözü ikisini **bitiştirir**.'),
 a('Aynı işi yapan başka sözler de var: **ertesi gün, peş peşe, art arda**. Hepsi “arada boşluk yok” der.'),
 a('“**Yan yana**” da bitiştirir. Ama kimin önde olduğunu **söylemez**: Ece Can da olur, Can Ece de.'),
 a('Dikkat: Cümlede ilk yazılan ad, sırada ilk demek değildir.'),
 b('Birlikte: “Gül, Fuat’ın hemen arkasında.”','Kim arkada? Gül','Demek ki önde Fuat var','Sıra: Fuat, Gül')],
 q('“Nur, Kaan’dan hemen sonra geldi.” İlk gelenden başlayınca sıra nasıldır?',['Nur, Kaan','Kaan, başka biri, Nur','Kaan, Nur'],2,['Cümlede Nur önce yazılmış ama “sonra geldi” deniyor.','“Hemen” sözü araya kimseyi sokmaz.'],'Evet: önce Kaan, bitişiğinde Nur.'),
 [a('Kapıda durduğunu düşün. Kaan girdi. Kapı kapanmadan Nur girdi. Arada kimse girmedi.',yan([('Kaan',B1),('Nur',B2)],no=['önce','hemen sonra'],w=90))],
 q('“Tolga, Sevgi’nin hemen önünde bekliyor.” Önden arkaya sıra nasıldır?',['Tolga, Sevgi','Sevgi, Tolga','Tolga, başka biri, Sevgi'],0,['Öndeki Tolga. Cümleyi bir daha oku.','“Hemen” sözü araya kimseyi sokmaz.'],'Evet: önde Tolga, bitişiğinde Sevgi.')),
P(A1,'Sağında, solunda, arasında',[
 a('Kâğıtta **sol**, yazıya başladığın yandır. **Sağ**, satırın bittiği yandır.',yan(['','','','',''],uc=('sol','sağ'))),
 a('“Ada, Berk’in solunda.” Sol yanda **herhangi** bir yerde olabilir. “**Hemen** solunda” derse bitişiktir.'),
 a('**Uç**, ilk ya da son kutudur. Beş kutuda uçlar 1 ve 5’tir. **Tam orta** ise 3’tür: iki yanında ikişer kutu kalır.'),
 a('“Ada ile Berk’in arasında **tam iki** kişi var.” Aradaki iki kutuyu say.',yan([('Ada',B1),'?','?',('Berk',B1),''])),
 a('Ada 1’de, Berk 4’te oldu. İki kişi varsa yer farkı **3** olur. Aradakilere Berk’in kendi yeri de eklenir.'),
 b('Ada başka nerede olabilir? Beş kutu var.','Ada 1 → Berk 4','Ada 2 → Berk 5','Ada 3 → Berk 6: kutu yok')],
 q('Beş kutu yan yana. Lale 1. kutuda. Lale ile sağındaki Mert’in arasında tam bir kişi var. Mert kaçıncı kutudadır?',['3','2','4'],0,['2. kutu hemen yanı. Araya bir kişi girmeli.','1 ile 4 arasında iki kişi olur: 2 ve 3.'],'Evet: arada yalnız 2 var, Mert 3’te.'),
 [a('Parmağını Lale’nin üstüne koy. Bir kutu **atla**, sonrakine bas. Atladığın kutu aradaki kişidir.',yan([('Lale',B1),'atla',('Mert',B1),'','']))],
 q('Altı kutu yan yana. Okan 2. kutuda. Okan ile sağındaki Sena’nın arasında tam iki kişi var. Sena kaçıncı kutudadır?',['4','5','3'],1,['2 ile 4 arasında tek kişi olur: 3.','3. kutu hemen yanı. Araya iki kişi girmeli.'],'Evet: arada 3 ve 4 var, Sena 5’te.')),
P(A1,'Olumsuz bilgi de bilgidir',[
 a('“Ali çay içmedi.” Ne içtiğini bilmiyoruz. Ama bir seçenek **elendi**. Elenen her seçenek seni cevaba yaklaştırır.'),
 a('“**Ne** çay **ne** süt içti.” Bu söz **ikisini birden** eler.'),
 a('Sık çıkan başka sözler:',tablo([['ya çay ya süt','ikisinden biri'],['yalnız çay','çay, başka yok'],['en az iki','2 ya da daha çok'],['en çok iki','2 ya da daha az']],w=(130,150))),
 b('Birlikte: çay, süt, ayran, su. “Ali ne çay ne su içti. Süt de içmedi.”','çay ✗','su ✗','süt ✗','kalan: ayran'),
 a('Maç sorularında da işe yarar. Beraberlik yoksa her maçı biri kazanır. “Ali, Can’ı yenemedi.” demek “**Can, Ali’yi yendi.**” demektir.')],
 q('Kalemler kırmızı, mavi, sarı ve yeşil. “Buse’nin kalemi ne kırmızı ne yeşil. Mavi de değil.” Kalem ne renktir?',['Mavi','Yeşil','Sarı'],2,['Mavi olmadığı ikinci cümlede yazıyor.','“Ne kırmızı ne yeşil” ikisini birden eler.'],'Evet: üç renk elendi, sarı kaldı.'),
 [a('Dört rengi yaz, elenenlerin üstüne çarpı koy.',yan(['kırmızı ✗','yeşil ✗','mavi ✗',('sarı',B3)],no=False)),
  a('Kimse “sarı” demedi. Ama başka seçenek kalmadı.')],
 q('Günler pazartesi, salı, çarşamba, perşembe. “İlker ne salı ne perşembe geldi. Pazartesi de gelmedi.” İlker hangi gün geldi?',['Salı','Çarşamba','Pazartesi'],1,['“Ne salı ne perşembe” ikisini birden eler.','Pazartesi gelmediği ikinci cümlede yazıyor.'],'Evet: üç gün elendi, çarşamba kaldı.')),
P(A2,'Önce kutuları çiz',[
 a('İpuçlarını aklında tutmaya çalışma. Üçüncü ipucunda ilkini unutursun. Kâğıt senin yerine tutsun.'),
 a('Kaç yer varsa o kadar **kutu** çiz, altına numara yaz. Dört kişilik sıra için dört kutu yeter.',yan(['','','',''])),
 a('İpuçları şunlar.',par(['Sırada Emel, Fuat, Gonca, Halil var.','Emel, Fuat’tan önce.','Gonca üçüncü.','Halil birinci.'])),
 a('İlk ipucu Emel ile Fuat’ı anlatıyor ama yerlerini vermiyor. Beklesin. Önce **tek yere yazılabilen** ipucunu al. Buna **kesin bilgi** diyelim.'),
 a('Kesin bilgiler: Gonca 3, Halil 1.',yan([('Halil',B1),'',('Gonca',B1),''])),
 b('Şimdi bekleyen ipucuna dön.','Boş kutular: 2 ve 4','Emel, Fuat’tan önce','Emel 2, Fuat 4'),
 a('İpuçlarını yazılış sırasıyla kullanmak zorunda değilsin. Kesin olandan başla, genel olanı sona bırak.')],
 q('Kutuya **ilk** hangi ipucunu yazarsın?',['Suna, Tarık’tan önce.','Veli ikinci.','Pelin sonuncu değil.'],1,['Suna’nın hangi kutuda olduğu belli değil. Beklesin.','Pelin’in nerede olmadığını söylüyor, nerede olduğunu değil. Beklesin.'],'Evet: Veli’nin tek yeri var, 2. kutu.'),
 [a('Kalemi eline al ve ipucunu yazmayı dene. Kalem hangi kutuya gideceğini **biliyorsa** ipucu kesindir.'),
  b('Deneyelim.','Suna: 1 mi, 2 mi, 3 mü? Kalem duruyor','Veli: 2. kalem gidiyor')],
 q('Kutuya **ilk** hangi ipucunu yazarsın?',['Deniz, Aras’ın solunda.','Bora ortalarda bir yerde.','Ceyda en sağda.'],2,['Solda birden çok kutu olabilir. Deniz’in yeri belli değil.','“Ortalarda” tek bir kutuyu göstermez.'],'Evet: en sağ tek kutudur.')),
P(A2,'“Hemen” varsa ikisini yapıştır',[
 a('Beş gün, beş iş var. İpucu: “Cam silme, süpürmenin **hemen ertesi günü**.” Bu iki işi tek parça gibi düşün.',yan([('süpürme',B2),('cam',B2)],no=False,w=80,alt='ikisi birlikte taşınır')),
 a('Buna **çift** diyelim. Çiftin sırasını cümleden oku: cam sonra gelir, demek ki süpürme önde.'),
 a('Bir ipucu daha: “Ütü çarşamba günü.” Kutuların altında günlerin kısaltması var: Pt pazartesi, Ça çarşamba. Çift, **yan yana iki boş kutu** ister.',yan(['','',('ütü',B1),'',''],no=['Pt','Sa','Ça','Pe','Cu'])),
 b('Çifti sırayla her yere oturtmayı dene.','Pt ve Sa: ikisi de boş, olur','Sa ve Ça: çarşamba dolu, olmaz','Ça ve Pe: çarşamba dolu, olmaz','Pe ve Cu: ikisi de boş, olur'),
 a('İki yer kaldı. Üçüncü ipucu: “Süpürme pazartesi değil.” Öyleyse çift perşembe ile cumaya gider.',yan(['','',('ütü',B1),('süp.',B2),('cam',B2)],no=['Pt','Sa','Ça','Pe','Cu'],alt='süp. = süpürme')),
 a('Çiftin her yerini denemeden karar verme. İlk sığdığı yer doğru yer olmayabilir.')],
 q('Dört kutu var, ikincisi dolu. Yapışık bir çift hangi kutulara girer?',['1 ve 3','3 ve 4','1 ve 2'],1,['1 ile 3 bitişik değil, aralarında dolu kutu var.','2. kutu dolu. Çift iki boş kutu ister.'],'Evet: yan yana boş olan tek yer orası.'),
 [a('İki kişilik bir koltuk düşün. Odaya koyman için yan yana iki boş yer gerekir. Tek boş yere sığmaz.',yan(['',('dolu',B1),'','']))],
 q('Beş kutu var, birincisi ve dördüncüsü dolu. Yapışık bir çift hangi kutulara girer?',['2 ve 3','4 ve 5','3 ve 5'],0,['4. kutu dolu. Çift iki boş kutu ister.','3 ile 5 bitişik değil, aralarında dolu kutu var.'],'Evet: 2 ve 3 yan yana, ikisi de boş.')),
P(A2,'İlk tam sıralama sorun',[
 a('Öğrendiklerini birleştirelim. Beş kişi sırayla sunum yapacak.',par(['Asya, Burak, Ceren, Dilek, Engin','Burak, Asya’dan hemen sonra.','Ceren üçüncü.','Dilek sonuncu.'])),
 a('**1. iş:** Kutuları çiz, kesinleri yaz. Ceren 3, Dilek 5.',yan(['','',('Ceren',B1),'',('Dilek',B1)])),
 b('**2. iş:** Çifti kur. “Burak, Asya’dan hemen sonra.”','Önde Asya, arkada Burak','Yan yana boş yer: 1 ve 2','Asya 1, Burak 2'),
 a('**3. iş:** Kalan kişiyi kalan kutuya yaz. Engin 4.',yan([('Asya',B2),('Burak',B2),('Ceren',B1),('Engin',B3),('Dilek',B1)])),
 b('**4. iş:** İpuçlarını baştan oku, denetle.','Burak, Asya’nın hemen ardında: tamam','Ceren üçüncü: tamam','Dilek sonuncu: tamam'),
 a('Engin için hiç ipucu yoktu. O, **boş kalan yerden** bulundu. Adı ipuçlarında geçmeyeni sona bırak.')],
 q('Üçüncü sırada kim var?',['Hale','Gökhan','Filiz'],1,['Hale çiftin önündeki. Çift hangi iki kutuya sığar?','Filiz’in yeri kesin: dördüncü.'],'Evet: İrem, Hale, Gökhan, Filiz.',par(['Filiz, Gökhan, Hale, İrem sırada.','Gökhan, Hale’den hemen sonra.','Filiz dördüncü.','İrem birinci.'])),
 [a('Kesinleri yazınca iki boş kutu kalıyor, yan yana. Çift tam oraya oturur.',yan([('İrem',B1),'','',('Filiz',B1)])),
  a('Çiftte kim önde? “Gökhan, Hale’den **sonra**.” Önde Hale var.')],
 q('İkinci sırada kim var?',['Kübra','Metin','Levent'],2,['Kübra çiftin arkasındaki. Çift 2 ve 3’e oturuyor.','Metin’in ikinci olmadığı yazıyor.'],'Evet: Jale, Levent, Kübra, Metin.',par(['Jale, Kübra, Levent, Metin sırada.','Levent, Kübra’dan hemen önce.','Jale birinci.','Metin ikinci değil.']))),
P(A2,'Katlar, raflar, gözler',[
 a('Ev ve raf sorularında kutuları **üst üste** çiz. En alttaki 1. kattır.',dik(['','','',''])),
 a('Dört aile var: Kaya, Polat, Tekin, Uslu. “Uslu 2. katta.” “Kaya, Polat’ın **hemen üstünde**.”'),
 b('Birlikte dizelim.','Kesin: Uslu 2','Çift: altta Polat, üstte Kaya','Yan yana boş iki kat: 3 ve 4','Polat 3, Kaya 4, kalan Tekin 1'),
 a('Bitmiş hâli bu. Altını üstünü cümleden denetle.',dik([('Tekin',B3),('Uslu',B1),('Polat',B2),('Kaya',B2)])),
 a('Bazı dolaplarda her rafta **sol** ve **sağ** iki göz olur. “Tabak, çatalın hemen altında.” derse ikisi **aynı yandadır**, komşu raflardadır.',S(100,R(90,8,70,36,BY,0),R(160,8,70,36,B2,0),R(90,44,70,36,BY,0),R(160,44,70,36,B2,0),T(195,31,'çatal',14),T(195,67,'tabak',14),T(82,31,'üst raf',13,a='end'),T(82,67,'alt raf',13,a='end'),T(125,96,'sol',13),T(195,96,'sağ',13)))],
 q('Üç katta Arda, Berna, Cem oturuyor. Berna, Arda’nın hemen üstünde. Arda en altta değil. En altta kim var?',['Berna','Arda','Cem'],2,['Berna, Arda’nın üstünde. Altında biri varsa en altta olamaz.','Arda’nın en altta olmadığı yazıyor.'],'Evet: Arda 2, Berna 3, en alta Cem kalır.'),
 [a('Çifti iki yere oturtmayı dene. Altta 1 ve 2 olursa Arda en alta düşer, yasak. Öyleyse 2 ve 3.',dik(['?',('Arda',B2),('Berna',B2)]))],
 q('Dört kutu üst üste. Sarı en üstte, kırmızı en altta. Mavi, yeşilin hemen altında. Alttan ikinci kutu hangisidir?',['Yeşil','Mavi','Kırmızı'],1,['Yeşil, mavinin üstünde. İkisi 2 ve 3’e oturuyor.','Kırmızının yeri kesin: en alt, yani birinci.'],'Evet: kırmızı, mavi, yeşil, sarı.')),
P(A2,'Büyük, küçük: zincir kurmak',[
 a('Yer numarası yoksa kutu çizemezsin. “Selim, Nuri’den büyük. Nuri, Ömer’den büyük.” O zaman **zincir** çiz. Ok büyükten küçüğe gitsin.',S(56,ku(52,28,'Selim'),okc(92,28,120,28),ku(160,28,'Nuri'),okc(200,28,228,28),ku(268,28,'Ömer'))),
 a('Selim ile Ömer’i kimse karşılaştırmadı. Ama okları izleyerek Selim’den Ömer’e **gidebiliyorsun**. Demek ki Selim, Ömer’den büyük.'),
 a('Yeni ipucu: “Pınar da Ömer’den büyük.” Pınar ikinci bir kol açar.',S(118,ku(52,28,'Selim'),okc(92,28,120,28),ku(160,28,'Nuri'),okc(200,34,232,50),ku(268,60,'Ömer'),ku(160,94,'Pınar',B2),okc(200,86,232,70))),
 a('Pınar ile Nuri hangisi büyük? Birinden ötekine ok yolu **yok**. Bu bilgilerle **karşılaştırılamaz**.'),
 b('“Küçük” sözü yönü karıştırır. Hepsini “büyük”e çevir.','“Ömer, Nuri’den küçük.”','aynı şey: “Nuri, Ömer’den büyük.”','ok: Nuri → Ömer')],
 q('Ceviz erikten pahalı. Erik kirazdan pahalı. Hangisi kesindir?',['Kiraz cevizden pahalıdır.','Ceviz kirazdan pahalıdır.','Erik en pahalısıdır.'],1,['Okları çiz: ceviz, erik, kiraz. Pahalıdan ucuza gidiyor.','Cevizin erikten pahalı olduğu ilk cümlede yazıyor.'],'Evet: ceviz → erik → kiraz, yol var.'),
 [a('Merdiven düşün. Ceviz en üst basamakta, erik ortada, kiraz altta. Üsttekiyle alttaki de karşılaştırılmış olur.',dik([('kiraz',B1),('erik',B1),('ceviz',B1)],ad='basamak'))],
 q('Yeşil ip maviden uzun. Sarı ip maviden uzun. Hangi ikisi karşılaştırılamaz?',['Yeşil ile mavi','Sarı ile mavi','Yeşil ile sarı'],2,['Bu ilk cümlede yazıyor: yeşil daha uzun.','Bu ikinci cümlede yazıyor: sarı daha uzun.'],'Evet: ikisi de maviden uzun ama aralarında ok yolu yok.')),
P(A3,'Kim ne aldı? Tablo kur',[
 a('Bazı sorularda sıra yoktur. “Kim hangi yiyeceği aldı?” gibi iki şey eşlenir. Bunun en rahat yolu **tablodur**.'),
 a('**Kişileri** alt alta yaz, **yiyecekleri** üste yan yana yaz. Arada kutular oluşur.',izgara(['simit','poğaça','börek'],['Ada','Beren','Cihan'],['...','...','...'])),
 a('Yana giden kutu dizisine **satır**, aşağı inene **sütun** denir. Ada’nın satırı en üsttedir. Böreğin sütunu en sağdadır.'),
 a('Her kutu bir sorudur. Ada satırı ile simit sütununun buluştuğu kutu “**Ada simit aldı mı?**” diye sorar.'),
 a('Evet ise **artı**, hayır ise **eksi** koy. Bilmiyorsan boş bırak.'),
 b('İpuçlarını işleyelim.','“Ada simit almadı.” Ada satırı, simit: −','“Beren börek aldı.” Beren satırı, börek: +'),
 a('Tablo şimdi böyle.',izgara(['simit','poğaça','börek'],['Ada','Beren','Cihan'],['_..','..*','...']))],
 q('“Cihan poğaça almadı.” ipucunu tabloya nasıl işlersin?',['Cihan satırında poğaçaya eksi','Cihan satırının tamamına eksi','Cihan satırında poğaçaya artı'],0,['Yalnız poğaça elendi. Öbür yiyecekler hâlâ olabilir.','Artı “aldı” demektir. Cümle “almadı” diyor.'],'Evet: tek kutu, o da eksi.'),
 [a('Bir parmağını Cihan’dan sağa, öbürünü poğaçadan aşağı yürüt. Buluştukları kutu aradığın yerdir. “Almadı” dediği için eksi.',izgara(['simit','poğaça','börek'],['Ada','Beren','Cihan'],['...','...','._.']))],
 q('“Sevda gitar çalıyor.” ipucunu tabloya nasıl işlersin?',['Gitar sütununun tamamına artı','Sevda satırında gitara eksi','Sevda satırında gitara artı'],2,['Yalnız Sevda’nın çaldığını biliyoruz, herkesin değil.','Eksi “çalmıyor” demektir. Cümle “çalıyor” diyor.'],'Evet: tek kutu, o da artı.')),
P(A3,'Artı koyunca satırı ve sütunu kapat',[
 a('Soru “**herkes farklı bir yiyecek aldı**” diyorsa bir artı sana çok şey kazandırır. Beren börek aldı.',izgara(['simit','poğaça','börek'],['Ada','Beren','Cihan'],['-..','..*','...'])),
 a('Beren tek yiyecek aldı. Öyleyse simit ve poğaça almadı: Beren’in **satırına** eksi koy.'),
 a('Böreği Beren aldı. Öyleyse Ada ve Cihan börek almadı: böreğin **sütununa** da eksi koy.',izgara(['simit','poğaça','börek'],['Ada','Beren','Cihan'],['-._','__+','.._'],'sarılar yeni eksiler')),
 b('Şimdi tek boş kutusu kalan satırı ara.','Ada: simit −, börek −','geriye poğaça kaldı: artı','poğaça sütununu da kapat','Cihan’a simit kalır: artı'),
 a('Tablo doldu.',izgara(['simit','poğaça','börek'],['Ada','Beren','Cihan'],['-*-','--+','*--'])),
 a('En sık unutulan iş **sütunu** kapatmaktır. Unutursan aynı böreği iki kişiye verirsin.'),
 a('Ama soru “herkes farklı” **demiyorsa** sütunu kapatma. O zaman iki kişi aynı şeyi almış olabilir.')],
 q('Elma, nar, muz üç kişiye birer tane verildi. Fulya nar aldı. Gürkan elma almadı. İnci ne aldı?',['Nar','Elma','Muz'],1,['Narı Fulya aldı, nar sütunu kapandı.','Önce Gürkan’a bak: nar gitti, elma değil. Muz ona kaldı.'],'Evet: Gürkan muz, İnci’ye elma kaldı.'),
 [a('Tabloda Gürkan’ın satırına bak. İki eksi var, tek boş kutu muz.',izgara(['elma','nar','muz'],['Fulya','Gürkan','İnci'],['-+-','--.','.-.'])),
  a('Muz Gürkan’a gidince İnci’nin satırında yalnız elma kalır.')],
 q('Koşu, yüzme, güreş: Üç kişi farklı sporlar yapıyor. Naz yüzüyor. Ozan koşmuyor. Pınar hangi sporu yapıyor?',['Koşu','Güreş','Yüzme'],0,['Önce Ozan’a bak: yüzme gitti, koşu değil. Güreş ona kaldı.','Yüzmeyi Naz yapıyor, sütun kapandı.'],'Evet: Ozan güreş, Pınar’a koşu kaldı.')),
P(A3,'Dörtlü tablo: baştan sona',[
 a('Sınavda tablo çoğu zaman dörtlü olur. İş aynı, yalnız birkaç eksi fazla.',par(['Lale, Murat, Nihan, Orkun birer ürün satıyor.','Ürünler: bal, peynir, zeytin, yumurta. Hepsi farklı.','Lale bal satıyor.','Murat ne peynir ne yumurta satıyor.','Nihan peynir satmıyor.'])),
 a('Kesin bilgi: Lale, bal. Artıyı koy, satırı ve sütunu kapat.',izgara(['bal','peynir','zeytin','yum.'],['Lale','Murat','Nihan','Orkun'],['*___','_...','_...','_...'],'yum. = yumurta')),
 a('Murat’ta peynir ve yumurta eksi. Tek boş kutu kaldı: **zeytin**. Artı koy, zeytin sütununu kapat.',izgara(['bal','peynir','zeytin','yum.'],['Lale','Murat','Nihan','Orkun'],['+---','-_*_','-._.','-._.'])),
 b('Sıra Nihan’da.','bal −, zeytin −','peynir − (ipucu)','kalan: yumurta +','Orkun’a son ürün kalır: peynir'),
 a('Bitmiş tablo. Her satırda ve her sütunda **tek artı** var. Yoksa bir yerde yanlış vardır.',izgara(['bal','peynir','zeytin','yum.'],['Lale','Murat','Nihan','Orkun'],['+---','--+-','---*','-*--']))],
 q('Herkesin mesleği farklı. Umay’ın mesleği nedir?',['Berber','Doktor','Aşçı'],2,['Turan’a bak: çiftçi ve doktor gitti, aşçı değil. Berberlik ona kaldı.','Sibel’e bak: aşçı ve berber değil, çiftçilik gitti. Doktorluk ona kaldı.'],'Evet: Rıza çiftçi, Sibel doktor, Turan berber.',par(['Rıza, Sibel, Turan, Umay','aşçı, berber, çiftçi, doktor','Rıza çiftçi.','Sibel ne aşçı ne berber.','Turan aşçı değil.'])),
 [b('Sırayla doldur, her artıdan sonra sütunu kapat.','Rıza: çiftçi +','Sibel: çiftçi, aşçı, berber − → doktor +','Turan: çiftçi, doktor, aşçı − → berber +'),
  a('Son satıra tek kutu kaldı. Ona bakmadan önce üçünü bitirmen gerekiyordu.',izgara(['aşçı','berber','çiftçi','doktor'],['Rıza','Sibel','Turan','Umay'],['--+-','---+','-+--','.---']))],
 q('Herkesin çantası farklı renkte. Didem’in çantası ne renktir?',['Yeşil','Beyaz','Siyah'],0,['Ceyhun’a bak: mor ve siyah gitti, yeşil değil. Beyaz ona kaldı.','Bilal’e bak: yeşil ve beyaz değil, mor gitti. Siyah ona kaldı.'],'Evet: Arzu mor, Bilal siyah, Ceyhun beyaz.',par(['Arzu, Bilal, Ceyhun, Didem','beyaz, siyah, mor, yeşil','Arzu’nun çantası mor.','Bilal’in çantası ne yeşil ne beyaz.','Ceyhun’un çantası yeşil değil.']))),
P(A4,'Kesin mi, olabilir mi, olamaz mı?',[
 a('Bazen ipuçları tek bir sıra bırakmaz. Bu bir yanlışlık değil. Sorunun kendisi böyledir.'),
 a('Üç kişi kuyrukta: Ayla, Bekir, Canan. Tek ipucu: “Ayla, Bekir’den önce.” Uyan bütün sıralar bunlar.',yan(['Ayla','Bekir','Canan'],['Ayla','Canan','Bekir'],['Canan','Ayla','Bekir'])),
 a('**Kesin doğru**, sıraların **hepsinde** doğru olandır. “Ayla sonuncu değil.” Üçünde de öyle: kesin.'),
 a('**Olabilir**, en az **birinde** doğru olandır. “Canan sonuncu.” İlk sırada öyle: olabilir.'),
 a('**Olamaz** ya da **kesinlikle yanlış**, **hiçbirinde** doğru olmayandır. “Ayla üçüncü.” Hiçbirinde yok: olamaz.'),
 b('Tuzak: “Ayla birincidir.” kesin mi?','1. sıra: Ayla birinci','2. sıra: Ayla birinci','3. sıra: Canan birinci, bozuldu','kesin değil, yalnız olabilir'),
 a('Demek ki bir sözün kesin olmadığını göstermek için **tek bir** ters sıra yeter.')],
 q('Aynı üç sıraya bak. “Canan ikincidir.” sözü için ne denir?',['Kesin doğrudur.','Olabilir.','Olamaz.'],1,['Birinci sırada Canan üçüncü. Hepsinde doğru değil.','İkinci sırada Canan gerçekten ikinci. En az birinde doğru.'],'Evet: birinde doğru, ötekilerde değil.',yan(['Ayla','Bekir','Canan'],['Ayla','Canan','Bekir'],['Canan','Ayla','Bekir'])),
 [b('Sözü üç sıraya da sor, say.','1. sıra: hayır','2. sıra: evet','3. sıra: hayır','1 evet var: olabilir'),
  a('Üç evet olsaydı kesin, hiç evet olmasaydı olamaz derdik.')],
 q('Aynı üç sıraya bak. “Bekir birincidir.” sözü için ne denir?',['Olabilir.','Kesin doğrudur.','Olamaz.'],2,['Olabilir demek için en az bir sıra göstermelisin. Bekir hiç birinci mi?','Kesin için üçünde de doğru olmalı. Birinci kutulara bak.'],'Evet: üç sıranın hiçbirinde Bekir birinci değil.',yan(['Ayla','Bekir','Canan'],['Ayla','Canan','Bekir'],['Canan','Ayla','Bekir']))),
P(A4,'Tıkanınca iki yol aç',[
 a('Bir parça iki yere de sığıyorsa tahmin etme. İki sıra çiz, **ikisini de** sonuna kadar götür.'),
 a('Beş gün, beş iş. Ütü çarşamba. Süpürme ile cam bir çift.',yan(('1. yol',[('süp.',B2),('cam',B2),('ütü',B1),'','']),('2. yol',['','',('ütü',B1),('süp.',B2),('cam',B2)]),no=['Pt','Sa','Ça','Pe','Cu'])),
 a('Yeni ipucu: “Alışveriş, camdan **sonra**.” Bunu iki yola da sor.'),
 b('Hangi yol dayanır?','1. yol: camdan sonra perşembe ve cuma boş, olur','2. yol: camdan sonra gün yok, olmaz ✗','2. yol elendi'),
 a('Yalnız 1. yol kaldı. Ama perşembe mi alışveriş, cuma mı, belli değil. Beşinci iş yemek de oraya gelecek.',yan([('süp.',B2),('cam',B2),('ütü',B1),('alışv.',B3),('yemek',B3)],[('süp.',B2),('cam',B2),('ütü',B1),('yemek',B3),('alışv.',B3)],no=['Pt','Sa','Ça','Pe','Cu'],alt='süp. = süpürme · alışv. = alışveriş')),
 a('Kalan sıralarda **ortak** olan kesindir: süpürme, cam ve ütünün günleri. **Değişen** kesin değildir: alışveriş ve yemek.')],
 q('Kurallara uyan yalnız bu iki sıra kaldı. Hangisi kesindir?',['Alp ikincidir.','Sude birincidir.','Baha üçüncüdür.'],1,['2. yolda Alp üçüncü. İki yolda ortak değil.','2. yolda Baha ikinci. İki yolda ortak değil.'],'Evet: iki yolda da birinci kutuda Sude var.',yan(('1. yol',['Sude','Alp','Baha','Cenk']),('2. yol',['Sude','Baha','Alp','Cenk']))),
 [a('İki sırayı üst üste koy, ışığa tut. **Aynı yerde aynı ad** görünen kutular kesindir. Üst üste binmeyenler kesin değildir.',yan([('Sude',B3),'?','?',('Cenk',B3)]))],
 q('Kurallara uyan yalnız bu iki sıra kaldı. Hangisi kesindir?',['Mavi birincidir.','Yeşil üçüncüdür.','Sarı ikincidir.'],2,['2. yolda birinci yeşil. İki yolda ortak değil.','2. yolda yeşil birinci. İki yolda ortak değil.'],'Evet: iki yolda da ikinci kutu sarı.',yan(('1. yol',['mavi','sarı','yeşil','mor']),('2. yol',['yeşil','sarı','mavi','mor'])))),
P(A4,'Şıkları kurala vur',[
 a('“Hangi sıra kurallara **uyar**?” sorusunda kendin sıra kurma. Hazır sıralar şıklarda duruyor. Kuralı al, uymayanı çiz.'),
 a('İki kural ve üç sıra var.',par(['Kural: Fırına, kasaptan önce gidilecek.','Kural: Manav ne ilk ne son durak.',('1','manav, fırın, kasap'),('2','fırın, manav, kasap'),('3','kasap, manav, fırın')])),
 b('**İlk kural:** fırın, kasaptan önce.','1: fırın önce, kalır','2: fırın önce, kalır','3: kasap önce, ✗'),
 b('**İkinci kural:** manav ne ilk ne son.','1: manav ilk, ✗','2: manav ortada, kalır','cevap: fırın, manav, kasap'),
 a('1 numara ilk kurala uyuyordu. Orada durup seçseydin yanılırdın. **Bütün** kuralları bitirmeden seçme.'),
 a('Bir de şu soru var: “Hangi bilgi eklenirse sıra **tek** kalır?” Her şıktaki bilgiyi sırayla ekle, kaç sıra kaldığını say. **Bir** kalan cevaptır.')],
 q('Hangi sıra kurallara uyar?',['un, süt, yumurta','süt, yumurta, un','süt, un, yumurta'],2,['Un, sütten önce yazılmış. İlk kurala uymuyor.','İlk kurala uyuyor ama yumurta sonda değil.'],'Evet: süt undan önce, yumurta sonda.',par(['Kural: Süt, undan önce konur.','Kural: Yumurta en son konur.'])),
 [a('Kuralı bir elek gibi düşün. Üç sırayı ilk elekten geçir. Kalanı ikinci elekten geçir. En son elekte kalan cevaptır.'),
  b('Elekler:','süt undan önce: iki sıra kaldı','yumurta sonda: tek sıra kaldı')],
 q('Hangi sıra kurallara uyar?',['kale, göl, müze','müze, göl, kale','göl, müze, kale'],0,['Müze, kaleden önce yazılmış. İlk kurala uymuyor.','Göl ilk durak olmuş. İkinci kurala uymuyor.'],'Evet: kale müzeden önce, göl ortada.',par(['Kural: Kaleye, müzeden önce gidilir.','Kural: Göl ilk durak değildir.']))),
P(A4,'Gruplara ayırmak',[
 a('Bazı sorularda kişiler sıraya değil **gruplara** ayrılır: masalar, çadırlar, takımlar. Her grup için yer sayısı kadar kutu çiz.'),
 a('Beş kişi var: Ela, Fikri, Gaye, Hakan, Işıl. Büyük masa üç, küçük masa iki kişilik.',yan(('büyük',['','','']),('küçük',['','']),no=False)),
 a('İki kural: “Ela ile Fikri **aynı** masada.” “Gaye ile Hakan **ayrı** masalarda.”'),
 b('Ela ile Fikri küçük masada olsun.','küçük masa doldu','Gaye ile Hakan büyük masada buluşur','ama ayrı olmalılar ✗'),
 b('Öyleyse büyük masadalar.','büyük: Ela, Fikri, bir yer kaldı','o yere Gaye ya da Hakan gelir','küçük: öteki ve Işıl'),
 a('Gaye ile Hakan’ın yeri değişebilir. Ama Işıl’ın yeri **kesin**: küçük masa.',yan(('büyük',[('Ela',B2),('Fikri',B2),'G/H']),('küçük',['G/H',('Işıl',B3)]),no=False,alt='G/H: Gaye ya da Hakan')),
 a('Akılda kalsın: **ayrı** olan iki kişi her gruptan **birer yer** alır. Yerleri sayarken onları düş.')],
 q('Nil, Oya, Pars, Rana ikişer kişilik iki odada. Nil ile Pars aynı odada. Oya kiminledir?',['Nil','Rana','Pars'],1,['Nil’in odası Pars ile doldu.','Pars’ın odası Nil ile doldu.'],'Evet: bir oda doldu, öbürüne Oya ile Rana kaldı.'),
 [a('Odaları çiz, dolanı kapat.',yan(('1. oda',[('Nil',B2),('Pars',B2)]),('2. oda',['?','?']),no=False)),
  a('Adı yazılmayan iki kişi ikinci odaya kalır.')],
 q('Sude, Tan, Ufuk, Vera ikişer kişilik iki çadırda. Tan ile Sude ayrı. Tan ile Ufuk da ayrı. Tan kiminledir?',['Sude','Ufuk','Vera'],2,['Tan ile Sude’nin ayrı olduğu yazıyor.','Tan ile Ufuk’un ayrı olduğu yazıyor.'],'Evet: iki kişi elendi, Vera kaldı.')),
P(A5,'“-se, -sa” kuralı tek yönlüdür',[
 a('Kural: “Yağmur yağarsa maç iptal edilir.” Bunu bir okla yaz. Ok, **nedenden sonuca** gider.',S(56,ku(80,28,'yağmur',B1,100),okc(134,28,184,28),ku(240,28,'maç iptal',B2,100))),
 a('Yağmur yağdı. Maç ne oldu? İptal. Ok yönünde gidersen sonuç **kesindir**.'),
 a('Şimdi tersinden: Maç iptal edildi. Yağmur mu yağdı? **Kesin değil.** Belki hakem gelmedi, belki saha bozuldu. Kural bunlardan söz etmiyor.'),
 a('Yağmur yağmadı. Maç yapıldı mı? Yine **kesin değil.** Başka bir nedenle iptal edilmiş olabilir.'),
 b('Demek ki oku ters çevirme.','yağmur var → iptal: kesin','iptal → yağmur var: kesin değil','yağmur yok → maç var: kesin değil'),
 a('Çok düşülen tuzak budur. Kural bir nedeni söyler, “**tek neden bu**” demez.')],
 q('Kural: “Zil çalarsa herkes sınıfa girer.” Şu an herkes sınıfta. Ne söylenir?',['Zil kesin çalmıştır.','Zilin çaldığı kesin değildir.','Zil kesin çalmamıştır.'],1,['Oku ters çevirmek bu. Öğretmen çağırdığı için de girmiş olabilirler.','Çalmış da olabilir. Elimizde bunu söyleyen bilgi yok.'],'Evet: sınıfa başka nedenle de girilmiş olabilir.'),
 [a('Tek yönlü bir sokak düşün. Zilden sınıfa gidilir, sınıftan zile dönülmez.',S(56,ku(80,28,'zil çaldı',B1,100),okc(134,28,184,28),ku(240,28,'sınıftalar',B2,100))),
  a('Başka sokaklar da sınıfa çıkabilir: soğuk hava, bir duyuru, öğretmenin çağırması.')],
 q('Kural: “Kapı açılırsa lamba yanar.” Kapı açılmadı. Lamba için ne söylenir?',['Kesin yanmıyordur.','Kesin yanıyordur.','Yanıp yanmadığı kesin değildir.'],2,['Kural yalnız kapının açılmasını söylüyor. Biri düğmeye de basmış olabilir.','Kapı açılmamış. Lambayı yakan kesin bir bilgi yok.'],'Evet: lamba başka yolla da yanabilir.')),
P(A5,'Kuralın kesin olan öbür yüzü',[
 a('Oku ters çeviremeyiz dedik. Ama kuraldan çıkan **ikinci bir kesin bilgi** daha var.'),
 a('Kural yine aynı: “Yağmur yağarsa maç iptal edilir.” Bu kez maç **iptal edilmedi**, oynandı.'),
 b('Yağmur yağmış olabilir mi?','yağsaydı maç iptal olurdu','ama maç oynandı','demek ki yağmur yağmadı: kesin'),
 a('Kısası: **sonuç yoksa neden de yoktur**.',tablo([['yağmur var','iptal','kesin'],['iptal yok','yağmur yok','kesin'],['iptal','yağmur ?','bilinmez'],['yağmur yok','maç ?','bilinmez']],['bildiğim','bulduğum',''],w=(105,105,90))),
 a('Kural “-se” ile yazılmayabilir. “Kartı olmayan içeri giremez.” aynı kuraldır: kart **yoksa** giriş yok. İçeride birini gördün: kartı **vardır**.'),
 a('Kartı olan herkes içeride midir? Hayır. Kartı vardır ama gelmemiş olabilir.'),
 b('Kurallar **zincir** de olabilir.','su kesilirse motor durur','motor durursa lamba yanar','lamba yanmıyor → motor durmamış','motor durmamış → su kesilmemiş')],
 q('Kural: “Fırın yanarsa baca tüter.” Baca tütmüyor. Ne söylenir?',['Fırın kesin yanmıyordur.','Fırının yandığı kesindir.','Bir şey söylenemez.'],0,['Yansaydı baca tüterdi. Baca tütmüyor.','Söylenir. Fırın yanıyor olsaydı ne görürdük?'],'Evet: sonuç yok, demek ki neden de yok.'),
 [a('“Fırın yanıyor” diye varsay. O zaman baca tütmeli. Pencereden bak: tütmüyor. Varsayımın bozuldu. Demek ki fırın yanmıyor.',S(56,ku(80,28,'fırın yanar',B1,100),okc(134,28,184,28),ku(240,28,'baca tüter',B2,100)))],
 q('Kural: “Adı listede olmayan geziye katılamaz.” Mina geziye katıldı. Ne söylenir?',['Mina’nın adı listede değildir.','Mina’nın adı kesin listededir.','Listedeki herkes geziye katılmıştır.'],1,['Listede olmasaydı katılamazdı. Oysa katılmış.','Kural bunu demiyor. Listede olup gelmeyen de olabilir.'],'Evet: katıldığına göre adı listede.')),
P(A5,'Şifre: kuralı sırayla uygula',[
 a('Şifre sorusunda bir kural verilir. Örnek: “Her harfin yerine alfabede **hemen sonra** geleni yaz.”'),
 a('Alfabemizde 29 harf var. **Ç, Ğ, I ile İ, Ö, Ş, Ü** sık atlanır. Alfabeyi kâğıdın kenarına yaz.',S(92,*[T(20+i*20,28,h,15) for i,h in enumerate('ABCÇDEFGĞHIİJKL')],*[T(20+i*20,62,h,15) for i,h in enumerate('MNOÖPRSŞTUÜVYZ')],T(160,86,'29 harf, soldan sağa',13))),
 b('KEDİ sözcüğünü şifreleyelim.','K → L','E → F','D → E','İ → J','şifre: LFEJ'),
 a('Kural **iki adımlıysa** sıra önemlidir. “Önce tersten yaz, sonra harfleri bir ileri al.”'),
 b('EV sözcüğü:','önce ters: VE','V → Y, E → F','şifre: YF'),
 a('Kuralda “harf sayısı **çift ise**… **tek ise**…” varsa önce harfleri say. Hangi yolu izleyeceğin buna bağlı.'),
 a('Şifreyi **geri çözmek** için son işten başla. Bir ileri alınmışsa bir geri al, ters yazılmışsa yeniden ters çevir.')],
 q('Her harfin yerine hemen sonraki yazılıyor. SU sözcüğünün şifresi nedir?',['TÜ','RT','ŞÜ'],2,['S’den sonra T değil, arada Ş var.','Harfler geriye alınmış. Kural “sonra gelen” diyor.'],'Evet: S → Ş, U → Ü.'),
 [a('Alfabeyi parmağınla izle. S’nin üstünde dur, bir adım sağa git.',yan(['R',('S',B2),('Ş',B3),'T'],no=False,w=44)),
  a('Şimdi U: T, U, Ü. Bir adım sağda Ü var.')],
 q('Her harfin yerine hemen sonraki yazılıyor. ÇAY sözcüğünün şifresi nedir?',['DBZ','ÇBZ','DBY'],0,['İlk harf değişmemiş. Ç’den sonra D gelir.','Son harf değişmemiş. Y’den sonra Z gelir.'],'Evet: Ç → D, A → B, Y → Z.')),
P(A5,'Her adımda durumu yeniden yaz',[
 a('Bazı sorularda bir düzenek adım adım değişir. Aklında tutma. **Her adımdan sonra** son durumu yaz.'),
 a('Üç lamba, iki düğme var. **1. düğme** 1 ve 2 numaralı lambaları değiştirir. **2. düğme** 2 ve 3 numaralı lambaları değiştirir.'),
 a('“**Değiştirir**” demek şu: Yanan söner, sönük olan yanar. Başta hepsi sönük. Önce 1’e, sonra 2’ye basıldı.',lamba([('başta',[0,0,0]),('1’e basıldı',[1,1,0]),('2’ye basıldı',[1,0,1])])),
 a('İkinci basışta 2 numaralı lamba **söndü**. Çünkü yanıyordu. En çok burada yanılınır.'),
 b('Aynı düğmeye iki kez basarsan?','sönük → yanar','yanar → söner','başa döndün'),
 a('Çarklarda da böyledir. Birbirine **değen** iki çark ters döner. Üçüncü çark yeniden ilkinin yönüne döner. Her çarkın üstüne yönünü ok ile yaz.',S(96,*[f"<circle class='{B1 if i%2==0 else B2}' cx='{80+i*80}' cy='44' r='38'/>"+T(80+i*80,40,str(i+1),15)+T(80+i*80,60,['sağa','sola','sağa'][i],13) for i in range(3)]))],
 q('Lambalar sönük. Yalnız 1. düğmeye iki kez basıldı. Hangi lambalar yanar?',['1 ve 2','2 ve 3','Hiçbiri'],2,['Bu, ilk basıştan sonraki durum. Bir basış daha var.','2 ve 3’ü ikinci düğme değiştirir. Ona basılmadı.'],'Evet: ilkinde yandı, ikincisinde söndü.'),
 [a('Çocuk odasının ışığını düşün. Düğmeye bastın yandı. Bir daha bastın söndü. İki basış, başa dönmek demek.',lamba([('başta',[0,0,0]),('1. basış',[1,1,0]),('2. basış',[0,0,0])]))],
 q('Lambalar sönük. Sırayla 1, 2 ve yeniden 1. düğmeye basıldı. Hangi lambalar yanar?',['1 ve 3','2 ve 3','Yalnız 3'],1,['Bu, ilk iki basıştan sonraki durum. Üçüncüsü 1 ve 2’yi değiştirir.','Son basışta 1 söner, 2 ise sönüktü, yanar.'],'Evet: son basışta 1 söndü, 2 yandı.')),
P(A5,'Şema okumak: soru, ok, sonuç',[
 a('**Akış şeması**, karar veren bir yol haritasıdır. En üstteki sorudan başlarsın, cevabına göre oku izlersin.',sema()),
 b('Ezik olmayan büyük bir elmayı götürelim.','Ezik mi? Hayır: sağ ok','Büyük mü? Evet: sol ok','vardığım yer: Kasa'),
 a('Ezik bir elmada “Büyük mü?” sorusuna **hiç uğramazsın**. Ok seni doğruca reçele götürür. Önüne gelmeyen soruyu sorma.'),
 a('Borulu düzeneklerde de yolu parmağınla izle. **Kapalı vana** suyu geçirmez. Vana, borudaki musluktur.'),
 a('Kovaya **tek yol** varsa ve su geldiyse o yoldaki vanaların **hepsi** çalışıyordur. Hepsini açtın, yine gelmediyse yoldakilerden **en az biri** bozuktur.',S(84,ku(40,28,'depo',B1,62),L(71,28,104,28),ku(124,28,'1',B2,40),L(144,28,184,28),ku(204,28,'2',B2,40),L(224,28,252,28),ku(284,28,'kova',B3,62),T(160,70,'su geldi: 1 de 2 de çalışıyor',13)))],
 q('Şemaya göre ezik ve büyük bir elma nereye gider?',['Kasa','Reçel','Torba'],1,['“Büyük mü?” sorusuna gelmeden yol ayrıldı. En üstten başla.','Ezik mi? Evet. Hangi ok “evet” yazıyor?'],'Evet: ilk soruda yol bitti.',sema()),
 [b('Her soruda dur, cevabı söyle, okunu izle.','Ezik mi? Evet','evet oku nereye gidiyor? Reçel','orada başka soru yok, bitti')],
 q('Şemaya göre ezik olmayan küçük bir elma nereye gider?',['Torba','Reçel','Kasa'],0,['Reçel oku “evet” diyor. Elma ezik değil.','Kasa oku “evet, büyük” diyor. Elma küçük.'],'Evet: hayır, sonra yine hayır.',sema())),
P(A5,'“Sağına dön”: kimin sağı?',[
 a('Yönergede “sağına dön” derse **yürüyenin** sağı kastedilir. Kâğıdın sağı değil. Yürüyen hangi yöne bakıyor, önce onu bul.'),
 a('Yukarı bakıyorsa işin rahat. Sağı, kâğıdın da sağıdır. Yönü değişince sağı da değişir.',yonler()),
 a('Kırmızı oklar yürüyenin sağını gösteriyor. **Aşağı** bakanın sağı kâğıdın **soluna** düşer. Karşında duran birinin sağ eli de senin solunda kalır.'),
 b('Birlikte: Yukarı bakıyorsun. Sağına dön. Yeniden sağına dön.','yukarı bakan sağına döndü: sağa bakıyor','sağa bakan sağına döndü: aşağı bakıyor','son yön: aşağı'),
 a('Emin olamazsan kâğıdı **çevir**. Yürüyenin baktığı yön yukarı gelsin. O zaman onun sağı senin de sağındır.')],
 q('Kâğıtta aşağı bakıyorsun ve sağına döndün. Artık kâğıdın hangi yanına bakıyorsun?',['Sol','Sağ','Yukarı'],0,['Bu, yukarı bakanın sağı. Aşağı bakınca sağ sol yer değiştirir.','Dönüş çeyrek dönüş. Yukarı bakmak için iki kez dönmen gerekir.'],'Evet: aşağı bakanın sağı, kâğıdın solu.'),
 [a('Ayağa kalk, sağ elini kaldır. Şimdi arkanı dön. Elin hâlâ sağ elin. Ama odanın öbür yanını gösteriyor. Kâğıtta da böyle olur.')],
 q('Kâğıtta sağa bakıyorsun ve soluna döndün. Artık kâğıdın hangi yanına bakıyorsun?',['Aşağı','Sol','Yukarı'],2,['Aşağı, sağa bakanın sağıdır. Soluna dönmen isteniyor.','Tam tersine bakmak için iki kez dönmen gerekir.'],'Evet: sağa bakanın solu yukarıdadır.')),
P(A5,'Hangi söz doğru? Varsay ve say',[
 a('Bazı sorularda sözlerin bir bölümü **yanlıştır**. Hangisi olduğunu bilmezsin. O zaman yerleri tek tek dener, doğruları sayarsın.'),
 a('Bir kutuda altın var. Notlardan **yalnız biri** doğru.',par([('1','Altın burada.'),('2','Altın burada değil.'),('3','Altın 1. kutuda değil.')])),
 b('Altın 1’de olsun.','1. not: doğru','2. not: doğru','3. not: yanlış','iki doğru var ✗'),
 b('Altın 2’de olsun.','1. not: yanlış','2. not: yanlış','3. not: doğru','bir doğru var, uyuyor'),
 b('Altın 3’te olsun. Yine de dene.','1. not: yanlış','2. not: doğru','3. not: doğru','iki doğru var ✗'),
 a('Tek uyan yer 2. kutu. İlk uyanı bulunca durma, **hepsini** dene ki emin olasın.'),
 a('“Burada” sözü notun **kendi kutusunu** gösterir. 2. kutudaki “burada değil”, altın 2’de değil demektir.')],
 q('Notlardan yalnız biri doğru. Top hangi kutudadır?',['2','1','3'],1,['Top 2’de olsa 1. ve 2. not doğru çıkar. İki doğru olur.','Top 3’te olsa 1. ve 3. not doğru çıkar. İki doğru olur.'],'Evet: 1’de olunca yalnız 2. not doğru.',par([('1','Top burada değil.'),('2','Top 3. kutuda değil.'),('3','Top burada.')])),
 [a('Bir tablo çiz. Topu sırayla her kutuya koy, doğru çıkan notları say.',tablo([['1','2. not','1'],['2','1. ve 2. not','2'],['3','1. ve 3. not','2']],['top nerede','doğru notlar','kaç tane'],w=(90,120,90)))],
 q('Notlardan yalnız biri doğru. Top hangi kutudadır?',['1','2','3'],2,['Top 1’de olsa 2. ve 3. not doğru çıkar. İki doğru olur.','Top 2’de olsa 1. ve 3. not doğru çıkar. İki doğru olur.'],'Evet: 3’te olunca yalnız 2. not doğru.',par([('1','Top 2. kutuda.'),('2','Top burada değil.'),('3','Top burada değil.')]))),
P(A5,'Soruya nereden başlarım?',[
 a('Uzun metin gözünü korkutmasın. Hikâyenin çoğu süstür. İşine yarayan, **kuralların** olduğu satırlardır.'),
 a('Önce şunu sor: Ne tür bir soru bu? Çizeceğin şekil ona bağlı.',tablo([['sıra, gün, saat','yan yana kutu'],['kat, raf','üst üste kutu'],['kim ne aldı','tablo'],['büyük, küçük','oklu zincir'],['masa, takım','grup kutuları']],w=(130,150))),
 b('Sonra hep aynı yol.','1. şekli çiz','2. kesin bilgiyi yaz','3. çiftleri kur, yerlerini dene','4. boş kalanı doldur','5. ipuçlarını baştan oku, denetle'),
 a('En son **soru köküne** dön: kesin mi istiyor, olabilir mi, olamaz mı? “**Yanlıştır, olamaz**” gibi sözlerin altını çiz.'),
 a('Kullanmadığın ipucu kaldıysa dur. İpuçları çoğu zaman boşuna yazılmaz. Üstüne çizik atarak ilerle ki atladığını görürsün.')],
 q('“Dört arkadaşın her biri farklı bir çalgı çalıyor. Kim ne çalıyor?” Bu soru için ne çizersin?',['Üst üste kutular','Oklu zincir','Kişi ve çalgı tablosu'],2,['Üst üste kutu kat ve raf içindir. Burada kişi ile çalgı eşleniyor.','Zincir büyüklük karşılaştırması içindir. Burada kişi ile çalgı eşleniyor.'],'Evet: iki şey eşleniyorsa tablo.'),
 [a('Sorunun son cümlesine bak. “Kim **ne** çalıyor?” İki liste var: kişiler ve çalgılar. İki liste eşlenecekse tablo çizersin.',izgara(['ney','gitar','davul','ut'],['?','?','?','?'],['....','....','....','....']))],
 q('“Beş minibüs farklı saatlerde kalkıyor. Hangisi üçüncü kalkar?” Bu soru için ne çizersin?',['Yan yana kutular','Grup kutuları','Oklu zincir'],0,['Grup, birlikte olanlar içindir. Burada kalkış sırası soruluyor.','Kaçıncı olduğu soruluyor. Numaralı yerler gerekli.'],'Evet: saat sırası, numaralı kutu ister.')),
P(A5,'Hepsi birlikte: gün, kişi, iş',[
 a('Son örnekte hem **sıra** hem **eşleştirme** var. Dört arkadaş dört gün yaylada kalıyor.',par(['Eda, Faruk, Gizem, Hilmi: her gün biri çalışır.','İşler: çay, ekmek, sofra, bulaşık.','Eda’nın günü, Gizem’in hemen ertesi günü.','Sofra, çaydan önceki bir günde kurulur.','Ekmeği Hilmi alır.','Faruk’un günü çarşamba.','Bulaşık pazartesi yıkanır.'])),
 a('Günler sıra demek: dört kutu. Her kutuya **iki satır** ayır, biri kişi, biri iş. Kesinleri yaz: Faruk çarşamba, bulaşık pazartesi.',yan(('kişi',['','',('Faruk',B1),'']),('iş',[('bulaşık',B1),'','','']),no=['Pt','Sa','Ça','Pe'])),
 b('Çift: Gizem, ardından Eda.','Pt ve Sa boş, olur','Sa ve Ça: Faruk var, olmaz','Ça ve Pe: Faruk var, olmaz','Gizem Pt, Eda Sa'),
 b('Kalanlar:','kişi olarak Pe boş: Hilmi','ekmeği Hilmi alıyor: ekmek Pe','iş olarak Sa ve Ça boş: sofra ile çay','sofra önce: sofra Sa, çay Ça'),
 a('Bitti. Şimdi ne sorulursa sorulsun çizelgeden okursun. “Sofrayı kim kurdu?” Eda.',yan(('kişi',[('Gizem',B2),('Eda',B2),('Faruk',B1),('Hilmi',B3)]),('iş',[('bulaşık',B1),('sofra',B3),('çay',B3),('ekmek',B3)]),no=['Pt','Sa','Ça','Pe'])),
 a('Dikkat et: Yazılış sırasına uymadık. Önce altıncı ve yedinci cümleyi kullandık. Çünkü kesin olan onlardı.')],
 q('Fıkrayı kim anlattı?',['Lamia','Kenan','Mine'],1,['Lamia türkü söylemiş. Herkes tek iş yaptı.','Mine ilk çıkan. İlk çıkan ne yapmış?'],'Evet: Mine şiir, Kenan fıkra, Lamia türkü.',par(['Kenan, Lamia, Mine sırayla sahneye çıktı.','Biri şiir okudu, biri türkü söyledi, biri fıkra anlattı.','Lamia, Kenan’dan sonra çıktı.','Türküyü Lamia söyledi.','İlk çıkan şiir okudu.','Kenan ikinci çıktı.'])),
 [a('Üç kutu, iki satır. Kesinleri yaz.',yan(('kişi',['',('Kenan',B1),'']),('iş',[('şiir',B1),'','']))),
  b('Sonra:','Lamia, Kenan’dan sonra: 3','türkü Lamia’nın: 3','boş kalan iş: 2. kutuya fıkra')],
 q('Kedi hangi ailenindir?',['Ak','Can','Boz'],0,['Can en altta. En altta hangi hayvan var?','Boz’un kedisinin olmadığı yazıyor.'],'Evet: Can kuş, Ak kedi, Boz balık.',par(['Üç katta Ak, Boz, Can aileleri oturuyor.','Hayvanları kedi, kuş, balık. Hepsi farklı.','Ak, Can’ın hemen üstünde.','Boz en üstte.','Kuş en altta.','Boz’un kedisi yok.']))),
]

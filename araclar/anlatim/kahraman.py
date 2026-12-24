from ortak import *
_n=[0]
def Q(kok,d,y1,y2,evet,sekil=None):
    i=[1,0,2,2,1,0][_n[0]%6];_n[0]+=1;s=[y1[0],y2[0]];s.insert(i,d);return q(kok,s,i,[y1[1],y2[1]],evet,sekil)
def ok(x,y,X,Y,c='c-cizgi',u=7):
    g=math.atan2(Y-y,X-x);h=[(X-u*math.cos(g+t),Y-u*math.sin(g+t)) for t in(.5,-.5)]
    return L(x,y,X,Y,c)+f"<polyline class='{c}' points='{h[0][0]:.1f},{h[0][1]:.1f} {X:g},{Y:g} {h[1][0]:.1f},{h[1][1]:.1f}'/>"
def kt(x,y,w,h,s,c='c-dolu',f=13):
    """sol üst köşesi x,y olan kutu; | satır böler"""
    p_=s.split('|');return R(x,y,w,h,c)+''.join(T(x+w/2,y+h/2+4.5+(j-(len(p_)-1)/2)*16,z,f) for j,z in enumerate(p_))
def dz(*sat):
    """dikey zaman şeridi: (tarih, olay)"""
    o=[];y=8;m=[]
    for t,s in sat:
        p_=s.split('|');h=16*len(p_)+18;c=y+h/2;m.append(c);o+=[f"<circle class='c-dolu2' cx='114' cy='{c:g}' r='6'/>",T(100,c+4.5,t,13,a='end')]+[T(130,c+4.5+(j-(len(p_)-1)/2)*16,z,13,a='start') for j,z in enumerate(p_)];y+=h
    return S(int(y+6),L(114,m[0],114,m[-1]),*o)
def ak(*k):
    """neden-sonuç oku: kutular yukarıdan aşağı"""
    o=[];y=6
    for i,(s,c) in enumerate(k):
        h=16*len(s.split('|'))+14
        if i:o.append(ok(160,y,160,y+18));y+=20
        o.append(kt(16,y,288,h,s,c));y+=h
    return S(int(y+6),*o)
def tb(ust,sat,w):
    o=[];y=6
    for r in ([ust] if ust else [])+sat:
        h=max(len(c.split('|')) for c in r)*16+14;x=(320-sum(w))/2
        for j,c in enumerate(r):o.append(kt(x,y,w[j],h,c,'c-dolu' if r is ust else 'c-cizgi').replace("rx='5'","rx='0'"));x+=w[j]
        y+=h
    return S(int(y+6),*o)
def hr(orta,ust,alt=(),h=44):
    """kavram haritası: ortada kavram, üstte ve altta dallar"""
    o=[];y=6;oy=y+h+22 if alt else 6;ay=oy+36+22
    def sira(l,yy,yon):
        w=(308-8*(len(l)-1))/len(l)
        for i,(s,c) in enumerate(l):
            x=6+i*(w+8);o.append(kt(x,yy,w,h,s,c));o.append(L(160,oy if yon else oy+36,x+w/2,yy+h if yon else yy))
    if alt:sira(ust,y,1);sira(alt,ay,0)
    else:sira(ust,ay,0)
    return S(int(ay+h+6),*o,kt(80,oy,160,36,orta,'c-dolu2',14))
A1,A2,A3,A4='Çocukluk ve okullar','Şehirler ve düşünceler','Askerlik yılları','Son adımlar'
parca=[
P(A1,'Selanik’te bir çocuk',[
 a('Mustafa Kemal **1881** yılında **Selanik**’te doğdu. Selanik bugün Yunanistan’dadır. O yıllarda ise Osmanlı Devleti’nin bir kentiydi.'),
 a('Annesi Zübeyde Hanım, babası Ali Rıza Efendi’ydi. Makbule adında bir kız kardeşi vardı.',hr('Mustafa',[('Zübeyde Hanım|annesi','c-dolu'),('Ali Rıza Efendi|babası','c-dolu'),('Makbule|kız kardeşi','c-dolu3')])),
 a('Osmanlı Devleti’ni **padişah** yönetirdi. Devlet eskisi kadar güçlü değildi, toprak kaybediyordu. Mustafa böyle bir dönemde büyüdü.'),
 b('Aklında kalması gereken üç bilgi:','doğum yılı: 1881','doğum yeri: Selanik','dönem: Osmanlı Devleti’nin son yılları')],
 Q('Mustafa Kemal nerede doğdu?','Selanik',('İstanbul','İstanbul’a yıllar sonra, Harp Okulu için geldi.'),('Ankara','Ankara’ya 1919’un sonunda geldi.'),'Evet: 1881’de Selanik’te doğdu.'),
 [a('Bir kimlik kartı düşün. Ad: Mustafa. Yer: Selanik. Yıl: 1881. Kartın üstünde Osmanlı Devleti yazıyor.')],
 Q('Mustafa Kemal doğduğunda Selanik hangi devletin kentiydi?','Osmanlı Devleti',('Yunanistan','Bugün öyle. 1881’de ise değildi.'),('Türkiye Cumhuriyeti','Cumhuriyet 1923’te kuruldu; o tarihte yoktu.'),'Evet: Selanik o yıllarda Osmanlı kentiydi.')),
P(A1,'Selanik nasıl bir kentti?',[
 a('Bir kentte limana gemi, istasyona tren gelirse ne olur? Yalnız mal değil; insan, gazete ve yeni düşünce de gelir.'),
 a('Selanik’in hem **limanı** hem **demir yolu** vardı. Avrupa’daki haberler buraya çabuk ulaşırdı.'),
 a('Kentte Türkler, Rumlar, Yahudiler, Bulgarlar bir arada yaşıyordu. Yani farklı diller ve **kültürler** yan yanaydı.',hr('Selanik',[('liman|gemiler','c-dolu'),('demir yolu|gazeteler','c-dolu'),('çok millet|farklı kültür','c-dolu3')])),
 a('Aynı yıllarda bazı milletler Osmanlı’dan ayrılıp kendi devletini kurmak istiyordu. Kentte bu gerginlik de hissediliyordu.'),
 b('Sonuca birlikte varalım.','dışa açık kent → yeni fikirler','çok millet → farklı kültürler','sonuç: Mustafa Kemal bunları erken tanıdı')],
 Q('Yeni fikirlerin Selanik’e çabuk ulaşmasını en çok ne sağladı?','Limanı ve demir yolu',('Dağlık bir yerde olması','Dağ ulaşımı zorlaştırır. Selanik ise kıyıdadır.'),('Padişahın orada oturması','Padişah İstanbul’da otururdu.'),'Evet: Gemi ve trenle haber de gelir.'),
 [a('Mahallende bir otogar olduğunu düşün. Her gün başka yerden insan gelir, yeni şeyler anlatır. Selanik böyle bir kapıydı.')],
 Q('Selanik’te farklı milletlerin yaşaması Mustafa Kemal’e ne kazandırdı?','Farklı kültürleri tanımayı',('Matematikte çok başarılı olmayı','Matematiği okulda öğrendi.'),('Gemi kullanmayı','Limanlı kentte büyüdü ama gemici olmadı.'),'Evet: Farklı insanları yakından tanıdı.')),
P(A1,'İlk okullar: iki farklı istek',[
 a('Mustafa okul çağına gelince evde iki istek vardı. Annesi geleneksel eğitim veren **Mahalle Mektebini** istiyordu. “Mektep” okul demektir.'),
 a('Babası ise yeni yöntemlerle ders veren **Şemsi Efendi Okulunu** istiyordu.'),
 a('Mustafa önce Mahalle Mektebine başladı, kısa süre sonra Şemsi Efendi Okuluna geçti. İki istek de karşılandı.',ak(('Mahalle Mektebi (kısa süre)','c-dolu'),('Şemsi Efendi Okulu (ilkokul)','c-dolu3'))),
 a('Babası küçük yaşta öldü. Aile bir süre dayısının çiftliğinde yaşadı. Mustafa okuldan uzak kalınca annesi onu yeniden Selanik’e gönderdi.'),
 b('Metin sorusunda böyle düşün.','babası yeni yöntem istedi → yeniliğe açık','annesi okula geri gönderdi → eğitime önem verdi')],
 Q('Ali Rıza Efendi neden Şemsi Efendi Okulunu istedi?','Yeni yöntemlerle ders verildiği için',('Eve en yakın okul olduğu için','Böyle bir bilgi yok. Babanın baktığı şey, eğitimin nasıl yapıldığıydı.'),('Askerî okula öğrenci yetiştirdiği için','Bu bir ilkokuldu; askerî okul daha sonra gelecek.'),'Evet: Babası yeniliğe açıktı.'),
 [a('Biri “eski usul öğrensin”, öteki “yeni usul öğrensin” diyor. Mustafa ikisini de gördü, yeni usulde kaldı.')],
 Q('Mustafa’nın ilkokul öğrenimini gördüğü okul hangisidir?','Şemsi Efendi Okulu',('İstanbul Harp Akademisi','Bu, öğreniminin en son basamağıdır.'),('Manastır İdadisi','İdadi lise düzeyindedir, sonra gelir.'),'Evet: İlkokulu Şemsi Efendi’de okudu.')),
P(A1,'Rüştiye, idadi: eski okul adları',[
 a('Eski okul adları insanı şaşırtır. İki tanesini öğrenince iş çözülür: **rüştiye** ortaokul, **idadi** lise düzeyindedir.',tb(['Eski ad','Bugünkü düzey'],[['rüştiye','ortaokul'],['idadi','lise'],['Harp Okulu','yüksekokul']],(130,150))),
 a('Mustafa ilkokuldan sonra Selanik **Mülkiye** Rüştiyesine gitti. “Mülkiye” burada sivil, yani askerî olmayan demektir. Bu okulda uzun kalmadı; asker olmak istiyordu.'),
 a('Sınava girip Selanik **Askerî** Rüştiyesini kazandı. Yani askerî ortaokula geçti.'),
 a('Matematik öğretmeninin adı da Mustafa’ydı. Öğretmeni, başarılı öğrencisine **Kemal** adını verdi. O günden sonra adı Mustafa Kemal oldu.'),
 b('İki ipucunu birleştir.','Kemal adı nerede? askerî ortaokulda','ortaokul = rüştiye','cevap: Selanik Askerî Rüştiyesi')],
 Q('“İdadi” bugünkü hangi okula karşılık gelir?','Lise',('Ortaokul','Ortaokulun eski adı rüştiyedir.'),('İlkokul','İdadi, rüştiyeden de sonra gelir.'),'Evet: Rüştiye ortaokul, idadi lise.'),
 [a('Bir merdiven düşün. Alt basamakta ilkokul, ortada rüştiye, onun üstünde idadi var. Rüştiyeyi bitirmeden idadiye çıkılmaz.',ak(('idadi: lise','c-dolu3'),('Harp Okulu: yüksekokul','c-dolu2')))],
 Q('Mustafa’ya “Kemal” adını kim verdi?','Matematik öğretmeni',('Tarih öğretmeni','Tarih öğretmeni ona tarihi sevdirdi; ad bir başka derstendir.'),('Babası','Babası daha önce ölmüştü.'),'Evet: Öğretmeninin adı da Mustafa’ydı.')),
P(A1,'Liseden Akademiye: okul merdiveni',[
 a('Mustafa Kemal askerî liseyi **Manastır**’da okudu. Manastır bugün Kuzey Makedonya’da bir kenttir.'),
 a('1899’da İstanbul’da **Harp Okuluna** başladı. “Harp” savaş demektir. Bu okul subay yetiştirir.'),
 a('Sonra **Harp Akademisine** geçti. Burada, orduda plan yapan ve **kurmay** denilen subaylar yetişir. 1905’te kurmay yüzbaşı olarak bitirdi.'),
 a('Bütün merdiven şöyle:',dz(('ilkokul','Şemsi Efendi Okulu'),('ortaokul','Selanik Askerî Rüştiyesi'),('lise','Manastır Askerî İdadisi'),('yüksekokul','İstanbul Harp Okulu'),('en üst','Harp Akademisi (1905)'))),
 b('Kısa bir sıralama yapalım: Harp Okulu, Rüştiye, İdadi.','ortaokul: Rüştiye','lise: İdadi','yüksekokul: Harp Okulu')],
 Q('Hangi sıra doğrudur?','Rüştiye, İdadi, Harp Okulu',('İdadi, Rüştiye, Harp Okulu','İdadi lisedir. Liseden önce hangi okul vardı?'),('Harp Okulu, İdadi, Rüştiye','Bu sıra yukarıdan aşağı iniyor. En küçük basamaktan başla.'),'Evet: ortaokul, lise, yüksekokul.'),
 [a('Kendi okul yolunu düşün: ortaokul, lise, üniversite. Onunki de aynı: rüştiye, idadi, Harp Okulu.')],
 Q('Mustafa Kemal hangi yıl Harp Akademisini bitirdi?','1905',('1881','Bu, doğum yılıdır.'),('1919','Bu, Samsun’a çıktığı yıldır.'),'Evet: 1905’te kurmay yüzbaşı oldu.')),
P(A2,'Manastır: tarih ve edebiyat',[
 a('Manastır yılları onun düşüncelerini besledi. Arkadaşı **Ömer Naci** ona edebiyatı, şiiri sevdirdi.'),
 a('Tarih öğretmeni **Mehmet Tevfik Bey** ise tarihe olan ilgisini artırdı.'),
 a('1897’de Osmanlı Devleti ile Yunanistan savaştı. Manastır’daki heyecan, onun vatan sevgisini güçlendirdi.',hr('Manastır',[('Ömer Naci|edebiyat','c-dolu'),('Mehmet Tevfik|tarih','c-dolu'),('1897 savaşı|vatan sevgisi','c-dolu3')])),
 a('Bu yıllarda Fransızcasını da ilerletti. Çünkü o dönemde yeni düşüncelerin çoğu Fransızca kitaplardan okunuyordu.'),
 b('Kişiyi ve kazandırdığını eşleştir.','Ömer Naci → edebiyat','Mehmet Tevfik Bey → tarih')],
 Q('Ömer Naci, Mustafa Kemal’in hangi alana ilgisini artırdı?','Edebiyat',('Matematik','Matematik ilgisi rüştiyede, öğretmeninin etkisiyle öne çıkmıştı.'),('Denizcilik','Denizcilikle ilgili bir bilgi görmedik.'),'Evet: Arkadaşı ona şiiri sevdirdi.'),
 [a('Senin de bir arkadaşın sana bir kitabı, bir öğretmenin bir dersi sevdirmiş olabilir. Onda da öyle oldu: arkadaş edebiyat, öğretmen tarih.')],
 Q('Mehmet Tevfik Bey’in dersi hangisiydi?','Tarih',('Edebiyat','Edebiyatı ona arkadaşı sevdirdi.'),('Resim','Bu dersten söz etmedik.'),'Evet: Ona tarihi sevdirdi.')),
P(A2,'İstanbul ve Sofya ne kattı?',[
 a('**İstanbul** başkentti. Mustafa Kemal burada okurken ülkenin sorunlarını yakından gördü, arkadaşlarıyla tartıştı.'),
 a('**Sofya** Bulgaristan’ın başkentidir. 1913’te oraya **askerî ataşe** olarak gitti. Ataşe, ülkesini bir konuda yurt dışında temsil eden görevlidir.'),
 a('Sofya’da Bulgar Meclisini izledi. Oradaki Türklerin yaşamını ve Avrupa’daki toplum hayatını gözledi.'),
 a('Dört kent, dört ayrı kazanım:',tb(['Kent','Ne kattı?'],[['Selanik','farklı kültürler'],['Manastır','tarih ve edebiyat'],['İstanbul','ülke sorunları'],['Sofya','siyasi hayat, Avrupa’yı|yakından gözleme']],(110,190))),
 a('Dikkat: Sofya’da öğrenci değildi, **görevliydi**. Öğrencilik kentleri Selanik, Manastır ve İstanbul’dur.')],
 Q('Mustafa Kemal Sofya’da hangi görevdeydi?','Askerî ataşe',('Lise öğrencisi','Lisedeyken Manastır’daydı.'),('Meclis başkanı','Meclisi yalnızca izledi.'),'Evet: Ülkesini askerî konularda temsil etti.'),
 [a('Kentleri dört pencere gibi düşün. Her pencereden başka bir manzara gördü. Sofya penceresinden Avrupa’daki meclis ve toplum hayatı görünüyordu.')],
 Q('Ülkenin sorunlarını yakından gördüğü başkent hangisiydi?','İstanbul',('Sofya','Sofya, Bulgaristan’ın başkentidir.'),('Manastır','Manastır başkent değildi; orada lise okudu.'),'Evet: İstanbul Osmanlı başkentiydi.')),
P(A2,'Kitaplardan gelen düşünceler',[
 a('İnsan yalnız gezdiği yerden değil, okuduğu kitaptan da etkilenir. Mustafa Kemal çok okurdu.'),
 a('**Namık Kemal** yazılarında vatan ve hürriyeti işledi. “Hürriyet” özgürlük demektir.'),
 a('**Ziya Gökalp** milliyetçilik üzerine yazdı. **Tevfik Fikret** ise yenilikçi düşünceleriyle tanındı.'),
 a('Fransız düşünürlerden **Rousseau, Montesquieu, Voltaire**’i de okudu. Özgürlük, eşitlik ve halkın yönetime katılması fikirlerini tanıdı.',tb(['Düşünür','Anahtar söz'],[['Namık Kemal','vatan, hürriyet'],['Ziya Gökalp','milliyetçilik'],['Tevfik Fikret','yenilikçilik'],['Rousseau,|Montesquieu','özgürlük,|demokrasi']],(140,150))),
 a('Bu düşünceleri aynen almadı. Kendi milletinin durumuna göre yorumladı.')],
 Q('“Vatan” ve “hürriyet” sözleri en çok kimi hatırlatır?','Namık Kemal',('Mehmet Tevfik Bey','O, tarih öğretmeniydi; bu iki söz ise bir şairin anahtarıydı.'),('Voltaire','O bir Fransız düşünürdü; vatan şiirleriyle bilinen başkası.'),'Evet: Vatan ve hürriyet şairi.'),
 [a('Üç küçük kart yap. Bir yüzüne ad, öteki yüzüne anahtar söz yaz. Namık Kemal: vatan. Gökalp: millet. Fikret: yenilik.')],
 Q('Ziya Gökalp’in anahtar sözü hangisidir?','Milliyetçilik',('Yenilikçilik','Bu, Tevfik Fikret’in anahtarıydı.'),('Halifelik','Böyle bir eşleşme görmedik.'),'Evet: Gökalp, milliyetçilik üzerine yazdı.')),
P(A3,'İlk görev: Şam',[
 a('1905’te Akademiyi bitiren Mustafa Kemal **Şam**’a atandı. Şam bugün Suriye’nin başkentidir, o zaman Osmanlı kentiydi.'),
 a('1906’da burada arkadaşlarıyla **Vatan ve Hürriyet Cemiyetini** kurdu. “Cemiyet” dernek demektir.'),
 a('Cemiyetin adına bak: vatan ve hürriyet. Namık Kemal’in iki kavramı. Okuduğu düşünceler işe dönüşmüş.',ak(('Namık Kemal’i okudu','c-dolu'),('vatan ve hürriyet düşüncesi','c-dolu'),('Vatan ve Hürriyet Cemiyeti, 1906','c-dolu3'))),
 a('1909’da İstanbul’da **31 Mart Olayı** denilen bir ayaklanma çıktı. Ayaklananlar **meşrutiyete** karşıydı. Meşrutiyet, padişahın yanında bir meclisin de bulunduğu yönetimdir.'),
 a('Selanik’ten gelen **Hareket Ordusu** ayaklanmayı bastırdı. Mustafa Kemal bu orduda kurmay subaydı. Yani meclisli yönetimin korunmasına katkı verdi.')],
 Q('Şam’da 1906’da kurduğu cemiyetin adı nedir?','Vatan ve Hürriyet',('Trakya Paşaeli','Bu cemiyet 1918’de, işgallere karşı kuruldu.'),('Hareket Ordusu','Bu bir cemiyet değil, ayaklanmayı bastıran ordudur.'),'Evet: Adını iki büyük kavramdan aldı.'),
 [a('Hareket Ordusu’nu aklında tut: Selanik’ten **hareket** etti, İstanbul’a geldi, ayaklanmayı bitirdi. Yıl 1909.')],
 Q('Hareket Ordusu ne yaptı?','31 Mart Olayı’nı bastırdı',('Trablusgarp’ı savundu','Orası Kuzey Afrika’da ve 1911’de.'),('Şam’da gizli bir cemiyet kurdu','Cemiyeti Mustafa Kemal ve arkadaşları kurdu.'),'Evet: 1909’da İstanbul’daki ayaklanmayı bitirdi.')),
P(A3,'Trablusgarp: gönüllü giden subay',[
 a('**Trablusgarp**, bugünkü Libya’dır. Kuzey Afrika’daki Osmanlı toprağıydı. 1911’de **İtalya** buraya saldırdı.'),
 a('Osmanlı donanması zayıftı. Karadan ordu göndermek de mümkün olmadı.'),
 a('Mustafa Kemal gibi bazı subaylar **gönüllü** oldu. Kimliklerini gizleyerek gittiler ve yerel halkı örgütlediler.'),
 a('**Derne** ve **Tobruk**’ta İtalyanlara karşı başarı kazandılar.',ak(('İtalya saldırır (1911)','c-dolu'),('ordu gönderilemez','c-dolu'),('gönüllü subaylar halkı örgütler','c-dolu3'),('Derne ve Tobruk’ta başarı','c-dolu2'))),
 b('Bu davranıştan özellik çıkaralım.','gönüllü gitti → vatansever','halkı bir araya getirdi → örgütleyici','zor yolculuğa katlandı → fedakâr')],
 Q('Trablusgarp’ta kime karşı savaşıldı?','İtalya',('Rusya','Rusya ile doğuda, Kafkas Cephesi’nde savaşıldı.'),('Yunanistan','Yunanistan bu bölgede değildi.'),'Evet: 1911’de İtalya saldırdı.'),
 [a('Haritayı gözünde canlandır. Çizme biçimindeki İtalya’nın tam karşısında, denizin güneyinde Libya vardır. Saldıran da karşı kıyıdaki devlettir.')],
 Q('Yerel halkı bir araya getirip direnişe hazırlaması hangi özelliğini gösterir?','Örgütleyici olması',('Edebiyat sevmesi','Doğru bir özellik ama bu davranıştan anlaşılmaz.'),('Matematikte iyi olması','Bunu okul yıllarından biliyoruz, bu olaydan değil.'),'Evet: İnsanları ortak amaç için topladı.')),
P(A3,'Balkan Savaşları ve Sofya',[
 a('1912’de Balkan devletleri Osmanlı’ya saldırdı. **Balkan Savaşları**nda büyük toprak kaybedildi. Doğduğu kent Selanik de elden çıktı. Aynı yıl **Uşi Antlaşması** ile Trablusgarp İtalya’ya bırakıldı.'),
 a('Mustafa Kemal Trablusgarp’tan döndü, Gelibolu’da görev aldı. Savaşın sonuna doğru Edirne geri alındı.'),
 a('Savaştan sonra, 1913’te Sofya’ya ataşe olarak gitti. Demek ki sıra: Trablusgarp, Balkan Savaşları, Sofya.',dz(('1911','Trablusgarp'),('1912-1913','Balkan Savaşları'),('1913','Sofya'))),
 b('Neden-sonuç kuralım.','neden: Balkan Savaşları kaybedildi','sonuç: Selanik elden çıktı','başka sonuç: çok sayıda insan göç etti')],
 Q('Selanik hangi savaşlarda kaybedildi?','Balkan Savaşları',('Trablusgarp Savaşı','Bu savaşta kaybedilen yer Kuzey Afrika’daydı.'),('Çanakkale Savaşları','Çanakkale’de düşman geçemedi.'),'Evet: 1912’de elden çıktı.'),
 [a('Selanik Balkanlardadır. Balkan devletleriyle yapılan savaşta kaybedilen yerin de Balkanlarda olması beklenir.')],
 Q('Hangisi en sonra oldu?','Sofya’ya ataşe olarak gitmesi',('Trablusgarp’a gitmesi','Yılı 1911; ötekilerden önce.'),('Balkan Savaşlarının başlamış olması','Yılı 1912. Bundan sonra bir görev daha var.'),'Evet: Sofya görevi 1913’te başladı.')),
P(A3,'Çanakkale: ülkenin tanıdığı komutan',[
 a('1914’te Birinci Dünya Savaşı başladı. Mustafa Kemal Sofya’dan cephede görev istedi. 19. Tümen’in komutanı oldu. **Tümen**, binlerce askerden oluşan büyük birliktir.'),
 a('25 Nisan 1915’te düşman **Arıburnu**’na asker çıkardı. Mustafa Kemal düşmanın **Conkbayırı** tepesine yöneldiğini anladı.'),
 a('Emir gelmesini beklerse geç kalacaktı. Sorumluluğu aldı, birliğini öne sürdü. Tepe elde tutuldu.'),
 a('Ağustos 1915’te **Anafartalar**’da da başarı kazandı. Ona “Anafartalar Kahramanı” denildi. Adını bütün ülke duydu.',hr('Çanakkale 1915',[('Arıburnu','c-dolu'),('Conkbayırı','c-dolu'),('Anafartalar','c-dolu3')],h=34)),
 b('Davranıştan özelliğe geçelim.','düşmanın hedefini anladı → ileri görüşlü','emir beklemeden karar verdi → sorumluluk alan')],
 Q('Hangi yer Çanakkale Cephesi’ndedir?','Conkbayırı',('Tobruk','Tobruk Kuzey Afrika’dadır.'),('Muş','Muş doğudadır; birazdan göreceğiz.'),'Evet: Conkbayırı Gelibolu’daki bir tepedir.'),
 [a('Çanakkale’nin üç adını birlikte say: Arıburnu, Conkbayırı, Anafartalar. Üçü de Gelibolu Yarımadası’ndadır.')],
 Q('Emir beklemeden birliğini öne sürmesi neyi gösterir?','Sorumluluk aldığını',('Emirleri hiç okumadığını','Olayda böyle bir şey yok; beklerse geç kalacaktı.'),('Savaştan çekindiğini','Tersine, tehlikenin üstüne gitti.'),'Evet: Karar verdi ve sorumluluğunu üstlendi.')),
P(A3,'Kafkas, Suriye ve İstanbul’a dönüş',[
 a('1916’da doğuya, **Kafkas Cephesi**’ne gitti. Karşı taraf **Rusya**’ydı. **Muş** ve **Bitlis**’i geri aldı.'),
 a('1917 ve 1918’de **Suriye**’de, 7. Ordu’nun başında görev yaptı. Orada karşı taraf İngiltere’ydi.'),
 a('30 Ekim 1918’de **Mondros Ateşkesi** imzalandı. Ateşkes, silahların susmasıdır. Osmanlı Devleti savaşı kaybetmişti.'),
 a('13 Kasım 1918’de İstanbul’a geldi. Boğaz’da düşman gemilerini gördü. “Geldikleri gibi giderler.” dedi.'),
 a('19 Mayıs 1919’da Samsun’a çıktı. Bundan sonrası Kurtuluş Savaşı’dır; onu sonraki konuda anlatacağız.',dz(('1916','Kafkas: Muş, Bitlis'),('1917-1918','Suriye'),('Kasım 1918','İstanbul’a dönüş'),('19 Mayıs 1919','Samsun'))),
 b('Yer adını cephesiyle eşleştir.','Derne, Tobruk → Trablusgarp','Arıburnu, Anafartalar → Çanakkale','Muş, Bitlis → Kafkas')],
 Q('Muş ve Bitlis hangi devletten geri alındı?','Rusya',('İtalya','İtalya ile Trablusgarp’ta savaşıldı.'),('Bulgaristan','Bulgaristan, Balkan Savaşlarındaki devletlerdendi.'),'Evet: 1916’da Kafkas Cephesi’nde.'),
 [a('Yönlere göre düşün. Kuzey Afrika kıyısı: İtalya. Batıda boğaz: İngiltere ve Fransa. Doğuda dağlar: Rusya.')],
 Q('“Geldikleri gibi giderler.” sözü neyi anlatır?','Kurtuluşa olan inancını',('Yurt dışına gitme isteğini','Söz kendisi için değil, düşman gemileri için söylendi.'),('Savaşın kazanıldığını','Savaş kaybedilmişti; söz geleceğe duyulan inancı anlatıyor.'),'Evet: İşgalcilerin gideceğine inanıyordu.')),
P(A4,'Hayat şeridini birlikte kuralım',[
 a('Sınavda çoğu zaman tarih ezberi değil, **sıra** sorulur. Hepsini tek şeritte görelim.',dz(('1881','Selanik’te doğum'),('1905','Akademiyi bitirme, Şam'),('1909','Hareket Ordusu'),('1911','Trablusgarp'),('1912-1913','Balkan Savaşları, Sofya'),('1915','Çanakkale'),('1916','Kafkas'),('1919','Samsun'))),
 a('Bütün yılları bilmesen de olur. Büyük durakları bil, ötekileri aralarına yerleştir.'),
 b('Dene: Çanakkale mi önce, Sofya mı?','Sofya: savaş başlamadan önceki görev, 1913','Çanakkale: savaş içinde, 1915','önce Sofya')],
 Q('Hangi sıra doğrudur?','Trablusgarp, Çanakkale, Kafkas',('Çanakkale, Trablusgarp, Kafkas','Çanakkale 1915’te. Trablusgarp hangi yıldaydı?'),('Kafkas, Çanakkale, Trablusgarp','Bu sıra sondan başa gidiyor.'),'Evet: 1911, 1915, 1916.'),
 [a('Üç adımda git: Afrika kıyısı (1911), boğaz (1915), doğu dağları (1916).',ak(('Trablusgarp 1911','c-dolu'),('Çanakkale 1915','c-dolu'),('Kafkas 1916','c-dolu3')))],
 Q('Hangisi Çanakkale’den sonradır?','Muş ve Bitlis’in geri alınması',('Vatan ve Hürriyet Cemiyetinin kurulması','Bu 1906’da, Şam’daydı.'),('31 Mart Olayı','Bu 1909’daydı.'),'Evet: 1916’da, Çanakkale’den bir yıl sonra.')),
P(A4,'Soruya nereden başlarım?',[
 a('Sınavda bir kısa metin verilir ve “Bu metinden hangi özelliğe ulaşılır?” diye sorulur. Bildiğini değil, **metindeki kanıtı** ararsın.'),
 a('Örnek metin: Mustafa Kemal, Fransızcasını ilerletmek için tatillerinde ders aldı. Böylece yabancı düşünürlerin kitaplarını okuyabildi.'),
 b('Kâğıda şunu yaz.','ne yaptı? tatilde ders aldı','sonuç? yabancı kitap okudu','özellik: öğrenmeye istekli'),
 a('Şıklardan biri “iyi bir komutandır” olabilir. Doğrudur ama metinde yoktur. **Doğru bilgi, yanlış cevap** olabilir.',tb(['Şık','Metinde kanıtı'],[['öğrenmeye istekli','var: tatilde ders'],['iyi bir komutan','yok']],(140,150))),
 a('Kökte “ulaşılamaz” yazıyorsa tersini yap: Kanıtı **olmayanı** seç.')],
 Q('“Cephede bile yanında kitap taşır, boş anlarında okurdu.” Bu cümleden ne çıkar?','Okumaya önem verdiği',('Savaşı sevmediği','Cümlede böyle bir duygu yok.'),('Birkaç yabancı dil bildiği','Doğru bir bilgi ama bu cümlede kanıtı yok.'),'Evet: Kanıt, kitabı cepheye götürmesi.'),
 [b('Parmağını cümleye koy.','kanıt: yanında kitap taşır','kanıt: boş anında okur','ikisi de okumayı gösteriyor')],
 Q('“Arkadaşlarının görüşünü dinler, sonra karar verirdi.” Bu cümleden ne çıkar?','Başkalarının fikrine değer verdiği',('Tek başına hiç karar veremediği','Cümlenin sonunda karar verdiği yazıyor.'),('Tarihi çok sevdiği','Bu cümlede tarihle ilgili kanıt yok.'),'Evet: Kanıt, önce dinlemesi.')),
]

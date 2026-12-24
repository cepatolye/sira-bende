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
A1,A2,A3,A4='Altı ilke','Devlet yeniden kuruluyor','Günlük hayat değişiyor','Son adımlar'
parca=[
P(A1,'İnkılap ve ilke ne demek?',[
 a('Savaş bitti, bağımsızlık kazanıldı. Sıra ülkeyi **çağdaş** yapmaya geldi. Çağdaş, içinde yaşanan çağın gereklerine uygun demektir.'),
 a('Eski ve ihtiyacı karşılamayan bir düzeni kaldırıp yerine yenisini koymaya **inkılap** denir. Örneğin yeni harflere geçmek bir inkılaptır.'),
 a('**İlke** ise yol gösteren temel düşüncedir. “Yöneticiyi millet seçsin.” bir ilkedir.'),
 a('İlke düşüncedir, inkılap o düşüncenin yaptığı iştir.',ak(('İLKE: millet kendini yönetsin','c-dolu2'),('İNKILAP: saltanat kaldırılır','c-dolu3'))),
 a('Atatürk’ün altı ilkesi vardır. Hepsinin bir **anahtar sözü** olacak. Sınavda onu arayacağız.')],
 Q('Hangisi bir inkılaptır?','Yeni harflere geçilmesi',('Eşitliğe inanmak','Bu bir düşüncedir, yani ilkeye benzer.'),('Eski düzenin aynen sürdürülmesi','İnkılapta eski düzen değişir.'),'Evet: Eski kalktı, yenisi geldi.'),
 [a('Evde “temiz olalım” demek ilkedir. Çamaşır makinesi alıp düzen kurmak ise iştir, inkılaba benzer.')],
 Q('“Yöneticileri millet seçmelidir.” sözü nedir?','İlke',('İnkılap','İnkılap yapılmış bir iştir. Bu söz ise yol gösteren bir düşünce.'),('Antlaşma','Antlaşma devletler arasında imzalanır.'),'Evet: Yol gösteren bir düşünce.')),
P(A1,'Cumhuriyetçilik ve milliyetçilik',[
 a('**Cumhuriyetçilik**: Yöneticileri millet seçer. Yönetme gücü bir aileden ya da kişiden değil, milletten gelir.'),
 a('Anahtar sözleri: **seçim, meclis, ulusal egemenlik**. Saltanatın kaldırılması ve cumhuriyetin ilanı bu ilkeyle ilgilidir.'),
 a('**Milliyetçilik**: Milletini sevmek, birliğini, dilini ve tarihini korumaktır. Anahtar sözleri: **millî birlik, dil, tarih, bağımsızlık**.'),
 a('Atatürk milliyetçiliği başka milletleri küçük görmez. Kendini Türk milletinin parçası sayan herkesi kucaklar.',tb(['İlke','Anahtar söz','Örnek'],[['Cumhuriyet-|çilik','seçim,|meclis','cumhuriyetin|ilanı'],['Milliyet-|çilik','dil, tarih,|birlik','Türk Dil|Kurumu']],(94,94,114))),
 b('Birlikte: Türk Tarih Kurumunun kurulması hangi ilke?','neyi araştırır? Türk tarihini','anahtar söz: tarih','ilke: milliyetçilik')],
 Q('“Seçim” sözü hangi ilkeyi hatırlatır?','Cumhuriyetçilik',('Milliyetçilik','Onun anahtarları dil, tarih ve birlikti.'),('İkisini de hatırlatmaz','Birinde yöneticiyi millet seçiyordu.'),'Evet: Yöneteni millet seçer.'),
 [a('Oy sandığını gözünde canlandır: cumhuriyetçilik. Şimdi bir sözlük ve tarih kitabı düşün: milliyetçilik.')],
 Q('Türk Dil Kurumunun kurulması en çok hangi ilkeyle ilgilidir?','Milliyetçilik',('Cumhuriyetçilik','Burada seçim ya da meclis yok.'),('Hiçbir ilkeyle ilgili değil','Dil, bir ilkenin anahtar sözüydü.'),'Evet: Dil, milleti birleştirir.')),
P(A1,'Halkçılık ve devletçilik',[
 a('**Halkçılık**: Yasalar önünde herkes eşittir. Hiçbir kişiye, aileye, sınıfa ayrıcalık yoktur. Anahtar söz: **eşitlik**.'),
 a('**Devletçilik**: Halkın parasının yetmediği büyük ekonomik işleri devlet yapar. Anahtar söz: **devlet yatırımı**, örneğin fabrika.'),
 a('Adları benzer ama işleri farklı. Halkçılık **insanlar arasındaki** ilişkiye, devletçilik **ekonomiye** bakar.',tb(['İlke','Anahtar söz','Örnek'],[['Halkçılık','eşitlik','Aşar’ın|kaldırılması'],['Devletçilik','devlet|yatırımı','Sümerbank’ın|kurulması']],(94,94,114))),
 a('**Aşar**, köylünün ürününden alınan bir vergiydi. Kaldırılınca köylünün ağır yükü hafifledi. **Sümerbank** ise devletin kurduğu, kumaş gibi ürünler üreten bir kuruluştu.'),
 a('Devletçilik “özel fabrika yasak” demek değildir. Özel girişim de çalışır, yetmediği yerde devlet girer.'),
 b('Birlikte: “Bey, ağa gibi unvanlar kaldırıldı.”','unvan kime ayrıcalık verir? bazılarına','kalkınca herkes eşit','ilke: halkçılık')],
 Q('Devletin büyük bir şeker fabrikası kurması hangi ilkeyle ilgilidir?','Devletçilik',('Halkçılık','Burada eşitlik değil, ekonomik bir yatırım var.'),('Cumhuriyetçilik','Yönetim biçimiyle ilgili bir iş değil.'),'Evet: İşi devlet yapıyor, alan ekonomi.'),
 [a('İki soru sor. İnsanlar eşit mi oluyor? Halkçılık. Devlet fabrika mı kuruyor? Devletçilik.')],
 Q('Kadınlarla erkeklerin yasalar önünde eşit olması hangi ilkedir?','Halkçılık',('Devletçilik','Ekonomik bir yatırım yok.'),('Milliyetçilik','Dil ya da tarihle ilgili değil.'),'Evet: Anahtar söz eşitlik.')),
P(A1,'Laiklik ve inkılapçılık',[
 a('**Laiklik**: Devlet işleri din kurallarına göre değil, **akla ve bilime** göre yürütülür. Herkes inancında ve ibadetinde özgürdür.'),
 a('Laiklik dine karşı olmak değildir. Tersine, herkesin inancını devlet güvencesine alır.'),
 a('**İnkılapçılık**: Yapılan yenilikleri korumak ve çağa göre ilerlemeyi sürdürmektir. Anahtar söz: **sürekli yenilenme**.'),
 a('Şimdi altısı bir arada:',hr('ALTI İLKE',[('Cumhuriyetçilik|seçim','c-dolu'),('Milliyetçilik|dil, tarih','c-dolu'),('Halkçılık|eşitlik','c-dolu')],[('Devletçilik|fabrika','c-dolu3'),('Laiklik|akıl, inanç','c-dolu3'),('İnkılapçılık|yenilenme','c-dolu3')])),
 b('Bir inkılap birden çok ilkeyle ilgili olabilir: Kadınlara seçme hakkı.','seçmek → cumhuriyetçilik','erkekle eşit hak → halkçılık','ikisi birden')],
 Q('“Çağın gerisinde kalmamak için yenilenmeyi sürdürmek” hangi ilkedir?','İnkılapçılık',('Laiklik','Laikliğin anahtarı akıl, bilim ve inanç özgürlüğüydü.'),('Devletçilik','Devletçilik ekonomiyle ilgilidir.'),'Evet: Yenilenme durmaz.'),
 [a('Telefonun programı arada bir güncellenir. Güncellenmezse eskir. İnkılapçılık, toplumun güncellenmesidir.')],
 Q('Din ve vicdan özgürlüğünü hangi ilke güvence altına alır?','Laiklik',('Milliyetçilik','Onun anahtarları dil, tarih ve birlikti.'),('İnkılapçılık','Onun anahtarı yenilenmeydi.'),'Evet: Herkes inancında özgürdür.')),
P(A2,'Saltanattan cumhuriyete',[
 a('**Siyasi alan**, ülkenin nasıl yönetildiğiyle ilgilidir. İlk büyük adım **1 Kasım 1922**’de atıldı: **Saltanat kaldırıldı**. Padişahlık bitti.'),
 a('**13 Ekim 1923**’te **Ankara başkent** oldu. Meclis zaten oradaydı.'),
 a('Yeni devletin adı ve başkanı henüz belli değildi. Hükûmet kurmakta da zorlanılıyordu. **29 Ekim 1923**’te **cumhuriyet ilan edildi**.'),
 a('İlk cumhurbaşkanı Mustafa Kemal, ilk başbakan İsmet Paşa oldu.',dz(('1 Kasım 1922','Saltanat kaldırıldı'),('13 Ekim 1923','Ankara başkent oldu'),('29 Ekim 1923','Cumhuriyet ilan edildi'))),
 b('Mantığını kur.','önce eskisi kalktı: saltanat','sonra merkez belli oldu: Ankara','sonra devletin adı kondu: cumhuriyet')],
 Q('Cumhuriyetin ilanıyla ne belli oldu?','Devletin yönetim biçimi',('İzmir’in kurtuluş günü','İzmir 1922’de kurtulmuştu.'),('Ülkenin kullanacağı alfabe','Harfler 1928’de değişti.'),'Evet: Yeni devlet artık cumhuriyetti.'),
 [a('Yeni bir ev düşün. Önce eski yapı kaldırılır, sonra yeri belli olur, sonra kapısına adı yazılır.')],
 Q('Padişahlık hangi yıl kaldırıldı?','1922',('1923','1923’te cumhuriyet ilan edildi.'),('1934','Bu, Soyadı Kanunu’nun yılıdır.'),'Evet: 1 Kasım 1922.')),
P(A2,'3 Mart 1924: bir günde büyük adımlar',[
 a('**Halifelik**, bütün Müslümanların dinî önderliği sayılan makamdı. Saltanat kalkınca halifelik bir süre daha kaldı.'),
 a('Halifenin varlığı, yönetimde ikinci bir merkez olabilirdi. **3 Mart 1924**’te halifelik kaldırıldı.'),
 a('Aynı gün **Tevhid-i Tedrisat Kanunu** da kabul edildi. “Öğretimin birleştirilmesi” demektir.'),
 a('Yine o gün iki bakanlık kaldırıldı: din ve vakıf işlerine bakan **Şeriye ve Evkaf Vekâleti** ile orduya bakan **Erkânıharbiye Vekâleti**. Vekâlet, bakanlık demektir. Böylece ordu siyasetten uzaklaştı.',hr('3 Mart 1924',[('halifelik|kalktı','c-dolu'),('öğretim|birleşti','c-dolu3'),('iki vekâlet|kalktı','c-dolu')])),
 b('En sık yanlış: İkisi aynı gün kalktı sanmak.','saltanat: 1 Kasım 1922','halifelik: 3 Mart 1924','arada bir yıldan uzun süre var')],
 Q('Halifeliğin kaldırılması en çok hangi ilkeyle ilgilidir?','Laiklik',('Devletçilik','Ekonomiyle ilgili bir iş değil.'),('Milliyetçilik','Dil ya da tarihle ilgili bir düzenleme yok.'),'Evet: Devlet düzeni akla ve bilime dayandı.'),
 [a('Tek arabada iki direksiyon olursa yol karışır. Yönetimde tek direksiyon kalsın diye halifelik kaldırıldı.')],
 Q('Halifelikle aynı gün hangi kanun çıktı?','Tevhid-i Tedrisat',('Soyadı Kanunu','Soyadı Kanunu 1934’tedir.'),('Kabotaj Kanunu','Kabotaj 1926’dadır.'),'Evet: Öğretim de 3 Mart 1924’te birleşti.')),
P(A2,'Yeni yasalar: hukuk alanı',[
 a('**Hukuk**, toplum düzenini sağlayan yasaların tümüdür. Osmanlı’nın son döneminde birden çok mahkeme ve kural bir aradaydı. Bu, karışıklık yaratıyordu.'),
 a('1924’te yeni bir **anayasa** kabul edildi. Anayasa, devletin temel yasasıdır.'),
 a('1926’da **Türk Medeni Kanunu** kabul edildi. Medeni kanun; evlenme, boşanma, miras gibi konuları düzenler. İsviçre’nin kanunu örnek alındı.'),
 a('Kadın ve erkek aile hayatında eşit hakka kavuştu.',tb(['Konu','Medeni Kanun ile'],[['evlilik','resmî nikâh, tek eş'],['boşanma','kadına da hak'],['miras','eşit pay'],['mahkeme','tanıklıkta eşitlik']],(110,180))),
 a('Dikkat: Medeni Kanun kadınlara **oy hakkı vermedi**. O hak daha sonra, ayrı yasalarla geldi.')],
 Q('Türk Medeni Kanunu neyi düzenler?','Evlenme, boşanma ve mirası',('Milletvekili seçimlerini','Seçim hakları ayrı yasalarla düzenlendi.'),('Gemilerin yük ve yolcu taşımasını','Bu, Kabotaj Kanunu’nun konusudur.'),'Evet: Aile hayatıyla ilgilidir.'),
 [a('Bir insanın hayatını düşün: evlenir, belki boşanır, miras bırakır. Bu olayların kurallarını Medeni Kanun yazar.')],
 Q('Hangisi Medeni Kanun’la gelen bir haktır?','Mirasta kadın-erkek eşitliği',('Kadınların milletvekili seçilmesi','Bu hak 1934’te verildi.'),('Herkesin soyadı alması','Bunun ayrı bir kanunu vardır, 1934.'),'Evet: Aile hukukunda eşitlik sağlandı.')),
P(A2,'Kadınların siyasi hakları',[
 a('**Siyasi hak**, seçme ve seçilme hakkıdır. Kadınlar bu hakkı üç adımda aldı.'),
 a('Önce yaşadığı yerin yönetimi, en sonunda bütün ülkenin meclisi.',dz(('1930','belediye seçimleri'),('1933','köyde muhtarlık seçimleri'),('1934','milletvekili seçimleri'))),
 b('Aklında böyle tut.','kent: 1930','köy: 1933','ülke: 1934'),
 a('Türk kadını bu hakkı bazı Avrupa ülkelerindeki kadınlardan önce kazandı.')],
 Q('Kadınlar milletvekili seçme ve seçilme hakkını hangi yıl kazandı?','1934',('1926','1926’da Medeni Kanun kabul edildi.'),('1930','1930’daki hak belediye seçimleri içindi.'),'Evet: Üç adımın sonuncusu.'),
 [a('Merdiven gibi düşün: kentin belediyesi, köyün muhtarı, ülkenin meclisi. En üst basamak 1934.')],
 Q('İlk verilen siyasi hak hangi seçimle ilgiliydi?','Belediye',('Milletvekili','Bu en son verilen haktı.'),('Muhtarlık','Muhtarlık ikinci adımdı, 1933.'),'Evet: 1930’da.')),
P(A3,'Okul ve harfler: eğitim ve kültür',[
 a('Osmanlı’nın son döneminde medrese, devlet okulu, yabancı okul ayrı ayrı şeyler öğretiyordu. Aynı kentin gençleri farklı düşüncelerle yetişiyordu.'),
 a('**Tevhid-i Tedrisat** (1924) bütün okulları Millî Eğitim Bakanlığına bağladı. Eğitimde birlik sağlandı.'),
 a('**1 Kasım 1928**’de Arap harflerinin yerine **yeni Türk harfleri** kabul edildi. Türkçenin seslerine uygun, öğrenmesi daha hızlıydı.'),
 a('Yetişkinlere okuma yazma öğretmek için **Millet Mektepleri** açıldı. Mustafa Kemal’e **Başöğretmen** unvanı verildi. 24 Kasım bu yüzden Öğretmenler Günü’dür.'),
 a('**Türk Tarih Kurumu** (1931) ve **Türk Dil Kurumu** (1932) kuruldu. Dilimiz ve tarihimiz araştırıldı.',ak(('1924: öğretim birleşti','c-dolu'),('1928: yeni harfler','c-dolu2'),('1931-1932: tarih ve dil kurumları','c-dolu3'))),
 b('Harf İnkılabı’nın amacını bulalım.','yeni harf Türkçeye uygun','öğrenmek kısa sürer','okuryazar sayısı artar')],
 Q('Millet Mektepleri ne için açıldı?','Halka yeni harfleri öğretmek için',('Subay yetiştirmek için','Bunu harp okulları yapar.'),('Köylerden daha çok vergi toplamak için','Mektep okul demektir; vergiyle ilgisi yok.'),'Evet: Her yaştan yurttaş katıldı.'),
 [a('“Mektep” okul demekti. “Millet Mektepleri” milletin okulları. Yani yalnız çocukların değil, büyüklerin de okulu.')],
 Q('Tevhid-i Tedrisat neyi sağladı?','Öğretimde birliği',('Denizlerde taşıma hakkını','Bu, Kabotaj Kanunu’nun işidir.'),('Yeni harflere geçişi','Harfler dört yıl sonra, 1928’de değişti.'),'Evet: Bütün okullar tek bakanlığa bağlandı.')),
P(A3,'Giyim, takvim, soyadı: toplumsal alan',[
 a('**Toplumsal alan**, insanların günlük yaşayışıdır: ne giydiği, saati nasıl okuduğu, birbirine nasıl seslendiği.'),
 a('1925’te **Şapka Kanunu** çıktı. Aynı yıl **tekke, zaviye ve türbeler** kapatıldı. Tekke ve zaviye, tarikatların toplandığı yerlerdi.'),
 a('1925’te **takvim ve saat**, 1931’de **ölçüler** değişti. Arşın yerine metre, okka yerine kilogram geldi. Başka ülkelerle alışveriş rahatladı.'),
 a('1934’te **Soyadı Kanunu** çıktı. Resmî işlerdeki ad karışıklığı bitti. Meclis, Mustafa Kemal’e **Atatürk** soyadını verdi.',tb(['Eski','Yeni'],[['arşın','metre'],['okka','kilogram'],['lakap','soyadı'],['fes','şapka']],(130,150))),
 b('Birlikte: Ölçülerin değişmesi neye yaradı?','ülkeler aynı birimi kullanır','hesap çevirmek gerekmez','ticaret hızlanır')],
 Q('Soyadı Kanunu hangi sorunu çözdü?','Resmî işlerde adların karışmasını',('Okulların ayrı program izlemesini','Bunu Tevhid-i Tedrisat çözdü.'),('Yabancı gemilerin limanlarımızda yük taşımasını','Bunu Kabotaj Kanunu çözdü.'),'Evet: Her ailenin bir soyadı oldu.'),
 [a('Sınıfta üç Ayşe varsa öğretmen soyadıyla çağırır. 1934’ten önce bütün ülke, soyadı olmayan bir sınıf gibiydi.')],
 Q('Okkadan kilograma geçmek hangi alandadır?','Toplumsal alan',('Siyasi alan','Siyasi alan yönetimle ilgilidir.'),('Hukuk alanı','Hukuk alanında anayasa ve Medeni Kanun vardı.'),'Evet: Günlük hayatı kolaylaştırdı.')),
P(A3,'Tarla, deniz, fabrika: ekonomi alanı',[
 a('Savaştan çıkan ülke yoksuldu. Cumhuriyetten önce, Şubat 1923’te **İzmir İktisat Kongresi** toplandı. İktisat, ekonomi demektir. Amaç **ekonomik bağımsızlıktı**.'),
 a('**1925**’te **Aşar vergisi** kaldırıldı. Köylünün yükü hafifledi.'),
 a('**1926**’da **Kabotaj Kanunu** yürürlüğe girdi. Türk limanları arasında yük ve yolcu taşıma hakkı Türk gemilerinin oldu. 1 Temmuz bu yüzden denizcilik bayramıdır.'),
 a('**1927**’de **Teşvik-i Sanayi Kanunu** ile fabrika kuracaklara kolaylık sağlandı. “Teşvik” özendirme demektir.'),
 a('Ama halkın yeterli parası yoktu. 1929’da dünya ekonomik bunalıma girdi. 1930’larda devlet, **Birinci Beş Yıllık Sanayi Planı** ile fabrikaları kendisi kurdu.',ak(('1927: özel girişim desteklenir','c-dolu'),('para yetmez, bunalım gelir','c-dolu'),('devlet fabrika kurar: devletçilik','c-dolu3'))),
 b('Kanunu, yararlananla eşleştir.','Aşar’ın kalkması → çiftçi','Kabotaj → denizci','Teşvik-i Sanayi → fabrika kuran')],
 Q('Kabotaj Kanunu ne sağladı?','Kendi limanlarımızda Türk gemilerinin taşıma yapmasını',('Çiftçiden alınan ürün vergisinin kaldırılmasını','Bu, Aşar’ın kaldırılmasıdır.'),('Fabrika kuranlara arazi ve vergi kolaylığı verilmesini','Bu, Teşvik-i Sanayi Kanunu’dur.'),'Evet: Kazanç ülkede kaldı.'),
 [a('Üç resim düşün: buğday başağı (Aşar), gemi (Kabotaj), baca (sanayi). Soruda hangi resim geçiyorsa kanun odur.')],
 Q('Aşar’ın kaldırılması en çok kimi rahatlattı?','Çiftçiyi',('Gemi sahiplerini','Onları ilgilendiren kanun Kabotaj’dı.'),('Subayları','Aşar, tarladaki üründen alınırdı.'),'Evet: Ürün vergisi kalktı.')),
P(A4,'Hangi inkılap, hangi alan?',[
 a('Bir soru sınavda çok sevilir: “Hangisi farklı alandadır?” Çözüm şu: **Neyi değiştirdi?** diye sor.'),
 a('Yönetimse siyasi. Yasaysa hukuk. Okul, dil, tarihse eğitim-kültür. Günlük yaşamsa toplumsal. Kazançsa ekonomik.',tb(['Alan','Örnekler'],[['siyasi','saltanat, cumhuriyet,|halifelik'],['hukuk','1924 Anayasası,|Medeni Kanun'],['eğitim-kültür','harfler, TTK, TDK'],['toplumsal','şapka, ölçü, soyadı'],['ekonomik','Aşar, Kabotaj']],(110,196))),
 a('TTK, Türk Tarih Kurumunun; TDK, Türk Dil Kurumunun kısaltmasıdır.'),
 b('Dene: Şapka, soyadı, Kabotaj, ölçüler. Hangisi farklı?','şapka, soyadı, ölçüler: günlük yaşam','Kabotaj: taşımadan kazanç','farklı olan: Kabotaj'),
 a('Hepsinin adında “kanun” geçebilir. Adına değil, **konusuna** bak. Soyadı Kanunu hukuk değil, toplumsal alanda sayılır.')],
 Q('Hangisi siyasi alandadır?','Halifeliğin kaldırılması',('Ölçülerin değişmesi','Günlük yaşamla ilgilidir: toplumsal.'),('Aşar vergisinin kaldırılması','Vergiyle ilgilidir: ekonomik.'),'Evet: Yönetimle ilgili bir makamdı.'),
 [a('Beş çekmeceli bir dolap düşün. Eline aldığın her inkılaba “Sen neyi değiştirdin?” de, cevabına göre çekmeceye koy.')],
 Q('Hangisi eğitim ve kültür alanındadır?','Türk Tarih Kurumunun kurulması',('Teşvik-i Sanayi Kanunu','Fabrikalarla ilgili: ekonomik.'),('Ankara’nın yeni devletin başkenti olması','Yönetim merkeziyle ilgili: siyasi.'),'Evet: Tarih araştırmaları kültür alanıdır.')),
P(A4,'Yılları birlikte dizelim',[
 a('Bu konunun şeridi. Hepsini ezberleme, dört direği bil: **1922, 1923, 1924, 1928**.',dz(('1922','Saltanat kaldırıldı'),('1923','Ankara, cumhuriyet'),('1924','Halifelik, öğretim birliği'),('1925','Aşar, şapka, takvim'),('1926','Medeni Kanun, Kabotaj'),('1928','Yeni Türk harfleri'),('1931','Ölçüler, TTK'),('1934','Soyadı, kadınlara|milletvekilliği'))),
 a('Mantık yine yardım eder: Önce yönetim değişti, sonra yasalar ve günlük yaşam.'),
 b('Dene: Harfler mi önce, halifelik mi?','halifelik 1924','harfler 1928','önce halifelik')],
 Q('Hangi sıra doğrudur?','Saltanat, cumhuriyet, yeni harfler',('Cumhuriyet, saltanat, yeni harfler','Padişahlık sürerken cumhuriyet olur muydu?'),('Yeni harfler, saltanat, cumhuriyet','Harfler 1928’de değişti, en sonda olmalı.'),'Evet: 1922, 1923, 1928.'),
 [a('Yılları merdivene yaz: 22 saltanat gitti, 23 cumhuriyet geldi, 24 halifelik gitti. Üç yıl, üç büyük adım.')],
 Q('Hangisi en son gerçekleşti?','Soyadı Kanunu',('Halifeliğin kaldırılması','Yılı 1924.'),('Medeni Kanun','Yılı 1926.'),'Evet: Yılı 1934.')),
P(A4,'Soruya nereden başlarım?',[
 a('Soruların çoğu şöyledir: Kısa bir metin verir, “Bu gelişme hangi ilkeyle ilgilidir?” der. Önce metindeki **anahtar sözü** bul.'),
 a('Örnek metin: Devlet, halkın kuramadığı büyüklükte bir kâğıt fabrikası kurdu. İşçilere okuma yazma kursu da açtı.'),
 b('İkiye böl.','fabrikayı devlet kuruyor → devletçilik','okuma yazma kursu → ayrıntı','asıl iş fabrika: devletçilik'),
 a('Şıklarda “en çok” sözüne dikkat et. Bir inkılap birkaç ilkeyle ilgili olabilir. Sen metnin **ağırlık verdiğini** seç.',tb(['Metindeki söz','İlke'],[['seçim, meclis','cumhuriyetçilik'],['dil, tarih, birlik','milliyetçilik'],['eşitlik','halkçılık'],['devlet fabrikası','devletçilik'],['akıl, inanç özgürlüğü','laiklik'],['yenilenmek','inkılapçılık']],(160,140))),
 a('Anahtar söz bulamazsan “Bundan kim, nasıl yararlandı?” diye sor. Cevap seni ilkeye götürür.')],
 Q('“Kanun önünde hiçbir aileye ayrıcalık tanınamaz.” Bu cümle hangi ilkeyi anlatır?','Halkçılık',('Laiklik','İnançla ya da devletin dayandığı temelle ilgili bir söz yok.'),('İnkılapçılık','Yenilenmeden söz edilmiyor.'),'Evet: Ayrıcalık yoksa eşitlik vardır.'),
 [b('Sözü tersine çevir.','ayrıcalık yok','demek ki herkes eşit','eşitliğin ilkesi: halkçılık')],
 Q('“Yurttaşlar, kendilerini yönetecek vekilleri oylarıyla belirler.” Bu cümle hangi ilkeyi anlatır?','Cumhuriyetçilik',('Devletçilik','Cümlede ekonomi yok.'),('Milliyetçilik','Dil, tarih ya da birlikten söz edilmiyor.'),'Evet: Anahtar söz oy, yani seçim.')),
]

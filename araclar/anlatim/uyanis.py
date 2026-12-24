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
A1,A2,A3,A4,A5='Büyük savaş','Ateşkes ve işgaller','Uyanış yolu','Meclis dönemi','Son adımlar'
parca=[
P(A1,'Savaş neden çıktı?',[
 a('1800’lerde Avrupa’da çok sayıda fabrika kuruldu. Fabrikaya **ham madde** gerekir: demir, pamuk, kömür. Yapılan malı satacak **pazar** da gerekir.'),
 a('Devletler ham madde ve pazar için başka ülkelere göz dikti. Aynı yeri isteyenler birbirine rakip oldu.'),
 a('Herkes silahlandı, kendine ortak aradı. Milliyetçilik akımı da gerginliği artırdı.',hr('Gerginlik',[('ham madde,|pazar yarışı','c-dolu'),('silahlanma','c-dolu'),('milliyetçilik','c-dolu3')])),
 a('28 Haziran 1914’te Avusturya-Macaristan’ın tahta geçecek prensi Saraybosna’da öldürüldü. Savaş bu olayın ardından başladı.'),
 b('Asıl neden ile kıvılcımı ayır.','asıl neden: yıllardır süren rekabet','kıvılcım: Saraybosna suikastı')],
 Q('Saraybosna suikastı savaş için neydi?','Kıvılcım',('Tek neden','Yalnız bir suikast dünyayı savaşa sürüklemezdi; gerginlik önceden vardı.'),('Sonuç','Suikast savaştan önce oldu, sonuç olamaz.'),'Evet: Gerginlik vardı, bu olay savaşı başlattı.'),
 [a('Kuru otları düşün. Bir kıvılcım düşer, hepsi tutuşur. Kuru otlar yılların rekabeti, kıvılcım suikasttır.')],
 Q('Hangisi savaşın asıl nedenlerindendir?','Ham madde ve pazar yarışı',('Mondros Ateşkesi','Ateşkes savaşın sonundadır.'),('Ankara’da TBMM’nin açılması','Meclis savaştan sonra, 1920’de açıldı.'),'Evet: Sanayileşen devletler rakip oldu.')),
P(A1,'İki blok ve Osmanlı Devleti',[
 a('Ortak hareket eden devletler topluluğuna **blok** denir. Savaşta iki blok vardı: **İttifak** ve **İtilaf**.'),
 a('Bu ikisi çok karışır. Tabloya bak.',tb(['İttifak','İtilaf'],[['Almanya|Avusturya-Macaristan|Osmanlı Devleti|Bulgaristan','İngiltere|Fransa|Rusya|İtalya (1915’te geçti)']],(150,150))),
 a('Osmanlı Devleti, kaybettiği toprakları geri almak istiyordu. Almanya’nın savaşı kazanacağını düşünüyordu.'),
 a('İki Alman gemisi Osmanlı’ya sığındı. Adları **Yavuz** ve **Midilli** yapıldı. Bu gemiler Karadeniz’de Rus limanlarını bombaladı. Böylece Osmanlı savaşa girdi.'),
 b('İpucu: İttifak’ta hangi devletler?','Almanya’yı hatırla','Osmanlı Almanya’nın yanında','öyleyse Osmanlı da İttifak’ta')],
 Q('Osmanlı Devleti hangi blokta savaştı?','İttifak',('İtilaf','İtilaf’ta İngiltere, Fransa ve Rusya vardı; bunlar karşı taraftı.'),('Hiçbirinde, tarafsız kaldı','Yavuz ve Midilli olayıyla savaşa girdi.'),'Evet: Almanya’nın yanındaydı.'),
 [a('Adlardaki harfe bak: İ**tt**ifak’ta iki t yan yana durur. Osmanlı ile Almanya’yı da yan yana iki t gibi düşün. İtilaf’ta t tektir, o karşı taraftır.')],
 Q('Hangisi İtilaf Devletleri’ndendir?','İngiltere',('Almanya','Almanya İttifak’ın önde gelen devletiydi.'),('Bulgaristan','Bulgaristan İttifak’a katıldı.'),'Evet: İngiltere, Fransa ve Rusya İtilaf’taydı.')),
P(A1,'Cepheler: saldırı mı, savunma mı?',[
 a('İki ordunun savaştığı bölgeye **cephe** denir. Düşman toprağına ilerlemek için açılırsa **taarruz**, kendi yurdunu korumak için açılırsa **savunma** cephesidir.'),
 a('Osmanlı’nın iki taarruz cephesi vardı: **Kafkas** (Rusya’ya karşı) ve **Kanal** (İngiltere’ye karşı).'),
 a('Kafkas’ta kış ortasında Sarıkamış’a saldırıldı. Soğuk ve hastalık yüzünden çok asker şehit oldu. Kanal ise Mısır’daki Süveyş Kanalı’dır; orada da sonuç alınamadı.'),
 a('Savunma cepheleri: **Çanakkale, Irak, Suriye-Filistin, Hicaz-Yemen**.',tb(['Taarruz','Savunma'],[['Kafkas|Kanal','Çanakkale|Irak|Suriye-Filistin|Hicaz-Yemen']],(130,160))),
 a('Galiçya, Romanya ve Makedonya’ya da asker gitti. Amaç, savaş ortaklarına yardım etmekti.'),
 b('Birlikte: Irak hangi tür?','Irak o zaman kimin toprağı? Osmanlı’nın','kendi toprağını koruyor','tür: savunma')],
 Q('Hangisi taarruz cephesidir?','Kafkas',('Çanakkale','Orada kendi boğazımızı koruduk.'),('Hicaz-Yemen','Orada kendi toprağımızı savunduk.'),'Evet: Kafkas ve Kanal taarruzdu.'),
 [a('İki **K** saldırıdır: **K**afkas, **K**anal. Osmanlı’nın kendi toprağında açılan ötekiler savunmadır.')],
 Q('Kanal Cephesi’nde karşı taraf hangi devletti?','İngiltere',('Rusya','Rusya, Kafkas’taki karşı taraftı.'),('Almanya','Almanya savaş ortağımızdı.'),'Evet: Mısır’da İngiltere vardı.')),
P(A1,'Çanakkale neyi değiştirdi?',[
 a('İtilaf Devletleri Boğaz’ı geçip İstanbul’u almak, Rusya’ya yardım ulaştırmak istiyordu.'),
 a('**18 Mart 1915**’te donanmaları Boğaz’ı geçemedi. Sonra karaya asker çıkardılar, orada da başaramadılar.'),
 a('Rusya beklediği yardımı alamadı. Ülkede sıkıntı büyüdü, 1917’de yönetim değişti ve Rusya savaştan çekildi.',ak(('Boğaz geçilemez','c-dolu3'),('Rusya’ya yardım gidemez','c-dolu'),('Rusya’da sıkıntı büyür','c-dolu'),('Rusya savaştan çekilir','c-dolu2'))),
 a('Çanakkale savaşı uzattı. Mustafa Kemal’in tanınmasını sağladı. Çok ağır kayıplar da verdik.'),
 a('Bu bir cephe zaferiydi. Osmanlı Devleti büyük savaşın **tamamını** ise kaybetti. İkisini karıştırma.')],
 Q('Boğaz’ın geçilememesi Rusya’yı nasıl etkiledi?','Beklediği yardımı alamadı',('Savaşı kısa sürede kazandı','Tersine, sıkıntısı büyüdü ve savaştan çekildi.'),('İstanbul’u aldı','İstanbul bu cephede korundu.'),'Evet: Yol kapalı kaldı, yardım gitmedi.'),
 [a('Bir köprü düşün. Köprü kapanırsa karşı köye un gitmez. Boğaz o köprü, karşı köy Rusya’dır.')],
 Q('Donanmanın Boğaz’ı geçemediği tarih hangisidir?','18 Mart 1915',('30 Ekim 1918','Bu, Mondros’un tarihidir.'),('23 Nisan 1920','Bu, Meclis’in açıldığı gündür.'),'Evet: 18 Mart, Çanakkale Zaferi günüdür.')),
P(A2,'Mondros: silahlar sustu, kapı açıldı',[
 a('Osmanlı Devleti **30 Ekim 1918**’de **Mondros Ateşkes Antlaşması**’nı imzaladı. Ateşkes, silahların susmasıdır. Barış ise sonra yapılır.'),
 a('Şartlar çok ağırdı. Ordu **terhis** edilecekti, yani askerler evine gönderilecekti. Silahlar teslim edilecek, Boğazlar açılacaktı.'),
 a('En tehlikelisi **7. madde**ydi: İtilaf Devletleri, güvenliklerini tehdit eden bir durum olursa istedikleri **stratejik** yeri işgal edebilecekti. Stratejik, savaşta önemli demektir.'),
 b('Bu madde neden tehlikeli?','tehdit var mı, kim karar verecek? onlar','hangi yer? istedikleri yer','sonuç: her yer işgale açık'),
 a('**24. madde** de doğudaki altı ili ilgilendiriyordu: Oralarda karışıklık çıkarsa işgal edilebilecekti.',tb(['Madde','Ne getirdi?'],[['ordu','terhis edildi'],['7. madde','her yer işgale açık'],['24. madde','doğuda altı il|tehlikede']],(110,180)))],
 Q('7. madde neden tehlikeliydi?','İşgale her yerde gerekçe bulunabilirdi',('Osmanlı ordusunu çok büyütüyordu','Ordu büyümedi, askerler evine gönderildi.'),('Meclisin Ankara’da açılmasını istiyordu','Antlaşmada böyle bir şey yoktu.'),'Evet: Karar da yorum da onlara kalmıştı.'),
 [a('Bir ev sahibi sözleşmeye şöyle yazmış: “Uygun gördüğüm zaman eve girerim.” Kapının anahtarı senden çıkmıştır. 7. madde böyleydi.')],
 Q('Mondros nasıl bir antlaşmadır?','Ateşkes',('Barış','Barış antlaşması sonra gelir. Mondros silahları susturdu.'),('Dostluk','Şartları ağırdı, dostluk antlaşması değildi.'),'Evet: Mondros bir ateşkestir.')),
P(A2,'İşgaller başlıyor',[
 a('Mondros’un hemen ardından işgaller başladı. **İşgal**, bir ülkenin başka bir ülkenin toprağına askerle yerleşmesidir.'),
 a('İngiltere Musul’a girdi. Fransa Adana yöresine, İtalya Antalya yöresine asker çıkardı. Antep, Urfa, Maraş önce İngiltere’nin, sonra Fransa’nın işgaline uğradı.',tb(['İşgalci','Bölge'],[['İngiltere','Musul'],['Fransa','Adana, sonra|Antep, Urfa, Maraş'],['İtalya','Antalya'],['Yunanistan','İzmir']],(120,170))),
 a('**15 Mayıs 1919**’da Yunan ordusu **İzmir**’e çıktı. Gazeteci Hasan Tahsin işgale ilk karşı koyanlardandı.'),
 a('İzmir’in işgali halkı ayağa kaldırdı. Birçok kentte **miting**, yani açık hava toplantısı yapıldı. İstanbul’daki Sultanahmet mitingi çok kalabalıktı.'),
 b('Neden-sonuç kuralım.','neden: İzmir işgal edildi','sonuç 1: mitingler','sonuç 2: silahlı direniş arttı')],
 Q('15 Mayıs 1919’da işgal edilen kent hangisidir?','İzmir',('Ankara','Ankara’ya daha sonra Meclis kurulacak.'),('Musul','Musul’a 1918’de İngiltere girdi.'),'Evet: Yunan ordusu İzmir’e çıktı.'),
 [a('Takvime iki gün yaz: 15 Mayıs İzmir’in işgali, 19 Mayıs Samsun’a çıkış. Aralarında yalnız dört gün var.')],
 Q('İzmir’in işgali halkta ne yarattı?','Ortak bir tepki',('Büyük bir rahatlama','Mitingler rahatlamayı değil, tepkiyi gösterir.'),('İlgisizlik','Yurdun birçok yerinde insanlar meydanlara çıktı.'),'Evet: Mitingler ve direniş çoğaldı.')),
P(A2,'Halk örgütleniyor',[
 a('Ordu dağılmış, İstanbul Hükûmeti etkisiz kalmıştı. Halk kendi başının çaresine bakmaya başladı.'),
 a('Silahlı direniş birliklerine **Kuvâ-yı Milliye** denildi. “Millî kuvvetler” demektir. Düşmanı oyaladı, zaman kazandırdı.'),
 a('Bir de **cemiyetler**, yani dernekler kuruldu. Bölgelerinin haklarını yazıyla, toplantıyla savundular.',tb(['Yararlı cemiyet','Bölgesi'],[['Trakya Paşaeli','Trakya'],['Kilikyalılar','Adana'],['İzmir Müdafaa-i|Hukuk','İzmir'],['Doğu Anadolu|Müdafaa-i Hukuk','doğu illeri']],(160,120))),
 a('“Müdafaa-i Hukuk” hakları savunma demektir. Bu cemiyetlerin güçlü yanı halktan doğmaları, eksik yanı **ayrı ayrı** çalışmalarıydı.'),
 a('**Zararlı** cemiyetler de vardı. Kimi yurdu bölmek, kimi İngiltere gibi bir devletin korumasına girmek istiyordu. Örnek: İngiliz Muhipleri Cemiyeti.')],
 Q('Yararlı cemiyetlerin eksik yanı neydi?','Aralarında birlik olmaması',('İşgalcileri açıkça desteklemeleri','İşgale karşı kurulmuşlardı.'),('Halktan kopuk olmaları','Tersine, halkın içinden çıktılar.'),'Evet: Her biri yalnız kendi bölgesine bakıyordu.'),
 [a('On kişi ağır bir taşı ayrı ayrı iterse taş oynamaz. Aynı anda iterse oynar. Cemiyetler de birleşmeyi bekliyordu.')],
 Q('Kuvâ-yı Milliye nedir?','Halkın silahlı direniş birlikleri',('İtilaf Devletleri’nin donanması','Bu, işgalci tarafın gücüdür.'),('Mondros’u hazırlayan kurul','Kuvâ-yı Milliye Mondros’tan sonra, işgallere karşı doğdu.'),'Evet: Millî kuvvetler demektir.')),
P(A3,'Samsun ve Havza: ilk çağrı',[
 a('Mustafa Kemal **19 Mayıs 1919**’da Samsun’a çıktı. Resmî görevi **ordu müfettişliğiydi**: bölgedeki karışıklığı incelemek. Asıl amacı milleti kurtuluş için örgütlemekti.'),
 a('Bölgeyi inceledi. Karışıklığın nedeninin Türkler olmadığını İstanbul’a bildirdi.'),
 a('28 Mayıs 1919’da **Havza Genelgesi**’ni yayımladı. **Genelge**, birçok yere aynı anda gönderilen resmî yazıdır.'),
 a('Havza’da şunu istedi: İşgaller mitinglerle, telgraflarla protesto edilsin; bu sırada kimseye zarar verilmesin.',ak(('Havza Genelgesi','c-dolu2'),('mitingler ve telgraflar','c-dolu'),('halk işgallerin farkına varır','c-dolu3'))),
 b('Havza’yı tek sözle hatırla.','ne istedi? protesto','neden? ulusal bilinç uyansın')],
 Q('Havza Genelgesi’nde halktan ne istendi?','İşgalleri protesto etmesi',('Vergi vermesi','Genelgede böyle bir istek yoktu.'),('Yeni harfleri kısa sürede öğrenmesi','Harf İnkılabı 1928’dedir.'),'Evet: Miting ve telgraflarla.'),
 [a('Havza bir **çalar saat** gibidir: Uyan, işgali gör, sesini çıkar. Plan ise bir sonraki durakta yapılacak.')],
 Q('Mustafa Kemal Samsun’a hangi görevle gitti?','Ordu müfettişi',('Meclis başkanı','Meclis bir yıl sonra açılacak.'),('Askerî ataşe','Ataşeliği 1913’te Sofya’daydı.'),'Evet: Resmî görevi buydu.')),
P(A3,'Amasya: gerekçe, amaç, yöntem',[
 a('**22 Haziran 1919**’da **Amasya Genelgesi** yayımlandı. Millî Mücadele’nin planı burada ortaya kondu.'),
 a('Önce sorun söylendi: Vatanın bütünlüğü, milletin bağımsızlığı **tehlikededir**. İstanbul Hükûmeti görevini yapamıyor. Buna **gerekçe** denir, yani neden.'),
 a('Sonra çözüm söylendi: Milletin bağımsızlığını yine milletin **azim ve kararı** kurtaracaktır.'),
 b('Bu cümleyi ikiye bölelim.','amaç: bağımsızlığı kurtarmak','yöntem: milletin azim ve kararı','yani: iş millete düşüyor'),
 a('Sivas’ta ulusal bir kongre toplanması istendi. **Kongre**, temsilcilerin bir araya gelip karar aldığı büyük toplantıdır.',tb(['Soru','Amasya’nın cevabı'],[['Neden?','vatan tehlikede'],['Ne için?','bağımsızlık'],['Nasıl?','milletin azim ve|kararıyla']],(100,190)))],
 Q('“Vatanın bütünlüğü tehlikededir.” cümlesi mücadelenin nesidir?','Gerekçesi',('Yöntemi','Yöntem “nasıl?” sorusuna cevap verir. Bu cümle bir sorunu söylüyor.'),('Sonucu','Mücadele daha yeni başlıyordu.'),'Evet: “Neden?” sorusunun cevabı.'),
 [a('Doktoru düşün. “Hastasın” der: gerekçe. “İyileşeceksin” der: amaç. “Bu ilacı içeceksin” der: yöntem. Amasya da böyle üç şey söyler.')],
 Q('Kurtuluşun yöntemi hangi sözde vardır?','Milletin azim ve kararı',('İstanbul Hükûmeti görevini yapamıyor','Bu bir sorundur, gerekçedir.'),('Vatan tehlikededir','Bu da gerekçedir. “Nasıl?” diye sor.'),'Evet: Millet kendi kendini kurtaracak.')),
P(A3,'Erzurum Kongresi: bölgeden ulusa',[
 a('Mustafa Kemal geri çağrıldı ama dönmedi. Temmuz 1919’da askerlikten **ayrıldı**. Artık resmî yetkisi yoktu, millete güveniyordu.'),
 a('**23 Temmuz 1919**’da **Erzurum Kongresi** başladı. Yalnız **doğu illerinden** temsilciler geldi. Mustafa Kemal başkan seçildi.'),
 a('Kararlar ise bütün yurdu ilgilendiriyordu: Millî sınırlar içinde vatan bir bütündür, bölünemez.'),
 a('**Manda ve himaye** kabul edilemez, denildi. Manda ve himaye, güçlü bir devletin yönetimi ya da koruması altına girmektir.'),
 a('Kararları uygulamak için **Temsil Heyeti** kuruldu. Heyet, kurul demektir.',tb(['Erzurum','Özelliği'],[['toplanış','bölgesel'],['kararlar','ulusal'],['yeni kurul','Temsil Heyeti']],(120,160))),
 b('En çok sorulan nokta:','kim geldi? doğu illeri → bölgesel','karar kimin için? bütün vatan → ulusal')],
 Q('Erzurum Kongresi için hangisi doğrudur?','Toplanışı bölgesel, kararları ulusaldır',('Toplanışı ulusal, kararları bölgeseldir','İkisi yer değiştirmiş. Kimler geldi, bir daha düşün.'),('Toplanışı ve kararları yalnızca bölgeseldir','Kararlarda “vatan bir bütündür” deniyor.'),'Evet: Doğudan toplandı, bütün yurt için karar aldı.'),
 [a('Bir sınıfın öğrencileri toplanıp bütün okul için bir karar önerirse toplantı sınıfın, karar okulundur. Erzurum da böyle.')],
 Q('“Manda” ne demektir?','Güçlü bir devletin yönetimine girmek',('Kendi meclisini kurmak','Bu bağımsızlığın işaretidir, mandanın tersi.'),('Komşu ülkelerle serbestçe ticaret yapmak','Ticaret yapan ülke bağımsız kalabilir.'),'Evet: Bu yüzden reddedildi.')),
P(A3,'Sivas Kongresi: herkes bir arada',[
 a('**4 Eylül 1919**’da **Sivas Kongresi** başladı. Bu kez bütün yurdu temsil etmek üzere toplanıldı. Hem toplanışı hem kararları **ulusaldır**.'),
 a('Dağınık cemiyetler tek adla birleşti: **Anadolu ve Rumeli Müdafaa-i Hukuk Cemiyeti**.'),
 a('Temsil Heyeti artık **bütün yurdu** temsil ediyordu. Manda düşüncesi kesin olarak reddedildi.',ak(('dağınık cemiyetler','c-dolu'),('Sivas Kongresi','c-dolu2'),('tek cemiyet, tek ses','c-dolu3'))),
 a('Ekim 1919’da İstanbul Hükûmeti’nin temsilcisi Amasya’ya gelip Temsil Heyeti’yle görüştü. Demek ki hükûmet bu kurulu **tanımış** oldu.'),
 b('İki kongreyi karşılaştır.','Erzurum: bölgesel toplandı, heyeti kurdu','Sivas: ulusal toplandı, heyeti genişletti','ortak: ikisi de mandayı reddetti')],
 Q('Cemiyetler nerede birleştirildi?','Sivas Kongresi’nde',('Erzurum Kongresi’nde','Orada yalnız doğu illeri vardı.'),('Havza Genelgesi’yle','Havza’da protesto istendi.'),'Evet: Tek cemiyet çatısı altında.'),
 [a('Küçük dereleri düşün. Her biri ayrı akarken güçsüzdür. Sivas, derelerin birleşip ırmak olduğu yerdir.')],
 Q('Erzurum ve Sivas’ın ortak kararı hangisidir?','Mandanın reddedilmesi',('Cumhuriyetin ilan edilmesi','Cumhuriyet 1923’te ilan edildi.'),('Mondros’un imzalanması','Mondros kongrelerden önceydi, 1918’de.'),'Evet: İkisi de tam bağımsızlık istedi.')),
P(A4,'Misakımillî: millî yemin',[
 a('27 Aralık 1919’da Temsil Heyeti **Ankara**’ya geldi. Ankara güvenliydi, demir yolu ve telgraf bağlantısı vardı.'),
 a('İstanbul’da son Osmanlı **Mebusan Meclisi** toplandı. Mebus, milletvekili demektir.'),
 a('Bu meclis **28 Ocak 1920**’de **Misakımillî**’yi kabul etti. “Millî yemin” demektir.'),
 a('Misakımillî’nin iki ana düşüncesi vardır: Millî **sınırlarımız** bellidir. Bağımsızlığımızı engelleyen siyasi, adli ve mali **sınırlamalar** kabul edilemez.',hr('Misakımillî',[('millî sınırlar','c-dolu'),('tam bağımsızlık','c-dolu3')],h=34)),
 a('İtilaf Devletleri buna **16 Mart 1920**’de İstanbul’u resmen işgal ederek karşılık verdi. Meclis basıldı, çalışamaz oldu.'),
 b('En sık yanlış: “Misakımillî’yi TBMM kabul etti.”','Misakımillî: Ocak 1920','TBMM’nin açılışı: Nisan 1920','demek ki kabul eden: Mebusan Meclisi')],
 Q('Misakımillî’yi kim kabul etti?','Son Osmanlı Mebusan Meclisi',('TBMM','TBMM üç ay kadar sonra açıldı.'),('Erzurum Kongresi','Kongre 1919’daydı.'),'Evet: 28 Ocak 1920’de, İstanbul’da.'),
 [a('Zinciri kur: yemin edildi, karşı taraf kızdı, İstanbul işgal edildi, meclis kapandı. Sıradaki halka: yeni bir meclis.')],
 Q('İstanbul’un resmen işgali neyin ardından geldi?','Misakımillî’nin kabulünün',('TBMM’nin açılmasının','TBMM işgalden sonra açıldı.'),('Sevr’in imzalanmasının','Sevr aynı yılın ağustosunda imzalandı.'),'Evet: Ocak’ta kabul, Mart’ta işgal.')),
P(A4,'TBMM açılıyor',[
 a('İstanbul’daki meclis kapanınca Mustafa Kemal illere yazı gönderdi: Ankara’da olağanüstü yetkili bir meclis toplanacak, temsilci seçin.'),
 a('**23 Nisan 1920**’de **Türkiye Büyük Millet Meclisi** açıldı. Kısaca **TBMM** denir. Mustafa Kemal başkan seçildi.'),
 a('Artık ülkenin kaderine millet, temsilcileri aracılığıyla karar veriyordu. Buna **ulusal egemenlik** denir.',ak(('Mebusan Meclisi basılır','c-dolu'),('illerden temsilci istenir','c-dolu'),('TBMM açılır, 23 Nisan 1920','c-dolu3'))),
 a('Meclis hem yasa yapıyor hem uyguluyordu. Yetkilerin tek yerde toplanmasına **güçler birliği** denir. Savaşta hızlı karar almak için gerekliydi.'),
 b('Birlikte: TBMM’nin açılması neyi gösterir?','kim seçti? millet','kim karar veriyor? milletin vekilleri','sonuç: ulusal egemenlik')],
 Q('TBMM hangi kentte açıldı?','Ankara',('İstanbul','İstanbul o sırada resmen işgal altındaydı.'),('Sivas','Sivas’ta kongre toplandı, meclis değil.'),'Evet: 23 Nisan 1920’de Ankara’da.'),
 [a('23 Nisan’da neyi kutluyorsun? Adında ikisi de var: Ulusal Egemenlik ve Çocuk Bayramı. “Ulusal egemenlik” Meclis’in açılışıdır.')],
 Q('“Ulusal egemenlik” ne demektir?','Yönetme gücünün millette olması',('Yönetme gücünün padişahta olması','Bu, kişi egemenliğidir.'),('Yabancı bir devletin yönetmesi','Bu, mandaya benzer.'),'Evet: Millet kendini yönetir.')),
P(A4,'Ayaklanmalar ve Sevr',[
 a('TBMM açılınca bazı bölgelerde ayaklanmalar çıktı. Nedenleri çeşitliydi: İstanbul Hükûmeti’nin ve işgalcilerin kışkırtması, bazı Kuvâ-yı Milliyecilerin düzenli orduya girmek istememesi gibi.'),
 a('Meclis önlem aldı: **Hıyanet-i Vataniye Kanunu**, yani vatana ihanet yasası çıkarıldı. **İstiklal Mahkemeleri** kuruldu.'),
 a('Halka doğru haberi **Anadolu Ajansı** ulaştırıyordu. Ayaklanmalar bastırıldı ama savaşın uzamasına yol açtı.'),
 a('**10 Ağustos 1920**’de Osmanlı temsilcileri **Sevr Barış Antlaşması**’nı imzaladı. Yurdun büyük bölümü paylaştırılıyordu.'),
 a('Sevr’i milletin temsilcilerinden oluşan bir meclis onaylamadı. TBMM onu tanımadı. Uygulanamayan bir antlaşma olarak kaldı.',tb(['','Mondros','Sevr'],[['tarih','1918','1920'],['tür','ateşkes','barış|(uygulanmadı)'],['TBMM','henüz yok','tanımadı']],(76,104,116)))],
 Q('TBMM Sevr’e nasıl davrandı?','Tanımadığını ilan etti',('Hiç tartışmadan onayladı','Yurdu paylaştıran bir antlaşmayı kabul etmedi.'),('Kendisi imzaladı','İmzalayan, Osmanlı temsilcileriydi.'),'Evet: Sevr’i yok saydı.'),
 [a('Evini senden habersiz satmaya kalkan birinin attığı imzayı kabul eder misin? Meclis de milletin onayı olmayan imzayı tanımadı.')],
 Q('Ayaklanmalar Millî Mücadele’yi nasıl etkiledi?','Savaşın uzamasına yol açtı',('Düzenli orduyu çok güçlendirdi','Güç içeride harcandı, zayıflattı.'),('Hiç etkilemedi','Asker ve zaman harcandı.'),'Evet: Güç içeride bölündü.')),
P(A5,'Bütün yolu tek şeritte görelim',[
 a('Bu konunun soruları çoğu zaman sırayı bilip bilmediğine bakar. Şeridi yukarıdan aşağı oku.',dz(('30 Ekim 1918','Mondros'),('15 Mayıs 1919','İzmir’in işgali'),('19 Mayıs 1919','Samsun'),('Haziran 1919','Amasya Genelgesi'),('Temmuz 1919','Erzurum Kongresi'),('Eylül 1919','Sivas Kongresi'),('Ocak 1920','Misakımillî'),('Nisan 1920','TBMM'),('Ağustos 1920','Sevr'))),
 a('Yılı unutsan da mantığı kur: önce işgal, sonra çağrı, sonra toplantı, sonra meclis.'),
 b('Dene: Sivas mı önce, Misakımillî mi?','Sivas: 1919 sonbaharı','Misakımillî: 1920 kışı','önce Sivas')],
 Q('Hangi sıra doğrudur?','Amasya, Erzurum, Sivas',('Erzurum, Amasya, Sivas','Kongreler, genelgede yapılan çağrıdan sonradır.'),('Sivas, Erzurum, Amasya','Bu sıra sondan başa gidiyor.'),'Evet: Haziran, Temmuz, Eylül.'),
 [a('Baş harflerle aklında tut: **S**amsun, **H**avza, **A**masya, **E**rzurum, **S**ivas. Karadeniz’den içeri doğru bir yol.')],
 Q('Hangisi TBMM’nin açılmasından sonradır?','Sevr Antlaşması',('Misakımillî','Misakımillî Ocak 1920’de, açılıştan öncedir.'),('Mondros Ateşkesi','Mondros 1918’dedir.'),'Evet: Sevr, Ağustos 1920’de imzalandı.')),
P(A5,'Soruya nereden başlarım?',[
 a('Soruda bir karar metni verilir, “Bu hangisine aittir?” diye sorulur. Her durağın bir **anahtar sözü** vardır. Onu ara.',tb(['Durak','Anahtar söz'],[['Havza','miting, protesto'],['Amasya','azim ve karar'],['Erzurum','doğu illeri, ulusal karar'],['Sivas','birleşme, bütün yurt'],['Misakımillî','sınır, bağımsızlık']],(110,190))),
 a('Örnek: “Bütün cemiyetler tek çatı altında toplanmıştır. Manda reddedilmiştir.” Bu hangi durak?'),
 b('Adım adım bakalım.','manda reddi: Erzurum’da da Sivas’ta da var','bu ipucu tek başına yetmez','cemiyetlerin birleşmesi: yalnız Sivas','cevap: Sivas Kongresi'),
 a('Demek ki iki yerde de geçen bilgi ayırt etmez. **Yalnız birinde olan** bilgiyi bul.'),
 a('“Çıkarılamaz” sorularında ise her şık için metne parmak bas. Parmağın boşta kalan şık cevaptır.')],
 Q('“Doğu illerinden gelen temsilciler, vatanın bir bütün olduğuna karar verdi.” Bu hangi duraktır?','Erzurum Kongresi',('Sivas Kongresi','Sivas’a yalnız doğudan değil, bütün yurdu temsil etmek üzere gelindi.'),('Havza Genelgesi','Havza’da toplantı değil, protesto çağrısı vardı.'),'Evet: Anahtar söz “doğu illeri”.'),
 [b('Anahtar sözü bul.','kim geldi? doğu illeri','karar ne için? bütün vatan','bölgesel toplanış, ulusal karar')],
 Q('“İşgaller mitinglerle, telgraflarla kınanmalıdır.” Bu hangi duraktır?','Havza Genelgesi',('Misakımillî','Orada sınırlar ve bağımsızlık anlatılır.'),('Amasya Genelgesi','Onun anahtarı “azim ve karar”dı.'),'Evet: Anahtar söz “miting”.')),
]

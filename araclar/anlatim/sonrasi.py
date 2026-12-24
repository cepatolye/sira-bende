from ortak import *
import textwrap
def tablo(sat,ust=None,w=(150,150),f=14):
    o=[];y=6;x0=(320-sum(w))/2
    for r in ([ust] if ust else [])+sat:
        W=[textwrap.wrap(c,int((w[j]-8)/(f*.52))) for j,c in enumerate(r)];n=max(map(len,W));h=n*(f+4)+12;x=x0
        for j,c in enumerate(W):
            o.append(R(x,y,w[j],h,'c-dolu' if r is ust else 'c-cizgi',0));o+=[T(x+w[j]/2,y+h/2+5+(k-(len(c)-1)/2)*(f+4),t,f) for k,t in enumerate(c)];x+=w[j]
        y+=h
    return S(y+6,*o)
def akis(*x):
    # yukarıdan aşağı neden-sonuç: kutu, ok, kutu
    o=[];y=6
    for i,m in enumerate(x):
        m,c=m if isinstance(m,tuple) else (m,[B1,B2,B3][i%3])
        s=textwrap.wrap(m,35);h=len(s)*20+12;o.append(R(20,y,280,h,c));o+=[T(160,y+21+k*20,t,14) for k,t in enumerate(s)];y+=h
        if i<len(x)-1:o+=[L(160,y+2,160,y+16),L(155,y+11,160,y+17),L(165,y+11,160,y+17)];y+=20
    return S(y+6,*o)
def zaman(*x):
    # yukarıdan aşağı zaman şeridi: (tarih, olay)
    o=[];y=8;ys=[]
    for t,m in x:
        s=textwrap.wrap(m,26);h=len(s)*19+11;o.append(R(108,y,206,h,'c-cizgi'));o+=[T(116,y+20+k*19,z,14,a='start') for k,z in enumerate(s)]
        ys.append(y+h/2);o.append(T(76,y+h/2+5,t,14,a='end'));y+=h+8
    return S(int(y),L(92,ys[0],92,ys[-1]),*[f"<circle class='c-dolu2' cx='92' cy='{v:g}' r='6'/>" for v in ys],*o)
def harita(orta,*x):
    # kavram haritası: solda başlık, sağda dallar
    ks=[textwrap.wrap(m,25) for m in x];hs=[len(k)*19+11 for k in ks];top=sum(hs)+8*(len(hs)-1);m0=8+top/2
    bs=textwrap.wrap(orta,12);o=[];y=8
    for i,(k,h) in enumerate(zip(ks,hs)):
        o+=[L(106,m0,122,y+h/2),R(122,y,192,h,[B1,B3][i%2])]+[T(130,y+20+j*19,z,14,a='start') for j,z in enumerate(k)];y+=h+8
    H=len(bs)*19+16;o.append(R(4,m0-H/2,102,H,B2));o+=[T(55,m0-H/2+22+j*19,z,14) for j,z in enumerate(bs)]
    return S(int(max(y,m0+H/2+6)),*o)
B1_,B2_,B3_,B4_='Atatürk’ün vefatı ve eserleri','II. Dünya Savaşı','Çok partili hayata geçiş','Hepsi birlikte'
parca=[
P(B1_,'10 Kasım 1938',[
 a('Atatürk’ün hastalığı 1937’den sonra kendini gösterdi, 1938’de ağırlaştı. Hasta olduğu hâlde ülke işlerini, özellikle **Hatay** konusunu bırakmadı.'),
 a('Tedavisi İstanbul’da **Dolmabahçe Sarayı**’nda sürdü.'),
 a('**10 Kasım 1938** sabahı saat dokuzu beş geçe orada vefat etti. Vefat etmek, ölmek demenin saygılı biçimidir.'),
 a('Cenazesi Ankara’ya götürüldü. Önce geçici olarak **Etnografya Müzesi**’ne kondu.'),
 a('Onun için **Anıtkabir** yapıldı. 1953’te, 10 Kasım günü buraya taşındı.',zaman(('10 Kas. 1938','İstanbul, Dolmabahçe Sarayı: vefatı'),('Kas. 1938','Ankara, Etnografya Müzesi: geçici mezar'),('10 Kas. 1953','Ankara, Anıtkabir')))],
 q('Atatürk nerede vefat etti?',['Anıtkabir’de','Dolmabahçe Sarayı’nda','Etnografya Müzesi’nde'],1,['Anıtkabir mezarının bulunduğu yerdir, sonradan yapıldı.','Burası cenazesinin geçici olarak konduğu yerdir.'],'Evet: İstanbul’da, 10 Kasım 1938’de.'),
 [b('Üç yer, üç iş.','Dolmabahçe: vefat ettiği yer','Etnografya Müzesi: geçici mezar','Anıtkabir: bugünkü mezarı')],
 q('Atatürk’ün bugünkü mezarı nerededir?',['Anıtkabir, Ankara','Dolmabahçe Sarayı, İstanbul','Etnografya Müzesi, Ankara'],0,['Burada vefat etti ama mezarı burada değil.','1953’e kadar burada kaldı, sonra taşındı.'],'Evet: 1953’te Anıtkabir’e taşındı.')),
P(B1_,'Dünya ne dedi, yönetim nasıl sürdü?',[
 a('Vefat haberi yalnız Türkiye’yi değil, dünyayı da üzdü. Birçok ülke cenaze törenine temsilci gönderdi. Yabancı gazeteler ondan övgüyle söz etti.'),
 a('Bu bize şunu gösterir: Atatürk’e **başka milletler de** saygı duyuyordu. Bir zamanlar savaştığı ülkeler bile törene katıldı.'),
 a('Peki devlet ne oldu? Ertesi gün, 11 Kasım 1938’de Meclis toplandı ve **İsmet İnönü**’yü cumhurbaşkanı seçti.',akis('10 Kasım: Atatürk vefat etti','11 Kasım: Meclis toplandı','İsmet İnönü cumhurbaşkanı seçildi')),
 a('Kavga, karışıklık olmadı. Demek ki kurulan düzen kişiye bağlı değildi; **cumhuriyet kurumları** çalışıyordu.'),
 a('Atatürk varlığını da millete bıraktı. Çiftliklerini sağlığında devlete bağışladı. Vasiyetinde **Türk Tarih Kurumu** ile **Türk Dil Kurumu**’na gelir ayırdı.')],
 q('Cumhurbaşkanının hemen ertesi gün Mecliste seçilmesi neyi gösterir?',['Devlet düzeninin kesintisiz sürdüğünü','Saltanatın geri geldiğini','Meclisin kapatıldığını'],0,['Saltanatta seçim olmaz; burada Meclis seçti.','Meclis kapanmadı, tersine toplanıp seçim yaptı.'],'Evet: kurumlar işlemeye devam etti.'),
 [a('Bir okul düşün. Müdür ayrılıyor ama ertesi gün dersler yine başlıyor. Çünkü okulun düzeni var. Devlette de böyle oldu.')],
 q('Atatürk’ün Türk Tarih ve Türk Dil Kurumuna gelir bırakması neye önem verdiğini gösterir?',['Ticarete','Tarih ve dil çalışmalarına','Askerliğe'],1,['Bu kurumlar ticaret yapmaz, araştırma yapar.','Bu kurumlar askerî değildir.'],'Evet: bilim ve kültüre verdiği değer.')),
P(B1_,'Atatürk’ün eserleri: Nutuk',[
 a('Atatürk yalnız asker ve devlet adamı değildi, **yazardı** da. En ünlü eseri **Nutuk**’tur. Nutuk, “söylev, uzun konuşma” demektir.'),
 a('1927’de, Cumhuriyet Halk Fırkasının kurultayında bu konuşmayı altı gün boyunca kendisi okudu. **Kurultay**, büyük toplantı demektir.'),
 a('Nutuk, **1919’da Samsun’a çıkışla** başlar, 1927’ye kadar olanları anlatır.'),
 a('Olayları yaşayan kişi anlatıyor ve belgeler gösteriyor. Bu yüzden tarihçiler için **birinci elden kaynaktır**. Yani bilgi, olayı yaşayandan gelir.'),
 a('**Gençliğe Hitabe** ile biter. Hitabe, sesleniş demektir. Atatürk orada cumhuriyeti gençlere emanet eder.',harita('Nutuk','Okunduğu yıl: 1927','Anlattığı dönem: 1919-1927','Sonu: Gençliğe Hitabe','Birinci elden kaynak'))],
 q('Nutuk hangi olayla başlar?',['Cumhuriyetin ilanıyla','Atatürk’ün doğumuyla','1919’da Samsun’a çıkışla'],2,['Cumhuriyetin ilanı kitabın içinde, daha sonra anlatılır.','Nutuk bir çocukluk anısı kitabı değildir.'],'Evet: Millî Mücadele’nin başlangıcı.'),
 [b('Kısa kart.','ne: uzun konuşma, sonra kitap','kim: Atatürk','ne zaman okundu: 1927','nereden nereye: 1919’dan 1927’ye')],
 q('Hangi olay Nutuk’ta **anlatılamaz**?',['1920’de Meclisin açılması','1934’teki Balkan Antantı','1922’de saltanatın kaldırılması'],1,['1920, 1919 ile 1927 arasındadır.','1922, 1919 ile 1927 arasındadır.'],'Evet: 1934, Nutuk’un okunmasından sonradır.')),
P(B1_,'Öteki eserleri',[
 a('Atatürk’ün başka kitapları da var. Adından konusunu çoğu zaman anlayabilirsin.'),
 a('Tabloya bak.',tablo([['Geometri','matematik terimleri'],['Vatandaş İçin Medeni Bilgiler','vatandaşın hak ve görevleri'],['Zabit ve Kumandan ile Hasbihal','askerlik, komutanlık']],['Eser','Konusu'],w=(156,148))),
 a('**Geometri** kitabında bugün kullandığımız sözcükler var: üçgen, açı, dikdörtgen. Eskiden üçgene “müselles” denirdi. Atatürk dersi **anlaşılır Türkçeye** kavuşturdu.'),
 a('**Vatandaş İçin Medeni Bilgiler** okullarda okutulsun diye hazırlandı. Demokrasi, özgürlük, vergi, seçim gibi konuları anlatır.'),
 a('**Zabit ve Kumandan ile Hasbihal** askerlik üzerinedir. Zabit subay, hasbihal sohbet demektir.')],
 q('Üçgen, açı gibi Türkçe terimler hangi eserinde yer alır?',['Nutuk','Geometri','Zabit ve Kumandan ile Hasbihal'],1,['Nutuk 1919 ile 1927 arasındaki olayları anlatır.','Bu eser askerlikle ilgilidir.'],'Evet: matematik terimlerini Türkçeleştirdi.'),
 [a('Kitabın adına bak. Medeni bilgiler: vatandaşlık. Zabit, kumandan: asker. Geometri: şekiller. Nutuk: söylev, yani yaşananlar.')],
 q('Vatandaşın hak ve görevlerini anlatan eser hangisidir?',['Vatandaş İçin Medeni Bilgiler','Geometri','Zabit ve Kumandan ile Hasbihal'],0,['Bu kitap matematik terimleriyle ilgilidir.','Bu kitap askerlikle ilgilidir.'],'Evet: okullar için hazırlanmıştı.')),
P(B2_,'II. Dünya Savaşı nasıl başladı?',[
 a('I. Dünya Savaşı 1918’de bitti. Yenilen Almanya’ya çok **ağır** bir antlaşma imzalatıldı. Almanya bunu değiştirmek istiyordu.'),
 a('1929 ekonomik krizi işsizliği artırdı. Bazı ülkelerde baskıcı yönetimler güçlendi. Almanya, İtalya ve Japonya yeni topraklar almaya yöneldi.'),
 a('**1 Eylül 1939**’da Almanya, Polonya’ya saldırdı. İngiltere ile Fransa Almanya’ya savaş açtı. II. Dünya Savaşı başladı.',akis('Ağır antlaşmalar ve ekonomik kriz','Almanya, İtalya, Japonya yayılmak istedi','1939: Almanya Polonya’ya saldırdı','II. Dünya Savaşı başladı')),
 a('İki taraf oluştu. **Mihver:** Almanya, İtalya, Japonya. **Müttefik:** İngiltere, Fransa, sonradan Sovyetler Birliği ve ABD.',tablo([['Almanya, İtalya, Japonya','İngiltere, Fransa, Sovyetler Birliği, ABD']],['Mihver Devletleri','Müttefik Devletler'])),
 a('Savaş 1945’te Müttefiklerin kazanmasıyla bitti. Milyonlarca insan öldü, şehirler yıkıldı.')],
 q('II. Dünya Savaşı hangi olayla başladı?',['Japonya’nın teslim olmasıyla','Türkiye’nin savaş ilanıyla','Almanya’nın Polonya’ya saldırmasıyla'],2,['Bu, savaşın sonunda, 1945’te oldu.','Türkiye 1945’te, savaş biterken ilan etti.'],'Evet: 1 Eylül 1939.'),
 [b('Mihver’i üç adla tut.','Almanya','İtalya','Japonya','ötekiler: Müttefik')],
 q('Hangisi Mihver Devletleri’ndendir?',['İtalya','İngiltere','ABD'],0,['İngiltere Müttefikler arasındaydı.','ABD sonradan Müttefiklerin yanında savaşa girdi.'],'Evet: Almanya, İtalya ve Japonya.')),
P(B2_,'Türkiye savaşın dışında kalmak istiyor',[
 a('Savaş Türkiye’nin kapısına kadar geldi: Yunanistan ve Bulgaristan Alman ordusunun denetimine girdi. Ama Türkiye **savaşmadı**. Peki nasıl?'),
 a('Yöneticiler I. Dünya Savaşı’nın acısını yaşamıştı. Ülke yorgundu, ordunun silahı eskiydi. Amaç belliydi: **savaşın dışında kalmak**.'),
 a('Bunun için iki tarafla da konuşuldu. Türkiye 1939’da İngiltere ve Fransa ile **yardımlaşma** antlaşması yaptı.'),
 a('1941’de Almanya ile **saldırmazlık** antlaşması yaptı. Saldırmazlık: Birbirimize saldırmayacağız sözü.',harita('Denge siyaseti','1939: İngiltere ve Fransa ile antlaşma','1941: Almanya ile saldırmazlık','Amaç: savaşa girmemek')),
 a('Bir tarafa bütünüyle bağlanmadan iki tarafı da idare etmeye **denge siyaseti** denir.')],
 q('Türkiye’nin savaş yıllarındaki asıl amacı neydi?',['Yeni topraklar kazanmak','Savaşın dışında kalmak','Mihver Devletleri’ne katılmak'],1,['Türkiye’nin toprak kazanma isteği yoktu.','Almanya ile saldırmazlık sözü verildi, yanında savaşılmadı.'],'Evet: iki tarafla da dengeli ilişki kuruldu.'),
 [a('İki arkadaşın kavga ediyor, ikisi de seni yanına çekiyor. Sen ikisiyle de konuşuyor ama kavgaya girmiyorsun. Denge siyaseti buna benzer.')],
 q('Saldırmazlık antlaşması ne demektir?',['Birlikte savaşma sözü','Toprak satma sözleşmesi','Birbirine saldırmama sözü'],2,['Birlikte savaşma sözüne ittifak denir.','Adında satışla ilgili bir şey yok.'],'Evet: adı üstünde, saldırmazlık.')),
P(B2_,'Baskı, görüşmeler ve 1945 kararı',[
 a('Müttefikler Türkiye’nin kendi yanlarında savaşa girmesini istedi. İngiltere Başbakanı Churchill 1943 başında **Adana**’da İnönü ile görüştü.'),
 a('Aynı yılın sonunda **Kahire**’de yeniden görüşüldü. Türkiye, ordusunun silah eksiğini öne sürdü ve zaman kazandı.'),
 a('1944’te savaşın sonu görünmeye başladı. Türkiye Almanya ile ilişkilerini kesti.'),
 a('**Şubat 1945**’te Türkiye, Almanya ve Japonya’ya savaş ilan etti. Ama cepheye asker gitmedi, **çatışma olmadı**.'),
 a('Öyleyse neden ilan etti? Savaştan sonra kurulacak **Birleşmiş Milletler**’in kuruluş toplantısına, savaş ilan eden devletler çağrılacaktı.',akis('BM’nin kuruluş toplantısı yapılacak','Şart: savaş ilan etmiş olmak','Türkiye savaş ilan etti (1945)','Türkiye BM’nin kurucu üyesi oldu')),
 a('**Birleşmiş Milletler (BM)**, dünya barışını korumak için 1945’te kurulan örgüttür. Milletler Cemiyeti’nin yerini aldı.')],
 q('Türkiye 1945’te neden savaş ilan etti?',['Birleşmiş Milletler’in kuruluşuna katılmak için','Almanya’dan toprak almak için','Ülkeye saldırı olduğu için'],0,['Toprak isteği yoktu, çatışma da olmadı.','Türkiye’ye saldırı olmadı.'],'Evet: şart buydu, Türkiye kurucu üye oldu.'),
 [b('İki bilgiyi birlikte tut.','savaş ilan etti: evet','cephede savaştı: hayır','amaç: BM toplantısı')],
 q('Hangisi II. Dünya Savaşı’nda Türkiye için doğrudur?',['Savaş boyunca cephede savaştı','Savaş ilan etti ama çatışmaya girmedi','Hiçbir devletle görüşmedi'],1,['Türk ordusu bu savaşta cephede çarpışmadı.','Adana ve Kahire’de önemli görüşmeler yapıldı.'],'Evet: ilan 1945’te, savaşın sonundaydı.')),
P(B2_,'Savaşmadık ama sıkıntı çektik',[
 a('Türkiye savaşa girmedi. Yine de saldırı olabilir diye çok sayıda erkek **askere alındı**.'),
 a('Köyde tarlayı ekecek kişi azaldı. Buğday üretimi düştü. Dışarıdan mal getirmek de zorlaştı.',akis('Erkekler askere alındı','Tarlada çalışan azaldı','Üretim düştü, fiyatlar arttı','Ekmek karneye bağlandı')),
 a('**Karne**: Kişinin günde ne kadar ekmek alabileceğini gösteren belge. Paran olsa da karnen kadar alırdın. Amaç, az olan ekmeği herkese paylaştırmaktı.'),
 a('Geceleri **karartma** yapıldı: Uçaklar şehri görmesin diye pencereler örtülür, ışıklar kısılırdı.'),
 a('Devlet artan masraf için yeni vergiler koydu: şehirde **Varlık Vergisi**, köyde ürünlerden alınan **Toprak Mahsulleri Vergisi**. Ayrıca **Millî Korunma Kanunu** ile ekonomiye el atıldı.')],
 q('Ekmeğin karneye bağlanmasının nedeni hangisidir?',['Ekmeğin çok bol olması','Az olan ekmeği paylaştırma isteği','Halkın ekmek yemek istememesi'],1,['Bol olsaydı sınır koymaya gerek kalmazdı.','İhtiyaç vardı; sorun ekmeğin az olmasıydı.'],'Evet: üretim düşünce paylaştırma gerekti.'),
 [a('Evde altı kişi, dört dilim ekmek var. Herkes istediği kadar alırsa birileri aç kalır. Kişi başına pay belirlersin. Karne de payı belirledi.')],
 q('Savaş yıllarında tarım üretimi niçin azaldı?',['Çalışabilecek erkekler askere alındığı için','Köylere fabrika kurulduğu için','Türkiye topraklarını kaybettiği için'],0,['O yıllarda böyle yaygın bir değişim yaşanmadı.','Türkiye toprak kaybetmedi, savaşa da girmedi.'],'Evet: tarlada çalışacak kişi azaldı.')),
P(B3_,'Neden 1945’te çok partili hayat?',[
 a('Hatırlayalım: 1924’te TCF, 1930’da SCF kurulmuştu. İki deneme de kısa sürdü. 1930’dan 1945’e kadar Mecliste etkili tek parti **CHP** idi.'),
 a('**CHP**, Cumhuriyet Halk Fırkası’nın yeni adıdır. Fırka sözü 1935’te “parti” oldu.'),
 a('**Dış neden:** Savaşı demokrasiyle yönetilen ülkelerin çoğunlukta olduğu taraf kazandı. Türkiye BM üyesi oldu, Batı’ya yaklaştı. Demokrasi güç kazandı.'),
 a('**İç neden:** Savaş yıllarının sıkıntısı ve vergiler halkı yormuştu. Halk ve bazı milletvekilleri değişim istiyordu.',harita('Çok partili hayata geçiş','Dış neden: dünyada demokrasi güçlendi','Dış neden: BM üyeliği','İç neden: savaş sıkıntısı','İç neden: değişim isteği')),
 a('Cumhurbaşkanı İnönü de bir muhalefet partisine ihtiyaç olduğunu söyledi. Yol açıldı.')],
 q('Hangisi çok partili hayata geçişin **dış** nedenidir?',['Yüksek vergiler','Halkın geçim sıkıntısı','Savaşı kazananlar arasında demokrasilerin öne çıkması'],2,['Vergiler ülkenin içindeki bir konudur.','Geçim sıkıntısı ülkenin içindeki bir konudur.'],'Evet: bu, dünyadaki bir gelişmedir.'),
 [b('Nedeni ayır.','olay ülke içinde mi? iç neden','olay dünyada mı? dış neden','BM üyeliği: dış')],
 q('Hangisi çok partili hayata geçişin **iç** nedenidir?',['Savaş yıllarının halkı yoran sıkıntıları','Birleşmiş Milletler’in kurulması','ABD’nin savaşa girmesi'],0,['BM dünya çapında bir örgüttür, dış gelişmedir.','Bu, dünyadaki bir gelişmedir.'],'Evet: ülke içinde yaşanan bir durumdu.')),
P(B3_,'Yeni partiler: MKP ve DP',[
 a('1945’te iş insanı Nuri Demirağ, **Millî Kalkınma Partisi**’ni kurdu. Kısaltması MKP. Böylece çok partili döneme geçildi.'),
 a('MKP seçimlerde etkili olamadı. Asıl güçlü rakip hemen ardından, 1946’nın başında geldi.'),
 a('7 Ocak 1946’da **Demokrat Parti** kuruldu. Kısaltması DP. Kurucuları CHP’den ayrılan dört kişiydi: Celal Bayar, Adnan Menderes, Fuat Köprülü, Refik Koraltan.'),
 a('İki “ilk”i ayır.',tablo([['MKP','1945','kalıcı dönemin ilk partisi'],['DP','1946','1950’de iktidara gelen parti']],w=(54,60,190))),
 a('Hatırla: Cumhuriyetin **ilk muhalefet partisi** TCF’ydi, 1924. MKP ise **1945 sonrası** dönemin ilk muhalefet partisidir.')],
 q('1945’te kurulan ve çok partili dönemi başlatan parti hangisidir?',['Demokrat Parti','Serbest Cumhuriyet Fırkası','Millî Kalkınma Partisi'],2,['Demokrat Parti daha sonra, 1946’da kuruldu.','Bu parti 1930’da kurulup kapandı.'],'Evet: Nuri Demirağ kurdu.'),
 [a('Harfe değil yıla bak: 1945 MKP, 1946 DP. Önce Millî Kalkınma, sonra Demokrat.')],
 q('Demokrat Partinin kurucularından biri kimdir?',['Celal Bayar','Nuri Demirağ','Ali Fethi Okyar'],0,['O, Millî Kalkınma Partisi’ni kurdu.','O, 1930’da Serbest Cumhuriyet Fırkası’nı kurdu.'],'Evet: üç arkadaşıyla birlikte CHP’den ayrıldı.')),
P(B3_,'1946 ve 1950 seçimleri',[
 a('Seçimde iki işe bakılır: **Oy nasıl atılıyor?** Gizli mi, açık mı? **Oy nasıl sayılıyor?** Herkesin gözü önünde mi, kapalı kapı ardında mı?'),
 a('**Gizli oy**: Kime verdiğini kimse görmez, korkmadan seçersin. **Açık sayım**: Sayanları herkes görür, hile zorlaşır.'),
 a('1946’da cumhuriyet döneminin birden çok partili ilk genel seçimi yapıldı. Ama **açık oy, gizli sayım** vardı. Bu yüzden çok tartışıldı.'),
 a('1950’de kural değişti: **gizli oy, açık sayım**. Seçimler yargıçların denetimine verildi.',tablo([['Oy verme','açık','gizli'],['Sayım','gizli','açık'],['Kazanan','CHP','DP']],['','1946','1950'],w=(100,96,96))),
 a('14 Mayıs 1950 seçimini Demokrat Parti kazandı. İktidar **seçimle, barış içinde** el değiştirdi. Celal Bayar cumhurbaşkanı, Adnan Menderes başbakan oldu.')],
 q('Güvenilir bir seçimde hangisi olmalıdır?',['Gizli oy, açık sayım','Açık oy, gizli sayım','Açık oy, sayım yok'],0,['Oy açık olunca seçmen baskı görebilir, sayım gizli olunca güven azalır.','Sayım olmadan sonuç bilinemez.'],'Evet: 1950 seçimi böyle yapıldı.'),
 [a('Sınıf başkanı seçimini düşün. Kâğıda gizlice yazıp katlarsın: gizli oy. Öğretmen kâğıtları herkesin önünde tek tek okur: açık sayım.')],
 q('1950 seçiminin önemi nedir?',['İlk siyasi partinin kurulması','İktidarın seçimle el değiştirmesi','Türkiye’nin savaşa girmesi'],1,['İlk parti 1923’te kurulan Halk Fırkası’dır.','Savaş 1945’te bitmişti.'],'Evet: CHP’den DP’ye, halkın oyuyla geçti.')),
P(B4_,'Her şey sırayla',[
 a('Bu konu üç bölümdü: vefat, savaş, çok partili hayat. Tek şeritte birleştirelim.',zaman(('1938','Atatürk vefat etti, İnönü cumhurbaşkanı'),('1939','II. Dünya Savaşı başladı'),('1941','Almanya ile saldırmazlık'),('1945','Savaş bitti, BM ve MKP kuruldu'),('1946','DP kuruldu, seçim yapıldı'),('1950','DP seçimi kazandı'))),
 b('Bağları kur.','savaş bitti: demokrasi güçlendi','demokrasi güçlendi: yeni partiler','yeni partiler: 1946 ve 1950 seçimi'),
 a('**1945** kilit yıldır: savaşın sonu, BM, MKP. Üçü de bu yılda.')],
 q('Hangi sıra doğrudur?',['DP kuruldu, savaş başladı, savaş bitti','Savaş başladı, savaş bitti, DP kuruldu','Savaş bitti, DP kuruldu, savaş başladı'],1,['DP 1946’da, savaş 1939’da. DP daha sonra.','Bir savaş başlamadan bitmez.'],'Evet: 1939, 1945, 1946.'),
 [a('Üç kutu çiz. Birincisi 1938: vefat. İkincisi 1939 ile 1945 arası: savaş. Üçüncüsü 1945’ten sonrası: partiler ve seçimler.')],
 q('Hangisi 1945 yılında olmuştur?',['Demokrat Partinin seçimi kazanması','Birleşmiş Milletler’in kurulması','II. Dünya Savaşı’nın başlaması'],1,['Bu, 1950’de oldu.','Savaş 1939’da başladı.'],'Evet: savaşın bittiği yıl kuruldu.')),
P(B4_,'Sınavdaki gibi: Anıyı okumak',[
 a('Sınavda bir anı ya da gazete haberi verilir. Senden hangi durumu anlattığını bulman istenir.'),
 a('Örnek: “Annem sabah erkenden kâğıdımızı alıp fırına giderdi. Dört kişiydik, kâğıtta yazan kadar ekmek verirlerdi. Akşam olunca pencereye koyu renk battaniye gererdik.”'),
 b('İpuçlarını işaretle.','kâğıtta yazan kadar ekmek: karne','pencereye battaniye: karartma','ikisi de savaş yılları'),
 b('Yargı 1: “Temel gıdada sınırlama vardı.”','kanıt: yazan kadar ekmek','doğru, metinden çıkar'),
 b('Yargı 2: “Türkiye cephede savaşıyordu.”','metinde cephe yok','Türkiye savaşmadı','ele'),
 a('Yol: İpucu sözü bul, dönemi bul, sonra her yargı için kanıt ara.',akis('İpucu sözleri işaretle','Dönemi bul','Yargıların kanıtını ara'))],
 q('“Fenerlerin camı maviye boyandı, sokak lambaları yanmıyordu.” Bu anı neyi anlatır?',['Karne uygulamasını','Karartma uygulamasını','1950 seçimini'],1,['Karne, ekmek gibi malların paylaştırılmasıyla ilgilidir.','Seçimle ilgili bir ipucu yok.'],'Evet: ışıklar uçaklardan gizlenmek için kısıldı.'),
 [b('İpucu, dönem eşlemesi:','karne, karartma: savaş yılları','sandık, oy, yeni parti: 1945 sonrası','Dolmabahçe, 10 Kasım: 1938')],
 q('“Babam askerdeydi; tarlayı annemle dedem ekti.” Savaş yıllarındaki bu anı hangi sonucu açıklar?',['Seçimlerin yapılmasını','Yeni partilerin kurulmasını','Tarım üretiminin azalmasını'],2,['Anıda oy ya da sandık yok.','Anıda siyasetle ilgili bir söz yok.'],'Evet: tarlada çalışan azaldı.')),
]

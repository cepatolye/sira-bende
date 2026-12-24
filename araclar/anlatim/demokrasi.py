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
B1_,B2_,B3_,B4_='Önce kavramlar','İlk partiler ve 1925','1926 ve 1930 olayları','Hepsi birlikte'
parca=[
P(B1_,'Demokrasi ne demek?',[
 a('Sınıfta başkan seçilecek. Öğretmen birini atamıyor; herkes oy veriyor. En çok oyu alan başkan oluyor.'),
 a('Bir ülkede de böyle yapılabilir. Halkın kendini yönetecekleri **seçimle** belirlemesine **demokrasi** denir.'),
 a('Osmanlı Devleti’nde son söz padişahındı. Padişahlık babadan oğula ya da aile içinde geçerdi. Halk padişahı seçmezdi.'),
 a('Yeni devlette ise yönetme gücü millete verildi. Buna **millî egemenlik** denir: Son söz milletindir.'),
 a('Bu yolda atılan ilk adımlar şunlar.',zaman(('1920','Türkiye Büyük Millet Meclisi açıldı'),('1922','Saltanat (padişahlık) kaldırıldı'),('1923','Cumhuriyet ilan edildi')))],
 q('Millî egemenlik ne demektir?',['Yönetme gücünün millete ait olması','Ülkenin tek kişi tarafından yönetilmesi','Ordunun ülkeyi yönetmesi'],0,['Tek kişinin yönetiminde son söz milletin olmaz.','Ordunun görevi ülkeyi savunmaktır; yönetme gücü milletindir.'],'Evet: son söz milletindir, millet bunu seçimle kullanır.'),
 [a('Egemenlik sözünü “son söz” diye düşün. Millî, “millete ait” demek. İkisini birleştir: son söz millete ait.',harita('Millî egemenlik','Son söz milletindir','Millet yöneticiyi seçer','Yönetme gücü bir aileye ait değildir'))],
 q('Hangisi demokrasiye uygundur?',['Yönetimin babadan oğula geçmesi','Yöneticilerin seçimle belirlenmesi','Halkın görüşünün hiç sorulmaması'],1,['Babadan oğula geçen yönetimde halk seçim yapmaz.','Demokraside halka oy hakkıyla görüşü sorulur.'],'Evet: demokrasinin temelinde seçim vardır.')),
P(B1_,'Siyasi parti, iktidar, muhalefet',[
 a('Okula kantin mi, kitaplık mı yapılsın? Aynı düşünenler bir araya gelip grup kuruyor ve oy istiyor.'),
 a('Ülke yönetimi hakkında benzer düşünenlerin kurduğu, seçime giren topluluğa **siyasi parti** denir.'),
 a('Seçimi kazanıp ülkeyi yöneten partiye **iktidar** denir. Yönetmeyen, iktidarı denetleyen ve eleştiren partilere **muhalefet** denir.'),
 a('Muhalefet niçin gerekli? Yapılan işi başka bir göz de görür. Yanlış varsa söyler, başka çözüm önerir.',harita('Çok partili hayat','Halkın seçeneği olur','Hükûmet denetlenir','Farklı görüşler Meclise girer')),
 a('Bir ülkede birden çok partinin serbestçe yarışmasına **çok partili hayat** denir.'),
 b('Birlikte bakalım: Bir ülkede yalnız bir parti var.','seçenek: tek','denetleyen muhalefet: yok','sonuç: çok partili hayat yok')],
 q('İktidarı Mecliste denetleyen ve eleştiren partilere ne denir?',['Hükûmet','Muhalefet','Saltanat'],1,['Hükûmet ülkeyi yönetir; onu denetleyen başkasıdır.','Saltanat, padişahlık demektir; parti değildir.'],'Evet: muhalefet, iktidarı denetler.'),
 [a('Bir maç düşün. İki takım yoksa maç olmaz. Yönetimde olan takım iktidar, karşısındaki takım muhalefettir.')],
 q('Çok partili hayata geçmenin yararı hangisidir?',['Halkın tek seçeneğe oy vermesi','Hükûmetin denetlenmesi','Seçimlerin kaldırılması'],1,['Tek seçenek, tek partili hayatta olur.','Partiler zaten seçimde yarışır; seçim kalkmaz.'],'Evet: başka partiler olunca denetim artar.')),
P(B2_,'İlk parti: Halk Fırkası',[
 a('Bu konuda sık sık **fırka** sözünü göreceksin. Fırka, o yıllarda “parti” demekti.'),
 a('Kurtuluş Savaşı sırasında yurdu savunan bir halk örgütü vardı: Anadolu ve Rumeli Müdafaa-i Hukuk Cemiyeti. “Hakları savunma derneği” demektir.'),
 a('Savaş kazanıldı. Mustafa Kemal bu örgütü partiye dönüştürdü. 1923’te **Halk Fırkası** kuruldu. Bu, yeni devletin ilk siyasi partisidir.'),
 a('Cumhuriyet ilan edildikten sonra, 1924’te adı **Cumhuriyet Halk Fırkası** oldu. Kısaltması: CHF.',akis('Müdafaa-i Hukuk Cemiyeti','Halk Fırkası (Eylül 1923)','Cumhuriyet Halk Fırkası (1924)')),
 a('Dikkat: Parti Eylül 1923’te, cumhuriyet 29 Ekim 1923’te. Yani parti, cumhuriyetin ilanından **önce** kuruldu.'),
 a('İnkılaplar, yani köklü yenilikler, bu parti yönetimdeyken yapıldı. Ekonomide zamanla **devletçilik** benimsendi: Büyük fabrikaları devlet kurdu.')],
 q('Yeni Türk devletinin ilk siyasi partisi hangisidir?',['Serbest Cumhuriyet Fırkası','Terakkiperver Cumhuriyet Fırkası','Halk Fırkası'],2,['Bu parti 1930’da kuruldu; ondan önce kurulanlar var.','Bu parti 1924’te kuruldu; ilk muhalefet partisidir.'],'Evet: 1923’te kuruldu, sonra CHF adını aldı.'),
 [b('Adını parçalara ayır.','Halk: millet','Fırka: parti','Cumhuriyet sözü 1924’te eklendi','Cumhuriyet Halk Fırkası')],
 q('Halk Fırkası ne zaman kuruldu?',['Cumhuriyetin ilanından kısa süre önce','Atatürk’ün ölümünden sonra','1930’da'],0,['Partiyi Mustafa Kemal kendisi kurdu.','1930’da kurulan başka bir partiydi: Serbest Cumhuriyet Fırkası.'],'Evet: Eylül 1923; cumhuriyet ise Ekim 1923.')),
P(B2_,'İlk muhalefet: Terakkiperver Cumhuriyet Fırkası',[
 a('Mecliste herkes aynı düşünmüyordu. Bazıları yeniliklerin yöntemini ve hızını eleştiriyordu.'),
 a('Bu kişilerin bir bölümü Kurtuluş Savaşı’nın tanınmış komutanlarıydı: Kâzım Karabekir, Ali Fuat (Cebesoy), Refet (Bele). Rauf (Orbay) da onlarla birlikteydi.'),
 a('17 Kasım 1924’te yeni bir parti kurdular: **Terakkiperver Cumhuriyet Fırkası**. Terakkiperver, “ilerlemeyi seven” demektir. Kısaltması: TCF.'),
 a('Bu parti, cumhuriyet döneminin **ilk muhalefet partisidir**. Çok partili hayata geçişin de **ilk denemesidir**.',tablo([['1923','Halk Fırkası','ilk parti'],['1924','TCF','ilk muhalefet partisi']],w=(60,120,130))),
 a('İki “ilk”i karıştırma: İlk **parti** Halk Fırkası, ilk **muhalefet partisi** TCF.')],
 q('Cumhuriyet döneminin ilk muhalefet partisi hangisidir?',['Terakkiperver Cumhuriyet Fırkası','Cumhuriyet Halk Fırkası','Demokrat Parti'],0,['Bu parti yönetimdeydi, yani iktidardı.','Bu parti çok sonra, 1946’da kuruldu.'],'Evet: 1924’te kuruldu, kısaltması TCF.'),
 [a('Sahneyi düşün. Önce bir takım geldi: Halk Fırkası. Sonra karşısına ilk rakip çıktı: TCF. İlk rakip, ilk muhalefettir.')],
 q('TCF’nin kurulması neyin ilk denemesidir?',['Saltanata dönüşün','Çok partili hayata geçişin','Yeni bir ordu kurmanın'],1,['Partinin adında bile cumhuriyet var; padişahlığı geri getirmek için kurulmadı.','Kurucuların bir bölümü komutandı ama kurulan şey bir partiydi.'],'Evet: Mecliste ikinci bir parti oldu.')),
P(B2_,'TCF ne savunuyordu?',[
 a('Bir partinin düşüncelerini yazdığı metne **parti programı** denir. TCF’nin programında üç nokta öne çıkar.'),
 a('Birincisi ekonomi. TCF **liberal** ekonomiyi savundu. Liberal ekonomi: Üretimi ve ticareti daha çok kişiler, şirketler yapsın; devlet az karışsın.'),
 a('İkincisi yönetim. Tek kişinin gücünün artmasına karşıydı, Meclis denetimini önemsiyordu.'),
 a('Üçüncüsü din. Programda partinin dinî düşünce ve inançlara **saygılı** olduğu yazıyordu.'),
 a('Yeniliklere karşı olan bazı kişiler bu maddeyi fırsat bildi ve partinin çevresinde toplanmaya başladı.',akis('Programda dinî inançlara saygı maddesi','Yeniliklere karşı olanlar partiye yaklaştı','Hükûmetin partiye bakışı sertleşti'))],
 q('TCF ekonomide neyi savunuyordu?',['Bütün fabrikaların devletin olmasını','Ticaretin yasaklanmasını','Özel girişimin önde olmasını'],2,['Bu, devletin ağırlıkta olduğu bir düzendir; TCF liberaldi.','Liberal görüş ticareti destekler, yasaklamaz.'],'Evet: liberal ekonomide kişiler ve şirketler öndedir.'),
 [b('Köye bir un fabrikası kurulacak. Kim kursun?','devletçi görüş: devlet kursun','liberal görüş: girişimci kursun','TCF: liberal görüşte')],
 q('Liberal ekonomi hangisine uyar?',['Bir girişimcinin kendi fabrikasını kurması','Her dükkânı devletin işletmesi','Kimsenin mal satamaması'],0,['Devletin işletmesi, devletin ağırlıkta olduğu düzendir.','Liberal ekonomide alım satım serbesttir.'],'Evet: özel girişim öndedir, devlet az karışır.')),
P(B2_,'Şeyh Sait İsyanı',[
 a('**İsyan**, devlete karşı silahla ayaklanmak demektir. Şubat 1925’te doğuda böyle bir olay çıktı.'),
 a('Şeyh Sait adlı kişinin önderliğindeki ayaklanma kısa sürede çevre illere yayıldı. Ayaklananlar yeni yönetime ve yeniliklere karşıydı, dinî duyguları da kullandılar.'),
 a('O sırada Türkiye, İngiltere ile **Musul** sorununu görüşüyordu. Musul, bugün Irak’ta bulunan, petrolü olan bir bölgedir.'),
 a('Ordu isyanla uğraşınca Türkiye’nin Musul’daki eli zayıfladı. 1926’da Musul, Irak’a bırakıldı.',akis('Şeyh Sait İsyanı (1925)','Ordu ve hükûmet isyanla uğraştı','Türkiye Musul konusunda zor durumda kaldı')),
 a('Demek ki isyan yalnız içeride değil, **dış politikada** da sonuç doğurdu. Sorularda bu bağ sık sorulur.')],
 q('Şeyh Sait İsyanı hangi dış sorunda Türkiye’yi zor durumda bıraktı?',['Hatay','Musul','Boğazlar'],1,['Hatay sorunu 1936’dan sonra öne çıktı.','Boğazlar 1936’da Montrö ile çözüldü; bu isyanla ilgisi yok.'],'Evet: o sırada Musul görüşülüyordu.'),
 [a('Evde su borusu patlamışken kapıda komşuyla bahçe sınırını tartıştığını düşün. Aklın içeride kalır, dışarıdaki işte zorlanırsın.')],
 q('Şeyh Sait İsyanı hangi yılda çıktı?',['1925','1930','1938'],0,['1930, Serbest Cumhuriyet Fırkası ile Menemen Olayı’nın yılıdır.','1938, Atatürk’ün vefat ettiği yıldır.'],'Evet: 1925, TCF kurulduktan birkaç ay sonra.')),
P(B2_,'İsyandan sonra: TCF kapatılıyor',[
 a('Hükûmet isyanı bastırmak için Mart 1925’te **Takrir-i Sükûn Kanunu**’nu çıkardı. “Düzeni, sessizliği sağlama” demektir.'),
 a('Bu kanun hükûmete geniş yetki verdi. Düzeni bozduğu düşünülen örgütler ve gazeteler kapatılabiliyordu.'),
 a('**İstiklal Mahkemeleri** yeniden çalıştırıldı. Bunlar olağanüstü dönemlerde hızlı karar veren mahkemelerdi. İsyancılar burada yargılandı.'),
 a('TCF’nin isyanla ilgisi olduğu ileri sürüldü. Parti, Haziran 1925’te hükûmet kararıyla **kapatıldı**.',akis('TCF kuruldu (Kasım 1924)','Şeyh Sait İsyanı (Şubat 1925)','Takrir-i Sükûn Kanunu (Mart 1925)','TCF kapatıldı (Haziran 1925)')),
 a('Böylece çok partili hayata geçişin ilk denemesi yarım kaldı. Beş yıl kadar yeniden tek parti dönemi yaşandı.')],
 q('Takrir-i Sükûn Kanunu niçin çıkarıldı?',['Yeni bir parti kurmak için','Kadınlara oy hakkı vermek için','İsyanı bastırıp düzeni sağlamak için'],2,['Kanunun amacı düzendi; sonunda bir parti de kapatıldı.','Oy hakkı başka kanunlarla, 1930’dan başlayarak verildi.'],'Evet: adı da düzeni sağlama anlamına gelir.'),
 [a('Domino taşlarını düşün. Birinci taş isyan. O devrilince ikinci taş kanun geldi. Üçüncü taş, partinin kapanması.')],
 q('Hangi sıra doğrudur?',['TCF kapatıldı, isyan çıktı, TCF kuruldu','TCF kuruldu, isyan çıktı, TCF kapatıldı','İsyan çıktı, TCF kuruldu, TCF kapatıldı'],1,['Bir parti kurulmadan kapatılamaz.','İsyan Şubat 1925’te; TCF ondan önce, Kasım 1924’te kurulmuştu.'],'Evet: 1924 kuruluş, 1925 başında isyan, 1925 ortasında kapanış.')),
P(B3_,'1926: Mustafa Kemal’e suikast girişimi',[
 a('**Suikast**, önemli bir kişiyi gizlice plan yapıp öldürmeye çalışmaktır. Haziran 1926’da Mustafa Kemal İzmir’e gidecekti. Ona karşı orada böyle bir suikast planlandı.'),
 a('Mustafa Kemal’in İzmir’e gelişi gecikti. Plancıları kaçıracak olan motorcu korkuya kapılıp durumu yetkililere bildirdi.'),
 a('Suikast gerçekleşmeden ortaya çıkarıldı. Sorumlular İstiklal Mahkemesinde yargılandı.',akis('Suikast planı yapıldı','Mustafa Kemal’in gelişi gecikti','Plan ihbar edildi','Suçlular yargılandı')),
 a('Mustafa Kemal bu olaydan sonra, kendisi ölse de **cumhuriyetin sonsuza kadar yaşayacağını** söyledi.'),
 a('Bu düşünce şunu gösterir: Devlet bir kişiye bağlı değildir. Cumhuriyet, milletin sahip çıktığı kalıcı bir düzendir.')],
 q('Mustafa Kemal’in suikast girişiminden sonraki sözleri neye güvendiğini gösterir?',['Cumhuriyetin kalıcı olduğuna','Tek başına her şeyi yapabileceğine','Saltanatın geri geleceğine'],0,['Tersine, kendisi olmasa da düzenin süreceğini söyledi.','O, cumhuriyetin süreceğine inanıyordu.'],'Evet: kişiler geçici, cumhuriyet kalıcıdır.'),
 [a('Bir ağacı dikeni düşün. Diken kişi bir gün gider ama kökü sağlamsa ağaç yaşar. Anlatılan düşünce budur.')],
 q('Suikast girişimi nasıl sonuçlandı?',['Mustafa Kemal ağır yaralandı','Gerçekleşmeden ortaya çıkarıldı','Kimse yargılanmadı'],1,['Plan uygulanamadı, Mustafa Kemal zarar görmedi.','Sorumlular İstiklal Mahkemesinde yargılandı.'],'Evet: ihbar edildi ve önlendi.')),
P(B3_,'1930: Serbest Cumhuriyet Fırkası kuruluyor',[
 a('1929’da bütün dünyada büyük bir ekonomik kriz başladı. Ürünler ucuza gitti, işsizlik arttı. Türkiye’de de halk sıkıntı çekti.'),
 a('Mecliste tek parti vardı. Hükûmetin yaptıklarını eleştirecek, başka çözüm önerecek bir muhalefet yoktu.'),
 a('Mustafa Kemal ikinci bir parti istedi. Yakın arkadaşı **Ali Fethi (Okyar)** Bey’den parti kurmasını istedi.'),
 a('12 Ağustos 1930’da **Serbest Cumhuriyet Fırkası** kuruldu. Kısaltması: SCF.',akis('1929 dünya ekonomik krizi','Hükûmeti denetleyecek parti ihtiyacı','Mustafa Kemal’in isteği','SCF kuruldu (1930)')),
 a('SCF de TCF gibi ekonomide **liberal** görüşü savundu. CHF ise devletçiydi.'),
 a('Aradaki fark önemli: TCF’yi muhalifler kendileri kurdu. SCF, Mustafa Kemal’in **isteğiyle** kuruldu.')],
 q('Serbest Cumhuriyet Fırkasını kim kurdu?',['Kâzım Karabekir','İsmet İnönü','Ali Fethi Okyar'],2,['Kâzım Karabekir, 1924’te kurulan TCF’nin başındaydı.','İsmet İnönü o sırada CHF hükûmetinin başbakanıydı.'],'Evet: Mustafa Kemal’in isteğiyle kurdu.'),
 [a('İki partiyi yan yana koy.',tablo([['1924','1930'],['Kâzım Karabekir ve arkadaşları','Ali Fethi Okyar'],['Muhaliflerin kendi kararı','Mustafa Kemal’in isteği']],['TCF','SCF']))],
 q('SCF’nin kurulmasında hangisi etkili oldu?',['Dünya ekonomik krizinin getirdiği sıkıntılar','II. Dünya Savaşı’nın başlaması','Şeyh Sait İsyanı'],0,['Bu savaş 1939’da, yani dokuz yıl sonra başladı.','İsyan 1925’teydi; TCF’nin kapanmasıyla ilgilidir.'],'Evet: kriz, denetleyecek bir partiye ihtiyacı artırdı.')),
P(B3_,'SCF neden kısa sürdü?',[
 a('SCF kısa zamanda büyük ilgi gördü. Fethi Bey’in Ege gezisinde büyük kalabalıklar toplandı.'),
 a('Ama kalabalığın içinde yalnız ekonomiden şikâyet edenler yoktu. **Cumhuriyete ve yeniliklere karşı** olanlar da partiye sızmaya başladı.'),
 a('Fethi Bey, partinin yanlış yöne çekildiğini ve Mustafa Kemal ile karşı karşıya kalacağını gördü.'),
 a('17 Kasım 1930’da partiyi **kendisi kapattı**. Parti yaklaşık üç ay yaşadı.',tablo([['hükûmet kararıyla','kurucusu tarafından'],['1925','1930']],['TCF nasıl kapandı?','SCF nasıl kapandı?'])),
 a('Bu fark sınavda çıkar: TCF’yi hükûmet kapattı, SCF’yi kendi kurucusu kapattı.')],
 q('Serbest Cumhuriyet Fırkası nasıl kapandı?',['Hükûmet kararıyla kapatıldı','Kurucusu Fethi Bey kapattı','Seçimi kaybedince dağıldı'],1,['Böyle kapanan parti TCF’dir, yıl 1925.','Kapanma nedeni seçim sonucu değil, partiye cumhuriyet karşıtlarının sızmasıydı.'],'Evet: kurucusu, parti yanlış yöne çekilince kapattı.'),
 [a('Mahallede kitap kulübü kurdun. Kısa sürede kulübü başka amaçla kullanmak isteyenler doldu. Adın kötüye kullanılmasın diye kulübü sen kapatırsın. Fethi Bey’in yaptığı buna benzer.')],
 q('Fethi Bey partisini neden kapattı?',['Partiye hiç kimse ilgi göstermediği için','Ekonomik kriz bittiği için','Yeniliklere karşı olanlar partiye sızdığı için'],2,['Tersine, parti çok ilgi gördü.','Kriz sürüyordu; neden bu değildi.'],'Evet: parti amacının dışına çekiliyordu.')),
P(B3_,'Menemen Olayı',[
 a('SCF kapandıktan bir ay kadar sonra, 23 Aralık 1930’da İzmir’in **Menemen** ilçesinde bir ayaklanma çıktı.'),
 a('Derviş Mehmet ve yanındakiler, dinî duyguları kullanarak halkı cumhuriyete karşı kışkırtmaya çalıştı.'),
 a('Olayı durdurmak isteyen genç bir asteğmen vardı: **Mustafa Fehmi Kubilay**. Asıl mesleği öğretmenlikti. Kubilay ve iki bekçi öldürüldü.'),
 a('Ayaklanma bastırıldı, sorumlular yargılandı. Kubilay **cumhuriyeti koruma** çabasının simgesi oldu.'),
 a('Sıraya dikkat et: Menemen Olayı, SCF kapandıktan **sonra** oldu. Yani partinin kapanma nedeni olamaz.',zaman(('Ağu. 1930','SCF kuruldu'),('Kas. 1930','SCF kapandı'),('Ara. 1930','Menemen Olayı')))],
 q('Menemen Olayı için hangisi doğrudur?',['SCF’nin kapanmasına neden oldu','SCF kapandıktan sonra çıktı','TCF döneminde yaşandı'],1,['Neden, sonuçtan önce olur. Olay kapanıştan bir ay sonra çıktı.','TCF 1924 ile 1925 arasındaydı; bu olay 1930’da.'],'Evet: kapanış kasımda, olay aralıkta.'),
 [b('Ayları sırala.','ağustos: kuruluş','kasım: kapanış','aralık: Menemen','sonra olan, öncekinin nedeni olamaz')],
 q('Kubilay niçin anılır?',['Cumhuriyeti korurken hayatını kaybettiği için','Bir siyasi parti kurduğu için','Nutuk’u yazdığı için'],0,['O bir öğretmen ve asteğmendi, parti kurmadı.','Nutuk’u Mustafa Kemal Atatürk yazdı.'],'Evet: ayaklanmayı durdurmak isterken öldürüldü.')),
P(B4_,'İki denemeyi yan yana koyalım',[
 a('Sınavda bu iki parti çok karıştırılır. Tek tabloda toplayalım.',tablo([['Kuruluş','1924','1930'],['Kurucu','Karabekir ve arkadaşları','Fethi Okyar'],['Ekonomi','liberal','liberal'],['Kapanış','hükûmet kararı, 1925','kurucusu, 1930']],['','TCF','SCF'],w=(78,118,118),f=13)),
 a('**Ortak yanları:** İkisi de muhalefet partisiydi, ikisi de liberal ekonomiyi savundu. İkisine de yenilik karşıtları yanaştı.'),
 a('**Farkları:** Kurulma biçimleri ve kapanma biçimleri. Birini hükûmet, ötekini kurucusu kapattı.'),
 a('İki deneme de yarım kaldı. Bundan çıkan sonuç: Çok partili hayat için **ortam henüz hazır değildi**.'),
 a('Çok partili hayata kalıcı geçiş, II. Dünya Savaşı’ndan sonra, 1945 ve 1946’da oldu.')],
 q('TCF ile SCF’nin ortak yanı hangisidir?',['Hükûmet kararıyla kapatılmaları','Ekonomide liberal olmaları','Mustafa Kemal’in isteğiyle kurulmaları'],1,['Bu yalnız TCF için doğru; SCF’yi kurucusu kapattı.','Bu yalnız SCF için doğru.'],'Evet: ikisi de özel girişimi öne aldı.'),
 [b('Her özelliği iki partiye de sor.','liberal mi? TCF evet, SCF evet','ikisi de evet: ortak','istekle mi kuruldu? TCF hayır, SCF evet','biri hayır: ortak değil')],
 q('İki partinin de kısa sürede kapanması neyi gösterir?',['Halkın partileri tanımadığını','Çok partili hayat için ortamın hazır olmadığını','Cumhuriyetin sona erdiğini'],1,['SCF özellikle büyük ilgi görmüştü.','Cumhuriyet sürdü; yarım kalan çok partili hayattı.'],'Evet: kalıcı geçiş 1945’ten sonra oldu.')),
P(B4_,'Olayları sıraya koymak',[
 a('Bu konunun soruları çoğu zaman sıralama ister. Her tarihi ezberlemek yerine olayları **birbirine bağla**.'),
 a('Şeride yukarıdan aşağı bak.',zaman(('1923','Halk Fırkası kuruldu'),('1924','TCF kuruldu'),('1925','Şeyh Sait İsyanı, TCF kapatıldı'),('1926','İzmir’de suikast girişimi'),('1930','SCF kuruldu ve kapandı'),('Aralık 1930','Menemen Olayı'))),
 b('Bağları kuralım.','isyan, TCF’yi kapattırdı: isyan önce','ekonomik kriz 1929: SCF sonra','SCF kapandı, sonra Menemen'),
 a('Kısa bir eşleme: **1925** deyince Şeyh Sait ve TCF. **1930** deyince SCF ve Menemen.')],
 q('Hangisi en son olmuştur?',['Menemen Olayı','Şeyh Sait İsyanı','Suikast girişimi'],0,['İsyan 1925’teydi, ötekilerden önce.','Bu olay 1926’daydı; 1930’da başka bir olay var.'],'Evet: Aralık 1930.'),
 [a('Olayları iki kutuya koy. Birinci kutu 1925: isyan, TCF kapanır. İkinci kutu 1930: SCF, Menemen. Suikast girişimi ikisinin arasında, 1926.')],
 q('Hangi ikisi aynı yılda olmuştur?',['TCF’nin ve SCF’nin kurulması','Menemen Olayı ve SCF’nin kapanması','Şeyh Sait İsyanı ve Menemen Olayı'],1,['Biri 1924, öteki 1930.','Biri 1925, öteki 1930.'],'Evet: ikisi de 1930 yılının son aylarında.')),
P(B4_,'Sınavdaki gibi: Metinden sonuç çıkarmak',[
 a('Sınavda kısa bir metin verilir, “Bu bilgilere göre hangisine ulaşılabilir?” diye sorulur. Ezberin değil, **metnin söylediği** aranır.'),
 a('Örnek metin: “1930’da Mustafa Kemal, hükûmetin çalışmalarını denetleyecek ikinci bir partinin kurulmasını istedi. Kurulan parti, ekonomi programıyla hükûmetten ayrılıyordu.”'),
 b('Metni işaretle.','“denetleyecek”: amaç Meclis denetimi','“istedi”: Mustafa Kemal çok partiyi destekliyor','“ekonomi programı”: iki görüş farklı'),
 b('Şimdi bir yargı dene: “Mustafa Kemal eleştiriye kapalıydı.”','metinde denetleyecek parti istiyor','yargı metne ters','ele'),
 b('Bir yargı daha: “Partiler arasında ekonomi konusunda görüş farkı vardı.”','metinde: programıyla ayrılıyordu','kanıt var, kabul et'),
 a('Yolun şu: Yargının kanıtını metinde bul. Bulamıyorsan, bildiğin doğru bir bilgi olsa bile işaretleme.',akis('Yargıyı oku','Metinde kanıt ara','Kanıt varsa al, yoksa ele'))],
 q('Örnek metne göre hangisi söylenebilir?',['Yeni parti seçimleri kazanmıştır','Yeni partiden denetim görevi beklenmiştir','Yeni parti saltanatı savunmuştur'],1,['Metinde seçim sonucu hiç geçmiyor.','Metinde saltanattan söz edilmiyor.'],'Evet: “denetleyecek” sözü bunun kanıtı.'),
 [a('Parmağını metnin üstünde gezdir. Yargıyı doğrulayan sözcüğe dokunabiliyor musun? Dokunamıyorsan o yargı bu metinden çıkmaz.')],
 q('“Kanıtı metinde yok ama doğru bir bilgi.” Böyle bir şıkkı ne yaparsın?',['İşaretlerim, bilgi doğru','Elerim, metinden çıkmıyor','Soruyu boş bırakırım'],1,['Soru “bu metne göre” diyorsa doğru bilgi yetmez, kanıt gerekir.','Boş bırakmaya gerek yok; kanıtı olan şık bulunur.'],'Evet: aranan, metnin söylediğidir.')),
]

from ortak import *
import textwrap
_n=[0]
def Q(kok,dogru,y1,y2,evet,sekil=None):
    # doğru şık ve iki (yanlış, açıklama); doğru şıkkın yeri sırayla döner
    d=[1,0,2,2,1,0][_n[0]%6];_n[0]+=1
    s=[y1[0],y2[0]];s.insert(d,dogru);return q(kok,s,d,[y1[1],y2[1]],evet,sekil)
def par(*x,w=37):
    # her öğe kendi kutusunda: 'metin' ya da ('metin',renk)
    o=[];y=6
    for m in x:
        m,c=(m,BY) if isinstance(m,str) else m
        s=textwrap.wrap(m,w);h=len(s)*22+12;o.append(R(4,y,312,h,c));o+=[T(14,y+22+i*22,t,15,a='start') for i,t in enumerate(s)];y+=h+6
    return S(y,*o)
def akis(*x):
    # yukarıdan aşağı: kutu, ok, kutu. Öğe: (yazı, renk, sağdaki not)
    o=[];y=6
    for i,(m,c,n) in enumerate(x):
        s=textwrap.wrap(m,24 if n else 34);h=len(s)*20+12;w=196 if n else 280;X=6 if n else 20
        o.append(R(X,y,w,h,c));o+=[T(X+w/2,y+21+k*20,t,14) for k,t in enumerate(s)]
        if n:
            ns=textwrap.wrap(n,14);o+=[T(210,y+h/2+5-(len(ns)-1)*8+k*16,t,13,a='start') for k,t in enumerate(ns)]
        y+=h
        if i<len(x)-1:m_=X+w/2;o+=[L(m_,y+2,m_,y+16),L(m_-5,y+11,m_,y+17),L(m_+5,y+11,m_,y+17)];y+=20
    return S(int(y+6),*o)
def dal(orta,*x):
    # ortadaki kavramdan inen dallar: (ad, açıklama, renk)
    o=[R(80,6,160,32,BY),T(160,27,orta,15)];n=len(x);w=(320-8*(n+1))/n
    for i,(u,d,c) in enumerate(x):
        X=8+i*(w+8);o+=[L(160,38,X+w/2,64),R(X,64,w,32,c),T(X+w/2,85,u,14 if len(u)*7.4<w-4 else 12)];o+=[T(X+w/2,115+k*17,t,13) for k,t in enumerate(textwrap.wrap(d,int(w/7.2)))]
    m=max(len(textwrap.wrap(d,int(w/7.2))) for _,d,_ in x);return S(106+m*17,*o)
def tablo(sat,ust=None,w=(150,150)):
    # ortak.py tablosunun satır kıran hâli
    o=[];y=6;x0=(320-sum(w))/2
    for r in ([ust] if ust else [])+sat:
        W=[textwrap.wrap(c,int((w[j]-8)/7.4)) for j,c in enumerate(r)];n=max(map(len,W));h=n*18+12;x=x0
        for j,c in enumerate(W):
            o.append(R(x,y,w[j],h,'c-dolu' if r is ust else 'c-cizgi',0));o+=[T(x+w[j]/2,y+h/2+5+(k-(len(c)-1)/2)*18,t,14) for k,t in enumerate(c)];x+=w[j]
        y+=h
    return S(y+6,*o)
X1,X2,X3,X4='İki temel kaynak','Kur’an’ın ana konuları','Kur’an’ın özellikleri','Hz. Nuh ve sınav'
parca=[
P(X1,'Kur’an-ı Kerim nedir?',[
 a('Çok sevdiğin birinden mektup aldın. Önce “Kimden, ne diyor?” diye merak edersin. Müslümanlar Kur’an’ı da Allah’ın insanlara **mesajı** olarak görür.'),
 b('Kur’an’ı beş soruyla tanıyalım.','Kimden? Allah’tan','Kime? Son peygamber Hz. Muhammed’e','Kiminle? Cebrail adlı melekle','Hangi dilde? Arapça','Kaçıncı kitap? Son ilahi kitap'),
 a('**İlahi** sözcüğü “Allah’tan gelen” demektir. İslam’a göre Tevrat, Zebur ve İncil de Allah’ın gönderdiği kitaplardır. Kur’an sonuncusudur.'),
 a('Allah’ın mesajını peygamberine bildirmesine **vahiy** denir. Vahiy yolu şöyledir.',akis(('Allah',B1,'gönderen'),('Cebrail',B2,'getiren melek'),('Hz. Muhammed',B2,'alan ve duyuran'),('Bütün insanlar',B3,'seslenilen'))),
 a('Kur’an’ın sözleri Hz. Muhammed’e ait değildir. O, kendisine geleni **olduğu gibi** duyurmuştur.')],
 Q('“Vahiy” ne demektir?','Allah’ın mesajını peygamberine bildirmesi',('Peygamberin insanlara öğüt yazması','Mesajın kaynağı peygamber değil, Allah’tır.'),('Kur’an’ın baştan sona ezberlenmesi','Ezberleyen kişiye hafız denir. Vahiy, bildirmektir.'),'Evet: bildirme yolunun adı vahiydir.'),
 [a('Emanet bir mektup gibi düşün: Yazan var, getiren var, okuyup duyuran var. Hz. Muhammed mektubu olduğu gibi duyurandır, yazan değildir.')],
 Q('Vahyi Hz. Muhammed’e getiren kimdir?','Cebrail',('Hz. Ebû Bekir','O bir sahabedir, vahiy meleği değil.'),('Hz. Nuh','O, çok önce yaşamış bir peygamberdir.'),'Evet: Cebrail vahiy meleğidir.')),
P(X1,'Ayet, sure, cüz',[
 a('Bir kitabın cümleleri, bölümleri, sayfaları olur. Kur’an’ın bölümlerinin de **kendi adları** vardır.'),
 a('**Ayet**: Kur’an’ın cümle ya da bölümleri. Bazısı tek sözcük, bazısı bir sayfa kadardır.'),
 a('**Sure**: Ayetlerden oluşan bölüm. Kur’an’da **114** sure vardır. İlki Fâtiha, sonuncusu Nâs suresidir.'),
 a('**Cüz**: Yirmi sayfalık bölüm. Kur’an **30** cüzdür. Ramazanda her gün bir cüz okuyanlar ay sonunda bitirir.'),
 a('Üç sözcük daha gerekli.',tablo([['mushaf','Kur’an’ın kitap hâli'],['meal','ayetlerin başka dildeki anlamı'],['hafız','Kur’an’ı baştan sona ezberleyen kişi']],['Sözcük','Anlamı'],(90,210))),
 b('Karıştırmamak için.','30 → cüz','114 → sure','hafız → kişi, mushaf → kitap')],
 Q('Kur’an’da kaç **sure** vardır?','114',('30','Otuz olan cüz sayısıdır.'),('20','Yirmi, bir cüzün sayfa sayısıdır.'),'Evet: Fâtiha ile başlar, Nâs ile biter.'),
 [a('Bir apartman düşün. Tuğlalar ayet, daireler sure. Her gün gezilecek yirmi sayfalık yol da cüz.')],
 Q('Kur’an’ı baştan sona ezberleyen kişiye ne denir?','Hafız',('Mushaf','Mushaf bir kitaptır, kişi değil.'),('Cebrail','Cebrail vahyi getiren melektir.'),'Evet: hafız ezberler ve korur.')),
P(X1,'Kur’an bize nasıl ulaştı?',[
 a('Bir haberi yazmazsan unutulur. Kur’an ayetleri geldikçe hem **yazıldı** hem **ezberlendi**.'),
 a('İlk vahiy 610 yılında, Mekke yakınındaki **Hira** Mağarası’nda, Kadir Gecesi geldi. İlk emir “Oku!” idi.'),
 a('Vahiy bir günde bitmedi. Yaklaşık **23 yıl** boyunca, bölüm bölüm sürdü.'),
 a('Hz. Muhammed’in vefatından sonra birçok hafız savaşta şehit oldu. Ayetler kaybolmasın diye **Hz. Ebû Bekir** döneminde bir kitapta toplandı.'),
 a('**Hz. Osman** döneminde bu kitap çoğaltıldı ve büyük şehirlere gönderildi.'),
 a('Zaman sırası.',akis(('610: ilk vahiy',B1,'Hira'),('Yaklaşık 23 yıl vahiy',B1,'yazıldı, ezberlendi'),('Hz. Ebû Bekir: toplandı',B2,'mushaf oldu'),('Hz. Osman: çoğaltıldı',B3,'şehirlere gitti'))),
 b('En çok karışan iki işi ayıralım.','Ebû Bekir → bir araya getirmek','Osman → çoğaltıp göndermek','önce toplanır, sonra çoğaltılır')],
 Q('Kur’an hangi halife döneminde ilk kez kitap hâline getirildi?','Hz. Ebû Bekir',('Hz. Osman','Onun döneminde çoğaltıldı. Toplama daha önceydi.'),('Hz. Ali','Toplama ve çoğaltma ondan önce yapılmıştı.'),'Evet: sonra Hz. Osman çoğalttırdı.'),
 [a('Bir ders notunu düşün: Önce dağınık kâğıtları tek deftere geçirirsin. Sonra defteri fotokopiyle çoğaltırsın. Sıra aynıdır.')],
 Q('Vahyin gelişi yaklaşık kaç yıl sürdü?','23',('1','Bir yılda değil, bölüm bölüm yıllarca geldi.'),('114','Bu, sure sayısıdır.'),'Evet: 610’da başladı, 632’ye kadar sürdü.')),
P(X1,'İkinci kaynak: Sünnet',[
 a('Kitapta “Suya girince nefesini ayarla.” yazıyor. Ama bunu yüzen biri **gösterince** anlıyorsun.'),
 a('Kur’an’da “Namaz kılın.” anlamında emirler vardır. Nasıl kılınacağını Müslümanlar Hz. Muhammed’den öğrenir.'),
 a('Onun sözlerine, davranışlarına ve onayladıklarına **sünnet** denir. Sünnet, dinin **ikinci** temel kaynağıdır.'),
 a('Üç çeşidi var.',dal('Sünnet',('Söz','söyledikleri, yani hadis',B1),('Davranış','kendi yaptıkları',B2),('Onay','görüp karşı çıkmadıkları',B3))),
 b('Örnekleri yerleştirelim.','“Kolaylaştırın.” dedi → söz','namazı kılıp gösterdi → davranış','yapılanı uygun buldu → onay'),
 a('Sünnet, Kur’an’ın yerine geçmez. Onu **açıklar** ve nasıl uygulanacağını gösterir.')],
 Q('“Bir sahabenin yaptığını gördü ve uygun buldu.” Bu, hangi çeşittir?','Onay',('Davranış','İşi yapan kendisi değil, bir sahabe.'),('Söz','Bir şey söylediği anlatılmıyor.'),'Evet: başkasının işini uygun bulmak onaydır.'),
 [a('Üç soru sor. Söyledi mi? Söz. Kendisi yaptı mı? Davranış. Başkası yaptı, o uygun mu buldu? Onay.')],
 Q('“Her gün dişlerini temizlerdi.” Bu, hangi çeşittir?','Davranış',('Onay','Onayda işi başkası yapar.'),('Söz','Anlatılan bir söz değil, yaptığı bir iş.'),'Evet: işi kendisi yapıyor.')),
P(X2,'İnanç, ibadet, ahlak',[
 a('Bir kitaplıkta kitaplar konularına göre dizilir. Kur’an’daki ayetleri de anlattığı konuya göre kümeleyebiliriz.'),
 a('**İnanç**: Kalpte kabul edilen şeylerdir. Allah’a, meleklere, kitaplara, peygamberlere, ahirete ve kadere iman.'),
 a('**İbadet**: Allah’a kulluk için **yapılan** işlerdir. Namaz, oruç, zekât, hac.'),
 a('**Ahlak**: İnsanın iyi ya da kötü davranışlarıyla ilgilidir. Doğru söylemek, anne babaya iyilik, alay etmemek.'),
 a('Üçünü ayıran soru.',tablo([['İnanç','Neye inanırım?'],['İbadet','Kulluk için ne yaparım?'],['Ahlak','Nasıl davranırım?']],['Konu','Soru'],(100,190))),
 b('Birlikte yerleştirelim.','“Allah birdir.” → inanç','“Oruç tutun.” → ibadet','“Yalan söylemeyin.” → ahlak'),
 a('En çok inanç ile ibadet karışır. İnanç **kalptedir**, ibadet **yapılır**.')],
 Q('“Bir topluluk ötekiyle alay etmesin.” anlamındaki ayetin konusu nedir?','Ahlak',('İbadet','Alay etmemek namaz ya da oruç gibi bir kulluk işi değil.'),('İnanç','İnanılacak bir şey değil, bir davranış anlatılıyor.'),'Evet: insanlara nasıl davranacağımızı söylüyor.'),
 [a('Bir ağaç düşün. Kökü görünmez: inanç. Gövdesi: ibadet. Meyvesi herkese ulaşır: ahlak.')],
 Q('“Ahiret gününe inanırlar.” anlamındaki ayetin konusu nedir?','İnanç',('Ahlak','Bir davranış öğüdü yok.'),('Kıssa','Geçmişte yaşanan bir olay anlatılmıyor.'),'Evet: kalpte kabul edilen bir şey.')),
P(X2,'Toplumsal hayat ve kıssalar',[
 a('İnsan tek başına yaşamaz. Alır, satar, borç verir, evlenir, miras bırakır. Bunların da düzeni gerekir.'),
 a('Kur’an’da bu düzenle ilgili ayetler vardır: borcu yazmak, ölçüyü tam yapmak, mirası paylaştırmak. Bu konuya **toplumsal hayatın kuralları** diyoruz.'),
 a('**Kıssa**, geçmişteki peygamberlerin ve toplumların ders veren olaylarıdır. Hz. Nuh, Hz. Yusuf, Hz. Musa’nın kıssaları gibi.'),
 a('Kıssa **masal değildir**. Müslümanlar bunların gerçek olduğuna inanır. Amaç vakit geçirmek değil, ders almaktır.'),
 a('Beş konu tamam.',tablo([['inanç','melekler, ahiret'],['ibadet','namaz, hac'],['ahlak','doğruluk, iyilik'],['toplumsal hayat','borç, miras, ticaret'],['kıssalar','Hz. Nuh, Hz. Yusuf']],['Konu','Örnek'],(130,170))),
 b('Birlikte: “Borçlandığınızda bunu yazın.”','iki insan arasında bir iş','alacak verecek düzeni','konu: toplumsal hayat')],
 Q('Miras paylaşımıyla ilgili ayetler hangi konuya girer?','Toplumsal hayatın kuralları',('Kıssalar','Geçmişte yaşanan bir olay anlatılmıyor.'),('İbadet','Namaz, oruç gibi bir kulluk işi değil.'),'Evet: aile içindeki mal düzenini anlatır.'),
 [a('İki kişi arasında bir anlaşma, pay ya da alışveriş varsa toplumsal hayat. “Bir zamanlar şöyle oldu.” diyorsa kıssa.')],
 Q('“Musa halkına seslendi, denize doğru yürüdüler.” gibi bir anlatım hangi konudur?','Kıssa',('Ahlak','Doğrudan bir davranış öğüdü değil, bir olay anlatılıyor.'),('İnanç','İnanılacak esaslar sayılmıyor.'),'Evet: geçmişte yaşanan bir olay.')),
P(X3,'Evrensel ve korunmuş',[
 a('Eski bir telefon kılavuzu bugün işine yaramaz. Ama “Yalan söyleme.” öğüdü **hiç eskimez**.'),
 a('Herkes için ve her zaman geçerli olana **evrensel** denir. Müslümanlar Kur’an’ın mesajının evrensel olduğuna inanır.'),
 a('Evrensel sözünü duyunca uzayı düşünme. Burada anlamı **bütün insanlığı kapsamak**.'),
 a('İkinci özellik: Kur’an **korunmuştur**. Yazıldı, ezberlendi, aynı ayetlerle bugüne geldi.'),
 a('Korunma nasıl oldu?',dal('Korunma',('Yazmak','ayetler geldikçe yazıldı',B1),('Ezberlemek','hafızlar aktardı',B2),('Çoğaltmak','şehirlere gönderildi',B3))),
 b('Metinde hangi söz neyi gösterir?','“her çağda”, “bütün insanlar” → evrensel','“değişmeden”, “aynı ayetler” → korunmuş','“ondan sonra kitap gelmedi” → son kitap')],
 Q('“Yüz yıl arayla basılan iki mushafta ayetler aynıydı.” Hangi özellik?','Korunmuş olması',('Evrensel olması','Burada kimlere seslendiği değil, değişmediği anlatılıyor.'),('Arapça olması','Dilden söz edilmiyor.'),'Evet: araya yüz yıl girse de değişmemiş.'),
 [a('İki soru sor. “Kimlere sesleniyor?” cevabı evrensellik. “Değişti mi?” cevabı korunmuşluk.')],
 Q('“Adalet öğüdü bugün de, başka ülkede de geçerlidir.” Hangi özellik?','Evrensel olması',('Kitap hâline getirilmesi','Yazılıp toplanmasından söz edilmiyor.'),('Bölüm bölüm inmesi','İndirilme süresinden söz edilmiyor.'),'Evet: her yer ve her zaman için.')),
P(X3,'Yol gösterir, düşündürür',[
 a('Yol ayrımında bir tabela gördün: “Köprü yıkık, sağdan gidin.” Tabela iki iş yaptı: Tehlikeyi söyledi, doğru yolu **gösterdi**.'),
 a('Kur’an da kendini insanlara **yol gösteren** bir kitap olarak tanıtır. İyiye yöneltir, kötülükten sakındırır.'),
 a('Bir özelliği daha var: İnsanı **düşünmeye** çağırır. “Düşünmez misiniz?”, “Akıl etmez misiniz?” anlamında birçok ifade geçer.'),
 a('Yağmura, arıya, gökyüzüne bakıp düşünmesini ister. Ezberleyip geçmesini değil.'),
 a('Özellikleri toplayalım.',tablo([['iyiyi gösterir','“Şunu yapın.”'],['kötüden sakındırır','“Şundan uzak durun.”'],['düşündürür','“Düşünmez misiniz?”'],['öğüt ve ders verir','kıssalar']],['Özellik','Nasıl anlarım?'],(150,150))),
 b('Birlikte: “Yeryüzünde gezip bakın.” anlamındaki ayet.','yasak var mı? yok','istenen: bakıp düşünmek','özellik: akla ve düşünmeye çağırır')],
 Q('“Gökyüzünün nasıl yükseltildiğine bakmazlar mı?” anlamındaki ayet hangi özelliği gösterir?','İnsanı düşünmeye çağırmasını',('Bir ibadeti emretmesini','Namaz, oruç gibi bir ibadet geçmiyor.'),('Alışverişi düzenlemesini','Ticaretle ilgili bir söz yok.'),'Evet: bakmak ve düşünmek isteniyor.'),
 [a('İyi bir öğretmen cevabı hemen söylemez, soru sorar. Bu tür ayetler de sorarak düşündürür.')],
 Q('“Haksız kazançtan uzak durun.” anlamındaki ayet hangi özelliği gösterir?','Kötülükten sakındırmasını',('Geçmişi anlatmasını','Bir kıssa anlatılmıyor.'),('Bölüm bölüm inmesini','İniş biçiminden söz edilmiyor.'),'Evet: “uzak durun” bir sakındırmadır.')),
P(X4,'Hz. Nuh: Uzun yılların sabrı',[
 a('Bir işi üç kez denedin, olmadı. Bırakır mısın? Hz. Nuh **yüzlerce yıl** aynı çağrıyı sürdürdü.'),
 a('Kavmi, yani içinde yaşadığı toplum, putlara tapıyordu. **Put**, insanların yapıp tapındığı heykel gibi nesnelerdir.'),
 a('Hz. Nuh onları yalnız Allah’a kulluk etmeye çağırdı. Kur’an’da kavmi arasında 950 yıl kaldığı bildirilir.'),
 a('Gece gündüz, açıkça ve gizlice anlattı. Çoğu kulaklarını tıkadı. **Çok az kişi** inandı.'),
 b('Sonuç az diye çabası boşa mı?','görevi: ulaştırmak','ulaştırdı mı? evet, yılmadan','inanmak: kişinin kendi seçimi'),
 a('Bu bölümün özü.',akis(('Çağrı',B1,'gece gündüz'),('Ret ve alay',B2,'çoğunluk'),('Yine çağrı',B3,'sabır, kararlılık'))) ],
 Q('Hz. Nuh’un uzun yıllar çağrısını sürdürmesi hangi özelliğini gösterir?','Sabrını',('Zenginliğini','Malından söz edilmiyor.'),('Kızgınlığını','Çağrıyı öfkeyle değil, yılmadan sürdürüyor.'),'Evet: yılmadan, bıkmadan anlattı.'),
 [a('Taşa damlayan suyu düşün. Damla güçlü değildir ama **sürer**. Sabır da böyledir.')],
 Q('Kavminin çoğu ne yaptı?','Çağrıyı reddetti',('Hemen inandı','Çok az kişi inandı.'),('Onu yönetici seçti','Böyle bir şey kıssada geçmez.'),'Evet: kulaklarını tıkadılar.')),
P(X4,'Gemi ve tufan',[
 a('Hz. Nuh’a bir **gemi** yapması bildirildi. O da yapmaya koyuldu. Görenler alay etti. O, işini bırakmadı.'),
 a('Sonra **tufan** geldi. Tufan, her yeri kaplayan büyük su baskınıdır.'),
 a('Gemiye inananlar ve hayvanlardan birer çift bindi.'),
 a('Oğullarından biri inanmıyordu. Hz. Nuh onu gemiye çağırdı. Oğlu “Dağa sığınırım.” anlamında cevap verdi ve boğuldu.'),
 a('Demek ki peygamber oğlu olmak yetmiyor. İnanç kişinin **kendi seçimidir**.'),
 a('Sular çekilince gemi **Cûdî**’ye oturdu. Kıssanın sırası şöyle.',akis(('Uyarı',B1,'uzun yıllar'),('Gemi ve alay',B2,'hazırlık'),('Tufan',B2,'su baskını'),('Cûdî, kurtuluş',B3,'yeni hayat'))),
 b('Üç kıssayı karıştırma.','gemi, tufan → Hz. Nuh','kuyu, rüya, zindan → Hz. Yusuf','ölçü, tartı → Hz. Şuayb')],
 Q('Oğlunun boğulması bize ne anlatır?','İnancın kişinin kendi seçimi olduğunu',('Hz. Nuh’un oğlunu çağırmadığını','Çağırdı, oğlu gelmek istemedi.'),('Dağların güvenli olduğunu','Dağa güvenen oğul boğuldu.'),'Evet: babasının peygamber olması yetmedi.'),
 [a('Biri sana can yeleği uzatıyor. Uzatan ne kadar severse sevsin, giymek senin elinde.')],
 Q('Hangisi Hz. Nuh’un kıssasında geçer?','Tufan',('Kuyu','Kuyu, Hz. Yusuf’un kıssasındadır.'),('Eksik tartı','Eksik tartı, Hz. Şuayb’ın kıssasındadır.'),'Evet: gemi ve tufan onun kıssasıdır.')),
P(X4,'Sınavdaki gibi: Ayetin konusunu bulmak',[
 a('Sınavda ayet anlamları verilir, “Hangi konuyla ilgilidir?” diye sorulur. Yolumuz belli: **Ne istiyor, neyi anlatıyor?**'),
 a('Üç ayet anlamı.',par('1. Anne babanıza iyi davranın.','2. Allah’a ve meleklerine iman edin.','3. Yusuf’u kuyuya bıraktılar.')),
 b('Sırayla bakalım.','1: davranış → ahlak','2: iman → inanç','3: geçmiş olay → kıssa'),
 a('Soru “Hangi konuya örnek **verilmemiştir**?” olsun. Beş konuyu yaz, bulduklarını çiz.'),
 b('Kalanlar.','inanç ✓  ahlak ✓  kıssa ✓','ibadet: yok','toplumsal hayat: yok','şıklarda bu ikisinden biri olur'),
 a('Bir ayet iki konuya birden değebilir. “Ölçüyü tam yapın.” hem ticaret hem dürüstlüktür. Şıkta **hangisi varsa** onu seç.')],
 Q('“Haccı Allah için tamamlayın.” Bu ayetin konusu nedir?','İbadet',('Kıssa','Geçmiş bir olay anlatılmıyor.'),('Toplumsal hayat','Alışveriş, borç ya da miras yok.'),'Evet: hac bir ibadettir.'),
 [a('Ayetin eylemine bak: “iman edin” inanç, “kılın, tutun” ibadet, “davranın, söyleyin” ahlak, “olmuştu” kıssa.')],
 Q('“Peygamberlere iman edin.” Bu ayetin konusu nedir?','İnanç',('Kıssa','Peygamber sözü geçiyor ama bir olay anlatılmıyor.'),('Ahlak','İnsanlara davranışla ilgili değil.'),'Evet: iman, kalpte kabul etmektir.')),
P(X4,'Sınavdaki gibi: İki kaynağı birlikte okumak',[
 a('Son metnimiz bir konuşma.',par('Tülay: Kur’an’da “Namaz kılın.” anlamında emir var ama rekât sayılarını bulamadım.','Öğretmen: Onu Peygamber’in kılışından öğreniriz.','Tülay: Demek ki biri emri veriyor, öteki yolunu gösteriyor.')),
 a('Soruya nereden başlarım? Son sözü bul. Tülay sonunda **bir sonuca** varıyor.'),
 b('Eşleştirelim.','emri veren → Kur’an','yolunu gösteren → sünnet','ilişki: sünnet açıklar ve uygular'),
 a('Şimdi şıkları metne göre sına.',tablo([['Sünnet Kur’an’ı açıklar.','var: “yolunu gösteriyor”'],['Kur’an’a gerek yoktur.','ters: emir orada'],['Rekât sayısı Kur’an’da yazar.','ters: “bulamadım”']],['Yargı','Metinde'],(150,155))),
 a('Doğru yargı, metinde **parmağını koyabildiğin** yargıdır. Ters düşenleri de bir sözle eleyebildin.')],
 Q('Bu konuşmadan hangisi çıkarılır?','İki kaynak birbirini tamamlar.',('Sünnet, Kur’an’dan önce gelir.','Birinci kaynak Kur’an’dır, sünnet onu açıklar.'),('Namaz emri yalnız sünnette vardır.','Tülay emri Kur’an’da görmüş.'),'Evet: emir ile uygulama birlikte anlaşılır.'),
 [a('Harita ile rehberi düşün. Harita yolu bildirir, rehber yürüyerek gösterir. İkisiyle yol daha kolay bulunur.')],
 Q('“Zekât verin.” emri Kur’an’da, oranlarının ayrıntısı hadislerdedir. Bu ne gösterir?','Sünnetin açıklayıcı olduğunu',('Sünnetin emri kaldırdığını','Emir duruyor, ayrıntı ekleniyor.'),('Hadisin ayet olduğunu','Ayet Allah’ın sözü, hadis Peygamber’in sözüdür.'),'Evet: ayrıntıyı sünnet veriyor.')),
]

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
X1,X2,X3,X4='Paylaşmak','Zekât','Sadaka','Hz. Şuayb ve Mâûn suresi'
parca=[
P(X1,'Paylaşmak neden önemli?',[
 a('Kışın bir komşunun sobası bozuldu. Biri odun getirdi, biri çorba, biri de sobayı onardı. Akşama ev yeniden ısındı.'),
 a('Kimse tek başına her şeyi çözmedi. Herkes **elinde olandan** verdi. Buna **yardımlaşma** denir.'),
 a('İslam dini, insanların birbirine destek olmasını ister. Kur’an’da iyilikte yardımlaşmayı öğütleyen ayetler vardır.'),
 a('Hz. Muhammed’in, komşusu açken tok yatmayı doğru bulmadığını anlatan bir sözü de çok bilinir.'),
 a('Yardımlaşma iki tarafa da iyi gelir.',dal('Yardımlaşma',('Alan kişi','ihtiyacı karşılanır, yalnız kalmaz',B2),('Veren kişi','cimrilikten uzaklaşır, huzur bulur',B1),('Toplum','kırgınlık azalır, güven artar',B3)))],
 Q('Yardımlaşmanın **topluma** yararı hangisidir?','İnsanlar arasında güven oluşur.',('Bir kişinin karnı doyar.','Bu, alan kişiye olan yarar. Toplum herkesi kapsar.'),('Veren kişi huzur duyar.','Bu, veren kişiye olan yarar.'),'Evet: güven, bütün insanları ilgilendirir.'),
 [a('Toplumu bir halat çekme takımı gibi düşün. Biri tökezleyince ötekiler tutarsa takım ayakta kalır.')],
 Q('Yardımlaşmanın **veren kişiye** yararı hangisidir?','Cimrilikten uzaklaşmak',('Borcunun ödenmesi','Borcu ödenen, yardımı alan kişidir.'),('Bütün mahallenin güzelleşmesi','Bu, topluma olan yarar.'),'Evet: vermeyi öğrenen, malına esir olmaz.')),
P(X1,'Nasıl verilir?',[
 a('İki kişi aynı yardımı yapıyor. Biri sessizce bırakıyor. Öteki herkese anlatıyor ve “Sana ben yardım ettim.” diyor.'),
 a('Verdikleri aynı ama yaptıkları aynı değil. İkincisi, yardım alan kişiyi **incitti**.'),
 a('Bir iyiliği karşıdakinin yüzüne vurmaya **başa kakmak** denir. İslam’a göre başa kakmak, iyiliğin değerini götürür.'),
 a('Başkaları görsün diye yapmaya da **gösteriş** denir. O da istenmez.'),
 a('Müslüman, yardımı **Allah rızası için** yapar. Bu, karşılığını insanlardan beklememek demektir.'),
 a('İkisini yan yana koyalım.',tablo([['Allah rızası için yapar','Görsünler diye yapar'],['Karşıdakini incitmez','Başa kakar'],['Kullanılabilir olanı verir','İşe yaramayanı verir']],['İstenen','İstenmeyen']))],
 Q('Hangi davranışta **başa kakma** vardır?','“O gün sana ben para vermiştim, unutma.” demek',('Yardım paketini kapıya bırakıp gitmek','Kimse incinmiyor, sessizce yapılmış.'),('Arkadaşına “Bir ihtiyacın var mı?” diye sormak','Bu, ilgilenmektir. İyilik yüze vurulmuyor.'),'Evet: iyiliği hatırlatıp kişiyi mahcup ediyor.'),
 [a('Birine hediye verdiğini düşün. Her görüşmede “Hediyemi beğendin mi, pahalıydı.” dersen o hediye karşıdakine yük olur. Başa kakmak da böyledir.')],
 Q('Hangi davranışta **gösteriş** vardır?','Bağış yaparken herkes görsün diye fotoğraf paylaşmak',('Bağışı isim yazmadan bırakmak','İsim yok, görülme isteği yok.'),('Bağış için birikim yapmak','Birikim yapmak hazırlıktır, gösteriş değil.'),'Evet: amaç yardımdan çok, görülmek olmuş.')),
P(X2,'Zekât nedir?',[
 a('Dolu bir buğday ambarı düşün. İslam’a göre bu ambarda, ihtiyaç sahibinin de küçük bir **payı** vardır.'),
 a('O payı ayırıp sahibine ulaştırmaya **zekât** denir.'),
 b('Tanımı parça parça kuralım.','Kim? Dinen zengin sayılan Müslüman','Ne verir? Malının belirli bir bölümünü','Ne zaman? Yılda bir kez','Kime? İhtiyaç sahiplerine','Niçin? Allah rızası için'),
 a('Zekât **farzdır**. Farz, İslam’da yapılması kesin olarak istenen iş demektir. Namaz ve oruç da farzdır.'),
 a('Ama herkese farz değildir. Yalnız **şartlarını taşıyana** farzdır. Şartları birazdan göreceğiz.'),
 a('Sözcüğün sözlük anlamı da ilginçtir: **artma, bereket, temizlenme**. Verilen pay, malı ve gönlü temizler diye düşünülür.')],
 Q('Zekâtla ilgili hangisi doğrudur?','Yılda bir kez verilir.',('Bütün Müslümanlara farzdır.','Şartı var: dinen zengin olmak.'),('Miktarını kişi dilediği gibi belirler.','Zekâtta malın **belirli** bir bölümü verilir.'),'Evet: malın üzerinden bir yıl geçince verilir.'),
 [a('Zekâtı üç sözcükle aklında tut: **zengin, belirli, yılda bir**. Bu üçünü bir arada görünce zekâtı düşün.')],
 Q('“Temizlenme” anlamı neyi anlatır?','Malın başkasının hakkından arınmasını',('Evin her yıl temizlenmesini','Buradaki temizlik elle yapılan temizlik değil.'),('Paranın yenisiyle değiştirilmesini','Para değişmez, içindeki pay ayrılır.'),'Evet: pay ayrılınca mal arınır.')),
P(X2,'Kim zekât verir? Nisap',[
 a('“Zengin” sözü herkese göre değişir. Bunun için dinde bir ölçü belirlenmiştir. Bu ölçünün adı **nisap**.'),
 a('Nisap, dinen zengin sayılmak için gereken **en az** mal miktarıdır. Altında bu miktar yaklaşık 80 gramdır.'),
 a('Nisaba bakmadan önce kişinin **borcu** ve **temel ihtiyaçları** çıkarılır. Oturulan ev, giyilen giysi temel ihtiyaçtır.'),
 a('Kalan mal nisaba ulaşıyorsa bir şeye daha bakılır: Üzerinden **bir yıl** geçmiş mi?'),
 a('Sırayla sorarız.',akis(('Borç ve temel ihtiyacı çıkar',B1,'önce bu'),('Kalan, nisaba ulaşıyor mu?',B2,'ölçü'),('Bir yıl geçti mi?',B2,'süre'),('Zekât verir',B3,'hepsi tamam'))),
 b('Birlikte: Nisap 500 bin lira sayılsın. Fadime’nin 700 bin lirası, 300 bin lira borcu var.','700 − 300 = 400 bin lira','400 bin, 500 binden az','sonuç: zekât vermekle yükümlü değil'),
 a('Ayrıca kişinin Müslüman, akıllı ve ergenlik çağına gelmiş olması gerekir.')],
 Q('Nisap 500 bin lira sayılsın. Kimin parası nisaba ulaşır?','800 bin lirası, 200 bin borcu olan',('600 bin lirası, 200 bin borcu olan','Borcu çıkar: 400 bin kalır. Nisapla karşılaştır.'),('450 bin lirası olan, borcu olmayan','Borç yok ama 450 bin, 500 binden az.'),'Evet: 800 − 200 = 600 bin, nisabı geçer.'),
 [a('Nisabı bir çizgi gibi düşün. Boyunu ölçmeden önce ayakkabını çıkarırsın. Borcu çıkarmak da böyle: gerçek miktar o zaman görülür.')],
 Q('Bir kişinin parası nisabı geçiyor ama bu parayı **iki ay önce** kazanmış. Zekât için ne eksiktir?','Bir yılın geçmesi',('Paranın daha çok olması','Miktar yeterli, nisabı geçiyor.'),('Kişinin borçlanması','Borç bir şart değildir.'),'Evet: malın üzerinden bir yıl geçmelidir.')),
P(X2,'Ne kadar verilir?',[
 a('Zekâtın oranı malın türüne göre değişir. En çok karşına çıkacak olan **kırkta bir**dir.'),
 a('Kırkta bir şudur: Malı 40 eş parçaya böl, **1 parçasını** ver. 39 parça sende kalır.'),
 b('Birlikte: 120.000 liranın zekâtı kaç liradır?','önce 10’a böl: 120.000 ÷ 10 = 12.000','sonra 4’e böl: 12.000 ÷ 4 = 3.000','zekât: 3.000 lira'),
 a('Neden önce 10, sonra 4? Çünkü 10 × 4 = 40. İki küçük bölme, bir büyük bölmenin yerini tutar.'),
 a('Toprak ürününde oran başkadır. Yağmurla sulanan üründe **onda bir**, emek ve parayla sulananda **yirmide bir** verilir.'),
 a('Oranlar bir arada.',tablo([['Para, altın, ticaret malı','kırkta bir'],['Yağmurla sulanan ürün','onda bir'],['Masrafla sulanan ürün','yirmide bir'],['Koyun ve keçi (40 tane)','bir tane']],['Mal','Zekâtı'],(180,120))),
 a('Çok masraf yapan daha az verir. Kişinin emeği ve gideri gözetilmiştir.')],
 Q('200.000 liranın zekâtı kaç liradır?','5.000',('20.000','Bu, onda biri. Bir de 4’e bölmek gerekir.'),('10.000','Bu, yirmide biri. O oran masrafla sulanan üründedir.'),'Evet: 200.000 ÷ 10 = 20.000, sonra ÷ 4 = 5.000.'),
 [b('Yüz lirayla dene.','100 liranın onda biri 10 lira','10 liranın dörtte biri 2,5 lira','yani her 100 liradan 2,5 lira')],
 Q('Yağmurla sulanan tarladan 2000 kg buğday alındı. Zekâtı kaç kilogramdır?','200',('100','Bu, yirmide biri. O, masrafla sulanan ürün içindir.'),('50','Bu, kırkta biri. O, para ve altın içindir.'),'Evet: onda bir, 2000 ÷ 10 = 200.')),
P(X2,'Zekât kimlere verilir?',[
 a('Zekâtın kimlere verileceği Kur’an’da, Tevbe suresinde sayılmıştır.'),
 a('En çok karşına çıkacak dördü şunlar.',tablo([['Yoksul','geçinecek malı olmayan'],['Düşkün','çok zor durumda olan'],['Borçlu','borcunu ödeyemeyen'],['Yolda kalmış','yolculukta parasız kalan']],['Kişi','Durumu'],(110,190))),
 a('Ayette ayrıca zekât toplayan görevliler, kalbi İslam’a ısındırılacaklar, özgürlüğüne kavuşturulacak köleler ve Allah yolunda olanlar da sayılır.'),
 a('Yolda kalmış kişi, evinde zengin olabilir. Ama **o anda** parasızdır, bu yüzden verilebilir.'),
 b('Birlikte bakalım: Kim alabilir?','işsiz ve kirasını ödeyemeyen → alabilir','borcunu ödeyemeyen esnaf → alabilir','üç dükkânı olan tüccar → alamaz'),
 a('Ortak nokta: **ihtiyaç**. Zekât, ihtiyaç sahibinin hakkıdır.')],
 Q('Zekât hangisine **verilemez**?','Birikimi nisabı geçen kişiye',('Cüzdanı çalınıp yolda kalan yolcuya','Yolda kalmış kişi, listede var.'),('Borcunu ödeyemeyen işçiye','Borçlu kişi, listede var.'),'Evet: dinen zengin sayılana zekât verilmez.'),
 [a('Bir kapı düşün, üstünde “ihtiyaç” yazıyor. O kapıdan ihtiyacı olan geçer. Zengin kişi geçemez.')],
 Q('Şehirde zengin olan biri yolculukta parasını yitirdi, dönemiyor. Ona zekât verilebilir mi?','Verilebilir, yolda kalmıştır.',('Verilemez, evinde parası vardır.','O paraya şu anda ulaşamıyor.'),('Yalnız ramazanda verilebilir.','Yolda kalmış olmak için ay şartı yoktur.'),'Evet: o anda ihtiyaç içindedir.')),
P(X2,'Yakınlara zekât verilir mi?',[
 a('Bir babanın, küçük çocuğuna yemek alması zekât mıdır? Hayır. Çocuğuna bakmak **zaten görevidir**.'),
 a('Kural buradan çıkar: Kişi, bakmakla yükümlü olduğu yakınlarına zekât veremez.'),
 a('Ayıralım.',tablo([['anne, baba','kardeş'],['dede, nine','amca, hala'],['çocuk, torun','dayı, teyze'],['eş','yeğen']],['Verilmez','İhtiyacı varsa verilir'])),
 a('Sol sütunda **yukarı** doğru anne baba, **aşağı** doğru çocuklar var. Bir de eş var.'),
 b('Birlikte: Kemancı Naz’ın halası borçlu, dedesi hasta.','hala → sağ sütun, verilebilir','dede → sol sütun, zekât verilmez','dedesine zaten kendisi bakar'),
 a('“Verilmez” demek “yardım edilmez” demek değildir. Tersine, onlara bakmak zekâttan önce gelen bir görevdir.')],
 Q('İhtiyacı olan hangi yakına zekât verilebilir?','Kardeşe',('Toruna','Torun, aşağı doğru giden sırada. Bakmak görevdir.'),('Nineye','Nine, yukarı doğru giden sırada. Bakmak görevdir.'),'Evet: ihtiyaç sahibi kardeşe verilebilir.'),
 [a('Bir merdiven çiz. Üst basamaklarda anne, baba, dede, nine; alt basamaklarda çocuk ve torun. Merdivendekilere zekât verilmez. Yanda duran akrabalara verilebilir.')],
 Q('Zekât hangisine **verilmez**?','Babaya',('İhtiyacı olan amcaya','Amca yanda durur, merdivende değil.'),('İhtiyacı olan komşuya','Komşuya bakmakla yükümlü değilsin, verilebilir.'),'Evet: babaya bakmak zaten evladın görevidir.')),
P(X3,'Sadaka: Her iyilik',[
 a('Yaşlı birinin torbasını taşıdın. Para vermedin. İslam’a göre bu da bir **sadakadır**.'),
 a('**Sadaka**, Allah rızası için, karşılık beklemeden yapılan her türlü iyiliktir.'),
 a('Hz. Muhammed’in hadislerinde güler yüzün, güzel sözün, yoldan zararlı bir şeyi kaldırmanın da sadaka olduğu anlatılır. **Hadis**, onun sözlerine verilen addır.'),
 a('Zekâtla karıştırma. Farkları şunlar.',tablo([['farz','gönüllü'],['dinen zengin olan verir','herkes verebilir'],['yılda bir','her zaman'],['oranı belli','miktarı serbest']],['Zekât','Sadaka'])),
 b('Bir özel sadaka daha var: **fitre**.','ne zaman? ramazanda, bayram namazından önce','kim için? ailedeki her kişi için','niçin? bayrama kavuşmanın şükrü'),
 a('Fitrenin öteki adı **sadakaifıtır**dır. Yoksullar da bayrama sevinçle girsin diye bayramdan önce verilir.')],
 Q('Hangisi **sadakanın** özelliğidir?','Zengin olmayan da verebilir.',('Oranı kırkta birdir.','Belli oran zekâtta vardır.'),('Yılda yalnız bir kez verilir.','Yılda bir olan zekâttır.'),'Evet: güler yüz bile sadaka sayılır.'),
 [a('Sadakayı büyük bir çanta say. İçinde para da var, güler yüz de, bir bardak su da. Karşılık beklemeden verilen her iyilik bu çantaya girer.')],
 Q('Ramazanda, ailedeki her kişi için bayramdan önce verilen nedir?','Fitre',('Zekât','Zekât kişi başına değil, mala göre verilir.'),('Nisap','Nisap bir yardım değil, ölçüdür.'),'Evet: öteki adı sadakaifıtır.')),
P(X3,'Sadakaicariye: Süren hayır',[
 a('Bir yolcuya bir bardak su verdin. İçti, bitti. Güzel bir iyilik.'),
 a('Bir de çeşme yaptırdığını düşün. Bugün içen var, on yıl sonra da olacak. Yarar **sürüyor**.'),
 a('Yararı uzun süre devam eden hayra **sadakaicariye** denir. “Cariye” burada akan, süren anlamındadır.'),
 a('Karşılaştır.',tablo([['bir bardak su','çeşme'],['bir öğün yemek','aşevi'],['bir defter hediye etmek','kütüphane'],['bir meyve','meyve ağacı']],['Bir kezlik','Süren'])),
 a('Hz. Muhammed bir hadisinde, insan ölünce sevabı süren üç şeyi anlatır: süren sadaka, yararlanılan bilgi, dua eden hayırlı evlat.'),
 a('Eskiden insanlar han, köprü, hastane yaptırıp halka bırakırdı. Bu kurumlara **vakıf** denir. Vakıflar sadakaicariyeye örnektir.')],
 Q('Hangisi sadakaicariyedir?','Yol kenarına ağaç dikmek',('Arkadaşına öğle yemeği almak','Yemek bitince yararı tamamlanır.'),('Yaşlı birine yer vermek','Güzel bir sadaka ama geride süren bir eser yok.'),'Evet: gölgesi ve meyvesi yıllarca sürer.'),
 [a('Kendine şunu sor: “Ben gittikten sonra da insanlar bundan yararlanır mı?” Cevap evetse sadakaicariyedir.')],
 Q('Köyün köprüsünü yaptıran kişinin iyiliği neden sadakaicariyedir?','Yıllarca insanlar o köprüden geçeceği için',('Köprü pahalı olduğu için','Ölçü para değil, yararın sürmesidir.'),('Köprü ramazanda yapıldığı için','Sadakaicariyenin ayı yoktur.'),'Evet: yararı sürüp gidiyor.')),
P(X4,'Hz. Şuayb kimdir?',[
 a('Pazarda bir kilo elma aldın. Evde tarttın, 900 gram çıktı. Kendini nasıl hissedersin? Kandırılmış.'),
 a('Hz. Şuayb’ın gönderildiği **Medyen** halkı ticaretle uğraşırdı. Ama ölçüde ve tartıda **hile** yaparlardı.'),
 a('Peygamber, Allah’ın mesajını insanlara ulaştırmak için seçtiği kişidir. Hz. Şuayb da bu halkı uyardı.'),
 a('Çağrısını ve olanları sırayla görelim.',akis(('Halk eksik ölçüp tartıyor',B2,'sorun'),('Hz. Şuayb uyarıyor',B1,'çağrı'),('Çoğu dinlemiyor, onu tehdit ediyor',B2,'tepki'),('İnanmayanlar helak oluyor',BY,'sonuç'))),
 b('Neler öğütledi?','yalnız Allah’a kulluk edin','ölçüyü ve tartıyı tam yapın','insanların malını değersiz göstermeyin','yeryüzünde bozgunculuk çıkarmayın'),
 a('**Helak olmak**, yok olup gitmek demektir. Hz. Şuayb ve ona inananlar ise kurtulmuştur.'),
 a('Güzel ve etkili konuştuğu için ona “peygamberlerin hatibi” denmiştir. **Hatip**, topluluk önünde güzel konuşan kişidir.')],
 Q('Hz. Şuayb’ın kıssası en çok hangi konuda ders verir?','Alışverişte dürüstlük',('Gemi yapımı','Gemi, Hz. Nuh’un kıssasında geçer.'),('Rüya yorumlama','Rüyalar, Hz. Yusuf’un kıssasında geçer.'),'Evet: ölçüyü ve tartıyı tam yapmayı öğütledi.'),
 [a('Bir terazi düşün. Hz. Şuayb deyince aklına o terazi gelsin: iki kefesi de doğru olsun.')],
 Q('Hangisi, Hz. Şuayb’ın uyardığı davranışa benzer?','Sütün içine su katıp satmak',('Ürünün kusurunu alıcıya söylemek','Bu dürüstlüktür, onun istediği budur.'),('Dükkânı erken kapatmak','Kimse aldatılmıyor.'),'Evet: alıcı aldatılıyor, bu ticarette hiledir.')),
P(X4,'Mâûn suresi ne anlatır?',[
 a('Kur’an-ı Kerim’in bölümlerine **sure** denir. Mâûn suresi kısa bir suredir, yedi ayettir. **Ayet**, surelerin içindeki cümle ya da bölümdür.'),
 a('**Mâûn** sözcüğü yardım, küçük iyilik gibi anlamlara gelir. Komşuya ödünç verilen bir kap bile buna girer.'),
 a('Sure bazı davranışları **eleştirir**.',tablo([['yetimi itip kakmak','namazı önemsememek'],['yoksulu doyurmaya özendirmemek','gösteriş yapmak'],['en küçük yardımı esirgemek','']],['İnsanlara karşı','İbadette'])),
 a('**Yetim**, babası ölmüş çocuktur. Korunmaya ihtiyacı vardır.'),
 b('Eleştirilenin tersini yazalım, mesaj çıksın.','yetimi itme → yetimi koru','yardımı esirgeme → küçük de olsa yardım et','gösteriş yapma → içten ibadet et'),
 a('Genel mesaj: İçten ibadet ile insanlara iyilik **birlikte** olmalıdır. Biri ötekinin yerini tutmaz.')],
 Q('Mâûn suresinin mesajına uygun davranış hangisidir?','İsteyen komşusuna merdivenini ödünç vermek',('Namaz kılıp komşusuna yardım etmemek','Sure ikisini birlikte istiyor.'),('Yardım ederken övülmeyi beklemek','Gösteriş, surede eleştirilir.'),'Evet: küçük yardımı esirgememiş.'),
 [a('İki ayakla yürürsün. Bir ayak ibadet, bir ayak iyilik. Mâûn suresi, tek ayakla yürümeye çalışanı uyarır.')],
 Q('Surede hangisi **eleştirilir**?','Başkaları görsün diye ibadet etmek',('Yetime sahip çıkmak','Bu, istenen davranıştır.'),('Yoksulu doyurmak','Bu, istenen davranıştır.'),'Evet: gösteriş eleştirilen davranışlardandır.')),
P(X4,'Sınavdaki gibi: Metni kavrama bağlamak',[
 a('Sınavda soru “Zekât nedir?” diye gelmez. Küçük bir olay anlatılır, sen **kavramı bulursun**.'),
 a('İpucu sözlerini tanı.',tablo([['yılda bir, kırkta bir, nisap','zekât'],['ramazan, her kişi için','fitre'],['hâlâ yararlanılıyor','sadakaicariye'],['güler yüz, her zaman','sadaka'],['ölçü, tartı','Hz. Şuayb']],['Metindeki söz','Kavram'],(180,120))),
 a('Olay: “Dursun Usta yıllar önce köye bir değirmen yaptırdı. Köylü hâlâ ununu orada ücretsiz öğütüyor.”'),
 b('Adım adım çözelim.','soru: hangi kavrama örnek?','ipucu sözü: “hâlâ”, yarar sürüyor','zekât mı? yıl, oran, nisap yok','cevap: sadakaicariye'),
 a('Olumsuz soruya dikkat et: “söylenemez”, “değildir” sözünü görünce daire içine al. Üç doğru, bir yanlış arıyorsun.'),
 a('Kendi bildiğini metne ekleme. “Metinde bu nerede yazıyor?” diye sor, parmağını koy.')],
 Q('“Elif Hanım, evdeki beş kişi için ramazanın son haftasında yardım parası ayırdı.” Hangi kavram?','Fitre',('Zekât','Oran ve nisap yok. Kişi sayısı ve ramazan var.'),('Sadakaicariye','Süren bir eser yok.'),'Evet: ramazan ve kişi sayısı fitreyi gösterir.'),
 [a('Kavramları birer anahtar, metni kilit gibi düşün. Anahtarın dişleri ipucu sözleridir. Hepsi uyuyorsa doğru anahtardır.')],
 Q('“Tamer Bey altınlarını tarttı, bir yılı doldurduğunu gördü ve kırkta birini ayırdı.” Hangi kavram?','Zekât',('Fitre','Kişi sayısı ve ramazan yok. Oran var.'),('Vakıf','Halka bırakılan bir kurum yok.'),'Evet: bir yıl ve kırkta bir zekâtı gösterir.')),
P(X4,'Sınavdaki gibi: Tablodan hesap',[
 a('Son işimiz bir tablo. Nisap 600 bin lira sayılsın. Kim zekât verir, ne kadar?',tablo([['Orhan','640 bin','0','8 ay'],['Pelin','900 bin','100 bin','13 ay'],['Rıfat','750 bin','200 bin','20 ay']],['Kişi','Para','Borç','Süre'],(75,80,80,70))),
 a('Soruya nereden başlarım? **Sırayla:** önce borç, sonra nisap, sonra süre, en son oran.'),
 b('Orhan’a bakalım.','640 − 0 = 640 bin, nisabı geçti','süre 8 ay, bir yıl dolmadı','zekât zamanı gelmemiş'),
 b('Rıfat’a bakalım.','750 − 200 = 550 bin','550, 600’den az','zekât vermekle yükümlü değil'),
 b('Pelin’e bakalım.','900 − 100 = 800 bin, nisabı geçti','süre 13 ay, bir yıl doldu','800.000 ÷ 40 = 20.000 lira'),
 a('Zekâtı yalnız Pelin verir. Gördün mü, yalnız paraya değil **bütün şartlara** baktık.')],
 Q('Nisap 600 bin lira sayılsın. Sema’nın 1 milyon lirası, 600 bin borcu var, 15 ay geçmiş. Sonuç nedir?','Zekât vermekle yükümlü değildir.',('Zekâtı 25.000 liradır.','Borç çıkarılmadan hesaplanmış.'),('Zekâtı 10.000 liradır.','400 bin kalır ama önce nisapla karşılaştırmak gerekir.'),'Evet: 400 bin kalır, nisabın altındadır.'),
 [b('Üç kapı var, hepsinden geçmeli.','1. kapı: borç çıktı mı?','2. kapı: kalan nisabı geçti mi?','3. kapı: bir yıl doldu mu?')],
 Q('Nisap 600 bin lira sayılsın. Volkan’ın 720 bin lirası var, borcu yok, 14 ay geçmiş. Zekâtı kaç liradır?','18.000',('72.000','Bu, onda biri. Bir de 4’e bölmek gerekir.'),('36.000','Bu, yirmide biri. Parada oran kırkta birdir.'),'Evet: 720.000 ÷ 40 = 18.000.')),
]

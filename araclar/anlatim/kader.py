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
B1_,B2_,B3_,B4_='Kader ve evrenin düzeni','İnsanın özgürlüğü','Ecel ve tevekkül','Hz. Musa, Ayet el-Kürsi ve sınav'
parca=[
P(B1_,'Evrende bir düzen var',[
 a('Güneş her sabah doğar. Elma çekirdeğinden elma ağacı çıkar, armut çıkmaz. Su belli bir sıcaklıkta donar.'),
 a('Bu olaylar gelişigüzel değildir. Her birinin bir **ölçüsü** ve **düzeni** vardır.'),
 a('İslam’a göre bu düzeni kuran **Allah**’tır. Her şeyi bir ölçüye göre yaratmıştır. Kur’an’da bu anlama gelen ayetler vardır.'),
 a('**Ayet**, Kur’an’ın cümlelerine verilen addır.'),
 b('Birlikte bakalım: mevsimler.','kıştan sonra bahar gelir','sıra her yıl aynıdır','demek ki bir düzen var'),
 a('Kader konusu buradan başlar: **ölçü** ve **düzen**.',harita('Evrendeki düzen','Gece ile gündüzün sırası','Her tohumdan kendi bitkisi','Gezegenlerin yolu'))],
 q('Hangisi evrendeki düzene örnektir?',['Bir arkadaşın toplantıya geç kalması','Kıştan sonra her yıl baharın gelmesi','Kalemin masada unutulması'],1,['Bu, bir kişinin davranışıdır; değişmeyen bir düzen değildir.','Bu, bir kişinin unutmasıdır; değişmeyen bir düzen değildir.'],'Evet: mevsimler belli bir sırayla gelir.'),
 [a('Bir saat düşün. Çarkların hepsi ölçülü, biri ötekini çeviriyor. Müslümanlar evrendeki ölçünün de Allah’ın bilgisiyle konduğuna inanır.')],
 q('“Her şey bir ölçüye göre yaratılmıştır.” sözü en çok neyi anlatır?',['Evrende düzen olduğunu','Olayların gelişigüzel olduğunu','İnsanın hiç çalışmaması gerektiğini'],0,['Ölçü varsa gelişigüzellik yoktur.','Sözde çalışmayla ilgili böyle bir şey yok.'],'Evet: ölçü, düzen demektir.')),
P(B1_,'Kader ve kaza',[
 a('Bir ev yapılacak. Önce mimar **plan** çizer. Sonra zamanı gelince ev o plana göre **yapılır**.'),
 a('**Kader**: Allah’ın, olmuş ve olacak her şeyi bilmesi, bir ölçüye göre belirlemesidir. Örnekteki plana benzer.'),
 a('**Kaza**: Allah’ın bildiği ve belirlediği şeylerin **zamanı gelince gerçekleşmesidir**. Örnekteki yapma işine benzer.',tablo([['bilme, ölçü, plan','gerçekleşme'],['ev planı','evin yapılması']],['Kader','Kaza'])),
 a('Günlük dilde “kaza” deyince aklına trafik kazası gelir. Buradaki **kaza o değil**. Din dilinde “gerçekleşme” demektir.'),
 a('Kadere inanmak İslam’da **iman esaslarından**, yani inancın temel maddelerinden biridir.')],
 q('Belirlenen şeyin zamanı gelince gerçekleşmesine ne denir?',['Kader','Tevekkül','Kaza'],2,['Kader; bilme, ölçü ve belirlemedir, gerçekleşmeden öncesidir.','Tevekkül, elinden geleni yapıp Allah’a güvenmektir.'],'Evet: kaza, gerçekleşme demektir.'),
 [b('Sırayla düşün.','önce: bilgi ve ölçü, kader','sonra: zamanı gelince olması, kaza')],
 q('Din dilindeki “kaza” hangisine yakındır?',['Gerçekleşme','Çarpışma','Pişmanlık'],0,['Bu, günlük dildeki trafik kazasıdır.','Kaza sözünün böyle bir anlamı yok.'],'Evet: planlananın gerçekleşmesi.')),
P(B1_,'Evrensel yasalar 1: Fiziksel yasalar',[
 a('Bardağı elinden bırakırsan düşer. Türkiye’de de düşer, Japonya’da da. Dün de düşerdi, yarın da düşer.'),
 a('Her yerde ve her zaman geçerli olan kurallara **evrensel yasa** denir. İslam’a göre bu yasaları Allah koymuştur.'),
 a('Üç çeşidi var: **fiziksel**, **biyolojik**, **toplumsal**. Önce fiziksel.'),
 a('**Fiziksel yasalar** maddeyle, dünyayla, uzayla ilgilidir: yer çekimi, suyun donması, gece ile gündüz.',harita('Fiziksel yasalar','Bırakılan cisim düşer','Su ısınınca buharlaşır','Dünya dönünce gece gündüz olur')),
 a('Bilim insanları bu yasaları **araştırıp bulur**. İslam, evreni incelemeye ve düşünmeye teşvik eder.')],
 q('Hangisi fiziksel bir yasadır?',['Suyun ısınınca buharlaşması','Yavruların anne babaya benzemesi','Adaletsizliğin toplumu bozması'],0,['Bu canlılarla ilgilidir, biyolojiktir.','Bu insan topluluklarıyla ilgilidir, toplumsaldır.'],'Evet: maddeyle ilgili bir kural.'),
 [b('Soru: Konu ne?','madde, dünya, uzay: fiziksel','bitki, hayvan, insan bedeni: biyolojik','insan toplulukları: toplumsal')],
 q('Yer çekimi hangi yasalara girer?',['Toplumsal','Fiziksel','Biyolojik'],1,['Toplumsal yasalar insan topluluklarıyla ilgilidir.','Biyolojik yasalar canlıların yapısıyla ilgilidir.'],'Evet: cisimlerle ilgili bir yasadır.')),
P(B1_,'Evrensel yasalar 2: Biyolojik ve toplumsal',[
 a('**Biyolojik yasalar** canlıların yapısıyla ilgilidir: Canlılar doğar, büyür, beslenir, çoğalır ve ölür.'),
 a('Kedinin yavrusu kedi olur. Susuz kalan bitki kurur. Bunlar da biyolojik yasadır.'),
 a('**Toplumsal yasalar** insanların bir arada yaşamasıyla ilgilidir. Burada **neden ile sonuç** ilişkisi vardır.'),
 b('Birkaç örnek:','çalışan toplum gelişir','adaletin olmadığı yerde huzur bozulur','yardımlaşma güveni artırır'),
 a('Kur’an’da geçmiş toplumların başına gelenler anlatılır ve onlardan **ders alınması** istenir.',tablo([['fiziksel','taş düşer'],['biyolojik','fidan susuz kurur'],['toplumsal','adaletsizlik huzuru bozar']],['Yasa','Örnek'],w=(110,190)))],
 q('“Haksızlığın yayıldığı toplumda güven kalmaz.” Bu hangi yasaya örnektir?',['Biyolojik','Fiziksel','Toplumsal'],2,['Biyolojik yasa beden ve canlılıkla ilgilidir.','Fiziksel yasa madde ve evrenle ilgilidir.'],'Evet: konu, insanların birlikte yaşaması.'),
 [a('Cümlede toplum, millet, adalet, güven gibi sözler varsa toplumsal yasayı düşün. Doğmak, büyümek, beslenmek varsa biyolojik yasayı düşün.')],
 q('“Bütün canlılar beslenmek zorundadır.” Bu hangi yasaya örnektir?',['Biyolojik','Toplumsal','Fiziksel'],0,['Cümle toplulukların ilişkisini değil, canlının ihtiyacını anlatıyor.','Cümle maddeyi değil, canlıyı anlatıyor.'],'Evet: canlıların yapısıyla ilgili.')),
P(B2_,'İnsanın iradesi: Seçebilmek',[
 a('Sabah kalktın. Çay mı, süt mü? Ders mi, oyun mu? Doğruyu söylemek mi, saklamak mı? Bunları **sen seçersin**.'),
 a('Seçme ve karar verme gücüne **irade** denir. İslam’a göre Allah insana akıl ve irade vermiştir.'),
 a('Allah’ın iradesi sınırsızdır; buna **küllî irade** denir. İnsanınki sınırlıdır; buna **cüzî irade** denir. Cüzî, “küçük, sınırlı” demektir.',tablo([['Allah’a ait','insana ait'],['sınırsız','sınırlı']],['Küllî irade','Cüzî irade'])),
 a('Neden sınırlı? Çünkü bazı şeyleri **seçemezsin**: nerede doğduğunu, anne babanı, göz rengini.'),
 b('Ayıralım: seçebilir miyim?','boyum: hayır','arkadaşıma nasıl davrandığım: evet','doğduğum gün: hayır','derse çalışmak: evet')],
 q('Hangisi insanın kendi iradesiyle seçtiği bir şeydir?',['Doğduğu ülke','Yalan söylememek','Göz rengi'],1,['İnsan nerede doğacağını seçmez.','Göz rengi doğuştan gelir, seçilmez.'],'Evet: davranışımızı biz seçeriz.'),
 [a('İki kutu çiz. Birine “elimde olmayan”, ötekine “elimde olan” yaz. Davranış ve kararların hep ikinci kutuya girer.')],
 q('İnsanın sınırlı olan seçme gücüne ne denir?',['Küllî irade','Kaza','Cüzî irade'],2,['Küllî irade sınırsızdır ve Allah’a aittir.','Kaza, belirlenenin gerçekleşmesidir.'],'Evet: cüzî, sınırlı demektir.')),
P(B2_,'Seçiyorsan sorumlusun',[
 a('Topu bilerek komşunun camına attın, cam kırıldı. Kim sorumlu? Sen. Çünkü **seçebilirdin**, atmayabilirdin.'),
 a('**Sorumluluk**, yaptığının sonucunu üstlenmektir. İslam’a göre insan, akıl ve iradesiyle yaptıklarından sorumludur.'),
 a('Üç söz zincir gibi bağlıdır.',akis('Akıl: iyiyi kötüden ayırırım','İrade: birini seçerim','Sorumluluk: sonucunu üstlenirim')),
 a('Seçme gücü yoksa sorumluluk da yoktur. Kimse göz renginden ya da boyundan sorumlu tutulmaz.'),
 a('Kur’an’da insanın **çalışmasının karşılığını** alacağı anlatılır. Buna göre emek boşa gitmez, yapılan yanlış da görmezden gelinmez.')],
 q('İnsan neden davranışlarından sorumludur?',['Akıl ve iradesiyle seçtiği için','Hiç seçme hakkı olmadığı için','Boyunu kendisi belirlediği için'],0,['Seçme hakkı olmasaydı sorumluluk da olmazdı.','Boy seçilmez; davranış seçilir.'],'Evet: seçebilen, sonucunu üstlenir.'),
 [b('Ters yönden düşün.','ağaçtan düşen elma başa geldi','elmanın aklı yok, seçmedi','elma sorumlu tutulmaz','insan seçer, sorumludur')],
 q('Hangisinden insan sorumlu **tutulmaz**?',['Sınavda kopya çekmekten','Doğuştan gelen ten renginden','Verdiği sözü tutmamaktan'],1,['Kopya çekmek bir seçimdir.','Sözü tutmamak bir seçimdir.'],'Evet: seçemediği şeyden sorumlu olmaz.')),
P(B2_,'“Kaderim böyleymiş” demek',[
 a('Emniyet kemerini takmayan biri yaralanıyor ve “Kaderimde varmış.” diyor. Bu söz doğru bir anlayışı mı gösterir?'),
 a('Hayır. Kemeri takmamak **kendi seçimiydi**. Kaderi bahane edip sorumluluktan kaçmak, **yanlış bir kader anlayışıdır**.'),
 a('Şu soru akla gelebilir: “Allah ne yapacağımı biliyorsa ben nasıl özgürüm?” **Bilmek, zorlamak değildir.**'),
 b('Bir benzetme: takvim, güneşin yarın kaçta doğacağını yazar.','takvim önceden bilir','ama güneşi takvim doğurmaz','bilmek ayrı, zorlamak ayrı'),
 a('Bu yalnız bir benzetmedir. İslam’a göre Allah’ın bilgisi sınırsızdır; ama insan seçimini kendi iradesiyle yapar.'),
 a('İki tutumu karşılaştır.',tablo([['Çalışmadım, kaderim buymuş','Çalışmadım, sorumlusu benim'],['tedbir almaz','tedbir alır']],['Yanlış anlayış','Doğru anlayış']))],
 q('Hangisi **yanlış** kader anlayışına örnektir?',['Sınava çalışıp sonucu beklemek','Çalışmadan “kaderimde yokmuş” demek','Hasta olunca doktora gitmek'],1,['Elinden geleni yapıyor; bu doğru bir tutum.','Tedavi aramak doğru bir tutumdur.'],'Evet: kaderi bahane ederek sorumluluktan kaçıyor.'),
 [a('“Kader” sözünü duyunca bir şey sor: Bu kişi elinden geleni yapmış mı? Yapmadıysa söz bahane olarak kullanılıyor.')],
 q('Allah’ın her şeyi bilmesi insan için ne anlama **gelmez**?',['Yaptığından sorumlu olduğu','Aklını kullanması gerektiği','Kötülüğe zorlandığı'],2,['İnsan sorumludur; bilmek bunu ortadan kaldırmaz.','Akıl, doğruyu seçmek için verilmiştir.'],'Evet: bilmek, zorlamak değildir.')),
P(B2_,'Emek ve rızık',[
 a('Çiftçi tarlayı sürmeden, tohum ekmeden ürün bekler mi? Beklemez. Önce **emek** verir.'),
 a('**Rızık**, Allah’ın canlılara yaşamaları için verdiği yiyecek, içecek ve öteki nimetlerdir.'),
 a('Müslümanlar rızkı Allah’ın verdiğine inanır. Ama rızık **çalışarak aranır**. Oturup beklemek doğru görülmez.'),
 a('Nasıl kazandığın da önemlidir. İslam **helal**, yani dinen uygun kazancı ister. Hileyle, hırsızlıkla kazanmak yasaktır.',akis('Rızkı veren Allah’tır','İnsan çalışıp arar','Kazancı helal yoldan olur')),
 b('Bir örnek: Fırıncı Selim.','sabah erkenden hamur yoğurur: emek','tartıda hile yapmaz: helal kazanç','kazandığına şükreder: rızkın Allah’tan olduğunu bilir')],
 q('Rızık konusunda hangi davranış uygundur?',['Çalışmadan yiyecek gelmesini beklemek','Çabuk kazanmak için tartıda hile yapmak','Çalışıp dürüstçe kazanmak'],2,['Rızık, emek vererek aranır.','Bu, helal olmayan bir kazançtır.'],'Evet: emek ve helal kazanç bir arada.'),
 [a('Kuşu düşün. Yiyeceği yuvasına kendiliğinden gelmez; her sabah uçup arar. Rızkı arayan insanın durumu da böyledir.')],
 q('Rızık ne demektir?',['Allah’ın canlılara verdiği nimetler','Yalnız maaş','Ölüm vakti'],0,['Maaş rızkın yalnız bir örneği olabilir; rızık daha geniştir.','Ölüm vaktine ecel denir.'],'Evet: yiyecek, içecek ve öteki nimetler.')),
P(B3_,'Ömür ve ecel',[
 a('Her canlı doğar, yaşar ve ölür. Doğumla ölüm arasındaki süreye **ömür** denir.'),
 a('Ömrün sona erdiği vakte **ecel** denir. İslam’a göre eceli yalnız Allah bilir; vakti gelince ne öne alınır ne ertelenir.',S(96,L(40,40,280,40),*[f"<circle class='c-dolu2' cx='{x}' cy='40' r='8'/>" for x in (40,280)],T(40,74,'doğum',14),T(160,30,'ömür',15),T(272,74,'ecel',14))),
 a('“Öyleyse sağlığıma dikkat etmesem de olur.” diyebilir miyiz? **Hayır.** Can bize emanettir, korumak görevimizdir.'),
 b('Doğru tutum:','hasta olunca tedavi olurum','karşıya geçerken yola bakarım','vaktimi boşa harcamam'),
 a('Ecelin ne zaman geleceğini bilmemek insana şunu düşündürür: Zamanı **iyi değerlendirmek** gerekir.')],
 q('Ecel ne demektir?',['Yaşanan sürenin tamamı','Ömrün sona erdiği vakit','Elinden geleni yapmak'],1,['Yaşanan sürenin tamamına ömür denir.','Bu, tedbir almaktır.'],'Evet: ömrün bittiği an.'),
 [a('Bir yolu düşün. Yolun uzunluğu ömür, yolun bittiği nokta eceldir.')],
 q('Ecele inanan bir Müslüman için hangisi uygundur?',['Tedaviyi reddetmek','Kırmızı ışıkta geçmek','Sağlığını korumak'],2,['Can emanettir; tedavi olmak gerekir.','Kurala uymamak canı tehlikeye atar.'],'Evet: ecele inanmak tedbiri bırakmak değildir.')),
P(B3_,'Tevekkül: Önce yap, sonra güven',[
 a('Hz. Muhammed’e (s.a.v.) biri, devesini bağlamadan Allah’a güvenip güvenemeyeceğini sorar. O da **önce devesini bağlamasını**, sonra Allah’a güvenmesini öğütler.'),
 a('**(s.a.v.)**, Hz. Muhammed’in adından sonra saygı için yazılan bir kısaltmadır.'),
 a('İşte **tevekkül** budur: Elinden gelen her şeyi yapmak, **sonra** sonucu Allah’a bırakıp ona güvenmek.',akis('Çalış, tedbir al','Dua et, Allah’a güven','Sonucu sabırla bekle')),
 a('Sıra önemlidir. Birinci basamak atlanırsa buna tevekkül denmez; **tembellik** ya da ihmal denir.'),
 b('Birlikte: Zeynep’in sınavı var.','düzenli çalıştı: elinden geleni yaptı','dua etti, sonucu bekledi: güvendi','ikisi de var: tevekkül')],
 q('Hangisi tevekküle uygundur?',['Tohum ekmeden ürün beklemek','Tarlayı ekip bakımını yapmak, sonucu Allah’a bırakmak','Kapıyı açık bırakıp “bir şey olmaz” demek'],1,['Emek basamağı atlanmış.','Tedbir basamağı atlanmış.'],'Evet: önce emek, sonra güven.'),
 [b('İki kutuyu işaretle.','1. elinden geleni yaptı mı?','2. sonucu Allah’a bıraktı mı?','ikisi de evetse tevekkül')],
 q('Tevekkülün ilk basamağı hangisidir?',['Çalışmak ve tedbir almak','Hiçbir şey yapmadan beklemek','Sonuçtan şikâyet etmek'],0,['Beklemek ancak emekten sonra gelir.','Tevekkül eden, sonucu sabırla karşılar.'],'Evet: deve önce bağlanır.')),
P(B4_,'Bir peygamber tanıyorum: Hz. Musa (a.s.)',[
 a('**Peygamber**, Allah’ın mesajını insanlara ulaştıran seçilmiş kişidir. **(a.s.)** peygamberlerin adından sonra saygı için yazılır.'),
 a('Hz. Musa Mısır’da doğdu. O sırada Mısır hükümdarı **Firavun**, İsrailoğullarının yeni doğan erkek çocuklarını öldürtüyordu. İsrailoğulları, Hz. Musa’nın halkıdır.'),
 a('Annesi, Allah’tan gelen ilhamla onu bir sandığa koyup **Nil Nehri**’ne bıraktı. Sandığı Firavun’un sarayındakiler buldu. Musa sarayda büyüdü.'),
 a('Gençliğinde Mısır’dan ayrılıp **Medyen**’e gitti, orada çalıştı, evlendi. Dönüş yolunda, **Tur Dağı**’nda kendisine peygamberlik verildi.'),
 a('Kardeşi **Hz. Harun** ile Firavun’a gidip onu Allah’a inanmaya ve zulmü bırakmaya çağırdı. Firavun kabul etmedi.'),
 a('Hz. Musa halkını Mısır’dan çıkardı. Deniz mucizeyle yarıldı, onlar geçti; peşlerindeki Firavun boğuldu. Hz. Musa’ya **Tevrat** verildi.',akis('Nil’e bırakıldı, sarayda büyüdü','Medyen’e gitti','Peygamber oldu, Firavun’u uyardı','Halkını Mısır’dan çıkardı')),
 a('Bu hayattan çıkan dersler: zulme karşı durmak, elinden geleni yapıp Allah’a güvenmek, sabretmek.')],
 q('Hz. Musa’ya verilen kutsal kitap hangisidir?',['Tevrat','İncil','Kur’an-ı Kerim'],0,['İncil, Hz. İsa’ya verilmiştir.','Kur’an-ı Kerim, Hz. Muhammed’e indirilmiştir.'],'Evet: Tevrat, Hz. Musa’ya verildi.'),
 [b('Anahtar sözler:','sandık, Nil, saray: çocukluğu','Medyen: gençliği','Tur Dağı: peygamberlik','Firavun, deniz, Tevrat: mücadelesi')],
 q('Hz. Musa’ya Firavun’la mücadelesinde yardım eden kardeşi kimdir?',['Hz. İsa','Hz. Harun','Hz. Yusuf'],1,['Hz. İsa ondan çok sonra yaşamıştır.','Hz. Yusuf ondan önce Mısır’da yaşamıştır.'],'Evet: birlikte Firavun’a gittiler.')),
P(B4_,'Bir ayet tanıyorum: Ayet el-Kürsi',[
 a('Kur’an’ın bölümlerine **sure** denir. Ayet el-Kürsi, **Bakara** suresinde bulunan bir ayettir. Müslümanlar onu sık okur.'),
 a('Ayet **Allah’ı tanıtır**. Söylediklerini sade sözlerle, parça parça görelim.'),
 a('Allah **birdir**, ondan başka ilah yoktur. İlah, tapılan varlık demektir. Allah hep **diridir**, bütün varlıkları ayakta tutar.'),
 a('Onu uyku da uyuklama da tutmaz. Göklerde ve yerde ne varsa **onundur**. Onun izni olmadan kimse başkası için aracı olamaz.'),
 a('Her şeyi **bilir**. İnsanlar ise onun bilgisinden ancak onun dilediği kadarını kavrar. **Kürsü**sü, yani gücü ve egemenliği, gökleri ve yeri kaplar. Onları korumak ona zor gelmez.',harita('Ayet el-Kürsi','Allah birdir','Diridir, uyumaz','Her şey onundur','Her şeyi bilir','Gücü her yeri kaplar')),
 a('Kader konusuyla bağı şurada: Allah’ın **bilgisi** ve **gücü** sınırsızdır. Kader inancı da bu bilgiye ve güce inanmaya dayanır.')],
 q('Ayet el-Kürsi’nin ana konusu hangisidir?',['Zekâtın kimlere verileceği','Hz. Musa’nın hayatı','Allah’ın birliği, bilgisi ve gücü'],2,['Zekât başka ayetlerde geçer.','Hz. Musa’nın hayatı başka ayetlerde anlatılır.'],'Evet: ayet Allah’ı tanıtır.'),
 [a('Ayeti “Allah nasıldır?” sorusunun cevabı gibi düşün: Bir, diri, uyumaz, sahip, bilen, güçlü, yüce.')],
 q('“Onu ne uyku ne uyuklama tutar.” anlamı neyi vurgular?',['İnsanların az uyuması gerektiğini','Allah’ın her an her şeyden haberdar olduğunu','Gecenin gündüzden uzun olduğunu'],1,['Söz insanı değil, Allah’ı anlatıyor.','Sözde gece ile gündüz karşılaştırılmıyor.'],'Evet: hiçbir an habersiz kalmaz, varlığı gözetir.')),
P(B4_,'Hepsi birlikte: Hangi kavram?',[
 a('Kavramlar çok karışır. Tek tabloda toplayalım.',tablo([['kader','Allah’ın bilmesi, ölçüyle belirlemesi'],['kaza','zamanı gelince gerçekleşme'],['cüzî irade','insanın seçme gücü'],['tevekkül','önce emek, sonra güven'],['ecel','ömrün sonu'],['rızık','verilen nimetler']],['Kavram','Kısa anlamı'],w=(100,204))),
 a('Sınavda çoğu zaman kısa bir olay verilir, kavram sorulur. Olaydaki **davranışı** bul.'),
 b('Olay: Kaptan gemiyi kontrol etti, hava raporuna baktı, sonra “Allah’a emanet” deyip yola çıktı.','önce: kontrol ve rapor, tedbir','sonra: Allah’a güvendi','kavram: tevekkül'),
 b('Olay: Ece iki yoldan dürüst olanı seçti ve sonucuna katlandı.','seçti: irade','sonucuna katlandı: sorumluluk')],
 q('“Dede, ağaçları budadı, ilaçladı; sonra ‘Gerisi Allah’tan.’ dedi.” Hangi kavram anlatılıyor?',['Ecel','Kaza','Tevekkül'],2,['Metinde ömrün sona ermesiyle ilgili bir şey yok.','Vurgu gerçekleşmede değil, dedenin tutumunda.'],'Evet: önce emek verdi, sonra güvendi.'),
 [b('İpucu sözler:','elinden geleni yaptı, güvendi: tevekkül','seçti, karar verdi: irade','ömür, vakit doldu: ecel','ölçü, düzen, bilgi: kader')],
 q('“Kerem, arkadaşının unuttuğu parayı almakla geri vermek arasında karar verdi.” Hangi kavram öndedir?',['İrade','Rızık','Ecel'],0,['Metinde geçim ya da nimet anlatılmıyor.','Metinde ömürle ilgili bir şey yok.'],'Evet: iki yoldan birini seçiyor.')),
P(B4_,'Sınavdaki gibi: Metni yorumlamak',[
 a('Örnek metin: “Köyde sel riski vardı. Muhtar dere yatağına ev yapılmamasını istedi. Bazıları ‘Olacak olan olur.’ deyip dinlemedi. Yağmurdan sonra yalnız o evler zarar gördü.”'),
 b('Önce kim, ne yaptı?','muhtar: tedbir istedi','bazıları: dinlemedi, kaderi bahane etti','sonuç: tedbirsiz evler zarar gördü'),
 b('Yargı 1: “İnsan tedbir almaktan sorumludur.”','kanıt: uyarıyı dinlemeyen zarar gördü','metinden çıkar'),
 b('Yargı 2: “İnsan ne yaparsa yapsın sonuç değişmez.”','metinde tedbir alan zarar görmedi','metne ters, ele'),
 a('Bir ipucu: Bu konuda “insanın yapacağı bir şey yoktur” diyen şıklar çoğu zaman yanlış anlayışı anlatır. Yine de her seferinde **metne bak**.',akis('Kim, ne yaptı?','Tedbir ya da emek var mı?','Yargının kanıtını metinde bul'))],
 q('Metindeki “Olacak olan olur.” sözü hangi tutumu gösterir?',['Tevekkül etmeyi','Kaderi bahane edip tedbiri bırakmayı','Evrensel yasaları araştırmayı'],1,['Tevekkülde önce tedbir alınır; burada alınmamış.','Araştırma yok, uyarı bile dinlenmemiş.'],'Evet: tedbir almadan “olacak olur” demek bahanedir.'),
 [a('Muhtar ile dinlemeyenleri yan yana koy. İkisi de sele karşı. Biri önlem aldı, öteki almadı. Metin hangisini haklı çıkarıyor?')],
 q('Metindeki muhtarın davranışı hangi düşünceye uyar?',['Önce tedbir alınmalıdır','İnsan sorumlu değildir','Uyarı yapmak gereksizdir'],0,['Muhtar sorumluluk alıp uyarı yaptı.','Muhtar uyarı yaptı ve haklı çıktı.'],'Evet: riski görüp önlem istedi.')),
]

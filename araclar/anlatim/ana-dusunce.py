from ortak import *
import textwrap
def par(*x,w=37):
    # her öğe kendi kutusunda, kendi satırında: 'metin' ya da ('metin',renk)
    o=[];y=6
    for m in x:
        m,c=(m,BY) if isinstance(m,str) else m
        s=textwrap.wrap(m,w);h=len(s)*22+12;o.append(R(4,y,312,h,c));o+=[T(14,y+22+i*22,t,16,a='start') for i,t in enumerate(s)];y+=h+6
    return S(y,*o)
def metin(yaz):return par(yaz)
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
    # ortadaki sözden aşağı inen anlamlar: (örnek, anlam, renk)
    o=[R(110,6,100,32,BY),T(160,27,orta,16)];n=len(x);w=(320-8*(n+1))/n
    for i,(u,d,c) in enumerate(x):
        X=8+i*(w+8);o+=[L(160,38,X+w/2,64),R(X,64,w,32,c),T(X+w/2,85,u,14 if len(u)*7.2<w-4 else 12.5)];o+=[T(X+w/2,115+k*17,t,13) for k,t in enumerate(textwrap.wrap(d,int(w/7.2)))]
    m=max(len(textwrap.wrap(d,int(w/7.2))) for _,d,_ in x);return S(106+m*17,*o)
def tablo(sat,ust=None,w=(150,150)):
    # ortak.py tablosunun satır kıran hâli
    o=[];y=6;x0=(320-sum(w))/2
    for r in ([ust] if ust else [])+sat:
        W=[textwrap.wrap(c,int((w[j]-8)/7.2)) for j,c in enumerate(r)];n=max(map(len,W));h=n*18+12;x=x0
        for j,c in enumerate(W):
            o.append(R(x,y,w[j],h,'c-dolu' if r is ust else 'c-cizgi',0));o+=[T(x+w[j]/2,y+h/2+5+(k-(len(c)-1)/2)*18,t,14) for k,t in enumerate(c)];x+=w[j]
        y+=h
    return S(y+6,*o)
B1_,B2_,B3_,B4_,B5_='Paragrafı okumak','Konu ve ana düşünce','Yardımcı düşünce ve başlık','Kanıt aramak','Sınavdaki gibi'
parca=[
P(B1_,'Paragraf nedir?',[
 a('Bir arkadaşın sana sokakta gördüğü bir olayı anlatıyor. Beş altı cümle kuruyor ama hepsi **aynı olayla** ilgili.'),
 a('Bir konu etrafında toplanmış cümlelere **paragraf** denir. Sorularda ona “parça” ya da “metin” de derler. Üçü de aynı şey.'),
 a('İşte küçük bir paragraf.',par('Mahallemizin çeşmesi yazın hiç kurumaz.','Suyu dağdaki bir kaynaktan gelir.','Akşamları çocuklar burada serinler.')),
 b('Cümleler neyle ilgili, bakalım.','1. çeşme kurumaz','2. çeşmenin suyu nereden gelir','3. çeşmede serinlemek','ortak olan: çeşme'),
 a('Üç cümle üç ayrı şey söyledi ama hepsi çeşmeye bağlı. Paragraf okumak bu **bağı görmek** demektir.'),
 a('Uzun paragraf seni ürkütmesin. İçinde yine teker teker cümleler var. Biz de teker teker gideceğiz.')],
 q('Hangi cümle bu paragrafa **uymaz**?',['Çayın yanında simit verir.','Kedim bu sabah yemek yemedi.','En çok sabahları kalabalık olur.'],1,['Çay ocağında verilen şeyi söylüyor, paragrafla bağı var.','Çay ocağının kalabalık olduğu zamanı söylüyor, bağı var.'],'Evet: kedi, çay ocağıyla ilgili değil.',metin('Köşedeki çay ocağı küçüktür. İçinde yalnız üç masa vardır.')),
 [a('Paragrafı bir ip gibi düşün, cümleler de ipe dizilmiş boncuklar. İpin adı “çay ocağı”. O ipe geçmeyen boncuk dışarıda kalır.')],
 q('Bu üç cümlede ortak olan nedir?',['bisiklet','babası','kırmızı renk'],0,['Baba yalnız bir cümlede geçiyor.','Renk yalnız bir cümlede geçiyor.'],'Evet: üç cümle de bisikleti anlatıyor.',metin('Bisikletimin rengi kırmızı. Zincirini babam yağladı. Onunla her gün okula gidiyorum.'))),
P(B1_,'Uzun cümleyi kısaltmak',[
 a('Şu cümleye bak: “Yağmur dinince, sabahtan beri evde sıkılan çocuklar sevinçle sokağa fırladı.” Uzun, değil mi?'),
 a('Bir şey sor: **Kim, ne yaptı?** Ya da: **Ne, nasıldır?** Yalnız bunun cevabını yaz.'),
 b('Birlikte kısaltalım.','kim? çocuklar','ne yaptı? sokağa fırladı','notum: çocuklar dışarı çıktı'),
 a('Yağmur, sıkılmak, sevinç birer ayrıntı. Şimdilik kenarda dursunlar; gerekirse dönüp bakarsın.'),
 b('Bir tane daha: “Eskiden her mahallede bulunan kalaycılar bugün neredeyse hiç kalmadı.”','kim? kalaycılar','ne olmuş? kalmamış','notum: kalaycı kalmadı'),
 a('Not üç dört sözcüğü geçmesin. Uzun not, kısaltılmamış cümledir.')],
 q('“Dedem, kırılan sandalyeyi atmaya kıyamayıp iki saat uğraşarak onardı.” Bu cümlenin en iyi kısa notu hangisidir?',['onarım iki saat sürdü','sandalye önceden kırıktı','dede sandalyeyi onardı'],2,['Süre bir ayrıntı. Kim, ne yaptı?','Bu, işin öncesi. Dede ne yaptı?'],'Evet: kim? dede. Ne yaptı? Onardı.'),
 [a('Telgraf çektiğini düşün. Telgraf, sözcük başına para ödenen kısa mesajdı. En az sözcükle olayı anlatman gerek: “Dede sandalyeyi onardı.”')],
 q('“Geceleri açan bu çiçek, kokusuyla uzaktaki kelebekleri kendine çeker.” En iyi kısa not hangisidir?',['çiçek kelebek çeker','çiçek gece açar','kelebekler uzakta yaşar'],0,['Gece bir ayrıntı. Çiçek ne yapıyor?','Uzaklık bir ayrıntı. Çiçek ne yapıyor?'],'Evet: ne? çiçek. Ne yapar? Kelebekleri çeker.')),
P(B1_,'Notları yan yana koymak',[
 a('Şimdi her cümleyi kısaltıp notları dizelim. Paragrafın iskeleti ortaya çıkacak.'),
 a('Paragrafımız bu.',par('1. Eski istasyon yıllarca boş durdu.','2. Geçen bahar gençler onu temizleyip boyadı.','3. İçine raflar kurup kitap dizdiler.','4. Şimdi köylü akşamları orada okuyor.')),
 a('Her cümleye bir not.',akis(('istasyon boştu',B1,'önce'),('gençler boyadı',BY,'sonra'),('kitap dizdiler',BY,'sonra'),('köylü orada okuyor',B2,'şimdi'))),
 b('Notları tek cümlede topla.','boş istasyon → gençler → kitaplık','kısası: Boş istasyon kitaplığa dönüştü.'),
 a('Dört cümle bir cümle oldu. Sınavda bunu kafandan yaparsın ya da kenara oklarla yazarsın.'),
 a('Not alırken **“önce, sonra, şimdi”** sözlerine dikkat et. Değişimi onlar gösterir.')],
 q('Notlar şunlar: “fidan kurudu → çocuk her gün suladı → fidan yeşerdi”. Hepsini toplayan hangisidir?',['Fidan bir süre sonra kurudu.','Çocuk her gün su taşımayı çok sevdi.','Çocuğun bakımı fidanı canlandırdı.'],2,['Yalnız ilk notu anlatıyor. Sonunda ne oldu?','Sevdiğini söyleyen bir not yok.'],'Evet: başı, ortası ve sonu bu cümlede var.'),
 [a('Notları üç resimli bir çizgi roman say. Birine anlatırken ilk resimde durmazsın, son resme kadar gidersin.')],
 q('Notlar şunlar: “takım hep yendi → çalışmayı bıraktı → son maçı yitirdi”. Hepsini toplayan hangisidir?',['Takım maçlarını hep kazandı.','Çalışmayı bırakan takım yenildi.','Son maç, ötekilerin hepsinden daha zordu.'],1,['Yalnız ilk notu anlatıyor.','Maçın zorluğu notlarda yok.'],'Evet: başarı, gevşeme ve yenilgi, üçü de içinde.')),
P(B2_,'Konu: Ne anlatılıyor?',[
 a('Yanına oturan biri sordu: “Ne okuyorsun?” Sen de “Arıları.” dedin. İşte bu, konuyu söylemektir.'),
 a('Paragrafın üzerinde durduğu şeye **konu** denir. Birkaç sözcükle söylenir.'),
 a('Şu paragrafın konusunu bulalım.',par('Kirpi, tehlike sezince top gibi yuvarlanır.','Dikenleri her yana doğru kalkar.','Saldıran hayvan ona dokunamaz.')),
 b('Her cümlenin cevap verdiği ortak soruyu ara.','1. yuvarlanır','2. dikenler kalkar','3. dokunamazlar','ortak soru: Kirpi kendini nasıl korur?'),
 a('Konu: **kirpinin kendini koruması**. Yalnız “kirpi” demek yetmez, çünkü kirpinin yemeği, yuvası anlatılmıyor.'),
 a('Konu **yargı bildirmez**. “Kirpinin korunması” konudur. “Kirpi iyi korunur” deseydin bir yargı söylerdin, yani bir şey savunurdun.')],
 q('Bu paragrafın konusu hangisidir?',['Kahvenin ülkeye nasıl geldiği','Kahvenin nasıl pişirildiği','Kahve fincanlarının biçimi'],1,['Geçmişten söz eden cümle yok. Cümleler ne sırasını anlatıyor?','Fincandan yalnız sonda söz ediliyor. Öteki cümleler neyi anlatıyor?'],'Evet: su, ateş, köpük; hepsi pişirme işini anlatıyor.',metin('Önce soğuk su konur, kahve eklenip karıştırılır. Kısık ateşte beklenir. Köpük kabarınca fincana dökülür.')),
 [a('Paragrafa bir soru yakıştır: “Kahve nasıl pişirilir?” Üç cümle de buna cevap veriyor. Bu sorunun kendisi konudur.')],
 q('Bu paragrafın konusu hangisidir?',['Kar tanesinin oluşması','Kışın giyilmesi gerekenler','Kar tatili'],0,['Giysiden söz eden bir cümle yok.','Tatilden söz eden bir cümle yok.'],'Evet: her cümle tanenin nasıl oluştuğunu anlatıyor.',metin('Bulutun içindeki su buharı donar. Minik buz parçaları büyür, kollar çıkarır. Ağırlaşınca yere iner.'))),
P(B2_,'Konu ne dar ne geniş olmalı',[
 a('Konu sorularında yanlış şıklar iki türlü tuzak kurar: biri **çok dar**, biri **çok geniştir**.'),
 a('Paragrafımız.',par('Leylek, yuvasını yüksek yere kurar.','İnce dalları gagasıyla taşır.','Yuvayı her yıl biraz daha büyütür.')),
 a('Üç konu önerisi, üç ayrı boy.',tablo([['kuşlar','geniş: başka kuş yok'],['leyleğin yuvası','tam oturdu'],['ince dallar','dar: tek cümlede geçiyor']],['öneri','sonuç'],w=(125,180))),
 b('Sınamak için her cümleye sor: “Bu cümle o konuya girer mi?”','leyleğin yuvası: 1 ✓ 2 ✓ 3 ✓','ince dallar: 1 ✗ 2 ✓ 3 ✗'),
 a('Dar olan bazı cümleleri **dışarıda bırakır**. Geniş olan ise metinde olmayan bir sürü şeyi **içine alır**.'),
 a('Bir sözcüğün metinde geçmesi onu konu yapmaz. Konu **bütün cümleleri** kapsar.')],
 q('Bu paragrafın konusu hangisidir?',['Teknolojinin gelişmesi','Saat pilinin değiştirilmesi','Kol saatinin bakımı'],2,['Çok geniş. Telefon, bilgisayar da buna girer, metinde onlar yok.','Çok dar. Pil yalnız bir cümlede geçiyor.'],'Evet: temizlik, su ve pil; hepsi bakımla ilgili.',metin('Kol saatinin camı yumuşak bezle silinir. Suya sokulmaz. Pili bitince bekletilmeden değiştirilir.')),
 [a('Konu bir battaniye gibidir. Kısa olursa ayağın açıkta kalır. Çok büyük olursa yerlerde sürünür. Tam boy olan, bütün cümleleri örter.')],
 q('Bu paragrafın konusu hangisidir?',['Karpuzun yere değen yeri','İyi karpuzun seçilmesi','Yazın yenen meyveler'],1,['Dar kaldı, yalnız son cümlede var. Ses ve sap dışarıda kalıyor.','Geniş kaldı. Kavun, şeftali metinde yok.'],'Evet: ses, sap ve renk; hepsi seçmek için.',metin('Vurunca tok ses gelmelidir. Sapı kurumuş olmalıdır. Yere değen yeri sarı ise olmuş demektir.'))),
P(B2_,'Ana düşünce: Asıl söylenen',[
 a('Teyzen sana bir saat komşusunu anlattı. Sonunda “Yani diyeceğim, **iyilik unutulmaz**.” dedi. Bütün hikâyeyi bunun için anlatmış.'),
 a('Yazarın okura vermek istediği asıl yargıya **ana düşünce** denir. Yargı, bir şey hakkında söylenen tamamlanmış düşüncedir.'),
 a('Sorularda başka adlarla da gelir: “asıl anlatılmak istenen”, “vurgulanan düşünce”. Aradığın hep aynı.'),
 a('Konu ile ana düşünceyi yan yana koyalım.',tablo([['Ne anlatılıyor?','Ne deniyor?'],['birkaç sözcük','tam bir cümle'],['yürümek','Yürümek zihni açar.']],['konu','ana düşünce'],w=(145,160))),
 a('Şimdi bir paragrafta bulalım.',par('Yazamadığım günlerde masadan kalkarım.','Sokakta yarım saat dolaşırım.','Dönünce cümleler kendiliğinden gelir.')),
 b('Önce konu, sonra “Ne diyor?”','konu: yürümenin yazmaya etkisi','ne diyor? yürüyünce yazabiliyor','ana düşünce: Yürümek, düşünmeyi kolaylaştırır.')],
 q('Hangisi ana düşünce **olabilir**?',['Kitap okumanın yararları','Okumak insana yeni dünyalar açar.','Eski kitapların saklandığı yerler'],1,['Bu bir konu. Yararı var mı yok mu, bir cümle kurup söylemiyor.','Bu bir konu. O yerler hakkında ne dendiği belli değil.'],'Evet: tam bir cümle ve bir düşünce savunuyor.'),
 [a('Yazarın koluna gir ve sor: “İyi güzel anlattın da ne demek istiyorsun?” Verdiği tek cümlelik cevap ana düşüncedir. “Kitaplar” diye cevap vermez.')],
 q('Bu paragrafın ana düşüncesi hangisidir?',['Turşu kurmanın aşamaları','Turşu iyi olsun istiyorsan sabret.','Turşu en çok kış aylarında yenir.'],1,['Bu, bir yargı bildirmiyor. Yazar turşu hakkında ne diyor?','Kış metinde geçmiyor. Kapağı erken açınca ne oluyor?'],'Evet: erken açan ekşimemişini yiyor, bekleyen iyi turşu buluyor.',metin('Turşunun kapağını üç günde açan, ekşimemiş salatalık yer. Üç hafta bekleyen ise çıtır turşu bulur.'))),
P(B2_,'Ana düşünce nerede durur?',[
 a('Ana düşünce bazen bir cümle olarak yazılmıştır. Ama yeri hep aynı değildir.'),
 a('**Başta** olabilir: önce söyler, sonra açıklar.',par(('Bir dili öğrenmenin yolu konuşmaktır.',B2),'Kuralı bilen ama susan ilerleyemez.','Yanlış yapa yapa konuşan ise hızla açılır.')),
 a('**Sonda** olabilir: önce örnekler gelir, sonra toplar.',par('Usta, çırağa önce süpürge verdi.','Sonra aletleri sildirdi, isimlerini öğretti.',('Her iş, küçük adımlarla öğrenilir.',B2))),
 a('**Ortada** da durabilir. O yüzden “son cümle” diye ezberleme.'),
 b('Yazılı cümleyi şöyle sına. “Ötekiler bunu mu açıklıyor?”','“Her iş, küçük adımlarla öğrenilir.”','süpürge: küçük adım ✓','aletleri silmek: küçük adım ✓','ikisi de onu açıklıyor: ana düşünce'),
 a('Ana düşünce cümlesi çoğu zaman **geneldir**: tek bir kişiyi değil, herkesi anlatır.')],
 q('Ana düşünce hangi cümlededir?',['1','2','3'],0,['Bu, durgun sudan söz eden bir örnek. Hangi cümleyi açıklıyor?','Bu, demirden söz eden bir örnek. Hangi cümleyi açıklıyor?'],'Evet: su ve demir, birinci cümlenin örnekleri.',par('1. Kullanılmayan her şey bozulur.','2. Akmayan su kokar.','3. Kenarda duran demir paslanır.')),
 [a('Cümleleri bir masa gibi düşün. Üstteki tahta ana düşünce, ayaklar ötekiler. Ayakların hepsi **aynı tahtayı** taşır. Hangi cümleyi taşıyorlar?')],
 q('Ana düşünce hangi cümlededir?',['1','2','3'],2,['Bu, marangozun yaptığını anlatıyor. Bir örnek.','Bu, terzinin yaptığını anlatıyor. Bir örnek.'],'Evet: iki örnek de son cümleye bağlanıyor.',par('1. Marangoz, tahtayı iki kez ölçer.','2. Terzi, kumaşı kesmeden prova yapar.','3. İyi iş, acele etmeyenin elinden çıkar.'))),
P(B2_,'“Ama” gelince dur ve bak',[
 a('Biri sana “Araba güzel **ama** çok yakıyor.” dedi. Almanı mı istiyor? Hayır. Asıl söz “ama”dan **sonra** geldi.'),
 a('**Ama, fakat, oysa, ancak, gelgelelim, yine de** gibi sözler yazının yönünü değiştirir. Yazar çoğu zaman asıl söylemek istediğine onlardan sonra geçer.'),
 a('Paragrafta görelim.',par('Alkışı golü atan oyuncu alır.','Adı ertesi gün herkesin dilindedir.',('Oysa o topu ona getiren üç kişi vardır.',B2),('Başarı, tek kişinin eseri değildir.',B2))),
 b('“Oysa”nın iki yanını ayır.','önce: herkes golcüyü görüyor','sonra: topu getirenler var','yazar hangisini savunuyor? sonrasını'),
 a('Bu sözü görünce altını çiz. Sonra kendine sor: “Yazar neyi düzeltti?”'),
 a('Her “ama” ana düşünceyi göstermez. Bazen küçük bir ayrıntıyı bağlar. Kesin karar için yine bütün cümlelere bak.')],
 q('“Eski evimiz soğuktu, küçüktü. Yine de en çok orada güldük.” Yazar neyi öne çıkarıyor?',['Evin soğuk olduğunu','Evin küçük olduğunu','O evde mutlu olduklarını'],2,['Bu, “yine de”den önce kaldı. Sonrasında ne diyor?','Bu, “yine de”den önce kaldı. Sonrasında ne diyor?'],'Evet: ağırlık “yine de”den sonraki sözde.'),
 [a('“Ama”yı bir tahterevallinin ortası say. Önce söylenen uç yukarı kalkar, sonra söylenen uç ağır basar.')],
 q('“Robot, kutuları hızla diziyor. Fakat kırık olanı yalnız insan fark ediyor.” Yazar neyi öne çıkarıyor?',['İnsana hâlâ gerek olduğunu','Robotun hızlı olduğunu','Kutuların kırıldığını'],0,['Hız, “fakat”tan önce söylendi. Sonrasında kim öne çıkıyor?','Kırık kutu bir ayrıntı. Onu kim fark ediyor?'],'Evet: “fakat”tan sonra insanın işi anlatılıyor.')),
P(B2_,'Kısacası, örneğin, bu yüzden',[
 a('Yazar yolda sana tabelalar bırakır. Bazı sözler, sonra ne geleceğini haber verir.'),
 a('Tabelalar şunlar.',tablo([['kısacası, demek ki','sonuç geliyor'],['örneğin, sözgelimi','örnek, ayrıntı geliyor'],['çünkü','neden geliyor'],['bu yüzden, böylece','ortaya çıkan iş geliyor'],['ama, oysa, fakat','yön değişiyor']],['söz','haberi'],w=(145,160))),
 a('“**Kısacası**” ve “**demek ki**” en değerlileri. Yazar burada kendi özetini kendisi yapar.'),
 a('Kullanalım.',par('Bazı işler ertelendikçe büyür.','Örneğin damdaki küçük çatlak kışın akıtır.',('Demek ki küçük sorunu küçükken çözmeli.',B2))),
 b('Tabelalara göre ayıralım.','“örneğin” → çatlak: ayrıntı','“demek ki” → toplayan söz','ana düşünce: Sorunları büyümeden çöz.'),
 a('Çatlak yalnız bir örnek. Şıkta “Damlar kıştan önce onarılmalıdır.” görürsen aldanma, bu **örneği** söylüyor.')],
 q('Yazarın özetini hangi sözden sonra beklersin?',['örneğin','kısacası','çünkü'],1,['Bu sözden sonra örnek gelir, yani ayrıntı.','Bu sözden sonra neden gelir.'],'Evet: söyleneni toplayan söz budur.'),
 [a('Biri uzun uzun konuşuyor, sıkıldın. “Kısacası…” deyince kulağın dikilir. Çünkü şimdi asıl sözü söyleyecek.')],
 q('Bu paragrafın ana düşüncesi hangisidir?',['Komşular birbirine destek olmalıdır.','Komşudan tuz istemek ayıp değildir.','Anahtar evde unutulmamalıdır.'],0,['Tuz, “örneğin”den sonra gelen bir örnek.','Anahtar, “örneğin”den sonra gelen bir örnek.'],'Evet: “kısacası”dan sonra gelen söz bunu diyor.',metin('Komşu gerekir. Örneğin tuzun biter, anahtarın içeride kalır. Kısacası insan, yanındakine omuz vermelidir.'))),
P(B2_,'Yazılmamış ana düşünce',[
 a('Bazen yazar bir olay anlatır ve susar. Dersi **sana bırakır**. Masallarda, anılarda böyle olur.'),
 a('Olayımız.',par('Ece, resmini sınıfa göstermeye çekindi.','Öğretmen onu panoya asıverdi.','Ertesi gün üç kişi “Bana da çizer misin?” dedi.','Ece o akşam yeni boyalar istedi.')),
 a('Üç basamak çıkacağız.',akis(('Ne oldu? Resim beğenildi.',B1,'olay'),('Ne değişti? Ece çizmek istiyor.',BY,'değişim'),('Beğenilmek insana istek verir.',B2,'herkes için'))),
 b('Son basamakta kişiyi çıkar.','“Ece beğenilince istek duydu.” → yalnız Ece','“Beğenilmek insana istek verir.” → herkes'),
 a('Ana düşünceyi olaydan çıkarmanın yolu bu: **başta ne, sonda ne, aradaki değişimi ne sağladı?**'),
 a('Olayda olmayan bir ders uydurma. “Öğretmenler resimden anlamalıdır.” akla gelebilir ama değişimi bu anlatmıyor.')],
 q('Bu olaydan çıkan ana düşünce hangisidir?',['Kayık, satın alması pahalı bir araçtır.','Birlikte çalışınca zor iş yapılır.','Kıyıda kum çoktur.'],1,['Fiyattan söz edilmiyor. Kayık neden yürüdü?','Kum, işin zorluğunu gösteren bir ayrıntı. İş nasıl çözüldü?'],'Evet: tek başına olmayan, el ele verince oldu.',metin('Murat kayığı kumda tek başına itti, kıpırdamadı. Komşular geldi, hep birlikte bastırdılar. Kayık suya kaydı.')),
 [b('Aynı üç basamak.','başta: kayık kıpırdamıyor','sonda: suya iniyor','değişimi sağlayan: komşuların gelmesi')],
 q('Bu olaydan çıkan ana düşünce hangisidir?',['Yanlış yapan kişi işi bırakmalıdır.','Kek yapmak uzun sürer.','İnsan hatasından öğrenir.'],2,['Olaydaki kişi bırakmamış, yeniden denemiş.','Süreden söz edilmiyor. İkinci kek neden iyi oldu?'],'Evet: ilk hatayı bilmek ikinci keki kurtardı.',metin('İlk kekim yandı. Fırının derecesini not ettim. İkinci keki daha düşük ısıda pişirdim, tam kıvamında oldu.'))),
P(B2_,'Yanlış ana düşünceleri elemek',[
 a('Şıklar arasında kararsız kalırsan, yanlışların nasıl kurulduğunu bilmek işine yarar.'),
 a('Paragrafımız.',par('Halam her yaz bir komşusuna reçel öğretir.','Kavanozları birlikte doldururlar.','“Bildiğin seninle kalırsa ölür.” der.')),
 a('Ana düşünce: **Bilgi, paylaşıldıkça yaşar.** Yanlışlar ise şöyle kurulur.',tablo([['Reçel yazın yapılır.','ayrıntı'],['Paylaşmak güzeldir.','çok geniş'],['Bilgi herkese mutlaka öğretilmelidir.','çok kesin'],['Reçel sağlıklıdır.','metinde yok']],['yanlış şık','nedeni'],w=(200,105))),
 b('Her şıkka üç soru sor.','metinde dayanağı var mı?','bütün cümleleri kapsıyor mu?','metnin söylediğinden fazlasını mı söylüyor?'),
 a('“Mutlaka, asla, her zaman, yalnızca, tümüyle” sözleri uyarı ışığıdır. Yazar o kadar **kesin konuştu mu**, dönüp bak.'),
 a('Bir de şu: metinden **aynen alınmış** cümle tanıdık gelir, eli oraya gider. Tanıdık olması, asıl söz olduğunu göstermez.')],
 q('Bu paragrafın ana düşüncesi hangisidir?',['Telefon, günün hiçbir saatinde kullanılmamalıdır.','Sofrada telefonu bırakmak sohbeti canlandırır.','Sepet kapının yanında durur.'],1,['Metin yalnız sofradan söz ediyor. “Hiçbir saatinde” çok kesin.','Bu bir ayrıntı. Sepet konunca ne değişti?'],'Evet: telefon sepete girince konuşma başlamış.',metin('Kapının yanına bir sepet koyduk. Yemekte telefonlar oraya giriyor. İlk akşam sustuk, üçüncü akşam sofradan kalkamadık.')),
 [a('Şıkkı bir gömlek gibi metne giydir. Ayrıntı şık dar gelir, düğmesi kapanmaz. Çok kesin ya da geniş şık bol gelir, üstünden düşer.')],
 q('“Kısa bir şekerleme bana iyi geliyor, işe tazelenmiş dönüyorum.” Hangi ana düşünce çok kesin kalır?',['Kısa uyku insanı tazeler.','İş arasında kısa bir mola iyi gelir.','Herkes gündüz mutlaka uyumalıdır.'],2,['Metnin söylediğine yakın, aşırı bir söz yok.','Metnin söylediğine yakın, aşırı bir söz yok.'],'Evet: “herkes” ve “mutlaka” metinde söylenenden fazla.')),
P(B3_,'Yardımcı düşünce: masanın ayağı',[
 a('“Uyku öğrenmeye yarar.” dedin. Karşındaki “Neden?” diye sordu. Şimdi onu inandıracak bir şeyler söylemen gerek.'),
 a('“Uykusuz kişinin dikkati dağılır.” dersin. “İyi uyuyan, öğrendiğini daha uzun hatırlar.” dersin. Bunlar asıl sözünü **destekler**.'),
 a('Ana düşünceyi açıklayan, örnekleyen, nedenini gösteren düşüncelere **yardımcı düşünce** denir.',
  S(150,R(40,8,240,36,B2),T(160,31,'Uyku öğrenmeye yarar.',15),*[z for x,s,t in((58,'dikkat','dağılmaz'),(160,'bilgi','kalıcı olur'),(262,'beden','dinlenir')) for z in(L(x,44,x,74),R(x-46,74,92,50,B1),T(x,95,s,14),T(x,114,t,14))],T(160,143,'üstte ana düşünce, altta yardımcılar',13))),
 b('Hangisi hangisi, nasıl ayırırım?','“Neden?” diye sor','soruya cevap veren: yardımcı','sorulan söz: ana düşünce'),
 a('Yardımcı düşünceler metinde **gerçekten vardır**. Ana düşünce sorusunda çeldirici, yani aldatıcı şık olarak gelirler.'),
 a('“Metinde var, öyleyse cevap bu.” deme. “Yazar bütün yazıyı bunun için mi yazdı?” diye sor.')],
 q('Hangisi yardımcı düşüncedir?',['1','2','Hiçbiri'],1,['Buna “Neden?” diye sorulabiliyor. Cevabı öteki cümle veriyor.','İki cümleden biri ötekini açıklıyor. “Neden?” diye sor.'],'Evet: “Neden?” sorusuna cevap veriyor.',par('1. Ağaç dikmek kenti serinletir.','2. Yaprakların gölgesi yolun ısınmasını azaltır.')),
 [a('Araya “çünkü” koy: “Ağaç dikmek kenti serinletir **çünkü** gölge yolun ısınmasını azaltır.” “Çünkü”den sonra gelen yardımcıdır.')],
 q('Ana düşünce “Mahalle bakkalı yalnız alışveriş yeri değildir.” Hangisi ona yardımcı olur?',['Bakkalda ekmekten sabuna her şey satılır.','Bakkal, komşuların haberleştiği yerdir.','Bakkalın kepengi geçen yıl yeşile boyandı.'],1,['Bu, alışverişle ilgili. Ana düşünce başka bir yönü söylüyor.','Kepenk rengi, ana düşünceyi açıklamıyor.'],'Evet: alışverişin ötesinde ne olduğunu gösteriyor.')),
P(B3_,'Hangi düşünce destekler?',[
 a('Bazı sorular ana düşünceyi verir, onu **destekleyen** yardımcıları senden ister.'),
 a('Ana düşüncemiz: “**Evde** küçük önlemlerle elektrik **tasarrufu** yapılır.” Önemli iki sözün altını çiz: evde, tasarruf. Tasarruf, boşa harcamamaktır.'),
 b('Adayları bu iki söze göre sına.','Boş odanın ışığını kapatmak: evde ✓ tasarruf ✓','Fişi çekmek: evde ✓ tasarruf ✓','Santral kurmak: evde ✗'),
 a('**Santral**, elektrik üretilen büyük tesistir. O da elektrikle ilgili. Ama **konunun yakınından geçmek yetmez**, iki şart da tutmalı.')],
 q('Ana düşünce: “Yürüyüş, komşuları birbirine yaklaştırır.” Hangisi onu **desteklemez**?',['Yolda uzun uzun sohbet edilir.','Yürüyüş ayakkabısı pahalıdır.','Birlikte çıkanlar tanışır.'],1,['Sohbet insanları yaklaştırır, destekliyor.','Tanışmak insanları yaklaştırır, destekliyor.'],'Evet: ayakkabı fiyatının komşulukla ilgisi yok.'),
 [a('Her adayın önüne ana düşünceyi, araya “çünkü”yü koy. “Komşuları yaklaştırır **çünkü** ayakkabı pahalıdır.” Olmadı. O aday destek değil.')],
 q('Ana düşünce: “Bahçede çalışmak insanı dinlendirir.” Hangisi onu **destekler**?',['Bahçe aletleri her yıl biraz daha pahalanır.','Bahçenin kapısı her akşam kilitlenir.','Toprakla uğraşan, yorgunluğunu unutur.'],2,['Bu, aletlerin fiyatını söylüyor. Dinlenmekle ilgisi yok.','Bu, kapıyı anlatıyor. Dinlenmekle ilgisi yok.'],'Evet: “dinlendirir, çünkü yorgunluğunu unutur” oturuyor.')),
P(B3_,'Yardımcılardan ana düşünceye',[
 a('Bu kez iş tersine döner. Yardımcı düşünceler verilir, **ana düşünceyi** sen bulursun.'),
 a('Üç yardımcımız var. Tepedeki kutu boş.',
  S(136,R(110,8,100,34,B2),T(160,31,'?',18),*[z for x,s,t in((56,'gürültü','kuşu ürkütür'),(160,'gürültü','uykuyu böler'),(264,'gürültü','işitmeyi bozar')) for z in(L(160,42,x,74),R(x-50,74,100,50,B1),T(x,95,s,14),T(x,114,t,14))])),
 b('Ortak olanı topla.','üçünde de neden: gürültü','etkilenen: kuş, insan','sonuç: hep zarar','ana düşünce: Gürültü, canlılara zarar verir.'),
 a('Bulduğun cümleyi sına: araya “çünkü” koy, üç yardımcıyı da arkasına ekle. Biri bile oturmuyorsa cümlen **dar** kalmıştır.')],
 q('Yardımcılar: “Oyun paylaşmayı öğretir. Oyun sıra beklemeyi öğretir. Oyun yenilmeyi öğretir.” Ana düşünce hangisidir?',['Oyun, birlikte yaşamayı öğretir.','Oyunların bir bölümü çok uzun sürer.','Oyunda yenilmek herkesi üzer.'],0,['Süreden söz eden bir yardımcı yok.','Yalnız üçüncü yardımcıya yakın, ötekiler dışarıda.'],'Evet: paylaşmak, beklemek, yenilmek; üçü de birlikte yaşamak için gerekir.'),
 [a('Üç parmağınla aynı yeri gösterdiğini düşün. Parmaklar ayrı ayrı ama gösterdikleri yer bir. Ana düşünce, üçünün birden gösterdiği yerdir.')],
 q('Yardımcılar: “Kitap yeni sözcükler öğretir. Kitap başka ülkeleri tanıtır. Kitap geçmişi anlatır.” Ana düşünce hangisidir?',['Kitap okumak gözü yoran bir iştir.','Kitap, insanın bilgisini artırır.','Geçmişi öğrenmek için yalnız kitap gerekir.'],1,['Göz yorgunluğundan söz eden bir yardımcı yok.','Yalnız üçüncü yardımcıya yakın, ötekiler dışarıda.'],'Evet: sözcük, ülke, geçmiş; üçü de yeni bilgi.')),
P(B3_,'Başlık: metnin şemsiyesi',[
 a('Bir dükkânın tabelasını düşün. “Ayakkabı Tamiri” yazıyorsa içeride ekmek aramazsın. Metnin tabelası da **başlıktır**.'),
 a('İyi başlık **bütün cümleleri** altına alır. Metinde olmayan bir şeyi de vadetmez. Vadetmek, söz vermek demektir.'),
 a('Paragrafımız.',par('Bazı çiçekler gündüz kapalı durur.','Gün batınca yaprakları yavaşça açılır.','Kokuları gece kelebeklerini çağırır.')),
 a('Önerileri deneyelim.',tablo([['Çiçekler','geniş'],['Gece Kelebekleri','dar'],['Çiçek Bakımının Yolları','metinde yok'],['Gecenin Çiçekleri','tam']],['başlık','sonuç'],w=(190,105))),
 b('Bulma yolu hep aynı.','konuyu söyle: gece açan çiçekler','en önemli söz: gece','başlıkta bu ikisi var mı?'),
 a('Başlık bazen **benzetmeli** olur: “Karanlığın Bahçesi” gibi. Ne dediğini çevir: karanlıkta açan çiçekler. Uyuyorsa uygundur.')],
 q('Bu paragrafa en uygun başlık hangisidir?',['Bir Simidin Yolculuğu','Kahvaltının İnsana Yararları','Susamın Faydaları'],0,['Kahvaltıdan söz edilmiyor. Cümleler neyi izliyor?','Susam yalnız bir cümlede var, faydası da anlatılmıyor.'],'Evet: simidi hamurdan elimize kadar izliyoruz.',metin('Hamur gece yoğrulur. Halkalar pekmeze, susama bulanır. Fırından çıkınca tablaya dizilir, sabah elimize ulaşır.')),
 [a('Başlığı bir şemsiye gibi aç. Her cümleyi altına çağır: hamur, susam, fırın, tabla. Islanan cümle kalıyorsa şemsiye küçüktür.')],
 q('Bu paragrafa en uygun başlık hangisidir?',['Kentlerde Yaşam','Merdivenin Sesi','Asansörün Bir Günü'],2,['Çok geniş. Kentle ilgili yüzlerce şey var, metinde yok.','Merdiven metinde yok.'],'Evet: sabahtan geceye asansör anlatılıyor.',metin('Sabah okul çantaları taşır. Öğlen pazar poşetleriyle dolar. Akşam yorgun yüzler biner. Gece ışığı söner, bekler.'))),
P(B4_,'Kanıt: parmağını koyabiliyor musun?',[
 a('“Bu parçadan hangisi çıkarılabilir?” diye sorulduğunda iş değişir. Artık asıl düşünce değil, **metnin doğruladığı** herhangi bir bilgi aranıyor.'),
 a('Bir bilgiyi doğrulayan söze **kanıt** denir. Kural kısa: Parmağını kanıtın üstüne koyabiliyorsan çıkarılır.'),
 a('Paragrafımız.',par('Bakkal Hasan, dükkânı altıda açar.','Kış günlerinde kapının önüne tuz serper.','Akşam ekmek kalırsa kuşlara ufalar.')),
 b('Yargılara kanıt arayalım.','Erken kalkar. kanıt: altıda açar ✓','Buzdan sakınır. kanıt: tuz serper ✓','Kuşları düşünür. kanıt: ufalar ✓','Tek başına yaşar. kanıt: ? ✗'),
 a('“Buzdan sakınır” sözü metinde aynen yok. Ama tuzu **neden serptiği** belli. Kanıta dayanarak bir adım atabilirsin.'),
 a('İki üç adım birden atma. “Bir zamanlar buzda düşmüş.” dersen kanıt arkanda kalır.')],
 q('Bu paragraftan hangisi çıkarılabilir?',['Selma her gün aynı saatte biner.','Selma sürücüyü tanımaktadır.','Selma otobüste uyumuştur.'],2,['Yalnız bu sabah anlatılıyor. “Her gün” sözünün kanıtı yok.','Sürücü onu uyandırmış ama tanıştıklarını gösteren söz yok.'],'Evet: “Uyan kızım” sözü kanıt.',metin('Selma, otobüsün en arkasına oturdu. Son durakta sürücü yanına geldi: “Uyan kızım, geldik.”')),
 [a('Metni tek tanıklı bir dava gibi düşün. Tanık ne söylediyse o var. “Bence” ile başlayan sözler deftere yazılmaz.')],
 q('Bu paragraftan hangisi çıkarılabilir?',['Yağmur yağmıştır.','Rüzgâr çok sert esmiştir.','Hava yarın açacaktır.'],0,['Rüzgârla ilgili söz yok.','Yarınla ilgili söz yok.'],'Evet: ıslak şemsiye ve su birikintisi kanıt.',metin('Kapıyı açtım. Babam şemsiyesini silkeledi, ayakkabılarını çıkardı. Avludaki çukurlar su dolmuştu.'))),
P(B4_,'Kökte “çıkarılamaz” yazıyorsa',[
 a('Kök, sorunun kendisidir. Bazı köklerin sonunda olumsuz bir söz durur: çıkarıl**amaz**, değinil**memiştir**, yok**tur**, söylen**emez**.'),
 a('O zaman iş tersine döner. **Üç yargı metne uyar**, biri uymaz. Aradığın, uymayandır.'),
 a('İlk iş, olumsuz sözü daire içine al. Yoksa uyan ilk yargıyı işaretleyip geçersin.'),
 a('Örneğimiz.',par('Kütüphaneci Ayla, geciken kitaba kızmaz.','Yalnızca “Bitti mi?” diye sorar.','Bitmediyse süreyi uzatır.')),
 b('Soru: Hangisi çıkarılamaz? Yanlarına “var, yok” yaz.','Hoşgörülüdür. → kızmaz: var','Kitap okunsun ister. → “Bitti mi?”: var','Süreyi uzatabilir. → uzatır: var','Uzun yıllardır çalışır. → ?: yok'),
 a('“Yok” kalan cevaptır. Var, var, yok, var. Her yargıyı tek tek bakmadan işaretleme.')],
 q('Bu paragraftan hangisi **çıkarılamaz**?',['Kedi ailenindir.','Kedi yavruları üç tanedir.','Kedi yavrularını taşımıştır.'],0,['“Üç yavru” sözü yazıyor. Kanıtı var.','“Tek tek götürdü” sözü yazıyor. Kanıtı var.'],'Evet: kedinin kimin olduğu hiç söylenmiyor.',metin('Odunlukta bir kedi üç yavru doğurdu. Yağmur başlayınca onları tek tek çatı arasına götürdü.')),
 [b('Küçük bir çizelge yap.','üç yavru: var','taşıma: var','ailenin kedisi: yok'),
  a('Daire içine aldığın sözü yeniden oku: çıkarıla**maz**. Demek ki “yok” olanı işaretliyorsun.')],
 q('Bu paragraftan hangisi **çıkarılamaz**?',['Pazar haftada bir kurulur.','Pazarda peynir satılır.','Pazar çok ucuzdur.'],2,['“Her salı” sözü bunu gösteriyor. Kanıtı var.','“Peynirciler” sözü bunu gösteriyor. Kanıtı var.'],'Evet: fiyatla ilgili tek söz yok.',metin('Pazar yalnız her salı kurulur. Peynirciler girişte, sebzeciler arkada durur.'))),
P(B4_,'“Değinilmemiştir” ve “cevabı yoktur”',[
 a('**Değinmek**, bir konudan kısaca da olsa söz etmek demektir. “Hangisine değinilmemiştir?” demek, “Hangisinden **hiç söz edilmemiş**?” demektir.'),
 a('Bunun için paragrafın her cümlesine küçük bir **etiket** yapıştır.',tablo([['Kırlangıç çamurdan yuva yapar.','yuva'],['Uçarken böcek yakalar.','beslenme'],['Güzün sıcak yerlere gider.','göç']],['cümle','etiket'],w=(205,100))),
 b('Şıklar: yuvası, beslenmesi, göçü, ömrü.','yuva: var','beslenme: var','göç: var','ömür: etiket yok, cevap bu'),
 a('“Hangi sorunun cevabı **yoktur**?” da aynı iştir. Her soruyu metne sor. Cevap alamadığın soru, aradığındır.'),
 b('Dene: “Kırlangıç ne zaman göçer?” ve “Kaç yumurta bırakır?”','ne zaman göçer? güzün: cevap var','kaç yumurta? cevap yok'),
 a('Cevabı **kendin biliyor** olabilirsin. Bu sayılmaz. Soru senin bilgini değil, bu metni soruyor.')],
 q('Bu paragrafta zeytinle ilgili hangisine **değinilmemiştir**?',['Ne zaman toplandığına','Fiyatına','Nasıl toplandığına'],1,['“Kasımda” sözü zamanı söylüyor.','“Sırıkla, örtüye” sözleri nasıl toplandığını söylüyor.'],'Evet: fiyat hiçbir cümlede geçmiyor.',metin('Zeytin kasımda toplanır. Dallara sırıkla vurulur, taneler örtüye düşer. Bir bölümü yağ olur, bir bölümü sofraya gider.')),
 [a('Metni bir dolap say, her cümle bir çekmece. Çekmecelerin üstüne etiket yaz: zaman, toplama, kullanım. “Fiyat” yazan çekmece var mı?')],
 q('Bu paragrafta hangi sorunun cevabı **yoktur**?',['Çan nerededir?','Çan ne zaman çalar?','Çanı kim yapmıştır?'],2,['“Kulenin tepesinde” sözü cevap veriyor.','“Öğleyin” sözü cevap veriyor.'],'Evet: yapan kişiden söz edilmiyor.',metin('Kulenin tepesinde bronz bir çan durur. Her gün öğleyin çalar, sesi üç köyden duyulur.'))),
P(B4_,'Akla yatkın ama kanıtsız',[
 a('En çok yanıltan şıklar saçma olanlar değil, **akla yatkın** olanlardır. Üç biçimde gelirler.'),
 a('Paragrafımız.',par('Kursa ilk hafta yirmi kişi geldi.','Üçüncü hafta on iki kişi kaldı.','Öğretmen dersi yine aynı neşeyle anlattı.')),
 a('Kanıtsız üç yargı.',tablo([['Ders zor geldiği için ayrıldılar.','neden uyduruyor'],['Kurs yakında kapanacak.','geleceği söylüyor'],['Öğretmen herkesçe sevilir.','herkesi katıyor']],['yargı','sorunu'],w=(185,122))),
 b('Birincisini inceleyelim.','sayı azaldı mı? evet','nedeni yazıyor mu? hayır','“için” sözünün kanıtı yok ✗'),
 a('İki olayın art arda gelmesi, birinin ötekine **yol açtığını** göstermez. Metin bu bağı kurmuş mu, bak.'),
 b('Kanıtlı olan ne?','20’den 12’ye indi','“Katılanların sayısı azalmıştır.” ✓')],
 q('Bu paragraftan hangisi kesin çıkarılır?',['Uçurtma kötü yapılmıştır.','Uçurtma ikinci denemede uçmuştur.','Çocuk uçurtma uçurmayı çok sevmektedir.'],1,['İlk seferde neden düştüğü söylenmiyor. Rüzgâr da olabilir.','Sevdiği akla yatkın ama yazılı bir kanıt yok.'],'Evet: “ikincisinde yükseldi” sözü kanıt.',metin('Çocuk uçurtmayı bıraktı, uçurtma yere düştü. Yeniden koştu. İkincisinde yükseldi.')),
 [a('Her yargının önüne “**Metin söylüyor ki**” koy. “Metin söylüyor ki uçurtma kötü yapılmış.” Söylüyor mu? Hayır.')],
 q('“Lokanta bu ay iki kez kapalıydı.” Hangisi neden uyduruyor?',['Lokanta bu ay iki kez açılmadı.','Lokantanın kapalı olduğu günler oldu.','Aşçı hastalandığı için lokanta açılmadı.'],2,['Bu, aynı şeyi başka sözle söylüyor.','“İki kez kapalıydı” bunu doğruluyor.'],'Evet: aşçıdan söz eden bir kanıt yok.')),
P(B4_,'Sırayı bir adım sürdürmek',[
 a('Bazı metinlerde cevap hazır yazmaz. Verilen sırayı **bir adım sürdürmen** gerekir. Bu tahmin değildir, çünkü kuralı metin verir.'),
 a('Kuralımız.',par('Nöbeti her hafta sırayla tutarız.','Önce Ali, sonra Buse, sonra Can.','Ardından yine Ali’ye döneriz.','Geçen hafta nöbet Buse’deydi.')),
 b('Bu hafta nöbet kimde?','sıra: Ali → Buse → Can → Ali','geçen hafta: Buse','bir sonraki: Can'),
 a('Böyle sorularda kafadan gitme. Sırayı **oklarla kâğıda** yaz, bildiğin yere işaret koy, oku izle.')],
 q('Kurala göre bu hafta yemeği kim yapar?',['Baba','Anne','Abla'],0,['Anne geçen hafta yapmış. Sırada ondan sonra kim var?','Abla, babadan sonra geliyor. Anneden yalnız bir adım ilerle.'],'Evet: anneden sonra sıra babada.',metin('Pazar yemeğini sırayla yaparız: anne, baba, abla, sonra yine anne. Geçen hafta anne yaptı.')),
 [a('Parmağını “anne”nin üstüne koy, geçen hafta orası. Bir adım sağa kaydır. Parmağın nerede?')],
 q('Kurala göre yarın çiçekleri kim sular?',['Nur','Ece','Can'],1,['Nur, Can’dan önce geliyor. Ok geriye değil, ileriye gider.','Can bugün sulamış. Bir adım ilerle.'],'Evet: sıra bitince başa, Ece’ye dönülür.',metin('Çiçekleri her gün sırayla sularız: Ece, Nur, Can, sonra yine Ece. Bugün Can suladı.'))),
P(B4_,'Sayıdan yeni bilgi çıkarmak',[
 a('Metin bazen iki sayı verir, üçüncüsünü sana bırakır. Bulmak için küçük bir **çıkarma** yaparsın.'),
 a('Şu iki cümleye bak.',par('Geçen hafta dokuz kişiydik.','Bu hafta da dokuzuz ama ikisi yeni.')),
 a('Sayı aynı kaldı ama **kişiler aynı değil**. İçimizde iki yeni var.',
  S(92,*[z for i in range(9) for z in(R(20+i*32,12,24,34,B1 if i<7 else B2),)],T(128,72,'eskiler: 7',14),T(260,72,'yeniler: 2',14))),
 b('Geçen haftadan kaç kişi gelmemiş?','eskiden kalan: 9 − 2 = 7','geçen hafta kaç kişiydik? 9','gelmeyen: 9 − 7 = 2')],
 q('“Koroda on iki kişiyiz. Üçü bu ay katıldı.” Bu ay katılmayan, eskiden beri olan kaç kişi var?',['12','15','9'],2,['12, yenilerle birlikte toplam. Yeni gelenleri ayır.','Üç kişi zaten on ikinin içinde. Toplama değil, ayırma var.'],'Evet: 12 − 3 = 9.'),
 [a('Kişileri sandalyelere oturt. On iki sandalye dolu. Yeni gelen üç kişiyi ayağa kaldır. Oturan kaç kişi kaldı?')],
 q('“Rafta dün on kitap vardı. Bugün de on kitap var ama dördü yeni.” Dünkü kitaplardan kaçı artık rafta değil?',['4','6','10'],0,['6, dünden kalan kitapların sayısı. Dün kaç kitap vardı, kaçı eksildi?','10, raftaki bütün kitaplar. Önce yenileri ayır.'],'Evet: dünden kalan 10 − 4 = 6, giden 10 − 6 = 4.')),
P(B5_,'Parçadaki benzetmeyi çözmek',[
 a('Sınavda parçadan bir söz seçilir, “Yazar bununla ne anlatmak istiyor?” denir. Söz çoğu zaman bir **benzetmedir**: bir şey, başka bir şeyle anlatılır.'),
 a('Parçamız.',par('Dedem, okuduğu her kitaba küçük notlar yazar.','“Üstünde düşünülmeyen kitap, kapalı pencere gibidir.” der.',('“Not aldıkça pencere açılır.”',B2))),
 b('Her parçaya karşılık bul.','pencere = kitap','kapalı = üstünde düşünülmemiş','açılması = not alırken yeni şeyler görmek'),
 b('Kendi cümlen:','Üzerinde düşünerek okuyunca kitap bize yeni şeyler gösterir.','şıkta bunu ara'),
 a('Şıklarda gerçek pencereden söz eden varsa ele. Kitabın **eskimesinden** söz eden de olmaz; metin bunu söylemiyor.'),
 a('Karşılıkları kafandan değil, **aynı metnin içinden** bulmaya çalış. Dede ne yapıyor? Not alıyor. İpucu orada.')],
 q('“Kökünü sulamak” sözüyle ne anlatılmak isteniyor?',['Bahçe işlerini iyice öğrenmek','İşin temelini sağlam öğrenmek','Çok su içmek'],1,['Söz olduğu gibi anlaşılmış. Antrenör sporculara sesleniyor.','Sudan söz eden asıl konu değil. Antrenör neyi istiyor?'],'Evet: kök, temel hareketler; meyve ise gösterişli vuruş.',metin('Antrenör gösterişli vuruşa izin vermedi. Haftalarca duruşu ve adımı çalıştık. “Meyve istiyorsanız kökünü sulayın.” dedi.')),
 [b('Eşleştir.','meyve = gösterişli vuruş','kök = duruş, adım','sulamak = çalışmak')],
 q('“Ateşi üflemek” sözüyle ne anlatılmak isteniyor?',['Çıkan yangını söndürmek','Ocakta öğrenciye yemek pişirmek','Öğrencideki isteği büyütmek'],2,['Metinde yangın yok. Kıvılcım neye benzetilmiş?','Metinde yemek yok. Kıvılcım neye benzetilmiş?'],'Evet: kıvılcım, çocuğun merakı; öğretmen onu büyütüyor.',metin('Her çocukta bir merak kıvılcımı vardır. Öğretmenin işi yeni ateş yakmak değil, o ateşi üflemektir.'))),
P(B5_,'İki metnin buluştuğu yer',[
 a('Bazen iki kısa metin verilir, **ortak** düşünceleri sorulur. Konuları başka olabilir: biri kilim, biri şarkı. Ortak olan, söyledikleridir.'),
 a('Metinlerimiz.',par(('I. Usta, çömleğin eğri kalan ağzını düzeltmez. “Elimin izi” der.',B1),('II. Yazar, mektubundaki karalamaları silmez. “Düşündüğüm belli olsun” der.',B3))),
 b('Ayrı ayrı tek cümleye indir.','I: Eğrilik, ustanın izidir.','II: Karalama, yazarın izidir.','ortak: Kusur, yapanın izini taşır.'),
 a('Yalnız birine uyan şıkkı ele. “Çömlek elle yapılmalıdır.” sadece birinciye uyar.'),
 a('Bazen iki yazar **anlaşamaz** ama amaçları aynıdır. Biri “Hiç dokunma, korunsun.” der, öteki “Onar, korunsun.” der. Ortak olan: korunsun.'),
 a('O yüzden iki soru sor: **Ne istiyorlar?** Bunun için **ne öneriyorlar?** Önerileri ayrı, istekleri aynı olabilir.')],
 q('İki metnin ortak düşüncesi hangisidir?',['Küçük çaba birikince sonuç verir.','Yabancı dil bugün herkese gereklidir.','Duvar örmek zordur.'],0,['Yalnız ikinci metnin konusuna yakın.','Yalnız birinci metnin konusuna yakın, zorluk da söylenmiyor.'],'Evet: tuğla da sözcük de azar azar birikiyor.',par('I. Duvar, her gün konan beş tuğlayla bitti.','II. Günde üç sözcük öğrendim, bir yılda konuşmaya başladım.')),
 [a('İki metni üst üste konmuş iki cam gibi düşün. Birinde duvar, birinde dil var. Üst üste koyunca aynı görünen çizgi ne? Her gün azıcık.')],
 q('İki yazarın birleştiği düşünce hangisidir?',['Parklara daha çok ağaç dikilmelidir.','Çocuklar oynayacak yer bulmalıdır.','Kentteki parklar kapatılmalıdır.'],1,['Ağaçtan söz eden yok. İkisi de ne istiyor?','İkisi de oyun yeri istiyor, kapatmak bunun tersi.'],'Evet: önerileri ayrı, istekleri aynı.',par('I. Boş arsaya park yapın, çocuk oynasın.','II. Parka gerek yok, sokağı arabaya kapatın, çocuk oynasın.'))),
P(B5_,'Bu sözler hangi soruya cevap?',[
 a('Bazı parçalar bir **konuşmanın** cevabıdır, sorusu silinmiştir. Senden o soruyu bulmanı isterler.'),
 a('Cevap şu.',metin('“Önce odanın ışığına bakarım. Sonra evde kimlerin yaşadığını sorarım. Rengi en son seçerim. Çünkü renk, bunlara göre değişir.”')),
 b('Cümleleri kısalt.','önce ışık, sonra kişiler, en son renk','anlattığı: işin sırası','soru: Bir evi boyarken renge nasıl karar veriyorsunuz?'),
 a('Sınamak için soruyu cevabın **başına koy** ve ikisini arka arkaya oku. Doğal bir konuşma çıkmalı.'),
 b('Yanlışı da deneyelim: “Bu mesleği neden seçtiniz?”','“Önce odanın ışığına bakarım…”','soruyla cevap tutmuyor ✗'),
 a('Cevapta geçen tek bir söze kanma. Renk geçiyor diye “En sevdiğiniz renk hangisi?” sorusu doğru olmaz.')],
 q('Bu sözler hangi soruya cevaptır?',['Kaç yıldır arıcısınız?','Balın kilosunu kaça satıyorsunuz?','Arılar kışı nasıl geçiriyor?'],2,['Cevapta yıl ya da başlama zamanı yok.','Cevapta fiyat yok.'],'Evet: kovan, sarılma ve bal; hepsi kışı geçirmeyi anlatıyor.',metin('“Kovandan çıkmazlar. Birbirine sokulup ısınırlar. Yazın yaptıkları balı azar azar yerler.”')),
 [a('Telefonla konuşan birinin yalnız kendi sesini duyduğunu düşün. “Çıkmazlar, sokulup ısınırlar…” Karşıdaki ne sormuş olabilir?')],
 q('Bu sözler hangi soruya cevaptır?',['Koşuya nasıl başladınız?','Kaç madalyanız var?','Hangi ayakkabıyı giyiyorsunuz?'],0,['Cevapta madalya sayısı yok.','Ayakkabı söz arasında geçiyor, markası ya da türü anlatılmıyor.'],'Evet: ilk günü ve onu başlatan olayı anlatıyor.',metin('“Otobüsü kaçırmıştım. Eski ayakkabımla okula kadar koştum. O gün hoşuma gitti, ertesi gün yine koştum.”'))),
P(B5_,'Düşünceye uygun örnek olayı bulmak',[
 a('Bu kez düşünce verilir, şıklarda küçük olaylar vardır. “Hangisi bu düşünceye örnektir?” Uzun görünür, yolu bellidir.'),
 a('Düşüncemiz: “Bazı çözümler sorunu bitirmez, **yerini değiştirir**.” Bunu iki şarta ayıralım.'),
 b('Şartlar:','1. sorun bitmemiş olacak','2. sorun başka yere geçmiş olacak'),
 a('Olayları şartlara göre sına.',tablo([['Çöpü kendi kapısından alıp komşunun önüne koydu.','1 ✓ 2 ✓'],['Çöpü topladı, attı.','1 ✗'],['Çöpe dokunmadı.','1 ✓ 2 ✗']],['olay','şartlar'],w=(205,95))),
 a('Yalnız ilk olay **iki şartı da** karşılıyor. Bir şartı tutan şık yakın görünür ama cevap değildir.'),
 a('Konusu benziyor diye seçme. Düşünce çöple ilgili değil; trafikle, suyla, gürültüyle de anlatılabilir.')],
 q('“Bazen küçük bir değişiklik büyük sonuç doğurur.” Hangisi buna örnektir?',['Bütün evi yeniledi, yine de rahat edemedi.','Masayı pencereye çevirdi, artık saatlerce çalışabiliyor.','Odanın perdesini değiştirdi ama hayatında bir şey fark etmedi.'],1,['Değişiklik büyük, sonuç küçük. Tersi olmuş.','Değişiklik küçük ama sonuç da küçük. İkinci şart tutmuyor.'],'Evet: değişiklik küçük, sonucu büyük.'),
 [b('Şartları yaz, yanına işaret koy.','1. değişiklik küçük mü?','2. sonuç büyük mü?','ikisi de ✓ olan cevaptır')],
 q('“Yardım, önce sormakla başlar.” Hangisi buna örnektir?',['Komşusuna “Neye ihtiyacın var?” dedi, ilacını aldı.','Komşusuna habersizce üç tencere dolusu yemek yolladı.','Komşusunun hastalığını sonradan duydu.'],0,['Yardım var ama sormak yok. Şartın biri eksik.','Ne sormak var ne yardım.'],'Evet: önce sordu, sonra yardım etti.')),
P(B5_,'Uzun parçayı üçe bölmek',[
 a('Uzun parça gördüğünde baştan sona aynı hızla okuyup kaybolma. Üç yere ayır: **önce, sonra, sonuç**.'),
 a('Birlikte ayıralım.',par(('Çocukken yolu insanlara sorardık. Fırıncı tarif eder, biz de çevreye bakardık.',B1),('Şimdi ekrandaki oku izliyoruz. Kaybolmuyoruz, bu iyi. Ama geçtiğimiz sokağın adını bilmiyoruz.',BY),('Geçen gün telefonu kapattım. İki kez şaşırdım ama o mahalleyi artık tanıyorum.',B2))),
 b('Her bölüme bir not.','önce: soruyor, çevreye bakıyor','sonra: ekrana bakıyor, tanımıyor','sonuç: ekranı kapatınca tanıyor','ortak: çevreye bakmak'),
 b('Ana düşünceyi kur.','ne sağlıyor? tanımayı','“Bir yeri tanımak için çevreye bakmak gerekir.”'),
 a('Çeldiricilere bak. “Telefon kullanılmamalı.” Yazar “bu iyi” demişti, bu kadar kesin konuşmadı. “Yol sormak gerekir.” Bu ise yalnız birinci bölüm.'),
 a('Yazarın **iyi yanını da söylediği** şeye tümden karşı olduğunu sanma. Hak verdiği yeri not et.')],
 q('Bu parçanın ana düşüncesi hangisidir?',['Evde hiçbir makine kullanılmamalıdır.','Elde yapılan iş, yapanı işe bağlar.','Ekmek makinesi hızlıdır.'],1,['Yazar makinenin iyi yanını da söylüyor. Bu çok kesin.','Bu bir ayrıntı. “Ama”dan sonra ne diyor?'],'Evet: elle yoğurunca bekliyor, seviniyor, işe bağlanıyor.',metin('Makine ekmeği çabuk yapıyor, işime de yarıyor. Ama hamuru elimle yoğurduğum gün fırının başından ayrılamıyorum. Kabardığını görünce seviniyorum. O ekmek benim oluyor.')),
 [b('Üç bölüm:','önce: makine çabuk, yararlı','“ama” → elle yoğurunca başından ayrılmıyor','sonuç: “benim oluyor”')],
 q('Bir parçada yazar “Bu iyi, ama…” diyor. Ana düşünceyi en çok nerede ararsın?',['Parçanın ilk sözcüğünde','“Ama”dan önce','“Ama”dan sonra'],2,['İlk sözcük tek başına bir düşünce taşımaz.','Orada hak verdiği yanı söylüyor. Asıl söz sonra geliyor.'],'Evet: çoğu zaman ağırlık oradadır, sonra bütün parçayla sınarsın.')),
P(B5_,'Soruya nereden başlarım?',[
 a('Son parçadayız. Önce **kökü** oku, sonra parçayı. Ne aradığını bilerek okuyan kaybolmaz.',tablo([['konu','ortak soru ne?'],['ana düşünce','ne demek istiyor?'],['başlık','bütününü örtüyor mu?'],['çıkarılabilir','kanıt nerede?'],['çıkarılamaz','kanıtı olmayan hangisi?']],['kökte','kendine sor'],w=(125,180))),
 a('Tek parçadan üç soru çözelim.',par('1. Sokağımızdaki çınarın altında bir bank var.','2. Eskiden herkes yanından geçip giderdi.','3. Bir gün biri banka bir satranç takımı bıraktı.','4. Şimdi akşamları iki yaşlı oynuyor, çocuklar izliyor.')),
 b('Soru 1: Konu ne?','notlar: bank → boş → satranç → kalabalık','konu: bir bankın buluşma yerine dönüşmesi'),
 b('Soru 2: Ana düşünce ne?','değişimi sağlayan: satranç takımı','kişiyi çıkar, genelle','Küçük bir adım, insanları bir araya getirebilir.'),
 b('Soru 3: Hangisi çıkarılamaz?','Bank çınarın altındadır: var','Oynayanlar yaşlıdır: var','Takımı bir öğretmen bırakmıştır: “biri” diyor, yok'),
 a('Aynı parça, üç ayrı iş. Kök değişince aradığın şey de değişti. O yüzden **önce kök**.')],
 q('Aynı parçaya en uygun başlık hangisidir?',['Satranç Oyununun Kuralları','Çınar Ağacının Ömrü','Bir Bankın Değişen Akşamları'],2,['Kurallar anlatılmıyor. Metinde olmayanı vadediyor.','Ağacın ömrü anlatılmıyor. Çınar yalnız yeri gösteriyor.'],'Evet: boş bankın nasıl canlandığını kapsıyor.',metin('Sokağımızdaki çınarın altında bir bank var. Eskiden herkes yanından geçip giderdi. Bir gün biri banka bir satranç takımı bıraktı. Şimdi akşamları iki yaşlı oynuyor, çocuklar izliyor.')),
 [a('Her başlık için sor: “Bu tabelayı görüp içeri giren, bu dört cümleyi bulunca şaşırır mı?” Kuralları arayan şaşırır. Bankı merak eden şaşırmaz.')],
 q('Kökte “çıkarılamaz” yazıyor. İlk yargının kanıtını metinde buldun. Ne yaparsın?',['Onu eler, ötekilere bakarım.','Onu cevap olarak işaretlerim.','Metne bakmayı bırakırım.'],0,['Kanıtı olan yargı metne uyuyor. Sen uymayanı arıyorsun.','Öteki yargıların kanıtını da metinde araman gerek.'],'Evet: kanıtı olan elenir, kanıtsız kalan cevaptır.')),
]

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
def cubuk(*x):
    # çubuk grafik: (ad, yükseklik)
    n=len(x);g=280/n
    return S(150,*[z for i,(ad,v) in enumerate(x) for z in (R(20+i*g+g/2-22,116-v,44,v,B1 if i else B2,2),T(20+i*g+g/2,138,ad,14))],L(20,116,300,116))
B1_,B2_,B3_,B4_,B5_='Cümle ne söylüyor?','Cümledeki bağlar','Bilgi mi, görüş mü?','Söylenen ve sezdirilen','Sınavdaki gibi'
parca=[
P(B1_,'Yargı: cümlenin söylediği şey',[
 a('Telefonun çaldı, biri “Okul” deyip kapattı. Ne anladın? Hiçbir şey. Okula ne olmuş, söylemedi.'),
 a('Bu kez “Okul yarın tatil.” dedi. Şimdi bir şey öğrendin. Çünkü bir söz söylendi ve **tamamlandı**.'),
 a('Cümlenin bildirdiği bu düşünce ya da bilgiye **yargı** denir.',tablo([['okul','okul yarın tatil'],['eski köprü','eski köprü onarıldı'],['bizim takım','bizim takım kazandı']],['yargı yok','yargı var'],w=(125,175))),
 a('Yargıyı bulmak için iki soru yeter: **Kim ya da ne** hakkında konuşuluyor? Onun için **ne** söyleniyor?'),
 b('Birlikte: “Dün gece esen sert rüzgâr, bahçedeki ince fidanı kırdı.”','ne hakkında? rüzgâr','ne söyleniyor? fidanı kırdı','yargı: rüzgâr fidanı kırdı'),
 a('Gördün mü, uzun cümle üç sözcüğe indi. Kalan sözler ayrıntı: ne zaman, nasıl bir rüzgâr, hangi fidan.')],
 q('Hangisi bir yargı bildirir?',['Sokağın başındaki küçük bakkal','Bakkal bugün kapalı','Bakkalın yanındaki dar sokak'],1,['Bakkaldan söz ediyor ama onun için ne söylendiği belli değil.','Sokaktan söz ediyor ama sokağa ne olmuş, söylemiyor.'],'Evet: bakkal hakkında bir şey söylendi ve tamamlandı.'),
 [a('Sözü birine söylediğini düşün. Karşındaki “Eee, ne olmuş?” diyorsa yargı yok. “Hımm, anladım.” diyorsa yargı var.')],
 q('“Uzun boylu genç kadın, yağmurda ıslanan kediyi kucağına aldı.” Cümlenin yargısı hangisidir?',['Kedi yağmurda ıslandı.','Kadın genç ve uzun boylu.','Kadın kediyi kucağına aldı.'],2,['Bu, kedinin hâlini anlatan bir ayrıntı. Kadın ne yaptı?','Bu, kadını anlatan bir ayrıntı. Kadın ne yaptı?'],'Evet: kim? kadın. Ne yaptı? Kediyi kucağına aldı.')),
P(B1_,'Cümleye soru sormak',[
 a('Bazı cümlelerde iki iş vardır: “Üşüdü, eve girdi.” Üşümek bir iş, eve girmek bir iş.'),
 a('Bu iki iş birbirine **bağlıdır**. Bağın ne olduğunu soru sorarak buluruz.'),
 a('Üç soruyu yanında taşı.',tablo([['Neden?','işe yol açan şey'],['Hangi amaçla?','istenen şey'],['Hangi şartla?','gereken şey']],['soru','bulduğun'],w=(140,150))),
 b('Birlikte: “Üşüdüğü için eve girdi.”','asıl iş: eve girdi','neden girdi? üşüdüğü için ✓','hangi şartla girdi? cevap yok ✗'),
 a('Soruyu **asıl işe** sor. Asıl iş çoğu zaman cümlenin sonundadır: girdi, aldı, gitti.'),
 a('Hangi soru doğal bir cevap alıyorsa bağ odur. Şimdi bu bağları tek tek göreceğiz.')],
 q('“Ekmek bitince fırına gitti.” cümlesinde asıl iş hangisidir?',['ekmeğin bitmesi','fırına gitmesi','fırının açılması'],1,['Bu, asıl işe yol açan şey. Cümlenin sonunda ne yapılmış?','Fırının açılması cümlede geçmiyor. Cümlenin sonuna bak.'],'Evet: neden gitti diye sorabilirsin: ekmek bitti.'),
 [a('Cümleyi en kısa hâline indir: “Fırına gitti.” Bu tek başına ayakta duruyor. “Ekmek bitince” tek başına yarım kalıyor, demek ki ona bağlı.')],
 q('“Üstünü değiştirmek için odasına çıktı.” cümlesinde asıl iş hangisidir?',['odasına çıkması','üstünü değiştirmesi','uyuması'],0,['Bu, hangi amaçla çıktığını söylüyor. Tek başına söyle: “değiştirmek için…” yarım kalıyor.','Uyumaktan söz edilmiyor. Cümlenin sonuna bak.'],'Evet: hangi amaçla çıktı? Üstünü değiştirmek için.')),
P(B2_,'Neden-sonuç: önce biri, sonra öteki',[
 a('Cam açık kaldı. Yağmur içeri girdi. Halı ıslandı. Halının ıslanması durup dururken olmadı.'),
 a('Bir işe yol açan şeye **neden**, ondan sonra ortaya çıkan işe **sonuç** denir.',akis(('cam açık kaldı',B1,'neden: önce oldu'),('halı ıslandı',B2,'sonuç: sonra oldu'))),
 a('Bunu tek cümlede söyleriz: “Cam açık kaldığı **için** halı ıslandı.” Buna **neden-sonuç ilişkisi** denir. İlişki, bağ demektir.'),
 b('Birlikte: “Elektrik kesildiğinden asansör durdu.”','asıl iş: asansör durdu','neden durdu? elektrik kesildi','hangisi önce? kesilme','neden-sonuç ✓'),
 a('En önemli işaret şu: neden, sonuçtan önce **başlamıştır**. Elektrik önce kesildi, asansör sonra durdu.')],
 q('“Çok yorulduğu için erkenden uyudu.” cümlesinde sonuç hangisidir?',['çok yorulması','bütün gün evde dinlenmesi','erkenden uyuması'],2,['Hangisi önce oldu? Yorgunluk önceydi, yani neden.','Cümlede dinlenmek geçmiyor. Yorgunluktan sonra ne yaptı?'],'Evet: önce yoruldu, sonra uyudu.'),
 [a('Devrilen domino taşlarını düşün. Birinci taş ikinciyi iter. İten taş neden, düşen taş sonuçtur. İten her zaman önce hareket eder.')],
 q('“Fren tutmayınca bisiklet duvara çarptı.” cümlesinde neden hangisidir?',['frenin tutmaması','bisikletin çarpması','duvarın yıkılması'],0,['Bu sonra oldu. Çarpmaya ne yol açtı?','Cümlede duvarın yıkıldığı söylenmiyor.'],'Evet: önce fren tutmadı, sonra çarptı.')),
P(B2_,'Neden, kılık değiştirebilir',[
 a('Nedeni anlatmak için hep “için” kullanmayız. Aynı bağı birçok yoldan kurabiliriz.'),
 a('Şu dört cümle de aynı şeyi söylüyor.',par('Yağmur yağdığı için maç durdu.','Yağmur yağınca maç durdu.','Maç durdu çünkü yağmur yağdı.','Yağmur yağdı, bu yüzden maç durdu.')),
 a('Sıra da değişebilir. Üçüncü cümlede neden **sonda** söylenmiş. Ama yağmur yine önce yağdı.'),
 a('Bazen hiçbir işaret yoktur, arada yalnız virgül durur: “Şemsiyemi almadım, hava açıktı.”'),
 b('O zaman araya “çünkü” koyup dene.','“Şemsiyemi almadım çünkü hava açıktı.”','cümle oturdu','demek ki neden: havanın açık olması'),
 a('Bir işin nedenine **gerekçe** de denir. Soruda “gerekçesiyle birlikte” yazıyorsa neden aranıyor.')],
 q('Hangisinde bir durum nedeniyle birlikte verilmiştir?',['Kapıyı kilitledi, anahtarı cebine koydu.','Kapıyı kilitledi, merdivenlerden aşağı yavaşça indi.','Kapıyı açamadı, anahtarı evde kalmıştı.'],2,['Araya “çünkü” koy: “kilitledi çünkü cebine koydu” olmaz. İki iş art arda.','Araya “çünkü” koy: “kilitledi çünkü indi” oturmuyor. İki iş art arda.'],'Evet: açamadı çünkü anahtarı evde kalmıştı.'),
 [a('İki işin arasına parmağını koy, “çünkü” de. Doğru söz dizisi çıkıyorsa ikinci iş nedendir. Saçma çıkıyorsa işler yalnız sıralanmış.')],
 q('Hangisinde neden-sonuç ilişkisi vardır?',['Çayını içti, gazetesini okudu.','Süt taştı, ocağın altını çok açmıştı.','Sütü ocağa koydu, dolaptan bardağı çıkardı.'],1,['“Çayını içti çünkü okudu” oturmuyor. Yalnız sıralanmış.','“Ocağa koydu çünkü çıkardı” oturmuyor. Yalnız sıralanmış.'],'Evet: süt taştı çünkü altı çok açıktı.')),
P(B2_,'Amaç: henüz olmamış, isteniyor',[
 a('Deniz sabah altıda kalktı, koşuya çıktı. Sorduk, “Yarışı kazanmak istiyorum.” dedi.'),
 a('Yarış daha yapılmadı. Deniz onu **istiyor**, bu yüzden çalışıyor. Ulaşmak istenen şeye **amaç** denir.',akis(('koşuya çıktı',B2,'yapılan iş'),('yarışı kazanmak',B3,'amaç: istenen'))),
 a('Tek cümlede: “Yarışı kazanmak **için** koşuyor.” Buna **amaç-sonuç ilişkisi** denir.'),
 a('Amacı anlatan başka sözler de var: “kazanmak **amacıyla**”, “kazanmak **üzere**”, “kazan**sın diye**”.'),
 b('Birlikte: “Bebek uyanmasın diye kapıyı yavaşça örttü.”','asıl iş: kapıyı yavaşça örttü','hangi amaçla? bebek uyanmasın','istenen bir şey mi? evet','amaç-sonuç ✓'),
 a('Amacın gerçekleşip gerçekleşmediğini cümle çoğu zaman söylemez. Bebek belki uyandı, bilmiyoruz.')],
 q('“Tohumları kuşlardan korumak için üstüne ağ gerdi.” cümlesinde amaç hangisidir?',['ağ germek','bütün kuşları yakalamak','tohumları korumak'],2,['Bu, yapılan iş. Hangi amaçla yaptı?','Kuş yakalamak geçmiyor. Ağ ne için gerilmiş?'],'Evet: istediği şey, tohumların korunması.'),
 [a('Bir hedef tahtası düşün. Atılan ok, yapılan iştir. Tahtanın ortası, varmak istediğin yer: amaç. Ok henüz havada.')],
 q('Hangisinde amaç vardır?',['Yol çamurluydu, ayakkabısı kirlendi.','Ayakkabısı kirlenmesin diye taşlara basa basa yürüdü.','Ayakkabısı çok kirli olduğundan arkadaşının evine giremedi.'],1,['Kirlenmeyi istemedi, çamur yol açtı. Bu bir neden.','Kirli olmak önceden vardı ve engel oldu. Bu bir neden.'],'Evet: istenen şey, ayakkabının temiz kalması.')),
P(B2_,'“İçin” görünce: neden mi, amaç mı?',[
 a('Şu iki cümlede de “için” var. Ama bağ aynı değil.',par(('Üşüdüğü için koştu.',B1),('Isınmak için koştu.',B3))),
 b('Zamana bak.','üşümek: koşmadan önce vardı → neden','ısınmak: henüz olmadı, isteniyor → amaç'),
 a('Bir de kısa sınaması var. “İçin” yerine **“amacıyla”** koy ve oku.'),
 b('Deneyelim.','“Isınmak amacıyla koştu.” olur → amaç','“Üşümek amacıyla koştu.” anlam bozuldu → neden'),
 a('İkisinin sonunda da “-sonuç” yazar: neden-sonuç, amaç-sonuç. Karıştırma; adı koyan ilk sözcüktür.'),
 a('Söz “-mek için” diye bitiyorsa çoğu zaman amaçtır. “-diği için” diye bitiyorsa çoğu zaman nedendir. Emin olmak için yine de “amacıyla”yı dene.')],
 q('Hangisinde “için” **neden** bildirir?',['Trafiğe takıldığı için geç kaldı.','Vakit kazanmak için taksiye bindi.','Kitap almak için para biriktirdi.'],0,['“Vakit kazanmak amacıyla bindi.” oluyor. Bu amaç.','“Kitap almak amacıyla biriktirdi.” oluyor. Bu amaç.'],'Evet: “takılmak amacıyla” denmez. Önce takıldı, sonra geç kaldı.'),
 [a('Kendine sor: Kişi bunu **istiyor muydu?** Isınmayı istiyordu: amaç. Üşümeyi istemiyordu, başına geldi: neden.')],
 q('Hangisinde “için” **amaç** bildirir?',['Hastalandığı için gelemedi.','Karanlık olduğu için düştü.','Yolu görmek için fener yaktı.'],2,['Hastalanmayı istemedi, başına geldi. Neden.','Karanlık önceden vardı, düşmeye yol açtı. Neden.'],'Evet: “yolu görmek amacıyla yaktı” oluyor.')),
P(B2_,'Koşul: o olursa, bu olur',[
 a('Annesi, Ege’ye “Odanı toplar**san** dışarı çıkabilirsin.” dedi. Ege şimdi çıkabilir mi? Belli değil, odaya bağlı.'),
 a('Bir işin olması için **önce gereken** şeye **koşul** denir. “Şart” da aynı anlama gelir.',akis(('oda toplanırsa',B1,'koşul'),('dışarı çıkabilir',B2,'ona bağlı iş'))),
 a('En sık işareti **-sa, -se** ekidir: gelir**se**, bilir**se**, yağar**sa**.'),
 b('Birlikte: “Erken kalkarsan treni yakalarsın.”','asıl iş: treni yakalamak','hangi şartla? erken kalkmak','şart olmazsa? tren kaçabilir','koşul-sonuç ✓'),
 a('Nedenle farkı şu: nedende iş **olmuştur**, koşulda ise olup olmayacağı **belli değildir**.',tablo([['Yağmur yağdığı için ıslandık.','oldu bitti: neden'],['Yağmur yağarsa ıslanırız.','belli değil: koşul']],w=(170,135))),
 a('Dikkat: Her “-sa” koşul değildir. “Keşke kar yağsa.” cümlesinde bir işin şartı yok, yalnız bir **istek** var. Sor: Buna bağlı bir iş söylenmiş mi?')],
 q('Hangisinde koşul vardır?',['Kar yağınca yollar kapandı.','Kar yağarsa yollar kapanır.','Kar yağdığından yollar kapandı.'],1,['Kar yağmış, yol kapanmış. Olup bitmiş, neden.','Kar yağmış, yol kapanmış. Olup bitmiş, neden.'],'Evet: kar henüz yağmadı, yolun kapanması ona bağlı.'),
 [a('Koşulu bir kapı kilidi say. Anahtar gelirse kapı açılır, gelmezse kapalı kalır. Kapının açılması anahtara bağlıdır.')],
 q('“Ödevini bitirirsen film izleriz.” cümlesinde koşul hangisidir?',['film izlemek','ödevin bitmesi','ödevin zor olması'],1,['Bu, koşula bağlı olan iş. Ondan önce ne gerekli?','Cümlede zorluktan söz edilmiyor. Filmden önce ne gerekli?'],'Evet: önce ödev bitecek, film ona bağlı.')),
P(B2_,'“-sa” olmadan da koşul olur',[
 a('Bazı koşul cümlelerinde “-sa, -se” hiç yoktur. Yine de bir iş başka bir işe bağlıdır.'),
 a('En sık çıkanlar bunlar.',tablo([['Geri vermek şartıyla al.','şartıyla'],['Akşama getirmek üzere al.','üzere'],['Çalıştıkça açılırsın.','-dıkça'],['Ancak izin alınca girersin.','ancak … -ınca']],['cümle','işareti'],w=(195,115))),
 a('Hepsinin sınaması aynı. Cümleyi **“-sa”lı** söylemeyi dene. Anlam bozulmuyorsa koşuldur.'),
 b('Birlikte: “Kartını göstermek şartıyla girebilirsin.”','“-sa”lı söyle: “Kartını gösterirsen girebilirsin.”','anlam aynı kaldı','koşul ✓'),
 b('“Yalnızca” da işaret olabilir: “Zil, yalnızca düğmeye basılınca çalar.”','düğmeye basılırsa çalar','basılmazsa çalmaz','koşul: düğmeye basmak'),
 b('En çok şaşırtan “-madıkça”dır: “Su bitmedikçe lamba yanmaz.”','su bitmezse lamba yanmaz','su biterse yanar','koşul: suyun bitmesi')],
 q('Hangisinde koşul vardır?',['Temiz tutmak şartıyla odayı kullanabilirsiniz.','Odayı temizledi, eşyaları yerleştirdi.','Oda çok kirli olduğundan bir hafta kullanılmadı.'],0,['İki iş art arda sıralanmış. Biri ötekine bağlı değil.','Olup bitmiş bir iş ve nedeni var.'],'Evet: temiz tutarsanız kullanabilirsiniz.'),
 [a('Sözü bir anlaşma gibi düşün. Biri izin veriyor ama “Yalnız bir şey isterim.” diyor. O istediği şey koşuldur.')],
 q('Hangi cümle “-sa” ile söylenince anlamı değişmez?',['Suladıkça çiçek büyür.','Çiçeği dün suladı.','Çiçek kuruduğu için üzüldü.'],0,['Dün olmuş bitmiş. “Sularsa” dersek başka bir şey söyleriz.','Kurumuş ve üzülmüş, olmuş bitmiş. Bu bir neden.'],'Evet: “Sularsan çiçek büyür.” Büyümesi sulamaya bağlı.')),
P(B2_,'“Üzere” hep aynı işi yapmaz',[
 a('“Üzere” sözü bazen koşul, bazen amaç bildirir. Bakalım.',par(('Yarın getirmek üzere kitabı alabilirsin.',B1),('Kitap almak üzere çarşıya indi.',B3))),
 b('İlk cümle: yerine “şartıyla” koy.','“Yarın getirmek şartıyla alabilirsin.” olur','“Yarın getirmek amacıyla alabilirsin.” saçma','koşul'),
 b('İkinci cümle: yerine “amacıyla” koy.','“Kitap almak amacıyla indi.” olur','“Kitap almak şartıyla indi.” saçma','amaç'),
 a('Demek ki tek bir söze bakıp karar vermiyoruz. Yerine başka söz koyup **cümleyi deniyoruz**.'),
 a('Üçüncü bir kullanım da var: “Tren kalkmak üzere.” Burada ne amaç ne koşul var. Söz yalnız “az sonra kalkacak” demek.'),
 a('Üç bağı artık yan yana görebiliriz.',tablo([['neden','işe yol açtı','çünkü'],['amaç','isteniyor','amacıyla'],['koşul','olması gerekiyor','şartıyla']],['bağ','anlamı','denemek için'],w=(75,130,105)))],
 q('“Toplantıya katılmak üzere yola çıktı.” cümlesinde “üzere” ne bildirir?',['koşul','neden','amaç'],2,['“Katılmak şartıyla yola çıktı.” anlamlı olmuyor.','Toplantı yola çıkmadan önce olmadı. Yerine “amacıyla” koyup oku.'],'Evet: katılmak amacıyla yola çıktı.'),
 [a('İzin verilen bir iş varsa (“alabilirsin, girebilirsin”) “üzere” çoğu zaman koşuldur. Yapılan bir iş varsa (“gitti, çıktı”) çoğu zaman amaçtır.')],
 q('“Saat beşte dönmek üzere dışarı çıkabilirsiniz.” cümlesinde “üzere” ne bildirir?',['neden','koşul','amaç'],1,['Dönmek henüz olmadı, bir işe yol açmadı.','“Dönmek amacıyla çıkabilirsiniz.” anlamlı olmuyor.'],'Evet: beşte dönmek şartıyla çıkabilirsiniz.')),
P(B2_,'Karşılaştırma: iki şeyi yan yana koymak',[
 a('“Ali’nin boyu 1,60 metre.” Burada yalnız Ali var. “Ali, Can’dan uzun.” Şimdi iki kişi **yan yana kondu**.'),
 a('En az iki varlığı ya da durumu **aynı yönden** ölçmeye **karşılaştırma** denir.'),
 a('Sık görülen işaretler: “-dan daha”, “en”, “kadar”, “göre”, “geçen yılki”.'),
 b('Birlikte iki soru sor: “Bu çanta ötekinden hafif.”','neler karşılaştırılıyor? iki çanta','hangi yönden? ağırlık'),
 a('“Hangi yönden?” sorusunu atlama. Sınavda metinde **olmayan bir yön** şık olarak gelir.'),
 b('Dene: “Dağ yolu, sahil yolundan kısa ama daha virajlı.”','yön 1: uzunluk','yön 2: viraj','kalabalık? hiç söylenmiyor')],
 q('“Yeni fırının ekmeği eskisinden ucuz ama onunki kadar lezzetli değil.” Fırınlar hangi yönden __karşılaştırılmamıştır__?',['fiyat','büyüklük','lezzet'],1,['“Eskisinden ucuz” sözü fiyatı karşılaştırıyor.','“Onunki kadar lezzetli değil” sözü lezzeti karşılaştırıyor.'],'Evet: ekmeğin ya da fırının büyüklüğü hiç geçmiyor.'),
 [a('Bir kâğıda iki sütun çiz: yeni fırın, eski fırın. Metinden okuduğun her özelliği bir satıra yaz. Yazamadığın satır karşılaştırılmamıştır.',tablo([['daha ucuz','daha pahalı'],['daha az lezzetli','daha lezzetli']],['yeni','eski'],w=(145,145)))],
 q('Hangisinde karşılaştırma vardır?',['Bu yaz geçen yazdan sıcak geçti.','Yazın denize girdik.','Yaz bitince okullar yeniden açıldı.'],0,['Yalnız yapılan iş söylenmiş. Yan yana konan iki şey yok.','İki iş arka arkaya olmuş. Biri ötekiyle ölçülmüyor.'],'Evet: iki yaz, sıcaklık yönünden ölçülmüş.')),
P(B2_,'Az değil, çok değil: eşit',[
 a('Karşılaştırma bazen dolambaçlı söylenir. “Ayşe Can’dan kısa değil, uzun da değil.” Peki boyları nasıl?'),
 a('Kısa değilse ya uzun ya eşit. Uzun da değilse geriye tek yol kalır: **eşit**.'),
 a('Böyle sözleri hemen kısa bir nota çevir.',tablo([['A, B’den az değil','A, B kadar ya da çok'],['ne az ne çok','eşit'],['A, B kadar yok','A daha az'],['hepsinden çok','tek başına en çok']],['söz','notun'],w=(145,165))),
 b('Birlikte: “Elma hepsinden çok. Armut ile ayva ne az ne çok. Nar, ayva kadar yok.”','elma: en çok','armut = ayva','nar: ayvadan az','sıra: elma, armut = ayva, nar')],
 q('“Kasım, ekimden az yağışlı değildi; ondan çok yağışlı da değildi.” Hangisi doğrudur?',['Kasım daha yağışlıydı.','Ekim daha yağışlıydı.','İki ayın yağışı eşitti.'],2,['Cümlenin ikinci yarısı “çok da değildi” diyor.','Cümlenin ilk yarısı “az değildi” diyor.'],'Evet: ne az ne çoksa geriye eşitlik kalır.'),
 [a('Teraziyi düşün. Sol kefe aşağı inmiyor, yukarı da çıkmıyor. Demek ki dengede duruyor.')],
 q('“Mavi kutu, kırmızı kadar ağır değil.” Hangisi doğrudur?',['Mavi daha hafif.','İkisi eşit.','Mavi daha ağır.'],0,['“Kadar değil” sözü eşitliği bozuyor.','“Kırmızı kadar değil” deyince mavi geride kalıyor.'],'Evet: mavi, kırmızının ağırlığına ulaşamıyor.')),
P(B2_,'Notunu grafikle eşlemek',[
 a('**Grafik**, sayıları çubukla gösteren çizimdir. Uzun çubuk çok, kısa çubuk az demektir. Aynı boydaki çubuklar eşittir.',cubuk(('elma',100),('armut',64),('ayva',64),('nar',36))),
 a('Bazı sorular sana bir metin verir, ona **uyan grafiği** bulmanı ister. Önce metni nota çevirirsin.'),
 b('Az önceki notumuzu bu grafikle karşılaştıralım.','elma en çok: en uzun çubuk ✓','armut = ayva: aynı boyda ✓','nar ayvadan az: daha kısa ✓','hepsi tuttu: grafik uygun'),
 a('Bir tanesi bile tutmuyorsa o grafik değildir. İlk iki bilgi tuttu diye bırakma, **hepsini** dene.')],
 q('Metin: “En az satış salı günü oldu. Pazartesi ile çarşamba eşitti.” Bu grafik metne uyar mı?',['Uyar, çünkü salının çubuğu ötekilerden daha kısadır.','Uymaz, çünkü pazartesi ile çarşamba eşit değil.','Uymaz, çünkü salı en az değil.'],1,['İlk bilgi tuttu ama metinde bir bilgi daha var. Onu da dene.','Salının çubuğuna yeniden bak, en kısa olan o.'],'Evet: çarşamba daha uzun, ikinci bilgi tutmadı.',cubuk(('pazartesi',60),('salı',36),('çarşamba',96))),
 [a('Çubukları yan yana duran çocuklar say. En uzun kim? En kısa kim? Aynı boyda olan var mı? Cevapları metinle tek tek karşılaştır.')],
 q('Bu grafik okunan kitapları gösteriyor. Hangisi doğrudur?',['En az kitabı Ece okumuştur.','Ali, Can’dan daha çok kitap okumuştur.','Ali ile Can eşit sayıda okumuştur.'],2,['Ece’nin çubuğu en uzun olan. Uzun çubuk ne demekti?','Ali ile Can’ın çubuklarının tepesine bak. Biri ötekinden yüksek mi?'],'Evet: iki çubuk aynı boyda.',cubuk(('Ali',56),('Can',56),('Ece',96)))),
P(B2_,'Dört bağ bir arada',[
 a('Sınavda cümleler numaralanır, her birinin yanına bir ilişki yazılır. “Hangisi yanlış?” diye sorulur. Kısa yol, her birini **kendin** adlandırmaktır.'),
 a('Şu metne bakalım.',par('I. Kuyuyu temizlemek amacıyla toplandılar.','II. Kapağı paslandığından zor açtılar.','III. Su azalırsa yeni kuyu kazılacak.','IV. Bu kuyu eskisinden derin.')),
 b('Yanlarına yaz.','I: isteniyor → amaç','II: pas önce vardı → neden','III: belli değil, bağlı → koşul','IV: iki kuyu, derinlik → karşılaştırma'),
 a('Kendi listen hazırken şıklara bak. Seninkiyle **uyuşmayan** satırı ara.'),
 a('En sık yapılan değiştirme şu: neden olan cümlenin yanına “amaç” yazılır. İkisinde de duraksarsan “amacıyla” sınamasına dön.')],
 q('“Fırtına çıktığından tekneler limana döndü.” Bu cümledeki ilişki hangisidir?',['amaç-sonuç','koşul-sonuç','neden-sonuç'],2,['“Fırtına çıkması amacıyla döndüler.” olmuyor.','Fırtına çıkmış, tekneler dönmüş. Olup bitmiş.'],'Evet: önce fırtına çıktı, sonra döndüler.'),
 [a('Üç soruyu sırayla sor ve ilk oturanda dur. “Çünkü” ile söyleniyor mu? “Amacıyla” ile? “-sa” ile?'),
  b('“Fırtına çıktığından döndüler.”','“Döndüler çünkü fırtına çıktı.” oldu','neden-sonuç')],
 q('“Balıklar kaçmasın diye sessizce oturduk.” Bu cümledeki ilişki hangisidir?',['amaç-sonuç','neden-sonuç','karşılaştırma'],0,['Kaçmak olmuş bir şey değil. Kaçmaması isteniyor.','Yan yana ölçülen iki şey yok.'],'Evet: istenen, balıkların kaçmaması.')),
P(B3_,'Nesnel yargı: herkes için aynı',[
 a('“Bu masa 80 santimetre yüksek.” İnanmıyorsan metreyi alır ölçersin. Sen ölçsen de ben ölçsem de 80 çıkar.'),
 a('Kişiden kişiye **değişmeyen**, doğru mu yanlış mı diye **bakılabilen** yargıya **nesnel yargı** denir.'),
 a('Nasıl bakılır? Birkaç yolu var.',tablo([['ölçerek','Masa 80 santimetre.'],['sayarak','Sınıfta 24 sıra var.'],['kayda bakarak','Okul 1985’te açıldı.'],['görerek','Kapı maviye boyanmış.']],w=(120,185))),
 b('Birlikte: “Kütüphane cumartesi günleri kapalıdır.”','bakabilir miyim? evet, kapısına giderim','kişiye göre değişir mi? hayır','nesnel ✓'),
 a('Nesnel olmak için sayı gerekmez. “Kapı maviye boyanmış.” cümlesinde sayı yok ama bakınca görülür.')],
 q('Hangisi nesnel yargıdır?',['Köprü çok zarif görünüyor.','Köprünün dört ayağı var.','Köprüden geçmek insanı ürkütüyor.'],1,['Zarif bulmak kişiye göre değişir. Ölçemezsin.','Biri ürker, başkası ürkmez. Kişiye göre değişir.'],'Evet: ayakları sayarsın, herkes dört bulur.'),
 [a('Elinde bir metre, bir takvim, bir de fotoğraf makinesi var. Bunlarla kanıtlayabiliyorsan nesneldir. “Zarif”in fotoğrafı olmaz, yalnız köprünün olur.')],
 q('Hangisi nesnel yargıdır?',['En güzel mevsim, çiçekli bahardır.','Bahar insana neşe verir.','Marangoz masayı cevizden yaptı.'],2,['Biri kışı sever, biri baharı. Kişiye göre değişir.','Herkese neşe vermeyebilir. Kişiye göre değişir.'],'Evet: masanın ağacına bakılıp anlaşılır.')),
P(B3_,'Öznel yargı: kişiye göre değişir',[
 a('“Bu masa çok şık.” Sen beğendin. Yanındaki “Bence hiç değil.” diyebilir. Kim haklı? Ölçecek bir alet yok.'),
 a('Kişinin beğenisini, duygusunu, görüşünü taşıyan ve **kişiden kişiye değişen** yargıya **öznel yargı** denir. “Kişisel görüş” de budur.'),
 a('Sınaması kısa. Karşındaki **“Bence öyle değil.”** diyebiliyor mu? Diyebiliyorsa öznel.'),
 b('Birlikte iki cümle.','“Film 95 dakika sürdü.” → bence değil? denmez: nesnel','“Film çok sürükleyiciydi.” → bence değil? denir: öznel'),
 a('Beğeni bildiren sözler ipucu verir: güzel, sıkıcı, büyüleyici, yakışmamış, en iyi, ne yazık ki, keyifli, huzurlu.'),
 a('Öznel yargı yanlış demek değildir. Yalnızca **kanıtlanamaz**, o kadar.')],
 q('Hangisi öznel yargıdır?',['Konser iki saat sürdü.','Konserde on şarkı çalındı.','Konserin sonu büyüleyiciydi.'],2,['Saate bakılır, herkes aynı süreyi bulur.','Şarkılar sayılır, herkes on bulur.'],'Evet: biri büyülenir, başkası sıkılır.'),
 [a('Aynı yemeği yiyen iki kişi düşün. “Tabakta üç köfte vardı.” İkisi de aynı şeyi söyler. “Köfteler harikaydı.” İşte burada ayrılabilirler.')],
 q('Hangisi öznel yargıdır?',['Parkın rengârenk çiçekleri insanın içini açıyor.','Parka geçen hafta elli yeni fidan dikildi.','Park sabah yedide açılıyor, akşam dokuzda kapanıyor.'],0,['Fidanlar sayılır.','Saat, tabeladan doğrulanır.'],'Evet: içinin açılması, bakana göre değişir.')),
P(B3_,'Sayı var diye nesnel deme',[
 a('“Bu üç filmin en güzeli ikincisi.” Cümlede sayılar var. Ama güzelliği sayı ölçmüyor.'),
 a('Cümlede bir **tek** beğeni sözü bile varsa yargı öznele kayar.'),
 b('Birlikte: “1960’ta yapılan eşsiz köprü 40 metredir.”','1960: kayda bakılır','40 metre: ölçülür','eşsiz: bakana göre değişir','cümlede kişisel görüş var: öznel'),
 a('Metinde “Hangileri kişisel görüş içerir?” denirse her cümlede **beğeni sözü** ara, altını çiz. Altı çizilmeyen cümleler nesneldir.'),
 a('Deneyelim.',par('I. Çeşme iki yüz yıllıktır.',('II. Suyunun tadı hiçbir yerde yoktur.',B2),'III. Üstünde bir yazı bulunur.',('IV. Yazı, çeşmeye ayrı bir güzellik katar.',B2))),
 a('II. ve IV. cümle öznel. “Tadı hiçbir yerde yoktur” bir övgü, “ayrı bir güzellik” bir beğeni.')],
 q('Hangisi yalnız nesnel bilgi verir?',['Otobüs 45 kişilik ve çok rahat.','İki katlı, sevimli bir ev aldılar.','Ev iki katlı, bahçesi 100 metrekare.'],2,['45 sayılır ama “çok rahat” kişiye göre değişir.','İki kat sayılır ama “sevimli” kişiye göre değişir.'],'Evet: kat sayılır, bahçe ölçülür. Beğeni sözü yok.'),
 [a('Cümledeki her özelliğe ayrı ayrı “Ölçebilir miyim?” diye sor. Hepsine evet diyorsan nesnel. Birine bile hayır diyorsan içinde görüş var.')],
 q('“12 sayfalık bu öykü, okuru __hiç yormuyor__.” Cümle neden özneldir?',['Sayfa sayısı verildiği için','Yormaması kişiye göre değiştiği için','Yalnızca bir öyküden söz ettiği için'],1,['Sayfa sayısı ölçülebilir, cümleyi öznel yapmaz.','Öyküden nesnel olarak da söz edilir: “Öykü 12 sayfa.”'],'Evet: birini yormaz, başkasını yorabilir.')),
P(B4_,'Küçük “da” ne sezdirir?',[
 a('Kapıyı açan anne “Arda **da** geldi.” dedi. Şimdi yalnız Arda’nın geldiğini mi biliyorsun?'),
 a('Hayır. “Da” sözü, **başka gelenlerin de olduğunu** duyurdu. Yazılmadı ama anladın.',tablo([['Arda geldi.','bir bilgi'],['Arda da geldi.','iki bilgi: başkası da gelmiş']],w=(130,175))),
 a('Açıkça yazılmayan ama sözlerden **kesin anlaşılan** bilgiye **örtülü anlam** denir. Örtü altında kalmış gibi düşün.'),
 a('Bu söz, önündeki sözcüğün sesine göre “da” ya da “de” olur: Arda **da**, Selin **de**. İkisi aynı işi yapar.'),
 b('Bulmanın yolu: sözü çıkarıp cümleyi iki kez oku. “Bu yıl da fidan dikildi.”','“da”sız: bu yıl fidan dikildi','“da”lı: aynı bilgi, bir de fazlası','eksilen bilgi: önceden de dikilmiş'),
 a('Burada dur. Arda’dan başka **kimin** geldiğini cümle söylemiyor. “Ali gelmiş.” dersen kendin eklemiş olursun.')],
 q('“Bu maçta da gol atamadık.” cümlesinden ne anlaşılır?',['Daha önce de gol atılamayan bir maç olduğu','Bu yıl hiç gol atılmadığı','Gelecek maçta da büyük ihtimalle gol atılamayacağı'],0,['“Da” en az bir maçı daha gösterir, bütün yılı değil.','Cümle geleceği söylemiyor. “Da” geriye bakıyor.'],'Evet: bu ilk değil, daha önce de olmuş.'),
 [a('“Bana da bir çay.” diyen birini düşün. Demek ki başkasına da çay verilmiş. Kaç kişiye, kime? Bunu bilemezsin.')],
 q('“Selin de resim kursuna yazıldı.” cümlesinden ne anlaşılır?',['Selin’in resmi çok sevdiği','Kursa başka yazılanların olduğu','Kursa en son Selin’in yazıldığı'],1,['Sevdiği için yazılmış olabilir ama cümle bunu söylemiyor.','“De” sırayı söylemez. Yalnız başkalarının da olduğunu söyler.'],'Evet: “de”, Selin’den başkasını da gösteriyor.')),
P(B4_,'Bile, artık, yine, ilk kez',[
 a('“Da” gibi çalışan başka sözler de var. Her biri kendi gizli bilgisini taşır.',tablo([['bile','bu beklenmiyordu'],['artık','eskiden böyle değildi'],['yine','daha önce de oldu'],['hâlâ','eskiden beri sürüyor'],['ilk kez','daha önce hiç olmadı'],['tersine','öteki durum başkaydı']],['söz','sezdirdiği'],w=(100,200))),
 b('Birlikte: “Kerem artık gözlük takmıyor.”','söylenen: şimdi takmıyor','“artık” → eskiden farklıydı','sezdirilen: eskiden takıyordu'),
 b('Bir tane daha: “Soruyu Ece bile çözemedi.”','söylenen: Ece çözemedi','“bile” → bu beklenmiyordu','sezdirilen: Ece’nin çözmesi beklenirdi'),
 a('Neden artık takmıyor? İyileşti mi, gözlüğü mü kırıldı? Cümlede yok. Sezdirilen bilginin **bir adım ötesine** geçme.')],
 q('“Bu sokakta artık çocuk sesi duyulmuyor.” cümlesinden ne anlaşılır?',['Çocukların başka mahalleye taşındığı','Eskiden çocuk sesi duyulduğu','Sokakta kimsenin yaşamadığı'],1,['Bu bir neden tahmini. Cümle, sesin neden kesildiğini söylemiyor.','Yalnız çocuk sesinden söz ediliyor. Büyükler yaşıyor olabilir.'],'Evet: “artık”, eskiden durumun başka olduğunu gösterir.'),
 [a('“Artık”ı iki fotoğraf gibi düşün: eski ve yeni. Yeni fotoğrafta ses yok. Demek ki eski fotoğrafta vardı.')],
 q('“Nine, ilk kez uçağa bindi.” cümlesinden ne anlaşılır?',['Daha önce uçağa binmediği','Uçaktan korktuğu','Bir daha uçağa hiç binmeyeceği'],0,['Korktuğunu gösteren bir söz yok. Yalnız sayısını söylüyor.','“İlk kez” geçmişi anlatır, geleceği değil.'],'Evet: “ilk kez”, öncesinin olmadığını gösterir.')),
P(B4_,'Kesin çıkar mı, tahmin mi?',[
 a('“Bugün işe geç kaldı.” Buradan “Hep geç kalır.” çıkar mı? Çıkmaz. Bir günü bilip her günü söylemiş olursun.'),
 a('“Bu cümleden kesin olarak ne çıkar?” sorusunda kural şu: Yargının **cümlede bir kanıtı** olmalı. Kanıt, doğru olduğunu gösteren sözdür.'),
 b('Birlikte: “Kitabı bir gecede bitirdi.”','“Kitabı bitirmiştir.” kanıt: bitirdi ✓','“Kitabı çok sevmiştir.” kanıt? yok ✗','“Kitap incedir.” kanıt? yok ✗'),
 a('Sevmiş olabilir. İnce de olabilir. “**Olabilir**” ile “**kesin**” aynı şey değildir.'),
 a('Şu sözleri şıkta görünce dur, kanıtını sor: **hep, hiç, herkes, yalnızca, tek neden, tamamı**. Çok şey söylerler, çoğu zaman kanıtları yoktur.'),
 a('Ama bu sözler geçiyor diye de şıkkı hemen eleme. Cümle gerçekten “hepsi” diyorsa doğrudur.')],
 q('“Kursa kayıtlı on kişiden dokuzu sınavı geçti.” cümlesinden hangisi kesin çıkar?',['Sınav kolaydı.','Kursun hocası işini çok iyi yapıyor.','Sınavı geçmeyen bir kişi vardır.'],2,['Olabilir ama cümlede kanıtı yok. Çok çalışmış da olabilirler.','Olabilir ama cümlede hocadan söz edilmiyor.'],'Evet: on kişiden dokuzu geçtiyse geriye geçmeyen bir kişi kalır.'),
 [a('Kendini hâkim yerine koy. Tanık yalnız bu cümleyi söyledi. Sen de yalnız buna bakıp karar vereceksin. Tanığın demediğini deftere yazamazsın.')],
 q('“Dükkân bu sabah kapalıydı.” cümlesinden hangisi kesin çıkar?',['Dükkân iflas etmiştir.','Dükkân bu sabah hizmet vermemiştir.','Dükkân yılın her sabahı kapalıdır.'],1,['Neden kapalı olduğu söylenmemiş. Bu bir tahmin.','Yalnız bu sabah söylenmiş. “Her sabah” sözünün kanıtı yok.'],'Evet: kapalı olan yer o sırada hizmet vermez.')),
P(B4_,'Kurallı metinler: en az, en çok, yalnızca',[
 a('Bazı sorularda duyuru ya da kural verilir, “Kim uymuş?” diye sorulur. Burada küçük sözler çok şey değiştirir.'),
 a('Şu sözleri sayıya çevir.',tablo([['en az 10','10, 11, 12…'],['en çok 3','3, 2, 1…'],['3’ten fazla','4, 5, 6… (3 değil)'],['30’u aşınca','30’dan büyük olunca'],['13 yaşını doldurmuş','13 ve üstü']],['söz','kapsadığı'],w=(145,160))),
 a('Duyurumuz şu.',par('Kursa 12 yaşını dolduranlar girer.','16 yaşından küçükler veli ile gelir.','En az 8 kişi olursa kurs açılır.')),
 b('14 yaşındaki Mira için bakalım.','12’yi doldurmuş mu? evet, girer','16’dan küçük mü? evet, veli gerekir','kurs kesin açılır mı? belli değil, 8 kişi koşulu var'),
 a('Kuralları tek tek uygula. Bir kişi **bütün** kurallara uymalı, birine uyması yetmez.')],
 q('Duyuruya göre hangisi kesin doğrudur?',['Kurs ne olursa olsun açılır.','16 yaşındaki biri velisiz gelebilir.','11 yaşındaki biri, velisi gelirse kursa girer.'],1,['Açılması bir koşula bağlı. Son satıra bak.','Birinci kural 12 yaşını doldurmuş olmayı istiyor. Veli bunu değiştirmez.'],'Evet: kural “16’dan küçükler” diyor, 16 buna girmez.',par('Kursa 12 yaşını dolduranlar girer. 16 yaşından küçükler veli ile gelir. En az 8 kişi olursa kurs açılır.')),
 [a('Her kuralı bir turnike say. Kişi turnikelerden sırayla geçiyor. Birinde takılırsa içeri giremez.'),
  b('11 yaşındaki kişi:','birinci turnike: 12 dolmuş mu? hayır','burada kaldı')],
 q('Kurala göre hangi öğrenci belge **alamaz**?',['4 gün gelmeyen','3 gün gelmeyen','1 gün gelmeyen'],0,['“3’ten fazla” sözü 3’ü içine almaz.','1, 3’ten az. Kural onu kapsamıyor.'],'Evet: 4, 3’ten fazladır.',metin('3 günden fazla devamsızlık yapanlar belge alamaz.'))),
P(B4_,'Sayıdan ve tablodan yargı çıkarmak',[
 a('Metinde sayı ya da tablo varsa kanıt o sayılardır. Yargıyı, küçük bir hesap yaparak denersin.'),
 a('Bir anket yapılmış. **Anket**, birçok kişiye aynı soruyu sormaktır.',tablo([['bisiklet','22'],['otobüs','10'],['yürüyerek','8']],['okula nasıl geliyor?','kişi'],w=(180,90))),
 b('“Yarısından çoğu bisikletle geliyor.” doğru mu?','toplam: 22 + 10 + 8 = 40','yarısı: 40 ÷ 2 = 20','22, 20’den çok: doğru ✓'),
 b('“Bisikleti sağlıklı olduğu için seçiyorlar.” çıkar mı?','tabloda neden yazıyor mu? hayır','çıkmaz ✗'),
 a('Tablo **kaç** olduğunu söyler, **neden** olduğunu söylemez. Gelecek yıl ne olacağını da söylemez.'),
 a('“En az, en çok” sözünü de dikkatli oku. “Son beş yılın en sıcak yazı” dersek, önceki dört yazın her biri daha serindir.')],
 q('Tabloya göre hangisi kesin çıkar?',['En az satılan üründen 6 tane satılmıştır.','Simit, ötekilerden ucuz olduğu için çok satılmıştır.','Yarın da en çok simit satılır.'],0,['Tabloda fiyat yok. Nedeni tablo söylemiyor.','Tablo yalnız bu günü gösteriyor, yarını değil.'],'Evet: en küçük sayı 6, açma.',tablo([['simit','25'],['poğaça','14'],['açma','6']],['bugün satılan','adet'],w=(150,90))),
 [a('Tabloyu konuşan biri say. Yalnız “Simit 25, poğaça 14, açma 6.” diyor. “Neden?” diye sorsan susuyor.')],
 q('“Bu kış, son üç kışın en soğuğu oldu.” cümlesinden hangisi kesin çıkar?',['Kışlar giderek soğuyor.','Gelecek kış daha soğuk olur.','Geçen kış bu kıştan soğuk değildi.'],2,['Önceki iki kışın kendi arasında sırası söylenmemiş.','Cümle geleceği söylemiyor.'],'Evet: en soğuğu bu kışsa öteki ikisi daha az soğuktur.')),
P(B4_,'Cümledeki duygu',[
 a('Aynı söz farklı duygularla söylenebilir. Sınavda “Hangi duygu var?” diye sorulur. Duygunun da kanıtı cümlededir.'),
 a('Sık sorulanlar şunlar.',tablo([['pişmanlık','Keşke dinleseydim.'],['sitem','İnsan bir haber verir.'],['özlem','Nerede o eski yazlar!'],['şaşırma','Aa, sen mi geldin?'],['tahmin','Yağmur yağmış olmalı.']],['duygu, anlam','örnek'],w=(125,180))),
 b('**Pişmanlık**: kendi yaptığına ya da yapmadığına üzülmek.','“Keşke dinleseydim.”','dinlemiş mi? hayır','kime üzülüyor? kendine'),
 b('**Sitem**: sevdiğin birine kırıldığını söylemek.','“İnsan bir haber verir.”','haber vermiş mi? hayır','kime kırgın? karşısındakine'),
 a('Demek ki ikisini ayıran soru: Üzüntü **kendine mi**, **başkasına mı** dönük?'),
 a('Tek söze bakma. “Sonunda geldin!” sevinçle de söylenir, sitemle de. Öncesine bak: bekletilen biri kızgın mı, sevinçli mi?')],
 q('“O gün ona vakit ayırsaydım şimdi böyle üzülmezdim.” Bu sözde hangi duygu var?',['sitem','pişmanlık','şaşırma'],1,['Kırgınlık başkasına dönük değil. Vakit ayırmayan kim?','Beklenmedik bir şey olmamış. Kişi yapmadığı bir şeye üzülüyor.'],'Evet: vakit ayırmamış ve kendine üzülüyor.'),
 [a('Parmağın kimi gösteriyor? “Ben yapsaydım…” derken kendini gösterirsin: pişmanlık. “Sen arasaydın…” derken karşındakini: sitem.')],
 q('“Bunca yıllık arkadaşız, doğum günümü bir aramadın.” Bu sözde hangi duygu var?',['özlem','sitem','pişmanlık'],1,['Geçmişteki güzel günler aranmıyor. Yapılmayan bir iş söyleniyor.','Yapmayan kendisi değil, arkadaşı. Üzüntü karşısındakine dönük.'],'Evet: arkadaşına kırılmış, bunu söylüyor.')),
P(B4_,'Benzetmeli cümle ne demek istiyor?',[
 a('“Kürek çekmeyen, rüzgârdan şikâyet etmesin.” Bu cümle gerçekten denizcilere mi söyleniyor? Çoğu zaman hayır.'),
 a('Yazar bir **resim** kullanıyor, asıl düşünceyi o resmin arkasına koyuyor. İşimiz resmi çevirmek.'),
 b('Parça parça çevirelim.','kürek çekmek → çaba göstermek','rüzgâr → dışarıdaki engeller','çaba göstermeyen, engeli suçlamasın'),
 a('Çevirdiğin cümleyi yaz, sonra şıklarda **aynı şeyi söyleyeni** ara. İçinde kürek ya da deniz geçmesi gerekmez.'),
 a('Yakın görünen ama başka şey söyleyen şıklara dikkat. “Çaba gösteren her zaman kazanır.” cümlemiz bunu demiyor; yalnız şikâyetten söz ediyor.')],
 q('“Tarifi ezberleyen, yemeği pişirmiş olmaz.” Bu cümleye anlamca en yakını hangisidir?',['İyi yemek için iyi tarif gerekir.','Tarif bilmeyen kişi hiçbir yemeği yapamaz.','Bir işi bilmek, onu yapmış olmak değildir.'],2,['Cümle tarifin iyiliğinden söz etmiyor. Bilmek ile yapmayı ayırıyor.','Cümle tarifi bilen kişiden söz ediyor. Bilmek yetiyor mu, onu söylüyor.'],'Evet: tarif bilgi, pişirmek ise işin kendisi.'),
 [a('Resimdeki sözleri çizip üstüne geneli yaz. Tarif yerine “bilgi”, pişirmek yerine “yapmak”. Cümle: Bilgiyi ezberleyen, işi yapmış olmaz.')],
 q('“Köprüyü geçerken taşlarını sökme.” Bu cümleye anlamca en yakını hangisidir?',['Sana yarayan şeye zarar verme.','Köprüler sık sık onarılmalıdır.','Zor işlere hiç girme.'],0,['Söz olduğu gibi anlaşılmış. Köprü burada bir resim.','Cümle geçmekten vazgeç demiyor. Neyi yapma diyor?'],'Evet: üstünde durduğun, sana yarayan şey köprüdür.')),
P(B5_,'İki cümleyi birleştirmek',[
 a('Bazı sorular iki üç cümle verir ve “Anlam kaybı olmadan birleştir.” der. **Hiçbir bilgi kaybolmayacak, hiçbir bilgi eklenmeyecek.**'),
 a('Elimizde iki cümle var.',par('1. Kuyunun suyu azaldı.','2. Köylü bahçeyi iki günde bir suladı.')),
 b('Önce bağı bul.','hangisi önce? su azaldı','ikinci onun yüzünden mi? evet','bağ: neden-sonuç'),
 b('Şimdi birleştir.','“Kuyunun suyu azaldığı için','köylü bahçeyi iki günde bir suladı.”'),
 a('Üç yoldan bozulur: bilgi **eksilir**, bilgi **eklenir**, neden ile sonuç **yer değiştirir**.',tablo([['Kuyunun suyu azaldı.','sulama kayıp: eksik'],['Su bitince bahçe kurudu.','kurudu yeni: ek'],['Bahçe sulandığından su azaldı.','bağ ters']],w=(170,140)))],
 q('“Ampul patladı. Ali mum yaktı.” Hangisi anlam kaybı olmadan birleşmiş hâlidir?',['Ampul patlayınca Ali mum yaktı.','Ali mum yaktığı için ampul patladı.','Ampul patlayınca Ali korkup mum yaktı.'],0,['Bağ ters dönmüş. Hangisi önce olmuştu?','“Korkup” sözü verilen cümlelerde yok, eklenmiş.'],'Evet: iki bilgi de var, sıra da doğru.'),
 [a('İki cümleyi iki yumurta say. Birleştirince sepette yine iki yumurta olmalı. Biri kaybolmuşsa eksik, üçüncü çıkmışsa ek var.')],
 q('“Yol çamurdu. Otobüs yavaş gitti.” Hangisi anlam kaybı olmadan birleşmiş hâlidir?',['Otobüs yavaş gidince yol çamur oldu.','Yol çamur olduğundan otobüs yavaş gitti.','Yol çamur olduğundan otobüs durağa geç kaldı.'],1,['Bağ ters. Çamur önceden vardı.','“Geç kaldı” verilen cümlelerde yok. “Yavaş gitti” ise kaybolmuş.'],'Evet: iki bilgi de yerinde, neden önce.')),
P(B5_,'Üç dört bilgiyi birleştirmek',[
 a('Bilgi sayısı artınca akılda tutma, kâğıda **numarayla** yaz. Sonra şıkları bu listeyle denetle.'),
 a('Cümlelerimiz şunlar.',par('1. Kulüp, kuşları beslemek istiyordu.','2. Bu amaçla bahçeye yemlik astı.','3. Kediler yemliğe ulaşınca onu yükseğe taşıdı.')),
 b('Kısa liste çıkar.','amaç: kuşları beslemek','iş: yemlik asmak','neden: kedilerin ulaşması','iş: yükseğe taşımak'),
 b('Birleşmiş hâli:','“Kuşları beslemek amacıyla bahçeye yemlik asan kulüp,','kediler ulaşınca yemliği yükseğe taşıdı.”','dört bilgi de var ✓ fazlası yok ✓'),
 a('Şık uzun diye doğru, kısa diye yanlış sanma. Yalnız listeye bak: **var mı, fazlası var mı, bağ doğru mu?**')],
 q('Verilen cümlelere göre “Kediler kuşları kaçırdığı için kulüp yemlik astı.” neden yanlıştır?',['Verilen cümlelerden daha kısa olduğu için','Kuş sözcüğü geçtiği için','Yemliğin asılma nedeni değiştiği için'],2,['Uzunluk ölçü değil. Listedeki bağlara bak.','Kuşlar verilen cümlelerde de var.'],'Evet: yemlik, kuşları beslemek için asılmıştı.',par('1. Kulüp, kuşları beslemek istiyordu.','2. Bu amaçla bahçeye yemlik astı.','3. Kediler yemliğe ulaşınca onu yükseğe taşıdı.')),
 [a('Şıktaki her parçayı listede ara ve karşısına işaret koy. Listede karşılığı olmayan parça ek, işaretsiz kalan satır eksiktir.')],
 q('Hangisi bu üç bilgiyi eksiksiz birleştirir?',['Salon küçük gelince oyunu bahçede sahnelediler.','Salon küçük geldiğinden bahçeye taşınan oyunu iki yüz kişi izledi.','İki yüz kişinin izlediği oyun salonda oynandığından salon küçük geldi.'],1,['İzleyen kişi sayısı kaybolmuş. Üçüncü bilgi eksik.','Bağ değişmiş, oyunun bahçeye taşındığı da kaybolmuş.'],'Evet: salon, bahçe ve iki yüz kişi. Üçü de var.',par('1. Salon oyun için küçük geldi.','2. Bu yüzden oyun bahçeye taşındı.','3. Oyunu iki yüz kişi izledi.'))),
P(B5_,'Soruya nereden başlarım?',[
 a('Son parçadayız. Önce kökü oku, senden **ne istediğini** bul. Kök, sorunun kendisidir. Sonra yolunu seç.',tablo([['ilişki','çünkü, amacıyla, -sa dene'],['nesnel, öznel','“Bence değil” denir mi?'],['kesin çıkar','kanıtı göster'],['birleştirme','bilgileri numarala'],['duygu','kime dönük?']],['soru','yapacağın iş'],w=(120,190))),
 a('Kökte “**çıkarılamaz**, yanlıştır, değildir” varsa altını çiz. Kanıtlananların yanına “var” yaz, açıkta kalan cevaptır.'),
 a('Bir metni baştan sona çözelim.',par('Fidanlıkta bu yıl da ceviz dikildi.','Geçen yıl kırk fidandan on tanesi kurumuştu.','Kuruma tekrarlanmasın diye damla sulama kuruldu.')),
 b('Yargılara kanıt arayalım.','Önceden de ceviz dikilmiştir. “da”, geçen yıl: var','Geçen yıl otuz fidan yaşadı. 40 − 10 = 30: var','Sulama, kurumayı önleme amacıyla kuruldu. “diye”: var','Fidanlar susuzluktan kurudu. neden yazılmamış: yok'),
 a('Son yargı akla yatkın, değil mi? Sulama kurulmuş, demek ki susuzluktu dersin. Ama metin bunu **söylemiyor**. Kanıt yoksa “olabilir”de kalır.'),
 a('Böylece “Hangisi çıkarılamaz?” sorusunun cevabı da bulundu: kanıtı olmayan.')],
 q('Metinden hangisi **çıkarılamaz**?',['Kapı daha önce de boyanmıştır.','Bekçi kapıyı çok beğenmektedir.','Kapı bu kez maviye boyanmıştır.'],1,['“Yine boyandı” sözü daha önce de boyandığını gösterir. Bunun kanıtı var.','“Bu kez mavi” sözü açıkça yazıyor. Bunun kanıtı var.'],'Evet: bekçinin beğenisi hakkında tek söz yok.',metin('Bahçe kapısı yine boyandı. Bu kez mavi seçildi. Bekçi, pas tutmasın diye önce bir astar sürdü.')),
 [b('Her yargıya kanıt ara.','önceden boyanmış: “yine” var','mavi: “bu kez mavi” var','beğenmek: ? yok')],
 q('Aynı metinde “pas tutmasın diye” sözü hangi ilişkiyi kurar?',['koşul','neden','amaç'],2,['“-sa” ile söyleyince anlam değişiyor. Bekçi ne istiyor?','Pas henüz yok. Olmuş bir şey işe yol açmıyor.'],'Evet: istenen, kapının paslanmaması.',metin('Bahçe kapısı yine boyandı. Bu kez mavi seçildi. Bekçi, pas tutmasın diye önce bir astar sürdü.'))),
]

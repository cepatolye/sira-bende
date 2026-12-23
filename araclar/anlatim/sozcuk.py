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
B1_,B2_,B3_,B4_,B5_='Sözcük ve cümle','Gerçek, mecaz, terim','Sözcükler arasındaki bağ','Deyim ve atasözü','Sınavdaki gibi'
parca=[
P(B1_,'Bir sözcük, birden çok anlam',[
 a('Sana yalnız “yüz” desem, ne anlarsın? Bir sayı mı, insanın yüzü mü, denizde yüzmek mi? Bilemezsin.'),
 a('Şimdi yanına söz ekleyelim. Anlam hemen belli olur.',dal('yüz',('yüz lira','sayı',B1),('güler yüz','insanın yüzü',B2),('denizde yüz','suda ilerle',B3))),
 a('Sözcük aynı kaldı. Anlamı seçen, **yanındaki sözler** oldu.'),
 a('Bir sözcüğün önünde ve arkasında duran sözlere **bağlam** denir. Yani sözcüğün çevresi.'),
 b('Birlikte bakalım: “Çayın kenarında balık tuttuk.” Buradaki çay ne?','yanındaki söz: balık tuttuk','içilen çayda balık olmaz','demek ki çay: küçük akarsu'),
 a('Bu konuda hep aynı şeyi yapacağız: sözcüğe tek başına bakmayıp cümlenin içinde okuyacağız.')],
 q('“Dedem, bahçeye bir dal gül dikti.” cümlesinde “gül” ne demektir?',['gülmek işi','bir çiçek','bir renk'],1,['Yanındaki sözlere bak: bahçe, dal, dikmek. Gülmek dikilmez.','Yanındaki sözlere bak: dal, dikmek. Renk toprağa dikilmez.'],'Evet: bahçe, dal ve dikmek sözleri çiçeği gösteriyor.'),
 [a('Sözcüğü bir insan gibi düşün. Aynı kişi evde anne, işte doktor, takımda kaleci olabilir. Kim olduğunu bulunduğu yer söyler.'),
  b('Sözcük için de öyle: “Kır”','“Kırda koyunlar otluyor.” → açık arazi','“Cevizi kır.” → parçala')],
 q('“Otobüste en arkada bir yer bulduk.” cümlesinde “yer” ne demektir?',['yemek yeme işi','bastığımız toprak','oturulacak koltuk'],2,['Cümlede yemekle ilgili söz yok. Otobüste ne bulunur?','Otobüsün içindeyiz. En arkada bulunan şey toprak olmaz.'],'Evet: otobüs ve en arka sözleri koltuğu gösteriyor.')),
P(B1_,'Yerine başka söz koyma denemesi',[
 a('Bilmediğin bir sözcükle karşılaştın. Yanında sözlük yok. Yine de anlamını bulmanın bir yolu var.'),
 a('Sözcüğü parmağınla kapat. Yerine **bildiğin bir söz** koy ve cümleyi yeniden oku.'),
 b('Deneyelim: “Yol çok __ıssızdı__, saatlerce kimseye rastlamadık.”','ipucu: kimseye rastlamadık','“Yol çok kalabalıktı, kimseye rastlamadık.” olmaz','“Yol çok tenhaydı, kimseye rastlamadık.” olur','ıssız = tenha, kimsesiz'),
 a('Koyduğun söz cümleye oturuyor ve **anlam değişmiyorsa** doğru karşılığı buldun.'),
 a('Dikkat: cümlenin düzgün olması yetmez. “Yol çok uzundu, saatlerce kimseye rastlamadık.” da düzgün. Ama artık yolun başka bir özelliğini söylüyor.'),
 a('O yüzden iki şeye bak: cümle **düzgün mü**, söylenen **aynı mı**?')],
 q('“Usta, işini __titizlikle__ yaptı; en küçük çiziği bile düzeltti.” Altı çizili sözün yerine hangisi gelir?',['özenle','aceleyle','isteksizce'],0,['En küçük çiziği düzelten kişi acele etmez. İpucu cümlenin ikinci yarısında.','En küçük çiziği düzelten kişi işini istemeden yapmaz. İpucu ikinci yarıda.'],'Evet: küçük çiziği bile düzeltmek özen gösterir.'),
 [a('Sözcüğün yerinde bir boşluk var say: “Usta işini …… yaptı; en küçük çiziği bile düzeltti.”'),
  a('Boşluğu kendi sözünle doldur: “dikkatle”, “özenle”. Sonra şıklara bak, seninkine en yakını seç.')],
 q('“Öneriyi hemen __geri çevirdi__, bir daha sözünü ettirmedi.” Altı çizili sözün yerine hangisi gelir?',['reddetti','düzeltti','tekrarladı'],0,['Düzelten kişi öneriyle ilgilenir. Burada bir daha sözünü bile ettirmemiş.','Tekrarlasaydı sözü yeniden edilirdi. Cümle tersini söylüyor.'],'Evet: kabul etmedi, konuyu da kapattı.')),
P(B2_,'Gerçek anlam: ilk akla gelen',[
 a('“Sıcak” deyince aklına ilk ne geliyor? Büyük ihtimalle ısı: sıcak çorba, sıcak su, sıcak fırın.'),
 a('Bir sözcüğün ilk akla gelen anlamına **gerçek anlam** denir.'),
 a('Bunu sınamanın bir yolu var. Sor: Bu özelliği **görebilir, ölçebilir ya da ona dokunabilir miyim?**',tablo([['sıcak çorba','derece ölçer'],['ağır çuval','tartı ölçer'],['kırık cam','gözle görülür']],['söz','nasıl anlarım?'],w=(130,150))),
 b('Birlikte: “Kardeşim __ince__ bir dal kırdı.”','ince olan ne? dal','dalın inceliği görülür mü? evet','ölçülür mü? evet','gerçek anlam'),
 a('Bu soru en çok, nesneleri anlatan sözlerde işe yarar. Nesne; masa, dal, çorba gibi elle tutulan şeydir.')],
 q('Hangisinde altı çizili söz gerçek anlamdadır?',['__tatlı__ bir gülümseme','__tatlı__ bir karpuz','__tatlı__ bir uyku'],1,['Gülümsemenin tadına bakılamaz. Burada hoşa gitmesi anlatılıyor.','Uykunun tadına bakılamaz. Burada rahat ve derin olması anlatılıyor.'],'Evet: karpuzun tadına dilinle bakabilirsin.'),
 [a('Elinde bir tartı, bir termometre, bir cetvel olduğunu düşün. Bir de gözün ve dilin var. Bunlardan biriyle anlayabiliyorsan gerçek anlam.'),
  b('Deneyelim: “derin kuyu”','ip sarkıt, ölç','kaç metre olduğu bulunur','gerçek anlam')],
 q('Hangisinde altı çizili söz gerçek anlamdadır?',['__keskin__ bir zekâ','__keskin__ bir bakış','__keskin__ bir bıçak'],2,['Zekâyla ekmek kesilmez. Burada çabuk kavraması anlatılıyor.','Bakış bir şeyi kesmez. Burada dikkatli ve etkili olması anlatılıyor.'],'Evet: bıçağın kestiğini deneyip görebilirsin.')),
P(B2_,'Mecaz anlam: söz uzağa gidince',[
 a('Bir arkadaşın anlatıyor: “Bizi çok __sıcak__ karşıladılar.” Karşılayanların ateşi mi vardı? Hayır.'),
 a('“Sıcak” burada ısı demek değil. **İçten, dostça** demek. Sözcük ilk anlamından bütünüyle uzaklaşmış.'),
 a('Bir sözcüğün ilk anlamından bütünüyle uzaklaşıp kazandığı anlama **mecaz anlam** denir.',tablo([['sıcak çorba','sıcak karşılama'],['ağır taş','ağır söz'],['soğuk su','soğuk tavır']],['gerçek','mecaz'],w=(140,140))),
 b('Birlikte: “Bu __ağır__ sözler onu üzdü.”','ağır olan ne? sözler','söz tartıya konur mu? hayır','burada ağır: kırıcı','mecaz anlam'),
 b('Bir tane daha: “Çocuğun __parlak__ fikirleri vardı.”','parlak olan ne? fikir','fikir ışık saçar mı? hayır','burada parlak: çok iyi, akıllıca','mecaz anlam')],
 q('Hangisinde altı çizili söz mecaz anlamdadır?',['__Boş__ bardağı masanın üstüne koydu.','__Boş__ sözlerle bizi oyaladı.','__Boş__ kutuyu ablam aldı.'],1,['Bardağın içine bakarsın, bir şey yoktur. Bu görülebilir.','Kutunun içine bakarsın, bir şey yoktur. Bu görülebilir.'],'Evet: söz bir kap değil. Burada boş, “işe yaramaz” demek.'),
 [a('Cümleyi olduğu gibi çizdiğini düşün. “Soğuk su” çizilir: bardak, buz. “Soğuk tavır”ı çizsen adamın üstüne kar mı koyacaksın?'),
  a('Çizimi komik ya da olanaksız oluyorsa sözcük mecazdadır.')],
 q('Hangisinde altı çizili söz mecaz anlamdadır?',['__Kırık__ sandalyeyi babasıyla onardı.','__Kırık__ dalı kenara çekti.','__Kırık__ kalbini kimse fark etmedi.'],2,['Sandalyenin kırıldığı gözle görülür.','Dalın kırıldığı gözle görülür.'],'Evet: kalp cam gibi parçalanmaz. Burada kırık, “üzgün” demek.')),
P(B2_,'Masanın ayağı mecaz mı?',[
 a('Şimdi insanı şaşırtan bir durum var: “Masanın ayağı.” Masa yürümez. Öyleyse mecaz mı?'),
 a('Masanın ayağına dokunabilirsin. Üstelik insanın ayağına **benzer**: altta durur, taşır. Ortada elle tutulan bir parça var.'),
 a('Böyle, benzerlik ya da yakınlık yüzünden başka bir nesneye verilen anlama **yan anlam** denir. Mecaz sayılmaz, gerçek anlamın yanındadır.',dal('ayak',('ayağım ağrıdı','vücudun parçası: ilk anlam',B1),('masanın ayağı','eşyanın parçası: yan anlam',B2))),
 b('Birlikte: “Şişenin __ağzını__ kapat.”','ağız olan ne? şişenin açık yeri','dokunulur mu? evet','insanın ağzına benziyor: açılan yer','yan anlam, mecaz değil'),
 a('Kısası: somut, yani elle tutulan bir **parçanın adı** olmuşsa mecaz deme. Bir duyguyu, düşünceyi, davranışı anlatıyorsa mecazı düşün.')],
 q('Hangisinde altı çizili söz mecaz anlamdadır?',['Kapının __kolu__ gevşemiş, sürekli sallanıyor.','İğnenin __gözü__ çok küçük.','__Yumuşak__ bir insandı, kimseye kızmazdı.'],2,['Kapının koluna dokunursun. İnsanın koluna benzetilmiş bir parça.','İğnenin gözü gerçekten bir deliktir, içinden ip geçer.'],'Evet: burada insanın davranışı anlatılıyor, derisi değil.'),
 [a('Tamirciyi düşün. “Kapının kolunu değiştir.” dersen değiştirir. Demek ki kol gerçekten orada duran bir parça.'),
  a('“Yumuşak huyunu değiştir.” dersen tamircinin yapacağı bir şey yok. Bu mecaz.')],
 q('Hangisinde altı çizili söz mecaz anlamda **değildir**?',['Çantanın __gözüne__ kalemi koydu.','Bu haber hepimizin içini __yaktı__.','Aramızdaki buzlar __eridi__.'],0,['Haber ateş değildir. Burada yakmak, “çok üzmek” demek.','Ortada gerçek buz yok. Dargınlığın bittiği anlatılıyor.'],'Evet: çantanın bölmesine elinle dokunabilirsin.')),
P(B2_,'Bir metinde mecazı bulmak',[
 a('Sınavda dört sözcüğün altı çizilir, “Hangisi mecaz?” diye sorulur. Hepsine aynı iki soruyu soracağız.'),
 a('Birinci soru: Bu söz **neyi anlatıyor?** İkinci soru: O şeyde bu özellik **görülür ya da ölçülür mü?**'),
 a('Şu metinle deneyelim.',metin('Yağmur dinince (I) ıslak yoldan yürüdük. Teyzem bizi (II) eski evinin kapısında bekliyordu. (III) Küçük sobanın yanına oturduk. Teyzemin (IV) sıcak ilgisi hepimizi rahatlattı.')),
 b('Yanlarına anlattıkları şeyi yaz.','I ıslak → yol: görülür','II eski → ev: görülür','III küçük → soba: ölçülür','IV sıcak → ilgi: ölçülmez, mecaz'),
 a('Soba da var diye “sıcak” sözünü ısı sanma. Sıcak olan soba değil, **ilgi**. Hep sözcüğün anlattığı şeye bak.')],
 q('“Dar sokakta, yüksek bir duvarın dibinde, sönük bir gülüşle bekliyordu.” Hangi sözcük mecazdır?',['dar','yüksek','sönük'],2,['Dar olan sokak. Sokağın genişliği ölçülür.','Yüksek olan duvar. Duvarın boyu ölçülür.'],'Evet: gülüş lamba gibi sönmez. Burada sönük, “cansız, neşesiz” demek.'),
 [b('Sözcükle anlattığı şeyi okla bağla. Sonra yalnız okun ucuna bak.','dar → sokak (nesne)','yüksek → duvar (nesne)','sönük → gülüş (davranış)'),
  a('Okun ucunda nesne varsa çoğu zaman gerçek, duygu ya da davranış varsa çoğu zaman mecazdır. Yine de son kararı sözcüğün anlamına bakarak ver.')],
 q('“Kalın paltosunu giydi, uzun yola çıktı, içini koyu bir hüzün kapladı.” Hangi sözcük mecazdır?',['kalın','koyu','uzun'],1,['Kalın olan palto. Kumaşına dokunup anlarsın.','Uzun olan yol. Kaç kilometre olduğu ölçülür.'],'Evet: hüzün bir duygudur, rengi olmaz.')),
P(B2_,'Terim: bir işin kendi sözcüğü',[
 a('Marangozun, doktorun, matematikçinin, futbolcunun kendi işinde kullandığı özel sözcükler vardır.'),
 a('Bir **bilim, sanat, spor ya da meslek** dalına özgü sözcüklere **terim** denir.',tablo([['üçgen, açı, payda','matematik'],['nota, sol anahtarı','müzik'],['ofsayt, korner','futbol'],['özne, yüklem','dil bilgisi']],['terim','alan'],w=(170,120))),
 a('Nasıl tanırsın? Kendine sor: Bu cümle bir **dersin ya da mesleğin içinden** mi konuşuyor?'),
 b('Birlikte: “Öğretmen, şarkının __notalarını__ tahtaya yazdı.”','cümle hangi alandan? müzik','nota müziğe özgü mü? evet','terim anlam'),
 a('Bilmediğin, zor görünen her sözcük terim değildir. “Ihlamur” bir ağaç adıdır, “titizlik” bir davranıştır; ikisi de bir alana özgü olmadan günlük dilde kullanılır.')],
 q('Hangisinde altı çizili söz terimdir?',['Çorbaya biraz __tuz__ at.','Oyuncu, __penaltıyı__ gole çevirdi.','Kedi __pencerenin__ önünde mışıl mışıl uyuyor.'],1,['Tuz mutfakta herkesin kullandığı günlük bir sözcük.','Pencere evdeki bir şeyin adı; bir dalın özel sözcüğü değil.'],'Evet: penaltı, spora özgü bir sözcüktür.'),
 [a('Her alanın bir alet çantası olduğunu düşün. Çantaya yalnız o işe özel sözcükler konur. Futbolun çantasında penaltı, korner, ofsayt var.'),
  a('“Tuz”u hangi çantaya koyarsın? Hiçbirine; onu herkes her yerde kullanıyor.')],
 q('Hangisinde altı çizili söz terimdir?',['Bu cümlenin __öznesi__ yazılmamış.','Bu __yazıyı__ kim yazdı?','__Defterini__ evde, masanın üstünde unutmuş.'],0,['Yazı günlük bir sözcük. Mektuba da duvardakine de deriz.','Defter günlük bir eşyanın adı.'],'Evet: özne, dil bilgisinin sözcüğüdür.')),
P(B2_,'Aynı sözcük bir yerde terim, bir yerde değil',[
 a('“Perde” sözcüğüne bak. Evde camın önündeki kumaş. Tiyatroda ise oyunun bir bölümü.'),
 b('İki cümleyi yan yana koyalım.','“Oyunun ikinci perdesi başladı.” → tiyatro, terim','“Annem perdeyi yıkadı.” → ev eşyası, terim değil'),
 a('Demek ki sözcüğü bir derste duymuş olman yetmez. **Bu cümlede** o dersin anlamıyla mı kullanılmış, ona bakacaksın.'),
 a('Artık bir anlama verebileceğimiz üç ad var: gerçek, mecaz, terim. “Kök” sözcüğü üçünü de gösterir.',dal('kök',('ağacın kökü','toprağın altındaki: gerçek',B1),('sorunun kökü','asıl nedeni: mecaz',B2),('sözcüğün kökü','dil bilgisi: terim',B3))),
 b('Karar sırası şöyle olsun.','bir dersin, mesleğin sözü mü? → terim','ölçülür, görülür mü? → gerçek','ilk anlamından bütünüyle uzak mı? → mecaz')],
 q('Hangisinde “açı” terim **değildir**?',['Üçgenin bir açısı 60 derece.','Olaya kendi açından baktın.','İki açının toplamını bulduk.'],1,['60 derece diye ölçülüyor. Bu matematiğin sözcüğü.','Toplamı bulunan açı, matematikteki açıdır.'],'Evet: burada açı, “görüş, bakış” demek.'),
 [a('Cümleyi hangi öğretmen söylerdi? “Bu açı 60 derece.” Matematik öğretmeni. “Kendi açından baktın.” Bunu herkes söyler.')],
 q('Hangisinde altı çizili söz terimdir?',['Konuşmanın __havası__ birden sertleşti.','Pastadan kendi __payını__ aldı.','Kesrin __paydası__ 8 oldu.'],2,['Konuşanların tavrı anlatılıyor. Günlük bir kullanım.','Pay sözü matematikte de geçer. Ama burada kişiye düşen dilim anlatılıyor.'],'Evet: payda, matematikte kesrin altındaki sayıdır.')),
P(B3_,'Eş anlamlı sözcükler',[
 a('“Konuk geldi.” ile “Misafir geldi.” arasında bir fark var mı? Yok. İkisi de aynı şeyi söylüyor.'),
 a('Yazılışı ayrı, anlamı aynı olan sözcüklere **eş anlamlı** denir.',tablo([['cevap','yanıt'],['güç','zor'],['ansızın','birdenbire'],['ihtiyar','yaşlı'],['sade','gösterişsiz']],w=(120,140))),
 a('Sınaması belli: yerine koy. Cümlenin anlamı **aynı kalıyorsa** eş anlamlıdır.'),
 a('Ama dikkat. Eşlik her cümlede tutmayabilir. “Kara” ile “siyah”a bakalım.'),
 b('Aynı sözcük, iki cümle.','“Kara bir kedi gördüm.” → “Siyah bir kedi.” olur','“Gemi karaya yanaştı.” → “Gemi siyaha yanaştı.” olmaz'),
 a('İkinci cümlede kara, toprak demek. Yani eş anlamlıyı da **o cümlenin içinde** deneyeceğiz.')],
 q('“Yokuşun __dik__ olduğunu görünce durduk. Dede bize __dik__ bir sesle çıkıştı.” İkinci “dik” yerine hangisi gelir?',['yokuşlu','sert','eğik'],1,['Ses yokuş olmaz. İkinci cümlede sesin nasıl olduğu anlatılıyor.','Eğik, bir şeyin duruşunu anlatır. Burada sesin tavrı anlatılıyor.'],'Evet: sert bir sesle çıkıştı. İlk “dik” ise eğimi çok demekti.'),
 [a('Eş anlamlıyı bir yedek anahtar gibi düşün. Aynı kapıyı açıyorsa yedektir. Ama her kapı ayrı bir cümledir, her birinde yeniden denersin.')],
 q('“__İnce__ davranışıyla herkesin sevgisini kazandı.” Altı çizili sözün yerine hangisi gelir?',['zayıf','dar','nazik'],2,['“Zayıf davranış” sevgi kazandırmaz. Bu, insan bedeni için uyardı.','Davranışın darlığı olmaz. Dar, sokak ya da elbise için uyar.'],'Evet: nazik davranan kişi sevilir.')),
P(B3_,'Karşıt anlamlı sözcükler',[
 a('Uzun ile kısa, gece ile gündüz, erken ile geç. Bunlar birbirinin **tam tersini** söyler.'),
 a('Anlamca birbirinin tersi olan sözcüklere **karşıt anlamlı** denir. “Zıt anlamlı” da aynı şeydir.',tablo([['uzun','kısa'],['kalıcı','geçici'],['gösterişli','sade'],['cömert','cimri']],w=(130,130))),
 a('Karşıt olmak için iki söz **aynı konuda** ters olmalı. Uzun ile kısa: ikisi de boyla ilgili.'),
 b('Birlikte: “geniş” sözcüğünün karşıtı “küçük” mü?','geniş neyi söyler? eni','eni az olana ne denir? dar','geniş × dar (× burada “karşıtı” demek)'),
 a('Farklı olmak karşıt olmak değildir. “Yeşil” ile “sarı” farklıdır, ama biri ötekinin tersi değildir.')],
 q('“Bayat” sözcüğünün karşıtı hangisidir?',['taze','sıcak','lezzetli'],0,['Sıcağın karşıtı soğuktur. Bayat, ısıyı değil yapıldığı zamanı anlatır.','Bayat ekmek de lezzetli olabilir. Söz, tadı değil yapıldığı zamanı anlatır.'],'Evet: bayat eski yapılmış, taze yeni yapılmış demektir.'),
 [a('Bir çizgi düşün. İki ucunda iki sözcük var. Çizginin adı “boy” ise uçlar uzun ve kısa. Adı “yapıldığı zaman” ise uçlar bayat ve taze.'),
  a('Önce çizginin adını koy, sonra öbür uca bak.')],
 q('“Cesur” sözcüğünün karşıtı hangisidir?',['tembel','sessiz','korkak'],2,['Tembelin karşıtı çalışkandır. Cesaret çalışmayla ilgili değil.','Cesur biri sessiz de olabilir. Söz, korkuyla ilgili.'],'Evet: çizginin adı korku; bir ucu cesur, öbür ucu korkak.')),
P(B3_,'Olumsuz, karşıt değildir',[
 a('“Gelmek” sözcüğünün karşıtı nedir? Akla hemen “gelmemek” geliyor. Ama bu karşıt değil.'),
 a('“Gelmedi” dediğinde yalnız **olmadığını** söylersin. Buna **olumsuz** denir. Kişi yerinde duruyor olabilir.'),
 a('“Gitti” dediğinde ise **ters yönde** bir iş olur. Karşıt budur.',tablo([['gelmek','gelmemek','gitmek'],['almak','almamak','vermek'],['ağlamak','ağlamamak','gülmek']],['söz','olumsuzu','karşıtı'],w=(90,110,90))),
 b('Birlikte: “inmek”','olmadığını söyle: inmemek → olumsuz','ters yönde bir iş söyle: çıkmak → karşıt'),
 a('Aynısı “değil” için de geçerli. “Uzun değil” olumsuzdur, belki orta boydur. Karşıtı “kısa”dır.')],
 q('“Açmak” sözcüğünün karşıtı hangisidir?',['açmamak','kapatmak','açılmak'],1,['Bu yalnız olmadığını söylüyor, yani olumsuzu. Ters yöndeki iş ne?','Bu, açma işinin başka bir biçimi. Yönü ters değil.'],'Evet: kapatmak, açmanın ters yönündeki iştir.'),
 [a('Merdivende durduğunu düşün. “Çıkmadım” dersen yerinde duruyorsun. “İndim” dersen ters yöne gittin. Karşıt, ters yöndür.')],
 q('“Başlamak” sözcüğünün karşıtı hangisidir?',['bitmek','başlamamak','sürmek'],0,['Bu yalnız işin olmadığını söylüyor. Öbür uçtaki iş ne?','Sürmek, başla ile son arasındadır. Öbür uçta değil.'],'Evet: başlamak bir uç, bitmek öbür uç.')),
P(B3_,'Karşıt, cümleye göre değişir',[
 a('“Açık” sözcüğünün karşıtı ne? “Kapalı” diyorsan, bazen doğru. Bazen de değil.'),
 a('Bir sözcüğün birkaç anlamı varsa **her anlamının karşıtı ayrıdır**.',tablo([['açık kapı','kapalı'],['açık renk','koyu'],['açık anlatım','anlaşılmaz']],['kullanım','karşıtı'],w=(140,140))),
 a('Yapılacak iş: karşıtı sözcüğün yerine koy, cümleyi oku. Ters anlamlı ama **düzgün** bir cümle çıkmalı.'),
 b('Birlikte: “__Hafif__ bir çanta aldım.” ve “__Hafif__ bir rüzgâr esti.”','çanta: hafif çanta × ağır çanta','rüzgâr: “ağır rüzgâr” denmez','rüzgâr: hafif rüzgâr × sert rüzgâr'),
 a('Yani önce sözcüğün o cümledeki anlamını bul, sonra tersini söyle.')],
 q('“İnce bir kitap okudum.” cümlesinde “ince”nin karşıtı hangisidir?',['kaba','kalın','sert'],1,['Kaba, davranış için uyar: ince insan, kaba insan. Burada kitap var.','Sertin karşıtı yumuşaktır. İnce, burada kitabın sayfasının az olduğunu anlatıyor.'],'Evet: ince kitap, kalın kitap.'),
 [a('Sözcüğü yanındaki sözle birlikte ters çevir. “İnce kitap” → “…… kitap”. “İnce davranış” → “…… davranış”. İki boşluğa aynı söz gelmez.')],
 q('Hangisinde “kuru” sözcüğünün karşıtı “ıslak”tır?',['Bahçeye kuru çamaşırları astı.','Kuru ekmeği ufalayıp çorbaya doğradı.','Kuru bir anlatımı vardı.'],0,['Ekmek için karşıtı “taze”dir. Bayatladığı için kurumuş.','Anlatım ıslanmaz. Burada kuru, “sıkıcı, renksiz” demek.'],'Evet: kuru çamaşır, ıslak çamaşır.')),
P(B3_,'Hangi iki cümlede aynı anlamda?',[
 a('Sözcüklerin birbiriyle ilgili birden çok anlamı olabilir. Buna **çok anlamlılık** denir. Sınavda “Hangi ikisinde aynı anlamda?” diye sorulur.'),
 a('Göz kararı bakma. Her cümlenin yanına **kısa bir karşılık** yaz, sonra karşılıkları karşılaştır.'),
 a('Sözcüğümüz “kaldırmak”.',par('I. Kutuyu yerden kaldırdı.','II. Bu kuralı geçen yıl kaldırdılar.','III. Düşen bisikletini kaldırdı.')),
 b('Karşılıkları yazalım.','I: aşağıdan yukarı almak','II: artık uygulamamak','III: aşağıdan yukarı almak','I ile III aynı'),
 a('Cümlelerin konusu seni yanıltmasın. Biri kutu, öteki bisiklet; ama yapılan iş aynı. Baktığın şey **konu değil, karşılık**.'),
 a('Anlamlar arasında hiç ilgi yoksa durum başkadır. “Yüz lira” ile “güler yüz” gibi, yalnız yazılışı aynı olan sözcüklere **eş sesli** denir.')],
 q('“Dükkânı geç __kapattı__.” cümlesindeki “kapatmak” hangisinde aynı anlamdadır?',['Kavanozun kapağını sıkıca kapattı.','Eliyle yüzünü kapattı.','Fırıncı bu akşam erken kapattı.'],2,['Karşılığı: açık bir şeyi örtmek. Dükkânda ise iş bitiriliyor.','Karşılığı: görünmez hâle getirmek. Dükkânda ise iş bitiriliyor.'],'Evet: ikisinde de o günkü işi bitirmek anlatılıyor.'),
 [b('Yalnız altı çizili sözü değil, karşılığını yaz.','dükkânı kapattı: işi bitirdi','kapağı kapattı: örttü','yüzünü kapattı: gizledi'),
  a('Şimdi aynı karşılığı bir daha ara.')],
 q('“Yol, köprüden sonra ikiye __ayrılıyor__.” cümlesindeki “ayrılmak” hangisinde aynı anlamdadır?',['Sabah evden herkesten erken ayrıldı.','Irmak burada iki kola ayrılıyor.','Eski işinden ayrıldı.'],1,['Karşılığı: bir yerden çıkıp gitmek. Yol ise dallara bölünüyor.','Karşılığı: işi bırakmak. Yol ise dallara bölünüyor.'],'Evet: ikisi de kollara bölünüyor.')),
P(B3_,'Sözlükteki numaralı anlamlar',[
 a('Sözlükte bir sözcüğün anlamları 1, 2, 3 diye sıralanır. Bazı sorular sana bu listeyi verir, cümleyle eşleştirmeni ister.'),
 a('“Düşmek” için kısa bir liste yapalım.',par('1. Yüksekten aşağıya inmek','2. Azalmak','3. Bir güne rastlamak')),
 b('Cümleleri sırayla numaralayalım.','“Fiyatlar düştü.” → azaldı: 2','“Bayram cumaya düştü.” → rastladı: 3','“Elma daldan düştü.” → aşağı indi: 1'),
 a('Emin olmak için listedeki tanımı cümleye koy: “Fiyatlar azaldı.” Oturdu. “Fiyatlar bir güne rastladı.” Oturmadı.'),
 a('“Hangi anlam metinde **yok**?” diye sorulursa bulduklarının yanına işaret koy. İşaretsiz kalan cevaptır.'),
 a('Bir tuzak var: Metindeki bir kullanım listede hiç olmayabilir. Sorun değil, sen yalnız **listedekileri** ararsın.')],
 q('Listeye göre “Bebeğin ateşi gece düştü.” cümlesinde “düşmek” kaçıncı anlamdadır?',['1','2','3'],1,['Ateş yüksek bir yerden yere inmedi. Derecesi değişti.','Burada bir güne rastlamak yok. Gece, ne zaman olduğunu söylüyor.'],'Evet: ateşi azaldı.',par('1. Yüksekten aşağıya inmek','2. Azalmak','3. Bir güne rastlamak')),
 [a('Tanımları birer etiket say. Cümleye üç etiketi de yapıştır, hangisi yerinde duruyor bak.'),
  b('“Bebeğin ateşi düştü.”','yüksekten indi? durmadı','azaldı? durdu')],
 q('Listeye göre “Yarışma bu yıl pazara düşüyor.” cümlesinde “düşmek” kaçıncı anlamdadır?',['1','2','3'],2,['Yarışma yüksek bir yerden inmiyor. Gün söyleniyor.','Azalan bir şey yok. Hangi güne geldiği söyleniyor.'],'Evet: pazar gününe rastlıyor.',par('1. Yüksekten aşağıya inmek','2. Azalmak','3. Bir güne rastlamak'))),
P(B3_,'Güya, bari, meğer: küçük sözler ne katar?',[
 a('“Yardım edecekti.” ile “**Güya** yardım edecekti.” aynı mı? İkincisinde yardım etmediğini hemen anlarsın.'),
 a('Bazı sözlerin elle gösterilir bir karşılığı yoktur ama cümleye **bir duygu ya da bilgi** ekler.',tablo([['güya','söylendi ama olmadı'],['bari','hiç olmazsa bu kadar'],['meğer','sonradan öğrendim'],['nihayet','çok bekledikten sonra'],['sakın','uyarı: yapma']],['söz','kattığı'],w=(80,190))),
 b('Etkiyi görmek için sözü çıkarıp cümleyi iki kez oku.','“Meğer kapı açıkmış.”','“Kapı açıkmış.”','“meğer” ile: bilmiyordum, sonradan anladım'),
 b('Bir de “bari”: “Gelemiyorsun, bari ara.”','istenen: gelmesi','olmuyor','daha azına razı: araması')],
 q('“Nihayet otobüs geldi.” cümlesinde “nihayet” ne katıyor?',['Uzun süre beklendiğini','Otobüsün erken geldiğini','Otobüsün boş olduğunu'],0,['Erken gelen şeye “nihayet” denmez. Bekleyen biri ne zaman böyle söyler?','Söz, otobüsün içiyle ilgili bir şey söylemiyor. Beklemeyle ilgili.'],'Evet: çok beklenen bir şey sonunda olmuş.'),
 [a('Sözü yüksek sesle, yüzünü oynatarak söyle. “Nihayeeet!” derken omuzların düşer, rahatlarsın. Demek ki uzun bir bekleyiş bitti.')],
 q('“Güya erken kalkacaktı.” cümlesinden ne anlaşılır?',['Erken kalktığı','Erken kalkmadığı','Gece hiç uyumadığı'],1,['“Güya”yı çıkarırsan bu olabilirdi. Söz, olmadığını sezdiriyor.','Uyumadığını gösteren bir söz yok. Yalnız kalkışından söz ediliyor.'],'Evet: söylemiş ama yapmamış.')),
P(B3_,'Aynı davranış, iki ayrı tavır',[
 a('İki komşu aynı kişiyi anlatıyor. Biri “tutumlu” diyor, öteki “cimri”. Kişi aynı, parasını az harcıyor.'),
 a('Biri **övüyor**, yani iyi buluyor. Öteki **yeriyor**, yani kötülüyor.',tablo([['tutumlu','cimri'],['kararlı','inatçı'],['meraklı','burnunu sokan']],['öven','yeren'],w=(130,140))),
 a('Demek ki sözcükler yalnız bilgi taşımaz, **konuşanın tavrını** da gösterir.'),
 b('Böyle bir çift ararken iki şarta bak.','1. ikisi aynı davranışı mı anlatıyor?','2. biri övüp öteki yeriyor mu?','ikisi de evetse uygundur'),
 b('“Çalışkan ile tembel” olur mu?','aynı davranış mı? hayır, ters davranış','karşıt anlamlı, aradığımız çift değil')],
 q('Hangi çift aynı davranışı anlatır ama biri över, öteki yerer?',['temkinli, korkak','gürültülü, sessiz','ev, konut'],0,['Bunlar ters iki şeyi anlatıyor. Aynı davranış değiller.','Anlamları aynı ama ne öven var ne yeren.'],'Evet: ikisi de tehlikeden uzak durur; temkinli över, korkak yerer.'),
 [a('Aynı fotoğrafa iki ayrı alt yazı yazıldığını düşün. Fotoğraf değişmiyor. Birini okuyunca kişiyi seviyorsun, ötekini okuyunca kızıyorsun.')],
 q('Az konuşan biri için hangisi **öven** bir sözdür?',['asık suratlı','ağırbaşlı','suskun'],1,['Bunu söyleyen kişi şikâyet ediyor.','Suskun yalnız durumu söyler, açık bir övgü taşımaz.'],'Evet: ağırbaşlı, ölçülü ve saygın davranan kişiye denir.')),
P(B4_,'Deyim nedir?',[
 a('Biri sana “Dün akşam __gözüme uyku girmedi__.” dedi. Uyku yürüyüp göze girmez. Yine de ne dediğini anladın: uyuyamamış.'),
 a('Birkaç sözcük bir araya gelmiş, hep **aynı kalıpla** söyleniyor ve çoğu zaman **başka bir şey** anlatıyor. Buna **deyim** denir.'),
 a('Kalıptır, sözcüğü değiştirilmez. “Gözüme uyku girmedi” deriz, “Gözüme rüya girmedi” demeyiz.'),
 a('Kişiye ve zamana göre çekilir: kulak kabarttım, kulak kabarttı, kulak kabartacak. Sözlükte çoğu “-mek, -mak” ile yazılır: **kulak kabartmak**.'),
 b('Birlikte: “Kapıdaki konuşmaya kulak kabarttı.”','kulağı büyüdü mü? hayır','ne yaptı? belli etmeden dikkatle dinledi','kalıplaşmış söz: deyim')],
 q('Hangisinde deyim vardır?',['Haberi alınca küplere bindi.','Dedem küpleri tek tek kilere dizdi.','Çocuk salıncağa bindi.'],0,['Küpler gerçekten kilere konmuş. Olan iş, söylendiği gibi.','Salıncağa gerçekten binilir. Olan iş, söylendiği gibi.'],'Evet: kimse küpün üstüne çıkmadı. “Çok öfkelendi” demek.'),
 [a('Sahneyi gözünde canlandır. “Küplere bindi” deyince gerçekten küpün üstünde birini görüyorsan komik. Kimse öyle anlamaz. Komikse büyük ihtimalle deyimdir.')],
 q('Hangisinde deyim vardır?',['Saçını iki yandan ördü.','Beyaz saçlı adam bize gülümsedi.','Bu iş için saçını süpürge etti.'],2,['Saç gerçekten örülür. Olan iş, söylendiği gibi.','Saçın beyazlığı gözle görülür. Olan iş, söylendiği gibi.'],'Evet: çok özveriyle çalıştı demek. Saçıyla yer süpürmedi.')),
P(B4_,'Tanıdık söz var ama deyim değil',[
 a('“Kulağına küpe olsun.” bir deyimdir: Bu öğüdü unutma, demek. Peki “Kulağına küpe taktı.”?'),
 a('İkincide gerçekten bir küpe var, gerçekten takılıyor. **Olan iş neyse o söylenmiş.** Bu deyim değil.'),
 a('Yani içinde kulak, göz, el, ağız geçti diye deyim deme. Sor: Anlatılan iş **söylendiği gibi mi** oldu?',tablo([['Elini yıkadı.','söylendiği gibi: deyim değil'],['El açtı, yardım istedi.','istemek: deyim']],w=(140,172))),
 b('Birlikte: “Gözü yolda kaldı.” ve “Gözüne toz kaçtı.”','1: gözü çıkıp yolda durmadı → deyim','anlamı: birini merakla bekledi','2: toz gerçekten kaçtı → deyim değil'),
 a('Aynı söz iki türlü de kullanılabilir. “Ağzı açık kaldı.” dişçi koltuğundaki için gerçek, çok şaşıran için deyim olur. Kararı yine cümle verir.')],
 q('Hangisinde altı çizili söz deyim **değildir**?',['Bu işte __parmağı var__.','Kapıya __parmağı sıkıştı__.','Güzel sesiyle herkese __parmak ısırttı__.'],1,['Bir işe parmak konmaz. “O işe karışmış” demek.','Kimse gerçekten parmağını ısırmadı. Herkesin çok beğendiği anlatılıyor.'],'Evet: parmak gerçekten kapıya sıkışmış.'),
 [a('Olayı bir polise anlattığını düşün. Polis sözünü olduğu gibi deftere yazarsa doğru mu olur? “Parmağı kapıya sıkıştı.” Doğru olur. “Bu işte parmağı var.” Yanlış anlaşılır.')],
 q('Hangisinde altı çizili söz deyimdir?',['Yorulunca __yere oturdu__.','Elindeki ağır çantayı __yere koydu__.','Utancından __yerin dibine geçti__.'],2,['Gerçekten yere oturulur. Olan iş söylenmiş.','Çanta gerçekten yere konur. Olan iş söylenmiş.'],'Evet: kimse toprağın altına girmedi. “Çok utandı” demek.')),
P(B4_,'Dinlemekle ilgili deyimler',[
 a('Deyimleri tek tek ezberlemek zor. Konularına göre öbek yaparsan daha iyi akılda kalır. Küçük öbeklerle gideceğiz.'),
 a('İlk öbek: **dinlemek**.',tablo([['can kulağıyla dinlemek','çok dikkatli dinlemek'],['kulak ardı etmek','söyleneni önemsememek'],['kulak asmamak','söyleneni dikkate almamak']],w=(155,160))),
 b('Her birinin resmine bak.','can kulağı: söz canının içine kadar giriyor','kulak ardı: söz kulağın arkasına atılıyor','kulak asmamak: kulağını bile vermiyor'),
 a('Son ikisi birbirine çok yakın: ikisinde de söz **önemsenmiyor**. Can kulağı ise tam tersi.'),
 a('Listeyi bugün ezberlemen gerekmiyor. Deyimin **resmini** aklında canlandır, anlamı arkasından gelir.')],
 q('“Uyarımı duydu ama aldırmadı.” Bu durumu hangisi anlatır?',['can kulağıyla dinlemek','kulak kabartmak','kulak ardı etmek'],2,['Bu, çok dikkatle dinlemek demek. Aldırmayan kişi böyle yapmaz.','Bu, belli etmeden dikkatle dinlemek demek. Burada dikkat yok.'],'Evet: söz kulağın arkasına atılmış, önemsenmemiş.'),
 [a('Biri öğüt veriyor, iki kişi karşısında. İlki öne eğilmiş, gözünü ayırmıyor: can kulağı. Öteki dışarı bakıp “Hı hı.” diyor: kulak ardı.')],
 q('“Masal başlayınca çocuklar kıpırdamadan, tek sözü kaçırmadan dinledi.” Bu durumu hangisi anlatır?',['can kulağıyla dinlemek','söylenene kulak asmamak','duyduğunu kulak ardı etmek'],0,['Bu, söyleneni dikkate almamak demek. Çocuklar ise çok dikkatli.','Bu, söyleneni önemsememek demek. Çocuklar ise tek sözü kaçırmıyor.'],'Evet: bütün dikkatleriyle dinlemişler.')),
P(B4_,'Konuşmakla ilgili deyimler',[
 a('İkinci öbek: **konuşmak**. Hepsinin içinde ağız var.',tablo([['ağzını açmamak','hiç konuşmamak'],['ağzını bıçak açmamak','üzüntüden susmak'],['ağzından kaçırmak','istemeden söylemek'],['ağız aramak','konuşturup öğrenmek']],w=(155,150))),
 b('Birbirine çok benzeyen ikisini ayıralım.','ağzını açmamak: konuşmamak, nedeni belli değil','ağzını bıçak açmamak: üzgün olduğu için konuşmamak'),
 a('Bıçakla bile açılmayan bir ağız düşün, sımsıkı kapalı. O kişi üzgündür, içinden konuşmak gelmez.'),
 b('Birlikte: “Hediyemi öğrenmek için Naz’a dolaylı sorular sordum.”','ne istiyor? bilgi almak','nasıl? Naz’ı konuşturarak','bunun deyimi: ağız aramak')],
 q('“Kötü haberden sonra akşama kadar tek söz söylemedi.” Bu durumu hangisi anlatır?',['haberi ağzından kaçırmak','ağzını bıçak açmamak','ağız aramak'],1,['Bu, istemeden söylemek demek. Burada kişi susmuş.','Bu, karşıdakini konuşturup bilgi almak demek. Burada kişi susmuş.'],'Evet: üzüntüsünden hiç konuşmamış.'),
 [a('Ağzı bir kapı gibi düşün. Kapı kapalı: ağzını açmadı. Bıçak bile açamıyor: çok üzgün. Söz aralıktan kaçıyor: ağzından kaçırdı.'),
  a('Ağız aramak ise başkasının kapısını çalıp “İçeride ne var?” diye bakmaktır.')],
 q('“Sürprizi istemeden söyleyiverdi.” Bu durumu hangisi anlatır?',['ağzından kaçırmak','ağzını açmamak','ağzını bıçak açmamak'],0,['Bu, hiç konuşmamak demek. Burada söz söylenmiş.','Bu, üzüntüden susmak demek. Burada söz söylenmiş.'],'Evet: söz ağızdan kaçıp gitmiş.')),
P(B4_,'Sevinç ve şaşkınlık deyimleri',[
 a('Üçüncü öbek: **sevinmek ve şaşırmak**.',tablo([['etekleri zil çalmak','çok sevinmek'],['ağzı kulaklarına varmak','sevinçle gülmek'],['ağzı açık kalmak','çok şaşırmak'],['kulaklarına inanamamak','duyduğuna şaşırmak']],w=(170,145))),
 b('Kendi yüzünle dene.','kocaman gülümse: ağzın kulaklarına yaklaştı, sevinç','“Aaa!” de: ağzın açık kaldı, şaşkınlık'),
 a('“Etekleri zil çalmak” için eteğine ziller dikilmiş birini düşün. Sevinçten yerinde duramıyor, kıpırdadıkça ziller çalıyor.'),
 a('Deyim, cümledeki duyguyla **aynı yöne** bakmalı. “Çok üzüldü, etekleri zil çaldı.” yanlıştır: deyim sevinci anlatır, cümle üzüntüyü.')],
 q('Hangisinde deyim yanlış yerde kullanılmıştır?',['Yarışmayı kazandığını duyunca etekleri zil çaldı.','Gezi iptal olunca ağzı kulaklarına vardı.','Sihirbazı izlerken ağzı açık kaldı.'],1,['Kazanan sevinir, deyim de sevinci anlatıyor. Uyuyor.','Sihirbaz insanı şaşırtır, deyim de şaşırmayı anlatıyor. Uyuyor.'],'Evet: gezisi iptal olan sevinmez, deyim ise sevinci anlatıyor.'),
 [a('Cümleye bir yüz çiz, deyime de bir yüz çiz. İkisi de gülüyorsa uyar. Biri gülüp öteki üzülüyorsa deyim yanlış yerdedir.')],
 q('“Kutudan güvercin çıkınca __çok şaşırdı__.” Altı çizili sözün yerine hangisi gelir?',['ağzı açık kaldı','ağzını bıçak açmadı','kulak ardı etti'],0,['Bu, üzüntüden konuşmamak demek. Burada üzüntü yok.','Bu, söyleneni önemsememek demek. Burada söylenen bir söz yok.'],'Evet: şaşıran kişinin ağzı açık kalır.')),
P(B4_,'Beğenmemek, aldırmamak, öfkelenmek',[
 a('Dördüncü öbek: bu kez duygu **olumsuz**.',tablo([['dudak bükmek','beğenmemek'],['burun kıvırmak','küçümsemek'],['omuz silkmek','aldırmamak'],['küplere binmek','çok öfkelenmek']],w=(140,150))),
 b('Kendi yüzünle dene.','dudağını bük: hoşuna gitmedi','burnunu kıvır: küçük gördün','omzunu silk: “Bana ne?”'),
 a('Beğenmemek ile aldırmamak ayrı şeylerdir. Dudak büken bakmış, beğenmemiştir. Omuz silken ise hiç umursamaz.'),
 b('Birlikte: “Resmi çok beğendi, dudak büktü.” doğru mu?','cümle: hoşuna gitmiş','deyim: hoşuna gitmemiş','ikisi ters: deyim yanlış yerde')],
 q('Hangisinde deyim doğru kullanılmıştır?',['Hediyeye bayıldı, sevinçle burun kıvırdı.','Güzel habere sevindi, küplere bindi.','Uyarıya omuz silkti, bildiğini yaptı.'],2,['Bayılan kişi beğenmiştir. Burun kıvırmak ise küçümsemektir.','Küplere binmek çok öfkelenmektir. Sevinen kişi için söylenmez.'],'Evet: aldırmamış, bildiğini yapmış.'),
 [a('Bir sergide dört kişi düşün. Biri “Olmamış.” diyor: dudak büküyor. Biri “Bu da resim mi?” diyor: burun kıvırıyor.'),
  a('Biri “Bana ne resimden?” diyor: omuz silkiyor. Biri bağırıp çağırıyor: küplere biniyor.')],
 q('“Çorbayı tattı, __beğenmedi__.” Altı çizili sözün yerine hangisi gelir?',['dudak büktü','küplere bindi','kulak kabarttı'],0,['Bu, çok öfkelenmek demek. Burada bağırıp çağırma yok.','Bu, belli etmeden dinlemek demek. Burada bir yemek tadılıyor.'],'Evet: çorba hoşuna gitmemiş.')),
P(B4_,'İşe girişmek, yardım etmek',[
 a('Beşinci öbek: **çalışmak ve yardım etmek**.',tablo([['kolları sıvamak','işe istekle başlamak'],['elini taşın altına koymak','sorumluluk almak'],['kafa yormak','çok düşünmek'],['el uzatmak','yardım etmek'],['kol kanat germek','korumak, desteklemek']],w=(165,150))),
 b('Resimlerine bak.','kolları sıvamak: iş için hazırlanıyor','elini taşın altına koymak: yükü kendisi kaldırıyor','kol kanat germek: kuş, yavrusunu kanadıyla örtüyor'),
 a('**Sorumluluk almak**, “Bu iş benden sorulsun.” demektir. İşin zor yanını da üstlenirsin.'),
 b('Birlikte: Tamir için herkes konuşuyor, yalnız Naz “Aletleri ben getiririm, başlarım.” diyor.','Naz ne yaptı? işin yükünü aldı','bunun deyimi: elini taşın altına koymak')],
 q('“Günlerdir bu soruna çözüm arıyor, hep onu düşünüyor.” Bu kişi için hangisi söylenir?',['kolları sıvıyor','kafa yoruyor','kol kanat geriyor'],1,['Bu, işe istekle başlamak demek. Burada daha çok düşünmek var.','Bu, birini korumak demek. Burada korunan biri yok.'],'Evet: çok düşünen, kafasını yorar.'),
 [a('Bir taşınma günü düşün. Biri eşyanın kamyona nasıl sığacağını düşünüyor: kafa yoruyor. Biri hemen işe başlıyor: kolları sıvıyor.'),
  a('Biri “Kırılan olursa benden sorun.” diyor: elini taşın altına koyuyor.')],
 q('Evi su basan komşusuna yardım eden kişi için hangisi söylenir?',['el uzattı','kulak asmadı','küplere bindi'],0,['Bu, söyleneni dikkate almamak demek. Burada yardım var.','Bu, çok öfkelenmek demek. Burada yardım var.'],'Evet: yardım için el uzatmış.')),
P(B4_,'Bahane bulmak, zorluk çıkarmak',[
 a('Altıncı öbekte iş bir türlü **yolunda gitmiyor**.',tablo([['ipe un sermek','bahane bulup yapmamak'],['işi yokuşa sürmek','işi zorlaştırmak'],['bildiğini okumak','kimseyi dinlememek']],w=(145,165))),
 a('**Bahane**, bir işi yapmamak için uydurulan nedendir. İnce ipe un serilmez, hepsi dökülür. “İpe un seriyorum, gelemem.” diyen, gelmek istemiyordur.'),
 b('Yokuş da bir resim.','düz yolda araba rahat gider','yokuşa sürersen zorlanır','işi yokuşa sürmek: güçlük çıkarmak'),
 b('Üçünü ayıralım.','ipe un seren: yapmaz, bahane bulur','yokuşa süren: engel çıkarır','bildiğini okuyan: yapar ama kimseyi dinlemez')],
 q('Her hafta yeni bir bahane bulup ödevini yapmayan kişi için hangisi söylenir?',['kafa yoruyor','ipe un seriyor','kolları sıvıyor'],1,['Bu, bir konu üzerinde çok düşünmek demek. Burada bahane var.','Bu, işe istekle başlamak demek. Kişi tersine kaçıyor.'],'Evet: yapmamak için hep bir bahanesi var.'),
 [a('Üç kişiye “Gel, masayı taşıyalım.” dedin. Biri “Bugün belim ağrıyor, yarın işim var.” dedi: ipe un serdi.'),
  a('Biri “Önce izin al, sonra ölç, sonra kapıyı sök.” dedi: işi yokuşa sürdü. Biri seni dinlemeden masayı başka yere götürdü: bildiğini okudu.')],
 q('“Herkes ‘Dar yoldan gitme.’ dedi, o yine dar yoldan gitti.” Bu kişi için hangisi söylenir?',['ipe un serdi','işi yokuşa sürdü','bildiğini okudu'],2,['Bu, bahane bulup yapmamak demek. Kişi ise istediğini yapmış.','Bu, işi zorlaştırmak demek. Burada söz dinlememek var.'],'Evet: kimseyi dinlememiş.')),
P(B4_,'Resmi güçlü beş deyim daha',[
 a('Kalan beş deyimin ortak bir konusu yok. Ama her birinin güçlü bir **resmi** var. Önce üçü.',tablo([['çalmadık kapı bırakmamak','herkese başvurmak'],['göze girmek','beğeni, güven kazanmak'],['dört ayak üstüne düşmek','tehlikeden zararsız kurtulmak']],w=(165,150))),
 a('Dört ayak üstüne düşen kedidir. Yüksekten düşer ama ayaklarının üstüne iner, ona bir şey olmaz.'),
 a('Şimdi son ikisi.',tablo([['bir taşla iki kuş vurmak','bir işle iki kazanç'],['pire için yorgan yakmak','küçük şey için büyük zarar']],w=(165,150))),
 b('Olaylara bağlayalım.','ekmek alırken mektubu da attı: bir taşla iki kuş','küçük leke için gömleği attı: pire için yorgan')],
 q('Küçük bir söze kızıp bütün geziyi iptal etti. Hangisi söylenir?',['pire için yorgan yaktı','bir taşla iki kuş vurmuş oldu','dört ayak üstüne düştü'],0,['Bu, bir işle iki kazanç sağlamak demek. Burada kazanan yok.','Bu, tehlikeden zararsız kurtulmak demek. Burada zarar var.'],'Evet: dert küçük, verdiği zarar büyük.'),
 [a('Büyüklükleri karşılaştır. Pire minicik, yorgan kocaman. Minik pireden kurtulmak için koca yorganı yakıyorsun. Zarar, dertten büyük.')],
 q('Kaybolan kedisini bulmak için bütün mahalleye tek tek sordu. Hangisi söylenir?',['komşularının gözüne girdi','çalmadık kapı bırakmadı','bir taşla iki kuş vurdu'],1,['Bu, beğeni kazanmak demek. Kişi ise yardım arıyor.','Bu, bir işle iki kazanç sağlamak demek. Kişi tek bir şey arıyor.'],'Evet: başvurmadığı kimse kalmamış.')),
P(B4_,'Atasözü nedir? Deyimden farkı',[
 a('“Damlaya damlaya göl olur.” Bunu kim söylemiş, bilmiyoruz. Eskiden beri aynı biçimde söyleniyor ve bize bir **öğüt** veriyor.'),
 a('Atalardan kalma, kalıplaşmış, **herkese** yönelik öğüt ya da genel yargı bildiren sözlere **atasözü** denir. Yargı, bir şey hakkında söylenen düşüncedir.'),
 a('Deyim de kalıptır. Ama deyim öğüt vermez, bir kişinin **o anki durumunu** anlatır.',tablo([['bir durum','herkese öğüt, yargı'],['kişiye göre değişir','çoğu değişmez'],['kulak kabarttı','Ak akçe kara gün içindir.']],['deyim','atasözü'],w=(140,172))),
 b('Birlikte: “Ayağını yorganına göre uzat.”','bir kişinin o günkü hâli mi? hayır','herkese bir öğüt mü? evet: gelirine göre harca','atasözü'),
 a('Sonuna bakarak da fikir edinirsin. Deyimlerin çoğu “-mek, -mak”la biter. Atasözlerinin çoğu tam bir cümledir. İstisnalar vardır, asıl soru şu: **Öğüt mü, durum mu?**')],
 q('Hangisi atasözüdür?',['Yuvarlanan taş yosun tutmaz.','Gözü yolda kalmak','Küplere binmek'],0,['Birini merakla bekleyen kişinin durumunu anlatıyor. Öğüt yok.','Çok öfkelenen kişinin durumunu anlatıyor. Öğüt yok.'],'Evet: sık yer ve iş değiştirenin birikim yapamayacağını söyleyen genel bir yargı.'),
 [a('Duvara asılacak bir levha düşün. “Ayağını yorganına göre uzat.” asılır, herkese söyler. “Küplere bindi.” asılmaz; kim, ne zaman diye sorarlar.')],
 q('Hangisi deyimdir?',['Ağaç yaşken eğilir.','Acele işe şeytan karışır.','Kafa yormak'],2,['Herkese bir yargı söylüyor: eğitim küçük yaşta kolaydır.','Herkese bir uyarı yapıyor: acele etme.'],'Evet: çok düşünen birinin durumunu anlatıyor.')),
P(B4_,'Atasözünden ders çıkarmak',[
 a('Atasözü bir resim çizer ama resimdeki şeyi değil, **ondan çıkan dersi** söyler. “Damlaya damlaya göl olur.” sözünün konusu su değildir.'),
 a('Resimden derse geçelim.',akis(('Küçük damlalar birikir, göl olur.',B1,'resim'),('Az ama düzenli birikim büyür.',B2,'ders'),('Her gün on kuruş atan, bir yılda kumbarayı doldurur.',BY,'hayattan örnek'))),
 a('**Çalışma ve tedbirle** ilgili olanlar. Tedbir, önceden alınan önlem demektir. Mıh da nalı tutan çividir.',tablo([['Bir mıh bir nal kurtarır.','küçük önlemi al'],['Sakla samanı, gelir zamanı.','atma, işe yarar'],['Lafla peynir gemisi yürümez.','konuşma, çalış'],['Ayağını yorganına göre uzat.','gelirine göre harca']],w=(200,118))),
 b('Birlikte: Damdaki küçük deliği kapatmadı. Kışın tavan çöktü.','ne ihmal edildi? küçük bir iş','sonuç? büyük zarar','ders: küçük önlem büyük zararı önler','Bir mıh bir nal kurtarır.'),
 a('Önce olayı bir cümleyle **kendin** özetle, sonra atasözü ara. “Damda delik” diye damlı bir atasözü arama.')],
 q('Haftalarca konuşulan bahçe düzeni bir türlü yapılmadı; kimse kürek almadı. Hangisi uyar?',['Lafla peynir gemisi yürümez.','Sakla samanı, gelir zamanı.','Ayağını yorganına göre uzat.'],0,['Bu, bugün gereksiz görüneni atmamayı söyler. Olayda saklanan bir şey yok.','Bu, gelire göre harcamayı söyler. Olayda para yok.'],'Evet: konuşmakla iş yürümez, çalışmak gerekir.'),
 [b('Olayı tek cümleye indir.','çok konuştular','hiç çalışmadılar','ders: söz yetmez, iş gerekir'),
  a('Şimdi şıklarda bu dersi ara, bahçeyi değil.')],
 q('Eski düğmeleri atmadı. Yıllar sonra ceketinin düğmesi kopunca biri işine yaradı. Hangisi uyar?',['Lafla peynir gemisi yürümez.','Bir mıh bir nal kurtarır.','Sakla samanı, gelir zamanı.'],2,['Bu, konuşmanın yetmediğini söyler. Olayda boş konuşma yok.','Bu, küçük önlemin büyük zararı önlediğini söyler. Olayda önlenen bir zarar yok.'],'Evet: saklanan şey, günü gelince işe yaradı.')),
P(B4_,'İnsan ilişkileriyle ilgili atasözleri',[
 a('Bu kez atasözleri **insanlarla** ilgili.',tablo([['Bir elin nesi var, iki elin sesi var.','birlikte çalış'],['Dost kara günde belli olur.','zorda yanında olan'],['Üzüm üzüme baka baka kararır.','arkadaş etkiler'],['Ateş düştüğü yeri yakar.','acıyı yaşayan bilir'],['Ağaç yaşken eğilir.','küçükken öğret']],w=(217,101))),
 b('İki tanesini resimden derse çevirelim.','tek el şaklamaz, iki el şaklar → birlikte olur','yaş dal eğilir, kuru dal kırılır → küçükken öğret'),
 a('“Üzüm üzüme baka baka kararır.” üzümü anlatmaz. Salkımdaki üzümler yan yana kararır; insan da yanındakine benzemeye başlar.'),
 b('Birlikte: Hastalandığında herkes uzaklaştı, yalnız Efe yanında kaldı.','özet: zor günde yanında olan belli oldu','“kara gün” ne demek? zor gün','Dost kara günde belli olur.')],
 q('Kitap okumayan Ali, okuyan arkadaşlarıyla gezdikçe kitap okumaya başladı. Hangisi uyar?',['Bir elin nesi var, iki elin sesi var.','Üzüm üzüme baka baka kararır.','Ateş düştüğü yeri yakar.'],1,['Bu, birlikte iş yapmayı söyler. Olayda ortak bir iş yok.','Bu, acıyı en çok yaşayanın bildiğini söyler. Olayda acı yok.'],'Evet: arkadaşları onu etkilemiş.'),
 [b('Olayı tek cümleye indir.','arkadaşları okuyor','Ali de onlara benziyor','ders: insan yanındakinden etkilenir')],
 q('Bahçesini sel alan çiftçiye herkes üzüldü. Ama asıl sıkıntıyı çiftçi yaşadı. Hangisi uyar?',['Dost kara günde belli olur.','Ağaç yaşken eğilir.','Ateş düştüğü yeri yakar.'],2,['Bu, zor günde yanında olanı anlatır. Olayda yardıma gelen bir dost yok.','Bu, küçük yaşta öğretmeyi söyler. Olayda eğitim yok.'],'Evet: acıyı en çok, başına gelen yaşar.')),
P(B5_,'Boşluğa uygun sözü bulmak',[
 a('Bazı sorularda metinden sözcük çıkarılır, yerine nokta konur. Boşluğun cevabı **çevresindeki sözlerde** saklıdır.'),
 a('Yapacağımız iş iki adım. Önce ipucunu bul, boşluğu **kendi sözünle** doldur. Sonra şıklarda ona benzeyeni ara.'),
 b('Birlikte: “Bilet fiyatları çok ……… olduğu için salon boş kaldı.”','ipucu: salon boş kaldı','insanlar neden gelmez? pahalıysa','kendi sözüm: pahalı','şıkta “yüksek” varsa uyar'),
 a('“Ama, oysa, fakat” görürsen dur. Bunlar cümleyi **ters yöne** çevirir. “Yorgundu ama ………” dediğinde yorgun birinden beklenmeyen bir şey gelir.'),
 b('Deneyelim: “Sınav zordu ama Ayşe ………”','zor sınavdan beklenen: takılmak','“ama” ters çevirir','uygun: hepsini çözdü'),
 a('İki üç boşluk varsa **hepsi birden** uymalı. İlk boşluğa uyan şık ikincide takılıyorsa ele.')],
 q('“Sessiz biriydi ama sahneye çıkınca ………” Boşluğa hangisi gelir?',['her zamanki gibi iyice sustu','bambaşka biri oldu','eve döndü'],1,['“Ama” ters bir şey bekletir. Susmak, sessizliğin devamı olur.','Eve dönmek, sessizlikle ters düşmüyor. “Ama”nın beklettiği değişim burada yok.'],'Evet: “ama” sessizliğin tersini, yani bir değişimi getirdi.'),
 [a('“Ama”yı yoldaki bir dönemeç say. Sessiz diye gidiyordun, dönemeçten sonra sesli bir yere varmalısın.')],
 q('“Az sözle çok şey anlatan yazar, bu ……… anlatımıyla tanınır.” Boşluğa hangisi gelir?',['süslü','dağınık','özlü'],2,['Süslü anlatımda gereğinden çok söz olur. İpucu “az sözle”.','Dağınık, düzensiz demek. İpucu “az sözle çok şey”.'],'Evet: az sözle çok şey anlatmaya özlü anlatım denir.')),
P(B5_,'Altı çizili sözle ne anlatılmak isteniyor?',[
 a('Bu soru sınavda çok çıkar. Yazar kendi bulduğu bir benzetmeyi kullanır, senden ne demek istediğini bulmanı ister. Sözlükte bulamazsın, cevap **metindedir**.'),
 a('Metnimiz bu. İşaretli sözü çözeceğiz.',par('Ressam Aylin, öğrencisinin tablosunu hiç düzeltmez.','Yalnızca “Şu gölgeye bir daha bak.” der.',('Ona göre öğretmen, fırçayı değil, gözü eğitmelidir.',B1))),
 b('Sözü ikiye ayır, her parçaya metinden karşılık bul.','fırça = tabloyu onun yerine düzeltmek','düzeltiyor mu? hayır','göz = bakıp görmeyi öğretmek','“bir daha bak” diyor: evet'),
 b('Şimdi kendi cümleni kur.','işi öğrencinin yerine yapma','yanlışını kendisi görsün, öyle öğret'),
 a('Şıklara ancak bundan sonra bak. Fırça, göz, ressam sözcüğü geçiyor diye bir şık seçme. **Senin cümlene** en yakın olanı seç.')],
 q('Metne göre “gözü eğitmek” ne demektir?',['Öğrencinin gözlerini dinlendirmek','Öğrenciye yanlışını kendisinin fark etmesini öğretmek','Öğrencinin tablosundaki yanlışları onun yerine düzeltmek'],1,['Söz olduğu gibi anlaşılmış. Metinde göz sağlığı yok.','Aylin bunu yapmıyor. Metnin ilk cümlesine bak.'],'Evet: “Bir daha bak.” diyerek görmeyi öğretiyor.',par('Ressam Aylin, öğrencisinin tablosunu hiç düzeltmez. Yalnızca “Şu gölgeye bir daha bak.” der. Ona göre öğretmen, fırçayı değil, gözü eğitmelidir.')),
 [a('Benzetmeyi bir bilmece gibi çöz: “Fırça kim, göz ne?” Metindeki kişilere ve yaptıklarına bakıp cevapla.'),
  a('Aylin ne yapmıyor? Düzeltmiyor. Fırça bu. Ne yapıyor? “Bak.” diyor. Göz bu.')],
 q('Metne göre “balığın yerini söylemek” ne demektir?',['Hazır cevabı vermek','Denizi uzun uzun tanıtmak','Balık satmak'],0,['Metinde öğretilen şey deniz bilgisi değil. Usta soruya cevap vermiyor, bunu düşün.','Metinde satıştan söz edilmiyor. Usta, çırağın sorusuna ne yapıyor?'],'Evet: usta hazır cevap vermiyor, çırak kendisi buluyor.',par('Çırak bir arızayı sorunca Halit Usta cevabı söylemez. “Önce sen ara.” der. “Balığın yerini söylersem yarın yine bana sorarsın.”'))),
P(B5_,'Metnin verdiği tanımla örnek bulmak',[
 a('Bazen metin bir kavramı kendisi açıklar, sonra “Buna hangisi örnektir?” diye sorar. O zaman senin bildiğin anlam değil, **metnin tanımı** geçerlidir.'),
 a('Metnimiz şu.',par('Kulüpte iki davranışı ayırdık.',('Yardım eden, karşısındaki isteyince destek olur.',B1),('Karışan ise istenmeden işi eline alır.',B2))),
 b('Tanımı bir şarta çevir.','yardım: istenmiş mi? evet','karışma: istenmiş mi? hayır','ayıran tek soru: istendi mi?'),
 b('Örneği sına: “Can, kardeşi istemeden ödevini yazıverdi.”','istendi mi? hayır','metne göre: karışma'),
 a('Tanımda iki şart varsa ikisi de tutmalı. Şartları 1, 2 diye yaz, her şıkta yanına **✓** ya da **✗** koy.')],
 q('Metne göre hangisi “yardım”a örnektir?',['Efe, sorulmadan arkadaşının resmini boyayıp bitirdi.','Efe, arkadaşı çağırınca kutuyu birlikte taşıdı.','Efe, arkadaşının çantasını habersiz topladı.'],1,['İyi niyet olabilir ama metnin şartı istenmesi. Burada sorulmamış.','Metnin şartı istenmesi. Habersiz yapılan iş buna uymaz.'],'Evet: arkadaşı çağırmış, yani istemiş.',par('Yardım eden, karşısındaki isteyince destek olur. Karışan ise istenmeden işi eline alır.')),
 [a('Tanımı kapıdaki görevli gibi düşün. Görevli yalnız bir şey soruyor: “Seni çağırdılar mı?” Evet diyen yardım tarafına geçer.')],
 q('Metne göre hangisi “heves”e örnektir?',['Ada, gitarı iki yıldır her gün çalıyor.','Ada, gitar kursunu duydu ama çalmayı hiç denemedi.','Ada, gitara istekle başladı, teli kopunca bıraktı.'],2,['İlk güçlükte bırakmamış, sürdürmüş. İkinci şart tutmuyor.','İstekle başlamamış. Birinci şart tutmuyor.'],'Evet: istekle başlamış, ilk güçlükte bırakmış. İki şart da tuttu.',par('Heves eden kişi işe istekle başlar, ilk güçlükte bırakır.'))),
P(B5_,'Soruya nereden başlarım?',[
 a('Konunun sonuna geldik. Sınavda soruyu görünce şaşırmamak için önce **sorunun ne istediğine** bak, sonra yolunu seç.',tablo([['mecaz mı?','ölçülür mü, dokunulur mu?'],['terim mi?','hangi dersin sözü?'],['aynı anlam mı?','yanına karşılık yaz'],['deyim, atasözü','olayı bir cümleyle özetle'],['altı çizili söz','kendi cümlenle açıkla']],['soru','yapacağın iş'],w=(125,185))),
 a('Kökteki “**değildir**, yanlıştır, yoktur” gibi sözlerin altını çiz. O zaman uymayanı arıyorsun.'),
 a('Şimdi bir metni baştan sona çözelim.',metin('Pazarcı Şükrü, tezgâhını (I) geniş meydana kurdu. Rakibi bağırıp duruyordu. Şükrü ise (II) tatlı diliyle müşteriye elmaları anlattı. Akşam tezgâhı (III) boş, yüzü güleçti.')),
 b('Soru: Hangisi mecazdır?','I geniş → meydan: görülür, gerçek','II tatlı → dil, konuşma: tadılmaz, mecaz','III boş → tezgâh: görülür, gerçek','cevap: II'),
 b('Soru: Olaya hangi atasözü uyar?','özet: güzel konuşan kazandı','“Tatlı dil yılanı deliğinden çıkarır.”','ders: yumuşak söz zor işi çözer'),
 a('Dikkat ettin mi? İki soruda da şıklara koşmadık. Önce metinden **kendi cevabımızı** çıkardık.')],
 q('Metinde “yolun taşlarını toplamak” ne demektir?',['Okulun yolunun yapımında çalışmak','Öğrencinin önündeki engelleri kaldırmak','Dersi öğrencinin yerine baştan öğrenmek'],1,['Söz olduğu gibi alınmış. Metinde gerçek bir yol yok.','Metne göre yolu yürüyen yine öğrenci. Öğretmen yalnız önünü açıyor.'],'Evet: zorlukları azaltıyor, yürüyen ise öğrenci.',metin('Öğretmenimiz konuyu bizim yerimize öğrenmez. Takıldığımız yeri bulur, onu açıklar. “Ben yolun taşlarını toplarım, yürümek size düşer.” der.')),
 [b('Kendi cümleni kur, sonra şıklara bak.','yürümek = öğrenmek (öğrencinin işi)','taş = takıldığı yer','taşı toplamak = takıldığı yeri açmak')],
 q('“Usta bu __ince__ işi, __ince__ telle yaptı.” Bu iki “ince” için hangisi doğrudur?',['İkisi de kalın olmayan demektir.','İlki kalın olmayan, ikincisi özen isteyen demektir.','İlki özen isteyen, ikincisi kalın olmayan demektir.'],2,['İşin kalınlığı ölçülmez. İlk sözcüğe ayrı bir karşılık yaz.','Karşılıkların yeri değişmiş. Kalınlığı ölçülen hangisi, iş mi tel mi?'],'Evet: aynı sözcük, iki ayrı anlam. Kararı yanındaki söz verdi.')),
]

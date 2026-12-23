from ortak import *
import re as _r
A1,A2,A3,A4,A5='Paragrafı tanıyalım','Cümleleri bağlayan sözler','Bozuk, eksik, karışık','Yazar nasıl anlatıyor?','Sınavda hepsi birlikte'
def bol(s,n):
    o=[];x=''
    for k in s.split():
        if len((x+' '+k).replace('*',''))>n and x:o.append(x);x=k
        else:x=(x+' '+k).strip()
    return o+[x]
def kl(s):return _r.sub(r'\*(.+?)\*',r"<tspan font-weight='700'>\1</tspan>",s)
def par(sat,alt=None):
    """Cümle kutuları: 'metin' | (no,metin) | (no,metin,renk)"""
    o=[];y=6
    for s in sat:
        no,t,c=(None,s,BY) if isinstance(s,str) else (tuple(s)+(BY,))[:3]
        W=bol(t,40 if no else 44);h=len(W)*19+12
        o.append(R(6,y,308,h,c))
        if no:o.append(T(24,y+h/2+5,no,14))
        for i,w in enumerate(W):o.append(T(42 if no else 16,y+20+i*19,kl(w),14,a='start'))
        y+=h+6
    if alt:o.append(T(160,y+14,alt,13));y+=20
    return S(y+2,*o)
def ok(x,y,X):return L(x,y,X,y)+f"<path class='c-cizgi' d='M{X-7:g} {y-5:g} L{X:g} {y:g} L{X-7:g} {y+5:g}'/>"
def iki(sol,sag,as_,bs,ust=None):
    return S(86,R(6,18,134,36,B2),T(73,41,sol,14),R(180,18,134,36,B3),T(247,41,sag,14),ok(144,36,175),T(73,74,as_,13),T(247,74,bs,13))
def vagon(harf,alt):
    n=len(harf);x=160-(n*50-8)/2;o=[]
    for i,h in enumerate(harf):o+=[R(x+i*50,8,42,34,B2 if h=='B' else B1),T(x+i*50+21,31,h,16),T(x+i*50+21,60,['I','II','III','IV','V','VI'][i],13)]
    return S(88,*o,T(160,82,alt,13))
def geri(onc,son,isaret):
    return S(92,R(6,40,142,34,BY),T(77,62,onc,14),R(172,40,142,34,BY),T(243,62,son,14),"<path class='c-vurgu' d='M205 36 Q150 2 96 34'/><path class='c-vurgu' d='M108 24 L96 34 L111 37'/>",T(160,88,isaret,13))
def film():
    o=[]
    for i,t in enumerate(['çaldı','açtı','gördü']):
        o+=[R(6+i*50,10,44,40,B1),T(28+i*50,35,t,13)]
    o+=[T(80,72,'film: olay akıyor',13),R(196,10,96,40,B2),f"<path class='c-cizgi' d='M200 48 L222 24 L238 40 L256 20 L288 48'/>",T(244,72,'resim: duruyor',13)]
    return S(82,*o)
def agac():
    o=[R(120,6,80,30,B2),T(160,26,'kar',15)]
    for i,(p1,p2) in enumerate([('Nasıl','oluşur?'),('Yolu nasıl','temizleriz?'),('Karda ne','oynanır?')]):
        x=8+i*104;o+=[L(160,36,x+48,60),R(x,60,96,46,BY),T(x+48,80,p1,13),T(x+48,97,p2,13)]
    return S(114,*o)
parca=[
P(A1,'Paragraf nedir?',[
 a('Arkadaşına bir şey yazıyorsun. Önce bir cümle yazarsın, sonra bir tane daha. Her cümle bir şey söyler.'),
 a('Cümleyi nasıl tanırsın? Büyük harfle başlar. Sonunda nokta, soru işareti ya da ünlem işareti olur.'),
 a('**Aynı şeyi** anlatan cümleler arka arkaya dizilince bir küme olur. Bu kümeye **paragraf** denir.',par(['Bizim bahçede bir kuyu var.','Suyu yazın bile soğuktur.','Onu dedem kendi elleriyle kazmış.'])),
 a('Üç cümle de kuyuyu anlatıyor. Cümleleri bir arada tutan işte bu ortaklıktır.'),
 a('Kitapta yeni paragraf **yeni satırdan** başlar. Satır başı görünce anlarsın: yazar yeni bir kümeye geçti.'),
 a('Sınavda “parça” da denir. Parça bir paragraf olabilir, birkaç paragraf da olabilir.')],
 q('Kuyu paragrafına hangi cümle eklenebilir?',['Kovası bakırdandır.','Yarın sınavım var.','Otobüs bugün geç geldi.'],0,['Sınavın kuyuyla bir ilgisi yok. Kuyuyu anlatan cümleyi ara.','Otobüsün kuyuyla bir ilgisi yok. Kuyuyu anlatan cümleyi ara.'],'Evet: kuyunun kovasını anlatıyor, kümeye uyuyor.'),
 [a('Bir meyve sepeti düşün. İçinde elma, armut, kiraz var. Araya bir çorap koyarsan hemen göze batar.',ciplar([['elma','armut','kiraz'],['çorap']],['sepete uyar','uymaz'],w=52).replace('×','')),
  a('Paragraf da böyle bir sepettir. Kuyu sepetine yalnız kuyuyla ilgili cümle girer.')],
 q('“Serçe küçük bir kuştur. Tüyleri kahverengidir.” Bu cümlelerin yanına hangisi gelebilir?',['Çayın şekeri bitti.','Köprü geçen yıl onarıldı.','Kısa kısa zıplayarak yürür.'],2,['Çayın serçeyle ilgisi yok. Kuşu anlatan cümleyi ara.','Köprünün serçeyle ilgisi yok. Kuşu anlatan cümleyi ara.'],'Evet: zıplayarak yürüyen, yine serçe.')),
P(A1,'Her paragrafın bir sorusu vardır',[
 a('Paragraf okurken kendine tek şey sor: Bu cümleler **hangi soruya** cevap veriyor?'),
 a('Şunu oku.',par(['Kar yağınca yolu küreriz.','Sonra üstüne tuz serperiz.','Buz tutan yere de kum dökeriz.'])),
 b('Cümlelerin yaptığı işe bakalım.','kürümek: yolu açar','tuz: buzu eritir','kum: ayak kaymasın diye','ortak soru: Yolu kışın nasıl güvenli yaparız?'),
 a('Buna **ortak soru** diyelim. Paragraftaki bütün cümleler ona cevap verir.'),
 a('Konu ile ortak soru aynı şey değildir. **Konu**, neden söz edildiğidir: kar. Ama kar için pek çok soru sorulabilir.',agac()),
 a('Demek ki “kar” sözcüğünü bulmak yetmez. Kar hakkında **ne** anlatıldığını da bulmalısın.')],
 q('Bu paragrafın ortak sorusu hangisidir?',['Çizme alırken nelere bakılır?','Islak çizme nasıl kurutulur?','Gazete ne zaman okunur?'],1,['Çizmeden söz ediliyor ama alışveriş yok. Üç cümlede ne yapılıyor?','Gazete burada okunmuyor, bir işe yarıyor. Hangi işe?'],'Evet: üç cümle de kurutma işini anlatıyor.',par(['Islak çizmenin içine gazete kâğıdı koyarım.','Kâğıt ıslandıkça yenisiyle değiştiririm.','Çizmeyi sobadan biraz uzakta tutarım.'])),
 [a('Tersinden dene. Soruyu sor, sonra her cümleyi cevap gibi oku. “Islak çizme nasıl kurutulur?” “İçine gazete kâğıdı koyarım.” Oturdu.'),
  b('Öbür soruyu dene: “Çizme nereden alınır?”','“İçine gazete kâğıdı koyarım.”','Cevap olmadı.','Demek ki ortak soru bu değil.')],
 q('Bu paragrafın ortak sorusu hangisidir?',['Karpuz nerede yetişir?','Karpuz hangi ayda ekilir?','İyi karpuz nasıl seçilir?'],2,['Yetiştiği yer hiç geçmiyor. Üç cümlede karpuza neden bakılıyor?','Ekim ayı hiç geçmiyor. Üç cümlede karpuza neden bakılıyor?'],'Evet: üçü de iyisini seçmenin yolu.',par(['Karpuza hafifçe vurup sesini dinlerim.','Altındaki sarı lekeye bakarım.','Sapının kuru olmasına dikkat ederim.']))),
P(A1,'Cümlenin yanına kısa not yaz',[
 a('Uzun parçayı akılda tutmak zordur. Tutmaya çalışma. Her cümlenin yanına **iki üç sözcük** yaz.'),
 a('Sınavda cümlelerin başında I, II, III gibi işaretler olur. Bunlar Roma rakamıdır, cümleye numara verir.',tablo([['I','II','III','IV'],['1','2','3','4'],['V','VI','VII','VIII'],['5','6','7','8']],w=(60,60,60,60))),
 a('IV’te çizgi V’nin **solunda**: 5’ten bir eksik, 4. VI’da çizgi **sağında**: 5’ten bir fazla, 6.'),
 a('Şimdi not yazalım. Cümleler şunlar.',par([('I','Ninem narı kış için saklar.'),('II','Narları tek tek kâğıda sarar.'),('III','Sonra serin kilerde kasaya dizer.')])),
 b('Her birine kısa not:','I: narı saklama','II: kâğıda sarma','III: kasaya dizme'),
 a('Not, cümlede **ne yapıldığını** ya da **ne söylendiğini** anlatır. Süslü sözleri atarsın, özü kalır.')],
 q('“Kazan kaynayınca salçayı uzun bir kaşıkla durmadan karıştırırız.” cümlesi için en iyi not hangisidir?',['uzun kaşık kullanma','salçayı karıştırma','kaynar su'],1,['Kaşık yalnız bir ayrıntı. Kaşıkla ne yapılıyor?','Kaynama ne zaman olduğunu söylüyor. Yapılan asıl iş ne?'],'Evet: cümlede yapılan asıl iş karıştırma.'),
 [a('Telefonda bir arkadaşına iki sözcükle haber vereceksin. “Ne yapıyorsunuz?” diye sordu. “Salça karıştırıyoruz.” dersin. İşte not budur.'),
  a('“Uzun kaşık.” deseydin “Ne olmuş kaşığa?” derdi.')],
 q('“Dedem sabahın köründe eski kapının paslı menteşesini yağladı.” cümlesi için en iyi not hangisidir?',['sabah erken kalkma','eski kapı','menteşeyi yağlama'],2,['Bu, işin yalnız zamanıyla ilgili. Dedem ne yaptı?','Bu, işin yeri. Dedem kapının nesine ne yaptı?'],'Evet: yapılan iş, menteşeyi yağlamak.')),
P(A2,'Neden ve sonuç bağı',[
 a('Şu iki cümleye bak: “Lastik patladı. Eve yürüdük.” Biri ötekinin yüzünden olmuş.'),
 a('**Neden**, bir şeyin niye olduğudur. **Sonuç**, onun ardından ne olduğudur.',iki('Lastik patladı.','Eve yürüdük.','neden','sonuç')),
 a('Araya bir söz koyunca bağ açıkça görünür. **Bu yüzden** sözü arkasından sonuç getirir: “Lastik patladı. **Bu yüzden** eve yürüdük.”'),
 a('**Çünkü** ise arkasından neden getirir. Sıra ters döner: “Eve yürüdük. **Çünkü** lastik patladı.”'),
 a('Aynı işi yapan başka sözler de var.',tablo([['bu yüzden','çünkü'],['bu nedenle','bunun nedeni'],['böylece','şundan dolayı']],['sonuç getirir','neden getirir'],w=(140,140))),
 a('Sorularda boş bırakılan yere dört kısa çizgi konur: ---- Senin işin oraya uygun sözü bulmaktır.'),
 b('Boşluğu birlikte dolduralım: “Fırın bozuldu. ---- ekmek pişmedi.”','Önce ne oldu? Fırın bozuldu: neden','Sonra ne oldu? Ekmek pişmedi: sonuç','Boşluktan sonra sonuç geliyor: bu yüzden')],
 q('“Toprak çok kurudu. ---- fidanlar soldu.” Boşluğa hangisi gelir?',['Çünkü','Bu yüzden','Bunun nedeni'],1,['Bu söz arkasından neden getirir. Fidanların solması neden mi, sonuç mu?','Bu söz de nedeni duyurur. Oysa kuruluk önce, solma sonra olmuş.'],'Evet: kuruluk neden, solma sonuç.'),
 [a('“Niye?” diye sor. “Fidanlar soldu.” Niye? “Toprak kurudu.” Niye sorusunun cevabı **nedendir**.',iki('Toprak kurudu.','Fidanlar soldu.','neden','sonuç')),
  a('Neden önce yazılmışsa, arkasından sonucu getiren sözü koyarsın.')],
 q('“Pencereyi kapattım. ---- içeri toz giriyordu.” Boşluğa hangisi gelir?',['Bu yüzden','Böylece','Çünkü'],2,['Bu söz sonuç getirir. Toz, pencereyi kapatmanın sonucu mu, nedeni mi?','Bu söz de sonuç getirir. “Niye kapattın?” diye sor.'],'Evet: niye kapattım? Toz giriyordu.')),
P(A2,'Karşıya geçiren ve örnek açan sözler',[
 a('“Kapı eskiydi.” deyince çürük olduğunu düşünürsün. “**Ama** sağlamdı.” beklediğinin tersini söyler.'),
 a('**Ama, fakat, ancak, oysa** sözleri yönü değiştirir. Arkalarından ters bir bilgi gelir.'),
 a('**Oysa** çoğu zaman sanılanla gerçeği ayırır: “Kuyuyu kuru sanıyorduk. **Oysa** dibinde su vardı.”'),
 a('**İse** iki şeyi yan yana koyup ayırır.',cum([[('Ablam',B1,None),('çay içer.',None,None)],[('Ben',B2,None),('ise',None,None),('süt içerim.',None,None)]])),
 a('**Örneğin, sözgelimi, mesela** sözleri örnek açar. Önce geniş bir söz söylenir, sonra içinden biri gösterilir.'),
 b('Birlikte: “Bazı işler akşam yapılır. ---- bahçe akşam sulanır.”','Önce: bazı işler (geniş)','Sonra: bahçe sulama (o işlerden biri)','Örnek açılıyor: örneğin')],
 q('“Köyde herkes bir iş yapar. ---- Hatice Teyze tarhana kurutur.” Boşluğa hangisi gelir?',['Oysa','Örneğin','Bu yüzden'],1,['Bu söz ters bilgi getirir. Hatice Teyze de iş yapıyor, terslik yok.','Bu söz sonuç getirir. Hatice Teyze “herkes”in içinden biri.'],'Evet: herkesin içinden bir kişi gösterildi.'),
 [a('Yolda yürürken düşün. **Ama** seni ters yöne döndürür. **Örneğin** seni aynı yolda durdurup bir şey gösterir.',tablo([['ama, oysa','ters yöne döner'],['ise','ikisini ayırır'],['örneğin','birini gösterir']],w=(120,150))),
  b('Karar için sor:','İkinci cümle birincinin tersi mi?','Yoksa içinden bir tanesi mi?')],
 q('“Çanta çok küçüktü. ---- bütün kitaplarım sığdı.” Boşluğa hangisi gelir?',['Ama','Örneğin','Çünkü'],0,['Örnek verilmiyor. Küçük çantaya kitapların sığmasını bekler miydin?','Kitapların sığması, çantanın küçük olmasının nedeni değil. Beklenen neydi?'],'Evet: küçük çantaya sığması beklenenin tersi.')),
P(A2,'Ekleyen, sıraya dizen, toparlayan sözler',[
 a('**Ayrıca, üstelik, bir de** sözleri aynı konuya yeni bilgi ekler: “Bu ev serin. **Ayrıca** bahçesi geniş.”'),
 a('Ayrı yazılan **da / de** de ekler: “Ali geldi. Ayşe **de** geldi.” Demek ki önce başka birinden söz edilmiş.'),
 a('**Önce, sonra, ardından, sonunda** sözleri işleri zamana göre dizer.',cum([[('önce',B1,'1'),('sonra',B1,'2'),('sonunda',B1,'3')]])),
 a('**Kısacası, demek ki, sonuç olarak** sözleri ise toparlar. O ana kadar söylenenleri tek düşüncede birleştirir.'),
 b('Toparlama nasıl olur, bakalım.','Demir pas tutar.','Tahta çürür.','Demek ki bakılmayan eşya bozulur.'),
 a('Son cümlede demir de tahta da var. İkisini **birden** kapsayan geniş bir söz söylendi.')],
 q('“Reçel sabır ister, turşu sabır ister. ---- mutfak acele sevmez.” Boşluğa hangisi gelir?',['Kısacası','Oysa','Örneğin'],0,['Bu söz ters bilgi getirir. Burada terslik yok, aynı şey söyleniyor.','Mutfak bir örnek değil. Reçel ile turşuyu birlikte kapsıyor.'],'Evet: iki bilgi tek düşüncede toplandı.'),
 [a('Yerdeki oyuncakları tek kutuya koyduğunu düşün. Toparlayan söz o kutudur. İçine öncekilerin hepsi girer.'),
  b('Bizim cümlede kutunun adı “mutfak”.','reçel: mutfak işi','turşu: mutfak işi','ikisi de kutuya girdi')],
 q('“Yağmur çatıyı, güneş boyayı yıpratır. ---- her evin bakıma ihtiyacı vardır.” Boşluğa hangisi gelir?',['Örneğin','Demek ki','Fakat'],1,['Son cümle bir örnek değil, ikisinden çıkan geniş düşünce.','Bu söz ters bilgi getirir. Burada söylenenlerden bir düşünce çıkarılıyor.'],'Evet: söylenenlerden geniş bir düşünce çıktı.')),
P(A2,'Geriye bakan sözcükler',[
 a('Biri odaya girip “Onu masaya koydum.” dese ne anlarsın? “Neyi?” diye sorarsın.'),
 a('Şimdi önüne bir cümle koyalım: “Kapıda bir **sepet** buldum. **Onu** masaya koydum.” Artık belli: onu, sepeti.',geri('Bir sepet buldum.','Onu koydum.','onu = sepeti')),
 a('**Bu, o, bunlar, onlar, orada, böyle, aynı** gibi sözcükler çoğu zaman daha önce söylenen bir şeyi gösterir. Bunlara **geriye bakan sözcükler** diyelim.'),
 a('Yeniden söylenen bir sözcük de geriye bakar: “Bir çukur açtı. **Açılan çukura** fidanı koydu.” Açılan dediğine göre çukur daha önce açılmış.'),
 b('Doğru bulduğunu nasıl anlarsın? Sözcüğün yerine gösterdiği şeyi koy.','“Onu masaya koydum.”','“Sepeti masaya koydum.”','Anlam oturdu, doğru.'),
 a('Dikkat: “**Bu sabah**, **bu yıl**” gibi sözler geriye bakmaz. Bunlar takvimi gösterir, önünde cümle istemez.')],
 q('“Ninem kuru yaprakları topladı. Onları çuvala doldurdu.” Burada “onları” neyi gösterir?',['çuvalları','yaprakları','ninemi'],1,['Çuval sonra geliyor ve tek. İçine doldurulan şey ne?','Ninem işi yapan kişi. Doldurulan şey ne?'],'Evet: yaprakları çuvala doldurdu.'),
 [a('Bir ok çiz. Ok geriye doğru gitsin ve sözcüğün gösterdiği şeye değsin.',geri('Yaprakları topladı.','Onları doldurdu.','onları = yaprakları'))],
 q('“Amcam eski kapıyı zımparaladı. Sonra onu maviye boyadı.” Burada “onu” neyi gösterir?',['kapıyı','amcamı','boyayı'],0,['Amcam boyayan kişi. Boyanan şey ne?','Boya sonra kullanılıyor. Mavi olan şey ne?'],'Evet: kapıyı maviye boyadı.')),
P(A2,'Giriş, gelişme, sonuç',[
 a('Misafirliği düşün. Kapıda selam verirsin, içeride oturup konuşursun, giderken vedalaşırsın. Paragrafın da böyle üç bölümü vardır.'),
 a('**Giriş** konuyu açar. **Gelişme** o konuyu genişletir. **Sonuç** toparlayıp bitirir.',par([('1','Bisiklet köyde işimi kolaylaştırıyor.',B2),('2','Fırına yürüyerek yarım saatte varıyordum.',B1),('3','Şimdi on dakikada gidip geliyorum.',B1),('4','Kısacası bana zaman kazandırıyor.',B3)],'sarı: giriş · mavi: gelişme · yeşil: sonuç')),
 a('Gelişmede ne olur? **Neden, örnek, ayrıntı** olur. “Çünkü, örneğin, ayrıca” sözleri çoğu zaman burada geçer.'),
 a('Sonuçta ne olur? Söylenenler **toparlanır**. “Kısacası, demek ki” sözleri çoğu zaman burada geçer.'),
 a('Bölümler eşit uzunlukta değildir. Giriş çoğu zaman bir iki cümledir, en uzun bölüm gelişmedir. Kısa bir parçada sonuç cümlesi hiç olmayabilir.')],
 q('“Örneğin ekmeği bez torbada saklarız.” cümlesi büyük ihtimalle paragrafın hangi bölümündedir?',['Giriş','Gelişme','Sonuç'],1,['Girişte konu yeni açılır. Örnek vermek için önce bir düşünce söylenmiş olmalı.','Sonuç toparlar. Bu cümle toparlamıyor, tek bir örnek gösteriyor.'],'Evet: örnekler, konuyu genişleten bölümde durur.'),
 [a('Misafirliğe dön. “Merhaba” giriştir. Oturup “Örneğin geçen gün…” diye anlattıkların gelişmedir. “Haydi, hoşça kal” sonuçtur.',tablo([['konu açılır','giriş'],['neden, örnek, ayrıntı','gelişme'],['toparlanır','sonuç']],w=(180,100)))],
 q('“Demek ki bayat ekmek çöp değildir.” cümlesi büyük ihtimalle paragrafın hangi bölümündedir?',['Giriş','Gelişme','Sonuç'],2,['Girişten önce söz yoktur. “Demek ki” ise söylenmiş şeylere dayanır.','Gelişme genişletir. Bu cümle söylenenleri tek düşüncede bitiriyor.'],'Evet: “demek ki” söylenenleri toparlıyor.')),
P(A2,'İlk cümle nasıl olur?',[
 a('İlk cümleden önce hiç söz yoktur. O yüzden ilk cümle **kimseye yaslanmadan** tek başına durabilmelidir.'),
 a('Sınaması şöyle: Odaya gir ve yalnız o cümleyi söyle. Karşındaki “Kim? Neyi? Niye?” diye şaşırıyorsa ilk cümle olamaz.'),
 a('Üç cümleyi deneyelim.',tablo([['Bu yüzden erken kalktık.','Niye? Olmaz.'],['Onlar da geldi.','Kimler? Olmaz.'],['Köyde kış uzun sürer.','Olur.']],w=(180,120))),
 b('Başında ya da içinde şunlar varsa çoğu zaman ilk cümle değildir:','bu, onlar, orada (geriye bakar)','çünkü, bu yüzden, böylece (nedene ya da sonuca bağlı)','oysa, ama, ise (karşısını arar)','örneğin, ayrıca, kısacası (önünü arar)'),
 a('Yine de sözcüğü görür görmez eleme. “Bu yıl kış erken geldi.” ilk cümle olabilir. Çünkü “bu yıl” takvimi gösterir.')],
 q('Hangisi bir paragrafın ilk cümlesi olabilir?',['Çünkü toprak geceden beri ıslaktı.','Onu da yanımıza aldık.','Kasabada pazar salı günü kurulur.'],2,['“Çünkü” bir nedeni söylüyor. Neyin nedeni? Önünde cümle istiyor.','“Onu” kimi ya da neyi gösteriyor? Önünde cümle istiyor.'],'Evet: önünde söz olmadan da anlaşılıyor.'),
 [a('Cümleyi bir merdiven say. Bazı basamaklar alttakine basar, bazısı yere basar. İlk cümle **yere** basandır.'),
  b('Sor ve bak:','“Çünkü toprak ıslaktı.” Ne oldu ki? Alt basamak eksik.','“Pazar salı günü kurulur.” Soru kalmadı, yere basıyor.')],
 q('Hangisi bir paragrafın ilk cümlesi olabilir?',['Halı dokumak sabır ister.','Böylece ipler düğümlenir.','Oysa desen bambaşkaydı.'],0,['“Böylece” bir işin sonucunu söylüyor. Hangi işin? Önünde cümle istiyor.','“Oysa” bir şeyin tersini söylüyor. Neyin? Önünde cümle istiyor.'],'Evet: konuyu açıyor, kimseye yaslanmıyor.')),
P(A3,'Akışı bozan cümle',[
 a('Paragrafı bir trene benzet. Vagonlar birbirine bağlı, hepsi aynı yere gider. Bazen araya **yabancı** bir vagon girer.'),
 a('Oku ve yabancıyı ara.',par([('I','Ninem tarhanayı yazın yapar.'),('II','Hamuru günlerce dinlendirir.'),('III','Çorbanın yanına turşu yakışır.'),('IV','Dinlenen hamuru bez üstünde kurutur.')])),
 b('Her cümleye kısa not yazalım.','I: tarhana yapma','II: hamuru dinlendirme','III: çorba ile turşu ?','IV: hamuru kurutma'),
 a('Ortak soru: Tarhana nasıl yapılır? I, II ve IV cevap veriyor. III ise nasıl **yendiğini** söylüyor. Buna **düşüncenin akışını bozan cümle** denir.'),
 b('Sağlamasını yap. III’ü çıkar, kalanı oku.','“Hamuru günlerce dinlendirir.”','“Dinlenen hamuru bez üstünde kurutur.”','Dinlendirir, dinlenen: bağ düzeldi.'),
 a('Bozan cümle yanlış bir şey söylemiyor olabilir. Turşu gerçekten yakışır. Yalnız **yeri** burası değil.')],
 q('Düşüncenin akışını bozan cümle hangisidir?',['II','III','IV'],1,['“Sonra” sözüyle temizliğin ikinci adımını söylüyor. Zincirin parçası.','“En son” sözüyle temizliği bitiriyor. Zincirin parçası.'],'Evet: manzarayı söylüyor, silme işini değil.',par([('I','Camı silmeden önce tozunu alırım.'),('II','Sonra ıslak bezle silerim.'),('III','Camdan deniz görünür.'),('IV','En son kuru bezle parlatırım.')])),
 [a('Bir yemek tarifi düşün. Herkes bir adım söylüyor. Biri kalkıp tabağın rengini anlatıyor. Adım söylemeyen odur.'),
  b('Camı sil tarifinde:','toz al: adım','ıslak bezle sil: adım','deniz görünür: adım değil','kuru bezle parlat: adım')],
 q('Düşüncenin akışını bozan cümle hangisidir?',['I','III','IV'],2,['Yuvanın kurulduğu yeri söylüyor. Yuva yapımını açan cümle bu.','Yuvanın içine ot konduğunu söylüyor. Yuva yapımının parçası.'],'Evet: göç yolunu söylüyor, yuvayı değil.',par([('I','Leylek yuvasını yüksek bir yere kurar.'),('II','Yuvayı kuru dallarla örer.'),('III','Dalların arasına ot yerleştirir.'),('IV','Leylekler göçerken uzun yol uçar.')]))),
P(A3,'Aynı sözcük seni kandırmasın',[
 a('Bozan cümle çoğu zaman saklanır. Ötekilerle **aynı sözcüğü** kullanır ki konuya ait görünsün.'),
 a('Burada “keçi” sözcüğüne dikkat et.',par([('I','Keçi, kayalıkta kolay kolay kaymaz.'),('II','Tırnağının altı yumuşaktır.'),('III','Keçi sütünden peynir yapılır.'),('IV','Bu yumuşak taban kayayı kavrar.')])),
 b('Sözcüğe değil, cevapladığı soruya bak: Keçi neden kaymaz?','I: kaymadığını söylüyor','II: nedeni, yumuşak taban','III: süt ve peynir, cevap değil','IV: tabanın ne yaptığı, cevap'),
 a('III’te “keçi” var ama bozuyor. IV’te “keçi” yok ama uyuyor. Demek ki **sözcük değil, soru** karar verir.'),
 a('“İse” ve “da” da kandırabilir. “Sütü **ise** çok besleyicidir.” deseydi sanki bağ varmış gibi dururdu. Yine kaymama sorusuna cevap değil.')],
 q('Düşüncenin akışını bozan cümle hangisidir?',['II','III','IV'],2,['Termosun içini anlatıyor. Çayın sıcak kalmasıyla ilgili.','Boşluğun ne işe yaradığını söylüyor. Çayın sıcak kalmasıyla ilgili.'],'Evet: çay geçiyor ama sıcak kalmayla ilgisi yok.',par([('I','Termos, çayı uzun süre sıcak tutar.'),('II','İçinde iç içe iki duvar vardır.'),('III','Aradaki boşluk ısının kaçmasını zorlaştırır.'),('IV','Çay ise en çok kahvaltıda içilir.')])),
 [a('Sınıfta herkes “Neden geç kaldın?” sorusuna cevap veriyor. Biri “Okul çok büyük.” diyor. Okul sözcüğü geçti ama soruya cevap olmadı.'),
  b('Her cümlenin önüne aynı soruyu koy: Çay nasıl sıcak kalır?','iki duvar: cevap','aradaki boşluk: cevap','kahvaltıda içilir: cevap değil')],
 q('Düşüncenin akışını bozan cümle hangisidir?',['II','III','IV'],0,['Işığı ölçen parçayı anlatıyor. Lambanın nasıl yandığıyla ilgili.','Lambanın nasıl açıldığını söylüyor. İlk cümlenin açıklaması.'],'Evet: boya, lambanın kendiliğinden yanmasını açıklamaz.',par([('I','Sokak lambası hava kararınca kendiliğinden yanar.'),('II','Lamba direkleri iki yılda bir boyanır.'),('III','Lambanın üstündeki küçük göz ışığı ölçer.'),('IV','Işık azalınca bu göz lambayı açar.')]))),
P(A3,'Paragrafı ikiye bölmek',[
 a('Bazen bir parçada iki ortak soru olur. O zaman parça **iki paragrafa** ayrılmalıdır. Bölünecek yeri bulalım.'),
 a('Notlarını yazarak oku.',par([('I','Köyümüzün fırını taştan yapılmıştır.'),('II','Kapağı demir, tabanı tuğladır.'),('III','Fırında her cuma ekmek pişirilir.'),('IV','Hamur, sabahın erken saatinde yoğrulur.')])),
 b('Notlar:','I: fırının yapısı','II: fırının yapısı','III: ekmek pişirme','IV: ekmek pişirme'),
 a('Not III’te değişti. İkinci paragraf, notun değiştiği **ilk** cümleyle başlar: III.'),
 a('Konu yine fırın. Ama bakılan **yön** değişti: önce neye benzediği, sonra içinde ne yapıldığı.'),
 a('Bunu akışı bozan cümleyle karıştırma. Bozan cümlede konu bir an gider, sonra **geri döner**.',vagon('AABA','akışı bozan: B geldi, sonra A’ya dönüldü')),
 a('Bölmede ise konu gider ve **dönmez**.',vagon('AABB','ikinci paragraf: ilk B’den başlar'))],
 q('Bu parça ikiye bölünürse ikinci paragraf hangi cümleyle başlar?',['II','III','IV'],1,['Kuyruğun rengi hâlâ kedinin görünüşü. Not değişmedi.','Bu da kedinin alışkanlığı. Ama alışkanlıklar bir cümle önce başladı.'],'Evet: görünüş bitti, alışkanlıklar başladı.',par([('I','Kedimizin tüyleri turuncudur.'),('II','Kuyruğunun ucu beyazdır.'),('III','Geceleri hep aynı minderde uyur.'),('IV','Sabahları evde ilk o uyanır.')])),
 [a('İki renk kalem al. Kedinin **görünüşünü** anlatan cümleyi maviyle, **yaptığını** anlatan cümleyi sarıyla boya.',vagon('AABB','mavi: görünüş · sarı: yaptıkları')),
  a('Renk hangi cümlede değişiyorsa çizgiyi onun önüne çek.')],
 q('Bu parça ikiye bölünürse ikinci paragraf hangi cümleyle başlar?',['III','V','IV'],2,['Direk hâlâ teknenin görünüşü. Not değişmedi.','Ağ toplamak balık işi. Ama balık işi bir cümle önce başladı.'],'Evet: teknenin görünüşü bitti, balık işi başladı.',par([('I','Teknemiz altı metre uzunluğundadır.'),('II','Yan tahtaları yeşildir.'),('III','Direği kısa ve kalındır.'),('IV','Balığa çoğunlukla gece çıkarız.'),('V','Ağları gün doğarken toplarız.')]))),
P(A3,'Bölümü açan cümleyi seç',[
 a('Bölmede sık düşülen bir tuzak var: yeni bölümün **örneğini** başlangıç sanmak.'),
 a('Oku.',par([('I','Eski okulumuz iki katlıydı.'),('II','Duvarları açık sarıydı.'),('III','Okulda herkes birbirine yardım ederdi.'),('IV','Büyükler küçüklerin çantasını taşırdı.'),('V','Sobayı sırayla yakardık.')])),
 b('Notlar:','I ve II: okulun görünüşü','III: yardımlaşma','IV: yardımlaşma örneği','V: yardımlaşma örneği'),
 a('Çanta taşımak ve soba yakmak birer örnek. Neyin örneği? “Yardım ederdi” sözünün. Demek ki bölümü açan cümle III.'),
 a('Şöyle düşün: IV ile başlasaydın III, görünüş bölümünde kalırdı. Oysa III’ün notu görünüş değil.'),
 a('“Böylece, bu yüzden, örneğin” ile başlayan cümle önündekine yaslanır. Bu yüzden çoğu zaman yeni paragraf başlatmaz.')],
 q('Bu parça ikiye bölünürse ikinci paragraf hangi cümleyle başlar?',['IV','III','V'],1,['Leylekler bir örnek. Neyin örneği? Onu söyleyen cümle bir önceki.','Ördekler ikinci örnek. Örneklerin bağlı olduğu cümleyi ara.'],'Evet: “kuşların uğrak yeri” bölümü açıyor, ötekiler örnek.',par([('I','Köyün göleti sığdır.'),('II','Dibi çakıl taşlarıyla kaplıdır.'),('III','Gölet, kuşların uğrak yeridir.'),('IV','İlkbaharda leylekler iner.'),('V','Kışın yaban ördekleri gelir.')])),
 [a('Bir dolap düşün. Üstünde “KUŞLAR” yazıyor, içinde leylek ve ördek duruyor. Bölüm, dolabın **etiketiyle** başlar, içindekilerle değil.'),
  b('Burada:','etiket: kuşların uğrak yeri','içindeki: leylekler','içindeki: ördekler')],
 q('Bu parça ikiye bölünürse ikinci paragraf hangi cümleyle başlar?',['II','IV','III'],2,['Başlık hâlâ giysinin parçası. Not değişmedi.','Bu, erken başlayan günün ayrıntısı. Onu duyuran cümle bir önceki.'],'Evet: giysi bitti, arıcının günü başladı.',par([('I','Arıcının giysisi baştan aşağı beyazdır.'),('II','Başlığının önünde ince bir tül vardır.'),('III','Arıcının günü erken başlar.'),('IV','Gün doğmadan kovanların yanına varır.')]))),
P(A3,'Boşluk doldurmak: iki yana bak',[
 a('Bir yapbozda eksik parça, hem solundakine hem sağındakine uymalıdır. Paragraftaki boşluk da böyledir.'),
 a('Şuna bak.',par(['Mutfağın tavanı damlıyordu.','----','Böylece içerisi kuru kaldı.'])),
 b('İki yanı ayrı ayrı oku.','Öncesi: tavan damlıyor (sorun)','Sonrası: böylece kuru kaldı (sonuç)','Arada ne olmalı? Sorunu çözen bir iş'),
 a('“Babam çatıdaki kırık kiremidi değiştirdi.” cümlesi iki yana da uyar.'),
 a('“Yerdeki kova da doldu.” cümlesi yalnız önceye uyar. Arkasından “Böylece içerisi kuru kaldı.” denemez. İşte tuzak budur.'),
 a('Bulduğun cümleyi yerine koy ve **üç cümleyi birlikte** oku. Takılmadan okunuyorsa doğrudur.')],
 q('Boşluğa hangi cümle gelmelidir?',['Bahçenin kapısı ahşaptı.','Dedem kuyudan su taşıdı.','Fideler iyice soldu.'],1,['Kapının ne kurulukla ne suyla ilgisi var. Sonrası “bu su” diyor.','Önceye uyuyor. Ama sonraki cümle “bu su” diyor. Hangi su?'],'Evet: “bu su”, dedemin taşıdığı su.',par(['Bahçe çok kurumuştu.','----','Bu su, fideleri canlandırdı.'])),
 [a('Sağdaki cümleyle başla. “**Bu su**” diyor. Demek ki hemen öncesinde bir sudan söz edilmiş olmalı.'),
  b('Seçenekleri sor: İçinde su var mı?','kapı: yok','su taşıdı: var','fideler soldu: yok')],
 q('Boşluğa hangi cümle gelmelidir?',['Hava da soğuktu.','Sokak uzun ve dardı.','Ninem bir fener yaktı.'],2,['Önceye uyuyor. Ama sonraki cümle “onun ışığı” diyor. Neyin ışığı?','Sokağı anlatıyor. Ama sonrasında bir ışık kaynağı gerekiyor.'],'Evet: “onun ışığı”, fenerin ışığı.',par(['Sokak karanlıktı.','----','Onun ışığıyla yolu bulduk.']))),
P(A3,'Boşluk en başta ya da en sondaysa',[
 a('Boşluk **en baştaysa** iki şart var. Cümle geriye bakmayacak ve arkadakilerin **hepsini** kapsayacak.'),
 a('Dene.',par(['----','Karınca kendinden ağır yükü taşır.','Minik bir filiz asfaltı deler.'])),
 b('Arkadakilerde ortak olan ne?','karınca: küçük ama güçlü','filiz: küçük ama güçlü','başa: “Küçük olan, güçsüz demek değildir.”'),
 a('“Karıncalar çok çalışkandır.” başa gelemez. Çünkü filizi dışarıda bırakır, **dar** kalır.'),
 a('Boşluk **en sondaysa** yeni konu açılmaz. Boşluktan hemen önceki söz ne istediğini söyler.',tablo([['çünkü ----','bir neden'],['ise ----','bir fark'],['demek ki ----','toparlama']],w=(130,130))),
 b('Birlikte: “Musa her gün iki sayfa okudu, yaz sonunda üç kitap bitirdi. Demek ki ----.”','“demek ki” toparlama istiyor','iki sayfa ile üç kitabı birleştir','az ama düzenli çalışmak çok iş bitirir')],
 q('Boşluğa hangi cümle gelmelidir?',['Eskiyen eşya yeni bir işe yarayabilir.','Kavanozlar çoğunlukla camdan yapılır.','Böylece evde epeyce yer açılmış olur.'],0,['Yalnız kavanozu anlatıyor, kazak ile sandalye dışarıda kaldı.','“Böylece” geriye bakıyor. En başta önünde cümle yok.'],'Evet: kazak, kavanoz ve sandalyeyi birden kapsıyor.',par(['----','Eski kazaktan yastık yüzü olur.','Boş kavanoz kalemliğe dönüşür.','Kırık sandalye saksı taşır.'])),
 [a('Büyük bir şemsiye düşün. Altında üç kişi var. Şemsiye üçünü de örtmeli, yalnız birini değil.'),
  b('Üçünün ortak yanı:','eski kazak: yeni iş','boş kavanoz: yeni iş','kırık sandalye: yeni iş')],
 q('Boşluğa hangi cümle gelmelidir?',['Oysa kertenkele kaplumbağadan hızlıdır.','Kaplumbağanın kabuğu serttir.','Hayvanlar kendini türlü yollarla korur.'],2,['“Oysa” önünde bir cümle ister. En başta önünde cümle yok.','Yalnız kaplumbağayı anlatıyor. Kertenkele ile balık dışarıda kaldı.'],'Evet: üç hayvanı da kapsayan geniş cümle bu.',par(['----','Kertenkele kuyruğunu bırakıp kaçar.','Kaplumbağa kabuğuna çekilir.','Kimi balıklar kumun içine gömülür.']))),
P(A3,'Bu cümle nereye girer?',[
 a('Bazen cümleyi verirler, yerini sorarlar. Yöntem: Cümledeki **geriye bakan sözcüğü** bul, neyi gösterdiğini ara.'),
 a('Verilen cümle: “Bu ses bütün köyü uyandırdı.” Numaralı yerlerden hangisine girer?',par(['Gece herkes uyuyordu. *(I)*','Birden büyük bir gürültü koptu. *(II)*','Pencerelerde ışıklar yandı. *(III)*'])),
 b('Adım adım:','“bu ses” hangi ses? Gürültü','gürültünün hemen arkası: II','sonrası: uyandılar, ışıklar yandı. Uyuyor.'),
 a('Yine iki yana baktık. Önünde gürültü var, arkasında uyanınca olanlar var.'),
 a('Aynı yöntem **önceki paragrafı** soran sorularda da işler. Paragraf “Bu güzelliğine karşın koya kimse gitmez.” diye başlıyor. Önceki paragraf neyi anlatmış? Koyun **güzelliğini**.')],
 q('“Onu hemen yuvasına koyduk.” cümlesi nereye girer?',['I','II','III'],1,['Orada henüz kuş yok. “Onu” kimi gösterecek?','Annesi gelmiş, iş bitmiş. Yuvaya koyma daha önce olmalı.'],'Evet: “onu”, bir önceki cümledeki yavru kuş.',par(['Ağacın altında yürüyorduk. *(I)*','Yerde minik bir yavru kuş gördük. *(II)*','Annesi çok geçmeden yanına kondu. *(III)*'])),
 [a('“Onu” sözcüğünden bir ok çiz. Ok bir **yavru kuşa** değmeli. Kuş hangi cümlede ortaya çıktı? Cümleni onun arkasına koy.',geri('Yavru kuş gördük.','Onu koyduk.','onu = yavru kuşu'))],
 q('“Bu koku hepimizi mutfağa çekti.” cümlesi nereye girer?',['III','II','I'],2,['Dilimler yenmiş. Kokuyla mutfağa gitmek daha önce olmalı.','Dilimler dağıtılmış, demek ki mutfağa çoktan gidilmiş.'],'Evet: “bu koku”, ekmeğin kokusu.',par(['Evden taze ekmek kokusu geldi. *(I)*','Ninem bize birer dilim verdi. *(II)*','Dilimleri bahçede yedik. *(III)*']))),
P(A3,'Karışık cümleleri sıraya koymak',[
 a('Cümleler karışık verilir, sen dizersin. Tahmin etme, üç adım izle.'),
 a('Cümleler bunlar.',par([('I','Ardından düğmeyi yerine dikti.'),('II','Annem önce iğneye iplik geçirdi.'),('III','Dikilen düğmeyi çekip denedi.')])),
 b('**1. adım:** Geriye bakan sözleri çiz.','I: __ardından__, bir işten sonra','II: geriye bakan söz yok','III: __dikilen__ düğme, önce dikilmiş'),
 a('**2. adım:** Geriye bakmayan cümle başa gelir. Burada II.'),
 b('**3. adım:** Ötekileri tutundukları cümleye bağla.','II: iplik geçirdi','I: ardından dikti','III: dikilen düğmeyi denedi','sıra: II → I → III'),
 a('Son iş: Yeni sırayla baştan oku. Bir yerde takılırsan orayı yeniden düşün.')],
 q('Cümlelerin doğru sırası hangisidir?',['II → I → III','II → III → I','I → II → III'],1,['Boya kurumadan vernik gelmiş. Ama önce boyanmış olması gerekir.','“Kuruyan boya” diyebilmek için önce boya sürülmeli.'],'Evet: zımparaladı, zımparalananı boyadı, kuruyan boyaya vernik sürdü.',par([('I','Kuruyan boyanın üstüne vernik sürdü.'),('II','Ablam masayı zımparaladı.'),('III','Zımparalanan masayı boyadı.')])),
 [a('Domino taşı gibi eşleştir. Bir cümlenin **sonu**, ötekinin **başına** değer.'),
  b('Bak:','… zımpara**ladı**','zımpara**lanan** masayı boya**dı**','kuruyan **boya**nın üstüne vernik')],
 q('Cümlelerin doğru sırası hangisidir?',['I → III → II','I → II → III','III → I → II'],0,['Çay demlenmeden bardağa doldurulmuş. “Demlenen” sözüne bak.','“Kaynayan suyu” diyebilmek için önce su kaynatılmalı.'],'Evet: kaynattı, kaynayanı döktü, demleneni doldurdu.',par([('I','Babam çaydanlıkta su kaynattı.'),('II','Demlenen çayı bardaklara doldurdu.'),('III','Kaynayan suyu kuru çayın üstüne döktü.')]))),
P(A3,'Uzun sıralamada kısa yol',[
 a('Dört beş cümleyi bir anda dizmek zordur. Önce **en emin olduğun ikiliyi** bul.'),
 a('Bak.',par([('I','Şekil alan kabı gölgede kurutur.'),('II','Çömlekçi önce çamuru yoğurur.'),('III','Kuruyan kabı fırına koyar.'),('IV','Yoğrulan çamura çarkta şekil verir.')])),
 b('İkilileri yakala.','yoğurur, yoğrulan: II → IV','şekil verir, şekil alan: IV → I','kurutur, kuruyan: I → III','birleştir: II → IV → I → III'),
 a('Şıklarda II’nin hemen arkasında IV yoksa o şıkkı ele. Çoğu zaman tek ikili bile şıkların yarısını götürür.'),
 a('“Baştan üçüncü cümle hangisi?” derlerse önce sırala, sonra say: II, IV, **I**.'),
 a('“Hangi iki cümle yer değiştirmeli?” derlerse sırayla oku. Bağın **koptuğu ilk yeri** bul, iki cümlenin yerini değiştir, yeniden oku.'),
 a('Bazen iki **ayrı** parçanın birer cümlesi karışmıştır. O zaman her parçada akışı bozan cümleyi bul, ikisini birbirinin yerine koy.')],
 q('Akışın düzelmesi için hangi iki cümle yer değiştirmelidir?',['I ve II','III ve IV','II ve III'],2,['Zarf gelmeden mektup okunamaz. İlk cümle yerinde kalmalı.','“Okuyunca” sözü okumadan sonra gelir. Son cümle yerinde.'],'Evet: önce zarf açılır, sonra içindeki okunur.',par([('I','Postacı kalın bir zarf getirdi.'),('II','İçindeki mektubu okuduk.'),('III','Zarfı makasla dikkatle açtık.'),('IV','Okuyunca hepimiz sevindik.')])),
 [a('İşi gerçekten yaptığını düşün. Zarfı aldın. Mektubu hemen okuyabilir misin? Hayır, önce zarfı açarsın. Takıldığın yer orası.')],
 q('Akışın düzelmesi için hangi iki cümle yer değiştirmelidir?',['III ve IV','I ve II','II ve III'],0,['Çukur kazılmadan içine fide konamaz. Baş taraf doğru.','“Bastırdığımız toprak” fideyi koymadan önce olamaz.'],'Evet: önce örtüp bastırırsın, sonra o toprağı sularsın.',par([('I','Fide için bir çukur kazdık.'),('II','Çukura fideyi yerleştirdik.'),('III','Bastırdığımız toprağı suladık.'),('IV','Üstünü toprakla örtüp bastırdık.')]))),
P(A4,'Öyküleme: olay akıyor',[
 a('Şimdi başka bir işe geçiyoruz. Yazar **nasıl** anlatıyor? Buna **anlatım biçimi** denir. Dört tane var, tek tek görelim.'),
 a('Arkadaşın “Dün ne oldu?” dedi. Sen başından geçeni anlatırsın.',par(['Kapı çaldı. Selma koşup açtı.','Karşısında dayısını gördü.','Sevinçle boynuna sarıldı.'])),
 b('Yapılan işleri sırayla sayalım.','çaldı','açtı','gördü','sarıldı'),
 a('Bir iş bitiyor, öteki başlıyor. Olay ilerliyor. Bu anlatıma **öyküleme** denir.'),
 a('Sınama sorusu: **“Sonra ne oldu?”** diye sorabiliyorsan ve metin cevap veriyorsa öyküleme vardır.')],
 q('Hangisinde öyküleme vardır?',['Cam genişti, beyaz perdesi inceydi.','Cam, kum eritilerek yapılır.','Uyandı, camı açtı, dışarı seslendi.'],2,['Kimse bir şey yapmıyor, camın görünüşü anlatılıyor.','Camın nasıl yapıldığı öğretiliyor. Yaşanan bir olay yok.'],'Evet: uyandı, açtı, seslendi. İşler sırayla akıyor.'),
 [a('Metni bir film gibi oynat. Kareler ilerliyor mu? Biri uyanıyor, sonra kalkıp camı açıyor… Film oynuyorsa öykülemedir.',S(66,*[R(20+i*98,10,84,40,B1)+T(62+i*98,35,t,14) for i,t in enumerate(['uyandı','açtı','seslendi'])],*[ok(105+i*98,30,116+i*98) for i in range(2)]))],
 q('Hangisinde öyküleme vardır?',['Fenere çıktı, lambayı yaktı, aşağı indi.','Fener, gemilere yol gösteren kuledir.','Fener bembeyazdı, tepesi sivri ve kırmızıydı.'],0,['Fenerin ne olduğu öğretiliyor. Yaşanan bir olay yok.','Fenerin görünüşü anlatılıyor. Kimse bir şey yapmıyor.'],'Evet: çıktı, yaktı, indi. Olay ilerliyor.')),
P(A4,'Betimleme: sözcüklerle resim',[
 a('Bu kez kimse bir şey yapmıyor. Oku ve gözünün önüne getir.',par(['Avlu küçük ve taşlıktı.','Köşede yaşlı bir dut ağacı duruyordu.','Duvarlar açık mavi, kapı alçaktı.'])),
 a('Gözünde bir **resim** oluştu. Yazar, görmediğin yeri sana gösterdi. Bu anlatıma **betimleme** denir.'),
 b('Resmi çizen sözleri bul.','avlu nasıl? küçük, taşlık','ağaç nasıl? yaşlı','duvar nasıl? açık mavi','kapı nasıl? alçak'),
 a('Bunlar “**Nasıl?**” sorusuna cevap verir: renk, biçim, büyüklük, ses, koku. Yalnız yer değil, bir **insan** da betimlenir: uzun boylu, kır saçlı…'),
 a('Ayırması için sor: Gözümde film mi oynuyor, resim mi duruyor?',film()),
 a('Tek bir niteleme sözü yetmez. “**Kırmızı** topu aldı, koştu, kaleye vurdu.” Kırmızı var ama olay akıyor: öyküleme.')],
 q('Hangisinde betimleme vardır?',['Sokağa çıktı, evi buldu, zile bastı.','Dar sokakta gri, eğri evler vardı.','Sokak, evlerin arasından geçen yoldur.'],1,['Üç iş art arda yapılıyor. Film oynuyor, resim durmuyor.','Sokağın ne olduğu öğretiliyor. Belli bir sokak gözünde canlanmıyor.'],'Evet: dar, gri, eğri. Gözünde bir resim duruyor.'),
 [a('Bir ressam olduğunu düşün. Cümleyi duyup hemen çizebiliyorsan betimlemedir. “Dar sokak, gri ve eğri evler…” Kalem kendiliğinden gider.')],
 q('Hangisinde betimleme vardır?',['Yaşlı kadının yüzü ince, saçları bembeyazdı.','Kadın kapıyı kilitledi, çantasını alıp sokağa çıktı.','Saç, vücudumuzu soğuktan korur.'],0,['Kilitledi, çıktı: işler art arda. Olay akıyor.','Saçın ne işe yaradığı öğretiliyor. Kimsenin görünüşü yok.'],'Evet: ince yüz, beyaz saç. Bir insanın resmi.')),
P(A4,'Açıklama: bilgi vermek',[
 a('Bir öğretmen tahtada bir şey anlatıyor. Amacı ne? **Öğretmek**.',par(['Baraj, akarsuyun önüne kurulan settir.','Arkasında su birikir.','Biriken su tarlaları sulamakta kullanılır.'])),
 a('Burada yaşanan bir olay yok. Belli bir yerin resmi de çizilmiyor. Bir konuda **bilgi** veriliyor. Bu anlatıma **açıklama** denir.'),
 a('Sınama sorusu: **“Bu nedir, nasıl olur, ne işe yarar?”** Metin buna cevap veriyorsa açıklamadır.'),
 b('Üç biçimi aynı konuda görelim: çay.','Çayı koydu, bardağı uzattı: öyküleme','Çay koyu kırmızı, bardak inceydi: betimleme','Çay, kurutulmuş yapraktan demlenir: açıklama'),
 a('Konu aynı kaldı. Değişen, yazarın **amacı**: olayı aktarmak, göstermek, öğretmek.')],
 q('Hangisinde açıklama vardır?',['Pas, demirin nemli havada bozulmasıyla oluşur.','Paslı kapı gıcırdadı, uyuyan kedi korkup kaçtı.','Kapının üstü kızıl pas lekeleriyle doluydu.'],0,['Gıcırdadı, kaçtı: olay akıyor. Bir şey öğretilmiyor.','Kapının görünüşü anlatılıyor. Pasın ne olduğu öğretilmiyor.'],'Evet: pasın nasıl oluştuğunu öğretiyor.'),
 [a('Cümleyi bir ders kitabına koymayı dene. “Pas, nemli havada oluşur.” oraya yakışır. “Kedi kaçtı.” ders kitabına yakışmaz.')],
 q('Hangisinde açıklama vardır?',['Gölün üstünde bembeyaz, ince bir sis duruyordu.','Sise bakıp geri döndük.','Sis, havadaki minik su damlalarından oluşur.'],2,['Gölün görünüşü anlatılıyor. Gözünde resim duruyor.','Baktık, döndük: yaşanan bir olay anlatılıyor.'],'Evet: sisin ne olduğunu öğretiyor.')),
P(A4,'Tartışma: karşı çıkıp savunmak',[
 a('Bir de şu var: Yazar bir görüşü beğenmez, karşısına kendi görüşünü koyar.',par([('1','Bazıları kütüphanelere artık gerek olmadığını söylüyor.'),('2','Bu görüşe katılmıyorum.'),('3','Çünkü evde sessiz bir köşe bulamayan çok öğrenci var.')])),
 b('Üç parçayı ayır.','1: başkasının görüşü','2: karşı çıkış','3: yazarın dayanağı, yani nedeni'),
 a('Bu anlatıma **tartışma** denir. Kavga demek değildir. Bir düşünceyi **savunup** okuru inandırmaya çalışmaktır.'),
 a('İzleri şunlardır: “bazıları… sanır, söyler”, “oysa”, “katılmıyorum”, “bence”, “bu doğru değil”.'),
 a('Kişilerin ağız dalaşı ise tartışma biçimi değildir. “Ali ‘Ben haklıyım!’ dedi, kapıyı çarptı.” Burada yaşanan bir **olay** anlatılıyor: öyküleme.'),
 a('Dört biçim, dört soru:',tablo([['öyküleme','Sonra ne oldu?'],['betimleme','Nasıl görünüyor?'],['açıklama','Nedir, nasıl olur?'],['tartışma','Hangi görüş doğru?']],w=(120,170)))],
 q('Hangisinde tartışma vardır?',['Defterini açtı, tarihi yazdı, düşündü.','Defter, yazı yazmak için bir araya getirilmiş kâğıtlardır.','Defter tutmak eskidi diyorlar. Bence yanılıyorlar.'],2,['Açtı, yazdı, düşündü: olay akıyor.','Defterin ne işe yaradığı söyleniyor. Karşı çıkılan bir görüş yok.'],'Evet: bir görüş var, yazar ona karşı çıkıyor.'),
 [a('İki konuşma balonu ara. Birinde başkasının dediği, ötekinde yazarın “hayır”ı olmalı.',S(74,R(8,8,142,40,B2,14),T(79,33,'Defter eskidi.',14),R(170,8,142,40,B3,14),T(241,33,'Bence hayır!',14),T(79,66,'başkaları',13),T(241,66,'yazar',13)))],
 q('Hangisinde tartışma vardır?',['Kışın yürüyüş yapılmaz sanılır. Bu doğru değildir.','Karlı yol bembeyaz ve sessizdi.','Botlarını giydi, karlı yolda yürüdü, köprüde durdu.'],0,['Yolun görünüşü anlatılıyor. Karşı çıkılan görüş yok.','Giydi, yürüdü, durdu: olay akıyor. Karşı çıkılan görüş yok.'],'Evet: sanılanı söyleyip “doğru değil” diyor.')),
P(A4,'Hangisi ağır basıyor?',[
 a('Bir parçada iki biçim birlikte bulunabilir. Soru “**ağır basan**”ı sorarsa **en çok yer tutanı** söylersin.'),
 b('Birlikte: “Yokuşu çıktı, çeşmeden su içti, taş köprüyü geçti.”','yapılan işler: çıktı, içti, geçti','görünüş: yalnız “taş”','üçe bir: öyküleme ağır basar'),
 a('Soru “**hangilerinden yararlanılmıştır**” derse az yer tutanı da sayarsın. Orada iki biçim birden doğru olabilir.'),
 b('Birlikte: “Deniz koyu mavi, kayalar sivriydi. Orhan ipi çözdü, kayığa atladı.”','koyu mavi, sivri: betimleme','çözdü, atladı: öyküleme','ikisinden de yararlanılmış'),
 a('Anlatanı da sorabilirler. “Çıktı**m**, içti**m**” diyen kişi olayın **içindedir**. “Çıktı, içti” diyen, başkasını **dışarıdan** anlatır.',tablo([['Kapıyı açtım.','olayın içinde'],['Kapıyı açtı.','dışarıdan anlatıyor']],w=(130,160)))],
 q('Bu parçada hangi anlatım biçimi ağır basar?',['betimleme','öyküleme','açıklama'],1,['“Yeşil tepe” bir görünüş sözü ama tek. Yapılan işleri say.','Bir konu öğretilmiyor. Zeynep’in başından geçenler anlatılıyor.'],'Evet: itti, asıldı, bağladı, tırmandı. Olay akıyor.',par(['Zeynep kayığı itti, küreklere asıldı.','Karşı kıyıya varınca ipi bağladı.','Sonra yeşil tepeye tırmandı.'])),
 [a('Kâğıdın ortasına çizgi çek. Bir yana **yapılan işleri**, öbür yana **görünüş sözlerini** yaz. Hangi sütun uzunsa o ağır basar.',tablo([['itti','yeşil'],['asıldı',''],['bağladı',''],['tırmandı','']],['iş','görünüş'],w=(120,120)))],
 q('Bu parçada hangi anlatım biçimi ağır basar?',['öyküleme','tartışma','betimleme'],2,['Kayığın geçmesi tek bir iş. Görünüş anlatan sözleri say.','Karşı çıkılan bir görüş yok.'],'Evet: yeşil, uzun, ince, beyaz. Resim ağır basıyor.',par(['Göl koyu yeşildi. Kıyısında uzun sazlar vardı.','Suyun üstünde ince, beyaz bir sis duruyordu.','Uzaktan bir kayık geçti.']))),
P(A4,'Düşünceyi açmak: tanım ve örnek',[
 a('Bir düşünce söyledin, karşındaki “Yani?” dedi. Düşünceni açman gerekir. Açmanın yollarına **düşünceyi geliştirme yolları** denir.'),
 a('**Tanımlama**, bir şeyin **ne olduğunu** söylemektir: “Kavşak, yolların kesiştiği yerdir.” Bu cümle “Kavşak nedir?” sorusuna cevap verir.'),
 a('**Örneklendirme**, geniş bir sözden sonra içinden birkaçını göstermektir: “Bazı sebzeler çiğ yenir. Havuç ve salatalık böyledir.”'),
 a('Burada “örneğin” yazmıyor. Yine de örnek var: “bazı sebzeler”in içinden ikisi gösterilmiş.',S(78,R(20,6,280,64,B1,12),T(160,24,'bazı sebzeler',14),R(60,34,90,28,B2),T(105,53,'havuç',14),R(170,34,90,28,B2),T(215,53,'salatalık',14))),
 a('Tanımı özellikle karıştırma. “Havuç turuncudur.” yalnız **bir özelliğini** söyler. “Havuç nedir?” sorusuna yetmez.'),
 b('Birlikte sınayalım: “Pusula cebe sığar.”','Soru: Pusula nedir?','Cevap: Cebe sığar. Yetmedi, bıçak da sığar.','Tanım değil, özellik.')],
 q('Hangisi tanımdır?',['Rende çok keskindir.','Rende, yiyecekleri ince ince ufalamaya yarayan araçtır.','Rendeyi dün akşam yemekten sonra ben yıkadım.'],1,['Bu bir özellik. Bıçak da keskin. Rende nedir?','Bu yaşanmış bir iş. Rendenin ne olduğunu söylemiyor.'],'Evet: “Rende nedir?” sorusunu tam cevaplıyor.'),
 [a('Rendeyi hiç görmemiş birine anlat. “Keskindir.” dersen gözünde canlanmaz. “Yiyecekleri ufalamaya yarayan araçtır.” dersen artık bilir. Tanım budur.')],
 q('Hangisi tanımdır?',['Harman, ekinin sapından ayrıldığı yerdir.','Harman bu yıl yağmur yüzünden geç kuruldu.','Harman çok tozlu olur.'],0,['Ne zaman kurulduğunu söylüyor. Harman nedir?','Bu bir özellik. Yol da tozlu olur. Harman nedir?'],'Evet: “Harman nedir?” sorusunu cevaplıyor.')),
P(A4,'Karşılaştırma ve benzetme',[
 a('İki çocuğu sırt sırta verip boylarına bakarsın. İki şeyi yan yana koyup **farkını ya da benzerliğini** göstermeye **karşılaştırma** denir.'),
 a('“Bakır tencere çabuk ısınır, toprak tencere **ise** geç.” İki tencereye de aynı ölçüyle bakıldı: ısınma hızı.',tablo([['bakır','çabuk'],['toprak','geç']],['tencere','ısınması'],w=(120,120))),
 a('Karşılaştırmanın izleri: **ise, daha, en, -den çok, -den az**.'),
 a('**Benzetme** başka bir iştir. Bir şeyi daha iyi anlatmak için onu başka bir şeye benzetirsin: “Göl **ayna gibi** parlıyordu.” İzleri: gibi, sanki, âdeta.'),
 a('Fark şu: Tencerelerin ikisi de gerçekten anlatılıyor. Aynayı ise kimse anlatmıyor. O yalnız gölü **canlandırmak** için geldi.'),
 a('Her “gibi” benzetme değildir. “Elma, armut **gibi** meyveler aldım.” Burada kimse kimseye benzetilmiyor, örnek sayılıyor.')],
 q('“Dedemin elleri ağaç kabuğu gibi sertti.” cümlesinde hangi yol vardır?',['tanımlama','karşılaştırma','benzetme'],2,['Elin ne olduğu söylenmiyor.','İki ayrı şeyin farkı anlatılmıyor. Ağaç kabuğu yalnız elleri canlandırmak için geldi.'],'Evet: eller, ağaç kabuğuna benzetildi.'),
 [b('Kendine şunu sor: İkinci şey gerçekten orada mı?','tencereler: ikisi de orada, karşılaştırma','ayna: ortada ayna yok, benzetme','ağaç kabuğu: ortada ağaç yok')],
 q('“Yaylada gece serin, ovada ise sıcaktır.” cümlesinde hangi yol vardır?',['karşılaştırma','benzetme','tanımlama'],0,['Yayla başka bir şeye benzetilmiyor. İki yer de gerçekten anlatılıyor.','Yaylanın ne olduğu söylenmiyor. İki yer yan yana konmuş.'],'Evet: yayla ile ova aynı ölçüyle yan yana kondu.')),
P(A4,'Tanık gösterme ve sayısal veri',[
 a('Sözün inandırıcı olsun istiyorsun. Konuyu **bilen birinin sözünü** aktarırsın. Buna **tanık gösterme** denir.',par(['Hamur aceleye gelmez.','Kırk yıllık fırıncı Rıza Usta, “Hamuru bekleyen doyar.” der.'])),
 b('İki şart arayalım.','Kişi konuyu biliyor mu? Kırk yıllık fırıncı: evet','Söz, yazarı destekliyor mu? Bekle diyor: evet','ikisi de var: tanık gösterme'),
 a('Her tırnak tanık değildir. “Kardeşim ‘Acıktım.’ dedi.” Bu yalnız bir **konuşma**. Kimsenin düşüncesini desteklemiyor.'),
 a('İkinci yol **sayısal veri**: düşünceyi sayıyla, ölçüyle desteklemek. “Köy boşalıyor. **120 evin 45’i** kapalı.”'),
 a('“Çoğu, birçok, bazı” sözleri sayı değildir. Kaç tane olduğunu söylemez.'),
 a('Altı yolun hepsi:',tablo([['tanımlama','Nedir?'],['örneklendirme','Hangileri gibi?'],['karşılaştırma','Farkı ne?'],['benzetme','Neye benziyor?'],['tanık gösterme','Bilen ne demiş?'],['sayısal veri','Kaç, ne kadar?']],w=(140,150)))],
 q('Hangisinde tanık gösterme vardır?',['Satıcı, önünden geçenlere “Son iki kilo kaldı!” diye bağırdı.','Orman mühendisi Nermin Hanım, “Kuru ot çabuk tutuşur.” der.','Kardeşim “Ben de geleyim.” dedi.'],1,['Satıcı mal satmaya çalışıyor. Bir düşünceyi desteklemiyor.','Bu günlük bir konuşma. Kardeş, bir konunun uzmanı olarak konuşmuyor.'],'Evet: konuyu bilen birinin sözü aktarılmış.'),
 [a('Mahkemeyi düşün. Hâkim, olayı **gören ve bilen** birini dinler. Yoldan geçen herkesi değil. Yazıda da tanık, konuyu bilendir.'),
  a('Orman hakkında kimin sözü değerlidir? Orman mühendisinin.')],
 q('Hangisinde tanık gösterme vardır?',['Ablam “Kapıyı kapat!” dedi.','Bahçedeki çocuk, annesine “Benim kırmızı topum nerede?” diye sordu.','Yılların balıkçısı Cemal Kaptan, “Deniz şaka kaldırmaz.” der.'],2,['Bu günlük bir konuşma. Bir düşünceyi desteklemiyor.','Bu bir soru. Konuyu bilen birinin görüşü değil.'],'Evet: denizi bilen birinin sözü.')),
P(A5,'Paragrafın planını çıkarmak',[
 a('Bazı sorular paragrafın **planını** sorar. O zaman cümlenin konusuna değil, **yaptığı işe** bakarsın.'),
 a('Oku.',par([('1','Bayat ekmeğin işe yaramadığı sanılır.'),('2','Oysa ondan köfte de olur, çorba da.'),('3','Çünkü kuru ekmek suyu kolayca çeker.'),('4','Siz de bayat ekmeği bir torbada biriktirin.')])),
 b('Her cümlenin işini yaz.','1: sanılan şey (“sanılır”)','2: yanlış olduğu (“oysa”)','3: nedeni (“çünkü”)','4: okura öneri (“siz de biriktirin”)'),
 a('**Öneri**, okura “şöyle yap” demektir.'),
 a('Sık görülen başka planlar da var.',tablo([['düşünce','örnekler','sonuç'],['neden','sonuç','yeni sonuç'],['1. şey','2. şey','aradaki fark']],w=(96,96,110))),
 b('Birinci satırı görelim.','Kimi işler iki kişi ister: düşünce','Çarşaf katlamak, testere çekmek: örnekler','Demek ki yardım istemek ayıp değil: sonuç'),
 a('Planı sorulan parçada **sıra** da önemlidir. Aynı işler var ama sıra farklıysa o şık uymaz.')],
 q('“Siz de pencereyi her sabah biraz açın.” cümlesi paragrafta hangi işi yapar?',['neden söyler','öneri verir','örnek gösterir'],1,['Bir şeyin niye olduğunu söylemiyor. Okurdan bir şey istiyor.','Geniş bir sözün içinden birini göstermiyor. Okurdan bir şey istiyor.'],'Evet: okura ne yapacağını söylüyor.'),
 [a('Cümleyi evdekilere söylediğini düşün. “Siz de pencereyi açın.” Kalkıp açarlar. Birini **harekete geçiren** cümle öneridir.')],
 q('“Çünkü sıcak hava yukarıda toplanır.” cümlesi paragrafta hangi işi yapar?',['neden söyler','sonucu toparlar','öneri verir'],0,['Toparlayan söz “demek ki” olurdu. Burada “çünkü” var.','Okurdan bir şey istemiyor. “Niye?” sorusunu cevaplıyor.'],'Evet: “çünkü” bir nedeni duyurur.')),
P(A5,'Soruya nereden başlarım?',[
 a('Parça uzunsa önce **soruyu** oku. Ne aradığını bilirsen parçayı bir kez okumak çoğu zaman yeter.'),
 a('Kökte **olumsuz söz** var mı, bak: “başvurulma**mış**tır, söylene**mez**, yok**tur**, değil**dir**.” Varsa altını çiz. O zaman parçada **olmayanı** ararsın.'),
 a('Sonra kökün istediği işi seç.',tablo([['akışı bozan','ortak soruyu bul'],['ikinci paragraf','notun değiştiği yer'],['boşluk','iki yana bak'],['sıralama','geriye bakanı çiz'],['anlatım biçimi','film mi, resim mi?'],['planı, kuruluşu','cümlenin işini yaz']],w=(130,170))),
 a('“I ve II, yalnız III” gibi şıklar varsa her yargıya **ayrı ayrı** bak. Yanına artı ya da eksi koy, sonra şıkkı seç.'),
 b('Deneyelim. Kök: “Hangisine başvurulmamıştır?”','olumsuz sözü çiz: __başvurulmamıştır__','dört şıkkı parçada tek tek ara','bulduğunun yanına artı koy','artısı olmayan şık cevaptır')],
 q('“Bu parçada hangisine başvurulmamıştır?” diyen soruda ne ararsın?',['parçada olmayan yolu','parçada en çok geçen yolu','ilk cümledeki yolu'],0,['“Başvurulmamıştır” olumsuz. En çok geçen yol, başvurulmuş demektir.','İlk cümlede geçen yol da başvurulmuş demektir. Kök olumsuz.'],'Evet: öbürleri parçada var, cevap olmayandır.'),
 [a('Yoklama alan öğretmeni düşün. “Kim **gelmedi**?” diye soruyor. Gelenlere tek tek artı koyarsın. Artısı olmayan ad cevaptır.')],
 q('“Bu parçayla ilgili hangisi söylenemez?” diyen soruda ne ararsın?',['parçaya uyan yargıyı','en uzun yargıyı','parçaya uymayan yargıyı'],2,['“Söylenemez” olumsuz. Uyan yargılar söylenebilir.','Uzunluk bir şey göstermez. Yargıyı parçayla karşılaştır.'],'Evet: üçü uyar, uymayanı seçersin.')),
P(A5,'Hepsi birlikte: tek parça, dört iş',[
 a('Şimdi öğrendiklerimizi tek parçada kullanalım. Yavaşça oku.',par([('I','Bazıları balkonda sebze yetişmez der.'),('II','Ben buna katılmıyorum.'),('III','Geçen yıl üç saksıdan kırk domates topladım.'),('IV','Balkonumuz caddeye bakar.'),('V','Domates, çoğu kişinin sandığından az yer ister.'),('VI','Demek ki küçük bir yer de bostan olabilir.')])),
 b('**Notlar.** Ortak soru: Balkonda sebze olur mu?','I ve II: görüş ve karşı çıkış','III: üç saksı, kırk domates','IV: caddeye bakıyor ?','V: az yer ister · VI: toparlama'),
 b('**Akışı bozan hangisi?**','IV, sebzeyle ilgili değil','çıkar: “kırk domates” ile “az yer ister” yan yana','bağ düzeldi, cevap IV'),
 b('**Anlatım biçimi ne?**','“bazıları… der”: başkasının görüşü','“katılmıyorum”: karşı çıkış','tartışma'),
 b('**Hangi yol kullanılmış?**','üç saksı, kırk domates: sayı var','bilen birinin sözü yok: tanık yok','sayısal veri'),
 a('**Sonuç cümlesi** de belli: “Demek ki” ile başlayan VI. Tek parçadan dört ayrı soru çözdün.')],
 q('Bu parçayla ilgili hangisi söylenemez?',['Bir görüşe karşı çıkılmıştır.','Tanık gösterilmiştir.','IV. cümle akışı bozar.'],1,['“Bence yanılıyorlar” sözüne bak. Bu söylenebilir.','Balık tutmanın eski saatlerle ilgisi var mı? Bu söylenebilir.'],'Evet: konuyu bilen birinin sözü aktarılmamış.',par([('I','Kimileri eski saatler işe yaramaz der.'),('II','Bence yanılıyorlar.'),('III','Dedemin saati elli yıldır çalışıyor.'),('IV','Dedem balık tutmayı da sever.'),('V','Demek ki iyi bakılan eşya kolay eskimez.')])),
 [b('Üç yargıyı tek tek denetle.','karşı çıkış: “yanılıyorlar” var, artı','bozan cümle: IV balık tutma, artı','uzman sözü: tırnak bile yok, eksi'),
  a('Kök “söylenemez” dediği için eksi koyduğunu seçersin.')],
 q('Bu parçayla ilgili hangisi söylenemez?',['Tanımlama yapılmıştır.','Örnek verilmiştir.','Bir görüşe karşı çıkılmıştır.'],2,['“Kiler nedir?” diye sor. İlk cümle cevap veriyor.','“Sözgelimi” sözüne bak. Bu söylenebilir.'],'Evet: “katılmıyorum, sanılır” gibi bir karşı çıkış yok.',par([('I','Kiler, yiyeceklerin saklandığı serin odadır.'),('II','Orada yiyecekler uzun süre bozulmadan kalır.'),('III','Sözgelimi patates kış boyunca dayanır.'),('IV','Kısacası kiler, evin kış hazırlığıdır.')]))),
]
def _bag(x):
    # boşluk çizgisi satır sonunda bölünmesin
    if isinstance(x,str):return x.replace('----','-\u2060-\u2060-\u2060-')
    if isinstance(x,list):return [_bag(y) for y in x]
    if isinstance(x,dict):return {k:v if k=='sekil' else _bag(v) for k,v in x.items()}
    return x
parca=_bag(parca)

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
X1,X2,X3,X4='Din, birey ve toplum','Beş temel değer','Hz. Yusuf','Asr suresi ve sınav'
parca=[
P(X1,'Din nedir?',[
 a('İnsan çok eskiden beri aynı soruları sorar: Ben neden varım? Doğru olan ne? Ölünce ne olacak?'),
 a('Din bu sorulara cevap verir. İslam’a göre dinin kaynağı **Allah’tır**.'),
 b('Tanımı üç soruyla kuralım.','Kimden? Allah’tan','Kiminle? Peygamberler aracılığıyla','Kime? Akıl sahibi insanlara','Ne için? İyiye ve doğruya yöneltmek için'),
 a('**Peygamber**, Allah’ın mesajını insanlara ulaştırmak için seçtiği kişidir. Dinin kurallarını kendisi uydurmaz, **ulaştırır**.'),
 a('Yolu şöyle çizebiliriz.',akis(('Allah',B1,'kaynak'),('Peygamber',B2,'ulaştıran'),('Akıl sahibi insan',B3,'seçip uygulayan'))),
 a('Son kutuya dikkat et. İnsan inanıp inanmamayı **kendi isteğiyle** seçer. İslam’a göre dinde zorlama yoktur.')],
 Q('Tanıma göre peygamberin görevi nedir?','Mesajı insanlara ulaştırmak',('Dinin kurallarını kendisi belirlemek','Kaynak peygamber değil, Allah’tır.'),('İnsanları inanmaya zorlamak','Dinde zorlama yoktur, insan kendi seçer.'),'Evet: peygamber ulaştırandır.'),
 [a('Bir mektup düşün. Yazanı var, getireni var, okuyanı var. Dinde yazan Allah, getiren peygamber, okuyan insandır.')],
 Q('“Din, akıl sahibi insanlara seslenir.” Bu cümleden ne anlarız?','Düşünüp seçebilen kişi sorumludur.',('Din yalnız bilim insanları içindir.','Akıl sahibi olmak bilim insanı olmak demek değildir.'),('Düşünmeden uymak yeterlidir.','Akla seslenmek, düşünmeyi ister.'),'Evet: sorumluluk akılla birlikte gelir.')),
P(X1,'Din bireye ne katar?',[
 a('**Birey**, tek bir kişi demektir. Sen bir bireysin.'),
 a('Şenay’ın sevdiği biri hastalandı. Dua etti, içi biraz rahatladı. Kimse görmedi ama **içinde** bir şey değişti.'),
 a('Dinin bireye kattıkları böyle, kişinin iç dünyasındadır.',dal('Bireye katkı',('Anlam','neden yaşadığını düşünür',B1),('Ümit','zorlukta yılmaz',B2),('Sorumluluk','görülmese de doğruyu yapar',B3))),
 a('**Sorumluluk** şu demek: Kimse bakmazken de yanlış yapmamak. Müslüman, Allah’ın kendisini gördüğüne inanır.'),
 b('Birlikte: Boş sınıfta yerde para bulan Alp, öğretmenine verdi.','gören var mı? yok','neden verdi? içinden gelen sorumluluk','bu etki: bireysel'),
 a('Dua etmek, çalışmayı bırakmak değildir. İslam’da önce elinden geleni yapmak, sonra Allah’a güvenmek öğütlenir. Buna **tevekkül** denir.')],
 Q('Hangisi dinin **bireysel** katkısıdır?','Kişinin zor günde ümidini koruması',('Mahallenin birlikte iftar yapması','Burada birçok insan ve aralarındaki ilişki var.'),('Komşuların yardımlaşması','Bu, insanlar arasındadır.'),'Evet: ümit, kişinin içindedir.'),
 [a('Bir fener düşün. Karanlıkta yürüyen kişinin elinde, onun önünü aydınlatıyor. Din de Müslüman için tek başınayken böyle bir fenerdir.')],
 Q('“Elinden geleni yapıp sonucu Allah’a bırakmak” hangi sözcükle anlatılır?','Tevekkül',('Tembellik','Tembel kişi elinden geleni yapmaz.'),('Kıssa','Kıssa, Kur’an’da anlatılan ders verici olaydır.'),'Evet: önce çalışmak, sonra güvenmek.')),
P(X1,'Din topluma ne katar?',[
 a('**Toplum**, birlikte yaşayan insanların bütünüdür. Mahalle, köy, ülke birer toplumdur.'),
 a('Bayram sabahını düşün. Küsler barışır, çocuklar kapı kapı dolaşır, yaşlılar ziyaret edilir. Değişen şey, insanların **arasıdır**.'),
 a('Din; yardımlaşmayı, adaleti, hakka saygıyı öğütler. Bunlar toplumu bir arada tutar.'),
 a('Bireysel ile toplumsalı ayıralım.',tablo([['iç huzuru','dayanışma'],['ümit','adalet'],['hayata anlam','birlik ve barış']],['Birey','Toplum'])),
 b('Ayırmak için tek soru yeter: **Değişiklik nerede?**','kişinin içinde → bireysel','insanların arasında → toplumsal'),
 a('Bazı olaylarda ikisi **birlikte** bulunur. İftara giden Merve hem arkadaş edindi hem içi huzur doldu.')],
 Q('“Bayramda küs iki aile barıştı.” Bu hangi etkidir?','Toplumsal etki',('Bireysel etki','Barışmak için en az iki taraf gerekir. Değişiklik aralarında.'),('Etkisi yoktur.','Küslük bitmiş, ilişki değişmiş.'),'Evet: değişiklik insanların arasında.'),
 [a('Tek tuğla düşün: birey. Tuğlaları tutan harç: yardımlaşma, adalet, güven. Harç olmadan duvar olmaz.')],
 Q('“Namazdan sonra kendini dingin hissetti.” Bu hangi etkidir?','Bireysel etki',('Toplumsal etki','Başkalarıyla ilişkisinde bir değişiklik anlatılmıyor.'),('Hem bireysel hem toplumsal','Cümlede yalnız kişinin iç dünyası var.'),'Evet: dinginlik kişinin içindedir.')),
P(X2,'Din neyi korur?',[
 a('Evindeki kapı kilidi neyi korur? Eşyanı. Emniyet kemeri neyi korur? Canını. Her kuralın **koruduğu** bir şey vardır.'),
 a('Dinin emir ve yasakları da öyle. İslam bilginleri bunların beş temel değeri koruduğunu söyler.'),
 a('Bunlara dinin **temel gayeleri** denir. Gaye, amaç demektir.',tablo([['Can','yaşamak, sağlık'],['Nesil','aile, çocuklar'],['Akıl','düşünmek'],['Mal','para, eşya, kazanç'],['Din','inanç, ibadet']],['Değer','Neyi anlatır?'],(100,180))),
 b('Bir kural verildiğinde şunu sor.','Bu yapılmasa ne zarar görür?','hayat mı? → can','para mı? → mal','düşünmek mi? → akıl'),
 a('Bu beş değer yalnız Müslümanlar için değil, **bütün insanlar** için önemlidir.')],
 Q('Hangisi dinin beş temel gayesinden biridir?','Neslin korunması',('Şöhretin korunması','Ünlü olmak bu beş değer arasında yok.'),('Ticaretin korunması','Ticaret mal ile ilgilidir ama gayenin adı bu değil.'),'Evet: nesil, aile ve çocukları anlatır.'),
 [a('Elini aç, beş parmağına birer ad ver: can, nesil, akıl, mal, din. Beşini sayınca yumruğunu kapat. Hepsi bir arada durmalı.')],
 Q('Beş temel gaye sayılırken **can, akıl, mal, din** dendi. Hangisi eksik?','Nesil',('Sabır','Sabır güzel bir değer ama bu beşliden değil.'),('Zaman','Zaman, Asr suresinde öne çıkar.'),'Evet: can, nesil, akıl, mal, din.')),
P(X2,'Can ve akıl',[
 a('**Can**, yaşama hakkıdır. İslam’a göre her insanın canı dokunulmazdır.'),
 a('Kur’an’da bir insanı haksız yere öldürmenin bütün insanları öldürmek gibi, bir hayatı kurtarmanın da bütün insanları kurtarmak gibi olduğu anlatılır.'),
 a('Canı korumak yalnız öldürmemek değildir. Kemer takmak, hastayı doktora götürmek, temiz beslenmek de buna girer.'),
 a('**Akıl**, düşünüp doğruyu yanlıştan ayırma yeteneğidir. İslam, aklı bozan alkol ve uyuşturucuyu yasaklar.'),
 a('Okumak, öğrenmek ve düşünmek de aklı korumanın yoludur. Akıl kullanıldıkça gelişir.'),
 a('Yan yana görelim.',tablo([['kan bağışı','kitap okumak'],['trafik kuralı','alkolden uzak durmak'],['aşı, tedavi','batıl inanca kapılmamak']],['Can','Akıl'])),
 a('**Batıl inanç**, dinde ve bilimde yeri olmayan, akla uymayan inançtır. Örneğin nazar için at nalı asmak.'),
 b('Uyuşturucu ikisine de zarar verir. Soruda hangisi istenir?','düşünmeyi, iradeyi bozması → akıl','“öncelikle” denirse → akıl')],
 Q('“Hasta komşusuna ambulans çağırdı.” Hangi değer korunuyor?','Can',('Akıl','Düşünmeye zarar veren bir şey anlatılmıyor.'),('Mal','Eşya ya da para söz konusu değil.'),'Evet: bir hayat korunuyor.'),
 [a('Can bir lambaysa akıl onun ışığıdır. Lamba kırılırsa ışık da söner. Lamba dururken ışığı karartan şey ise alkol gibi maddelerdir.')],
 Q('“Alkolden uzak durmak” öncelikle hangi değeri korur?','Akıl',('Nesil','Aile de etkilenir ama öncelikle bozulan, düşünme yeteneğidir.'),('Din','İbadet özgürlüğü anlatılmıyor.'),'Evet: alkol düşünmeyi bozar.')),
P(X2,'Mal, nesil ve din',[
 a('**Mal**, kişinin emeğiyle kazandığı para ve eşyadır. Hırsızlık, rüşvet, kumar ve hile yasaktır, çünkü malı haksız yere elden alır.'),
 a('**Rüşvet**, bir işi haksız yere yaptırmak için verilen para ya da çıkardır.'),
 a('**Nesil**, kuşak demektir. Aile kurmak, çocukları sevgiyle yetiştirmek, onları ihmalden ve zararlı alışkanlıklardan korumak nesli korur.'),
 a('**Din**in korunması, insanların inancını özgürce öğrenip yaşayabilmesidir. Başkasının inancına saygı da bunun içindedir.'),
 a('Örneklere bakalım.',tablo([['Mal','işçinin ücretini zamanında vermek'],['Nesil','çocuğuna vakit ayırmak'],['Din','ibadet yerlerine saygı göstermek']],['Değer','Örnek'],(80,220))),
 b('En çok karışan: **kumar**.','adı geçince akla günah gelir','ama ne kaybediliyor? para, ev, kazanç','öncelikle: mal')],
 Q('“Bulduğu telefonu sahibine verdi.” Hangi değer korunuyor?','Mal',('Din','İnanç ve ibadet anlatılmıyor. Telefon kimin eşyası?'),('Can','Kimsenin hayatı tehlikede değil.'),'Evet: telefon birinin eşyasıdır.'),
 [a('Zarar göreni düşün. Cüzdan gidiyorsa mal. Çocuk ihmal ediliyorsa nesil. Biri ibadetinden alıkonuyorsa din.')],
 Q('“Farklı dinden olan komşusunun ibadetine engel olunmasına karşı çıktı.” Hangi değer korunuyor?','Din',('Mal','Eşya ya da kazanç yok.'),('Nesil','Aile ve çocuk yetiştirmek anlatılmıyor.'),'Evet: herkesin inanç özgürlüğü korunuyor.')),
P(X3,'Hz. Yusuf: Rüyadan kuyuya',[
 a('Kur’an’da anlatılan, ders veren geçmiş olaylara **kıssa** denir. Şimdi Hz. Yusuf’un kıssasını izleyeceğiz.'),
 a('Hz. Yusuf, Hz. Yakup’un oğludur. Küçükken bir rüya gördü: On bir yıldız, güneş ve ay ona **secde** ediyordu, yani eğiliyordu.'),
 a('Babası bu rüyayı kardeşlerine anlatmamasını istedi. Kıskanıp kötülük etmelerinden çekiniyordu.'),
 a('Kardeşleri onu gerçekten **kıskandı**. Babalarının onu daha çok sevdiğini düşündüler ve onu bir kuyuya bıraktılar.'),
 a('Babalarına da “Onu kurt yedi.” dediler. Hz. Yakup üzüldü ama **sabretti**, ümidini yitirmedi.'),
 a('İlk bölüm şöyle.',akis(('Rüya',B1,'babasının yanında'),('Kıskançlık',B2,'kardeşleri'),('Kuyu',B2,'yalnız bırakılıyor'),('Kervan',B3,'Mısır’a götürüyor'))),
 b('Bu bölüm neyi öğretir?','kıskançlık → kardeşi kardeşe düşürür','sabır → Hz. Yakup’un tutumu')],
 Q('Kardeşlerini yanlışa sürükleyen neydi?','Kıskançlık',('Yoksulluk','Kuyuya atmalarının nedeni geçim sıkıntısı değildi.'),('Korku','Yusuf’tan korktukları için değil, onu kıskandıkları için yaptılar.'),'Evet: babalarının sevgisini paylaşamadılar.'),
 [a('Kıskançlık bir kar topu gibidir. Önce küçücük bir düşünce, sonra bir yalan, sonunda bir kuyu. Başta durdurmak gerekir.')],
 Q('Hz. Yakup’un tutumu hangi değere örnektir?','Sabır',('Kıskançlık','Kıskanan, Yusuf’un kardeşleriydi.'),('Öfke','Üzüldü ama öfkeyle kötülüğe yönelmedi.'),'Evet: üzüldü ama ümidini korudu.')),
P(X3,'Mısır: Zindandan yöneticiliğe',[
 a('Hz. Yusuf Mısır’da bir yöneticinin evinde büyüdü. Evin hanımı ondan yanlış bir şey istedi. O, **kabul etmedi**.'),
 a('Bunun üzerine ona **iftira** atıldı. İftira, yapmadığı bir şeyi birinin üstüne atmaktır. Suçsuzken zindana, yani hapse girdi.'),
 a('Zindanda da yılmadı. Arkadaşlarının rüyalarını yorumladı, onlara Allah’ın birliğini anlattı.'),
 a('Bir gün Mısır’ın yöneticisi tuhaf bir rüya gördü: Yedi zayıf inek, yedi semiz ineği yiyordu. Rüyayı Hz. Yusuf yorumladı.'),
 b('Yorumu adım adım.','yedi semiz inek → yedi yıl bolluk','yedi zayıf inek → yedi yıl kıtlık','öneri: bollukta biriktirin'),
 a('Suçsuzluğu anlaşıldı. **Hazinenin** başına geçti. Bollukta ürün sakladı, kıtlıkta halk aç kalmadı.',akis(('İftira ve zindan',B2,'sabır'),('Rüyanın yorumu',B1,'bilgi'),('Hazine görevi',B3,'güven, planlama')))],
 Q('Hz. Yusuf zindana neden girdi?','İftiraya uğradığı için',('Hazineden para aldığı için','Hazine görevi zindandan sonradır ve onu iyi korudu.'),('Rüyayı yanlış yorumladığı için','Rüyayı doğru yorumladı, bu onun çıkmasına yol açtı.'),'Evet: suçsuzdu, iftira atıldı.'),
 [a('Karınca yazın taşır, kışın yer. Hz. Yusuf’un planı da buydu: bol günde sakla, dar günde paylaş.')],
 Q('Bollukta ürün saklatması hangi özelliğini gösterir?','Geleceği planladığını',('Cimri olduğunu','Kıtlıkta halka dağıttı, kendine saklamadı.'),('Kararsız olduğunu','Ne yapılacağını açıkça söyledi.'),'Evet: kıtlığı önceden düşündü.')),
P(X3,'Kardeşlerini affetmesi',[
 a('Kıtlık komşu yerlere de yayıldı. Hz. Yusuf’un kardeşleri yiyecek almak için Mısır’a geldi.'),
 a('Karşılarındaki yöneticinin Yusuf olduğunu **bilmiyorlardı**. O ise onları tanıdı.'),
 a('Düşün: Seni kuyuya atanlar şimdi sana muhtaç. Güç sende. Ne yapardın?'),
 a('O, kim olduğunu söyledi ve onları **affetti**. Bugün kınanmayacaklarını bildirdi. Sonra babasını ve ailesini Mısır’a getirtti.'),
 a('Çocukken gördüğü rüya böylece gerçekleşti.'),
 a('Kıssanın bütünü.',tablo([['kuyu, zindan','sabır, ümit'],['yanlış isteği reddetmesi','iffet, dürüstlük'],['hazineyi yönetmesi','güvenilirlik'],['kardeşlerine tutumu','affetmek']],['Olay','Ders'],(160,140))),
 b('İffet yeni bir sözcük.','iffet: namuslu ve ölçülü davranmak','Yusuf kıssasında: yanlış isteğe “hayır” demek')],
 Q('Gücü varken kardeşlerini cezalandırmaması neyi gösterir?','Affedici olduğunu',('Onları tanımadığını','Tanıyordu. Tanımayanlar kardeşleriydi.'),('Onlardan korktuğunu','Yönetici olan ve güçlü olan oydu.'),'Evet: güçlüyken affetmek büyük bir erdemdir.'),
 [a('Sırtında taş dolu bir çuval taşıdığını düşün. Affetmek, o çuvalı yere bırakmaktır. Karşıdaki de rahatlar, sen de.')],
 Q('Hangi olay **en son** oldu?','Kardeşlerini affetmesi',('Hazinenin başına geçmesi','Kardeşleri geldiğinde o zaten görevdeydi.'),('Zindana atılması','Zindandan çıkınca görev aldı, kardeşleri sonra geldi.'),'Evet: görev, kıtlık, sonra af.')),
P(X4,'Asr suresi: Ömür nasıl kazanılır?',[
 a('Bir buz satıcısı düşün. Buz eriyor, satamadığı her dakika kaybediyor. Ömür de böyle erir.'),
 a('**Asr** suresi üç ayettir. Asr sözcüğü zaman, çağ gibi anlamlara gelir. Sure zamana yeminle başlar.'),
 a('Ardından insanın **ziyanda** olduğunu söyler. Ziyan, zarar demek. Burada anlatılan, ömrün boşa gitmesidir.'),
 a('Ama dört özelliği taşıyanlar ziyanda **değildir**.',tablo([['İman','inanmak'],['Salih amel','iyi, yararlı iş yapmak'],['Hakkı öğütlemek','doğruyu hatırlatmak'],['Sabrı öğütlemek','zorlukta destek olmak']],['Özellik','Anlamı'],(140,165))),
 b('Son ikisinde bir söz var: **birbirine**.','hakkı birbirine öğütlemek','sabrı birbirine öğütlemek','demek ki: iyilik tek başına kalmaz, paylaşılır'),
 a('Genel mesaj: Zaman değerlidir. İnan, iyi iş yap, doğruda ve sabırda birbirine destek ol.')],
 Q('Asr suresinde kazançlı sayılan kimdir?','Yararlı iş yapıp doğruyu hatırlatan',('En çok parası olan','Surede mal ölçü olarak geçmez.'),('Kimseye karışmadan yalnız yaşayan','“Birbirine öğütlemek” başkasıyla olur.'),'Evet: salih amel ve hakkı öğütlemek var.'),
 [a('Dört ayaklı bir masa çiz: iman, iyi iş, hak, sabır. Bir ayak eksik olursa masa sallanır.')],
 Q('“Bıkma, biraz daha dene, yanındayım.” demek hangi özelliğe örnektir?','Sabrı öğütlemek',('Hakkı öğütlemek','Hak, doğruyu hatırlatmaktır. Burada zorlukta destek var.'),('İman etmek','İman, inanmaktır. Burada bir öğüt var.'),'Evet: zorlanana dayanma gücü veriyor.')),
P(X4,'Sınavdaki gibi: Olayı değere bağlamak',[
 a('Sınavda kısa bir haber ya da ilan verilir, “Hangi gayeyle ilgilidir?” diye sorulur.'),
 a('Bir haber okuyalım.',par('Belediye, okulun önündeki tehlikeli yolu inceledi.','Kazaları önlemek için yaya geçidi ve trafik ışığı yapıldı.','Ailelere “Çocuğumla Konuşuyorum” semineri verildi.')),
 a('Soruya nereden başlarım? Her işin yanına “Ne zarar görürdü?” yaz.'),
 b('Satır satır.','kazayı önlemek → yaşamak: can','seminer → aile, çocuk yetiştirmek: nesil','çalınan eşya, para var mı? yok: mal değil'),
 a('Habere en uygun ikili: **can ve nesil**. İbadetle ilgili bir söz olmadığı için dini de eledik.'),
 a('Birden çok değer uyuyorsa “öncelikle”, “doğrudan” sözlerine bak. Metinde **açıkça söyleneni** seç.')],
 Q('“Pazarda etiketi olmayan, fiyatı şişirilen ürünler toplatıldı.” Öncelikle hangi değer?','Mal',('Can','Ürünün sağlığa zararlı olduğu söylenmiyor, fiyatı şişirilmiş.'),('Akıl','Düşünmeyi bozan bir madde yok.'),'Evet: alıcının parası korunuyor.'),
 [a('Bir dedektif gibi sor: “Mağdur kim, nesi gitti?” Parası gittiyse mal, sağlığı gittiyse can.')],
 Q('“Bozuk etler toplatıldı, zehirlenme önlendi.” Öncelikle hangi değer?','Can',('Mal','Haberde vurgulanan, para değil zehirlenmenin önlenmesi.'),('Nesil','Aile ve çocuk yetiştirmek anlatılmıyor.'),'Evet: sağlık korunuyor.')),
P(X4,'Sınavdaki gibi: Uzun metin',[
 a('Son parçamız biraz uzun. Teker teker okuyacağız.',par('Seher, tamirhanede çırak. Kimse görmezken bir vidayı eksik sıktığını fark etti.','Aracı durdurup vidayı sıktı.','Arkadaşı “Boş ver, anlaşılmaz.” dedi.','Seher: “Ben biliyorum. Sen de bir dahaki sefere bana hatırlat.”')),
 a('Soru: Bu olay, işlediğimiz hangi konularla ilgilidir?'),
 b('Notlarımızı alalım.','vidayı sıktı → kaza önlendi: can','kimse görmedi → içten gelen sorumluluk: bireysel etki','“bana hatırlat” → hakkı birbirine öğütlemek'),
 a('Tek olaydan üç bağ çıktı. Sınavda şıklar bu bağlardan birini söyler. **Metinde kanıtı olanı** seçersin.'),
 a('Şimdi olmayanı arayalım: “Seher affedici davrandı.” Kanıt var mı? Ona kötülük eden yok. Demek ki **çıkarılamaz**.')],
 Q('Seher’in “Ben biliyorum.” sözü neyi gösterir?','Kendi içindeki sorumluluğu',('Ceza almaktan korktuğunu','Kimse görmemiş, ceza veren de yok.'),('Arkadaşına küstüğünü','Tersine, ondan hatırlatmasını istiyor.'),'Evet: görülmese de doğruyu yapıyor.'),
 [a('Metindeki her söz bir ip ucudur. İpi çek, ucunda hangi kavram var bak. Ucu boş gelen ipi bırak.')],
 Q('“Sen de bana hatırlat.” sözü Asr suresinde hangisine uyar?','Hakkı birbirine öğütlemeye',('Zamana yemin etmeye','Yemin surenin başındadır. Bu söz bir öğütleşme isteği.'),('Yalnız yaşamaya','Tersine, arkadaşından destek istiyor.'),'Evet: doğruda birbirine destek olmak.')),
]

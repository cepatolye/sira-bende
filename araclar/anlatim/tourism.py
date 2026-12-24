from ortak import *
import textwrap,itertools
_y=itertools.cycle([1,0,2,2,1,0,0,2,1])
def K(kok,dogru,y1,y2,evet,sekil=None):
    # doğru şıkkın yeri sırayla değişir; y1, y2: (yanlış şık, açıklaması)
    i=next(_y);s=[y1[0],y2[0]];s.insert(i,dogru);return q(kok,s,i,[y1[1],y2[1]],'Evet: '+evet,sekil)
def tab(sat,ust=None,w=(150,150),kay=None):
    # hücreleri satır kıran tablo
    o=[];y=6;x0=(320-sum(w))/2
    for r in ([ust] if ust else [])+sat:
        W=[textwrap.wrap(c,int((w[j]-8)/7.3)) or [''] for j,c in enumerate(r)];n=max(map(len,W));h=n*18+12;x=x0
        for j,c in enumerate(W):
            o.append(R(x,y,w[j],h,'c-dolu' if r is ust else 'c-cizgi',0));o+=[T(x+w[j]/2,y+h/2+5+(k-(len(c)-1)/2)*18,t,14) for k,t in enumerate(c)];x+=w[j]
        y+=h
    return S(int(y+6),*o)
def soz(*x):
    # sözlük: (İngilizce, okunuş, Türkçe)
    return tab([list(i) for i in x],['İngilizce','okunuş','Türkçe'],w=(112,96,104))
def kon(*x):
    # konuşma balonları: sırayla sol ve sağ
    o=[];y=6
    for i,m in enumerate(x):
        s=textwrap.wrap(m,32);h=len(s)*19+12;X=4 if i%2==0 else 56
        o.append(R(X,y,260,h,B1 if i%2==0 else B3,10));o+=[T(X+12,y+20+k*19,t,14,a='start') for k,t in enumerate(s)];y+=h+7
    return S(int(y),*o)
def akis(*x):
    # yukarıdan aşağı oklu kutular: (yazı, renk, sağdaki not)
    o=[];y=6
    for i,(m,c,n) in enumerate(x):
        s=textwrap.wrap(m,25 if n else 35);h=len(s)*20+12;w=200 if n else 284;X=6 if n else 18
        o.append(R(X,y,w,h,c));o+=[T(X+w/2,y+21+k*20,t,14) for k,t in enumerate(s)]
        if n:
            ns=textwrap.wrap(n,14);o+=[T(213,y+h/2+5-(len(ns)-1)*8+k*16,t,13,a='start') for k,t in enumerate(ns)]
        y+=h
        if i<len(x)-1:m_=X+w/2;o+=[L(m_,y+2,m_,y+16),L(m_-5,y+11,m_,y+17),L(m_+5,y+11,m_,y+17)];y+=20
    return S(int(y+6),*o)
def zaman(*x):
    # dikey zaman şeridi: (tarih, olay)
    o=[];y=8;n=[]
    for t,m in x:
        s=textwrap.wrap(m,28);h=max(30,len(s)*18+12);n.append(y+h/2);o.append(T(64,y+h/2+5,t,14,a='end'));o+=[T(100,y+h/2+5+(k-(len(s)-1)/2)*18,z,14,a='start') for k,z in enumerate(s)];y+=h+4
    return S(int(y+4),L(80,n[0],80,n[-1]),*[f"<circle class='c-dolu2' cx='80' cy='{v:g}' r='6'/>" for v in n],*o)
A1,A2,A3,A4='Tatil sözcükleri','Hava nasıl?','Hiç gittin mi?','Sınavdaki gibi'
parca=[
P(A1,'İngilizce cümle nasıl dizilir?',[
 a('Tatildesin. Bir turist sana bir şey soruyor, tabelalar İngilizce. Bu derste onları anlayacak kadar sözcük ve kalıp öğreneceğiz.'),
 a('Köşeli ayraç içindeki yazı **okunuştur**, yaklaşıktır: city [siti] şehir.'),
 a('İngilizcede önce **kişi**, sonra **iş**, sonra gerisi gelir. Türkçede iş sonda, İngilizcede ikinci sıradadır.',cum([[('We',B1,'biz'),('visit',B2,'gezeriz'),('museums',B3,'müzeleri')]])),
 a('Kişiler:',soz(('I','ay','ben'),('you','yu','sen, siz'),('he / she','hi / şi','o (erkek / kadın)'),('it','it','o (şey, yer)'),('we','vi','biz'),('they','dey','onlar'))),
 a('“-dır” anlamını **am, is, are** verir. Tek şeyde is, çok şeyde are: The city **is** old. (Şehir eskidir.)'),
 b('Birlikte: “The village is quiet.”','the village [vilic]: köy','is: -dir','quiet [kvayıt]: sessiz, sakin','Köy sakindir.')],
 K('“They visit the city.” Kim geziyor?','onlar',('biz','“Biz” we olurdu.'),('o','“O” he ya da she olurdu. İlk sözcük they.'),'they, onlar demek.'),
 [a('Önce ilk sözcüğe bak: Kim? Sonra ikinciye: Ne yapıyor?',cum([[('They',B1,'kim?'),('visit',B2,'ne yapıyor?')],[('the city',B3,'neyi?')]]))],
 K('“The hotel is big.” ne demek?','Otel büyüktür.',('Oteli geziyoruz.','Gezmek visit olurdu. Burada is var: -dır.'),('Otel nerede?','Yer sorusu where ile başlar ve soru işaretiyle biter.'),'big [big]: büyük, is: -tür.')),
P(A1,'Gezilecek yerler',[
 a('Ünitenin adı **tourism** [turizm]. Gezene **tourist** [turist], gezilecek yere **attraction** [ıtrekşın] denir.'),
 a('Tarihî yerler:',soz(('historic site','histörik sayt','tarihî yer'),('ancient city','eynşınt siti','antik kent'),('palace','pelıs','saray'),('castle','kesıl','kale'),('museum','müziım','müze'),('temple','tempıl','tapınak'))),
 a('**Ancient** çok sık çıkar. “Çok eski, binlerce yıllık” demektir. Zıttı modern.'),
 a('Doğa ve deniz:',soz(('beach','biç','plaj'),('seaside','si-sayd','deniz kenarı'),('countryside','kantri-sayd','kırsal bölge'),('lake','leyk','göl'),('mountain','mauntın','dağ'),('village','vilic','köy'))),
 a('“…de … var” demek için **there is** [der iz] kullanılır, çok şey için **there are** [der ar]: There is a castle. (Bir kale var.)'),
 b('Birlikte: “There are two museums in the city.”','there are: var (çok şey)','two museums: iki müze','in the city: şehirde','Şehirde iki müze var.')],
 K('“Ancient city” ne demek?','antik kent',('modern şehir','Modern bunun zıttıdır. Ancient çok eski demek.'),('deniz kenarı','Deniz kenarı seaside olurdu.'),'ancient: çok eski, antik.'),
 [a('Bir yeri iki rafa ayır: insanın yaptığı, doğanın yaptığı.',tab([['castle, palace, museum','beach, lake, mountain']],['insan yaptı','doğa yaptı'],w=(155,150)))],
 K('Kum ve dalgayı nerede görürsün?','beach',('palace','Palace saray demek.'),('museum','Museum müze demek; eski eşyalar sergilenir.'),'beach: plaj.')),
P(A1,'Tatil türleri',[
 a('Herkesin tatili başkadır. Sınavda bir kişinin sevdikleri anlatılır, ona uygun tatil sorulur.'),
 a('Sözcükler tatil türünü ele verir.',tab([['beach, sand, swim, sunbathe','deniz tatili'],['museum, historic site','kültür turu'],['tent, forest, fire','kamp'],['snow, ski, mountain','kayak tatili']],['ipucu sözler','tatil'],w=(180,120))),
 a('Yeni olanlar: sand [send] kum, sunbathe [san-beyt] güneşlenmek, tent [tent] çadır, ski [ski] kayak yapmak.'),
 a('**Resort** [rizort] tatil köyüdür. **All-inclusive** [ol inklusiv] “her şey dâhil” demek: Yemek, içecek fiyatın içinde.'),
 a('**Included** [inkludıd] sözcüğünü ilanlarda ararsın: breakfast included, kahvaltı dâhil.'),
 b('Birlikte: “I sleep in a tent in the forest.”','sleep [sliip]: uyumak','tent: çadır, forest [forıst]: orman','tatil türü: kamp')],
 K('“I love museums and old palaces.” Bu kişiye hangi tatil uygun?','kültür turu',('deniz tatili','Deniz tatili için beach, swim gibi sözler gerekirdi.'),('kayak tatili','Kayak için snow, ski gibi sözler gerekirdi.'),'müze ve saray kültür turunda gezilir.'),
 [a('Kişinin sözünden iki ipucu seç, altını çiz, tabloya götür.',cum([[('museums',B2,'müze'),('palaces',B2,'saray')],[('culture tour',B3,'kültür turu')]]))],
 K('“Lunch and dinner are included.” ne demek?','Öğle ve akşam yemeği dâhil.',('Yemekler çok pahalı.','Pahalı expensive olurdu.'),('Yemek verilmiyor.','Verilmeseydi not included yazardı.'),'included: dâhil. lunch öğle, dinner akşam yemeği.')),
P(A1,'Yeri anlatan sıfatlar',[
 a('Bir yeri beğendin. “Güzeldi” demekten fazlasını söylemek istersin. İngilizcede bunun için güçlü sıfatlar var.'),
 a('Beğeni sözleri birbirine yakındır.',soz(('incredible','inkredıbıl','inanılmaz'),('fascinating','fesıneyting','büyüleyici'),('breathtaking','bret-teyking','nefes kesici'),('amazing','ımeyzing','harika'))),
 a('Yerin hâlini anlatanlar zıtlarıyla:',tab([['crowded [kraudıd] kalabalık','quiet [kvayıt] sakin'],['modern [madırn] çağdaş','ancient [eynşınt] antik'],['expensive [ikspensiv] pahalı','cheap [çiip] ucuz']],w=(158,146))),
 a('Bir de **famous for** [feymıs for] var: “…ile ünlü”. Van is famous for its breakfast. (Van kahvaltısıyla ünlüdür.)'),
 a('**Popular** [papülır] “çok sevilen, gözde” demektir. A popular place, herkesin gittiği yerdir.'),
 b('Birlikte: “The view was breathtaking.”','the view [vyu]: manzara','was [vaz]: -di, idi','Manzara nefes kesiciydi.')],
 K('“Crowded” sözcüğünün zıttı hangisi?','quiet',('popular','Popular yerler çoğu zaman kalabalık olur; zıttı değil.'),('expensive','Expensive pahalı demek; zıttı cheap.'),'kalabalığın zıttı sakin.'),
 [a('Pazar yerini ve gece kütüphanesini düşün.',cum([[('crowded',B2,'pazar yeri'),('quiet',B3,'kütüphane')]]))],
 K('“It was incredible!” diyen kişi ne düşünüyor?','Çok beğenmiş.',('Sıkılmış.','Sıkıcı boring olurdu.'),('Hiç gitmemiş.','It was “-di” demek; görmüş ki anlatıyor.'),'incredible: inanılmaz güzel.')),
P(A2,'Hava durumu sözcükleri',[
 a('Tatile çıkmadan önce havaya bakarsın. İngilizcede hava **weather** [vedır] demektir.'),
 a('Soru kalıbı: **What is the weather like?** (Hava nasıl?) Buradaki like “sevmek” değildir; kalıbın parçasıdır.'),
 a('Adın sonuna **-y** gelince “-lı” olur: rain (yağmur) → rainy (yağmurlu).',tab([['rain','rainy [reyni]','yağmurlu'],['snow','snowy [snoui]','karlı'],['sun','sunny [sani]','güneşli'],['wind','windy [vindi]','rüzgârlı'],['fog','foggy [fagi]','sisli'],['cloud','cloudy [klaudi]','bulutlu'],['storm','stormy [stormi]','fırtınalı']],['ad','sıfat','Türkçe'],w=(75,130,95))),
 a('Sıcaklık sözleri soğuktan sıcağa sıralanır.',cum([[('freezing',B1,'dondurucu'),('cold',B1,'soğuk'),('cool',BY,'serin')],[('warm',B2,'ılık'),('hot',B2,'çok sıcak')]])),
 a('Okunuşları: freezing [friizing], cold [kold], cool [kuul], warm [vorm], hot [hat].'),
 b('Birlikte: “It’s cool and foggy today.”','cool: serin','foggy: sisli','today [tıdey]: bugün','Bugün hava serin ve sisli.')],
 K('“It’s windy.” ne demek?','Hava rüzgârlı.',('Hava yağmurlu.','Yağmurlu rainy olurdu.'),('Hava güneşli.','Güneşli sunny olurdu.'),'wind rüzgâr, windy rüzgârlı.'),
 [a('Sondaki -y’yi kapat, altında kalan ada bak.',cum([[('wind',B1,'rüzgâr'),('y',B2,'-lı')]])),a('Sun ve fog sözcüklerinde son harf ikilenir: sunny, foggy.')],
 K('Şemsiye (umbrella) hangi havada gerekir?','rainy',('sunny','Sunny güneşli demek.'),('foggy','Foggy sisli demek; sis ıslatmaz, görüşü azaltır.'),'yağmurlu havada şemsiye açılır.')),
P(A2,'Havaya göre öneri: should',[
 a('“Hava soğuk, mont giymelisin.” Öneri verirken **should** [şud] kullanılır: “-meli, iyi olur”.'),
 a('Kalıp: kişi + should + yalın fiil.',cum([[('You',B1,'sen'),('should',B2,'-meli'),('wear',B3,'giymek'),('a coat',BY,'mont')]])),
 a('Olumsuzu **shouldn’t** [şudınt]: You shouldn’t go out. (Dışarı çıkmamalısın.)'),
 a('Yanına alacakların:',soz(('coat','kout','mont, palto'),('gloves','glavz','eldiven'),('umbrella','ambrelı','şemsiye'),('hat','het','şapka'),('sunscreen','san-skriin','güneş kremi'))),
 a('**Bring** [bring] “yanında getir”, **wear** [veır] “giy, tak” demektir.'),
 b('Birlikte: “It’s hot. You should wear a hat.”','hot: çok sıcak','should wear: takmalısın','hat: şapka','Hava çok sıcak. Şapka takmalısın.')],
 K('“It’s freezing.” Hangi öneri uygundur?','You should wear a coat.',('You should wear a hat for the sun.','Sun güneş demek. Freezing dondurucu soğuk.'),('You shouldn’t wear gloves.','Shouldn’t “-memelisin”; oysa soğukta eldiven gerekir.'),'dondurucu soğukta mont giyilir.'),
 [a('Hava → eşya eşleştirmesi yap.',tab([['freezing','coat, gloves'],['rainy','umbrella'],['hot, sunny','hat, sunscreen']],['hava','eşya'],w=(130,150)))],
 K('“You shouldn’t swim today.” ne demek?','Bugün yüzmemelisin.',('Bugün yüzmelisin.','Shouldn’t içinde n’t var: olumsuz.'),('Bugün yüzdün.','Geçmiş zaman yok; bu bir öneri.'),'shouldn’t: -memelisin.')),
P(A3,'Geçmiş zaman: went, visited',[
 a('“Geçen yaz İzmir’e gittim.” Olup bitmiş, **zamanı belli** bir iş. Önce bunu öğrenelim.'),
 a('Çoğu fiil geçmişte **-ed** alır: visit → visited (gezdi), stay → stayed (kaldı).'),
 a('Bazı fiiller ise değişir. En çok çıkanlar:',tab([['go','went [vent]','gitti'],['see','saw [so]','gördü'],['eat','ate [eyt]','yedi'],['have','had [hed]','sahipti, yaptı'],['is','was [vaz]','-di, idi']],['şimdi','geçmiş','Türkçe'],w=(75,115,110))),
 a('Zamanı gösteren sözler: **last** summer (geçen yaz), **yesterday** [yestırdey] (dün), two years **ago** [ıgou] (iki yıl önce).'),
 a('Bu sözlerden biri varsa fiil geçmiş hâldedir.'),
 b('Birlikte: “I went to Izmir last summer.”','went: gittim','to: -e, -a','last summer: geçen yaz','Geçen yaz İzmir’e gittim.')],
 K('“She visited a castle yesterday.” Ne zaman gezmiş?','dün',('geçen yaz','Geçen yaz last summer olurdu.'),('yarın','Visited geçmiş zaman; yarın daha gelmedi.'),'yesterday: dün.'),
 [a('Takvimde geriye git. Bütün bu sözler geride kalan bir günü gösterir.',zaman(('last year','geçen yıl'),('last week','geçen hafta'),('yesterday','dün'),('today','bugün')))],
 K('“go” fiilinin geçmişi hangisi?','went',('goed','Go fiili -ed almaz, tümden değişir.'),('goes','Goes geniş zamandır: gider.'),'go, went olur.')),
P(A3,'Deneyim: I have been to …',[
 a('Bu kez **zaman söylemeden** konuşalım: “İzmir’e gitmişliğim var.” Ne zaman olduğu önemli değil, hayatında bir kez olmuş.'),
 a('İngilizcede bu anlam **have** + fiilin **üçüncü hâliyle** verilir.',cum([[('I',B1,'ben'),('have',B2,'yardımcı'),('been to',B3,'gitmiş, bulunmuş'),('Izmir',BY,'İzmir')]])),
 a('Üçüncü hâl nedir? Her fiilin üç hâli vardır. Çoğunda ikinci ve üçüncü aynıdır.',tab([['visit','visited','visited'],['stay','stayed','stayed'],['see','saw','seen'],['eat','ate','eaten'],['be','was','been']],['1. hâl','2. hâl','3. hâl'],w=(90,100,100))),
 a('**Been** [bin], “olmak” fiilinin üçüncü hâlidir. **Have been to** birlikte “…e gitmiş, orada bulunmuş” demektir.'),
 a('He, she, it ile have yerine **has** [hez] gelir: She **has** been to Van.'),
 a('Kısaltmaları: I have → I’ve, she has → she’s.'),
 b('Birlikte: “We have seen the palace.”','we: biz','have seen: görmüşüz','the palace: sarayı','Sarayı görmüşüz, görmüşlüğümüz var.')],
 K('Boşluğa ne gelir? He ---- been to Mardin.','has',('have','Have; I, you, we, they iledir. Burada he var.'),('is','Been’in önünde yardımcı olarak have ya da has bulunur.'),'he, she, it ile has kullanılır.'),
 [a('Tek kişi başkasıysa has, ötekilerde have.',tab([['I, you, we, they','have'],['he, she, it, Ali','has']],['kim?','yardımcı'],w=(170,100)))],
 K('“I have been to Rize.” ne demek?','Rize’ye gitmişliğim var.',('Rize’ye gideceğim.','Gelecek zaman will ile kurulur.'),('Rize’de yaşıyorum.','Yaşamak live olurdu.'),'have been to: gitmiş, bulunmuş olmak.')),
P(A3,'Have you ever …? “Hiç … mi?”',[
 a('Bir arkadaşına “Hiç kaleye gittin mi?” diyeceksin. Bu “hiç”, İngilizcede **ever** [evır].'),
 a('Soruda **have** başa geçer.',cum([[('Have',B2,'yardımcı başta'),('you',B1,'sen'),('ever',B2,'hiç')],[('been to',B3,'gittin mi'),('a castle?',BY,'bir kaleye')]])),
 a('Cevap da have ile verilir.',kon('Have you ever been to Van?','Yes, I have.','Have you ever slept in a tent?','No, I haven’t.')),
 a('**Never** [nevır] “hiç, asla” demek ve cümleyi kendisi olumsuz yapar: I have **never** seen snow. (Hiç kar görmedim.)'),
 a('Never varken not eklenmez. Olumsuzluk zaten onun içindedir.'),
 a('Kaç kez olduğunu da söyleyebilirsin: once [vans] bir kez, twice [tvays] iki kez, three times [tri taymz] üç kez.'),
 b('Birlikte: “She has never been on a plane.”','she has … been: o bulunmuş','never: hiç, cümleyi olumsuz yapar','plane [pleyn]: uçak','Hiç uçağa binmemiş.')],
 K('“I have never seen a palace.” ne demek?','Hiç saray görmedim.',('Her zaman saray görürüm.','Her zaman always [olveyz] olurdu.'),('Bir kez saray gördüm.','Bir kez once olurdu. Never hiç demek.'),'never: hiç.'),
 [a('Sayıyla düşün.',tab([['never','0 kez'],['once','1 kez'],['twice','2 kez'],['three times','3 kez']],['söz','kaç kez?'],w=(130,120)))],
 K('“Have you ever been to Bolu?” Gitmediysen ne dersin?','No, I haven’t.',('No, I don’t.','Don’t, “Do you…?” sorusunun cevabıdır. Soru have ile başladı.'),('Yes, I have.','Bu, gittim demek.'),'have ile sorulan, have ile cevaplanır.')),
P(A3,'went mi, have been mi?',[
 a('En çok karışan yer burası. İkisi de “gitmek” anlatıyor. Kararı **zaman sözü** verir.'),
 a('Zaman belliyse went. Belli değilse have been.',tab([['last summer','have you ever'],['yesterday','never'],['two years ago','twice'],['in 2020','three times'],['went, saw, visited','have been, have seen']],['zaman belli','zaman belli değil'],w=(150,155))),
 b('Birlikte: “I ---- to Mersin last year.”','zaman sözü var mı? last year','zaman belli: geçen yıl','fiil: went'),
 b('Bir tane daha: “I ---- to Mersin twice.”','twice: iki kez, ama ne zaman?','zaman belli değil','fiil: have been'),
 a('Konuşmada ikisi arka arkaya gelir. Önce deneyim sorulur, sonra ayrıntı.',kon('Have you ever been to Mersin?','Yes, I have. I went there last year.'))],
 K('Boşluğa ne gelir? We ---- to Samsun two weeks ago.','went',('have been','Two weeks ago, iki hafta önce demek. Zaman belli.'),('go','Go şimdiki, genel durum içindir. İki hafta önce geçmişte kaldı.'),'ago varsa zaman bellidir.'),
 [a('Kendine şunu sor: Bu işi takvimde bir güne işaretleyebilir miyim?',cum([[('işaretlerim',B2,'went'),('işaretleyemem',B3,'have been')]]))],
 K('Boşluğa ne gelir? I ---- never ---- a museum.','have / visited',('did / visit','Never deneyim anlatıyor; zaman belli değil.'),('am / visiting','Am / visiting şu an yapılan iş için kullanılır.'),'never ile have ve üçüncü hâl.')),
P(A4,'Metinlerde sık geçen sözler',[
 a('Sorulardaki metinler hep aynı sözleri kullanır. Önce mevsimler.',soz(('spring','spring','ilkbahar'),('summer','samır','yaz'),('autumn','otım','sonbahar'),('winter','vintır','kış'))),
 a('Gezi metinlerinde işine yarayacaklar:',soz(('price','prays','fiyat'),('meal','miil','öğün, yemek'),('abroad','ıbrod','yurt dışı'),('closed','klouzd','kapalı'),('again','ıgen','yeniden'),('noise','noyz','gürültü'))),
 a('**First time** [först taym] ilk kez, **second time** [sekınd taym] ikinci kez. Bir yere **again** giden, oraya en az ikinci kez gidiyordur.'),
 a('Sayı karşılaştırırken: **more** [mor] daha çok, **fewer** [fyuır] daha az, **than** [den] -den. “Daha” anlamını sondaki **-er** de verir: busy (yoğun) → busier (daha yoğun).'),
 a('**Because** [bikoz] “çünkü” demektir. Why (neden) sorusunun cevabı çoğu zaman onun sağındadır.'),
 b('Birlikte: “The museum is closed because it is Monday.”','closed: kapalı','because: çünkü','Monday [mandey]: pazartesi','Müze kapalı, çünkü bugün pazartesi.')],
 K('“Fewer tourists came in winter than in summer.” Hangi mevsimde daha az turist gelmiş?','kışın',('yazın','Than’dan sonra summer var: yazdan daha az.'),('ikisi eşit','Fewer “daha az” demek; eşitlik yok.'),'fewer: daha az, winter: kış.'),
 [a('Than’ın sağı “-den” ekini alır: yazdan daha az.',cum([[('winter',B1,'kış'),('fewer than',B2,'daha az'),('summer',B3,'yazdan')]]))],
 K('“I want to visit Spain again.” Bu kişi daha önce İspanya’ya gitmiş mi?','Evet, yeniden gitmek istiyor.',('Hayır, ilk kez gidecek.','İlk kez first time olurdu. Again yeniden demek.'),('Hayır, hiç istemiyor.','Want [vant] istemek demek; olumsuzluk yok.'),'again: yeniden.')),
P(A4,'Konuşmayı tamamlamak',[
 a('Sınavda bir konuşmanın ortası boş bırakılır. Boşluğu, **hemen sonraki söz** ele verir.'),
 a('Turizm konuşmalarında geçen sorular:',tab([['Where did you go?','nereye gittin?'],['How was it?','nasıldı?'],['Who did you go with?','kiminle gittin?'],['How can I get to …?','…e nasıl giderim?'],['Would you rather …?','hangisini yeğlersin?']],['soru','anlamı'],w=(165,140))),
 a('Cevap bir **yorum** ise (incredible, great, boring) soru How was it? olur. Cevap bir **kişi** ise who, bir **yer** ise where.'),
 a('**Would rather** [vud redır] tercih bildirir: I would rather stay in a village. (Köyde kalmayı yeğlerim.)'),
 b('Birlikte: A: “Where did you go?” B: “----” A: “How was the food there?”','soru: nereye gittin?','cevap bir yer olmalı','uyan: I went to Hatay.')],
 K('A: “----” B: “It was fascinating!” Boşluğa hangisi gelir?','How was it?',('Where did you go?','Cevap bir yer adı olurdu.'),('Who did you go with?','Cevap bir kişi olurdu.'),'fascinating bir yorum; soru nasıl olduğunu soruyor.'),
 [a('Cevabı Türkçeye çevir, sonra sor: Buna hangi soruyla ulaşılır?',kon('?','Büyüleyiciydi!')),a('“Nasıldı?” diye sorulmuş olmalı.')],
 K('A: “----” B: “With my cousins.” (Kuzenlerimle.) Boşluğa hangisi gelir?','Who did you go with?',('How was it?','Cevap bir yorum olurdu.'),('Where did you go?','Cevap bir yer olurdu.'),'cevap kişi; soru kiminle diye soruyor.')),
P(A4,'Hepsi birlikte: metin ve NOT sorusu',[
 a('Şimdi kısa bir metin okuyalım. Acele yok, cümle cümle.'),
 b('Metin: “Sunny Bay is a small village. There isn’t a museum here, but the beach is amazing. It is hot in summer.”','Sunny Bay küçük bir köy.','Burada müze yok ama plaj harika.','Yazın hava çok sıcak.'),
 a('Soru: Which of the following is **NOT** correct? Yani metne **uymayan** cümle hangisi? Üç şık uyar, biri uymaz.'),
 a('Her şıkkın yanına metindeki kanıtı yaz.',tab([['It is a village.','small village','✓'],['You can visit a museum.','isn’t a museum','✗'],['The beach is great.','amazing','✓']],['şık','metin',''],w=(145,125,36))),
 a('Uymayan: “Müze gezebilirsiniz.” Cevap odur. Aradığın bu soruda ✗ olandır.'),
 a('**But** [bat] “ama” demektir. Metinde but görünce yavaşla; iki yanı birbirine zıttır.')],
 K('Aynı metne göre hangisi doğrudur (correct)?','It is hot in summer.',('There is a big museum.','There isn’t a museum: müze yok.'),('The beach is bad.','Amazing harika demek, bad kötü demek.'),'son cümlede aynen var.'),
 [a('Kökü çevirmeden şıklara geçme.',tab([['CORRECT','✓ olanı ara'],['NOT correct','✗ olanı ara']],w=(140,140)))],
 K('Kökte NOT varsa ne ararsın?','metne uymayan cümleyi',('metne uyan ilk cümleyi','Bu, NOT’suz soruda yapılır.'),('en uzun cümleyi','Uzunluk hiçbir şey göstermez; kanıta bak.'),'uymayanı arıyorsun.')),
P(A4,'Hepsi birlikte: tablo ve istekler',[
 a('Son iş, tablo. Bir kişinin istekleri verilir, uygun yeri bulursun.'),
 a('İnci wants warm weather. She hasn’t been to Adana. She wants to see it. (İnci ılık hava istiyor. Adana’ya gitmemiş, görmek istiyor.) Peki bu hafta hava uygun mu?',tab([['Adana','sunny','20°C'],['Sivas','snowy','−3°C'],['Ordu','rainy','12°C']],['city','weather','sıcaklık'],w=(90,110,90))),
 b('İstekleri tek tek uygula.','warm: 20°C, evet ✓','görmediği yer: Adana ✓','iki koşul da tamam: gidebilir'),
 a('Bir koşul bile tutmazsa o yer elenir. İlk koşula uyanı hemen işaretleme.'),
 a('**Nereden başlarım?** 1) Kökü oku, NOT var mı? 2) İstekleri ya da zaman sözlerini çiz. 3) Her şıkka metinden kanıt bul.'),
 a('Bilmediğin sözcükte takılma. Çevresindeki sözler çoğu zaman anlamı verir.')],
 K('Aynı tabloda kayak yapmak isteyen biri nereye gitmeli?','Sivas',('Adana','Adana güneşli ve 20 derece; kar yok.'),('Ordu','Ordu yağmurlu; kar yok.'),'kayak kar ister, Sivas karlı.'),
 [a('Önce isteği hava sözüne çevir: kayak → snow. Sonra tabloda snowy satırını bul.',cum([[('ski',B1,'kayak'),('snow',B2,'kar'),('Sivas',B3,'karlı')]]))],
 K('Ordu’ya giden biri yanına ne almalı?','umbrella',('sunscreen','Güneş kremi güneşli hava için.'),('swimsuit','Mayo, yağmurlu 12 derecede işe yaramaz.'),'Ordu yağmurlu, şemsiye gerekir.')),
]

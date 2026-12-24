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
A1,A2,A3,A4='Bilim sözcükleri','Geçmişte olanlar','Şu an sürenler','Sınavdaki gibi'
parca=[
P(A1,'İngilizce cümle nasıl dizilir?',[
 a('Bu ünitede bilim insanlarını, icatları ve deneyleri okuyacağız. Hiç İngilizce bilmesen de adım adım gideceğiz.'),
 a('Köşeli ayraç içindeki yazı **okunuştur**, yaklaşıktır: science [sayıns] bilim.'),
 a('İngilizcede önce **kişi**, sonra **iş**, sonra gerisi gelir. Türkçede iş sonda, İngilizcede ikinci sıradadır.',cum([[('They',B1,'onlar'),('study',B2,'inceler'),('plants',B3,'bitkileri')]])),
 a('Kişiler:',soz(('I','ay','ben'),('you','yu','sen, siz'),('he / she','hi / şi','o (erkek / kadın)'),('it','it','o (şey)'),('we','vi','biz'),('they','dey','onlar'))),
 a('“-dır” anlamını **am, is, are** verir: She **is** a scientist. (O bir bilim insanıdır.) Buradaki **a** “bir” demek.'),
 b('Birlikte: “He is an engineer.”','he: o (erkek)','engineer [encınir]: mühendis','an: bir (sesli okunan sözcükten önce)','O bir mühendistir.')],
 K('“We study plants.” Kim inceliyor?','biz',('onlar','“Onlar” they olurdu.'),('o','“O” he, she ya da it olurdu.'),'we: biz. plants [plents]: bitkiler.'),
 [a('İlk sözcük kişidir. Onu bul, listeden Türkçesine bak.',cum([[('We',B1,'kim?'),('study',B2,'ne yapıyor?'),('plants',B3,'neyi?')]]))],
 K('“She is a teacher.” ne demek?','O bir öğretmendir.',('Ben bir öğretmenim.','“Ben” I olurdu; yanında da am gelirdi.'),('O bir öğretmen değildir.','“Değil” için not gerekirdi.'),'she: o, is: -dir.')),
P(A1,'Laboratuvardaki sözcükler',[
 a('Bilim insanı bir fikri dener, sonuca bakar. Bu işin sözcükleri:',soz(('scientist','sayıntist','bilim insanı'),('laboratory (lab)','lebrıtori','laboratuvar'),('experiment','iksperimınt','deney'),('result','rizalt','sonuç'),('cell','sel','hücre'))),
 a('Deney **yapmak** derken do kullanılır: do an experiment.'),
 a('Aletler:',soz(('microscope','maykrıskoup','mikroskop'),('telescope','teliskoup','teleskop'),('test tube','test tüyb','deney tüpü'),('goggles','gagılz','koruyucu gözlük'),('gloves','glavz','eldiven'))),
 a('**Microscope** çok küçüğü, **telescope** çok uzağı gösterir. Hücre için mikroskop, yıldız için teleskop.'),
 a('Bilim insanının yaptıkları: **observe** [ıbzörv] gözlemlemek, **test** [test] denemek, **measure** [mejır] ölçmek, **compare** [kımper] karşılaştırmak.'),
 b('Birlikte: “She observes the cells.”','observes: gözlemler (tek kişi, -s aldı)','the cells: hücreleri','alet: microscope')],
 K('Uzaktaki gezegenlere neyle bakılır?','telescope',('microscope','Mikroskop çok küçük şeyler içindir.'),('test tube','Deney tüpüne sıvı konur.'),'uzak için telescope.'),
 [a('Büyüklüğe göre düşün.',tab([['hücre: çok küçük','microscope'],['gezegen: çok uzak','telescope']],w=(150,130)))],
 K('“Experiment” ne demek?','deney',('sonuç','Sonuç result olurdu.'),('hücre','Hücre cell olurdu.'),'experiment: deney.')),
P(A1,'Hastalık ve tedavi sözcükleri',[
 a('Bilim haberlerinin çoğu sağlıkla ilgilidir. Birkaç sözcük çok iş görür.',soz(('disease','diziiz','hastalık'),('medicine','medisin','ilaç; tıp'),('treatment','triitmınt','tedavi'),('cure','kyur','çare, iyileştirmek'),('vaccine','veksiin','aşı'))),
 a('**Medicine** iki anlamlıdır. Study medicine “tıp okumak”, take medicine “ilaç almak” demektir.'),
 a('Sonuç anlatan sözler:',tab([['succeed [sıksiid] başarmak','fail [feyl] başaramamak'],['work [vörk] işe yaramak','stop working çalışmaz olmak'],['go on [gou on] sürdürmek','give up [giv ap] vazgeçmek']],w=(152,152))),
 a('**Blind** [blaynd] görme engelli, **healthy** [helti] sağlıklı demek.'),
 b('Birlikte: “The treatment works.”','treatment: tedavi','works: işe yarar','Tedavi işe yarıyor.')],
 K('“She studies medicine.” ne demek?','Tıp okuyor.',('İlaç alıyor.','İlaç almak take medicine olurdu.'),('Hasta oldu.','Hastalık disease olurdu. Burada study var.'),'study ile medicine tıp anlamına gelir.'),
 [a('Yanındaki fiile bak, anlamı o seçer.',cum([[('study',B1,'okumak'),('medicine',B3,'tıp')],[('take',B1,'almak'),('medicine',B2,'ilaç')]]))],
 K('“They didn’t give up.” Ne yapmadılar?','vazgeçmediler',('başarmadılar','Başarmak succeed olurdu.'),('denemediler','Denemek try ya da test olurdu.'),'give up: vazgeçmek.')),
P(A1,'invent mi, discover mı?',[
 a('Telefonu düşün. Eskiden dünyada telefon **yoktu**. Biri düşündü, yaptı. Bu bir **icattır**.'),
 a('Şimdi bir adayı düşün. Ada zaten **vardı**, kimse bilmiyordu. Biri buldu. Bu bir **keşiftir**.'),
 a('İngilizcede iki ayrı fiil vardır.',tab([['yoktu, yapıldı','invent [invent]','telephone'],['vardı, bulundu','discover [diskavır]','penicillin']],['durum','fiil','örnek'],w=(105,115,90))),
 a('Penisilin bir küfün ürettiği maddedir. Doğada zaten vardı, bu yüzden **discover** denir.'),
 a('Adları: **invention** [invenşın] icat, **discovery** [diskavıri] keşif. Kişi: **inventor** [inventır] mucit.'),
 b('Birlikte: radio, yeni bir gezegen','radio: doğada yoktu → invent','gezegen: zaten vardı → discover')],
 K('Bir bilim insanı yeni bir kelebek türü buldu. Hangi fiil?','discover',('invent','Kelebeği insan yapmadı. Doğada zaten vardı.'),('fail','Fail başaramamak demek.'),'vardı, bulundu: discover.'),
 [a('Tek soru sor: O şey insan olmasaydı da olur muydu?',tab([['evet, olurdu','discover'],['hayır, olmazdı','invent']],w=(140,130)))],
 K('Buzdolabı için hangi fiil uygun?','invent',('discover','Buzdolabı doğada durmuyordu; birileri yaptı.'),('observe','Observe gözlemlemek demek.'),'yoktu, yapıldı: invent.')),
P(A2,'Geçmiş zaman: sona -ed',[
 a('Bilim insanlarının hayatı geçmişte kaldı. Bu yüzden metinlerin çoğu **geçmiş zamandadır**.'),
 a('Türkçede “-dı” ekleriz: buldu, çalıştı. İngilizcede çoğu fiilin sonuna **-ed** gelir.',cum([[('discover',B1,'bul-'),('ed',B2,'-du')],[('invent',B1,'icat et-'),('ed',B2,'-ti')]])),
 a('Kişi değişse de ek değişmez: I worked, she worked, they worked. (çalıştım, çalıştı, çalıştılar)'),
 a('Zamanı gösteren sözler: **in 1928** (1928’de), **last year** (geçen yıl), **ten years ago** [ıgou] (on yıl önce).'),
 b('Birlikte: “He discovered penicillin in 1928.”','discovered: keşfetti','in 1928: 1928 yılında','Penisilini 1928’de keşfetti.')],
 K('Boşluğa ne gelir? She ---- a new machine in 1990.','invented',('invents','1990 geçmişte. Fiil geçmiş hâlde olmalı.'),('inventing','-ing tek başına bu cümlenin fiili olamaz.'),'1990 geçmiş, sona -ed geldi.'),
 [a('Önce zaman sözünü yuvarlak içine al. Geçmişteyse -ed ara.',cum([[('in 1990',B2,'geçmiş'),('→',None,None),('invented',B1,'-ed')]]))],
 K('“They worked for ten years.” ne demek?','On yıl çalıştılar.',('On yıl çalışacaklar.','Gelecek zaman will ile kurulur.'),('Şimdi çalışıyorlar.','Şu an süren işte -ing olurdu.'),'worked: çalıştılar.')),
P(A2,'Kendisi değişen fiiller',[
 a('Bazı fiiller -ed almaz, **kendileri değişir**. Kuralı yoktur, sık çıkanlar ezberlenir.'),
 a('Bilim metinlerinde en çok bunlar geçer.',tab([['win','won [van]','kazandı'],['find','found [faund]','buldu'],['get','got [gat]','aldı'],['make','made [meyd]','yaptı'],['go','went [vent]','gitti'],['write','wrote [rout]','yazdı'],['see','saw [so]','gördü']],['yalın','geçmiş','Türkçe'],w=(75,125,95))),
 a('“-dı, idi” anlamı için **was** [vaz], çoklarda **were** [vör] kullanılır: He was a doctor. (Doktordu.)'),
 a('Doğmak: **was born** [vaz born]. He was born in 1946. (1946’da doğdu.)'),
 b('Birlikte: “She won a prize in 2010.”','won: kazandı (win)','prize [prayz]: ödül','2010’da bir ödül kazandı.')],
 K('“find” fiilinin geçmişi hangisi?','found',('finded','Find -ed almaz, kendisi değişir.'),('finds','Finds geniş zamandır: bulur.'),'find, found olur.'),
 [a('Çiftleri yüksek sesle oku: win-won, find-found, get-got. Kulağın alışır.',cum([[('win',B1,'kazan'),('won',B2,'kazandı')],[('find',B1,'bul'),('found',B2,'buldu')]]))],
 K('“He was born in Mardin.” ne demek?','Mardin’de doğdu.',('Mardin’de öldü.','Ölmek die, öldü died olurdu.'),('Mardin’e gitti.','Gitti went olurdu.'),'was born: doğdu.')),
P(A2,'did ile soru ve olumsuzluk',[
 a('“Kazandı mı?” ve “Kazanmadı” demek için yardımcı bir sözcük gerekir: **did** [did].'),
 a('Did geçmişi **kendi üstüne alır**. Bu yüzden fiil yalın hâline döner.',tab([['She won.','Kazandı.'],['Did she win?','Kazandı mı?'],['She didn’t win.','Kazanmadı.']],['İngilizce','Türkçe'],w=(150,130))),
 a('Won gitti, win geldi. “Did she won?” yanlıştır, geçmiş iki kez söylenmiş olur.'),
 a('Kısa cevap da did ile verilir: Yes, she did. / No, she didn’t [didınt].'),
 a('Was varsa did gerekmez, was başa geçer: **Was** he a doctor? (Doktor muydu?) Where **was** she born? (Nerede doğdu?)'),
 b('Birlikte: “Did they find a cure?”','did: geçmiş zaman sorusu','find: bulmak (yalın)','cure: çare','Bir çare buldular mı?')],
 K('Boşluğa ne gelir? Did he ---- the telephone?','invent',('invented','Did geçmişi gösterdi; fiil yalın kalır.'),('invents','Did’den sonra fiile hiçbir ek gelmez.'),'did varsa fiil yalın.'),
 [a('Geçmiş işareti bir tanedir, el değiştirir. Did aldıysa fiilde kalmaz.',cum([[('did',B2,'geçmiş burada'),('he',BY,None),('invent',B1,'yalın')]]))],
 K('“Did it work?” sorusuna olumsuz kısa cevap?','No, it didn’t.',('No, it wasn’t.','Soru was ile değil did ile başladı.'),('No, it doesn’t.','Doesn’t geniş zamandır; soru geçmişte.'),'did ile sorulan did ile cevaplanır.')),
P(A2,'Zaman şeridi: hangisi önce?',[
 a('Bir hayat hikâyesi okurken yıllar karışır. En iyi yol, yılları alt alta yazmaktır.'),
 a('Marie Curie’nin hayatından dört an:',zaman(('1867','She was born in Warsaw.'),('1903','She won the Nobel Prize in Physics.'),('1911','She won the Nobel Prize in Chemistry.'),('1934','She died.'))),
 a('Physics [fiziks] fizik, chemistry [kemıstri] kimya, died [dayd] öldü. Warsaw, Varşova’dır.'),
 a('Sıra sözleri:',soz(('first','först','ilk, önce'),('then','den','sonra'),('before','bifor','-den önce'),('after','eftır','-den sonra'),('later','leytır','daha sonra'))),
 b('Birlikte: “She won a prize in Chemistry after 1903.” Doğru mu?','kimya ödülü: 1911','after 1903: 1903’ten sonra','1911, 1903’ten sonra: doğru')],
 K('Şeride göre ilk ödülü hangi alandaydı?','fizik',('kimya','Kimya 1911’de. Ondan önce bir ödül daha var.'),('tıp','Tıp medicine olurdu, şeritte geçmiyor.'),'1903, 1911’den önce: Physics.'),
 [a('İki yılı yan yana koy. Küçük olan önce olmuştur.',cum([[('1903',B1,'önce'),('→',None,None),('1911',B3,'sonra')]]))],
 K('“She was born after 1903.” Şeride uyar mı?','Hayır, 1867’de doğdu.',('Evet, 1911’de doğdu.','1911 kimya ödülünün yılı.'),('Evet, 1903’te doğdu.','1903 fizik ödülünün yılı.'),'1867, 1903’ten önce. after değil before olurdu.')),
P(A3,'Şu an süren iş: am/is/are + -ing',[
 a('Bilim durmuyor. Şu anda bir yerde birileri aşı geliştiriyor. “-yor” ekini nasıl söyleriz?'),
 a('İki parça gerekir: **am / is / are** ve fiilin sonunda **-ing**.',cum([[('They',B1,'onlar'),('are',B2,'yardımcı'),('testing',B3,'deniyor')],[('a new robot',BY,'yeni bir robotu')]])),
 a('Biri eksik olursa cümle bozulur. “They testing” ya da “They are test” yanlıştır.'),
 a('Zaman sözleri:',soz(('now','nau','şimdi'),('right now','rayt nau','tam şu an'),('at the moment','et dı moumınt','şu anda'),('these days','diiz deyz','bu günlerde'),('still','stil','hâlâ'))),
 a('Sık geçen iki fiil: **develop** [divelıp] geliştirmek, **work on** [vörk on] üzerinde çalışmak.'),
 b('Birlikte: “She is working on a vaccine now.”','she is … -ing: o …yor','working on: üzerinde çalışıyor','vaccine: aşı','Şimdi bir aşı üzerinde çalışıyor.')],
 K('Boşluğa ne gelir? He ---- a new game now.','is developing',('developed','Now var, iş sürüyor. Developed bitmiş iş için.'),('developing','Bir parça eksik: am, is ya da are.'),'now: is + -ing.'),
 [a('İki parçalı bir kilit gibi düşün. İkisi birden takılmalı.',cum([[('is',B2,'1. parça'),('develop + ing',B3,'2. parça')]]))],
 K('“They are looking for a cure.” İş bitti mi?','Hayır, hâlâ arıyorlar.',('Evet, buldular.','Buldular found olurdu.'),('Daha başlamadılar.','Are looking şu an aradıklarını söyler.'),'look for: aramak; are + -ing süren iş.')),
P(A3,'Bitti mi, sürüyor mu?',[
 a('Sınav sorularının çoğu bu ayrımı ölçer. Aynı metinde ikisi birden bulunabilir.'),
 a('Yan yana görelim.',tab([['last year','now'],['in 1876','at the moment'],['ten years ago','these days'],['invented, won','is / are … -ing']],['bitti','sürüyor'],w=(145,145))),
 b('Birlikte: “We ---- a car last year. Now we ---- a plane.” (make)','last year → bitti → made','now → sürüyor → are making','We made a car … we are making a plane.'),
 a('Bir de **henüz bulunmadı** var: They **haven’t found** it **yet**. (Henüz bulmadılar.) Yet [yet] “henüz” demek.'),
 a('Haven’t + üçüncü hâl, “şu ana kadar olmadı” anlatır. Found hem ikinci hem üçüncü hâldir.')],
 K('“Last month they collected water. Now they are comparing the results.” Hangisi sürüyor?','karşılaştırma',('su toplama','Last month geçen ay demek; collected bitmiş.'),('ikisi de','Birinin yanında last month var.'),'now ve are comparing süren işi gösterir.'),
 [a('Her cümlenin yanına bir işaret koy.',tab([['last month, collected','✓ bitti'],['now, are comparing','… sürüyor']],w=(180,110)))],
 K('“They haven’t finished yet.” ne demek?','Henüz bitirmediler.',('Dün bitirdiler.','Olumsuz var: haven’t.'),('Hiç başlamadılar.','Bitirmek finish; başlamak start olurdu.'),'yet: henüz.')),
P(A4,'Metinlerde sık geçen sözler',[
 a('Sorulardaki metinler hep aynı sözleri kullanır. Birkaçını önceden tanıyalım.'),
 a('İnsanlar ve çalışma:',soz(('team','tiim','ekip'),('alone','ıloun','yalnız'),('share','şer','paylaşmak'),('mistake','misteyk','hata'),('behaviour','biheyvyır','davranış'))),
 a('Deney metinleri:',soz(('same','seym','aynı'),('different','difrınt','farklı'),('seed','siid','tohum'),('soil','soyl','toprak'),('taste','teyst','tatmak'),('drawing','droing','çizim'))),
 a('Kaç kez, ne kadar? **Once** [vans] bir kez, **more than** [mor den] -den çok. **More than once**: birden çok kez.'),
 a('“Daha” anlamını sondaki **-er** de verir: long (uzun) → longer (daha uzun), tall → taller (daha uzun boylu).'),
 a('**19th century** [nayntiint sençıri] 19. yüzyıldır: 1801 ile 1900 arası. Yani yılların çoğu 18 ile başlar.'),
 b('Birlikte: “The second plant is taller than the first one.”','second [sekınd]: ikinci','taller than: -den daha uzun','first one: birincisi','İkinci bitki birinciden daha uzun.')],
 K('1847 hangi yüzyıldadır?','19th century',('18th century','18. yüzyıl 1701 ile 1800 arasıdır.'),('20th century','20. yüzyıl 1901 ile başlar.'),'1847, 1801 ile 1900 arasında.'),
 [a('Yüzyılları yan yana koy.',tab([['1701 – 1800','18th'],['1801 – 1900','19th'],['1901 – 2000','20th']],['yıllar','century'],w=(140,110)))],
 K('“She won the prize more than once.” Kaç kez kazanmış?','birden çok kez',('yalnız bir kez','Bu, once olurdu; önünde more than var.'),('hiç','Won kazandı demek.'),'more than once: birden çok.')),
P(A4,'Soru sözcükleri ve cevabı olmayan soru',[
 a('Soru cümlesi de İngilizcedir. İlk sözcüğü tanırsan ne aradığını bilirsin.',soz(('Who','hu','kim'),('What','vat','ne'),('When','ven','ne zaman'),('Where','ver','nerede'),('Why','vay','neden'),('How long','hau long','ne kadar süre'))),
 a('Sınavda şöyle sorulur: Which question does **NOT** have an answer in the text? (Hangi sorunun cevabı metinde **yok**?)'),
 a('Kısa bir metin: “Arif was born in Sivas. He made his first robot in 2015 because he wanted to help farmers.”'),
 b('Metni çevirelim.','Arif Sivas’ta doğdu.','İlk robotunu 2015’te yaptı','çünkü çiftçilere yardım etmek istedi.'),
 a('Şimdi soruları tek tek dene.',tab([['Where was he born?','Sivas ✓'],['When did he make it?','2015 ✓'],['Why did he make it?','farmers ✓'],['How old is he?','yok ✗']],['soru','cevap'],w=(180,110))),
 a('Cevabı olmayan sonuncusu: How old [hau old] yaş sorar. Metinde yaşı yazmıyor.')],
 K('“He lives in Ankara with his son.” Hangi sorunun cevabı YOK?','When did he move there?',('Where does he live?','Cevabı var: Ankara.'),('Who does he live with?','Cevabı var: oğluyla (son [san]: oğul).'),'taşındığı zaman yazmıyor.'),
 [a('Her soruyu tek Türkçe sözcüğe indir, sonra metinde ara.',tab([['Where','yer: Ankara'],['Who','kişi: oğlu'],['When','zaman: ?']],w=(110,160)))],
 K('Cevap “Because it was cheap.” Soru hangi sözcükle başlar?','Why',('Who','Who kişi sorar.'),('When','When zaman sorar.'),'because, neden sorusuna cevaptır.')),
P(A4,'Hepsi birlikte: tablo ve şıklar',[
 a('Son olarak bir tablo sorusu çözelim.',tab([['Bell','1847','telephone'],['Fleming','1881','penicillin'],['Sancar','1946','DNA repair']],['name','born','work'],w=(95,75,130))),
 a('Repair [riper] onarım demek. Aziz Sancar, hücrenin bozulan DNA’sını nasıl onardığını araştırdı.'),
 a('Soru: Which of the following is **CORRECT**? Bir tek şık tabloya uyar.'),
 b('Şık: “Fleming was born before Bell.”','Fleming 1881, Bell 1847','before: önce','1881 daha sonra, uymuyor ✗'),
 b('Şık: “Bell is famous for an invention.”','famous for [feymıs for]: …ile ünlü','telephone: bir icat','uyuyor ✓'),
 a('**Nereden başlarım?** 1) Kökte NOT var mı? 2) Yılların ve now, last gibi sözlerin altını çiz. 3) Her şıkka kanıt ara.')],
 K('Tabloya göre hangisi doğru?','Sancar was born after Fleming.',('Bell discovered penicillin.','Penicillin Fleming’in satırında.'),('Fleming was born in 1847.','1847 Bell’in doğum yılı.'),'1946, 1881’den sonra.'),
 [a('Şıktaki kişinin satırına git, öteki kutuya bak.',cum([[('Sancar',B1,'1946'),('after',B2,'sonra'),('Fleming',B3,'1881')]]))],
 K('Tabloda 1900’den sonra doğan kim?','Sancar',('Bell','Bell 1847’de doğmuş.'),('Fleming','Fleming 1881’de doğmuş.'),'yalnız 1946, 1900’den sonra.')),
]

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
A1,A2,A3,A4='Ev işi sözcükleri','Zorunlu mu, değil mi?','Sorumluluk ve duygular','Sınavdaki gibi'
parca=[
P(A1,'İngilizce cümle ve fiildeki -s',[
 a('Ünitenin adı **chores** [çorz]: ev işleri. Evde her gün yaptığın işleri İngilizce anlatacağız.'),
 a('Köşeli ayraç içindeki yazı **okunuştur**, yaklaşıktır: cook [kuk] yemek pişirmek.'),
 a('İngilizcede önce **kişi**, sonra **iş**, sonra gerisi gelir.',cum([[('I',B1,'ben'),('clean',B2,'temizlerim'),('the room',B3,'odayı')]])),
 a('Kişiler:',soz(('I','ay','ben'),('you','yu','sen, siz'),('he / she','hi / şi','o (erkek / kadın)'),('we','vi','biz'),('they','dey','onlar'))),
 a('Yapan **tek bir başkasıysa** (he, she, Ali, my mother) fiile **-s** eklenir: She clean**s** the room.'),
 a('Olumsuzda **don’t** [dont], tek kişide **doesn’t** [dazınt] kullanılır: He doesn’t cook. (Yemek pişirmez.)'),
 b('Birlikte: “My father cooks.”','my father [may fadır]: babam','cooks: pişirir (tek kişi, -s aldı)','Babam yemek pişirir.')],
 K('Boşluğa ne gelir? My sister ---- the room.','cleans',('clean','My sister tek bir kişi, yani she. Fiil bir ek ister.'),('cleaning','-ing tek başına bu cümlenin fiili olamaz.'),'tek kişi, fiil -s aldı.'),
 [a('Kişiyi parmağınla say. Bir başkası, tek kişi: -s var. Ben, sen, biz, onlar: -s yok.',tab([['I, you, we, they','clean'],['he, she, my sister','cleans']],['kim?','fiil'],w=(170,100)))],
 K('“They don’t cook.” ne demek?','Onlar yemek pişirmez.',('Onlar yemek pişirir.','Don’t cümleyi olumsuz yapar.'),('O yemek pişirmez.','“O” he ya da she olurdu; ayrıca doesn’t gelirdi.'),'they onlar, don’t olumsuz.')),
P(A1,'Mutfaktaki işler',[
 a('Mutfaktan başlayalım. Yemekten önce sofra kurulur, sonra bulaşık yıkanır.'),
 a('Sırasıyla:',soz(('cook dinner','kuk dinır','akşam yemeği pişirmek'),('set the table','set dı teybıl','sofrayı kurmak'),('wash the dishes','voş dı dişiz','bulaşık yıkamak'),('load the dishwasher','loud dı dişvoşır','bulaşık makinesini doldurmak'),('take out the garbage','teyk aut dı garbiç','çöpü çıkarmak'))),
 a('“Bulaşık yıkamak” için **do the dishes** ve **do the washing-up** da denir. Üçü aynı iştir.'),
 a('Eşyalar işi ele verir: plate [pleyt] tabak, fork [fork] çatal, glass [gles] bardak, bin [bin] çöp kutusu.'),
 a('Dikkat: Tabak iki işte de geçer. Tabaklar **temizse** ve masaya konuyorsa set the table, **kirliyse** wash the dishes.',tab([['clean [kliin] temiz','set the table'],['dirty [dörti] kirli','wash the dishes']],['plates','iş'],w=(150,140))),
 b('Birlikte: “She puts the glasses on the table.”','puts: koyar','glasses: bardaklar','on the table: masanın üstüne','iş: set the table')],
 K('“The plates are dirty.” Hangi iş gerekir?','wash the dishes',('set the table','Sofra temiz tabakla kurulur. Dirty kirli demek.'),('take out the garbage','Garbage çöp demek; tabak çöpe atılmaz.'),'kirli tabak yıkanır.'),
 [a('Yemeği bir çizgi gibi düşün.',akis(('cook dinner',B1,'pişir'),('set the table',B3,'temiz tabak'),('wash the dishes',B2,'kirli tabak')))],
 K('“The bin is full.” (Çöp kutusu dolu.) Hangi iş gerekir?','take out the garbage',('cook dinner','Cook dinner akşam yemeği pişirmek.'),('set the table','Set the table sofra kurmak.'),'dolan çöp dışarı çıkarılır.')),
P(A1,'Oda, çamaşır ve temizlik',[
 a('Şimdi odalara geçelim.',soz(('make the bed','meyk dı bed','yatağı toplamak'),('tidy up','taydi ap','toplamak, düzeltmek'),('mop the floor','map dı flor','yeri silmek'),('vacuum','vekyum','süpürmek (elektrikli)'),('dust the shelves','dast dı şelvz','rafların tozunu almak'))),
 a('Çamaşır işi sırayla gider.',akis(('do the laundry',B1,'çamaşır yıka'),('hang out the laundry',B3,'as'),('do the ironing',B2,'ütüle'))),
 a('Okunuşları: laundry [londri], hang out [heng aut], ironing [ayırning]. Iron [ayırn] ütü demek.'),
 a('**Do** da **make** de “yapmak” demektir. Yerleri değişmez: **make** the bed ama **do** the laundry. Sözle birlikte ezberlenir.'),
 a('**Messy** [mesi] dağınık, **tidy** [taydi] toplu demek. Biri ötekinin zıttı.'),
 b('Birlikte: “I vacuum the carpet.”','vacuum: süpürürüm','carpet [karpıt]: halı','Halıyı süpürürüm.')],
 K('“Your room is messy.” Ne yapmalısın?','tidy it up',('iron it','Oda ütülenmez. Iron ütü yapmak.'),('cook it','Cook pişirmek demek.'),'dağınık oda toplanır.'),
 [a('Dağınık odayı ve toplu odayı yan yana düşün.',cum([[('messy',B2,'dağınık'),('→',None,None),('tidy up',BY,'topla'),('→',None,None),('tidy',B3,'toplu')]]))],
 K('Yastık (pillow) ve battaniye (blanket) hangi işi anlatır?','make the bed',('mop the floor','Mop the floor yeri silmek demek.'),('do the ironing','Ironing ütü yapmak demek.'),'ikisi yatakta durur; yatak toplanır.')),
P(A1,'Dışarıdaki işler ve sıklık',[
 a('Bahçede ve dışarıda yapılanlar:',soz(('water the plants','votır dı plents','bitkileri sulamak'),('feed the cat','fiid dı ket','kediyi beslemek'),('walk the dog','volk dı dog','köpeği gezdirmek'),('mow the lawn','mou dı lon','çimleri biçmek'),('rake the leaves','reyk dı liivz','yaprakları tırmıklamak'))),
 a('**Water** hem “su” hem “sulamak”, **dust** hem “toz” hem “toz almak”tır. İşi anlatıyorsa fiildir.'),
 a('Ne sıklıkta yapıldığını şu sözler söyler.',tab([['every day [evri dey]','her gün'],['once a week [vans ı viik]','haftada bir'],['twice a week [tvays]','haftada iki'],['on Sundays [san-deyz]','pazar günleri']],['söz','anlamı'],w=(180,115))),
 a('Günler çizelgelerde çıkar: Monday pazartesi, Tuesday salı, Wednesday çarşamba, Thursday perşembe, Friday cuma, Saturday cumartesi, Sunday pazar.'),
 b('Birlikte: “He walks the dog twice a week.”','walks the dog: köpeği gezdirir','twice a week: haftada iki kez','Köpeği haftada iki kez gezdirir.')],
 K('“I water the plants every day.” Ne sıklıkta suluyor?','her gün',('haftada bir','Haftada bir once a week olurdu.'),('pazar günleri','Pazar günleri on Sundays olurdu.'),'every day: her gün.'),
 [a('Yedi günlük takvimde kaç kutu boyarsın?',tab([['every day','7'],['twice a week','2'],['once a week','1']],['söz','boyalı gün'],w=(150,120)))],
 K('“Feed the cat” ne demek?','kediyi beslemek',('kediyi gezdirmek','Gezdirmek walk olurdu.'),('kediyi yıkamak','Yıkamak wash olurdu.'),'feed: beslemek.')),
P(A2,'have to ve must: zorunda olmak',[
 a('Yarın sınav var. Ders çalışmak **zorundasın**. İngilizcede bunu **have to** [hev tu] anlatır.',cum([[('I',B1,'ben'),('have to',B2,'zorundayım'),('study',B3,'çalışmak')]])),
 a('Have tek başına “sahip olmak” demektir. Ama **have to** birlikte yeni bir anlam taşır: -mek zorunda olmak.'),
 a('He, she ya da tek kişide **has to** [hez tu] olur: She **has to** cook.'),
 a('**Must** [mast] çok yakın anlamlıdır ve hiç değişmez: I must, she must. Kural levhalarında sık çıkar.'),
 a('İkisinden sonra da fiil **yalındır**, -s almaz: He has to **go**, he must **go**.'),
 b('Birlikte: “Ali has to clean his room.”','has to: zorunda (Ali tek kişi)','clean his room: odasını temizlemek','Ali odasını temizlemek zorunda.')],
 K('Boşluğa ne gelir? My mother ---- work today.','has to',('have to','Have to; I, you, we, they iledir. My mother tek kişi.'),('musts','Must hiç ek almaz.'),'my mother = she, she has to.'),
 [a('-s işini has üstlenir, fiil yalın kalır.',cum([[('She',B1,'o'),('has to',B2,'-s burada'),('work',B3,'yalın')]]))],
 K('“We must wash our hands.” ne demek?','Ellerimizi yıkamalıyız.',('Ellerimizi yıkadık.','Yıkadık washed olurdu; must zorunluluk bildirir.'),('Ellerimizi yıkamayı severiz.','Severiz like olurdu.'),'must: -meli, zorunlu.')),
P(A2,'don’t have to: gerek yok',[
 a('Bugün tatil. Erken kalkmak zorunda **değilsin**. İstersen kalkarsın, kimse seni zorlamaz.'),
 a('Bunun İngilizcesi **don’t have to**: “gerek yok, zorunda değil”.',cum([[('You',B1,'sen'),('don’t have to',B2,'gerek yok'),('get up',B3,'kalkmak')]])),
 a('Tek kişide **doesn’t have to**: He doesn’t have to cook. (Yemek yapmasına gerek yok.)'),
 a('**Mustn’t** [masınt] ise bambaşkadır: **yasak**, sakın yapma. You mustn’t touch the iron. (Ütüye dokunma!)'),
 a('Üçünü yan yana görelim.',tab([['have to / must','zorunlu'],['don’t have to','gerek yok, serbest'],['mustn’t','yasak']],['kalıp','anlamı'],w=(145,150))),
 b('Birlikte: “Dinner is ready. You ---- cook.”','dinner is ready: yemek hazır','pişirmek yasak mı? Hayır','pişirmeye gerek yok','cevap: don’t have to')],
 K('“You don’t have to come.” ne demek?','Gelmene gerek yok.',('Gelmen yasak.','Yasak mustn’t olurdu.'),('Gelmek zorundasın.','Zorunluluk have to olurdu; burada don’t var.'),'istersen gelirsin, zorunlu değil.'),
 [a('Trafik ışığı gibi düşün.',tab([['mustn’t','kırmızı: dur, yapma'],['don’t have to','yeşil: sen bilirsin']],w=(130,170))),a('Biri yolu kapatır, öteki seni serbest bırakır.')],
 K('Boşluğa ne gelir? The oven is hot. You ---- touch it.','mustn’t',('don’t have to','Bu “gerek yok” demek. Sıcak fırında yasak gerekir.'),('must','Must zorunluluktur; sıcak fırına dokunulmaz.'),'oven [avın] fırın; sıcak, dokunmak yasak.')),
P(A3,'responsible for: …den sorumlu',[
 a('Her evde işler paylaşılır. Çöp senin işinse, çöpten **sen sorumlusun**.'),
 a('**Responsible** [rispansıbıl] sorumlu demek. “…den” anlamını ardındaki **for** [for] verir.',cum([[('I am',B1,'ben -im'),('responsible',B2,'sorumlu'),('for',B2,'-den')],[('the garbage',B3,'çöp')]])),
 a('For’dan sonra iş gelirse fiile **-ing** eklenir: responsible for cook**ing** (yemek pişirmekten sorumlu).'),
 a('Aynı şeyi söylemenin başka yolları: He is **in charge of** [in çarc ov] cooking. / It’s his **responsibility** [rispansıbiliti].'),
 a('Paylaşma sözleri: **share** [şer] paylaşmak, **take turns** [teyk törnz] sırayla yapmak, **fair** [fer] adil.'),
 b('Birlikte: “Who is responsible for the plants?”','who: kim','responsible for: …den sorumlu','plants: bitkiler','Bitkilerden kim sorumlu?')],
 K('Boşluğa ne gelir? She is responsible ---- the cat.','for',('to','Türkçedeki -den eki burada for ile verilir.'),('and','And “ve” demek; sorumlu olduğu şeyi bağlamaz.'),'responsible for birlikte gezer.'),
 [a('İki sözcüğü tek sözcük gibi, birlikte söyle: responsible-for.',cum([[('responsible for',B2,'…den sorumlu')],[('the cat',B3,'kedi'),('cooking',B3,'yemek yapmak')]]))],
 K('“My father is in charge of cooking.” Baba ne yapıyor?','yemek pişiriyor',('çöpü çıkarıyor','Çöp garbage olurdu.'),('alışverişten sorumlu','Alışveriş shopping olurdu.'),'in charge of: …den sorumlu.')),
P(A3,'Sevdiğim ve katlanamadığım işler',[
 a('Bazı işleri seversin, bazılarını hiç sevmezsin. Duyguyu anlatan sözler bir merdiven gibidir.'),
 a('Yukarıdan aşağı:',tab([['love [lav], enjoy [incoy]','çok severim'],['like [layk]','severim'],['don’t mind [dont maynd]','benim için sorun değil'],['hate [heyt]','nefret ederim'],['can’t stand [kent stend]','katlanamam']],['söz','anlamı'],w=(170,135))),
 a('Bu ünitede bu sözlerden sonraki fiil **-ing** alır: I like cook**ing**. (Yemek pişirmeyi severim.)'),
 a('**Don’t mind** en çok yanılttıran sözdür. İçinde don’t var ama “sevmiyorum” demez. “Yaparım, sorun değil” demektir.'),
 b('Birlikte: “I don’t mind dusting, but I can’t stand ironing.”','dusting: toz almak, sorun değil','but: ama','ironing: ütü, katlanamıyor','Sevmediği iş: ütü')],
 K('“She doesn’t mind cooking.” Hangisi doğru?','Yemek pişirmek ona sorun olmaz.',('Yemek pişirmekten nefret eder.','Nefret hate olurdu.'),('Hiç yemek pişirmez.','Doesn’t mind yapmadığını söylemez, yakınmadığını söyler.'),'don’t / doesn’t mind: sorun değil.'),
 [a('Yüzünü düşün: love gülen, don’t mind düz, hate asık bir yüzdür.',cum([[('love',B3,'gülen'),('don’t mind',BY,'düz'),('hate',B2,'asık')]]))],
 K('Boşluğa ne gelir? I hate ---- the floor.','mopping',('mop','Hate’ten sonraki fiil -ing alır.'),('mopped','Mopped geçmiş zaman; burada genel bir duygu var.'),'hate + -ing: mopping.')),
P(A3,'Yardım istemek ve cevap vermek',[
 a('Evde en çok duyulan söz: “Bana yardım eder misin?” İngilizcesi **Can you help me?** [ken yu help mi]'),
 a('Kabul: **Sure** [şur] (tabii), **Of course** [ov kors] (elbette). Geri çevirme: **I’m sorry, but I can’t.** (Üzgünüm ama yapamam.)'),
 a('Geri çeviren kişi çoğu zaman bir neden söyler. Neden genellikle **have to** ile kurulur.',kon('Can you help me with the dishes?','I’m sorry, but I can’t. I have to study.','OK. No problem.')),
 a('Öneri için **should** [şud] kullanılır: You should make a plan. (Bir plan yapmalısın, iyi olur.)'),
 b('Birlikte: “Can you set the table, please?”','can you: …ebilir misin','set the table: sofrayı kurmak','please [pliiz]: lütfen','Sofrayı kurar mısın lütfen?')],
 K('A: “Can you help me?” B: “---- I have to go now.” Boşluğa ne gelir?','I’m sorry, but I can’t.',('Sure, I can.','Gitmek zorunda olduğunu söylüyor; yardım edemez.'),('Thank you.','Yardım isteyen A; B’nin teşekkür edeceği bir şey yok.'),'gitmek zorunda; kibarca geri çeviriyor.'),
 [a('Boşluğun ardındaki cümleyi oku. Bir engel mi söylüyor, yoksa “hemen geliyorum” mu diyor?',tab([['I have to go now.','engel → hayır'],['I’m coming.','geliyorum → evet']],w=(150,150)))],
 K('“You should help your brother.” Bu ne?','bir öneri',('bir yasak','Yasak mustn’t ile söylenir.'),('geçmişte olmuş bir iş','Fiil geçmiş zamanda değil; should öneridir.'),'should öneri bildirir.')),
P(A4,'Metinlerde sık geçen sözler',[
 a('Sorulardaki metinler hep aynı sözleri kullanır. Birkaçını önceden tanıyalım.'),
 a('Kim yapıyor?',soz(('everybody','evribadi','herkes'),('nobody','noubadi','hiç kimse'),('together','tıgedır','birlikte'),('alone','ıloun','yalnız'),('parents','perınts','anne baba'))),
 a('Nasıl biri, ne durumda?',soz(('lazy','leyzi','tembel'),('selfish','selfiş','bencil'),('busy','bizi','meşgul'),('allergic to','ılörcik tu','-e alerjisi olan'),('obligation','abligeyşın','zorunluluk'))),
 a('Sıra ve saat: **before** [bifor] -den önce, **after** [eftır] -den sonra, **finish** [finiş] bitirmek.'),
 a('Sayı: **half** [haf] yarısı, **fewer than** [fyuır den] -den daha az, **more than** [mor den] -den daha çok, **most** [moust] çoğu.'),
 b('Birlikte: “Nobody helps her. She cleans the kitchen alone.”','nobody: hiç kimse','kitchen [kiçın]: mutfak','alone: yalnız','Ona kimse yardım etmiyor. Mutfağı yalnız temizliyor.')],
 K('“We cook together.” ne demek?','Birlikte yemek pişiririz.',('Yalnız yemek pişiririm.','Yalnız alone olurdu; ayrıca we “biz” demek.'),('Hiç kimse pişirmez.','Hiç kimse nobody olurdu.'),'together: birlikte.'),
 [a('İkisini zıt düşün.',cum([[('alone',B2,'tek kişi'),('together',B3,'hep birlikte')]]))],
 K('20 kişilik sınıfta 9 kişi ütüyü seçmiş. Hangisi doğru?','fewer than half',('more than half','20’nin yarısı 10. 9, 10’dan çok mu?'),('nobody','Nobody hiç kimse demek; 9 kişi seçmiş.'),'9, yarıdan (10) az.')),
P(A4,'Çizelge okumak: kim, ne, ne zaman',[
 a('Sınavda iş çizelgesi verilebilir. Üç sütunu olur: kişi, iş, gün. Önce başlıkları oku.'),
 a('Bir örnek:',tab([['Can','do the ironing','Monday'],['Suzan','feed the cat','Tuesday'],['Father','cook dinner','Friday']],['who','chore','day'],w=(75,130,95))),
 a('Şık bir cümledir. Cümledeki **kişiyi** bul, o satıra git, öteki iki kutuyu karşılaştır.'),
 b('Şu şıkkı deneyelim: “Suzan has to iron the clothes.”','kişi: Suzan, ikinci satır','işi: feed the cat','iron the clothes Can’ın işi','kişi yanlış, elendi'),
 b('Bir de şu: “Father is responsible for the meal on Friday.”','kişi: Father, üçüncü satır','meal [miil]: yemek = cook dinner','gün: Friday, uyuyor','doğru'),
 a('Şıkta aynı sözcük aranmaz. **Aynı anlam** aranır: cook dinner yerine meal yazılabilir.')],
 K('Aynı çizelgeye göre Can hangi gün çalışıyor?','Monday',('Tuesday','Tuesday Suzan’ın günü.'),('Friday','Friday babanın günü.'),'Can’ın satırında Monday yazıyor.'),
 [a('Parmağını kişinin adına koy, sağa doğru kaydır.',cum([[('Can',B1,'kişi'),('ironing',B2,'iş'),('Monday',B3,'gün')]]))],
 K('Aynı çizelgede hayvana bakan kim?','Suzan',('Can','Can ütü yapıyor.'),('Father','Baba yemek pişiriyor.'),'feed the cat Suzan’ın işi.')),
P(A4,'Hepsi birlikte: konuşma ve boşluk',[
 a('Bir konuşmada soru boş bırakılmış. Cevaba bakıp soruyu bulacağız.',kon('----','I do it twice a week.','Do you like it?','No, I can’t stand it!')),
 a('Sık çıkan sorular:',tab([['What chores do you do?','hangi işleri yaparsın?'],['How often …?','ne sıklıkta?'],['Who …?','kim?'],['Why …?','neden?'],['Which one …?','hangisi?']],['soru','ne sorar'],w=(160,145))),
 b('Boşluktan sonraki söz: “I do it twice a week.”','twice a week: haftada iki kez','bu bir sıklık','sıklık sorusu: How often … ?'),
 a('How often [hau ofın] sıklık sorar. Cevabında every day, once a week gibi sözler olur.'),
 a('Neden sorusunun (why [vay]) cevabı ise **because** [bikoz], çünkü ile başlar.')],
 K('Cevap “My sister does.” (Kız kardeşim.) Soru hangisi?','Who waters the plants?',('How often do you water the plants?','How often sıklık sorar; cevap bir kişi.'),('Why do you water the plants?','Why neden sorar; cevap because ile başlardı.'),'kişi sorusu Who ile başlar.'),
 [a('Cevabın türünü bul, soruyu eşleştir.',tab([['my sister','kişi → Who'],['once a week','sıklık → How often'],['because …','neden → Why']],w=(120,175)))],
 K('Cevap “Every morning.” (Her sabah.) Soru hangisi?','How often do you make your bed?',('Who makes the bed?','Who kişi sorar.'),('Which chore do you hate?','Which bir iş adı ister.'),'her sabah bir sıklıktır.')),
P(A4,'Hepsi birlikte: not kâğıdı ve NOT sorusu',[
 a('Buzdolabında bir not var. Cümle cümle okuyalım.'),
 b('“Dear Ege, you have to feed the cat. You don’t have to cook. I’ll bring pizza. Mum”','Sevgili Ege, kediyi beslemen gerek.','Yemek yapmana gerek yok.','Pizza getireceğim. Annen'),
 a('I’ll [ayl], **I will** kısaltmasıdır: “…ceğim”. Bring [bring] getirmek demek.'),
 a('Soru: Which of the following is **NOT** correct? Yani nota **uymayan** cümleyi arıyorsun.',tab([['Ege must feed the cat.','✓'],['Ege has to make dinner.','✗'],['Mum will bring food.','✓']],['şık','nota uyar mı?'],w=(190,115))),
 a('Uymayan ikincisi. Not “gerek yok” diyor, şık “zorunda” diyor. Cevap odur.'),
 a('**Nereden başlarım?** 1) Kökte NOT var mı bak. 2) Kişi ve işleri küçük bir tabloya yaz. 3) Her şıkka kanıt bul.')],
 K('Aynı nota göre Ege’nin görevi ne?','kediyi beslemek',('yemek yapmak','You don’t have to cook: gerek yok.'),('pizza almak','Pizzayı annesi getirecek.'),'you have to feed the cat.'),
 [a('Nottaki her cümlenin yanına kimin yapacağını yaz.',tab([['feed the cat','Ege'],['cook','kimse, gerek yok'],['bring pizza','Mum']],['iş','kim?'],w=(130,150)))],
 K('“Ege mustn’t cook.” Nota uyar mı?','Hayır, not yalnız gerek olmadığını söylüyor.',('Evet, ikisi aynı şey.','Mustn’t yasak demek. Notta yasak var mı?'),('Hayır, Ege yemek yapmak zorunda.','Notta don’t have to yazıyor; zorunlu değil.'),'gerek yok ile yasak farklıdır.')),
]

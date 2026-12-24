from ortak import *
import textwrap
_f=lambda s:s.replace("'",'’').replace(' p.m','\u00a0p.m').replace(' a.m','\u00a0a.m').replace('----','-\u2060-\u2060-\u2060-')
_n=[0]
def s(kok,d,y1,y2,evet,sekil=None):
    # doğru şıkkın yeri sırayla değişir; yanlışlar 'şık|açıklama'
    i=[1,0,2,2,1,0][_n[0]%6];_n[0]+=1;y=[y1.split('|'),y2.split('|')];k=[y[0][0],y[1][0]];k.insert(i,d)
    return q(kok,k,i,[y[0][1],y[1][1]],'Evet: '+evet,sekil)
def tb(sat,ust=None,w=(150,150),z=14):
    # satır kıran tablo
    o=[];y=6;x0=(320-sum(w))/2
    for r in ([ust] if ust else [])+sat:
        W=[textwrap.wrap(_f(c),int((w[j]-8)/(z*.56))) for j,c in enumerate(r)];h=max(map(len,W))*18+12;x=x0
        for j,c in enumerate(W):
            o.append(R(x,y,w[j],h,'c-dolu' if r is ust else 'c-cizgi',0));o+=[T(x+w[j]/2,y+h/2+5+(k-(len(c)-1)/2)*18,t,z) for k,t in enumerate(c)];x+=w[j]
        y+=h
    return S(y+6,*o)
def sz(*x):
    # sözcük tablosu: 'İngilizce|okunuş|Türkçe'
    return tb([[a_,f'[{o}]',t] for a_,o,t in(i.split('|') for i in x)],['İngilizce','okunuşu','Türkçe'],(106,108,102))
def ko(*x):
    # konuşma balonları: 'Kişi|English|Türkçe'
    o=[];y=4;kim=[]
    for i in x:
        k,e,t=i.split('|')
        if k not in kim:kim.append(k)
        sag=kim.index(k)%2;E_=textwrap.wrap(_f(e),32);T_=textwrap.wrap(_f(t),36);h=(len(E_)*19+len(T_)*17+12);X=62 if sag else 6
        o.append(T(X+(252 if sag else 0),y+13,k,12,a='end' if sag else 'start'));y+=18
        o.append(R(X,y,252,h,'c-dolu3' if sag else 'c-dolu',10));Y=y+19
        for l in E_:o.append(T(X+10,Y,l,15,a='start'));Y+=19
        for l in T_:o.append(T(X+10,Y-1,l,13,a='start'));Y+=17
        y+=h+6
    return S(int(y+2),*o)
def kl(*sat):
    # sözcük sözcük cümle: 'like=severim*' (yıldız: öne çıkan)
    r=[]
    for m in sat:
        g=[]
        for i in m.split('/'):
            v=i.strip().endswith('*');e,t=i.strip().rstrip('*').split('=');g.append((_f(e),B2 if v else BY,_f(t)))
        assert sum(max(len(e)*8.4+14,len(t)*6.6+4) for e,_,t in g)+6*(len(g)-1)<=318,m
        r.append(g)
    return cum(r)
def yol(*x):
    # yukarıdan aşağı adımlar: 'yazı|not'
    o=[];y=6
    for i,m in enumerate(x):
        e,t=m.split('|');o+=[R(20,y,280,44,[B1,B2,B3,BY][i%4]),T(160,y+19,_f(e),15),T(160,y+36,_f(t),13)];y+=44
        if i<len(x)-1:o+=[L(160,y+2,160,y+14),L(155,y+9,160,y+15),L(165,y+9,160,y+15)];y+=18
    return S(y+6,*o)
def ks(*x,bas=None):
    # metin kutusu
    o=[];y=30 if not bas else 58
    for m in x:
        for l in textwrap.wrap(_f(m),38):o.append(T(16,y,l,15,a='start'));y+=21
        y+=4
    k=[R(4,4,312,y-8,BY)]+([R(4,4,312,32,B2),T(160,26,_f(bas),15)] if bas else [])
    return S(y+2,*k,*o)
A1,A2,A3,A4='Her gün ne yaparız?','Ne sıklıkta?','Sevmek ve yeğlemek','Sınavdaki gibi'
def cbk(*x):
    o=[]
    for i,m in enumerate(x):
        e,t,v=m.split('|');y=8+i*34;w=int(v)*1.3;o+=[T(84,y+18,e,14,a='end'),R(92,y,130,24,BY,2)]+([R(92,y,w,24,B2,2)] if w else [])+[T(230,y+17,_f(t),13,a='start')]
    return S(8+34*len(x),*o)
parca=[
P(A1,'Kişi ve eylem: iki parçalı cümle',[
 a("Hiç bilmediğini düşünerek başlıyoruz. Köşeli ayraçta sözcüğün yaklaşık okunuşu yazar: teen [tiin] **genç**. “Teen life” [tiin layf]: gençlik hayatı."),
 a("Bir cümlede önce **kim**, sonra **ne yapar** söylenir. Kişi sözcükleri bunlar.",sz('I|ay|ben','you|yu|sen, siz','he|hi|o (erkek)','she|şi|o (kız)','we|vi|biz','they|dey|onlar')),
 a("Şimdi işler. İş bildiren sözcüğe **eylem** denir.",sz('go|go|gitmek','get up|get ap|kalkmak','play|pley|oynamak','read|riid|okumak','listen|lisın|dinlemek','watch|voç|izlemek','help|help|yardım etmek')),
 a("Kişi ile eylemi yan yana koy, cümle olur.",kl('I=ben / play=oynarım* / chess=satranç')),
 b("Birlikte: “We listen to music.”","we: biz","listen to: dinleriz","music [myuzik]: müzik","Biz müzik dinleriz.")],
 s("“They read books.” ne demek? (book: kitap)","Onlar kitap okur.","Biz kitap okuruz.|“Biz” için “we” gerekirdi. Cümle “they” ile başlıyor.","Onlar kitap alır.|“Read” okumak demek, almak değil.","they onlar, read okumak."),
 [a("Türkçede eylem sonda durur: “Ben satranç **oynarım**.” İngilizcede kişinin hemen yanında durur: “I **play** chess.”",kl('I=ben / play=oynarım* / chess=satranç','Ben= / satranç= / oynarım=*'))],
 s("“Ben müzik dinlerim.” hangisidir?","I listen to music.","I music listen to.|İngilizcede eylem kişinin hemen yanında durur, sonda değil.","You listen to music.|“You” sen demek; ben için “I” gerekir.","önce I, sonra listen to.")),
P(A1,'He, she, it gelince: -s eki',[
 a("Her gün, her hafta yaptığımız işlere **alışkanlık** denir. Bunları anlatmak için eylem yalın yazılır: “I play.”"),
 a("Tek bir istisna var. Kişi **he, she ya da it** ise eyleme **-s** eklenir.",tb([['I play','oynarım'],['you play','oynarsın'],['he / she play**s**'.replace('**',''),'oynar'],['they play','oynarlar']],None,(140,120))),
 a("Bir kişinin adı da böyledir: “Ela play**s** chess.” Ela bir kızdır, yani “she”."),
 a("Bazı eylemler -es alır: go → goes, watch → watches. “Tidy” (toplamak) ise y’yi i yapar: tidies. “Have” ise “has” [hez] olur: “She has a cat.”"),
 a("İki kişi varsa -s yok: “Ela and Can play chess.” Çünkü onlar, “they”."),
 b("Birlikte: “Babam gazete okur.”","babam: my father, yani he","okumak: read, -s alır: reads","gazete: a newspaper","My father reads a newspaper.")],
 s("“My sister ---- tennis.” Boşluğa hangisi gelir? (sister: kız kardeş)","plays","play|“My sister” bir kız, yani “she”. Eylem -s almalı.","playing|“-ing” tek başına alışkanlık cümlesi kurmaz.","my sister she demek, plays olur."),
 [a("Kişiyi bir sözcükle değiştir. “My sister” yerine “she” diyebiliyorsan -s koy. “My friends” yerine “they” diyebiliyorsan koyma."),b("Dene.","my uncle (amcam) → he → goes","my parents (annemle babam) → they → go")],
 s("“My friends ---- football after school.” Boşluğa hangisi gelir?","play","plays|“My friends” birden çok kişi, yani “they”. -s almaz.","is play|“Is” ile yalın eylem yan yana gelmez.","my friends they demek, ek almaz.")),
P(A1,'Günlük işler ve zamanı',[
 a("Metinlerde gençlerin günü anlatılır. Şu iş kalıplarını tanıman yeter.",tb([['get up early','erken kalkmak'],['do homework','ödev yapmak'],['hang out with friends','arkadaşlarla takılmak'],['go shopping','alışverişe gitmek'],['tidy my room','odamı toplamak'],['spend time','zaman geçirmek'],['stay at home','evde kalmak']],['İngilizce','Türkçe'],(155,150))),
 a("İşin zamanını gösteren sözler:",sz('before|bifor|önce','after|aftır|sonra','in the evening|in di ivnin|akşam','weekday|vikdey|hafta içi','weekend|vikend|hafta sonu')),
 a("“After school” okul**dan sonra**, “before school” okul**dan önce**. Sıra Türkçenin tersidir."),
 a("Gün adına -s gelirse “her hafta o gün” olur: “on Mondays” **pazartesileri**. Günler: Monday pazartesi, Tuesday salı, Wednesday çarşamba, Thursday perşembe, Friday cuma, Saturday cumartesi, Sunday pazar."),
 b("Birlikte: “He goes shopping on Saturdays.”","he goes: o gider","shopping: alışveriş","on Saturdays: cumartesileri","Cumartesileri alışverişe gider.")],
 s("“I feed my cat before school.” Kedisini ne zaman besliyor?","okuldan önce","okuldan sonra|Sonra için “after” gerekirdi.","okulda|“Before” önce demek; okulda olduğu söylenmiyor.","before önce demek."),
 [a("Bir gün çizgisi düşün. Ortada okul var. Solu “before”, sağı “after”.",S(76,L(16,30,304,30),R(120,14,80,32,B1),T(160,35,'school',15),T(66,20,'before',15),T(254,20,'after',15),T(66,58,'önce',13),T(254,58,'sonra',13)))],
 s("“She tidies her room at the weekend.” ne zaman?","hafta sonu","hafta içi|Hafta içi “weekday” demek.","her akşam|Akşam “evening” demek; cümlede yok.","weekend hafta sonu demek.")),
P(A1,'Yapmam, yapmaz: don’t ve doesn’t',[
 a("“Cola içmem.” derken Türkçede eyleme -me ekleriz. İngilizcede eylemin **önüne** ayrı bir sözcük gelir: **don’t** [dont].",kl('I=ben / don’t=-mem* / drink=içmek / cola=kola')),
 a("He, she, it için **doesn’t** [dazınt] kullanılır: “He doesn’t drink cola.”"),
 a("Dikkat: “doesn’t” gelince eylemdeki **-s düşer**. Çünkü -s artık “do**es**n’t” içindedir.",tb([['She likes tea.','sever'],['She doesn’t like tea.','sevmez']],None,(170,100))),
 b("“Ali et yemez.” cümlesini kuralım. (meat: et)","Ali: he","-mez: doesn’t","yemek: eat, -s yok","Ali doesn’t eat meat.")],
 s("“She ---- coffee.” cümlesi “O kahve içmez.” olsun. Hangisi gelir?","doesn’t drink","don’t drink|“She” ile “don’t” değil “doesn’t” gelir.","doesn’t drinks|“Doesn’t” varken eylem yalın kalır, -s düşer.","she ile doesn’t, eylem yalın."),
 [a("-s harfini tek bir şapka gibi düşün. Olumlu cümlede şapka eylemde. Olumsuzda şapkayı “doe**s**n’t” takar, eylem şapkasız kalır.")],
 s("“They don’t watch TV.” ne demek?","Televizyon izlemezler.","Televizyon izlerler.|“Don’t” cümleyi olumsuz yapar.","Televizyon izlemez.|Tek kişi olsaydı “doesn’t” olurdu. “They” onlar demek.","they don’t: onlar yapmaz.")),
P(A2,'Sıklık merdiveni',[
 a("Dişini her gün fırçalarsın. Tiyatroya belki yılda bir gidersin. İkisini de “yaparım” ama **ne sıklıkta**?"),
 a("Bunu söyleyen sözcüklere sıklık sözcükleri denir. Çubuğun doluluğu yaklaşık sıklığı gösterir.",cbk('always|her zaman|100','usually|genellikle|80','often|sık sık|65','sometimes|bazen|45','seldom|nadiren|12','never|hiç|0')),
 a("Okunuşları:",sz('always|olveyz|her zaman','usually|yujuıli|genellikle','often|ofın|sık sık','sometimes|samtaymz|bazen','seldom|seldım|nadiren','rarely|rerli|nadiren','never|nevır|hiç')),
 a("“Seldom”, “rarely” ve “hardly ever” [hardli evır] aynı kapıya çıkar: çok az, **nadiren**. Ama sıfır değildir."),
 a("Yerleri eylemden **öncedir**: “I **never** drink cola.” “Am, is, are” varsa ondan sonradır: “She is **always** late.”"),
 b("Birlikte: “We sometimes go to the cinema.”","we go: biz gideriz","sometimes: bazen","cinema [sinıma]: sinema","Bazen sinemaya gideriz.")],
 s("“He never eats fish.” (fish: balık) Hangisi doğru?","Hiç balık yemez.","Nadiren balık yer.|Nadiren için “seldom” ya da “rarely” gerekirdi.","Her zaman balık yer.|“Always” her zaman demek; “never” tam tersi.","never hiç, yani sıfır."),
 [a("Bir haftayı yedi kutu say. “Always” yedi kutunun yedisi, “seldom” belki biri, “never” hiçbiri.",S(120,*[T(74,26+i*38,t,14,a='end') for i,t in enumerate(('always','seldom','never'))],*[R(84+k*32,8+i*38,26,26,B2 if k<n else BY,3) for i,n in enumerate((7,1,0)) for k in range(7)]))],
 s("“Once a year” (yılda bir kez) yapılan bir iş için hangisi uyar?","rarely","usually|“Usually” genellikle demek; yılda bir çok az.","never|“Never” sıfırdır; burada yılda bir kez yapılıyor.","az ama var, rarely.")),
P(A2,'How often? Kaç kez?',[
 a("Doktor “Ne sıklıkta spor yaparsın?” diye sorar. İngilizcesi **How often** [hau ofın] ile başlar.",kl('How often=ne sıklıkta* / do you=sen','go=gidersin / swimming=yüzmeye')),
 a("Soruda kişiden önce **do** gelir: “do you”. He ve she için **does**: “does she”. Bunların ayrı bir Türkçesi yoktur, soru yapar."),
 a("Cevap bir sıklık sözcüğü ya da **kaç kez** olabilir.",sz('once|vans|bir kez','twice|tvays|iki kez','three times|tri taymz|üç kez','every day|evri dey|her gün')),
 a("Arkasına süre gelir: “a week” [ı viik] haftada, “a month” [ı mant] ayda, “a year” [ı yiır] yılda."),
 b("Birlikte: “twice a month”","twice: iki kez","a month: ayda","ayda iki kez"),
 b("Tablodan say: Pazartesi, çarşamba ve cuma yüzme var.","kaç gün? 3","üç kez: three times","haftada: a week","three times a week")],
 s("Kurs salı ve perşembe. “How often?” sorusunun cevabı hangisi?","twice a week","once a week|“Once” bir kez demek. Kurs iki gün.","twice a month|“Month” ay demek. Günler her hafta yineleniyor.","iki gün, twice; haftada, a week."),
 [a("Önce **sayıyı**, sonra **süreyi** bul. İki kutuyu yan yana koy.",kl('twice=iki kez* / a week=haftada','once=bir kez* / a year=yılda'))],
 s("“How often do you call your aunt?” sorusuna hangisi cevap olur? (aunt: teyze, hala)","Every Sunday.","On the phone.|Telefonla demek; “How often” ise sıklık sorar.","My aunt is a nurse.|Teyzenin işini söylüyor; sıklık sorulmuştu.","her pazar, bir sıklıktır.")),
P(A3,'Seviyorum, sevmiyorum',[
 a("Müzik açık. Biri “Bayılırım!”, öteki “Dayanamam!” diyor. İngilizcede de sevginin dereceleri var.",tb([['I’m crazy about it.','bayılırım'],['I’m fond of it. / I’m keen on it. / I’m into it.','çok severim, meraklıyım'],['I like it. / I enjoy it.','severim, hoşlanırım'],['I don’t mind it.','fark etmez'],['I dislike it. / I hate it.','sevmem, nefret ederim'],['I can’t stand it.','dayanamam']],['İngilizce','Türkçe'],(165,145))),
 a("Okunuşlar: enjoy [incoy], hate [heyt], keen on [kiin on], fond of [fond ıv], can’t stand [kent stend]."),
 a("“Stand” ayakta durmak demektir. Ama **can’t stand** ayakta duramamak değil, **dayanamamak**, hiç sevmemektir."),
 a("Sevilen şey bir işse, eylem **-ing** alır: “I like read**ing**.” Okumayı severim. Buradaki -ing Türkçedeki **-mayı, -meyi** gibidir."),
 b("Birlikte: “I hate getting up early.”","I hate: nefret ederim","getting up: kalkmaktan","early [örli]: erken","Erken kalkmaktan nefret ederim.")],
 s("“She can’t stand horror films.” (horror: korku) Hangisi doğru?","Korku filmlerini hiç sevmez.","Korku filmlerine bayılır.|Bayılmak “crazy about” demek; bu tam tersi.","Filmde ayakta duramaz.|“Can’t stand” ayakta durmakla ilgili değil, sevmemeyi anlatır.","can’t stand: dayanamamak."),
 [a("Sözleri iki yüz ifadesi gibi ayır: sevinen taraf ve kaçan taraf.",tb([['like, love','dislike, hate'],['fond of, keen on','can’t stand'],['crazy about','']],['olumlu','olumsuz'],(140,140)))],
 s("“Can is keen on photography.” ne demek? (photography: fotoğrafçılık)","Can fotoğrafçılığa meraklı.","Can fotoğraftan nefret eder.|Nefret için “hate” gerekirdi.","Can fotoğrafçıdır.|“Keen on” meslek değil, merak bildirir.","keen on meraklı, düşkün demek.")),
P(A3,'Yeğlemek: prefer A to B',[
 a("“Çay mı, kahve mi?” Birini seçersin. Seçtiğini daha çok istersin; buna **yeğlemek** ya da tercih etmek denir. İngilizcesi **prefer** [priför]."),
 a("Tek şey söylersen: “I prefer tea.” Çayı yeğlerim."),
 a("İki şey söylersen araya **to** gelir. Sevilen **önce** yazılır.",kl('I prefer=yeğlerim / tea=çayı* / to=-ye / coffee=kahve')),
 a("İşler de yeğlenir, o zaman ikisi de -ing alır: “I prefer reading **to** watching TV.” Okumayı televizyon izlemeye yeğlerim."),
 a("Soru “Which” [viç] ile gelir: **hangisi**. “Which do you prefer, pop or rock?” Buna evet ya da hayır denmez, biri seçilir."),
 b("Birlikte: “He prefers football to tennis.”","prefers: yeğler (he, -s aldı)","önce yazılan: football, sevilen bu","to: -e, -a","Futbolu tenise yeğler.")],
 s("“Su prefers cats to dogs.” Su hangisini daha çok sever?","kedileri","köpekleri|“Dogs” sözcüğü “to”dan sonra. Sevilen, “to”dan önce yazılır.","ikisini eşit|Eşit olsaydı “prefer” denmezdi; bir seçim var.","önce yazılan cats, kediler."),
 [a("Kürsü düşün. “Prefer”in hemen yanındaki birinci olur, “to”dan sonraki ikinci.",S(108,R(60,44,90,56,B2),R(170,68,90,32,BY),T(105,36,'tea',16),T(215,60,'coffee',16),T(105,78,'1.',18),T(215,90,'2.',18)))],
 s("“I prefer walking to cycling.” Hangisi doğru? (walking: yürümek, cycling: bisiklete binmek)","Yürümeyi daha çok seviyor.","Bisikleti daha çok seviyor.|“Cycling” ikinci sırada; ikinci olan daha az seviliyor.","İkisini de sevmiyor.|“Prefer” birini daha çok istediğini anlatır.","birinci yazılan walking.")),
P(A3,'I’d rather ve “istemem” demek',[
 a("“Evde kalmayı yeğlerim.” demenin bir yolu daha var: **I’d rather** [ayd radır]. “I’d” burada “I would”un kısası."),
 a("Arkasından eylem **yalın** gelir, -ing ya da “to” almaz.",kl('I’d rather=yeğlerim* / stay=kalmak / at home=evde')),
 a("Bir öneriye “**I’d rather not.**” dersen “İstemem, yapmasam daha iyi.” demiş olursun. Kibar bir rettir."),
 a("Üç kalıbı yan yana koyalım.",tb([['I like','reading'],['I prefer','reading'],['I’d rather','read']],['kalıp','ardından gelen'],(120,130))),
 b("“A: Shall we go shopping? B: I’d rather watch a film.”","A: alışverişe gidelim mi?","I’d rather: yeğlerim","watch a film: film izlemek","B alışverişi değil, filmi istiyor.")],
 s("“I’d rather ---- a book.” Boşluğa hangisi gelir?","read","reading|“Like” ve “prefer” -ing alabilir. “I’d rather” ise yalın eylem ister.","to read|“I’d rather”dan sonra “to” gelmez.","I’d rather ile yalın eylem."),
 [a("“I’d rather” sözcüğünü bir bütün gibi oku, ardına eylemin en kısa hâlini koy: go, eat, play, stay.")],
 s("“A: Let’s go to the concert. B: I’d rather not.” B ne diyor?","Gitmek istemiyor.","Hemen gitmek istiyor.|“Not” cümleyi olumsuz yapar.","Konseri soruyor.|B bir soru sormuyor, öneriye cevap veriyor.","I’d rather not: istemem.")),
P(A3,'Bence… Düşünce sözcükleri',[
 a("“Bu film nasıldı?” “Bence harikaydı.” **Bence** demek için “I think” [ay tink] ya da “I find” kullanılır."),
 a("Düşünce bildiren sözcükler:",sz('impressive|impresiv|etkileyici','terrific|tırifik|harika','trendy|trendi|modaya uygun','relaxing|rileksing|rahatlatıcı','boring, dull|boring, dal|sıkıcı','noisy|noyzi|gürültülü','ridiculous|ridikyulıs|gülünç','unbearable|anberıbıl|dayanılmaz')),
 a("Tuzak: **terrific** harika, **terrifying** [terıfaying] korkutucu demek. Başları aynı, anlamları ters."),
 a("“Casual” [kejuıl] rahat, günlük giysi için kullanılır. “Casual clothes”: günlük giysiler."),
 a("Nedeni **because** [bikoz] söyler: “I like rap because it’s terrific.” Rap’i seviyorum **çünkü** harika."),
 b("“I ---- opera because it’s boring.” Boşluk olumlu mu, olumsuz mu?","because: çünkü","boring: sıkıcı, olumsuz","öyleyse sevmiyor","I don’t like opera because it’s boring.")],
 s("“I love this song. It’s ----.” Boşluğa hangisi uyar? (song: şarkı)","terrific","ridiculous|“Ridiculous” gülünç demek; “I love” ile uyuşmaz.","terrifying|“Terrifying” korkutucu demek; harika olan “terrific”.","sevilen şarkı terrific, yani harika."),
 [a("Cümledeki iki yarı **aynı yöne** bakmalı: love ile terrific, hate ile boring. Yönler ters düşüyorsa sözcük yanlıştır."),b("Yön bak.","I like it. It’s impressive. ↑ ↑ olur","I like it. It’s unbearable. ↑ ↓ olmaz")],
 s("“He can’t stand rock music because it’s too ----.” Hangisi uyar? (too: fazla)","noisy","relaxing|“Relaxing” rahatlatıcı, olumlu. Sevmeme nedeni olamaz.","impressive|“Impressive” etkileyici demek; olumlu bir söz.","sevmiyor çünkü gürültülü, noisy.")),
P(A4,'Tablo ve grafik okumak',[
 a("Sınav, alışkanlıkları çoğu zaman tabloyla sorar. Tabloda ✓ yapıyor ya da seviyor, ✗ sevmiyor demek olabilir. Önce **açıklamayı** oku."),
 a("Karşılaştırma sözlerini bilmen gerekir.",sz('everybody|evribadi|herkes','nobody|nobadi|hiç kimse','most|most|çoğu','only|onli|yalnız','both|bot|ikisi de','more than|mor den|-den çok','less than|les den|-den az','fewer than|fyuır den|-den az (sayı)','as … as|ez … ez|… kadar, eşit')),
 a("Şu tabloya bakalım. Sayılar haftada kaç kez yaptığını gösteriyor.",tb([['Ela','3','7'],['Can','1','2']],['','sports','reading'],(90,90,90))),
 b("Tabloyu cümleye çevirelim.","Ela reading 7: her gün, every day","Can sports 1: once a week","3 > 1: Ela does sports more than Can"),
 a("“Everybody, nobody, only” gibi kesin sözlere dikkat et. Tek bir kutu bile bunları bozar.")],
 s("Aynı tabloya göre hangisi doğru?","Can reads twice a week.","Can reads every day.|Can’ın reading kutusunda 2 var. Her gün için 7 gerekir.","Ela does sports twice a week.|Ela’nın sports kutusunda 3 var, “twice” iki demek.","kutuda 2 var, twice a week.",tb([['Ela','3','7'],['Can','1','2']],['','sports','reading'],(90,90,90))),
 [a("Bir parmağını kişinin satırına, ötekini işin sütununa koy. Parmakların **buluştuğu** kutuyu oku."),b("Dene.","satır: Can, sütun: reading","buluştuğu kutu: 2")],
 s("Üç kişiden ikisi pop seviyor. Hangisi doğru?","Not everybody likes pop.","Everybody likes pop.|“Everybody” herkes demek; biri sevmiyor.","Nobody likes pop.|“Nobody” hiç kimse demek; iki kişi seviyor.","herkes değil, not everybody.")),
P(A4,'Hepsi birlikte: bir genci tanımak',[
 a("Şimdi kısa bir metni birlikte okuyalım. Bilmediğin sözcükte durma, bildiklerini topla.",ks('I’m Lara. I go to the drama club twice a week. I never watch TV on weekdays. I love music, but I can’t stand rock. At weekends, I prefer staying at home to going out.')),
 a("Soruya nereden başlarım? Önce **soruyu** oku. Sonra metinde o sözcüğü ara. Bütün metni ezberlemen gerekmez."),
 b("Metni nota çevirelim.","drama: twice a week, haftada 2","TV hafta içi: never, hiç","rock: can’t stand, sevmez","hafta sonu: evde kalmayı yeğler"),
 b("Soru: Which is correct about Lara? “She likes all kinds of music.”","all kinds of music: her tür müzik","rock sevmiyor","demek ki bu cümle yanlış"),
 a("Bir de **NOT** var: “Which is NOT correct?” doğru **olmayanı** ister. “Does NOT have an answer” ise metinde cevabı **olmayan** soruyu ister.")],
 s("Lara’nın metnine göre hangisi doğru?","She likes staying at home at weekends.","She watches TV every day.|“Never on weekdays” diyor: hafta içi hiç izlemez.","She goes to the drama club once a week.|Metinde “twice” var, iki kez. “Once” bir kez demek.","evde kalmayı dışarı çıkmaya yeğliyor.",ks('I’m Lara. I go to the drama club twice a week. I never watch TV on weekdays. I love music, but I can’t stand rock. At weekends, I prefer staying at home to going out.')),
 [a("Her şıkkı bir iddia say ve metinde **kanıtını** ara."),b("İddia: “She watches TV every day.”","metinde TV nerede? 3. cümle","never … on weekdays","iddia ile çelişiyor, ele")],
 s("“Kaan is into chess. He plays it every evening.” Hangi sorunun cevabı metinde YOK?","Where does he play chess?","What is he into?|Cevabı var: “chess”.","How often does he play chess?|Cevabı var: “every evening”.","yer söylenmiyor, where sorusu açıkta.")),
]
def _t(o):
    if isinstance(o,dict):return {k:_t(v) for k,v in o.items()}
    if isinstance(o,list):return [_t(v) for v in o]
    return o if not isinstance(o,str) or '<svg' in o else _f(o)
parca=_t(parca)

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
A1,A2,A3,A4='Aramak ve açmak','Kişi yoksa','Karar ve plan','Sınavdaki gibi'
parca=[
P(A1,'Alo? Telefonda kendini tanıtmak',[
 a("Telefon çaldı, “Alo, ben Ela.” dedin. Bu ünitede İngilizce telefon konuşmalarını okuyacağız. Köşeli ayraç, yaklaşık okunuşu gösterir: phone [foon] telefon."),
 a("İlk sözcükler:",sz('call|kol|aramak','answer|ensır|cevap vermek','ring|ring|çalmak (telefon)','caller|kolır|arayan kişi','number|nambır|numara')),
 a("Selam hep aynı: “Hello” [helo] alo, merhaba. Sonra ad gelir."),
 a("Yüz yüzeyken “I am Ela” [ay em] dersin: ben Ela’yım. Telefonda ise **This is Ela** [dis iz] denir.",kl('This is=ben (telefonda)* / Ela=Ela')),
 a("“This” aslında **bu** demek. Karşındaki seni görmediği için “Bu, Ela” der gibi konuşursun."),
 b("Birlikte: “Hello, this is Can. I’m calling from school.”","this is Can: ben Can","I’m calling: arıyorum","from school: okuldan","Merhaba, ben Can. Okuldan arıyorum.")],
 s("Telefonda “Ben Mert.” nasıl denir?","This is Mert.","He is Mert.|“He” o demek; başka birinden söz eder.","Who is Mert?|Bu bir soru: Mert kim?","telefonda kendini This is ile tanıtırsın."),
 [a("Kapının arkasında durduğunu düşün. İçeriden “Kim o?” dediler, sen “**Bu** benim, Mert.” dedin. “This is Mert.” de böyledir.")],
 s("“This is Ayşe.” diyen kim?","arayan Ayşe’nin kendisi","Ayşe’nin annesi|Kişi başkasından değil, kendisinden söz ediyor.","Ayşe’yi soran biri|Sorsaydı “Is Ayşe there?” gibi bir soru olurdu.","This is ile kendini tanıtıyor.")),
P(A1,'… ile görüşebilir miyim?',[
 a("Aradığın kişi başkası açmış olabilir. “Can’la görüşebilir miyim?” dersin."),
 a("Kalıp: **May I speak to …?** [mey ay spiik tu]",kl('May I=-ebilir miyim* / speak to=görüşmek','Can=Can / please=lütfen')),
 a("“Speak” ve “talk” [tok] konuşmak demek. “Please” [pliiz] lütfen."),
 a("“May I”, “Could I” [kud ay] ve “Can I” [ken ay] aynı işi yapar. İlk ikisi daha **resmî**, “Can I” arkadaşça."),
 a("Kısa yolu da var: “Is Can there?” [iz can der] Can orada mı?"),
 a("Aranan kişi telefonu kendisi açtıysa “**Speaking**.” [spiiking] der: Benim, buyurun."),
 b("“Ms. Kaya ile görüşebilir miyim?” Kuralım.","-ebilir miyim: May I","görüşmek: speak to","kişi: Ms. Kaya (Ms. [miz] Hanım)","May I speak to Ms. Kaya, please?")],
 s("“Could I speak to Mr. Er?” diyen ne istiyor? (Mr.: Bey)","Er Bey’le görüşmek","Er Bey’in numarasını|Numara “phone number” olurdu.","Er Bey’i görmeye gitmek|“Speak” konuşmak demek; gitmekten söz yok.","speak to görüşmek demek."),
 [a("Kalıbın üç parçası hep aynı, yalnız son kutu değişir.",kl('May I= / speak to= / Ela=*','May I= / speak to= / Mr. Er=*'))],
 s("Hangisi bir telefon görüşmesini başlatır?","Can I talk to Su, please?","I talked to Su yesterday.|“Yesterday” dün demek; geçmişi anlatıyor.","Su doesn’t talk much.|Su’nun huyunu anlatıyor, görüşme istemiyor.","Can I talk to: görüşebilir miyim.")),
P(A1,'Kim arıyor? Bekletmek ve bağlamak',[
 a("Telefonu açan, “Kim arıyor?” diye sorar: **Who’s calling?** [huuz koling]. “Who” kim demek."),
 a("Cevabı bir **addır**: “This is Ela Demir.” Sınavda ad görürsen önündeki boşluğa bu soruyu düşün."),
 a("Sonra seni bekletir. Hepsi “Bekleyin” demek:",tb([['Hold on, please.','Hatta kalın.'],['Hang on a minute.','Bir dakika bekleyin.'],['Just a moment.','Bir saniye.']],['İngilizce','Türkçe'],(155,145))),
 a("Sonra ya çağırır ya bağlar: “I’ll **get** him” onu çağırayım. “I’ll **put you through**” [put yu truu] sizi bağlıyorum."),
 a("Tuzak: **hang on** bekle, **hang up** [heng ap] telefonu **kapat**, **pick up** [pik ap] telefonu **aç**."),
 b("Küçük sözcük anlamı değiştirir:","hang **on**: bekle","hang **up**: kapat","pick **up**: aç, kaldır"),
 a("Araya sözcük girebilir: “Pick **it** up.” Onu aç. Kişiyle kullanılınca anlam değişir: “I’ll pick **you** up.” Gelip seni alırım. “Write down” [rayt daun] ise not almak.")],
 s("Sekreter “Hang on, please.” dedi. Ne yaparsın?","beklerim","kapatırım|Kapatmak “hang up” demek. Son sözcük farklı.","adımı söylerim|Ad için “Who’s calling?” diye sorardı.","hang on hatta bekle demek."),
 [a("Eski ev telefonunu düşün. Ahizeyi kaldırınca konuşma açılır, yerine asınca kapanır.",tb([['pick up','kaldır, aç'],['hang up','yerine as, kapat'],['hang on','elinde tut, bekle']],None,(110,170)))],
 s("“---- This is Tolga Ak.” Boşluğa hangi soru gelir? (Bu sözden önce söylenmiş)","Who’s calling?","Where are you?|“Neredesin?” demek; cevabı bir yer olurdu.","How are you?|“Nasılsın?” demek; cevabı “I’m fine” gibi olurdu.","cevap bir ad, soru Who’s calling?")),
P(A2,'Şu anda yok: müsait değil',[
 a("Aradığın kişi yerinde olmayabilir. Sekreter bunu kibarca söyler."),
 a("Söze çoğu zaman **I’m afraid** [aym ıfreyd] ile başlar. “Afraid” korkmak demek ama burada **maalesef** anlamındadır."),
 a("Yokluk cümleleri:",tb([['She isn’t in.','Yerinde yok.'],['He is out.','Dışarıda.'],['She isn’t available.','Müsait değil.'],['He is in a meeting.','Toplantıda.'],['The line is busy.','Hat meşgul.'],['The line is engaged.','Hat meşgul.']],['İngilizce','Türkçe'],(160,140))),
 a("Okunuşlar: available [ıveylıbıl], meeting [miiting], line [layn], busy [bizi], engaged [ingeycd]."),
 a("“At the moment” [et dı momınt] **şu anda** demek. “Now” [nau] ile aynı."),
 b("Birlikte: “I’m afraid he isn’t available at the moment.”","I’m afraid: maalesef","isn’t available: müsait değil","at the moment: şu anda","Maalesef şu anda müsait değil.")],
 s("“I’m afraid she’s in a meeting.” ne diyor?","Maalesef toplantıda.","Toplantıdan korkuyor.|“I’m afraid” burada korkmak değil, maalesef demek.","Toplantı bitti.|“She’s in a meeting” hâlâ içeride olduğunu söylüyor.","I’m afraid maalesef, meeting toplantı."),
 [a("“I’m afraid” sözünü yumuşak bir yastık gibi düşün. Kötü haberin önüne konur. Yastığı kaldır, haber kalır: “She’s in a meeting.”")],
 s("“His line is engaged.” Neden görüşemiyorsun?","Hattı meşgul.","Evde yok.|Evde olmayan için “He is out” denirdi.","Telefonu kapalı.|Kapalı için “off” sözü geçerdi. “Engaged” meşgul demek.","engaged meşgul demek.")),
P(A2,'Mesaj bırakmak, mesaj almak',[
 a("Kişi yok, ama söyleyeceğin önemli. Bir **mesaj** bırakırsın: “message” [mesıc]."),
 a("İki taraf, iki ayrı eylem:",tb([['arayan','leave a message','mesaj bırakır'],['açan','take a message','mesaj alır']],None,(66,130,108))),
 a("Okunuşlar: leave [liiv] bırakmak, take [teyk] almak."),
 a("Açan kişi iki türlü sorabilir. “Can I **take** a message?” Mesaj alabilir miyim? “Would you like to **leave** a message?” Mesaj bırakmak ister misiniz?"),
 a("Konuşma:",ko('Can|Is Su there?|Su orada mı?','Mr. Ak|No. Can I take a message?|Hayır. Mesaj alayım mı?','Can|Please tell her I called.|Lütfen aradığımı söyleyin.')),
 a("“Tell her” [tel hör] ona söyle (kız), “tell him” [tel him] ona söyle (erkek).")],
 s("“Would you like to leave a message?” sorusuna hangisi uyar?","Yes. Please tell him I’m late.","This is Ela. Who’s calling?|“Kim arıyor” sorusunu arayan sormaz.","Hold on, please.|“Bekleyin” sözünü telefonu açan söyler.","evet deyip mesajını söylüyor."),
 [a("Ellerini düşün. Arayanın elinde bir not var, masaya **bırakıyor**: leave. Açan o notu masadan **alıyor**: take.",yol('caller: leave|arayan notu bırakır','secretary: take|sekreter notu alır'))],
 s("Sekreter not yazıyor. Ne yapmış olur?","She takes a message.","She leaves a message.|Bırakan arayandır; sekreter alır.","She hangs up.|“Hang up” kapatmak demek.","telefonu açan mesajı alır, take.")),
P(A2,'Geri aramak ve ses gelmeyince',[
 a("Bazen mesaj bırakmaz, sonra yeniden ararsın. **Call back** [kol bek]: geri aramak. “Later” [leytır]: daha sonra."),
 a("Dikkat et, kim kimi arayacak?",tb([['I’ll call back later.','Ben sonra ararım.'],['Could he call me back?','O beni arayabilir mi?']],None,(165,145))),
 a("Hat kötüyse şunlar söylenir:",tb([['I can’t hear you.','Seni duyamıyorum.'],['Can you repeat that?','Tekrar eder misin?'],['Speak up, please.','Daha yüksek sesle, lütfen.'],['The line is bad.','Hat kötü.']],['İngilizce','Türkçe'],(155,150))),
 a("Okunuşlar: hear [hiyır] duymak, repeat [ripiit] tekrarlamak."),
 b("“Could you ask her to call me back?”","could you: -ebilir misiniz","ask her: ondan isteyin","call me back: beni geri arasın","Beni aramasını söyler misiniz?")],
 s("“I’ll call back at six.” Kim arayacak?","konuşan kişi","karşıdaki kişi|“I” ben demek; arayacak olan konuşanın kendisi.","kimse aramayacak|“I’ll call” arayacağım demek.","I’ll: ben arayacağım."),
 [a("Cümlenin **başındaki** kişiye bak, işi o yapar.",tb([['I’ll call','ben arayacağım'],['He’ll call','o arayacak'],['Could you call','siz arar mısınız']],None,(130,150)))],
 s("“Sorry, can you repeat that?” diyen ne istiyor?","sözün yinelenmesini","telefonun kapanmasını|Kapatmak “hang up” demek.","sesin kısılmasını|“Repeat” tekrar etmek demek.","repeat tekrarlamak demek.")),
P(A3,'Will: o anda karar vermek',[
 a("Telefon çaldı, sen ayağa kalkıp “Ben bakarım!” dedin. Bunu bir hafta önce planlamadın. **O anda** karar verdin."),
 a("İngilizcede o anda verilen karar **will** [vil] ile söylenir. Kısası **’ll**: “I’ll” [ayl].",kl('I’ll=ben (o anda karar)* / answer=cevaplarım / it=ona')),
 a("“Will”den sonra eylem **yalın** gelir. Kişi he, she olsa da değişmez: “She will call.” -s yok. “Will” ileride olacak şeyi de bildirir: “She will be back at three.” Üçte dönecek."),
 a("Olumsuzu **won’t** [vont]: “I won’t tell her.” Ona söylemeyeceğim."),
 a("Anlık karar çoğu zaman bir **neden** görünce çıkar. Üşüyen birini görürsün, “I’ll close the window” dersin: Pencereyi kapatayım."),
 b("Birlikte: “A: This box is heavy. B: ---- you.”","heavy [hevi]: ağır","B şimdi görüyor, şimdi karar veriyor","anlık karar: I’ll","I’ll help you.")],
 s("“A: I’m thirsty. B: ---- you some water.” (thirsty: susamış) Hangisi uyar?","I’ll get","I got|“Got” geçmiş zaman: getirdim. Karar ise şimdi veriliyor.","I won’t get|“Won’t” olumsuz: getirmeyeceğim. Susayana böyle denmez.","o anda karar verdi, I’ll get."),
 [a("“Dur, ben yapayım!” dediğin her yerde “I’ll” vardır."),b("Dene.","Dur, ben açayım. → I’ll open it.","Dur, ben sorayım. → I’ll ask.")],
 s("“He will ---- you tomorrow.” (tomorrow: yarın) Hangisi gelir?","call","calls|“Will”den sonra eylem yalın kalır, -s almaz.","called|“Called” geçmiş zaman; “tomorrow” ise yarın.","will ile yalın eylem, call.")),
P(A3,'Going to: önceden yapılmış plan',[
 a("“Yarın dedeme gideceğim, biletimi aldım.” Bu karar şimdi verilmedi, **önceden** verildi. Buna plan denir."),
 a("Plan için **be going to** [goin tu] kullanılır.",kl('I am=ben / going to=-eceğim* / visit=ziyaret etmek')),
 a("Baştaki sözcük kişiye göre değişir: I **am**, he/she **is**, we/you/they **are**."),
 a("Dikkat: “Go” gitmek demek ama burada **gitmek yok**. “I’m going to read” okumaya gidiyorum değil, **okuyacağım** demek."),
 a("Saati belli buluşmalar kısaca **-ing** ile de söylenir: “I’m meeting Su at five.” Beşte Su’yla buluşuyorum."),
 b("Birlikte: “She is going to call the doctor.”","she is: o","going to: -ecek (planladı)","call the doctor: doktoru aramak","Doktoru arayacak.")],
 s("“We are going to buy a phone. We chose it last week.” Karar ne zaman verilmiş?","önceden","şu anda|“Last week” (geçen hafta) seçmişler; karar eski.","hiç verilmemiş|“Going to” bir plan olduğunu gösterir.","going to ve last week, önceden plan."),
 [a("Takvimini düşün. Takvimde **yazılı** olan going to, o anda **ağzından çıkan** will.",tb([['going to','takvimde yazılı'],['will','o anda söyledin']],None,(110,170)))],
 s("“I’m going to study tonight.” ne demek? (tonight: bu gece)","Bu gece ders çalışacağım.","Ders çalışmaya gittim.|“Going to” burada gitmek değil, gelecek plan bildirir.","Her gece ders çalışırım.|Alışkanlık “I study” ile söylenir.","going to ile gelecekteki plan.")),
P(A3,'Will mi, going to mu?',[
 a("İkisi de geleceği anlatır, Türkçesi de çoğu zaman aynıdır: -ecek. Ayıran şey **kararın zamanıdır**."),
 a("Yan yana görelim.",tb([['karar','şimdi','önceden'],['ipucu','Oh! / Wait! / OK','plan, ticket (bilet), last week'],['örnek','OK, I’ll come.','I’m going to come.']],['','will','going to'],(60,110,140))),
 a("Boşluktan önceki ve sonraki cümlede bu ipuçlarını ara."),
 b("“A: We don’t have any milk. B: Oh, really? ---- some.”","Oh, really: yeni öğrendi","karar şimdi veriliyor","will: I’ll buy","I’ll buy some."),
 b("“A: Why do you need eggs? B: ---- a cake.”","yumurtaları zaten istemiş","keki önceden düşünmüş","plan: going to","I’m going to make a cake.")],
 s("“A: The phone is ringing! B: OK, ---- it.” Hangisi uyar?","I’ll get","I’m going to get|Bu, önceden planlanmış demek olurdu. Telefon ise şimdi çaldı.","I got|“Got” geçmiş zaman; telefon hâlâ çalıyor.","şimdi çaldı, şimdi karar verdi: I’ll get."),
 [a("Kendine tek soru sor: “Bu kararı **bir dakika önce** biliyor muydu?” Biliyorduysa going to, bilmiyorduysa will."),b("Dene.","Çanta düştü, “Ben alırım!” → bilmiyordu → will","Tatil bileti almış → biliyordu → going to")],
 s("“I have the tickets. ---- the match on Friday.” (match: maç) Hangisi uyar?","I’m going to watch","I watched|“Watched” geçmiş; cuma günü ise daha gelmedi.","I won’t watch|“Won’t” olumsuz. Bilet alan biri izlemeyeceğim demez.","bilet hazır, önceden plan: going to.")),
P(A4,'Telefon notu okumak',[
 a("Sekreter mesajı küçük bir kâğıda yazar. Buna “memo” [memo] ya da “note” [not] denir. Sınavda bu kâğıt çıkar."),
 a("Not şöyledir:",ks('To: Ms. Ak','From: Can Er','Time: 10.30','Message: The meeting is at 3, not at 2.','Taken by: Su',bas='PHONE MEMO')),
 a("Başlıklar:",tb([['To','kime'],['From','kimden (arayan)'],['Time','saat'],['Message','mesaj'],['Taken by','notu alan']],None,(110,150))),
 b("Notu cümleye çevirelim.","arayan: Can Er","aranan: Ak Hanım","notu yazan: Su","haber: toplantı 2’de değil, 3’te"),
 a("Üç kişi var, karıştırma. En çok “arayan kim, yazan kim?” sorulur.")],
 s("Bu nota göre kim aramış?","Can Er","Su|“Taken by: Su” yazıyor; Su notu alan kişi.","Ms. Ak|“To: Ms. Ak” yazıyor; not ona yazılmış.","From arayanı gösterir."),
 [a("Oklarla düşün.",yol('Can Er|From: arıyor','Su|Taken by: not alıyor','Ms. Ak|To: notu okuyor'))],
 s("Aynı nota göre toplantı kaçta?","at 3","at 2|“Not at 2” diyor: ikide değil.","at 10.30|Bu, aramanın saati; “Time” satırında yazıyor.","at 3, not at 2: üçte.")),
P(A4,'Neden aramış? Sınav cümleleri',[
 a("Telefon metinlerinde en sık soru: “**Why** does … call?” Neden arıyor? Cevap çoğu zaman **To** ile başlar: -mek için."),
 a("Arama nedenleri:",tb([['to make an appointment','randevu almak'],['to cancel','iptal etmek'],['to invite','davet etmek'],['to ask for help','yardım istemek'],['to order','sipariş vermek']],['İngilizce','Türkçe'],(165,140))),
 a("“Appointment” [ıpoyntmınt] randevu, “cancel” [kensıl] iptal etmek."),
 a("Neden, konuşmanın ilk sözü olmayabilir. Selam ve hal hatır geçer, asıl istek **I’d like to**, **Can you** ya da **I want to** ile gelir."),
 b("“Hello, this is Efe. How are you? I can’t come at five. Can we meet at six?”","this is, how are you: selam","I can’t come at five: sorun","Can we meet at six: asıl istek","To change the meeting time.")],
 s("“This is Ela. I’d like to order two pizzas.” Why does Ela call?","To order food","To invite a friend|Davet sözü yok; “order” sipariş vermek demek.","To cancel an order|“Cancel” iptal etmek; Ela sipariş veriyor.","order sipariş vermek, pizza yiyecek."),
 [a("Konuşmayı süzgeçten geçir: selamları, adları, teşekkürü at. Geriye kalan istek, aramanın nedenidir."),b("Süz.","Hello. ✗","This is Ela. ✗","I’d like to order. ✓ neden bu")],
 s("“My tooth hurts. Can I see the doctor today?” (tooth: diş, hurt: ağrımak) Neden arıyor?","To make an appointment","To order food|Yiyecekten söz etmiyor.","To leave a message|Not bırakmıyor, doktoru görmek istiyor.","doktoru görmek için randevu istiyor.")),
P(A4,'Hepsi birlikte',[
 a("Bütün parçaları tek konuşmada görelim. Kim kimdir, önce onu bul.",ko('Secretary|Blue Clinic. Can I help you?|Mavi Klinik. Yardımcı olabilir miyim?','Mr. Tok|This is Ali Tok. May I speak to Dr. Su?|Ben Ali Tok. Dr. Su’yla görüşebilir miyim?','Secretary|I’m afraid she’s out. Can I take a message?|Maalesef dışarıda. Mesaj alayım mı?','Mr. Tok|Yes. I’m going to be late tomorrow.|Evet. Yarın geç kalacağım.')),
 a("Soruya nereden başlarım? Önce **üç kişiyi** yaz: arayan, açan, aranan. Sonra soruyu oku."),
 b("Kişiler ve iş:","arayan: Ali Tok","açan: sekreter","aranan: Dr. Su, yerinde yok","mesaj: yarın geç kalacağım"),
 b("Soru: What will the secretary probably say next?","mesajı aldı","anlık karar verecek: I’ll","ona ileteceğim: tell her","OK, I’ll tell her."),
 a("“Probably” [probıbli] büyük olasılıkla demek. Kesin yazmaz, sen konuşmanın gidişinden çıkarırsın.")],
 s("Aynı konuşmaya göre hangisi doğru?","Dr. Su isn’t available now.","Dr. Su takes the message.|Doktor yerinde yok; mesajı sekreter alıyor.","Mr. Tok is late today.|“Tomorrow” yarın demek; bugünden söz etmiyor.","she’s out, müsait değil."),
 [a("Her şıkta **kim** ve **ne zaman** sözlerini daire içine al, konuşmayla karşılaştır."),b("“Dr. Su takes the message.”","kim? Dr. Su","konuşmada alan: sekreter","tutmuyor, ele")],
 s("“A: May I speak to Can? B: Speaking.” B kim?","Can’ın kendisi","Can’ın sekreteri|Sekreter “Hold on” ya da “He’s out” gibi konuşurdu.","yanlış numara|Yanlış numara “wrong number” ile söylenir.","Speaking: benim, buyurun.")),
]
def _t(o):
    if isinstance(o,dict):return {k:_t(v) for k,v in o.items()}
    if isinstance(o,list):return [_t(v) for v in o]
    return o if not isinstance(o,str) or '<svg' in o else _f(o)
parca=_t(parca)

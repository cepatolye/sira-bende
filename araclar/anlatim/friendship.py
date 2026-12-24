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
A1,A2,A3,A4='Arkadaşım nasıl biri?','Davet etmek','Cevap vermek','Sınavdaki gibi'
parca=[
P(A1,'İlk sözcükler ve kişi sözcükleri',[
 a("İngilizceyi hiç bilmediğini düşünerek başlıyoruz. Köşeli ayraçta, sözcüğün **yaklaşık okunuşunu** Türkçe harflerle yazacağım: friend [frend]"),
 a("İlk sözcüğümüz “friend”: arkadaş. Bu ünitede hep onu konuşacağız.",sz('friend|frend|arkadaş','best friend|best frend|en iyi arkadaş','close friend|klos frend|yakın arkadaş','classmate|klasmeyt|sınıf arkadaşı')),
 a("Bir de kişi sözcükleri lazım. Türkçede “geliyorum” deyince kimin geldiği ekten anlaşılır. İngilizcede kişi **ayrıca yazılır**.",sz('I|ay|ben','you|yu|sen, siz','he|hi|o (erkek)','she|şi|o (kız)','it|it|o (eşya, hayvan)','we|vi|biz','they|dey|onlar')),
 a("“My” [may] benim, “your” [yor] senin demek. “My friend”: benim arkadaşım."),
 b("Birlikte okuyalım: “She is my best friend.”","She: o (kız)","is: -dır","my best friend: benim en iyi arkadaşım","Hepsi: O, benim en iyi arkadaşımdır.")],
 s("“He is my classmate.” cümlesi kimden söz ediyor?","bir erkek sınıf arkadaşından","bir kız sınıf arkadaşından|Kız için “she” denirdi. Cümle “he” ile başlıyor.","bir öğretmenden|“Classmate” sınıf arkadaşı demek; öğretmen değil.","he erkek için, classmate sınıf arkadaşı."),
 [a("“She” sözcüğü “he”den bir harf uzundur, başında **s** var. S’li olan kız için, s’siz olan erkek için."),b("Dene.","She is Elif.: O (kız) Elif.","He is Mert.: O (erkek) Mert.")],
 s("“They are my friends.” ne demek?","Onlar benim arkadaşlarım.","O benim arkadaşım.|“They” tek kişi değil, birden çok kişi için kullanılır.","Biz arkadaşız.|“Biz” demek için “we” gerekirdi.","they onlar demek.")),
P(A1,'İyi arkadaş: olumlu özellikler',[
 a("Bir arkadaşını tek sözcükle anlat desem ne dersin? Dürüst, cömert, komik… İşte bunların İngilizcesi.",sz('honest|onıst|dürüst','generous|cenırıs|cömert','loyal|loyıl|sadık','reliable|rilayıbıl|güvenilir','supportive|sıportiv|destek olan','funny|fani|komik','helpful|helpful|yardımsever')),
 a("Cümleye koymak için “is” yeterli. “Is” burada Türkçedeki **-dır** gibidir.",kl('Can=Can / is=-dır / honest=dürüst*')),
 a("Sınav çoğu zaman özelliği doğrudan söylemez, **davranışı** anlatır. Sen davranıştan özelliği bulursun."),
 a("Şu eşleşmeleri aklında tut.",tb([['tells the truth (doğruyu söyler)','honest'],['shares his food (yemeğini paylaşır)','generous'],['helps you (sana yardım eder)','helpful, supportive'],['makes you laugh (seni güldürür)','funny']],['davranış','özellik'],(180,125))),
 b("Birlikte: “Ela always tells the truth.” Ela nasıl biri?","tells the truth: doğruyu söyler","doğruyu söyleyen kişi: dürüst","honest")],
 s("“Arda always shares his things.” (Arda eşyalarını hep paylaşır.) Arda nasıl biri?","generous","honest|“Honest” dürüst demek. Burada doğru sözden değil, paylaşmaktan söz ediliyor.","funny|“Funny” komik demek. Cümlede gülmek yok.","paylaşan kişi cömerttir, generous."),
 [a("Sözcüğü bir kişiyle eşleştir. Harçlığını paylaşan bir tanıdığını düşün ve ona “generous” de. Hiç yalan söylemeyen birini düşün, ona “honest” de."),b("Sözcüğü sesinden yakala.","honest: baştaki h okunmaz, onıst","generous: g yazılır, c okunur, cenırıs")],
 s("“Su makes everybody laugh.” (Su herkesi güldürür.) Su nasıl biri?","funny","loyal|“Loyal” sadık demek; yanından ayrılmayan kişi için kullanılır.","reliable|“Reliable” güvenilir demek; burada güldürmek var.","güldüren kişi funny, yani komik.")),
P(A1,'Kötü huylar: olumsuz özellikler',[
 a("Her huy güzel değildir. Metinlerde şu sözcükler de karşına çıkar.",sz('selfish|selfiş|bencil','jealous|celıs|kıskanç','arrogant|erıgınt|kibirli','liar|layır|yalancı')),
 a("“Selfish” içinde “self” var: kendi. Yalnız kendini düşünen kişi."),
 a("Davranıştan özelliğe gidelim.",tb([['only thinks about himself (yalnız kendini düşünür)','selfish'],['gets angry when you win (sen kazanınca kızar)','jealous'],['thinks he is better than others (kendini üstün görür)','arrogant'],['doesn’t tell the truth (doğruyu söylemez)','liar']],['davranış','özellik'],(195,110))),
 a("“But” [bat] **ama** demek. İki zıt kişiyi ya da huyu ayırır. “But” görünce anlamın yön değiştirdiğini bil."),
 b("Birlikte: “Ege is generous, but his brother is ----.”","Ege cömert, **ama** kardeşi…","ama varsa zıt anlam gelir","cömertin zıddı: bencil, selfish")],
 s("“He never shares anything. He only thinks about himself.” Hangi sözcük uyar?","selfish","jealous|“Jealous” kıskanç demek. Burada başkasının başarısı değil, paylaşmamak var.","generous|“Generous” paylaşan kişidir. Cümle tam tersini söylüyor.","paylaşmayan, yalnız kendini düşünen kişi selfish."),
 [a("Huyları iki kutuya ayır: yanında isteyeceklerin ve istemeyeceklerin.",tb([['honest','liar'],['generous','selfish'],['loyal','jealous'],['helpful','arrogant']],['isterim','istemem'],(120,120)))],
 s("“Mina is honest, but Kaan is a ----.” Boşluğa hangisi uyar?","liar","good friend|“But” zıtlık ister. Dürüstün karşısına olumsuz bir söz gelmeli.","helpful|“Helpful” olumlu bir huy; “but” ise yön değiştirir.","dürüstün zıddı yalancı, liar.")),
P(A1,'Ne yapar? Eylemler ve -s eki',[
 a("Huyları anlatmak için eylemler gerekir. Bu ünitenin eylemleri şunlar.",sz('help|help|yardım etmek','share|şer|paylaşmak','trust|trast|güvenmek','lie|lay|yalan söylemek','argue|argyu|tartışmak','laugh|laf|gülmek','forgive|forgiv|affetmek')),
 a("Her zaman yapılan işi anlatırken eylem yalın yazılır: “I help.” Yardım ederim."),
 a("Kişi **he, she ya da it** ise eyleme **-s** eklenir. Tek kişinin adı da böyledir.",tb([['I help','ben yardım ederim'],['She helps','o yardım eder'],['Can helps','Can yardım eder'],['They help','onlar yardım eder']],None,(120,170))),
 a("Olumsuzu iki türlüdür. “I **don’t** lie”: yalan söylemem. “He **doesn’t** lie”: o yalan söylemez. “Doesn’t” gelince -s düşer."),
 a("Sıklık sözleri de önemli: “always” [olveyz] her zaman, “sometimes” [samtaymz] bazen, “never” [nevır] asla."),
 b("Birlikte: “My friend never lies.”","my friend: benim arkadaşım","never: asla, hiç","lies: yalan söyler","Hepsi: Arkadaşım hiç yalan söylemez.")],
 s("“She ---- me with my homework.” Boşluğa hangisi gelir?","helps","help|Kişi “she”. Tek bir kız için eyleme -s eklenir.","don’t help|“She” ile “don’t” değil “doesn’t” kullanılır.","she varsa eyleme -s gelir."),
 [a("Küçük bir ezber: **he, she, it: s takar**. Öteki kişiler takmaz.",ciplar([['he','she','it'],['I','you','we']],['-s takar','takmaz'],w=40).replace('×',' '))],
 s("“They never argue.” ne demek?","Hiç tartışmazlar.","Bazen tartışırlar.|“Bazen” için “sometimes” gerekirdi. “Never” asla demek.","Her zaman tartışırlar.|“Her zaman” için “always” gerekirdi.","never asla demek, hiç tartışmazlar.")),
P(A1,'İki üç sözcük, tek anlam',[
 a("Türkçede “göz atmak” derken gözü atmayız. İngilizcede de bazı sözcükler birleşince **yeni anlam** alır."),
 a("Bu ünitenin en çok sorulanları bunlar.",tb([['get on well with','iyi anlaşmak'],['count on','güvenmek'],['back up','arka çıkmak'],['have … in common','ortak yönü olmak'],['keep a secret','sır saklamak'],['tell the truth','doğruyu söylemek']],['İngilizce','Türkçe'],(155,150))),
 a("“Count” [kaunt] tek başına saymak demektir. Ama “count **on** Ali”, Ali’yi saymak değil, Ali’ye **güvenmektir**."),
 a("“Secret” [sikrıt] sır demek. Sırrını tutan birine güvenirsin."),
 b("Birlikte: “I get on well with Su.”","I: ben","get on well with: iyi anlaşırım","Su ile iyi anlaşırım.")],
 s("“You can count on me.” cümlesini söyleyen ne diyor?","Bana güvenebilirsin.","Beni sayabilirsin.|“Count on” birlikte kullanılınca saymak anlamı kalmaz.","Benimle tartışabilirsin.|Tartışmak “argue” demek.","count on güvenmek demek."),
 [a("“Count **on**” derken bir şeyin **üstüne** yaslandığını düşün. “On” üstünde demek. Sırtını dayadığın kişi, güvendiğin kişidir.")],
 s("“We have many things in common.” diyen iki arkadaş için hangisi doğru?","Ortak yönleri çok.","Hiç benzemiyorlar.|“In common” ortak demek; tersini söylüyor.","Çok kavga ediyorlar.|Kavga için “fight” ya da “argue” gerekirdi.","in common ortak yön demek.")),
P(A2,'Davet: Would you like to…?',[
 a("Kapı çaldı, arkadaşın “Top oynamak ister misin?” dedi. Bu bir **davettir**. İngilizcesinin en bilinen yolu şu kalıptır: **Would you like to…?** [vud yu layk tu]"),
 a("Anlamı: “… ister misin?” Hemen ardından yapılacak iş gelir.",kl('Would you like=ister misin*','to come=gelmek / to my party=partime')),
 a("İş bildiren sözcük **yalın** kalır, ek almaz: “to come” olur, “to coming” olmaz."),
 a("Sık davet edilen işler:",sz('come over|kam ovır|bize gelmek','join us|coyn as|bize katılmak','go out|go aut|dışarı çıkmak','have lunch|hev lanç|öğle yemeği yemek','watch|voç|izlemek')),
 b("Birlikte kuralım: “Film izlemek ister misin?”","ister misin: Would you like","izlemek: to watch","bir film: a film","Would you like to watch a film?")],
 s("“Would you like to join us?” ne demek?","Bize katılmak ister misin?","Bizi seviyor musun?|“Like” tek başına sevmektir. “Would you like” ise “ister misin” demek.","Bize katıldın mı?|Bu geçmişi sorar. Kalıp ise davet ediyor.","would you like to: ister misin."),
 [a("İki cümleyi karşılaştır.",tb([['Do you like tea?','Çay sever misin? (genel)'],['Would you like tea?','Çay ister misin? (şimdi)']],None,(145,165))),a("“Do” sevdiğini sorar, “would” istediğini sorar. Davet eden “would” der.")],
 s("Hangisi bir davettir?","Would you like to go out?","Do you like music?|Bu, müzik sevip sevmediğini sorar; çağırmaz.","Where do you live?|Bu, nerede oturduğunu sorar.","would you like to go out: dışarı çıkmak ister misin.")),
P(A2,'Başka davet yolları',[
 a("Davet etmenin tek yolu o kalıp değil. Türkçede de “Gelir misin?”, “Gitsek mi?”, “Ne dersin?” deriz."),
 a("Üç kalıp daha var.",tb([['How about going out?','Dışarı çıkmaya ne dersin?'],['Shall we go out?','Dışarı çıkalım mı?'],['Let’s go out.','Haydi dışarı çıkalım.']],['İngilizce','Türkçe'],(155,155))),
 a("“How about” [hau ebaut] ile iş sözcüğü **-ing** alır: going, playing, watching. Ardından bir gün ya da ad da gelebilir: “How about Sunday?”"),
 a("“Shall we” [şel vi] ve “Let’s” [lets] ile iş sözcüğü yalın kalır: go, play, watch."),
 b("“Yarın satranç oynamaya ne dersin?”","ne dersin: How about","oynamak: playing (-ing aldı)","satranç: chess, yarın: tomorrow","How about playing chess tomorrow?")],
 s("“How about ---- basketball?” Boşluğa hangisi gelir?","playing","play|“How about”tan sonra iş sözcüğü -ing alır.","to play|“To” kalıbı “Would you like”tan sonra gelir.","how about ile -ing kullanılır."),
 [a("Kalıpları bir trenin vagonları gibi düşün. “How about” vagonuna eylem “-ing” ile bağlanır, “Would you like” vagonuna “to” bağlanır.",tb([['Would you like','to play?'],['How about','playing?'],['Shall we','play?']],None,(140,120)))],
 s("“Shall we meet at five?” ne yapıyor?","Buluşmayı öneriyor","Özür diliyor|Özür için “I’m sorry” denir.","Geçmişi anlatıyor|“Shall we” geçmişi değil, yapılacak işi önerir.","shall we meet: buluşalım mı.")),
P(A3,'Kabul etmek',[
 a("Davet geldi ve gitmek istiyorsun. Ne diyeceksin? Türkçede “Olur!”, “Çok isterim!” deriz."),
 a("İngilizcede en çok bunlar kullanılır.",sz('Yes, I’d love to.|yes ayd lav tu|Evet, çok isterim.','Sure!|şur|Elbette!','Why not?|vay nat|Neden olmasın?','Sounds great.|saundz greyt|Kulağa harika geliyor.','Good idea.|gud aydiı|İyi fikir.')),
 a("“I’d” iki sözcüğün kısasıdır: **I would**. Soruda “would” vardı, cevapta da o var."),
 a("Kabul eden kişi çoğu zaman bir şey **sorar**: “What time?” (Saat kaçta?), “Where?” (Nerede?)",ko('Ada|Would you like to come over?|Bize gelmek ister misin?','Efe|Sure! What time?|Elbette! Saat kaçta?')),
 b("Konuşmada boşluk varsa **iki yanına** bak.","Efe: ---- See you at six.","See you at six: altıda görüşürüz","geliyor, demek ki kabul ediyor","That sounds great.")],
 s("“---- What time does it start?” Boşluğa hangisi uyar? (Saat kaçta başlıyor?)","I’d love to.","I can’t come.|Gelmeyecek biri başlama saatini sormaz.","I’m sorry about that.|Bu bir özür. Davete kabul bildirmez.","saat soran kişi gelmeyi düşünüyor, kabul ediyor."),
 [a("Kabul sözlerinin hepsi **olumlu** kokar: yes, sure, love, great, good. Bir satırda bunları görüp “but” görmüyorsan kabul diyebilirsin."),b("Sına.","That sounds great! → kabul","Sure, see you there. → kabul")],
 s("Hangisi kabul bildirir?","That’s a good idea.","I’m busy.|“Busy” [bizi] meşgul demek; bu bir ret nedeni.","I don’t want to.|“İstemiyorum” demek.","iyi fikir diyen kişi kabul ediyor.")),
P(A3,'Kibarca reddetmek ve but tuzağı',[
 a("Gidemeyeceksin. “Hayır” deyip geçmek kaba olur. Türkçede de “Çok isterdim ama…” deriz."),
 a("Ret kalıpları:",tb([['I’m sorry, but I can’t.','Üzgünüm ama gelemem.'],['I’d love to, but I can’t.','Çok isterdim ama gelemem.'],['I’m afraid I can’t.','Korkarım gelemem.'],['Maybe next time.','Belki başka sefere.']],['İngilizce','Türkçe'],(155,155))),
 a("Tuzak burada: “I’d love to” kabul sözüdür. Ama arkasından **but** gelirse her şey tersine döner.",tb([['I’d love to.','kabul'],['I’d love to, but …','ret']],None,(170,100))),
 a("Sınavda cümlenin yarısını okuyup geçme. “But” var mı diye **sonuna kadar** bak."),
 a("Bir de istisna var: “Sure, but I’ll be late.” Bu “Elbette ama geç kalacağım” demek. Kişi geliyor. Yani “but”tan sonrasını mutlaka anla."),
 b("Birlikte: “I’d love to, but I’m ill.”","I’d love to: çok isterdim","but: ama","I’m ill [il]: hastayım","gelmiyor, ret")],
 s("“That sounds fun, but I have a match.” diyen kişi ne yapıyor? (match: maç)","Reddediyor","Kabul ediyor|Başı olumlu ama “but” sonrasını oku: maçı var.","Özür kabul ediyor|Ortada özür yok; bir davete cevap veriyor.","but sonrasında engel var, gelemiyor."),
 [a("“But”ı yoldaki bir viraj gibi düşün. Virajdan **sonraki** yol, gerçekten gittiğin yoldur."),b("Virajdan sonrasına bak.","I’d love to, but **I can’t**. → gelmiyor","Sure, but **I’ll come late**. → geliyor")],
 s("“I’d love to, but I’m busy tonight.” Kişi bu akşam geliyor mu?","Hayır, meşgul","Evet, çok istiyor|İstiyor ama “but” sonrasında “busy”, yani meşgul diyor.","Belli değil|“Busy tonight” açık: bu akşam meşgul.","busy meşgul demek, gelemiyor.")),
P(A3,'Bahane söylemek: have to',[
 a("Reddettikten sonra neden söylenir. Bu nedene **bahane** ya da mazeret denir. İngilizcesi “excuse” [ikskyus]."),
 a("En sık kalıp **have to** [hev tu]: -mek zorunda olmak.",kl('I=ben / have to=zorundayım* / study=ders çalışmak')),
 a("“He, she” ile “has to” [hez tu] olur: “She has to study.”"),
 a("Sık geçen bahaneler:",tb([['I have to study.','Ders çalışmalıyım.'],['I have to help my mum.','Anneme yardım etmeliyim.'],['I’m visiting my aunt.','Teyzeme gidiyorum.'],['I have an exam.','Sınavım var.'],['I’m ill.','Hastayım.']],['bahane','Türkçe'],(155,155))),
 a("Soruda **Why** [vay] görürsen neden soruluyor. “Because” [bikoz] çünkü demek; cevap onunla başlar."),
 b("“Can: I can’t come. I have to help my dad.” Why can’t he come?","Why: neden gelemiyor?","“I can’t”tan sonraki cümleye bak","help my dad: babama yardım","Because he has to help his dad.")],
 s("“I’m afraid I can’t. ----” Boşluğa bahane olarak hangisi uyar?","I have to visit my grandma.","See you tomorrow.|“Yarın görüşürüz” demek; neden bildirmez.","It’s a great idea.|“Harika fikir” demek; retten sonra gelmez.","büyükannemi ziyaret etmem gerek, bu bir neden."),
 [a("Kendine sor: “Neden gelemiyor?” Bu soruya cevap veren cümle bahanedir. Cevap vermeyen cümleyi ele."),b("Neden gelemiyor?","I have a maths exam. ✓ cevap veriyor","I love parties. ✗ cevap vermiyor")],
 s("“She has to finish her project.” ne demek?","Projesini bitirmesi gerekiyor.","Projesini bitirdi.|“Has to” bitmiş işi değil, gerekliliği anlatır.","Projesini seviyor.|Sevmek “like” ya da “love” demek.","has to: zorunda, gerekiyor.")),
P(A3,'Özür dilemek ve affetmek',[
 a("Arkadaşının kitabını evde unuttun. Ne dersin? “Özür dilerim.” İngilizcesi: “I’m sorry.” [aym sori]"),
 a("Daha resmî söyleyişi “I apologize” [ay ıpalıcayz]. İsim hâli “apology”: özür."),
 a("Özre ve teşekküre verilen cevaplar **farklıdır**. Bunları karıştırmak sık görülür.",tb([['I’m sorry.','That’s OK. / Never mind. / Don’t worry.'],['Thank you.','You’re welcome.']],['söylenen','cevabı'],(110,195))),
 a("“Never mind” [nevır maynd]: boş ver, önemli değil. “Don’t worry” [dont vöri]: üzülme, dert etme."),
 a("Özür konuşması:",ko('Tuna|I’m sorry, I’m late.|Özür dilerim, geciktim.','Su|Never mind. Come in.|Önemli değil. İçeri gel.'))],
 s("“I’m sorry, I lost your pen.” diyene hangisi söylenir?","That’s OK. Don’t worry.","You’re welcome.|Bu “rica ederim” demek; teşekküre söylenir.","Yes, I’d love to.|Bu bir davete verilen kabul cevabı.","özre “sorun değil, üzülme” denir."),
 [a("Üç kapı düşün: davet kapısı, teşekkür kapısı, özür kapısı. Her birinin anahtarı ayrı.",tb([['davet','I’d love to.'],['teşekkür','You’re welcome.'],['özür','Never mind.']],['kapı','anahtar'],(110,150)))],
 s("“Thanks for your help.” diyene ne denir? (thanks: teşekkürler)","You’re welcome.","Never mind, I’m late.|“Geciktim” sözünün teşekkürle ilgisi yok.","I’m sorry.|Teşekkür edene özür dilenmez.","teşekküre you’re welcome denir.")),
P(A4,'Gün, saat, yer: davet kartı okumak',[
 a("Davet kartı sınavda çok çıkar. Kartta hep aynı şeyler yazar: ne, ne zaman, nerede."),
 a("Soru sözcüklerini tanıyalım.",sz('What|vat|ne','When|ven|ne zaman','Where|ver|nerede','Who|hu|kim','Why|vay|neden','What time|vat taym|saat kaçta')),
 a("Günler: Monday pazartesi, Tuesday salı, Wednesday çarşamba, Thursday perşembe, Friday cuma, Saturday cumartesi, Sunday pazar."),
 a("Günün önünde **on**, saatin önünde **at** vardır: “on Friday at 5 p.m.” cuma günü saat 17.00’de."),
 a("“p.m.” öğleden sonra ve akşam, “a.m.” gece yarısından öğlene kadar demektir. 10 a.m. sabah 10, 10 p.m. gece 10."),
 a("Şimdi kartı okuyalım.",ks('Where: Green Park','When: Sunday, 2 p.m.','Bring: some fruit','Please call me before Friday.',bas='PICNIC')),
 b("Karttan bilgi çek.","Nerede? Green Park","Ne zaman? pazar, saat 14.00","Ne getirilecek? biraz meyve (fruit)","Ne zaman haber verilecek? cumadan önce (before)")],
 s("Kartta “When: Saturday, 11 a.m.” yazıyor. Ne zaman gidersin?","cumartesi sabah 11’de","cumartesi gece 11’de|Gece için “p.m.” yazardı. “a.m.” öğleden öncedir.","pazar sabah 11’de|“Saturday” cumartesi, “Sunday” pazar demek.","Saturday cumartesi, a.m. öğleden önce."),
 [a("“a.m.” için **a**çılış, günün ilk yarısı diye düşün. “p.m.” ise günün ikinci yarısı.",tb([['9 a.m.','sabah 09.00'],['3 p.m.','öğleden sonra 15.00'],['8 p.m.','akşam 20.00']],None,(90,170)))],
 s("“Where is the party?” sorusunun cevabı hangisi olabilir?","At Can’s house","At six o’clock|Bu bir saat. “Where” ise yer sorar.","Because it’s fun|“Because” neden bildirir. “Where” yer sorar.","where yer sorar, Can’ın evinde.")),
P(A4,'Sınavın İngilizce cümleleri',[
 a("Sınavda sorunun kendisi de İngilizcedir. Merak etme, hep aynı birkaç cümle gelir."),
 a("Bunları gördüğünde ne isteneceğini bil.",tb([['… completes the conversation?','Konuşmayı hangisi tamamlar?'],['… is correct?','Hangisi doğru?'],['… is NOT correct?','Hangisi doğru DEĞİL?'],['According to the text …','Metne göre …'],['… does NOT have an answer?','Hangisinin cevabı YOK?']],['soru cümlesi','anlamı'],(160,150),13)),
 a("**NOT** büyük harfle yazılır. Onu görünce daire içine al: aradığın, **uymayan** seçenektir."),
 a("Şu üç sözcük de sorularda geçer: “invitation” [inviteyşın] davet, “accept” [ıksept] kabul etmek, “refuse” [rifyuuz] reddetmek."),
 a("Boşluk doldurmada yalnız önceki cümleye bakma. İpucu çoğu zaman boşluktan **sonraki** cümlededir."),
 b("Birlikte: “A: Shall we play tennis? B: ---- It’s raining.”","soru: tenis oynayalım mı?","sonrası: It’s raining, yağmur yağıyor","engel var, yani ret","I’m afraid we can’t.")],
 s("“Which is NOT correct?” sorusunda neyi işaretlersin?","yanlış bilgiyi","doğru bilgiyi|“Correct” doğru demek ama önünde NOT var.","en uzun şıkkı|Uzunluk bir ipucu değildir; anlamına bak.","NOT varsa doğru olmayanı ararsın."),
 [a("Her şıkkın yanına küçük bir işaret koy: metinde varsa ✓, yoksa ✗. NOT sorusunda ✗ olan cevaptır."),b("NOT sorusu böyle görünür.","✓ ✓ ✗ ✓","cevap: ✗ olan")],
 s("“A: Would you like to come? B: ---- See you there.” İpucu hangi sözde?","See you there","Would you like|Bu davetin kendisi. Kabul mü ret mi, onu söylemez.","hiçbir yerde yok|Boşluktan sonraki cümleye bak: “Orada görüşürüz.”","orada görüşürüz diyen geliyor, yani kabul.")),
P(A4,'Hepsi birlikte',[
 a("Şimdi bütün öğrendiklerini tek konuşmada kullanalım. Önce acele etmeden oku.",ko('Ela|Would you like to go to the cinema on Friday?|Cuma günü sinemaya gitmek ister misin?','Can|I’d love to, but I have to visit my grandpa.|Çok isterdim ama dedemi ziyaret etmeliyim.','Ela|How about Sunday, then?|O zaman pazara ne dersin?','Can|Sunday is great! What time?|Pazar harika! Saat kaçta?')),
 a("Soruya nereden başlarım? **Önce soru cümlesini oku**, ne aradığını bil. Sonra konuşmada o yeri bul."),
 b("Soru 1: Why can’t Can go on Friday?","Why: neden","Friday için söylediği yere git","I have to visit my grandpa","Because he has to visit his grandpa."),
 b("Soru 2: When are they going to meet?","When: ne zaman","cuma olmadı, yeni öneri: Sunday","Can: Sunday is great!","On Sunday."),
 a("Dikkat: Konuşmada iki gün geçti. İlk gördüğün günü değil, **sonunda anlaşılan** günü seçtik.")],
 s("Aynı konuşmaya göre hangisi doğru?","Can accepts the second invitation.","Can refuses both invitations.|“Refuse” reddetmek, “both” ikisi de demek. Pazar için “great” dedi.","Ela can’t go on Sunday.|Pazarı öneren zaten Ela.","ikinci daveti, yani pazarı kabul etti (accept)."),
 [b("Her satırın yanına tek sözcük yaz.","1. satır: davet, cuma","2. satır: ret, dede","3. satır: yeni öneri, pazar","4. satır: kabul"),a("Bu dört not, konuşmanın tamamıdır. Artık soruların cevabını notlarında ararsın.")],
 s("“A: Shall we go fishing on Saturday? B: I can’t on Saturday. How about Sunday? A: OK.” Hangi gün gidiyorlar?","Sunday","Saturday|B cumartesi gelemeyeceğini söyledi: “I can’t”.","İki gün de|Yalnız sonunda OK denen günde anlaştılar.","son anlaşılan gün pazar, Sunday.")),
]
def _t(o):
    if isinstance(o,dict):return {k:_t(v) for k,v in o.items()}
    if isinstance(o,list):return [_t(v) for v in o]
    return o if not isinstance(o,str) or '<svg' in o else _f(o)
parca=_t(parca)

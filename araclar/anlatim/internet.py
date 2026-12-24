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
A1,A2,A3,A4='Bilgisayar sözcükleri','İnternet alışkanlıkları','Davet, bahane, güvenlik','Sınavdaki gibi'
parca=[
P(A1,'Bilgisayarın parçaları',[
 a("Bu ünitenin sözcüklerinin çoğunu telefonunda her gün görüyorsun. Şimdi Türkçelerini öğreneceğiz. Köşeli ayraçta yaklaşık okunuş var: computer [kımpyutır] bilgisayar."),
 a("Parçalar:",sz('screen|skriin|ekran','keyboard|kiibord|klavye','key|kii|tuş','mouse|maus|fare','printer|printır|yazıcı','laptop|leptap|dizüstü bilgisayar')),
 a("Yerlerini şekilde görelim.",S(150,R(70,8,130,76,B1),T(135,51,'screen',16),R(60,96,150,30,BY),T(135,116,'keyboard',15),R(226,96,26,34,B2,12),T(239,146,'mouse',13),R(236,20,72,44,B3),T(272,47,'printer',14))),
 a("“Mouse” hayvan olan fareyle aynı sözcüktür. “Key” anahtar da demek, ama klavyede **tuş** olur."),
 b("Birlikte: “The printer isn’t working.”","printer: yazıcı","isn’t working [vörking]: çalışmıyor","Yazıcı çalışmıyor.")],
 s("“My keyboard is new.” Yeni olan ne?","klavye","ekran|Ekran “screen” demek.","fare|Fare “mouse” demek.","keyboard klavye demek."),
 [a("Sözcüğü parçala: key **tuş**, board [bord] **tahta**. Tuş tahtası, yani klavye. “Print” yazdırmak, print**er** yazdıran.",kl('key=tuş / board=tahta','print=yazdır / er=-an*'))],
 s("“I can’t see anything on the ----.” (Üzerinde hiçbir şey göremiyorum.) Hangisi uyar?","screen","keyboard|Klavyede yazı yazılır; görüntüye ekrandan bakılır.","printer|Yazıcı kâğıda basar; görüntü ekranda çıkar.","görüntü ekranda olur, screen.")),
P(A1,'Tıkla, yaz, sil: düğme sözcükleri',[
 a("Ekrandaki düğmelerin üstünde birer **eylem** yazar. Onları bilirsen ne olacağını da bilirsin."),
 a("En sık görülenler:",sz('click|klik|tıklamak','type|tayp|(klavyeyle) yazmak','send|send|göndermek','delete|diliit|silmek','search|sörç|aramak','share|şer|paylaşmak','turn on|törn on|açmak','turn off|törn of|kapatmak')),
 a("“Turn **on**” aç, “turn **off**” kapat. Tek sözcük anlamı ters çevirir."),
 a("“File” [fayl] dosya, “website” [vebsayt] site, “email” [iimeyl] e-posta, “link” [link] bağlantı adresi, “memory stick” [memıri stik] taşınabilir bellek."),
 b("“Click on the link and type your name.”","click on the link: bağlantıya tıkla","and: ve","type your name: adını yaz")],
 s("“Turn off the computer.” ne diyor?","Bilgisayarı kapat.","Bilgisayarı aç.|Aç demek için “turn on” gerekirdi.","Bilgisayarı sil.|Silmek “delete” demek.","turn off kapat demek."),
 [a("Bir ışık düğmesi düşün. Üstünde **ON** yazıyorsa yanar, **OFF** yazıyorsa söner.",tb([['ON','açık'],['OFF','kapalı']],None,(110,110)))],
 s("“Delete this email.” ne diyor?","Bu e-postayı sil.","Bu e-postayı gönder.|Göndermek “send” demek.","Bu e-postayı oku.|Okumak “read” demek.","delete silmek demek.")),
P(A1,'Download ve upload: yönü bul',[
 a("Bir şarkıyı siteden bilgisayarına aldın. Sonra bir fotoğrafını siteye koydun. İki iş, **iki ters yön**."),
 a("“Down” [daun] aşağı, “up” [ap] yukarı demek. İnternet yukarıda, sen aşağıdasın.",S(150,R(60,6,200,34,B1),T(160,28,'Internet',15),R(60,108,200,34,B2),T(160,130,'my computer',15),L(100,46,100,100,'c-vurgu'),L(92,90,100,101),L(108,90,100,101),T(92,78,'download',14,a='end'),L(220,46,220,100,'c-vurgu'),L(212,56,220,45),L(228,56,220,45),T(230,78,'upload',14,a='start'))),
 a("**Download** [daunlod]: internetten sana iner, indirmek. **Upload** [aplod]: senden internete çıkar, yüklemek."),
 a("Cümlede yönü **from** [from] ve **to** [tu] söyler: from -den, to -e."),
 b("“I ---- the photo from my phone to the website.”","from my phone: telefonumdan","to the website: siteye","benden siteye, yukarı","upload")],
 s("“from the website to my laptop” (siteden dizüstüme) hangi iştir?","download","upload|Upload’da dosya senden siteye gider. Burada sana geliyor.","delete|“Delete” silmek demek; burada dosya taşınıyor.","sana iniyor, download."),
 [a("Yukarıdaki raftan kitap **indirirsin** (down). Kitabı rafa geri **kaldırırsın** (up). Raf internettir."),b("Dene.","raftan bana → download","benden rafa → upload")],
 s("“Ela puts her drawing on her blog.” (Çizimini bloğuna koyuyor.) Ne yapmış olur?","uploads it","downloads it|Blog internettedir. Çizim Ela’dan oraya gidiyor, ona gelmiyor.","prints it|“Print” kâğıda basmak demek.","Ela’dan internete, upload.")),
P(A1,'Hesap işleri: sign up, log in, log off',[
 a("Bir siteye ilk gelişinde kayıt olursun. Sonraki gelişlerinde yalnız giriş yaparsın. Bitince çıkarsın."),
 a("Sırasıyla:",yol('sign up|kayıt ol (ilk kez)','log in|giriş yap','log off / log out|çıkış yap')),
 a("Okunuşlar: sign up [sayn ap], log in [log in], log off [log of]."),
 a("Girişte istenenler:",sz('account|ıkaunt|hesap','username|yuzırneym|kullanıcı adı','password|pesvörd|şifre')),
 b("“You need a password to log in.”","you need [niid]: ihtiyacın var","a password: bir şifre","to log in: giriş yapmak **için**","Giriş yapmak için şifre gerekir.")],
 s("Sitede hesabın yok. Önce ne yaparsın?","sign up","log in|Giriş için önce hesabın olmalı.","log off|Çıkış yapmak demek; daha girmedin.","hesap açmak, sign up."),
 [a("Bir spor kulübü düşün. İlk gün kayıt olursun: **sign up**. Her gün kapıdan girersin: **log in**. Akşam çıkarsın: **log off**.")],
 s("Okuldaki ortak bilgisayardan kalkıyorsun. Hesabın açık kalmasın diye ne yaparsın?","log off","sign up|Bu, yeni kayıt demek; hesabı kapatmaz.","type|“Type” yazı yazmak demek.","çıkış yaparsın, log off.")),
P(A2,'İnternette ne yaparız?',[
 a("“İnternete girmek” için **go online** [go onlayn] denir. “Online” çevrim içi, “offline” [oflayn] çevrim dışı."),
 a("İnternetteki işler:",tb([['surf the Net','internette gezinmek'],['do research','araştırma yapmak'],['chat with friends','arkadaşlarla yazışmak'],['make video calls','görüntülü aramak'],['play online games','çevrim içi oyun oynamak'],['watch videos','video izlemek'],['check emails','e-postalara bakmak']],['İngilizce','Türkçe'],(155,155))),
 a("Önce internete bağlanırsın: “connect to the Internet” [kınekt]. “Wi-fi” kablosuz bağlantıdır."),
 a("Okunuşlar: surf [sörf], research [risörç], chat [çet], check [çek]."),
 a("“Search engine” [sörç encin] arama motoru. Merak ettiğini oraya yazarsın."),
 a("Alışkanlıkta kişi **he, she** ise eylem **-s** alır: “I chat”, “She chat**s**”. Olumsuzu “I don’t chat”, “She doesn’t chat”."),
 b("“My brother doesn’t play online games.”","my brother: erkek kardeşim (he)","doesn’t play: oynamaz","Kardeşim çevrim içi oyun oynamaz.")],
 s("“She does research for school.” ne demek?","Okul için araştırma yapar.","Okulda oyun oynar.|Oyun oynamak “play games” demek.","Okuldan arkadaşlarıyla yazışır.|Yazışmak “chat” demek.","do research araştırma yapmak."),
 [a("Sözcükteki tanıdık parçayı yakala: re**search** içinde “search”, yani arama var. Araştırma da arayarak yapılır.")],
 s("“He ---- videos every evening.” Hangisi uyar?","watches","watch|Kişi “he”. Eylem -es almalı.","watching|“-ing” tek başına alışkanlık cümlesi kurmaz.","he ile watches olur.")),
P(A2,'Ne için? What … for? ve to',[
 a("Kürek ne içindir? Kazmak **için**. İnternet ne içindir? Herkesin cevabı başka."),
 a("Soru: “What do you use the Internet **for**?” İnterneti **ne için** kullanırsın? “Use” [yuuz] kullanmak demek."),
 a("Cevapta **to + eylem** gelir. Buradaki “to” **-mek için** demektir.",kl('I use it=onu kullanırım','to learn=öğrenmek için* / English=İngilizce')),
 a("Dikkat: “to” her zaman bu anlama gelmez. Ardından **yer** gelirse -e, -a olur: “to school” okula. Ardından **eylem** gelirse “için” diye dene."),
 b("Birlikte: “I go online to check my emails.”","I go online: internete girerim","to check: bakmak için","my emails: e-postalarım","E-postalarıma bakmak için internete girerim.")],
 s("“What do you use your tablet for?” sorusuna hangisi cevap olur?","To read books.","In my room.|“Odamda” demek; yer bildirir. Soru amacı soruyor.","Every evening.|“Her akşam” demek; sıklık bildirir.","kitap okumak için, bir amaç."),
 [a("Her soru sözcüğünün bir cevap türü vardır. Cevabı türüne göre seç.",tb([['What … for?','to learn (amaç)'],['Where?','at home (yer)'],['How often?','every day (sıklık)'],['Who … with?','with Can (kişi)']],['soru','cevap'],(125,170)))],
 s("“She uses her phone to take photos.” Telefonunu ne için kullanıyor?","fotoğraf çekmek için","fotoğraf satmak için|“Take photos” fotoğraf çekmek demek.","arkadaşını aramak için|Aramak “call” demek; cümlede yok.","to take photos: çekmek için.")),
P(A2,'Ne sıklıkta, kaç saat?',[
 a("İnternet anketleri iki şey sorar: **kaç kez** giriyorsun ve **ne kadar** kalıyorsun."),
 a("Soru ve cevaplar:",tb([['How often …?','ne sıklıkta','twice a day'],['How many hours …?','kaç saat','two hours a day'],['How long …?','ne kadar süre','for an hour']],['soru','Türkçe','cevap'],(118,82,112))),
 a("“Once” [vans] bir kez, “twice” [tvays] iki kez, “three times” üç kez. “A day” [ı dey] günde, “a week” haftada."),
 a("Sıklık sözcükleri: always her zaman, usually genellikle, often sık sık, sometimes bazen, rarely nadiren, never hiç."),
 a("Çok fazla kalana **Internet addict** [edikt] denir: internet bağımlısı. “Spend time” [spend taym] zaman geçirmek."),
 b("“Can spends three hours a day online.”","spends: geçirir","three hours: üç saat","a day: günde","Can internette günde üç saat geçirir.")],
 s("“How often do you go online?” sorusuna hangisi uyar?","Three times a day.","For two hours.|“İki saat boyunca” demek; süredir. “How long” sorulsaydı uyardı.","With my cousin.|“Kuzenimle” demek; kişi bildirir.","günde üç kez, bu bir sıklık."),
 [a("Yüzmeye gitmeyi düşün. Haftada **iki kez** gidersin: how often. Her gidişte **bir saat** kalırsın: how long. İkisi ayrı şeydir.")],
 s("“He rarely uses the Internet.” Hangisi doğru?","Az kullanır.","Hiç kullanmaz.|Hiç için “never” gerekirdi. “Rarely” az ama var.","Her gün kullanır.|“Every day” olurdu; “rarely” nadiren demek.","rarely nadiren, yani az.")),
P(A3,'Çevrim içi davet ve cevabı',[
 a("“Akşam görüntülü konuşalım mı?” Bu bir davet. İnternet ünitesinde davetler de çok sorulur."),
 a("Davet kalıpları:",tb([['Would you like to chat?','Sohbet etmek ister misin?'],['Shall we chat?','Sohbet edelim mi?'],['How about chatting?','Sohbet etmeye ne dersin?']],['İngilizce','Türkçe'],(155,155))),
 a("Okunuşlar: would you like to [vud yu layk tu], shall we [şel vi], how about [hau ebaut]."),
 a("Kabul: “Sure!” [şur] elbette, “I’d love to.” [ayd lav tu] çok isterim, “Sounds great.” kulağa harika geliyor."),
 a("Ret: “I’d love to, **but** …” çok isterdim **ama** … “But” [bat] görürsen dur, arkasını oku."),
 b("“A: Shall we play online? B: ---- I’ll log in now.”","shall we play: oynayalım mı","I’ll log in now: şimdi giriyorum","giriyor, demek ki kabul","Sure!")],
 s("“I’d love to, but I have an exam.” diyen ne yapıyor? (exam: sınav)","Reddediyor","Kabul ediyor|Başı olumlu ama “but” sonrasında sınavı olduğunu söylüyor.","Davet ediyor|Soru sormuyor, bir davete cevap veriyor.","but sonrasında engel var."),
 [a("“But” bir turnike gibidir. Önündeki güzel sözü geçirir ama kişiyi geçirmez. Kararı, turnikeden sonraki söz verir."),b("Turnikeden sonrası:","I’d love to, but **I’m busy**. → gelmiyor","I’d love to! → geliyor")],
 s("“---- having a video call at eight?” Boşluğa hangisi uyar?","How about","Would you like|Bu kalıptan sonra “to have” gelirdi; burada “having” var.","Shall we|Bundan sonra yalın “have” gelirdi.","how about ile -ing gelir.")),
P(A3,'Bahaneler: bozuk, yavaş, meşgul',[
 a("Reddeden kişi bir neden söyler. Buna **bahane** denir: excuse [ikskyus]. İnternetin kendine göre bahaneleri vardır."),
 a("Sık geçenler:",tb([['My computer is broken.','Bilgisayarım bozuk.'],['The connection is slow.','Bağlantı yavaş.'],['The battery is low.','Pil az.'],['I have to study.','Ders çalışmalıyım.'],['I forgot my password.','Şifremi unuttum.']],['bahane','Türkçe'],(160,150))),
 a("Okunuşlar: broken [brokın], connection [kınekşın], slow [slo], battery [betıri], forgot [forgat]."),
 a("“Broken” kırık demek ama aygıtlar için **bozuk** anlamına gelir."),
 a("Uygun bahane, davetle **ilgili** olandır. Çevrim içi oyuna çağrılan “bisikletim bozuk” derse bahane tutmaz."),
 b("“Would you like to have a video chat?” Bahane seçelim.","My camera is broken. → ilgili ✓","My bike is broken. → ilgisiz ✗","I’d love to, but my camera is broken.")],
 s("“Let’s play an online game.” (Haydi oynayalım.) Hangisi uygun bir bahanedir?","My laptop is broken.","I love online games.|Sevmek bir engel değildir.","I’m online now.|Çevrim içi olmak oynamaya engel değil, tersine uygundur.","bilgisayar bozuksa oynayamaz."),
 [a("Bahaneyi “**Bu yüzden yapamam**” sözüyle sına."),b("Sına.","Laptop bozuk, bu yüzden oynayamam. ✓","Oyunları severim, bu yüzden oynayamam. ✗")],
 s("“The connection is very slow today.” Sorun ne?","bağlantı yavaş","bağlantı pahalı|Pahalı “expensive” demek; “slow” yavaş.","bilgisayar kayıp|Kayıp “lost” demek; cümlede bağlantı var.","slow yavaş demek.")),
P(A3,'Güvenlik kuralları',[
 a("Evin anahtarını tanımadığına vermezsin. Şifre de internetteki anahtarındır. Kurallar **yap** ya da **yapma** diye yazılır."),
 a("Yapma: başa **Don’t** [dont] gelir. Yap: cümle doğrudan eylemle başlar.",tb([['Use a strong password.','Güçlü bir şifre kullan.'],['Don’t share your password.','Şifreni paylaşma.'],['Don’t open strange emails.','Tuhaf e-postaları açma.'],['Tell an adult.','Bir yetişkine söyle.']],['kural','Türkçe'],(160,150))),
 a("“Should” [şud] **-meli**, “shouldn’t” [şudınt] **-memeli** demek: “You shouldn’t share your address.” Adresini paylaşmamalısın."),
 a("Yeni sözcükler: safe [seyf] güvenli, stranger [streyncır] yabancı, personal information [pörsınıl informeyşın] kişisel bilgi."),
 b("“Don’t send photos to strangers.”","don’t send: gönderme","photos: fotoğraf","to strangers: yabancılara","Yabancılara fotoğraf gönderme.")],
 s("“You shouldn’t write your phone number online.” ne diyor?","Numaranı internete yazmamalısın.","Numaranı internete yazmalısın.|“Shouldn’t” sonundaki -n’t olumsuz yapar.","Numaranı değiştirmelisin.|Değiştirmek “change” demek; cümlede yok.","shouldn’t: -memeli."),
 [a("Kuralları iki sütuna ayır.",tb([['a strong password','your password'],['tell an adult','your address'],['','strange emails']],['YAP (✓)','UZAK DUR (✗)'],(140,145)))],
 s("Hangisi güvenli bir davranıştır?","using a strong password","sharing your address|Adres kişisel bilgidir; paylaşılmaz.","opening emails from strangers|Yabancıdan gelen e-posta zararlı olabilir.","güçlü şifre kullanmak güvenlidir.")),
P(A4,'Anket ve grafik okumak',[
 a("Sınavda “Gençler interneti ne için kullanıyor?” anketi grafik olur. Uzun çubuk, çok kişi demektir."),
 a("Örnek: 30 öğrenciye sorulmuş.",S(110,*[z for i,(t,v) in enumerate((('games',15),('videos',10),('homework',5))) for z in (T(92,28+i*32,t,14,a='end'),R(100,12+i*32,v*11,22,B1,2),T(108+v*11,28+i*32,str(v),14,a='start'))],L(100,6,100,104))),
 a("Karşılaştırma sözleri:",tb([['the most popular','en yaygın'],['more … than','-den daha çok'],['less … than','-den daha az'],['as … as','… kadar, eşit'],['nobody','hiç kimse'],['everybody','herkes']],['İngilizce','Türkçe'],(150,130))),
 b("Grafiği cümleye çevirelim.","en uzun çubuk: games, the most popular","videos 10, homework 5","Videos are more popular than homework."),
 a("Soru tipi de önemli. “is **NOT** correct” yanlış olanı ister. “does **NOT** have an answer” metinde cevabı olmayan soruyu ister.")],
 s("Aynı grafiğe göre hangisi doğru?","Homework is less popular than videos.","Nobody does homework online.|“Nobody” hiç kimse demek; 5 kişi var.","Videos are as popular as games.|“As … as” eşitlik bildirir; 10 ile 15 eşit değil.","5, 10’dan az: less popular.",S(110,*[z for i,(t,v) in enumerate((('games',15),('videos',10),('homework',5))) for z in (T(92,28+i*32,t,14,a='end'),R(100,12+i*32,v*11,22,B1,2),T(108+v*11,28+i*32,str(v),14,a='start'))],L(100,6,100,104))),
 [a("Şıktaki iki adı bul, yanlarına sayılarını yaz, aradaki işareti koy."),b("“Homework is less popular than videos.”","homework 5, videos 10","5 < 10","less doğru ✓")],
 s("“10 students chat, 10 students play games.” Hangisi doğru?","Chatting is as popular as playing games.","Chatting is more popular.|Sayılar aynı; biri ötekinden çok değil.","Nobody plays games.|On kişi oynuyor.","10 ile 10 eşit: as … as.")),
P(A4,'Hepsi birlikte',[
 a("Şimdi sınavdaki gibi bir metin. Bir kez durmadan oku.",ks('I’m Arda. I go online twice a day to do research. I never share my password. My friend invited me to an online game tonight, but I can’t join. My computer is broken.')),
 a("Soruya nereden başlarım? Önce **soru sözcüğüne** bak: Why neden, How often sıklık, What … for amaç. Sonra metinde o türden bilgiyi ara."),
 b("Metni etiketleyelim.","twice a day → sıklık","to do research → amaç","never share → güvenlik","but I can’t join → ret","computer is broken → bahane"),
 b("Soru: Why can’t Arda join the game?","Why: neden","can’t join’den sonrasına bak","My computer is broken.","Because his computer is broken."),
 a("Etiketleri koyunca her sorunun cevabı hazır olur. Sınavda bunu kalemle kenara yapabilirsin.")],
 s("Aynı metne göre Arda interneti ne için kullanıyor?","to do research","to play games|Oyun daveti var ama katılamıyor; kullanım amacı olarak yazılmamış.","twice a day|Bu sıklık; amaç değil.","to do research: araştırma yapmak için.",ks('I’m Arda. I go online twice a day to do research. I never share my password. My friend invited me to an online game tonight, but I can’t join. My computer is broken.')),
 [a("Soru **What … for** ise metinde “to + eylem” ara."),b("Tarama:","“to do research” ✓ to + eylem","“to an online game” ✗ to + ad","cevap: to do research")],
 s("“Su: Shall we chat tonight? Can: Sorry, the connection is bad.” Can’ın bahanesi ne?","The connection is bad.","He is busy.|Meşgul olduğunu söylemiyor.","His phone is broken.|Telefondan söz edilmiyor.","bağlantı kötü, connection.")),
]
def _t(o):
    if isinstance(o,dict):return {k:_t(v) for k,v in o.items()}
    if isinstance(o,list):return [_t(v) for v in o]
    return o if not isinstance(o,str) or '<svg' in o else _f(o)
parca=_t(parca)

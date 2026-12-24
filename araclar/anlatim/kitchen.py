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
A1,A2,A3,A4='Mutfağı tanıyalım','Tarifin dili','Pişirme ve tat','Sınavdaki gibi'
parca=[
P(A1,'Mutfaktaki araçlar',[
 a("Bu ünitede İngilizce **yemek tarifi** okuyacağız. Hiç İngilizce bilmiyorsan bile olur; mutfağı zaten tanıyorsun. Köşeli ayraçta yaklaşık okunuş yazar: kitchen [kiçın] mutfak, recipe [resıpi] tarif, dish [diş] yemek."),
 a("Önce elimizin altındaki araçlar:",sz('knife|nayf|bıçak','spoon|spuun|kaşık','fork|fork|çatal','plate|pleyt|tabak','bowl|bol|kâse','pot|pot|tencere','pan|pen|tava')),
 a("“Knife” sözcüğünde baştaki **k okunmaz**: nayf."),
 a("Yemeğin piştiği yerler: “oven” [avın] **fırın**, “cooker” [kukır] **ocak**."),
 a("“With” [vit] **ile**, “in” [in] **içinde** demek. Bir işin neyle, nerede yapıldığını söylerler."),
 b("Birlikte: “with a knife” ve “in a bowl”","with: ile","with a knife: bir bıçakla","in: içinde","in a bowl: bir kâsenin içinde")],
 s("“Put it in a pan.” (Onu koy) Nereye koyacaksın?","tavaya","tencereye|Tencere “pot” demek. “Pan” ile benziyor ama farklı.","tabağa|Tabak “plate” demek.","pan tava demek."),
 [a("Benzeyen ikisini yan yana koyalım. Pan yayvandır, pot derindir.",S(96,R(40,40,90,18,B2),L(130,48,160,48),T(90,84,'pan: tava',14),R(200,14,70,46,B1),L(192,24,200,24),L(270,24,278,24),T(235,84,'pot: tencere',14)))],
 s("“Eat the soup with a spoon.” (soup: çorba) Çorbayı neyle içiyorsun?","kaşıkla","çatalla|Çatal “fork” demek.","bıçakla|Bıçak “knife” demek.","spoon kaşık demek.")),
P(A1,'Malzemeler: ingredients',[
 a("Yemeği yapmak için gereken şeylere **malzeme** denir. İngilizcesi “ingredients” [ingridyınts]. Tarif çoğu zaman onunla başlar."),
 a("En sık geçenler:",sz('egg|eg|yumurta','flour|flauır|un','milk|milk|süt','butter|batır|tereyağı','oil|oyıl|yağ','salt|solt|tuz','sugar|şugır|şeker','water|votır|su')),
 a("Sebze ve benzerleri:",sz('onion|anyın|soğan','potato|poteyto|patates','tomato|tımeyto|domates','carrot|kerıt|havuç','cheese|çiiz|peynir','rice|rays|pirinç','meat|miit|et')),
 a("Birden çok olunca sona **-s** ya da -es gelir: egg → egg**s**, tomato → tomato**es**. Türkçedeki -ler gibi."),
 b("Birlikte: “We need three eggs and some flour.”","we need [niid]: ihtiyacımız var","three eggs: üç yumurta","and: ve","some flour: biraz un")],
 s("“We need some butter.” Neye ihtiyaç var?","tereyağına","yağa|Sıvı yağ “oil” demek. “Butter” ise tereyağı.","una|Un “flour” demek.","butter tereyağı demek."),
 [a("Beyaz olanları ayırıp ezberle: milk süt, salt tuz, sugar şeker, flour un, rice pirinç. Kalanların çoğu renkli: egg, tomato, carrot, butter.")],
 s("“What ingredients do we need?” sorusuna hangisi cevap olur?","Two eggs and some milk.","In the oven.|“Fırında” demek. Yer söylüyor, malzeme değil.","For ten minutes.|“On dakika” demek. Süre söylüyor.","malzeme soruldu, yumurta ve süt sayıldı.")),
P(A1,'Ne kadar? Miktar sözleri',[
 a("“Biraz un koy.” derken **biraz** ne kadar? Tariflerde miktar verilir."),
 a("Miktar sözleri:",tb([['a cup of','bir bardak'],['a teaspoon of','bir çay kaşığı'],['a tablespoon of','bir yemek kaşığı'],['a pinch of','bir tutam'],['a slice of','bir dilim'],['some','biraz, birkaç']],['İngilizce','Türkçe'],(150,140))),
 a("Okunuşları: cup [kap], teaspoon [tiispuun], pinch [pinç], slice [slays], some [sam]."),
 a("“Of” [ıv] burada iki sözcüğü bağlar, Türkçesi ayrıca söylenmez.",kl('a cup=bir bardak* / of= / sugar=şeker')),
 a("“How much?” ve “How many?” **ne kadar, kaç tane** diye sorar. Sayılanlar için many (eggs), sayılmayanlar için much (milk)."),
 b("Birlikte: “two cups of water and a pinch of salt”","two cups of water: iki bardak su","and: ve","a pinch of salt: bir tutam tuz")],
 s("“a teaspoon of sugar” ne demek?","bir çay kaşığı şeker","bir bardak şeker|Bardak “cup” demek.","bir tutam şeker|Bir tutam “a pinch” demek.","teaspoon çay kaşığı demek."),
 [a("“Teaspoon” iki sözcükten oluşur.",kl('tea=çay / spoon=kaşık')),a("Çay ile kaşık yan yana gelince çay kaşığı.")],
 s("Hangisi en azı? (salt: tuz)","a pinch of salt","a cup of salt|Bir bardak tuz çok fazladır.","a tablespoon of salt|Yemek kaşığı, bir tutamdan çoktur.","pinch parmak ucuyla alınan bir tutamdır.")),
P(A2,'Yap, ekle, koy: emir cümlesi',[
 a("Anneannen tarif verirken “Soğanı doğra, tuzunu ekle.” der. Kim yapacak? **Sen.** Ama “sen” demez."),
 a("İngilizcede de böyle. Kişi yazılmaz, cümle **eylemle başlar**.",kl('Add=ekle* / some salt=biraz tuz')),
 a("Buna **emir cümlesi** denir; tarifte kızgınlık yoktur, yalnız yol gösterir."),
 a("Yapma demek için başa **Don’t** gelir: “Don’t add salt.” Tuz ekleme."),
 a("İlk eylemlerimiz:",sz('add|ed|eklemek','put|put|koymak','take|teyk|almak','wash|voş|yıkamak','wait|veyt|beklemek','use|yuuz|kullanmak','serve|sörv|servis etmek')),
 b("Birlikte: “Wash the tomatoes.”","wash: yıka","the: belli bir şeyi gösterir, Türkçesi yok","tomatoes: domatesleri","Domatesleri yıka.")],
 s("“Don’t use butter.” ne diyor?","Tereyağı kullanma.","Tereyağı kullan.|Baştaki “Don’t” cümleyi olumsuz yapar.","Tereyağı ekle.|Eklemek “add” demek; ayrıca “Don’t” var.","don’t use: kullanma."),
 [a("Baştaki sözcüğe bak. Eylemse **yap**, Don’t ise **yapma**.",tb([['Put it here.','Buraya koy.'],['Don’t put it here.','Buraya koyma.']],None,(150,140)))],
 s("“Put the eggs in a bowl.” ne diyor?","Yumurtaları kâseye koy.","Yumurtaları tavaya koy.|Tava “pan” demek; burada “bowl” var.","Yumurtaları kâsede yıka.|Yıkamak “wash” demek; “put” koymak.","put koy, bowl kâse.")),
P(A2,'Hazırlık eylemleri: soy, doğra, karıştır',[
 a("Patatesi olduğu gibi tavaya atmazsın. Önce yıkar, soyar, doğrarsın. İşte hazırlık eylemleri."),
 a("Bıçak ve rendeyle yapılanlar:",sz('peel|piil|soymak','chop|çop|doğramak','slice|slays|dilimlemek','cut|kat|kesmek','grate|greyt|rendelemek')),
 a("Kaşık ve kapla yapılanlar:",sz('mix|miks|karıştırmak','stir|stör|karıştırmak','pour|por|dökmek','beat|biit|çırpmak','squeeze|skuiz|sıkmak')),
 a("“Mix” ile “stir” ikisi de karıştırmak. **Mix**, ayrı şeyleri birleştirir: un ve şeker. **Stir**, kaşıkla çevirir: çorba."),
 a("“Pour” sıvılar içindir: sütü, suyu dökersin. Kabuklu yumurta için kullanılmaz; ama çırpılmış, sıvı yumurta için kullanılır."),
 b("Birlikte: “Peel the potatoes and chop them.”","peel: soy","the potatoes: patatesleri","chop: doğra","them [dem]: onları","Patatesleri soy ve onları doğra.")],
 s("“Slice the bread.” (bread: ekmek) Ne yapacaksın?","Ekmeği dilimleyeceğim.","Ekmeği soyacağım.|Soymak “peel” demek; ekmek soyulmaz.","Ekmeği rendeleyeceğim.|Rendelemek “grate” demek.","slice dilimlemek."),
 [a("Eylemi eldeki araçla eşleştir.",tb([['knife (bıçak)','peel, chop, slice, cut'],['spoon (kaşık)','mix, stir']],['araç','eylem'],(120,170)))],
 s("“---- the milk into the cup.” (into: içine) Hangisi uyar?","Pour","Chop|“Chop” doğramak demek; süt doğranmaz.","Peel|“Peel” kabuğunu soymak demek; sütün kabuğu olmaz.","süt sıvıdır, dökülür: pour.")),
P(A2,'Sıralama sözcükleri',[
 a("Çorabını ayakkabıdan önce giyersin. Tarifte de sıra önemlidir. Sırayı küçük sözcükler gösterir."),
 a("Sıra merdiveni:",yol('First|ilk olarak','Next / Then|sonra','After that|ondan sonra','Finally|en son')),
 a("Okunuşları: first [först], second [sekınd] ikinci, next [nekst], then [den], after that [aftır det], finally [faynıli]."),
 a("“Next, then, after that” hepsi **sonra** demek ve kendi aralarında yer değiştirebilir. Uçlar sabittir: First başta, Finally sonda."),
 b("Karışık adımları sıralayalım. I. Finally, eat it. II. First, peel the banana. III. Then slice it.","First hangisinde? II, başa","Finally hangisinde? I, sona","kalan III, ortaya","II - III - I"),
 a("Sözcük yetmezse **iş mantığına** bak: soymadan doğranmaz, pişmeden servis edilmez.")],
 s("“Finally” hangi adımda bulunur?","son adımda","ilk adımda|İlk adım için “First” kullanılır.","her adımda|“Finally” yalnız sonu gösterir.","finally en son demek."),
 [a("Bir tren düşün. Lokomotif “First”, son vagon “Finally”. Aradaki vagonlar “then, next, after that”.",S(60,*[z for i,(t,c) in enumerate((('First',B2),('Next',BY),('Then',BY),('Finally',B3))) for z in (R(6+i*78,12,72,32,c),T(42+i*78,33,t,15))]))],
 s("I. Then add water. II. First, wash the rice. III. Finally, serve it. Doğru sıra hangisi?","II - I - III","I - II - III|“First” yazan adım başta olmalı.","II - III - I|“Finally” yazan adım sonda olmalı.","First, Then, Finally: II - I - III.")),
P(A3,'Pişirme eylemleri',[
 a("Yumurtayı suda da pişirirsin, yağda da. Türkçede biri **haşlamak**, öteki **kızartmak**. İngilizcede de sözcük değişir."),
 a("Her eylemin bir eşi var:",tb([['boil','su','haşlamak, kaynatmak'],['fry','yağ','kızartmak'],['bake','fırın','fırında pişirmek'],['grill','ızgara','ızgara yapmak'],['steam','buhar','buharda pişirmek']],['eylem','neyle','Türkçe'],(66,74,150))),
 a("Okunuşları: boil [boyl], fry [fray], bake [beyk], grill [gril], steam [stiim]."),
 a("“Cook” [kuk] hepsinin genel adıdır: **pişirmek**. “Heat” [hiit] ısıtmak, “melt” [melt] eritmek demek."),
 a("Sınavda ipucu yanındaki sözcüktür. **water** görürsen boil, **oil** görürsen fry, **oven** görürsen bake düşün."),
 b("Birlikte: “---- the fish in hot oil.”","fish [fiş]: balık","hot oil: kızgın yağ","yağda pişirmek: fry","Fry the fish in hot oil.")],
 s("“---- the cake in the oven for forty minutes.” Hangisi uyar? (cake: kek)","Bake","Boil|“Boil” suda haşlamak demek; burada “oven” yani fırın var.","Fry|“Fry” yağda kızartmak demek; cümlede yağ yok.","fırın varsa bake."),
 [a("Üç resim düşün: içinde su fokurdayan tencere **boil**, cızırdayan tava **fry**, kapağı kapalı fırın **bake**."),b("Sesle hatırla.","fokur fokur → boil","cız cız → fry","mis gibi kek kokusu → bake")],
 s("Hangisi için su gerekir?","boil","fry|“Fry” yağda yapılır.","grill|“Grill” ızgarada, ateşte yapılır.","boil suda kaynatmak.")),
P(A3,'Süre ve “önce, sonra”',[
 a("“Ne kadar pişecek?” Bunu soran kalıp **How long** [hau long]: ne kadar süre."),
 a("Süreyi **for** [for] söyler: “for ten minutes” on dakika **boyunca**. “Minute” [minit] dakika, “hour” [auır] saat demek."),
 a("Bir de “until” [ıntil] var: **-e kadar**. “until it is brown” [braun]: kahverengi olana kadar."),
 a("Önce ve sonra: “before” [bifor] **-den önce**, “after” [aftır] **-den sonra**.",kl('Peel=soy / it=onu / before=önce*','you chop=doğramadan / it=onu')),
 b("“Wait for five minutes before you eat it.”","wait for five minutes: beş dakika bekle","before you eat it: yemeden önce","Yemeden önce beş dakika bekle.")],
 s("“Boil it for twenty minutes.” Twenty neyi gösteriyor? (yirmi)","süreyi","sıcaklığı|Sıcaklık “degrees” (derece) ile verilir. Burada “minutes” var.","miktarı|Miktarda “cups, grams” gibi sözler olurdu.","for … minutes süredir."),
 [a("Sayının **yanındaki** sözcüğe bak. Aynı sayı bambaşka şey anlatabilir.",tb([['20 minutes','süre'],['200 degrees','sıcaklık'],['2 cups','miktar']],None,(130,130)))],
 s("“Wash the apple before you eat it.” Hangisi önce yapılır?","yıkamak","yemek|“Before you eat” yemeden önce demek; yemek sonraya kalır.","ikisi aynı anda|“Before” bir sıra bildirir.","önce yıka, sonra ye.")),
P(A3,'Tatlar ve ikram',[
 a("Yemek pişti, tadına baktın. İngilizcede tatlar:",sz('sweet|sviit|tatlı','salty|solti|tuzlu','sour|sauır|ekşi','bitter|bitır|buruk acı','spicy|spaysi|acı, baharatlı','delicious|dilişıs|çok lezzetli')),
 a("Türkçede kahve de biber de “acı”dır. İngilizcede ayrılır: kahve **bitter**, biber **spicy**."),
 a("“Hot” [hat] hem **sıcak** hem **acı** demek. “Hot tea” sıcak çay, “hot pepper” acı biber."),
 a("“Too” [tuu] **fazla** demek: “too salty” fazla tuzlu, yani yenmez hâle gelmiş."),
 a("Sofradaki konuşma:",ko('Can|Would you like some soup?|Biraz çorba ister misin?','Ela|Yes, please. / No, thanks. I’m full.|Evet, lütfen. / Hayır, sağ ol. Tokum.'))],
 s("“This lemonade is too sour.” Sorun ne? (lemonade: limonata)","Fazla ekşi","Fazla tatlı|Tatlı “sweet” demek.","Fazla sıcak|Sıcak “hot” demek.","sour ekşi demek."),
 [a("Her tada bir yiyecek bağla.",tb([['sweet','honey (bal)'],['salty','olives (zeytin)'],['sour','lemon (limon)'],['spicy','chilli (acı biber)']],['tat','yiyecek'],(110,150)))],
 s("“Would you like some more rice?” diyene, tok isen ne dersin?","No, thanks. I’m full.","Yes, please.|“Evet, lütfen” demek; daha isteyen söyler.","It’s too sweet.|Pilav için “fazla tatlı” demek uymaz, soruya da cevap değil.","I’m full tokum demek.")),
P(A4,'Gerçek bir tarif okuyalım',[
 a("Artık bütün sözcüklerin var. Önce yukarıdan aşağı bir kez oku, durma.",ks('You need: 2 eggs, some cheese, butter','First, beat the eggs in a bowl.','Next, melt the butter in a pan.','Then pour the eggs into the pan.','Finally, add the cheese and serve.',bas='OMELETTE')),
 b("Adım adım Türkçesi:","First: yumurtaları kâsede çırp","Next: tereyağını tavada erit","Then: yumurtaları tavaya dök","Finally: peyniri ekle, servis et"),
 a("Soruya nereden başlarım? Önce **soruyu** oku. Malzeme mi, sıra mı, süre mi soruluyor? Gözün yalnız oraya gitsin."),
 b("Soru: What do you do after you melt the butter?","after you melt: erittikten **sonra**","melt hangi adım? Next","ondan sonraki: Then","Pour the eggs into the pan.")],
 s("Omlet tarifine göre hangisi doğru?","You melt the butter in a pan.","You beat the eggs in a pan.|Yumurtalar “bowl” yani kâsede çırpılıyor.","You need flour.|Un, “You need” satırında yok.","tereyağı tavada eritiliyor."),
 [a("Her şıkkı ikiye böl: **ne yapılıyor** ve **nerede**. İkisi de tutmalı."),b("“You beat the eggs in a pan.”","beat the eggs ✓ tarifte var","in a pan ✗ tarifte “in a bowl”","bir yarı tutmuyor, ele")],
 s("Aynı tarifte peynir ne zaman ekleniyor?","en son","ilk adımda|İlk adımda yumurtalar çırpılıyor.","yumurtalardan önce|“Finally, add the cheese” diyor; yumurtalar ondan önce.","Finally ile veriliyor, en son.")),
P(A4,'Sınav cümleleri ve malzeme tablosu',[
 a("Sınavda soru cümlesi de İngilizcedir. Hep aynı birkaç cümle gelir.",tb([['Which is the correct order?','Doğru sıra hangisi?'],['… completes the sentence?','Cümleyi hangisi tamamlar?'],['According to the recipe …','Tarife göre …'],['… is NOT correct?','Hangisi doğru DEĞİL?'],['… does NOT have an answer?','Hangisinin cevabı YOK?']],['soru cümlesi','anlamı'],(165,145),13)),
 a("Bazen “elinde şunlar var, hangisini yapabilirsin?” diye sorulur. O zaman **koşulları** yaz ve tek tek ele."),
 a("Diyelim yalnız 20 dakikan var ve fırının bozuk. Dikkat: “pasta” [pasta] İngilizcede **makarna** demektir.",tb([['Cake','40 min','oven'],['Pasta','15 min','pot'],['Pizza','20 min','oven']],['Recipe','Time','You use'],(90,80,90))),
 b("Eleyelim.","koşul 1: en çok 20 dakika → Cake olmaz","koşul 2: fırın yok → Pizza olmaz","kalan: Pasta"),
 a("Tek koşula uyan şık seni yanıltmasın. Pizza süreye uyuyor ama fırın istiyor.")],
 s("Aynı tabloda fırın var ama yalnız 15 dakika var. Ne yapılır?","Pasta","Pizza|20 dakika sürüyor; süre yetmez.","Cake|40 dakika sürüyor; süre yetmez.","15 dakikaya yalnız Pasta sığar.",tb([['Cake','40 min','oven'],['Pasta','15 min','pot'],['Pizza','20 min','oven']],['Recipe','Time','You use'],(90,80,90))),
 [a("Koşulları süzgeç gibi düşün. Önce bütün tarifleri birinci süzgeçten geçir, kalanları ikinciden. En sonda kalan cevaptır.")],
 s("“You need 3 eggs.” Mutfakta 1 yumurta var. Hangisi doğru?","We need two more eggs.","We have enough eggs.|“Enough” [inaf] yeterli demek; üç gerekiyor, bir var.","We don’t need any eggs.|Tarif üç yumurta istiyor.","3 gerek, 1 var; iki tane daha (more).")),
P(A4,'Hepsi birlikte',[
 a("Son kez, sınavdaki gibi bir konuşma okuyalım.",ko('Su|What are you making?|Ne yapıyorsun?','Can|Rice pudding. First, I boiled the milk.|Sütlaç. Önce sütü kaynattım.','Su|What’s next?|Sırada ne var?','Can|I’ll add rice and sugar. Then I’ll stir it.|Pirinç ve şeker ekleyeceğim. Sonra karıştıracağım.')),
 a("“Boil**ed**” sonundaki -ed **geçmişi** gösterir: kaynattım. “I**’ll** add” ise geleceği: ekleyeceğim."),
 b("Soru: What will Can do after he adds rice and sugar?","after he adds: ekledikten sonra","konuşmada ekleme: “I’ll add…”","hemen sonrası: Then I’ll stir it","He will stir it."),
 a("Emin değilsen sıralama sözcüğüne dön: First, Then, Finally. Cevap çoğu zaman onların yanındadır.")],
 s("Aynı konuşmaya göre Can’ın bitirdiği iş hangisi?","boiling the milk","adding the sugar|“I’ll add” diyor; bunu daha yapmadı.","stirring the mixture|“Then I’ll stir it” diyor; en son yapacak.","boiled geçmiş, süt kaynatıldı."),
 [a("Konuşmayı iki sütuna ayır.",tb([['boil the milk','add rice, sugar'],['','stir it']],['yaptı','yapacak'],(140,140)))],
 s("“First, peel the carrots. Then grate them. Finally, add lemon.” Havuçlar soyulduktan sonra ne yapılır?","rendelenir","limon eklenir|Limon “Finally” ile en sonda; arada bir adım var.","yıkanır|Tarifte “wash” geçmiyor.","Then grate them: rendele.")),
]
def _t(o):
    if isinstance(o,dict):return {k:_t(v) for k,v in o.items()}
    if isinstance(o,list):return [_t(v) for v in o]
    return o if not isinstance(o,str) or '<svg' in o else _f(o)
parca=_t(parca)

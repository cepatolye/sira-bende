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
A1,A2,A3,A4='Doğa olayları','Gelecek: will','Neden ve sonuç','Sınavdaki gibi'
parca=[
P(A1,'İngilizce cümle nasıl dizilir?',[
 a('Bu ünitede yağmuru, seli, depremi okuyacağız. Uyarı mesajları ve hava durumu bu dille yazılır.'),
 a('Köşeli ayraç içindeki yazı **okunuştur**, yaklaşıktır: nature [neyçır] doğa.'),
 a('İngilizcede önce **kişi ya da şey**, sonra **iş**, sonra gerisi gelir. Türkçede iş sonda, İngilizcede ikinci sıradadır.',cum([[('Fire',B1,'ateş'),('destroys',B2,'yok eder'),('forests',B3,'ormanları')]])),
 a('Kişiler:',soz(('I','ay','ben'),('you','yu','sen, siz'),('he / she','hi / şi','o (erkek / kadın)'),('it','it','o (şey); hava'),('we','vi','biz'),('they','dey','onlar'))),
 a('Hava anlatılırken başa **it** gelir: It is cold. (Hava soğuk.) Buradaki **is** “-dır” anlamı verir.'),
 b('Birlikte: “It is windy today.”','it is: hava …-dır','windy [vindi]: rüzgârlı','today [tıdey]: bugün','Bugün hava rüzgârlı.')],
 K('“It is hot.” ne demek?','Hava çok sıcak.',('O bir insan.','Hava anlatılırken it kullanılır; insan için he ya da she olurdu.'),('Hava soğuk.','Soğuk cold [kold] olurdu.'),'hot [hat]: çok sıcak.'),
 [a('It’i “hava” diye oku, is’i “-dır” diye.',cum([[('It',B1,'hava'),('is',B2,'-dır'),('hot',B3,'çok sıcak')]]))],
 K('“They need water.” Kimin suya ihtiyacı var?','onların',('bizim','“Biz” we olurdu.'),('benim','“Ben” I olurdu.'),'they: onlar. need [niid]: ihtiyacı olmak.')),
P(A1,'Afetlerin adları: yer ve su',[
 a('Doğanın gücüyle olan büyük yıkıma **natural disaster** [neçrıl dizastır], doğal afet denir.'),
 a('Yerle ilgili olanlar:',soz(('earthquake','örtkueyk','deprem'),('volcanic eruption','volkenik irapşın','yanardağ patlaması'),('landslide','lendslayd','heyelan, toprak kayması'),('avalanche','evılenç','çığ'))),
 a('**Earth** [ört] yeryüzü, **land** [lend] kara, toprak demek. **Slide** [slayd] kaymak. Land + slide: toprak kayması.'),
 a('Suyla ilgili olanlar:',soz(('flood','flad','sel'),('drought','draut','kuraklık'),('tsunami','sunami','dev deniz dalgası'))),
 a('Sel ile kuraklık birbirinin zıttı gibidir. Birinde su çok fazla, ötekinde çok azdır.',tab([['too much water','flood'],['no water','drought']],w=(150,120))),
 b('Birlikte: “Snow slides down the mountain.”','snow [snou]: kar','slides down: aşağı kayar','mountain [mauntın]: dağ','Kar kayıyor: avalanche')],
 K('“Drought” ne demek?','kuraklık',('sel','Sel flood olurdu.'),('çığ','Çığ avalanche olurdu.'),'susuzluk: drought.'),
 [a('İkisini birlikte ezberle: dry [dray] kuru, drought kuraklık. İkisi de dr- ile başlar.',cum([[('dry',B2,'kuru'),('→',None,None),('drought',B1,'kuraklık')]]))],
 K('Dağdan toprak (soil) kayarsa ne olur?','landslide',('avalanche','Avalanche kar kaymasıdır.'),('earthquake','Earthquake yerin sallanmasıdır.'),'toprak kayması: landslide.')),
P(A1,'Rüzgâr, ateş ve ipucu sözcükler',[
 a('Rüzgâr ve ateş:',soz(('storm','storm','fırtına'),('hurricane','hörıkeyn','kasırga'),('tornado','torneydou','hortum'),('forest fire','forıst fayır','orman yangını'))),
 a('Metinde afetin adı çoğu zaman **yazmaz**. Olanlar anlatılır, adını sen bulursun.'),
 a('İpucu sözler:',tab([['shake [şeyk] sallanmak','earthquake'],['heavy rain [hevi reyn] şiddetli yağmur','flood'],['no rain, dry','drought'],['lava, ash [eş] kül','volcanic eruption'],['smoke [smouk] duman, burn yanmak','forest fire']],['gördüğün söz','afet'],w=(175,130))),
 a('Zararı anlatan fiiller: **damage** [demic] zarar vermek, **destroy** [distroy] yıkmak, **burn** [börn] yanmak.'),
 b('Birlikte: “The ground is shaking.”','ground [graund]: yer','is shaking: sallanıyor','cevap: earthquake')],
 K('“The river rose after heavy rain. Water filled the houses.” Hangi afet?','flood',('drought','Drought susuzluktur; burada su evlere doluyor.'),('forest fire','Yangında smoke, burn gibi sözler olurdu.'),'river [rivır] nehir yükselmiş; bu bir sel.'),
 [a('Tek ipucuyla yetinme, ikisini topla.',cum([[('heavy rain',B2,'çok yağmur'),('+',None,None),('river',B1,'nehir')],[('flood',B3,'sel')]]))],
 K('“There is smoke, and the trees are burning.” Hangi afet?','forest fire',('tornado','Hortumda rüzgâr anlatılırdı.'),('avalanche','Çığda snow geçerdi.'),'ağaçlar yanıyor: orman yangını.')),
P(A2,'will: olacak olanı söylemek',[
 a('Bulutlara baktın: “Yağmur yağ**acak**.” Bu daha olmadı, bir **tahmin**. İngilizcesi prediction [pridikşın].'),
 a('“-ecek, -acak” anlamını ayrı bir sözcük verir: **will** [vil]. Fiilin **önüne** gelir.',cum([[('It',B1,'hava'),('will',B2,'-acak'),('rain',B3,'yağmur yağ-')]])),
 a('Will hiç değişmez: I will, she will, they will. Ardındaki fiil de **yalındır**; -s, -ed, -ing almaz.'),
 a('Kısası **’ll**: It’ll rain. Olumsuzu **won’t** [vount]: It won’t rain. (Yağmur yağmayacak.)'),
 a('Zaman sözleri:',soz(('tomorrow','tumorou','yarın'),('tonight','tınayt','bu gece'),('soon','suun','birazdan, yakında'),('next year','nekst yiır','gelecek yıl'),('in the future','in dı fyuçır','gelecekte'))),
 b('Birlikte: “It will snow tomorrow.”','will snow: kar yağacak','tomorrow: yarın','Yarın kar yağacak.')],
 K('“It won’t rain tonight.” ne demek?','Bu gece yağmur yağmayacak.',('Bu gece yağmur yağacak.','Won’t olumsuzdur: will + not.'),('Dün gece yağmur yağmadı.','Won’t geleceği anlatır; tonight bu gece demek.'),'won’t: -mayacak.'),
 [a('İkisini yan yana sesli oku.',tab([['will rain','yağacak'],['won’t rain','yağmayacak']],w=(130,130)))],
 K('Boşluğa ne gelir? She will ---- us tomorrow.','help',('helps','Will’den sonra fiil -s almaz.'),('helped','Helped geçmiş zaman; tomorrow yarın demek.'),'will + yalın fiil.')),
P(A2,'there will be: olacak',[
 a('“Fırtına var” demek için **there is** [der iz] kullanılır: There is a storm. Çok şeyde **there are**: There are storms.'),
 a('Peki “Fırtına **olacak**”? Araya will girer, is yalın hâli olan **be** [bi] olur.',cum([[('There will be',B2,'olacak')],[('a storm',B1,'fırtına'),('tonight',B3,'bu gece')]])),
 a('Olumsuzu: **There won’t be** any rain. (Hiç yağmur olmayacak.) Buradaki any [eni] “hiç” demek.'),
 a('**More** [mor] “daha çok”, **less** [les] “daha az” demektir. Tahminlerde sık çıkar: There will be less water.'),
 b('Birlikte: “There will be more floods in the future.”','there will be: olacak','more floods: daha çok sel','in the future: gelecekte','Gelecekte daha çok sel olacak.')],
 K('“There won’t be enough water.” ne demek?','Yeterli su olmayacak.',('Çok su olacak.','Won’t be olumsuzdur: olmayacak.'),('Yeterli su vardı.','Vardı there was olurdu.'),'enough [inaf]: yeterli.'),
 [a('Üç zamanı sıraya koy.',tab([['there was','vardı'],['there is','var'],['there will be','olacak']],['İngilizce','Türkçe'],w=(140,120)))],
 K('Boşluğa ne gelir? There ---- a storm tomorrow.','will be',('was','Was geçmiştir; tomorrow yarın demek.'),('will is','Will’den sonra is, be olur.'),'tomorrow varsa will be.')),
P(A2,'Ne kadar emin? will, probably, may',[
 a('Hava durumu sunucusu bazen kesin konuşur, bazen “olabilir” der. İngilizcede bu fark sözcükle anlaşılır.'),
 a('Eminlik merdiveni:',tab([['will','-ecek'],['will probably [prabıbli]','büyük olasılıkla'],['may [mey], might [mayt]','-ebilir'],['won’t','-meyecek']],['söz','anlamı'],w=(175,125))),
 a('Kendi görüşünü söylerken **I think** [ay tink] “bence” ile başlarsın: I think it will be hot.'),
 a('Biri sana “Do you think …?” (Sence …?) derse: **Yes, I think so.** (Bence öyle.) / **No, I don’t think so.** (Bence değil.)'),
 b('Birlikte: “It may snow, but I’m not sure.”','may snow: kar yağabilir','but: ama','I’m not sure [şur]: emin değilim','Kar yağabilir ama emin değilim.')],
 K('“It may rain.” ne demek?','Yağmur yağabilir.',('Yağmur kesin yağacak.','Kesin olsaydı will kullanılırdı.'),('Yağmur yağdı.','Geçmiş zaman rained olurdu.'),'may bir olasılıktır.'),
 [a('Şemsiyeyi düşün. Will: kesin alırsın. May: ne olur ne olmaz diye alırsın.',cum([[('will',B1,'kesin gibi'),('may',B2,'belki'),('won’t',B3,'olmayacak')]]))],
 K('“Do you think it will be cold?” Sence soğuk olmayacaksa ne dersin?','No, I don’t think so.',('Yes, I think so.','Bu “bence öyle” demek, yani soğuk olacak.'),('No, it wasn’t.','Wasn’t geçmiş zaman; soru gelecekle ilgili.'),'bence değil.')),
P(A3,'Neden: because ve because of',[
 a('“Yol kapandı. Neden?” Bir olayın **nedeni**, ondan önce olan ve onu doğuran şeydir.'),
 a('**Because** [bikoz] “çünkü” demek. **Sağında neden** durur.',cum([[('The road is closed',B3,'yol kapalı')],[('because',B2,'çünkü')],[('it snowed a lot',B1,'çok kar yağdı')]])),
 a('**Because of** [bikoz ov] de nedeni getirir: “…yüzünden”. Farkı şu: ardından **yalnız ad** gelir.'),
 a('Yan yana:',tab([['because it snowed','içinde fiil var: cümle'],['because of the snow','fiil yok: yalnız ad']],w=(155,155))),
 b('Birlikte: “We stayed at home ---- the storm.”','boşluktan sonra: the storm','fiil var mı? yok, yalnız ad','cevap: because of')],
 K('“The trees fell because of the wind.” Neden nedir?','rüzgâr',('ağaçların devrilmesi','Bu, sonuçta olan şey. Because of’un sağına bak.'),('yağmur','Yağmur cümlede geçmiyor.'),'wind [vind]: rüzgâr, because of’un sağında.'),
 [a('Because’un sağını kutuya al. Kutunun içi nedendir.',cum([[('because of',B2,'…yüzünden'),('the wind',B1,'neden')]]))],
 K('Boşluğa ne gelir? They are cold ---- it is snowing.','because',('because of','Boşluktan sonra tam cümle var: it is snowing.'),('will','Will iki cümleyi bağlamaz.'),'tam cümleden önce because.')),
P(A3,'Sonuç: so ve as a result',[
 a('Şimdi yönü çevirelim. Önce nedeni söyle, sonra **sonucu**: “Çok yağdı, **bu yüzden** sel oldu.”'),
 a('“Bu yüzden” İngilizcede **so** [sou]. **Sağında sonuç** durur.',akis(('It rained a lot.',B1,'neden'),('There was a flood.',B3,'sonuç: so …'))),
 a('**As a result** [ez ı rizalt] “sonuç olarak” demek, işi aynıdır. Çoğu zaman yeni cümlenin başına gelir.'),
 a('**Cause** [koz] ise bir fiildir: neden olmak. Heavy rain **causes** floods. (Şiddetli yağmur sele neden olur.)'),
 a('Üçünün yönü:',tab([['neden','so','sonuç'],['neden','causes','sonuç'],['sonuç','because','neden']],['sol','bağ','sağ'],w=(90,110,90))),
 b('Birlikte: “It didn’t rain, so the lake is dry.”','so’nun solu: yağmur yağmadı (neden)','so’nun sağı: göl kuru (sonuç)','Yağmur yağmadı, bu yüzden göl kuru.')],
 K('Boşluğa ne gelir? The road was closed, ---- we walked.','so',('because','Yürümek neden değil, kapalı yolun sonucu.'),('because of','Because of’tan sonra yalnız ad gelir ve neden bildirir.'),'yol kapalı, bu yüzden yürüdük.'),
 [a('Boşluğa Türkçe iki sözü dene. Hangisi anlamlı?',tab([['Yol kapalıydı, çünkü yürüdük.','✗'],['Yol kapalıydı, bu yüzden yürüdük.','✓']],w=(255,45)))],
 K('“Earthquakes can cause tsunamis.” Hangisi neden?','deprem',('tsunami','Cause’un sağında; doğan şey, yani sonuç.'),('ikisi de','Cause bir yönden ötekine gider.'),'deprem, tsunamiye neden olabilir.')),
P(A3,'If: eğer böyle olursa',[
 a('“Ağaçları kesersek toprak kayacak.” Bir koşul, bir sonuç. Koşulu **if** [if], “eğer” getirir.'),
 a('If’li yarıda fiil **geniş zamandadır**. Öteki yarıda **will** bulunur.',tab([['If we cut trees,','there will be landslides.'],['Ağaçları kesersek','heyelan olacak.']],['koşul','sonuç'],w=(140,165))),
 a('If’in yanına will gelmez. “If we will cut” yanlıştır.'),
 a('Yarılar yer değiştirebilir, anlam aynı kalır: There will be landslides if we cut trees.'),
 a('Doğayı koruma sözleri: **save** [seyv] tasarruf etmek, **protect** [prıtekt] korumak, **recycle** [risaykıl] geri dönüştürmek, **plant** [plent] dikmek.'),
 b('Birlikte: “If it gets hotter, the ice will melt.”','if it gets hotter: hava daha sıcak olursa','ice [ays]: buz','will melt [melt]: eriyecek','Hava daha sıcak olursa buz eriyecek.')],
 K('Boşluğa ne gelir? If we save water, we ---- a drought.','won’t have',('didn’t have','Didn’t geçmiş zaman; burada ileride olacak anlatılıyor.'),('having','-ing tek başına bu cümlenin fiili olamaz.'),'if’in karşı yarısında will ya da won’t.'),
 [a('İki kutu çiz. If kutusunda will yok, öteki kutuda var.',cum([[('If + geniş zaman',B1,'koşul')],[('will + yalın fiil',B3,'sonuç')]]))],
 K('“If it rains, we will stay at home.” Evde kalmaları neye bağlı?','yağmur yağmasına',('evin kapalı olmasına','Evle ilgili bir koşul yok; if’in yanına bak.'),('yarın olmasına','Zaman söylenmiyor; koşul if’in yanında.'),'if it rains: yağmur yağarsa.')),
P(A4,'Metinlerde sık geçen sözler',[
 a('Sorulardaki metinler hep aynı sözleri kullanır. Birkaçını önceden tanıyalım.'),
 a('Doğa sözleri:',soz(('glacier','gleyşır','buzul'),('sea level','sii levıl','deniz seviyesi'),('rise','rayz','yükselmek'),('wave','veyv','dalga'),('soil','soyl','toprak'),('root','ruut','kök'))),
 a('İnsan ve zarar:',soz(('hurt','hört','yaralı'),('nobody','noubadi','hiç kimse'),('dangerous','deyncırıs','tehlikeli'),('blocked','blakt','kapalı, tıkalı'),('care about','ker ıbaut','önem vermek'))),
 a('Miktar: **half** [haf] yarısı, **most** [moust] çoğu, **lack of** [lek ov] yokluğu, azlığı. Lack of water, “yeterli su yok” demektir.'),
 a('Geçmiş zaman: Fiillerin çoğu **-ed** alır: damaged (zarar verdi). Bazıları değişir: rise → **rose** [rouz] (yükseldi), shake → **shook** [şuk] (sallandı).'),
 b('Birlikte: “The road was blocked, but nobody was hurt.”','was [vaz]: -dı, idi','blocked: kapalı','nobody was hurt: kimse yaralanmadı','Yol kapandı ama kimse yaralanmadı.')],
 K('“There is a lack of water.” ne demek?','Yeterli su yok.',('Çok su var.','Çok su too much water olurdu. Lack yokluk demek.'),('Su yükseliyor.','Yükselmek rise olurdu.'),'lack of: yokluğu, azlığı.'),
 [a('Boşalmış bir bardak düşün.',cum([[('lack of',B2,'yokluğu'),('water',B1,'su')]]))],
 K('“Nobody was hurt.” ne demek?','Kimse yaralanmadı.',('Herkes yaralandı.','Nobody “hiç kimse” demek.'),('Bir kişi yaralandı.','Nobody hiç kimseyi anlatır; bir kişi bile yok.'),'nobody: hiç kimse.')),
P(A4,'Hazırlık ve güvenlik sözleri',[
 a('Afet metinlerinin bir bölümü “ne yapmalı?”yı anlatır. Bu sözler hayatta da işine yarar.'),
 a('Sözcükler:',soz(('emergency bag','imörcınsi beg','acil durum çantası'),('first aid kit','först eyd kit','ilk yardım seti'),('torch','torç','el feneri'),('shelter','şeltır','barınak'),('rescue team','reskyu tiim','kurtarma ekibi'))),
 a('Emirler yalın fiille başlar: **Stay** calm [stey kaam] (Sakin kal). **Don’t use** the lift. (Asansörü kullanma.)'),
 a('Deprem sırasında bilinen kural:',akis(('Get down.',B1,'çök'),('Cover your head.',B2,'başını koru'),('Hold on.',B3,'tutun'))),
 a('**Should** [şud] öneri verir: You should prepare a bag. (Bir çanta hazırlamalısın.) **Shouldn’t** “-memelisin”.'),
 b('Birlikte: “Stay away from windows.”','stay away from: …den uzak dur','windows [vindouz]: pencereler','Pencerelerden uzak dur.')],
 K('“Don’t use the lift.” ne demek?','Asansörü kullanma.',('Asansörü kullan.','Don’t “yapma” demek.'),('Asansör bozuk.','Bozuk olduğu yazmıyor; bu bir uyarı.'),'lift: asansör, don’t use: kullanma.'),
 [a('Don’t’u kırmızı bir çarpı gibi düşün.',tab([['Use the stairs.','✓ merdiven'],['Don’t use the lift.','✗ asansör']],w=(155,130)))],
 K('Karanlıkta görmek için çantaya ne koyarsın?','torch',('shelter','Shelter barınak demek, çantaya girmez.'),('rescue team','Rescue team kurtarma ekibidir.'),'torch: el feneri.')),
P(A4,'Hepsi birlikte: zinciri oku',[
 a('Sınavda bir neden-sonuç zinciri verilebilir. Oklar nedenden sonuca gider.',akis(('People cut down trees.',B1,''),('Nothing holds the soil.',B1,''),('Heavy rain comes.',B1,''),('There is a landslide.',B3,''))),
 b('Satır satır çevirelim.','İnsanlar ağaçları keser.','Toprağı tutan bir şey kalmaz.','Şiddetli yağmur gelir.','Heyelan olur.'),
 a('Soru: Which is **CORRECT** according to the chain? (Zincire göre hangisi doğru?)'),
 b('Şık: “People cut trees because there is a landslide.”','because’un sağı neden: landslide','zincirde landslide en sonda','yön ters, elendi ✗'),
 b('Şık: “Cutting trees can cause landslides.”','cause: solu neden, sağı sonuç','zincirde de ağaç kesmek önce','uyuyor ✓'),
 a('Bu soruların tuzağı hep aynıdır: doğru sözcükler, **ters yön**.')],
 K('Zincire göre toprak neden kayıyor?','Onu tutan ağaç yok.',('İnsanlar toprağı kazıyor.','Kazmak zincirde geçmiyor.'),('Hiç yağmur yağmıyor.','Üçüncü kutu: heavy rain, şiddetli yağmur.'),'nothing holds the soil: toprağı tutan yok.'),
 [a('Zinciri tersten oku ve her adımda “neden?” diye sor.',tab([['Neden kaydı?','Yağmur geldi, tutan yok.'],['Neden tutan yok?','Ağaçlar kesildi.']],w=(130,175)))],
 K('“There is a landslide, so people cut trees.” Zincire uyar mı?','Hayır, yön ters.',('Evet, aynen öyle.','So’nun solu neden olmalı. Zincirde ilk olan ne?'),('Hayır, ağaç hiç geçmiyor.','Ağaç ilk kutuda var.'),'ağaç kesmek önce, heyelan sonra.')),
P(A4,'Hepsi birlikte: hava raporu',[
 a('Son iş, bir hava raporu. Yönleri bilmen gerek.',tab([['','north [nort] kuzey',''],['west [vest] batı','','east [iist] doğu'],['','south [saut] güney','']],w=(100,110,100))),
 b('“It will be sunny in the south. There will be a storm in the north. It may snow in the east.”','Güney güneşli olacak.','Kuzeyde fırtına olacak.','Doğuda kar yağabilir.'),
 a('Okurken küçük bir tabloya dök. Eminlik sözünü de yaz.',tab([['south','sunny','will'],['north','storm','will'],['east','snow','may']],['yer','hava','ne kadar emin'],w=(80,95,115))),
 a('Soru: Which is **NOT** correct? Üç şık uyar, biri **uymaz**; uymayanı ararsın.'),
 b('Şık: “It will be a good day for a picnic in the north.”','kuzey: storm, fırtına','piknik için uygun değil','rapora uymuyor, cevap bu'),
 a('**Nereden başlarım?** 1) Kökte NOT var mı? 2) will, because, so sözlerini yuvarlak içine al. 3) Her şıkka kanıt ara.')],
 K('Rapora göre nerede güneş kremi gerekir?','güneyde',('kuzeyde','Kuzeyde storm, yani fırtına var.'),('doğuda','Doğuda kar olabilir.'),'south: sunny, güneşli.'),
 [a('Önce ihtiyacı havaya çevir: güneş kremi → sunny. Sonra o satırı bul.',cum([[('sunny',B2,'güneşli'),('→',None,None),('south',B3,'güney')]]))],
 K('“It will snow in the east for sure.” Rapora uyar mı?','Hayır, rapor may diyor.',('Evet, kar kesin.','For sure “kesin” demek. Rapordaki söz may.'),('Hayır, doğu güneşli.','Güneşli olan güney.'),'may olasılıktır, kesin değildir.')),
]

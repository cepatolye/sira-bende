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
A1,A2,A3,A4,A5='Başlamadan önce','Spor sözcükleri','Karşılaştırma','Tercih etmek','Sınavdaki gibi'
parca=[
P(A1,'İngilizce cümle nasıl dizilir?',[
 a('Bu dersi hiç İngilizce bilmeden okuyabilirsin. Her sözcüğün yanında Türkçesi olacak.'),
 a('Köşeli ayraç içindeki yazı **okunuştur**: like [layk]. Yaklaşık yazdık, seslendirmen için.'),
 a('Türkçede “Ben raftingi severim” deriz, fiil sondadır. İngilizcede fiil **kişiden hemen sonra** gelir.',cum([[('I',B1,'ben'),('like',B2,'severim'),('rafting',B3,'raftingi')]])),
 a('Kişiler şunlar. Sık göreceksin.',soz(('I','ay','ben'),('you','yu','sen, siz'),('he / she','hi / şi','o'),('we','vi','biz'),('they','dey','onlar'))),
 a('He, she ya da tek bir kişinin adı varsa fiile **-s** eklenir: She like**s** rafting. (O, raftingi sever.)'),
 b('Birlikte çevirelim: “They like surfing.”','They: onlar','like: sever','surfing: sörf','Onlar sörfü sever.')],
 K('“We like hiking.” cümlesinde kim seviyor?','biz',('ben','“Ben” I olurdu. Burada We yazıyor.'),('onlar','“Onlar” they olurdu. Listede we sözcüğüne bak.'),'we, biz demek.'),
 [a('İlk sözcük hep “kim” sorusunun cevabıdır. İlk sözcüğü bul, listeden Türkçesine bak.',cum([[('We',B1,'kim?'),('like',B2,'ne yapıyor?'),('hiking',B3,'neyi?')]]))],
 K('“She likes caving.” cümlesinde kim seviyor?','o',('sen','“Sen” you olurdu.'),('biz','“Biz” we olurdu.'),'she, “o” demek; kadın ya da kız için kullanılır.')),
P(A1,'am, is, are: “-dır” demenin yolu',[
 a('“Rafting eğlencelidir.” Buradaki **-dir** İngilizcede ayrı bir sözcüktür: **is** [iz].',cum([[('Rafting',B1,'rafting'),('is',B2,'-dir'),('fun',B3,'eğlenceli')]])),
 a('Kişiye göre değişir.',tab([['I','am'],['he, she, it, tek şey','is'],['we, you, they, çok şey','are']],['kim?','hangisi?'],w=(180,100))),
 a('Çoğu zaman kısaltılır: I am → I’m, it is → it’s. Üstteki virgüle benzeyen işaret, düşen harfin yeridir.'),
 a('**Not** [nat] sözcüğü cümleyi olumsuz yapar: It is not safe. (Güvenli değil.) Kısası: It isn’t safe.'),
 b('Birlikte: “Caving isn’t boring.”','caving: mağaracılık','isn’t: değil','boring: sıkıcı','Mağaracılık sıkıcı değil.')],
 K('“Surfing is fun.” ne demek?','Sörf eğlencelidir.',('Sörf eğlenceli değildir.','Olumsuz olsaydı not ya da isn’t görürdün.'),('Sörfü severim.','Severim like olurdu. Burada is var: -dir.'),'is, “-dir” anlamını verdi.'),
 [a('is gördüğünde aklında “=” işareti canlansın.',cum([[('Surfing',B1,'sörf'),('=',None,None),('fun',B3,'eğlenceli')]])),a('Arada not varsa eşittirin üstünü çiz: eşit değil.')],
 K('“It isn’t safe.” ne demek?','Güvenli değil.',('Güvenli.','isn’t içinde n’t var; bu not, yani “değil” demek.'),('Güvenli mi?','Soru olsaydı sonda soru işareti olurdu ve is başa geçerdi.'),'isn’t: değil. safe [seyf]: güvenli.')),
P(A2,'Havadaki ve sudaki sporlar',[
 a('Ünitenin adı **adventures** [edvençırz]: maceralar. Tehlikesi ve heyecanı bol sporlara **extreme sports** [ekstrim sports] denir.'),
 a('Havada yapılanlar:',soz(('skydiving','skay-dayving','uçaktan paraşütle atlama'),('paragliding','pera-glayding','yamaç paraşütü'),('hang-gliding','heng-glayding','yelken kanatla uçma'),('bungee jumping','banci camping','ayağa ip bağlayıp atlama'))),
 a('İpucu sözcükler: sky [skay] gökyüzü, high [hay] yüksek, jump [camp] atlamak, plane [pleyn] uçak.'),
 a('Suda yapılanlar:',soz(('rafting','rafting','azgın nehirde botla inme'),('canoeing','kınuing','kano'),('kayaking','kayaking','kürekli küçük tekne'),('surfing','sörfing','dalga sörfü'),('scuba diving','skuba dayving','tüplü dalış'))),
 a('**Scuba diving** denizin altındadır: under the sea [andır dı sii]. **Surfing** ise dalganın üstündedir. Bu ikisi çok karıştırılır.'),
 b('Birlikte: “I want to see fish under the sea.” Hangi spor?','fish: balık','under the sea: denizin altında','cevap: scuba diving')],
 K('“You jump from a plane.” Hangi spor?','skydiving',('rafting','Rafting nehirde yapılır. Plane ne demekti?'),('surfing','Surfing dalganın üstündedir. Burada uçak ve atlamak var.'),'jump atlamak, plane uçak.'),
 [a('İpucu sözcüğü bulup yerini düşün.',tab([['sky, plane, high','hava'],['river, boat, wave','su'],['under the sea','su altı']],['gördüğün söz','yer'],w=(170,110))),a('river [rivır] nehir, boat [bout] bot, wave [veyv] dalga demek.')],
 K('“We go down a fast river in a boat.” Hangi spor?','rafting',('paragliding','Paragliding havadadır. River nehir demek.'),('scuba diving','Tüplü dalış suyun altındadır; burada botun içindeler.'),'river nehir, boat bot.')),
P(A2,'Karadaki sporlar ve eşyalar',[
 a('Karada ve yer altında yapılanlar:',soz(('hiking','hayking','doğa yürüyüşü'),('rock climbing','rak klayming','kaya tırmanışı'),('caving','keyving','mağaracılık'),('skateboarding','skeyt-bording','kaykay'),('motor racing','motır reysing','motor yarışı'))),
 a('Bu sporlar için **equipment** [ikvipmınt], yani ekipman gerekir.',soz(('helmet','helmıt','kask'),('life jacket','layf cekıt','can yeleği'),('rope','roup','ip, halat'),('paddle','pedıl','kürek'))),
 a('“Rafting yapmaya gitmek” derken **go** [gou] kullanılır: go rafting, go hiking, go caving.'),
 a('**Instructor** [instraktır] eğitmen, **training** [treyning] eğitim demek. **Never** [nevır] ise “asla”: Never go alone. (Asla yalnız gitme.)'),
 b('Birlikte: “Wear a helmet.”','wear [veır]: giymek, takmak','helmet: kask','Kask tak.')],
 K('Nehirde seni su üstünde tutan eşya hangisi?','life jacket',('helmet','Helmet başı korur; su üstünde tutmaz.'),('rope','Rope iptir, tırmanışta kullanılır.'),'life jacket, can yeleği.'),
 [a('Life [layf] “hayat”, jacket [cekıt] “ceket”. Hayat ceketi: can yeleği.',cum([[('life',B1,'hayat'),('jacket',B2,'ceket')]]))],
 K('“It protects your head.” (Başını korur.) Bu ne?','helmet',('paddle','Paddle kürektir, elde tutulur.'),('life jacket','Can yeleği gövdeye giyilir.'),'head baş, helmet kask.')),
P(A2,'Nasıl bir spor? Sıfatlar',[
 a('Bir şeyin nasıl olduğunu söyleyen sözcüğe **sıfat** denir: tehlikeli, ucuz, zor. Tercihin nedeni çoğu zaman bir sıfatla söylenir.'),
 a('Zıtlarıyla öğren, iki kat kazan.',tab([['dangerous [deyncırıs] tehlikeli','safe [seyf] güvenli'],['exciting [iksayting] heyecanlı','boring [boring] sıkıcı'],['difficult [difikılt] zor','easy [iizi] kolay'],['expensive [ikspensiv] pahalı','cheap [çiip] ucuz']],w=(158,146))),
 a('Yakın anlamlılar da sorulur: difficult = hard, dangerous = risky, exciting = thrilling. Hepsi aşağı yukarı aynı anlamdadır.'),
 a('**Challenging** [çelıncing] “zorlu ama uğraşmaya değer”, **entertaining** [entırteyning] “eğlendirici” demektir.'),
 a('Kendi duygunu anlatırken: I’m **scared** [skerd] (korkuyorum), I’m **afraid of** [ıfreyd ov] heights (yükseklikten korkarım).'),
 b('Birlikte: “Skydiving is thrilling but expensive.”','thrilling: heyecan verici','but [bat]: ama','expensive: pahalı','Uçaktan atlama heyecanlı ama pahalı.')],
 K('“Dangerous” sözcüğünün zıttı hangisi?','safe',('risky','Risky yakın anlamlıdır, o da tehlikeli demek.'),('cheap','Cheap ucuz demek. Zıttı expensive.'),'tehlikelinin zıttı güvenli.'),
 [a('Araba koltuğu ile uçurumun kenarını düşün. Biri **safe**, öteki **dangerous**.',cum([[('safe',B3,'güvenli'),('dangerous',B2,'tehlikeli')]]))],
 K('“Hard” ile aynı anlama gelen hangisi?','difficult',('easy','Easy kolay demek; bu zıttı.'),('boring','Boring sıkıcı demek; zorlukla ilgisi yok.'),'ikisi de zor demek.')),
P(A3,'Kısa sıfat: sonuna -er',[
 a('İki pazar tezgâhı düşün. “Bu, ondan **daha ucuz**.” İki şeyi karşılaştırdık.'),
 a('İngilizcede “daha” anlamı kısa sıfatın **sonuna -er** eklenerek verilir: cheap → cheaper [çiipır].'),
 a('“Ondan”daki **-dan** ise ayrı bir sözcüktür: **than** [den].',cum([[('Hiking',B1,'yürüyüş'),('is',BY,'-dır'),('cheaper',B2,'daha ucuz')],[('than',B3,'-den'),('surfing',B1,'sörf')]])),
 a('Bazılarında yazım değişir: safe → safer, easy → easier (y düşer, i gelir), big → bigger (son harf ikilenir).'),
 a('İki sıfat kurala uymaz, ezberlenir: good (iyi) → **better** [betır], bad (kötü) → **worse** [vörs].'),
 b('Birlikte: “Canoeing is safer than rafting.”','safer: daha güvenli','than rafting: raftingden','Kano, raftingden daha güvenli.')],
 K('“Rafting is faster than canoeing.” Hangisi daha hızlı?','rafting',('canoeing','Than’dan sonra gelen “-den” ekini alır: kanodan daha hızlı.'),('ikisi eşit','-er “daha” demek; eşitlik yok.'),'raftingin kanodan hızlı olduğunu söylüyor.'),
 [a('Faster [fastır] daha hızlı. Cümlenin başındaki kazanır, than’dan sonraki geride kalır.',cum([[('Rafting',B3,'önde'),('faster than',B2,'daha hızlı'),('canoeing',BY,'geride')]]))],
 K('“Hiking is easier than climbing.” Hangisi daha kolay?','hiking',('climbing','Climbing than’dan sonra; “tırmanıştan daha kolay” deniyor.'),('ikisi de zor','Cümle zorluğu değil, daha kolay olanı söylüyor.'),'baştaki hiking daha kolay.')),
P(A3,'Uzun sıfat: önüne more',[
 a('Dangerous, exciting, expensive uzun sıfatlardır. Sonlarına -er eklenseydi söylemesi zor olurdu.'),
 a('Uzun sıfat değişmez, **önüne more** [mor] gelir: more dangerous (daha tehlikeli).',tab([['cheap','cheaper'],['safe','safer'],['exciting','more exciting'],['difficult','more difficult']],['sıfat','daha …'],w=(120,160))),
 a('İkisi birden kullanılmaz. “more safer” yanlıştır; ya -er ya more.'),
 a('Eşitlik için **as … as** [ez … ez] vardır: Caving is as dangerous as climbing. (Mağaracılık tırmanış **kadar** tehlikeli.)'),
 a('Not eklenirse “o kadar değil” olur: Hiking is **not as** risky **as** climbing. Yani yürüyüş daha güvenli.'),
 b('Birlikte: “Skydiving is more expensive than hiking.”','more expensive: daha pahalı','than hiking: yürüyüşten','Uçaktan atlama yürüyüşten daha pahalı.')],
 K('“Daha heyecanlı” hangisi?','more exciting',('excitinger','Exciting uzun bir sıfat. Sonuna -er almaz.'),('as exciting','As … as “kadar” demek, eşitlik bildirir.'),'uzun sıfatın önüne more gelir.'),
 [a('Sözcüğü ağzında say. **Cheap** kısacık, tek hece: -er al. **Ex-pen-sive** uzun: önüne more al.',cum([[('cheap',B1,'kısa'),('+ er',B2,None)],[('more +',B2,None),('expensive',B1,'uzun')]]))],
 K('Boşluğa ne gelir? Surfing is ---- than hiking.','more difficult',('difficult','Than var, demek ki karşılaştırma var; “daha” eksik kalmış.'),('difficulter','Uzun sıfata -er eklenmez, önüne bir sözcük gelir.'),'than varsa “daha” da olmalı: more difficult.')),
P(A4,'would rather: “…mektense”',[
 a('Hafta sonu iki seçenek var: yüzmek ya da tırmanmak. Sen yüzmeyi istiyorsun. Bunu söylemenin iki yolunu öğreneceğiz.'),
 a('Birinci yol **would rather** [vud redır]: yeğlerim. İstediğini hemen ardından söylersin.',cum([[('I',B1,'ben'),('would rather',B2,'yeğlerim'),('swim',B3,'yüzmeyi')]])),
 a('Ötekini de söyleyeceksen araya **than** girer: I would rather swim **than** climb. (Tırmanmaktansa yüzmeyi yeğlerim.)'),
 a('Fiiller **yalındır**: swim, climb, go. Sonuna -ing gelmez, önüne to gelmez.'),
 a('Kısası I’d rather [ayd redır]. Olumsuzu **I’d rather not**: “Yapmasam daha iyi.” Bir öneriyi kibarca geri çevirir.'),
 b('Birlikte: “She would rather go hiking than go caving.”','istediği: go hiking (yürüyüş)','geride kalan: go caving (mağara)','Mağaraya gitmektense yürüyüşü yeğler.')],
 K('Boşluğa ne gelir? I would rather ---- than run.','walk',('walking','Than’dan sonraki run yalın. İki taraf aynı olmalı.'),('to walk','Would rather’dan sonra to gelmez.'),'would rather yalın fiil ister. walk: yürümek, run: koşmak.'),
 [a('Than bir terazinin ortasıdır. İki kefedeki fiil aynı biçimde olmalı.',cum([[('walk',B3,'yalın'),('than',B2,'-mektense'),('run',B3,'yalın')]]))],
 K('“I’d rather swim than fish.” Bu kişi ne istiyor?','yüzmek',('balık tutmak','Than’dan sonra gelen, geride kalan seçenektir.'),('ikisini de','Would rather iki şeyden birini seçer.'),'would rather’dan hemen sonraki istenendir.')),
P(A4,'prefer … to …: “tercih etmek”',[
 a('İkinci yol **prefer** [priför]: tercih etmek. Anlam aynı, dizilişi başka.'),
 a('Önce **sevdiğin**, sonra **to** [tu], sonra **öteki** gelir.',cum([[('I',B1,'ben'),('prefer',B2,'tercih ederim')],[('swimming',B3,'yüzmeyi'),('to',B2,'-e'),('climbing',BY,'tırmanmaya')]])),
 a('Türkçesi de aynı sırada: “Yüzmeyi tırmanmaya tercih ederim.” Buradaki **to**, tırmanma**ya** ekidir.'),
 a('Prefer’den sonra fiiller **-ing** alır: swimming, climbing. Bu ek fiili ada çevirir: yüz**me**, tırman**ma**.'),
 a('İki yol karışmasın diye yan yana koyalım.',tab([['would rather','yalın','than'],['prefer','-ing','to']],['kalıp','fiil','aradaki söz'],w=(120,75,100))),
 b('Birlikte: “Ali prefers rafting to surfing.”','prefers: tercih ediyor (Ali tek kişi, -s aldı)','sevdiği: rafting','geride kalan: surfing')],
 K('“I prefer hiking to caving.” Hangisini daha çok seviyor?','hiking',('caving','Caving to’dan sonra geliyor; geride kalan o.'),('ikisi eşit','Prefer iki şeyden birini öne geçirir.'),'prefer’den hemen sonraki sevilendir.'),
 [a('To’yu ok gibi düşün, geride kalanı gösterir.',cum([[('hiking',B3,'sevilen'),('to →',B2,None),('caving',BY,'öteki')]]))],
 K('Boşluğa ne gelir? She prefers skiing ---- skating.','to',('than','Than, would rather’ın eşidir. Burada prefers var.'),('and','And “ve” demek; tercih kurmaz.'),'prefer … to … birlikte gezer.')),
P(A4,'Neden? Why ve because',[
 a('Biri tercihini söyledi. Ardından gelen soru bellidir: **Why?** [vay] Neden?'),
 a('Cevap **because** [bikoz] ile başlar: çünkü.',kon('Why do you like caving?','Because it is interesting.')),
 a('Türkçesi: “Mağaracılığı neden seviyorsun?” “Çünkü ilginç.” Interesting [intıresting]: ilginç.'),
 a('**So** [sou] ise tersinden bağlar: “bu yüzden”. It’s dangerous, **so** I don’t like it. (Tehlikeli, bu yüzden sevmiyorum.)',cum([[('neden',B1,None),('so',B2,'bu yüzden'),('sonuç',B3,None)],[('sonuç',B3,None),('because',B2,'çünkü'),('neden',B1,None)]])),
 a('Sınavda “Why does she prefer…?” sorulursa metinde because’u bul. **Sağındaki** söz cevaptır.'),
 b('Birlikte: “I prefer surfing because I love the sea.” Neden sörf?','because’u bul','sağı: I love the sea','Denizi çok sevdiği için.')],
 K('“I don’t go skydiving because it is expensive.” Neden gitmiyor?','pahalı olduğu için',('tehlikeli olduğu için','Tehlikeli dangerous olurdu. Because’un sağını oku.'),('korktuğu için','Korkmak scared ya da afraid olurdu. Cümlede yok.'),'because’un sağında expensive, pahalı yazıyor.'),
 [a('Cümleyi because’tan ikiye böl. Sol taraf ne olduğu, sağ taraf neden.',cum([[('I don’t go',B3,'gitmiyorum')],[('because',B2,'çünkü')],[('it is expensive',B1,'pahalı')]]))],
 K('“Because it’s safe.” hangi sorunun cevabıdır?','Why do you like hiking?',('Where do you go hiking?','Where [ver] “nerede” demek. Cevap bir yer olurdu.'),('Who goes hiking?','Who [hu] “kim” demek. Cevap bir kişi olurdu.'),'because, neden sorusuna cevap verir.')),
P(A5,'Metinlerde sık geçen sözler',[
 a('Sorulardaki metinler hep aynı sözleri kullanır. Birkaçını önceden tanırsan metin gözüne kısa görünür.'),
 a('Kişiyi anlatan sözler:',soz(('careful','kerfıl','dikkatli'),('bored','bord','sıkılmış'),('hurt','hört','incitmek'),('give up','giv ap','vazgeçmek'),('adrenaline seeker','ıdrenılin siikır','heyecan arayan kişi'))),
 a('Yer, para ve zaman:',soz(('indoor','indor','kapalı yerde'),('outdoor','autdor','açık havada'),('spend money','spend mani','para harcamak'),('free time','frii taym','boş zaman'),('quiet','kvayıt','sakin, sessiz'))),
 a('**Most** [moust] “en” ya da “çoğu” demektir: the most popular [papülır] sport, en gözde spor. **Most** people, insanların çoğu.'),
 a('Fiilin sonunda **-ed** varsa iş geçmişte olmuştur: start → started (başladı), try → tried [trayd] (denedi). **Was** [vaz] ise “-dı” demektir.'),
 b('Birlikte: “I tried rafting once, but I was scared.”','tried: denedim','once [vans]: bir kez','was scared: korkmuştum','Raftingi bir kez denedim ama korkmuştum.')],
 K('“She is careful.” Bu kişi nasıl biri?','dikkatli',('sıkılmış','Sıkılmış bored olurdu.'),('korkmuş','Korkmuş scared olurdu.'),'careful: dikkatli.'),
 [a('Care [ker] “özen”, -ful “dolu” demek. Özen dolu: dikkatli.',cum([[('care',B1,'özen'),('ful',B2,'dolu')]]))],
 K('“I prefer indoor activities.” Bu kişi nerede olmak istiyor?','kapalı yerde',('açık havada','Açık hava outdoor olurdu. in “içinde”, out “dışarı” demek.'),('deniz kıyısında','Deniz için sea ya da beach gerekirdi.'),'indoor: kapalı yerde.')),
P(A5,'Soru sözcükleri ve soru kökleri',[
 a('Sınavda soru cümlesi de İngilizcedir. Soru sözcüğünü tanırsan ne aradığını bilirsin.'),
 a('En sık çıkanlar:',soz(('What','vat','ne'),('Who','hu','kim'),('Where','ver','nerede'),('When','ven','ne zaman'),('Why','vay','neden'),('How','hau','nasıl'),('How much','hau maç','ne kadar'),('Which','viç','hangi'))),
 a('Bir konuşmada cevap verilmiş, soru boş bırakılmış olabilir. Cevap **yer** ise where, **neden** ise why, **zaman** ise when ararsın.'),
 a('Kökler de hep benzer.',tab([['CORRECT [kırekt]','doğru olanı bul'],['NOT correct','yanlış olanı bul'],['according to the text','metne göre'],['completes','tamamlar']],w=(165,140))),
 b('Birlikte: A: “----” B: “In the mountains.”','mountains [mauntınz]: dağlar','in the mountains: dağlarda, bir yer','yer sorusu: Where … ?')],
 K('Cevap “In summer.” (Yazın.) Soru hangi sözcükle başlar?','When',('Where','Where yer sorar. Yaz bir zamandır.'),('Who','Who kişi sorar. Yaz bir zamandır.'),'zaman sorusu When ile başlar.'),
 [a('Cevabın türünü tek sözcükle yaz, sonra eşleştir.',tab([['kişi','Who'],['yer','Where'],['zaman','When'],['neden','Why']],['cevap türü','soru'],w=(130,130)))],
 K('Cevap “My instructor.” (Eğitmenim.) Soru hangi sözcükle başlar?','Who',('Why','Why neden sorar, cevabı because ile başlar.'),('When','When zaman sorar. Eğitmen bir kişidir.'),'kişi sorusu Who ile başlar.')),
P(A5,'Hepsi birlikte: konuşmayı oku',[
 a('Şimdi sınavdaki gibi bir konuşma. Önce şekle bak, bildiğin sözcükleri yakala.',kon('Shall we go rafting?','I’d rather not. It’s dangerous.','What about hiking, then?','Great! I love nature.')),
 a('**Shall we …?** [şel vi] ve **What about …?** [vat ıbaut] öneri kalıplarıdır: “…yapalım mı?”, “…ya ne dersin?”'),
 b('Satır satır çevirelim.','Raftinge gidelim mi?','Gitmesem daha iyi. Tehlikeli.','Peki yürüyüşe ne dersin?','Harika! Doğayı çok severim.'),
 a('Soru şöyle olsun: Which of the following is CORRECT? Şıklarda anlam aynı, sözcük başka olabilir.'),
 b('Şu şıkkı deneyelim: “She thinks rafting is risky.”','risky: tehlikeli, dangerous ile aynı','konuşmada: It’s dangerous','kanıt var, doğru')],
 K('Bu konuşmaya göre hangisi doğru?','Yürüyüşü raftinge tercih ediyor.',('Raftingi çok seviyor.','I’d rather not dedi; öneriyi geri çevirdi.'),('Doğayı sevmiyor.','I love nature, “doğayı çok severim” demek.'),'rafting önerisini geri çevirdi, yürüyüşe Great dedi.'),
 [a('Her önerinin yanına bir işaret koy.',tab([['rafting','I’d rather not','✗'],['hiking','Great!','✓']],['öneri','cevap',''],w=(95,140,45)))],
 K('“Shall we go caving?” “I’d rather not.” İkinci kişi ne diyor?','Gitmek istemiyor.',('Çok istiyor.','İsteseydi Great ya da Yes derdi. Burada not var.'),('Ne zaman olduğunu soruyor.','Zaman sorusu When ile başlardı.'),'I’d rather not kibar bir hayırdır.')),
P(A5,'Hepsi birlikte: tabloyu oku',[
 a('Bazen metin yerine tablo ya da ilan verilir. Sana da birkaç koşul söylenir. İş, koşula uymayanı elemektir.'),
 a('Can has 500 liras. He wants a water sport. (Can’ın 500 lirası var. Bir su sporu istiyor.)',tab([['rafting','900 TL'],['canoeing','450 TL'],['caving','300 TL']],['activity','price'],w=(140,120))),
 a('Activity [ektiviti] etkinlik, price [prays] fiyat demek.'),
 b('İki koşulu sırayla uygula.','su sporu: rafting, canoeing','caving mağarada, elendi','500 lira yeter mi? rafting 900, elendi','cevap: canoeing'),
 a('**Nereden başlarım?** 1) Kökü oku, NOT var mı bak. 2) Koşulları ya da kişileri çiz. 3) Her şıkka metinden kanıt ara.'),
 a('Bilmediğin bir sözcük çıkarsa durma. Çevresindeki bildiğin sözcükler çoğu zaman yeter.')],
 K('Aynı tabloda en ucuz (cheap) etkinlik hangisi?','caving',('canoeing','450 TL. Daha düşük bir fiyat daha var.'),('rafting','900 TL, en pahalısı bu.'),'caving 300 TL.'),
 [a('Fiyatları küçükten büyüğe diz: 300, 450, 900. İlk sıradaki en ucuzudur.',tab([['300 TL','caving'],['450 TL','canoeing'],['900 TL','rafting']],w=(120,140)))],
 K('“Rafting is more expensive than canoeing.” Tabloya uyuyor mu?','Evet, 900 lira 450 liradan çok.',('Hayır, kano daha pahalı.','Fiyatlara yeniden bak: kano 450 TL.'),('Hayır, ikisi aynı fiyatta.','Fiyatlar farklı: 900 ve 450.'),'more expensive daha pahalı demek, tabloya uyuyor.')),
]

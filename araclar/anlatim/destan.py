from ortak import *
_n=[0]
def Q(kok,d,y1,y2,evet,sekil=None):
    i=[1,0,2,2,1,0][_n[0]%6];_n[0]+=1;s=[y1[0],y2[0]];s.insert(i,d);return q(kok,s,i,[y1[1],y2[1]],evet,sekil)
def ok(x,y,X,Y,c='c-cizgi',u=7):
    g=math.atan2(Y-y,X-x);h=[(X-u*math.cos(g+t),Y-u*math.sin(g+t)) for t in(.5,-.5)]
    return L(x,y,X,Y,c)+f"<polyline class='{c}' points='{h[0][0]:.1f},{h[0][1]:.1f} {X:g},{Y:g} {h[1][0]:.1f},{h[1][1]:.1f}'/>"
def kt(x,y,w,h,s,c='c-dolu',f=13):
    """sol üst köşesi x,y olan kutu; | satır böler"""
    p_=s.split('|');return R(x,y,w,h,c)+''.join(T(x+w/2,y+h/2+4.5+(j-(len(p_)-1)/2)*16,z,f) for j,z in enumerate(p_))
def dz(*sat):
    """dikey zaman şeridi: (tarih, olay)"""
    o=[];y=8;m=[]
    for t,s in sat:
        p_=s.split('|');h=16*len(p_)+18;c=y+h/2;m.append(c);o+=[f"<circle class='c-dolu2' cx='114' cy='{c:g}' r='6'/>",T(100,c+4.5,t,13,a='end')]+[T(130,c+4.5+(j-(len(p_)-1)/2)*16,z,13,a='start') for j,z in enumerate(p_)];y+=h
    return S(int(y+6),L(114,m[0],114,m[-1]),*o)
def ak(*k):
    """neden-sonuç oku: kutular yukarıdan aşağı"""
    o=[];y=6
    for i,(s,c) in enumerate(k):
        h=16*len(s.split('|'))+14
        if i:o.append(ok(160,y,160,y+18));y+=20
        o.append(kt(16,y,288,h,s,c));y+=h
    return S(int(y+6),*o)
def tb(ust,sat,w):
    o=[];y=6
    for r in ([ust] if ust else [])+sat:
        h=max(len(c.split('|')) for c in r)*16+14;x=(320-sum(w))/2
        for j,c in enumerate(r):o.append(kt(x,y,w[j],h,c,'c-dolu' if r is ust else 'c-cizgi').replace("rx='5'","rx='0'"));x+=w[j]
        y+=h
    return S(int(y+6),*o)
def hr(orta,ust,alt=(),h=44):
    """kavram haritası: ortada kavram, üstte ve altta dallar"""
    o=[];y=6;oy=y+h+22 if alt else 6;ay=oy+36+22
    def sira(l,yy,yon):
        w=(308-8*(len(l)-1))/len(l)
        for i,(s,c) in enumerate(l):
            x=6+i*(w+8);o.append(kt(x,yy,w,h,s,c));o.append(L(160,oy if yon else oy+36,x+w/2,yy+h if yon else yy))
    if alt:sira(ust,y,1);sira(alt,ay,0)
    else:sira(ust,ay,0)
    return S(int(ay+h+6),*o,kt(80,oy,160,36,orta,'c-dolu2',14))
A1,A2,A3,A4,A5='Doğu ve Güney','Batı Cephesi’nin ilk yılı','Zafere giden yol','Ateşkes ve barış','Son adımlar'
parca=[
P(A1,'Üç yönde savaş',[
 a('1920’de TBMM açılmıştı ama yurdun birçok yeri işgal altındaydı. Kurtuluş Savaşı **üç cephede** yapıldı.'),
 a('**Doğuda** Ermenistan’a, **güneyde** Fransa’ya, **batıda** Yunanistan’a karşı savaşıldı.',hr('Kurtuluş Savaşı',[('DOĞU|Ermenistan','c-dolu'),('GÜNEY|Fransa','c-dolu3'),('BATI|Yunanistan','c-dolu2')])),
 a('İki tür güç vardı. **Kuvâ-yı Milliye**, halkın kurduğu direniş birlikleriydi. **Düzenli ordu** ise tek komutadan emir alan eğitimli ordudur.'),
 a('Kuvâ-yı Milliye düşmanı oyaladı ama durduramadı. Bu yüzden 1920’nin sonlarına doğru batıda düzenli orduya geçildi.'),
 b('Yönü ve devleti eşleştir.','doğu → Ermenistan','güney → Fransa','batı → Yunanistan')],
 Q('Batı Cephesi’nde hangi devletle savaşıldı?','Yunanistan',('Fransa','Fransa güneydeydi: Adana, Antep, Urfa, Maraş.'),('Ermenistan','Ermenistan doğudaydı.'),'Evet: Yunan ordusu İzmir’den ilerliyordu.'),
 [a('Haritada kendi komşularını düşün. Yunanistan batımızdadır, Ermenistan doğumuzda. Güneyde ise Suriye’yi yöneten Fransa vardı.')],
 Q('Düzenli orduya neden geçildi?','Kuvâ-yı Milliye düşmanı durduramadığı için',('Savaş bittiği için','Tersine, asıl büyük savaşlar yeni başlıyordu.'),('Halk artık hiçbir yerde savaşmak istemediği için','Halk zaten direniyordu; eksik olan düzendi.'),'Evet: Kesin sonuç için düzenli ordu gerekti.')),
P(A1,'Doğu Cephesi ve Gümrü',[
 a('Doğuda **Kâzım Karabekir** komutanlık yapıyordu. Erzurum’daki 15. Kolordu’nun başındaydı. **Kolordu**, çok sayıda askerden oluşan büyük bir birliktir.'),
 a('Mondros’ta silah bırakması istenen bu kolordu dağıtılmamıştı. Bu yüzden doğuda hazır bir güç vardı.'),
 a('1920 sonbaharında Ermenistan’a karşı başarı kazanıldı. Kars ve Gümrü alındı.'),
 a('Aralık 1920’de **Gümrü Antlaşması** imzalandı.',ak(('15. Kolordu ilerler','c-dolu'),('Ermenistan barış ister','c-dolu'),('Gümrü Antlaşması, Aralık 1920','c-dolu3'))),
 a('Gümrü, TBMM’nin uluslararası alanda imzaladığı **ilk antlaşma**dır. Yani ilk siyasi başarısı. Doğu Cephesi de ilk kapanan cephe oldu.')],
 Q('TBMM’nin ilk antlaşması hangisidir?','Gümrü',('Lozan','Lozan savaşın en sonunda, 1923’tedir.'),('Sevr','Sevr’i TBMM imzalamadı, tanımadı da.'),'Evet: Doğu’da Ermenistan’la imzalandı.'),
 [a('Üç sözü yan yana koy: **Doğu, Karabekir, Gümrü**. Biri geçince ötekileri de hatırla.')],
 Q('Doğu Cephesi’nin komutanı kimdi?','Kâzım Karabekir',('İsmet Bey','İsmet Bey Batı Cephesi’ndeydi.'),('Şahin Bey','Onu güneyde, Antep’te göreceğiz.'),'Evet: 15. Kolordu’nun komutanıydı.')),
P(A1,'Güney Cephesi: kentler direniyor',[
 a('Güneyde düzenli ordu savaşmadı. Yükü **halk** ve **Kuvâ-yı Milliye** taşıdı.'),
 a('**Maraş**’ta Sütçü İmam, **Antep**’te Şahin Bey direnişin simgesi oldu. **Urfa** halkı da kentini kurtardı.'),
 a('Bu kentlere sonradan unvan verildi. Bugünkü adları oradan gelir.',tb(['Kent','Bugünkü adı'],[['Antep','Gaziantep'],['Maraş','Kahramanmaraş'],['Urfa','Şanlıurfa']],(120,160))),
 a('Sakarya Zaferi’nden sonra Fransa ile **20 Ekim 1921**’de **Ankara Antlaşması** imzalandı. Hatay dışında bugünkü Suriye sınırımız büyük ölçüde çizildi.'),
 b('Cepheyi üç sözle özetle.','kime karşı? Fransa','kim savaştı? halk','nasıl kapandı? Ankara Antlaşması')],
 Q('Güney Cephesi’nde savaşın yükünü kim taşıdı?','Halk ve Kuvâ-yı Milliye',('Düzenli ordunun süvarileri','Düzenli ordu batıdaydı.'),('15. Kolordu','O birlik doğudaydı.'),'Evet: Kentlerini kendileri savundular.'),
 [a('Bugünkü kent adlarını oku: **Gazi**antep, **Kahraman**maraş, **Şanlı**urfa. Unvanlar askere değil, kentin kendisine verilmiş. Çünkü savaşan kentti.')],
 Q('Güney Cephesi hangi antlaşmayla kapandı?','Ankara Antlaşması',('Gümrü Antlaşması','Gümrü doğudaydı.'),('Mudanya Ateşkesi','Mudanya batıdaki savaşın sonundadır.'),'Evet: Fransa ile, 20 Ekim 1921.')),
P(A2,'I. İnönü: ilk başarı',[
 a('Yunan ordusu Ocak 1921’de Eskişehir yönünde ilerledi. Yeni kurulan düzenli ordu onu **İnönü**’de durdurdu. Komutan **İsmet Bey**’di.'),
 a('Bu, düzenli ordunun batıdaki **ilk başarısıdır**. Orduya ve TBMM’ye güven arttı.'),
 a('Askerî başarı siyasete yansıdı. TBMM **Londra Konferansı**’na çağrıldı. **Konferans**, devletlerin sorunları görüştüğü toplantıdır.'),
 a('Bütün sonuçlara bak: hepsi 1921’in ilk aylarında.',hr('I. İnönü',[('Londra|Konferansı','c-dolu'),('Moskova|Antlaşması','c-dolu')],[('ilk Anayasa','c-dolu3'),('İstiklal Marşı','c-dolu3')])),
 a('**Moskova Antlaşması** Sovyet Rusya ile yapıldı. Sovyet Rusya, Misakımillî’yi tanıyan ilk büyük devlet oldu.'),
 b('Zincir böyle kurulur.','savaşta başarı','başka devletler ciddiye alır','konferans ve antlaşmalar')],
 Q('I. İnönü’den sonra TBMM nereye çağrıldı?','Londra Konferansı’na',('Sivas Kongresi’ne','Kongre 1919’daydı, Meclis’ten önce.'),('Lozan görüşmelerine','Lozan 1922’nin sonunda başladı.'),'Evet: Varlığı fiilen tanınmış oldu.'),
 [a('Sahada ilk maçını kazanan yeni bir takım düşün. O güne kadar adını duymayanlar, ertesi gün onu turnuvaya çağırır.')],
 Q('I. İnönü’nün önemi nedir?','Düzenli ordunun batıdaki ilk başarısı olması',('Savaşı bitirmesi','Savaş 1922’ye kadar sürdü.'),('İzmir’in Yunan işgalinden hemen kurtarılması','İzmir Eylül 1922’de kurtarıldı.'),'Evet: Orduya güven arttı.')),
P(A2,'II. İnönü ve geri çekilme',[
 a('Londra’da sonuç alınamadı. Yunan ordusu Mart 1921’de yeniden saldırdı ve 1 Nisan’da yine İnönü’de durduruldu. Buna **II. İnönü** denir.'),
 a('Mustafa Kemal, İsmet Paşa’ya milletin kötü talihini de yendiğini yazdı. Yani yıllardır süren kötü gidiş değişiyordu.'),
 a('Ama Temmuz 1921’de daha güçlü bir saldırı geldi. **Kütahya-Eskişehir Muharebeleri**nde ordu zorlandı. **Muharebe**, savaşın içindeki bir çarpışmadır.'),
 a('Ordu dağılmasın diye **Sakarya Irmağı’nın doğusuna** çekildi.',ak(('I. İnönü: başarı','c-dolu3'),('II. İnönü: başarı','c-dolu3'),('Kütahya-Eskişehir: geri çekilme','c-dolu2'))),
 a('Geri çekilme kaçmak değildi. Amaç toparlanmak, düşmanı kendi desteğinden uzaklaştırmaktı. Yine de Meclis’te kaygı büyüdü.')],
 Q('Ordu hangi muharebelerden sonra Sakarya’nın doğusuna çekildi?','Kütahya-Eskişehir',('II. İnönü','II. İnönü’de düşman durduruldu.'),('Büyük Taarruz','Orada geri çekilen, Yunan ordusuydu.'),'Evet: Temmuz 1921.'),
 [a('Yay çekilince geriye gider, sonra oku fırlatır. Geri çekilme de orduya yeniden toplanacak yer ve zaman verdi.')],
 Q('Ordunun geri çekilmesinin amacı neydi?','Dağılmadan toparlanmak',('Savaşı bırakmak','Savaş sürdü; bir ay sonra Sakarya’da yeniden savaşıldı.'),('Başka bir ülkenin toprağına geçmek','Irmağın doğusu da kendi yurdumuzdur.'),'Evet: Yer ve zaman kazanıldı.')),
P(A3,'Başkomutan ve halktan yardım',[
 a('Zor durumda hızlı karar gerekiyordu. **5 Ağustos 1921**’de Mustafa Kemal **Başkomutan** seçildi. Meclis’in yetkilerini belli bir süre kullanabilecekti.'),
 a('Ordunun ayakkabısı, giysisi, yiyeceği, taşıtı eksikti. Başkomutan halktan yardım isteyen emirler yayımladı.'),
 a('Bunlara **Tekâlif-i Milliye Emirleri** denir. “Millî yükümlülükler”, yani milletin üstlendiği görevler demektir.',tb(['Kimden?','Ne istendi?'],[['her aileden','çamaşır, çorap, çarık'],['tüccardan','kumaş, yiyecek'],['taşıt sahibinden','ücretsiz taşıma']],(130,170))),
 a('Bütün halk savaşa ortak oldu. Bir ülkenin bütün gücünü savaş için kullanmasına **topyekûn savaş** denir.'),
 b('Sırayı aklında tut.','geri çekilme','Başkomutanlık','Tekâlif-i Milliye','sonra Sakarya')],
 Q('Tekâlif-i Milliye Emirleri kimin gereksinimi için çıkarıldı?','Ordunun',('İşgalci devletlerin','Yardım, işgale karşı savaşanlara gitti.'),('Yalnızca Ankara halkının','Halk alan değil, veren taraftı.'),'Evet: Halk ordusunu donattı.'),
 [a('Mahallede birinin evi yanınca herkes bir şey getirir: biri battaniye, biri tencere. Bu kez evi korunan bütün yurttu.')],
 Q('Tekâlif-i Milliye hangi savaştan hemen önceydi?','Sakarya',('I. İnönü','I. İnönü, yedi ay önceydi.'),('Çanakkale','Çanakkale 1915’te, başka bir savaştaydı.'),'Evet: Ağustos 1921, Sakarya’nın öncesi.')),
P(A3,'Sakarya: son savunma',[
 a('**23 Ağustos 1921**’de Yunan ordusu yeniden saldırdı. Sakarya Meydan Muharebesi **22 gün 22 gece** sürdü.'),
 a('Mustafa Kemal yeni bir anlayış getirdi: Tek bir çizgi değil, **bütün yurt** savunulacaktı. Bir birlik çekilse de yanındaki yerinde kalacaktı.'),
 a('**13 Eylül 1921**’de zafer kazanıldı. Düşman artık ilerleyemeyecekti. Bu, son **savunma** savaşımızdır.'),
 a('Meclis, Mustafa Kemal’e **Mareşal** rütbesi ve **Gazi** unvanı verdi. Mareşal, en yüksek askerî rütbedir.'),
 a('Siyasi sonuçları da oldu: Kafkas cumhuriyetleriyle **Kars**, Fransa ile **Ankara** Antlaşması imzalandı.',hr('Sakarya Zaferi',[('Kars Antlaşması|doğu sınırı kesinleşir','c-dolu'),('Ankara Antlaşması|güney cephesi kapanır','c-dolu3')])),
 b('Neden-sonuç: Güney kapanınca ne olur?','güneyde savaş bitti','oradaki güç boşa çıktı','batıya kaydırıldı')],
 Q('Sakarya nasıl bir savaştır?','Savunma',('Taarruz','Saldıran Yunan ordusuydu; biz durdurduk.'),('Ateşkes','Ateşkes bir antlaşmadır, savaş değil.'),'Evet: Son savunma savaşımız.'),
 [a('Kapıyı düşün. Sakarya’da kapıyı tuttuk, içeri giremediler. Dışarı çıkarmak ise bir sonraki adım.')],
 Q('Mustafa Kemal’e “Gazi” unvanı hangi zaferden sonra verildi?','Sakarya',('II. İnönü','Bu zaferden sonra İsmet Paşa’ya telgraf gönderildi.'),('Conkbayırı','Orası Çanakkale’dedir, 1915.'),'Evet: Eylül 1921’de.')),
P(A3,'Büyük Taarruz: düşman çıkarılıyor',[
 a('Sakarya’dan sonra bir yıla yakın **hazırlık** yapıldı. Doğu ve güneydeki güçler batıya kaydırıldı. Askere saldırı eğitimi verildi.'),
 a('Hazırlık gizli tutuldu. Birlikler gece yürüdü, gündüz saklandı.'),
 a('**26 Ağustos 1922** sabahı Afyon yakınlarında **Büyük Taarruz** başladı.'),
 a('**30 Ağustos**’ta Dumlupınar’daki **Başkomutan Meydan Muharebesi** ile düşman ordusunun büyük bölümü yok edildi. Zafer Bayramı bu gündür.'),
 a('**9 Eylül 1922**’de İzmir kurtarıldı.',dz(('26 Ağustos','Büyük Taarruz başlar'),('30 Ağustos','Başkomutan|Meydan Muharebesi'),('9 Eylül','İzmir kurtulur'))),
 b('İki savaşı ayır.','Sakarya 1921: durdurduk (savunma)','Büyük Taarruz 1922: çıkardık (saldırı)')],
 Q('30 Ağustos’ta neyi kutluyoruz?','Başkomutan Meydan Muharebesi’ni',('Meclis’in açılışını','Meclis 23 Nisan’da açıldı.'),('Ankara’da cumhuriyetin ilan edilmesini','Cumhuriyet 29 Ekim’de ilan edildi.'),'Evet: Zafer Bayramı.'),
 [a('Üç tarihi parmaklarınla say: 26 başlama, 30 kesin zafer, 9 İzmir. Hepsi 1922’nin yaz sonunda, on beş gün içinde.')],
 Q('Büyük Taarruz’un başlangıcı hangi tarihtir?','26 Ağustos 1922',('23 Ağustos 1921','Bu, Sakarya’nın başladığı gündür.'),('9 Eylül 1922','Bu, İzmir’in kurtulduğu gündür.'),'Evet: Dört gün sonra kesin zafer geldi.')),
P(A4,'Mudanya: savaşmadan kazanmak',[
 a('Batı Anadolu kurtulmuştu. Ama **Doğu Trakya** hâlâ Yunan ordusunda, İstanbul ve Boğazlar İtilaf Devletleri’ndeydi. Trakya, ülkemizin Avrupa’daki bölümüdür.'),
 a('Ekim 1922’de **Mudanya**’da görüşüldü. Mudanya, Bursa’nın Marmara kıyısındaki ilçesidir. TBMM’yi **İsmet Paşa** temsil etti.'),
 a('**11 Ekim 1922**’de ateşkes imzalandı. Yunan ordusu Doğu Trakya’dan çekildi. Burası **savaş yapılmadan** alındı.',ak(('Büyük Taarruz kazanılır','c-dolu'),('Mudanya Ateşkesi','c-dolu2'),('Doğu Trakya savaşsız alınır','c-dolu3'))),
 a('Kurtuluş Savaşı’nın silahlı dönemi bitti. Artık iş **diplomasiye** kaldı. Diplomasi, devletlerin görüşerek çözüm aramasıdır.'),
 b('Karıştırma:','Mondros 1918: kaybettiğimiz savaşın ateşkesi','Mudanya 1922: kazandığımız savaşın ateşkesi')],
 Q('Mudanya’nın en önemli kazancı nedir?','Doğu Trakya’nın savaşsız alınması',('Hatay’ın alınması','Hatay 1939’da katıldı.'),('İzmir’in Yunan işgalinden kurtarılması','İzmir bir ay önce savaşla kurtarılmıştı.'),'Evet: Diplomasi yoluyla alındı.'),
 [a('Güçlü olduğunu gösteren kişi bazen kavga etmeden de hakkını alır. Büyük Taarruz gücü gösterdi, Mudanya hakkı masada aldı.')],
 Q('Mudanya’da TBMM’yi kim temsil etti?','İsmet Paşa',('Kâzım Karabekir','Karabekir doğudaydı.'),('Sütçü İmam','Maraş direnişinin simgesiydi.'),'Evet: Lozan’a da o gidecek.')),
P(A4,'Lozan’a kim gidecek?',[
 a('Barış görüşmeleri İsviçre’nin **Lozan** kentinde yapılacaktı. İtilaf Devletleri hem TBMM’yi hem İstanbul Hükûmeti’ni çağırdı.'),
 a('Amaçları ikilik çıkarmaktı: Aynı ülkeden iki ayrı ses gelirse Türk tarafı zayıflardı.'),
 a('TBMM **1 Kasım 1922**’de **saltanatı kaldırdı**. Saltanat, padişahın yönetme gücüdür. Böylece tek temsilci TBMM oldu.',ak(('iki hükûmet birden çağrılır','c-dolu'),('ikilik tehlikesi doğar','c-dolu'),('saltanat kaldırılır, 1 Kasım 1922','c-dolu2'),('Lozan’da tek ses: TBMM','c-dolu3'))),
 a('Türk heyetinin başında **İsmet Paşa** vardı. Görüşmeler 20 Kasım 1922’de başladı.')],
 Q('Saltanatın kaldırılması Lozan’da ne sağladı?','Türk tarafının tek ses olmasını',('Görüşmelerin yapılmamasını','Görüşmeler başladı ve antlaşmayla bitti.'),('Padişahın heyete başkan olmasını','Saltanat kalktı; heyetin başında İsmet Paşa vardı.'),'Evet: Milleti yalnız TBMM temsil etti.'),
 [a('Bir pazarlıkta aynı aileden iki kişi farklı konuşursa satıcı bundan yararlanır. Tek kişi konuşursa söz güçlenir.')],
 Q('Lozan’da heyetimize kim başkanlık etti?','İsmet Paşa',('Damat Ferit Paşa','Damat Ferit, İstanbul Hükûmeti’nin sadrazamlarındandı.'),('Ali Rıza Efendi','Mustafa Kemal’in babasıydı.'),'Evet: Mudanya’dan sonra Lozan’da da o vardı.')),
P(A4,'Lozan’da neler kararlaştırıldı?',[
 a('En zorlu konu **kapitülasyonlardı**. Bunlar, yabancılara verilmiş ekonomik ve hukuki ayrıcalıklardır. Örneğin yabancı tüccar daha az vergi öderdi.'),
 a('Türk heyeti tam bağımsızlıktan ödün vermedi. Görüşmeler Şubat 1923’te kesildi, Nisan’da yeniden başladı.'),
 a('**24 Temmuz 1923**’te **Lozan Barış Antlaşması** imzalandı. Yeni Türk devletinin bağımsızlığı dünyaca tanındı.'),
 a('Başlıca kararlar:',tb(['Konu','Sonuç'],[['kapitülasyonlar','tamamen kalktı'],['Osmanlı borçları','ayrılan devletlerle|paylaşıldı'],['yabancı okullar','Türk yasalarına bağlı'],['nüfus değişimi','Türkiye ve Yunanistan|arasında yapıldı'],['Musul','sonraya kaldı']],(126,180))),
 a('Boğazların yönetimi bir komisyona bırakıldı. **Musul** (Irak sınırı) ise çözülemedi. Yani Lozan büyük bir başarıdır ama her sorun o gün bitmedi.'),
 b('Kapitülasyonların kalkması neden önemli?','yabancıya ayrıcalık yok','kendi ekonomine sen karar verirsin','ekonomik bağımsızlık')],
 Q('Lozan’da çözülemeyen konu hangisidir?','Musul',('Kapitülasyonlar','Kapitülasyonlar tamamen kaldırıldı.'),('Yunanistan sınırı','Bu sınır Lozan’da belirlendi.'),'Evet: İngiltere ile anlaşılamadı.'),
 [a('Kapitülasyonu mahalledeki bir dükkân gibi düşün: Herkes kira öderken birine “sen ödeme” denmiş. Lozan bu ayrıcalığı bitirdi.')],
 Q('Lozan Barış Antlaşması ne zaman imzalandı?','24 Temmuz 1923',('11 Ekim 1922','Bu, Mudanya’nın tarihidir.'),('10 Ağustos 1920','Bu, uygulanmayan Sevr’in tarihidir.'),'Evet: Savaşı bitiren barış budur.')),
P(A5,'Bütün savaşı tek şeritte görelim',[
 a('Yukarıdan aşağı oku. Batı Cephesi’nin yolu, ortadaki dönüm noktalarıyla birlikte burada.',dz(('Aralık 1920','Gümrü (doğu)'),('Ocak 1921','I. İnönü'),('Nisan 1921','II. İnönü biter'),('Temmuz 1921','Kütahya-Eskişehir'),('Ağus.-Eylül 1921','Sakarya'),('Ekim 1921','Ankara Ant. (güney)'),('Ağus.-Eylül 1922','Büyük Taarruz'),('Ekim 1922','Mudanya'),('Temmuz 1923','Lozan'))),
 a('Cephelerin kapanış sırası da bellidir: önce **doğu**, sonra **güney**, en son **batı**.'),
 b('Dene: Ankara Antlaşması mı önce, Büyük Taarruz mu?','Ankara: Ekim 1921, güney kapandı','güç batıya kaydı','Büyük Taarruz: Ağustos 1922','önce Ankara')],
 Q('Hangi sıra doğrudur?','Sakarya, Büyük Taarruz, Mudanya',('Mudanya, Sakarya, Büyük Taarruz','Ateşkes, zaferden önce imzalanmadı.'),('Büyük Taarruz, Sakarya, Mudanya','Önce durdurduk mu, çıkardık mı?'),'Evet: Durdur, çıkar, ateşkes.'),
 [a('Üç fiille aklında tut: **durdur** (Sakarya), **çıkar** (Büyük Taarruz), **imzala** (Mudanya, sonra Lozan).')],
 Q('En son kapanan cephe hangisidir?','Batı',('Doğu','Doğu ilk kapandı, Gümrü ile.'),('Güney','Güney 1921’de kapandı.'),'Evet: Mudanya ile, 1922’de.')),
P(A5,'Soruya nereden başlarım?',[
 a('Metinde önce **ipucu sözünü** ara: kent, kişi, antlaşma ya da ay. Cepheyi o söyler.',tb(['İpucu','Cephe'],[['Karabekir, Gümrü','doğu'],['Antep, Fransa','güney'],['İnönü, Sakarya','batı']],(160,120))),
 a('Örnek metin: Ordu yeni bir çizgide tutundu. Yirmi iki gün süren savaşta düşman durduruldu. Düşman bir daha ilerleyemedi.'),
 b('Adım adım bul.','22 gün → Sakarya','durduruldu → savunma','ilerleyemedi → dönüm noktası'),
 a('Sonra kökü oku: Neden mi, sonuç mu soruluyor? “Bunun üzerine, böylece” sözlerinden **sonrası** sonuçtur.'),
 a('Şıkta “tamamı, yalnızca, hiçbir” gibi sözler varsa iki kez denetle. Örneğin “Lozan’da **bütün** sorunlar çözüldü.” yanlıştır: Musul kaldı.')],
 Q('“Halk kendi kentini aylarca Fransızlara karşı savundu.” Bu metin hangi cepheyi anlatır?','Güney',('Doğu','Doğuda karşı taraf Ermenistan’dı.'),('Batı','Batıda karşı taraf Yunanistan’dı.'),'Evet: İpucu sözü “Fransızlara karşı”.'),
 [b('İpuçlarını topla.','kim savunuyor? halk','kime karşı? Fransa','ikisi birden: güney')],
 Q('“Aileler birer çift çorap verdi, köylüler kağnısıyla cephane taşıdı.” Bu hangi uygulamadır?','Tekâlif-i Milliye',('Mudanya Ateşkesi','Ateşkeste devletler masaya oturur.'),('Londra Konferansı','Konferansta görüşme yapılır, çorap toplanmaz.'),'Evet: Halk ordusuna destek oldu.')),
]

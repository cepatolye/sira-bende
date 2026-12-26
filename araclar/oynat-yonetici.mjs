// oynat-yonetici.html'in kodu: isimle giriş, kilitsiz gezinme, içerik sayımı, örnek defterler, çıkış ve öğrenci kaydının değişmediği.
globalThis.OYNAT_EK='yonetici';const {KOK,ANAH,tamam,uyu,W,D,$,$$,kur,bekle,bas,yazili,ac,tasma,doldur,eskiKayit,oynat}=await import('./oynat-ortak.mjs?3');
// Az önce gönderilen kopya denensin diye kodu tarayıcı belleğinden değil ağdan tazeler.
const goruldu=new Set(),taze=async f=>{if(goruldu.has(f))return;goruldu.add(f);const t=await(await fetch(KOK+f,{cache:'reload'})).text();if(f.endsWith('.js'))await Promise.all([...t.matchAll(/(?:from|import)\s*\(?'\.\/([\w-]+\.js)'/g)].map(m=>taze('js/'+m[1])))};await Promise.all(['index.html','stil.css','js/app.js'].map(taze));
const F=document.getElementById('f'),OGR=ANAH,KIP=OGR+'-kip',YON=OGR+'-yonetici',ogr=()=>localStorage.getItem(OGR),yon=()=>JSON.parse(localStorage.getItem(YON)),bosalt=k=>localStorage.removeItem(k),{DENEME_KELIME}=await import(KOK+'js/yonetici.js');
const baslik=()=>$('#ana h1')?.textContent||'',git=async h=>{const e=$('#ana').firstElementChild,ayni=W().location.hash==='#/'+h;if(e)e.dataset.eski=1;W().location.hash='#/'+h;if(!ayni)await bekle(()=>W().location.hash==='#/'+h&&!$('#ana [data-eski]')&&$('#ana h1')&&$('#yserit a,#yserit button'),h);await uyu(30)};// eski ekran gidene kadar bekler: bazı ekranlar içeriği sonradan getirir
const panelde=()=>bekle(()=>$('#yserit')&&baslik()==='Yönetici paneli','panel açıldı'),dis=()=>bekle(()=>D().readyState==='complete'&&!$('#yserit')&&$('#ana h1'),'öğrenci görünümü');
const kotu=new Set(),gorunur=e=>{const r=e.getBoundingClientRect();return r.width>2&&r.height>2&&!e.closest('[hidden],details:not([open])>:not(summary)')};
const bak=ne=>{if(D().documentElement.scrollWidth>W().innerWidth+1){const e=$$('#ana *').find(e=>e.getBoundingClientRect().right>W().innerWidth+1);kotu.add(`${ne}: yana taşıyor ${e?`${e.tagName}.${e.getAttribute('class')||''} ${Math.round(e.getBoundingClientRect().right)}>${W().innerWidth}`:''}`)}if($$('h1').length!==1)kotu.add(`${ne}: ${$$('h1').length} başlık`);if(/açılamadı|bulunamadı/.test(baslik()))kotu.add(ne+': '+baslik());
  $$('a,button,summary,input:not([type=checkbox]):not([type=file])').filter(e=>gorunur(e)&&!e.closest('p,li:not(.mr),td,.atla')&&!e.matches('.atla')).forEach(e=>{const r=e.getBoundingClientRect();if(r.height<43.5||r.width<43.5)kotu.add(`${ne}: küçük ${(e.textContent.trim()||e.id).slice(0,24)} ${Math.round(r.width)}x${Math.round(r.height)}`)})};
const temizMi=ne=>{for(const k of [...kotu].slice(0,30)){const li=document.createElement('li');li.className='kotu';li.textContent=k;document.getElementById('liste').append(li)}tamam(ne,!kotu.size)};
oynat(async()=>{bosalt(KIP);bosalt(YON);
  // 1. Ayarlar'dan giriş
  const ek=eskiKayit(['odak','iz','izle','sorum']);ek.ayar={...ek.ayar,tema:'koyu',yazi:1.12};kur(ek);await ac('yonetici');tamam('öğrenci panel adresini yazsa da Bugün açılır',!$('#yserit')&&/Bugün/.test(baslik()));
  await ac('ayar');doldur('#ad','Elif');await bekle(()=>JSON.parse(ogr()).ad==='Elif','ad yazıldı');tamam('başka ad yazınca ad olarak kaydoluyor',!localStorage.getItem(KIP));
  const once=ogr();doldur('#ad',' sınama  DEFTERİ ');await panelde();tamam('kelime yazılınca panel açıldı, öğrencinin adı ve kaydı aynı',ogr()===once&&!localStorage.getItem(YON).toLowerCase().includes(DENEME_KELIME.toLowerCase()));tamam('yönetici kaydının adı: Yönetici',yon().ad==='Yönetici');const gor=()=>D().documentElement.dataset.tema==='koyu'&&yon().ayar.yazi===1.12;tamam('panel öğrencinin görünüm ayarıyla açılıyor',gor());
  // 2. Bütün ekranlar, iki genişlik
  let n=0;for(const g of [340,390]){F.style.width=g+'px';await git('yonetici');bak(g+' panel');await git('yekranlar');bak(g+' ekranlar');const l=$$('#ana .mr').map(a=>a.getAttribute('href').slice(2));n=l.length;for(const h of l){await git(h);if(/^sonuc|^kitapcik|^izle/.test(h))await uyu(400);bak(g+' '+h)}}
  temizMi(`${n} ekranın hepsi iki genişlikte açıldı`);
  // 3. Dersler, konular, sorular
  const al=async f=>{const r=await fetch(KOK+'icerik/'+f);return (r.ok?r:await fetch('../icerik/'+f)).json()},K=await al('konular.json');let konu=0,soru=0;
  for(const [d,a] of Object.entries(K)){await git('yders/'+d);bak(d);tamam(`${d}: ${a.length} konu listede`,$$('#ana .mr').length===a.length);
    for(const [i,[id]] of a.entries()){await git('ykonu/'+id);await bekle(()=>$('#yl .ysoru'),id);const say=+/\((\d+)\)/.exec($('#yk .cip').textContent)[1];if($$('#yl .ysoru').length!==say)kotu.add(id+': soru sayısı tutmuyor');konu++;soru+=say;
      if(!i){await bas('[data-y=hepsi]');await bekle(()=>$$('.ysoru>div').every(e=>e.querySelector('.kagit')),id+' soruları');bak(id+' hepsi açık');const s=$$('.ysoru');if(!s.every(e=>e.querySelector('.duzsik .dogru')||/Cevap:/.test(e.textContent)))kotu.add(id+': cevap görünmüyor')}
      await git('konu/'+id);if($$('#ana button[disabled]').length)kotu.add(id+': kilitli düğme var')}}
  temizMi(`${konu} konu kilitsiz, ${soru} soru cevap ve çözümüyle açılıyor`);
  await git('yanlat/uslu');await bas('#yh');await bekle(()=>$$('.yparca>div').every(e=>e.innerHTML),'anlatım parçaları');bak('anlatım');temizMi(`anlatımın ${$$('.yparca').length} parçası alt alta okunuyor`);
  // 4. Adımlar baştan açılır
  const AD=['yoklama','hap','kagit','b1','b2','b3','hata','soy','b4','kanit7','kanit21'];for(const a of AD){await git('ykonu/kalitim');$('#ana details').open=true;await bas(`[data-e="yAdim:kalitim:${a}"]`);await bekle(()=>W().location.hash==='#/calis'&&$('#ana h1'),a);if($('.yaziliyor'))await uyu(2600);bak('adım '+a)}temizMi(`${AD.length} adım sıra beklemeden açılıyor`);
  await bas('#yserit a');await bekle(()=>W().location.hash==='#/ykonu/kalitim'&&$('#yl .ysoru'),'panele dönüş');tamam('“Panele dön” kaldığın konuya getiriyor');
  // 5. Tek soruyu öğrenci gibi çözmek
  await bas('.ysoru summary');await bas(yazili('Soruyu öğrenci gibi çöz'));await bekle(()=>$('#bilme'),'soru');await bas('#bilme');await bas('#dev');await bekle(()=>W().location.hash==='#/ykonu/kalitim'&&$('#yl .ysoru'),'soruya dönüş');tamam('soru öğrenci gibi çözülüp listeye dönülüyor');
  await bas('.ysoru summary');await bas('[data-y=izle]');await bekle(()=>$('.ycoz .yaziliyor'),'çözüm yazılıyor');tamam('çözüm öğrencideki gibi yazılıyor');
  // 6. Denemeler
  for(const id of (await al('sinav-yapisi.json')).denemeler){await git('ydeneme/'+id);let t=0;for(const b of $$('#yd button')){b.click();await uyu(30);t+=$$('.ysoru').length;await bas('[data-y=hepsi]');await bekle(()=>$$('.ysoru>div').every(e=>e.querySelector('.kagit')),id);bak(`${id} ${b.dataset.d}`)}temizMi(`${id}: ${t} soru çözümüyle`);tamam(id+' tam',t===90)}
  // 7. Arama
  await git('yara/uslu-h01');await bekle(()=>$('.ysoru'),'arama');tamam('kimlikle arama tek soru buluyor',$$('.ysoru').length===1&&$('.ysoru').open);await git('yara/'+encodeURIComponent('Çanakkale'));await bekle(()=>/sonuç/.test($('#ys').textContent),'kelime');tamam('kelimeyle arama: '+$('#ys').textContent.trim(),$$('.ysoru').length>1);bak('arama');
  // 8. Örnek öğrenciler
  for(const [d,h] of [['ilk','bugun'],['takildi','bugun'],['acilis','hos'],['dolu','bugun']]){await git('yonetici');await bas(`[data-e="yDefter:${d}"]`);await bekle(()=>W().location.hash==='#/'+h&&$('#ana h1')&&baslik()!=='Yönetici paneli',d);bak('defter '+d);if(d==='takildi'){tamam('sınavı geçemeyen örnekte uyarı var',/sınavını geç/.test($('#ana').textContent));await git('konu/kalitim');if($$('#ana button[disabled]').length||/Önce sınavı geç/.test($('#ana').textContent))kotu.add('takılan öğrencide konu kilitli')}}temizMi('dört örnek öğrenci açılıyor, hiçbirinde konu kilitlenmiyor');
  tamam('örnek öğrenci seçince görünüm ayarı değişmiyor',gor());
  // 9. Ayarlar, silme, çıkış
  await git('ayar');tamam('yönetici ayarında ad kutusu yok',!$('#ad'));await bas('[data-e=sil1]');await bas('[data-e=sil2]');await uyu(300);tamam('yöneticide “sil” öğrencinin kaydına dokunmuyor',ogr()===once);
  await git('tuzak');await git('yonetici');await bas('[data-e=yCik]');await dis();tamam('çıkınca öğrenci kaydı harfi harfine aynı',ogr()===once&&!localStorage.getItem(KIP));tamam('öğrencinin adı yerinde',/Elif/.test(baslik()));tasma('bugün');
  // 10. İlk açılışta isimle giriş: öğrenci kaydı oluşmaz
  F.src='about:blank';await uyu(100);bosalt(OGR);await ac('bugun');doldur('#ad',DENEME_KELIME.toUpperCase());$('#hi').click();await panelde();tamam('ilk açılışta da isimle giriliyor');await bas('[data-e=yCik]');await dis();tamam('çıkınca ilk açılış geri geldi, öğrenci kaydı oluşmadı',!ogr()&&baslik()==='Sırada sen varsın');bosalt(YON)});

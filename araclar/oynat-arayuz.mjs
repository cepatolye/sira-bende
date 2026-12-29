// oynat-arayuz.html'in kodu: her ekranı dar ve olağan telefonda açar, sonra odak sayacı, iki tur, haftalık görsel ve raporu dener.
import {KOK,tamam,uyu,W,D,$,$$,kayit,kur,bekle,bas,yazili,ac,tasma,doldur,eskiKayit,eskiAyni,oynat} from './oynat-ortak.mjs?2';
const F=document.getElementById('f'),git=async(h,ne)=>{W().location.hash='#/'+h;await uyu(60);await bekle(()=>$('#ana h1')&&W().location.hash==='#/'+h,ne||h);await uyu(60)};
const EKRAN='bugun,konular,konu/uslu,konu/karekoklu,konu/tourism,hamle,hamle/uslu,hamle/mantik,video/basinc,dersler,denemeler,tam/deneme-01,optik/deneme-01,deneme,plan,defter,tuzak,kaliplar,kalip/uslu,hap,gorusme,onceki,sorular,soruekle,soruyaz,odak,yol,yol/hayat,yol/insanlar,yol/liseler,yol/sorular,yol/sinavgunu,hedef,ayar,veli,rapor,dusunce,zor'.split(',');
// Dokunulan her şey en az 44 piksel mi? Cümle içindeki bağlantılar ölçüye girmez.
const gorunur=e=>{const r=e.getBoundingClientRect(),s=W().getComputedStyle(e);return r.width>2&&r.height>2&&s.visibility!=='hidden'&&!e.closest('[hidden],details:not([open])>:not(summary)')};
const kucuk=()=>$$('a,button,summary,input,select,textarea').filter(e=>gorunur(e)&&!e.closest('p,li:not(.mr),td,.atla')&&!e.matches('.atla,input[type=checkbox],input[type=radio],input[type=file]')).filter(e=>e.getBoundingClientRect().height<43.5||e.getBoundingClientRect().width<43.5).map(e=>`${(e.textContent.trim()||e.getAttribute('aria-label')||e.id).slice(0,24)} ${Math.round(e.getBoundingClientRect().width)}x${Math.round(e.getBoundingClientRect().height)}`);
const adsiz=()=>$$('a,button,input:not([type=hidden]),select,textarea,[role=img]').filter(e=>gorunur(e)&&!(e.textContent.trim()||e.getAttribute('aria-label')||e.getAttribute('aria-labelledby')||e.labels?.length||e.closest('label')||e.title));
oynat(async()=>{
  const eski=eskiKayit(['odak','iz','izle','sorum']);delete eski.ayar.turGizli;
  const kotu=[];
  for(const g of [340,390]){F.style.width=g+'px';kur(eski);await ac('bugun');
    for(const h of EKRAN){await git(h);
      if(D().documentElement.scrollWidth>W().innerWidth+1)kotu.push(`${g} ${h}: yana taşıyor`);
      kucuk().forEach(x=>kotu.push(`${g} ${h}: küçük ${x}`));if(adsiz().length)kotu.push(`${g} ${h}: adsız öge ${adsiz()[0].outerHTML.slice(0,80)}`);
      if($$('h1').length!==1)kotu.push(`${g} ${h}: ${$$('h1').length} başlık`);
      const nav=$$('nav a').filter(gorunur).length,ust=$('.geridon,.kapat');if(nav!==5&&!ust)kotu.push(`${g} ${h}: çıkış yok`);if(!['bugun','konular','denemeler','defter','yol'].includes(h)&&!ust)kotu.push(`${g} ${h}: geri yok`)}}
  [...new Set(kotu)].slice(0,40).forEach(k=>{const li=document.createElement('li');li.className='kotu';li.textContent=k;document.getElementById('liste').append(li)});
  tamam(`${EKRAN.length} ekran, iki genişlik: taşma yok, düğmeler en az 44 piksel, her ögenin adı ve her ekranın geri yolu var`,!kotu.length);
  tamam('eski kayıt gezinmeden sonra yerinde',eskiAyni(kayit(),eski));
  // İlk soruya kaç dokunuş?
  kur(eski);await ac('video/basinc');const vk=$('#vk'),once=!$('#vk video');$('#vac').click();await bekle(()=>$('#vk video')?.currentTime>.5,'video oynadı');tamam('kısa video: dokunmadan inmiyor, dokununca oynuyor',once&&$('#vk video').videoHeight===1280);
  kur({...eski,tuzak:[]});await ac('bugun');let n=0;while(!$('.kokcumle')&&n<5){const b=$('#ana .dg');b.click();n++;await uyu(500)}tamam(`Bugün ekranından ilk soruya ${n} dokunuş`,n<=2);
  kur({...eski,dakika:40,konu:{...eski.konu,dna:{asama:'bekle7',adim:9,sorular:{},ilk:{d:2,n:5,t:1},yedi:null,yirmibir:null,tarih:1,sonra:1}}});await ac('bugun');const sr=$('[data-e^=isBasla]'),sa=sr?.querySelector('b').textContent;sr?.click();await bekle(()=>!$('.sahne'),'“Sonra” satırı');tamam(`“Sonra” satırına dokununca o iş açılıyor: ${sa}`,!!sr&&$('#ana').textContent.length>40);
  // Geri yolu
  await ac('konu/uslu');await bas('.geridon');await bekle(()=>W().location.hash==='#/konular','geri');tamam('konudan geri: Konular');
  // Odak
  kur(eski);await ac('odak');await bas(yazili('25 dakikayı başlat'));await bekle(()=>$('#os'),'sayaç');tamam('odak sayacı işliyor: '+$('#os').textContent,/^2[45]:\d\d$/.test($('#os').textContent));
  await ac('bugun');tamam('Bugün ekranında kalan süre yazıyor',/Odak sayacın işliyor/.test($('#ana').textContent));
  let k=kayit();k.odak.bas-=26*6e4;kur(k);await ac('odak');tamam('süre dolunca 25 dakika yazıldı',/25 dakika tamam/.test($('h1').textContent)&&/Bu hafta 25 dakika/.test($('#ana').textContent));
  await bas(yazili('5 dakika mola'));await bekle(()=>/Mola/.test($('h1').textContent)&&$('#os'),'mola');await bas(yazili('Molayı bitir'));await bekle(()=>/Mola bitti/.test($('h1').textContent),'mola bitti');tamam('mola süreye yazılmıyor',Object.values(kayit().odak.gun).reduce((a,b)=>a+b,0)===25);
  // Haftalık görsel: 25 dakika da görünür
  await ac('gorusme');doldur('#h1','Her gün oturdum');doldur('#h3','Üslü ifadeler');await bas('#hk');await bas('#hgo');await bekle(()=>$('#hgk canvas.onizle')?.width>300,'görsel');tamam(`haftalık görsel çıktı: ${$('#hgk canvas').width}x${$('#hgk canvas').height}, göndermeden önce gösteriliyor`,$('#hgg')&&$('#hgk canvas').getBoundingClientRect().width>200);
  // Rapor
  await ac('rapor');let m=$('#ana .kutu').textContent;tamam('raporda ad, not ve net yok',!/Eski|Lise|\bnet\b/i.test(m)&&/Takıldığı konular/.test(m));tasma('rapor');
  // İki tur taktiği, sonra ders denemesi
  await ac('denemeler');const al=yazili('Denemeyi başlat');await bekle(al,'başlat');await bas(al);await bekle(()=>$('#tk'),'taktik');tamam('denemeden önce iki tur anlatılıyor',/İki turda çöz/.test($('h1').textContent)&&!kayit().denemeYarim);await bas('#tg');await bas('#tk');
  await bekle(()=>$('.kokcumle')&&kayit().denemeYarim,'ilk soru');const N=kayit().denemeYarim.ot[0].q.length;
  for(let i=0;i<N;i++){await bekle(()=>$('.kokcumle')&&$$('.sik').length&&kayit().denemeYarim.i===i,`${i+1}. soru`);if(i===1||i===3){await bas('#im')}else await bas(`.sik[data-i="${i%3}"]>button`);await uyu(i===N-1?1300:15);await bas('#snr')}
  await bekle(()=>$('#bit'),'son kontrol');k=kayit();tamam('ilk tur yazıldı, iki soru sona kaldı',k.denemeYarim.ot[0].t1?.kalan?.length===2);
  // Süreyi ileri al: ilk tur bir dakika sürmüş, dönüşler yazılsın diye soruya geri dön
  await bas('#don');await uyu(80);await bas('[data-e="dIzgara"]');await bas('[data-g="1"]');await bekle(()=>kayit().denemeYarim.i===1&&$('.kokcumle'),'2. soruya dönüş');await bas('.sik[data-i="0"]>button');await uyu(30);
  await bas('[data-e="dIzgara"]');await bas('#kon');await bas('#bit');await bas('#evet');
  await bekle(()=>/^#\/sonuc\//.test(W().location.hash)&&$('.sonuctablo'),'sonuç');m=$('#ana').textContent;tamam('sonuçta iki tur yazıyor: '+$('.turson').textContent.trim(),/2 soruyu sona bıraktın/.test(m)&&/1 tanesine döndün/.test(m));
  tamam('“bir daha gösterme” tutuldu',kayit().ayar.turGizli===true);tamam('eski kayıt en sonda da yerinde',eskiAyni({...kayit(),hafta:kayit().hafta.filter(x=>x.iyi==='a'),deneme:kayit().deneme.filter(x=>x.ad==='Okul'),tuzak:kayit().tuzak.filter(x=>x.q==='uslu-01')},eski));
});

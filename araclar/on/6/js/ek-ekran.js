// Ek ekranlar: odak sayacı, sınava kadar plan, haftalık görsel. Kurallar ek.js'dedir.
import * as X from './ek.js';
import {simge} from './simge.js';
import {kartCiz,gorselDosya,gorselGonder,gonderYazi} from './kart.js';
export default function ekEkran(u){
  const {$,ana,K,M,Z,koy,dg,bag,yaz,simdi,DERS,kon,tarih,soyle,indir,liste}=u,D=u.D,E={},olay={};
  /* ---------- odak sayacı ---------- */
  let sayac=0;const dur=()=>{clearInterval(sayac);sayac=0};addEventListener('hashchange',dur);
  const mmss=s=>`${s/60|0}:${String(s%60).padStart(2,'0')}`;
  // Her dakika bir kare: kareli defterde dolan kutular. Sayı da yazar, yalnız renge bırakılmaz.
  const kareler=(x,n)=>`<div class="odakkare ${n<=5?'kisa':''}" role="img" aria-label="${n} dakikanın ${x} dakikası doldu">${Array.from({length:n},(_,i)=>`<i class="${i<x?'dolu':i===x?'bu':''}"></i>`).join('')}</div>`;
  const haftaYazi=()=>{const h=X.odakHafta(D(),simdi());return h?`Bu hafta <strong>${h} dakika</strong> odaklandın.`:'Bu hafta henüz odak süren yok.'};
  E.odak=()=>{dur();const x=X.odakDurum(D(),simdi());if(x?.bitti)return bitti();
    if(!x)return koy(`<h1>Odak sayacı</h1><p>Kitaptan ya da kâğıtta çalışırken kullan: 25 dakika çalış, 5 dakika mola ver.</p>${kareler(0,25)}<ol class="duz"><li>Ne çalışacağını seç, kâğıdını hazırla.</li><li>Sayacı başlat, telefonu ters çevir.</li><li>Ekran kapansa da süre işler. Bitince ses çalmaz; dönüp bak.</li></ol>${dg('25 dakikayı başlat','odakBasla:calis','tam')}<p class="soluk">${haftaYazi()}</p>`);
    const cl=x.tur==='calis';koy(`<h1>${cl?'Şimdi çalışma zamanı':'Mola'}</h1><p>${cl?'Telefonu ters çevir. Aklına başka bir şey gelirse kâğıdın kenarına yaz, sonra bakarsın.':'Kalk, su iç, uzağa bak. Telefonu bırak; gözün de dinlensin.'}</p><p class="odaksaat" id="os" role="timer"></p><div id="ok2"></div>${dg(cl?'Burada bırak':'Molayı bitir','odakBitir','iki tam')}`);
    let n=-1;const ciz=()=>{const z=X.odakDurum(D(),simdi());if(!z||!$('#os'))return dur();if(z.bitti){dur();navigator.vibrate?.([120,80,120]);return bitti()}$('#os').textContent=mmss(z.kalan);if(z.dk!==n){n=z.dk;$('#ok2').innerHTML=kareler(n,X.ODAK[z.tur])}};ciz();sayac=setInterval(ciz,1000)};
  function bitti(){const tur=D().odak.tur,dk=X.odakBitir(D(),simdi());yaz();soyle(tur==='calis'?'25 dakika doldu':'Mola bitti');
    koy(tur==='calis'?`<h1>${dk} dakika tamam</h1>${kareler(dk,25)}<p>Şimdi 5 dakika mola. Mola da çalışmanın parçası.</p><div class="sira">${dg('5 dakika mola','odakBasla:mola')}${bag('Bugüne dön','bugun','iki')}</div><p class="soluk">${haftaYazi()}</p>`:`<h1>Mola bitti</h1><p>Bir 25 dakika daha ister misin? İstemezsen bugünlük bu kadar.</p><div class="sira">${dg('25 dakikayı başlat','odakBasla:calis')}${bag('Bugüne dön','bugun','iki')}</div><p class="soluk">${haftaYazi()}</p>`)}
  document.addEventListener('visibilitychange',()=>{if(!document.hidden&&location.hash==='#/odak'&&D().odak.bas)E.odak()});
  olay.odakBasla=t=>{X.odakBasla(D(),t,simdi());yaz();E.odak()};
  olay.odakBitir=()=>{dur();const cl=D().odak.tur==='calis',dk=X.odakBitir(D(),simdi());yaz();koy(`<h1>${cl?dk?`${dk} dakika yazıldı`:'Sayaç durdu':'Mola bitti'}</h1><p>${cl?dk?'Yarım kalan süre de sayılır.':'Bir dakika dolmadan bırakınca süre yazılmaz.':'Hazırsan yeniden başlayabilirsin.'} ${haftaYazi()}</p><div class="sira">${dg('25 dakikayı başlat','odakBasla:calis')}${bag('Bugüne dön','bugun','iki')}</div>`)};
  // Bugün ekranındaki satır: sayaç işliyorsa kalan süreyi yazar.
  const odakSatir=()=>{const x=X.odakDurum(D(),simdi()),h=X.odakHafta(D(),simdi());return {h:'odak',s:'saat',ad:x?(x.bitti?'Süren doldu':x.tur==='calis'?'Odak sayacın işliyor':'Moladasın'):'Odak sayacı',alt:x?(x.bitti?'Bakmak için dokun':`${Math.ceil(x.kalan/60)} dakika kaldı`):h?`Bu hafta ${h} dakika`:'Kâğıtta çalışırken: 25 dakika, sonra mola'}};
  /* ---------- sınava kadar plan ---------- */
  const ara=x=>{const a=new Date(x.bas),b=new Date(x.son);return a.getMonth()===b.getMonth()?`${a.getDate()}-${tarih(x.son)}`:`${tarih(x.bas)} - ${tarih(x.son)}`};
  E.plan=()=>{const t=simdi(),l=X.takvim(D(),t),s=Z.sinavi(D()),g=Z.kalanGun(D(),t);if(!l.length)return koy(`<h1>Planım</h1><p>Sınav tarihi geçti. Yeni dönemin tarihi açıklanınca planın yenilenir.</p>`);
    const p=D().hedef.puan?Z.hedefPlan(D(),u.konular(),t):null,kn=l.filter(x=>x.tur==='konu'),dn=l.filter(x=>x.tur==='deneme'),sn=l.filter(x=>x.tur==='son'),coz=(u.yapi().denemeler||[]).filter(i=>!D().gorulen[i]).length;
    const hf=(x,ad,alt,c='')=>`<li class="${x.bu?'bu':''} ${c}"><span class="pt">${ara(x)}${x.bu?' · <strong>bu hafta</strong>':''}</span><b>${ad}</b>${alt?`<small>${alt}</small>`:''}</li>`;
    koy(`<h1>Planım</h1><p>${s.ad}’ye <strong>${g} gün</strong> var. Günlük işlerini uygulama sıralar; bu sayfa yolun bütününü gösterir.</p>
    ${p?`<section class="kutu yigin"><h2>Günde ${D().dakika} dakika</h2><p>${D().dakika>=p.gunluk?`${p.kalanKonu} konu duruyor. Bu tempo sınavdan önce bitirmeye yetiyor.`:p.dar?`${p.kalanKonu} konu duruyor, süre dar. Hafta sonu biraz daha ayırman gerekir.`:`${p.kalanKonu} konu duruyor. Yetişmesi için günde ${p.gunluk} dakika gerekiyor.`}</p>${bag('Hedefime bak','hedef','iki')}</section>`:`<section class="kutu yigin"><p>Hedef puan seçersen günde ne kadar çalışman gerektiğini de söyleriz.</p>${bag('Hedef puanımı seç','hedef','iki')}</section>`}
    <ol class="takvim">
    ${kn.length?`<li class="${kn[0].bu?'bu':''}"><span class="pt">${kn.length>1?`${tarih(kn[0].bas)} - ${tarih(kn.at(-1).son)}`:ara(kn[0])}${kn[0].bu?' · <strong>şimdi buradasın</strong>':''}</span><b>Konu haftaları (${kn.length} hafta)</b><small>Her gün kısa iş. Eksiğini görmek için ayda bir deneme yeter.</small></li>`:''}
    ${dn.map(x=>hf(x,x.yapildi?'Tam deneme çözüldü':'1 tam deneme',x.yapildi?'':x.bu?'Hafta sonu, sınav saatinde çöz. Sonra yanlışlarına bak.':'',x.yapildi?'ol':'')).join('')}
    ${sn.length?`<li class="${sn[0].bu?'bu':''}"><span class="pt">${tarih(sn[0].bas)} - ${tarih(sn.at(-1).son)}${sn[0].bu?' · <strong>şimdi buradasın</strong>':''}</span><b>Son hafta: yeni konu yok</b><small>Tuzak defteri, hap bilgiler, kısa turlar. Uykunu düzene koy.</small></li>`:''}
    <li class="son"><span class="pt">${tarih(+new Date(...s.tarih,12),1)}</span><b>${s.ad}</b></li></ol>
    <p class="soluk">Son 8 haftada haftada bir tam deneme var. Uygulamada çözmediğin ${coz?`${coz} deneme duruyor`:'deneme kalmadı'}; öbür haftalarda okulunun ya da elindeki kitabın denemesini çöz, sonucunu gir.</p><div class="sira">${bag('Denemelere git','denemeler')}${bag('Deneme sonucu gir','deneme','iki')}</div>`)};
  /* ---------- haftalık görsel ---------- */
  // Görüşme kâğıdı görsel olarak. Önce öğrenci görür, kendisi gönderir; net ve yanlış sayısı yazılmaz.
  async function haftaGorsel(h,el){const d=D(),t=simdi(),g=M.haftaGunleri(d,t),GK=['Pt','Sa','Ça','Pe','Cu','Ct','Pz'],n=g.filter(x=>x.is).length,soru=g.reduce((a,x)=>a+(d.gunler[x.ad]?.soru||0),0),od=X.odakHafta(d,t),cl=Object.entries(d.konu).filter(([,k])=>k.asama==='calis').map(([i])=>kon(i)?.ad).filter(Boolean),kp=Object.entries(d.konu).filter(([,k])=>k.kapanis>=M.haftaBasi(t)).map(([i])=>kon(i)?.ad);
    const p=[{tur:'baslik',metin:d.ad?`${d.ad}: haftam`:'Haftam',boy:60},{tur:'duz',metin:`${tarih(g[0].t)} - ${tarih(g[6].t)}`,renk:'#56637F',boy:34},{tur:'bosluk',boy:16},{tur:'hafta',gun:g.map((x,i)=>({ad:GK[i],is:x.is}))},{tur:'kalin',metin:[`${n} gün çalıştım`,soru?`${soru} soru çözdüm`:'',od?`${od} dakika odaklandım`:''].filter(Boolean).join(', ')+'.',boy:40}];
    if(cl.length)p.push({tur:'duz',metin:'Üzerinde çalıştığım: '+cl.slice(0,3).join(', ')+'.',boy:36});if(kp.length)p.push({tur:'duz',metin:'Kapattığım: '+kp.join(', ')+'.',boy:36,renk:'#176B4E'});p.push({tur:'bosluk',boy:16});
    for(const [a,b] of [['iyi','Bu hafta ne iyi gitti?'],['engel','Beni ne zorladı?'],['plan','Gelecek hafta planım']])if(h[a])p.push({tur:'kutu',baslik:b,metin:h[a],el:1});
    const c=await kartCiz(p),f=await gorselDosya(c,'haftam');c.className='onizle';c.setAttribute('role','img');c.setAttribute('aria-label','Haftalık görüşme kâğıdının görseli');el.innerHTML='<h3>Gidecek görsel</h3>';el.append(c);el.insertAdjacentHTML('beforeend','<button class="dg" id="hgg">Görseli gönder ya da indir</button><p id="hgs" role="status" class="soluk"></p>');$('#hgg').onclick=async()=>{$('#hgs').textContent=gonderYazi[await gorselGonder(f,indir)]};el.scrollIntoView({block:'start'})}
  return {E,olay,odakSatir,haftaGorsel}}

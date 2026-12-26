// oynat.html'in kodu. Her adım bir satır yazar; biri tutmazsa başlık "TUTMADI" olur.
import {bos,GUN} from '../js/motor.js';
const id=new URLSearchParams(location.search).get('d')||'deneme-01',ANAH='sira-bende-onizleme',OGR='sira-bende-1',F=document.getElementById('f'),U=new URLSearchParams(location.search).get('u'),KOK=U?'./'+U:'../',al=async f=>{for(const y of [KOK,'../']){const r=await fetch(`${y}icerik/${f}.json`);if(r.ok)return r.json()}throw Error('dosya yok: '+f)};
const [X,YAPI]=await Promise.all([al(id),al('sinav-yapisi')]),ders=YAPI.oturum.map(o=>o.ders.flatMap(([d])=>X.ders[d])),Q=ders.flat();
const satir=(t,c)=>{const li=document.createElement('li');li.textContent=t;li.className=c;document.getElementById('liste').append(li)};
const yaz=(t,ok=true)=>{if(!ok)throw Error(t);satir('tamam: '+t,'')},ayni=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const uyu=ms=>new Promise(r=>setTimeout(r,ms)),W=()=>F.contentWindow,D=()=>F.contentDocument,$=s=>D().querySelector(s),$$=s=>[...D().querySelectorAll(s)],kayit=()=>JSON.parse(localStorage.getItem(ANAH));
const bekle=async(f,ne)=>{for(let i=0;i<500;i++){try{const x=f();if(x)return x}catch{}await uyu(20)}throw Error('beklenen gelmedi: '+ne)};
const bas=async s=>(await bekle(()=>{const e=$(s);return e&&!e.disabled&&e},s)).click();
let konacak=null;const ac=async h=>{F.src='about:blank';await uyu(80);if(konacak){localStorage.setItem(ANAH,konacak);konacak=null}F.src=KOK+'?onizleme#/'+h;await bekle(()=>$('#ana h1'),h)};
const tasma=ne=>{if(D().documentElement.scrollWidth>W().innerWidth+1)yaz(ne+': yana taşıyor',false)};
// Eski sürümden kalma bir öğrenci kaydı: yeni alanlar (optik, sonuclar, gorulen, denemeYarim) yok.
const t=Date.now(),{optik,sonuclar,gorulen,denemeYarim,...eski}=bos();
Object.assign(eski,{basla:t-40*GUN,ad:'Eski',dakika:20,neden:'Lise',hedef:{sinav:'lgs',puan:450},hafta:[{t:t-8*GUN,iyi:'a',engel:'b',plan:'c'}],gunler:{'2026-12-01':{dk:20,soru:12}},gordum:{'x-1':2},
  konu:{uslu:{asama:'kapandi',adim:9,sorular:{},ilk:{d:4,n:5,t:1},yedi:null,yirmibir:null,tarih:t-30*GUN,sonra:0}},deneme:[{t:t-9*GUN,ad:'Okul',ders:{turkce:{d:12,y:4},matematik:{d:7,y:6}},konular:[]}]});
const kur=()=>{konacak=JSON.stringify(eski)};
const oz=k=>[k.ad,k.neden,k.hedef,k.hafta,k.konu.uslu.asama,k.konu.uslu.ilk,k.gunler['2026-12-01'],k.gordum['x-1'],k.deneme[0]],eskiAyni=k=>ayni(oz(k),oz(eski));
const sec=(q,i)=>{const z=(i*7)%20;return z<11?q.dogru:z<17?(q.dogru+1+i%3)%4:null},ogrenci=localStorage.getItem(OGR);
try{
  kur();await ac('tam/'+id);await bas('#tb');await bas('#tk');const harf=[];let g=0;
  for(const [oi,l] of ders.entries()){
    for(const [i,q] of l.entries()){
      await bekle(()=>{const y=kayit().denemeYarim;return $('.kokcumle')&&$$('.sik').length===4&&y.o===oi&&y.i===i},`${oi+1}. oturum ${i+1}. soru`);
      const ekran=$('.kokcumle').textContent.replace(/\s/g,''),kok=q.kok.replace(/[*_=!{}|^√\s]/g,'').slice(0,6);if(!ekran.includes(kok))yaz(q.id+': ekranda başka soru',false);
      if(!!q.sekil!==!!$('.sekil svg'))yaz(q.id+': şekil yok',false);if(q.sekil&&$('.sekil svg').getBoundingClientRect().height<40)yaz(q.id+': şekil küçük',false);
      tasma(q.id);if(/İpucu|Doğru cevap/.test($('#ana').textContent))yaz(q.id+': ipucu görünüyor',false);
      const s=sec(q,g++);if(s!=null){await bas(`.sik[data-i="${s}"]>button`);await bekle(()=>$('.sik.sec'),'seçim')}
      harf.push($('.sik.sec .harf')?.textContent||'');await bas('#snr')}
    await bekle(()=>$('#bit'),'son kontrol');if($$('.osatir i.dolu').length!==harf.slice(-l.length).filter(Boolean).length)yaz('son kontroldeki dolu sayısı',false);
    await bas('#bit');await bas('#evet');if(!oi)await bas('#mb')}
  await bekle(()=>/^#\/sonuc\//.test(W().location.hash)&&$('.sonuctablo'),'sonuç');const k1=kayit(),r1=k1.sonuclar[0];
  yaz(`${harf.length} soru ekranda baştan sona çözüldü: ${$('h1').textContent}`);
  const say=[0,0,0],gr=[0,0,0];Q.forEach((q,i)=>{const s=sec(q,i);say[s==null?2:s===q.dogru?0:1]++});r1.s.forEach(x=>gr[x[3]==null?2:x[4]?0:1]++);
  yaz(`doğru, yanlış, boş sayısı beklenen: ${gr.join(', ')}`,ayni(say,gr)&&r1.s.length===Q.length);
  yaz('eski kayıt ekran denemesinden sonra yerinde',eskiAyni(k1));

  kur();await ac('optik/'+id);let i=0;
  for(const o of YAPI.oturum)for(const [d,ad,n] of o.ders){await bas(`#oders [data-d="${d}"]`);await bekle(()=>$('#obas').textContent===ad&&$$('.ogsatir').length===n,ad);tasma('optik '+d);
    for(let k=0;k<n;k++,i++)if(harf[i])[...$$('.ogsatir')[k].querySelectorAll('button')].find(b=>b.textContent===harf[i]).click()}
  await ac('optik/'+id);yaz('optik taslağı yenilemeden sonra duruyor',kayit().optik[id].c.flat().filter(x=>x!=null).length===harf.filter(Boolean).length);
  await bas('#obit');await bas('#evet');await bekle(()=>/^#\/sonuc\//.test(W().location.hash)&&$('.sonuctablo'),'optik sonucu');const k2=kayit(),r2=k2.sonuclar[0];
  const sn=r=>r.s.map(x=>x.slice(0,5)),dn=k=>k.deneme.map(x=>[x.ad,x.ders,x.konular]),tz=k=>k.tuzak.map(x=>[x.q,x.konu,x.secilen]);
  yaz('kâğıttan işlenen cevaplar ekrandakiyle aynı sonucu verdi',ayni(sn(r1),sn(r2))&&ayni(dn(k1),dn(k2))&&ayni(tz(k1),tz(k2))&&ayni(k1.gordum,k2.gordum));
  const m=$('#ana').textContent;yaz('sonuçta “Kâğıttan işlendi” yazıyor, süre bölümü yok',/Kâğıttan işlendi/.test(m)&&!/Süren nereye gitti/.test(m));
  yaz('eski kayıt optikten sonra yerinde, taslak kapandı',eskiAyni(k2)&&!k2.optik[id]);

  await ac('kitapcik/'+id);await bekle(()=>/sayfa/.test($('#kbilgi').textContent)&&!$('#kyaz').disabled,'kitapçık');const s=$$('#kitap .ks');
  yaz(`kitapçık: ${s.length} sayfa, ${$$('#kitap .ksoru').length} soru, sütunlarda ${$$('#kitap .kkol').map(k=>k.children.length).join(' ')}`,$$('#kitap .ksoru').length===Q.length);
  for(const [n,p] of s.entries())for(const e of [p,...p.querySelectorAll('.kkol,.kgov')])if(e.scrollHeight>e.clientHeight+3||e.scrollWidth>e.clientWidth+3)yaz(`kitapçık ${n+1}. sayfa taşıyor (${e.className} ${e.scrollWidth}/${e.clientWidth}, ${e.scrollHeight}/${e.clientHeight})`,false);
  const kt=$('#kitap').textContent;yaz('kitapçıkta taşan sayfa, çözüm ve ipucu yok',!Q.some(q=>[...q.cozum,...q.ipucu].some(c=>kt.includes(c))));
  yaz('öğrencinin kendi kaydına dokunulmadı',localStorage.getItem(OGR)===ogrenci);document.getElementById('durum').textContent='HEPSİ TAMAM'
}catch(e){document.getElementById('durum').textContent='TUTMADI';satir('TUTMADI: '+e.message,'kotu')}

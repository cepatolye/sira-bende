// ekran.html'in kodu: istenen ekrana uygun önizleme kaydını kurar, uygulamayı çerçevelerde açar.
import {bos,GUN} from '../js/motor.js';import * as S from '../js/deneme.js';import {geciciDeneme} from './gecici-deneme.mjs';
const p=new URLSearchParams(location.search),s=p.get('s')||'denemeler',i=+(p.get('i')||0),gecen=+(p.get('gecen')||22),DK=6e4,t=Date.now();
// d=deneme-01: gerçek deneme dosyası. Eksik dersler (daha yazılmamış oturum) geçici sorularla doldurulur; yazılmış oturum gerçek sorularla açılır.
const dosya=async id=>{const g=geciciDeneme(YAPI);if(!id)return g;const x=await(await fetch(`../icerik/${id}.json`)).json();return {...x,ders:{...g.ders,...x.ders}}};
const YAPI=await(await fetch('../icerik/sinav-yapisi.json')).json(),G=await dosya(p.get('d')),Q=new Map(Object.values(G.ders).flat().map(q=>[q.id,q])),bul=id=>Q.get(id);
const doldur=(y,oran,ot=[0,1])=>ot.forEach(k=>y.ot[k].q.forEach(([id],j)=>{const z=(j*7+k*3)%20/20,d=bul(id).dogru;y.ot[k].c[j]=z<oran?d:z<oran+.25?(d+1)%4:null;y.ot[k].sn[j]=j%17===5?250:40+j*13%90;y.ot[k].im[j]=+(j%11===4)}));
const bitmis=(t0,oran)=>{const y=S.tamKur(G,YAPI,false,t0);doldur(y,oran);S.oturumBitir(y,t0+66*DK);S.oturumBasla(y,t0+80*DK);S.ilerlet(y,t0+400*DK);return S.sonucYap(y,bul)};
const d={...bos(),basla:t-20*GUN,ad:'Deneme',dakika:20};d.hedef.puan=450;d.ayar.tema=p.get('tema')||'acik';d.ayar.yazi=+(p.get('yazi')||1);
const dis=(gun,ad,l)=>({t:t-gun*GUN,ad,konular:[],ders:Object.fromEntries(['turkce','matematik','fen','inkilap','din','ingilizce'].map((k,n)=>[k,{d:l[n][0],y:l[n][1]}]))});
d.deneme.push(dis(30,'Okul denemesi',[[9,6],[4,7],[8,6],[5,3],[7,2],[4,4]]),dis(16,'Kurs denemesi',[[11,6],[6,6],[9,6],[6,3],[8,1],[4,5]]));
let hash=s,tikla=[];
if(['soru','izgara','kontrol','cikis'].includes(s)){const bas=t-gecen*DK,y=S.tamKur(G,YAPI,false,bas);if(p.get('o')==='1'){S.oturumBitir(y,bas+1);S.oturumBasla(y,bas)}doldur(y,.5,[y.o]);y.i=i;d.denemeYarim=y;hash='sinav';tikla={izgara:['[data-e=dIzgara]'],kontrol:['[data-e=dIzgara]','#kon'],cikis:['[data-e=dCik]']}[s]||[]}
else if(s==='mola'||s==='bugun'){const y=S.tamKur(G,YAPI,false,t-60*DK);doldur(y,.5,[0]);S.oturumBitir(y,t-DK);d.denemeYarim=y;hash=s==='mola'?'sinav':'bugun'}
else if(s==='sonuc'||s==='defter'){const r=S.sonucKaydet(d,bitmis(t-180*DK,+(p.get('oran')||.55)));for(const x of S.yanlislar(r))d.tuzak.push({q:x.id,konu:x.konu,t,sonra:t+GUN,kez:1,ok:0,bitti:0,secilen:null,sebep:''});if(s==='sonuc')hash='sonuc/'+r.t}
else if(s==='tam'||s==='kitapcik')hash=s+'/'+G.id;
else if(s==='optik'){const f=S.optikKur(G,YAPI,t);f.c[0]=f.c[0].map((_,j)=>j%9===4?null:j%4);if(p.get('o')==='1')f.c[1]=f.c[1].map((_,j)=>j%4);d.optik[G.id]=f;hash='optik/'+G.id;if(p.get('ders'))tikla=[`#oders [data-d=${p.get('ders')}]`];if(p.get('sor'))tikla.push(p.get('ders')==='fen'?'#ola':'#obit')}
localStorage.setItem('sira-bende-onizleme',JSON.stringify(d));
const bekle=ms=>new Promise(r=>setTimeout(r,ms));
await bekle(+(p.get('gec')||0)); // gec=6000: çerçeveyi geç açar (uzun sayfada önce boş görüntü almak için)
for(const w of (p.get('w')||'360,414').split(',')){const f=document.createElement('iframe');f.style.width=w+'px';f.style.height=(p.get('h')||800)+'px';f.title=w;f.src='../?onizleme#/'+hash;document.body.append(f);
  f.onload=async()=>{for(const k of tikla)for(let n=0;n<60;n++){await bekle(100);const e=f.contentDocument.querySelector(k);if(e){e.click();break}}if(s==='kitapcik')for(let n=0;n<150;n++){await bekle(100);const e=f.contentDocument.querySelector('#kyaz');if(e&&!e.disabled)break}
    if(p.get('yan'))f.setAttribute('aria-hidden','true');if(p.get('baski'))for(const c of [...f.contentDocument.styleSheets])for(const r of [...c.cssRules])if(r.media?.mediaText==='print')for(const x of r.cssRules)c.insertRule(x.cssText,c.cssRules.length);
    if(p.get('yan'))f.contentDocument.styleSheets[0].insertRule(`.kitap{display:flex!important;flex-flow:row wrap!important;gap:24px!important;width:auto!important;zoom:${+p.get('yan')}!important}`,f.contentDocument.styleSheets[0].cssRules.length);
    const y=+(p.get('y')||0);if(y){await bekle(900);f.contentWindow.scrollTo(0,y)}}}

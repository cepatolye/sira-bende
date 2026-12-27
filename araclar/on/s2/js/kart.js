// Paylaşılacak görseller: soru kartı, kendi sorun, haftalık özet. Tuvale çizilir, telefonun paylaş menüsüne verilir.
const G=1080,PAY=64,R={kagit:'#F7FAFD',kare:'#DDE8F3',yazi:'#1B2547',soluk:'#56637F',mavi:'#2F5FC4',kenar:'#E0606F',fosfor:'#FFE45C',cizgi:'#C6D3E3',yesil:'#176B4E',yesilac:'#DDF2E8',beyaz:'#fff'};
export const RENK=R;
const YAZI={bas:(n)=>`700 ${n}px Gabarito,sans-serif`,duz:(n)=>`400 ${n}px Atkinson,sans-serif`,kalin:(n)=>`700 ${n}px Atkinson,sans-serif`,el:(n)=>`400 ${n}px Kalem,cursive`};
// Metni genişliğe göre satırlara böler; sığmayan uzun sözcüğü harfinden böler.
export function satirla(olc,metin,en){const o=[];for(const par of String(metin).split('\n')){let s='';for(let w of par.split(/\s+/).filter(Boolean)){while(olc(w)>en){let n=w.length;while(n>1&&olc(w.slice(0,n))>en)n--;if(s){o.push(s);s=''}o.push(w.slice(0,n));w=w.slice(n)}const y=s?s+' '+w:w;if(olc(y)>en){o.push(s);s=w}else s=y}o.push(s)}return o}
// parca: [{tur:'baslik'|'duz'|'el'|'kalin'|'resim'|'sik'|'kutu'|'bosluk', ...}]
export async function kartCiz(parca,{alt='Sıra Bende'}={}){
  await Promise.all(['700 40px Gabarito','400 40px Atkinson','700 40px Atkinson','400 40px Kalem'].map(f=>document.fonts?.load(f,'ığüşöçİa').catch(()=>{})));
  const c=document.createElement('canvas'),x=c.getContext('2d'),en=G-2*PAY,is=[];let y=PAY;
  const yazi=(font,renk,metin,boy,ara,g=en,sol=PAY)=>{x.font=font;const l=satirla(s=>x.measureText(s).width,metin,g),bas=y;l.forEach((s,i)=>is.push(()=>{x.font=font;x.fillStyle=renk;x.fillText(s,sol,bas+boy+i*ara)}));y+=l.length*ara+(boy>ara?boy-ara:0)};
  for(const p of parca){
    if(p.tur==='bosluk')y+=p.boy||24;
    else if(p.tur==='baslik'){yazi(YAZI.bas(p.boy||54),p.renk||R.yazi,p.metin,p.boy||54,(p.boy||54)*1.18);y+=18}
    else if(p.tur==='duz'||p.tur==='kalin'){yazi(YAZI[p.tur](p.boy||38),p.renk||R.yazi,p.metin,p.boy||38,(p.boy||38)*1.42);y+=14}
    else if(p.tur==='el'){yazi(YAZI.el(p.boy||48),p.renk||R.mavi,p.metin,p.boy||48,(p.boy||48)*1.28);y+=14}
    else if(p.tur==='resim'){const o=Math.min(en/p.resim.width,1500/p.resim.height),g=p.resim.width*o,h=p.resim.height*o,b=y,sol=PAY+(en-g)/2;is.push(()=>{x.drawImage(p.resim,sol,b,g,h);x.strokeStyle=R.cizgi;x.lineWidth=3;x.strokeRect(sol,b,g,h)});y+=h+26}
    else if(p.tur==='sik'){const bas=y,renk=p.dogru?R.yesil:R.yazi;y+=14;x.font=YAZI.duz(38);const once=y;yazi(YAZI.duz(38),renk,p.metin,38,54,en-110,PAY+92);if(p.alt)yazi(YAZI.duz(30),R.soluk,p.alt,30,42,en-110,PAY+92);y+=18;const son=y;is.unshift(()=>{x.fillStyle=p.dogru?R.yesilac:R.beyaz;x.strokeStyle=p.dogru?R.yesil:R.cizgi;x.lineWidth=3;x.beginPath();x.roundRect(PAY,bas,en,son-bas,14);x.fill();x.stroke()});is.push(()=>{x.font=YAZI.bas(40);x.fillStyle=renk;x.fillText(p.harf,PAY+34,once+39)});y+=14}
    else if(p.tur==='kutu'){const bas=y;y+=22;if(p.baslik)yazi(YAZI.bas(34),R.soluk,p.baslik,34,46,en-56,PAY+28);yazi(p.el?YAZI.el(46):YAZI.duz(36),p.el?R.mavi:R.yazi,p.metin,p.el?46:36,p.el?58:52,en-56,PAY+28);y+=22;const son=y;is.unshift(()=>{x.fillStyle=R.beyaz;x.fillRect(PAY,bas,en,son-bas);x.fillStyle=R.fosfor;x.fillRect(PAY,bas,10,son-bas)});y+=20}
    else if(p.tur==='hafta'){const b=y,w=(en-6*14)/7;is.push(()=>p.gun.forEach((g,i)=>{const s=PAY+i*(w+14);x.fillStyle=R.beyaz;x.strokeStyle=R.cizgi;x.lineWidth=3;x.fillRect(s,b,w,70);x.strokeRect(s,b,w,70);if(g.is){x.fillStyle=R.fosfor;x.fillRect(s+9,b+9,w-18,52);x.strokeStyle=R.yazi;x.lineWidth=6;x.beginPath();x.moveTo(s+w/2-18,b+36);x.lineTo(s+w/2-5,b+49);x.lineTo(s+w/2+20,b+21);x.stroke()}x.font=YAZI.duz(28);x.fillStyle=R.soluk;x.textAlign='center';x.fillText(g.ad,s+w/2,b+106);x.textAlign='left'}));y+=140}}
  y+=20;const altY=y;y+=70;c.width=G;c.height=Math.ceil(y);
  x.fillStyle=R.kagit;x.fillRect(0,0,G,y);x.strokeStyle=R.kare;x.lineWidth=2;for(let i=0;i<=G;i+=48){x.beginPath();x.moveTo(i,0);x.lineTo(i,y);x.stroke()}for(let i=0;i<=y;i+=48){x.beginPath();x.moveTo(0,i);x.lineTo(G,i);x.stroke()}
  x.textBaseline='alphabetic';is.forEach(f=>f());x.font=YAZI.bas(30);x.fillStyle=R.soluk;x.fillText(alt,PAY,altY+36);return c}
// Dosya, düğmeye basılmadan önce hazırlanır: paylaş menüsü dokunuştan hemen sonra açılmak ister.
export const gorselDosya=(c,ad)=>new Promise((r,k)=>c.toBlob(b=>b?r(new File([b],ad+'.png',{type:'image/png'})):k(new Error('görsel olmadı')),'image/png'));
// Paylaş menüsü dosya alıyorsa oraya, almıyorsa telefona indirir. Dönüş: 'gitti' | 'indi' | 'vazgecti'
export async function gorselGonder(f,indir){if(navigator.canShare?.({files:[f]}))try{await navigator.share({files:[f]});return 'gitti'}catch(e){if(e?.name==='AbortError')return 'vazgecti'}
  indir(f.name,f.type,f);return 'indi'}
export const gonderYazi={gitti:'Gönderdin.',indi:'Görsel telefonuna indi. Mesaja oradan ekleyebilirsin.',vazgecti:''};

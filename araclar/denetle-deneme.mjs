// Deneme dosyası denetimi (icerik/deneme-NN.json). denetle.mjs çağırır; test.mjs bozuk örneklerle dener.
import {kelime,svgHata,kontrolHata,benzerler} from './ortak.mjs';
import {PLAN} from './plan.mjs';export {PLAN};
const TIP=new Set(['onculu','olumsuz']);
// Dönüş: {hata:[], uyari:[]}. yayinda: öğrenciye açık dosya; eksik ders kabul edilmez. havuz: karşılaştırılacak öbür sorular.
export function denemeDenet(D,yapi,konular,{yayinda=false,havuz=[]}={}){const hata=[],uyari=[],ds=yapi.oturum.flatMap(o=>o.ders),dersAdi=new Set(ds.map(x=>x[0])),tum=[];
  if(!/^deneme-\d\d$/.test(D?.id||''))hata.push('id deneme-NN olmalı');if(!D?.ad)hata.push('ad yok');
  for(const d of Object.keys(D.ders||{}))if(!dersAdi.has(d))hata.push('bilinmeyen ders '+d);
  const sira=Object.keys(D.ders||{}).filter(d=>dersAdi.has(d)),bek=ds.map(x=>x[0]).filter(d=>sira.includes(d));if(sira.join()!==bek.join())hata.push('ders sırası: '+sira.join(', '));
  for(const [d,,n] of ds){const L=D.ders?.[d];if(!L){if(yayinda)hata.push(d+': ders eksik');continue}
    if(L.length!==n)(yayinda||L.length>n?hata:uyari).push(`${d}: ${L.length} soru, ${n} olmalı`);
    const yer=[0,0,0,0];let art=0;
    L.forEach((s,i)=>{const Q=m=>hata.push(`${s.id||d+' '+(i+1)}: ${m}`);tum.push(s);
      if(s.id!==`${D.id}-${d}-${String(i+1).padStart(2,'0')}`)Q('id sırası');if(s.rol)Q('rol yazılmaz');
      if(!konular.some(k=>k.id===s.konu&&k.ders===d))Q('konu bu derste yok: '+s.konu);if(![3,4].includes(s.basamak))Q('basamak 3-4');
      for(const t of s.tip||[])if(!TIP.has(t))Q('bilinmeyen tip '+t);
      if(!s.kok?.trim())Q('kok boş');if(s.metin!==undefined&&!s.metin.trim())Q('metin boş');if(s.ipucu?.length!==2||s.ipucu.some(x=>!x))Q('2 ipucu');if(!(s.cozum?.length>=1&&s.cozum.length<=6)||s.cozum.some(x=>!x?.trim()))Q('çözüm eksik');if(!(s.sure>=20&&s.sure<=240))Q('sure');
      if(s.sik?.length!==4||s.sik.some(x=>typeof x!=='string'||!x.trim())||new Set(s.sik.map(x=>x.trim())).size!==4)Q('4 farklı şık');if(s.sik?.some(x=>/^(hepsi|hiçbiri)/i.test(x)))Q('hepsi/hiçbiri');
      if(!Number.isInteger(s.dogru)||s.dogru<0||s.dogru>3)Q('tek doğru yok');else{yer[s.dogru]++;art=i&&L[i-1].dogru===s.dogru?art+1:1;if(art>2)Q('aynı harf art arda 3. kez doğru');if(s.tuzak?.length!==4||s.tuzak[s.dogru]!==null||s.tuzak.some((t,j)=>j!==s.dogru&&!t))Q('tuzak')}
      if(s.sekil)svgHata(s.sekil).forEach(m=>Q('şekil: '+m));if(s.sikSekil){if(s.sikSekil.length!==4)Q('sikSekil 4');s.sikSekil.forEach(x=>svgHata(x).forEach(m=>Q('şık şekli: '+m)))}
      const yazi=[s.metin,s.kok,...(s.sik||[]),...(s.tuzak||[]),...(s.ipucu||[]),...(s.cozum||[])].filter(x=>typeof x==='string');
      for(const y of yazi){if(/<[a-zA-Z\/]|\\frac|\\sqrt|\$/.test(y))Q('HTML/LaTeX var');for(const t of ['__','**','==','!!'])if(y.split(t).length%2===0)Q(`işaret çifti kapanmamış ${t}`);if((y.match(/\{/g)||[]).length!==(y.match(/\}/g)||[]).length)Q('süslü parantez dengesiz')}
      if(yazi.some(x=>/\b[ABCD] şıkkı|yukarıdaki şık/.test(x)))Q('şık harfi');
      if(d==='matematik')kontrolHata(s).forEach(Q);else if(s.kontrol)kontrolHata(s).forEach(Q)});
    if(L.length===n){const az=Math.floor(n/4)-1,cok=Math.ceil(n/4)+1;if(yer.some(x=>x<az||x>cok))hata.push(`${d}: harfler dengesiz ${yer}`);
      const p=PLAN[d],say=t=>L.filter(s=>s.tip?.includes(t)).length,sk=L.filter(s=>s.sekil||s.sikSekil).length,kl=Math.round(L.reduce((a,s)=>a+kelime(s.metin)+kelime(s.kok)+s.sik.reduce((b,x)=>b+kelime(x),0),0)/n);
      if(Math.abs(sk-p.sekil)>2)uyari.push(`${d}: ${sk} şekilli soru, planda ${p.sekil}`);for(const t of TIP)if(Math.abs(say(t)-p[t])>1)uyari.push(`${d}: ${say(t)} ${t} soru, planda ${p[t]}`);uyari.push(`${d}: soru başına ${kl} kelime`)}}
  if(new Set(tum.map(s=>s.id)).size!==tum.length)hata.push('id tekrar');
  for(const [a,b,o] of benzerler(tum,[...tum,...havuz],.35))if(!(tum.some(s=>s.id===b)&&a>b))hata.push(`${a} ile ${b} çok benziyor (${o})`);
  return {hata,uyari}}

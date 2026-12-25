// ders-bak.html'in kodu.
const p=new URLSearchParams(location.search),KOK=p.get('u')?'./'+p.get('u'):'../',css=document.createElement('link');css.rel='stylesheet';css.href=KOK+'stil.css';document.head.append(css);await new Promise(r=>css.onload=r);document.documentElement.dataset.tema=p.get('tema')||'acik';
const {tuvalKur}=await import(KOK+'js/ders-ekran.js');await Promise.all(['24px Kalem','18px Atkinson','600 18px Atkinson'].map(f=>document.fonts.load(f,'ığüşöç√İa')));
const al=async f=>{for(const y of [KOK,'../']){const r=await fetch(`${y}icerik/${f}.json`);if(r.ok)return r.json()}},K=document.getElementById('k'),sorun=[],uyu=ms=>new Promise(r=>setTimeout(r,ms));let n=0;
const kes=(a,b)=>Math.max(0,Math.min(a[0]+a[2],b[0]+b[2])-Math.max(a[0],b[0]))*Math.max(0,Math.min(a[1]+a[3],b[1]+b[3])-Math.max(a[1],b[1]));
for(const id of p.get('d').split(',')){const L=await al('ders-'+id);
  for(const [i,s] of L.sahne.entries())for(const ad of ['adim','yine']){if(!s[ad])continue;let T=null,ilk=0;
    const yeni=j=>{const e=document.createElement('div');e.innerHTML=`<p>${id} ${i+1}. sahne ${ad==='yine'?'yine ':''}${j+1}. adımdan</p><div></div>`;K.append(e);T=tuvalKur(e.lastChild,L.boy);ilk=j;n++};yeni(0);
    const bak=j=>{const l=T.kutular().filter(x=>x.op>.5),y=l.filter(x=>x.tur==='yaz'),B=L.boy||230,Y=`${id} ${i+1}/${ad} ${j+1}`;for(const x of y){if(x.kutu[0]<-1||x.kutu[0]+x.kutu[2]>321||x.kutu[1]<-2||x.kutu[1]+x.kutu[3]>B+3)sorun.push(`${Y}: ${x.k} taşıyor (${x.kutu.map(Math.round)})`);for(const z of y)if(z.k<x.k){const a=kes(x.kutu,z.kutu),en=Math.min(x.kutu[2]*x.kutu[3],z.kutu[2]*z.kutu[3]);if(a>en*.12)sorun.push(`${Y}: ${z.k} ile ${x.k} üst üste`)}}};
    s[ad].forEach((a,j)=>{for(const is of a.yap||[]){if(is[0]==='temizle'){yeni(j);continue}T.yap(is,0,1,false)}bak(j)})}}
await uyu(300);document.getElementById('s').innerHTML=[...new Set(sorun.map(x=>x.replace(/ \d+: /,': ')))].map(x=>`<div>${x}</div>`).join('');document.getElementById('d').textContent=`${n} tuval, ${sorun.length} uyarı`;

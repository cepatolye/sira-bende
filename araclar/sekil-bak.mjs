// sekil-bak.html'in kodu.
const p=new URLSearchParams(location.search),U=p.get('u')?'./'+p.get('u'):'../',css=document.createElement('link');css.rel='stylesheet';css.href=U+'stil.css';document.head.prepend(css);await new Promise(r=>css.onload=r);
document.documentElement.dataset.tema=p.get('tema')||'acik';if(p.get('gri'))document.getElementById('k').style.filter='grayscale(1)';
const al=async()=>{for(const y of [U,'../']){const r=await fetch(`${y}icerik/${p.get('d')}.json`);if(r.ok)return r.json()}},D=await al(),K=document.getElementById('k'),sorun=[];let n=0;
for(const [d,l] of Object.entries(D.ders))if(!p.get('ders')||p.get('ders').split(',').includes(d))for(const q of l){if(!q.sekil&&!q.sikSekil)continue;n++;const e=document.createElement('div');e.innerHTML=`<p>${d} ${q.id.slice(-2)}</p>${q.sekil||''}${q.sikSekil?`<div class="ss">${q.sikSekil.join('')}</div>`:''}`;K.append(e)}
await document.fonts.ready;await new Promise(r=>setTimeout(r,400));
// Kenardan taşan ve üst üste binen yazılar
for(const s of K.querySelectorAll('svg')){const ad=s.closest('#k>div').firstChild.textContent,V=s.viewBox.baseVal,y=[...s.querySelectorAll('text')].filter(t=>t.textContent.trim()).map(t=>({t:t.textContent,b:t.getBBox()}));y.forEach((a,i)=>{const b=a.b;if(b.x<0||b.y<-2||b.x+b.width>V.width||b.y+b.height>V.height+3)sorun.push(`${ad}: “${a.t}” taşıyor`);y.slice(0,i).forEach(c=>{const g=Math.min(b.x+b.width,c.b.x+c.b.width)-Math.max(b.x,c.b.x),h=Math.min(b.y+b.height,c.b.y+c.b.height)-Math.max(b.y,c.b.y);if(g>2&&h>4)sorun.push(`${ad}: “${a.t}” ile “${c.t}” üst üste`)})})}
document.getElementById('d').textContent=`${n} şekilli soru, ${sorun.length} uyarı. ${sorun.join(' · ')}`;

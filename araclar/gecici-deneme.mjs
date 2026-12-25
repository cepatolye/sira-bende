// Geçici deneme: motoru ve ekranları denemek içindir, gerçek soru değildir. Sınav yapısına bakıp 90 soruyu kendisi üretir.
// Uygulamada yalnız ?onizleme adresiyle açılır (kaydı ayrıdır). test.mjs ve oyna.mjs de bunu kullanır.
import {harfSirasi} from '../js/deneme.js';
import {PLAN} from './plan.mjs';
const rast=t=>()=>{t|=0;t=t+0x6D2B79F5|0;let x=Math.imul(t^t>>>15,1|t);x=x+Math.imul(x^x>>>7,61|x)^x;return ((x^x>>>14)>>>0)/4294967296};
const DOLGU=['Bu metin yalnız ekranın nasıl durduğunu görmek için yazıldı.','Gerçek denemede burada okuma parçası olacak.','Satırların telefonda rahat okunup okunmadığına bakıyoruz.','Uzun bir metinde göz yorulmasın diye satır aralığı geniş tutulur.','Bir cümleye dokununca altı fosforlu kalemle çizilir.','Aynı cümleye bir kez daha dokununca çizgi silinir.','Sorunun kendisi en altta, kalın harflerle yazar.','Sayılar değişse de çözüm yolu hep aynıdır.'];
const metin=(r,n)=>{const c=[];for(let i=r()*8|0;c.length<n;i++)c.push(DOLGU[i%8]);return c.join(' ')};
const dikd=(a,b)=>`<svg viewBox='0 0 320 150'><rect class='c-dolu' x='60' y='20' width='200' height='90'/><text class='c-yazi' x='160' y='132' font-size='14' text-anchor='middle'>${a} cm</text><text class='c-yazi' x='30' y='70' font-size='14' text-anchor='middle'>${b} cm</text></svg>`;
const cubuk=l=>`<svg viewBox='0 0 320 150'><line class='c-cizgi' x1='30' y1='125' x2='300' y2='125'/>${l.map((v,i)=>`<rect class='c-dolu${i%3?i%3+1:''}' x='${50+i*62}' y='${125-v*4}' width='36' height='${v*4}'/><text class='c-yazi' x='${68+i*62}' y='${118-v*4}' font-size='13' text-anchor='middle'>${v}</text><text class='c-yazi' x='${68+i*62}' y='142' font-size='13' text-anchor='middle'>${i+1}. gün</text>`).join('')}</svg>`;
const kutu=n=>`<svg viewBox='0 0 320 60'>${Array.from({length:n},(_,i)=>`<rect class='c-dolu2' x='${10+i*24}' y='18' width='18' height='24'/>`).join('')}</svg>`;
export function geciciDeneme(yapi,id='deneme-00'){const r=rast(2027),ders={};
  for(const [d,ad,n] of yapi.oturum.flatMap(o=>o.ders)){const p=PLAN[d],konu=p.konu.split(' '),harf=harfSirasi(n,r),sk=new Set(harfSirasi(n,r).map((h,i)=>[h*n+i,i]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]).slice(0,p.sekil));let on=p.onculu,ol=p.olumsuz;
    ders[d]=Array.from({length:n},(_,i)=>{const a=12+(r()*40|0),b=3+(r()*9|0),no=i+1,tip=[];let kok,ifade,s,sekil,sikSekil,m=d==='matematik'?metin(r,2+i%3):metin(r,4+(i*3)%8);
      if(d==='ingilizce'&&no===8){kok='Hangi resimde dokuz kutu vardır?';ifade='3*3';s=9;sikSekil=1}
      else if(sk.has(i)&&i%4===3&&d!=='matematik'){const l=[a%14+6,b+5,a%9+4,b+9];sekil=cubuk(l);kok='Grafikteki dört günün toplamı kaçtır?';ifade=l.join('+');s=l.reduce((x,y)=>x+y,0)}
      else if(sk.has(i)){sekil=dikd(a,b);kok=`Şekildeki dikdörtgenin çevresi kaç santimetredir?`;ifade=`2*(${a}+${b})`;s=2*(a+b)}
      else{kok=`${a} × ${b} işleminin sonucu kaçtır?`;ifade=`${a}*${b}`;s=a*b}
      if(on&&n-i<=on+4&&!sikSekil){on--;tip.push('onculu');m=`I. İlk sayı ${a}.\nII. İkinci sayı ${b}.\nIII. Sayılar şekilde ya da soruda yazıyor.\n${m}`}else if(ol){ol--;tip.push('olumsuz')}
      const y=[...new Set(sikSekil?[7,11,5]:[s+b,s-2,s+10,s-b,s+1,s+3])].filter(x=>x!==s&&x>0).slice(0,3),sik=y.map(String);sik.splice(harf[i],0,String(s));
      const q={id:`${id}-${d}-${String(no).padStart(2,'0')}`,konu:konu[i%konu.length],basamak:4,...(tip.length?{tip}:{}),metin:`Geçici soru: ${ad} ${no}. ${m}`,kok,sik:sikSekil?sik.map(x=>x+' kutu'):sik,dogru:harf[i],tuzak:sik.map((x,j)=>j===harf[i]?null:`${x} bulduysan işlemi bir kez daha yap.`),ipucu:['Sayıları soruda bul.','İşlemi kâğıtta yap.'],cozum:[`${ifade.replace(/\*/g,' × ').replace(/\+/g,' + ')} = ${s}`],sure:90,kontrol:{ifade,sonuc:s}};
      if(sekil)q.sekil=sekil;if(sikSekil)q.sikSekil=sik.map(x=>kutu(Math.min(12,+x)));return q})}
  return {id,ad:'Geçici deneme',ders}}

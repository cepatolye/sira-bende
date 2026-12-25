// Kendi küçük metin dilimiz: üs, kök, kesir, kalın, fosforlu, altı çizili. HTML hiçbir zaman ham basılmaz.
export const kacis=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const kapanis=(s,i,d)=>{for(;i<s.length;i++){if(s[i]==='{')d++;else if(s[i]==='}'&&--d===0)return i}return -1};
export function bicim(s){
  s=String(s??'').replace(/ × 10\^/g,'\u00a0×\u00a010^').replace(/(\d) ([×÷+−]) (?=\d+(?![\d^{}]* [×÷+−]))/g,'$1\u00a0$2\u00a0').replace(/(^|[\s“(*_])-(?=\p{L})/gu,'$1-\u2060');let o='',ac={};const isaret={'**':'strong','==':'mark','__':'u','!!':'em'};
  for(let i=0;i<s.length;){
    const iki=s.slice(i,i+2);
    if(iki==='{{'){const e=kapanis(s,i+2,2);if(e>0){const ic=s.slice(i+2,e-1);let d=0,b=-1;for(let j=0;j<ic.length;j++){if(ic[j]==='{')d++;if(ic[j]==='}')d--;if(ic[j]==='|'&&!d){b=j;break}}
      if(b>=0){o+=`<span class="kesir"><span>${bicim(ic.slice(0,b))}</span><span class="gizli">bölü</span><span>${bicim(ic.slice(b+1))}</span></span>`;i=e+1;continue}}}
    if(iki==='^{'||iki==='√{'){const e=kapanis(s,i+2,1);if(e>0){const ic=bicim(s.slice(i+2,e));o+=iki[0]==='^'?`<sup>${ic}</sup>`:`<span class="kok"><span class="gizli">karekök</span><span class="kokic">${ic}</span></span>`;i=e+1;continue}}
    if(isaret[iki]){o+=ac[iki]?`</${isaret[iki]}>`:`<${isaret[iki]}>`;ac[iki]=!ac[iki];i+=2;continue}
    if(s[i]==='\n'){o+='<br>';i++;continue}
    o+=kacis(s[i]);i++;
  }
  for(const k in ac)if(ac[k])o+=`</${isaret[k]}>`;
  return o.replace(/-{4,}/g,'<span class="bosyer">$&</span>'); // boşluk çizgisi satır sonunda bölünmesin
}
// Soru kökü: I, II, III diye sıralanan yargılar kökten ayrı, ince yazıyla alt alta dizilir; kalın kalan yer sorulan şeydir.
export const kokBicim=s=>{const l=String(s??'').split('\n'),o=l.map(x=>x.match(/^(I{1,3}|IV|V)\. (.+)$/));
  if(o.filter(Boolean).length<2||l.some(x=>['**','==','__','!!'].some(i=>x.split(i).length%2===0)))return bicim(s);
  return l.map((x,i)=>o[i]?`<span class="oncul"><b>${o[i][1]}.</b> <span>${bicim(o[i][2])}</span></span>`:bicim(x)+(l[i+1]!==undefined&&!o[i+1]?'<br>':'')).join('')};
// Sesli okuma için düz metin
export const duz=s=>String(s??'').replace(/\{\{([^|{}]*(?:\{[^}]*\}[^|{}]*)*)\|((?:[^{}]|\{[^}]*\})*)\}\}/g,'$1 bölü $2').replace(/√\{([^}]*)\}/g,'karekök $1').replace(/\^\{([^}]*)\}/g,' üssü $1').replace(/\*\*|==|__|!!/g,'').replace(/×|·/g,' çarpı ').replace(/÷/g,' bölü ').replace(/→/g,', yani ').replace(/−/g,' eksi ').replace(/\n/g,'. ');
// Parçayı cümlelere ayırır (dokununca altı çizilsin diye)
export const cumleler=s=>{const p=[];for(const par of String(s).split('\n')){const m=par.match(/[^.!?…]+(?:[.!?…]+["”’')]*(?=\s|$)|[.!?…]+(?=\S)|$)/g)||[];let t='';const c=[];for(const x of m){t+=x;if(/[.!?…]["”’')]*$/.test(x)&&!/\b\p{L}\.$/u.test(x.trim())){c.push(t);t=''}}if(t.trim())c.push(t);p.push(c)}return p};

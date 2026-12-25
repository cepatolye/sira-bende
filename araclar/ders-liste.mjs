// icerik/ders-*.json dosyalarından icerik/dersler.json listesini üretir: ad ve yaklaşık dakika. Ders ekleyince çalıştır.
import fs from 'node:fs';import {dersSure} from '../js/ders.js';
const sira=Object.values(JSON.parse(fs.readFileSync('icerik/konular.json','utf8'))).flat().map(k=>k[0]);
export const dersListe=()=>Object.fromEntries(sira.filter(k=>fs.existsSync(`icerik/ders-${k}.json`)).map(k=>{const d=JSON.parse(fs.readFileSync(`icerik/ders-${k}.json`,'utf8'));const v=`video/${k}`;return [k,{ad:d.ad,dk:Math.ceil(dersSure(d)/60),...(fs.existsSync(v+'.mp4')?{video:{...JSON.parse(fs.readFileSync(v+'.json','utf8')),mb:Math.ceil(fs.statSync(v+'.mp4').size/1e5)/10}}:{})}]}));
if(process.argv[1]?.endsWith('ders-liste.mjs')){const l=dersListe();fs.writeFileSync('icerik/dersler.json','{\n'+Object.entries(l).map(([k,x])=>` "${k}": ${JSON.stringify(x)}`).join(',\n')+'\n}\n');console.log(Object.keys(l).length,'ders')}

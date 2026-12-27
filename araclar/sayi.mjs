// icerik/soru-sayisi.json: konu başına {konu:[çalışma ve havuz, yoklama, kanıt]}. Soru çöz ekranı konu dosyalarını indirmeden sayı yazsın diye. paket.mjs ve on-yayin.mjs çağırır, denetle.mjs doğrular.
import fs from 'node:fs';
export function sayilar(){const o={},r=f=>fs.existsSync(f)?JSON.parse(fs.readFileSync(f,'utf8')).sorular:[];
  for(const l of Object.values(JSON.parse(fs.readFileSync('icerik/konular.json','utf8'))))for(const [i] of l){const k=r(`icerik/${i}.json`),n=x=>k.filter(q=>q.rol.startsWith(x)).length;o[i]=[n('calis')+r(`icerik/havuz-${i}.json`).length,n('yoklama'),n('kanit')]}
  return o}
export const DOSYA='icerik/soru-sayisi.json';
export const sayiYaz=()=>{const m=JSON.stringify(sayilar()).replace(/\],"/g,'],\n"')+'\n';if(!fs.existsSync(DOSYA)||fs.readFileSync(DOSYA,'utf8')!==m)fs.writeFileSync(DOSYA,m);return m};

// Havuzun ve çözüm anlatımlarının konu konu durumu: node araclar/soru/durum.mjs → belgeler/HAVUZ-DURUMU.md, README'deki sayı ve özet satırı
import fs from 'node:fs';const r=f=>fs.existsSync(f)?JSON.parse(fs.readFileSync(f,'utf8')):null,AD={matematik:'Matematik',turkce:'Türkçe',fen:'Fen',inkilap:'İnkılap',din:'Din',ingilizce:'İngilizce'};
const L=r('icerik/konular.json'),s=[],T={ilk:0,simdi:0,anlat:0};let t='';
for(const d in AD){const D={ilk:0,simdi:0,anlat:0};let k='';for(const [i,ad] of L[d]){const a=r(`icerik/${i}.json`).sorular.length,h=r(`icerik/havuz-${i}.json`)?.sorular||[],y=h.filter(q=>q.y).length,n=a+h.length,c=Object.keys(r(`icerik/cozum-${i}.json`)?.anlat||{}).length;D.ilk+=n-y;D.simdi+=n;D.anlat+=c;k+=`| ${ad} | \`${i}\` | ${n-y} | ${n} | ${c===n?'hepsi':c||'yok'} |\n`}
  for(const x in T)T[x]+=D[x];s.push(`| ${AD[d]} | ${D.ilk} | ${D.simdi} | ${D.anlat} |`);t+=`\n### ${AD[d]}\n| Konu | Dosya | 2.3'te | Şimdi | Adım adım anlatım |\n|---|---|---|---|---|\n${k}`}
let dn=0,da=0;for(const x of ['deneme-01','deneme-02']){dn+=Object.values(r(`icerik/${x}.json`).ders).flat().length;da+=Object.keys(r(`icerik/cozum-${x}.json`)?.anlat||{}).length}
fs.writeFileSync('belgeler/HAVUZ-DURUMU.md',`# Soru havuzu durumu

\`node araclar/soru/durum.mjs\` yazar, elle değiştirilmez. Anlatımı olmayan sorunun çözüm kâğıdı \`cozum\` satırlarından kurulur. Yazma rehberi: \`COZUM-ANLATIMI.md\`.

| Ders | 2.3'te | Şimdi | Adım adım anlatım |
|---|---|---|---|
${s.join('\n')}
| **Toplam** | ${T.ilk} | **${T.simdi}** | ${T.anlat} |
| Tam denemeler | 180 | ${dn} | ${da} |
${t}`);
const R=fs.readFileSync('README.md','utf8');fs.writeFileSync('README.md',R.replace(/\d+ özgün soru, her konuda/,`${T.simdi} özgün soru, her konuda`));
console.log(`havuz ${T.ilk} → ${T.simdi} soru, ${T.anlat}/${T.simdi} anlatım, denemeler ${da}/${dn}`);console.log(s.join('\n'));

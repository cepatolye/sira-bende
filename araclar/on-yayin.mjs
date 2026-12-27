// Önizleme kopyası: uygulamanın çalışılan hâlini araclar/on/<n>/ altına koyar. Öğrencinin açtığı kök değişmez,
// (kopyada ?gun=150: 150 gün sonrası gibi açar) çevrimdışı pakete girmez, hiçbir yerden bağlantı verilmez. Gönderilince canlı adresten gerçek tarayıcıda bakılır.
// Kullanım: node araclar/on-yayin.mjs <n> [karşılaştırılacak commit]   ·   temizlemek için: node araclar/on-yayin.mjs sil [n]
// Aynı anda birkaç iş sürebilir: her iş yalnız kendi numarasını yeniler ve siler. Numarasız "sil" hepsini siler.
import fs from 'node:fs';import {execSync} from 'node:child_process';import {sayiYaz} from './sayi.mjs';
const [n,ek]=process.argv.slice(2),taban=ek||'origin/main';if(!n||n==='sil'){fs.rmSync('araclar/on'+(n&&ek?'/'+ek:''),{recursive:true,force:true});console.log('önizleme silindi');process.exit()}
sayiYaz();const k=`araclar/on/${n}`;fs.rmSync(k,{recursive:true,force:true});fs.mkdirSync(k+'/js',{recursive:true});
const degis=execSync(`git diff --name-only ${taban} -- icerik; git ls-files -o --exclude-standard icerik`,{encoding:'utf8'}).split('\n').filter(f=>f&&fs.existsSync(f));
for(const f of [...degis,'icerik/sinav-yapisi.json']){fs.mkdirSync(k+'/icerik',{recursive:true});fs.copyFileSync(f,`${k}/${f}`)}
const yeniVideo=fs.existsSync('video')&&execSync('git ls-files -o --exclude-standard video',{encoding:'utf8'});if(yeniVideo)fs.cpSync('video',k+'/video',{recursive:true});
for(const f of fs.readdirSync('js')){let s=fs.readFileSync('js/'+f,'utf8').replaceAll("'../araclar/","'../../../");if(!yeniVideo)s=s.replace(/(["`])video\/\$/g,'$1../../../video/$');fs.writeFileSync(`${k}/js/${f}`,s)}
fs.writeFileSync(k+'/stil.css',fs.readFileSync('stil.css','utf8').replaceAll('url(font/','url(../../../font/'));
fs.writeFileSync(k+'/yol.js',`const Y=new Set(${JSON.stringify([...new Set([...degis,'icerik/sinav-yapisi.json'])])}),F=window.fetch,G=+new URLSearchParams(location.search).get('gun');if(G){const N=Date.now;Date.now=()=>N()+G*864e5}window.fetch=(u,a)=>F(typeof u==='string'&&/^(icerik|video)\\//.test(u)&&!Y.has(u)?'../../../'+u:u,a);\n`);
fs.writeFileSync(k+'/index.html',fs.readFileSync('index.html','utf8').replace('<script type="module"','<script src="yol.js"></script>\n<script type="module"').replaceAll('href="font/','href="../../../font/').replaceAll('href="ikon','href="../../../ikon'));
console.log(k,degis.length,'değişen içerik');

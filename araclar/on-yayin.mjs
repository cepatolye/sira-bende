// Önizleme kopyası: uygulamanın çalışılan hâlini araclar/on/<n>/ altına koyar. Öğrencinin açtığı kök değişmez,
// çevrimdışı pakete girmez, hiçbir yerden bağlantı verilmez. Gönderilince canlı adresten gerçek tarayıcıda bakılır.
// Kullanım: node araclar/on-yayin.mjs <n> [karşılaştırılacak commit]   ·   temizlemek için: node araclar/on-yayin.mjs sil
import fs from 'node:fs';import {execSync} from 'node:child_process';
const [n,taban='origin/main']=process.argv.slice(2);fs.rmSync('araclar/on',{recursive:true,force:true});if(!n||n==='sil'){console.log('önizleme silindi');process.exit()}
const k=`araclar/on/${n}`;fs.mkdirSync(k+'/js',{recursive:true});
const degis=execSync(`git diff --name-only ${taban} -- icerik; git ls-files -o --exclude-standard icerik`,{encoding:'utf8'}).split('\n').filter(f=>f&&fs.existsSync(f));
for(const f of [...degis,'icerik/sinav-yapisi.json']){fs.mkdirSync(k+'/icerik',{recursive:true});fs.copyFileSync(f,`${k}/${f}`)}
for(const f of fs.readdirSync('js'))fs.writeFileSync(`${k}/js/${f}`,fs.readFileSync('js/'+f,'utf8').replaceAll("'../araclar/","'../../../"));
if(fs.existsSync('video')&&execSync('git ls-files -o --exclude-standard video',{encoding:'utf8'}))fs.cpSync('video',k+'/video',{recursive:true});
fs.writeFileSync(k+'/stil.css',fs.readFileSync('stil.css','utf8').replaceAll('url(font/','url(../../../font/'));
fs.writeFileSync(k+'/yol.js',`const Y=new Set(${JSON.stringify([...new Set([...degis,'icerik/sinav-yapisi.json'])])}),F=window.fetch;window.fetch=(u,a)=>F(typeof u==='string'&&/^(icerik|video)\\//.test(u)&&!Y.has(u)?'../../../'+u:u,a);\n`);
fs.writeFileSync(k+'/index.html',fs.readFileSync('index.html','utf8').replace('<script type="module"','<script src="yol.js"></script>\n<script type="module"').replaceAll('href="font/','href="../../../font/').replaceAll('href="ikon','href="../../../ikon'));
console.log(k,degis.length,'değişen içerik');

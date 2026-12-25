// Kısa video için ders verisini hazırlar: şekiller yol olarak, süreler oynatıcıdaki gibi. node araclar/video-veri.mjs <konu> <sahne no>
import {readFileSync} from 'node:fs';
import * as X from '../js/ders.js';
import {duz} from '../js/bicim.js';
const [k,n]=process.argv.slice(2),d=JSON.parse(readFileSync(new URL(`../icerik/ders-${k}.json`,import.meta.url),'utf8')),s=d.sahne[n-1];
console.log(JSON.stringify({konu:k,ad:d.ad,boy:d.boy||X.BOY,baslik:s.baslik,soru:s.soru,adim:s.adim.map(a=>({de:a.de,sure:X.adimSure(a),yap:(a.yap||[]).map(i=>({is:i[0]==='ciz'?['ciz',i[1],X.yol(i[2]),i[3]||{}]:i,sure:X.isSure(i)}))})),sessiz:duz(s.baslik)}));

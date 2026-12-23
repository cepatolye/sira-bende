// Kör çözüm için cevapsız soru dökümü: node araclar/iskelet.mjs id... > dosya
import fs from 'node:fs';for(const id of process.argv.slice(2)){const k=JSON.parse(fs.readFileSync(`icerik/${id}.json`,'utf8'));for(const q of k.sorular)console.log(JSON.stringify({id:q.id,metin:q.metin,kok:q.kok,sekil:q.sekil,sik:q.sik,sikSekil:q.sikSekil}))}

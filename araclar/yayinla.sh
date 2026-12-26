#!/bin/sh
# Sürümü öğrenciye açar: önizleme kopyasını siler, çevrimdışı paketi üretir, dener, gönderir. sh araclar/yayinla.sh "mesaj" <önizleme numarası>
set -e
[ -n "$1" ] || { echo "mesaj gerekli"; exit 1; }
node araclar/on-yayin.mjs sil $2; P=$(node araclar/paket.mjs); echo "$P"
M=$(echo "$P" | sed 's/.*, \([0-9.]*\) MB/\1/' | tr . ,); sed -i "s/| PAKET |/| $M MB |/" GELISTIRME.md
npm test >/tmp/test.txt 2>&1 || { tail -5 /tmp/test.txt; exit 1; }
grep -v "not)" /tmp/test.txt | tail -2
git add -A && git commit -qm "$1" -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"
E1=$(git rev-parse origin/main); git pull -q --rebase --autostash
[ "$(git rev-parse origin/main)" = "$E1" ] || { echo "Depoya başka değişiklik gelmiş: pakete yeniden bak"; git log --oneline "$E1"..origin/main; node araclar/paket.mjs; npm test >/tmp/test.txt 2>&1; git add -A; git diff --cached --quiet || git commit -qm "Çevrimdışı paket yenilendi"; }
git push -q && git log --oneline -1

#!/bin/sh
# Önizleme kopyasını gönderir: sh araclar/gonder.sh <n>. Yalnız araclar/ gider; kökteki çalışma (js, stil, icerik) öğrenciye açılmaz.
set -e
node -e "import('./araclar/sayi.mjs').then(m=>m.sayiYaz())"
npm test >/tmp/test.txt 2>&1 || { tail -5 /tmp/test.txt; exit 1; }
node araclar/on-yayin.mjs "$@"
git add araclar && git commit -qm "Önizleme $1 (öğrenci görmez)" -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"
git pull -q --rebase --autostash && git push -q && git log --oneline -1

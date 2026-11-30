#!/bin/bash
# 配備（site/out から）。アップロードの後に止まることがあるので、150秒で打ち切って最大3回やり直す（2026-11-30）。
cd "$(dirname "$0")/../site/out" || exit 1
for i in 1 2 3; do
  perl -e 'alarm 150; exec @ARGV' npx --yes vercel deploy --prod --yes > /tmp/urazuke_deploy.log 2>&1
  if grep -aq 'Production' /tmp/urazuke_deploy.log; then echo "配備した（${i} 回目）"; exit 0; fi
  echo "配備が終わらなかった（${i} 回目）。やり直す"; pkill -f 'vercel deploy' 2>/dev/null; sleep 3
done
exit 1

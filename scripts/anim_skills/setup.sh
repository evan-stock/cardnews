#!/usr/bin/env bash
# 애니메이션 스킬 준비(한 번, 클라우드·맥 공통). 크롬(google-chrome 또는 Playwright 크롬)이 이미 있어야 한다.
# three.js 를 kit/node_modules 에, GSAP 을 kit/vendor 에 넣고 HyperFrames 를 한 번 받아 둔다.
set -euo pipefail
KIT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/kit"
command -v ffmpeg >/dev/null || { echo "ffmpeg 필요"; exit 1; }
command -v npm >/dev/null || { echo "Node.js 18+ 필요"; exit 1; }
[ -s "$KIT/node_modules/three/build/three.module.js" ] || (cd "$KIT" && PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 npm install --silent --no-audit --no-fund)
if [ ! -s "$KIT/vendor/gsap.min.js" ]; then
  T=$(mktemp -d); (cd "$T" && npm pack gsap@3.12.5 --silent >/dev/null && tar xzf gsap-3.12.5.tgz)
  mkdir -p "$KIT/vendor" && cp "$T/package/dist/gsap.min.js" "$KIT/vendor/" && rm -rf "$T"
fi
npx --yes hyperframes@0.8.34 --version >/dev/null 2>&1 || echo "주의: hyperframes 를 아직 못 받음(첫 렌더 때 다시 시도)"
echo "준비 끝"

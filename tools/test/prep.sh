#!/bin/sh
# 테스트용 복사본 만들기: /tmp/t 에 index.html 을 복사하고, 맨 끝 })(); 앞에 window.__e=s=>eval(s); 를 넣어
# 브라우저 밖에서 게임 내부 변수/함수를 부를 수 있게 함. 그 다음 로컬 서버(8765)를 띄움.
set -e
mkdir -p /tmp/t
cp index.html sw.js manifest.webmanifest /tmp/t/ && cp -r art icons /tmp/t/ 2>/dev/null || true
cp tools/test/fz3.py tools/test/fz3.js /tmp/t/
python3 - <<'PY'
s=open('/tmp/t/index.html').read();i=s.rindex('})();');s=s[:i]+'window.__e=s=>eval(s);'+s[i:];open('/tmp/t/index.html','w').write(s)
PY
(curl -s localhost:8765 >/dev/null) || (cd /tmp/t && nohup python3 -m http.server 8765 >/dev/null 2>&1 &)
echo "ready: http://localhost:8765/index.html  (fuzz: cd /tmp/t && python3 fz3.py <seed> <runs>)"

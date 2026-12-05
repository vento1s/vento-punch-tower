# 상남자 김주먹: 펀치펀치 타워: 개발 인수인계 (Claude용)

이 파일은 새 대화에서 이 프로젝트를 이어서 개발할 때 Claude가 가장 먼저 읽는 안내서야.
**v226 (2026-12-05, `gem-test` 시험 중 / 정식은 v216)** 기준. 버전을 올릴 때마다 아래 "최근 변경"과 "남은 일"도 같이 고쳐줘.

---

## 1. 한눈에

| 항목 | 내용 |
|---|---|
| 게임 | 도트 그래픽 연타 등반 게임. 양손(좌/우)으로 천장 벽을 부수며 올라가고, 아래에서 용암이 올라옴 |
| 만든 곳 | VENTO AI STUDIO (벤토스케이트파크) |
| 저장소 | `vento1s/vento-punch-tower` (공개 저장소, 기본 브랜치 `main`) |
| 정식 주소 | https://vento-punch-tower.vercel.app ← `main`에 push하면 Vercel이 자동 배포 |
| 시험 주소 | `gem-test` 브랜치에 push하면 Vercel 미리보기 주소로 배포 |
| 구성 | **빌드 없음.** `index.html` 한 파일(약 1.2MB, HTML+CSS+JS 전부) + `sw.js`(서비스워커 캐시) + `art/` `icons/` |
| 서버 | Supabase 프로젝트 `imqnhqsofpvssefcrbkq` (랭킹 RPC + 배틀용 Realtime 채널) |
| 시험 기기 | 갤럭시 S26+(주력), 아이폰 15(사파리/홈 화면 앱), 맥북 M1 Pro |

---

## 2. 작업 규칙 (주인과 정한 것, 꼭 지키기)

| 규칙 | 내용 |
|---|---|
| 배포 | **기본은 정식 배포(`main`)**. 사용자가 "시험"이라고 할 때만 `gem-test` 브랜치 |
| 버전 올리기 | 배포할 때마다 두 곳을 같이 올림: `sw.js`의 `CACHE='punch-tower-vNNN'` 와 `index.html`의 FREEZE 표시 `vNNN \| ` → `sed -i 's/vOLD \| /vNEW \| /' index.html` |
| 배포 확인 | `gh api repos/vento1s/vento-punch-tower/commits/<SHA>/status --jq .state` 가 `success` 인지 확인 |
| 답변 형식 | 바뀐 점은 **표나 카드로 정리** (긴 줄글 금지). 답변 마지막 줄은 항상 `주먹왕 김주먹 vNNN` |
| 미리보기 | 사용자가 "업데이트 전에 PNG로 보여줘"라고 하면 PNG만 보여주고, 확인받기 전에는 배포하지 않음 |
| DB 변경 | Supabase 표/함수 변경은 사용자가 **"DB적용"** 이라고 말한 뒤에만. SQL은 `supabase-vNNN-*.sql` 파일로 저장소에 기록 |
| 디자인 | **둥근 모서리 금지** (전역 `*{border-radius:0!important}`). 레트로 도트 느낌: 각진 2겹 도트 테두리, 계단식 색 띠, 가로 줄무늬. 세련된 요즘 게임 느낌 금지 |
| 패턴 금지 | 가운데서 퍼지는 방사형 줄무늬(욱일기처럼 보임) 쓰지 않기 |
| 한글 글씨 | 캔버스 `text()`는 영문 3x5 도트만 됨. 한글은 DOM 요소로 띄워야 함 |

---

## 3. 코드 지도 (`index.html` 안, 함수 이름으로 검색)

### 화면·루프
- 논리 화면 가로 `W=144`, 세로 `H`는 화면 비율 따라 바뀜(`applyH`). 캔버스 실제 해상도는 `SS=2`배 (v204부터, 캐릭터 반 픽셀 디테일용). 매 프레임 `ctx.setTransform(SS,...)`.
- `R(x,y,w,h,col)` 정수 사각형, `text()` 도트 글씨, `sprite(rows,x,y,pal)` 스프라이트.
- 루프: `loop` → `step(ts)` → `update(dt)` + `render()`. rAF가 멈추면 타이머 대체 루프 `fbTick` (아이폰 멈춤 대책, v164).
- 그리기 순서: `render()` (세계: 벽, 캐릭터, 이펙트, 용암, 판정) → `drawHUD()` + 위쪽 게이지 → `drawStrip()` (아래 주먹, 아이템 벨트 `drawInv`).

### 게임 규칙
- 판정 `drawJudge`(v216부터 때리는 층의 **두 층 위**에 크게, 4px 더 올려서 아래 벽돌과 여백. 크기는 그대로) / 콤보 `drawComboFX`(화면 위쪽 가운데 큰 숫자) / 콤보 칸 `drawGuard`: **원래 위치 그대로 유지**. v213·v214에서 옮겼다가 주인이 싫어해서 v215에서 되돌림. v216은 PNG 5장 중 주인이 고른 위치. 위치를 바꾸려면 먼저 PNG로 보여주고 허락받기
- SHOW TIME 게이지 `drawBigGauge`: v210~v216은 화면 **위쪽** HUD 2번째 줄 (`HUD_H=38`), 아이템 벨트 `drawInv`는 **맨 아래**. **v218(시험)**: 게이지는 맨 아래 가로 띠(`drawStrip` 안), 아이템은 오른쪽 벽 세로 칸, 위 HUD 한 줄(`HUD_H=19`).
- 보석: `placeGem`(10층마다 1개), `gemAgain`(놓치면 2~3층 위에 다시), `redKeep`(100층부터 빨간 보석 보장).
- 흙벽 아이템 `DIG_ITEMS` (king, glass=소화기, coins, shoes, fire=다이너마이트, shield=연고). 다이너마이트 `useDyn`/`blastScreen`, 소화기 `useGlass`.
- 용암 닿음 `lavaBurn` (옷이 날아감, `BURN_LIVES`), 연고 `shieldN`.
- 이스터에그: 시작 낙하 중 20번 연타하면 슬롯머신 `eggTap`/`eggTick` (v208부터 낙하산 없어도 됨).
- 크레딧: `credits` (기본 10), `startGame()`이 1 차감 → `startGame0()`.

### 캐릭터·스킨
- 고해상도 캐릭터 `hiBodyCanvas(kind,pal,arms)` / `hiBody()`: 16x28 도트. v219부터 얼굴은 가는 눈 + 턱수염(콧수염 없음) 터프한 얼굴. 상의 6(gi, hood, tank, mtm, varsity, rider), 하의 5(gi, skinny, baggy, shorts, dshorts), 헤어 8(d, bald, bob, long, backcut, punk, dread, saiyan). `sprite()`가 BODY 계열 행을 받으면 자동으로 이걸로 그림.
- 예전 8x14 도트가 남은 곳: 필살기 자세(CROUCH/RISE), 착지 순간, 날아가는 옷 조각, 잔상.
- 스킨 데이터: `SKINS`, `HAIR_COLS`, `skins` (localStorage `punchtower.skins`), 색 구매 `skins.cGot` / `skins.hcGot`.

### 메뉴 (전부 DOM 오버레이 `#ov`)
- `showOverlay(html,acts)` → 자동으로 `neoify()`가 네온/레트로 스타일을 입힘 (보라 창, 불꽃 간판 `.neoh .flm`, 스케이트파크 배경 `shopDress()`).
- 깜빡임 없는 부분 갱신: `shopShow(html,acts,scr)` (간판·배경은 두고 안쪽만 교체). 샵과 배틀 로비가 사용.
- 시작 화면 `launchCard`(홈 화면 앱으로 열 때만, 시험 주소는 항상): 둥근 아이콘 창이 화면 끝까지 커지며 `art/launch.png` 전체 그림을 드러냄(v223). 아이콘 칸 크기 = `sz/34.4`, 그림 속 아이콘 중심 칸 (48,104)
- 타이틀 `showTitle` + 배경 애니메이션 `drawCabBg` (용암, 화산, 봉우리 3개, 주먹 자국 산, 노을, 우주).
- 샵 `showShop` / 팔기 `showSell` / 색깔 팝업 `colModal`. 통계 카드 `statHTML` (`pstats`: 판수, 시간, 평균 랭킹, 평균 정확도, localStorage `punchtower.stats`).
- 랭킹 `showRanking` (난이도 탭 `rankTabs`, `?` 점수 설명 `rankQ`), 결과 `resultScreen`, 설정 `showSettings`, 도감 `showHowto`.

### 배틀 (2인, Supabase Realtime 브로드캐스트)
- `btOpen(code,host)` / `btConnect` (끊기면 자동 재접속 `btRetry`) / `btOnMsg` / `btLobby` (VS 카드 `vsHTML`, 내 모습 `myLook`, 통계 `myStats`).
- 메시지: `hi`(이름, 모습, 통계, 난이도), `go`(시작), `st`(층·위치), `dead`, `away` / `back`(앱을 잠깐 나감).
- 연락 끊김 판정 `BT_LOST=15`초 (자리 비움이면 `BT_AWAY=40`초).
- 20층 뒤처짐: 10초 → 용암 한 번(`btFarHit`) → 또 10초 → 탈락(`btTooFar`).
- 방 QR: `btQR` (내장 `QRGEN` = qrcode-generator 1.4.4, MIT). 주소 `/?room=1234`로 열면 바로 그 방에 입장.
- 배틀 중 일시정지 메뉴는 계속하기 / 기권하기만.

### 저장 (전부 localStorage, 키 앞에 `punchtower.`)
gold, skins, credits, stats, board(내 기록 500개), learned 등. 기기마다 따로 저장되고 서버 저장은 없음 (아래 "남은 일" 참고).

---

## 4. Supabase

| 항목 | 내용 |
|---|---|
| 프로젝트 | `imqnhqsofpvssefcrbkq` (`SUPA_URL`, anon 키는 `index.html`에 들어 있음) |
| 랭킹 | `punch_tower_scores` 표, RPC `punch_tower_board`, `punch_tower_board_diff`(난이도별, v190) |
| 배틀 | Realtime 채널 `realtime:ptb-<방코드>` 브로드캐스트만 씀 (DB 표 없음) |
| SQL 기록 | 저장소의 `supabase-*.sql` 파일들 |

새 대화에서 DB를 만지려면 그 계정에 Supabase 연결(커넥터)과 이 프로젝트 권한이 있어야 해.

---

## 5. 테스트 방법

```sh
sh tools/test/prep.sh                      # /tmp/t 에 테스트 복사본 + 로컬 서버(8765)
cd /tmp/t && python3 fz3.py 7 3            # 자동 플레이(시드 7, 3판): 오류·멈춤 검사
```
- 테스트 복사본에는 `window.__e(문자열)`이 들어 있어서 Playwright로 `__e("showShop()")`처럼 내부 함수를 바로 부를 수 있어 (예시 `tools/test/shot_shop.py`).
- 화면 확인은 Playwright 헤드리스 크롬, 뷰포트 390x844, `device_scale_factor=2`로 스크린샷.
- 배틀은 페이지 두 개를 띄워서 하나는 `btOpen('1234',true)`, 다른 하나는 `/index.html?room=1234`로 시험.

---

## 6. 최근 변경 (v190 → v226)

| 버전 | 내용 |
|---|---|
| v190~196 | 난이도별 랭킹, 이스터에그 슬롯머신, 소화기, 다이너마이트(주먹 사이에서 위로 드래그), 아케이드 타이틀, 크레딧 |
| v197~201 | 타이틀 배경: 용암, 화산, 봉우리 3개(가운데 산에 오래된 주먹 자국 2개), 별, 테두리 없는 전체 화면 |
| v202~205 | 스킨샵 네온 디자인, 색깔은 옷을 누르면 뜨는 팝업, 깜빡임 없는 갱신, 이름+골드 줄, 통계 카드 |
| v204 | 캐릭터 16x28 고해상도(귀여운 얼굴, 굵은 팔), 캔버스 2배 해상도 |
| v206 | 배틀 방 QR, 자동 재접속, 자리 비움 유예, 배틀 일시정지 = 계속/기권 |
| v207 | `navigator.storage.persist()` (데이터 지우지 말아 달라고 요청) |
| v208~209 | 배틀 로비 VS 카드(캐릭터, 정확도, 시간, 판수), 배틀 창 네온 스타일 |
| v210 | 모든 메뉴 네온 스타일(`neoify`), 게이지는 위·아이템 벨트는 아래, 배틀 20층 규칙 변경 |
| v211~212 | 레트로 처리: 각진 모서리, 도트 테두리, 계단식 색, 가로 줄무늬 |
| v213 | 판정·콤보를 발 아래로 (캐릭터를 가려서 실패) |
| v214 | 판정·콤보를 위쪽 띠로 (실패) |
| v215 | v213·v214의 판정·콤보 위치 변경을 전부 되돌림 (v212 상태) |
| v216 | 판정을 한 층 더 위(+4px)로: 때리는 천장 바로 위 다음 층을 가리지 않게. 크기·콤보는 그대로 |
| v217 (시험, `gem-test`) | 레이아웃: 왼쪽 벽 용암 막대 → 기(SHOW TIME) 게이지(1~5, M), 오른쪽 벽 = 세로 아이템 칸(`drawInv`), 위 HUD 한 줄(`HUD_H=19`), 아래 아이템 띠 없앰(`GAUGE_ROW=0`, 주먹·카메라 18px 아래로). 정식 반영 전 |
| v218 (시험, `gem-test`) | 기 게이지를 다시 맨 아래 가로 띠로(`GAUGE_ROW=19`, 막대 15, 글씨 2.5배 높이, 위 2겹 도트 테두리). 왼쪽 벽은 비움(용암 막대 없음). 아이템은 오른쪽 벽 세로 칸 유지. 다이너마이트는 게이지 띠 위 |
| v219 (시험, `gem-test`) | 기 게이지 띠 한 번 더 축소(`GAUGE_ROW=15`, 막대 11, 글씨 2배 높이). 캐릭터 얼굴을 터프하게: 가는 눈(반짝임 없음), 굵은 일자 눈썹, 볼터치 없음, 일자 입, 콧수염 없는 턱수염(구레나룻~턱, 머리색) |
| v220 (시험, `gem-test`) | 기 게이지 배경 띠 없앰(막대·글씨마다 검은 도트 테두리). 용암: 시간 많을 때는 맨 아래(`LAVA_FAR=17`)에 살짝만 보이고, `tf^0.6` 곡선으로 시간이 줄수록 빨리 올라와 0초에 발에 닿음 (`lavaSY`) |
| v221 (시험, `gem-test`) | 시작 화면 `launchCard`: 둥근 아이콘(전역 네모 규칙에서 예외, v212부터 네모였음) → 0.55초 디졸브 → 전체화면 그림 `art/launch.png`(95x200 칸, 아이콘 장면을 화면 끝까지 넓힘, 생성: `tools/make_launch.py`). 시험 주소에서는 홈 화면 앱이 아니어도 나옴 |
| v222 (시험, `gem-test`) | 기 게이지 높이 절반(`GAUGE_ROW=8`, 막대 1~6, 글씨 원래 3x5 크기). 주먹·카메라 7px 아래로 |
| v223 (시험, `gem-test`) | 시작 화면: 겹쳐 바뀌던 디졸브 대신 둥근 아이콘 창(`clip-path` 둥근 사각형)이 0.75초 뒤 0.9초 동안 화면 끝까지 커지며 전체 그림을 드러냄. 아이콘 그림은 커지는 동안 녹아 사라짐. 제목은 그대로, 마지막 0.5초 페이드 |
| v224 (시험, `gem-test`) | 시작 화면 다듬기: 전체 그림을 창이 커질 때만 보이게(아이콘 오른쪽 끝 세로 줄 없앰), 창 가장자리를 반올림 없이 정확히, `art/launch.png` 96칸으로 벽을 좌우 대칭. 창이 커질 때 불 소리 `launchWhoosh`(화르륵: 커지는 노이즈 + 떨림 + 낮은 쿵 + 탁탁). 첫 터치 전 소리는 홈 화면 앱(안드로이드 크롬)에서만 허용, 안 되면 조용히 넘어감 |
| v225 (시험, `gem-test`) | 시작 소리를 주인이 고른 모닥불 소리 느낌으로 새로 합성(`launchWhoosh`, 2.3초): 낮은 불길(150Hz 저역) + 숨소리 떨림 + 처음 '훅' + 탁탁 소리(1초에 약 9번, 가끔 큰 탁). 유튜브 원본 소리는 권한 문제로 쓰지 않고 비슷한 톤으로 직접 만듦 |
| v226 (시험, `gem-test`) | v225 소리가 '수건 돌아가는 소리'(1초 소음 반복 + 7Hz 떨림)라서, 매번 새로 만드는 2.3초 버퍼로 다시 합성: 무작위로 흔들리는 갈색 소음 불길 + 약한 쉬익 + 무작위 간격(초당 약 9.5번) 탁탁 소리 묶음 + 가끔 큰 탁. 반복·박자 없음. 유튜브 영상 소리를 그대로 넣는 건 권한 문제로 하지 않음(무료 사용 허락된 파일을 주면 넣기) |

---

## 7. 남은 일 / 아이디어

| 우선 | 내용 |
|---|---|
| 높음 | **클라우드 저장**: 아이폰은 홈 화면 앱과 사파리의 저장 공간이 달라서 골드가 0으로 보이는 문제. 골드·스킨·통계를 서버에 저장하거나 기기 옮기기 코드 필요 (DB 변경이라 "DB적용" 필요) |
| 중간 | 일시정지 메뉴도 네온·레트로 스타일로 |
| 중간 | 필살기 자세, 착지, 옷 조각도 16x28 고해상도로 |
| 중간 | 배틀에 크레딧 차감 여부, 크레딧 자동 충전 / 광고·구매 충전 (나중에 하기로 함) |
| 출시 전 | DIAG 진단 패널 제거, 실기기 배틀 시험, TWA(안드로이드 앱) 포장 |
| 정리 | 안 쓰는 `art/marquee.webp`, `art/panel.webp` (sw.js CORE 목록에서도 빼기) |

---

## 8. 함께 개발할 때

- 각자 작업 전에 `git pull`, 작업 후 바로 push. 같은 버전 번호가 겹치지 않게 **push 직전에 sw.js 버전을 다시 확인**하고 +1.
- 큰 기능은 `gem-test` 브랜치에서 먼저 시험하고 합치기.
- 커밋 메시지는 `vNNN: 무엇을 바꿨는지` 형식.

# v426 로봇 시험: 타기 → 치기(약점/빗맞힘) → 끝 → 용암, 상점 구입. 그림은 /tmp/rb_*.png
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));E=lambda q:pg.evaluate('q=>__e(q)',q)
    pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(1500)
    E("testMode=true;testBuff=false;for(const k of ['tap','aim','alt','walk','dash'])learn(k);startGame0()");pg.wait_for_timeout(5000)
    print('시작',E("JSON.stringify([mode,pl.level])"))
    t=E("(()=>{const t=performance.now();roboGet();return performance.now()-t})()");print('준비 ms',round(t))
    pg.wait_for_timeout(190);pg.screenshot(path='/tmp/rb_in.png');pg.wait_for_timeout(500);pg.screenshot(path='/tmp/rb_idle.png')
    E("robo.t=10;window.__n=0;window.__iv=setInterval(()=>{const s=tgt();if(!s||pl.jt>=0)return;if(s.wT>=1&&s.type!=='thick'&&!s.mon){pl.x=pl.tx=s.wx;}hit(window.__n++%2)},90)")
    for i in range(6):pg.wait_for_timeout(330+i*17);pg.screenshot(path=f'/tmp/rb_hit{i}.png')
    print('2.5초쯤',E("JSON.stringify([pl.level,robo&&robo.t.toFixed(1)])"));pg.wait_for_timeout(7500)
    print('로봇 끝',E("JSON.stringify([pl.level,robo&&robo.t,window.__n])"))
    # 약점 밖 연타
    E("clearInterval(window.__iv);roboGet();window.__L=pl.level;window.__iv=setInterval(()=>{const s=tgt();if(!s||pl.jt>=0)return;pl.x=pl.tx=s.wx>72?20:124;hit(window.__n++%2)},90)");pg.wait_for_timeout(6000)
    print('빗맞힘 6초',E("JSON.stringify([window.__L,pl.level])"))
    E("clearInterval(window.__iv)")
    # 용암
    E("robo=null;roboGet()");pg.wait_for_timeout(600);L=E("pl.level");E("lavaBurn()");print('용암',E("JSON.stringify([robo,burns,mode,pl.level])"),L);pg.wait_for_timeout(60);pg.screenshot(path='/tmp/rb_lava.png')
    # 흙벽
    pg.wait_for_timeout(500)
    E("(()=>{for(let k=0;k<60;k++){const n=tgtN()+k,s=slabs[n];if(s&&s.type==='thick'&&digFirst(s)){hopTo(n-1);return n;}hopTo(n)}})()");pg.wait_for_timeout(900)
    print('흙벽',E("tgt()&&tgt().type"));E("roboGet();robo.in=.29");pg.wait_for_timeout(300)
    for i in range(3):
        E("hit(0)");pg.wait_for_timeout(90);E("hit(1)");pg.wait_for_timeout(20);pg.screenshot(path=f'/tmp/rb_dig{i}.png');pg.wait_for_timeout(100)
    # 상점
    E("testMode=false;robo=null;mode='title';goldBank=9000;shopCat='robo';showShop()");pg.wait_for_timeout(700);pg.screenshot(path='/tmp/rb_shop.png')
    pg.click('[data-act="it_robo_rb_lava"]');pg.wait_for_timeout(300);pg.screenshot(path='/tmp/rb_shop2.png');pg.click('[data-act="it_robo_rb_lava"]');pg.wait_for_timeout(200);pg.click('.shconf [data-x="yes"]');pg.wait_for_timeout(500)
    print('구입',E("JSON.stringify([goldBank,skins.on.robo,skins.got.robo])"));print('오류',errs,E("JSON.stringify(errShow)"))

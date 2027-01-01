# 첫 화면 소리 버튼 10번 → 바로 테스트 게임(v432)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for nm,n,gap,off in(('10번',10,120,False),('10번(소리 꺼짐)',10,120,True),('9번',9,120,False),('천천히 10번',10,1100,False)):
        cx=b.new_context(viewport={'width':360,'height':698},device_scale_factor=2,has_touch=True,is_mobile=True);pg=cx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));E=lambda q:pg.evaluate('q=>__e(q)',q)
        pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(1800)
        E("goldBank=1234;saveGold()")
        if off:pg.tap('#sndbtn');pg.wait_for_timeout(1200)
        s0=E("soundOn")
        for i in range(n):
            pg.tap('#sndbtn');pg.wait_for_timeout(gap)
        pg.wait_for_timeout(6000)
        print(nm,E("JSON.stringify({test:testMode,mode,hidden:ov.hidden,boss:testBossMode,dyn:dynN,robo:roboN})"),'소리',s0,'→',E("soundOn"))
        if E("testMode"):
            pg.screenshot(path='/tmp/door.png');E("goldBank+=500;saveGold();endTest();mode='title';showTitle()");pg.wait_for_timeout(500);print('  끝난 뒤 골드',E("goldBank"),'테스트',E("testMode"),'백업',E("localStorage.getItem('punchtower.testbak')"))
        print('  오류',errs);cx.close()

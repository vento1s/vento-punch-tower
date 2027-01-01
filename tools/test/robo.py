# 로봇 시험(v427): 소환(양손 아래) → 낙하산 → 두 칸 위 → 탑승 → 끝, 용암, 보스 밑·흙벽 소환, 100콤보 럭키 박스, 상점 구입. 그림은 /tmp/rb_*.png
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));E=lambda q:pg.evaluate('q=>__e(q)',q)
    W=pg.wait_for_timeout;S=lambda n:pg.screenshot(path=f'/tmp/rb_{n}.png')
    pg.goto('http://localhost:8765/index.html');W(1500)
    E("testMode=true;testBuff=false;for(const k of ['tap','aim','alt','walk','dash','king'])learn(k);drawHint=function(){hintMsg='';};startGame0()");W(5000)
    # 진짜 손가락 두 개로 아래로 쓸기
    E("giveLoot({k:'robo'},72,pl.feet-30)");W(700);S('got');print('가진 수',E('roboN'))
    c=pg.context.new_cdp_session(pg);T=lambda t,y:c.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[] if t=='touchEnd' else [{'x':80,'y':y,'id':1},{'x':310,'y':y,'id':2}]})
    T('touchStart',640)
    for y in range(650,760,12):T('touchMove',y);W(12)
    T('touchEnd',0);print('소환',E("JSON.stringify([roboN,callR&&callR.n,pl.level])"))
    W(350);S('fall1');W(350);S('fall2')
    for i in range(30):
        if E("!callR||callR.lt>=0"):break
        W(50)
    W(120);S('land');W(600);S('wait')
    E("window.__n=0;window.__iv=setInterval(()=>{const s=tgt();if(!s||pl.jt>=0)return;if(callR&&callR.lt>=0&&callR.n===pl.level){pl.tx+=Math.sign(callR.x-pl.x)*3;return}if(s.wT>=1&&s.type!=='thick')pl.x=pl.tx=s.wx;hit(window.__n++%2)},90)")
    for i in range(120):
        if E("!!robo"):break
        W(30)
    print('탑승',E("JSON.stringify([!!robo,pl.level])"));W(60);S('board');W(1500);S('ride');W(9500);print('끝',E("JSON.stringify([!!robo,pl.level])"))
    # 100콤보
    E("combo=99;lastTap=now();box=null");
    for i in range(40):
        if E("!!box"):break
        W(40)
    print('100콤보 상자',E("JSON.stringify([!!box,luckyN])"));W(120);S('lucky');E("clearInterval(window.__iv);box=null;combo=0")
    # 흙벽·보스 밑
    E("(()=>{for(let k=0;k<80;k++){const n=tgtN()+k;ensureSlabs(n+4);if(slabs[n+2]&&slabs[n+2].type==='thick'){hopTo(n);return}}})()");W(600)
    E("roboN=1;useRobo()");print('흙벽 위',E("JSON.stringify([pl.level,callR.n,slabs[callR.n].type])"));E("callR=null")
    E("ensureSlabs(102);hopTo(98)");W(700);E("roboN=1;useRobo()");print('보스 두 칸 밑',E("JSON.stringify([pl.level,callR.n,!!slabs[100].mon])"));W(2500);E("robo=null;callR=null;hopTo(99)");W(700);E("roboN=1;useRobo()");print('보스 밑',E("JSON.stringify([pl.level,callR.n])"));W(2600);W(1800);print('보스 밑 탑승',E("!!robo"));S('boss')
    L=E("pl.level");E("lavaBurn()");print('용암',E("JSON.stringify([robo,burns,mode,pl.level])"),L)
    E("testMode=false;robo=null;mode='title';goldBank=9000;shopCat='robo';showShop()");W(700);S('shop')
    pg.click('[data-act="it_robo_rb_lava"]');W(300);pg.click('[data-act="it_robo_rb_lava"]');W(200);pg.click('.shconf [data-x="yes"]');W(500)
    print('구입',E("JSON.stringify([goldBank,skins.on.robo])"));print('오류',errs,E("JSON.stringify(errShow)"))

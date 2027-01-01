# 배터리(착암기)·기름통(로봇) 시험(v434). 그림 /tmp/bg_*.png
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':360,'height':698},device_scale_factor=3);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));E=lambda q:pg.evaluate('q=>__e(q)',q);W=pg.wait_for_timeout
    pg.goto('http://localhost:8765/index.html');W(1500)
    E("testMode=true;testBuff=false;for(const k of ['tap','aim','alt','walk','walk','walk','dash','dash','king'])learn(k);startGame0()");W(5000)
    st="JSON.stringify({착암기:drillN,배터리:battN,기름:gasN,로봇:roboN,타는중:robo&&+robo.t.toFixed(1),글:pops.slice(-2).map(p=>p.t)})"
    G=lambda k:(E(f"pops=[];giveLoot({{k:'{k}'}},72,pl.feet-30)"),print(k,E(st)))
    for k in('batt','batt','batt','batt','fuel','fuel','fuel','fuel','robo'):G(k)
    W(900);pg.screenshot(path='/tmp/bg_hud.png')
    E("pops=[];useRobo();callR.y=-callR.n*FH;");W(300);E("lavaHold=30;hopTo(callR.n);pl.x=pl.tx=callR.x");W(2600);print('탑승',E(st));pg.screenshot(path='/tmp/bg_ride.png')
    E("robo.t=8");G('fuel');E("robo.t=24");G('fuel');E("robo.t=25");G('fuel')
    E("roboEnd(false);lavaHold=20;gasN=0;callR=null");f=E("pl.level");E("for(let k=1;k<60;k++){ensureSlabs(pl.level+k+2);const s=slabs[pl.level+k];s.mon=null}useDrill()");W(7000);print('착암기 3개로 오른 층',E("pl.level")-f,E(st))
    E("useDrill()");print('빈 배터리',E("pops.slice(-1)[0].t"))
    # 흙 속 비교 그림
    E("loop=function(){};step=function(){}")
    E("(()=>{let i=0;for(const k of ['drill','batt','robo','fuel']){drawDigItemBig({k},24+i*32,H*.45,0);drawDigItem({k},24+i*32,H*.55,0);i++}})()")
    pg.screenshot(path='/tmp/bg_icons.png')
    # 오늘(1/1) 탑에는 안 나오고 내일부터
    for d in('2027-01-01','2027-01-02'):
        print(d,E(f"(()=>{{const o=daily;daily={{day:'{d}'}};drillN=1;const c={{}};for(let i=0;i<4000;i++){{const k=pickDigItem();c[k]=(c[k]||0)+1}}daily=o;return JSON.stringify(c)}})()"))
    print('오류',errs,E("JSON.stringify(errShow)"))

# 로봇 타는 공중제비 + 보석 플래시 시험(v435). 그림 /tmp/rb_*.png
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':360,'height':698},device_scale_factor=2);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));E=lambda q:pg.evaluate('q=>__e(q)',q);W=pg.wait_for_timeout
    pg.goto('http://localhost:8765/index.html');W(1500)
    E("testMode=true;testBuff=false;for(const k of ['tap','aim','alt','walk','walk','walk','dash','dash','king'])learn(k);startGame0()");W(6500)
    E("loop=function(){};step=function(){};fbTick=function(){};window.T0=now();now=function(){return T0};window.go=n=>{for(let i=0;i<n;i++){T0+=1/60;newCard=null;rafReal=performance.now();timeLeft=6;update(1/60);render();}}")
    put=lambda x,px:E(f"robo=null;callR=null;kingT=0;gasN=1;hopTo(pl.level+1);go(90);{{const s=tgt();s.dig=null;s.type='brick';s.gem=null;s.hp=s.max=9999;}}pl.x=pl.tx={px};callR={{n:pl.level,x0:{x},x:{x},y:-pl.level*FH,t:2,lt:2,f:0,walk:0}}")
    for i,(id,x,px) in enumerate([('rb_volt',72,66),('rb_site',18,24),('rb_skate',126,120),('rb_champ',72,78),('rb_lava',60,60)]):
        E(f"skins.on.robo='{id}'");put(x,px);E("go(2)");s=[E("!!callR.bd")];tl=E("tgt().hp")
        E("go(20);press(1,0);release(1);press(2,1);release(2)");pg.screenshot(path=f'/tmp/rb_{i}.png');s+=[E("tgt().hp")==tl];E("go(30)");print(id,'시작·타는 중 펀치 안 됨',s,'탑승',E("JSON.stringify([!!robo,robo&&+robo.t.toFixed(1),pl.x,callR])"))
        E("go(30);press(3,0);release(3);go(5)");print('  탄 뒤 펀치 됨',E("tgt().hp")<tl)
    put(72,66);E("go(10);kingT=2;go(2)");print('쇼타임 끼어듦',E("JSON.stringify([!!robo,!!(callR&&callR.bd)])"));E("kingT=0;go(70)");print('그다음',E("JSON.stringify([!!robo,pl.level,callR&&callR.n])"))
    put(72,66);E("go(10);battN=1;drillN=1");print('타는 중 착암기',E("useDrill()"))
    E("robo=null;callR=null")
    for g in('gx_spin','gx_big','gx_flip','gx_loop','gx_twin'):
        E(f"skins.on.gx='{g}';gems={{}};flyReset();gainGem('red',72,pl.feet-26);")
        n=E("flyers.length")
        if not n:E("flyWrap(function(){gems.red=9})(0,72,pl.feet-26)")
        E("go(Math.round((GX[skins.on.gx].h-.07)*60))");pg.screenshot(path=f'/tmp/rb_{g}.png');E("go(50)");print(g,n,E("flyers.length"))
    E("loop=function(){};shopCat='fx';showShop()");W(700);print('오류',errs,E("JSON.stringify(errShow)"))

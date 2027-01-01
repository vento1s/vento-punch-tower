# 로봇 점프(v431): 진짜 손가락으로 꾹 + 반대쪽 탭. 거리·시간·착지 뒤 쉬는 시간, 그림 /tmp/rj_*.png
from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':360,'height':698},device_scale_factor=3,is_mobile=True,has_touch=True);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));E=lambda q:pg.evaluate('q=>__e(q)',q);W=pg.wait_for_timeout
    pg.goto('http://localhost:8765/index.html');W(1500)
    E("testMode=true;testBuff=false;for(const k of ['tap','aim','alt','walk','walk','walk','dash','dash','king'])learn(k);startGame0()");W(5000)
    E("roboBoard();robo.t=99;pl.x=pl.tx=14;window.__L=[];const u=roboJumpTick;roboJumpTick=function(d){const a=!!robo.jp;u(d);const c=!!robo.jp;if(a!==c)window.__L.push([c?'뜀':'착지',+gt.toFixed(2),Math.round(pl.x)])}")
    def ev(i,x,k):pg.evaluate("([i,x,k])=>{const t=document.elementFromPoint(x,600);t.dispatchEvent(new PointerEvent('pointer'+k,{bubbles:true,cancelable:true,pointerId:i,pointerType:'touch',clientX:x,clientY:600,isPrimary:i===1}))}",[i,x,k])
    ev(1,290,'down');W(260)
    for i in range(9):
        ev(2,70,'down');W(40);ev(2,70,'up');W(110)
    print('누르고 있는 손',E("JSON.stringify([...holds.values()].map(h=>[h.side,h.used]))"));ev(1,290,'up');print('연타 기록',E("JSON.stringify(window.__L)"))
    W(600);E("loop=function(){};step=function(){}");E("holds.set(1,{side:1,t:.5,c:0,used:false})")
    ims=[]
    for n,js in enumerate(["robo.jp=null;robo.jcd=0","robo.jcd=0;robo.jp={t:.08,x0:60,x1:90,d:1};pl.x=67","robo.jp.t=.17;pl.x=75","robo.jp.t=.27;pl.x=84","robo.jp=null;robo.jcd=RJ_CD-.02;pl.x=90","robo.jcd=.12"]):
        E("pl.x=pl.tx=60;"*(n==0)+js+";parts=[];shake=0;robo.hit=-9;render()");pg.screenshot(path=f'/tmp/rj_{n}.png');ims.append(Image.open(f'/tmp/rj_{n}.png'))
    print('오류',errs,E("JSON.stringify(errShow)"))
    w,h=ims[0].size;o=Image.new('RGB',(w*3,1150*2))
    for n,i in enumerate(ims):o.paste(i.crop((0,h-1150,w,h)),(n%3*w,n//3*1150))
    o.resize((w*3//2,1150)).save('/tmp/rj_all.png')

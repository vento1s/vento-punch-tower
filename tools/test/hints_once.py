# 설명 한 번만(v429): 보석 카드 한글 폭, 같은 아이템 두 번 먹기, 보스 도망 알림 없음. 그림은 /tmp/ho_*.png
from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();ims=[]
    for w,h,d in((360,698,3),(390,844,2),(384,832,2.8125)):
        pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=d);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));E=lambda q:pg.evaluate('q=>__e(q)',q);W=pg.wait_for_timeout
        pg.goto('http://localhost:8765/index.html');W(1500)
        E("testMode=true;testBuff=false;for(const k of ['tap','aim','alt','walk','walk','walk','dash','king'])learn(k);startGame0()");W(5000)
        for k in('red','yellow','purple','black','shoes'):
            E(f"gemBanner={{k:'{k}',t0:now()}}");W(600)
            r=E("(()=>{const c=cv.getBoundingClientRect(),e=gemDescEl.getBoundingClientRect(),ls=parseFloat(gemDescEl.style.letterSpacing);return [gemDescEl.style.fontSize,((e.left-c.left)/c.width*W).toFixed(1),((e.width-ls)/c.width*W).toFixed(1),ls]})()")
            print(w,k,r)
            if w==360:
                pg.screenshot(path=f'/tmp/ho_{k}.png');ims.append(Image.open(f'/tmp/ho_{k}.png'))
        if w==360:
            E("gemBanner=null;learned.told={}")
            T="JSON.stringify(pops.map(p=>p.t))"
            for it in('robo','glass','fire','drill','fuel','shield'):
                a=[]
                for i in(1,2):
                    E(f"pops=[];kingT=0;if(i2)0".replace('if(i2)0','0')+f";shieldN=0;drillN='{it}'==='batt'?1:0;battN=0;gasN=0;giveLoot({{k:'{it}'}},72,pl.feet-30)");a.append(E(T));W(50)
                print(it,a)
            print('저장',E("JSON.stringify(JSON.parse(localStorage.getItem('punchtower.learned')).told)"))
            E("window.__t=[];const o=btToast;btToast=function(h){window.__t.push(h)};ensureSlabs(106);hopTo(99)");W(900)
            E("(()=>{const s=slabs[100];s.hp=Math.floor(s.max*.6);monFleeCheck&&monFleeCheck(s)})()");W(2500)
            print('보스 층',E("JSON.stringify(Object.values(slabs).filter(s=>s&&s.mon).map(s=>s.n))"),'알림',E("JSON.stringify(window.__t)"))
        print('오류',errs);pg.close()
    H=sum(i.height//3 for i in ims[:1]);o=Image.new('RGB',(1080*3,660*2))
    for n,i in enumerate(ims):o.paste(i.crop((0,int(i.height*.24),1080,int(i.height*.24)+650)),(n%3*1080,n//3*660))
    o.resize((1620,660)).save('/tmp/ho_all.png')

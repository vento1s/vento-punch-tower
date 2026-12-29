# 배틀 방을 실제 버튼으로 드나들며 화면이 깨지지 않는지 검사 (먼저 sh tools/test/prep.sh)
from playwright.sync_api import sync_playwright
CHK="""(()=>{const c=ov.querySelector('.ezr'),r=c.getBoundingClientRect(),o=[];if(ov.scrollHeight>ov.clientHeight+1)o.push('scroll '+ov.scrollHeight+'/'+ov.clientHeight);
 const s=c.querySelector('.btst');if(s&&s.getBoundingClientRect().height<230)o.push('stage '+s.getBoundingClientRect().height);
 for(const e of c.querySelectorAll('button,p,.tg,.rmcode,.rmqr,.mrow b')){const k=e.getBoundingClientRect();if(k.width&&(k.left<r.left||k.right>r.right||k.bottom>r.bottom))o.push('out '+e.textContent.slice(0,12));}
 return [c.className,o]})()"""
bad=0
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[]
    def page(w,h):
        g=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True,device_scale_factor=2).new_page();g.on('pageerror',lambda e:er.append(str(e)));g.goto('http://localhost:8765/index.html');g.wait_for_timeout(900)
        for k in('story','story2','tut'):g.evaluate(f"localStorage.setItem('punchtower.{k}','1')")
        E=lambda s:g.evaluate('s=>__e(s)',s);E("playerName='수정사랑';showTitle();btLobby();0");g.wait_for_timeout(500);return g,E
    for w,h in((412,799),(360,640),(360,780),(416,860)):
        def ck(E,n,room):
            global bad
            c,o=E(CHK);ok=not o and (' b1' in c)==room;bad+=not ok;print(w,h,n,'OK' if ok else ('BAD',c,o))
        g,E=page(w,h);ck(E,'입구',False)
        g.click('[data-act=make]');g.wait_for_timeout(900);ck(E,'방 만들기',True)
        g.click('#go');g.wait_for_timeout(300);g.click('.bp[data-i="2"]');g.wait_for_timeout(500);ck(E,'봇 2',True);g.screenshot(path=f'/tmp/room_{w}_{h}.png')
        f,F=page(w,h);code=E("bt.code");f.fill('#btcode',code);f.click('[data-act=join]');f.wait_for_timeout(2500);ck(F,'친구 입장',True);ck(E,'방장 (친구 옴)',True);f.screenshot(path=f'/tmp/guest_{w}_{h}.png')
        f.click('[data-act=leave]');f.wait_for_timeout(500);ck(F,'친구 나감',False)
        g.bring_to_front();g.click('[data-act=leave]');g.wait_for_timeout(500);ck(E,'방장 나감',False);g.click('[data-act=make]');g.wait_for_timeout(700);ck(E,'다시 만들기',True)
        g.click('#go');g.wait_for_timeout(300);g.click('#go');g.wait_for_timeout(5500);E("btFinish(bt);0");g.wait_for_timeout(2500);g.click('[data-act=btlobby]');g.wait_for_timeout(600);ck(E,'한 판 뒤 방',True)
        g.close();f.close()
    print('오류',er,'문제',bad)

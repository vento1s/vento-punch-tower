# 타이틀 로고(v414): 움직임·메뉴 오가기·화면 크기 바꾸기 (먼저 sh tools/test/prep.sh)
from playwright.sync_api import sync_playwright
bad=0
def ok(n,c,x=''):
    global bad
    bad+=not c;print('OK ' if c else 'BAD',n,x)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[]
    g=b.new_context(viewport={'width':412,'height':799},has_touch=True,is_mobile=True,device_scale_factor=2.625).new_page();g.on('pageerror',lambda e:er.append(str(e)));g.goto('http://localhost:8765/index.html');g.wait_for_timeout(700)
    for k in('story','story2','tut'):g.evaluate(f"localStorage.setItem('punchtower.{k}','1')")
    E=lambda s:g.evaluate('s=>__e(s)',s);E("showTitle();0");g.wait_for_timeout(800)
    H=lambda:E("(()=>{const c=ov.querySelector('.ttl'),a=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let h=0,n=0;for(let i=0;i<a.length;i+=4){n+=a[i+3]>0;h=(h*31+a[i]+a[i+1]*3)|0;}return [h,n,c.width,TTL.d]})()")
    s=[H() for _ in range(8) if g.wait_for_timeout(400) is None];ok('그려짐',s[0][1]>20000,s[0]);ok('움직임',len({x[0] for x in s})>3)
    for a in('shop','rank','howto','settings'):
        g.click(f'[data-act={a}]');g.wait_for_timeout(500);E("showTitle();0");g.wait_for_timeout(500);ok(a+' 다녀와도 그대로',H()[1]>20000)
    g.set_viewport_size({'width':360,'height':640});g.wait_for_timeout(1200);ok('작은 화면에서 줄어듦',H()[3]<s[0][3],(H()[3],E('[innerWidth,innerHeight,ov.querySelector(".loadbtn")?1:0,ov.querySelector(".cabscr").getBoundingClientRect().height,menuBot()]')))
    r=E("(()=>{const q=s=>ov.querySelector(s).getBoundingClientRect();return [q('.dgo').top-q('.ttl').bottom,q('.ttl').top-q('.ahi').bottom]})()");ok('위아래 안 겹침',min(r)>0,r)
    print('오류',er,'문제',bad)

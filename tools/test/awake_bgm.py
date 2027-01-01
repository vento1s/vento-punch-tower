# 각성 기본 음악(v436) 시험
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required'])
    for name,pre,off in(('새 사람',None,0),('예전 기본',"{got:{top:['gi'],bot:['gi'],char:['d'],glove:['n'],lp:['mu_classic','gm_classic','max','shop']},on:{top:'gi',bot:'gi',char:'d',glove:'n',mbgm:'mu_classic',gbgm:'gm_classic',sbgm:'shop',xbgm:'max'}}",0),('직접 비운 사람',"{got:{top:['gi'],bot:['gi'],char:['d'],glove:['n'],lp:['max']},on:{top:'gi',bot:'gi',char:'d',glove:'n',xbgm:'none'}}",0),('인터넷 없음',None,1)):
        c=b.new_context(viewport={'width':360,'height':698});g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));req=[];g.on('request',lambda r:'bgm' in r.url and req.append(r.url.split('/')[-1]))
        if off:c.route('**/art/bgm/**',lambda r:r.abort())
        if pre:g.add_init_script(f"if(!localStorage.getItem('punchtower.skins'))localStorage.setItem('punchtower.skins',JSON.stringify({pre}))")
        g.goto('http://localhost:8765/index.html');g.wait_for_timeout(1200);E=lambda s:g.evaluate('s=>__e(s)',s);W=g.wait_for_timeout
        print('==',name,'꽂힌 것',E("skins.on.xbgm"),'켤 때 받은 것',req)
        E("for(const k in SKILL_AT)learned.got[k]=1;for(const k of ['tap','aim','alt','walk','walk','walk','dash','dash','king'])learn(k);initAudio();testMode=true;testBuff=false;startGame0()");W(6000)
        st=lambda:E("lpTick(bgm);JSON.stringify([bgm.kind,bgm.id,bgm.src?+bgm.pos.toFixed(1):null])")
        print('게임 중',st(),'받음',req);E("kingLevel=6;kingT=0;0");W(1000);a=st();E("bgmStop();bgmStart(gameTrack());0");W(700);b2=st();E("kingLevel=0;0");W(500);m=st();E("kingLevel=6;0");W(600);print('각성',a,'| 멈췄다 이어서',b2,'| 끝나면',m,'| 다시 각성',st(),'오류',er)
        if pre and "'max'}" in pre:E("skins.on.xbgm='max';saveSkins();0");g.reload();W(1000);print('직접 MAX POWER로 되돌리면 유지',E("skins.on.xbgm"))
        c.close()

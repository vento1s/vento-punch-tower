# 주크박스(DJ 부스)를 실제 버튼으로 시험 (먼저 sh tools/test/prep.sh)
from playwright.sync_api import sync_playwright
bad=0
def ok(n,c,x=''):
    global bad
    bad+=not c;print('OK ' if c else 'BAD',n,x)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required']);er=[]
    for w,h in((412,799),(360,640),(416,860)):
        g=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True,device_scale_factor=2).new_page();g.on('pageerror',lambda e:er.append(str(e)));g.goto('http://localhost:8765/index.html');g.wait_for_timeout(900)
        for k in('story','story2','tut'):g.evaluate(f"localStorage.setItem('punchtower.{k}','1')")
        E=lambda s:g.evaluate('s=>__e(s)',s);E("playerName='수정사랑';goldBank=2000;initAudio();showTitle();showShop();0");g.wait_for_timeout(500)
        S=lambda:E("[skins.on.mbgm,skins.on.gbgm,skins.on.xbgm,skins.on.sbgm,bgm&&bgm.id,goldBank]");T=lambda s,t=500:(g.click(s),g.wait_for_timeout(t))
        ok('음악 탭 없음',not E("!!ov.querySelector('[data-act=cat_music]')"));g.screenshot(path=f'/tmp/q0_{w}.png');T('[data-act=cat_sell]');ok('팔기 탭에도 버튼',E("!!ov.querySelector('.jukeb')&&!!ov.querySelector('[data-act=cat_etc]')"));g.screenshot(path=f'/tmp/q4_{w}.png');T('[data-act=cat_shoe]');
        o=E("(()=>{const t=ov.querySelector('.sht').lastElementChild.getBoundingClientRect(),j=ov.querySelector('.jukeb').getBoundingClientRect(),h=ov.querySelector('.neoh').getBoundingClientRect();return [j.left-t.right,h.bottom-j.bottom]})()");ok('제목·간판과 안 겹침',o[0]>=4 and o[1]>=1,o)
        T('.jukeb');ok('주크박스 화면',E("ov.querySelector('.sht').textContent")=='JUKEBOX' and E("!ov.querySelector('.shoptabs,.shpanel,.jukeb')"));ok('처음',E("ov.querySelectorAll('canvas[data-dk]').length")==4,S())
        T('[data-act=dk_mbgm]',900);ok('메뉴 고르기',E("lpSel")=='mbgm' and S()[4]=='mu_classic',S());g.screenshot(path=f'/tmp/q1_{w}.png')
        T('[data-act=it_lp_mu_classic]');ok('빼기',S()[0]=='none' and S()[4]=='none',S())
        T('[data-act=it_lp_max]');ok('바꿔 꽂기',S()[0]=='max' and S()[4]=='max',S())
        T('[data-act=dk_gbgm]',900);T('[data-act=it_lp_gm_climb]');ok('미리듣기',S()[4]=='gm_climb' and S()[1]=='gm_classic',S());g.screenshot(path=f'/tmp/q2_{w}.png')
        T('[data-act=it_lp_gm_climb]');g.locator('.shconf button').last.click();g.wait_for_timeout(700);ok('사면 바로 꽂힘',S()[1]=='gm_climb' and S()[5]==1200,S())
        T('[data-act=dk_sbgm]',900);T('[data-act=it_lp_shop]');T('[data-act=dk_xbgm]',900);T('[data-act=it_lp_lp_awake]');ok('상점·각성 비우기',S()[2:4]==['none','none'],S());g.screenshot(path=f'/tmp/q3_{w}.png')
        o=E("(()=>{const c=ov.querySelector('.ezr').getBoundingClientRect();return [...ov.querySelectorAll('.djt span,.djt b,.lpv b,.lpv small,.lpt,.lpby')].filter(e=>e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!='inline'||e.getBoundingClientRect().right>c.right).map(e=>e.textContent)})()");ok('글씨 안 넘침',not o,o)
        E("kingLevel=6;0");ok('각성이 비면 게임 음악 계속',E("gameTrack()")=='game');E("skins.on.xbgm='max';0");ok('각성 꽂으면 바뀜',E("gameTrack()")=='max');E("skins.on.xbgm='none';kingLevel=0;0")
        T('[data-act=back]',700);ok('뒤로 = 보던 상점 탭',E('shopCat')=='shoe' and E("!!ov.querySelector('.jukeb')") and S()[4]=='none',S());T('.jukeb');g.go_back();g.wait_for_timeout(500);ok('폰 뒤로 = 상점',E("!!ov.querySelector('.jukeb')") and E('shopCat')=='shoe');T('[data-act=back]');ok('한 번 더 뒤로 = 타이틀',E("!ov.querySelector('.ezr.shop')"));g.reload();g.wait_for_timeout(900);ok('다시 켜도 그대로',E("[skins.on.mbgm,skins.on.gbgm,skins.on.xbgm,skins.on.sbgm]")==['max','gm_climb','none','none'])
        g.close()
    print('오류',er,'문제',bad)

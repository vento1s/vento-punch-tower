from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
    pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(1500)
    pg.evaluate('__e("goldBank=1021;playerName=\'김주먹\';pstats={plays:137,secs:15230,rkSum:1200,rkN:100};skins.got.top.push(\'hood\');showShop()")');pg.wait_for_timeout(700)
    pg.evaluate('__e("window.__mark=ov.querySelector(\'.neoh\');ov.scrollTop=200")')
    pg.click('[data-act="it_top_hood"]');pg.wait_for_timeout(400)
    print('same head', pg.evaluate('__e("window.__mark===ov.querySelector(\'.neoh\')")'),'scroll',pg.evaluate('__e("ov.scrollTop")'),'modal',pg.evaluate('__e("!!ov.querySelector(\'.shcolm\')")'))
    pg.click('.shcolm [data-x="close"]');pg.wait_for_timeout(300)
    pg.evaluate('__e("ov.scrollTop=0")');pg.wait_for_timeout(100);pg.screenshot(path='/tmp/s1.png')
    pg.click('[data-act="cat_bot"]');pg.wait_for_timeout(300);pg.click('[data-act="cat_sell"]');pg.wait_for_timeout(300);pg.click('[data-act="cat_top"]');pg.wait_for_timeout(300)
    print('head still', pg.evaluate('__e("window.__mark===ov.querySelector(\'.neoh\')")'))
    print(errs)

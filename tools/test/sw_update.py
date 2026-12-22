# two versions served from one folder: visit old, deploy new, cold start again
import asyncio,shutil,subprocess,sys,os,re
from playwright.async_api import async_playwright as P
SRC='/home/claude/vento-punch-tower';D='/tmp/swt'
def deploy(n):
  subprocess.run(['rsync','-a','--delete','--exclude','.git',SRC+'/',D+'/'],check=True) if shutil.which('rsync') else (shutil.rmtree(D,ignore_errors=True),shutil.copytree(SRC,D,ignore=shutil.ignore_patterns('.git')))
  for f,pat in(('sw.js',r'punch-tower-v\d+'),('index.html',r'v\d+ \| ')):
    s=open(f'{D}/{f}').read();s=re.sub(pat,('punch-tower-v%d'%n) if f=='sw.js' else 'v%d | '%n,s);open(f'{D}/{f}','w').write(s)
deploy(900);srv=subprocess.Popen([sys.executable,'-m','http.server','8799','-d',D],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
async def main():
  await asyncio.sleep(1)
  async with P() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844});await c.add_init_script("try{localStorage.setItem('punchtower.story','1')}catch(e){}")
    async def openp():
      g=await c.new_page();n=[];g.on('domcontentloaded',lambda _:n.append(1));await g.goto('http://localhost:8799/');return g,n
    ver="()=>(document.documentElement.innerHTML.match(/v(\\d+) \\| /)||[])[1]"
    g,n=await openp();await g.wait_for_timeout(4000);await g.close()
    g,n=await openp();await g.wait_for_timeout(3000);print('same version, loads:',len(n));await g.close()
    deploy(901);g,n=await openp();await g.wait_for_timeout(6000);print('cold start after update: ver',await g.evaluate(ver),'loads:',len(n),'(want 1)')
    await g.evaluate("()=>document.getElementById('startbtn').click()") if 0 else await g.locator('#startbtn').click(force=True)
    await g.wait_for_timeout(6000)
    print('PUSH pressed, loads still:',len(n))
    await g.evaluate("()=>{for(const k of ['story','tut'])localStorage.setItem('punchtower.'+k,'1')}")
    st=lambda:g.evaluate("()=>[!!document.querySelector('#ov .cab'),!!document.querySelector('#startbtn'),!!document.querySelector('#ov .shop'),document.getElementById('ov').innerText.slice(0,60)]")
    print('screen',await st());await g.screenshot(path='/tmp/sw1.png')
    deploy(902);await g.evaluate("()=>navigator.serviceWorker.getRegistration().then(r=>r.update())");await g.wait_for_timeout(6000)
    print('left open then update: ver',await g.evaluate(ver),'loads',len(n),'[title,push,shop]',await st());await g.screenshot(path='/tmp/sw.png')
    for sel in ('.pstart','[data-act=press]','[data-act=start]'):pass
    print(await g.evaluate("()=>[...document.querySelectorAll('#ov [data-act],#ov button')].map(b=>(b.dataset.act||'-')+':'+b.innerText.slice(0,12)).join(' | ')"))
    await g.evaluate("()=>{const b=document.querySelector('#ov [data-act=shop],#ov [data-act=skins],#ov [data-act=skin]');b&&b.click()}");await g.wait_for_timeout(1000);print('shop open',await st());k=len(n)
    deploy(903);await g.evaluate("()=>navigator.serviceWorker.getRegistration().then(r=>r.update())");await g.wait_for_timeout(5000);print('in shop during update: extra loads',len(n)-k,await st())
    await g.locator('#ov .shx').first.click();await g.wait_for_timeout(3000);print('back to title: extra loads',len(n)-k,'ver',await g.evaluate(ver),await st())
    await b.close()
try:asyncio.run(main())
finally:srv.kill()

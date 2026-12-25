# v397 coin slot sounds -> art/sfx/coin.mp3 (one file, pieces at fixed times; the owner's pick 5: a real coin, then an 8-bit chirp)
# run: python3 tools/make_coin_sfx.py art/sfx/coin.mp3
import numpy as np, subprocess, sys
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=44100
def out(T): return np.zeros(int(SR*T))
def add(o,s,t,g=1):
    s=s.copy();k=min(len(s)//3,1300);s[-k:]*=np.linspace(1,0,k)
    i=int(t*SR);n=min(len(s),len(o)-i)
    if n>0:o[i:i+n]+=s[:n]*g
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
# coin: free round plate modes, each split in two close tones (a real coin beats a little)
CM=[(1,1,1),(1.73,.55,.75),(2.32,.7,.6),(3.9,.35,.4),(4.12,.3,.35)]
def ring(rng,f0=4300,dec=.16,hard=1,T=None):
    T=T or dec*6;t=np.arange(int(SR*T))/SR;s=np.zeros_like(t)
    for r,a,d in CM:
        f=f0*r*rng.uniform(.994,1.006)
        if f>17000: continue
        a*=rng.uniform(.6,1.2)*(hard if r>1.5 else 1);td=dec*d
        for k in (1,1+rng.uniform(.002,.006)): s+=a*.5*np.sin(2*np.pi*f*k*t+rng.uniform(0,6.28))*np.exp(-t/td)
    n=int(.0015*SR);s[:20]*=np.linspace(0,1,20)
    s[:n]+=rng.normal(0,.5,n)*np.exp(-np.arange(n)/(n/4))*hard
    return s
# thin steel chute / box wall the coin hits
def panel(rng,fs,dec,T=.3,noise=.4):
    t=np.arange(int(SR*T))/SR;s=np.zeros_like(t)
    for f in fs:
        s+=rng.uniform(.5,1)*np.sin(2*np.pi*f*rng.uniform(.98,1.02)*t+rng.uniform(0,6))*np.exp(-t/(dec*rng.uniform(.6,1.2)*(fs[0]/f)**.4))
    n=len(t);s+=noise*bp(rng.normal(0,1,n),fs[0],min(fs[-1]*2,9000))*np.exp(-t/.006);return s/len(fs)**.5
CH=[820,1340,1980,2750,3900];BOX=[190,310,470,760,1150];LEV=[520,980,1720,2600]
def hit(o,rng,t,v,f0=4300,dec=.1,wall=CH,wd=.03):
    add(o,ring(rng,f0,dec,.6+.6*v),t,.55*v);add(o,panel(rng,wall,wd),t,.55*v)
def scrape(rng,T,lo=2500,hi=9000):
    n=int(T*SR);t=np.linspace(0,1,n);x=bp(rng.normal(0,1,n),lo,hi)*np.sin(np.pi*t)**.7
    return x*(.6+.4*np.sign(np.sin(2*np.pi*np.cumsum(90+60*t)/SR)))
def slot(o,rng,t):  # coin edge into the slit
    add(o,scrape(rng,.05),t,.22);hit(o,rng,t+.045,.55,4700,.05,LEV,.018)
def tail(o,mix=.16):
    r=np.random.default_rng(9);y=np.zeros_like(o)
    for k in range(14):
        d=int(SR*r.uniform(.004,.055));y[d:]+=o[:-d]*r.uniform(-1,1)*np.exp(-d/SR/.03)
    return o+mix*sosfilt(butter(1,5000,'low',fs=SR,output='sos'),y)
def thunk(rng,g=1):return panel(rng,BOX,.07,.4,.5)*g
def settle(o,rng,t,n,v,gap,f=4300,dec=.14,wall=CH):
    for i in range(n):
        hit(o,rng,t,v,f*rng.uniform(.97,1.03),dec,wall);t+=gap;gap*=.68;v*=.66

def pip(f,d):  # the chirp's own voice: a 25% pulse
    t=np.arange(int(d*SR))/SR;s=np.where((t*f)%1<.25,1.,-1.);s-=s.mean();s*=np.exp(-t/(.03+d*.22));s[:40]*=np.linspace(0,1,40);s[-900:]*=np.linspace(1,0,900);return s
def coin_in(seed,f):  # the instant you hit: coin smacks the slit, then two ticks down the chute
    r=np.random.default_rng(seed);o=out(.3);add(o,scrape(r,.05),0,.2);hit(o,r,.0,1.0,f,.06,LEV,.02);hit(o,r,.075+r.uniform(-.01,.01),.5,f*1.02,.05);hit(o,r,.14+r.uniform(-.012,.012),.38,f*.99,.045);return tail(o)
def land(seed,f):  # drops in the box, short so a mash stays crisp
    r=np.random.default_rng(seed);o=out(.36);settle(o,r,0,3,1.0,.06,f,.085);add(o,thunk(r),0,.75);return tail(o)
def end():  # pick 5's own ending without the notes
    r=np.random.default_rng(3);o=out(.8);settle(o,r,0,4,1.0,.08,4250,.14);add(o,thunk(r),0,.6);return tail(o)
P=[('in0',coin_in(3,4400)),('in1',coin_in(7,4620)),('in2',coin_in(12,4250)),('in3',coin_in(21,4520)),('land0',land(4,4250)),('land1',land(9,4450)),('land2',land(15,4100)),('end',end()),('pip',pip(784,.11)),('long',pip(784,.36))]
at=.1;al=[];info=[]
al.append(np.zeros(int(.1*SR)))
for k,o in P:
    if k not in('pip','long'):o=sosfilt(butter(2,110,'high',fs=SR,output='sos'),o);o=np.tanh(o/np.abs(o).max()*1.5)
    o=o/np.abs(o).max()*.85;o[-800:]*=np.linspace(1,0,800);d=len(o)/SR;gap=np.zeros(int(.06*SR));info.append((k,round(at,4),round(d,3)));al+=[o,gap];at+=(len(o)+len(gap))/SR
if __name__=='__main__':
    w=np.concatenate(al);wavfile.write('/tmp/coin.wav',SR,(w*32767).astype(np.int16));subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/coin.wav','-ac','1','-b:a','128k',sys.argv[1]],check=True)
    print('{'+','.join(f'{k}:[{a},{d}]' for k,a,d in info)+'}')

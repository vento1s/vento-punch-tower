# v425 gem effects -> art/sfx/gem.mp3: five glass voices, each = one blow (played up a ladder of notes in the game), the shatter, the spin-and-sparkle
# run: python3 tools/make_gem_sfx.py art/sfx/gem.mp3   (times must match GX_SND in index.html: voice v starts at .1+(v-1)*2.2, blow +0, shatter +.62, spin +1.02)
import numpy as np,subprocess,base64
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=44100
def bp(x,lo,hi):return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def add(o,s,t,g=1):
    i=int(t*SR);n=min(len(s),len(o)-i)
    if n>0:o[i:i+n]+=s[:n]*g
def modes(rng,f0,M,dec,click=.5,beat=.0015):
    T=min(1.4,dec*7);t=np.arange(int(SR*T))/SR;s=np.zeros_like(t)
    for r,a,d in M:
        f=f0*r*rng.uniform(.997,1.003)
        if f>16500:continue
        for k in(1,1+beat):s+=a*.5*np.sin(2*np.pi*f*k*t+rng.uniform(0,6.28))*np.exp(-t/(dec*d))
    s[:12]*=np.linspace(0,1,12);n=int(.003*SR);s[:n]+=bp(rng.normal(0,1,n*4),5000,14000)[:n]*np.exp(-np.arange(n)/(n/4))*click
    k=min(len(s)//3,1500);s[-k:]*=np.linspace(1,0,k);return s
WINE=[(1,1,1),(2.32,.7,.6),(4.25,.45,.38),(6.63,.3,.25),(9.38,.2,.16)]
MARB=[(1,1,1),(1.52,.5,.7),(2.68,.6,.5),(3.9,.4,.35)]
BELL=[(1,1,1),(2,.5,.7),(3.01,.45,.55),(4.17,.3,.4),(5.4,.2,.3)]
BOTT=[(1,.8,.7),(1.83,.9,.8),(2.9,.8,.6),(4.4,.6,.45),(6.1,.4,.3)]
PENT=[1,9/8,5/4,3/2,5/3,2]
def one(v,h,rng):
    """h = 1..5: which blow"""
    o=np.zeros(int(SR*1.5));p=PENT[h-1]
    if v==1:add(o,modes(rng,1950*p,WINE,.2),0)
    if v==2:
        add(o,modes(rng,3100*p,MARB,.07,1.1),0,1);add(o,modes(rng,3350*p,MARB,.05,.8),.055,.55);add(o,modes(rng,3500*p,MARB,.04,.6),.092,.3)
    if v==3:add(o,modes(rng,2350*p,BELL,.34,.25,.003),0,.9);add(o,modes(rng,2350*p*1.5,BELL,.25,.1,.003),.03,.4)
    if v==4:add(o,modes(rng,1500*p,BOTT,.085,1.3),0,1.1)
    if v==5:
        add(o,modes(rng,2300*p,WINE,.09,1.1),0,.9)
        for i in range(5+h):add(o,modes(rng,rng.uniform(3800,7600),MARB,.035,.5),.02+rng.exponential(.045),rng.uniform(.18,.4))
    return o
def shatter(v,rng):
    o=np.zeros(int(SR*1.5))
    n={1:7,2:6,3:4,4:9,5:18}[v]
    for i in range(n):add(o,modes(rng,rng.uniform(3000,8200),MARB,rng.uniform(.03,.07),.6),.01+rng.exponential(.07),rng.uniform(.15,.4))
    return o
def spin(v,rng,T):
    """a light shimmer while it turns, then the 'ting' on the sparkle"""
    o=np.zeros(int(SR*1.8));tt={1:.47,2:.48,3:.48,4:.54,5:.5}[v]
    k={1:5,2:6,3:6,4:8,5:9}[v]
    for i in range(k):
        q=i/(k-1);f=(1568*2**(q*1.0));add(o,modes(rng,f,BELL,.05,.05),.08+q*(tt-.14),.16+.1*q)
    add(o,modes(rng,{1:3136,2:2637,3:3520,4:3136,5:3951}[v],BELL,.32,.3,.004),tt,.75)
    if v in(2,5):add(o,modes(rng,{2:3951,5:5274}[v],BELL,.25,.2,.004),tt+.07,.5)
    return o

if __name__=='__main__':
    import sys
    norm=lambda x,p:x*p/max(1e-6,abs(x).max())
    def cut(x,T):
        x=x[:int(T*SR)].copy();k=int(.05*SR);x[-k:]*=np.linspace(1,0,k);return x
    o=np.zeros(int(SR*(.1+5*2.2+.1)))
    for v in range(1,6):
        t=.1+(v-1)*2.2;rng=np.random.default_rng(7+v)
        add(o,cut(norm(one(v,1,rng),.8),.58),t);add(o,cut(norm(shatter(v,rng),.7),.36),t+.62);add(o,cut(norm(spin(v,rng,0),.75),1.12),t+1.02)
    wavfile.write('/tmp/gem.wav',SR,(o*32767).astype('<i2'))
    subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/gem.wav','-c:a','libmp3lame','-b:a','96k',sys.argv[1]],check=True)

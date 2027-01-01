import numpy as np
from scipy.signal import lfilter,butter,sosfilt,fftconvolve
SR=44100;rng=np.random.default_rng(7)
def hz(m):return 440*2**((m-69)/12)
def filt(x,f,kind,o=2):return sosfilt(butter(o,np.array(f)/(SR/2),kind,output='sos'),x)
def peak(x,f,g,q):
    A=10**(g/40);w=2*np.pi*f/SR;a=np.sin(w)/2/q;b0,b1,b2,a0,a1,a2=1+a*A,-2*np.cos(w),1-a*A,1+a/A,-2*np.cos(w),1-a/A
    return lfilter([b0/a0,b1/a0,b2/a0],[1,a1/a0,a2/a0],x)
T=lambda d:np.arange(int(d*SR))/SR
class Trk:
    def __init__(s,sec):s.n=int(sec*SR);s.b=np.zeros((2,s.n+SR*6))
    def put(s,x,at,v=1,pan=0):
        i=int(round(at*SR));x=np.atleast_2d(x);l=min(x.shape[1],s.b.shape[1]-i)
        if l<=0:return
        g=(np.cos((pan+1)*np.pi/4)*1.414,np.sin((pan+1)*np.pi/4)*1.414)
        for c in(0,1):s.b[c,i:i+l]+=x[min(c,x.shape[0]-1),:l]*v*g[c]
    def loop(s):o=s.b[:,:s.n].copy();t=s.b[:,s.n:];l=min(t.shape[1],s.n);o[:,:l]+=t[:,:l];return o # 꼬리를 앞에 이어 붙여 끊김 없이 반복
# ---- 드럼
def kick(hard=1):
    t=T(.34);f=46+170*np.exp(-t*38)+900*np.exp(-t*260);x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9.5);c=filt(rng.standard_normal(len(t)),[2500,7000],'band')*np.exp(-t*240)*.9
    return np.tanh((x*1.7+c*hard)*1.6)*.85
def snare():
    t=T(.42);b=(np.sin(2*np.pi*(188*t+22*(1-np.exp(-t*60))/10))*np.exp(-t*22)+.5*np.sin(2*np.pi*331*t)*np.exp(-t*34));n=rng.standard_normal((2,len(t)));n=np.array([filt(q,[1100,11000],'band') for q in n])
    return np.tanh((b*1.1+n*.95*(np.exp(-t*17)+.35*np.exp(-t*60)))*1.9)*.72
def hat(o=False):
    t=T(.3 if o else .07);n=filt(rng.standard_normal(len(t)),7500,'high',4);m=sum(np.sign(np.sin(2*np.pi*f*t)) for f in(3170,4211,5437,6803,8123))*.12;return (n*.6+filt(m,7000,'high'))*np.exp(-t*(11 if o else 65))*.5
def crash(d=2.4):
    t=T(d);n=rng.standard_normal((2,len(t)));m=sum(np.sin(2*np.pi*f*t+i) for i,f in enumerate((2211,3377,4519,5903,7411,8837)))*.1
    return np.array([filt(q+m,2600,'high') for q in n])*(np.exp(-t*2.1)+.6*np.exp(-t*14))*.34
def tom(m):
    t=T(.4);f=hz(m)*(1+.9*np.exp(-t*26));return np.tanh((np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)*1.5+filt(rng.standard_normal(len(t)),[400,3000],'band')*np.exp(-t*60)*.5)*1.4)*.8
def riser(d):
    t=T(d);n=rng.standard_normal((2,len(t)));o=np.zeros_like(n);S=2048
    for i in range(0,len(t),S):
        u=i/len(t)
        o[:,i:i+S]=np.array([filt(np.r_[q[max(0,i-800):i],q[i:i+S]],min(9000,400*20**u),'high')[min(800,i):] for q in n])
    return o*(t/d)**2*.3
def impact():
    t=T(2.2);f=30+70*np.exp(-t*7);return np.tanh(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*2.4)*1.8)*.9
# ---- 현: 진짜 줄 튕기는 방식(Karplus-Strong)
_ks={}
def string(m,d,mute,seed):
    k=(round(m,3),round(d,3),mute,seed)
    if k in _ks:return _ks[k]
    f=hz(m);N=int(SR/f);n=int(d*SR*1.03)+64;r=np.random.default_rng(seed*1000+int(m*10));ex=np.zeros(n);p=r.uniform(-1,1,N);p=lfilter([.5,.5],[1],p);p=p-np.roll(p,int(N*.13));ex[:N]=p
    g=(.93 if mute else .9975)**(1 if f>160 else 1);a=np.zeros(N+2);a[0]=1;a[N]=-.5*g;a[N+1]=-.5*g;y=lfilter([1],a,ex)
    if mute:y=filt(y,1500,'low')*1.5
    ratio=f/(SR/(N+.5));y=np.interp(np.arange(0,n-2,ratio)[:int(d*SR)],np.arange(n),y);e=np.ones(len(y));q=min(len(y),300);e[-q:]=np.linspace(1,0,q);_ks[k]=y*e;return _ks[k]
def cab(x):
    x=filt(x,85,'high');x=peak(x,120,3,1);x=peak(x,420,-4,1);x=peak(x,2300,5,1);return filt(x,5200,'low',4)
def amp(x,drive):
    x=filt(x,140,'high',1);x=peak(x,800,5,.7);y=np.tanh(x*drive+.12)-np.tanh(.12);y=np.tanh(filt(y,90,'high')*2.2);return cab(y)
# ---- 신스
def osc(m,d,kind='saw',det=0,ph=None,vib=0,slide=None):
    t=T(d);mm=np.full(len(t),float(m))
    if slide is not None:mm=slide+(m-slide)*np.minimum(1,t/.045)
    if vib:mm=mm+vib*np.sin(2*np.pi*5.8*t)*np.clip((t-.14)/.15,0,1)
    f=440*2**((mm+det-69)/12);p=(np.cumsum(f)/SR+(rng.random() if ph is None else ph))%1;dt=f/SR
    def blep(p):
        o=np.zeros_like(p);a=p<dt;q=p[a]/dt[a];o[a]=q+q-q*q-1;b=p>1-dt;q=(p[b]-1)/dt[b];o[b]=q*q+q+q+1;return o
    saw=lambda p:2*p-1-blep(p)
    if kind=='saw':return saw(p)
    w=.5 if kind=='sq' else .25;return (saw(p)-saw((p+w)%1))*.7
def env(n,a,r,s=1,dec=0):
    t=np.arange(n)/SR;e=np.minimum(1,t/max(a,1e-4))
    if dec:e=e*(s+(1-s)*np.exp(-t*dec))
    k=min(n,int(r*SR));e[-k:]*=np.linspace(1,0,k);return e
def sup(m,d,n=7,w=.16,**k):
    o=np.zeros((2,int(d*SR)))
    for i in range(n):
        u=(i/(n-1)*2-1);x=osc(m,d,'saw',u*w,**k);p=u*(1 if i%2 else -1)*.8;o[0]+=x*(1-p)/2;o[1]+=x*(1+p)/2
    return o/n*2.2
def rev(x,d=1.6,pre=.018,lo=300,hi=6500):
    n=int(d*SR);t=np.arange(n)/SR;r=np.random.default_rng(3);out=np.zeros_like(x)
    for c in(0,1):
        ir=r.standard_normal(n)*np.exp(-t*6.9/d);ir=filt(filt(ir,lo,'high'),hi,'low');ir/=np.sqrt((ir**2).sum());ir=np.r_[np.zeros(int(pre*SR)),ir];y=fftconvolve(x[c],ir);L=x.shape[1];out[c]=y[:L];q=y[L:];out[c,:min(L,len(q))]+=q[:L]
    return out
def delay(x,s,fb=.38,n=5):
    o=np.zeros_like(x);d=int(s*SR)
    for i in range(1,n+1):
        y=np.roll(x,d*i,1)*fb**(i-1);o+=y if i%2 else y[::-1]
    return np.array([filt(filt(q,350,'high'),5200,'low') for q in o])
def duck(n,times,amt,rel):
    g=np.ones(n);L=int(rel*SR);c=1-amt*(1-np.linspace(0,1,L))**1.6
    for t in times:
        i=int(t*SR);m=min(L,n-i)
        if m>0:g[i:i+m]=np.minimum(g[i:i+m],c[:m])
    return g
def master(x,lufs=-11):
    from scipy.ndimage import minimum_filter1d,uniform_filter1d
    x=np.array([filt(q,28,'high') for q in x]);x/=np.sqrt((x**2).mean())*6
    r=np.sqrt(uniform_filter1d((x**2).mean(0),int(.02*SR),mode='wrap'));th=.19;g=np.where(r>th,(th/np.maximum(r,1e-9))**.34,1);g=uniform_filter1d(g,int(.03*SR),mode='wrap');x=x*g
    x=np.array([peak(peak(peak(peak(q,50,-6,.7),650,3.5,.5),2200,3,.6),9000,2.5,.6) for q in x]);x=np.tanh(x*1.45)
    a=np.abs(x).max(0);g=np.minimum(1,.84/np.maximum(a,1e-9));g=minimum_filter1d(g,220,mode='wrap');g=uniform_filter1d(g,220,mode='wrap');return np.clip(x*g,-.93,.93)
def save(x,p):
    import wave;w=wave.open(p,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x.T*32767).astype('<i2').tobytes());w.close()

from eng import *
import eng
TK=1/60
def steps(e):return np.round(np.clip(e,0,1)*15)/15          # 음량 16단계
def tick(d,fn):                                             # 1초 60번만 바뀌는 오락기식 변화
    n=int(d*SR);i=(np.arange(n)/SR/TK).astype(int);v=np.array([fn(j*TK) for j in range(i[-1]+1)]) if n else np.zeros(0);return v[i]
def pulse(m,d,w=.25):                                       # m: 음높이(배열 가능)
    n=int(d*SR);f=hz(np.broadcast_to(m,(n,)));p=(np.cumsum(f)/SR)%1;dt=f/SR
    def s(p):
        o=2*p-1;a=p<dt;q=p[a]/dt[a];o[a]-=q+q-q*q-1;b=p>1-dt;q=(p[b]-1)/dt[b];o[b]-=q*q+q+q+1;return o
    return (s(p.copy())-s((p+w)%1))*.6
def tri(m,d):
    n=int(d*SR);p=(np.cumsum(hz(np.broadcast_to(m,(n,))))/SR)%1;return np.round((1-4*abs(p-.5))*7.5)/7.5   # 계단 삼각파
_l=np.zeros(32767);_r=1
for _i in range(32767):_l[_i]=1-2*(_r&1);_b=(_r^(_r>>1))&1;_r=(_r>>1)|(_b<<14)
def lf(d,rate,short=False):                                 # 오락기 잡음(LFSR)
    n=int(d*SR);r=np.broadcast_to(rate,(n,));i=np.cumsum(r/SR).astype(int);return (_l[:93] if short else _l)[i%(93 if short else 32767)]
def st2(x):return np.array([x,x])
def kick(hard=1):
    d=.16;return tri(tick(d,lambda t:max(26,69-t*520)),d)*steps(tick(d,lambda t:1-t*5.5))*1.15+lf(d,14000)*steps(tick(d,lambda t:.55 if t<.017 else 0))*.5*hard
def snare():
    d=.2;return st2(lf(d,tick(d,lambda t:15000 if t<.03 else 9500))*steps(tick(d,lambda t:np.exp(-t*17)))*.75+tri(tick(d,lambda t:62-t*190),d)*steps(tick(d,lambda t:1-t*11))*.75)
def hat(o=False):
    d=.16 if o else .05;return lf(d,26000)*steps(tick(d,lambda t:np.exp(-t*(14 if o else 60))))*.42
def crash(d=1.2):
    d=min(d,1.2);return st2(lf(d,tick(d,lambda t:22000-9000*t))*steps(tick(d,lambda t:np.exp(-t*3.6)))*.5)
def tom(m):
    d=.15;return tri(tick(d,lambda t:m+14-t*150),d)*steps(tick(d,lambda t:1-t*5))*1.1+lf(d,7000)*steps(tick(d,lambda t:.3-t*3))*.5
def riser(d):return st2(lf(d,tick(d,lambda t:1500*14**(t/d)))*steps(tick(d,lambda t:.55*(t/d)**1.5))*.55+pulse(tick(d,lambda t:52+36*(t/d)+(12 if int(t/TK)%4>1 else 0)),d,.125)*steps(tick(d,lambda t:.5*(t/d)**1.5))*.3)
def impact():
    d=.6;return lf(d,tick(d,lambda t:max(700,6000-9000*t)))*steps(tick(d,lambda t:np.exp(-t*6)))*.6+tri(tick(d,lambda t:max(20,57-t*80)),d)*steps(tick(d,lambda t:1-t*1.8))
def string(m,d,mute,seed):
    o=seed%10
    if o==2:return np.zeros(int(d*SR))
    d2=min(d,.055) if mute else d;w=.5 if mute else .25 if seed<20 else .125
    x=pulse(m+12,d2,w)*steps(tick(d2,(lambda t:.9-t*9) if mute else (lambda t:.35+.6*np.exp(-t*9))));return x
def amp(x,drive):return x
def osc(m,d,kind='saw',det=0,ph=None,vib=0,slide=None):
    f=lambda t:(m if slide is None or t>=.033 else slide+(m-slide)*.5)+det+(vib*np.sign(np.sin(2*np.pi*7.5*t)) if t>.13 else 0)
    if kind=='saw':return pulse(tick(d,f),d,.25)
    return pulse(tick(d,f),d,.5 if kind=='sq' else .125)
def sup(m,d,n=7,w=.16,vib=0,slide=None):
    f=lambda t:(m if slide is None or t>=.033 else slide+(m-slide)*.5)+(vib*np.sign(np.sin(2*np.pi*7.5*t)) if t>.13 else 0);a=tick(d,f)
    u=pulse(a,d,.5);v=pulse(a,d,.125);k=tick(d,lambda t:1 if t<.05 else 0);x=v*k+u*(1-k);return st2(x)*1.1
def chordarp(c,d):
    a=tick(d,lambda t:c[int(t/TK/2)%len(c)]);return pulse(a,d,.25)

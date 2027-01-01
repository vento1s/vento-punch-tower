from eng import *
BPM=152;B=60/BPM;S=B/4;BAR=B*4;BARS=40;mk=lambda:Trk(BARS*BAR)
dr,sn,bs,st,ld,pd,ch,fx,vx=[mk() for _ in range(9)];Kt=[]
K=[kick(1.2) for _ in range(3)];SN=[snare() for _ in range(4)];H=[hat() for _ in range(4)];HO=hat(True);CR=[crash(),crash(3)]
def clap():
    t=T(.25);n=rng.standard_normal((2,len(t)));e=sum(np.where(t>d,np.exp(-(t-d)*(90 if i<3 else 20)),0) for i,d in enumerate((0,.011,.022,.03)));return np.array([filt(q,[900,7500],'band') for q in n])*e*.7
CL=clap();at=lambda b,s:b*BAR+s*S
def k(b,s,v=1):dr.put(K[int(s)%3],at(b,s),v);Kt.append(at(b,s))
def sd(b,s,v=1):sn.put(SN[int(b*16+s)%4],at(b,s),.7*v);sn.put(CL,at(b,s),.55*v)
def h(b,s,v=1,o=False):dr.put(HO if o else H[int(s)%4],at(b,s),.5*v,.25*(-1)**(s//2))
# 으르렁 베이스: 톱니 여러 겹 → 찌그러뜨리기 → 모음처럼 움직이는 필터
def growl(m,l,a,b,rate=0):
    d=l*S*.95;t=T(d);x=sum(osc(m+o,d,'saw',e) for o,e in((0,0),(0,.13),(12,-.1)))+osc(m,d,'sq')*.8;x=np.tanh(x*1.6)
    u=.5-.5*np.cos(2*np.pi*t*rate) if rate else t/d
    F0=filt(x,a,'band'),filt(x,b,'band');y=F0[0]*(1-u)+F0[1]*u+filt(x,420,'low')*.7;y=np.tanh(y*3.2);return y*env(len(y),.003,.02)
VO=[(250,700),(500,1500),(900,2600),(1500,4200)]
def drop(b0,bars,roots,var=0):
    P=[(0,3,0,2,0),(3,1,1,1,0),(4,2,2,0,0),(6,2,1,3,1),(8,2,0,1,0),(10,1,3,3,0),(11,1,2,2,0),(12,2,0,3,1),(14,1,1,1,0),(15,1,2,2,0)]
    P2=[(0,2,0,3,0),(2,1,2,2,0),(3,3,3,0,1),(6,2,1,2,0),(8,1,0,0,0),(9,1,2,2,0),(10,2,1,3,1),(12,4,0,3,3)]
    for i in range(bars):
        r=roots[i%len(roots)]
        for s,l,a,b,w in(P if (i+var)%2==0 else P2):
            n=r+(12 if s in(10,15) else 0);bs.put(growl(n,l,VO[a],VO[b],w/(S*2)),at(b0+i,s),.62)
            x=np.sin(2*np.pi*hz(r)*T(l*S*.95));bs.put(x*env(len(x),.004,.02),at(b0+i,s),.5)
def four(b,crashy=False,fill=None,hats=1):
    if crashy:dr.put(CR[b%2],at(b,0),.85,-.3)
    for s in(0,4,8,12):
        if fill is None or s<fill:k(b,s)
    if hats:
        for s in range(16):
            if s%4==2:h(b,s,1.1,True)
            else:h(b,s,.5)
    for s in(4,12):
        if fill is None or s<fill:sd(b,s)
    if fill is not None:
        for s in range(fill,16):sd(b,s,.5+.5*(s-fill)/max(1,16-fill))
Fm,Db,Ab,Eb,Cm,Bb=[65,68,72],[61,65,68],[63,68,72],[63,67,70],[60,63,67],[58,61,65]
PR=[Fm,Db,Ab,Eb,Fm,Db,Bb,Cm];RT=[29,25,32,27,29,25,34,24]
def stab(b0,bars,rh=(0,3,6,10,12),v=1):
    for i in range(bars):
        c=PR[i%8]
        for s in rh:
            for j,n in enumerate([c[0]-12]+c+[c[0]+12]):
                d=(3 if s in(0,3) else 2)*S*.9;x=sup(n,d,7,.17)*env(int(d*SR),.003,.03,.6,7);st.put(x,at(b0+i,s),.2*v)
def pad(b0,bars,v=1,up=False):
    for i in range(bars):
        for n in PR[i%8]+[PR[i%8][0]+12]:
            d=BAR*1.02;x=sup(n,d,7,.15)*env(int(d*SR),.06,.15);f=700*(8**(i/bars)) if up else 2600;pd.put(np.array([filt(q,f,'low') for q in x]),at(b0+i,0),.16*v)
def arp(b0,bars,v=1):
    for b in range(bars):
        c=PR[b%8];P=[c[0],c[2],c[1]+12,c[2],c[0]+12,c[2],c[1],c[2]]
        for s in range(16):
            x=osc(P[s%8]+12,S*.8,'pu')*env(int(S*.8*SR),.001,.02,.25,26);ch.put(x,at(b0+b,s),.2*v*(1 if s%4==0 else .7),.6*(-1)**s)
M=[(0,3,84),(3,3,80),(6,2,77),(8,3,79),(11,3,80),(14,2,84),(16,3,85),(19,3,84),(22,2,80),(24,6,77),(30,2,79),(32,3,80),(35,3,84),(38,2,87),(40,3,89),(43,3,87),(46,2,84),(48,4,82),(52,4,79),(56,6,75),(62,2,79),
   (64,3,84),(67,3,80),(70,2,77),(72,3,79),(75,3,80),(78,2,84),(80,3,85),(83,3,84),(86,2,89),(88,6,92),(94,2,91),(96,4,89),(100,4,85),(104,4,82),(108,4,85),(112,8,84),(120,3,87),(123,3,91),(126,2,96)]
def lead(b0,v=1,soft=False,end=128):
    p=None
    for s,l,n in M:
        if s>=end:break
        d=l*S*.95
        if soft:x=osc(n,d,'pu',vib=.2)*env(int(d*SR),.004,.04,.6,6);ch.put(x,b0*BAR+s*S,.42*v)
        else:
            x=(sup(n,d,7,.13,vib=.18,slide=p if l<4 else None)+.6*osc(n,d,'sq')+.5*osc(n-12,d,'saw'))*env(int(d*SR),.003,.03,.75,5);ld.put(np.array([filt(np.tanh(q*1.5),8500,'low') for q in x]),b0*BAR+s*S,.36*v)
        p=n
# 헤이! 외침 느낌(목소리 모양 필터)
def hey(m):
    t=T(.26);o=np.zeros((2,len(t)))
    for i in range(6):
        g=sum(osc(m+rng.uniform(-.5,.5)+2*0,.26,'saw') for _ in range(2));u=t/.26
        y=sum(a*(filt(g,[f*.88,f*1.12],'band')*(1-u)+filt(g,[f2*.88,f2*1.12],'band')*u) for a,f,f2 in((1,560,330),(.8,1750,2200),(.4,2600,2900)));o[i%2]+=y+.15*filt(rng.standard_normal(len(t)),[1500,6000],'band')*np.exp(-t*50)
    return o*env(len(t),.008,.12)*.9
HY=hey(50)
# 구성
arp(0,4,1);pad(0,4,1.1,True);fx.put(riser(BAR*4),0,1.2)
for b in range(4):
    for s in(0,4,8,12):
        if b<3 or s<12:k(b,s,.85)
    for s in range(0,16,4 if b<2 else 2 if b<3 else 1):
        if b<3 or s<12:sd(b,s,.3+.5*(b*16+s)/64)
vx.put(HY,at(3,12),1);vx.put(HY,at(3,14),1)
for b0 in(4,):
    drop(4,8,RT);stab(4,8,(0,6,12),.6)
    for b in range(4,12):four(b,b in(4,8),12 if b==7 else 8 if b==11 else None);[vx.put(HY,at(b,s),.5) for s in((4,12) if b>7 else())]
    fx.put(impact(),at(4,0),1)
# 멜로디 부분
lead(12,.95,False);pad(12,8,1.1);stab(12,8,(0,3,6,10,12),.55)
for i in range(8):
    b=12+i;r=RT[i]
    for s in range(16):
        if s%4:x=growl(r+(12 if s%4==2 else 0),1,VO[0],VO[1]);bs.put(x,at(b,s),.5)
    four(b,i in(0,4),12 if i==3 else None)
# 숨 고르기 → 쌓기
pad(20,4,1.5);lead(20,.9,True,64);arp(20,4,.6);dr.put(CR[1],at(20,0),.9);fx.put(impact(),at(20,0),.8)
for b in(22,23):k(b,0,.9);k(b,8,.9);sd(b,8,.5)
pad(24,4,1.2,True);arp(24,4,1);stab(24,3,(0,4,8,12),.5);fx.put(riser(BAR*4),at(24,0),1.6)
for i in range(4):
    b=24+i;q=(4,4,2,1)[i]
    for s in range(0,16,q):
        if i<3 or s<12:sd(b,s,.35+.6*(i*16+s)/64)
    for s in range(0,16,4):
        if i<3 or s<12:k(b,s,.85)
for s in(12,14):vx.put(HY,at(27,s),1.1)
# 폭발
drop(28,8,RT,1);lead(28,.8);stab(28,8,(0,3,6,10,12),.8);arp(28,8,.7);fx.put(impact(),at(28,0),1.2)
for i in range(8):
    b=28+i;four(b,i%2==0,12 if i==3 else 8 if i==7 else None);k(b,14,.8) if i%2 and i!=7 and i!=3 else None
    for s in(4,12):vx.put(HY,at(b,s),.45)
drop(36,4,RT[4:]);stab(36,4,(0,6,12),.6);arp(36,4,.8)
for i in range(4):four(36+i,i==0,8 if i==3 else None)
n=dr.n;du=duck(n,Kt,.75,.2);ds=duck(n,Kt,.5,.18)
bb=bs.loop().mean(0)*du;sb=filt(bb,140,'low');hb=filt(bb,140,'high');hb2=np.array([hb+.0*hb,np.roll(hb,int(.009*SR))*.95])
ST,L,P,C_,V=st.loop()*ds,ld.loop()*ds,pd.loop()*du,ch.loop()*ds,vx.loop();SNN=sn.loop();F=fx.loop()
mix=dr.loop()*.8+SNN*.85+rev(SNN,.8)*.16+np.array([sb,sb])*.55+hb2*.5+ST*1.0+rev(ST,1.4)*.2+L*1.0+delay(L,B*.75)*.24+rev(L,1.6)*.2+P*.9+rev(P,2)*.25+C_*1.0+delay(C_,B*.75)*.35+V*.5+rev(V,1)*.25+F*.8+rev(F,2.4)*.25
x=master(mix);save(x,'electro.wav');print(n/SR,abs(x).max())

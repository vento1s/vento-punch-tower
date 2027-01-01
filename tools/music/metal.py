from eng import *
BPM=172;B=60/BPM;S=B/4;BAR=B*4;BARS=40;D=Trk(BARS*BAR);Kt=[]
dr=Trk(BARS*BAR);sn=Trk(BARS*BAR);gl=Trk(BARS*BAR);gr=Trk(BARS*BAR);bs=Trk(BARS*BAR);ld=Trk(BARS*BAR);pd=Trk(BARS*BAR);ch=Trk(BARS*BAR);fx=Trk(BARS*BAR)
K=[kick() for _ in range(3)];SN=[snare() for _ in range(4)];H=[hat() for _ in range(4)];HO=hat(True);CR=[crash(),crash(3)]
at=lambda b,s:b*BAR+s*S
def k(b,s,v=1):dr.put(K[int(s)%3],at(b,s),.95*v);Kt.append(at(b,s))
def sd(b,s,v=1):sn.put(SN[int(b*16+s)%4],at(b,s)+rng.uniform(0,.002),.9*v)
def h(b,s,v=1,o=False):dr.put(HO if o else H[int(s)%4],at(b,s),.5*v,.25)
E2=40
def g(b,s,n,l,m=False,root=E2):
    d=l*S*(.92 if not m else .8);r=root+n
    notes=[r,r+7]+([] if m else [r+12])
    for tk,sdv in((gl,1),(gr,2)):
        for i,q in enumerate(notes):tk.put(string(q+(.03 if sdv==2 else -.02),d,m,sdv*10+i),at(b,s)+(.0035*(sdv-1))+rng.uniform(0,.002),(.55 if m else .5)*(1 if i==0 else .85))
    x=osc(r-12,d,'saw')*.6+osc(r-12,d,'sq')*.4;x=filt(x,900 if m else 1600,'low')*env(len(x),.002,.015,.55,9)+.7*np.sin(2*np.pi*hz(r-12)*T(d)[:len(x)])*env(len(x),.003,.02)
    bs.put(x,at(b,s),.7)
# 리프 (2마디): (칸, 음, 길이, 뮤트)
R1=[(0,0,2,0),(2,0,1,1),(3,0,1,1),(4,0,1,1),(5,0,1,1),(6,3,2,0),(8,0,1,1),(9,0,1,1),(10,0,1,1),(11,0,1,1),(12,5,2,0),(14,6,2,0),
    (16,0,1,1),(18,0,1,1),(19,0,1,1),(20,0,1,1),(22,0,1,1),(23,0,1,1),(24,10,2,0),(26,0,1,1),(27,0,1,1),(28,8,2,0),(30,7,2,0)]
R2=[(0,8,3,0),(3,8,1,1),(4,8,1,1),(5,8,1,1),(6,8,2,0),(8,8,1,1),(9,8,1,1),(10,8,2,0),(12,8,1,1),(13,8,1,1),(14,10,2,0),
    (16,10,3,0),(19,10,1,1),(20,10,1,1),(21,10,1,1),(22,10,2,0),(24,11,2,0),(26,11,1,1),(27,11,1,1),(28,11,1,1),(29,11,1,1),(30,11,1,1),(31,11,1,1)]
def riff(b,R):
    for s,n,l,m in R:g(b+s//16,s%16,n,l,bool(m))
def rock(b,crashy=False,dbl=False,fill=None):
    if crashy:dr.put(CR[b%2],at(b,0),.85,-.3)
    for s in range(0,16,2):h(b,s,1 if s%4==0 else .65,o=dbl and s%4==0)
    for s in((0,2,3,6,8,10,11,14) if not dbl else range(16)):
        if fill is None or s<fill:k(b,s,1 if s%4==0 else .72)
    for s in(4,12):
        if fill is None or s<fill:sd(b,s)
    if fill is not None:
        seq=[1,1,1,1]*4
        for i,s in enumerate(range(fill,16)):
            j=16-s
            if j>8:sd(b,s,.6+.4*(s%4==0))
            else:dr.put(tom([57,57,52,52,47,47,42,42][8-j]),at(b,s),.8,.5-.13*(8-j));
            if s%4==0:k(b,s)
# 멜로디 (16분 칸, 길이, 음)
M1=[(0,6,76),(6,2,79),(8,4,83),(12,4,81),(16,6,79),(22,2,78),(24,4,76),(28,4,74),(32,6,76),(38,2,79),(40,4,84),(44,4,83),(48,8,86),(56,4,83),(60,4,79),
    (64,6,76),(70,2,79),(72,4,83),(76,4,88),(80,6,86),(86,2,84),(88,4,83),(92,4,79),(96,4,84),(100,4,83),(104,4,81),(108,4,78),(112,12,83),(124,2,87),(126,2,90)]
HM={76:72,79:76,83:79,81:78,78:74,74:71,84:81,86:83,88:84,87:83,90:87}
def lead(b0,M,harm=False,v=1):
    prev=None
    for s,l,n in M:
        d=l*S*.97;x=(sup(n,d,5,.1,vib=.22,slide=prev if l<5 else None)+.55*osc(n,d,'sq',vib=.22,slide=prev if l<5 else None))*env(int(d*SR),.004,.03,.8,4)
        x=np.array([filt(np.tanh(q*1.5),7000,'low') for q in x]);ld.put(x,b0*BAR+s*S,.34*v)
        if harm:y=sup(HM[n],d,3,.08,vib=.2)*env(int(d*SR),.004,.03,.8,4);ld.put(y,b0*BAR+s*S,.24*v)
        prev=n
def arp(b0,bars,ch4,v=1):
    for b in range(bars):
        c=ch4[b%len(ch4)];P=[c[0],c[1],c[2],c[0]+12,c[2],c[1]]
        for s in range(16):
            x=osc(P[s%6]+12,S*.9,'pu')*env(int(S*.9*SR),.001,.02,.3,22);ch.put(x,at(b0+b,s),.17*v*(1 if s%4==0 else .75),.65*(-1)**s)
def pad(b0,bars,ch4,v=1):
    for b in range(bars):
        for i,n in enumerate(ch4[b%len(ch4)]+[ch4[b%len(ch4)][0]+12]):
            d=BAR*1.02;x=sup(n,d,7,.14)*env(int(d*SR),.05,.12);pd.put(np.array([filt(q,3200,'low') for q in x]),at(b0+b,0),.13*v)
Em,C,G,Dd,Bm,Am=[64,67,71],[60,64,67],[62,67,71],[62,66,69],[59,63,66],[57,60,64]
PR=[Em,C,G,Dd,Em,C,Am,Bm];RT=[0,8,3,10,0,8,5,7]
# 0~4 도입
riff(0,R1);riff(2,R1)
for b in range(4):
    for s in(0,4,8,12):k(b,s,.9)
    for s in range(0,16,2):h(b,s,.5+.5*(b/3))
fx.put(riser(BAR*2),at(2,0),1.1)
for s in range(8,16):sd(3,s,.35+.08*(s-8))
dr.put(CR[0],0,.9);fx.put(impact(),0,.8)
# 4~12 리프
for b in(4,8):riff(b,R1);riff(b+2,R1 if b==4 else R2)
for b in range(4,12):rock(b,b in(4,8),False,8 if b==11 else None)
fx.put(impact(),at(4,0),.8);arp(8,4,[Em,Em,C,Dd],.9)
# 12~20 멜로디 A
def drive(b0,dbl=False):
    for i,r in enumerate(RT):
        b=b0+i;rr=r if r<7 else r-12 if r>7 else r
        for s in range(0,16):
            if s in(0,6,12):g(b,s,r,2,False)
            elif s in(3,4,5,8,9,10,11,14,15) and (s%2==1 or s in(4,8,10,14)):g(b,s,r,1,True)
drive(12);lead(12,M1);pad(12,8,PR,.9)
for b in range(12,20):rock(b,b in(12,16),False,12 if b==15 else 4 if b==19 else None)
# 20~28 쉬어가기(반 박자) + 쌓아 올리기
for i in range(8):
    b=20+i;r=[0,8,3,10,0,8,5,7][i]
    if i<4:
        g(b,0,r,14);k(b,0);k(b,6,.8);k(b,10,.8);sd(b,8)
        for s in(0,4,8,12):h(b,s,.9,True)
    else:
        for s in range(0,16,2 if i<6 else 1):g(b,s,r,1,True)
        for s in range(0,16,4 if i<6 else 2):k(b,s,.9)
        for s in range(0,16,4 if i<5 else 2 if i<7 else 1):sd(b,s,.4+.5*((i-4)*16+s)/64)
dr.put(CR[0],at(20,0),.9);fx.put(impact(),at(20,0),.9);pad(20,8,PR,1.4);arp(20,8,PR,1.2)
M2=[(0,12,76),(12,4,74),(16,12,72),(28,4,71),(32,12,74),(44,4,76),(48,16,78)]
lead(20,M2,False,.8);fx.put(riser(BAR*4),at(24,0),1.5)
# 28~40 폭발
drive(28);lead(28,M1,True,1.12);pad(28,8,PR,1.25);arp(28,8,PR,1)
fx.put(impact(),at(28,0),1.1)
for b in range(28,36):rock(b,b%2==0,True,8 if b in(31,35) else None)
riff(36,R1);riff(38,R2);arp(36,4,[Em,Em,C,Bm],1);dr.put(CR[1],at(36,0),.9)
for b in range(36,40):rock(b,b in(36,38),b>=38,8 if b==39 else None)
n=dr.n;du=duck(n,Kt,.45,.11);ds=duck(n,Kt,.28,.09)
GL,GR=gl.loop(),gr.loop();G=np.zeros((2,n));a=amp(GL.sum(0)*.9,9);c=amp(GR.sum(0)*.9,8);nm=max(abs(a).max(),abs(c).max());G[0]=a/nm+.12*c/nm;G[1]=c/nm+.12*a/nm
b=bs.loop().mean(0);b=np.tanh(b*1.6);b=(filt(b,2600,'low')+.25*filt(np.tanh(b*4),[700,3000],'band'))*du;L=ld.loop();P=pd.loop()*du;C_=ch.loop();SNN=sn.loop();DR=dr.loop();F=fx.loop()
mix=DR*.78+SNN*.9+rev(SNN,.7)*.2+G*.74*ds+np.array([b,b])*.46+L*1.0+delay(L,B*.75)*.26+rev(L,1.5)*.2+P*.8+rev(P,2)*.25+C_*.9+delay(C_,B*.5)*.3+F*.8+rev(F,2.4)*.25
x=master(mix);save(x,'metal.wav');print(n/SR,abs(x).max())

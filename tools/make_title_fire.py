import random,sys
import numpy as np, cv2
from PIL import Image,ImageDraw,ImageFont
S=8
def tongue(d,x,y,w,h,lean):
    # S-curved flame lick: base centre x at y, tip up and bent
    L=[];R=[]
    for i in range(25):
        t=i/24; cx=x+lean*(np.sin(t*2.6)*-.45*w+ t**2.2*w*.95); hw=w*.5*(1-t)**.8*(1+.25*np.sin(t*3.1))
        L.append((cx-hw,y-t*h));R.append((cx+hw,y-t*h))
    d.polygon(L+R[::-1],fill=255)
def make(lines,size,out,gap,fh,seed=3,track=1,ext=2,red=2):
    random.seed(seed);f=ImageFont.truetype('lg.ttf',size*S)
    asc=int(size*.72)
    W=0;rows=[]
    for ln in lines:
        w=sum((f.getlength(c)/S+track) if c!=' ' else size*.32 for c in ln);rows.append(w);W=max(W,w)
    W=int(W)+16;H=len(lines)*(asc+gap)+fh+10
    Y=np.zeros((H,W),np.uint8);RD=np.zeros((H,W),np.uint8);SP=[]
    def down(im): return (cv2.resize(np.array(im),(W,H),interpolation=cv2.INTER_AREA)>120).astype(np.uint8)
    K=np.ones((3,3),np.uint8);X=cv2.getStructuringElement(cv2.MORPH_CROSS,(3,3))
    for li,ln in enumerate(lines):
        x=(W-rows[li])/2;base=fh+4+asc+li*(asc+gap)
        yl=np.zeros_like(Y);rl=np.zeros_like(Y)
        for ci,c in enumerate(ln):
            if c==' ': x+=size*.32;continue
            w=f.getlength(c)/S; dy=[0,1,0,-1][ci%4]*.7
            a=Image.new('L',(W*S,H*S));d=ImageDraw.Draw(a);d.text((x*S,(base+dy)*S),c,font=f,fill=255,anchor='ls')
            m=np.array(a);cols=np.where(m.any(0))[0];x0,x1=cols[0],cols[-1];top=lambda px:int(np.argmax(m[:,int(min(max(px,x0),x1))]>0))
            r=Image.new('L',(W*S,H*S));dr=ImageDraw.Draw(r)
            # flames only grow out of real ink at the top of the letter, so U and H keep their open tops
            tops=np.array([int(np.argmax(m[:,q]>0)) if m[:,q].any() else 10**6 for q in range(x0,x1+1)]);lim=(base-asc*.72)*S
            runs=[];st=None
            for q,t in enumerate(list(tops)+[10**6]):
                if t<lim and st is None: st=q
                elif t>=lim and st is not None:
                    if q-st>1.5*S: runs.append((x0+st,x0+q))
                    st=None
            tg=[]
            for (r0,r1) in runs:
                n=max(1,round((r1-r0)/(size*.24*S)));ww=(r1-r0)/n
                for k in range(n): tg.append((r0+ww*(k+.5),ww))
            big=random.randrange(len(tg)) if tg else 0
            if len(tg)>2: big=len(tg)//2
            for k,(px,ww) in enumerate(tg):
                ty=top(px);hh=(fh*.62 if k==big else fh*random.uniform(.26,.4))*S
                tongue(d,px,ty+1.5*S,ww*1.0,hh+1.5*S,1)
                tongue(dr,px,ty+1.5*S,ww*1.0+3.2*S,hh*1.3+(2.6+red)*S,1)
            yy=down(a)
            # a new letter sits over the one before: keep a dark seam
            yl[(cv2.dilate(yy,X)>0)&(yy==0)]=0; yl|=yy; rl|=down(r)
            x+=w+track
        ry=cv2.dilate(yl,K,iterations=red)
        for e in range(1,ext+1): ry|=np.roll(np.roll(cv2.dilate(yl,K,iterations=red),e,0),e//2,1)
        rl|=ry
        RD|=rl; Y[(cv2.dilate(rl,X)>0)&(yl==0)]=0; Y|=yl
    o=np.zeros((H,W,4),np.uint8)
    B=cv2.dilate(RD,X);o[B>0]=(26,8,6,255);o[RD>0]=(232,58,36,255)
    # inner red line work on the lower right edge
    dk=np.zeros_like(Y)
    yk=cv2.dilate(Y,K if size>15 else X);sh=np.roll(np.roll(Y,1,0),1,1)
    o[((yk>0)|(sh>0))&(Y==0)]=(26,8,6,255)
    o[Y>0]=(255,204,30,255)
    er=cv2.erode(Y,X); lowr=(Y>0)&(np.roll(Y,-1,0)==0)&(er==0); o[lowr]=(244,150,20,255)
    if size>15:
        core=cv2.erode(Y,K);ys,xs=np.where(core>0)
        for y,x in zip(ys,xs):
            if (x*7+y*13)%23==0: o[y,x]=(190,96,10,255)
    ys,xs=np.where(o[...,3]>0);o=o[ys.min():ys.max()+1,xs.min():xs.max()+1]
    Image.fromarray(o).save(out);print(out,o.shape)
make(['TOUGH GUY KIM JUMEOK'],18,'fl_a.png',0,11,red=1,ext=1,track=1)
make(['TOUGH GUY','KIM JUMEOK'],29,'fl_b.png',14,16,track=1.6)

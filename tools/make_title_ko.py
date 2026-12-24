# v394 한글 불꽃 제목 art/title_ko.png (make_title_fire.py와 같은 방식)
# 글꼴: npm @fontsource/black-han-sans (OFL) 의 korean woff2를 fonttools로 ttf로 바꿔 black_<글자코드>.ttf 로 저장해 두고 실행
import random,sys
import numpy as np, cv2
from PIL import Image,ImageDraw,ImageFont
S=6
def tongue(d,x,y,w,h,lean):
    L=[];R=[]
    for i in range(25):
        t=i/24; cx=x+lean*(np.sin(t*2.6)*-.45*w+ t**2.2*w*.95); hw=w*.5*(1-t)**.8*(1+.25*np.sin(t*3.1))
        L.append((cx-hw,y-t*h));R.append((cx+hw,y-t*h))
    d.polygon(L+R[::-1],fill=255)
def make(rows,font,out,seed=5):
    # rows: (글자, 글자높이(도트), 폭(도트), 글자사이, 불꽃높이, 아랫줄과 간격)
    random.seed(seed);W=max(r[2]*len(r[0])+r[3]*2 for r in rows)+30;H=sum(r[1]+r[5] for r in rows)+rows[0][4]+20
    Y=np.zeros((H,W),np.uint8);RD=Y.copy();DK=Y.copy()
    K=np.ones((3,3),np.uint8);X=cv2.getStructuringElement(cv2.MORPH_CROSS,(3,3))
    down=lambda m:(cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA)>120).astype(np.uint8)
    y0=rows[0][4]+8
    for (word,gh,gw,tr,fh,gap) in rows:
        yl=np.zeros_like(Y);rl=yl.copy();x=(W-(gw*len(word)+tr*(len(word)-1)))/2
        for ci,c in enumerate(word):
            f=ImageFont.truetype(f'{font}_{ord(c)}.ttf',600);b=f.getbbox(c)
            t=Image.new('L',(b[2]-b[0],b[3]-b[1]));ImageDraw.Draw(t).text((-b[0],-b[1]),c,font=f,fill=255)
            t=t.resize((int(gw*S),int(gh*S)),Image.LANCZOS)
            a=np.zeros((H*S,W*S),np.uint8);px0=int(x*S);py0=int((y0+[0,2,0][ci%3])*S);a[py0:py0+t.size[1],px0:px0+t.size[0]]=np.array(t)
            m=a>127;r=Image.new('L',(W*S,H*S));dr=ImageDraw.Draw(r);fy=Image.new('L',(W*S,H*S));d=ImageDraw.Draw(fy)
            lim=py0+gh*S*.3;runs=[];st=None;last=None
            tops=[int(np.argmax(m[:,q])) if m[:,q].any() else 10**6 for q in range(px0,px0+t.size[0])]
            for q,v in enumerate(tops+[10**6]):
                brk=st is not None and (v>=lim or abs(v-last)>gh*S*.1)
                if brk:
                    if q-st>3*S: runs.append((px0+st,px0+q))
                    st=None
                if v<lim and st is None: st=q
                last=v
            for (r0,r1) in runs:
                n=max(1,round((r1-r0)/(gh*.17*S)));ww=(r1-r0)/n
                for k in range(n):
                    px=r0+ww*(k+.5);ty=tops[int(min(max(px-px0,0),len(tops)-2))]
                    if ty>lim: continue
                    hh=(fh*.8 if k==n//2 else fh*random.uniform(.4,.6))*S
                    tongue(d,px,ty+2*S,ww*1.02,hh+2*S,1);tongue(dr,px,ty+2*S,ww*1.02+5*S,hh*1.25+5*S,1)
            yy=down(np.maximum(a,np.array(fy)))
            yl[(cv2.dilate(yy,K)>0)&(yy==0)]=0;yl|=yy;rl|=down(np.array(r));x+=gw+tr
        ry=cv2.dilate(yl,K,iterations=2)
        for e in range(1,5): ry|=np.roll(np.roll(cv2.dilate(yl,K,iterations=2),e,0),e//2,1)
        rl|=ry
        Y[cv2.dilate(rl,K)>0]=0;Y|=yl
        DK[cv2.dilate(rl,K)>0]=1;RD[cv2.dilate(rl,K)>0]=0;RD|=rl
        y0+=gh+gap
    o=np.zeros((H,W,4),np.uint8);B=cv2.dilate(RD,K)|DK
    o[B>0]=(26,8,6,255);o[RD>0]=(232,58,36,255)
    low=(RD>0)&(np.roll(RD,-1,0)==0);o[low]=(160,30,20,255)
    yk=cv2.dilate(Y,K);sh=np.roll(np.roll(Y,2,0),1,1)|np.roll(Y,1,0);o[((yk>0)|(sh>0))&(Y==0)]=(26,8,6,255)
    o[Y>0]=(255,204,30,255)
    up=np.roll(Y,1,0)
    o[(Y>0)&((np.roll(Y,-1,0)==0)|(np.roll(Y,-2,0)==0))]=(244,150,20,255)
    o[(Y>0)&(up==0)]=(255,240,140,255)
    ys,xs=np.where(cv2.erode(Y,K,iterations=2)>0)
    for y,x in zip(ys,xs):
        if (x*7+y*13)%53==0: o[y,x]=(190,96,10,255);o[y,x+1]=(224,130,16,255)
    ys,xs=np.where(o[...,3]>0);o=o[ys.min():ys.max()+1,xs.min():xs.max()+1]
    Image.fromarray(o).save(out);print(out,o.shape)
if __name__=='__main__':
    for k in ['black']: make([('상남자',38,43,4,13,15),('김주먹',58,64,3,15,0)],k,f'ko_{k}.png')

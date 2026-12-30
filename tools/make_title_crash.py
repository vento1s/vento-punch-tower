# v414 타이틀 로고 art/title_crash.png (116x74 도트). 글자는 G의 꼭짓점으로 직접 그림(글꼴 없음), 영어는 F의 6줄 도트
# python3 tools/make_title_crash.py  (움직임·스캔라인은 게임이 그림: index.html TTL)
import numpy as np, cv2, sys
from PIL import Image,ImageDraw
K=np.ones((3,3),np.uint8);X=cv2.getStructuringElement(cv2.MORPH_CROSS,(3,3));W0,H0,CX=155,150,77
R4=lambda x0,y0,x1,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
A1=[(66,0),(87,0),(87,19),(101,19),(101,38),(87,38),(87,57),(66,57)]
G={'상':([[(20,0),(42,0),(42,18),(61,38),(61,57),(45,57),(31,40),(17,57),(0,57),(0,38),(20,18)],A1,[(14,63),(84,63),(92,71),(92,92),(84,100),(14,100),(6,92),(6,71)]],[R4(28,77,70,86)]),
'남':([[(2,2),(24,2),(24,37),(60,37),(60,57),(2,57)],A1,R4(6,63,92,100)],[R4(28,77,70,86)]),
'자':([[(0,4),(62,4),(62,24),(43,24),(43,50),(63,80),(63,100),(46,100),(31,76),(16,100),(-1,100),(-1,80),(19,50),(19,24),(0,24)],[(68,0),(89,0),(89,38),(104,38),(104,58),(89,58),(89,100),(68,100)]],[]),
'김':([[(2,2),(60,2),(60,30),(42,57),(2,57),(2,39),(28,39),(37,26),(37,21),(2,21)],R4(69,0,92,57),R4(4,63,92,100)],[R4(27,77,69,86)]),
'주':([[(4,0),(96,0),(96,18),(68,25),(97,40),(97,57),(78,57),(50,42),(22,57),(3,57),(3,40),(32,25),(4,18)],[(0,62),(100,62),(100,80),(61,80),(61,103),(39,103),(39,80),(0,80)]],[]),
'먹':([R4(2,2,56,57),[(72,0),(94,0),(94,57),(72,57),(72,39),(60,39),(60,20),(72,20)],[(6,63),(94,63),(94,103),(72,103),(72,81),(6,81)]],[R4(22,21,37,38)])}
SH=.2;Q=8
def mask(c,w,h):
    ps,hs=G[c];pw=int(w*1.12+h*SH)+4;ph=int(h*1.05)+3;im=Image.new('L',(pw*Q,ph*Q));d=ImageDraw.Draw(im)
    tr=lambda p:[((x/100*w+(100-y)/100*h*SH+1)*Q,(y/100*h+1)*Q) for x,y in p]
    for p in ps:
        one=Image.new('L',im.size);ImageDraw.Draw(one).polygon(tr(p),fill=255);im.paste(255,(0,0),one)
    for p in hs:ImageDraw.Draw(im).polygon(tr(p),fill=0)
    return (np.array(im).reshape(ph,Q,pw,Q).mean((1,3))>127).astype(np.uint8)
B4=(np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])+.5)/16
RAMP=[(236,28,20),(255,72,16),(255,140,20),(255,214,40)]
CY=(56,190,255,255);NV=(14,8,34,255);MA=(120,8,24,255)
F={'T':"####..|.##...|.##...|.##...|.##...|.##...",'O':".###.|##.##|##.##|##.##|##.##|.###.",'U':"##.##|##.##|##.##|##.##|##.##|.###.",'G':".####|##...|##.##|##.##|##.##|.####",'H':"##.##|##.##|#####|##.##|##.##|##.##",'Y':"##.##|##.##|.###.|..#..|..#..|..#..",'K':"##.##|####.|###..|###..|####.|##.##",'I':"##|##|##|##|##|##",'M':"#...#|##.##|#####|#.#.#|#...#|#...#",'J':"...##|...##|...##|...##|##.##|.###.",'E':"####|##..|###.|##..|##..|####"}
F['T']="#####|..#..|..#..|..#..|..#..|..#.."
F={k:[r for r in v.split('|')] for k,v in F.items()}
G['자']=([[(0,4),(60,4),(60,24),(42,24),(42,50),(58,80),(58,100),(43,100),(30,78),(16,100),(-1,100),(-1,80),(18,50),(18,24),(0,24)],[(73,0),(94,0),(94,38),(108,38),(108,58),(94,58),(94,100),(73,100)]],[])
G['상']=(G['상'][0][:2]+[[(27,61),(71,61),(95,74),(95,88),(71,101),(27,101),(3,88),(3,74)]],[[(38,75),(60,75),(70,81),(60,87),(38,87),(28,81)]])
def pix(t,sp=3):
    c=[]
    for ch in t:
        if ch==' ':c.append(np.zeros((6,sp-1),np.uint8));continue
        a=np.array([[int(q=='#') for q in r] for r in F[ch]],np.uint8);c+= [a,np.zeros((6,1),np.uint8)]
    return np.hstack(c)[:,:-1]
def big(items,ext,fat):
    H,W=H0,W0;M=np.zeros((H,W),np.uint8);T0=np.zeros((H,W))
    for m,x,y in items:
        h,w=m.shape;M[y:y+h,x:x+w]|=m;T0[y:y+h,x:x+w]=np.where(m>0,(np.arange(h)[:,None]-1)/(h-4),T0[y:y+h,x:x+w])
    ex=M.copy()
    for e in range(1,ext+1):ex|=np.roll(np.roll(M,e,0),e,1)
    body=cv2.morphologyEx(cv2.dilate(ex,K),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8));far=np.roll(np.roll(body,-1,0),1,1)
    line=cv2.dilate(far,X)
    if fat:line|=np.roll(line,1,1)
    vis=((line>0)&(far==0)&(body==0)).astype(np.uint8);n,lb,st,_=cv2.connectedComponentsWithStats(vis,connectivity=8)
    for i in range(1,n):
        if st[i,4]<(18 if fat else 7):far[lb==i]=1
    return dict(M=M,T=T0,ex=ex,body=body,far=far|body,line=line|body,out=cv2.dilate(line|body,X),ramp=RAMP)
def lay2(o,L):
    for l in L:o[l['out']>0]=NV
    for l in L:o[l['line']>0]=CY
    for l in L:o[l['far']>0]=NV
    for l in L:
        o[l['ex']>0]=MA;yy,xx=np.where(l['M']>0);v=np.clip(l['T'][yy,xx]*1.2-.16,0,.999)*(len(RAMP)-1);i=v.astype(int);i=np.minimum(i+((v-i)>B4[yy%4,xx%4]),len(RAMP)-1)
        o[yy,xx,:3]=np.array(RAMP)[i];o[yy,xx,3]=255
        m=l['M']>0;o[m&(np.roll(l['M'],1,0)==0)]=(255,130,96,255)
def row(ws,y,h,w,s):
    ms=[mask(k,w,h) for k in ws];x=CX-(s*2+w+h*SH)/2-1;return [(m,int(round(x+i*s)),y) for i,m in enumerate(ms)]
o=np.zeros((H0,W0,4),np.uint8);lay2(o,[big(row('상남자',24,21,25,29),2,False),big(row('김주먹',53,27,32,37),2,False)])
e=pix('TOUGH GUY KIM JUMEOK',5);a=np.zeros((H0,W0),np.uint8);x=CX-e.shape[1]//2-1;a[87:93,x:x+e.shape[1]]=e
b=cv2.dilate(a,K);b|=np.roll(b,1,0);o[b>0]=NV;o[a>0]=CY;o[(a>0)&(np.roll(a,1,0)==0)]=(170,232,255,255)
ys,xs=np.where(o[...,3]>0);o=o[ys.min():ys.max()+1,xs.min():xs.max()+1];Image.fromarray(o).save(sys.argv[1] if len(sys.argv)>1 else 'art/title_crash.png');print(o.shape)

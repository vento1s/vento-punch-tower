from PIL import Image
import numpy as np,json,sys
a=np.array(Image.open('sheet.png').convert('RGB')).astype(int)
def cls(p):
    r,g,b=p;s=r+g+b
    if s<24:return '.'
    if min(r,g,b)>235:return 'W'
    if s<150:return 'K'
    if b<110 and g>175:return 'Y'
    if g>225:return 'y' if b<215 else 'W'
    if r>215 and g>200:return 'L'
    if r>215 and g>165:return 's'
    if r>190 and g>115:return 'S'
    return 'd'
M=np.empty(a.shape[:2],'U1')
u,inv=np.unique(a.reshape(-1,3),axis=0,return_inverse=True);M=np.array([cls(x) for x in u])[inv.reshape(-1)].reshape(a.shape[:2])
def grid(f,cell,ox,oy,w,h):
    x0=f%4*384;y0=f//4*512;rows=[]
    for j in range(h):
        r=''
        for i in range(w):
            xa=x0+ox+i*cell;ya=y0+oy+j*cell;q=M[int(max(0,ya+cell*.18)):int(max(0,ya+cell*.82)),int(max(0,xa+cell*.18)):int(max(0,xa+cell*.82))].ravel()
            if not len(q):r+='.';continue
            v,c=np.unique(q,return_counts=True);r+=v[c.argmax()]
        rows.append(r)
    return rows
def purity(f,cell,ox,oy):
    x0=f%4*384;y0=f//4*512;ys,xs=np.where(M[y0+130:y0+330,x0+60:x0+330]!='.') if 0 else (0,0)
    g=[];n=int(230/cell)
    for j in range(n):
        for i in range(n):
            xa=x0+80+ox+i*cell;ya=y0+(140 if f<4 else 160)+oy+j*cell;q=M[int(ya):int(ya+cell),int(xa):int(xa+cell)].ravel()
            v,c=np.unique(q,return_counts=True);g.append(c.max()/len(q))
    return np.mean(g)
best={}
for f in range(8):
    b=max((purity(f,14.7,ox,oy),ox,oy) for ox in range(0,15,2) for oy in range(0,15,2));best[f]=b;print(f+1,b)
if __name__=='__main__':
    P={'K':(20,10,16),'W':(255,255,255),'Y':(255,212,0),'y':(255,240,150),'L':(255,220,184),'s':(242,182,138),'S':(200,138,96),'d':(160,90,56)}
    out=[];S=Image.new('RGB',(4*30*10,2*34*10),(60,70,110))
    for f in range(8):
        _,ox,oy=best[f];c=14.7;ox=(80+ox)%c;oy=((140 if f<4 else 160)+oy)%c;g=grid(f,c,ox-c,oy-c,28,30);out.append(g)
        for j,r in enumerate(g):
            for i,ch in enumerate(r):
                if ch!='.':S.paste(P[ch],((f%4*30+i)*10,(f//4*34+j)*10,(f%4*30+i)*10+10,(f//4*34+j)*10+10))
    S.save('v.png');json.dump(out,open('sheet.json','w'))

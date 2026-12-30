import json
from PIL import Image
S=json.load(open('sheet.json'))
A=["...KKKKKKK....",".KKKLLdLLKKK..","KLLdLLdLLdLLK.","KLLdssdssdssKK","KssdssdssdKKKK","KssdssdSKKLLsK","KssdSSdKLsssSK","KSddddSSKKKKSK","KKssssssssSSSK",".KssssssssSSK.",".KKssssssSSKK.","..KKssssSSKK..","...KSSSSddK...","...KssssSSK...","...KssssSSK..."]
B=["....KKKKKKK.....",".KKKKLLLdLLKKK..","KLLLdLLLdLLdLLK.","KLLLdsssdssdssKK","KsssdsssdssdKKKK","KsssdsssdssKLLsK","KsssdssSdSKLsssK","KSssdSSSdSKssSSK","KSSddddddSSKKKSK","KKsssssssssssSSK",".KssssssssssSSK.",".KKssssssssSSKK.","..KKssssssSSKK..","...KKSSSSSddK...","....KLsssSSK....","....KLsssSSK...."]
assert all(len(r)==14 for r in A),[len(r) for r in A]
assert all(len(r)==16 for r in B),[len(r) for r in B]
N=30;OX,OY=8,10          # A의 왼쪽 위 (30x30 판)
def fistbox(g):
    # 테두리 K 바깥 상자
    c=[(i,j) for j,r in enumerate(g) for i,ch in enumerate(r) if ch=='K'];x0=min(i for i,_ in c);x1=max(i for i,_ in c);y0=min(j for _,j in c);return x0,x1,y0
def mk(f):
    g=S[f];x0,x1,y0=fistbox(g);big=f in(3,4);F=B if big else A;w=len(F[0]);px=OX-1 if big else OX;py=OY-3 if big else OY
    dx=round(px+w/2-(x0+x1+1)/2);dy=py-y0;fx=[['.']*N for _ in range(N)]
    for j,r in enumerate(g):
        for i,ch in enumerate(r):
            if ch in 'WYy' and 0<=j+dy<N and 0<=i+dx<N:fx[j+dy][i+dx]=ch
    sil={(px+i,py+j) for j,r in enumerate(F) for i,ch in enumerate(r) if ch!='.'}
    near=lambda x,y,R:any((x+a,y+b) in sil for a in range(-R,R+1) for b in range(-R,R+1) if abs(a)+abs(b)<=R)
    for y in range(N):
        for x in range(N):
            if (x,y) in sil:fx[y][x]='.';continue
            if big:
                if y<py+14 and near(x,y,1):fx[y][x]='W'
                elif y<py+13 and near(x,y,2) and fx[y][x]=='.':fx[y][x]='W'
            elif near(x,y,2):fx[y][x]='.'
    return [''.join(r) for r in fx]
FX=[mk(f) for f in(2,3,4,5,6)]
json.dump(dict(A=A,B=B,FX=FX),open('kit.json','w'))
P={'K':(20,10,16),'W':(255,255,255),'Y':(255,212,0),'y':(255,240,150),'L':(255,220,184),'s':(242,182,138),'S':(200,138,96),'d':(160,90,56)}
if __name__=='__main__':
    z=10;I=Image.new('RGB',(6*N*z,N*z),(60,70,110))
    for k in range(6):
        big=k in(1,2);F=B if big else A
        L=[(0,0,FX[k])] if k<5 else [];L.append((OX-1 if big else OX,OY-3 if big else OY,F))
        for a,b,g in L:
            for j,r in enumerate(g):
                for i,ch in enumerate(r):
                    if ch!='.':I.paste(P[ch],((k*N+a+i)*z,(b+j)*z,(k*N+a+i+1)*z,(b+j+1)*z))
    I.save('v.png')

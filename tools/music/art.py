import random
from PIL import Image
N=32
def new(c):return [[c]*N for _ in range(N)]
def px(g,x,y,c):
    if 0<=x<N and 0<=y<N:g[y][x]=c
def rect(g,x,y,w,h,c):
    for j in range(h):
        for i in range(w):px(g,x+i,y+j,c)
def put(g,rows,x,y,m,s=1):
    for j,r in enumerate(rows):
        for i,c in enumerate(r):
            if c!='.' and m.get(c):rect(g,x+i*s,y+j*s,s,s,m[c])
def bricks(g,hi,mid,lo,mo,y0=0,y1=N):
    for y in range(y0,y1):
        for x in range(N):
            r=y//4;o=4*(r%2);a=y%4;b=(x+o)%8;g[y][x]=mo if a==3 or b==7 else hi if a==0 else lo if a==2 and b>4 else mid
K='#0d0a08'
FIST=['..KKKKKKKKKKKKK..','.KAAAKAAAKAAAKAAK','KAaabKaabKaabKaaK','KaaabKaabKaabKabK','KaabbKabbKabbKabK','KKKKKKKKKKKKKKKKK','KAaabKaabKaabKaaK','KbbbKKKKKKKKKKKbK','KaAAAaaaaKAAAAaKK','KaaaaaaaaKAaaaabK','KaaaaaaaaKaabbabK','KaaaaaaaabKKKKKbK','.KabbaaaaabbbbbK.','..KKbbbbbbbbbKK..','....KKKKKKKKK....']
SK={'K':K,'A':'#ffe0c0','a':'#f2b080','b':'#b86848'}
def one():   # 벽을 뚫고 나오는 주먹
    random.seed(4);g=new('#000');bricks(g,'#f0603a','#c83a24','#8c1e1c','#3a0c14')
    import math
    for y in range(N):
        for x in range(N):
            a=math.atan2(y-16,x-16);r=math.hypot(x-16,(y-16)*1.05);R=11.6+1.9*math.sin(a*5+1)+1.1*math.sin(a*9)
            if r<R:g[y][x]='#1a0614'
            elif r<R+1.1:g[y][x]='#ffd400' if (x+y)%2 else '#ff8a1a'
    for p in([(3,5),(4,6),(4,7)],[(27,4),(26,5),(27,6)],[(3,27),(4,26),(5,26)],[(28,27),(27,26),(27,25)]):
        for q in p:px(g,*q,'#1a0614')
    put(g,FIST,8,9,SK)
    C=['.hhm','hmml','.ml.'];D=['hm.','mml'];M={'h':'#ffb080','m':'#f0603a','l':'#8c1e1c'}
    for r,x,y in((C,16,4),(D,26,11),(C,5,10),(D,6,24),(C,18,25),(D,26,20),(D,11,6)):put(g,r,x,y,M)
    return g
def two():   # 노을 속 탑 위로 솟는 주먹 + 번개
    g=new('#000');B=['#2a0a3a','#5a1040','#a81c3c','#e8402a','#ff8a1a','#ffd400'];bay=[[0,2],[3,1]]
    for y in range(N):
        for x in range(N):
            v=y/31*5;i=int(v);i+=(v-i)*4>bay[y%2][x%2]+.5;g[y][x]=B[min(5,i)]
    for x,h in((0,9),(4,13),(24,12),(28,8)):
        rect(g,x,N-h,4,h,'#1a0614')
        for j in range(N-h+2,N,3):px(g,x+1,j,'#ffd400');px(g,x+2,j+1 if x%8 else j,'#ff8a1a')
    rect(g,11,18,10,14,K);rect(g,12,18,8,14,'#f2b080');rect(g,12,18,2,14,'#ffe0c0');rect(g,18,18,2,14,'#b86848')
    for y in range(19,28):
        for x in range(12,20):g[y][x]='#8a8498' if (y+(x-12)//3)%3==0 else '#ffffff' if x<17 else '#c4bccd'
    put(g,FIST,8,5,SK)
    L=['....WY','...WY.','..WY..','.WWWY.','...WY.','..WY..','.WY...','.Y....']
    put(g,L,0,4,{'W':'#ffffff','Y':'#7af0ff'});put(g,[r[::-1] for r in L],26,2,{'W':'#ffffff','Y':'#7af0ff'})
    for x,y in((6,2),(24,13),(5,15),(16,1)):px(g,x,y,'#ffffff')
    return g
def three():  # 각성한 김주먹 얼굴
    g=new('#14061e');bricks(g,'#3a1450','#2a0c3c','#200830','#100418')
    F=['.......Y........Y.......','..Y...YOY...Y..YOY...Y..','.YOY..YOOY.YOY.YOOY.YOY.','.YOOYYOOOYYOOOYYOOOYYOOY','YOOOOOORROOOORROOOROOOOY','YOORROORRROORRRROORRROOY']
    put(g,F,4,0,{'Y':'#ffd400','O':'#ff7a1a','R':'#e02a2a'})
    for y in range(6,27):
        w=2+(y*7%3);rect(g,4-w+1,y,w+1,1,'#ff7a1a' if y%3 else '#ffd400');rect(g,27,y,w+1,1,'#ff7a1a' if (y+1)%3 else '#ffd400')
    H=['..kkkk..','.kkkkkk.','.rrrrrr.','.ssssss.','.ssssss.','.kssssk.','..kkkk..']
    rect(g,6,5,20,23,K);put(g,H,4,5,{'k':'#2a1a14','r':'#e8344a','s':'#f2b080'},3)
    rect(g,7,8,18,2,'#3a2620');rect(g,7,11,18,1,'#ff8a94');rect(g,7,13,18,1,'#a01830')
    rect(g,7,14,2,8,'#ffe0c0');rect(g,23,14,2,8,'#b86848')
    for x,d in((9,0),(18,1)):
        rect(g,x,16,5,1,K)
        px(g,x+(5 if not d else -1),17,K)
        rect(g,x,17,5,3,'#ffffff');rect(g,x+1,18,3,1,'#7af0ff');rect(g,x,20,5,1,'#3aa8d8')
    for x,d in((8,1),(19,-1)):
        for i in range(5):px(g,x+i,14+(i//2 if d==1 else (4-i)//2),'#1a0e0a');px(g,x+i,15+(i//2 if d==1 else (4-i)//2),'#1a0e0a')
    rect(g,15,18,2,3,'#b86848');rect(g,12,22,8,2,K);rect(g,13,22,6,1,'#ffffff');
    rect(g,10,24,12,2,'#2a1a14');rect(g,7,20,2,4,'#2a1a14');rect(g,23,20,2,4,'#2a1a14')
    rect(g,3,28,26,4,K);rect(g,4,29,24,3,'#f4efe8');rect(g,13,29,6,3,'#f2b080');px(g,13,31,'#c4bccd')
    return g
import json
A='abcdefghijklmnopqrstuvwxyzABCDEFGHIJ'
out=[]
for n,f in enumerate((one,two,three),1):
    g=f();cs=sorted({c for r in g for c in r});m={c:A[i] for i,c in enumerate(cs)};out.append({'pal':{A[i]:c for i,c in enumerate(cs)},'px':[''.join(m[c] for c in r) for r in g]})
    im=Image.new('RGB',(32,32));im.putdata([tuple(int(c.lstrip('#').ljust(3,'0')[i:i+2] if len(c)>4 else '00',16) for i in(0,2,4)) for r in g for c in r]);im.save(f'art{n}.png')
json.dump(out,open('art.json','w'))

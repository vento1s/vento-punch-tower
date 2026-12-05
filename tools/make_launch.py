"""v221 full-screen launch art (python3 tools/make_launch.py art/launch.png): the app icon's scene carried out to the screen edges (same cell size and spot as the icon)."""
import sys, math, random
import os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import make_icon as M
from PIL import Image
G=32

def compose_tall(Wc,Hc,ox,oy,WL=3):
    random.seed(7)
    px=[[None]*Wc for _ in range(Hc)]
    def put(x,y,c):
        if 0<=x<Wc and 0<=y<Hc and c: px[y][x]=c
    lava0=oy+28
    for y in range(Hc):
        for x in range(Wc):
            t=max(0,min(1,(y-(oy-40))/(lava0-(oy-40))))
            r,g,b=(11+40*t**2,8+6*t**2,17+4*t)
            px[y][x]='#%02x%02x%02x'%(int(r),int(g),int(b))
    for y in range(Hc):
        for x in list(range(0,WL))+list(range(Wc-WL,Wc)):
            xx=x
            mortar=(y%4==3) or ((xx+(2 if (y//4)%2 else 0))%6==5)
            put(x,y,'#1c1626' if mortar else ('#2c2438' if (xx+y)%5 else '#342a42'))
    # older floors further up the shaft: intact brick slabs, dimmer the higher they are
    for k,base in enumerate(range(oy-16,-6,-14)):
        dim=max(.25,1-.18*(k+1))
        for y in range(base,base+5):
            for x in range(WL,Wc-WL):
                mortar=(y-base)%3==2 or ((x+(3 if ((y-base)//3)%2 else 0))%6==0)
                c=M.BRICK[1] if mortar else (M.BRICK[2] if y==base else M.BRICK[0])
                h=c.lstrip('#');rr,gg,bb=[int(int(h[i:i+2],16)*dim) for i in (0,2,4)]
                put(x,y,'#%02x%02x%02x'%(rr,gg,bb))
    top0,top1=oy+2,oy+7;cx=ox+19
    for y in range(top0,top1):
        for x in range(WL,Wc-WL):
            if abs(x+.5-cx)<3.2-(y-top0)*.2:continue
            mortar=(y-top0)%3==2 or ((x+(3 if ((y-top0)//3)%2 else 0))%6==0)
            put(x,y,M.BRICK[1] if mortar else (M.BRICK[2] if y==top0 else M.BRICK[0]))
    for y in range(oy-11,top1):
        w=3.2-(y-top0)*.2 if y>=top0 else 3.4+(top0-y)*.6
        for x in range(WL,Wc-WL):
            d=abs(x+.5-cx)
            if d<w and (y>=top0 or d<w-.2):
                k=1-d/(w+.5)*.9+random.uniform(-.08,.08)-(0 if y>=top0 else (top0-y)*.06)
                if k>.2:put(x,y,M.FIRE(k))
    for y in range(top0,top1):
        w=3.2-(y-top0)*.2
        for sd in (-1,1):
            put(int(math.floor(cx+sd*w))+(0 if sd>0 else 0),y,'#2a120c')
    for (x,y,sz) in [(12,0,2),(25,0,2),(9,1,1),(28,1,1),(14,8,1),(26,9,2),(6,10,1),(15,1,1),(23,1,1),(20,-6,2),(10,-4,1),(31,-3,1),(-4,-2,1),(36,4,2),(-6,6,1)]:
        for dy in range(sz):
            for dx in range(sz):put(ox+x+dx,oy+y+dy,M.BRICK[2] if dy==0 else M.BRICK[0])
    for x in range(Wc):
        w=round(math.sin(x*.7)*.8+math.sin(x*.23+1)*.7);y=lava0+w
        put(x,y,'#ffe27a')
        for yy in range(y+1,y+3):put(x,yy,'#ff8a1a')
        for yy in range(y+3,Hc):
            dep=yy-y;wv=round(math.sin(x*.5+dep*.3)*1.2)
            put(x,yy,'#c8341a' if dep+wv<12 else '#a82a14' if dep+wv<24 else '#8a1c10' if dep+wv<38 else '#6a140c')
    for i in range(90):
        x=random.randint(0,Wc-2);y=random.randint(lava0+3,Hc-1);put(x,y,'#6a140c');put(x+1,y,'#6a140c')
    for i in range(40): # glowing cracks and bubbles in the deep lava
        x=random.randint(1,Wc-6);y=random.randint(lava0+6,Hc-2);L=random.randint(2,5)
        for j in range(L):put(x+j,y+(1 if j%3==2 else 0),'#ff8a1a' if j%2 else '#ffb030')
    for i in range(10):
        x=random.randint(2,Wc-3);y=random.randint(lava0+4,lava0+20);put(x,y,'#ffd04a');put(x,y-1,'#ffe27a')
    for (x,y) in [(8,24),(23,23),(12,25),(27,25),(4,22),(-3,24),(35,22),(40,25)]:put(ox+x,oy+y,'#ffd04a')
    hx,hy=cx-9,oy+11
    body={(hx+c,hy+r) for r,row in enumerate(M.RISE) for c,ch in enumerate(row) if ch!='.'}
    for (x,y) in list(body):
        for (dx,dy) in [(-1,0),(1,0),(0,-1),(0,1),(-2,0),(2,0),(0,1),(-1,-1),(1,-1),(0,-2)]:
            p=(x+dx,y+dy)
            if p in body:continue
            d=abs(dx)+abs(dy);k=(.75 if d==1 else .4)+random.uniform(-.15,.12)-max(0,y-oy-20)*.04
            put(p[0],p[1],M.FIRE(k))
    for i in range(14):
        x=hx+random.randint(0,9);y=hy+3-random.randint(0,4)
        if (x,y) not in body:put(x,y,M.FIRE(random.uniform(.3,.9)))
    for r,row in enumerate(M.RISE):
        for c,ch in enumerate(row):
            if ch!='.':put(hx+c,hy+r,M.PAL[ch])
    fx,fy=hx+8,hy-7
    for y in range(8):
        for x in range(-2,6):
            d=math.hypot(x-1.5,y-4)
            if d<4.4+math.sin(y*1.7)*.5:put(fx+x,fy+y,M.FIRE(1-d/5+random.uniform(0,.12)))
    for r,row in enumerate(["sss","sSs","sss"]):
        for c,ch in enumerate(row):put(fx+c,fy+3+r,{'s':'#fff6d0','S':'#ffd04a'}[ch])
    img=Image.new('RGBA',(Wc,Hc))
    for y in range(Hc):
        for x in range(Wc):img.putpixel((x,y),M.hexc(px[y][x]))
    return img

if __name__=='__main__':
    # art/launch.png: 1 px per cell. The icon's 32x32 art sits at (32,88), its middle at cell (48,104); the game scales it so one cell matches the icon
    # v224: 96 wide, walls 22 cells each side, so the shaft (22..73) is centred on the icon's middle column 48
    Wc,Hc,WL=96,200,22
    compose_tall(Wc,Hc,32,88,WL).convert('RGB').save(sys.argv[1] if len(sys.argv)>1 else 'launch.png',optimize=True)

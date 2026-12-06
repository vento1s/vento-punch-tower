import sys
from PIL import Image
from collections import Counter
SRC=sys.argv[1];OUT=sys.argv[2]
src=Image.open(SRC).convert('RGBA')
# white background -> transparent (soft edge kept as alpha for the vote)
px=src.load();w,h=src.size
for y in range(h):
  for x in range(w):
    r,g,b,a=px[x,y]
    if r>242 and g>242 and b>242:px[x,y]=(255,255,255,0)
def pixelate(im,cell,keep_smoke):
  w,h=im.size;W2,H2=w//cell,h//cell;out=Image.new('RGBA',(W2,H2),(0,0,0,0));op=out.load();ip=im.load()
  for cy in range(H2):
    for cx in range(W2):
      cnt=Counter();tot=0
      for y in range(cy*cell+2,cy*cell+cell-2,2):
        for x in range(cx*cell+2,cx*cell+cell-2,2):
          r,g,b,a=ip[x,y];tot+=1
          if a<128:cnt['bg']+=1;continue
          cnt[(r//24*24+12,g//24*24+12,b//24*24+12)]+=1
      c,n=cnt.most_common(1)[0]
      if c=='bg' and n>tot*.55:continue
      if c=='bg':c=[k for k,_ in cnt.most_common() if k!='bg'][0]
      r,g,b=c
      if not keep_smoke and abs(r-g)<20 and abs(g-b)<20 and r>150:continue  # grey smoke puffs
      op[cx,cy]=(r,g,b,255)
  bb=out.getbbox();return out.crop(bb)
def snap(im):
  # a small fixed palette so it reads as clean pixel art
  P=[(13,10,8),(18,40,150),(30,80,230),(60,140,250),(170,215,255),(245,245,250),(160,165,180),(110,115,130),(200,50,40),(240,110,60),(255,140,40),(255,210,60),(255,250,220),(225,225,230)]
  p=im.load()
  for y in range(im.size[1]):
    for x in range(im.size[0]):
      r,g,b,a=p[x,y]
      if not a:continue
      best=min(P,key=lambda c:(c[0]-r)**2*1.2+(c[1]-g)**2*1.6+(c[2]-b)**2)
      p[x,y]=best+(255,)
  return im
CELL=20
# flying in from the lower right toward him: steeper (about 40 deg) and mirrored to point up-left
fly=src.rotate(19,Image.BICUBIC,expand=True,fillcolor=(255,255,255,0)).transpose(Image.FLIP_LEFT_RIGHT)
f=snap(pixelate(fly,CELL,True));f.save(OUT+'/rocket_fist_fly.png')
# worn: glove + cuff only, pointing straight up
glove=src.crop((680,220,1230,700))
up=glove.rotate(69,Image.BICUBIC,expand=True,fillcolor=(255,255,255,0))
u=snap(pixelate(up,CELL,False));u.save(OUT+'/rocket_fist_up.png')
print('fly',f.size,'up',u.size)
# clean the worn one: no flame left on it, a closed black outline
u=Image.open(OUT+'/rocket_fist_up.png').convert('RGBA');p=u.load();W2,H2=u.size
FLAME={(255,210,60),(255,250,220),(255,140,40),(240,110,60)}
for y in range(H2):
  for x in range(W2):
    if p[x,y][3] and p[x,y][:3] in FLAME and y>H2*.6:p[x,y]=(0,0,0,0)
u=u.crop(u.getbbox());u2=Image.new('RGBA',(u.width+2,u.height+2),(0,0,0,0));u2.alpha_composite(u,(1,1));p=u2.load()
add=[]
for y in range(u2.height):
  for x in range(u2.width):
    if p[x,y][3]:continue
    for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
      xx,yy=x+dx,y+dy
      if 0<=xx<u2.width and 0<=yy<u2.height and p[xx,yy][3] and p[xx,yy][:3]!=(13,10,8):add.append((x,y));break
for x,y in add:p[x,y]=(13,10,8,255)
u2=u2.crop(u2.getbbox());u2.save(OUT+'/rocket_fist_up.png');print('up clean',u2.size)
# the converted cuff is noise: keep the glove (rows 0-17) and draw the cuff the original shows - white and red bands, grey shading
u=Image.open(OUT+'/rocket_fist_up.png').convert('RGBA')
g=u.crop((0,0,u.width,18))
CUFF=['...KKKKKKKKKK.....','...KwwwwwwwgK.....','...KrrrrrrrRK.....','...KwwwwwwwgK.....','...KrrrrrrrRK.....','...KwwwwwwwgK.....','...KKKKKKKKKK.....']
C={'K':(13,10,8),'w':(245,245,250),'g':(160,165,180),'r':(240,110,60),'R':(200,50,40)}
out=Image.new('RGBA',(u.width,18+len(CUFF)),(0,0,0,0));out.alpha_composite(g,(0,0));p=out.load()
for i,row in enumerate(CUFF):
  for x,ch in enumerate(row):
    if ch!='.':p[x,18+i]=C[ch]+(255,)
out=out.crop(out.getbbox());out.save(OUT+'/rocket_fist_up.png');print('up final',out.size)

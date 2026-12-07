# v256 sample HD block (90s arcade look) - 192x20 tile at the 2x backing scale, seamless left-right
import random
from PIL import Image
random.seed(7)
W,H=192,20;BW=24
im=Image.new('RGB',(W,H));px=im.load()
MORT=(46,26,22);MORT_L=(78,48,40)
tones=[(214,112,74),(190,90,58),(162,70,46),(128,52,36),(96,38,28)]
for y in range(H):
  for x in range(W):px[x,y]=MORT
def brick(x0,y0,w,h,shade):
  t=[tuple(max(0,min(255,c+shade)) for c in tt) for tt in tones]
  for y in range(h):
    for x in range(w):
      X=(x0+x)%W;Y=y0+y
      k=2
      if y==0 or x==0:k=0
      elif y==1 or x==1:k=1
      elif y==h-1 or x==w-1:k=4
      elif y==h-2 or x==w-2:k=3
      r=random.random()
      if 1<k<3 and r<.10:k=3
      elif 1<k<3 and r<.16:k=1
      px[X,Y]=t[k]
  # chip on a corner now and then
  if random.random()<.35:
    cx=x0+random.choice([1,w-3]);px[cx%W,y0+h-2]=MORT;px[(cx+1)%W,y0+h-2]=MORT
for row in range(2):
  y0=row*10+1;off=0 if row==0 else BW//2
  for i in range(W//BW+1):
    x0=i*BW-off+1
    brick(x0,y0,BW-1,9-(1 if row==1 else 0),random.randint(-14,12))
for x in range(W):px[x,0]=MORT_L;px[x,H-1]=(30,16,14)
im.save('art/hd/blocks/brick.png')
print(im.size)

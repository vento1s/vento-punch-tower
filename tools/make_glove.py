from PIL import Image
im=Image.open('/mnt/user-data/uploads/b526775e-image.png').convert('RGB');p=im.load()
C=25;OX=184-C;OY=238-C;COLS=20;ROWS=24
def avg(cx,cy):
  s=[0,0,0];n=0
  for y in range(OY+cy*C+7,OY+cy*C+C-7,2):
    for x in range(OX+cx*C+7,OX+cx*C+C-7,2):
      r,g,b=p[x,y];s[0]+=r;s[1]+=g;s[2]+=b;n+=1
  return tuple(v//n for v in s)
def key(c):
  r,g,b=c
  if r<70:return None            # dark: outline or background, decided below
  if g>170 and b>140:return 'w'   # cream band
  if g>110:return 'W'             # pale highlight
  if g>60:return 'R'              # light red
  if r>185:return 'r'             # main red (the image paints it in two near shades)
  if r>130:return 'q'
  return 'Q'
grid=[[key(avg(x,y)) for x in range(COLS)] for y in range(ROWS)]
rows=[]
for y in range(ROWS):
  row=''
  for x in range(COLS):
    k=grid[y][x]
    if k is None:
      near=any(0<=y+dy<ROWS and 0<=x+dx<COLS and grid[y+dy][x+dx] for dx,dy in((1,0),(-1,0),(0,1),(0,-1)))
      k='k' if near else '.'
    row+=k
  rows.append(row)
for r in rows:print(r)
import json;json.dump(rows,open('rows.json','w'))

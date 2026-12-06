from PIL import Image
from collections import Counter
import json
im=Image.open('/mnt/user-data/uploads/3ac24950-image.png').convert('RGB');p=im.load()
X0,X1,Y0,Y1=26,274,572,905
COLS=44;cw=(X1-X0)/COLS;ROWS=round((Y1-Y0)/cw)
PAL=[('k',(12,28,70)),('Q',(30,86,168)),('q',(60,142,224)),('r',(124,198,246)),('R',(196,236,255)),('W',(255,255,255))]
def cell(cx,cy):
  cnt=Counter()
  for y in range(int(Y0+cy*cw)+1,int(Y0+(cy+1)*cw)):
    for x in range(int(X0+cx*cw)+1,int(X0+(cx+1)*cw)):
      r,g,b=p[x,y]
      if r+g+b<70:cnt['.']+=1;continue
      if b<r+15 and r+g+b<200:cnt['.']+=1;continue
      best=min(PAL,key=lambda c:(c[1][0]-r)**2+(c[1][1]-g)**2+(c[1][2]-b)**2)[0];cnt[best]+=1
  c,n=cnt.most_common(1)[0];return c
g=[[cell(x,y) for x in range(COLS)] for y in range(ROWS)]
def nb(x,y):return sum(1 for dx,dy in((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)) if 0<=x+dx<COLS and 0<=y+dy<ROWS and g[y+dy][x+dx]!='.')
for it in range(2):
  for y in range(ROWS):
    for x in range(COLS):
      if g[y][x]!='.' and nb(x,y)<=2:g[y][x]='.'      # snow specks and stray sparkles off
add=[]
for y in range(ROWS):
  for x in range(COLS):
    if g[y][x]=='.' and any(0<=x+dx<COLS and 0<=y+dy<ROWS and g[y+dy][x+dx] not in '.k' for dx,dy in((1,0),(-1,0),(0,1),(0,-1))):add.append((x,y))
for x,y in add:g[y][x]='k'
rows=[''.join(r) for r in g]
while len(rows)<72:rows.append(rows[-1])
rows=rows[:72]
json.dump(rows,open('ice_full.json','w'));print(ROWS,len(rows[0]))

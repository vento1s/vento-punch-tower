import json
rows=[list(r) for r in json.load(open('ice_full.json'))[:58]]
H=len(rows);W=len(rows[0])
# 1) no spikes: everything above the knuckle line goes
for y in range(0,10):rows[y]=['.']*W
for y in (10,11):        # what is left of a spike's base on the knuckles: trim to the knuckle row
  for x in range(W):
    if rows[y][x]!='.' and (y==10 and rows[y+1][x]=='.'):rows[y][x]='.'
# 2) the icicles sticking out at the sides
for y in range(36,50):
  for x in range(W):
    if x<3 or x>38:rows[y][x]='.'
# 3) the forearm runs on below the screen (repeat a real forearm row, not the bottom outline)
arm=rows[56][:]
rows=rows[:57]
while len(rows)<72:rows.append(arm[:])
# drop anything that is now loose, then outline the shape again (thin)
for y in range(H if H<72 else 72):pass
g=rows;H=len(g)
for y in range(H):
  for x in range(W):
    if g[y][x]=='k':g[y][x]='.'
add=[]
for y in range(H):
  for x in range(W):
    if g[y][x]=='.' and any(0<=x+dx<W and 0<=y+dy<H and g[y+dy][x+dx] not in '.k' for dx,dy in((1,0),(-1,0),(0,1),(0,-1))):add.append((x,y))
for x,y in add:g[y][x]='k'
# the dark seams between the fingers came from the source's own outline colour: put them back as the darker blue
src=json.load(open('ice_full.json'))
for y in range(10,57):
  for x in range(W):
    if src[y][x]=='k' and g[y][x] not in '.k':
      inside=all(0<=x+dx<W and g[y][x+dx]!='.' for dx in (-2,2))
      if inside:g[y][x]='k'
rows=[''.join(r) for r in g]
json.dump(rows,open('ice_soft.json','w'))

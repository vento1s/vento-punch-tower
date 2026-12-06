from PIL import Image
# bit pointing UP (19 x 28). K outline, W chrome, g/G greys, Y yellow, L light, O shade, D dark grip, H hose
UP=[
"........K..........",
".......KWK.........",
".......KWK.........",
".......KWK.........",
".......KWK.........",
"......KgWgK........",
"......KKKKK........",
".....KgWWgGK.......",
".....KgWWgGK.......",
".....KgWWgGK.......",
"....KKKKKKKKK......",
"....KLYYYYYOK......",
"....KKKKKKKKKKK....",
"....KLYYYYYOKHHK...",
"...KKKKKKKKKKK.HK..",
"...KLLYYYYYYOK.KHK.",
"...KLYKKKKKYOK..KHK",
"...KLYYYYYYYOK..KHK",
"...KLYKKKKKYOK..KHK",
"...KLYYYYYYYOK..KHK",
"...KLYKKKYYYOK..KHK",
"...KLYYYYYYOOK.KHK.",
"...KKKKKKKKKKKKHK..",
"KKKKKKKKKKKKKKKK...",
"KDDDDGgWWggGDDDDK..",
"KDDDDGggggggDDDDK..",
"KKKKKKKKKKKKKKKKK..",
]
PAL={'K':(13,10,8),'W':(236,238,246),'g':(168,172,186),'G':(110,108,122),'Y':(255,200,40),'L':(255,236,140),'O':(214,130,12),'D':(70,68,82),'H':(52,50,62)}
w=max(len(r) for r in UP);im=Image.new('RGBA',(w,len(UP)),(0,0,0,0));p=im.load()
for y,r in enumerate(UP):
  for x,c in enumerate(r):
    if c!='.':p[x,y]=PAL[c]+(255,)
im.save('drill_up.png')
fr=[im,im.rotate(-90,expand=True),im.rotate(180,expand=True),im.rotate(90,expand=True)]
cw=max(f.width for f in fr);ch=max(f.height for f in fr)
st=Image.new('RGBA',(cw*4,ch),(0,0,0,0))
for i,f in enumerate(fr):st.alpha_composite(f,(i*cw+(cw-f.width)//2,(ch-f.height)//2))
st.save('drill_spin.png');print(im.size,cw,ch)
S=8;out=Image.new('RGBA',(st.width*S//2+im.width*S+20,max(im.height*S,st.height*S//2)),(60,40,40,255))
out.alpha_composite(im.resize((im.width*S,im.height*S),0),(0,0));out.alpha_composite(st.resize((st.width*S//2,st.height*S//2),0),(im.width*S+20,0));out.save('preview.png')

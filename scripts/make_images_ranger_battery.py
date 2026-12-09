import sys,os
from PIL import Image,ImageDraw,ImageFont,ImageOps
D=sys.argv[1]
J=[('g/0.png','01-ford-ranger-rocky-trail',None,(.5,.5)),
('g/1.png','02-ford-ranger-cabin-touchscreen','Inside the Ford Ranger',(.5,.5)),
('cs/16.png','03-hand-with-spanner-engine-bay',None,(.5,.5)),
('g/2.png','04-ford-ranger-parked-coast','Parked Ford Ranger',(.5,.6)),
('cs/5.png','05-ford-ranger-driver-display',None,(.5,.5))]
F='C:/Windows/Fonts/bahnschrift.ttf'
for src,n,t,c in J:
    im=ImageOps.fit(Image.open(src).convert('RGB'),(1200,675),Image.LANCZOS,centering=c)
    if t:
        d=ImageDraw.Draw(im); a=ImageFont.truetype(F,27); b=ImageFont.truetype(F,18)
        w=int(max(d.textlength(t,a),d.textlength('Jefferson Ford, Mentone',b)))+48
        d.rounded_rectangle((36,36,36+w,36+86),14,fill='white'); d.text((60,48),t,font=a,fill=(20,24,30)); d.text((60,84),'Jefferson Ford, Mentone',font=b,fill=(80,88,98))
    im.save(f'{D}/jpeg/{n}.jpg',quality=88)
    q=86
    while True:
        im.save(f'{D}/webp/{n}.webp',quality=q,method=6)
        if os.path.getsize(f'{D}/webp/{n}.webp')<195000: break
        q-=4
    print(n,Image.open(src).size,os.path.getsize(f'{D}/webp/{n}.webp'),q)
S=Image.new('RGB',(1220,1080),'white')
for i,x in enumerate(J):
    t=Image.open(f'{D}/jpeg/{x[1]}.jpg'); t.thumbnail((600,340)); S.paste(t,((i%2)*610,(i//2)*350))
p=Image.open('g/0.png').crop((1300,450,1800,800)); S.paste(p.resize((500,350)),(610,700)); S.save('final.png')

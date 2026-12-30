"""Code-drawn art in the same layouts the image prompts ask for, so the same cutter handles both."""
import math
from PIL import Image, ImageDraw
M=(255,0,255); OUT=(26,20,35)
def hexc(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
DEF={'skin':'#f2c69a','armor':'#c9d1e0','shade':'#8591ab','dark':'#545d7a','accent':'#d9414e','trim':'#f2c14e','leather':'#6b4430'}

def puppet(C,weapon,bob=0,near=((2,0),(3,0)),far=((-2,0),(-4,0)),cape=0,ang=-30,hand=(5,0),lean=0):
    im=Image.new('RGBA',(68,56),(0,0,0,0)); d=ImageDraw.Draw(im); ox,gy=30,52; hy=39+bob; tx=ox+lean
    d.polygon([(tx-2,hy-13),(tx-4,hy-2),(tx-11-cape,hy+4-cape),(tx-8-cape,hy-4-cape),(tx-6,hy-12)],fill=C['accent'])
    def leg(off,col):
        (kx,ky),(fx,fy)=off; knee=(ox+kx,hy+6+ky); foot=(ox+fx,gy-2+fy)
        d.line([(ox,hy),knee],fill=C[col],width=4); d.line([knee,foot],fill=C[col],width=3)
        d.rectangle([foot[0]-1,foot[1]-1,foot[0]+3,foot[1]+1],fill=C['leather'])
    leg(far,'dark'); leg(near,'shade')
    d.polygon([(tx-5,hy-13),(tx+4,hy-13),(ox+4,hy),(ox-4,hy)],fill=C['armor'])
    d.rectangle([ox-4,hy-2,ox+4,hy-1],fill=C['leather'])
    x,y=tx,hy-20
    d.ellipse([x-5,y-3,x+5,y+7],fill=C['armor']); d.rectangle([x,y+1,x+5,y+4],fill=OUT)
    d.rectangle([x+1,y+2,x+4,y+3],fill=C['skin']); d.line([(x-4,y+1),(x+5,y)],fill=C['trim'])
    d.polygon([(x,y-3),(x-3,y-7),(x-9-cape//2,y-4),(x-6,y-3),(x-3,y-2)],fill=C['accent'])
    sh=(tx+1,hy-10); h=(tx+hand[0],hy-7+hand[1]); a=math.radians(ang); dx,dy=math.cos(a),math.sin(a)
    tip=(h[0]+dx*15,h[1]+dy*15)
    d.line([h,tip],fill=C['armor'] if weapon=='sword' else C['leather'],width=3)
    if weapon=='axe': d.polygon([(tip[0]-dy*6,tip[1]+dx*6),(tip[0]+dx*3,tip[1]+dy*3),(tip[0]+dy*2,tip[1]-dx*2),(tip[0]-dx*4,tip[1]-dy*4)],fill=C['shade'])
    if weapon=='hammer': d.ellipse([tip[0]-5,tip[1]-5,tip[0]+5,tip[1]+5],fill=C['dark'])
    d.line([sh,h],fill=C['shade'],width=3); d.ellipse([sh[0]-3,sh[1]-3,sh[0]+2,sh[1]+1],fill=C['trim'])
    # outline
    a_=im.split()[3]; base=Image.new('RGBA',im.size,(0,0,0,0)); ink=Image.new('RGBA',im.size,OUT+(255,))
    for ex,ey in ((1,0),(-1,0),(0,1),(0,-1)):
        s=Image.new('L',im.size); s.paste(a_,(ex,ey)); base.paste(ink,(0,0),s)
    base.alpha_composite(im); return base

def poses():
    P=[[dict(bob=b,cape=c,ang=20) for b,c in [(0,0),(0,1),(1,1),(1,1),(1,0),(0,0)]]]
    def cyc(path,**kw): return [dict(near=path[i],far=path[(i+3)%6],bob=[0,1,-1][i%3],**kw) for i in range(6)]
    P.append(cyc([((3,0),(5,0)),((1,0),(1,0)),((-1,0),(-3,0)),((-2,0),(-5,-1)),((1,-1),(-1,-4)),((3,-1),(4,-2))],ang=20))
    P.append(cyc([((4,-1),(7,0)),((1,0),(1,0)),((-2,0),(-5,0)),((-3,-1),(-9,-4)),((2,-2),(-3,-6)),((6,-3),(5,-4))],ang=150,cape=4,lean=2,hand=(3,1)))
    J=dict(near=((6,-3),(4,-7)),far=((0,-1),(-6,-5)),ang=-40)
    P.append([dict(bob=4,near=((5,-2),(3,0)),ang=10),dict(J),dict(J,cape=2),dict(J,cape=3,bob=-1),dict(J,cape=4),dict(bob=3,near=((5,-2),(4,0)),ang=10)])
    L=dict(near=((6,0),(8,0)),far=((-4,-1),(-8,0)))
    P.append([dict(ang=-20),dict(ang=-130,hand=(0,-8),lean=-2),dict(L,ang=-80,hand=(4,-7),lean=1),dict(L,ang=-10,hand=(8,-3),lean=3,cape=4,bob=2),dict(L,ang=35,hand=(8,2),lean=3,bob=2),dict(ang=20)])
    P.append([dict(lean=-4,ang=10),dict(lean=-3,bob=2,ang=30),dict(bob=7,near=((6,2),(0,2)),ang=40),dict(bob=9,near=((6,2),(0,2)),lean=4,ang=20),dict(rot=75),dict(rot=90)])
    return P

def character(colors,weapon='sword',path=None):
    C={k:hexc(v) for k,v in {**DEF,**(colors or {})}.items()}
    sheet=Image.new('RGB',(1260,1260),M)
    for r,row in enumerate(poses()):
        for c,p in enumerate(row):
            p=dict(p); rot=p.pop('rot',0); f=puppet(C,weapon,**(p or {}))
            if rot: f=f.rotate(rot,Image.NEAREST,expand=True); f=f.crop(f.getbbox())
            f=f.resize((f.width*3,f.height*3),Image.NEAREST)
            px=c*210+(105-30*3 if not rot else (210-f.width)//2); py=r*210+(195-53*3 if not rot else 195-f.height)
            if r==3 and c in (1,2,3,4): py-=[0,20,35,45,25][c]
            sheet.paste(f,(px,py),f)
    sheet.save(path)

def background(i,path):
    pal=[('#f08a3c','#7a3550','#3a2038','#4a3226'),('#3b4f7e','#232c4e','#161b30','#33303c'),('#2c3b48','#1c2430','#10151d','#3a3844'),('#7ab6e0','#4c7d9c','#24485a','#4a3a2a'),('#c25a5a','#5a2a45','#2a1530','#3a2a2a')][i%5]
    im=Image.new('RGB',(960,480)); d=ImageDraw.Draw(im); a,b=hexc(pal[0]),hexc(pal[1])
    for y in range(0,432,12): d.rectangle([0,y,960,y+11],fill=tuple(int(a[k]+(b[k]-a[k])*y/432) for k in range(3)))
    d.ellipse([660,60,750,150],fill=(255,233,170))
    for n,(base,amp,col) in enumerate([(300,60,pal[1]),(370,40,pal[2])]):
        d.polygon([(0,432)]+[(x,int(base+amp*math.sin(x/960*math.tau*(n+2)+i))) for x in range(0,961,8)]+[(960,432)],fill=hexc(col))
    d.rectangle([0,432,960,480],fill=hexc(pal[3])); d.rectangle([0,432,960,440],fill=(70,120,75))
    im.save(path)

def star(d,cx,cy,r,col):
    d.polygon([(cx+math.cos(math.radians(-90+k*36))*(r if k%2==0 else r*.45),cy+math.sin(math.radians(-90+k*36))*(r if k%2==0 else r*.45)) for k in range(10)],fill=col,outline=OUT,width=4)

def ui_kit(path):
    im=Image.new('RGB',(1254,1254),M); d=ImageDraw.Draw(im); gold=(230,175,60); dark=(36,32,44)
    def box(b,fill): d.rectangle(b,fill=fill,outline=OUT,width=6); d.rectangle([b[0]+8,b[1]+8,b[2]-8,b[3]-8],outline=gold,width=10)
    box([40,40,450,610],dark); box([560,120,1200,440],(150,40,45))
    for k,c in enumerate([(190,45,45),(55,150,70),(110,110,118)]): box([40+k*320,660,330+k*320,780],c)
    box([1010,625,1210,825],dark); box([40,850,940,930],dark)
    star(d,110,1080,85,(255,205,60)); star(d,300,1080,85,(130,130,140))
    d.arc([445,995,535,1095],180,360,fill=(180,180,190),width=18); box([425,1045,555,1155],gold)
    d.ellipse([610,985,790,1165],fill=dark,outline=gold,width=14)
    box([830,995,1010,1165],dark); d.rectangle([885,1035,905,1125],fill=gold); d.rectangle([935,1035,955,1125],fill=gold)
    d.polygon([(1040,1140),(1035,1020),(1090,1070),(1130,995),(1170,1070),(1225,1020),(1220,1140)],fill=gold,outline=OUT,width=5)
    im.save(path)

def icons(path):
    im=Image.new('RGB',(1200,1200),M); d=ImageDraw.Draw(im); gold=(240,180,50); red=(205,45,55); steel=(190,198,210); wood=(130,85,50)
    def at(i): return (i%4)*300+150,(i//4)*300+150
    def poly(i,pts,col): cx,cy=at(i); d.polygon([(cx+a,cy+b) for a,b in pts],fill=col,outline=OUT,width=8)
    def circ(i,dx,dy,r,col): cx,cy=at(i); d.ellipse([cx+dx-r,cy+dy-r,cx+dx+r,cy+dy+r],fill=col,outline=OUT,width=8)
    circ(0,0,0,95,gold); poly(0,[(0,-45),(35,0),(0,45),(-35,0)],(255,225,120))
    for dx,dy in [(-55,45),(55,45),(0,-20)]: circ(1,dx,dy,55,gold)
    for i in (2,3): poly(i,[(-100,-10),(100,-10),(100,90),(-100,90)],red); poly(i,[(-100,-10),(-80,-75),(80,-75),(100,-10)],gold)
    circ(4,0,25,75,red); poly(4,[(-25,-100),(25,-100),(25,-45),(-25,-45)],wood)
    poly(5,[(0,95),(-100,-10),(-90,-70),(-45,-85),(0,-45),(45,-85),(90,-70),(100,-10)],red)
    for i,col in ((6,steel),(7,gold)): poly(i,[(-75,55),(55,-75),(95,-95),(75,-55),(-55,75)],col); poly(i,[(-95,20),(-70,5),(-5,70),(-20,95)],gold)
    for i,col in ((8,wood),(9,gold),(10,steel)): poly(i,[(-85,-85),(85,-85),(75,30),(0,100),(-75,30)],col)
    poly(11,[(-60,-80),(20,-80),(20,30),(95,45),(95,90),(-60,90)],red)
    poly(12,[(-100,0),(0,-85),(0,-35),(95,-35),(95,35),(0,35),(0,85)],gold)
    poly(13,[(100,0),(0,-85),(0,-35),(-95,-35),(-95,35),(0,35),(0,85)],gold)
    poly(14,[(0,-100),(85,0),(35,0),(35,95),(-35,95),(-35,0),(-85,0)],gold)
    poly(15,[(-95,-95),(-60,-85),(90,65),(65,90),(-85,-60)],steel); poly(15,[(95,-95),(60,-85),(-90,65),(-65,90),(85,-60)],steel)
    im.save(path)

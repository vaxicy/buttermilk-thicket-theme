# -*- coding: utf-8 -*-
"""Buttermilk & Thicket Theme - icon candidates. Code-drawn, transparent, flat."""
import io, math, os
from PIL import Image, ImageDraw, ImageFont

S=3; W=1024
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(ROOT,"assets","logo-candidates")

CREAM=(253,245,230,255)
BLUSH=(247,206,211,255)
ROSE=(183,112,118,255)
SAGE=(171,181,138,255)
MOSS=(159,180,115,255)
DEEPGREEN=(11,56,35,255)
TEAL=(9,81,92,255)
NAVY=(52,60,85,255)
STEEL=(95,108,132,255)
TAUPE=(76,76,84,255)
INK=(43,52,58,255)
PAPER=(235,229,223,255)

LIGHT_BG=(208,204,188,255)
DARK_BG=(37,45,43,255)
LIGHT_INK=(43,52,58,255)
DARK_INK=(253,245,230,255)
FONT_DIR=r"C:\Windows\Fonts"

def font(n,s):
    try: return ImageFont.truetype(os.path.join(FONT_DIR,n),s)
    except Exception: return ImageFont.load_default()
def scr(p): return (p[0]*S,p[1]*S)
def wd(v): return max(1,int(round(v*S)))
def canvas(): return Image.new("RGBA",(W*S,W*S),(0,0,0,0))
def finish(i): return i.resize((W,W),Image.LANCZOS)
def poly(d,pts,c): d.polygon([scr(p) for p in pts],fill=c)
def disc(d,ctr,r,c): d.ellipse([ctr[0]*S-r*S,ctr[1]*S-r*S,ctr[0]*S+r*S,ctr[1]*S+r*S],fill=c)
def rrect(d,b,r,c): d.rounded_rectangle([b[0]*S,b[1]*S,b[2]*S,b[3]*S],radius=r*S,fill=c)
def line(d,pts,c,w): d.line([scr(p) for p in pts],fill=c,width=wd(w),joint="curve")
def bez(p0,p1,p2,n=48):
    out=[]
    for i in range(n+1):
        t=i/n;u=1-t
        out.append((u*u*p0[0]+2*u*t*p1[0]+t*t*p2[0],u*u*p0[1]+2*u*t*p1[1]+t*t*p2[1]))
    return out
def leaf(d,cx,cy,ang,ln,col):
    right=bez((0,0),(ln*0.5,-ln*0.4),(0,-ln))
    left=bez((0,-ln),(-ln*0.5,-ln*0.4),(0,0))
    ca,sa=math.cos(ang),math.sin(ang)
    poly(d,[(cx+x*ca-y*sa,cy+x*sa+y*ca) for x,y in right+left],col)
def berries(d,cx,cy,n=3):
    for i in range(n):
        a=-math.pi/2+(i-(n-1)/2)*0.9
        disc(d,(cx+52*math.cos(a),cy+52*math.sin(a)),32,ROSE)
    disc(d,(cx,cy),26,SAGE)

def cand_cream_jar():
    img=canvas();d=ImageDraw.Draw(img)
    rrect(d,(300,430,724,850),70,CREAM)
    rrect(d,(320,360,704,470),42,SAGE)
    rrect(d,(360,560,664,660),26,BLUSH)
    line(d,[(512,360),(512,240),(690,180)],DEEPGREEN,18)
    leaf(d,590,250,math.radians(-70),150,MOSS)
    leaf(d,640,210,math.radians(-30),130,SAGE)
    berries(d,690,180,3)
    return finish(img)

def cand_thicket_arch():
    img=canvas();d=ImageDraw.Draw(img)
    r=(724-300)//2
    d.pieslice([300*S,190*S,724*S,(190+2*r)*S],180,360,fill=DEEPGREEN)
    d.rectangle([300*S,(190+r)*S,724*S,850*S],fill=DEEPGREEN)
    disc(d,(512,430),120,CREAM)
    line(d,[(340,850),(340,520)],SAGE,22)
    line(d,[(684,850),(684,520)],SAGE,22)
    berries(d,410,680,3); berries(d,614,700,3)
    return finish(img)

def cand_layer_stack():
    img=canvas();d=ImageDraw.Draw(img)
    for i,col in enumerate((NAVY,STEEL,TAUPE,SAGE,CREAM)):
        y=820-i*128
        rrect(d,(232,y-70,792,y+58),28,col)
    disc(d,(790,300),54,ROSE)
    leaf(d,740,320,math.radians(-120),140,MOSS)
    return finish(img)

def cand_berry_wreath():
    img=canvas();d=ImageDraw.Draw(img)
    for i in range(8):
        a=i*math.pi/4
        bx=512+220*math.cos(a);by=512+220*math.sin(a)
        leaf(d,bx,by,a+math.pi/2,145,MOSS if i%2 else SAGE)
    for i in range(4):
        a=-math.pi/2+i*math.pi/2
        disc(d,(512+150*math.cos(a),512+150*math.sin(a)),42,ROSE)
    disc(d,(512,512),120,CREAM)
    disc(d,(512,512),48,TEAL)
    return finish(img)

def cand_bottle():
    img=canvas();d=ImageDraw.Draw(img)
    rrect(d,(452,190,572,310),26,TEAL)
    poly(d,[(452,300),(572,300),(654,460),(654,830),(370,830),(370,460)],CREAM)
    rrect(d,(410,540,614,650),22,BLUSH)
    disc(d,(512,596),42,ROSE)
    return finish(img)

def cand_bramble_gate():
    img=canvas();d=ImageDraw.Draw(img)
    line(d,[(260,860),(260,420)],DEEPGREEN,34)
    line(d,[(764,860),(764,420)],DEEPGREEN,34)
    top=bez((260,420),(512,220),(764,420))
    line(d,top,DEEPGREEN,34)
    disc(d,(512,440),150,CREAM)
    for x,y in ((330,600),(694,620),(512,700)):
        berries(d,x,y,3)
    leaf(d,350,720,math.radians(-70),150,SAGE)
    leaf(d,674,740,math.radians(-110),150,MOSS)
    return finish(img)

CANDIDATES=[
 ("01","cream-jar",cand_cream_jar),("02","thicket-arch",cand_thicket_arch),
 ("03","layer-stack",cand_layer_stack),("04","berry-wreath",cand_berry_wreath),
 ("05","buttermilk-bottle",cand_bottle),("06","bramble-gate",cand_bramble_gate),
]

def centered(d,ctr,text,f,col):
    b=d.textbbox((0,0),text,font=f)
    d.text((ctr[0]-(b[2]-b[0])/2-b[0],ctr[1]-(b[3]-b[1])/2-b[1]),text,font=f,fill=col)

def sheet(icons,bg,ink,path):
    cw,ch=420,540;m,g,h=40,26,118
    sw=m*2+cw*3+g*2;sh=m+h+ch*2+g+m
    im=Image.new("RGBA",(sw,sh),bg);d=ImageDraw.Draw(im)
    ft=font("segoeuib.ttf",40);fn=font("segoeuib.ttf",30)
    fna=font("segoeui.ttf",26);fs=font("segoeui.ttf",20)
    centered(d,(sw/2,m+34),"BUTTERMILK & THICKET THEME",ft,ink)
    centered(d,(sw/2,m+82),"icon candidates",fs,ink)
    for i,(num,name,icon) in enumerate(icons):
        r,c=divmod(i,3);gx=m+c*(cw+g);gy=m+h+r*(ch+g)
        im.alpha_composite(icon.resize((260,260),Image.LANCZOS),(gx+(cw-260)//2,gy+30))
        centered(d,(gx+cw/2,gy+330),num,fn,ink)
        centered(d,(gx+cw/2,gy+372),name,fna,ink)
        centered(d,(gx+cw/2,gy+404),"1024 x 1024  PNG",fs,ink)
    save(im.convert("RGB"),path)

def strip(icons,path):
    sz,g,m=150,18,30
    sw=m*2+sz*len(icons)+g*(len(icons)-1);sh=m*2+sz+34
    im=Image.new("RGBA",(sw,sh),LIGHT_BG);d=ImageDraw.Draw(im)
    f=font("segoeuib.ttf",20)
    for i,(num,_n,icon) in enumerate(icons):
        x=m+i*(sz+g)
        im.alpha_composite(icon.resize((sz,sz),Image.LANCZOS),(x,m))
        centered(d,(x+sz/2,m+sz+16),num,f,LIGHT_INK)
    save(im.convert("RGB"),path)

def save(img,path):
    buf=io.BytesIO();img.save(buf,format="PNG")
    os.makedirs(os.path.dirname(path),exist_ok=True)
    with open(path,"wb") as fh: fh.write(buf.getvalue())

def main():
    os.makedirs(OUT,exist_ok=True)
    icons=[]
    for num,name,fn in CANDIDATES:
        icon=fn();box=icon.getbbox()
        if box is None: raise AssertionError(name+" empty")
        if box[0]<70 or box[1]<70 or box[2]>954 or box[3]>954:
            raise AssertionError(name+" out of safe area: "+str(box))
        save(icon,os.path.join(OUT,"%s-%s.png"%(num,name)))
        print("wrote",num,name,box)
        icons.append((num,name,icon))
    sheet(icons,LIGHT_BG,LIGHT_INK,os.path.join(OUT,"contact-light.png"))
    sheet(icons,DARK_BG,DARK_INK,os.path.join(OUT,"contact-dark.png"))
    strip(icons,os.path.join(OUT,"inline-strip.png"))
    print("wrote contact sheets")

if __name__=="__main__": main()


"""Draw six large-form directions plus the plain baseline; same pose, empty hands."""
import sys
from PIL import Image, ImageDraw, ImageFont
S=3; W,H=440,840; CX=220; T=20
SK,HA,TO,TI,BO,SH=(228,)*3,(70,)*3,(165,)*3,(205,)*3,(120,)*3,(45,)*3
class F:
    def __init__(s):
        s.im=Image.new("RGB",(W*S,H*S),"white"); s.d=ImageDraw.Draw(s.im)
    def P(s,pts,c): s.d.polygon([((CX+x)*S,(T+y)*S) for x,y in pts],fill=c,outline=(20,)*3,width=S*2)
    def M(s,pts,c): s.P(pts+[(-x,y) for x,y in reversed(pts)],c)      # mirrored about centre
    def B(s,pts,c): s.P(pts,c); s.P([(-x,y) for x,y in pts],c)        # one per side
    def E(s,x,y,rx,ry,c): s.d.ellipse([(CX+x-rx)*S,(T+y-ry)*S,(CX+x+rx)*S,(T+y+ry)*S],fill=c,outline=(20,)*3,width=S*2)
    def R(s,x0,y0,x1,y1,r,c): s.d.rounded_rectangle([(CX+x0)*S,(T+y0)*S,(CX+x1)*S,(T+y1)*S],r*S,fill=c,outline=(20,)*3,width=S*2)
    def head(s,top=0): s.E(0,top+64,42,56,SK)
    def neck(s,w,a,b): s.M([(w,a),(w,b)],SK)
    def hands(s,x,y): s.E(x,y,11,17,SK); s.E(-x,y,11,17,SK)
    def shoes(s,x,y=770): s.B([(x-16,y-14),(x+14,y-14),(x+20,y+8),(x-18,y+8)],SH)
def base():
    f=F(); f.R(-52,-2,52,122,40,HA); f.neck(15,110,150); f.head(6)
    f.M([(0,-2),(38,8),(50,48),(30,44),(0,40)],HA)
    f.B([(62,152),(84,176),(100,350),(78,352),(58,220)],TI); f.hands(90,366)
    f.B([(8,480),(40,480),(32,756),(12,756)],SK); f.shoes(22)
    f.M([(52,320),(86,520),(0,524)],BO); f.M([(16,144),(66,154),(60,250),(60,340),(0,342)],TO); return f
def A():
    f=F(); f.M([(0,0),(62,0),(66,14),(66,104),(0,104)],HA); f.neck(20,108,142); f.head(4)
    f.M([(0,0),(62,0),(66,14),(66,96),(40,96),(40,46),(0,46)],HA)
    f.hands(118,372)
    f.B([(6,330),(46,330),(42,752),(12,752)],BO); f.shoes(28)
    f.B([(80,140),(120,150),(142,352),(98,356),(86,220)],TO)
    f.M([(18,134),(104,142),(92,200),(92,322),(0,322)],TO); return f
def B():
    f=F(); f.neck(12,110,166); f.E(0,56,43,54,HA); f.head(8)
    f.P([(-42,48),(-34,14),(0,2),(34,14),(42,40),(10,30),(-22,56)],HA)
    f.B([(44,166),(58,180),(84,356),(66,360),(44,240)],TO); f.hands(77,372)
    f.B([(14,640),(36,640),(32,756),(16,756)],SK); f.shoes(24)
    f.M([(34,300),(172,668),(0,680)],BO); f.M([(12,160),(48,168),(38,240),(36,306),(0,308)],TO); return f
def C():
    f=F(); f.P([(-8,60),(20,90),(26,300),(16,345),(4,300),(-4,120)],HA)
    f.neck(12,108,166); f.E(0,54,42,54,HA); f.head(4); f.M([(0,0),(32,12),(40,40),(20,22),(0,20)],HA)
    f.B([(50,168),(64,184),(76,392),(60,394),(48,240)],TI); f.hands(69,408)
    f.B([(6,500),(32,500),(30,756),(12,756)],BO); f.shoes(22)
    f.M([(12,160),(54,170),(48,300),(50,560),(0,562)],TO)
    f.P([(34,96),(46,110),(50,330),(40,372),(30,330),(28,130)],HA); return f
def D():
    f=F(); y=40; f.E(0,y+62,84,72,HA); f.neck(13,y+110,y+150); f.head(y+6)
    f.d.pieslice([(CX-80)*S,(T+y-10)*S,(CX+80)*S,(T+y+126)*S],180,360,fill=HA,outline=(20,)*3,width=S*2)
    f.hands(106,y+338)
    f.B([(8,y+350),(58,y+350),(26,752),(10,752)],BO); f.shoes(20)
    f.E(84,y+232,40,96,TO); f.E(-84,y+232,40,96,TO); f.R(-86,y+140,86,y+376,70,TO); return f
def E():
    f=F(); f.P([(-46,60),(-30,0),(30,-4),(74,40),(88,130),(40,134),(36,60)],HA); f.neck(14,110,152); f.head(6)
    f.P([(-42,58),(-34,12),(6,-4),(52,10),(80,70),(88,130),(46,132),(38,54),(-6,24)],HA)
    f.P([(-60,158),(-74,172),(-90,356),(-72,358),(-56,230)],TO); f.hands(0,0) if 0 else None
    f.E(-82,370,11,17,SK); f.E(126,384,11,17,SK)
    f.B([(6,400),(36,400),(32,756),(10,756)],BO); f.shoes(22)
    f.P([(-16,148),(16,148),(64,156),(84,260),(132,560),(-54,400),(-54,260),(-66,160)],TO)
    f.P([(60,154),(86,176),(152,362),(104,372),(66,250)],TO); return f
def G():
    f=F()
    for sx in (-1,1):
        f.E(sx*58,96,24,38,HA); f.E(sx*58,96,9,20,(255,)*3)
    f.E(0,56,46,56,HA); f.neck(14,110,150); f.head(6); f.M([(0,0),(34,10),(44,46),(0,40)],HA)
    f.B([(78,160),(98,170),(112,342),(90,346),(74,230)],TI); f.hands(102,358)
    f.B([(20,500),(52,500),(44,756),(24,756)],SK); f.shoes(34)
    f.B([(4,296),(40,296),(122,500),(122,530),(16,530)],BO)
    f.M([(38,270),(38,300),(0,300)],TI)
    f.M([(16,144),(104,150),(104,178),(84,274),(0,274)],TO); return f
figs=[("0",base),("A",A),("B",B),("C",C),("D",D),("E",E),("F",G)]
def mask(im): # figure = everything not reachable white from the corner (keeps inner gaps white too)
    return im.convert("L").point(lambda v:255 if v<250 else 0)
out=sys.argv[1]; font=ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc",34)
ims=[(n,g().im) for n,g in figs]
sheet=Image.new("RGB",(7*330,1130),"white"); d=ImageDraw.Draw(sheet); ms={}
for i,(n,im) in enumerate(ims):
    x=i*330; sheet.paste(im.resize((330,630),Image.LANCZOS),(x,50)); d.text((x+150,8),n,fill=0,font=font)
    m=mask(im).resize((W,H),Image.LANCZOS).point(lambda v:255 if v>127 else 0); ms[n]=m
    sil=Image.eval(m,lambda v:255-v)
    sheet.paste(sil.resize((183,350),Image.LANCZOS),(x+20,700)); sheet.paste(sil.resize((42,80),Image.LANCZOS),(x+235,960))
sheet.save(out)
def iou(a,b):
    pa,pb=a.tobytes(),b.tobytes(); i=sum(1 for p,q in zip(pa,pb) if p and q); u=sum(1 for p,q in zip(pa,pb) if p or q); return i/u
print("overlap (1.00 = same outline)"); print("   "+"    ".join(ms))
for a in ms: print(a," ".join(f"{iou(ms[a],ms[b]):.2f}" for b in ms))

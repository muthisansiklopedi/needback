"""Mazgal belgeselleri için kod ile çizilen canlandırmalı SAHNE kütüphanesi (siluet/illüstrasyon).
Her sahne dikişsiz döngü (period = kare sayısı). Ham RGB24 ffmpeg'e borulanır.
Sahne alanı (stage): üst 175px başlık bandına, alt ~%40 altyazıya bırakılır.

Kullanım: python3 animasyon_sahneler.py <sahne> <cikti.mp4> [T] [fps] [W] [H]
Sahneler: arac operasyon haritalama hedef hacker korunma yorum kapanis
          dron avcidron jet fabrika kure usb fidye kripto telefon sebeke
          kablo veri webkamera solucan hata404 buzdagi  (İnternetin Bilinmeyen Hikâyeleri)

Çıktı .png ise video yerine tek örnek kare yazılır (döngünün ~%30'u):
  python3 animasyon_sahneler.py kablo kare.png 8 25 1080 1920
"""
import sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

name=sys.argv[1]; out=sys.argv[2]
T=float(sys.argv[3]) if len(sys.argv)>3 else 8.0
FPS=int(sys.argv[4]) if len(sys.argv)>4 else 25
W=int(sys.argv[5]) if len(sys.argv)>5 else 1920
H=int(sys.argv[6]) if len(sys.argv)>6 else 1080
NF=int(round(T*FPS))
GREEN=(0,255,156); ORANGE=(233,132,71); STEEL=(47,59,53)
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def F(s): return ImageFont.truetype(FB,s)
GY=int(H*0.60)          # zemin çizgisi
CY=int(H*0.40)          # sahne dikey merkezi

grad=np.zeros((H,W,3),np.uint8)
for y in range(H):
    f=y/(H-1); grad[y,:]=(int(20-10*f),int(25-11*f),int(23-7*f))
base=Image.fromarray(grad,'RGB')
rng=np.random.default_rng(3); M=26
nbx=rng.uniform(0,1,M)*W; nby=rng.uniform(0,1,M)*H; nax=rng.uniform(6,26,M); nphi=rng.uniform(0,6.28,M)
def field(d,ph):
    xs=nbx+nax*np.sin(ph+nphi); ys=nby+nax*np.cos(ph+nphi)
    for i in range(M): d.ellipse([xs[i]-2,ys[i]-2,xs[i]+2,ys[i]+2],fill=(0,255,156,55))
def rings(d,ox,oy,ph,maxr,col,n=4,wd=3):
    for k in range(n):
        fr=((ph/(2*math.pi))+k/n)%1.0; r=fr*maxr; a=int(150*(1-fr)*fr*4)
        if a>5: d.ellipse([ox-r,oy-r,ox+r,oy+r],outline=col+(min(a,150),),width=wd)
def wifi(d,x,y,col,a=200,sc=1.0):
    for i,r in enumerate((18,34,50)):
        r=int(r*sc); d.arc([x-r,y-r,x+r,y+r],225,315,fill=col+(a-i*35,),width=4)
    d.ellipse([x-5,y-5,x+5,y+5],fill=col+(a,))
def ground(d):
    d.line([0,GY,W,GY],fill=(0,255,156,60),width=2)

def sc_arac(d,ph):
    d.rectangle([0,GY,W,GY+140],fill=(8,11,10,255)); ground(d)
    for sx in range(80,W,170): d.rectangle([sx,GY+100,sx+80,GY+107],fill=(47,59,53,180))
    cx=int(W*0.32+60*math.sin(ph)); cy=GY-8+int(4*math.sin(ph*2)); rim=(0,255,156,140); body=(10,12,11,255)
    d.polygon([(cx-210,cy),(cx-168,cy-78),(cx+84,cy-82),(cx+132,cy),(cx+210,cy),(cx+210,cy+14),(cx-210,cy+14)],fill=body,outline=rim)
    d.polygon([(cx-132,cy-76),(cx-42,cy-130),(cx+56,cy-130),(cx+78,cy-78)],fill=(16,22,20,255),outline=rim)
    for wx in (cx-132,cx+132):
        d.ellipse([wx-38,cy-8,wx+38,cy+66],fill=(5,6,6,255),outline=rim,width=4); d.ellipse([wx-13,cy+16,wx+13,cy+42],fill=(30,36,33,255))
    d.ellipse([cx+210,cy-28,cx+320,cy+8],fill=(233,132,71,45))
    ax,ay=cx+14,cy-130; d.line([ax,ay,ax,ay-100],fill=GREEN+(220,),width=4); d.ellipse([ax-8,ay-108,ax+8,ay-92],fill=ORANGE+(255,))
    rings(d,ax,ay-100,ph,620,ORANGE,4,4); rings(d,ax,ay-100,ph+2.0,620,GREEN,4,3)

def sc_operasyon(d,ph):
    pts=[(int(W*0.26),CY),(int(W*0.56),int(H*0.52))]
    d.line([pts[0],pts[1]],fill=(0,255,156,90),width=2)
    for i,(x,y) in enumerate(pts):
        bl=int(120+120*abs(math.sin(ph+i)))
        d.line([x,y,x,y-80],fill=ORANGE+(220,),width=6); d.ellipse([x-24,y-116,x+24,y-68],outline=ORANGE+(255,),width=5,fill=(30,20,14,bl)); d.ellipse([x-8,y-4,x+8,y+8],fill=ORANGE+(220,))
    sx,sy,s=int(W*0.80),CY,120
    d.polygon([(sx,sy-s),(sx+s*0.8,sy-s*0.6),(sx+s*0.8,sy+s*0.3),(sx,sy+s),(sx-s*0.8,sy+s*0.3),(sx-s*0.8,sy-s*0.6)],fill=(16,22,20,255),outline=GREEN+(210,))
    pl=int(130+100*abs(math.sin(ph*1.5))); d.line([sx-36,sy+4,sx-8,sy+34],fill=GREEN+(pl,),width=11); d.line([sx-8,sy+34,sx+46,sy-34],fill=GREEN+(pl,),width=11)

def sc_haritalama(d,ph):
    ground(d); bx=[int(W*0.10),int(W*0.26),int(W*0.42),int(W*0.58)]; bh=[300,400,240,350]
    for i,x in enumerate(bx):
        d.rectangle([x,GY-bh[i],x+150,GY],fill=(14,19,17,255),outline=GREEN+(100,))
        for wy in range(GY-bh[i]+30,GY-26,54):
            for wx in range(x+20,x+134,42): d.rectangle([wx,wy,wx+20,wy+26],fill=GREEN+(45,))
        wifi(d,x+75,GY-bh[i]-10,GREEN,170,1.2)
    sweep=int((ph/(2*math.pi))*W); d.rectangle([sweep-4,175,sweep+4,GY],fill=ORANGE+(120,)); d.line([sweep,175,sweep,GY],fill=ORANGE+(220,),width=2)
    px,py,pw,ph2=int(W*0.72),int(H*0.18),int(W*0.22),int(H*0.30)
    d.rectangle([px,py,px+pw,py+ph2],fill=(10,14,13,220),outline=GREEN+(130,))
    for i in range(12):
        rx=px+22+(i*61)%(pw-44); ry=py+26+((i*97)%(ph2-48)); col=ORANGE if i%4==0 else GREEN
        d.ellipse([rx-6,ry-6,rx+6,ry+6],fill=col+(210,))

def sc_hedef(d,ph):
    wx,wy,ww,wh=int(W*0.14),int(H*0.20),int(W*0.44),int(H*0.40)
    d.rectangle([wx,wy,wx+ww,wy+wh],fill=(16,22,20,255),outline=GREEN+(150,))
    for yy in range(wy,wy+wh,54):
        off=0 if (yy-wy)//54%2==0 else 55
        for xx in range(wx+off,wx+ww,110): d.line([xx,yy,xx,yy+54],fill=GREEN+(40,),width=1)
        d.line([wx,yy,wx+ww,yy],fill=GREEN+(40,),width=1)
    gap=(wx+ww,wy+int(wh*0.55)); glow=int(150+90*abs(math.sin(ph*1.6)))
    d.rectangle([gap[0]-8,gap[1]-24,gap[0]+14,gap[1]+24],fill=ORANGE+(glow,)); rings(d,gap[0]+8,gap[1],ph,560,ORANGE,4,4)
    d.text((wx+24,wy+20),'KRİTİK AĞ',font=F(36),fill=GREEN+(190,))

def sc_hacker(d,ph):
    d.line([int(W*0.06),GY,int(W*0.94),GY],fill=STEEL+(200,),width=4); rim=(0,255,156,120)
    cx,cy=int(W*0.34),GY
    d.polygon([(cx-170,cy),(cx-136,cy-212),(cx-44,cy-298),(cx+44,cy-298),(cx+136,cy-212),(cx+170,cy)],fill=(9,12,11,255),outline=rim)
    d.ellipse([cx-74,cy-302,cx+74,cy-170],fill=(6,8,7,255),outline=rim)
    fl=int(120+90*abs(math.sin(ph*3))); d.polygon([(cx-58,cy-212),(cx+58,cy-212),(cx+100,cy-100),(cx-100,cy-100)],fill=(0,255,156,int(fl*0.18)))
    lx,ly=cx,cy-82
    d.polygon([(lx-134,ly),(lx+134,ly),(lx+170,ly+48),(lx-170,ly+48)],fill=(16,22,20,255),outline=rim)
    d.rectangle([lx-112,ly-100,lx+112,ly],fill=(8,11,10,255),outline=rim)
    for i in range(6):
        yy=ly-88+i*15; off=int((ph/(2*math.pi))*56); d.line([lx-98,yy,lx-98+((28+i*37+off)%184),yy],fill=GREEN+(150,),width=3)
    phx,phy=int(W*0.66),GY-56
    d.rounded_rectangle([phx-66,phy-210,phx+66,phy],10,fill=(14,19,17,255),outline=rim)
    byoff=int(84*((ph/(2*math.pi))%1.0)); ba=int(230*(1-((ph/(2*math.pi))%1.0)))
    d.rounded_rectangle([phx-60,phy-134-byoff,phx+60,phy-84-byoff],10,fill=(0,255,156,max(ba//3,20)),outline=GREEN+(max(ba,40),))
    d.text((phx-50,phy-128-byoff),'İŞ İLANI',font=F(22),fill=GREEN+(max(ba,60),))
    ccx,ccy=int(W*0.80),GY-150; cw=int(8+42*abs(math.cos(ph)))
    d.ellipse([ccx-cw,ccy-46,ccx+cw,ccy+46],fill=(30,20,10,255),outline=ORANGE+(255,),width=5)
    if cw>18: d.text((ccx-13,ccy-26),'B',font=F(52),fill=ORANGE+(255,))

def sc_korunma(d,ph):
    rx,ry=int(W*0.24),CY
    d.rounded_rectangle([rx-160,ry-54,rx+160,ry+54],14,fill=(16,22,20,255),outline=GREEN+(210,))
    for i,ax in enumerate((rx-200,rx+200)): d.line([rx-80+i*160,ry-54,ax,ry-150],fill=GREEN+(170,),width=4)
    for i in range(4): d.ellipse([rx-104+i*60,ry-8,rx-88+i*60,ry+8],fill=GREEN+(210,))
    lk=int(150+90*abs(math.sin(ph*1.6))); d.rectangle([rx-26,ry+6,rx+26,ry+44],fill=ORANGE+(lk,)); d.arc([rx-18,ry-16,rx+18,ry+22],180,360,fill=ORANGE+(lk,),width=7)
    d.line([int(W*0.52),int(H*0.22),int(W*0.52),int(H*0.56)],fill=STEEL+(220,),width=4)
    for cxp,lbl in ((int(W*0.66),'İÇ AĞ'),(int(W*0.84),'MİSAFİR')):
        d.ellipse([cxp-110,CY-80,cxp+110,CY+80],outline=GREEN+(170,),width=3); d.text((cxp-64,CY-16),lbl,font=F(30),fill=GREEN+(210,))

def sc_yorum(d,ph):
    for x in range(0,W,80):
        hh=150+((x*37)%220); d.rectangle([x,GY-hh,x+62,GY],fill=(12,16,15,255),outline=GREEN+(45,))
    ground(d); ex,ey=int(W*0.5),int(H*0.34)
    d.ellipse([ex-200,ey-108,ex+200,ey+108],outline=GREEN+(190,),width=5)
    ix=ex+int(90*math.sin(ph)); d.ellipse([ix-62,ey-62,ix+62,ey+62],outline=ORANGE+(230,),width=5); d.ellipse([ix-20,ey-20,ix+20,ey+20],fill=ORANGE+(235,))
    rings(d,ix,ey,ph,320,GREEN,3,2)

def sc_kapanis(d,ph):
    cx,cy=W//2,int(H*0.38); s=180; g=int(180+70*abs(math.sin(ph*1.2)))
    d.polygon([(cx,cy-s),(cx+s*0.8,cy-s*0.55),(cx+s*0.8,cy+s*0.35),(cx,cy+s),(cx-s*0.8,cy+s*0.35),(cx-s*0.8,cy-s*0.55)],fill=(12,16,15,255),outline=GREEN+(g,))
    d.line([cx-56,cy+4,cx-12,cy+52],fill=GREEN+(g,),width=14); d.line([cx-12,cy+52,cx+66,cy-48],fill=GREEN+(g,),width=14)
    d.text((cx-180,cy+s+36),'MAZGAL',font=F(84),fill=ORANGE+(255,))

# ---- Yeni sahneler ----
def _quad(d,cx,cy,sc,ph,col=GREEN):  # dört pervaneli dron gövdesi
    rim=col+(200,)
    d.ellipse([cx-28*sc,cy-16*sc,cx+28*sc,cy+16*sc],fill=(14,19,17,255),outline=rim,width=3)
    for dx,dy in ((-1,-1),(1,-1),(1,1),(-1,1)):
        ax,ay=cx+dx*62*sc,cy+dy*34*sc; d.line([cx,cy,ax,ay],fill=rim,width=int(4*sc))
        sp=(ph*6)%(2*math.pi); rr=24*sc
        d.ellipse([ax-rr,ay-rr,ax+rr,ay+rr],outline=col+(70,),width=2)
        d.line([ax-rr*math.cos(sp),ay-rr*math.sin(sp),ax+rr*math.cos(sp),ay+rr*math.sin(sp)],fill=col+(150,),width=2)

def sc_dron(d,ph):  # katil/kamikaze dron hedefe dalıyor
    ground(d); cx=int(W*0.30+W*0.30*((ph/(2*math.pi))%1.0)); cy=int(H*0.26+120*((ph/(2*math.pi))%1.0))
    _quad(d,cx,cy,1.3,ph,ORANGE)
    tx,ty=int(W*0.74),GY-30  # hedef (tank/araç kutusu)
    d.rectangle([tx-70,ty-40,tx+70,ty],fill=(14,19,17,255),outline=GREEN+(160,)); d.rectangle([tx-30,ty-64,tx+30,ty-40],fill=(14,19,17,255),outline=GREEN+(160,))
    d.line([cx,cy,tx,ty-30],fill=ORANGE+(90,),width=2)

def sc_avcidron(d,ph):  # avcı dron kamikaze dronu kovalıyor
    ground(d); t=(ph/(2*math.pi))%1.0
    px,py=int(W*0.70-W*0.4*t),int(H*0.24+80*math.sin(ph*2))  # kaçan (turuncu)
    cxx,cyy=px-220,py+60  # kovalayan (yeşil)
    _quad(d,px,py,1.0,ph,ORANGE); _quad(d,cxx,cyy,1.1,ph+1,GREEN)
    d.line([cxx,cyy,px,py],fill=GREEN+(120,),width=2)
    for k in range(3):
        fr=(t+k/3)%1.0; xx=cxx+(px-cxx)*fr; yy=cyy+(py-cyy)*fr
        d.ellipse([xx-4,yy-4,xx+4,yy+4],fill=GREEN+(int(200*(1-fr)),))

def sc_jet(d,ph):  # insansız/5. nesil savaş uçağı (delta kanat siluet)
    cx=int(W*0.30+W*0.34*((ph/(2*math.pi))%1.0)); cy=CY+int(20*math.sin(ph)); rim=GREEN+(200,)
    pts=[(cx-170,cy),(cx+40,cy-16),(cx+210,cy),(cx+40,cy+16)]  # gövde
    d.polygon(pts,fill=(14,19,17,255),outline=rim)
    d.polygon([(cx-30,cy),(cx-120,cy-70),(cx-70,cy-6)],fill=(12,16,15,255),outline=rim)  # kanat üst
    d.polygon([(cx-30,cy),(cx-120,cy+70),(cx-70,cy+6)],fill=(12,16,15,255),outline=rim)  # kanat alt
    d.polygon([(cx+150,cy),(cx+210,cy),(cx+160,cy-8)],fill=ORANGE+(int(140+100*abs(math.sin(ph*4))),))  # art yakıcı
    for k in range(3):
        fr=((ph/(2*math.pi))+k/3)%1.0; d.ellipse([cx+210+fr*160-6,cy-6,cx+210+fr*160+6,cy+6],fill=ORANGE+(int(160*(1-fr)),))

def sc_fabrika(d,ph):  # üretim hattı: sıra sıra platformlar + ışık
    ground(d)
    for i in range(4):
        x=int(W*0.14)+i*int(W*0.19); d.rectangle([x,GY-40,x+180,GY],fill=(16,22,20,255),outline=GREEN+(120,))
        d.polygon([(x+40,GY-40),(x+90,GY-150),(x+140,GY-40)],fill=(12,16,15,255),outline=GREEN+(160,))  # ürün (uçak burnu/gövde)
        gl=int(120+120*abs(math.sin(ph*2+i))); d.ellipse([x+70,GY-170,x+110,GY-150],fill=ORANGE+(gl,))
    for bx in range(80,W,70): d.rectangle([bx,175,bx+40,185],fill=GREEN+(40,))  # tavan kiriş

def sc_kure(d,ph):  # dünya + yayılan saldırı yayları
    cx,cy,r=int(W*0.34),CY,170; rim=GREEN+(180,)
    d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=rim,width=3)
    for a in range(-60,61,30): d.arc([cx-r,cy-r+a,cx+r,cy+r+a],0,180,fill=GREEN+(60,),width=1)
    for k in range(6):
        ang=ph+k*1.05; tx=cx+int(360*math.cos(ang)); ty=cy+int(150*math.sin(ang))
        col=ORANGE if k%2 else GREEN; d.line([cx,cy,tx,ty],fill=col+(90,),width=2); d.ellipse([tx-6,ty-6,tx+6,ty+6],fill=col+(200,))
    rings(d,cx,cy,ph,420,ORANGE,3,2)

def sc_usb(d,ph):  # USB bellek + bulaşan kırmızı/turuncu kod
    cx,cy=int(W*0.30),CY; rim=GREEN+(200,)
    d.rectangle([cx-120,cy-40,cx+60,cy+40],fill=(16,22,20,255),outline=rim,width=3)
    d.rectangle([cx+60,cy-22,cx+150,cy+22],fill=(30,36,33,255),outline=rim,width=3)
    tx=int(W*0.64); d.rectangle([tx-10,cy-150,tx+230,cy+150],fill=(12,16,15,255),outline=GREEN+(90,))  # hedef sistem
    for i in range(10):
        yy=cy-130+i*28; off=int((ph/(2*math.pi))*40); ln=(30+i*21+off)%210
        col=ORANGE if i%2 else GREEN; d.line([tx,yy,tx+ln,yy],fill=col+(150,),width=3)
    d.line([cx+150,cy,tx,cy],fill=ORANGE+(120,),width=2)

def sc_fidye(d,ph):  # fidye yazılımı: ekranlar kırmızı kilit
    for i in range(3):
        x=int(W*0.14)+i*int(W*0.26); y=CY
        d.rectangle([x,y-110,x+230,y+70],fill=(26,12,10,255),outline=ORANGE+(180,),width=3)
        d.polygon([(x+95,y+70),(x+135,y+70),(x+150,y+110),(x+80,y+110)],fill=(20,26,24,255),outline=GREEN+(80,))
        pl=int(150+90*abs(math.sin(ph*1.6+i)))
        lx,ly=x+115,y-20; d.rectangle([lx-26,ly,lx+26,ly+44],fill=ORANGE+(pl,)); d.arc([lx-18,ly-26,lx+18,ly+14],180,360,fill=ORANGE+(pl,),width=6)

def sc_kripto(d,ph):  # kripto para yağmuru + cüzdan izi
    for i in range(10):
        x=int((i*193+((ph/(2*math.pi))*0)) % W);
    coins=[(int((i*197)%W),int(175+((i*131+(ph/(2*math.pi))*260))% (GY-175))) for i in range(14)]
    for (x,y) in coins:
        cw=int(10+16*abs(math.cos(ph*2+x))); d.ellipse([x-cw,y-24,x+cw,y+24],fill=(30,20,10,255),outline=ORANGE+(220,),width=3)
        if cw>10: d.text((x-9,y-16),'B',font=F(28),fill=ORANGE+(230,))

def sc_telefon(d,ph):  # ele geçirilen sosyal medya: doğrulama rozetli hesaplar kırmızıya
    for r in range(2):
        for c in range(4):
            x=int(W*0.16)+c*int(W*0.18); y=int(H*0.26)+r*int(H*0.16)
            on=((ph/(2*math.pi))*8)% (8)
            red=(int((r*4+c)) <= on)
            col=ORANGE if red else GREEN
            d.rounded_rectangle([x,y,x+180,y+90],10,fill=(16,22,20,255),outline=col+(170,))
            d.ellipse([x+16,y+24,x+56,y+64],outline=col+(200,),width=3)  # avatar
            d.ellipse([x+46,y+16,x+70,y+40],fill=col+(220,))  # doğrulama rozeti
            d.line([x+54,y+28,x+60,y+34],fill=(12,16,15,255),width=3); d.line([x+60,y+34,x+66,y+22],fill=(12,16,15,255),width=3)
            d.line([x+76,y+34,x+164,y+34],fill=col+(120,),width=4); d.line([x+76,y+58,x+140,y+58],fill=col+(80,),width=4)

def sc_sebeke(d,ph):  # elektrik şebekesi: direkler + sönen ışıklar (blackout)
    ground(d)
    for i in range(5):
        x=int(W*0.12)+i*int(W*0.17); d.line([x,GY,x,GY-220],fill=GREEN+(140,),width=4)
        d.line([x-50,GY-180,x+50,GY-180],fill=GREEN+(140,),width=4); d.line([x-50,GY-210,x+50,GY-210],fill=GREEN+(140,),width=4)
    for i in range(1,5): d.line([int(W*0.12)+(i-1)*int(W*0.17),GY-195,int(W*0.12)+i*int(W*0.17),GY-195],fill=GREEN+(90,),width=2)
    off=int(((ph/(2*math.pi))*6))
    for i in range(6):
        x=int(W*0.14)+i*int(W*0.13); lit=(i>off); col=(0,255,156,200) if lit else (233,132,71,120)
        d.rectangle([x,GY-80,x+70,GY],fill=(14,19,17,255),outline=GREEN+(90,))
        for wy in (GY-62,GY-38):
            for wx in (x+14,x+42): d.rectangle([wx,wy,wx+16,wy+18],fill=col)

# ---- İnternetin Bilinmeyen Hikâyeleri sahneleri ----
# Hepsi çözünürlükten bağımsız: S ölçek katsayısı, yerleşim sahne kutusuna (TOP..GY) göre.
# Dikey (1080x1920) ve yatay (1920x1080) kadrajda da sahne alanında kalır.
TOP=int(H*0.09)+60 if H>W else 175  # dikeyde üst bant (H*0.09) + diş payı
S=min(W,H)/1080.0
VERT=H>W
def FM(s): return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',max(8,int(s)))
def _tc(d,x,y,txt,font,fill):  # yatay ortalı metin
    w=d.textlength(txt,font=font); d.text((x-w/2,y),txt,font=font,fill=fill)
def _u(ph): return (ph/(2*math.pi))%1.0

def sc_kablo(d,ph):  # okyanus altı fiber kablo: dalgalar, deniz tabanı, ışık darbeleri, köpek balığı
    sy=TOP+int(60*S); by=GY-int(40*S)
    for k in range(3):  # su yüzeyi dalgaları
        pts=[(x,sy+k*int(14*S)+int(8*S*math.sin(x/(90*S)+ph+k))) for x in range(0,W+20,20)]
        d.line(pts,fill=(0,180,255,120-k*35),width=max(2,int(3*S)))
    for i in range(7):  # ışık hüzmeleri
        x=int(W*(0.08+i*0.14)+30*S*math.sin(ph+i)); a=int(18+14*abs(math.sin(ph+i*0.7)))
        d.polygon([(x,sy),(x+int(40*S),sy),(x+int(120*S),by),(x+int(20*S),by)],fill=(0,180,255,a))
    tb=[(x,by+int(14*S*math.sin(x/(160*S)))) for x in range(0,W+20,20)]  # deniz tabanı
    d.polygon(tb+[(W,GY+int(40*S)),(0,GY+int(40*S))],fill=(18,24,22,255)); d.line(tb,fill=GREEN+(70,),width=2)
    cy=lambda x: by-int(10*S)+int(14*S*math.sin(x/(160*S)))
    cab=[(x,cy(x)) for x in range(0,W+20,20)]
    d.line(cab,fill=(60,70,66,255),width=max(6,int(12*S))); d.line(cab,fill=GREEN+(110,),width=max(2,int(3*S)))
    for k in range(5):  # veri darbeleri (dikişsiz döngü)
        x=((_u(ph)+k/5)%1.0)*W; y=cy(x)
        for t in range(6):
            xx=x-t*18*S; d.ellipse([xx-7*S+t*S,cy(xx)-7*S+t*S,xx+7*S-t*S,cy(xx)+7*S-t*S],fill=(GREEN if k%2 else ORANGE)+(230-t*35,))
    # köpek balığı (kabloları ısırdığıyla ünlü) yavaşça geçer
    fx=int(W*1.15-W*1.3*_u(ph)); fy=int((sy+by)/2+30*S*math.sin(ph*2)); s=S*1.2
    d.polygon([(fx-110*s,fy),(fx-40*s,fy-28*s),(fx+60*s,fy-20*s),(fx+110*s,fy),(fx+60*s,fy+18*s),(fx-40*s,fy+22*s)],fill=(10,14,13,255),outline=GREEN+(120,))
    d.polygon([(fx-10*s,fy-24*s),(fx+20*s,fy-70*s),(fx+34*s,fy-22*s)],fill=(10,14,13,255),outline=GREEN+(120,))
    d.polygon([(fx+100*s,fy),(fx+150*s,fy-40*s),(fx+138*s,fy),(fx+150*s,fy+40*s)],fill=(10,14,13,255),outline=GREEN+(120,))
    d.ellipse([fx-82*s,fy-8*s,fx-72*s,fy+2*s],fill=ORANGE+(220,))
    for i in range(9):  # kabarcıklar
        u=(_u(ph)+i/9)%1.0; bx=int(W*((i*0.113)%1.0)+10*S*math.sin(ph*3+i)); byy=int(by-(by-sy)*u); r=(3+i%3*2)*S
        d.ellipse([bx-r,byy-r,bx+r,byy+r],outline=(0,180,255,int(160*(1-u))),width=2)
    _tc(d,W//2,by+int(48*S),'DENİZ ALTI FİBER KABLO',FM(30*S),GREEN+(170,))

def sc_veri(d,ph):  # veri merkezi: raf sıraları, yanıp sönen LED'ler, soğutma akışı
    ground(d); n=4 if VERT else 6; rw=int((W*0.84)/n); x0=int(W*0.08); rh=int((GY-TOP)*0.80); ry=GY-rh
    for i in range(n):
        x=x0+i*rw+int(rw*0.08); w=int(rw*0.84)
        d.rectangle([x,ry,x+w,GY],fill=(13,18,16,255),outline=GREEN+(110,),width=2)
        slots=int(rh/(34*S))
        for j in range(slots):
            yy=ry+int(10*S)+j*int(34*S); d.rectangle([x+int(8*S),yy,x+w-int(8*S),yy+int(26*S)],fill=(20,27,24,255),outline=(47,59,53,255))
            for k in range(3):
                on=math.sin(ph*(2+((i*7+j*3+k)%4))+i*1.3+j*0.7+k*2.1)>0.2
                col=(ORANGE if (i*3+j+k)%11==0 else GREEN)+((230 if on else 40),)
                lx=x+w-int((20+k*16)*S); d.ellipse([lx-4*S,yy+9*S,lx+4*S,yy+17*S],fill=col)
            d.line([x+int(16*S),yy+int(13*S),x+int(w*0.45),yy+int(13*S)],fill=GREEN+(40,),width=2)
    for k in range(8):  # soğuk hava akışı (mavi oklar zeminden)
        u=(_u(ph)+k/8)%1.0; x=x0+int((k%n+0.98)*rw); y=GY-int(rh*u)
        d.line([x,y,x,y-int(30*S)],fill=(0,180,255,int(170*(1-u))),width=max(2,int(3*S)))
        d.polygon([(x-6*S,y-int(24*S)),(x+6*S,y-int(24*S)),(x,y-int(36*S))],fill=(0,180,255,int(170*(1-u))))
    _tc(d,W//2,TOP+int(10*S),'VERİ MERKEZİ',FM(34*S),GREEN+(190,))

def sc_webkamera(d,ph):  # Cambridge "Trojan Room" kahve makinesi ve ilk web kamerası (1991)
    ground(d); u=_u(ph); lvl=0.5+0.5*math.cos(ph)  # kahve seviyesi boşalır, tekrar dolar
    if VERT: mx,my=int(W*0.5),GY; fx,fy,fw,fh=int(W*0.14),TOP+int(40*S),int(W*0.72),int((GY-TOP)*0.36)
    else:    mx,my=int(W*0.30),GY; fx,fy,fw,fh=int(W*0.52),TOP+int(60*S),int(W*0.38),int((GY-TOP)*0.70)
    s=S*(1.0 if VERT else 1.2)
    d.rectangle([mx-120*s,my-260*s,mx+120*s,my],fill=(16,22,20,255),outline=GREEN+(150,),width=3)  # makine gövdesi
    d.rectangle([mx-120*s,my-300*s,mx+120*s,my-260*s],fill=(22,30,27,255),outline=GREEN+(150,),width=3)
    pot=[(mx-70*s,my-150*s),(mx+70*s,my-150*s),(mx+86*s,my-20*s),(mx-86*s,my-20*s)]
    top_y=my-20*s-(130*s)*lvl
    hw=70*s+16*s*(top_y-(my-150*s))/(130*s)
    d.polygon([(mx-hw,top_y),(mx+hw,top_y),(mx+86*s,my-20*s),(mx-86*s,my-20*s)],fill=(70,40,20,255))
    d.rectangle([mx-40*s,my-162*s,mx+40*s,my-150*s],fill=(30,36,33,255),outline=GREEN+(200,))  # kapak
    d.polygon(pot,outline=GREEN+(200,)); d.arc([mx+60*s,my-130*s,mx+130*s,my-50*s],-90,90,fill=GREEN+(200,),width=max(2,int(5*s)))
    for k in range(3):  # buhar
        uu=(u+k/3)%1.0; sx=mx-30*s+k*30*s+10*s*math.sin(ph*2+k); syy=my-310*s-uu*90*s
        d.ellipse([sx-8*s,syy-8*s,sx+8*s,syy+8*s],outline=(200,210,205,int(120*(1-uu))),width=2)
    cxm,cym=(mx+170*s,my-330*s) if not VERT else (mx+150*s,my-380*s)  # kamera duvarda
    d.rectangle([cxm-40*s,cym-24*s,cxm+40*s,cym+24*s],fill=(20,27,24,255),outline=GREEN+(200,),width=3)
    d.ellipse([cxm-62*s,cym-16*s,cxm-34*s,cym+16*s],fill=(5,6,6,255),outline=GREEN+(200,),width=3)
    if math.sin(ph*6)>0: d.ellipse([cxm+20*s,cym-16*s,cxm+32*s,cym-4*s],fill=(255,60,50,255))
    for tx,ty in ((mx-90*s,my-160*s),(mx+90*s,my-20*s)): d.line([cxm-62*s,cym,tx,ty],fill=GREEN+(45,),width=2)  # görüş alanı
    # bilgisayar ekranında gri tonlu, düşük çözünürlüklü canlı görüntü
    d.rectangle([fx,fy,fx+fw,fy+fh],fill=(10,14,13,255),outline=GREEN+(170,),width=3)
    d.rectangle([fx,fy,fx+fw,fy+int(34*S)],fill=(22,30,27,255)); d.text((fx+int(12*S),fy+int(6*S)),'XCoffee  128x128',font=FM(20*S),fill=GREEN+(200,))
    px0,py0=fx+int(24*S),fy+int(50*S); pw,phh=fw-int(48*S),fh-int(70*S); cell=max(6,int(min(pw,phh)/16))
    for gy in range(0,phh-cell+1,cell):
        for gx in range(0,pw-cell+1,cell):
            nx=(gx+cell/2)/pw-0.5; ny=(gy+cell/2)/phh
            inside=abs(nx)<0.22+0.06*ny and 0.25<ny<0.92; coffee=inside and ny>0.92-0.67*lvl
            g=150 if inside and not coffee else (55 if coffee else 30+int(30*ny))
            d.rectangle([px0+gx,py0+gy,px0+gx+cell-1,py0+gy+cell-1],fill=(g,g,g,255))
    _tc(d,fx+fw//2,fy+fh+int(14*S),'İLK WEB KAMERASI · 1991',FM(26*S),ORANGE+(220,))

def sc_solucan(d,ph):  # yayılan solucan: ağ düğümlerine adım adım bulaşma
    rg=np.random.default_rng(11); N=26 if VERT else 34
    xs=rg.uniform(0.08,0.92,N)*W; ys=TOP+int(80*S)+rg.uniform(0,1,N)*(GY-TOP-int(110*S))
    E=[]
    for i in range(N):
        dd=np.hypot(xs-xs[i],ys-ys[i])
        for j in np.argsort(dd)[1:3]:
            if (int(j),i) not in E: E.append((i,int(j)))
    seen={0}  # bağlı graf: en yakın ziyaret edilmemiş düğümü ekle (Prim)
    while len(seen)<N:
        a,b=min(((a,b) for a in seen for b in range(N) if b not in seen),key=lambda e:math.hypot(xs[e[0]]-xs[e[1]],ys[e[0]]-ys[e[1]]))
        if (a,b) not in E and (b,a) not in E: E.append((a,b))
        seen.add(b)
    dist=[-1]*N; dist[0]=0; q=[0]; adj={i:[] for i in range(N)}
    for a,b in E: adj[a].append(b); adj[b].append(a)
    while q:
        a=q.pop(0)
        for b in adj[a]:
            if dist[b]<0: dist[b]=dist[a]+1; q.append(b)
    mx=max(dist)+1; u=_u(ph); prog=u/0.8*mx; fade=1.0 if u<0.85 else max(0.0,1-(u-0.85)/0.15)
    for a,b in E:
        inf=dist[a]>=0 and dist[b]>=0 and max(dist[a],dist[b])<=prog
        d.line([xs[a],ys[a],xs[b],ys[b]],fill=(ORANGE+(int(150*fade)+40,)) if inf else GREEN+(50,),width=2)
        if dist[a]>=0 and dist[b]>=0 and dist[a]!=dist[b]:  # kenar boyunca ilerleyen paket
            s0,s1=(a,b) if dist[a]<dist[b] else (b,a); f=prog-dist[s0]
            if 0<f<1 and fade>0.5:
                px,py=xs[s0]+(xs[s1]-xs[s0])*f, ys[s0]+(ys[s1]-ys[s0])*f; d.ellipse([px-6*S,py-6*S,px+6*S,py+6*S],fill=ORANGE+(255,))
    for i in range(N):
        inf=0<=dist[i]<=prog; r=(14 if i else 20)*S
        col=(ORANGE+(int(230*fade)+25,)) if inf else GREEN+(170,)
        d.rectangle([xs[i]-r,ys[i]-r*0.7,xs[i]+r,ys[i]+r*0.7],fill=(16,22,20,255),outline=col,width=3)
        if inf and fade>0.3: rings(d,xs[i],ys[i],ph*2+i,60*S,ORANGE,2,2)
    n_inf=sum(1 for v in dist if 0<=v<=prog) if fade>0.5 else 0
    _tc(d,W//2,TOP+int(4*S),f'BULAŞAN SİSTEM: {n_inf}/{N}',FM(32*S),ORANGE+(230,))

def sc_hata404(d,ph):  # 404: tarayıcı penceresi, titreyen kod, kopuk bağlantı zinciri
    bx,by,bw,bh=int(W*0.10),TOP+int(30*S),int(W*0.80),int((GY-TOP)*0.82)
    d.rounded_rectangle([bx,by,bx+bw,by+bh],int(14*S),fill=(12,16,15,255),outline=GREEN+(160,),width=3)
    d.rectangle([bx,by+int(50*S),bx+bw,by+int(52*S)],fill=GREEN+(80,))
    for k,c in enumerate(((255,90,80),(233,180,71),(0,255,156))): d.ellipse([bx+int((22+k*30)*S),by+int(16*S),bx+int((40+k*30)*S),by+int(34*S)],fill=c+(200,))
    d.rounded_rectangle([bx+int(130*S),by+int(12*S),bx+bw-int(24*S),by+int(38*S)],int(8*S),fill=(22,30,27,255))
    d.text((bx+int(146*S),by+int(14*S)),'http://info.cern.ch/sayfa-yok',font=FM(20*S),fill=GREEN+(160,))
    cx,cy=bx+bw//2,by+int(bh*0.42); fs=FM(200*S)
    gl=int(10*S*math.sin(ph*7)) if math.sin(ph*3)>0.6 else 0  # ara sıra glitch kayması
    _tc(d,cx-gl,cy-int(110*S),'404',fs,(255,60,50,110)); _tc(d,cx+gl,cy-int(110*S),'404',fs,(0,180,255,110)); _tc(d,cx,cy-int(110*S),'404',fs,ORANGE+(240,))
    _tc(d,cx,cy+int(120*S),'Not Found · Sayfa bulunamadı',FM(30*S),GREEN+(200,))
    ly=by+bh-int(44*S); sp=int(10+16*abs(math.sin(ph)))*S  # kopuk zincir halkaları
    for side in (-1,1):
        for k in range(3):
            x=cx+side*(sp+int(30*S)+k*int(62*S)); d.ellipse([x-30*S,ly-16*S,x+30*S,ly+16*S],outline=GREEN+(200,),width=max(3,int(5*S)))
    for k in range(4):
        u=(_u(ph)+k/4)%1.0; d.line([cx,ly,cx+int(40*S*math.cos(k*1.57+0.6)*u),ly+int(40*S*math.sin(k*1.57+0.6)*u)],fill=ORANGE+(int(220*(1-u)),),width=3)

def sc_buzdagi(d,ph):  # buzdağı: yüzey web / derin web / karanlık web katmanları
    wl=TOP+int((GY-TOP)*0.30); cx=W//2; s=S*(1.15 if VERT else 1.0)
    d.rectangle([0,wl,W,GY+int(60*S)],fill=(6,18,26,255))
    bands=[(wl,int(wl+(GY-wl)*0.40),(8,26,38)),(int(wl+(GY-wl)*0.40),GY+int(60*S),(4,10,16))]
    for a,b,c in bands: d.rectangle([0,a,W,b],fill=c+(255,))
    bob=int(6*S*math.sin(ph))
    tip=[(cx-150*s,wl+bob),(cx-70*s,wl-120*s+bob),(cx-20*s,wl-150*s+bob),(cx+40*s,wl-110*s+bob),(cx+150*s,wl+bob)]
    d.polygon(tip,fill=(225,240,245,255),outline=(255,255,255,255))
    dep=GY+int(40*S)-wl
    body=[(cx-150*s,wl+bob),(cx+150*s,wl+bob),(cx+330*s,wl+dep*0.30+bob),(cx+400*s,wl+dep*0.62+bob),(cx+240*s,wl+dep*0.95+bob),(cx,wl+dep+bob),(cx-260*s,wl+dep*0.92+bob),(cx-410*s,wl+dep*0.58+bob),(cx-320*s,wl+dep*0.26+bob)]
    d.polygon(body,fill=(80,140,165,120),outline=(150,210,230,200))
    pts=[(x,wl+int(8*S*math.sin(x/(70*S)+ph*2))) for x in range(0,W+20,20)]
    d.line(pts,fill=(0,180,255,200),width=max(2,int(4*S)))
    _tc(d,cx+int(330*s),wl-int(80*s),'YÜZEY WEB ~%4',FM(28*S),(255,255,255,235))
    lab=[(int(wl+dep*0.22),'DERİN WEB  ~%90',(150,210,230)),(int(wl+dep*0.66),'KARANLIK WEB',ORANGE)]
    for y,t,c in lab: _tc(d,cx,y,t,FM(30*S),c+(235,))
    for k in range(6):  # derinliğe inen ışık noktaları
        u=(_u(ph)+k/6)%1.0; x=cx+int((k-2.5)*90*S); y=wl+int(dep*u)
        d.ellipse([x-5*S,y-5*S,x+5*S,y+5*S],fill=(GREEN if y<wl+dep*0.6 else ORANGE)+(int(200*math.sin(math.pi*u)),))


SC={'arac':sc_arac,'operasyon':sc_operasyon,'haritalama':sc_haritalama,'hedef':sc_hedef,'hacker':sc_hacker,
    'korunma':sc_korunma,'yorum':sc_yorum,'kapanis':sc_kapanis,'dron':sc_dron,'avcidron':sc_avcidron,
    'jet':sc_jet,'fabrika':sc_fabrika,'kure':sc_kure,'usb':sc_usb,'fidye':sc_fidye,'kripto':sc_kripto,
    'telefon':sc_telefon,'sebeke':sc_sebeke,
    'kablo':sc_kablo,'veri':sc_veri,'webkamera':sc_webkamera,'solucan':sc_solucan,'hata404':sc_hata404,'buzdagi':sc_buzdagi}
fn=SC[name]
def frame(ph):
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    field(d,ph); fn(d,ph)
    return Image.alpha_composite(base.convert('RGBA'),ov).convert('RGB')
if out.lower().endswith('.png'):
    frame(2*math.pi*0.3).save(out); print('kare ok:',name); sys.exit(0)
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),
 '-i','-','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
for fi in range(NF):
    ff.stdin.write(frame(2*math.pi*fi/NF).tobytes())
ff.stdin.close(); ff.wait(); print('sahne ok:',name)

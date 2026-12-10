"""Dikey (1080x1920) reels için telefon odaklı animasyonlu sahneler. Üst alanda sahne, alt alan altyazıya.
Kullanım: python3 reel_sahne.py <sahne> <cikti.mp4> [T] [fps]
Sahneler: mic veri izin ayar kalkan
"""
import sys, math, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
name=sys.argv[1]; out=sys.argv[2]
T=float(sys.argv[3]) if len(sys.argv)>3 else 8.0
FPS=int(sys.argv[4]) if len(sys.argv)>4 else 25
W,H=1080,1920; NF=int(round(T*FPS))
GREEN=(0,255,156); ORANGE=(233,132,71)
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def F(s): return ImageFont.truetype(FB,s)
CX=W//2; CY=int(H*0.34)           # sahne merkezi (üst-orta)
grad=np.zeros((H,W,3),np.uint8)
for y in range(H):
    f=y/(H-1); grad[y,:]=(int(20-10*f),int(25-11*f),int(23-7*f))
base=Image.fromarray(grad,'RGB')
rng=np.random.default_rng(5); M=22
nbx=rng.uniform(0,1,M)*W; nby=rng.uniform(0,1,M)*H; nax=rng.uniform(6,22,M); nph=rng.uniform(0,6.28,M)
def field(d,ph):
    xs=nbx+nax*np.sin(ph+nph); ys=nby+nax*np.cos(ph+nph)
    for i in range(M): d.ellipse([xs[i]-2,ys[i]-2,xs[i]+2,ys[i]+2],fill=(0,255,156,45))
def phone(d,cx,cy,w=330,h=660,rim=GREEN,screen=(10,14,13,255)):
    d.rounded_rectangle([cx-w/2,cy-h/2,cx+w/2,cy+h/2],44,fill=(14,19,17,255),outline=rim+(220,),width=5)
    d.rounded_rectangle([cx-w/2+18,cy-h/2+46,cx+w/2-18,cy+h/2-46],24,fill=screen,outline=rim+(90,),width=2)
    d.ellipse([cx-7,cy+h/2-30,cx+7,cy+h/2-16],fill=rim+(150,))
def rings(d,ox,oy,ph,maxr,col,n=4,wd=4,span=None):
    for k in range(n):
        fr=((ph/(2*math.pi))+k/n)%1.0; r=fr*maxr; a=int(150*(1-fr)*fr*4)
        if a>5:
            if span: d.arc([ox-r,oy-r,ox+r,oy+r],span[0],span[1],fill=col+(min(a,150),),width=wd)
            else: d.ellipse([ox-r,oy-r,ox+r,oy+r],outline=col+(min(a,150),),width=wd)

def mic_icon(d,cx,cy,s=1.0,col=ORANGE):
    w=int(46*s); h=int(90*s)
    d.rounded_rectangle([cx-w//2,cy-h//2,cx+w//2,cy+h//2-10],w//2,fill=(30,20,10,255),outline=col+(255,),width=4)
    d.arc([cx-w,cy-10,cx+w,cy+h//2+20],0,180,fill=col+(230,),width=4)
    d.line([cx,cy+h//2+20,cx,cy+h//2+48],fill=col+(230,),width=4); d.line([cx-24,cy+h//2+48,cx+24,cy+h//2+48],fill=col+(230,),width=4)

def sc_mic(d,ph):  # telefon + mikrofon + ses dalgaları (dinliyor mu)
    phone(d,CX,CY)
    mic_icon(d,CX,CY-30,1.5,ORANGE)
    rings(d,CX,CY-30,ph,360,ORANGE,4,5)
    rings(d,CX,CY-30,ph+2.0,360,GREEN,4,3)

def sc_veri(d,ph):  # telefondan buluta veri + izin ikonları
    phone(d,CX,CY)
    for k in range(10):
        fr=((ph/(2*math.pi))+k/10)%1.0; y=CY-200-fr*260; x=CX-120+(k*26)%240
        a=int(220*(1-fr)); d.ellipse([x-6,y-6,x+6,y+6],fill=GREEN+(max(a,30),))
    d.ellipse([CX-130,CY-330,CX+130,CY-250],outline=GREEN+(120,),width=3)  # bulut
    for ang,lbl in [(-0.6,'pin'),(0,'mic'),(0.6,'cam')]:
        ex=CX+int(260*math.sin(ang+0.3*math.sin(ph))); ey=CY+int(120*math.cos(ang))
        d.ellipse([ex-26,ey-26,ex+26,ey+26],fill=(16,22,20,255),outline=ORANGE+(200,),width=3)
        if lbl=='pin': d.ellipse([ex-8,ey-10,ex+8,ey+4],outline=ORANGE+(230,),width=3); d.line([ex,ey+4,ex,ey+12],fill=ORANGE+(230,),width=3)
        elif lbl=='mic': mic_icon(d,ex,ey-6,0.3,ORANGE)
        else: d.rectangle([ex-12,ey-8,ex+12,ey+8],outline=ORANGE+(230,),width=3); d.ellipse([ex-5,ey-5,ex+5,ey+5],fill=ORANGE+(230,))

def toggle(d,cx,cy,on,ph):
    w,h=120,54; col=GREEN if on else ORANGE
    d.rounded_rectangle([cx-w//2,cy-h//2,cx+w//2,cy+h//2],h//2,fill=(16,22,20,255),outline=col+(220,),width=3)
    kx=cx+(w//2-h//2) if on else cx-(w//2-h//2); d.ellipse([kx-h//2+6,cy-h//2+6,kx+h//2-6,cy+h//2-6],fill=col+(230,))

def sc_izin(d,ph):  # mikrofon izni satırı
    phone(d,CX,CY)
    rows=[('Mikrofon',True),('Konum',True),('Kamera',False)]
    for i,(lbl,on) in enumerate(rows):
        y=CY-150+i*120
        d.text((CX-120,y-24),lbl,font=F(34),fill=GREEN+(220,))
        hi=(i==0); toggle(d,CX+100,y,on,ph)
        if hi:
            bl=int(120+120*abs(math.sin(ph*2))); d.rounded_rectangle([CX-140,y-40,CX+150,y+40],12,outline=ORANGE+(bl,),width=3)

def sc_ayar(d,ph):  # izni kapat (toggle OFF)
    phone(d,CX,CY)
    on=(ph<math.pi)  # yarıda kapanır
    d.text((CX-130,CY-120),'Mikrofon izni',font=F(36),fill=GREEN+(220,))
    toggle(d,CX,CY,on,ph)
    d.text((CX-90,CY+90),'KAPAT',font=F(40),fill=ORANGE+(int(150+100*abs(math.sin(ph*2))),))

def sc_kalkan(d,ph):  # koruma kalkanı
    phone(d,CX,CY)
    s=150; g=int(170+70*abs(math.sin(ph*1.2))); cy=CY-20
    d.polygon([(CX,cy-s),(CX+s*0.8,cy-s*0.55),(CX+s*0.8,cy+s*0.35),(CX,cy+s),(CX-s*0.8,cy+s*0.35),(CX-s*0.8,cy-s*0.55)],fill=(16,22,20,255),outline=GREEN+(g,))
    d.line([CX-46,cy+4,CX-10,cy+42],fill=GREEN+(g,),width=12); d.line([CX-10,cy+42,CX+54,cy-40],fill=GREEN+(g,),width=12)

SC={'mic':sc_mic,'veri':sc_veri,'izin':sc_izin,'ayar':sc_ayar,'kalkan':sc_kalkan}
fn=SC[name]
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),
 '-i','-','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
for fi in range(NF):
    ph=2*math.pi*fi/NF; ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    field(d,ph); fn(d,ph)
    ff.stdin.write(Image.alpha_composite(base.convert('RGBA'),ov).convert('RGB').tobytes())
ff.stdin.close(); ff.wait(); print('reel sahne ok:',name)

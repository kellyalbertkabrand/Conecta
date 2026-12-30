# Versão animada do card de Ano Novo (MP4 1080x1350, 8 s, 30 fps, sem áudio).
# Foto das taças com zoom lento, fogos em turquesa e branco (cores da marca) e textos entrando em sequência.
# Termina igual ao card estático. uso: python3 video.py <fonts Sora> <pasta logos> <foto taças> <saida.mp4>
import sys, math, random, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
FD, LG, FOTO, OUT = sys.argv[1:5]
W,H,FPS,DUR=1080,1350,30,8.0; NAVY=(27,42,74); TURQ=(0,206,201); WHITE=(250,249,247); SOFT=(196,206,222)
F=lambda w,s: ImageFont.truetype(f"{FD}/Sora-{w}.ttf",s)
random.seed(2027)

# --- foto (mesmo enquadramento do card) e véu navy
ph=Image.open(FOTO).convert("RGB"); ph=ph.resize((W,round(ph.height*W/ph.width)),Image.LANCZOS)
Y0=int((ph.height-800)*0.12)+100
g=Image.new("L",(1,H))
for y in range(H): g.putpixel((0,y),int(255*min(1,max(0,(y-480)/340))**1.3))
VEU=g.resize((W,H)); NAVYIMG=Image.new("RGB",(W,H),NAVY)

# --- camadas de texto (mesmas posições do card)
def camada(fn):
    im=Image.new("RGBA",(W,H),(0,0,0,0)); fn(ImageDraw.Draw(im),im); return im
def center(d,y,t,f,c): d.text((W/2,y),t,font=f,fill=c,anchor="ms")
def titulo(d,im):
    p=[("Que venha ",F("Bold",86),WHITE),("2027",F("ExtraBold",100),TURQ)]
    x=W/2-sum(d.textlength(t,font=f) for t,f,_ in p)/2
    for t,f,c in p: d.text((x,840),t,font=f,fill=c,anchor="ls"); x+=d.textlength(t,font=f)
def texto(d,im):
    for i,t in enumerate(["Obrigado por cada conexão em 2026.","Que o novo ano traga mais desenvolvimento,","confiança e negócios que crescem juntos."]):
        center(d,960+i*54,t,F("Light",37),SOFT)
def assin(d,im):
    center(d,1150,"Pessoas que fortalecem pessoas.",F("Light",30),SOFT); center(d,1192,"Negócios que crescem juntos.",F("Light",30),SOFT)
def logo(d,im):
    wm=Image.open(f"{LG}/conecta-wordmark-branco.png").convert("RGBA"); wm=wm.resize((230,round(wm.height*230/wm.width)),Image.LANCZOS)
    im.paste(wm,((W-230)//2,1240),wm)
L_TIT,L_TXT,L_ASS,L_LOGO=[camada(f) for f in (titulo,texto,assin,logo)]
# (camada, início, deslocamento inicial em px)
SEQ=[(L_TIT,0.5,40),(L_TXT,1.4,30),(L_ASS,2.1,24),(L_LOGO,2.7,20)]
ease=lambda x: 1-(1-max(0,min(1,x)))**3

# --- fogos
class Fogo:
    def __init__(s,t0,x,y):
        s.t0,s.x,s.y=t0,x,y; s.sobe=0.55; s.x0=x+random.uniform(-40,40)
        cor=random.choice([TURQ,WHITE,(120,235,230)])
        n=random.randint(85,115); s.p=[]
        for i in range(n):
            a=2*math.pi*i/n+random.uniform(-0.05,0.05); v=random.uniform(260,460)
            s.p.append((math.cos(a)*v,math.sin(a)*v,cor if random.random()<0.8 else WHITE,random.uniform(1.4,2.2)))
    def pos(s,vx,vy,t):   # arrasto + gravidade
        k=1.6; e=(1-math.exp(-k*t))/k
        return s.x+vx*e, s.y+vy*e+45*t*t
    def desenha(s,d,t):
        dt=t-s.t0
        if dt<0: return
        if dt<s.sobe:   # rastro subindo
            u=dt/s.sobe; yy=H*0.62+(s.y-H*0.62)*ease(u); xx=s.x0+(s.x-s.x0)*u
            for k in range(6):
                a=int(200*(1-k/6)); d.ellipse([xx-2,yy+k*9-2,xx+2,yy+k*9+2],fill=WHITE+(a,))
            return
        tt=dt-s.sobe
        if tt<0.12: r=110*(1-tt/0.12); d.ellipse([s.x-r,s.y-r,s.x+r,s.y+r],fill=WHITE+(int(140*(1-tt/0.12)),))
        for vx,vy,c,vida in s.p:
            if tt>vida: continue
            a=(1-tt/vida)**1.4; tw=0.6+0.4*math.sin(tt*30+vx)   # cintila no fim
            if tt>vida*0.6: a*=tw
            x1,y1=s.pos(vx,vy,tt); x0,y0=s.pos(vx,vy,max(0,tt-0.07))
            d.line([(x0,y0),(x1,y1)],fill=c+(int(255*a),),width=5)
            d.ellipse([x1-3.5,y1-3.5,x1+3.5,y1+3.5],fill=WHITE+(int(255*a),))
FOGOS=[]
for i,t0 in enumerate([0.0,0.7,1.4,2.2,3.0,3.7,4.5,5.2,5.9,6.6]):
    FOGOS.append(Fogo(t0,random.choice([200,540,880,340,740])+random.uniform(-60,60),random.uniform(130,330)))

# --- render
ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
    "-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p","-movflags","+faststart",OUT],stdin=subprocess.PIPE)
N=int(DUR*FPS)
for n in range(N):
    t=n/FPS
    z=1.08-0.08*ease(t/DUR)   # zoom lento de 1,08 para 1,0
    zw,zh=round(W*z),round(800*z); big=ph.crop((0,Y0,W,Y0+800)).resize((zw,zh),Image.BILINEAR)
    fr=Image.new("RGB",(W,H),NAVY); fr.paste(big.crop(((zw-W)//2,(zh-800)//2,(zw-W)//2+W,(zh-800)//2+800)),(0,0))
    fr=Image.blend(fr,NAVYIMG,0.28)   # clima de noite: fogos aparecem mais
    fr=Image.composite(NAVYIMG,fr,VEU)
    fl=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(fl)
    for f in FOGOS: f.desenha(d,t)
    rgb=Image.new("RGB",(W,H)); rgb.paste(fl,(0,0),fl)
    glow=rgb.filter(ImageFilter.GaussianBlur(12))
    fr=ImageChops.add(fr,ImageChops.add(rgb,ImageChops.add(glow,glow)))
    fra=fr.convert("RGBA")
    for lay,t0,dy in SEQ:
        a=ease((t-t0)/0.8)
        if a<=0: continue
        l=lay if a>=1 else Image.blend(Image.new("RGBA",(W,H),(0,0,0,0)),lay,a)
        fra.alpha_composite(l,(0,int(dy*(1-a))))
    ff.stdin.write(fra.convert("RGB").tobytes())
ff.stdin.close(); ff.wait(); print("ok",OUT)

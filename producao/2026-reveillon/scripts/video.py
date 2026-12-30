# Versão animada do card de Ano Novo (MP4 1080x1350, 10 s, 30 fps, sem áudio, em loop contínuo).
# Texto e foto fixos; só os fogos (coloridos, em chuva) se movem. uso: python3 video.py <fonts Sora> <pasta logos> <foto taças> <saida.mp4>
import sys, math, random, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
FD, LG, FOTO, OUT = sys.argv[1:5]
REELS = len(sys.argv)>5 and sys.argv[5]=="reels"   # 1080x1920 para Reels; padrão 1080x1350 (feed)
W,H,FPS,DUR=1080,1350,30,10.0
# layout: altura da foto, deslocamento do recorte, início do véu, deslocamento vertical do texto, área dos estouros, fim dos fogos
PH,YOFF,VEU0,DY,BY,SOME_Y=800,100,480,0,(120,330),800
if REELS:   # texto e logo dentro da faixa do grid (y 285 a 1635), longe dos botões do Reels
    H=1920; PH,YOFF,VEU0,DY,BY,SOME_Y=1140,-40,760,340,(150,470),1080
NAVY=(27,42,74); TURQ=(0,206,201); WHITE=(250,249,247); SOFT=(196,206,222)
F=lambda w,s: ImageFont.truetype(f"{FD}/Sora-{w}.ttf",s)
random.seed(2027)

# --- foto (mesmo enquadramento do card) e véu navy
ph=Image.open(FOTO).convert("RGB"); ph=ph.resize((W,round(ph.height*W/ph.width)),Image.LANCZOS)
Y0=max(0,int((ph.height-800)*0.12)+YOFF)
g=Image.new("L",(1,H))
for y in range(H): g.putpixel((0,y),int(255*min(1,max(0,(y-VEU0)/(PH-VEU0-60)))**1.3))
VEU=g.resize((W,H)); NAVYIMG=Image.new("RGB",(W,H),NAVY)

# --- camadas de texto (mesmas posições do card)
def camada(fn):
    im=Image.new("RGBA",(W,H),(0,0,0,0)); fn(ImageDraw.Draw(im),im); return im
def center(d,y,t,f,c): d.text((W/2,y),t,font=f,fill=c,anchor="ms")
def titulo(d,im):
    p=[("Que venha ",F("Bold",86),WHITE),("2027",F("ExtraBold",100),TURQ)]
    x=W/2-sum(d.textlength(t,font=f) for t,f,_ in p)/2
    for t,f,c in p: d.text((x,840+DY),t,font=f,fill=c,anchor="ls"); x+=d.textlength(t,font=f)
def texto(d,im):
    for i,t in enumerate(["Obrigado por cada conexão em 2026.","Que o novo ano traga mais desenvolvimento,","confiança e negócios que crescem juntos."]):
        center(d,960+DY+i*54,t,F("Light",37),SOFT)
def assin(d,im):
    center(d,1150+DY,"Pessoas que fortalecem pessoas.",F("Light",30),SOFT); center(d,1192+DY,"Negócios que crescem juntos.",F("Light",30),SOFT)
def logo(d,im):
    wm=Image.open(f"{LG}/conecta-wordmark-branco.png").convert("RGBA"); wm=wm.resize((230,round(wm.height*230/wm.width)),Image.LANCZOS)
    im.paste(wm,((W-230)//2,1240+DY),wm)
L_TIT,L_TXT,L_ASS,L_LOGO=[camada(f) for f in (titulo,texto,assin,logo)]
# texto fixo do começo ao fim, para dar tempo de ler
TEXTO_FIXO=Image.new("RGBA",(W,H),(0,0,0,0))
for l in (L_TIT,L_TXT,L_ASS,L_LOGO): TEXTO_FIXO.alpha_composite(l)
# fundo parado: foto das taças, levemente escurecida (clima de noite), e véu navy
FUNDO=Image.new("RGB",(W,H),NAVY); FUNDO.paste(ph.crop((0,Y0,W,Y0+PH)),(0,0))
FUNDO=Image.composite(NAVYIMG,Image.blend(FUNDO,NAVYIMG,0.28),VEU)
ease=lambda x: 1-(1-max(0,min(1,x)))**3

# --- fogos coloridos em chuva (rastros longos que caem), em loop contínuo
CORES=[(255,196,80),(255,92,160),(170,110,255),(90,230,140),(0,206,201),(255,140,60),(120,180,255)]
class Fogo:
    def __init__(s,t0,x,y):
        s.t0,s.x,s.y=t0,x,y; s.sobe=0.6; s.x0=x+random.uniform(-50,50)
        s.chuva=random.random()<0.6          # chuva (salgueiro) ou estouro redondo
        c1=random.choice(CORES); c2=random.choice(CORES)
        n=random.randint(70,95); s.p=[]
        for i in range(n):
            ang=2*math.pi*i/n+random.uniform(-0.06,0.06)
            v=random.uniform(230,360) if s.chuva else random.uniform(300,460)
            s.p.append((math.cos(ang)*v,math.sin(ang)*v,c1 if i%3 else c2,random.uniform(2.2,3.0) if s.chuva else random.uniform(1.3,1.9)))
    def pos(s,vx,vy,t):
        k=1.3 if s.chuva else 1.7; g=95 if s.chuva else 50
        e=(1-math.exp(-k*t))/k; return s.x+vx*e, s.y+vy*e+g*t*t
    def desenha(s,d,dt):
        if dt<0: return
        if dt<s.sobe:   # rastro subindo
            u=dt/s.sobe; yy=H*0.6+(s.y-H*0.6)*ease(u); xx=s.x0+(s.x-s.x0)*u
            for k in range(7):
                d.ellipse([xx-2.5,yy+k*10-2.5,xx+2.5,yy+k*10+2.5],fill=(255,230,180,int(220*(1-k/7))))
            return
        tt=dt-s.sobe
        if tt<0.1: r=45*(1-tt/0.1); d.ellipse([s.x-r,s.y-r,s.x+r,s.y+r],fill=(255,245,220,int(110*(1-tt/0.1))))
        nr=9 if s.chuva else 4   # tamanho do rastro
        for vx,vy,c,vida in s.p:
            if tt>vida: continue
            a=(1-tt/vida)**1.2
            if tt>vida*0.55: a*=0.55+0.45*math.sin(tt*34+vx)   # cintila ao cair
            pts=[s.pos(vx,vy,max(0,tt-k*0.045)) for k in range(nr)]
            for k in range(nr-1):
                d.line([pts[k+1],pts[k]],fill=c+(int(255*a*(1-k/nr)),),width=4 if k<2 else 3)
            x1,y1=pts[0]; d.ellipse([x1-3.5,y1-3.5,x1+3.5,y1+3.5],fill=(255,250,235,int(255*a)))
FOGOS=[]; t0=0.0
while t0<DUR:
    FOGOS.append(Fogo(t0,random.uniform(150,930),random.uniform(*BY))); t0+=random.uniform(0.6,0.95)

m=Image.new("L",(1,H))
for y in range(H): m.putpixel((0,y),int(255*min(1,max(0,(SOME_Y-y)/220))))
SOME=Image.merge("RGB",[m.resize((W,H))]*3)

# --- render
ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
    "-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p","-movflags","+faststart",OUT],stdin=subprocess.PIPE)
N=int(DUR*FPS)
for n in range(N):
    t=n/FPS
    fr=FUNDO.copy()
    fl=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(fl)
    for f in FOGOS:   # loop: desenha também o ciclo anterior para emendar sem corte
        for off in (0,DUR): f.desenha(d,t+off-f.t0)
    rgb=Image.new("RGB",(W,H)); rgb.paste(fl,(0,0),fl)
    rgb=ImageChops.multiply(rgb,SOME)   # fogos somem antes de chegar ao texto
    glow=rgb.filter(ImageFilter.GaussianBlur(9))
    fr=ImageChops.add(fr,ImageChops.add(rgb,glow))
    fr.paste(TEXTO_FIXO,(0,0),TEXTO_FIXO)
    ff.stdin.write(fr.tobytes())
ff.stdin.close(); ff.wait(); print("ok",OUT)

# Opções de capa de Reels 1080x1920 da Retrospectiva Conecta 2026 (padrão do manual).
# Texto e logo ficam dentro da área que o grid mostra (1080x1350, y 285 a 1635).
# uso: python3 capa_opcoes.py <pasta fonts Sora> <pasta fotos> <wordmark branco PNG> <pasta saida>
import sys
from PIL import Image, ImageDraw, ImageFont
FD, FT, WM, OUT = sys.argv[1:5]
W,H=1080,1920; NAVY=(27,42,74); TURQ=(0,206,201); WHITE=(250,249,247); SOFT=(196,206,222)
F=lambda w,s: ImageFont.truetype(f"{FD}/Sora-{w}.ttf", s)
foto=lambda n: Image.open(f"{FT}/{n}.jpg").convert("RGB")

def cover(img,w,h,fx=0.5,fy=0.5):
    r=max(w/img.width,h/img.height); im=img.resize((round(img.width*r),round(img.height*r)),Image.LANCZOS)
    x=int((im.width-w)*fx); y=int((im.height-h)*fy); return im.crop((x,y,x+w,y+h))
def fade(base,y0,y1,up=False):   # navy subindo (ou descendo) sobre a foto
    g=Image.new("L",(1,H),0)
    for y in range(H):
        t=0 if y<y0 else 1 if y>y1 else (y-y0)/(y1-y0)
        if up: t=1-(0 if y<y0 else 1 if y>y1 else (y-y0)/(y1-y0))
        g.putpixel((0,y),int(255*t**1.3))
    base.paste(Image.new("RGB",(W,H),NAVY),(0,0),g.resize((W,H)))
def spaced(d,y,txt,f,c,tr):
    ws=[d.textlength(ch,font=f) for ch in txt]; x=W/2-(sum(ws)+tr*(len(txt)-1))/2
    for ch,w in zip(txt,ws): d.text((x,y),ch,font=f,fill=c,anchor="ls"); x+=w+tr
def center(d,y,txt,f,c): d.text((W/2,y),txt,font=f,fill=c,anchor="ms")
def bloco(base,ty,titulo=("Conexões que viraram","histórias"),assin=True,logo=True):
    d=ImageDraw.Draw(base)
    spaced(d,ty,"RETROSPECTIVA 2026",F("SemiBold",30),TURQ,9)
    center(d,ty+115,titulo[0],F("Light",76),WHITE)
    center(d,ty+215,titulo[1],F("Bold",92),TURQ)
    d.line([(W/2-40,ty+270),(W/2+40,ty+270)],fill=TURQ,width=3)
    y=ty+270
    if assin: center(d,ty+335,"Pessoas que fortalecem pessoas. Negócios que crescem juntos.",F("Light",26),SOFT); y=ty+335
    if logo:
        wm=Image.open(WM).convert("RGBA"); wm=wm.resize((250,round(wm.height*250/wm.width)),Image.LANCZOS)
        base.paste(wm,(W//2-125,y+65),wm)

# 1 · Taças: foto em tela cheia, texto embaixo
b=Image.new("RGB",(W,H),NAVY); b.paste(cover(foto("tacas"),W,1300,0.5,0.35),(0,0)); fade(b,650,1230)
bloco(b,1170); b.save(f"{OUT}/opcao-1-tacas.png")

# 2 · Brinde: grupo em tela cheia, texto embaixo
b=Image.new("RGB",(W,H),NAVY); b.paste(cover(foto("brinde2"),W,1400,0.5,0.15),(0,0)); fade(b,620,1200)
bloco(b,1170); b.save(f"{OUT}/opcao-2-brinde.png")

# 3 · Brinde com o título em cima (navy descendo do topo)
b=Image.new("RGB",(W,H),NAVY); b.paste(cover(foto("brinde1"),W,1500,0.5,0.05),(0,420)); fade(b,420,820,up=True)
d=ImageDraw.Draw(b); bloco(b,330,assin=False,logo=False)
g=Image.new("L",(1,H),0)
for y in range(H): g.putpixel((0,y),int(255*max(0,min(1,(y-1250)/330))**1.2))
b.paste(Image.new("RGB",(W,H),NAVY),(0,0),g.resize((W,H)))
wm=Image.open(WM).convert("RGBA"); wm=wm.resize((250,round(wm.height*250/wm.width)),Image.LANCZOS); b.paste(wm,(W//2-125,1545),wm)
b.save(f"{OUT}/opcao-3-brinde-titulo-em-cima.png")

# 4 · Díptico: taças + brinde lado a lado, texto embaixo
b=Image.new("RGB",(W,H),NAVY); g8=8
b.paste(cover(foto("tacas"),(W-g8)//2,1250,0.42,0.4),(0,0)); b.paste(cover(foto("brinde2"),(W-g8)//2,1250,0.35,0.12),((W+g8)//2,0))
fade(b,700,1220); bloco(b,1170); b.save(f"{OUT}/opcao-4-tacas-e-brinde.png")
print("ok")

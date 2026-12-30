# Card de Réveillon 2026/2027 do Conecta (feed 1080x1350), no padrão do manual.
# uso: python3 card.py <pasta fonts Sora> <pasta logos> <foto taças> <pasta saida>
import sys
from PIL import Image, ImageDraw, ImageFont
FD, LG, FOTO, OUT = sys.argv[1:5]
W,H=1080,1350; NAVY=(27,42,74); TURQ=(0,206,201); WHITE=(250,249,247); SOFT=(196,206,222)
def F(w,s):
    f=ImageFont.truetype(f"{FD}/Sora-{w}.ttf",s)
    if w=="100": f.set_variation_by_axes([200])
    return f
def center(d,y,t,f,c): d.text((W/2,y),t,font=f,fill=c,anchor="ms")
def spaced(d,y,txt,f,c,tr):
    ws=[d.textlength(ch,font=f) for ch in txt]; x=W/2-(sum(ws)+tr*(len(txt)-1))/2
    for ch,w in zip(txt,ws): d.text((x,y),ch,font=f,fill=c,anchor="ls"); x+=w+tr
def runs(d,y,parts):
    x=W/2-sum(d.textlength(t,font=f) for t,f,_ in parts)/2
    for t,f,c in parts: d.text((x,y),t,font=f,fill=c,anchor="ls"); x+=d.textlength(t,font=f)
def logo(b,nome,w,y):
    im=Image.open(f"{LG}/{nome}").convert("RGBA"); im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    b.paste(im,((W-w)//2,y),im); return y+im.height
def radial(w,h,cx,cy,r,cor,forca):
    g=Image.new("L",(w,h)); px=g.load()
    for y in range(0,h,2):
        for x in range(0,w,2):
            v=max(0,1-((x-cx)**2+(y-cy)**2)**0.5/r); px[x,y]=int(255*forca*v**1.8)
    g=g.resize((w,h)); base=Image.new("RGB",(w,h),NAVY); base.paste(Image.new("RGB",(w,h),cor),(0,0),g); return base
TEXTO=["Obrigado por cada conexão em 2026.","Que o novo ano traga mais desenvolvimento,","confiança e negócios que crescem juntos."]

# Opção 1 · tipográfica: brilho turquesa ao fundo
b=radial(W,H,W/2,600,760,(0,110,120),0.6); d=ImageDraw.Draw(b)
logo(b,"conecta-simbolo-branco.png",110,150)
spaced(d,400,"RÉVEILLON",F("SemiBold",30),TURQ,10)
center(d,560,"Que venha",F("Light",104),WHITE)
center(d,690,"2027",F("Bold",150),TURQ)
d.line([(W/2-40,770),(W/2+40,770)],fill=TURQ,width=3)
for i,t in enumerate(TEXTO): center(d,860+i*50,t,F("Light",32),SOFT)
center(d,1095,"Pessoas que fortalecem pessoas. Negócios que crescem juntos.",F("Light",24),SOFT)
logo(b,"conecta-wordmark-branco.png",230,1170)
b.save(f"{OUT}/reveillon-opcao-1-tipografica.png")

# Opção 2 · foto das taças do Conecta, texto embaixo
b=Image.new("RGB",(W,H),NAVY); ph=Image.open(FOTO).convert("RGB")
r=W/ph.width; ph=ph.resize((W,round(ph.height*r)),Image.LANCZOS); y0=int((ph.height-760)*0.45); b.paste(ph.crop((0,y0,W,y0+760)),(0,0))
g=Image.new("L",(1,H))
for y in range(H): g.putpixel((0,y),int(255*min(1,max(0,(y-380)/370))**1.3))
b.paste(Image.new("RGB",(W,H),NAVY),(0,0),g.resize((W,H))); d=ImageDraw.Draw(b)
spaced(d,700,"RÉVEILLON",F("SemiBold",30),TURQ,10)
runs(d,830,[("Que venha ",F("Light",86),WHITE),("2027",F("Bold",100),TURQ)])
d.line([(W/2-40,885),(W/2+40,885)],fill=TURQ,width=3)
for i,t in enumerate(TEXTO): center(d,965+i*50,t,F("Light",32),SOFT)
center(d,1165,"Pessoas que fortalecem pessoas. Negócios que crescem juntos.",F("Light",24),SOFT)
logo(b,"conecta-wordmark-branco.png",230,1215)
b.save(f"{OUT}/reveillon-opcao-2-tacas.png"); print("ok")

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

# Card final · foto das taças do Conecta, texto embaixo
b=Image.new("RGB",(W,H),NAVY); ph=Image.open(FOTO).convert("RGB")
r=W/ph.width; ph=ph.resize((W,round(ph.height*r)),Image.LANCZOS); y0=int((ph.height-800)*0.12)+100; b.paste(ph.crop((0,y0,W,y0+800)),(0,0))   # 0.12: logo da taça de cima inteiro
g=Image.new("L",(1,H))
for y in range(H): g.putpixel((0,y),int(255*min(1,max(0,(y-480)/340))**1.3))
b.paste(Image.new("RGB",(W,H),NAVY),(0,0),g.resize((W,H))); d=ImageDraw.Draw(b)
runs(d,840,[("Que venha ",F("Bold",86),WHITE),("2027",F("ExtraBold",100),TURQ)])
d.line([(W/2-40,895),(W/2+40,895)],fill=TURQ,width=3)
for i,t in enumerate(TEXTO): center(d,960+i*54,t,F("Light",37),SOFT)
center(d,1150,"Pessoas que fortalecem pessoas.",F("Light",30),SOFT)
center(d,1192,"Negócios que crescem juntos.",F("Light",30),SOFT)
logo(b,"conecta-wordmark-branco.png",230,1240)
b.save(f"{OUT}/card-ano-novo-2027.png"); print("ok")

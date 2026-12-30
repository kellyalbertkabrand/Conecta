# Capa da Retrospectiva Conecta 2026 no padrão do manual:
# navy dominante, turquesa só como acento, Sora, título leve com a palavra-chave em negrito turquesa.
# uso: python3 capa.py <pasta fonts Sora> <foto> <wordmark branco PNG> <pasta saida>
import sys
from PIL import Image, ImageDraw, ImageFont
FD, FOTO, WM, OUT = sys.argv[1:5]
NAVY=(27,42,74); TURQ=(0,206,201); WHITE=(250,249,247); SOFT=(196,206,222)
F=lambda w,s: ImageFont.truetype(f"{FD}/Sora-{w}.ttf", s)

def cover(img, w, h, fy=0.45):
    r=max(w/img.width, h/img.height); im=img.resize((round(img.width*r), round(img.height*r)), Image.LANCZOS)
    x=(im.width-w)//2; y=int((im.height-h)*fy); return im.crop((x,y,x+w,y+h))

def gradiente(w, h, y0, y1, a0=0, a1=255):
    g=Image.new("L",(1,h),0)
    for y in range(h):
        t=0 if y<y0 else 1 if y>y1 else (y-y0)/(y1-y0)
        g.putpixel((0,y), int(a0+(a1-a0)*(t**1.3)))
    return g.resize((w,h))

def spaced(d, cx, y, txt, font, fill, track):
    ws=[d.textlength(c,font=font) for c in txt]; tw=sum(ws)+track*(len(txt)-1); x=cx-tw/2
    for c,w in zip(txt,ws): d.text((x,y),c,font=font,fill=fill,anchor="ls"); x+=w+track

def runs(d, cx, y, parts):
    tw=sum(d.textlength(t,font=f) for t,f,_ in parts); x=cx-tw/2
    for t,f,c in parts: d.text((x,y),t,font=f,fill=c,anchor="ls"); x+=d.textlength(t,font=f)

def capa(W, H, foto_h, ty, s, fy, nome, cx=None, lado=False):
    cx = cx or W/2
    base=Image.new("RGB",(W,H),NAVY)
    ph=cover(Image.open(FOTO).convert("RGB"), W if not lado else int(W*0.56), foto_h, fy)
    if lado:   # horizontal: foto à direita, texto à esquerda
        px=W-ph.width; base.paste(ph,(px,0))
        g=Image.new("L",(ph.width,1))
        for x in range(ph.width): g.putpixel((x,0), int(255*max(0,1-x/(ph.width*0.45))**1.3))
        base.paste(Image.new("RGB",ph.size,NAVY),(px,0),g.resize(ph.size))
    else:
        base.paste(ph,(0,0))
        base.paste(Image.new("RGB",(W,H),NAVY),(0,0),gradiente(W,H,int(foto_h*0.55),foto_h-10))
    d=ImageDraw.Draw(base)
    spaced(d,cx,ty,"RETROSPECTIVA 2026",F("SemiBold",int(30*s)),TURQ,int(9*s))
    runs(d,cx,ty+int(115*s),[("Conexões que viraram",F("Light",int(76*s)),WHITE)])
    runs(d,cx,ty+int(215*s),[("histórias",F("Bold",int(92*s)),TURQ)])
    d.line([(cx-int(40*s),ty+int(270*s)),(cx+int(40*s),ty+int(270*s))],fill=TURQ,width=max(2,int(3*s)))
    runs(d,cx,ty+int(335*s),[("Pessoas que fortalecem pessoas. Negócios que crescem juntos.",F("Light",int(26*s)),SOFT)])
    wm=Image.open(WM).convert("RGBA"); ww=int(250*s); wm=wm.resize((ww,round(wm.height*ww/wm.width)),Image.LANCZOS)
    base.paste(wm,(int(cx-ww/2),ty+int(400*s)),wm)
    base.save(f"{OUT}/{nome}.png"); print(nome, base.size)

capa(1080,1920,1250,1160,1.0,0.6,"capa-reels-1080x1920")   # área segura do grid 1080x1350: y 285 a 1635
capa(1080,1350, 820, 860,0.95,0.6,"capa-feed-1080x1350")
capa(1920,1080,1080, 340,1.0,0.5,"capa-horizontal-1920x1080",cx=1920*0.245,lado=True)

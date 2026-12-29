# Cards da Retrospectiva Conecta 2026 - v2 alinhada ao manual do Conecta
# Titulo leve (Sora Light) + palavra-chave em negrito turquesa; numero decorativo ultrafino;
# tags em maiusculas turquesa espacadas; wordmark oficial (PNG) no rodape. Nunca italico.
import os, sys, re, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FD, LOGO, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
W,H=1920,1080; TURQ=(0,206,201); WHITE=(245,247,250); SOFT=(196,206,222)
FONTS={"100":"Sora-100.ttf","l":"Sora-Light.ttf","rg":"Sora-Regular.ttf","sb":"Sora-SemiBold.ttf","b":"Sora-Bold.ttf","eb":"Sora-ExtraBold.ttf"}
def Ft(s,w):
    f=ImageFont.truetype(os.path.join(FD,FONTS[w]),s)
    if w=="100": f.set_variation_by_axes([200])  # Sora variavel: ExtraLight para numero decorativo
    return f
def bg():
    top=np.array([11,17,32]); bot=np.array([16,26,46]); g=np.zeros((H,W,3),np.uint8)
    for y in range(H): g[y,:]=(top+(bot-top)*(y/H)).astype(np.uint8)
    im=Image.fromarray(g,"RGB").convert("RGBA")
    gl=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(gl).ellipse([W//2-560,120,W//2+560,900],fill=(0,150,150,110))
    im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(180))); return im
WM=Image.open(LOGO).convert("RGBA"); WM=WM.crop(WM.getbbox()); ww=230; WM=WM.resize((ww,int(WM.height*ww/WM.width)),Image.LANCZOS)
a=np.asarray(WM).copy(); a[:,:,3]=(a[:,:,3]*0.85).astype(np.uint8); WM=Image.fromarray(a,"RGBA")
def wordmark(im): im.alpha_composite(WM,(W//2-WM.width//2,H-70-WM.height))
def runs(text,lw="l",kw="eb",lc=WHITE,kc=WHITE):
    # *palavra* -> negrito turquesa
    out=[]
    for i,p in enumerate(re.split(r"\*",text)):
        if p: out.append((p,kw if i%2 else lw,kc if i%2 else lc))
    return out
def rich(d,y,text,size,**kw):
    rs=runs(text,**kw); fonts=[Ft(size,w) for _,w,_ in rs]
    ws=[d.textlength(t,font=f) for (t,_,_),f in zip(rs,fonts)]; x=W/2-sum(ws)/2
    for (t,_,c),f,w0 in zip(rs,fonts,ws): d.text((x,y),t,font=f,fill=c,anchor="ls"); x+=w0
    return sum(ws)
def tag(d,y,t,size=28,track=9):
    f=Ft(size,"sb"); ws=[d.textlength(c,font=f) for c in t]; x=W/2-(sum(ws)+track*(len(t)-1))/2
    for c,w0 in zip(t,ws): d.text((x,y),c,font=f,fill=TURQ,anchor="ls"); x+=w0+track
def line(d,y): d.rounded_rectangle([W/2-56,y,W/2+56,y+4],2,fill=TURQ)
def center(d,y,t,f,c): d.text((W/2,y),t,font=f,fill=c,anchor="ms")
os.makedirs(OUT,exist_ok=True)
def save(im,n): im.convert("RGB").save(os.path.join(OUT,n+".png"))

def atividades():
    im=bg(); d=ImageDraw.Draw(im)
    tag(d,330,"RETROSPECTIVA")
    rich(d,470,"Atividades do *Conecta*",92)
    center(d,690,"2026",Ft(190,"100"),TURQ)
    save(im,"atividades")
def title_card(n,num,title,sub=None):
    im=bg(); d=ImageDraw.Draw(im)
    if num: center(d,400,num,Ft(200,"100"),TURQ)
    title=title.upper(); size=80
    while rich(ImageDraw.Draw(Image.new("RGB",(1,1))),0,title,size,lw="b")>W-260: size-=4
    rich(d,560,title,size,lw="b"); line(d,612)
    if sub: rich(d,688,sub,40,lc=SOFT,kw="sb")
    save(im,n)
def list_card(n,t,items,size=46,lh=82,tag_on=True):
    # "Rotulo · descricao": rotulo em turquesa (regra da Lista do manual)
    im=bg(); d=ImageDraw.Draw(im)
    if tag_on: tag(d,250,t); line(d,284)
    y=H/2-(lh*len(items))/2+70
    for it in items:
        if " · " in it:
            a,b=it.split(" · ",1); rich(d,y,f"*{a}*  ·  {b}",size,kw="sb")
        else: rich(d,y,it,size)
        y+=lh
    wordmark(im); save(im,n)

atividades()
title_card("c01","01","Reuniões de *alinhamento*")
title_card("c02","02","Visitas *1:1*")
title_card("c03","03","Visitas *técnicas*","9 realizadas")
title_card("c04","04","Pitch do *livro*","25 títulos")
title_card("c05","05","Divulgação do *livro*","Livro da nossa nucleada *Kelly Albert*")
title_card("c06","06","Exercício de *pitch filmado*")
title_card("c07","07","Eventos *externos*")
title_card("c08","08","CEO de *si mesmo*")
title_card("c09","09","Capacitações *internas*")
title_card("c10","10","*Sensibilização*")
title_card("rap",None,"Happy *Conecta*")
title_card("conf",None,"*Confraternização*")
title_card("c29","29","Pitch de *Trajetória*","29 participantes · 29 histórias")
list_card("reuniao","AS TRILHAS",["Trilha *Comunicar*","Trilha *Conectar*","Trilha *Capacitar*","*Coordenação*","Reunião *Geral*"])
im=bg(); d=ImageDraw.Draw(im); tag(d,430,"LIVRO DA NOSSA NUCLEADA"); line(d,464)
rich(d,600,"Kelly *Albert*",96); save(im,"ckelly")
list_card("cpainel","EVENTOS EXTERNOS",["Painel da Mulher · 13/03","Rodada de Negócios ACIGRA · 23/04","Café com Negócios ACIGRA · 16/07","Almoço dos 98 anos · ACIGRA"],tag_on=False)
list_card("cmercopar","EVENTOS EXTERNOS",["Mercopar · 21/10","Marcas e Líderes · 4 premiados","Lab Experiências de Moda · Sindilojas"],tag_on=False)
list_card("caplist","CAPACITAÇÕES INTERNAS",["Reforma Tributária · Irajá","Comunicação e Oratória · Vox2You","Gestão Financeira · ComLucro","Imagem Pessoal · Aline Dutra","Clareza na Era da IA · KA + Witu","NR1 Riscos Psicossociais · Painel"],size=42,lh=72)
print("ok")

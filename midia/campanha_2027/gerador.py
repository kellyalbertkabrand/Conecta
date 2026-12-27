import os,math,random,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import json,sys
REPO=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"../.."))
ROOT=os.environ.get("CONECTA_ROOT_SISTEMAKA",os.path.dirname(REPO)+"/_sk"); CFG=json.load(open(sys.argv[1])); HERE=os.path.dirname(os.path.abspath(sys.argv[1]))
FD=REPO+"/midia/videos_finais/retrospectiva_2026_fontes/fonts"
LOGO_W=REPO+"/midia/logos/Logo Conecta (branco).png"
LOGO_B=REPO+"/midia/logos/Logo Conecta (azul).png"
PHOTOS=[REPO+"/assets/nucleados/"+p for p in CFG["fotos"]]
# formato: CONECTA_FORMATO=quadrado gera 1080x1080 em slides-1080x1080/
SQ=os.environ.get("CONECTA_FORMATO")=="quadrado"
OUT=HERE+("/slides-1080x1080" if SQ else "/slides"); os.makedirs(OUT,exist_ok=True)
W,H=1080,(1080 if SQ else 1350)
RING_PH=(0,206,201)
TEAL=(0,206,201); TEALW=(11,140,128)
N_BG0=(9,16,32); N_BG1=(18,33,61); N_TX=(245,248,252); N_SUB=(188,201,224); N_MUT=(120,138,170)
B_TX=(18,33,61); B_SUB=(74,92,120); B_MUT=(150,165,192)
def F(s,w): return ImageFont.truetype(os.path.join(FD,{"eb":"Sora-ExtraBold.ttf","b":"Sora-Bold.ttf","sb":"Sora-SemiBold.ttf","rg":"Sora-Regular.ttf","lt":"Sora-Light.ttf"}[w]),int(s))
logoW=Image.open(LOGO_W).convert("RGBA"); logoB=Image.open(LOGO_B).convert("RGBA")

def bg(white,teal=False):
    if teal:
        a=np.zeros((H,W,3),np.float32); top=np.array((0,206,201)); bot=np.array((0,160,158))
        for y in range(H): a[y,:,:]=top+(bot-top)*(y/H)
        yy,xx=np.mgrid[0:H,0:W]; cx,cy=W*0.85,H*0.05; r=np.sqrt((xx-cx)**2+(yy-cy)**2)/(W*1.0)
        g=np.clip(1-r,0,1)**2.4
        for i,c in enumerate((120,236,232)): a[:,:,i]=a[:,:,i]*(1-g*0.45)+c*g*0.45
        return Image.fromarray(np.clip(a,0,255).astype(np.uint8),"RGB").convert("RGBA")
    if white:
        a=np.full((H,W,3),250,np.float32); yy,xx=np.mgrid[0:H,0:W]; cx,cy=W*0.88,H*0.06; r=np.sqrt((xx-cx)**2+(yy-cy)**2)/(W*1.0)
        g=np.clip(1-r,0,1)**2.6
        for i,c in enumerate((214,244,242)): a[:,:,i]=a[:,:,i]*(1-g*0.5)+c*g*0.5
        return Image.fromarray(np.clip(a,0,255).astype(np.uint8),"RGB").convert("RGBA")
    a=np.zeros((H,W,3),np.float32); top=np.array(N_BG0); bot=np.array(N_BG1)
    for y in range(H): a[y,:,:]=top+(bot-top)*(y/H)
    yy,xx=np.mgrid[0:H,0:W]; cx,cy=W*0.80,H*0.06; r=np.sqrt((xx-cx)**2+(yy-cy)**2)/(W*1.05)
    g=np.clip(1-r,0,1)**2.6
    for i,c in enumerate(TEAL): a[:,:,i]=a[:,:,i]*(1-g*0.4)+c*g*0.4
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8),"RGB").convert("RGBA")
def circ(diam,ph=0):
    import cv2
    AJ=(CFG.get("ajuste") or [{}]*len(PHOTOS))
    aj=AJ[ph] if ph<len(AJ) else {}
    p=aj.get("src") or PHOTOS[ph]
    if aj.get("src") and not os.path.isabs(p): p=os.path.join(HERE,p)
    a=cv2.cvtColor(np.array(Image.open(p).convert("RGB")),cv2.COLOR_RGB2BGR)
    h,w=a.shape[:2]; s=min(h,w)
    m=np.zeros((h,w),np.uint8)
    if aj.get("ring"):
        r0=int(s/2-aj.get("ring_in",14)); m[:]=255; cv2.circle(m,(w//2,h//2),r0,0,-1)
    if "box" in aj: x0,y0,x1,y1=aj["box"]
    else:
        R=int(s/2-aj.get("inset",11)); x0,y0,x1,y1=w//2-R,h//2-R,w//2+R,h//2+R
    side=(x1-x0)*aj.get("zoom",1.0); cx=(x0+x1)/2; cy=(y0+y1)/2-aj.get("dy",0)*side
    P=s; a=cv2.copyMakeBorder(a,P,P,P,P,cv2.BORDER_REPLICATE if not aj.get("fill") else cv2.BORDER_CONSTANT,value=0)
    if aj.get("ring") or aj.get("fill"):
        e=aj.get("edge",4); m[:e,:]=255; m[-e:,:]=255; m[:,:e]=255; m[:,-e:]=255
        m=cv2.copyMakeBorder(m,P,P,P,P,cv2.BORDER_CONSTANT,value=255 if aj.get("fill") else 0); a[m>0]=0
        # inpaint at reduced size for speed, then blend only masked area
        sc=0.5; sm=cv2.resize(a,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA); mm=cv2.resize(m,None,fx=sc,fy=sc,interpolation=cv2.INTER_NEAREST)
        ip=cv2.inpaint(sm,mm,12,cv2.INPAINT_TELEA); ip=cv2.resize(ip,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC)
        ip=cv2.GaussianBlur(ip,(0,0),6)
        mf=cv2.GaussianBlur(m,(0,0),2).astype(np.float32)[:,:,None]/255.0
        a[m>0]=ip[m>0]; a=(a*(1-mf)+ip*mf).astype(np.uint8)
    X0=int(round(cx-side/2+P)); Y0=int(round(cy-side/2+P)); S=int(round(side))
    c=a[Y0:Y0+S,X0:X0+S]; c=cv2.resize(c,(diam,diam),interpolation=cv2.INTER_AREA if S>diam else cv2.INTER_CUBIC)
    c=Image.fromarray(cv2.cvtColor(c,cv2.COLOR_BGR2RGB))
    m=Image.new("L",(diam,diam),0); ImageDraw.Draw(m).ellipse((0,0,diam,diam),fill=255)
    o=Image.new("RGBA",(diam,diam),(0,0,0,0)); o.paste(c,(0,0),m); return o
def pcirc1(im,diam,cx,cy,rw,k):
    ph=circ(diam,k); im.alpha_composite(ph,(int(cx-diam/2),int(cy-diam/2)))
    if rw: ImageDraw.Draw(im).ellipse((cx-diam/2-rw/2,cy-diam/2-rw/2,cx+diam/2+rw/2,cy+diam/2+rw/2),outline=RING_PH,width=rw)
def pcirc(im,diam,cx,cy,rw=8):
    n=len(PHOTOS)
    if n==1: return pcirc1(im,diam,cx,cy,rw,0)
    dd=int(diam*0.86); off=dd*0.56
    for k in range(n): pcirc1(im,dd,cx+(k-(n-1)/2)*2*off,cy,rw,k)
def parse_words(text):
    chars=[]; t=False
    for ch in text:
        if ch=="*": t=not t; continue
        chars.append((ch,t))
    words=[]; cur=[]
    for ch,c in chars:
        if ch==" ":
            if cur: words.append(cur); cur=[]
        else: cur.append((ch,c))
    if cur: words.append(cur)
    def runs(w):
        rs=[]
        for ch,c in w:
            if rs and rs[-1][1]==c: rs[-1][0]+=ch
            else: rs.append([ch,c])
        return rs
    return [runs(w) for w in words]
def wword(d,word,f): return sum(d.textlength(r,font=f) for r,_ in word)
def wrapw(d,words,f,maxw):
    sp=d.textlength(" ",font=f); L=[]; cur=[]; wd=0
    for w in words:
        ww=wword(d,w,f)
        if cur and wd+sp+ww>maxw: L.append(cur); cur=[w]; wd=ww
        else: wd=(wd+sp+ww) if cur else ww; cur.append(w)
    if cur: L.append(cur)
    return L,sp
def rich_h(d,text,f,maxw,lh):
    L,_=wrapw(d,parse_words(text),f,maxw); return len(L)*lh
def draw_rich(d,x,y,text,f,maxw,lh,base,teal,center=False):
    L,sp=wrapw(d,parse_words(text),f,maxw)
    for ln in L:
        lw=sum(wword(d,w,f) for w in ln)+sp*(len(ln)-1); xx=(W-lw)/2 if center else x
        for w in ln:
            for r,c in w: d.text((xx,y),r,font=f,fill=teal if c else base); xx+=d.textlength(r,font=f)
            xx+=sp
        y+=lh
    return y
def paras_h(d,text,f,maxw,lh,pgap):
    ps=text.split("\n"); return sum(rich_h(d,p,f,maxw,lh) for p in ps)+(len(ps)-1)*pgap
def draw_paras(d,x,y,text,f,maxw,lh,base,teal,pgap):
    for p in text.split("\n"): y=draw_rich(d,x,y,p,f,maxw,lh,base,teal); y+=pgap
    return y
def ctext(d,cx,y,t,f,fill,ls=0):
    if ls:
        ws=[d.textlength(ch,font=f) for ch in t]; tot=sum(ws)+ls*(len(t)-1); x=cx-tot/2
        for ch,wv in zip(t,ws): d.text((x,y),ch,font=f,fill=fill); x+=wv+ls
        return
    b=d.textbbox((0,0),t,font=f); d.text((cx-(b[2]-b[0])/2,y),t,font=f,fill=fill)
def arrow(d,x,y,w,color,th=5):
    d.line((x,y,x+w,y),fill=color,width=th); d.polygon([(x+w-2,y-8),(x+w-2,y+8),(x+w+12,y)],fill=color)
def swipe(d,cx,y,color,ac=None):
    t="arraste"; f=F(26,"sb"); tw=d.textlength(t,font=f); x=cx-(tw+40)/2
    d.text((x,y),t,font=f,fill=color); arrow(d,x+tw+14,y+15,24,ac or TEAL)
def darrow(d,cx,y,color,w=24,th=5):
    d.line((cx,y,cx,y+w),fill=color,width=th); d.polygon([(cx-9,y+w-2),(cx+9,y+w-2),(cx,y+w+13)],fill=color)
def qbox(d,text,f,maxw,lh):
    L,sp=wrapw(d,parse_words(text),f,maxw)
    ws=[sum(wword(d,w,f) for w in ln)+sp*(len(ln)-1) for ln in L]
    return max(ws),len(L)
def circle_hl(im,cx,cy,rx,ry,color,th=4,rot=-3,seed=11):
    sc=3; mg=60*sc
    w=int(2*rx*sc+mg*2); h=int(2*ry*sc+mg*2)
    lay=Image.new("RGBA",(w,h),(0,0,0,0)); dl=ImageDraw.Draw(lay)
    ox,oy=w/2,h/2; rnd=random.Random(seed)
    ph=[rnd.uniform(0,6.283) for _ in range(3)]; amp=[rnd.uniform(1.6,3.4) for _ in range(3)]
    drift=rnd.uniform(-0.05,0.05)
    a0=math.radians(-28); a1=math.radians(374); N=220; pts=[]
    for i in range(N+1):
        t=a0+(a1-a0)*i/N
        wob=sum(amp[k]*math.sin((k+2)*t+ph[k]) for k in range(3))
        wob=wob*0.5+5   # vies para fora: o traco nunca entra sobre o texto
        rrx=rx*sc+wob*sc; rry=ry*sc+wob*sc
        x=ox+rrx*math.cos(t+drift*math.sin(t)); y=oy+rry*math.sin(t)
        pts.append((x,y))
    dl.line(pts,fill=color,width=th*sc,joint="curve")
    lay=lay.resize((w//sc,h//sc),Image.LANCZOS).rotate(rot,expand=True,resample=Image.BICUBIC)
    im.alpha_composite(lay,(int(cx-lay.width/2),int(cy-lay.height/2)))
def foot(im,white,handle=False):
    d=ImageDraw.Draw(im); lg=(logoB if white else logoW); lw=78; lg=lg.resize((lw,int(lg.height*lw/lg.width)),Image.LANCZOS)
    im.alpha_composite(lg,(80,H-116))
    if handle:
        h="@conecta.acigra"; f=F(25,"sb"); d.text((W-80-d.textlength(h,font=f),H-102),h,font=f,fill=(TEALW if white else N_SUB))

def NF(sz):
    _d=ImageDraw.Draw(Image.new("RGB",(10,10)))
    while sz>24 and _d.textlength(CFG["nome"],font=F(sz,"eb"))>W-216: sz-=1
    return F(sz,"eb")
NAME=CFG["nome"]; SUBROLE=CFG.get("sub","Nucleada do Conecta")
Q=CFG.get("perguntas",["Como você está preparando sua empresa para *2027?*","Quais serão suas principais prioridades para *2027?*","Que ações você já coloca em prática a partir de *janeiro?*"])
A=CFG["respostas"]
CLOSE=CFG["fecho"]
def fix_quotes(t):
    # aspas e pontuação final seguem a cor da palavra vizinha
    b=t.strip()
    if b.endswith(".*”*") and b.count("*")%2==1: b=b[:-4]+"*.*”*"
    for a in ("*“*","“"):
        if b.startswith(a): b=b[len(a):]; break
    for a in ("*”*","”"):
        if b.endswith(a): b=b[:-len(a)]; break
    b="*“"+b[1:] if b.startswith("*") else "“"+b
    if b.endswith("*"): b=b[:-1]+"”*"
    elif len(b)>1 and b[-2]=="*" and b[-1] in ".!?": b=b[:-2]+b[-1]+"”*"
    else: b=b+"”"
    if b.count("*")%2: b=b+"*"
    return b
CLOSE=fix_quotes(CLOSE)
import re as _re
def punct_in(t): return _re.sub(r'\*([.,;:!?]+)', r'\1*', t)
CLOSE=punct_in(CLOSE); A=[punct_in(a) for a in A]

import re as _re2
_dd=ImageDraw.Draw(Image.new("RGB",(10,10)))
PFS=42; PMAX=(H-270 if SQ else H-380)  # fonte igual nos dois formatos: no quadrado, o texto que não cabe vai para outro card
def _fits(t,fs=PFS): return paras_h(_dd,t,F(fs,"sb"),W-170,int(fs*1.34),int(fs*0.62))<=PMAX
def _bal(chunks):
    out=[]; carry=False
    for c in chunks:
        c=("*" if carry else "")+c
        carry=c.count("*")%2==1
        if carry: c=c+"*"
        out.append(c.replace("**",""))
    return out
def paginate(text):
    units=[]
    for p in text.split("\n"):
        if _fits(p): units.append((p,True)); continue
        ss=_re2.split(r'(?<=[.!?:])\*?\s+', p)
        # reconstrói preservando marcação
        parts=[]; rest=p
        for sseg in _re2.finditer(r'.*?[.!?:]\*?(?=\s|$)|.+$', p):
            seg=sseg.group(0).strip()
            if seg: parts.append(seg)
        parts=_bal(parts)
        cur=""
        for sg in parts:
            tr=(cur+" "+sg).strip()
            if cur and not _fits(tr): units.append((cur,False)); cur=sg
            else: cur=tr
        if cur: units.append((cur,True))
    pages=[]; cur=""
    for u,_ in units:
        tr=(cur+"\n"+u) if cur else u
        if cur and not _fits(tr): pages.append(cur); cur=u
        else: cur=tr
    if cur: pages.append(cur)
    return pages
AP=[paginate(a) for a in A]
slides=[("q",0,True)]
for qi in range(3):
    if qi>0: slides.append(("q",qi,False))
    for k,pg in enumerate(AP[qi]): slides.append(("a",qi,k,pg))
slides.append(("close",))
slides.append(("cta",))
def save(im,i): im.convert("RGB").save(OUT+f"/slide{i+1:02d}.png",quality=94)
def nlines(d,text,f,maxw): L,_=wrapw(d,parse_words(text),f,maxw); return len(L)
def qfont(d,text,maxw,hi=70,lo=52):
    for fs in range(hi,lo-1,-1):
        ff=F(fs,"eb")
        if nlines(d,text,ff,maxw)<=3: return ff
    return F(lo,"eb")

for i,s in enumerate(slides):
    TEMA=CFG.get("tema","navy")
    teal=(TEMA=="teal" and s[0]=="q")
    CL=(TEMA=="claro")
    if s[0]=="q": white=CL
    elif s[0]=="a": white=(not CL) or (s[2]%2==1)
    elif s[0]=="close": white=CL
    else: white=not CL
    TX=B_TX if white else N_TX; SUB=B_SUB if white else N_SUB; MUT=B_MUT if white else N_MUT; TL=TEALW if white else TEAL
    RING=TEAL; RING_PH=TEAL; ARW=TEAL
    if teal:
        TX=(18,33,61); SUB=(18,33,61); MUT=(18,33,61); TL=(255,255,255); RING=(255,255,255); RING_PH=(255,255,255); ARW=(18,33,61)
    im=bg(white,teal); d=ImageDraw.Draw(im)
    if s[0]=="q":
        qi=s[1]; cover=s[2]; QT="%d. "%(qi+1)+Q[qi]
        if cover:
            # topo: nome da série discreto
            ctext(d,W/2,(64 if SQ else 86),"CONECTA 2027  ·  VISÃO DE QUEM EMPREENDE",F(18,"sb"),TL,ls=3)
            # grupo (foto maior + nome + pergunta com numero na frente) centralizado
            PD=(210 if SQ else 300); GQ=(150 if SQ else 172)
            maxw=(700 if SQ else 680); qf=qfont(d,QT,maxw,hi=(54 if SQ else 64),lo=(44 if SQ else 52)); lh=int(qf.size*1.2); hh=rich_h(d,QT,qf,maxw,lh)
            grp=PD+44+56+GQ+hh
            top=(H-grp)//2-(40 if SQ else 74)
            pcirc(im,PD,W/2,top+PD//2)
            yn=top+PD+(34 if SQ else 44)
            ctext(d,W/2,yn,NAME,NF(44),TX)
            ctext(d,W/2,yn+56,SUBROLE,F(27,"sb"),TL)
            qy=yn+56+GQ
            draw_rich(d,0,qy,QT,qf,maxw,lh,TX,TL,center=True)
            mw,nl=qbox(d,QT,qf,maxw,lh)
            circle_hl(im,W/2,qy+nl*lh/2-lh*0.10,mw/2+78,nl*lh/2+96,RING)
            swipe(d,W/2,H-(70 if SQ else 98),MUT,ARW)
        else:
            # pergunta maior com numero na frente, centralizada no meio + nome igual à capa
            maxw=740; qf=qfont(d,QT,maxw,hi=(72 if SQ else 84),lo=(54 if SQ else 60)); lh=int(qf.size*1.18); hh=rich_h(d,QT,qf,maxw,lh)
            GN=(96 if SQ else 110)
            grp=hh+GN+44+60
            qy=(H-grp)//2-10
            draw_rich(d,0,qy,QT,qf,maxw,lh,TX,TL,center=True)
            mw,nl=qbox(d,QT,qf,maxw,lh)
            circle_hl(im,W/2,qy+nl*lh/2-lh*0.10,mw/2+80,nl*lh/2+98,RING)
            y=qy+hh+GN
            ctext(d,W/2,y,NAME,NF(44),TX)
            ctext(d,W/2,y+60,SUBROLE,F(27,"sb"),TL)
            swipe(d,W/2,H-(90 if SQ else 150),MUT)
        save(im,i); continue
    if s[0]=="a":
        qi=s[1]; TXT=s[3]
        for fs in range(45,PFS-1,-1):
            af=F(fs,"sb"); lh=int(fs*1.34); pgap=int(fs*0.62)
            htot=paras_h(d,TXT,af,W-170,lh,pgap)
            if htot<=PMAX: break
        y=max((160 if SQ else 200),(H-htot)//2-10)
        if s[2]==0: d.text((78,y-90),"“",font=F(100,"eb"),fill=TL)
        draw_paras(d,85,y,TXT,af,W-170,lh,TX,TL,pgap)
        save(im,i); continue
    if s[0]=="close":
        # penúltimo: frase da pessoa + foto + nome, grupo centralizado
        CP=(150 if SQ else 200); CG=(50 if SQ else 70)
        for cfs in range((58 if SQ else 64),39,-2):
            f=F(cfs,"eb"); maxw=W-200; lh=int(cfs*1.28); hh=rich_h(d,CLOSE,f,maxw,lh)
            if hh<=lh*(5 if SQ else 6): break
        grp=hh+CG+CP+40+44+54
        y=(H-grp)//2
        draw_rich(d,0,y,CLOSE,f,maxw,lh,TX,TL,center=True); y+=hh+CG
        pcirc(im,CP,W/2,y+CP//2,rw=7); y+=CP+(30 if SQ else 40)
        ctext(d,W/2,y,NAME,NF(42),TX); ctext(d,W/2,y+56,SUBROLE,F(28,"sb"),TL)
        save(im,i); continue
    # último: pergunta para a pessoa + convite para comentar
    CTA="E você, como está preparando a sua empresa para *2027?*"
    cf=F((74 if SQ else 80),"eb"); lh=(88 if SQ else 96); ch=rich_h(d,CTA,cf,860,lh)
    grp=ch+56+40+70
    cy=(H-grp)//2
    draw_rich(d,0,cy,CTA,cf,860,lh,TX,TL,center=True); cy+=ch+56
    ctext(d,W/2,cy,"Conte aqui nos comentários.",F(38,"sb"),TL)
    darrow(d,W/2,cy+70,TL,w=30,th=6)
    save(im,i)
print("slides:",len(slides))

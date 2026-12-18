import os,re,sys,json,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
B="/home/claude/carrosseis/"; FD="/home/claude/sistemaka/conecta/midia/videos_finais/retrospectiva_2026_fontes/fonts"
LOGO="/home/claude/conecta/assets/logo/"
W,H=1080,1350; M=108
TEAL=(0,206,201); TEALW=(11,140,128); NAVY=(27,42,74)
def F(s,w): return ImageFont.truetype(os.path.join(FD,{"eb":"Sora-ExtraBold.ttf","b":"Sora-Bold.ttf","sb":"Sora-SemiBold.ttf","rg":"Sora-Regular.ttf","lt":"Sora-Light.ttf"}[w]),int(s))
def bg(white):
    a=np.zeros((H,W,3),np.float32); yy,xx=np.mgrid[0:H,0:W]
    if white:
        a[:]=(250,249,247); cx,cy=W*0.88,H*0.06; g=np.clip(1-np.sqrt((xx-cx)**2+(yy-cy)**2)/W,0,1)**2.6
        for i,c in enumerate((214,244,242)): a[:,:,i]=a[:,:,i]*(1-g*0.5)+c*g*0.5
    else:
        top=np.array((9,16,32)); bot=np.array((18,33,61))
        a[:]=top+(bot-top)*(yy[...,None]/H); cx,cy=W*0.80,H*0.06; g=np.clip(1-np.sqrt((xx-cx)**2+(yy-cy)**2)/(W*1.05),0,1)**2.6
        for i,c in enumerate(TEAL): a[:,:,i]=a[:,:,i]*(1-g*0.4)+c*g*0.4
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert("RGBA")
def toks(t):
    t=re.sub(r"\*([.,;:!?]+)",r"\1*",t)
    out=[];b=False
    for part in re.split(r'(\*)',t):
        if part=="*": b=not b; continue
        for w in part.split(" "):
            if w: out.append((w,b))
    return out
def wrap(d,t,fl,fb,maxw):
    if "\n" in t:
        out=[];b=False
        for seg in t.split("\n"):
            seg2=("*" if b else "")+seg; 
            if seg2.count("*")%2: seg2+="*"; b=True
            else: b=False
            out+=wrap(d,seg2,fl,fb,maxw)
        return out
    lines=[[]];x=0;sp=d.textlength(" ",font=fl)
    for w,b in toks(t):
        wl=d.textlength(w,font=fb if b else fl)
        if lines[-1] and x+sp+wl>maxw: lines.append([]);x=0
        x+= (sp if lines[-1] else 0)+wl; lines[-1].append((w,b))
    return lines
def balance(d,t,fl,fb,maxw,n):
    T=toks(t); sp=d.textlength(" ",font=fl)
    ws=[d.textlength(w,font=fb if b else fl) for w,b in T]; N=len(T)
    def width(i,j): return sum(ws[i:j])+sp*(j-i-1)
    tgt=(sum(ws)+sp*(N-1))/n; INF=float("inf"); avg=N/n
    def cost(i,j,w): return ((j-i)-avg)**2*4.0+((w-tgt)/(maxw*0.12))**2
    best={}
    import sys; sys.setrecursionlimit(5000)
    def f(i,k):
        if (i,k) in best: return best[(i,k)]
        if k==1:
            w=width(i,N); r=cost(i,N,w) if w<=maxw else INF; best[(i,k)]=(r,[N]); return best[(i,k)]
        res=(INF,None)
        for j in range(i+1,N-k+2):
            w=width(i,j)
            if w>maxw: break
            c,rest=f(j,k-1)
            cc=c+cost(i,j,w)
            if cc<res[0]: res=(cc,[j]+rest)
        best[(i,k)]=res; return res
    c,cuts=f(0,n)
    if cuts is None: return wrap(d,t,fl,fb,maxw)
    out=[];i=0
    for j in cuts: out.append(T[i:j]); i=j
    return out
def circ(slug,diam):
    c=json.load(open(B+slug+"/config.json")); aj=(c.get("ajuste") or [{}])[0]
    p=os.path.join(B+slug,aj["src"]) if aj.get("src") else "/home/claude/conecta/assets/nucleados/"+c["fotos"][0]
    a=cv2.cvtColor(np.array(Image.open(p).convert("RGB")),cv2.COLOR_RGB2BGR); h,w=a.shape[:2]; s=min(h,w)
    x0,y0,x1,y1=aj.get("box",[w//2-s//2+11,h//2-s//2+11,w//2+s//2-11,h//2+s//2-11])
    P=s; a=cv2.copyMakeBorder(a,P,P,P,P,cv2.BORDER_REPLICATE); S=x1-x0
    cr=a[y0+P:y0+P+S,x0+P:x0+P+S]; cr=cv2.resize(cr,(diam,diam),interpolation=cv2.INTER_AREA if S>diam else cv2.INTER_CUBIC)
    im=Image.fromarray(cv2.cvtColor(cr,cv2.COLOR_BGR2RGB)); m=Image.new("L",(diam,diam),0); ImageDraw.Draw(m).ellipse((0,0,diam,diam),fill=255)
    o=Image.new("RGBA",(diam,diam),(0,0,0,0)); o.paste(im,(0,0),m); return o
def card(item,out):
    white=item.get("autor") is not None
    im=bg(white); d=ImageDraw.Draw(im)
    TX=NAVY if white else (245,248,252); TL=TEALW if white else TEAL; SUB=(74,92,120) if white else (188,201,224)
    tag="VOZ DO CONECTA" if white else "PARA QUEM EMPREENDE"; tf=F(24,"sb")
    def spaced_w(t): return sum(d.textlength(c,font=tf)+5 for c in t)-5
    maxw=W-2*M; dia=170
    fr=re.sub(r"\*([.,;:!?]+)",r"\1*",item["frase"])
    if white:
        fr=("*“"+fr[1:]) if fr.startswith("*") else "“"+fr
        fr=(fr[:-1]+"”*") if fr.endswith("*") else fr+"”"
    item=dict(item,frase=fr)
    import itertools
    best=None
    T=toks(item["frase"]); N=len(T)
    for fs in range(76,46,-2):
        fl_,fb_=F(fs,"lt"),F(fs,"b"); lh_=int(fs*1.3); sp_=d.textlength(" ",font=fl_)
        ws=[d.textlength(w,font=fb_ if bb else fl_) for w,bb in T]
        for n in range(1,min(7,N)+1):
            if n*lh_>640: break
            for cuts in itertools.combinations(range(1,N),n-1):
                idx=(0,)+cuts+(N,)
                wid=[sum(ws[idx[k]:idx[k+1]])+sp_*(idx[k+1]-idx[k]-1) for k in range(n)]
                if max(wid)>maxw: continue
                if any(wid[k]<wid[k-1]*0.94 and wid[k]<wid[k+1]*0.94 for k in range(1,n-1)): continue
                inc=all(wid[k+1]>=wid[k]*0.97 for k in range(n-1))
                cnt=[idx[k+1]-idx[k] for k in range(n)]
                narrow_end = 0 if inc else n-1
                single=sum(1 for k,c in enumerate(cnt) if c==1 and k!=narrow_end)
                diffs=[wid[k+1]-wid[k] for k in range(n-1)]
                sm=0
                if len(diffs)>1:
                    md=sum(diffs)/len(diffs); sm=sum((x-md)**2 for x in diffs)/(maxw**2)*40
                fill=(1-max(wid)/maxw)*6
                spread=(max(wid)-min(wid))/maxw
                fill+=spread*4
                score=-fs*0.6+n*1.2+sm+single*10+fill+(4 if n==1 and N>3 else 0)
                if best is None or score<best[0]:
                    best=(score,fs,[T[idx[k]:idx[k+1]] for k in range(n)])
    _,fs,L=best; fl,fb=F(fs,"lt"),F(fs,"b"); lh=int(fs*1.3)
    qh=0
    tagh=24; gap1=70; gap2=90
    foot=dia if white else 140
    total=tagh+gap1+qh+len(L)*lh+gap2+foot
    y=(H-total)//2
    x=(W-spaced_w(tag))/2
    for ch in tag: d.text((x,y),ch,font=tf,fill=TL); x+=d.textlength(ch,font=tf)+5
    y+=tagh+gap1
    sp=d.textlength(" ",font=fl)
    for ln in L:
        lw=sum(d.textlength(w,font=fb if b else fl) for w,b in ln)+sp*(len(ln)-1); x=(W-lw)/2
        for w,b in ln:
            f=fb if b else fl; d.text((x,y),w,font=f,fill=TL if b else TX); x+=d.textlength(w,font=f)+sp
        y+=lh
    if white:
        y+=gap2
        nf,af,igf=F(44,"b"),F(30,"rg"),F(30,"sb")
        tw=max(d.textlength(item["autor"],font=nf),d.textlength(item["area"],font=af),d.textlength(item["ig"],font=igf))
        bw=dia+36+tw; x0=(W-bw)/2
        im.alpha_composite(circ(item["slug"],dia),(int(x0),int(y)))
        d.ellipse((x0-4,y-4,x0+dia+4,y+dia+4),outline=TL,width=5)
        tx=x0+dia+36; cy=y+dia/2
        d.text((tx,cy-72),item["autor"],font=nf,fill=TX)
        d.text((tx,cy-12),item["area"],font=af,fill=SUB)
        d.text((tx,cy+30),item["ig"],font=igf,fill=TL)
    else:
        y+=gap2
        lg=Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"logo","wm_branco.png")).convert("RGBA"); lw=300; lg=lg.resize((lw,int(lg.height*lw/lg.width)),Image.LANCZOS)
        im.alpha_composite(lg,((W-lw)//2,int(y)))
        f=F(30,"rg"); ty=y+lg.height+18
        for t in ("Pessoas que","fortalecem pessoas."):
            d.text(((W-d.textlength(t,font=f))/2,ty),t,font=f,fill=SUB); ty+=40
    im.convert("RGB").save(out)
if __name__=="__main__":
    items=json.load(open(sys.argv[1])); od=sys.argv[2]; os.makedirs(od,exist_ok=True)
    for i,it in enumerate(items,1): card(it,f"{od}/frase{i:02d}.png")

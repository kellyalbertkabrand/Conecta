import json,re,subprocess
exec(open('roteiro3.py').read())
T=json.load(open('transcricao.json'));T.update(json.load(open('transcricao2.json')))
exec(open('chunks_manual.py').read())
CURTAS=set('a o as os de da do das dos que com e em pra pro no na nos nas um uma por para ao à se me é ele ela eu'.split())
def chunks(words):
    out=[];cur=[]
    for w in words:
        cur.append(w)
        if len(cur)==4 or re.search(r'[,.:!?]$',w):
            carry=[]
            while len(cur)>1 and cur[-1].lower().strip(',.:!?') in CURTAS and not re.search(r'[,.:!?]$',cur[-1]):
                carry.insert(0,cur.pop())
            out.append(cur);cur=carry
    if cur: out.append(cur)
    return out
caps=[];offs=[];t0=0
for i,(n,s,e,tag,ph) in enumerate(R):
    offs.append(t0);L=[]
    if n=='FOTO':
        caps.append({'caps':[],'claro':False,'lum':-1});t0+=e-s;continue
    ww=[w for seg in T[n] for w in seg['w']]
    for j,(ts,txt) in enumerate(ph):
        nxt=ph[j+1][0] if j+1<len(ph) else e
        win=[w for w in ww if ts-0.15<=w[0]<nxt-0.05] or [[ts]]
        pw=txt.split();k=0
        if txt=='#':
            continue
        assert ' '.join(M[txt])==txt,txt
        for c in [x.split() for x in M[txt]]:
            idx=min(len(win)-1,round(k*len(win)/len(pw)))
            L.append([max(0,max(win[idx][0],ts)-s),' '.join(c)]);k+=len(c)
    for j in range(len(L)): L[j].append(L[j+1][0] if j+1<len(L) else e-s)
    # brilho do rodapé
    img=subprocess.run(['ffmpeg','-v','error','-ss',str((s+e)/2),'-i',F[n],'-frames:v','1','-vf','scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,crop=720:250:180:1170,format=gray,scale=1:1','-f','rawvideo','-'],capture_output=True).stdout
    caps.append({'caps':L,'claro':img[0]>90 if img else True,'lum':img[0] if img else -1})
    t0+=e-s
TT=[{'linhas':l,'t':offs[i]+dl,'dur':du,'pos':p} for i,dl,du,l,p in TIT]
json.dump(TT,open('build/titulos3.json','w'),ensure_ascii=False)
json.dump({'ranges':caps,'offs':offs,'total':t0},open('build/v3.json','w'),ensure_ascii=False,indent=1)
for i,c in enumerate(caps):
    print(i,R[i][0],'lum',c['lum'],'|'.join(x[1] for x in c['caps']))

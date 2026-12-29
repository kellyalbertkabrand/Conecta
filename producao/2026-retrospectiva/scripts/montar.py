import subprocess,sys
S,F=sys.argv[1],sys.argv[2]
# inicio de cada card (s) detectado no video original; cada card = 6,0 s com fade 0,3 s de/para preto
starts={"atividades":4.5,"c01":10.5,"reuniao":16.5,"c02":29.6,"c03":50.1,"c04":61.9,"c05":84.9,"ckelly":90.9,
"c06":103.3,"c07":115.9,"cpainel":128.2,"cmercopar":134.2,"c08":140.2,"c09":151.7,"caplist":167.0,"c10":173.0,"c29":191.5}
REMOVER={"atividades","reuniao","ckelly"}   # v4: cards tirados do video
# v4: apaga o titulo "VISITAS 1:1" gravado na cena de fotos (repetia o card 02)
EXTRA={35.6:",delogo=x=740:y=78:w=440:h=104"}
order=sorted(starts.items(),key=lambda x:x[1]); TOT=212.7
LISTAS={"reuniao","cpainel","cmercopar","caplist"}
def dur(n): return 4.0 if n in LISTAS else 2.5   # v3: cards mais curtos (titulo 2,5 s; lista 4 s)
inputs=["-i",f"{F}/Retrospectiva_Conecta_2026.mp4"]; fc=[]; segs=[]; t=0.0; k=0
for i,(n,s) in enumerate(order):
    inputs+=["-loop","1","-framerate","30","-t",str(dur(n)),"-i",f"{S}/cards_v2/{n}.png"]
    if s>t+0.01:
        fc.append(f"[0:v]trim=start={t}:end={s},setpts=PTS-STARTPTS{EXTRA.get(round(t,1),'')}[o{k}]"); segs.append(f"[o{k}]"); k+=1
    if n in REMOVER: t=s+6.0; continue
    fc.append(f"[{i+1}:v]format=yuv420p,fade=t=in:st=0:d=0.3,fade=t=out:st={dur(n)-0.3}:d=0.3,setsar=1[c{i}]"); segs.append(f"[c{i}]")
    t=s+6.0
fc.append(f"[0:v]trim=start={t},setpts=PTS-STARTPTS[o{k}]"); segs.append(f"[o{k}]")
fc.append("".join(segs)+f"concat=n={len(segs)}:v=1:a=0,format=yuv420p[v]")
open(f"{S}/fc.txt","w").write(";\n".join(fc))
cmd=["ffmpeg","-v","error","-y",*inputs,"-filter_complex_script",f"{S}/fc.txt","-map","[v]","-r","30","-c:v","libx264","-preset","medium","-crf","18","-movflags","+faststart",f"{S}/Retrospectiva_Conecta_2026_v4.mp4"]
subprocess.run(cmd,check=True); print("render ok")

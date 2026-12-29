# Monta a Retrospectiva Conecta 2026 a partir do video v1 (SistemaKA) + cards novos.
# uso: python3 montar.py <pasta com cards_v2/ e ceo_extra.mp4> <pasta com Retrospectiva_Conecta_2026.mp4> <saida.mp4>
import subprocess,sys
S,F,OUT=sys.argv[1],sys.argv[2],sys.argv[3]
# inicio de cada card (s) no video v1; no v1 cada card ocupa 6,0 s (fade 0,3 s de/para preto)
starts={"atividades":4.5,"c01":10.5,"reuniao":16.5,"c02":29.6,"c03":50.1,"c04":61.9,"c05":84.9,"ckelly":90.9,
"c06":103.3,"c07":115.9,"cpainel":128.2,"cmercopar":134.2,"c08":140.2,"c09":151.7,"caplist":167.0,"c10":173.0,"c29":191.5,
"rap":204.0,"conf":204.0001}   # v6: rap entra antes da frase final (204,0 s no v1); nao ocupa tempo do v1
REMOVER={"atividades","reuniao","ckelly"}            # v4: cards tirados
LISTAS={"cpainel","cmercopar","caplist"}
def dur(n): return 4.0 if n in LISTAS else 2.5       # v3: titulo 2,5 s; lista 4 s
EXTRA={36.2:",delogo=x=740:y=78:w=440:h=104",                       # v4: apaga "VISITAS 1:1" gravado na cena
       122.5:",delogo=x=590:y=78:w=740:h=104:enable='lt(t,1.9)'"}  # v5: apaga "EVENTOS EXTERNOS" gravado (fica so o card 07)
SPAN={"rap":0.0,"conf":0.0,"c02":6.6,"c04":6.5,"c07":6.6,"c09":6.5,"c29":6.5}  # v9: pula a transicao do card antigo para a cena  # v8: c07 do v1 funde com o mosaico ate 122,5 s                                     # tempo que o card ocupava no v1 (padrao 6,0 s)
DEPOIS={"rap":f"{S}/rap_extra.mp4","conf":f"{S}/conf_extra.mp4"}  # v7: confraternizacao e o ultimo evento                  # v6: cenas do Rap do Conecta, depois do card
INSERIR={"c09":f"{S}/ceo_extra.mp4",
         "c03":f"{S}/um_extra.mp4",      # v9: fotos da clinica no fim das Visitas 1:1
         "c05":f"{S}/livro_extra.mp4"}   # v9: 2 fotos no fim do Pitch do Livro                 # v5: CEO de Si Mesmo (corrida, Sunset Wellness, academia), entra antes do card 09
inputs=["-i",f"{F}/Retrospectiva_Conecta_2026.mp4"]; nin=1
def add(*a):
    global nin; inputs.extend(a); nin+=1; return nin-1
fc=[]; segs=[]; t=0.0
for n,s in sorted(starts.items(),key=lambda x:x[1]):
    if s>t+0.01:
        lab=f"o{len(segs)}"; fc.append(f"[0:v]trim=start={t}:end={s},setpts=PTS-STARTPTS{EXTRA.get(round(t,1),'')}[{lab}]"); segs.append(lab)
    t=s+SPAN.get(n,6.0)
    if n in INSERIR:
        i=add("-i",INSERIR[n]); lab=f"x{len(segs)}"; fc.append(f"[{i}:v]fps=30,format=yuv420p,setsar=1,setpts=PTS-STARTPTS[{lab}]"); segs.append(lab)
    if n in REMOVER: continue
    i=add("-loop","1","-framerate","30","-t",str(dur(n)),"-i",f"{S}/cards_v2/{n}.png")
    lab=f"c{len(segs)}"; fc.append(f"[{i}:v]format=yuv420p,fade=t=in:st=0:d=0.3,fade=t=out:st={dur(n)-0.3}:d=0.3,setsar=1[{lab}]"); segs.append(lab)
    if n in DEPOIS:
        i=add("-i",DEPOIS[n]); lab=f"x{len(segs)}"; fc.append(f"[{i}:v]fps=30,format=yuv420p,setsar=1,setpts=PTS-STARTPTS[{lab}]"); segs.append(lab)
lab=f"o{len(segs)}"; fc.append(f"[0:v]trim=start={t},setpts=PTS-STARTPTS[{lab}]"); segs.append(lab)
fc.append("".join(f"[{x}]" for x in segs)+f"concat=n={len(segs)}:v=1:a=0,format=yuv420p[v]")
open(f"{S}/fc.txt","w").write(";\n".join(fc))
subprocess.run(["ffmpeg","-v","error","-y",*inputs,"-filter_complex_script",f"{S}/fc.txt","-map","[v]","-r","30",
 "-c:v","libx264","-preset","medium","-crf","18","-movflags","+faststart",OUT],check=True); print("render ok")

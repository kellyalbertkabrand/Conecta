# Passo final: inclui "Que venha 2027!" abaixo do logo na ultima cena e segura a cena 1,5 s a mais.
# uso: python3 finalizar.py <pasta fonts Sora> <video montado> <saida.mp4>
import subprocess,sys,json
from PIL import Image,ImageDraw,ImageFont
FD,IN,OUT=sys.argv[1:4]; W,H=1920,1080; WHITE=(245,247,250)
im=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
fl=ImageFont.truetype(f"{FD}/Sora-Light.ttf",56); fb=ImageFont.truetype(f"{FD}/Sora-ExtraBold.ttf",56)
parts=[("Que venha ",fl),("2027",fb),("!",fl)]; ws=[d.textlength(t,font=f) for t,f in parts]; x=W/2-sum(ws)/2
for (t,f),w in zip(parts,ws): d.text((x,905),t,font=f,fill=WHITE,anchor="ls"); x+=w
txt=IN.rsplit("/",1)[0]+"/que_venha_2027.png"; im.save(txt)
dur=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",IN],capture_output=True,text=True).stdout)
st=dur-4.5+1.8; EXTRA=1.5   # entra depois do "2026" da animacao final
subprocess.run(["ffmpeg","-v","error","-y","-i",IN,"-loop","1","-i",txt,"-filter_complex",
 f"[0:v]tpad=stop_mode=clone:stop_duration={EXTRA}[b];[1:v]format=rgba,fade=t=in:st={st}:d=0.8:alpha=1[t];[b][t]overlay=0:0:shortest=1,format=yuv420p[v]",
 "-map","[v]","-r","30","-c:v","libx264","-preset","medium","-crf","18","-movflags","+faststart",OUT],check=True)
print("ok",dur+EXTRA)

import json,subprocess,os
exec(open('roteiro.py').read())
tags=[]; [tags.append(r[3]) for r in R if r[3] and r[3] not in tags]
k=0; parts=[]
for i,(n,s,e,tag,caps) in enumerate(R):
    d=e-s; ins=['-ss',f'{s}','-t',f'{d}','-i',F[n]]; fc=['[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1[v0]']; last='v0'; idx=1
    if tag:
        ins+=['-i',f'build/tag_{tags.index(tag)}.png']; fc.append(f'[{last}][{idx}:v]overlay=0:0[v{idx}]'); last=f'v{idx}'; idx+=1
    for j,(ts,txt) in enumerate(caps):
        a=max(0,ts-s); b=(caps[j+1][0]-s) if j+1<len(caps) else d
        ins+=['-i',f'build/cap_{k}.png']; k+=1
        fc.append(f"[{last}][{idx}:v]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'[v{idx}]"); last=f'v{idx}'; idx+=1
    fc.append(f'[0:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.06,afade=t=out:st={d-0.08:.2f}:d=0.08[a]')
    out=f'build/p{i:02d}.mp4'; parts.append(out)
    subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map',f'[{last}]','-map','[a]','-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',f'{d}',out],check=True)
# cartão final 3,5 s com silêncio
subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-t','3.5','-i','build/end.png','-f','lavfi','-t','3.5','-i','anullsrc=r=48000:cl=stereo','-vf','fps=30,format=yuv420p,fade=t=in:d=0.4','-c:v','libx264','-crf','19','-c:a','aac','-shortest','build/p99.mp4'],check=True)
parts.append('build/p99.mp4')
open('build/lista.txt','w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','build/lista.txt','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','build/final.mp4'],check=True)
print('ok')

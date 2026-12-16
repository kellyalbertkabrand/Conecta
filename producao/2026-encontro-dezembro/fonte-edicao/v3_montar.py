import json,subprocess,os,shutil
exec(open('roteiro3.py').read())
V=json.load(open('build/v3.json'));TT=json.load(open('build/titulos3.json'))
run=lambda a:subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
# 1) títulos em vídeo com alfa
for ti,t in enumerate(TT):
    d=f'build/t3_{ti}';m=json.load(open(d+'/meta.json'));seq=d+'/seq';shutil.rmtree(seq,ignore_errors=True);os.makedirs(seq)
    fr=[f'f{i:03d}.png' for i in range(15)]+[f"f{m['hold']:03d}.png"]*(m['total']-24)+[f'f{i:03d}.png' for i in range(m['hold']+1,m['hold']+10)]
    for i,f in enumerate(fr): os.link(f'{d}/{f}',f'{seq}/{i:04d}.png')
    run(['-framerate','30','-i',f'{seq}/%04d.png','-c:v','qtrle','-pix_fmt','argb',f'build/t3_{ti}.mov'])
# 2) trechos com legendas
k=0;parts=[]
for i,(n,s,e,tag,ph) in enumerate(R):
    d=e-s;r=V['ranges'][i]
    if n=='FOTO':
        out=f'build/w{i:02d}.mp4';parts.append(out)
        run(['-loop','1','-framerate','30','-t',f'{d}','-i',F[n],'-f','lavfi','-t',f'{d}','-i','anullsrc=r=48000:cl=stereo','-filter_complex',f"[0:v]scale=1188:2112:force_original_aspect_ratio=increase,crop=1188:2112,zoompan=z='1+0.06*on/{int(d*30)}':x='iw/2-(iw/zoom/2)':y='ih*0.42-(ih/zoom*0.42)':d=1:s=1080x1920:fps=30,fade=t=in:d=0.4,format=yuv420p,setsar=1[v]",'-map','[v]','-map','1:a','-c:v','libx264','-preset','fast','-crf','18','-c:a','aac','-b:a','192k','-t',f'{d}',out])
        continue
    ins=['-ss',f'{s}','-t',f'{d}','-i',F[n]];fc=['[0:v]scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1[v0]'];last='v0';idx=1
    if r['claro'] and r['caps']:
        ins+=['-i','build/v2_grad.png'];fc.append(f'[{last}][{idx}:v]overlay=0:0[v{idx}]');last=f'v{idx}';idx+=1
    for a,txt,b in r['caps']:
        ins+=['-i',f'build/v3_cap_{k}.png'];k+=1
        fc.append(f"[{last}][{idx}:v]overlay=0:0:enable='between(t,{a:.2f},{b-0.02:.2f})'[v{idx}]");last=f'v{idx}';idx+=1
    fc.append(f'[0:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.06,afade=t=out:st={d-0.08:.2f}:d=0.08[a]')
    out=f'build/w{i:02d}.mp4';parts.append(out)
    run([*ins,'-filter_complex',';'.join(fc),'-map',f'[{last}]','-map','[a]','-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',f'{d}',out])
open('build/l4.txt','w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts))
run(['-f','concat','-safe','0','-i','build/l4.txt','-c','copy','build/corpo3.mp4'])
# 3) títulos por cima
ins=['-i','build/corpo3.mp4'];fc=[];last='0:v'
for ti,t in enumerate(TT):
    ins+=['-itsoffset',f"{t['t']:.2f}",'-i',f'build/t3_{ti}.mov']
    fc.append(f'[{last}][{ti+1}:v]overlay=0:0:eof_action=pass[t{ti}]');last=f't{ti}'
run([*ins,'-filter_complex',';'.join(fc),'-map',f'[{last}]','-map','0:a','-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-c:a','copy','build/corpo3_t.mp4'])
# 4) cartão final + loudness
run(['-loop','1','-t','3.5','-i','build/end.png','-f','lavfi','-t','3.5','-i','anullsrc=r=48000:cl=stereo','-vf','fps=30,format=yuv420p,fade=t=in:d=0.4','-c:v','libx264','-crf','19','-c:a','aac','-shortest','build/q99.mp4'])
open('build/l5.txt','w').write(f"file '{os.path.abspath('build/corpo3_t.mp4')}'\nfile '{os.path.abspath('build/q99.mp4')}'\n")
run(['-f','concat','-safe','0','-i','build/l5.txt','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-c:v','libx264','-preset','medium','-crf','23','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','build/final_v3.mp4'])
print('ok')

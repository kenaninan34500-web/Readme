import sys,subprocess,os
from tl import *
k,n=int(sys.argv[1]),int(sys.argv[2]); TL=build(); F=int(TL[3]*FPS); a,b=F*k//n,F*(k+1)//n; o=f'part{k}.tmp.mp4'
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','medium','-tune','animation','-crf','25','-pix_fmt','yuv420p','-threads','1',o],stdin=subprocess.PIPE)
s,c=surf(W,H)
for i in range(a,b): frame(c,i/FPS,TL); s.flush(); p.stdin.write(s.get_data())
p.stdin.close(); p.wait()==0 and os.rename(o,f'part{k}.mp4'); print('ok',k,b-a)

"""python remonter.py reserve.mp4 sortie.mp4 : remonte « Mensonge ou vérité » en ping-pong A/B (choix B à 0:13,6).
Une ligne = (image de début, image de fin, avance du son en s, lettre). Pastille A/B et tintement à chaque changement."""
import sys,subprocess,os,tempfile,numpy as np,soundfile as sf
from PIL import Image,ImageDraw,ImageFont
SRC,OUT=sys.argv[1:3];SR=48000;FPS=30;d=tempfile.mkdtemp()
P=[(0,146,0,''),(226,489,.08,''),(859,1106,.283,'B'),(489,626,.1,'A'),(1106,1270,.05,'B'),(626,858,.12,'A'),(1270,2027,.13,'B')]
subprocess.run(['ffmpeg','-v','error','-y','-i',SRC,'-ar',str(SR),'-ac','2',d+'/s.wav'],check=True);x=sf.read(d+'/s.wav')[0]
N=sum(b-a for a,b,_,_ in P);o=np.zeros((int(N/FPS*SR)+SR,2));t=0;J=[]
def ding(f):
    u=np.arange(int(.6*SR))/SR;return (np.sin(2*np.pi*f*u)+.4*np.sin(2*np.pi*f*2.76*u)*np.exp(-u*8))*np.exp(-u*7)*.16
for a,b,l,c in P:
    i=max(0,int((a/FPS-l)*SR));s=x[i:int(b/FPS*SR)].copy();n=int(.02*SR);
    if a:s[:n]*=np.linspace(0,1,n)[:,None]
    m=int(.07*SR);s[-m:]*=np.linspace(1,0,m)[:,None];k=int((t/FPS-l)*SR) if a else 0;s=s[:len(o)-k];o[k:k+len(s)]+=s
    if c:J.append((t,c));g=ding(1318 if c=='A' else 988);k=int(t/FPS*SR);o[k:k+len(g)]+=g[:,None]
    print(c or '-',round(t/FPS,2));t+=b-a
o=o[:int(N/FPS*SR)];sf.write(d+'/o.wav',o,SR,subtype='FLOAT')
F=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf',230);F.set_variation_by_axes([900])
def badge(c):
    im=Image.new('RGBA',(360,360));D=ImageDraw.Draw(im);D.ellipse((10,10,350,350),fill=(20,20,20,255));D.ellipse((28,28,332,332),fill=(255,225,40,255) if c=='A' else (110,240,170,255));D.text((180,176),c,font=F,fill=(20,20,20,255),anchor='mm');return im
B={c:badge(c) for c in 'AB'};L=19
r=subprocess.Popen(['ffmpeg','-v','error','-i',SRC,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE);fr={};W,H=1080,1920
w=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i',d+'/o.wav','-af','loudnorm=I=-12:TP=-1.6:LRA=11:linear=false,aresample=48000,alimiter=limit=0.84:level=false' if len(sys.argv)<4 else sys.argv[3],'-c:v','libx264','-crf','17','-preset','medium','-maxrate','9M','-bufsize','18M','-pix_fmt','yuv420p','-colorspace','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
# les morceaux ne sont pas dans l'ordre : on garde les images en JPEG le temps de les replacer
import io
for i in range(P[-1][1]):
    b=r.stdout.read(W*H*3)
    if len(b)<W*H*3:break
    q=io.BytesIO();Image.frombytes('RGB',(W,H),b).save(q,'JPEG',quality=97,subsampling=0);fr[i]=q.getvalue()
n=0
for a,b,_,c in P:
    for i in range(a,b):
        im=Image.open(io.BytesIO(fr[min(i,len(fr)-1)])).convert('RGB');k=i-a
        if c and k<L:
            z=min(1,.45+k*.2) if k<4 else 1.08 if k<6 else 1 if k<13 else max(.15,1-(k-12)*.14);cy=270 if k<13 else 270-(k-12)*17;g=B[c].resize((int(360*z),)*2);im.paste(g,(540-g.width//2,int(cy)-g.height//2),g)
        w.stdin.write(im.tobytes());n+=1
w.stdin.close();w.wait();print('images',n,round(n/FPS,2),'s')

# python3 teinte.py : tee-shirt jaune pour le heros (Male_Adult_09), dans ~/rb/av
from PIL import Image;import numpy as np,os,shutil
f=os.path.expanduser('~/rb/av/Male_Adult_09/body_color.png');o=f+'.orig'
if not os.path.exists(o):shutil.copy(f,o)
im=np.asarray(Image.open(o).convert('RGB')).astype(float)/255;h,w,_=im.shape;y,x=np.mgrid[0:h,0:w];x=x/w;y=y/h;l=im.mean(2)
m=((x>.322)&(x<.68)&(y<.84))|((y>.435)&(y<.585)&((x<.30)|(x>.70))&(l<.3))
lg=(x>.44)&(x<.60)&(y>.53)&(y<.68);l[lg]=np.median(l[m]) # efface le dessin du tee-shirt
k=np.clip(.62+.38*l/np.median(l[m]),0,1.25)[...,None]*np.array((1,.74,.06));im[m]=np.clip(k[m],0,1);Image.fromarray((im*255).astype('u1')).save(f)

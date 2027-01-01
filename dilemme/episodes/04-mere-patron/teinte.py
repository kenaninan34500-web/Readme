# python3 teinte.py : change la couleur du pull du heros (turquoise) et du gilet de la mere (framboise) dans ~/rb/av
from PIL import Image;import numpy as np,os,shutil
def t(a,c,zone):
    f=os.path.expanduser(f'~/rb/av/{a}/body_color.png');o=f+'.orig'
    if not os.path.exists(o):shutil.copy(f,o)
    im=np.asarray(Image.open(o).convert('RGB')).astype(float)/255;l=im.mean(2);s=(im.max(2)-im.min(2))/(im.max(2)+1e-6);h,w=l.shape;y,x=np.mgrid[0:h,0:w]/h
    m=zone(x,y,l,s);k=np.clip(l/np.median(l[m]),0,1.6)[...,None]*np.array(c)
    im[m]=np.clip(k[m],0,1);Image.fromarray((im*255).astype('u1')).save(f)
t('Male_Adult_02',(.10,.52,.56),lambda x,y,l,s:(l>.3)&(s<.42)&(((y<.82)&(y>.43))|((x>.3)&(x<.7)&(y<.84)))&~((abs(x-.5)<.045)&(abs(y-.46)<.05)&(l<.45)))
t('Female_Adult_14',(.70,.13,.24),lambda x,y,l,s:(l>.2)&(s<.34)&~((y<.27)&((x<.27)|(x>.73)))&~((y>.54)&((x<.28)|(x>.72))))

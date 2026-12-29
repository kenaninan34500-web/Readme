# planche.py [t1 t2 ...] : images de controle (2 par scene par defaut) -> planche0.png, planche1.png...
import sys
from tl import *
TL=build(); P=[float(x) for x in sys.argv[1:]] or [(s+(e-s)*q) for s,e,fn,L in TL[2] for q in((.88,) if fn is card else (.45,.93))]
print('duree',round(TL[3],1),'s,',len(P),'images')
for pg in range(0,len(P),20):
    s,c=surf(480*4,270*5)
    for j,T in enumerate(P[pg:pg+20]):
        f,k=surf(W,H); frame(k,T,TL); c.save(); c.translate(480*(j%4),270*(j//4)); c.scale(.25,.25); c.set_source_surface(f); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); c.restore()
    s.write_to_png(f'planche{pg//20}.png')

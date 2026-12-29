# Modele de miniature 1280x720 : a copier dans l'episode et a redessiner. 4 mots maximum, un objet fort, un personnage.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../moteur'))
from lib import *
s,c=surf(1280,720); c.scale(2/3,2/3); bg(c,'ink'); put(c,rosette(520,RED,'r',8,8),640,520,1.1); bank(c,640,960,1.12,1); man(c,1500,1500,1180,la=(8,6),ra=(-5,-4)); case(c,1560,1010,2.3)
c.save(); c.translate(640,250); c.rotate(-.05); box(c,-560,-150,1120,235,RED,1,12); txt(c,'VENDUE 1 £',0,40,215,O,PAPER,maxw=1040); c.restore(); s.write_to_png('miniature.png')

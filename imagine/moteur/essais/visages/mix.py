# son de l'essai : replique de Gaspard prise dans la video « cinq minutes » (18,4 a 23,0 s), plus des bruitages du depot.
import sys,os
ici=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ici+'/../..')
from son import *;from bruitages import son as cc0
import mixage as X
D,OUT=sys.argv[1:];m=Mix(5)
m.dire(lire(ici+'/../../../../videos/imagine_cinq_minutes.mp4',18.4,4.55),0)
m.add(cc0('oiseaux_1'),0,-15,.4,d=4.9);m.add(X.whoosh(),1.25,-4);m.add(X.pop(),1.6,-5);m.add(X.impact(),2.42,-4);m.add(X.whoosh(),3.05,-5);m.add(X.whoosh(),3.85,-4);m.add(X.boom(.9),3.9,-4)
m.finir(OUT)

# son de l'essai : voix d'exemple deja validee (Gaspard) et bruitages du depot. Le texte dit n'est pas celui des sous-titres : c'est voulu, on teste seulement la chaine.
import sys,os
ici=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ici+'/../..')
from son import *;from bruitages import son as cc0,eau
import mixage as X
D,OUT=sys.argv[1:];m=Mix(5)
m.dire(lire(D+'/exemple_valide.mp3',d=4.8),.1)
m.add(cc0('oiseaux_1'),0,-15,.4,d=4.9);m.add(X.pop(),.12,-4);m.add(eau(),.6,-7,.3);m.add(X.bulle(500),1.3,-6,-.3);m.add(X.bulle(720),1.7,-6,.3);m.add(eau(),2.0,-8,-.3)
m.add(X.whoosh(),2.5,-3);m.add(X.boom(1.2),2.6,-3);m.add(X.bulle(640),3.2,-6);m.add(X.whoosh(),3.7,-3);m.add(X.impact(),3.8,-3);m.add(X.bulle(560),4.4,-6)
m.finir(OUT)

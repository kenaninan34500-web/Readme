from lib import *
R=random.Random(5); pi=math.pi
USA=[(-89.5,29.8),(-91.2,31),(-90.9,35),(-89.3,37),(-91.4,40.5),(-90.6,42.5),(-93,45),(-95.2,47.2),(-95.2,49),(-112,49),(-111,45),(-107,42),(-106,39),(-102,38),(-100,37),(-100,34.5),(-94.5,33.5),(-94,30),(-91.5,29.6)]
WORLD=lambda dark=True:Map(62,30,11.2,{'United Kingdom':GOLD if dark else GRN,'Singapore':RED},dark)
LON,SIN,JAK,KL,FRA=(-.1,51.5),(103.8,1.35),(106.8,-6.2),(101.7,3.1),(8.6,50.1)
def push(c,t,d,k=.045): z=1+k*t/d; c.translate(W/2,H/2); c.scale(z,z); c.translate(-W/2,-H/2)
def city(c,t,y=830):
    r=random.Random(9)
    for i in range(26):
        w=r.randint(60,120); h=r.randint(140,520); x=i*76-20; box(c,x,y-h,w,h,(.05,.14,.125),1,0,GRN,2)
        for a in range(int(w/20)-1):
            for b in range(int(h/30)-1):
                if r.random()<.42: box(c,x+12+a*20,y-h+14+b*30,9,14,GOLD,.45+.4*(math.sin(t*1.3+a*3+b*7+i)>-.6))
def crowd(c,t,y,h,n,jac=('stripe','gold','grey'),up=True):
    r=random.Random(2)
    for i in range(n):
        x=(i+.5)*W/n+r.randint(-30,30); q=t*(5+r.random()*3)+i*1.7; a=150+22*math.sin(q) if up else 10
        man(c,x,y+r.randint(-14,14),h*(.92+.16*r.random()),jac[i%len(jac)],(-a,-a-12*math.sin(q)),(a+10*math.cos(q),a) if i%2 else (12,30),flip=1 if i%2 else -1,hair=R.choice([(.2,.13,.09)]) if i%3 else (.45,.3,.15))
def s_fuite(c,t,d,L):
    bg(c,'ink'); push(c,t,d); circ(c,1480,230,74,PAPER,.9); city(c,t); box(c,0,830,W,300,(.03,.085,.075)); ground(c,830,1)
    x=lerp(420,1250,t/d); man(c,x,1000,520,walk=t*5.2,la=(8,6),ra=(-4,0),lean=3); case(c,x+42,800,1.25)
    stamp(c,'SINGAPOUR · 23 FÉVRIER 1995',560,150,46,t-.4,PAPER,0)
def s_cal(c,t,d,L):
    bg(c); push(c,t,d)
    for i,(n,s,t0) in enumerate([('23','LA FUITE',.1),('25','SES 28 ANS',1.9),('26','LA FIN',4.2)]):
        f=back(seg(t,t0,.4)); x=480+i*480
        if t<t0: continue
        c.save(); c.translate(x,540); c.scale(f,f); box(c,-180+10,-230+12,360,460,(0,0,0),.2); box(c,-180,-230,360,460,WHITE,1,0,INK,4); box(c,-180,-230,360,100,RED if i==2 else INK); txt(c,'FÉVRIER 1995',0,-165,42,O,PAPER); txt(c,n,0,95,230,B,RED if i==2 else INK); txt(c,s,0,185,44,O,INK); c.restore()
def s_banque(c,t,d,L):
    bg(c); push(c,t,d,.07); ground(c,900); k=seg(t,d-3.0,1.6); sh=6*math.sin(t*50)*(1-k)*(k>0); bank(c,W/2+sh,900,1.05,k)
    if t>d-3: man(c,1640,960,300,flip=-1)
def s_dossier(c,t,d,L):
    bg(c,'ink'); put(c,rosette(420,GRN,'g'),1330,540,1,t*.05); push(c,t,d); man(c,560,1130,940,la=(5,4),ra=(-5,-4)); y=lerp(-400,560,back(seg(t,d-3.2,.5))); folder(c,1330,y,720,500,'COMPTE 88888',.05); stamp(c,'ALERTE IGNORÉE',1350,690,84,t-(d-1.9))
def s_1762(c,t,d,L):
    bg(c); push(c,t,d); put(c,rosette(380,LINE,'l'),1330,470,1,t*.04); txt(c,'1762',1330,540,230,B,INK,a=seg(t,.3,.5)); txt(c,'Londres, les frères Baring',1330,630,48,I,INK,a=seg(t,.9,.5))
    for j in range(4): line(c,[(x,850+j*48+10*math.sin(x*.012+t*1.5+j)) for x in range(0,W+20,20)],LINE,4-j*.6)
    x=300+t*24; y=846+7*math.sin(t*1.4); c.save(); c.translate(x,y); c.rotate(.02*math.sin(t*1.4)); c.scale(1.25,1.25)
    poly(c,[(-190,-60),(200,-70),(150,10),(-150,10)],(.36,.23,.14)); [line(c,[(q,-62),(q,-380)],INK,8) for q in(-100,10,110)]
    for q in(-100,10,110):
        for a,b,w in((-370,-250,46),(-240,-90,62)): c.new_path(); c.move_to(q-w,a); c.line_to(q+w,a); c.curve_to(q+w+18,(a+b)/2,q+w+14,b,q+w+6,b); c.line_to(q-w+6,b); c.curve_to(q-w+14,(a+b)/2,q-w+8,a,q-w,a); col(c,WHITE); c.fill_preserve(); col(c,INK); c.set_line_width(3); c.stroke()
    c.restore()
def s_louis(c,t,d,L):
    def ex(c,m): c.new_path(); [c.line_to(*m(*q)) for q in USA]; c.close_path(); col(c,GOLD,.9); c.fill_preserve(); c.save(); c.clip(); hatch(c,300,100,1300,900,INK,9,1.2,.4); c.restore()
    m=Map(-88,39.5,26,{'United States of America':WHITE},False); m.draw(c); f=eo(seg(t,1.0,1.4)); s=sprite('louis',W,H,lambda q:ex(q,m)); p=m(-101,41); c.save(); circ(c,p[0],p[1],0,INK); c.new_path(); c.arc(p[0],p[1],640*f+1,0,7); c.clip(); c.set_source_surface(s); c.paint(); c.restore()
    txt(c,'LOUISIANE',p[0],p[1]+10,64,O,INK,a=seg(t,1.8,.5)); txt(c,'1803',W-240,230,130,B,INK); 
    for i in range(7): coin(c,1350+i*72,900-abs(60*math.sin(t*3-i*.6)),42,'£')
def s_six(c,t,d,L):
    bg(c); push(c,t,d); txt(c,'Les grandes puissances vers 1815',W/2,170,58,I,INK)
    for i,n in enumerate(['Angleterre','Russie','Autriche','Prusse','France','BARINGS']):
        q=back(seg(t,.2+i*.28,.4)); h=(400 if i<5 else 500)*q; x=330+i*252; k=RED if i==5 else INK2; box(c,x-95,900-h,190,h,k,1,0,INK,3); txt(c,str(i+1),x,900-h+110,90,B,PAPER,a=q); txt(c,n,x,965,38,O,k,a=q)
def s_1890(c,t,d,L):
    bg(c); push(c,t,d); ground(c,900); f=eio(seg(t,3.6,2.0)); an=-.13*eo(seg(t,.4,1.2))*(1-f)
    c.save(); c.translate(800,900); c.rotate(an); bank(c,0,0,.85); c.restore(); txt(c,'1890',1560,250,150,B,INK); txt(c,"trop de paris sur l'Argentine",1560,320,38,I,INK)
    if t>3.2: hx=lerp(1980,1330,eo(seg(t,3.2,.7))); line(c,[(800-190+900*0+430,520),(hx,700)],GOLD,12); man(c,hx+20,980,430,'ink',(-80,-70),(-70,-80),flip=1,lean=6,hair=GREY); txt(c,"Banque d'Angleterre",1500,1040,42,O,INK)
def s_reine(c,t,d,L):
    bg(c,'ink'); put(c,rosette(460,GOLD,'o'),W/2,500,1,t*.05); push(c,t,d); c.save(); c.translate(W/2,540); c.scale(1.5,1.5)
    c.new_path(); [c.line_to(*p) for p in [(-190,100),(-215,-90),(-110,10),(0,-150),(110,10),(215,-90),(190,100)]]; c.close_path(); col(c,GOLD); c.fill_preserve(); col(c,INK); c.set_line_width(5); c.stroke(); box(c,-195,92,390,46,GOLD,1,8,INK,5)
    for q,y in((-215,-98),(0,-160),(215,-98)): circ(c,q,y,17,PAPER,1,INK,4)
    for q in range(-3,4): circ(c,q*52,115,11,RED if q%2 else PAPER,1,INK,3)
    c.restore(); txt(c,'1952',W/2,930,110,B,PAPER); txt(c,'Cliente : la reine Elizabeth II',W/2,1000,48,I,GOLD)
def s_asie(c,t,d,L):
    m=WORLD(); m.draw(c); push(c,t,d); a,b=m(*LON),m(*SIN); line(c,partial(arc(a,b),eio(seg(t,3,2.2))),GOLD,6); pin(c,a,'LONDRES',GOLD,seg(t,.3,.4),0,58); 
    for i in range(3): ring(c,*b,20+((t*.7+i/3)%1)*120,RED,5,1-((t*.7+i/3)%1))
    pin(c,b,'SINGAPOUR',RED,seg(t,4.8,.4),0,70,46,tk=PAPER)
def s_platre(c,t,d,L):
    bg(c); push(c,t,d); ground(c,900); box(c,900,520,560,380,(.75,.42,.30),1,0,INK,4); poly(c,[(850,520),(1180,300),(1510,520)],INK2); box(c,1140,680,120,220,INK2,1,0,INK,4); [box(c,x,600,110,120,GOLD,.8,0,INK,4) for x in(970,1310)]
    man(c,560,960,520,'grey',(8,6),(60+14*math.sin(t*4),100),bald=True,trou=(.5,.47,.42)); man(c,340,960,330,'brown'); txt(c,'Watford, banlieue de Londres',1180,210,50,I,INK)
def s_bureau(c,t,d,L):
    bg(c); push(c,t,d); put(c,rosette(330,LINE,'l'),1500,360,1,t*.04); man(c,900,980,560,'grey',(30,75),(-30+8*math.sin(t*5),-75),sit=False); desk(c,900,980,1100,260); r=random.Random(1)
    for i in range(int(4+16*seg(t,0,d*.8))): x=[430,1300,1130][i%3]; paper(c,x+r.randint(-14,14),700-(i//3)*20,190,26,n=0,rot=r.uniform(-.05,.05))
    txt(c,"L'ARRIÈRE-BOUTIQUE",520,250,70,O,INK,tr=4); txt(c,'vérifier, enregistrer, classer',520,315,42,I,INK)
def s_voyage(c,t,d,L):
    m=WORLD(False); m.draw(c); a,j,s=m(*LON),m(*JAK),m(*SIN); plane(c,arc(a,j),eio(seg(t,.8,2.4)),INK); x=L[1] if len(L)>1 else 5; line(c,partial([j,s],seg(t,x+1,1)),RED,6); pin(c,a,'LONDRES',INK,1,0,62); pin(c,j,'JAKARTA 1990',INK,seg(t,3,.4),0,62); pin(c,s,'SINGAPOUR 1992',RED,seg(t,x+1.8,.4),-24,-30,al='r')
def s_double(c,t,d,L):
    bg(c); push(c,t,d); x2=L[1] if len(L)>1 else 6
    for i,(s,x) in enumerate([('IL PARIE',520),('IL CONTRÔLE',1400)]):
        q=back(seg(t,2.6+i*1.6,.45)); box(c,x-330,190,660,120*q,RED if i==0 else INK,1,8); txt(c,s,x,272,74,O,PAPER,a=q); man(c,x,1000,620,la=(-140-15*math.sin(t*6),-150) if i==0 else (30,80),ra=(140+15*math.sin(t*6),150) if i==0 else (-30,-80),a=q); i and desk(c,x,1010,560,250)
    line(c,[(850,250),(1070,250)],INK,8,seg(t,4.6,.3)); txt(c,'LE MÊME HOMME',W/2,620,46,O,RED,a=seg(t,5.4,.4),rot=0)
    if t>x2:
        k=eo(seg(t,x2,.5)); box(c,0,H-250*k,W,260,INK); txt(c,'un joueur qui tient lui-même la comptabilité de ses pertes',W/2,H-110*k,54,I,PAPER,a=k)
def s_8(c,t,d,L):
    bg(c,'ink'); push(c,t,d); x2=L[1] if len(L)>1 else 6
    if t<x2: crowd(c,t,1060,560,9); box(c,360,80,1200,250,(.02,.06,.05),1,10,GRN,4); [txt(c,s,420+(i%3)*390,170+(i//3)*90,46,M,GOLD if i%2 else (.95,.4,.3),'l') for i,s in enumerate(['NIKKEI','18 '+str(900+int(t*7)%99),'+0,4 %','SIMEX',str(4300+int(t*23)%90),'-0,2 %'])]
    else:
        put(c,rosette(470,RED,'r',8,8),W/2,520,1,t*.08); q=t-x2
        for i in range(5): f=seg(q,.9+i*.28,.35); txt(c,'8' if f>=1 else str(int(t*31+i*3)%10),W/2-400+i*200,640,330,M,(.98,.42,.32),a=.25+.75*f)
        txt(c,'COMPTE',W/2,300,60,OR,PAPER,tr=20)
def s_erreur(c,t,d,L):
    bg(c); push(c,t,d); x2=L[1] if len(L)>1 else 7; k=eio(seg(t,x2+1.6,1.0)); c.save(); c.translate(lerp(620,1350,k),lerp(520,760,k)); s=lerp(1,.35,k); c.scale(s,s); paper(c,0,0,700,600,'ORDRE DE BOURSE',0,-.03); txt(c,'ACHETER',0,-40,92,O,INK); seg(t,1.8,.3)>0 and line(c,partial([(-190,-70),(190,-70)],seg(t,1.8,.3)),RED,14); txt(c,'VENDRE',0,90,92,O,RED,a=seg(t,2.2,.2)); txt(c,'- 20 000 £',0,220,80,M,RED,a=seg(t,3.8,.3)); c.restore()
    drawer(c,1350,900,seg(t,x2+.8,.6)*(1-seg(t,x2+2.9,.4))); man(c,1050,1010,560,la=(8,6),ra=(-60 if k>0 else -8,-80 if k>0 else -6),flip=-1) if 0 else None
def drawer(c,x,y,o,s=1.):
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-230,-330,460,400,(.36,.23,.14),1,6,INK,5)
    for i in range(2): box(c,-205,-310+i*190,410,170,(.44,.29,.18),1,4,INK,4); circ(c,0,-225+i*190,14,GOLD,1,INK,3)
    if o>0: q=o*70; box(c,-205-q*.3,-120+q,410+q*.6,170,(.52,.35,.22),1,4,INK,5); poly(c,[(-205,-120),(205,-120),(205+q*.3,-120+q),(-205-q*.3,-120+q)],(.03,.07,.06))
    q=o*70; box(c,-120,-70+q,240,64,WHITE,1,0,INK,3); txt(c,'88888',0,-22+q,50,M,RED); c.restore()
def s_cache(c,t,d,L):
    bg(c); push(c,t,d); x2=L[1] if len(L)>1 else 6; n=1+int(9*seg(t,1.5,d-3)); drawer(c,1440,960,.8,1.15); man(c,900,1010,620,la=(-60-20*math.sin(t*4),-90),ra=(80+20*math.sin(t*4+1),95))
    for i in range(7):
        q=(t*.55+i/7)%1; g=i%2 and t>x2
        if g: p=arc((900,620),(250,330),.3,20)[int(q*20)]; coin(c,*p,36)
        else: p=arc((980,620),(1440,780),.5,20)[int(q*20)]; paper(c,*p,110,140,n=4,rot=q*2)
    a=seg(t,x2,.5); txt(c,'GAINS : annoncés à Londres',420,230,48,O,GRN,a=a,maxw=640); txt(c,'PERTES : cachées',1440,230,56,O,RED,a=seg(t,x2+2,.5))
def s_facade2(c,t,d,L):
    bg(c); push(c,t,d); x2=L[1] if len(L)>1 else 6; box(c,W/2-3,180,6,740,INK)
    txt(c,'CE QUE LONDRES VOIT',480,200,54,O,GRN); txt(c,'+10 M£',480,470,190,B,GRN,a=seg(t,1.2,.4)); [coin(c,220+i*65,640,40) for i in range(int(9*seg(t,2.6,1.6)))]; txt(c,'prime : 150 000 £',480,780,60,I,INK,a=seg(t,3.4,.4)); txt(c,'LA RÉALITÉ',1440,200,54,O,RED,a=seg(t,x2,.4)); txt(c,'-2 M£',1440,470,190,B,RED,a=seg(t,x2+1.6,.4)); t>x2+.4 and drawer(c,1440,900,.5*seg(t,x2+.4,.5),.8)
def s_barres(c,t,d,L):
    bg(c); push(c,t,d); line(c,[(200,260),(1720,260)],INK,5)
    for i,(y,h,s,t0) in enumerate([('1992',10,'2 M£',.0),('1993',74,'+ de 20 M£',.8),('1994',660,'200 M£ +',2.9)]):
        q=eo(seg(t,t0,.9)); x=480+i*480; box(c,x-120,262,240,h*q,RED,1,0,INK,3); txt(c,y,x,225,64,O,INK); txt(c,s,x,262+h*q+(70 if i<2 else -40),50,B,RED if i<2 else PAPER,a=seg(q,.5,.5))
def s_chateau(c,t,d,L):
    bg(c); push(c,t,d); n=int(1+20*seg(t,.2,d-1)); k=0; w=.012*seg(t,2,d)*math.sin(t*7)*4
    for r in range(6):
        for i in range(6-r):
            k+=1
            if k>n: break
            x=1200+(i-(5-r)/2)*150+w*r*30; y=900-r*132; [line(c,[(x-52,y),(x,y-122)],WHITE,16),line(c,[(x+52,y),(x,y-122)],WHITE,16),line(c,[(x-52,y),(x,y-122)],INK,3),line(c,[(x+52,y),(x,y-122)],RED,4)]
    ground(c,906); man(c,470,1000,640,la=(-8,-4),ra=(70+10*math.sin(t*5),100)); txt(c,'faux rapports, fausses opérations',1200,1000,50,I,INK)
def s_genie(c,t,d,L):
    bg(c); push(c,t,d); ground(c,960); a=14*math.sin(t*16)
    for i in range(6): x=230+i*150; man(c,x,1010,470,'ink',(35+a*.4,120+a),(-35-a*.4,-120-a),hair=GREY,bald=i%3==1)
    c.save(); c.translate(1480,520); c.scale(1.2,1.2); rr(c,-280,-250,560,440,20); col(c,(.03,.08,.07)); c.fill_preserve(); col(c,GOLD); c.set_line_width(12); c.stroke(); rr(c,-280,-250,560,440,20); c.clip(); circ(c,0,20,200,GRN,.5); man(c,0,330,470,la=(-130,-160),ra=(130,160)); c.restore(); txt(c,'« un génie »',1480,860,76,I,INK)
def s_audit(c,t,d,L):
    bg(c); push(c,t,d); x2=L[1] if len(L)>1 else 9; paper(c,1240,540,860,860,"AUDIT INTERNE · ÉTÉ 1994",0); 
    for i,s in enumerate(["Le même homme","ne doit pas parier","et vérifier ses paris."]): txt(c,s,1240,390+i*100,74,S,INK,a=seg(t,3.6+i*.9,.5))
    txt(c,'RISQUE MAJEUR',1240,760,80,O,RED,a=seg(t,7.6,.3)); [man(c,300+i*240,1040,600,'ink',(8,6),(-40,-90),hair=GREY if i else (.2,.13,.09)) for i in(0,1)]; stamp(c,'CLASSÉ SANS SUITE',1240,885,92,t-x2-3.2,INK)
def s_argent(c,t,d,L):
    m=WORLD(); m.draw(c); a,b=m(*LON),m(*SIN); p=arc(a,b); x2=L[1] if len(L)>1 else 6; line(c,p,GOLD,5,.5); n=3 if t<x2 else 12
    for i in range(n): q=p[int(((t*.33+i/n)%1)*50)]; coin(c,*q,30)
    pin(c,a,'LONDRES PAIE',GOLD,1,0,64); pin(c,b,'LEESON RÉCLAME',RED,1,0,72,tk=PAPER); 
    if t<x2: box(c,150,840,960,120,INK,.9,8,GOLD,3); txt(c,'gagner beaucoup, sans risque ?',630,920,58,I,PAPER)
def s_primes(c,t,d,L):
    bg(c); push(c,t,d); x2,x3=(L+[99,99])[1:3]
    if t<x2: man_t(c,t); txt(c,'?',W/2,470,420,B,RED,a=seg(t,.6,.5)); return
    for i,(s,k,t0) in enumerate([('BÉNÉFICE ANNONCÉ',GRN,x2+2),('PRIMES PRÉVUES',GOLD,x2+4.6)]):
        q=eo(seg(t,t0,.7)); x=600+i*640; fall=ei(seg(t,x3+2.2,.6)) if i==0 else 0; h=520*q*(1-fall); box(c,x-170,860-h,340,h,k,1,0,INK,4); txt(c,s,x,930,52,O,INK,a=q); txt(c,'102 M£',x,850-h-20,96,B,INK,a=q*(1-fall))
    stamp(c,'EN RÉALITÉ : UNE PERTE',W/2,520,100,t-x3-3.2)
def man_t(c,t):
    for i in range(6): man(c,290+i*268,880,470,'ink',(8,6),(-8,-6),hair=GREY,bald=i%2==0,lean=2*math.sin(t+i))
    box(c,120,760,1680,60,(.40,.26,.16),1,6,INK,4); box(c,220,820,1480,260,(.33,.21,.13),1,0,INK,3)
def s_faux(c,t,d,L):
    bg(c); push(c,t,d); x2,x3=(L+[99,99])[1:3]
    if t<x2: put(c,rosette(380,LINE,'l'),W/2,540,1.2,t*.04); paper(c,W/2,540,760,820,'JUSTIFICATIF DE PAIEMENT',7,-.02); stamp(c,'FAUX',W/2,600,210,t-3.6)
    else:
        q=t-x2; paper(c,560,520,640,740,'BOURSE DE SINGAPOUR',4,-.04); txt(c,'Vos positions nous inquiètent.',560,640,44,I,RED,a=seg(q,.6,.4)); man(c,1370,1130,770,'ink',(-8,-4),(-60,-130+8*math.sin(t*3)),hair=GREY)
        if t>x3: k=back(seg(t,x3+1.8,.4)); box(c,1010,165,760,130*k,INK,1,20); txt(c,'« Nous avons les moyens. »',1390,248,60,I,PAPER,a=k,maxw=700)
def nik(x): return 430+18*math.sin(x*.02)+10*math.sin(x*.053)
def s_calme(c,t,d,L):
    bg(c,'ink'); push(c,t,d); [line(c,[(200,y),(1720,y)],GRN,2,1,1,[6,12]) for y in(330,430,530,630,730,830)]; box(c,200,360,1520,150,GOLD,.16); txt(c,'NIKKEI 225',200,270,56,O,PAPER,'l'); line(c,partial([(x,nik(x)) for x in range(200,1721,8)],seg(t,.3,d-.8)),PAPER,7); txt(c,'le pari : que rien ne bouge',W/2,940,60,I,GOLD,a=seg(t,3,.5))
def s_kobe(c,t,d,L):
    m=Map(136.5,36.2,72,{'Japan':WHITE},True); p=m(135.2,34.7); sh=9*math.exp(-t*.5)*math.sin(t*47)*(t>1.5); c.save(); c.translate(sh,sh*.6); m.draw(c)
    for i in range(4): q=(t*.4+i/4)%1; t>1.5 and ring(c,*p,q*430,RED,7,1-q)
    pin(c,p,'KOBE',RED,seg(t,1.4,.3),40,170,64,tk=PAPER); c.restore(); txt(c,'17 janvier 1995',90,140,70,B,PAPER,'l'); txt(c,'plus de 6 000 morts',90,215,50,I,PAPER,'l',seg(t,5,.6))
def chute(t0): return lambda x:nik(x) if x<620 else 430+(x-620)*.34+26*math.sin(x*.03)+16*math.sin(x*.071)
def s_chute(c,t,d,L):
    bg(c,'ink'); push(c,t,d); x2=L[1] if len(L)>1 else 7; [line(c,[(200,y),(1720,y)],GRN,2,1,1,[6,12]) for y in(330,430,530,630,730,830)]; txt(c,'NIKKEI 225',200,270,56,O,PAPER,'l'); f=chute(0); P=partial([(x,f(x)) for x in range(200,1721,8)],.22+.78*seg(t,.5,d-1)); line(c,P,(.98,.42,.32),9); circ(c,*P[-1],15,PAPER)
    n=int(9*seg(t,x2+4,3.4)); [stamp(c,'ACHETER',330+(i%5)*290,900+(i//5)*90,42,t-x2-4-i*.4,GOLD,-.04) for i in range(n+1) if t>x2+4]
def s_827(c,t,d,L):
    bg(c,'ink'); x2=L[1] if len(L)>1 else 9
    if t<x2: put(c,rosette(500,RED,'r',8,8),W/2,560,1.05,t*.12); v=lerp(208,827,eio(seg(t,2,3.6))); txt(c,f'{int(v)} M£',W/2,640,270,B,(.98,.42,.32)); txt(c,'pertes cachées',W/2,760,64,I,PAPER)
    else:
        push(c,t-x2,d-x2); q=eo(seg(t,x2+1.4,.8)); w=eo(seg(t,x2+4,1)); box(c,460,900-300*q,360,300*q,GOLD,1,0,PAPER,3); box(c,1100,900-709*w,360,709*w,RED,1,0,PAPER,3); txt(c,'350 M£',640,870-300*q,84,B,PAPER,a=q); txt(c,'827 M£',1280,280,80,B,PAPER,a=seg(w,.8,.2)); txt(c,'la banque entière',640,970,48,O,PAPER); txt(c,'les pertes de Leeson',1280,970,48,O,PAPER)
def s_mot(c,t,d,L):
    x2=L[1] if len(L)>1 else 6
    if t<x2+2.6: bg(c); push(c,t,d); desk(c,W/2,1010,1500,330); t>x2 and paper(c,W/2,560,620,420,None,0,-.05); txt(c,'« Je suis désolé. »',W/2,580,72,I,INK,a=seg(t,x2,.8) if t>x2 else 0,rot=-.05); t<x2 and (man(c,1500,1040,720,'ink',(8,6),(-70,-100),flip=1),man(c,420,1040,720))
    else: m=Map(103,2.6,170,{'Malaysia':INK2,'Singapore':RED},True); m.draw(c); a,b=m(*SIN),m(*KL); plane(c,arc(a,b,.1),eio(seg(t,x2+2.8,2)),GOLD); pin(c,a,'SINGAPOUR',RED,1,30,60,46,'l',PAPER); pin(c,b,'KUALA LUMPUR',GOLD,1,0,-40,46,tk=PAPER)
def s_gouffre(c,t,d,L):
    bg(c); z=1+13*ei(seg(t,2.4,d-2.5)); c.translate(W/2,775); c.scale(z,z); c.translate(-W/2,-775); drawer(c,W/2,900,eo(seg(t,.8,1)),1.5); [man(c,x,1060,560,'gold' if x<900 else 'grey',(30,150),(-30,-150),flip=1) for x in(330,1590)]
def s_sauve(c,t,d,L):
    bg(c); push(c,t,d); man_t(c,t); txt(c,'1890',560,210,110,B,GRN,a=seg(t,3.4,.3)); txt(c,'sauvée',560,275,48,I,GRN,a=seg(t,3.4,.3)); txt(c,'1995',1360,210,110,B,RED,a=seg(t,6,.3)); txt(c,'personne ne vient',1360,275,48,I,RED,a=seg(t,6,.3))
def s_fin(c,t,d,L):
    bg(c,'ink'); ground(c,940,1); f=facade(); q=max(0,t-1.7); r=random.Random(4); s=1.05
    for a in range(12):
        for b in range(8):
            dl=(7-b)*.05+r.random()*.35; k=max(0,q-dl); w,h=1000/12,85; x=W/2-500*s+a*w*s+r.uniform(-90,90)*k; y0=940-680*s+b*h*s; y=min(y0+900*k*k,940-h*.5+r.random()*20); c.save(); c.translate(x+w*s/2,y+h*s/2); c.rotate(r.uniform(-2,2)*min(k,1)); c.scale(s,s); c.rectangle(-w/2-.6,-h/2-.6,w+1.2,h+1.2); c.clip(); c.set_source_surface(f,-a*w-w/2,-b*h-h/2); c.paint(); c.restore()
    t<1.75 and cracks(c,W/2,940,s,1); [circ(c,W/2+r.uniform(-700,700),930-r.random()*260*seg(q,0,2),r.uniform(40,130)*seg(q,.2,1),PAPER2,.16*(1-seg(q,1.5,3))) for _ in range(40)]
    txt(c,'1762 - 1995',W/2,500,170,B,PAPER,a=seg(t,3.2,.7)); txt(c,'233 ans',W/2,600,70,I,GOLD,a=seg(t,3.6,.7))
def s_livre(c,t,d,L):
    bg(c); push(c,t,d); x2=L[1] if len(L)>1 else 5; put(c,rosette(480,LINE,'l'),W/2,500,1,t*.05)
    if t<x2: k=back(seg(t,2.4,.5)); coin(c,W/2,500,260*k,'£',math.cos(t*3)); txt(c,'VENDUE : 1 £',W/2,920,110,O,RED,a=seg(t,3,.3))
    else:
        coin(c,480,560,120); txt(c,'+',800,610,170,B,INK); [coin(c,1080+(i%6)*105,820-(i//6)*95,50) for i in range(int(24*seg(t,x2+3,1.6)))]; txt(c,'540 M£ à injecter',1340,960,72,O,RED,a=seg(t,x2+3.6,.4)); txt(c,'1 £',480,760,90,B,INK)
def s_francfort(c,t,d,L):
    m=Map(55,28,13.5,{'Germany':GOLD},True); m.draw(c); p=[m(*q) for q in[(116,6),(100.5,13.7),(54.4,24.5),FRA]]; f=eio(seg(t,.4,3)); plane(c,p,f,PAPER); pin(c,p[-1],'FRANCFORT',GOLD,seg(t,3,.3),0,-44,54,tk=PAPER); stamp(c,'ARRÊTÉ · 2 MARS 1995',W/2,880,100,t-4.2)
def s_prison(c,t,d,L):
    x2=L[1] if len(L)>1 else 7; lib=eio(seg(t,d-2.2,1.6)); bg(c,'ink'); push(c,t,d); box(c,560,100,800,860,(.12,.27,.24),1,0,GRN,5); lib>0 and box(c,560,100,800,860,GOLD,.55*lib); man(c,W/2,1000,680,'grey',walk=None)
    for i in range(9): x=580+i*95-lib*880; x>-60 and x<1500 and box(c,x,90,24,880,(.45,.50,.47),1,0,INK,3)
    lib<.05 and stamp(c,'6 ANS ET DEMI',W/2,560,120,t-3.6); txt(c,'juillet 1999',1640,560,64,I,GOLD,a=lib)
def s_conf(c,t,d,L):
    bg(c,'ink'); push(c,t,d); poly(c,[(960,0),(1240,900),(680,900)],PAPER,.10); box(c,420,860,1080,60,(.40,.26,.16),1,0,INK,3); man(c,960,868,560,'ink',(-30,25),(40,110+14*math.sin(t*3))); box(c,820,640,200,226,(.33,.21,.13),1,4,INK,4); [man(c,120+i*190,1330,520,('grey','brown','ink')[i%3],hair=[(.2,.13,.09),(.5,.35,.2),GREY][i%3]) for i in range(10)]
def s_balance(c,t,d,L):
    bg(c); push(c,t,d); x2=L[1] if len(L)>1 else 7; an=-.13*eo(seg(t,1.4,1))+.15*eo(seg(t,x2+1.4,1.4)); line(c,[(W/2,300),(W/2,940)],INK,18); box(c,W/2-170,930,340,30,INK); c.save(); c.translate(W/2,300)
    for sg in(-1,1):
        x,y=sg*520*math.cos(an),sg*520*math.sin(an); line(c,[(0,0),(x,y)],INK,14); line(c,[(x,y),(x-150,y+430)],INK,4); line(c,[(x,y),(x+150,y+430)],INK,4); (man(c,x,y+430,340,la=(8,6)) if sg<0 else [man(c,x-90+i*90,y+430,310,'ink',hair=GREY,bald=i==1) for i in range(3)]); box(c,x-190,y+430,380,22,GOLD,1,8,INK,4); txt(c,'LEESON' if sg<0 else 'LA DIRECTION',x,y+510,50,O,RED if sg<0 else INK)
    c.restore(); circ(c,W/2,300,24,GOLD,1,INK,4)
def s_lecon(c,t,d,L):
    bg(c); push(c,t,d); put(c,rosette(460,LINE,'l'),W/2,480,1.1,t*.04); f=seg(t,d-2.4,.5)
    for i,s in enumerate(['Beaucoup de gains,','sans risque,','sans explication ?']): txt(c,s,W/2,330+i*140,116,B,INK,a=seg(t,2.4+i*1.3,.5)*(1-f))
    txt(c,'Posez des questions.',W/2,540,140,B,RED,a=f)
def s_end(c,t,d,L):
    x2=L[1] if len(L)>1 else 5; bg(c,'ink')
    if t<x2:
        push(c,t,d)
        for i,(s,x,k) in enumerate([('LE TRADER',520,RED),('SES PATRONS',1400,GOLD)]): man(c,x,900,620,'ink' if i else 'stripe',hair=GREY if i else (.2,.13,.09)); q=seg(t,1.6+i*.8,.4); box(c,x-260,920,520,110,k,q,10); txt(c,s,x,998,68,O,INK if i else PAPER,a=q)
        txt(c,'ou',W/2,560,120,I,PAPER)
    else: put(c,rosette(500,GOLD,'o'),W/2,470,1,t*.06); txt(c,"L'Envers du Billet",W/2,490,150,B,PAPER); txt(c,"les histoires vraies que l'argent préfère cacher",W/2,590,52,I,GOLD); k=back(seg(t,x2+2.6,.4)); box(c,W/2-230,760,460,110*k,RED,1,14); txt(c,"S'ABONNER",W/2,835,62,O,PAPER,a=k)
CH={2:('I','La banque des rois'),3:('II','Le fils du plâtrier'),4:('III','Le compte 88888'),5:('IV',"L'avertissement"),6:('V','Le séisme'),7:('VI','La fuite'),8:('VII','Le vrai coupable')}
def card(c,t,d,n):
    bg(c,'ink'); put(c,rosette(430,GOLD if n>2 else RED,('o' if n>2 else 'r2')),W/2,500,1+.05*t,t*.15)
    if n==1: txt(c,'Compte 88888',W/2,470,170,B,(.98,.42,.32),a=seg(t,.1,.4)); txt(c,"l'employé qui a coulé la banque de la reine",W/2,620,78,B,PAPER,a=seg(t,.3,.4)); txt(c,"L'ENVERS DU BILLET",W/2,900,46,O,GOLD,tr=10); return
    txt(c,CH[n][0],W/2,440,190,B,GOLD,a=seg(t,.05,.3)); txt(c,CH[n][1],W/2,620,110,B,PAPER,a=seg(t,.2,.4))
SC=[(0,s_fuite),(1,s_cal),(2,s_banque),(3,s_dossier),(4,s_1762),(5,s_1890),(7,s_reine),(8,s_asie),(9,s_platre),(10,s_bureau),(11,s_voyage),(13,s_double),(15,s_8),(17,s_erreur),(19,s_cache),(21,s_facade2),(23,s_barres),(24,s_chateau),(26,s_genie),(27,s_audit),(29,s_argent),(31,s_primes),(34,s_faux),(37,s_calme),(38,s_kobe),(39,s_chute),(41,s_827),(43,s_mot),(45,s_gouffre),(46,s_sauve),(47,s_fin),(48,s_livre),(50,s_francfort),(51,s_prison),(53,s_conf),(54,s_balance),(56,s_lecon),(58,s_end)]
VITESSE=.8   # <1 : animations ralenties pour coller a une voix plus lente
def sons(n,D,x2,x3):
    # bruitages par scene : (nom, instant, volume, duree)
    C={'s_fuite':[('steps',0,.8,D),('stamp',.4)],'s_cal':[('paper',.1,2),('paper',1.9,2),('boom',4.2,.8)],'s_banque':[('crack',D-3),('boom',D-3,.6)],'s_dossier':[('wood',D-3.2),('stamp',D-1.9)],'s_1762':[('sea',0,1,D)],'s_louis':[('paper',1,2),('coin',2),('coin',2.6),('coin',3.3),('coin',4.4)],'s_six':[('tick',.2+i*.28,1.6) for i in range(5)]+[('stamp',1.65)],'s_1890':[('wood',.5,1.3),('crack',.9,.5),('stamp',3.7,.7)],'s_reine':[('coin',.6,1.3),('coin',.9)],'s_asie':[('plane',2.6,.6,3)],'s_platre':[('wood',.6,.6)],'s_bureau':[('paper',.6+i*.6,1.6) for i in range(8)],'s_voyage':[('plane',.8,.8,2.8),('tick',x2+1.8,2)],'s_double':[('stamp',2.6,.8),('stamp',4.2,.8),('coin',x2+.4),('coin',x2+.8)],'s_8':[('crowd',0,1.3,x2)]+[('tick',x2+1.2+i*.28,2.2) for i in range(5)],'s_erreur':[('paper',.2,2),('paper',1.8,2),('stamp',3.8),('wood',x2+.8,1.4),('wood',x2+2.9,1.6)],'s_cache':[('paper',1+i*1.1,1.6) for i in range(6)]+[('coin',x2+.5),('coin',x2+1.4)],'s_facade2':[('coin',2.6+i*.18,.8) for i in range(9)]+[('boom',x2+1.6,.6)],'s_barres':[('stamp',.1,.5),('stamp',.8,.8),('boom',2.9,1.2)],'s_chateau':[('tick',.4+i*.5,1.6) for i in range(14)],'s_genie':[('clap',.2,1,D-.4)],'s_audit':[('paper',.2,2),('tick',3.6,1.5),('stamp',7.6),('stamp',x2+3.2,1.2)],'s_argent':[('coin',.8+i*1.1,.6) for i in range(10)],'s_primes':[('wood',.6,.6),('coin',x2+2),('coin',x2+4.6),('crumble',x3+2.2,.6),('stamp',x3+3.2)],'s_faux':[('paper',.2,2),('stamp',3.6,1.2),('paper',x2,2),('wood',x3+1.8,.7)],'s_calme':[('rise',D-3,.7,3)],'s_kobe':[('quake',1.5,1.2)],'s_chute':[('heart',.5,.8,D-1)]+[('stamp',x2+4+i*.4,.6) for i in range(9) if x2+4+i*.4<D],'s_827':[('rise',1.6,1.2,4),('boom',5.6,1.2),('stamp',x2+1.4,.6),('boom',x2+4.6,.8)],'s_mot':[('heart',0,.8,x2),('paper',x2,2),('plane',x2+2.8,.9,3)],'s_gouffre':[('wood',.8,1.6),('rise',2,1.2,D-2),('boom',D-.3)],'s_sauve':[('tick',3.4,2),('boom',6,.6)],'s_fin':[('crack',0),('crumble',1.7,1.4),('boom',1.8,1.2)],'s_livre':[('coin',2.4,2.2),('stamp',3)]+[('coin',x2+3+i*.13,.6) for i in range(12)],'s_francfort':[('plane',.4,.9,3.2),('metal',4.2),('stamp',4.2)],'s_prison':[('metal',.1),('stamp',3.6),('metal',D-2.2,1.1)],'s_conf':[('clap',D-2,.5,1.8)],'s_balance':[('wood',1.4),('wood',x2+1.4)],'s_lecon':[('tick',2.4,1.5),('tick',3.7,1.5),('tick',5,1.5),('boom',D-2.4,.8)],'s_end':[('stamp',1.6,.6),('stamp',2.4,.6),('coin',x2+2.6,1.4)]}
    return C.get(n,[])
LOSS=[(18, '-20 000 £'), (22, '-2 M£'), (23, '-20 M£'), (24, '-208 M£')]
def surcouche(c,T,s,e,fn,st):
    # compteur fixe en haut a droite (facultatif)
    if fn in(s_cache,s_chateau,s_genie,s_argent,s_primes,s_faux,s_calme,s_kobe,s_chute):
        v=[q for i,q in LOSS if T>=st[i]]; v and counter(c,v[-1] if fn is not s_chute else f'-{int(lerp(208,560,(T-s)/(e-s)))} M£')

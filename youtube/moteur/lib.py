import cairo,math,json,random,os
W,H=1920,1080
PAPER=(.945,.914,.835);PAPER2=(.885,.845,.745);INK=(.055,.145,.13);INK2=(.10,.235,.205);GRN=(.22,.42,.35)
RED=(.83,.24,.15);GOLD=(.80,.60,.22);SKIN=(.90,.76,.62);WHITE=(.98,.965,.92);GREY=(.55,.56,.50);LINE=(.36,.47,.41)
B,S,I,O,OR,M='PfBlack','PfSemi','PfIta','OswSemi','OswReg','PlxSemi'
cl=lambda x,a=0.,b=1.:max(a,min(b,x))
def seg(t,a,d): return cl((t-a)/d) if d>0 else float(t>=a)
def eo(x): x=cl(x); return 1-(1-x)**3
def eio(x): x=cl(x); return 4*x**3 if x<.5 else 1-(-2*x+2)**3/2
def ei(x): x=cl(x); return x*x*x
def back(x): x=cl(x); return 1+2.4*(x-1)**3+1.4*(x-1)**2
lerp=lambda a,b,x:a+(b-a)*x
def col(c,k,a=1.): c.set_source_rgba(*k[:3],a)
def surf(w,h): s=cairo.ImageSurface(cairo.FORMAT_ARGB32,int(w),int(h)); return s,cairo.Context(s)
_C={}
def sprite(key,w,h,fn):
    if key not in _C:
        s,c=surf(w,h); fn(c); _C[key]=s
    return _C[key]
def put(c,s,x,y,sc=1.,rot=0.,a=1.,cx=.5,cy=.5,sx=None):
    if a<=0 or sc<=0: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale((sx if sx is not None else 1)*sc,sc)
    c.set_source_surface(s,-s.get_width()*cx,-s.get_height()*cy); c.paint_with_alpha(cl(a)) if a<1 else c.paint(); c.restore()
def tw(c,s,sz,f):
    c.select_font_face(f); c.set_font_size(sz); return c.text_extents(s).x_advance
def txt(c,s,x,y,sz,f=B,k=INK,al='c',a=1.,maxw=None,rot=0,tr=0):
    if a<=0: return
    w=tw(c,s,sz,f)+tr*max(0,len(s)-1)
    if maxw and w>maxw: sz*=maxw/w; tr*=maxw/w; w=maxw
    c.set_font_size(sz); c.save(); c.translate(x,y); c.rotate(rot)
    X=-w/2 if al=='c' else (-w if al=='r' else 0); col(c,k,a)
    if tr:
        for ch in s:
            c.move_to(X,0); c.show_text(ch); X+=c.text_extents(ch).x_advance+tr
    else: c.move_to(X,0); c.show_text(s)
    c.restore(); return w
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def box(c,x,y,w,h,k,a=1.,r=0,st=None,lw=3):
    if h<1 or a<=0: return
    r=min(r,h/2)
    if r: rr(c,x,y,w,h,r)
    else: c.rectangle(x,y,w,h)
    col(c,k,a); (c.fill_preserve() if st else c.fill())
    if st: col(c,st,a); c.set_line_width(lw); c.stroke()
def line(c,pts,k,lw=4,a=1.,cap=1,dash=None):
    if len(pts)<2: return
    c.new_path(); c.set_line_cap(cap); c.set_line_join(1); c.set_line_width(lw); col(c,k,a); c.set_dash(dash or [])
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.stroke(); c.set_dash([])
def poly(c,pts,k,a=1.):
    c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); col(c,k,a); c.fill()
def circ(c,x,y,r,k,a=1.,st=None,lw=3):
    if r<=0: return
    c.new_sub_path(); c.arc(x,y,r,0,7); col(c,k,a); (c.fill_preserve() if st else c.fill())
    if st: col(c,st,a); c.set_line_width(lw); c.stroke()
def ring(c,x,y,r,k,lw,a=1.):
    if r<=0: return
    c.new_sub_path(); c.arc(x,y,r,0,2*math.pi); col(c,k,a); c.set_line_width(lw); c.stroke()
def hatch(c,x,y,w,h,k,gap=7,lw=1.4,a=.5,ang=-.7):
    """trames de gravure dans la zone deja decoupee"""
    c.set_line_width(lw); col(c,k,a); d=math.hypot(w,h); c.save(); c.translate(x+w/2,y+h/2); c.rotate(ang)
    n=int(d/gap/2)+1
    for i in range(-n,n+1): c.move_to(-d/2,i*gap); c.line_to(d/2,i*gap)
    c.stroke(); c.restore()
def partial(pts,f):
    if f>=1: return pts
    L=[math.dist(a,b) for a,b in zip(pts,pts[1:])]; R=sum(L)*cl(f); o=[pts[0]]
    for a,b,l in zip(pts,pts[1:],L):
        if R>=l: o.append(b); R-=l
        else:
            q=R/l if l else 0; o.append((lerp(a[0],b[0],q),lerp(a[1],b[1],q))); break
    return o
def guill(c,cx,cy,R,k,a=.5,n=11,m=5,rings=9,lw=1.1,amp=.2):
    col(c,k,a); c.set_line_width(lw)
    for j in range(rings):
        ph=j*2*math.pi/rings; c.new_path()
        for i in range(721):
            th=i*math.pi/360; r=R*(.78+amp*math.sin(n*th+ph)*math.cos(m*th*.5*2+ph*.5))
            (c.line_to if i else c.move_to)(cx+r*math.cos(th),cy+r*math.sin(th))
        c.stroke()
def rosette(R,k,key,n=11,m=5):
    return sprite(('ros',R,key,n,m),2*R+8,2*R+8,lambda c:guill(c,R+4,R+4,R,k,.75,n,m))
def _bg(kind):
    def f(c):
        dark=kind=='ink'; a,b=((.075,.185,.165),(.035,.095,.087)) if dark else ((.965,.937,.865),(.90,.862,.768))
        g=cairo.RadialGradient(W/2,H*.45,100,W/2,H*.5,1150); g.add_color_stop_rgb(0,*a); g.add_color_stop_rgb(1,*b); c.set_source(g); c.paint()
        k=GRN if dark else LINE
        for y0 in (-60,H+60):
            c.set_line_width(1); col(c,k,.30 if dark else .28)
            for j in range(16):
                for i in range(0,W+13,12):
                    y=y0+(1 if y0<0 else -1)*(66+38*math.sin(i*.0105+j*.39)*math.cos(i*.0041-j*.21))+0
                    (c.line_to if i else c.move_to)(i,y)
                c.stroke()
        rnd=random.Random(3)
        for _ in range(9000):
            v=rnd.random(); c.set_source_rgba(v,v,v,.045); c.rectangle(rnd.random()*W,rnd.random()*H,1.6,1.6); c.fill()
    return sprite(('bg',kind),W,H,f)
def bg(c,kind='paper'): c.set_source_surface(_bg(kind)); c.paint()
def ground(c,y,dark=False): line(c,[(0,y),(W,y)],LINE if not dark else GRN,3)
# --- personnages (silhouettes sans visage) ---
def man(c,x,y,h,jac='stripe',la=(8,6),ra=(-8,-6),walk=None,flip=1,hair=(.20,.13,.09),sit=False,trou=(.15,.30,.27),a=1,lean=0,bald=False,skirt=False):
    u=h/100; c.save(); c.translate(x,y); c.scale(flip,1); c.rotate(math.radians(lean)); c.set_line_cap(1); c.set_line_join(1)
    J={'stripe':WHITE,'ink':INK2,'grey':(.38,.42,.40),'brown':(.42,.31,.22),'gold':(.62,.47,.2)}[jac]
    def limb(p,k,w): line(c,[(q[0]*u,q[1]*u) for q in p],k,w*u)
    if sit: limb([(-4,-46),(13,-44),(14,-22)],trou,9); limb([(4,-46),(19,-44),(20,-22)],trou,9)
    else:
        for sg in(-1,1):
            s=math.sin(walk+(0 if sg>0 else math.pi)) if walk is not None else 0; q=sg*5
            kn=(q+s*7,-25-abs(s)*1.5); ft=(q+s*13-(3 if s<0 and walk is not None else 0),-2-(max(0,-s)*5 if walk is not None else 0))
            limb([(q*.8,-47),kn,ft],trou,8.6); limb([ft,(ft[0]+5,ft[1]+.4)],(.03,.06,.05),4)
    def arm(sg,ang):
        a1,a2=[math.radians(v) for v in ang]; sx,sy=sg*11.5,-78; e=(sx+math.sin(a1)*16*1,sy+math.cos(a1)*16); hd=(e[0]+math.sin(a2)*15,e[1]+math.cos(a2)*15)
        limb([(sx,sy),e,hd],INK if jac=='stripe' else (.03,.08,.07),8.4); limb([(sx,sy),e,hd],J,7.2)
        if jac=='stripe': limb([(sx,sy),e,hd],RED,2.4)
        circ(c,hd[0]*u,hd[1]*u,3.7*u,SKIN); return (hd[0]*u,hd[1]*u)
    h1=arm(-1,la)
    c.new_path(); c.move_to(-14*u,-80*u); c.curve_to(-8*u,-85*u,8*u,-85*u,14*u,-80*u); c.line_to(11*u,-44*u); c.line_to(-11*u,-44*u); c.close_path(); col(c,J); c.fill_preserve()
    c.save(); c.clip()
    if jac=='stripe':
        for i in range(-3,4): c.rectangle((i*5-1.2)*u,-90*u,2.4*u,50*u)
        col(c,RED); c.fill()
    hatch(c,2*u,-86*u,14*u,44*u,INK if jac!='ink' else GRN,max(3.2,1.5*u),max(.8,.22*u),.38)
    c.restore()
    poly(c,[(-5*u,-83.5*u),(5*u,-83.5*u),(0,-64*u)],WHITE); poly(c,[(-1.5*u,-82*u),(1.5*u,-82*u),(2*u,-68*u),(0,-65*u),(-2*u,-68*u)],INK if jac=='stripe' else RED if jac=='ink' else INK)
    limb([(0,-85),(0,-82)],SKIN,5.5)
    c.save(); c.translate(0,-92.5*u); c.scale(6.3*u,7.7*u); c.new_path(); c.arc(0,0,1,0,7); c.restore(); col(c,SKIN); c.fill()
    c.save(); c.translate(0,-93*u); c.scale(6.8*u,8.2*u); c.new_path()
    if bald: c.arc(0,0,1,math.pi*.95,math.pi*1.18); c.line_to(-.75,.1); c.close_path(); c.new_sub_path(); c.arc(0,0,1,-math.pi*.18,math.pi*.05); c.line_to(.75,.1)
    else: c.arc(0,0,1,math.pi*.93,math.pi*2.03); c.curve_to(.8,-.25,.4,-.45,.1,-.42); c.curve_to(-.3,-.4,-.7,-.4,-.78,.12)
    c.close_path(); c.restore(); col(c,hair); c.fill()
    h2=arm(1,ra); c.restore()
    f=lambda p:(x+flip*p[0],y+p[1]); return f(h1),f(h2)
def case(c,x,y,s=1): # poignee en x,y
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-16,-2,32,22,8); col(c,INK); c.set_line_width(6); c.stroke(); box(c,-62,16,124,82,(.45,.27,.15),1,9,INK,4)
    for q in(-36,36): box(c,q-5,16,10,82,GOLD)
    c.restore()
def _facade(c):
    w=1000; ink=INK
    def shade(x,y,ww,h,g=6,al=.5): c.save(); c.rectangle(x,y,ww,h); c.clip(); hatch(c,x,y,ww,h,ink,g,1.3,al); c.restore()
    for i in range(4): box(c,20+i*22,640-i*22,w-40-i*44,24,WHITE,1,0,ink,3)
    box(c,120,230,760,346,PAPER2,1,0,ink,3); shade(120,230,760,346,8,.35)
    for i in range(5):
        x=205+i*132+(0); box(c,x+0,290,62,150,INK2,1,0,ink,3); box(c,x+0,470,62,106,INK2 if i!=2 else (.35,.22,.13),1,0,ink,3)
        line(c,[(x+31,290),(x+31,440)],GRN,3); line(c,[(x,365),(x+62,365)],GRN,3)
    for i in range(6):
        x=132+i*133; box(c,x,250,58,318,WHITE,1,0,ink,3); shade(x+32,250,26,318,5,.6)
        for q in(12,22): line(c,[(x+q,262),(x+q,558)],ink,1.2,.5)
        box(c,x-8,236,74,18,WHITE,1,0,ink,3); box(c,x-8,562,74,16,WHITE,1,0,ink,3)
    box(c,96,176,808,62,WHITE,1,0,ink,3); txt(c,'BARINGS',500,222,44,B,ink,tr=16)
    c.new_path(); c.move_to(76,176); c.line_to(500,24); c.line_to(924,176); c.close_path(); col(c,WHITE); c.fill_preserve(); col(c,ink); c.set_line_width(4); c.stroke_preserve(); c.save(); c.clip(); hatch(c,76,24,848,152,ink,8,1.2,.4); c.restore()
    circ(c,500,122,38,PAPER,1,ink,3); txt(c,'1762',500,133,26,B,ink)
facade=lambda:sprite('facade',1000,680,_facade)
CRK=[[(500,20),(480,90),(530,150),(490,230),(545,300),(505,390),(560,470),(520,560),(550,680)],[(530,150),(620,200),(600,280),(690,340)],[(545,300),(430,350),(450,430),(350,480),(370,570)],[(560,470),(660,520),(650,600)]]
def cracks(c,x,y,s,f):
    c.save(); c.translate(x-500*s,y-680*s); c.scale(s,s)
    for i,p in enumerate(CRK):
        q=partial(p,seg(f,i*.22,.4)); line(c,q,INK,13-2*i); line(c,q,RED,5)
    c.restore()
def bank(c,x,y,s,crack=0,a=1): put(c,facade(),x,y,s,0,a,.5,1); crack and cracks(c,x,y,s,crack)
def coin(c,x,y,r,s='£',sq=1.):
    c.save(); c.translate(x,y); c.scale(max(.06,abs(sq)),1); circ(c,0,0,r,GOLD,1,INK,max(2,r*.06)); ring(c,0,0,r*.8,INK,max(1.2,r*.03)); txt(c,s,0,r*.42,r*1.2,B,INK); c.restore()
def stamp(c,s,x,y,sz,t,k=RED,rot=-.12):
    if t<=0: return
    f=lerp(2.4,1,eo(t/.18)); c.save(); c.translate(x,y); c.rotate(rot); c.scale(f,f); a=cl(t/.1)
    w=tw(c,s,sz,O)+sz*.05*len(s); rr(c,-w/2-sz*.45,-sz*.85,w+sz*.9,sz*1.55,sz*.14); c.set_line_width(sz*.09); col(c,k,a); c.stroke(); txt(c,s,0,sz*.38,sz,O,k,a=a,tr=sz*.05); c.restore()
def paper(c,x,y,w,h,title=None,n=8,rot=0,seed=1,k=WHITE,a=1,ts=None):
    c.save(); c.translate(x,y); c.rotate(rot); box(c,-w/2+8,-h/2+10,w,h,(0,0,0),.18*a); box(c,-w/2,-h/2,w,h,k,a,0,INK,3)
    yy=-h/2+h*.1
    if title: txt(c,title,0,-h/2+h*.13,ts or w*.085,O,INK,a=a,maxw=w*.86); yy=-h/2+h*.24
    r=random.Random(seed); st=(h*.92-(yy+h/2))/max(1,n)
    for i in range(n): line(c,[(-w*.4,yy+i*st),(-w*.4+w*(.8 if i%4!=3 else .3+.3*r.random()),yy+i*st)],LINE,max(2,h*.007),.7*a)
    c.restore()
def folder(c,x,y,w,h,s,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); box(c,-w/2,-h/2-h*.09,w*.4,h*.2,(.72,.55,.30),1,8,INK,3); box(c,-w/2,-h/2,w,h,(.80,.64,.38),1,8,INK,4)
    box(c,-w*.38,-h*.24,w*.76,h*.34,WHITE,1,0,INK,3); txt(c,s,0,-h*.03,h*.11,O,INK,maxw=w*.68); c.restore()
def desk(c,x,y,w,h=150,k=(.40,.26,.16)):
    box(c,x-w/2,y-h,w,22,k,1,4,INK,3)
    for sg in(-1,1): box(c,x+sg*(w/2-60)-45,y-h+22,90,h-22,k,1,0,INK,3)
def table_fmt(n): return f'{int(n):,}'.replace(',',' ')
# --- cartes ---
_T=None
def topo():
    global _T
    if _T: return _T
    d=json.load(open(os.path.expanduser('~/yt/geo/package/countries-50m.json'))); sx,sy=d['transform']['scale']; tx,ty=d['transform']['translate']; A=[]
    for a in d['arcs']:
        x=y=0; o=[]
        for p in a: x+=p[0]; y+=p[1]; o.append((x*sx+tx,y*sy+ty))
        A.append(o)
    def rg(r):
        o=[]
        for i in r: q=A[i] if i>=0 else A[~i][::-1]; o+=q[1:] if o else q
        return o
    _T={}
    for g in d['objects']['countries']['geometries']:
        ar=g.get('arcs') or []; ps=[ar] if g['type']=='Polygon' else ar
        _T.setdefault(g['properties']['name'],[]).extend([[rg(r) for r in p] for p in ps])
    return _T
mer=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(cl(la,-80,80))/2)))
class Map:
    def __init__(s,lon,lat,k,hi={},dark=False,extra=None):
        s.lon,s.la,s.k=lon,mer(lat),k; s.key=(lon,lat,k,tuple(hi),dark)
        def f(c):
            for nm,ps in topo().items():
                for p in ps:
                    if max(q[0] for q in p[0])-min(q[0] for q in p[0])>300: continue
                    pts=[s(*q) for q in p[0]]
                    if max(q[0] for q in pts)<-50 or min(q[0] for q in pts)>W+50 or max(q[1] for q in pts)<-50 or min(q[1] for q in pts)>H+50: continue
                    c.new_path(); c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.close_path(); base=INK2 if dark else PAPER2
                    kk=hi.get(nm); col(c,kk or base); c.fill_preserve(); col(c,GRN if dark else INK,.9 if dark else .6); c.set_line_width(1.6); c.stroke_preserve()
                    c.save(); c.clip(); hatch(c,min(q[0] for q in pts),min(q[1] for q in pts),max(q[0] for q in pts)-min(q[0] for q in pts),max(q[1] for q in pts)-min(q[1] for q in pts),GRN if dark else INK,9,.9,.28) if len(pts)>12 else None; c.restore()
            if extra: extra(c,s)
        s.f=f
    def __call__(s,lo,la): return W/2+(lo-s.lon)*s.k,H/2-(mer(la)-s.la)*s.k
    def draw(s,c): bg(c,'ink' if s.key[4] else 'paper'); c.set_source_surface(sprite(('map',s.key),W,H,s.f)); c.paint()
def arc(p,q,b=.22,n=50):
    mx,my=(p[0]+q[0])/2,(p[1]+q[1])/2-math.dist(p,q)*b*1.6; return [((1-t)**2*p[0]+2*t*(1-t)*mx+t*t*q[0],(1-t)**2*p[1]+2*t*(1-t)*my+t*t*q[1]) for t in[i/n for i in range(n+1)]]
def plane(c,pts,f,k,s=1):
    q=partial(pts,f); line(c,q,k,5,1,1,[16,13])
    if 0<f: 
        x,y=q[-1]; x0,y0=q[-2] if len(q)>1 else q[-1]; an=math.atan2(y-y0,x-x0); c.save(); c.translate(x,y); c.rotate(an); c.scale(s,s)
        for P in ([(-26,-5),(24,-5),(34,0),(24,5),(-26,5)],[(6,-4),(-14,-32),(-22,-32),(-8,0),(-22,32),(-14,32),(6,4)],[(-20,-3),(-32,-14),(-36,-14),(-29,0),(-36,14),(-32,14),(-20,3)]): poly(c,P,k)
        c.restore()
def pin(c,p,s,k=RED,t=1.,dx=0,dy=-34,sz=38,al='c',tk=None):
    if t<=0: return
    circ(c,p[0],p[1],11*back(t),k,1,WHITE,3); txt(c,s,p[0]+dx,p[1]+dy,sz,O,tk or k,al,cl(t))
def counter(c,v,a=1,big=False,dark=False):
    w=420; x=W-w-50; y=46; box(c,x,y,w,96,INK,.96*a,6,RED,3); txt(c,'COMPTE 88888',x+22,y+34,23,OR,PAPER,'l',.85*a,tr=2); txt(c,v,x+w-22,y+80,43,M,(.98,.42,.32),'r',a)

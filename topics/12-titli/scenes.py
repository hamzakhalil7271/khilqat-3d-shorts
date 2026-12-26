import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
from life import *
def grn(): bgset((.05,.26,.30),(.22,.46,.26),(.04,.14,.05),1); lights(1.1); bokeh([(.9,.95,.4),(.5,.85,.3)],40,.9,(8,20),(-9,12))
def twig(z=2.6):
    tube(bez((-9,.2,z+.7),(0,0,z-.2),(9,-.2,z+.5),24),.26,mat('tw',(.16,.08,.04),.9,bump=(4,.9,.15)),14); lf=mat('lf',(.10,.38,.06),.5,bump=(5,.4,.08))
    for x in(-6,-3.6,3.2,5.6): prim('uv_sphere',lf,True,(x,.3,z+.5+.2*math.sin(x)),(1.1,.5,.05),(.4,.3*math.sin(x*3),x),segments=24,ring_count=12,radius=1)
def cater():
    y=mat('cy',(.95,.70,.03),.5); w=mat('cw',(.92,.92,.85),.5); b=mat('cb',(.02,.018,.016),.45); O=[]
    for i in range(34): x=-2.6+.155*i; r=.46-.10*abs(i-17)/17; O.append((prim('uv_sphere',(b,y,w)[i%3],True,(x,0,0),(.13,r,r),segments=28,ring_count=16,radius=1),x))
    h=prim('uv_sphere',b,True,(2.75,0,.0),.36,segments=28,ring_count=18,radius=1); O.append((h,2.75))
    for q in(-1,1): o=tube(bez((.05,q*.15,.3),(.3,q*.3,.8),(.75,q*.45,1.1),8),[.05-.005*i for i in range(8)],b,8); o.parent=h; o.scale=(2.8,)*3; o.scale=(1/.36,)*3
    for i in range(8):
        for q in(-1,1): O.append((tube([(0,q*.22,-.3),(0,q*.30,-.62)],[.09,.05],b,8),-2.1+.62*i))
    return O
def chrys(xray=False):
    pr=[(.02,-2.3),(.22,-2.1),(.55,-1.5),(.86,-.7),(.98,.1),(.95,.7),(.80,1.25),(.62,1.42),(.30,1.75),(.10,2.0),(.05,2.35)]; return sub(lathe(pr,48,glow('cg',(.25,1,.55),.55) if xray else mat('chry',(.18,.55,.30),.22,bump=(2,.15,.05),spec=.8)),2)
def hook(s,cam,D):
    grn(); twig(-.95); O=cater()
    def f(t,u):
        for o,x in O: o.location=(x,0,.16*max(0,math.sin(x*1.4-t*5)))
    return shot(cam,D,orbit((1.8,0,0),.8,5.4,.7),orbit((0,0,0),.35,12,1.6),(2.0,0,0),(.1,0,0),f,f=2)
def soup(s,cam,D):
    dark(); twig(); chrys(True); m=mat('sp',(.75,.95,.20),.3,emit=.8,ecol=(.55,.9,.08)); B=[(prim('uv_sphere',m,True,segments=16,ring_count=10,radius=1),R.random()*6.28,R.random()**.5,R.uniform(-1.9,1.3),R.uniform(.05,.17)) for _ in range(110)]; body=prim('uv_sphere',mat('old',(.9,.7,.1),.5,emit=.5),True,(0,0,-.2),1,segments=30,ring_count=20,radius=1)
    def f(t,u):
        k=ease((u-.10)/.5); body.scale=(.42*(1-k)+.001,.42*(1-k)+.001,1.6*(1-k)+.001)
        for o,a,r_,z,q in B: w=.72*math.sqrt(max(0,1-((z+.2)/2.0)**2)); o.location=(r_*w*math.cos(a+t*.5),r_*w*math.sin(a+t*.5),z+.08*math.sin(t*2+a)); o.scale=(max(.001,q*k),)*3
    return shot(cam,D,orbit((0,0,.2),.2,12,.8),orbit((0,0,-.1),-.3,7.2,.4),(0,0,.3),(0,0,-.1),f,'JISM = SOUP',.45)
def build(s,cam,D):
    dark(); twig(); chrys(True); b=Butterfly(); b.root.rotation_euler=(0,-math.pi/2,0); b.root.location=(0,0,-.3); m=mat('ce',(1,.45,.75),.3,emit=1.6,ecol=(1,.2,.55)); C=[(prim('uv_sphere',m,True,segments=12,ring_count=8,radius=1),Vector((R.uniform(-.6,.6),R.uniform(-.5,.5),R.uniform(-1.6,1.1)))) for _ in range(46)]
    def f(t,u):
        k=ease((u-.25)/.6); b.root.scale=(max(.001,.92*k),)*3
        for o,y,h in b.w: o.rotation_euler=(y*1.42,0,-y*.55); o.scale=(.45,.38,.45)
        for o,p in C: o.location=p*(1-.7*k)+Vector((0,0,.05*math.sin(t*4+p.x*9))); o.scale=(max(.001,.075*(1-ease((u-.6)/.3))),)*3
    return shot(cam,D,orbit((0,0,.1),-.3,9,.6),orbit((0,0,-.1),.5,6.6,.5),(0,0,0),(0,0,-.1),f,lambda u:'NANHE KHALIYE' if u<.5 else 'PAR, TAANGEIN, AANKHEIN',.12)
def emerge(s,cam,D):
    grn(); twig(); chrys(True); b=Butterfly()
    def f(t,u):
        k=ease((u-.12)/.55); b.root.location=(.1+.5*k,-1.15,-.9+.4*k); b.root.rotation_euler=(0,-math.pi/2+.55*k,-.25); b.root.scale=(.55+.55*k,)*3
        for o,y,h in b.w: o.rotation_euler=(y*(1.40-.75*k+.22*math.sin(t*4)*k),0,0); o.scale=(.4+.6*k,)*3
    return shot(cam,D,orbit((0,0,0),.35,7.5,.4),orbit((0,0,0),.15,11.5,.9),(0,-.6,-.2),(.2,-.6,.1),f)
def ayat(s,cam,D):
    dusk(); a=Butterfly((.80,.55,.28)); C=[clone(a.root) for _ in range(24)]; a.root.location=(0,0,-60); P=[(R.uniform(-5,5),R.uniform(-3,12),R.uniform(-4.5,6),R.random()*6.28,R.uniform(.35,.75)) for _ in C]
    def f(t,u):
        for (r,mp),(x,y,z,h,q) in zip(C,P):
            w=1+.12*t; r.location=(x*w+.6*math.sin(t*1.7+h*3),y+.5*math.sin(t*1.3+h),z*w+.5*math.sin(t*2.3+h*2)); r.rotation_euler=(.5*math.sin(t+h),-.4+.3*math.sin(t*1.9+h),h+.8*math.sin(t*.9+h)); r.scale=(q,)*3
            for o,yy,hh in a.w: mp[o].rotation_euler=(yy*(.35+.85*math.sin(t*13+h-.35*hh)),0,0)
    return shot(cam,D,(3,-13,-.6),(-1.5,-14.5,.8),(0,0,.4),(0,0,.8),f,"SURAH AL-QARI'AH 101:4",.12)
def end(s,cam,D):
    grn(); flower((.95,.30,.45),z=-1.0,R0=3.4,cc=(.35,.15,.02)); b=Butterfly()
    def f(t,u): b.flap(t*3.2,.42,.72); b.root.location=(0,0,-.18)
    return shot(cam,D,orbit((0,0,0),.2,12.5,6.5),orbit((.3,0,.2),1.05,6.4,2.2),(0,0,-.2),(.2,0,.3),f,f=2)
if __name__=='__main__': run(dict(hook=hook,soup=soup,build=build,emerge=emerge,ayat=ayat,end=end),transp=('soup','build','emerge'))

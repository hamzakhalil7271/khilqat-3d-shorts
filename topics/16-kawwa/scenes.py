import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
from life import *
def head(b,t): b.root.rotation_euler=(0,.05*math.sin(t*3),.10*math.sin(t*1.8))
def man():
    r=empty('mask'); o=blend([ell((0,0,0),(.55,1.15,1.5)),ell((.45,0,-.15),(.28,.22,.42)),ell((.35,0,.55),(.25,.85,.16)),ell((.32,0,-.85),(.28,.5,.2))],.07,mat('msk',(.86,.80,.70),.45,bump=(3,.2,.05)),4); k=mat('mk',(.02,.015,.015),.8); c=mat('hood',(.05,.06,.09),.9,bump=(4,.6,.08)); L=[o]+[prim('uv_sphere',k,True,(.48,y*.42,.25),(.16,.25,.16),(y*.25,0,0),segments=24,ring_count=14,radius=1) for y in(-1,1)]+[prim('uv_sphere',k,True,(.52,0,-.72),(.12,.42,.07),segments=24,ring_count=14,radius=1),prim('uv_sphere',c,True,(-.5,0,.1),(1.0,1.45,1.85),segments=40,ring_count=26,radius=1),prim('uv_sphere',c,True,(-.7,0,-3.1),(1.3,2.4,2.2),segments=40,ring_count=26,radius=1)]
    for q in L: q.parent=r
    return r
def hook(s,cam,D):
    sky(); soil(); b=Bird(True,True); return shot(cam,D,orbit((1.4,0,.8),.75,4.2,.3),orbit((.2,0,-.2),.6,10,1.2),(1.5,0,.75),(.2,0,-.2),lambda t,u:head(b,t),f=2)
def scene():
    bgset((.10,.14,.20),(.30,.36,.40),(.10,.09,.08),1); lights(1.0); soil(); M=man(); M.location=(3.4,2.4,2.2); b=Bird(True,True); b.root.location=(-1.7,-1.2,0); c=clone(b.root)[0]; c.location=(-2.6,2.2,0); W=[prim('torus',glow('cw%d'%i,(1,.55,.25),1.3),True,(0,0,0),1,(0,math.pi/2,.6),major_radius=1,minor_radius=.02,major_segments=60,minor_segments=6) for i in range(5)]
    def f(t,u):
        b.root.rotation_euler=(0,-.12-.10*abs(math.sin(t*8)),.55); c.rotation_euler=(0,-.12-.10*abs(math.sin(t*8+1)),.10); M.rotation_euler=(0,0,-1.95+.15*math.sin(t*1.4))
        for i,o in enumerate(W): q=(i/5+t*.9)%1; o.location=Vector((.2,.0,.9))+Vector((1.6,1.1,.5))*q; o.scale=(.15+.8*q,.15+.8*q,1); o.hide_render=u<.42 or q>.95
    return f
def mask(s,cam,D): f=scene(); return shot(cam,D,(-1.0,-14,2.2),(.8,-17.5,2.6),(1.2,0,1.2),(.5,0,1.1),f,'WAHI CHEHRA!',.45)
def years(s,cam,D): f=scene(); return shot(cam,D,(-6.5,-9.5,2.4),(-4.5,-11,2.6),(.4,0,1.0),(.8,.4,1.4),lambda t,u:f(t,.9),'SAALON TAK YAAD',.2)
def ayat(s,cam,D):
    dusk(); soil((.42,.21,.10),(.17,.07,.03),hole=(2.9,0,.62)); b=Bird(True,True); dm=mat('dirt',(.35,.16,.07),.9); B=[(prim('ico_sphere',dm,True,subdivisions=1,radius=1),R.random(),R.uniform(-1,1),R.uniform(.5,1.3)) for _ in range(46)]
    def f(t,u):
        k=max(0,math.sin(t*4.2))**2; b.root.rotation_euler=(0,.12+.50*k,.0); b.root.location=(.15*k,0,-.02-.05*k)
        for o,h,y,v in B: q=(h+t*.9)%1; o.location=(2.5-1.6*v*q,y*.9*q,-1.5+2.4*v*q-2.9*q*q); o.scale=(.05*v,)*3
    return shot(cam,D,(4.8,-9.5,.2),(-.4,-12,1.0),(1.0,0,-.3),(.8,0,.3),f,"SURAH AL-MA'IDAH 5:31",.10)
def end(s,cam,D):
    sky(); soil(); b=Bird(True,True); return shot(cam,D,orbit((.2,0,-.2),.15,11,1.5),orbit((1.4,0,.75),1.1,4.6,.2),(.2,0,-.2),(1.45,0,.7),lambda t,u:head(b,t),f=2)
if __name__=='__main__': run(dict(hook=hook,mask=mask,years=years,ayat=ayat,end=end),transp=())

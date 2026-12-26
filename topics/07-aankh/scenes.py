import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
from life import *
def tree(k=1.,n=''):
    r=empty('tree'); a=mat('trk'+n,(.30,.15,.06),.8,emit=.25); b=mat('lvs'+n,(.08,.50,.10),.7,emit=.35,bump=(4,.6,.1)); L=[tube([(0,0,-1.1),(0,0,.1)],[.14,.09],a,12)]+[prim('ico_sphere',b,True,p,q,subdivisions=3,radius=1) for p,q in(((0,0,.45),.55),((-.35,0,.15),.38),((.35,0,.15),.38))]
    for o in L: o.parent=r
    r.scale=(k,k,k); return r
def hook(s,cam,D):
    studio(); e=eyeball(); return shot(cam,D,orbit((0,0,0),1.35,5.6,.5),orbit((0,0,0),.85,10.5,1.2),(1,0,0),(0,0,0),lambda t,u:setattr(e,'rotation_euler',(0,.10*math.sin(t*2.3),.16*math.sin(t*1.7))))
def scene(kind):
    dark(); light('AREA',900,(1,.95,.9),(3,-9,5),(0,0,0),size=4); eyeball(True); T=tree(1.35,'a'); T.location=(6.6,.1,0); I=tree(.62,'b'); I.location=(-1.55,.25,0); gm=mat('ray',(1,.85,.35),.4,emit=2.2,ecol=(1,.72,.2)); A=[[Vector((6.4,-.1,z)),Vector((1.3,-.1,z*.12)),Vector((-1.6,-.1,-z*.45))] for z in(1.35,-1.35)]
    for P in A: tube(P,.022,gm,8)
    B=[(prim('uv_sphere',gm,True,segments=12,ring_count=8,radius=.07),R.choice(A),R.random()) for _ in range(18)]; nb=mat('sig',(.3,.8,1),.3,emit=3,ecol=(.2,.7,1)); N=[prim('uv_sphere',nb,True,segments=12,ring_count=8,radius=1) for _ in range(12)]; W=bez((-1.9,-.32,-.55),(-2.8,-.32,-.8),(-5.0,-.12,-.9),30); J=bs=None
    if kind=='brain': J=tree(1.0,'c'); J.location=(-5.0,-.2,1.6)
    if kind=='blind': bs=prim('uv_sphere',mat('bs',(.01,.01,.01),.5),True,(-1.80,-.05,-.52),(.10,.34,.34),segments=24,ring_count=14,radius=1); I.location.z=.45
    def f(t,u):
        for o,P,k in B: q=(k+t*.55)%1; o.location=P[0].lerp(P[1],q*2) if q<.5 else P[1].lerp(P[2],q*2-1)
        for i,o in enumerate(N): q=(i/12+t*.5)%1; o.location=W[int(q*29)]; o.scale=(.09 if kind!='ray' else .001,)*3
        k=.62*(max(.002,ease((u-.3)/.2)) if kind=='ray' else 1); I.scale=(k,k,-k)
        if J: a=max(.002,min(1,u*6)); z=lerp(-1,1,ease((u-.25)/.3)); J.scale=(a,a,a*(z if abs(z)>.01 else .01))
        if bs: q=.34+.05*math.sin(t*6); bs.scale=(.10,q,q)
    return f
def ray(s,cam,D): f=scene('ray'); return shot(cam,D,(5.5,-17,1.5),(-.4,-10.5,.8),(3.0,0,0),(-.3,0,0),f,'ULTI TASVEER',.45)
def brain(s,cam,D): f=scene('brain'); return shot(cam,D,(-.6,-10.5,.8),(-3.4,-14,1.2),(-.8,0,0),(-3.2,0,.4),f,'DIMAAGH: SEEDHI',.45)
def blind(s,cam,D): f=scene('blind'); return shot(cam,D,(.6,-10.5,.8),(-1.0,-5.4,.2),(-.4,0,0),(-1.75,0,-.30),f,lambda u:'BLIND SPOT' if u<.62 else 'DIMAAGH BHAR DETA HAI',.25)
def ayat(s,cam,D):
    dusk((-44,6,9)); a,b=eyeball(),eyeball(); a.location=(0,-2.4,0); b.location=(0,2.4,0); light('AREA',2200,(1,.85,.70),(14,-6,5),(0,0,0),size=6)
    def f(t,u):
        for o in(a,b): o.rotation_euler=(0,.06*math.sin(t*1.3),.14*math.sin(t*1.1))
    return shot(cam,D,(17.5,-4,1.0),(18.5,3.5,1.6),(0,0,0),(0,0,.4),f,'SURAH AL-BALAD 90:8',.12)
def end(s,cam,D):
    studio(); e=eyeball(); return shot(cam,D,orbit((0,0,0),.7,10.5,1.2),orbit((1.4,0,0),1.45,4.0,.2),(0,0,0),(1.5,0,0),lambda t,u:setattr(e,'rotation_euler',(0,.05*math.sin(t*2),.10*math.sin(t*1.5))))
if __name__=='__main__': run(dict(hook=hook,ray=ray,brain=brain,blind=blind,ayat=ayat,end=end),transp=())

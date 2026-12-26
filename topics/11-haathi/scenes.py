import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
from life import *
def base(env=0): dusk() if env else sky(); soil(); return Elephant()
def pool(): m=mat('wat',(.10,.30,.36),.04,spec=1,alpha=.9); prim('cylinder',m,True,(4.3,0,-1.66),vertices=64,radius=1.9,depth=.10)
def ears(e,t):
    for E_,y in e.ears: E_.rotation_euler=(0,0,-y*(.10+.16*math.sin(t*2.2)))
def hook(s,cam,D):
    e=base()
    def f(t,u): ears(e,t); a=math.sin(t*2.2); y=.5*math.sin(t*1.7); e.trunk((4.5+.5*a,y,.35+.5*math.cos(t*2)),(4.7,0,1.5),(5.1+.3*a,y,.95+.4*math.cos(t*2)))
    return shot(cam,D,orbit((3.6,0,1.3),.9,7.5,.5),orbit((1.2,0,.9),.85,18,2.0),(3.8,0,1.4),(1.0,0,1.0),f)
def water(s,cam,D):
    dark(); e=Elephant(True); m=mat('wt',(.2,.7,1),.1,emit=1.3,ecol=(.08,.5,1)); pool(); P=bez((3.35,0,2.35),(4.15,0,.9),(4.05,0,-1.0),22); B=[prim('uv_sphere',m,True,segments=16,ring_count=10,radius=1) for _ in range(22)]
    def f(t,u):
        k=ease((u-.12)/.75)
        for i,o in enumerate(B): j=21-i; o.location=P[j]; r=.33-.20*(j/21); o.scale=(r if i<k*18 else .001,)*3
    return shot(cam,D,orbit((2,0,.8),.15,17,1.2),orbit((3.7,0,.5),.35,9.0,.5),(2,0,.9),(3.6,0,.5),f,lambda u:f'{int(8*ease((u-.15)/.7))} LITER',.18)
def drink(s,cam,D):
    e=base(); pool(); m=mat('dr',(.55,.80,.92),.05,spec=1,emit=.15); B=[(prim('uv_sphere',m,True,segments=10,ring_count=6,radius=1),R.random(),R.uniform(-.1,.1)) for _ in range(30)]
    def f(t,u):
        k=ease((u-.10)/.38); a=Vector((4.05,0,-1.35)).lerp(Vector((3.72,0,1.45)),k); q=e.trunk(a,Vector((4.5,0,.9)).lerp(Vector((5.2,0,.2)),k),a+Vector((.35,0,-.3)).lerp(Vector((-.35,0,.12)),k)); ears(e,t)
        for o,h,y in B: v=(h+t*1.6)%1; o.location=q+Vector((-.25*v,y,-.55*v*v)); o.scale=(.035,)*3; o.hide_render=u<.50
    return shot(cam,D,orbit((3.6,0,.4),.55,11,.6),orbit((3.6,0,1.4),.75,7.5,.3),(3.4,0,.3),(3.7,0,1.4),f,'SOOND SE MUNH TAK',.45)
def rumble(s,cam,D):
    e=base(); W=[prim('torus',glow('rw%d'%i,(1,.75,.30),1.1),True,(3.3,0,1.9),1,major_radius=1,minor_radius=.012,major_segments=90,minor_segments=6) for i in range(6)]
    def f(t,u):
        ears(e,t)
        for i,o in enumerate(W): q=(i/6+t*.30)%1; o.scale=(.6+11*q,.6+11*q,1); o.location=(2.9,0,1.8-2.6*q); o.hide_render=q>.96
    return shot(cam,D,orbit((1.5,0,1),.7,15,2.5),orbit((1.5,0,.6),.9,21,6.0),(1.4,0,1),(1.6,0,.3),f,'KAI MEEL DOOR',.4)
def ayat(s,cam,D):
    e=base(1); C=[clone(e.root)[0] for _ in range(3)]; [setattr(c,'location',p) for c,p in zip(C,((-5,8,-.1),(4.5,10,-.2),(-1,16,-.6)))]; b=Bird(True); K=[clone(b.root) for _ in range(16)]; b.root.location=(0,0,-60); P=[(R.uniform(-5,5),R.uniform(-1,9),R.uniform(5.2,10.5),R.random()*6) for _ in K]
    st=mat('stn',(.25,.10,.05),.8,emit=.5,ecol=(1,.25,.03)); Q=[(prim('ico_sphere',st,True,subdivisions=2,radius=.075),R.uniform(-5,5),R.uniform(-1.8,8),R.random()) for _ in range(34)]
    def f(t,u):
        ears(e,t); stride(e.legs,t*.8,amp=.12)
        for (r,mp),(x,y,z,h) in zip(K,P):
            r.location=((x+1.5*t+7)%14-7,y,z+.2*math.sin(t*3+h)); r.scale=(.42,)*3; q=t*9+h
            for A,B_,yy in b.w: mp[A].rotation_euler=(yy*(.12+.6*math.sin(q)),0,0); mp[B_].rotation_euler=(yy*(-.1+.5*math.sin(q-.9)),0,0)
        for o,x,y,h in Q: v=(h+t*.8)%1; o.location=(x,y,8-10*v); o.hide_render=u<.55
    return shot(cam,D,(6,-15.5,.2),(-1,-19,1.2),(1,0,1.8),(.8,0,3.0),f,'SURAH AL-FIL 105:1-5',.10)
def end(s,cam,D):
    e=base(); return shot(cam,D,orbit((1,0,.9),.3,18.5,3),orbit((3.1,-.4,2.6),.75,5.2,.2),(1,0,.9),(3.1,-.4,2.6),lambda t,u:ears(e,t),f=2)
if __name__=='__main__': run(dict(hook=hook,water=water,drink=drink,rumble=rumble,ayat=ayat,end=end),transp=('water',))

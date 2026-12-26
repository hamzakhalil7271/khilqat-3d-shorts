import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
from life import *
def base(env=0):
    dusk() if env else (bgset((.05,.26,.45),(.42,.55,.55),(.30,.18,.08),1),lights(1,(1,.93,.82),(1,.86,.68))); dunes(); return Camel()
def air(n,v=9):
    m=mat('grain',(.80,.55,.28),.9); d=prim('ico_sphere',m,True,(0,99,0),subdivisions=1,radius=1).data; B=[(link(S.objects.new('g',d)),R.uniform(-12,12),R.uniform(-3.2,3),R.uniform(-1.6,6),R.uniform(.7,1.4)) for _ in range(n)]
    for o,*_ in B: o.scale=(R.uniform(.02,.055),)*3
    return lambda t:[setattr(o,'location',((x-v*k*t+12)%24-12,y,z+.15*math.sin(t*5+x))) for o,x,y,z,k in B]
def hook(s,cam,D):
    c=base(); return shot(cam,D,orbit((.6,0,1.9),.55,9.5,.2),orbit((1,0,1.2),.75,17.5,2.2),(-.1,0,2.5),(.9,0,1.3),lambda t,u:stride(c.legs,t))
def fat(s,cam,D):
    dark(); c=Camel(True); m=mat('fatm',(1,.62,.08),.4,emit=.9,ecol=(1,.48,.04)); h=prim('uv_sphere',m,True,(-.08,0,2.72),(.62,.36,.72),segments=40,ring_count=26,radius=1); e=bsdf(m); P=[bez((-.1,0,2.4),(x*.3,0,2.2),(x,0,z),12) for x,z in((2.4,1.5),(3.6,3.4),(1.2,-.6),(-1.2,-.6),(-1.6,1.9))]; B=[(prim('uv_sphere',m,True,segments=12,ring_count=8,radius=1),R.choice(P),R.random()) for _ in range(40)]
    def f(t,u):
        e.inputs['Emission Strength'].default_value=.8+.3*math.sin(t*4); h.scale=(.62,.36,.72*(1-.22*ease((u-.4)/.5)))
        for o,p,k in B: q=(k+t*.35)%1; o.location=p[min(11,int(q*12))]; o.scale=(.07 if u>.38 else .001,)*3
    return shot(cam,D,orbit((.4,0,1.4),-.3,16,1.2),orbit((.3,0,1.8),.35,11.5,1.4),(.9,0,1.3),(.3,0,1.9),f,'CHARBI, PAANI NAHI')
def nose(s,cam,D):
    c=base(); A=air(420)
    def f(t,u):
        A(t); k=1-ease((u-.35)/.25)
        for n in c.nos: n.scale=(.055*k+.004,.035*k+.004,.055*max(.12,k))
    return shot(cam,D,orbit((4.1,0,3.5),.85,4.6,.3),orbit((4.2,0,3.45),1.05,2.9,.15),(3.8,0,3.4),(4.2,-.05,3.45),f,'NAAK BAND',.5,f=2)
def blink(c,k):
    for l in c.lids: l.scale=(.150,.085,.075+.10*k); l.location=(3.61,l.location.y,3.72-.05*k)
def lash(s,cam,D):
    c=base(); A=air(300)
    def f(t,u): A(t); blink(c,max(0,math.sin(t*2.6))**8)
    return shot(cam,D,orbit((3.7,0,3.6),.35,4.4,.4),orbit((3.62,-.3,3.68),.25,2.0,.12),(3.7,0,3.5),(3.62,-.3,3.68),f,'LAMBI PALKEIN',.35,f=2)
def walk(s,cam,D):
    c=base()
    def f(t,u): stride(c.legs,t*1.1); c.root.location=(-1.2+.7*t,0,0)
    return shot(cam,D,(-1,-15,1.2),(4,-19,3.5),(0,0,1.2),(1.6,0,1.2),f,'30% PAANI',.35)
def ayat(s,cam,D):
    c=base(1)
    def f(t,u): stride(c.legs,t*.8,amp=.16); c.root.location=(-.8+.35*t,0,0)
    return shot(cam,D,(4,-15.5,.6),(-1.5,-17.5,1.4),(.8,0,1.6),(.8,0,2.0),f,'SURAH AL-GHASHIYAH 88:17',.12)
def end(s,cam,D):
    c=base(); return shot(cam,D,orbit((1,0,1.2),.2,17.5,3),orbit((3.6,0,3.4),1.05,6.0,.3),(.9,0,1.2),(3.5,0,3.2),lambda t,u:blink(c,max(0,math.sin(t*1.9))**10),f=1.6)
if __name__=='__main__': run(dict(hook=hook,fat=fat,nose=nose,lash=lash,walk=walk,ayat=ayat,end=end),transp=('fat',))

import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
from life import *
def red(): bgset((.10,.02,.04),(.26,.05,.06),(.05,.008,.012),1); lights(1.2,(1,.90,.80),(.75,.80,1)); bokeh([(1,.35,.25)],40,.7,(6,18),(-8,10))
def hook(s,cam,D):
    red(); h=Heart(); return shot(cam,D,orbit((0,0,0),.35,6.4,.6),orbit((0,0,.4),-.1,12.5,.8),(0,0,.1),(0,0,.5),lambda t,u:h.beat(t),lambda u:f'{int(100*ease((u-.3)/.45))*1000:,}',.32)
def pump(s,cam,D):
    dark(); h=Heart(True); C=cells(150); P=bez((-1.05,0,3.6),(-1.0,0,-.5),(.2,0,-1.3),30)+bez((.2,0,-1.3),(.3,0,.5),(.0,.05,1.0),20)+bez((.0,.05,1.0),(.1,.05,3.6),(2.6,.5,1.7),30)
    def f(t,u):
        h.beat(t)
        for i,(o,x,y,z,sp,ph) in enumerate(C): q=((i/150)+t*.20*sp)%1; o.location=P[int(q*(len(P)-1))]+Vector((x*.028,y*.09,z*.06)); o.rotation_euler=(ph+t*2,ph*2+t,0); o.scale=(.62,)*3
    return shot(cam,D,orbit((0,0,.6),-.3,12,.8),orbit((0,0,.4),.35,8.5,.5),(0,0,.7),(.1,0,.5),f,'5+ LITER / MINUTE',.3)
def spark(s,cam,D):
    dark(); h=Heart(True); m=mat('sk',(1,.9,.3),.3,emit=5,ecol=(1,.80,.2)); W=[bez((-.95,-.2,1.3),(-.3,-.2,.7),(-.1,-.2,.25),14)+bez((-.1,-.2,.25),a,b,20) for a,b in(((-.1,-.3,-1.4),(-.9,-.3,-.9)),((-.1,-.3,-2.0),(.9,-.3,-1.2)),((.2,-.3,-1.6),(1.1,-.3,-.3)),((-.4,-.3,-1.2),(-1.2,-.3,-.2)))]; tm=mat('wr',(.9,.65,.1),.4,emit=.6,ecol=(1,.55,.05)); [tube(p,.028,tm,6) for p in W]; B=[(prim('uv_sphere',m,True,segments=12,ring_count=8,radius=1),W[i%4],(i//4)*.05) for i in range(20)]; n=prim('uv_sphere',m,True,(-.95,-.2,1.3),1,segments=20,ring_count=12,radius=1)
    def f(t,u):
        h.beat(t); q=(t*1.2)%1; n.scale=(.10+.14*math.exp(-q*6),)*3
        for o,p,d in B: v=q*1.5-d; o.location=p[min(len(p)-1,max(0,int(v*len(p))))]; o.scale=(.10*(1-d*2.5) if 0<v<1 else .001,)*3
    return shot(cam,D,orbit((0,0,.2),.35,12,.6),orbit((-.1,0,0),-.15,8.0,.4),(0,0,.4),(-.05,0,.2),f,'APNI BIJLI',.2)
def ayat(s,cam,D):
    dusk(); h=Heart(); light('AREA',1300,(1,.82,.65),(3,-10,4),(0,0,0),size=5); prim('uv_sphere',glow('halo',(1,.65,.25),.35),True,(0,1.5,.3),segments=48,ring_count=30,radius=3.6); return shot(cam,D,orbit((0,0,.4),.4,12.5,.2),orbit((0,0,.4),-.35,13.5,.8),(0,0,.6),(0,0,.9),lambda t,u:h.beat(t,56),"SURAH AR-RA'D 13:28",.12)
def end(s,cam,D):
    red(); h=Heart(); return shot(cam,D,orbit((0,0,.4),-.4,13,1.0),orbit((0,0,-.1),.25,7.0,.3),(0,0,.5),(0,0,0),lambda t,u:h.beat(t,64))
if __name__=='__main__': run(dict(hook=hook,pump=pump,spark=spark,ayat=ayat,end=end),transp=('pump','spark'))

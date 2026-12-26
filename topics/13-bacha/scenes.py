import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
from life import *
def cm(): return mat('cell',(1,.62,.52),.18,alpha=.55,spec=.9,emit=.18,ecol=(1,.35,.25))
def nu(): return mat('nuc',(.75,.12,.25),.4,emit=.6,ecol=(1,.15,.3))
def drift(r,h,t,b=1.9): r.rotation_euler=(0,.05*math.sin(t*1.5),.12*math.sin(t)); k=max(0,math.sin(2*math.pi*b*t))**5; h.scale=(.22+.05*k,.60+.03*k,.24+.05*k); return k
def hook(s,cam,D):
    womb(); o=prim('uv_sphere',cm(),True,segments=64,ring_count=40,radius=1.8); n=prim('uv_sphere',nu(),True,(.2,0,.1),1,segments=32,ring_count=20,radius=.58); prim('uv_sphere',glow('zp',(1,.65,.5),.5),True,segments=48,ring_count=30,radius=2.25)
    def f(t,u): k=.03*math.sin(t*3); o.scale=(1+k,1-k,1+k*.5); n.location=(.2+.1*math.sin(t*2),0,.1+.1*math.cos(t*1.7))
    return shot(cam,D,orbit((0,0,0),.3,5.4,.4),orbit((0,0,0),-.2,11.5,1.0),(0,0,0),(0,0,0),f,'1 KHALIYA',.35)
def divide(s,cam,D):
    womb(); m=cm(); nm=nu(); prim('uv_sphere',glow('zp',(1,.65,.5),.4),True,segments=48,ring_count=30,radius=2.5); g=[[(0,0,0)],[(-1,0,0),(1,0,0)],[(-1,-1,-.6),(1,-1,.6),(-1,1,.6),(1,1,-.6)],[(a,b,c) for a in(-1,1) for b in(-1,1) for c in(-1,1)],[(2*math.cos(i*2.4)*math.sqrt(1-(1-2*(i+.5)/28)**2),2*math.sin(i*2.4)*math.sqrt(1-(1-2*(i+.5)/28)**2),2*(1-2*(i+.5)/28)) for i in range(28)]]; Rr=[1.7,1.2,1.0,.86,.62]; Of=[0,.95,.80,.72,.72]; C=[(prim('uv_sphere',m,True,segments=32,ring_count=20,radius=1),prim('uv_sphere',nm,True,segments=16,ring_count=10,radius=1)) for _ in range(28)]; Tm=[.0,.10,.34,.52,.74]
    def f(t,u):
        i=max(j for j in range(5) if u>=Tm[j]); k=ease((u-Tm[i])/.12); pi_=max(0,i-1)
        for j,(o,n) in enumerate(C):
            if j>=len(g[i]): o.scale=n.scale=(.001,)*3; continue
            a=Vector(g[i][j])*Of[i]; b=min((Vector(q)*Of[pi_] for q in g[pi_]),key=lambda q:(q-a).length); p=b.lerp(a,k); r=lerp(Rr[pi_]*.92,Rr[i],k); o.location=n.location=p+Vector((0,0,.03*math.sin(t*3+j))); o.scale=(r,)*3; n.scale=(r*.3,)*3
    return shot(cam,D,orbit((0,0,0),.2,10.5,1.2),orbit((0,0,0),.9,9.5,1.8),(0,0,0),(0,0,0),f,lambda u:'1' if u<.12 else '2' if u<.36 else '4' if u<.54 else '8' if u<.76 else '16, 32...',.05)
def beat(s,cam,D):
    womb(); r,h=embryo(); sac(); m=bsdf(h.data.materials[0])
    def f(t,u): m.inputs['Emission Strength'].default_value=1.2+3*drift(r,h,t)
    return shot(cam,D,orbit((0,0,0),.1,11.5,.8),orbit((.2,0,0),.35,5.2,.3),(0,0,0),(.2,0,0),f,'100+ BAAR / MINUTE',.35)
def hand(s,cam,D):
    womb(); r,h=embryo(); sac(); return shot(cam,D,orbit((.5,0,.2),.6,9,.8),orbit((1.0,-.3,.2),.55,3.3,.3),(.4,0,.1),(1.0,-.3,.2),lambda t,u:drift(r,h,t),'NANHI UNGLIYAN',.4)
def ayat(s,cam,D):
    bgset((.06,.03,.14),(.62,.20,.12),(.12,.03,.03),1); light('AREA',1700,(1,.70,.45),(5,-7,7),(0,0,0),size=5); light('AREA',1700,(1,.45,.30),(-5,8,5),(0,0,0),size=5); bokeh([(1,.65,.30)],70,1.6,(4,18),(-8,10)); r,h=embryo(); sac(); return shot(cam,D,orbit((0,0,0),-.35,11.5,.4),orbit((0,0,0),.45,12.5,1.0),(0,0,.1),(0,0,.4),lambda t,u:drift(r,h,t),"SURAH AL-MU'MINUN 23:14",.10)
def end(s,cam,D):
    womb(); r,h=embryo(); sac(); return shot(cam,D,orbit((0,0,0),.1,12.5,1.0),orbit((.7,0,1.0),.45,5.0,.2),(0,0,0),(.6,0,.9),lambda t,u:drift(r,h,t))
if __name__=='__main__': run(dict(hook=hook,divide=divide,beat=beat,hand=hand,ayat=ayat,end=end),transp=())

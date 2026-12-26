import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
from life import *
def fly(b,t,k=.55): b.flap(t*7,k); b.root.location=(0,0,.25*math.sin(t*7+2)*k); b.root.rotation_euler=(.05*math.sin(t*1.3),-.05,0)
def day():
    bgset((.04,.22,.50),(.35,.58,.70),(.55,.68,.76),1); lights(1.1); cm=mat('cld',(1,1,1),1,emit=.35)
    for _ in range(14): prim('ico_sphere',cm,True,(R.uniform(-16,16),R.uniform(2,24),-7+R.uniform(-1.2,.6)),(R.uniform(2,4.5),R.uniform(2,4),R.uniform(.8,1.6)),subdivisions=3,radius=1)
def hook(s,cam,D):
    day(); b=Bird(); return shot(cam,D,orbit((.6,0,0),.95,5.6,.8),orbit((0,0,0),1.15,11.5,3.2),(.7,0,.1),(-.1,0,0),lambda t,u:fly(b,t),f=2)
def bone(s,cam,D):
    dark(); light('AREA',1100,(1,.93,.85),(4,-9,6),(0,0,0),size=4); m=noisemat('bn',(.74,.62,.44),(.94,.87,.74),3,.5,.4,.04); n=28; V=[]; X=[-7+14*i/40 for i in range(41)]
    for q in(1.6,1.32):
        for x in X:
            k=1+.55*(abs(x)/7)**4
            for j in range(n+1): a=-.25+(math.pi+.5)*j/n; V.append((x,q*k*math.sin(a),q*k*math.cos(a)))
    N=41*(n+1); mesh('bone',V,[(o+i*(n+1)+j,o+i*(n+1)+j+1,o+(i+1)*(n+1)+j+1,o+(i+1)*(n+1)+j) for o in(0,N) for i in range(40) for j in range(n)]+[(i*(n+1)+j,(i+1)*(n+1)+j,N+(i+1)*(n+1)+j,N+i*(n+1)+j) for i in range(40) for j in(0,n)],m,True)
    for i in range(10): x=-5.4+1.2*i; y=.35+.3*(i%2); tube(bez((x,y,-1.42),(x+.35,.4,0),(x+(.95 if i%2 else -.95),y,1.42),12),[.17,.13,.10,.085,.08,.08,.08,.08,.085,.10,.13,.17],m,10)
    return shot(cam,D,(-4.5,-9,2.0),(2.6,-7.2,1.0),(-2.6,.5,0),(1.2,.5,0),None,lambda u:'ANDAR SE KHAALI' if u<.5 else 'NANHE SUTOON',.15,f=2.5)
def feather(s,cam,D):
    day(); b=Bird(); return shot(cam,D,orbit((-.4,-1.8,0),.2,6.0,4.6),orbit((0,0,0),.75,12.0,4.2),(-.3,-1.9,.1),(-.1,0,0),lambda t,u:fly(b,t,.35),'PAR > HADDIYAN',.45)
def air(s,cam,D):
    dark(); b=Bird(xray=True); lm=mat('lung',(1,.35,.30),.4,emit=.7,ecol=(1,.22,.16)); am=mat('airm',(.4,.9,1),.3,emit=2.6,ecol=(.25,.8,1)); [prim('uv_sphere',lm,True,(.05,y*.20,.14),(.36,.13,.19),segments=24,ring_count=16,radius=1) for y in(-1,1)]; P=bez((1.8,0,.2),(.9,0,-.45),(-.8,0,-.16),24)+bez((-.8,0,-.16),(-.9,0,.45),(.1,0,.14),16)+bez((.1,0,.14),(.7,0,.36),(1.5,0,.5),14); B=[prim('uv_sphere',am,True,segments=12,ring_count=8,radius=.05) for _ in range(26)]
    def f(t,u):
        b.flap(t*3,.3)
        for i,o in enumerate(B): o.location=P[int(((i/26+t*.22)%1)*(len(P)-1))]
    return shot(cam,D,orbit((0,0,0),.4,10,1.6),orbit((.2,0,0),-.15,6.6,.8),(0,0,0),(.2,0,.05),f,'HAWA: EK SIMT',.35)
def ayat(s,cam,D):
    dusk(); b=Bird(); C=[clone(b.root) for _ in range(4)]; P=[(-1.9,3.5,1.6),(2.4,5,2.6),(-3.2,8,3.6),(3.2,10,-.6)]
    def f(t,u):
        fly(b,t*.6,.45); b.root.rotation_euler=(0,-.06,.25)
        for i,((r,mp),p) in enumerate(zip(C,P)):
            r.location=Vector(p)+Vector((.25*t,0,.2*math.sin(t*3+i))); r.rotation_euler=(0,-.06,.25); r.scale=(.75,)*3; q=t*4.2+i
            for A,B_,y in b.w: mp[A].rotation_euler=(y*(.12+.45*math.sin(q)),0,0); mp[B_].rotation_euler=(y*(-.10+.40*math.sin(q-.9)),0,0)
    return shot(cam,D,(4.5,-12.5,-1.4),(-1.0,-14.5,.4),(.1,0,.4),(0,0,1.0),f,'SURAH AL-MULK 67:19',.12)
def end(s,cam,D):
    day(); b=Bird(); return shot(cam,D,orbit((0,0,0),.3,13,3.5),orbit((.9,0,.1),1.2,5.2,.3),(0,0,0),(1.0,0,.1),lambda t,u:fly(b,t),f=2)
if __name__=='__main__': run(dict(hook=hook,bone=bone,feather=feather,air=air,ayat=ayat,end=end),transp=('air',))

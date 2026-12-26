import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
from bugs import *
def day(): bgset((.05,.26,.45),(.30,.52,.55),(.16,.10,.05),1); lights()
def boulder(m,r=1.9):
    o=prim('ico_sphere',m,True,subdivisions=5,radius=1)
    for v in o.data.vertices: c=v.co.copy(); v.co=c*r*(1+.16*fbm(c.x*1.1,c.y*1.1,c.z*1.1+3))
    return o
def rock(): return mat('rock',(.5,.45,.38),.85,custom=lambda n,l,p:None,bump=(2.2,.9,.25))
def carry(a,b,t,sp=1):
    a.head.rotation_euler=(0,-.55+.03*math.sin(t*5),0); [setattr(j,'rotation_euler',(0,0,y*.30)) for j,y in a.jaws]; b.location=(3.55,0,2.15+.04*math.sin(t*5)); b.parent=a.root
    for N,y in a.ants: N.rotation_euler=(-y*.35,.5+.08*math.sin(t*4+y),y*.75)
def hook(s,cam,D):
    day(); a=Ant(); soil(); b=boulder(rock())
    def up(t):
        u=ease(t/D); a.walk(t*7); a.root.location=(-.9+.55*t,0,.05+.03*math.sin(t*14)); carry(a,b,t); x=a.root.location.x
        p=Vector((x+4.6,-9.0,.5)).lerp(Vector((x+4.6,-17.5,2.6)),u); look(cam,p,Vector((x+2.0,0,.6)).lerp(Vector((x+1.5,0,.75)),u),34); dof(cam,p,(x+1.5,-.7,.3),.8); return [dict(t=f'{int(1+49*ease((t/D-.35)/.3))} GUNA WAZAN')] if t/D>.35 else []
    return up
def neck(s,cam,D):
    bgset((.006,.010,.030),(.01,.05,.09),(.004,.012,.02),1); a=Ant(xray=True); b=boulder(glow('gb',(.5,.65,.8),.55),1.9); light('AREA',300,(.55,.65,1),(5,-7,8),(0,0,0),size=5); m=mat('nk',(1,.35,.02),.3,emit=1.5,ecol=(1,.30,.02)); j=prim('uv_sphere',m,True,(.95,0,.05),(.20,.24,.24),segments=32,ring_count=20,radius=1); j.parent=a.root
    fib=[tube(bez((.55,.22*math.cos(k*.785),.18+.22*math.sin(k*.785)),(.95,.13*math.cos(k*.785),.05+.13*math.sin(k*.785)),(1.5,.36*math.cos(k*.785),.12+.30*math.sin(k*.785)),12),.028,m,6) for k in range(8)]; [setattr(q,'parent',a.root) for q in fib]; e=bsdf(m)
    def up(t):
        u=t/D; carry(a,b,t); e.inputs['Emission Strength'].default_value=1.1+.6*math.sin(t*5); a_=lerp(-.35,.45,u); v=ease(u*1.7); d=lerp(17,8.0,v); p=Vector((.9+d*math.sin(a_),-d*math.cos(a_),lerp(1.8,1.0,v))); look(cam,p,Vector((1.6,0,.6)).lerp(Vector((1.5,0,.35)),v),36); return [dict(t='3000 GUNA')] if u>.42 else []
    return up
def path(x): return 1.5*math.sin(x*.28)
def line(n,a,scale=.42): return [clone(a.root) for _ in range(n)]
def put(c,a,t,x,y,h,sc,ph=0):
    """one clone of ant a, legs walking"""
    r,m=c; r.location=(x,y,h+1.75*sc); r.scale=(sc,)*3
    for H,yy,p in a.hips: q=m[H]; w=math.sin(ph+p); q.rotation_euler=(0,0,-yy*.26*w)
def trail(s,cam,D):
    day(); a=Ant(hair=False); soil(); C=line(9,a); a.root.location=(0,0,-200); gm=mat('scent',(.2,1,.45),.3,emit=2.6,ecol=(.10,.95,.35)); X=[-9+.42*i for i in range(46)]; B=[prim('ico_sphere',gm,True,(x,path(x)+R.uniform(-.12,.12),-1.55),R.uniform(.07,.12),subdivisions=2,radius=1) for x in X]; fd=mat('sugar',(.95,.93,.88),.35,bump=(9,.7,.08))
    [prim('cube',fd,False,(10.6+dx,path(10.6)+dy,-1.2+dz),(.62,)*3,(0,0,r)) for dx,dy,dz,r in((0,0,0,.2),(1.2,.9,0,.7),(.4,-1.3,0,1.1),(.6,-.1,1.2,.5))]
    def up(t):
        u=t/D
        for i,c in enumerate(C):
            x=-1.5+1.7*t-i*3.0 if i else lerp(-5,9.0,ease(u*1.5)); x=min(x,9.0-i*1.6) if i else x; dy=path(x+.1)-path(x); put(c,a,t,x,path(x),-1.72,.55,t*11+i); c[0].rotation_euler=(0,0,math.atan2(dy,.1))
        lead=lerp(-5,9.0,ease(u*1.5))
        for o,x in zip(B,X): o.hide_render=x>lead-.8; o.location.z=-1.50+.07*math.sin(t*4+x)
        p=Vector((6.5,-8.5,2.6)).lerp(Vector((17.0,-6.5,5.6)),ease(u)); look(cam,p,Vector((-1.5,-.6,-1.5)).lerp(Vector((5.0,.6,-1.5)),ease(u)),32); return [dict(t='KHUSHBU KA RAASTA')] if u>.3 else []
    return up
def antenna(s,cam,D):
    day(); a=Ant(); soil(); gm=mat('scent',(.2,1,.45),.3,emit=2.6,ecol=(.10,.95,.35)); B=[(prim('ico_sphere',gm,True,(0,0,0),R.uniform(.035,.075),subdivisions=2,radius=1),R.random(),R.choice((-1,1)),R.uniform(-1,1),R.uniform(-1,1)) for _ in range(46)]
    def up(t):
        u=t/D
        for N,y in a.ants: N.rotation_euler=(y*.08*math.sin(t*5+y),.16*math.sin(t*4.2+y*1.3)+.10,y*.10*math.sin(t*3.3))
        a.walk(0,0); a.head.rotation_euler=(0,.05*math.sin(t*2),.05*math.sin(t*1.6))
        for o,ph,y,q,w in B: k=(ph+t*.32)%1; e=Vector((3.35,y*1.25,.75)); st=e+Vector((3.2,q*2.4,1.3*w-.2)); o.location=st.lerp(e,k)+Vector((0,.18*math.sin(k*9+q*5),.18*math.cos(k*8+w*5))); o.hide_render=k>.97
        p=Vector((9.4,-6.2,1.0)).lerp(Vector((8.0,-7.4,2.1)),ease(u)); look(cam,p,(2.5,-.05,.45),38); dof(cam,p,(2.4,-.6,.5),1.2); return [dict(t='ANTENNA')] if u>.55 else []
    return up
def pair(s,cam,D):
    day(); a=Ant(); soil(); c,m=clone(a.root); a.root.location=(-2.9,0,0); c.location=(2.9,.25,0); c.rotation_euler=(0,0,math.pi-.08); gm=mat('scent',(.2,1,.45),.3,emit=2.6,ecol=(.10,.95,.35)); B=[(prim('ico_sphere',gm,True,(0,0,0),R.uniform(.03,.07),subdivisions=2,radius=1),R.random(),R.uniform(-.6,.6),R.uniform(-.5,.9)) for _ in range(26)]
    def up(t):
        u=t/D; g=1-ease(u*3)
        for N,y in a.ants: N.rotation_euler=(-y*.35+y*.12*math.sin(t*6+y),.30+.16*math.sin(t*7+y),-y*.10); m[N].rotation_euler=(-y*.35+y*.12*math.sin(t*6.6-y),.30+.16*math.sin(t*6.2+2*y),-y*.10)
        a.root.location.x=-2.9-2.2*g; a.walk(t*7,.22*g)
        for o,ph,q,w in B: k=(ph+t*.4)%1; o.location=(lerp(-1.2,1.2,k),q,.55+w+.2*math.sin(k*7)); o.hide_render=u<.18
        p=Vector((-.8,-13.5,2.6)).lerp(Vector((.8,-10.0,1.7)),ease(u)); look(cam,p,(0,0,.05),34); dof(cam,p,(0,-.4,.2),1.2); return [dict(t='APNI YA PARAYI?')] if u>.35 else []
    return up
def ayat(s,cam,D):
    bgset((.05,.06,.20),(.95,.42,.12),(.20,.10,.04),1); light('AREA',2600,(1,.62,.28),(-7,12,7),(0,0,0),size=5); light('AREA',1500,(1,.80,.60),(7,-10,8),(0,0,0),size=6); a=Ant(hair=False); h=soil((.42,.21,.10),(.17,.07,.03),hole=(0,0,1.7)); C=line(14,a); a.root.location=(0,0,-200); bokeh([(1,.65,.20),(1,.80,.45)],40,2.0,(10,26),(1,16)); prim('uv_sphere',mat('sun',(1,.75,.4),1,emit=7,ecol=(1,.62,.25)),True,(-6,44,9),segments=40,ring_count=24,radius=3.6)
    A=[-math.pi/2+(i*2.39996)%(2*math.pi) for i in range(14)]; Q=[3.0+.62*i for i in range(14)]
    def up(t):
        u=t/D
        for i,c in enumerate(C):
            d=Q[i]-1.55*t; d=max(-.6,d); an=A[i]+.10*math.sin(d); x,y=d*math.cos(an),d*math.sin(an); z=h(x,y); f=.5; z2=h((d-f)*math.cos(an),(d-f)*math.sin(an)); put(c,a,t,x,y,z,.36,t*12+i); c[0].rotation_euler=(0,math.atan2(z-z2,f)*.8,an+math.pi); c[0].hide_render=d<=-.3
            for o in c[1].values(): o.hide_render=d<=.35
        p=Vector((2.6,-11.5,2.2)).lerp(Vector((-2.2,-12.5,4.6)),ease(u)); look(cam,p,(0,.5,lerp(-.4,-.9,u)),32); return [dict(t='SURAH AN-NAML 27:18')] if t>.6 else []
    return up
def end(s,cam,D):
    day(); a=Ant(); soil(); bokeh([(.9,.9,.4),(.5,.8,.3),(1,.8,.5)],26,1.2)
    def up(t):
        u=ease(t/D); an=lerp(.1,1.05,u); d=lerp(13.5,6.4,u)
        for N,y in a.ants: N.rotation_euler=(y*.06*math.sin(t*3+y),.10*math.sin(t*2.6+y),0)
        a.head.rotation_euler=(0,-.10+.04*math.sin(t*2),-.10*math.sin(t*1.3)); p=Vector((d*math.sin(an)+.5,-d*math.cos(an),lerp(3.4,1.0,u))); look(cam,p,Vector((0,0,-.3)).lerp(Vector((1.5,0,.25)),u),36); dof(cam,p,(1.7,-.5,.2),.9); return []
    return up
if __name__=='__main__': run(dict(hook=hook,neck=neck,trail=trail,antenna=antenna,pair=pair,ayat=ayat,end=end),transp=('neck',))

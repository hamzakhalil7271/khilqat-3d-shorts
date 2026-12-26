import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
from bugs import *
def forest(k=1): bgset((.02,.09,.07),(.10,.26,.16),(.02,.05,.03),k); light('AREA',2600,(1,.95,.82),(-7,-12,9),(0,0,0),size=4); light('AREA',2600,(.75,.95,1),(6,9,7),(0,0,0),size=4); bokeh([(.6,.9,.3),(.9,.95,.5),(.3,.7,.4)],46,.9,(10,26),(-14,18))
def silk(e=.35): return mat('silk',(.92,.95,1),.25,emit=e,ecol=(.85,.93,1),spec=1)
def branches():
    m=mat('bark',(.13,.07,.04),.9,bump=(3,1,.25)); tube(bez((-8.5,.4,-11),(-7.0,.4,0),(-9.0,.3,12),24),.55,m,14); tube(bez((8.6,.4,-11),(7.2,.4,1),(8.8,.3,12),24),.5,m,14); tube(bez((-10,.5,9.5),(0,.4,8.4),(10,.5,10),24),.42,m,14)
def hook(s,cam,D):
    forest(); branches(); web(silk(),turns=17); b=Spider(); b.walk(0,0); wm=mat('fe',(.62,.64,.68),.22,1.0)
    def up(t):
        u=ease(t/D); onwall(b,.06*math.sin(t*3),.4,math.pi,.04*math.sin(t*2.2)); b.walk(t*3,.03); p=Vector((3.2,-7.0,-3.6)).lerp(Vector((1.0,-18.0,-.6)),u); look(cam,p,Vector((.1,-1.4,-.9)).lerp(Vector((0,-.4,.1)),u),36); dof(cam,p,(.2,-1.8,-.6),.8); return [dict(t='5 GUNA MAZBOOT')] if t/D>.55 else []
    return up
def silk_(s,cam,D):
    bgset((.006,.010,.030),(.01,.05,.09),(.004,.012,.02),1); b=Spider(xray=True); light('AREA',420,(.55,.65,1),(5,-7,8),(0,0,0),size=5); lm=mat('liq',(1,.50,.05),.12,emit=.8,ecol=(1,.38,.02)); sm=silk(1.3); g=[prim('uv_sphere',lm,True,(-1.75,y*.38,.05),(.62,.24,.30),(0,.25,0),segments=32,ring_count=20,radius=1) for y in(-1,1)]; [tube(bez((-2.25,y*.38,-.10),(-2.9,y*.30,-.25),b.spin,12),.05,lm,10) for y in(-1,1)]; Q=[bez((-2.0,y*.38,.0),(-2.9,y*.30,-.25),b.spin,20) for y in(-1,1)]; B=[prim('uv_sphere',lm,True,segments=14,ring_count=8,radius=1) for _ in range(14)]; T=tube([(0,0,0),(-1,0,0)],[.045,.045],sm,10); T.location=b.spin; hot=prim('uv_sphere',mat('sp',(1,1,1),.3,emit=2.2,ecol=(.9,.95,1)),True,tuple(b.spin),.12,segments=16,ring_count=10,radius=1)
    def up(t):
        u=t/D; L=.2+7.5*ease((u-.30)/.60); T.scale=(L,1,1); T.rotation_euler=(0,-.10,0); T.hide_render=u<.30; hot.scale=(.10+.03*math.sin(t*8),)*3
        for i,o in enumerate(B): k=((i//2)/7+t*.35)%1; o.location=Q[i%2][min(19,int(k*20))]; o.scale=(.085,)*3
        for o in g: o.scale=(.62+.03*math.sin(t*4),.24,.30+.02*math.sin(t*4))
        v=ease(u*1.35); p=Vector((3.6,-16.5,3.4)).lerp(Vector((-5.0,-14.0,1.8)),v); look(cam,p,Vector((-.3,0,-.1)).lerp(Vector((-3.2,0,-.15)),v),36); return [dict(t='MAAYE RESHAM')] if .12<u<.52 else [dict(t='THOS DHAAGA')] if u>=.55 else []
    return up
def mid(o): v=o.data.vertices; return sum((q.co for q in v),Vector())/len(v)
def weave(s,cam,D):
    forest(); branches(); sp,sg=web(silk(),turns=17); b=Spider(); M=[mid(o) for o in sg]; N=len(sg); gm=mat('glue',(1,.85,.45),.05,emit=.7,ecol=(1,.75,.25),spec=1); d=prim('ico_sphere',gm,True,(0,99,0),subdivisions=2,radius=1).data; G=[]
    for i in range(0,N,1):
        o=link(S.objects.new('g',d)); o.location=M[i]+Vector((0,-.02,0)); o.scale=(.055,)*3; G.append(o)
    def up(t):
        u=t/D; k=int(N*(.18+.80*clamp(u/.80)))
        for i,o in enumerate(sg): o.hide_render=i<N-k if False else i>=k
        for i,o in enumerate(G): o.hide_render=i>=k or u<.52
        c=sum((M[min(N-1,max(0,k-j))] for j in range(0,9)),Vector())/9; n=M[min(N-1,k+2)] if k<N-3 else M[N-1]; q=n-c; onwall(b,c.x*.9,c.z*.9,math.atan2(q.x,q.z)); b.walk(t*12,.18); p=Vector((-1.6,-15,-2)).lerp(Vector((1.4,-21,.8)),ease(u)); look(cam,p,(0,-.3,.1),36); return [dict(t='CHIPAKNE WALE DHAAGE')] if u>.52 else []
    return up
def eat(s,cam,D):
    forest(); branches(); sp,old=web(mat('oldsilk',(.55,.52,.45),.7,emit=.05),turns=15,torn=.30,seed=5); sp2,new=web(silk(),turns=17,seed=5); [setattr(o,'location',(0,.02,0)) for o in sp2]; b=Spider(); N,K=len(old),len(new)
    def up(t):
        u=t/D; a=int(N*(1-ease((u-.10)/.42))); k=int(K*ease((u-.60)/.34))
        for i,o in enumerate(old): o.hide_render=i>=a
        for o in sp: o.hide_render=u>.56
        for o in sp2: o.hide_render=u<=.56
        for i,o in enumerate(new): o.hide_render=i>=k
        r=lerp(5.0,.4,ease((u-.10)/.42)) if u<.56 else lerp(.4,5.0,ease((u-.60)/.34)); an=t*2.3; onwall(b,r*math.cos(an),r*math.sin(an),math.atan2(-math.sin(an),math.cos(an))); b.walk(t*13,.2); p=Vector((lerp(-2,2,u),-21,lerp(1,-.6,u))); look(cam,p,(0,-.3,.1),36); return [dict(t='PURANA JAAL')] if u<.50 else [dict(t='NAYA JAAL')] if u>.62 else []
    return up
def dusk():
    bgset((.05,.06,.20),(.95,.42,.12),(.20,.10,.04),1); light('AREA',2600,(1,.62,.28),(-5,9,5),(0,0,0),size=4); light('AREA',1500,(1,.80,.60),(6,-12,6),(0,0,0),size=5); bokeh([(1,.65,.20),(1,.80,.45),(1,.45,.15)],55,2.0,(12,28),(-8,16)); prim('uv_sphere',mat('sun',(1,.75,.4),1,emit=6,ecol=(1,.62,.25)),True,(-5,44,7),segments=40,ring_count=24,radius=3.6)
def dsilk(): return mat('dsilk',(1,.93,.80),.25,emit=.9,ecol=(1,.88,.66),spec=1)
def ayat(s,cam,D):
    dusk(); branches(); sp,sg=web(dsilk(),turns=17,th=.022); P=link(S.objects.new('w',None)); dw=mat('dew',(1,.95,.85),.03,emit=1.0,ecol=(1,.85,.55),spec=1); d=prim('ico_sphere',dw,True,(0,99,0),subdivisions=2,radius=1).data
    for o in sg[::2]: q=link(S.objects.new('d',d)); q.location=mid(o)+Vector((0,-.03,0)); q.scale=(R.uniform(.04,.085),)*3; q.parent=P
    for o in sp+sg: o.parent=P
    b=Spider(); 
    def up(t):
        u=ease(t/D); P.rotation_euler=(.05*math.sin(t*2.1),0,.05*math.sin(t*1.7)); P.location=(0,.18*math.sin(t*2.1),0); onwall(b,0,.4,math.pi,.04*math.sin(t*2),y=.18*math.sin(t*2.1)); b.walk(t*2,.03); p=Vector((3.0,-13,-2.4)).lerp(Vector((-1.6,-20,.2)),u); look(cam,p,(0,-.4,lerp(-.4,.3,u)),35); return [dict(t='SURAH AL-ANKABUT 29:41')] if t>.5 else []
    return up
def fall(s,cam,D):
    dusk(); branches(); sp,sg=web(dsilk(),turns=17,th=.022); Q=[(o,mid(o),R.random(),R.uniform(-1,1)) for o in sg+sp]
    for o,c,_,_ in Q: o.data.transform(Matrix.Translation(-c)); o.location=c
    sm=mat('stick',(.12,.06,.03),.9,bump=(4,.8,.15)); st=tube(bez((-3.2,0,1.3),(0,0,.2),(3.2,0,-1.0),16),[.30-.012*i for i in range(16)],sm,12)
    def up(t):
        u=t/D; h=(u-.22)*D; X=lerp(-9,0,ease(u/.24)); st.location=(X+2.2*max(0,h),-2.0+1.6*ease(u/.24)+.8*max(0,h),6-6*ease(u/.24)-2.2*max(0,h)**2); st.rotation_euler=(.4*t,.9*t,0)
        for o,c,a,b_ in Q:
            q=max(0,h-.06*c.length-.9*a); o.location=c+Vector((1.1*q*(.4+a),1.6*q*b_,-1.7*q*q)); o.rotation_euler=(q*2*b_,q*1.6*a,q*b_)
        p=Vector((-1.4,-19,.6)).lerp(Vector((1.2,-17,-1.0)),ease(u)); look(cam,p,(0,0,lerp(.2,-.8,ease(u))),35); return [dict(t='SAB SE KAMZOR GHAR')] if u>.35 else []
    return up
def end(s,cam,D):
    forest(1.2); b=Spider(); soil((.20,.24,.08),(.07,.05,.02))
    def up(t):
        u=ease(t/D); a=lerp(.55,1.38,u); d=lerp(13.5,6.6,u); b.walk(t*2,.02); p=Vector((d*math.sin(a),-d*math.cos(a),lerp(3.4,.9,u))); look(cam,p,Vector((-.4,0,-.2)).lerp(Vector((1.0,0,.12)),u),38); dof(cam,p,(1.2,-.15,.3),.9); return []
    return up
if __name__=='__main__': run(dict(hook=hook,silk=silk_,weave=weave,eat=eat,ayat=ayat,fall=fall,end=end),transp=('silk',))

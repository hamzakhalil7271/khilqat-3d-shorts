import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
from bugs import *
def kitchen(): bgset((.03,.16,.24),(.14,.38,.42),(.10,.06,.04),1); lights(1.0)
def roti(z=-1.75):
    """a flat bread with toasted spots, on a plate"""
    def f(n,l,p):
        tc=n.new('ShaderNodeTexCoord'); a=n.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=.55; a.inputs['Detail'].default_value=7; a.inputs['Roughness'].default_value=.6; l.new(tc.outputs['Object'],a.inputs['Vector']); r=n.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.30; e[0].color=(.20,.075,.02,1); e[1].position=.52; e[1].color=(.86,.56,.27,1); q=e.new(.41); q.color=(.60,.30,.10,1); l.new(a.outputs[0],r.inputs[0]); l.new(r.outputs[0],p.inputs['Base Color']); b_=n.new('ShaderNodeTexNoise'); b_.inputs['Scale'].default_value=3; b_.inputs['Detail'].default_value=8; l.new(tc.outputs['Object'],b_.inputs['Vector']); b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.8; b.inputs['Distance'].default_value=.22; l.new(b_.outputs[0],b.inputs['Height']); l.new(b.outputs[0],p.inputs['Normal'])
    m=mat('roti',(.8,.5,.25),.85,custom=f,spec=.2); n,k=60,120; V=[];F=[]
    for i in range(n+1):
        for j in range(k): a=2*math.pi*j/k; r=13*i/n*(1+.02*math.sin(a*5)); x,y=r*math.cos(a),r*math.sin(a); V.append((x,y,z+.34*fbm(x*.22,y*.22,2)*min(1,max(0,(r-3)/4))-(.8 if i==n else 0)))
    F=[(i*k+j,(i+1)*k+j,(i+1)*k+(j+1)%k,i*k+(j+1)%k) for i in range(n) for j in range(k)]; mesh('roti',V,F,m,True); prim('cylinder',mat('plate',(.80,.84,.88),.18,spec=.8),True,(0,0,z-.75),vertices=120,radius=19,depth=.4); prim('plane',mat('tbl',(.16,.07,.03),.5,bump=(1,.3,.05)),loc=(0,0,z-1),size=160)
def hook(s,cam,D):
    kitchen(); b=Fly(); roti()
    def up(t):
        u=ease(t/D); b.walk(t*8,.20*(t<D*.5)); b.root.location=(-.8+.5*min(t,D*.5),0,0); b.prob.rotation_euler=(0,.12*math.sin(t*6),0); p=Vector((5.2,-4.4,.4)).lerp(Vector((7.4,-12.6,3.2)),u); look(cam,p,Vector((1.1,0,-.3)).lerp(Vector((-.2,0,-.5)),u),36); dof(cam,p,(1.2,-.6,-.1),.6); return []
    return up
def feet(s,cam,D):
    kitchen(); b=Fly(); roti(); hm=mat('taste',(1,.55,.05),.4,emit=.3,ecol=(1,.45,.02)); e=bsdf(hm)
    for H,y,ph in b.hips:
        if y<0:
            for o in[H.children[-1]] if False else [q for q in H.children if q.type=='MESH'][-1:]: hairs(o,hm,230,.24,.011,(0,0,-.35))
    gm=mat('tdot',(1,.6,.1),.3,emit=3,ecol=(1,.5,.03)); B=[(prim('ico_sphere',gm,True,(0,0,0),.035,subdivisions=2,radius=1),R.random(),R.uniform(-.35,.35),R.uniform(-.35,.35)) for _ in range(34)]; f=Vector((2.0,-2.05,-1.6)); k=Vector((1.55,-1.85,-1.05))
    def up(t):
        u=t/D; e.inputs['Emission Strength'].default_value=.5+1.6*ease((u-.25)/.2)*(.7+.3*math.sin(t*7))
        for o,ph,x,y in B: q=(ph+t*.45)%1; o.location=(f+Vector((x,y,-.1))).lerp(k+Vector((x*.2,y*.2,.35)),q); o.hide_render=u<.25
        p=Vector((6.4,-7.4,1.4)).lerp(Vector((4.6,-5.4,-.55)),ease(u*1.5)); look(cam,p,Vector((.9,-.6,-.4)).lerp(Vector((1.72,-1.9,-1.15)),ease(u*1.5)),42); dof(cam,p,(1.9,-2,-1.4),1.0); return [dict(t='PAIRON SE ZAAIQA')] if u>.35 else []
    return up
def spit(s,cam,D):
    kitchen(); b=Fly(); roti(); sm=mat('spit',(.70,.88,.62),.05,emit=.10,ecol=(.5,.8,.4),spec=1,alpha=.80); pool=prim('uv_sphere',sm,True,segments=40,ring_count=22,radius=1); dr=[prim('uv_sphere',sm,True,segments=18,ring_count=12,radius=1) for _ in range(5)]; cm=mat('crumb',(.80,.50,.22),.8,bump=(5,.8,.1)); cr=[]
    for i in range(16): a=R.random()*6.28; d=R.uniform(.1,.95); o=prim('ico_sphere',cm,True,(1.75+d*math.cos(a),d*math.sin(a),-1.68),1,subdivisions=3,radius=1); cr.append((o,R.uniform(.10,.20)))
    def up(t):
        u=t/D; suck=ease((u-.68)/.28); g=ease((u-.18)/.30); r=1.15*g*(1-.72*suck); pool.scale=(max(.01,r),max(.01,r*.85),max(.01,.16*g*(1-.5*suck))); pool.location=(1.75,0,-1.74)
        b.prob.rotation_euler=(0,-.10+.06*math.sin(t*9)*(suck>0),0); b.prob.scale=(1,1,1.0+.12*ease(u*4)+.05*math.sin(t*10)*(suck>0)); b.root.rotation_euler=(0,.05,0)
        for i,o in enumerate(dr): q=(t*1.5+i/5)%1; o.hide_render=not(.10<u<.45); o.location=(1.66,0,-1.45-.3*q); o.scale=(.07,.07,.10)
        for o,r_ in cr: q=r_*(1-ease((u-.35)/.30)); o.hide_render=q<.01; o.scale=(max(.001,q),)*3
        p=Vector((6.6,-5.6,.3)).lerp(Vector((5.2,-4.6,.0)),ease(u)); look(cam,p,(1.6,0,lerp(-.75,-1.0,u)),44); dof(cam,p,(1.7,-.4,-1.3),1.0); return [dict(t='THOOK')] if .15<u<.42 else [dict(t='GHUL GAYA')] if .42<=u<.68 else [dict(t='CHOOS LIYA')] if u>=.68 else []
    return up
def eye(s,cam,D):
    bgset((.03,.10,.14),(.10,.26,.30),(.05,.05,.04),1); lights(1.1); b=Fly(); roti(); m=mat('lens',(.26,.012,.006),.08,spec=1,emit=.02,ecol=(1,.1,.02)); d=prim('ico_sphere',m,True,(0,99,0),subdivisions=2,radius=1).data; C=Vector((1.40,-.44,.10)); E=Matrix.Rotation(-.10,3,'Z')@Matrix.Rotation(-.15,3,'X'); N=3400; P=link(S.objects.new('lp',None))
    for i in range(N):
        z=1-2*(i+.5)/N; r=math.sqrt(1-z*z); a=i*2.39996; n=Vector((r*math.cos(a),z,r*math.sin(a)))
        if n.y>.35: continue
        o=link(S.objects.new('l',d)); o.location=C+E@Vector((n.x*.42,n.y*.36,n.z*.60)); o.scale=(.0205,)*3; o.parent=P
    e=bsdf(m)
    def up(t):
        u=t/D; v=ease(u*1.25); e.inputs['Emission Strength'].default_value=.02+.05*max(0,math.sin(t*3))*v; p=Vector((6.0,-6.4,1.4)).lerp(Vector((2.35,-2.35,.55)),v); look(cam,p,Vector((.9,0,-.1)).lerp(Vector((1.44,-.62,.14)),v),44); dof(cam,p,(1.48,-.76,.14),2.2); return [dict(t=f'{int(30*ease((u-.3)/.4))*100}+ AANKHEIN')] if u>.32 else []
    return up
def wings(s,cam,D):
    kitchen(); b=Fly(fly=True); prim('plane',mat('tbl2',(.16,.07,.03),.5,bump=(1,.3,.05)),loc=(0,0,-6),size=160); bokeh([(1,.8,.5),(.8,.9,1)],36,1.6,(10,24),(-4,12)); 
    gh=[]
    for w,y in list(b.wings):   # faint copies of the wing smear the beat
        for k in range(3): c=w.copy(); link(c); c.parent=b.root; gh.append((c,y,.45+.5*k))
    def up(t):
        u=t/D; b.flap(t*47,.95); [setattr(c,'rotation_euler',(y*(.22+.95*math.sin(t*47-q)),.45*math.cos(t*47-q),y*.18)) for c,y,q in gh]; b.root.location=(.25*math.sin(t*2),.15*math.sin(t*3),.3+.22*math.sin(t*2.6)); b.root.rotation_euler=(.06*math.sin(t*2.3),-.15,.05*math.sin(t*1.7)); a=lerp(.75,1.30,u); d=lerp(10.5,14.0,ease(u)); p=Vector((d*math.sin(a),-d*math.cos(a),4.2)); look(cam,p,(0,0,.35),36); dof(cam,p,(1,-.4,.3),1.0); return [dict(t=f'{int(20*ease((u-.25)/.4))*10}+ / SECOND')] if u>.28 else []
    return up
def ayat(s,cam,D):
    bgset((.05,.06,.20),(.95,.42,.12),(.20,.10,.04),1); light('AREA',1700,(1,.62,.28),(-5,8,5),(0,0,0),size=4); light('AREA',1000,(1,.80,.60),(6,-8,5),(0,0,0),size=5); b=Fly(); soil((.42,.21,.10),(.17,.07,.03)); bokeh([(1,.65,.20),(1,.80,.45),(1,.45,.15)],55,2.2,(12,28),(0,16)); prim('uv_sphere',mat('sun',(1,.75,.4),1,emit=7,ecol=(1,.62,.25)),True,(-6.5,44,9),segments=40,ring_count=24,radius=3.4)
    def up(t):
        u=ease(t/D); p=Vector((5.0,-10.8,.5)).lerp(Vector((-1.4,-12.4,1.0)),u); look(cam,p,(-.2,0,lerp(.2,.8,u)),34); dof(cam,p,(.6,-.6,0),.9); b.walk(0,0); H=[h for h in b.hips if h[0].location.x>.4]; [setattr(h[0],'rotation_euler',(0,.10*math.sin(t*9+h[1]),-h[1]*.12*max(0,math.sin(t*1.4)))) for h in H]; return [dict(t='SURAH AL-HAJJ 22:73')] if t>.6 else []
    return up
def end(s,cam,D):
    bgset((.03,.22,.40),(.12,.42,.50),(.10,.30,.06),1); lights(); b=Fly(); roti(); bokeh([(.9,.9,.4),(1,.8,.5)],26,1.2)
    def up(t):
        u=ease(t/D); a=lerp(.15,1.25,u); d=lerp(13,6.0,u); p=Vector((d*math.sin(a),-d*math.cos(a),lerp(3.8,.8,u))); look(cam,p,Vector((-.3,0,-.4)).lerp(Vector((1.2,0,0)),u),36); dof(cam,p,(1.5,-.4,.1),.8); b.prob.rotation_euler=(0,.10*math.sin(t*5),0); return []
    return up
if __name__=='__main__': run(dict(hook=hook,feet=feet,spit=spit,eye=eye,wings=wings,ayat=ayat,end=end),transp=('wings',))

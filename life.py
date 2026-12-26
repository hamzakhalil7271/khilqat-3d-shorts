"""models for topics 06+: soft bodies made by blending simple shapes, plus shared shot helpers"""
from bugs import *
def blend(obs,vox=.09,m=None,it=8,hold=True):
    """voxel-merge shapes into one smooth body"""
    o=join(obs); o.data.materials.clear(); a=o.modifiers.new('r','REMESH'); a.mode='VOXEL'; a.voxel_size=vox; a.use_smooth_shade=True; b=o.modifiers.new('s','SMOOTH'); b.factor=.6; b.iterations=it
    dg=bpy.context.evaluated_depsgraph_get(); me=S.meshes.new_from_object(o.evaluated_get(dg)); q=link(S.objects.new('body',me)); S.objects.remove(o); me.materials.clear(); me.materials.append(m) if m else None; return q
def ell(c,r,rot=(0,0,0)): return prim('uv_sphere',None,True,c,r,rot,segments=36,ring_count=24,radius=1)
def cap_tube(P,r,n=16): return tube(P,r,None,n)
def empty(n='e',loc=(0,0,0),par=None): o=link(S.objects.new(n,None)); o.location=loc; o.parent=par; return o
def noisemat(name,a,b,sc=3,rough=.6,bump=.4,dist=.06,spec=.4,det=6,lo=.35,hi=.65,**k):
    def f(n,l,p):
        tc=n.new('ShaderNodeTexCoord'); t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=sc; t.inputs['Detail'].default_value=det; l.new(tc.outputs['Object'],t.inputs['Vector']); r=n.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=lo; e[1].position=hi; e[0].color=(*a,1); e[1].color=(*b,1); l.new(t.outputs[0],r.inputs[0]); l.new(r.outputs[0],p.inputs['Base Color']); q=n.new('ShaderNodeBump'); q.inputs['Strength'].default_value=bump; q.inputs['Distance'].default_value=dist; l.new(t.outputs[0],q.inputs['Height']); l.new(q.outputs[0],p.inputs['Normal'])
    return mat(name,b,rough,custom=f,spec=spec,**k)
def orbit(C,a,d,h): return Vector(C)+Vector((d*math.sin(a),-d*math.cos(a),h))
def shot(cam,D,p0,p1,q0,q1,anim=None,tag=None,t0=.3,lens=36,f=None,spd=1):
    p0,p1,q0,q1=map(Vector,(p0,p1,q0,q1))
    def up(t):
        u=t/D; v=ease(u*spd); p=p0.lerp(p1,v); q=q0.lerp(q1,v); look(cam,p,q,lens)
        if f: dof(cam,p,q,f)
        if anim: anim(t,u)
        x=tag(u) if callable(tag) else tag; return [dict(t=x)] if x and u>=t0 else []
    return up
def sky(): bgset((.05,.26,.45),(.30,.52,.55),(.16,.10,.05),1); lights()
def dark(): bgset((.006,.010,.030),(.01,.05,.09),(.004,.012,.02),1); light('AREA',700,(.55,.65,1),(5,-7,8),(0,0,0),size=5)
def dusk(sun=(-6,44,9),sz=3.6): bgset((.05,.06,.20),(.95,.42,.12),(.20,.10,.04),1); light('AREA',2600,(1,.62,.28),(-6,9,6),(0,0,0),size=5); light('AREA',1700,(1,.82,.64),(7,-10,7),(0,0,0),size=6); bokeh([(1,.65,.20),(1,.80,.45)],45,2.0,(12,28),(0,18)); prim('uv_sphere',mat('sun',(1,.75,.4),1,emit=7,ecol=(1,.62,.25)),True,sun,segments=40,ring_count=24,radius=sz)
def studio(): bgset((.02,.10,.16),(.07,.26,.34),(.02,.04,.06),1); lights(1.1)
def sea(): bgset((.05,.42,.60),(.01,.13,.26),(.002,.02,.05),1); light('AREA',5200,(.55,.90,1),(0,-4,16),(0,0,0),size=12); light('AREA',1500,(.4,.7,1),(8,-14,2),(0,0,0),size=8); bokeh([(.6,.9,1)],50,.5,(-6,24),(-9,12))
def dunes(): 
    m=noisemat('sand',(.62,.36,.15),(.80,.52,.25),.5,.95,.5,.10,.1); b=bsdf(m); b.inputs['Emission Color'].default_value=(.80,.40,.14,1); b.inputs['Emission Strength'].default_value=.26; return grid(200,200,90,90,lambda x,y:-1.78+.6*math.sin(x*.16+1.2*math.sin(y*.11))*min(1,max(0,(abs(y)+abs(x)*.3-4)/9))+.05*fbm(x*.4,y*.4),m)
def leg4(par,x,y,z,pts,rad,m,foot=None,vox=.08,hm=None):
    """one leg, blended, swinging from an empty at the hip"""
    H=empty('hip',(x,y,z),par); o=[cap_tube([Vector(p)-Vector((x,y,z)) for p in pts],rad)]
    if foot: o.append(ell(Vector(foot[0])-Vector((x,y,z)),foot[1]))
    b=blend(o,vox,m,6); b.parent=H
    if hm: hairs(b,hm,900,.07,.004,(0,0,-.5))
    return H
def stride(L,t,sp=3.2,amp=.24):
    for H,ph in L: H.rotation_euler=(0,amp*math.sin(t*sp+ph),0)
class Camel:
    def __init__(s,xray=False):
        r=s.root=empty('camel'); G=glow('cx',(.06,.42,1),.5) if xray else None; m=G or noisemat('fur',(.32,.16,.06),(.58,.34,.15),2.6,.9,.5,.05,.15); hm=None if xray else mat('fh',(.62,.39,.18),.8); dk=G or mat('hoof',(.12,.07,.04),.6)
        nk=bez((1.35,0,1.95),(2.75,0,.75),(3.25,0,3.35),16); b=blend([ell((0,0,1.95),(1.85,.78,.88)),ell((1.05,0,1.85),(.85,.70,.90)),ell((-1.1,0,2.0),(.85,.68,.80)),ell((-.05,0,2.45),(1.25,.58,.62)),ell((-.08,0,2.95),(.72,.42,.82)),cap_tube(nk,[.60-.022*i for i in range(16)]),ell((3.55,0,3.55),(.55,.30,.34),(0,.12,0)),ell((4.05,0,3.42),(.40,.22,.22),(0,.10,0)),ell((4.10,0,3.22),(.28,.17,.12)),ell((3.40,.27,3.95),(.08,.09,.20)),ell((3.40,-.27,3.95),(.08,.09,.20))],.055,m,5); b.parent=r; s.body=b
        if hm: hairs(b,hm,7000,.07,.004,(-.5,0,-.4)); hairs(b,mat('fh2',(.34,.17,.07),.8),1500,.09,.005,(-.3,0,.2),lambda c:c.z>3.35 and c.x<1 or (c.x>1.6 and c.x<3 and c.z<1.7))
        ey=mat('cey',(.012,.007,.005),.06,spec=1); s.lids=[]; s.nos=[]
        for y in(-1,1):
            for o in[prim('uv_sphere',G or ey,True,(3.62,y*.255,3.66),(.115,.075,.10),segments=24,ring_count=16,radius=1)]: o.parent=r
            l=prim('uv_sphere',m,True,(3.61,y*.262,3.72),(.150,.085,.075),segments=24,ring_count=14,radius=1); l.parent=r; s.lids.append(l)
            for k in range(13): a=-1.1+2.2*k/12; o=tube(bez((3.62+.13*math.sin(a),y*.335,3.70),(3.62+.17*math.sin(a),y*.44,3.70),(3.62+.20*math.sin(a),y*.50,3.77),6),[.010,.009,.008,.007,.005,.002],dk,5); o.parent=r
            n=prim('uv_sphere',G or mat('nst',(.03,.015,.01),.8),True,(4.37,y*.115,3.50),(.055,.035,.055),(0,.5,y*.5),segments=16,ring_count=10,radius=1); n.parent=r; s.nos.append(n)
        t=tube(bez((-1.85,0,2.2),(-2.3,0,1.7),(-2.2,0,.75),12),[.10]*9+[.12,.14,.03],m,10); t.parent=r
        s.legs=[(leg4(r,x,y*.42,1.6,[(x,y*.34,1.65),(x+.05,y*.42,.9),(x+k,y*.44,.05),(x+.02,y*.44,-.8),(x+.02,y*.44,-1.55)],[.33,.29,.20,.13,.13],m,((x+.10,y*.44,-1.63),(.25,.19,.11)),hm=hm),ph) for x,k in((1.15,.06),(-1.2,-.12)) for y,ph in((-1,0 if x>0 else 1.6),(1,math.pi if x>0 else 4.7))]
class Elephant:
    def __init__(s,xray=False):
        r=s.root=empty('eleph'); G=glow('ex',(.06,.42,1),.5) if xray else None; m=s.m=G or noisemat('ehide',(.13,.115,.105),(.30,.275,.255),3.2,.85,1.0,.10,.25,10); iv=G or mat('ivory',(.90,.82,.66),.3); pk=G or noisemat('ear',(.20,.16,.145),(.36,.29,.265),2,.85,.7,.08,.2)
        b=blend([ell((0,0,1.95),(2.15,1.25,1.35)),ell((1.35,0,2.05),(1.1,1.10,1.25)),ell((-1.35,0,1.85),(1.05,1.10,1.25)),ell((2.55,0,2.75),(.95,.78,.95)),ell((2.45,.32,3.30),(.55,.42,.45)),ell((2.45,-.32,3.30),(.55,.42,.45)),ell((3.05,0,2.25),(.60,.50,.70)),ell((2.75,0,1.80),(.45,.36,.28))],.075,m,8); b.parent=r; s.body=b
        ey=mat('eey',(.02,.012,.008),.08,spec=1)
        for y in(-1,1):
            o=prim('uv_sphere',G or ey,True,(3.17,y*.60,2.78),(.10,.06,.09),segments=20,ring_count=12,radius=1); o.parent=r; o=prim('uv_sphere',m,True,(3.15,y*.60,2.86),(.17,.09,.08),segments=20,ring_count=12,radius=1); o.parent=r
            t=tube(bez((3.25,y*.36,1.95),(3.9,y*.62,1.10),(4.55,y*.50,1.45),18),[.13-.0065*i for i in range(18)],iv,14); t.parent=r
            E_=empty('ear',(2.15,y*.70,2.95),r); nx,ny=16,12; V=[]; 
            for i in range(nx+1):
                for j in range(ny+1): u=i/nx; v=j/ny; h=(1.0+.62*math.sin(math.pi*min(1,u*1.05)))*(1-.45*max(0,u-.6)); q_=math.sqrt(max(0,1-(2*u-1)**2*.92)); V.append((-1.45*u+.06*math.sin(v*6),y*(.10+.85*u*(1-.3*u)+.06*math.sin(v*9+u*5)),-.15+(.95-1.95*v)*(.35+.65*q_)-.35*u*v))
            q=mesh('ear',V,[(i*(ny+1)+j,i*(ny+1)+j+1,(i+1)*(ny+1)+j+1,(i+1)*(ny+1)+j) for i in range(nx) for j in range(ny)],pk,True); md=q.modifiers.new('t','SOLIDIFY'); md.thickness=.06; sub(q,1); q.parent=E_; s.ears=getattr(s,'ears',[])+[(E_,y)]
        t=tube(bez((-2.25,0,2.4),(-2.7,0,1.8),(-2.55,0,.5),12),[.10,.09,.08,.07,.06,.06,.05,.05,.05,.08,.10,.02],m,8); t.parent=r
        s.legs=[(leg4(r,x,y*.68,1.5,[(x,y*.68,1.9),(x,y*.70,.8),(x+k,y*.70,-.3),(x,y*.70,-1.30),(x,y*.70,-1.72)],[.62,.52,.42,.40,.44],m,None,.085),ph) for x,k in((1.35,.05),(-1.4,-.08)) for y,ph in((-1,0 if x>0 else 1.6),(1,math.pi if x>0 else 4.7))]; s.tk=None; s.trunk()
    def trunk(s,tip=(4.05,0,-1.0),mid=(4.15,0,.9),curl=(4.45,0,-1.35)):
        a=bez((3.35,0,2.35),mid,tip,22)+bez(tip,Vector(tip)*.5+Vector(curl)*.5+Vector((0,0,-.12)),curl,8)[1:]; n=len(a); rd=[(.43-.29*(i/(n-1))**.75)*(1+.035*(i%2)) for i in range(n)]
        if s.tk: S.objects.remove(s.tk)
        s.tk=tube(a,rd,s.m,20); sub(s.tk,1); s.tk.parent=s.root; return a[-1]
class Whale:
    """length ~13 along x, head +x"""
    def __init__(s,xray=False):
        r=s.root=empty('whale'); G=glow('wx',(.06,.42,1),.55) if xray else None
        def f(n,l,p):
            tc=n.new('ShaderNodeTexCoord'); t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=1.6; t.inputs['Detail'].default_value=10; l.new(tc.outputs['Object'],t.inputs['Vector']); q=n.new('ShaderNodeValToRGB'); e=q.color_ramp.elements; e[0].position=.36; e[1].position=.66; e[0].color=(.045,.10,.155,1); e[1].color=(.20,.32,.40,1); l.new(t.outputs[0],q.inputs[0]); l.new(q.outputs[0],p.inputs['Base Color']); w=n.new('ShaderNodeTexWave'); w.bands_direction='Y'; w.inputs['Scale'].default_value=2.4; l.new(tc.outputs['Object'],w.inputs['Vector']); sp=n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Object'],sp.inputs[0]); a=n.new('ShaderNodeMapRange'); a.inputs[1].default_value=-.25; a.inputs[2].default_value=-.55; l.new(sp.outputs[2],a.inputs[0]); c=n.new('ShaderNodeMapRange'); c.inputs[1].default_value=-.5; c.inputs[2].default_value=.8; l.new(sp.outputs[0],c.inputs[0]); g=n.new('ShaderNodeMath'); g.operation='MULTIPLY'; l.new(a.outputs[0],g.inputs[0]); l.new(c.outputs[0],g.inputs[1]); h=n.new('ShaderNodeMath'); h.operation='MULTIPLY'; l.new(g.outputs[0],h.inputs[0]); l.new(w.outputs[1],h.inputs[1]); b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=1; b.inputs['Distance'].default_value=.16; l.new(h.outputs[0],b.inputs['Height']); l.new(b.outputs[0],p.inputs['Normal'])
        m=G or mat('whide',(.1,.2,.3),.42,custom=f,spec=.6); n=60; ax=[];rd=[]
        for i in range(n+1): u=i/n; ax.append((6.2-12.0*u,0,.10*math.sin(u*3)-.05)); rd.append(max(.05,1.28*min(1,(u/.30))**.55*(1-max(0,(u-.42)/.58)**1.25*.90)))
        b=tube(ax,rd,None,48)
        for v in b.data.vertices:
            x,y,z=v.co; k=clamp((x-1)/5); v.co=(x,y*(1+.10*k),z*(1-.30*k)-.18*k*(z<0))
        fl=[ell((-5.95,y*1.15,.0),(.55,1.25,.075),(0,0,y*.42)) for y in(-1,1)]; pf=[ell((2.3,y*1.65,-.75),(.42,1.15,.10),(y*-.45,0,y*.55)) for y in(-1,1)]; dl=ell((-3.6,0,.62),(.42,.07,.30),(0,-.5,0)); q=blend([b]+fl+pf+[dl],.085,m,5); q.parent=r; s.body=q; s.base=[v.co.copy() for v in q.data.vertices]
        ey=mat('wey',(.01,.01,.012),.08,spec=1); lip=mat('lip',(.02,.04,.06),.6)
        for y in(-1,1):
            o=prim('uv_sphere',G or ey,True,(3.55,y*1.225,-.24),(.10,.05,.08),segments=18,ring_count=12,radius=1); o.parent=r
            if False: P=[]; [P.append(max((v for v in s.base if abs(v.x-x)<.10 and abs(v.z-z)<.12 and v.y*y>0),key=lambda v:abs(v.y),default=None)) for x,z in[(6.0-.2*i,-.04-.013*i) for i in range(12)]]; P=[p*1.004 for p in P if p]; o=tube(P,.022,lip,6) if len(P)>3 else None; (setattr(o,'parent',r) if o else None)
    def swim(s,t,k=1):
        me=s.body.data; a=np.empty(len(s.base)*3,np.float32)
        if not hasattr(s,'B'): s.B=np.array([tuple(v) for v in s.base],np.float32)
        A=s.B.copy(); w=np.clip((1.5-A[:,0])/7.5,0,1)**1.7; A[:,2]+=1.1*k*w*np.sin(t*2.0+A[:,0]*.25); me.vertices.foreach_set('co',A.ravel()); me.update()
class Bird:
    """head +x, wings along y; stand=True folds the wings"""
    def __init__(s,crow=False,stand=False,xray=False):
        r=s.root=empty('bird'); G=glow('brx',(.06,.42,1),.5) if xray else None; c1,c2=((.010,.010,.016),(.035,.038,.06)) if crow else ((.30,.17,.09),(.72,.58,.42)); m=G or noisemat('plm',c1,c2,5,.45 if crow else .7,.5,.04,.7 if crow else .3); fm=s.fm=G or mat('fth',c1 if crow else (.26,.15,.08),.38 if crow else .65,bump=(18,.35,.02),spec=.7 if crow else .3); f2=G or mat('fth2',c2 if crow else (.62,.46,.30),.4 if crow else .7,bump=(18,.35,.02)); bk=G or mat('beak',(.02,.02,.022) if crow else (.75,.48,.10),.28); ey=mat('bey',(.008,.006,.005),.05,spec=1)
        hz=.75 if stand else .22; b=blend([ell((0,0,0),(1.25,.58,.56),(0,-.35 if stand else -.05,0)),ell((.65,0,.22 if stand else .05),(.62,.50,.50)),ell((1.05,0,.48 if stand else .12),(.45,.38,.40)),ell((1.35,0,hz),(.44,.37,.38))],.05,m,6); b.parent=r; s.body=b
        if not xray: [hairs(b,q_,n_,.13,.022,(-2.6,0,-.1)) for q_,n_ in((fm,3000),(f2,2600))]
        for y in(-1,1): o=prim('uv_sphere',G or ey,True,(1.52,y*.31,hz+.08),(.075,.05,.075),segments=20,ring_count=12,radius=1); o.parent=r
        bl=.80 if crow else .42
        for dz,k in((.05,1),(-.05,.85)): o=tube(bez((1.65,0,hz+dz),(1.65+bl*.6*k,0,hz+dz+.05),(1.70+bl*k,0,hz-.10),10),[.17-.0175*i for i in range(10)],bk,14); o.parent=r; o.scale=(1,.75,1); s.bill=o
        def feather(L,w,mm,par,loc,rz,ry=0,rx=0):
            V=[];n=10
            for i in range(n+1): u=i/n; h=w*(math.sin(math.pi*(.10+.80*u**.8))**.6)*(1 if u<.9 else .72); V+=[(-L*u,-h,-.03*u),(-L*u,0,.025-.05*u*u),(-L*u,h*.8,-.03*u)]
            o=mesh('f',V,[(3*i+j,3*i+j+1,3*i+j+4,3*i+j+3) for i in range(n) for j in range(2)],mm,True); o.parent=par; o.location=loc; o.rotation_euler=(rx,ry,rz); return o
        for i in range(9): a=(i-4)*(.045 if stand else .14); feather(1.35,.15,fm if i%2 else f2,r,(-1.0,a*.5,(-.42 if stand else -.02)+.012*(4-abs(i-4))),-a,-.35 if stand else 0)
        s.w=[]
        for y in(-1,1):
            if stand:
                for row,(n,L,x0,z0,mm) in enumerate(((9,1.75,.15,-.02,fm),(8,1.05,.38,.12,f2),(7,.62,.55,.25,fm))):
                    for i in range(n): u=i/n; feather(L*(.75+.4*u),.13,mm,r,(x0-.05*i,y*(.60+.012*row+.008*i-.10*u),z0+.26-.075*i-.10*row),y*.07,-.38+.05*u,y*(1.25))
                continue
            A=empty('wa',(.45,y*.35,.18),r); a_=tube([(0,0,0),(.12,y*.75,.02),(.02,y*1.45,0)],[.16,.13,.10],m,12); a_.parent=A; B_=empty('wb',(.02,y*1.45,0),A); b_=tube([(0,0,0),(-.02,y*.6,0),(-.35,y*1.35,0)],[.10,.075,.03],m,12); b_.parent=B_
            for i in range(12): u=i/11; feather(1.25-.12*u,.17,fm if i%2 else f2,A,(.05,y*(.10+1.42*u),-.03+.004*i),-y*.05*u)
            for i in range(11): u=i/10; feather(.70,.13,f2 if i%2 else fm,A,(.08,y*(.10+1.42*u),.045+.003*i),0)
            for i in range(10): u=i/9; feather(1.30+.62*u,.15,fm,B_,(-.04-.28*u,y*(.06+1.25*u),-.03+.005*i),-y*(.10+1.18*u))
            for i in range(8): u=i/7; feather(.62,.11,f2,B_,(-.02-.24*u,y*(.06+1.1*u),.035+.004*i),-y*(.10+.95*u))
            s.w.append((A,B_,y))
        if stand:
            lm=G or mat('bleg',(.03,.03,.03) if crow else (.7,.4,.12),.5)
            for y in(-1,1):
                o=tube([(-.05,y*.24,-.42),(.02,y*.26,-.95),(-.10,y*.26,-1.62)],[.17,.07,.05],lm,10); o.parent=r
                for a in(-.45,0,.45,math.pi): o=tube([(-.10,y*.26,-1.62),(-.10+.24*math.cos(a),y*.26+.24*math.sin(a),-1.64),(-.10+.48*math.cos(a),y*.26+.48*math.sin(a),-1.74)],[.05,.045,.012],lm,8); o.parent=r
    def flap(s,ph,k=.55):
        for A,B_,y in s.w: A.rotation_euler=(y*(.12+k*math.sin(ph)),0,0); B_.rotation_euler=(y*(-.10+k*.9*math.sin(ph-.9)),0,0)
def iris_mat():
    def f(n,l,p):
        tc=n.new('ShaderNodeTexCoord'); g=n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Object'],g.inputs[0]); a=n.new('ShaderNodeMath'); a.operation='ARCTAN2'; l.new(g.outputs[0],a.inputs[0]); l.new(g.outputs[1],a.inputs[1]); r=n.new('ShaderNodeVectorMath'); r.operation='LENGTH'; l.new(tc.outputs['Object'],r.inputs[0]); c=n.new('ShaderNodeCombineXYZ'); k=n.new('ShaderNodeMath'); k.operation='MULTIPLY'; k.inputs[1].default_value=9; l.new(a.outputs[0],k.inputs[0]); l.new(k.outputs[0],c.inputs[0]); l.new(r.outputs['Value'],c.inputs[1]); t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=1.5; t.inputs['Detail'].default_value=6; l.new(c.outputs[0],t.inputs['Vector']); q=n.new('ShaderNodeValToRGB'); e=q.color_ramp.elements; e[0].position=.33; e[1].position=.70; e[0].color=(.10,.035,.008,1); e[1].color=(.85,.42,.08,1); l.new(t.outputs[0],q.inputs[0]); l.new(q.outputs[0],p.inputs['Base Color']); l.new(q.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=.12
    return mat('iris',(.5,.25,.05),.35,custom=f)
def eyeball(cut=False):
    """radius 2, looks along +x; cut=True opens the side facing -y"""
    r=empty('eye'); wm=noisemat('scl',(.86,.80,.76),(.96,.94,.92),1.2,.12,.05,.02,1); o=prim('uv_sphere',wm,True,(0,0,0),1,(0,math.pi/2,0),segments=96,ring_count=64,radius=2)
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.transform_apply(rotation=True)
    import bmesh
    b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.delete(b,geom=[f for f in b.faces if f.calc_center_median().x>1.72 or cut and f.calc_center_median().y<-.02],context='FACES'); b.to_mesh(o.data); b.free(); o.parent=r
    if cut:
        rm=noisemat('ret',(.62,.10,.05),(.95,.36,.18),1.6,.5,.4,.05); q=o.copy(); q.data=o.data.copy(); link(q); q.scale=(.955,)*3; q.data.materials.clear(); q.data.materials.append(rm); q.parent=r
        a=[(2*math.cos(x),2*math.sin(x)) for x in[.56+(2*math.pi-1.12)*i/80 for i in range(81)]]; w=mesh('rim',[p for x,z in a for p in((x,-.02,z),(x*.955,-.02,z*.955))],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(80)],wm); w.parent=r
    im=iris_mat(); V=[(.42*math.cos(a),.42*math.sin(a),-.06) for a in[2*math.pi*k/64 for k in range(64)]]+[(1.03*math.cos(a),1.03*math.sin(a),0) for a in[2*math.pi*k/64 for k in range(64)]]; F=[(k,(k+1)%64,64+(k+1)%64,64+k) for k in range(64)]
    if cut: F=[f for f in F if V[f[0]][1]>=-.05]
    i_=mesh('iris',V,F,im,True); i_.rotation_euler=(0,math.pi/2,0); i_.location=(1.70,0,0); i_.parent=r
    if not cut:
        p=prim('circle',mat('pup',(.002,.002,.002),1,spec=0),False,(1.55,0,0),1,(0,math.pi/2,0),vertices=48,radius=.55,fill_type='NGON'); p.parent=r
        g=mat('cor',(1,1,1),.02,alpha=.05,spec=1); c=prim('uv_sphere',g,True,(1.22,0,0),(1.02,1.10,1.10),segments=64,ring_count=40,radius=1); c.parent=r; vm=mat('vein',(.72,.10,.07),.5)
        for i in range(34):
            a=R.random()*6.283; P=[]; x=-.9; w=a
            for j in range(16): x+=.135; w+=R.gauss(0,.07); q=math.sqrt(max(.01,2.003**2-x*x)); P.append((x,q*math.cos(w),q*math.sin(w)))
            v=tube(P,[.017*(1-j/17) for j in range(16)],vm,5); v.parent=r
    else:
        ln=mat('lens',(.75,.92,1),.04,alpha=.45,spec=1,emit=.08,ecol=(.6,.85,1)); o=prim('uv_sphere',ln,True,(1.28,0,0),(.32,.72,.72),segments=40,ring_count=26,radius=1); o.parent=r
        nm=mat('nerve',(.95,.78,.35),.5,emit=.1); o=tube(bez((-1.9,0,-.55),(-2.8,0,-.8),(-5.0,.2,-.9),12),.30,nm,16); o.parent=r
    return r
def finger():
    """points along +x, pad towards -y"""
    def f(n,l,p):
        tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Location'].default_value=(-1.75,0,.12); mp.inputs['Scale'].default_value=(.72,0.001,1); l.new(tc.outputs['Object'],mp.inputs['Vector']); w=n.new('ShaderNodeTexWave'); w.wave_type='RINGS'; w.rings_direction='SPHERICAL'; w.inputs['Scale'].default_value=3.6; w.inputs['Distortion'].default_value=2.4; w.inputs['Detail'].default_value=2; w.inputs['Detail Scale'].default_value=.6; l.new(mp.outputs[0],w.inputs['Vector']); q=n.new('ShaderNodeValToRGB'); e=q.color_ramp.elements; e[0].color=(.42,.17,.10,1); e[1].color=(.80,.48,.34,1); e[1].position=.55; l.new(w.outputs[1],q.inputs[0]); l.new(q.outputs[0],p.inputs['Base Color']); b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=1; b.inputs['Distance'].default_value=.07; l.new(w.outputs[1],b.inputs['Height']); l.new(b.outputs[0],p.inputs['Normal']); sc=n.new('ShaderNodeMath'); sc.operation='MULTIPLY'; sc.name='GLOW'; sc.inputs[1].default_value=0; l.new(w.outputs[1],sc.inputs[0]); p.inputs['Emission Color'].default_value=(.05,.75,1,1); l.new(sc.outputs[0],p.inputs['Emission Strength'])
    m=mat('fskin',(.75,.45,.32),.45,custom=f,spec=.45); o=blend([cap_tube([(-7,0,0),(-4,0,.03),(-2.2,0,0),(-1.2,0,.03),(0,0,0),(1.5,0,0),(2.1,0,0)],[1.02,1.0,1.02,.98,.95,.92,.80],32),ell((2.1,-.02,0),(.95,.82,.86)),ell((1.4,-.28,0),(1.3,.80,.84))],.07,m,10)
    nl=prim('uv_sphere',mat('nail',(.92,.66,.56),.18,spec=.9),True,(2.15,.62,0),(.95,.30,.66),segments=40,ring_count=24,radius=1); nl.parent=o; return o,m.node_tree.nodes['GLOW'].inputs[1]
def bwing(L,k,mm,vm,y,hind=False):
    n,q=18,12; V=[]
    for i in range(n+1):
        for j in range(q+1):
            u=i/n; v=j/q; 
            if hind: a=lerp(-.25,-1.75,v); rr=L*(.95+.10*math.sin(v*18))*(1-.25*abs(v-.45)); V.append((rr*u*math.sin(a)*.95-.05,y*rr*u*math.cos(a)*.9 if a>-1.57 else y*.02,.03*math.sin(u*5+v*7)))
            else: a=lerp(.85,-.30,v); rr=L*(1.12-.34*math.sin(math.pi*v)**1.0+.04*math.sin(v*20)); V.append((rr*u*math.sin(a),y*rr*u*math.cos(a),.03*math.sin(u*5+v*7)))
    o=mesh('bw',V,[(i*(q+1)+j,i*(q+1)+j+1,(i+1)*(q+1)+j+1,(i+1)*(q+1)+j) for i in range(n) for j in range(q)],mm,True); o.data.materials.append(vm); o.data.materials.append(S.materials.get('wdot') or mat('wdot',(.95,.92,.85),.6))
    for idx,f in enumerate(o.data.polygons):
        i,j=divmod(idx,q); 
        if i>=n-3 or j in(0,q-1): f.material_index=1
        if i==n-2 and j%2==1: f.material_index=2
    at=lambda u,v:Vector(V[int(round(u*n))*(q+1)+int(round(v*q))])+Vector((0,0,.012)); W=[]
    for v in(.08,.25,.42,.58,.75,.92): W.append(tube([at(u/9,v) for u in range(9)],[.028-.002*i for i in range(9)],vm,6))
    for a,b in((.08,.25),(.25,.42),(.42,.58),(.58,.75)): W.append(tube([at(.55,a),at(.6,(a+b)/2),at(.55,b)],.016,vm,5))
    for w in W: w.parent=o
    return o
class Butterfly:
    def __init__(s,col=(.95,.33,.02)):
        r=s.root=empty('bfly'); bm=mat('bbody',(.02,.016,.014),.6); wm=mat('bw',col,.55,bump=(30,.4,.02),emit=.10,ecol=col); vm=mat('bv',(.012,.010,.010),.6); hm=mat('bh',(.10,.07,.05),.7)
        for c,q in(((.35,0,0),(.42,.24,.26)),((.85,0,.04),(.20,.19,.20)),((-.55,0,-.04),(.85,.15,.16))): o=prim('uv_sphere',bm,True,c,q,segments=32,ring_count=20,radius=1); hairs(o,hm,500,.08/max(q),.02,(-.5,0,0)); o.parent=r
        for y in(-1,1):
            o=prim('uv_sphere',mat('be',(.02,.015,.02),.1,spec=1),True,(.95,y*.13,.08),.10,segments=20,ring_count=12,radius=1); o.parent=r; o=tube(bez((1.0,y*.07,.15),(1.5,y*.30,.55),(1.85,y*.62,.60),14),[.022]*11+[.035,.055,.04],bm,8); o.parent=r
            for x in(.55,.35,.15): o=tube([(x,y*.15,-.15),(x+.12,y*.45,-.30),(x+.10,y*.55,-.75)],[.03,.025,.012],bm,6); o.parent=r
        s.w=[]
        for y in(-1,1):
            for h in(0,1): o=bwing(2.7 if not h else 2.05,0,wm,vm,y,bool(h)); o.location=(.45-.25*h,y*.16,.12-.02*h); o.parent=r; s.w.append((o,y,h))
    def flap(s,ph,a=.85,b=.35):
        for o,y,h in s.w: o.rotation_euler=(y*(b+a*math.sin(ph-.35*h)),0,0)
def embryo(big=True):
    r=empty('emb'); m=mat('esk',(.95,.50,.40),.38,bump=(3,.25,.05),spec=.6,emit=.10,ecol=(1,.35,.22)); L=[]
    P=bez((.45,0,.75),(-1.35,0,.55),(-.75,0,-1.0),14)+bez((-.75,0,-1.0),(-.35,0,-1.75),(.45,0,-1.35),8)[1:]; o=[cap_tube(P,[.50,.52,.56,.60,.63,.65,.66,.66,.65,.63,.60,.57,.54,.50,.46,.42,.36,.31,.26,.20,.13],20),ell((.55,0,1.25),(.92,.76,.86)),ell((1.05,0,.92),(.50,.50,.52)),ell((.05,0,-.35),(.55,.52,.70)),ell((1.50,0,.92),(.09,.10,.09))]
    for y in(-1,1): o+=[cap_tube(bez((-.15,y*.52,.05),(.45,y*.80,-.15),(1.05,y*.42,.18),10),[.20,.19,.18,.17,.16,.15,.14,.14,.15,.13],12),cap_tube(bez((-.30,y*.42,-1.05),(.75,y*.80,-.75),(1.05,y*.42,-1.35),10),[.26,.25,.24,.22,.20,.18,.17,.16,.16,.14],12)]+[cap_tube([(1.02,y*(.42-.05),.18),(1.20+.02*k,y*(.30+.0*k)+y*.055*k-y*.08,.34-.03*abs(k-1.5))],[.055,.040],8) for k in range(4)]
    b=blend(o,.040,m,4); b.parent=r; e=mat('eey2',(.03,.02,.03),.1,spec=1)
    for y in(-1,1): q=prim('uv_sphere',e,True,(1.22,y*.44,1.12),(.10,.06,.09),segments=20,ring_count=12,radius=1); q.parent=r
    hm=mat('eh',(1,.05,.02),.3,emit=1.6,ecol=(1,.06,.02)); h=prim('uv_sphere',hm,True,(.42,0,-.05),(.22,.60,.24),segments=24,ring_count=16,radius=1); h.parent=r
    c=tube(bez((.35,0,-.75),(1.6,.2,-1.7),(2.6,.6,-.6),20),.10,mat('cord',(.80,.45,.50),.35),12); c.parent=r; return r,h
def womb(): bgset((.20,.03,.03),(.42,.08,.06),(.10,.01,.02),1); light('AREA',1500,(1,.72,.55),(5,-7,6),(0,0,0),size=5); light('AREA',1500,(1,.35,.25),(-5,7,5),(0,0,0),size=5); bokeh([(1,.5,.35)],40,.7,(5,16),(-7,10))
def sac(): o=prim('uv_sphere',glow('sac',(1,.45,.32),.40),True,segments=48,ring_count=32,radius=3.1); return o
def moon(rad=3):
    def f(n,l,p):
        tc=n.new('ShaderNodeTexCoord'); a=n.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=.55; a.inputs['Detail'].default_value=12; l.new(tc.outputs['Object'],a.inputs['Vector']); q=n.new('ShaderNodeValToRGB'); e=q.color_ramp.elements; e[0].position=.40; e[1].position=.60; e[0].color=(.16,.155,.15,1); e[1].color=(.56,.54,.51,1); l.new(a.outputs[0],q.inputs[0]); l.new(q.outputs[0],p.inputs['Base Color']); pv=None
        for sc,st,ds in((1.3,.9,.22),(3.2,.9,.10),(8,.8,.05)):
            v=n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=sc; l.new(tc.outputs['Object'],v.inputs['Vector']); r=n.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.0; e[0].color=(.1,.1,.1,1); e[1].position=.36; e[1].color=(.5,.5,.5,1); k=e.new(.25); k.color=(1,1,1,1); k=e.new(.17); k.color=(.15,.15,.15,1); l.new(v.outputs[0],r.inputs[0]); b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=st; b.inputs['Distance'].default_value=ds; l.new(r.outputs[0],b.inputs['Height']); 
            if pv: l.new(pv,b.inputs['Normal'])
            pv=b.outputs[0]
        l.new(pv,p.inputs['Normal'])
    return prim('uv_sphere',mat('moon',(.5,.5,.5),.95,custom=f,spec=.1),True,segments=128,ring_count=80,radius=rad)
def earth(rad=3):
    def f(n,l,p):
        tc=n.new('ShaderNodeTexCoord'); a=n.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=.42; a.inputs['Detail'].default_value=12; l.new(tc.outputs['Object'],a.inputs['Vector']); q=n.new('ShaderNodeValToRGB'); e=q.color_ramp.elements; e[0].position=.49; e[0].color=(.008,.055,.16,1); e[1].position=.70; e[1].color=(.42,.33,.18,1)
        for x,c in((.515,(.02,.15,.27)),(.53,(.09,.20,.05)),(.60,(.16,.22,.07))): k=e.new(x); k.color=(*c,1)
        l.new(a.outputs[0],q.inputs[0]); c=n.new('ShaderNodeTexNoise'); c.inputs['Scale'].default_value=.9; c.inputs['Detail'].default_value=12; c.inputs['Distortion'].default_value=1.2; l.new(tc.outputs['Object'],c.inputs['Vector']); r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.52; r.color_ramp.elements[1].position=.68; l.new(c.outputs[0],r.inputs[0]); m=n.new('ShaderNodeMix'); m.data_type='RGBA'; l.new(r.outputs[0],m.inputs[0]); l.new(q.outputs[0],m.inputs[6]); m.inputs[7].default_value=(.92,.94,.97,1); l.new(m.outputs[2],p.inputs['Base Color'])
    o=prim('uv_sphere',mat('earth',(.1,.2,.5),.5,custom=f),True,segments=96,ring_count=64,radius=rad); a=prim('uv_sphere',glow('atm',(.15,.50,1),.35),True,segments=64,ring_count=40,radius=rad*1.05); a.parent=o; return o
def space(sunp=(-14,-12,5),e=26000): bgset((.002,.003,.010),(.004,.006,.018),(.001,.001,.004),1); L=light('AREA',e,(1,.96,.90),sunp,(0,0,0),size=2); bokeh([(1,1,1),(.7,.8,1),(1,.85,.6)],170,4,(22,44),(-30,32)); [setattr(o,'scale',o.scale*.42) for o in bpy.context.scene.objects if o.name.startswith('Ico')]; return L
class Heart:
    def __init__(s,xray=False):
        r=s.root=empty('heart'); G=glow('hx',(.9,.10,.08),.55) if xray else None; m=G or noisemat('hm',(.36,.018,.014),(.68,.075,.05),1.8,.28,.5,.08,.8,8); fat=mat('hf',(.90,.62,.30),.4)
        b=blend([ell((.25,0,-.55),(1.25,1.05,1.65),(0,-.42,0)),ell((-.45,-.35,-.25),(1.05,.90,1.35),(0,-.25,0)),ell((-.95,-.15,.95),(.72,.68,.70)),ell((.85,.25,.95),(.70,.62,.55))],.07,m,8); b.parent=r; s.body=b
        ao=noisemat('ao',(.62,.07,.05),(.85,.20,.14),2,.3,.3,.04,.7) if not xray else G; ve=noisemat('ve',(.05,.09,.32),(.12,.20,.52),2,.3,.3,.04,.7) if not xray else G
        for P,q,mm in((bez((.0,.05,1.0),(.1,.05,3.6),(1.5,.5,2.1),20),.40,ao),([(.05,.08,2.2),(-.15,.1,3.2)],.16,ao),([(.45,.12,2.4),(.40,.15,3.4)],.15,ao),([(.85,.2,2.4),(1.0,.25,3.3)],.15,ao),(bez((.25,-.45,.9),(.55,-.55,2.2),(1.9,-.1,1.75),16),.36,ve),([(-1.05,.0,1.2),(-1.05,.05,2.1),(-1.0,.1,3.2)],.33,ve),([(-1.0,.0,.6),(-1.1,.2,-.6),(-1.0,.35,-2.0)],.30,ve)): o=tube(P,q,mm,20); o.parent=r
        if not xray:
            dg=bpy.context.evaluated_depsgraph_get()
            def vein(p,d,L,rr,mm,dep=0):
                P=[]; p=Vector(p); d=Vector(d).normalized()
                for i in range(int(L/.12)):
                    ok,c,nr,_=b.closest_point_on_mesh(p); P.append(c+nr*.015); d=(d-nr*d.dot(nr)+Vector((R.gauss(0,.22),R.gauss(0,.12),R.gauss(0,.22)))).normalized(); p=c+d*.12
                    if dep<2 and i%4==3: vein(c,d+nr.cross(d)*R.choice((-1,1))*1.1,L*.45,rr*.55,mm,dep+1)
                if len(P)>3: o=tube(P,[rr*(1-.8*i/len(P)) for i in range(len(P))],mm,7); o.parent=r
            vein((-.1,-1.2,.9),(.35,0,-1),3.0,.060,ao); vein((.9,-.7,.7),(.1,0,-1),2.4,.05,ve); vein((-1.2,-.8,.4),(.5,0,-1),2.4,.05,ao); vein((-.3,-1.2,.7),(-.6,0,-.8),1.8,.045,fat)
    def beat(s,t,bpm=72):
        q=(t*bpm/60)%1; k=math.exp(-((q-.12)/.07)**2)+.55*math.exp(-((q-.36)/.08)**2); s.root.scale=(1+.045*k,1+.045*k,1-.025*k); return k
def cells(n,m=None,box=(9,3,4)):
    rb=m or mat('rbc',(.80,.02,.015),.28,emit=.10); d=lathe([(.01,.045),(.09,.05),(.16,.085),(.21,.06),(.225,0),(.21,-.06),(.16,-.085),(.09,-.05),(.01,-.045)],20,rb); d.location=(0,99,0); return [(link(S.objects.new('c',d.data)),R.uniform(-1,1)*box[0],R.uniform(-1,1)*box[1],R.uniform(-1,1)*box[2],R.uniform(.7,1.3),R.random()*6) for _ in range(n)]

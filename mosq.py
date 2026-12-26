from lib import *
R=random.Random(4)
def tube(pts,rad,m,n=10,name='tube'):
    P=[Vector(p) for p in pts]; V=[];F=[]
    for i,p in enumerate(P):
        d=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized(); a=d.cross(Vector((.12,.31,.94))); a=(a if a.length>.05 else d.cross(Vector((1,0,0)))).normalized(); b=d.cross(a); r=rad[i] if hasattr(rad,'__len__') else rad
        V+=[p+r*(a*math.cos(2*math.pi*k/n)+b*math.sin(2*math.pi*k/n)) for k in range(n)]
    F=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(P)-1) for k in range(n)]+[tuple(range(n))[::-1],tuple((len(P)-1)*n+k for k in range(n))]
    return mesh(name,V,F,m,True)
def bez(a,b,c,n=16): a,b,c=map(Vector,(a,b,c)); return [(1-t)**2*a+2*t*(1-t)*b+t*t*c for t in [i/(n-1) for i in range(n)]]
def band(o,m2,test):
    o.data.materials.append(m2)
    for f in o.data.polygons:
        if test(f.center): f.material_index=1
def hairs(o,m,n,L,r,lean=(0,0,0),filt=None):
    """thin cones on the surface of o (object space)"""
    fs=[f for f in o.data.polygons if not filt or filt(f.center)]; V=[];F=[]
    if not fs: return None
    for f in R.choices(fs,weights=[f.area for f in fs],k=n):
        vs=[o.data.vertices[i].co for i in f.vertices]; w=[R.random() for _ in vs]; s=sum(w); p=sum((v*q/s for v,q in zip(vs,w)),Vector()); d=(f.normal+Vector(lean)+Vector((R.gauss(0,.2),R.gauss(0,.2),R.gauss(0,.2)))).normalized(); l=L*R.uniform(.6,1.3); a=d.orthogonal().normalized(); b=d.cross(a); k=len(V)
        V+=[p+r*(a*math.cos(q)+b*math.sin(q)) for q in(0,2.09,4.19)]+[p+d*l*.6+Vector(lean)*l*.15+a*r*.6,p+d*l*.6+Vector(lean)*l*.15-a*r*.6,p+d*l+Vector(lean)*l*.45]
        F+=[(k,k+1,k+3),(k+1,k+4,k+3),(k+1,k+2,k+4),(k+2,k,k+3),(k+2,k+3,k+4),(k+3,k+4,k+5)]
    h=mesh('hairs',V,F,m,True); h.parent=o; return h
def wing_mat():
    m=mat('wing',(.62,.56,.46),.22,alpha=.30,spec=.9); p=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]
    try: p.inputs['Thin Film Thickness'].default_value=420; p.inputs['Thin Film IOR'].default_value=1.5
    except Exception as e: print(e)
    return m
class Mosquito:
    """head +X, up +Z, body ~6 units"""
    def __init__(s,fly=False,xray=False,prob=True,legs=True):
        s.root=link(S.objects.new('root',None)); s.parts=[]
        def cu(sc,a,b,st):
            def f(n,l,p):
                tc=n.new('ShaderNodeTexCoord');t=n.new('ShaderNodeTexVoronoi');t.inputs['Scale'].default_value=sc;l.new(tc.outputs['Object'],t.inputs['Vector']);r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(*a,1);r.color_ramp.elements[1].color=(*b,1);r.color_ramp.elements[1].position=.7;l.new(t.outputs['Distance'],r.inputs[0]);l.new(r.outputs[0],p.inputs['Base Color']);b_=n.new('ShaderNodeBump');b_.inputs['Strength'].default_value=st;b_.inputs['Distance'].default_value=.03;b_.invert=True;l.new(t.outputs['Distance'],b_.inputs['Height']);l.new(b_.outputs[0],p.inputs['Normal'])
            return f
        if xray:
            G=glow('xr',(.06,.42,1),.55); G2=glow('xr2',(.2,.7,1),.5); dk=lt=eye=leg=br=G; wh=G2; wg=glow('xrw',(.10,.45,.9),.16)
        else:
            dk=mat('dark',(.05,.03,.02),.42,custom=cu(26,(.16,.09,.045),(.02,.012,.008),.8)); wh=mat('white',(.85,.80,.70),.6,bump=(30,.5,.02)); br=mat('brist',(.03,.018,.01),.4); leg=mat('leg',(.055,.032,.02),.45,bump=(40,.5,.02)); eye=mat('eye',(.02,.05,.045),.16,custom=cu(34,(.02,.16,.13),(.004,.012,.014),1.0),spec=.9); wg=wing_mat(); lt=dk
        A=s.add
        # thorax
        th=prim('uv_sphere',None,True,segments=128,ring_count=96,radius=1)
        for v in th.data.vertices: x,y,z=v.co; v.co=Vector((x*.98,y*.64*(1-.12*x),z*.74+.14*(1-x*x)*(z>0)*z-.05*x))
        th.data.materials.append(dk)
        if not xray:   # lyre marks
            band(th,wh,lambda c: c.z>.32 and (abs(abs(c.y)-(.36-.10*math.cos(c.x*2.6)))<.032 or (abs(c.y)<.018 and c.x>-.5)))
            hairs(th,br,1500,.20,.0045,(-.5,0,.2),lambda c:c.z>-.2); hairs(th,wh,130,.12,.02,(-.4,0,-.2),lambda c:c.z<.1)
        A(th)
        sc=prim('uv_sphere',dk,True,(-.82,0,.38),(.30,.34,.2),segments=24,ring_count=14,radius=1); A(sc)
        # abdomen
        n=140; prof=[];ax=[]
        for i in range(n+1):
            u=i/n; r=(.40+.10*math.sin(math.pi*u))*min(1,(u/.05)**.5 if u<.05 else 1)*(1-max(0,(u-.72)/.28)**2*.86); r*=1-.075*(abs((u*7)%1-.0)<.09 or (u*7)%1>.93); ax.append((-.62-3.35*u,0,.12-.28*u-.55*u*u)); prof.append(max(.02,r))
        ab=tube(ax,prof,dk,36,'abdomen'); s.abd=ab; s.abax=ax
        if not xray: band(ab,wh,lambda c: ((-c.x-.62)/3.35*7)%1<.20 and c.x<-.9); hairs(ab,br,1600,.12,.004,(-.8,0,0))
        A(ab)
        nk=tube([(.8,0,.05),(1.0,0,-.02),(1.2,0,-.08)],[.2,.14,.17],dk); A(nk)
        hd=prim('uv_sphere',dk,True,(1.32,0,-.12),(.36,.36,.36),segments=32,ring_count=20,radius=1); A(hd); 
        if not xray: bpy.ops.object.select_all(action='DESELECT'); q=hairs(hd,br,260,.40,.013,(.3,0,.5),lambda c:c.z>.3)
        for y in(-1,1): A(prim('uv_sphere',eye,True,(1.38,y*.20,-.10),(.31,.26,.37),segments=40,ring_count=26,radius=1))
        cl=prim('uv_sphere',dk,True,(1.68,0,-.20),(.17,.13,.13),segments=20,ring_count=12,radius=1); A(cl)
        s.pb=Vector((1.76,0,-.24)); s.pd=Vector((.50,0,-.87)).normalized() if not fly else Vector((.86,0,-.50)).normalized(); s.pl=2.35
        for y in(-1,1):
            A(tube(bez((1.72,y*.10,-.18),(1.95,y*.17,-.2),s.pb+s.pd*.72+Vector((.03,y*.10,0)),10),[.05]*7+[.065,.065,.03],leg))
            # antenna with whorls
            ap=bez((1.60,y*.13,.02),(2.2,y*.35,.52),(3.15,y*.62,.30 if not fly else .55),14); A(tube(ap,[.075,.05]+[.022]*11+[.01],leg))
            V=[];F=[]
            for j in range(2,13):
                for k in range(14): a=k*.449+j; d=Vector((.35,math.cos(a),math.sin(a))).normalized(); l=.36*(1-.03*j); p=ap[j]; o=d.orthogonal()*.004; i0=len(V); V+=[p-o,p+o,p+d*l]; F.append((i0,i0+1,i0+2))
            A(mesh('whorl',V,F,br))
        if prob:
            o=tube([s.pb+s.pd*s.pl*k/12 for k in range(13)],[.075]*11+[.095,.05],leg); 
            if not xray: hairs(o,br,150,.06,.006,tuple(s.pd))
            A(o)
        if legs:
            for y in(-1,1):
                for j,(x0,fx,fz,tx,gx) in enumerate([(.45,1.0,.75,1.7,2.3),(-.05,-.15,1.15,-.35,-.6),(-.5,-1.3,1.45,-2.3,-3.3)]):
                    a=Vector((x0,y*.36,-.48)); g=-2.27
                    if not fly: k=Vector((fx,y*1.55,fz)); t=Vector((tx,y*2.65,-1.25)); e=Vector((gx,y*3.5,g))
                    else: k=Vector((x0-.5+.5*(1-j),y*1.25,-.55)); t=Vector((x0-1.4+.4*(1-j),y*1.7,-1.75)); e=Vector((x0-2.3+.3*(1-j),y*1.75,-2.5+.8*(j==2)))
                    A(tube([a,a+Vector((.02,y*.13,-.12))],[.15,.10],dk))
                    q=tube(bez(a+Vector((0,y*.1,-.1)),(a+k)/2+Vector((0,0,.12)),k,12),[.085,.10,.10,.09,.085,.08,.075,.07,.065,.06,.06,.07],leg); 
                    t2=tube(bez(k,(k+t)/2+Vector((0,y*.08,.10)),t,12),[.062]+[.045]*10+[.055],leg); e2=tube(bez(t,(t+e)/2+Vector((0,0,-.10)),e,24),[.042]*22+[.045,.02],leg)
                    if not xray:
                        band(q,wh,lambda c:(c-k).length<.16); L_=(e-t).length; band(e2,wh,lambda c:((c-t).length/L_*5)%1<.36 and (c-t).length/L_<.97)
                        for w_ in(q,t2,e2): hairs(w_,br,70,.12,.005,(0,0,-.2))
                    for w_ in(q,t2,e2): A(w_)
        s.wings=[]
        for y in(-1,1):
            nx,ny=30,9;V=[];F=[];Ln=3.35
            lead=lambda u:.13*math.sin(math.pi*u**.8)+.02; trail=lambda u:-(.10+.78*math.sin(math.pi*min(1,u*.93)**.75)**.8*(1 if u<.8 else 1))*(1-max(0,(u-.86)/.14)**2.2)
            for i in range(nx+1):
                u=i/nx
                for j in range(ny+1): v=j/ny; c=lead(u)*(1-max(0,(u-.9)/.1)**2)*(1-v)+trail(u)*v; V.append((c,y*u*Ln,.05*math.sin(v*9)*(.3+u)*.35))
            for i in range(nx):
                for j in range(ny): a=i*(ny+1)+j; F.append((a,a+1,a+ny+2,a+ny+1))
            w=mesh('wing',V,F,wg,True); at=lambda u,v:Vector(V[int(round(u*nx))*(ny+1)+int(round(v*ny))])+Vector((0,0,.006))
            vs=[[(u/12,0) for u in range(13)],[(u/12,1) for u in range(13)],[(0,.3),(.2,.25),(.5,.22),(.8,.15),(.97,.1)],[(0,.4),(.25,.4),(.45,.4),(.7,.3),(1,.3)],[(.45,.4),(.7,.45),(.95,.5)],[(0,.5),(.3,.6),(.5,.6),(.75,.65),(.9,.8)],[(.5,.6),(.7,.8),(.8,1)],[(0,.6),(.25,.8),(.45,1)]]
            vo=[tube([at(*q) for q in pth],[.026 if i<1 else .014]*len(pth),leg if not xray else G,6) for i,pth in enumerate(vs)]
            for o in vo:
                if not xray and True: hairs(o,br,40,.05,.006)
            w.location=(-.12,y*.36,.52); [setattr(o,'parent',w) for o in vo]; A(w); s.wings.append((w,y))
        s.rest()
    def add(s,o): o.parent=s.root; s.parts.append(o); return o
    def rest(s):
        for w,y in s.wings: w.rotation_euler=(-y*.0,.06+.0,y*1.28)   # folded back over the abdomen
    def flap(s,ph,amp=.95,tw=.5):
        for w,y in s.wings: w.rotation_mode='XYZ'; w.rotation_euler=(y*(.25+amp*math.sin(ph)),tw*math.cos(ph),y*.16)
def skin_mat(col=(.62,.34,.22)):
    def cu(n,l,p):
        tc=n.new('ShaderNodeTexCoord'); a=n.new('ShaderNodeTexVoronoi'); a.feature='DISTANCE_TO_EDGE'; a.inputs['Scale'].default_value=2.1; ns=n.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=2.2; ns.inputs['Detail'].default_value=6; mx=n.new('ShaderNodeVectorMath'); mx.operation='MULTIPLY_ADD'; mx.inputs[1].default_value=(.35,.35,.35); l.new(ns.outputs[1],mx.inputs[0]); l.new(tc.outputs['Object'],mx.inputs[2]); l.new(mx.outputs[0],a.inputs['Vector'])
        l.new(tc.outputs['Object'],ns.inputs['Vector']); r=n.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].color=(*[c*.86 for c in col],1); e[1].color=(*[min(1,c*1.12) for c in col],1); e[1].position=.12; l.new(a.outputs[0],r.inputs[0])
        r2=n.new('ShaderNodeMix'); r2.data_type='RGBA'; r2.blend_type='MULTIPLY'; r2.inputs[0].default_value=.55; l.new(r.outputs[0],r2.inputs[6]); l.new(ns.outputs[0],r2.inputs[7]); hs=n.new('ShaderNodeBrightContrast'); hs.inputs[1].default_value=.05; l.new(r2.outputs[2],hs.inputs[0]); l.new(hs.outputs[0],p.inputs['Base Color'])
        r3=n.new('ShaderNodeMath'); r3.operation='MINIMUM'; r3.inputs[1].default_value=.18; l.new(a.outputs[0],r3.inputs[0]); fn=n.new('ShaderNodeTexNoise'); fn.inputs['Scale'].default_value=16; l.new(tc.outputs['Object'],fn.inputs['Vector']); ad=n.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.09; l.new(fn.outputs[0],ad.inputs[0]); l.new(r3.outputs[0],ad.inputs[2]); b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.9; b.inputs["Distance"].default_value=.24; l.new(ad.outputs[0],b.inputs['Height']); l.new(b.outputs[0],p.inputs['Normal'])
    return mat('skin',col,.48,custom=cu,spec=.45)

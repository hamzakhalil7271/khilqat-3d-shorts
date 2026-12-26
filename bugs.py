"""more animals: Ant, Fly, Spider. head +X, up +Z, feet at z=-1.75; plus helpers shared by the topic scenes"""
from bee import *
import sys,json,os,time
def dof(cam,p,t,f=.7): cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=f; cam.data.dof.focus_distance=(Vector(p)-Vector(t)).length
def bgset(up,mid,dn,k=1): f=Fog(up,mid,dn,0); f.bg.inputs[1].default_value=k; return f
def lights(k=1,warm=(1,.93,.82),cool=(.7,.85,1)): light('AREA',1500*k,warm,(5,-7,8),(0,0,0),size=4); light('AREA',1100*k,cool,(-6,6,6),(0,0,0),size=3)
def bokeh(cols,n,k,y=(12,28),z=(-3,18)):
    ms=[mat('bk%d'%i,c,1,emit=k,ecol=c) for i,c in enumerate(cols)]
    for i in range(n): prim('ico_sphere',R.choice(ms),True,(R.uniform(-18,18),R.uniform(*y),R.uniform(*z)),subdivisions=2,radius=R.uniform(.06,.24))
def soil(col=(.36,.19,.09),dark=(.14,.065,.03),z=-1.75,hole=None,n=170,size=60):
    """bumpy earth with pebbles; hole=(x,y,r) digs a nest entrance with a rim"""
    def h(x,y):
        v=z+.16*fbm(x*.5,y*.5,1)-.0035*(x*x+y*y)*(abs(x)+abs(y)>12)
        if hole: d=math.hypot(x-hole[0],y-hole[1])/hole[2]; v+=1.0*math.exp(-((d-1.45)/.42)**2)-3.2*(1-ease((d-.55)/.55))
        return v
    m=soilmat(col,dark); g=grid(n,n,size,size,h,m); pm=[mat('pb%d'%i,c,.8,bump=(5,.5,.08)) for i,c in enumerate([(.42,.27,.16),(.24,.13,.07),(.55,.42,.30)])]
    P=[prim('ico_sphere',q,True,(0,99,0),subdivisions=3,radius=1).data for q in pm]
    for i in range(230):
        a=R.random()*6.283; d=R.uniform(1.6,16) ; x,y=d*math.cos(a),d*math.sin(a)
        if hole and math.hypot(x-hole[0],y-hole[1])<hole[2]*1.0: continue
        s=R.uniform(.05,.20); o=link(S.objects.new('pb',R.choice(P))); o.location=(x,y,h(x,y)+s*.3); o.scale=(s*R.uniform(.8,1.5),s,s*R.uniform(.5,.9)); o.rotation_euler=(0,0,R.random()*6)
    return h
def soilmat(col,dark,sc=1.3):
    def f(n,l,p):
        tc=n.new('ShaderNodeTexCoord'); a=n.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=sc; a.inputs['Detail'].default_value=9; a.inputs['Roughness'].default_value=.72; l.new(tc.outputs['Object'],a.inputs['Vector']); r=n.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.33; e[1].position=.68; e[0].color=(*dark,1); e[1].color=(*col,1); l.new(a.outputs[0],r.inputs[0]); l.new(r.outputs[0],p.inputs['Base Color']); b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=1; b.inputs['Distance'].default_value=.30; l.new(a.outputs[0],b.inputs['Height']); l.new(b.outputs[0],p.inputs['Normal'])
    return mat('soil',col,.95,custom=f,spec=.2)
def onwall(b,x,z,a,wag=0,lift=0,y=0):
    """sit on a wall in the XZ plane; a = heading from straight up, clockwise"""
    a+=wag; d=Vector((math.sin(a),0,math.cos(a))); n=Vector((0,-1,0)); q=n.cross(d); b.root.rotation_mode='QUATERNION'; b.root.rotation_quaternion=Matrix((d,q,n)).transposed().to_quaternion(); b.root.location=(x,y-1.75-lift,z)
def bsdf(m): return [n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]
class Bug:
    def base(s,name): s.root=link(S.objects.new(name,None)); s.hips=[]; s.wings=[]
    def add(s,o,par=None): o.parent=par or s.root; return o
    def leg(s,a,k,t,e,r,m,ph,hm=None,hn=60,hl=.12):
        """hip, knee, ankle, foot; hangs on an empty so it can swing"""
        a,k,t,e=map(Vector,(a,k,t,e)); H=link(S.objects.new('hip',None)); H.parent=s.root; H.location=a; s.hips.append((H,1 if a.y>0 else -1,ph)); a_=Vector()
        k,t,e=k-a,t-a,e-a
        for q in(tube(bez(a_,k*.5+Vector((0,0,.10)),k,10),[r*1.25,r*1.35,r*1.45,r*1.45,r*1.35,r*1.2,r*1.1,r,r*.95,r*1.05],m,12),tube(bez(k,(k+t)/2+Vector((0,0,.05)),t,10),[r*1.05]+[r*.85]*4+[r*.9,r*.9,r*.85,r*.75,r*.8],m,12),tube(bez(t,(t+e)/2+Vector((0,0,-.10)),e,12),[r*.7]+[r*.5]*9+[r*.55,r*.15],m,10)):
            q.parent=H
            if hm: hairs(q,hm,hn,hl,.0055,(0,0,-.25))
        return H
    def walk(s,ph,amp=.22):
        for H,y,p in s.hips: c=math.sin(ph+p); H.rotation_euler=(y*.10*max(0,math.cos(ph+p))*(amp>0),0,-y*amp*c)
    def flap(s,ph,amp=.95):
        for w,y in s.wings: w.rotation_euler=(y*(.22+amp*math.sin(ph)),.45*math.cos(ph),y*.18)
def clone(root):
    m={}
    def rec(o,par):
        c=o.copy(); link(c); c.parent=par; m[o]=c
        for k in o.children: rec(k,c)
        return c
    return rec(root,None),m
class Ant(Bug):
    def __init__(s,xray=False,hair=True):
        s.base('ant')
        if xray: G=glow('ax',(.06,.42,1),.55); bd=gs=leg=eye=jaw=G; hm=None
        else:
            bd=mat('ared',(.34,.075,.02),.26,custom=fuzz(26,(.40,.10,.028),(.13,.022,.008),.35,.02),spec=.7); gs=mat('agas',(.10,.028,.012),.20,custom=fuzz(20,(.14,.038,.014),(.035,.010,.005),.3,.02),spec=.8); leg=mat('aleg',(.26,.06,.018),.3); jaw=mat('ajaw',(.16,.03,.01),.22); eye=mat('aeye',(.01,.008,.008),.10,custom=fuzz(40,(.03,.02,.02),(.004,.003,.003),1),spec=1); hm=mat('ahair',(.85,.55,.25),.6)
        A=s.add; H=s.head=link(S.objects.new('hd',None)); H.parent=s.root; H.location=(1.05,0,.10)
        hd=prim('uv_sphere',bd,True,segments=64,ring_count=44,radius=1)
        for v in hd.data.vertices: x,y,z=v.co; w=.72*(1-.20*x)*(1+.10*(x<-.2)); v.co=Vector((.80*x+.55-.10*(1-abs(y))*(x<0)*-1*x,y*w,z*.56-.16*x))
        A(hd,H)
        for y in(-1,1):
            A(prim('uv_sphere',eye,True,(.62,y*.60,.20),(.17,.10,.16),segments=32,ring_count=20,radius=1),H)
            J=link(S.objects.new('jaw',None)); J.parent=H; J.location=(1.20,y*.30,-.22); A(tube(bez((0,0,0),(.52,y*.26,-.10),(.70,-y*.20,-.16),14),[.17,.17,.16,.155,.15,.14,.13,.12,.11,.10,.08,.06,.04,.01],jaw,12),J); s.jaws=getattr(s,'jaws',[])+[(J,y)]
            for q in range(3): A(prim('cone',jaw,True,(.50+.05*q,y*(.02-.05*q),-.13),1,(math.pi/2*y,0,0),vertices=8,radius1=.05,radius2=0,depth=.16),J)
            N=link(S.objects.new('ant',None)); N.parent=H; N.location=(1.02,y*.24,.10); A(prim('uv_sphere',jaw,True,(0,0,0),.10,segments=16,ring_count=10,radius=1),N); k=Vector((.42,y*.72,.92)); A(tube(bez((0,0,0),(.12,y*.35,.55),k,12),[.045]*10+[.055,.06],leg,12),N)
            f=bez(k,k+Vector((.75,y*.28,.30)),k+Vector((1.55,y*.10,-.38)),23); A(tube(f,[.038+.010*(i%2)+.026*max(0,(i-15)/7)*(i<22) for i in range(23)],leg,12),N); s.ants=getattr(s,'ants',[])+[(N,y)]; s.tip=f[-1]
        s.neck=tube([(.78,0,.02),(.95,0,.05),(1.12,0,.08)],[.20,.15,.22],bd,16); A(s.neck)
        th=tube([(.98,0,.0),(.78,0,.12),(.45,0,.24),(.10,0,.24),(-.15,0,.10),(-.42,0,.12),(-.75,0,.02),(-.98,0,-.16),(-1.08,0,-.24)],[.13,.30,.42,.40,.32,.35,.33,.20,.10],bd,28); sub(th,2); A(th)
        pt=prim('uv_sphere',bd,True,(-1.28,0,-.06),(.13,.20,.32),(0,-.15,0),segments=24,ring_count=16,radius=1); A(pt); A(tube([(-1.02,0,-.22),(-1.28,0,-.22),(-1.60,0,-.16)],[.10,.11,.12],bd,12))
        n=60; prof=[max(.03,.86*math.sin(math.pi*min(1,.04+.96*(i/n)**.80))**.70*(1-.035*(((i/n)*4.2)%1>.90))) for i in range(n+1)]; ga=tube([(-1.45-2.05*i/n,0,-.10+.10*math.sin(math.pi*i/n)-.30*(i/n)**2) for i in range(n+1)],prof,gs,44); A(ga); s.gas=ga
        if hm and hair: hairs(ga,hm,520,.20,.0045,(-.5,0,0)); hairs(hd,hm,160,.16,.0045,(.2,0,.2)); hairs(th,hm,140,.18,.0045,(-.2,0,.2))
        for y in(-1,1):
            for j,(x,kx,tx,ex) in enumerate([(.55,1.15,1.75,2.35),(-.02,-.05,-.20,-.35),(-.55,-1.30,-2.10,-2.95)]): s.leg((x,y*.22,-.12),(kx,y*1.25,.62-.05*j),(tx,y*1.95,-1.05),(ex,y*2.45,-1.75),.085,leg,math.pi*((j+(y>0))%2),hm if hair else None,45,.10)
def sub(o,n): m=o.modifiers.new('s','SUBSURF'); m.levels=m.render_levels=n; return o
class Fly(Bug):
    def __init__(s,fly=False,xray=False):
        s.base('fly')
        if xray: G=glow('fx',(.06,.42,1),.55); th_=ab_=leg=eye=pr=pale=hd_=G; hm=None; wg=glow('fw',(.10,.45,.9),.14)
        else:
            th_=mat('fth',(.2,.2,.19),.5,custom=fuzz(34,(.24,.235,.22),(.08,.08,.08),.5,.02)); st=mat('fst',(.025,.025,.028),.45); ab_=mat('fab',(.2,.16,.09),.42,custom=fuzz(24,(.34,.25,.11),(.09,.07,.04),.4,.02)); leg=mat('fleg',(.03,.025,.022),.4,bump=(40,.5,.02)); hd_=mat('fhd',(.32,.30,.24),.6); eye=mat('feye',(.35,.02,.012),.16,custom=fuzz(46,(.52,.035,.015),(.12,.006,.004),1.0),spec=.9); pr=mat('fpr',(.16,.09,.05),.4,bump=(18,.6,.03)); pale=mat('fpale',(.80,.70,.45),.5); hm=mat('fhair',(.012,.011,.011),.45); wg=wing_mat()
        A=s.add; th=prim('uv_sphere',th_,True,segments=112,ring_count=80,radius=1)
        for v in th.data.vertices: x,y,z=v.co; v.co=Vector((x*1.12,y*.86,z*.82))
        A(th); s.eyem=eye
        if not xray: band(th,st,lambda c:c.z>.25 and min(abs(abs(c.y)-.16),abs(abs(c.y)-.45))<.055); hairs(th,hm,900,.16,.005,(-.5,0,0)); hairs(th,hm,46,.62,.012,(-.7,0,.1),lambda c:c.z>.2)
        A(prim('uv_sphere',th_,True,(-1.05,0,.42),(.36,.42,.24),segments=32,ring_count=18,radius=1))
        n=100; prof=[max(.03,.84*math.sin(math.pi*min(1,.10+.90*(i/n)**.85))**.62*(1-.03*(((i/n)*4)%1>.92))) for i in range(n+1)]; ab=tube([(-.95-2.0*i/n,0,.02-.42*(i/n)**1.5) for i in range(n+1)],prof,ab_,44); A(ab); s.abd=ab
        if not xray: band(ab,st,lambda c:abs(c.y)<.09 and c.z>0 or ((-c.x-.95)/2*4)%1>.86); hairs(ab,hm,1300,.20,.0055,(-.8,0,0))
        hd=prim('uv_sphere',hd_,True,(1.35,0,.0),(.40,.62,.62),segments=40,ring_count=28,radius=1); A(hd); A(tube([(.95,0,.0),(1.2,0,0)],[.22,.2],th_,14))
        for y in(-1,1):
            A(prim('uv_sphere',eye,True,(1.40,y*.44,.10),(.42,.36,.60),(y*.15,0,y*.10),segments=56,ring_count=40,radius=1)); N=tube([(1.74,y*.09,.18),(1.86,y*.11,.05),(1.86,y*.12,-.16)],[.055,.085,.06],leg,12); A(N); A(tube(bez((1.88,y*.13,.02),(2.05,y*.22,.20),(2.12,y*.34,.42),8),[.018]*7+[.004],leg,6))
            A(tube([(-.55,y*.72,.18),(-.62,y*.98,.10),(-.66,y*1.12,.06)],[.03,.03,.03],pale,8)); A(prim('uv_sphere',pale,True,(-.67,y*1.2,.04),(.12,.12,.10),segments=16,ring_count=10,radius=1))
        if not xray: hairs(hd,hm,240,.22,.006,(.4,0,.2),lambda c:abs(c.y)<.35)
        P=s.prob=link(S.objects.new('prob',None)); P.parent=s.root; P.location=(1.55,0,-.42); A(tube([(0,0,0),(.10,0,-.30),(.10,0,-.62),(.06,0,-.92)],[.17,.13,.12,.16],pr,18),P)
        for y in(-1,1): A(prim('uv_sphere',pr,True,(.08,y*.12,-1.02),(.24,.17,.12),segments=28,ring_count=16,radius=1),P)
        for y in(-1,1):
            for j,(x,kx,tx,ex) in enumerate([(.55,1.10,1.55,2.15),(-.05,-.10,-.25,-.45),(-.50,-1.35,-1.95,-2.75)]):
                g=-1.75 if not fly else -1.95; f=.4 if fly else 0; s.leg((x,y*.50,-.45),(kx-f,y*1.45,.05-f),(tx-f,y*1.85,-1.10-.3*f),(ex-2*f,y*2.15,g),.105,leg,math.pi*((j+(y>0))%2),hm,90,.17)
        for y in(-1,1):
            nx,ny=30,9;V=[];F=[];L=3.1
            for i in range(nx+1):
                u=i/nx; ld=.12*math.sin(math.pi*u**.8); w=1.18*(math.sin(math.pi*min(1,.10+u*.80)**.9)**.75)*(1-max(0,(u-.84)/.16)**2.4)+.02
                for j in range(ny+1): v=j/ny; V.append((ld-w*v,y*u*L,.04*math.sin(v*8)*(.3+u)*.5))
            F=[(i*(ny+1)+j,i*(ny+1)+j+1,(i+1)*(ny+1)+j+1,(i+1)*(ny+1)+j) for i in range(nx) for j in range(ny)]; w=mesh('wing',V,F,wg,True); at=lambda u,v:Vector(V[int(round(u*nx))*(ny+1)+int(round(v*ny))])+Vector((0,0,.006))
            for q,pth in enumerate([[(u/12,0) for u in range(12)],[(0,.12),(.35,.12),(.7,.10),(.95,.1)],[(0,.25),(.3,.28),(.6,.30),(.95,.35)],[(0,.4),(.3,.48),(.6,.52),(.80,.42),(.88,.30)],[(0,.55),(.25,.68),(.5,.80),(.7,1)],[(.45,.29),(.46,.50)],[(.62,.52),(.60,.90)]]): o=tube([at(*z) for z in pth],[.030 if q<1 else .017]*len(pth),leg,6); o.parent=w
            w.location=(-.15,y*.62,.52); A(w); s.wings.append((w,y))
        s.rest()
    def rest(s):
        for w,y in s.wings: w.rotation_euler=(y*.05,.10,y*1.18)
class Spider(Bug):
    def __init__(s,xray=False,curl=0):
        s.base('spider')
        if xray: G=glow('sx',(.06,.42,1),.55); bd=ab_=leg=eye=pt=G; hm=hl=None
        else: bd=mat('sbd',(.2,.1,.04),.45,custom=fuzz(26,(.30,.15,.055),(.08,.035,.014),.5,.02)); ab_=mat('sab',(.4,.2,.06),.45,custom=fuzz(13,(.52,.25,.06),(.17,.065,.018),.5,.03)); pt=mat('spt',(.92,.84,.62),.55,bump=(20,.5,.03)); leg=mat('sleg',(.28,.13,.045),.42,bump=(24,.5,.03)); s.lb=mat('slb',(.055,.022,.010),.4); eye=mat('seye',(.008,.007,.007),.05,spec=1); hm=mat('shr',(.50,.32,.15),.6); hl=mat('shl',(.10,.05,.02),.5)
        A=s.add; ct=prim('uv_sphere',bd,True,segments=64,ring_count=40,radius=1)
        for v in ct.data.vertices: x,y,z=v.co; v.co=Vector((x*1.02+.35,y*(.80-.22*x),z*.50+.10*(x>.2)*(x-.2)))
        A(ct); s.eyes=[]
        for y in(-1,1):
            for x,yy,z,r in((1.24,.13,.34,.105),(1.13,.13,.50,.095),(1.12,.33,.33,.08),(1.00,.32,.46,.075)): e=prim('uv_sphere',eye,True,(x,y*yy,z),r,segments=24,ring_count=14,radius=1); A(e); s.eyes.append(e)
            A(tube([(1.22,y*.15,.08),(1.42,y*.17,-.18),(1.44,y*.16,-.50),(1.40,y*.13,-.68)],[.15,.17,.15,.08],bd,16)); A(tube(bez((1.40,y*.13,-.66),(1.50,y*.10,-.86),(1.36,y*.04,-.94),8),[.06,.055,.05,.045,.04,.03,.02,.004],s.lb if not xray else G,10))
            A(tube(bez((1.05,y*.34,-.05),(1.75,y*.62,.45),(2.05,y*.46,-.55),14),[.085]*10+[.10,.11,.10,.03],leg,12))
        ab=prim('uv_sphere',ab_,True,segments=110,ring_count=80,radius=1)
        for v in ab.data.vertices: x,y,z=v.co; v.co=Vector((x*1.45-1.95,y*1.10*(1+.12*x),z*1.02*(1+.10*x)+.32))
        A(ab); s.abd=ab
        if not xray:
            def cross(c): x=(c.x+1.95)/1.45; return c.z>.45 and ((abs(c.y)<.085*(1.2-abs(x)) or any(abs(x-p)<.055+.03*(abs(c.y)<.12) and abs(c.y)<w for p,w in((.35,.52),(.05,.36),(-.25,.26),(-.52,.18)))))
            band(ab,pt,cross); hairs(ab,hm,2600,.13,.005,(-.4,0,0)); hairs(ct,hm,1100,.12,.005,(.2,0,.1))
        for y in(-1,1):
            for x,z in((-3.30,-.28),(-3.20,-.45)): A(tube([(x+.25,y*.13,z+.08),(x,y*.15,z-.10)],[.11,.05],bd,12))
        s.spin=Vector((-3.38,0,-.42))
        for y in(-1,1):
            for j,(x,kx,ky,tx,ty,ex,ey) in enumerate([(.85,1.9,1.35,3.1,1.95,3.9,2.3),(.55,.95,1.85,1.7,3.05,2.1,3.7),(.20,-.05,1.65,-.25,2.65,-.35,3.2),(-.15,-1.3,1.75,-2.7,2.65,-3.6,3.1)]):
                H=s.leg((x,y*.50,-.02),(kx,y*ky,1.15),(tx,y*ty,-.75),(ex,y*ey,-1.75),.092,leg,math.pi*((j+(y>0))%2),hl,110,.14)
                if not xray:
                    for q in H.children: L=max(v.co.length for v in q.data.vertices); band(q,s.lb,lambda c,o=q:(c.length*1.35)%1<.36)
def web(m,rad=6.0,spokes=22,turns=19,r0=.55,th=.018,seed=3,torn=0):
    """orb web in the XZ plane at y=0; returns spokes and spiral pieces in building order"""
    g=random.Random(seed); A=[2*math.pi*i/spokes+g.uniform(-.05,.05) for i in range(spokes)]; Rm=[rad*g.uniform(1.15,1.5) for _ in A]; P=lambda i,r:Vector((r*math.cos(A[i%spokes]),0,r*math.sin(A[i%spokes]))); sp=[tube([(0,0,0),P(i,Rm[i])],th*1.35,m,6) for i in range(spokes)]; sg=[]
    for t in range(turns):
        for i in range(spokes):
            r=r0+(rad-r0)*(t+i/spokes)/turns; r2=r0+(rad-r0)*(t+(i+1)/spokes)/turns; a,b=P(i,r),P(i+1,r2)
            if g.random()<torn: continue
            sg.append(tube(bez(a,(a+b)/2*.975,b,5),th,m,5,'sg'))
    return sp,sg
def run(FN,seed=4,transp=()):
    i=int(sys.argv[1]); E=json.load(open('w/s.json'))['scenes'][i]; D=E['dur']; mode=sys.argv[2]; sh=mode=='shard'
    s,cam=reset((648,1152) if sh else (360,640),9 if sh else 8); s.cycles.transparent_max_bounces=24 if E['id'] in transp else 10; s.cycles.adaptive_threshold=.08
    R.seed(seed); up=FN[E['id']](s,cam,D); n=round(D*24)
    for o in s.objects:   # mesh sources parked far away
        if round(o.location.y)==99: o.hide_render=True
    if not sh:
        for a in sys.argv[3].split(','): q=time.time(); up(float(a)*D); s.render.filepath=os.path.abspath(f's_{i}_{a}.jpg'); bpy.ops.render.render(write_still=True); print('T',E['id'],a,round(time.time()-q,1),flush=True)
        return
    os.makedirs(f'w/f{i}',exist_ok=True); k,N=int(sys.argv[3]),int(sys.argv[4])
    for j in range(k,n,N):
        L=up(j/24); f=os.path.abspath(f'w/f{i}/{j:04d}.jpg'); json.dump(L,open(f[:-3]+'json','w'))
        if os.path.exists(f): continue
        s.render.filepath=f; bpy.ops.render.render(write_still=True)
    print('DONE',i,k,flush=True)

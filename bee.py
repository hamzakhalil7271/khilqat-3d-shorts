from mosq import *
def fuzz(sc,a,b,st=.6,d=.03):
    def f(n,l,p):
        tc=n.new('ShaderNodeTexCoord');t=n.new('ShaderNodeTexVoronoi');t.inputs['Scale'].default_value=sc;l.new(tc.outputs['Object'],t.inputs['Vector']);r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(*a,1);r.color_ramp.elements[1].color=(*b,1);r.color_ramp.elements[1].position=.7;l.new(t.outputs['Distance'],r.inputs[0]);l.new(r.outputs[0],p.inputs['Base Color']);q=n.new('ShaderNodeBump');q.inputs['Strength'].default_value=st;q.inputs['Distance'].default_value=d;q.invert=True;l.new(t.outputs['Distance'],q.inputs['Height']);l.new(q.outputs[0],p.inputs['Normal'])
    return f
class Bee:
    """head +X, up +Z, about 5 units long, feet at z=-1.75"""
    def __init__(s,fly=False,xray=False,pollen=True,ocelli_glow=False):
        s.root=link(S.objects.new('bee',None)); X=xray
        if X:
            G=glow('bx',(.06,.42,1),.5); amb=dk=eye=leg=br=gold=oc=G; pol=glow('bp',(1,.6,.1),.8); wg=glow('bw',(.10,.45,.9),.14)
        else:
            amb=mat('amber',(.72,.30,.03),.38,custom=fuzz(30,(.90,.42,.05),(.45,.15,.01),.5)); dk=mat('bdark',(.03,.018,.01),.35,custom=fuzz(30,(.07,.04,.02),(.012,.008,.005),.6)); eye=mat('beye',(.02,.012,.01),.14,custom=fuzz(42,(.10,.045,.025),(.008,.005,.004),1.0),spec=.9); leg=mat('bleg',(.07,.035,.015),.4,bump=(40,.5,.02)); br=mat('bbr',(.30,.17,.06),.6); gold=mat('bgold',(.80,.50,.16),.7); pol=mat('pollen',(.98,.62,.04),.8,bump=(14,1,.08)); oc=mat('ocel',(.9,.5,.1),.1,emit=1.2 if ocelli_glow else .15,ecol=(1,.55,.1)); wg=wing_mat()
        s.eyem=eye; s.ocm=oc; A=s.add
        th=prim('uv_sphere',dk,True,segments=80,ring_count=56,radius=1)
        for v in th.data.vertices: x,y,z=v.co; v.co=Vector((x*.92,y*.80,z*.80+.06*(1-x*x)))
        A(th)
        if not X: hairs(th,gold,5200,.30,.0065,(-.15,0,.05)); hairs(th,br,1500,.36,.005,(-.1,0,0))
        n=140;prof=[];ax=[]
        for i in range(n+1):
            u=i/n; r=.80*math.sin(math.pi*min(1,.06+u*.94)**.72)**.62; r*=1-.045*((u*6)%1>.90); ax.append((-.80-2.45*u,0,.02-.12*u-.50*u*u)); prof.append(max(.02,r))
        ab=tube(ax,prof,amb,44,'abdomen'); s.abax=ax; s.abr=prof
        if not X: band(ab,dk,lambda c: ((-c.x-.80)/2.45*6)%1>.52 or c.x<-2.95); hairs(ab,gold,2600,.17,.005,(-.9,0,0),lambda c:((-c.x-.80)/2.45*6)%1<.62); hairs(ab,gold,900,.24,.006,(-.6,0,0),lambda c:c.x>-1.35)
        A(ab); A(tube([(-3.2,0,-.58),(-3.42,0,-.68),(-3.62,0,-.76)],[.07,.045,.006],dk))
        hd=prim('uv_sphere',dk,True,(1.32,0,-.12),(.44,.56,.60),segments=48,ring_count=32,radius=1); A(hd)
        if not X: hairs(hd,gold,900,.40,.014,(.2,0,.1),lambda c:c.x>-.2 and abs(c.y)<.62 and c.z<.55)
        for y in(-1,1): A(prim('uv_sphere',eye,True,(1.36,y*.43,-.04),(.30,.20,.50),(0,0,y*.18),segments=48,ring_count=32,radius=1))
        for y,x,z in((0,1.56,.50),(-.17,1.38,.58),(.17,1.38,.58)): A(prim('uv_sphere',oc,True,(x,y,z),(.10,)*3,segments=20,ring_count=12,radius=1))
        for y in(-1,1):
            b=Vector((1.72,y*.13,.0)); k=b+Vector((.25,y*.32,.62)); t=k+Vector((.95,y*.30,-.10)); A(tube([b,(b+k)/2,k],[.055,.05,.055],leg,12)); A(tube(bez(k,k+Vector((.5,y*.2,.12)),t,14),[.05]+[.075]*12+[.04],leg,12)); A(tube(bez((1.66,y*.16,-.52),(1.84,y*.20,-.70),(1.74,y*.02,-.86),10),[.08]*8+[.06,.03],leg))
        s.tongue=tube(bez((1.68,0,-.55),(1.80,0,-.95),(1.72,0,-1.45),12),[.07]*8+[.05,.04,.03,.02],mat('tng',(.45,.14,.04),.3) if not X else G); A(s.tongue)
        s.legs=[]
        for y in(-1,1):
            for j,(x0,kx,kz,tx,tz,ex) in enumerate([(.50,.95,-.30,1.25,-1.15,1.75),(-.05,-.05,-.10,-.15,-1.15,-.25),(-.50,-1.15,.05,-1.75,-1.05,-2.25)]):
                a=Vector((x0,y*.45,-.55)); g=-1.75
                if fly: kz-=.35; tx-=.45; tz-=.25; ex-=.75; g-=.15
                k=Vector((kx,y*1.15,kz-.35)); t=Vector((tx,y*1.45,tz)); e=Vector((ex,y*1.75,g))
                A(tube([a,(a+k)/2+Vector((0,0,.05)),k],[.13,.15,.10],leg)); q=tube([k,k*.6+t*.4,k*.25+t*.75,t],[.09,.13+.05*(j==2),.15+.07*(j==2),.09],leg); A(q); w=tube(bez(t,(t+e)/2+Vector((0,0,-.12)),e,14),[.10,.10,.09]+[.055]*9+[.06,.02],leg); A(w)
                if not X:
                    for h in(q,w): hairs(h,br,170,.17,.006,(0,0,-.3))
                if j==2 and pollen: A(prim('ico_sphere',pol,True,tuple(k*.42+t*.58+Vector((0,y*.17,0))),(.30,.20,.36),subdivisions=4,radius=1))
        s.wings=[]
        for y in(-1,1):
            for kind,(L,cw,x0,z0) in enumerate([(3.0,1.0,.10,.62),(2.05,.72,-.35,.55)]):
                nx,ny=28,8;V=[];F=[]
                for i in range(nx+1):
                    u=i/nx; ld=.10*math.sin(math.pi*u); wd=cw*(.16+.84*math.sin(math.pi*min(1,u*.86+.02))**.9 if u<.93 else .16+.84*math.sin(math.pi*.82)**.9)*(1-max(0,(u-.86)/.14)**2.3)
                    for j in range(ny+1): v=j/ny; V.append((ld-wd*v,y*u*L,.04*math.sin(v*8)*(.3+u)*.4))
                for i in range(nx):
                    for j in range(ny): a=i*(ny+1)+j; F.append((a,a+1,a+ny+2,a+ny+1))
                w=mesh('wing',V,F,wg,True); at=lambda u,v:Vector(V[int(round(u*nx))*(ny+1)+int(round(v*ny))])+Vector((0,0,.006))
                for q,pth in enumerate([[(u/12,0) for u in range(12)],[(0,.2),(.3,.2),(.6,.18),(.85,.1)],[(0,.4),(.3,.45),(.55,.45),(.75,.35),(.9,.3)],[(.3,.2),(.33,.45)],[(.55,.18),(.6,.45),(.55,.75)],[(0,.55),(.3,.7),(.55,.75),(.7,.9)],[(.7,.18),(.75,.35)]]): 
                    o=tube([at(*z) for z in pth],[.028 if q<1 else .016]*len(pth),leg if not X else G,6); o.parent=w
                w.location=(x0,y*.52,z0); A(w); s.wings.append((w,y,kind))
        s.rest()
    def add(s,o): o.parent=s.root; return o
    def rest(s):
        for w,y,k in s.wings: w.rotation_euler=(y*.06,.10,y*(1.05 if k==0 else 1.12))
    def flap(s,ph,amp=.9):
        for w,y,k in s.wings: w.rotation_euler=(y*(.22+amp*math.sin(ph)),.45*math.cos(ph),y*(.10+.12*k))
def flower(col=(.98,.50,.015),n=21,R0=4.6,cc=(.30,.13,.02),z=0.):
    """daisy-like flower, disc top at z"""
    E_=link(S.objects.new('flower',None)); pm=mat('petal'+str(col),col,.5,bump=(6,.35,.05),spec=.3); cm=mat('disc'+str(cc),cc,.8); tip=mat('floret',(.98,.60,.05),.7)
    for r_ in range(2):
        for i in range(n):
            a=2*math.pi*(i+.5*r_)/n+R.uniform(-.05,.05); L=R0*R.uniform(.9,1.08)*(1 if r_ else .92); V=[];F=[]
            for k in range(13):
                u=k/12; w=.62*math.sin(math.pi*(.12+.86*u)**.8)**.8*(R0/4.6)
                for j in range(5): v=(j/4-.5)*2; V.append((1.5*R0/4.6+L*u,v*w,z-.45+.55*math.sin(u*2.2)-.35*u*u*1.8+.12*v*v-.10*r_))
            F=[(k*5+j,k*5+j+1,(k+1)*5+j+1,(k+1)*5+j) for k in range(12) for j in range(4)]; o=mesh('petal',V,F,pm,True); o.rotation_euler=(0,0,a); o.parent=E_
    d=prim('uv_sphere',cm,True,(0,0,z-.55),(2.0*R0/4.6,2.0*R0/4.6,.6),segments=40,ring_count=20,radius=1); d.parent=E_
    b=prim('cone',tip,True,(0,99,0),1,vertices=8,radius1=.085,radius2=.05,depth=.34).data; S.objects.remove(bpy.context.object)
    for i in range(520): r=1.95*R0/4.6*math.sqrt((i+.5)/520); a=i*2.39996; o=link(S.objects.new('fl',b)); h=.6*math.sqrt(max(0,1-(r/(2.0*R0/4.6))**2)); o.location=(r*math.cos(a),r*math.sin(a),z-.55+h+.06); o.rotation_euler=(-.4*r*math.sin(a)*.5,.4*r*math.cos(a)*.5,a); o.scale=(1,1,.7+.6*(r/2)); o.parent=E_
    return E_
def comb(nx=15,ny=17,s_=.62,depth=1.1,fill=.5,empty=None):
    """vertical honeycomb wall in the XZ plane, openings towards -Y at y=0; returns list of (x,z,honey object)"""
    wax=mat('wax',(.92,.50,.09),.42,bump=(7,.35,.05),spec=.5); hon=mat('honey',(.95,.38,.015),.06,emit=.12,ecol=(1,.35,.01),spec=1); V=[];F=[]; C=[]; hx=[(math.cos(math.pi/6+math.pi/3*k),math.sin(math.pi/6+math.pi/3*k)) for k in range(6)]; ro,ri=s_*1.0,s_*.875
    hd=mesh('hon',[(ri*.99*x,0,ri*.99*y) for x,y in hx]+[(0,-.05,0)],[(k,(k+1)%6,6) for k in range(6)],hon,True)
    for j in range(ny):
        for i in range(nx):
            x=(i-(nx-1)/2+.5*(j%2))*s_*math.sqrt(3); z=(j-(ny-1)/2)*s_*1.5; b=len(V)
            for r,y in((ro,0),(ri,-.03),(ri*.96,depth)): V+=[(x+r*p,y,z+r*q) for p,q in hx]
            for a in(0,6): F+=[(b+a+k,b+a+(k+1)%6,b+a+6+(k+1)%6,b+a+6+k) for k in range(6)]
            F.append(tuple(b+12+k for k in range(6))); o=None
            if R.random()<fill: o=link(S.objects.new('h',hd.data)); o.location=(x,R.uniform(.06,.40),z)
            C.append((x,z,o))
    hd.location=(0,999,0); w=mesh('comb',V,F,wax); return w,C,hd

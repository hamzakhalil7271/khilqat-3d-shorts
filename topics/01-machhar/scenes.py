import sys,json,os,time
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
from mosq import *
def dof(cam,p,t,f=.4): cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=f; cam.data.dof.focus_distance=(Vector(p)-Vector(t)).length
def bgset(up,mid,dn,k=1): f=Fog(up,mid,dn,0); f.bg.inputs[1].default_value=k; return f
def ground(col=(.62,.34,.22)): return grid(160,160,60,60,lambda x,y:-2.33+.25*fbm(x*.12,y*.12)-.25*fbm(0,0)-.0072*(x*x+y*y),skin_mat(col))
def lights(k=1): light('AREA',1500*k,(1,.93,.82),(5,-7,8),(0,0,0),size=4); light('AREA',1300*k,(.6,.8,1),(-6,6,6),(0,0,0),size=3)
def skinhairs():
    m=mat('sh',(.03,.02,.015),.5)
    for i in range(26):
        x,y=R.uniform(-14,14),R.uniform(-2,22)
        if abs(x)<5 and y<4: continue
        a=Vector((x,y,-2.6-.0072*(x*x+y*y))); L=R.uniform(3,5); tube(bez(a,a+Vector((.3,0,L*.7)),a+Vector((L*.7,.3,L*.8)),12),[.07*(1-k/12.5) for k in range(12)],m,6)
CO=dict(lab=(.95,.06,.03),max=(.02,.30,1),man=(1,.62,.02),hyp=(.05,.85,.22))
def needle(k,L=2.6,r=.05,teeth=False,n=24):
    """points along -Z from the origin"""
    m=mat('n_'+k+str(R.random()),CO[k],.22,.35,emit=.35,ecol=CO[k]); o=tube([(0,0,-L*i/n) for i in range(n+1)],[r*(1 if i<n*.82 else max(.04,(n-i)/(n*.18))) for i in range(n+1)],m,14)
    if teeth:
        T=[prim('cone',m,False,(r*1.05,0,-L*(.70+.27*j/9)),1,(0,2.35,0),vertices=8,radius1=r*.62*(1-j*.045),radius2=0,depth=r*1.7) for j in range(10)]; bpy.context.view_layer.update(); o=join([o]+T)
    return o
def hook(s,cam,D):
    bgset((.01,.09,.12),(.09,.36,.33),(.2,.12,.08),1); m=Mosquito(); ground(); skinhairs(); lights()
    def up(t):
        u=ease(t/D); p=Vector((4.6,-4.2,.35)).lerp(Vector((7.6,-10.6,2.5)),u); q=Vector((1.2,0,-.45)).lerp(Vector((-.2,0,-.75)),u); look(cam,p,q,36); dof(cam,p,(1.4,-.3,-.2),.45)
        m.root.location=(0,0,.05*math.sin(t*3)); m.root.rotation_euler=(0,.02*math.sin(t*3),0); return []
    return up
def fan(s,cam,D):
    bgset((.02,.09,.14),(.10,.34,.40),(.05,.08,.10),1); m=Mosquito(prob=False); lights(1.0)
    ks=[('max',1),('man',0),('lab',0),('hyp',0),('man',0),('max',1)]; N=[]
    for i,(k,te) in enumerate(ks): o=needle(k,2.5,.062 if k!='lab' else .085,te); N.append(o)
    sh=[tube([(0,0,-2.35*i/12) for i in range(13)],[.12]*11+[.14,.07],mat('sheath',(.09,.05,.03),.5,bump=(30,.6,.02)),18)]
    ax=m.pd; yax=Vector((0,1,0)); base=m.pb; 
    def up(t):
        u=t/D; op=ease((u-.10)/.22); f=ease((u-.22)/.33)
        # view from the front-left so the fan faces the lens
        cv=(Vector((7.2,-2.2,-.8))).normalized(); side=ax.cross(cv).normalized()
        sh[0].rotation_mode='QUATERNION'; d=Matrix.Rotation(-1.45*op,3,cv)@ax; d=(d-cv*.45*op).normalized(); sh[0].rotation_quaternion=d.to_track_quat('-Z','Y'); sh[0].location=base
        for i,o in enumerate(N):
            a=(i-2.5)*.235*f; w=.03*math.sin(t*4+i)*f; dd=Matrix.Rotation(a+w,3,cv)@ax; o.rotation_mode='QUATERNION'; o.rotation_quaternion=dd.to_track_quat('-Z','X'); o.location=base+side*(i-2.5)*.035*f+cv*.02
        p=Vector((6.6,-2.6,-.2)).lerp(Vector((5.6,-1.5,-1.0)),ease(u*1.4)); q=Vector((1.5,0,-.6)).lerp(Vector((2.1,0,-1.25)),ease(u*1.4)); look(cam,p,q,40); dof(cam,p,base+ax,.9); return [dict(t='6 SUIYAN',from_=.42)] if u>.42 else []
    return up
def section(s,cam,D,kind):
    """cut through the skin: surface z=0, vessel at z=-3.4"""
    bgset((.06,.20,.26),(.30,.55,.55),(.35,.08,.07),1); lights(.9)
    def slab(z0,z1,m,wob,y0=.0,flat=False):   # block behind the cut face y=0
        n=90; V=[];F=[]; X=[-9+18*i/n for i in range(n+1)]
        top=lambda x:z0+wob*(math.sin(x*1.7)+.5*math.sin(x*3.9+1)); bot=lambda x:z1+(.13*(math.sin(x*2.6)+.6*math.sin(x*5.1)) if z1>-6 and not flat else 0)
        for x in X: V+=[(x,y0,bot(x)),(x,y0,top(x)),(x,7,top(x)+.2)]
        for i in range(n): a=3*i; F+=[(a,a+3,a+4,a+1),(a+1,a+4,a+5,a+2)]
        return mesh('slab',V,F,m,False)
    sk=skin_mat((.66,.38,.26)); slab(.0,-.75,sk,.05,-.02); slab(-.45,-1.15,mat('epi',(.80,.40,.30),.5,bump=(9,.6,.08)),.02,-.01); dm_=mat('derm',(.78,.20,.17),.55,bump=(2.4,.7,.18)); slab(-.75,-2.9,dm_,.12,flat=True); slab(-4.62,-9,dm_,0); mesh('bk',[(-9,.03,-2.4),(9,.03,-2.4),(9,.03,-.2),(-9,.03,-.2)],[(0,1,2,3)],mat('bk',(.55,.14,.10),.6))
    fm=mat('fib',(.95,.52,.45),.5)
    for i in range(60):
        a=Vector((R.uniform(-6,6),-.02,R.uniform(-7,-1.5)))
        if abs(a.z+3.7)<1.1: continue
        d=Vector((R.uniform(-1,1),0,R.uniform(-.25,.25))); tube(bez(a-d,a+Vector((0,-.03,R.uniform(-.3,.3))),a+d,10),.022,fm,6)
    # vessel, open towards the camera
    zc=-3.75; vm=mat('ves',(.45,.012,.015),.25,bump=(3,.4,.08)); n=24; V=[];F=[]
    for i in range(41):
        x=-9+18*i/40
        for k in range(n+1): a=-math.pi/2+math.pi*k/n; V.append((x,1.0*math.cos(a)*.9+.01,zc+.85*math.sin(a)))
    F=[(i*(n+1)+k,(i+1)*(n+1)+k,(i+1)*(n+1)+k+1,i*(n+1)+k+1) for i in range(40) for k in range(n)]; mesh('ves',V,F,vm,True)
    hl=mat('hole',(.45,.012,.015),.4)
    wall=mat('wall',(.95,.35,.30),.35)
    for z in(zc+.87,zc-.87): tube([(-9+i*.5,-.04,z) for i in range(37)],.085,wall,10)
    rb=mat('rbc',(.85,.02,.015),.28,emit=.12); d=lathe([(.01,.045),(.09,.05),(.16,.085),(.21,.06),(.225,0),(.21,-.06),(.16,-.085),(.09,-.05),(.01,-.045)],20,rb); d.location=(0,99,0); C=[]
    for i in range(95): o=link(S.objects.new('c',d.data)); C.append((o,R.uniform(-8,8),R.uniform(.02,.62),R.uniform(-.62,.62),R.uniform(.8,1.3),R.random()*6))
    L=6.0; N={}; tip=mat('labium',(.09,.05,.03),.5,bump=(30,.6,.02))
    lab_=tube(bez((0,-.35,4.2),(-1.9,-.35,2.2),(-.12,-.35,.06),20),[.24]*17+[.27,.30,.2],tip,18)
    N['lab']=[(needle('lab',L+2,.115),0)]; N['max']=[(needle('max',L,.085,True),-.22),(needle('max',L,.085,True),.22)]; N['man']=[(needle('man',L,.07),-.42),(needle('man',L,.07),.42)]; N['hyp']=[(needle('hyp',L+1.3,.06),.30)]
    # mirrored teeth on the left one
    for v in N['max'][0][0].data.vertices: v.co.x*=-1
    N['max'][0][0].data.flip_normals()
    if kind=='suck':
        for m_ in(N['lab'][0][0].active_material,): p=[q for q in m_.node_tree.nodes if q.type=='BSDF_PRINCIPLED'][0]; p.inputs['Alpha'].default_value=.38; p.inputs['Emission Strength'].default_value=.12
        up_=[link(S.objects.new('u',d.data)) for _ in range(26)]; dm=mat('sal',(.15,1,.35),.1,emit=.9,ecol=(.1,.9,.25)); dr=[prim('uv_sphere',dm,True,segments=14,ring_count=8,radius=1) for _ in range(22)]; rs=[(R.uniform(-.5,1),R.uniform(-.3,.3),R.random()) for _ in dr]
    # cut edges the maxillae make: dark slit
    slit=mesh('slit',[(-1,-.035,0),(1,-.035,0),(.0,-.035,-1)],[(0,1,2)],mat('slit',(.16,.02,.02),.7))
    def up(t):
        u=t/D
        for o,x,y,z,sp,ph in C: o.location=((x+t*2.2*sp+9)%18-9,y,zc+z); o.rotation_euler=(ph+t*sp,ph*2+t*.7,0)
        if kind=='saw':
            dep=lerp(.1,2.55,ease(u*1.05)); sp=ease((u-.52)/.2)
            for i,(o,x) in enumerate(N['max']): o.location=(x*1.0,-.32,L-dep+.24*math.sin(t*15+i*math.pi)*(1-.5*sp))
            for i,(o,x) in enumerate(N['man']): sgn=-1 if i==0 else 1; o.location=(sgn*lerp(.05,.62,sp),-.30,L-dep*.93*ease((u-.40)/.2)+ (0 if u>.42 else .0)); o.rotation_euler=(0,-sgn*.075*sp,0); o.hide_render=u<.42
            N['lab'][0][0].location=(0,-.26,L+2-dep*.55); N['hyp'][0][0].hide_render=True
            slit.scale=(lerp(.36,.72,sp),1,dep+.05); p=Vector((lerp(-2.0,1.2,u),-9.5,lerp(1.8,.2,ease(u)))); q=Vector((0,0,lerp(-.1,-1.25,ease(u)))); look(cam,p,q,40); dof(cam,p,(0,-.3,-1),1.2)
            return [dict(t='AARI KI TARAH')] if u<.5 else [dict(t='JILD KO KHOLNA')]
        dep=lerp(2.5,3.75,ease(u*3.4)); wob=.35*math.sin(t*5)*(1-ease(u*3))
        for i,(o,x) in enumerate(N['max']): o.location=(x*1.35,-.32,L-2.5)
        for i,(o,x) in enumerate(N['man']): sgn=-1 if i==0 else 1; o.location=(sgn*.62,-.30,L-2.3); o.rotation_euler=(0,-sgn*.075,0)
        o=N['lab'][0][0]; o.location=(0,-.30,L+2-dep); o.rotation_euler=(0,wob*.12,0); hy=ease((u-.52)/.13); h=N['hyp'][0][0]; h.location=(.24,-.36,L+1.3-lerp(1.2,3.6,hy)); h.hide_render=False
        slit.scale=(.72,1,2.6)
        for i,q in enumerate(up_): k=((t*1.5/7+i/26)%1); q.hide_render=u<.27; q.location=(.035*math.sin(i*2.4),-.31,-dep+.15+k*7); q.scale=(.40,)*3; q.rotation_euler=(i+t*2,i,0)
        for q,(x,z,ph) in zip(dr,rs): k=(t*.8+ph)%1; q.hide_render=u<.62; q.location=(.24+x*k*2.4+k*.5,-.25,-3.55-k*.25+z*k*1.2); q.scale=(.085*(1-.5*k),)*3
        p=Vector((lerp(1.2,-1.2,u),-8.6,lerp(-.3,-1.6,ease(u*1.5)))); q=Vector((0,0,lerp(-1.4,-2.7,ease(u*1.5)))); look(cam,p,q,42); dof(cam,p,(0,-.3,-3),1.4)
        return [dict(t='KHOON KI NAALI')] if u<.5 else [dict(t='LUAAB')]
    return up
def saw(s,cam,D): return section(s,cam,D,'saw')
def suck(s,cam,D): return section(s,cam,D,'suck')
def bokeh(cols,n=40,k=6,y=(14,30)):
    for i in range(n): c=R.choice(cols); prim('ico_sphere',mat('bk%d'%i,c,1,emit=k,ecol=c),True,(R.uniform(-20,20),R.uniform(*y),R.uniform(-16,18)),subdivisions=2,radius=R.uniform(.15,.5))
def fly(s,cam,D):
    bgset((.02,.14,.34),(.16,.42,.46),(.05,.16,.05),1); m=Mosquito(fly=True); lights(1); bokeh([(.5,.8,.2),(1,.9,.5),(.3,.7,.3)],36,1.6)
    def up(t):
        u=t/D; a=lerp(-.75,.35,u); m.flap(t*17); m.root.rotation_euler=(.05*math.sin(t*2),-.12,0); m.root.location=(0,0,.10*math.sin(t*17+2.4)+.2*math.sin(t*1.7)); d=lerp(9.5,12.2,ease(u)); p=Vector((d*math.sin(a)+2,-d*math.cos(a),2.4)); look(cam,p,(.25,0,-.35),32); dof(cam,p,(.8,-.3,0),.5)
        return [dict(t=f'{int(500*ease(u*1.5))} BAAR / SECOND')]
    return up
def breath(s,cam,D):
    bgset((.004,.010,.035),(.012,.035,.09),(.004,.008,.02),1); m=Mosquito(fly=True); light('AREA',2400,(.45,.62,1),(-8,-6,8),(0,0,0),size=5); light('AREA',500,(1,.55,.25),(12,-2,1),(0,0,0),size=3)
    # sleeping face in profile, far behind on the right
    fm=mat('face',(.42,.23,.15),.5); P=[prim('uv_sphere',fm,True,(0,0,0),(3.1,2.5,3.6),segments=48,ring_count=32,radius=1),prim('uv_sphere',fm,True,(-2.8,0,-.1),(.95,.62,1.0),(0,.5,0),segments=24,ring_count=16,radius=1),prim('uv_sphere',fm,True,(-2.65,0,-1.35),(.45,.75,.24),segments=24,ring_count=16,radius=1),prim('uv_sphere',fm,True,(-2.6,0,-1.8),(.42,.70,.26),segments=24,ring_count=16,radius=1),prim('uv_sphere',fm,True,(-1.7,0,-2.9),(1.2,1.1,.9),segments=24,ring_count=16,radius=1),prim('uv_sphere',fm,True,(-2.55,0,1.15),(.6,1.5,.4),segments=24,ring_count=16,radius=1),prim('cylinder',fm,True,(.6,0,-5),1,vertices=32,radius=1.7,depth=5)]
    h=join(P); md=h.modifiers.new('r','REMESH'); md.mode='VOXEL'; md.voxel_size=.13; md.use_smooth_shade=True; sm=h.modifiers.new('s','SMOOTH'); sm.iterations=9; sm.factor=.6
    hm=mat('hair',(.012,.009,.008),.6,bump=(14,.8,.1)); hc=prim('uv_sphere',hm,True,(.75,0,.9),(3.0,2.65,3.35),segments=40,ring_count=26,radius=1); lid=mat('lid',(.03,.015,.01),.6)
    ey=tube(bez((-2.72,-1.25,.55),(-2.5,-1.75,.25),(-1.75,-2.05,.5),12),.055,lid); br=tube(bez((-2.65,-1.2,1.35),(-2.3,-1.8,1.65),(-1.45,-2.0,1.4),12),.11,lid)
    E=link(S.objects.new('H',None)); [setattr(o,'parent',E) for o in(h,hc,ey,br)]; E.scale=(1.25,)*3
    cm=mat('co2',(.35,.9,1),1,emit=2.6,ecol=(.15,.65,1)); b=prim('ico_sphere',cm,subdivisions=1,radius=1).data; S.objects.remove(bpy.context.object); Q=[(link(S.objects.new('q',b)),R.random(),R.gauss(0,1),R.gauss(0,1),R.uniform(.03,.09),R.random()*6) for _ in range(420)]
    F0=Vector((11,9,-.6))
    def up(t):
        u=t/D; E.location=F0; mp=Vector((-3.2,0,.3)).lerp(Vector((3.0,4.2,-.1)),ease(u*.95)); m.flap(t*70+R.random()*1.5,.8); yaw=math.atan2(4.2,6.2); m.root.location=mp+Vector((0,.25*math.sin(t*3),.25*math.sin(t*4.1))); m.root.rotation_euler=(.12*math.sin(t*3),-.1,yaw); m.root.scale=(.95,)*3
        src=F0+Vector((-3.7,-.3,-1.0)); dst=Vector((-5,-1.5,.6))
        for o,ph,a,c,sz,w in Q: k=(ph+t*.16)%1; sp=.15+2.0*k; pos=src.lerp(dst,k); o.location=pos+Vector((.4*math.sin(w+t),a*sp*.55+.4*math.sin(k*9+t),c*sp*.55+.35*math.sin(k*7+w*.3))); o.scale=(sz*min(1,k*8)*(1.3-k),)*3
        p=Vector((-7.5,-13,1.6)).lerp(Vector((-3.0,-11.5,1.0)),ease(u)); q=Vector((1.2,2,-.2)).lerp(Vector((5.4,5,-.6)),ease(u)); look(cam,p,q,28); dof(cam,p,mp.lerp(F0,.12),.55); return [dict(t='SAANS (CO2)')] if u>.3 else []
    return up
def eggs(s,cam,D):
    bgset((.002,.012,.04),(.004,.04,.09),(.002,.02,.05),1); m=Mosquito(xray=True); m.rest()
    em=mat('egg',(1,.50,.10),.35,emit=.22,ecol=(1,.36,.05)); bl=mat('blood',(.9,.02,.02),.3,emit=.9,ecol=(.9,.02,.01)); base=prim('uv_sphere',em,True,(0,0,0),(.17,.066,.066),segments=16,ring_count=10,radius=1); bpy.ops.object.transform_apply(scale=True); base.location=(0,99,0); G=[]
    for i in range(85):
        k=R.uniform(.16,.86); c=Vector(m.abax[int(k*140)]); r=.33*(1-max(0,(k-.7)/.3)**2*.6)*math.sqrt(R.random()); a=R.random()*6.283; o=link(S.objects.new('e',base.data)); o.location=c+Vector((0,r*math.cos(a),r*math.sin(a))); o.rotation_euler=(R.random(),R.uniform(-.3,.5),R.uniform(-.4,.4)); G.append((o,k,R.random()))
    bs=[(prim('uv_sphere',bl,True,segments=14,ring_count=8,radius=1),i/26) for i in range(26)]; way=[m.pb+m.pd*m.pl,m.pb,Vector((1.3,0,-.12)),Vector((.4,0,-.05)),Vector((-.6,0,.10)),Vector((-1.6,0,.0))]
    fl=mat('fl',(.01,.06,.10),.12,spec=.8); prim('plane',fl,size=80,loc=(0,0,-2.36)); light('AREA',300,(.2,.6,1),(4,-6,7),(0,0,0),size=5)
    def up(t):
        u=t/D; a=lerp(.35,-.55,u); d=lerp(11,8.0,ease(u*1.2)); p=Vector((d*math.sin(a)-1.0,-d*math.cos(a),1.7)); q=Vector((-.4,0,-.4)).lerp(Vector((-1.9,0,-.2)),ease(u*1.2)); look(cam,p,q,38)
        for o,ph in bs:
            k=((ph+t*.42)%1)*5; i=min(4,int(k)); o.location=way[i].lerp(way[i+1],k-i); o.scale=(.075 if i<1 else .11,)*3
        for o,k,rn in G: g=clamp((u-.30-.4*rn)/.12); o.hide_render=g<=0; g=1+2.2*(g-1)**3+1.2*(g-1)**2; o.scale=(max(.01,g),)*3
        return [dict(t='ANDE')] if u>.5 else []
    return up
def ayat(s,cam,D):
    bgset((.003,.008,.035),(.05,.07,.16),(.01,.012,.03),1); m=Mosquito(); 
    lm=mat('leaf',(.03,.20,.05),.6,bump=(5,.5,.06),spec=.3); g=grid(90,60,19,7.5,lambda x,y:-2.33-.010*x*x-.05*abs(y)**1.5+.10*math.exp(-(y/.12)**2)*0,lm)
    for v in g.data.vertices: x=(v.co.x+9.5)/19; v.co.y*=math.sin(math.pi*min(1,max(0,x))**.8)**.7+.02
    vn=mat('vein',(.10,.30,.10),.4); tube([(-9.3+.47*i,0,-2.34-.010*(-9.3+.47*i)**2) for i in range(40)],[.09*(1-i/42) for i in range(40)],vn,8)
    for i in range(12):
        for y in(-1,1): x=-7+i*1.15; tube([(x+.33*k*1.1,y*k*.33,-2.35-.010*(x+.36*k)**2-.05*(k*.33)**1.5) for k in range(8)],[.04*(1-k/9) for k in range(8)],vn,6)
    mm=mat('moon',(1,.93,.75),1,emit=5,ecol=(1,.88,.62)); prim('uv_sphere',mm,True,(-9,40,15.5),segments=48,ring_count=24,radius=3.6); st=mat('st',(1,.85,.5),1,emit=14,ecol=(1,.78,.4)); Z=[]
    for i in range(130): o=prim('ico_sphere',st,True,(R.uniform(-22,22),R.uniform(26,40),R.uniform(-3,36)),subdivisions=1,radius=R.uniform(.04,.13)); Z.append((o,o.scale.x,R.random()*6))
    light('AREA',1500,(.55,.7,1),(-6,7,8),(0,0,0),size=4); light('AREA',650,(1,.72,.40),(6,-6,4),(0,0,0),size=4)
    def up(t):
        u=t/D; m.root.location=(0,0,.04*math.sin(t*2.5)); p=Vector((3.5,-13.5,-.6)).lerp(Vector((-.5,-12.5,-.9)),ease(u)); look(cam,p,(-.3,0,lerp(.9,1.7,ease(u))),27); dof(cam,p,(.5,-.3,0),1.6)
        for o,q,w in Z: o.scale=(1+.35*math.sin(t*3+w),)*3
        return [dict(t='SURAH AL-BAQARAH 2:26',k='gold')] if u>.12 else []
    return up
def end(s,cam,D):
    bgset((.01,.09,.12),(.09,.36,.33),(.2,.12,.08),1); m=Mosquito(); ground(); skinhairs(); lights()
    def up(t):
        u=ease(t/D); a=lerp(1.25,.70,u); d=lerp(12.5,6.3,u); p=Vector((d*math.sin(a),-d*math.cos(a),lerp(4.0,.35,u))); look(cam,p,Vector((-.6,0,-.6)).lerp(Vector((1.2,0,-.45)),u),36); dof(cam,p,(1.4,-.3,-.2),.45); m.root.location=(0,0,.05*math.sin(t*3)); return []
    return up
if __name__=='__main__':
    # scenes.py idx mode ; mode = still:<u,u> | shard k n
    i=int(sys.argv[1]); E=json.load(open('w/s.json'))['scenes'][i]; D=E['dur']; mode=sys.argv[2]
    s,cam=reset((648,1152) if mode=='shard' else (360,640),9 if mode=='shard' else 8); s.cycles.transparent_max_bounces=10 if E['id']!='eggs' else 24; s.cycles.adaptive_threshold=.08
    if len(sys.argv)>5: s.render.threads_mode='FIXED'; s.render.threads=int(sys.argv[5])
    R.seed(4); up=globals()[E['id']](s,cam,D); n=round(D*24)
    if mode=='still':
        for a in sys.argv[3].split(','): q=time.time(); up(float(a)*D); s.render.filepath=os.path.abspath(f's_{i}_{a}.jpg'); bpy.ops.render.render(write_still=True); print('T',E['id'],a,round(time.time()-q,1),flush=True)
    else:
        os.makedirs(f'w/f{i}',exist_ok=True); k,N=int(sys.argv[3]),int(sys.argv[4])
        for j in range(k,n,N):
            L=up(j/24); f=os.path.abspath(f'w/f{i}/{j:04d}.jpg'); json.dump(L,open(f[:-3]+'json','w'))
            if os.path.exists(f): continue
            s.render.filepath=f; bpy.ops.render.render(write_still=True)
        print('DONE',i,k,flush=True)

import sys,json,os,time
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
from bee import *
def dof(cam,p,t,f=.6): cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=f; cam.data.dof.focus_distance=(Vector(p)-Vector(t)).length
def bgset(up,mid,dn,k=1): f=Fog(up,mid,dn,0); f.bg.inputs[1].default_value=k; return f
def lights(k=1): light('AREA',1500*k,(1,.93,.82),(5,-7,8),(0,0,0),size=4); light('AREA',1100*k,(.7,.85,1),(-6,6,6),(0,0,0),size=3)
def hive(k=1): bgset((.05,.02,.005),(.10,.045,.01),(.03,.012,.003),1); light('AREA',2600*k,(1,.78,.48),(-7,-13,10),(0,0,0),size=5); light('AREA',900*k,(1,.60,.28),(9,-9,-5),(0,0,0),size=4)
def onwall(b,x,z,a,wag=0,lift=0):
    """sit on the comb wall; a = heading measured from straight up, clockwise"""
    a+=wag; d=Vector((math.sin(a),0,math.cos(a))); n=Vector((0,-1,0)); y=n.cross(d); b.root.rotation_mode='QUATERNION'; b.root.rotation_quaternion=Matrix((d,y,n)).transposed().to_quaternion(); b.root.location=(x,-1.75-lift,z)
def bokeh(cols,n,k,y=(12,28)):
    for i in range(n): c=R.choice(cols); prim('ico_sphere',mat('bk%d'%i,c,1,emit=k,ecol=c),True,(R.uniform(-18,18),R.uniform(*y),R.uniform(-12,18)),subdivisions=2,radius=R.uniform(.06,.24))
def hook(s,cam,D):
    hive(); comb(17,23); b=Bee(); b.rest()
    def up(t):
        u=ease(t/D); z=-1.6+1.0*t; onwall(b,.35*math.sin(t*16),z,.35,.30*math.sin(t*16+.8)); [setattr(w,'rotation_euler',(y*(.10+.12*math.sin(t*70)),.1,y*(.95+.05*math.sin(t*61)))) for w,y,k in b.wings]
        p=Vector((3.4,-8.2,-2.2+z)).lerp(Vector((1.2,-14.5,-1.0)),u); q=Vector((.3,-1.6,z+.4)).lerp(Vector((0,-1,-.6)),u); look(cam,p,q,36); dof(cam,p,(.4,-2.2,z+.8),.7); return []
    return up
def eyes(s,cam,D):
    bgset((.03,.22,.40),(.12,.42,.50),(.10,.30,.06),1); lights(); b=Bee(ocelli_glow=True); flower(z=-1.75); oc=[n for n in b.ocm.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]; ey=[n for n in b.eyem.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]; ey.inputs['Emission Color'].default_value=(1,.45,.05,1)
    def up(t):
        u=t/D; v=ease((u-.30)/.38); ey.inputs['Emission Strength'].default_value=.35*max(0,math.sin(math.pi*clamp((u-.12)/.30))); oc.inputs['Emission Strength'].default_value=.15+3.2*ease((u-.45)/.15); b.root.rotation_euler=(0,.03*math.sin(t*3),.04*math.sin(t*2.1))
        p=Vector((5.4,-4.6,.5)).lerp(Vector((4.4,-1.9,3.4)),v); q=Vector((1.2,-.1,-.2)).lerp(Vector((1.35,0,.22)),v); look(cam,p,q,46); dof(cam,p,(1.45,-.2,.3),1.0); n=1 if u<.22 else 2 if u<.5 else 3 if u<.57 else 4 if u<.64 else 5; return [dict(t=f'{n} AANKHEIN')] if u>.10 else []
    return up
def crop(s,cam,D):
    bgset((.006,.010,.030),(.01,.05,.09),(.004,.012,.02),1); b=Bee(xray=True,pollen=False); flower((.30,.12,.35),z=-1.75,cc=(.10,.05,.02)); light('AREA',420,(.55,.65,1),(5,-7,8),(0,0,0),size=5)
    nm=mat('nect',(1,.42,.02),.15,emit=.55,ecol=(1,.32,.0)); sac=prim('uv_sphere',nm,True,segments=32,ring_count=20,radius=1); gm=mat('gut',(.25,.75,.45),.4,emit=.5,ecol=(.1,.7,.35)); tube([(-1.75,0,-.10),(-2.2,0,-.20),(-2.7,0,-.38),(-3.0,0,-.5)],[.10,.24,.20,.06],gm)
    way=[Vector(p) for p in((1.72,0,-1.6),(1.80,0,-.95),(1.66,0,-.45),(1.25,0,-.10),(.3,0,-.05),(-.75,0,.0),(-1.15,0,.0))]; B=[prim('uv_sphere',nm,True,segments=14,ring_count=8,radius=1) for _ in range(20)]
    def up(t):
        u=t/D; g=ease((u-.12)/.75); r=lerp(.13,.50,g); sac.scale=(r*1.05,r,r); sac.location=(-1.28,0,.0+.02*math.sin(t*4))
        for i,o in enumerate(B): k=((i/20+t*.38)%1)*6; j=min(5,int(k)); o.location=way[j].lerp(way[j+1],k-j); o.scale=(.085,)*3
        a=lerp(.55,-.35,u); d=lerp(11.5,8.2,ease(u*1.3)); p=Vector((d*math.sin(a),-d*math.cos(a),1.6)); look(cam,p,Vector((.1,0,-.6)).lerp(Vector((-.6,0,-.35)),ease(u*1.3)),38); return [dict(t='RAS KI THAILI')] if u>.25 else []
    return up
def dance(s,cam,D):
    hive(1.05); comb(19,25,fill=.42); b=Bee(); b.rest(); A0=.75; d=Vector((math.sin(A0),0,math.cos(A0))); o0=Vector((-1.6,0,-2.6))
    gm=mat('arrow',(1,.80,.15),.4,emit=2.2,ecol=(1,.62,.05)); sh=prim('cylinder',gm,True,vertices=20,radius=.13,depth=1); hd=prim('cone',gm,True,vertices=28,radius1=.42,radius2=0,depth=.9); wm=mat('vert',(1,1,1),.5,emit=1.2); ds=[prim('cylinder',wm,True,(o0.x,-.35,o0.z+.9+.72*i),vertices=10,radius=.055,depth=.40) for i in range(11)]
    sm=mat('sunn',(1,.75,.2),.6,emit=5,ecol=(1,.62,.10)); S0=Vector((o0.x,-.8,o0.z+9.4)); sun=prim('uv_sphere',sm,True,tuple(S0),segments=32,ring_count=20,radius=.62); ry=[prim('cone',sm,True,tuple(S0+Vector((math.sin(k*math.pi/4),0,math.cos(k*math.pi/4)))*1.05),(1,1,1),(0,k*math.pi/4,0),vertices=10,radius1=.13,radius2=0,depth=.45) for k in range(8)]
    fm=[]; F_=flower((.95,.30,.45),n=16,R0=1.25,z=0,cc=(.35,.15,.02)); F_.rotation_euler=(math.pi/2,0,0)
    def up(t):
        u=t/D; ph=(t*.62)%1; L=lerp(2.6,5.6,ease((u-.66)/.25)); run=ph<.72; k=ease(ph/.72) if run else 1-ease((ph-.72)/.28); wag=.34*math.sin(t*17)*(1 if run else .1); side=0 if run else 1.5*math.sin(math.pi*(ph-.72)/.28); n=Vector((d.z,0,-d.x)); pos=o0+d*(.2+k*L*.75)+n*(side+(.18*math.sin(t*17) if run else 0)); onwall(b,pos.x,pos.z,A0+(0 if run else -.5*math.sin(math.pi*(ph-.72)/.28)),wag)
        show=ease((u-.24)/.10); q=d.to_track_quat('Z','Y').to_euler(); l=max(.01,(L+1.2)*show)
        for o in(sh,hd): o.hide_render=show<=0; o.rotation_euler=q
        sh.scale=(1,1,l); sh.location=o0+d*(l/2)+Vector((0,-.42,0)); hd.location=o0+d*(l+.35)+Vector((0,-.42,0)); F_.location=o0+d*(l+1.9)+Vector((0,-.9,0)); f=ease((u-.34)/.1); F_.scale=(max(.001,f),)*3
        for i,o in enumerate(ds): o.hide_render=u<.22+.012*i
        for o in[sun]+ry: o.hide_render=u<.30
        p=Vector((lerp(2.2,1.2,ease(u*2)),lerp(-13,-21,ease(u*2.6)),lerp(-1.5,1.2,ease(u*2)))); look(cam,p,(lerp(-.4,1.0,ease(u*2)),-1,lerp(-.8,1.1,ease(u*2))),36); dof(cam,p,(0,-1.5,0),2.0); return [dict(t='NAACH KA RUKH')] if .26<u<.66 else [dict(t='LAMBA = DOOR')] if u>=.66 else []
    return up
def comb_(s,cam,D):
    hive(); w,C,hd=comb(15,23,fill=1.0); b=Bee(); b.rest(); order=sorted(C,key=lambda c:math.hypot(c[0]-.4,c[1]+.6)+R.uniform(-.4,.4)); ys={id(c[2]):c[2].location.y for c in C}
    def up(t):
        u=t/D
        for i,(x,z,o) in enumerate(order): g=ease((u-.12-.62*i/len(order)*1.6)/.12); o.location.y=lerp(1.08,ys[id(o)]*.6,g); o.hide_render=g<=0
        onwall(b,2.4+.1*math.sin(t*2),2.3,-2.4,.04*math.sin(t*5)); p=Vector((-3.6,-6.2,-3.0)).lerp(Vector((1.4,-13.5,.6)),ease(u)); q=Vector((-.2,0,-.8)).lerp(Vector((.6,-.4,.3)),ease(u)); look(cam,p,q,36); dof(cam,p,q,.9); return [dict(t='6 KONE')] if u<.52 else [dict(t='SHEHAD')]
    return up
def spoon(s,cam,D):
    bgset((.03,.10,.16),(.10,.26,.30),(.03,.02,.015),1); lights(1.1); tm=mat('table',(.20,.085,.035),.42,bump=(1.2,.3,.05)); prim('plane',tm,size=70,loc=(0,0,-1.75)); mt=mat('steel',(.80,.80,.82),.16,1.0); hm=mat('hny',(.90,.26,.005),.05,emit=.10,ecol=(1,.25,.0),spec=.6)
    V=[];F=[]; a,c=3.0,2.0
    for sh in(1,.955):
        for i in range(15):
            r=i/14
            for k in range(48): q=2*math.pi*k/48; V.append((a*r*math.cos(q)*(1+.10*math.cos(q)),c*r*math.sin(q),-1.05*(1-r*r)*sh+(0 if sh==1 else .055)))
    for sft in(0,15*48): F+=[(sft+i*48+k,sft+i*48+(k+1)%48,sft+(i+1)*48+(k+1)%48,sft+(i+1)*48+k) for i in range(14) for k in range(48)]
    F+=[(14*48+k,14*48+(k+1)%48,29*48+(k+1)%48,29*48+k) for k in range(48)]; sp=mesh('spoon',V,F,mt,True); hn=tube([(-3.2,0,-.05),(-4.4,0,.35),(-6.5,0,.75),(-11,0,1.1)],[.42,.30,.30,.45],mt,20); hn.scale=(1,1,.45); E_=link(S.objects.new('sp',None)); sp.parent=hn.parent=E_; E_.location=(0,0,-.62)
    pool=prim('uv_sphere',hm,True,segments=40,ring_count=24,radius=1); drop=prim('uv_sphere',hm,True,segments=24,ring_count=16,radius=1); thr=prim('cylinder',hm,True,vertices=14,radius=1,depth=1); b=Bee(fly=True)
    def up(t):
        u=t/D; g=ease((u-.30)/.22); pool.scale=(max(.01,.98*g),max(.01,.80*g),max(.01,.24*g)); pool.location=(.1,0,-1.52+.02); f=clamp((u-.12)/.20); z=lerp(2.3,-1.4,f**1.8); drop.hide_render=f>=1; drop.location=(.1,0,z); drop.scale=(.24,.24,.32); thr.hide_render=f>=1 or f<=.02; thr.scale=(.035,.035,max(.01,2.4-z)); thr.location=(.1,0,(2.4+z)/2+.1)
        b.flap(t*60+R.random()); b.root.location=(1.6+.2*math.sin(t*2),2.3,2.9+.18*math.sin(t*3.1)); b.root.rotation_euler=(.05*math.sin(t*2),.12,-2.5); b.root.scale=(.95,)*3
        a=lerp(-.35,.30,u); d_=lerp(15.5,12.0,ease(u)); p=Vector((d_*math.sin(a),-d_*math.cos(a),lerp(5.2,6.2,u))); look(cam,p,(-.2,.2,lerp(.7,.1,ease(u))),36); dof(cam,p,(0,-.3,-1),1.0); return [dict(t='1/12 CHAMACH')] if u>.5 else []
    return up
def ayat(s,cam,D):
    bgset((.05,.06,.20),(.95,.42,.12),(.20,.10,.04),1); b=Bee(); flower((.95,.22,.10),z=-1.75); light('AREA',1500,(1,.62,.28),(-5,8,5),(0,0,0),size=4); light('AREA',800,(1,.80,.60),(6,-8,5),(0,0,0),size=5); bokeh([(1,.65,.20),(1,.80,.45),(1,.45,.15)],60,2.2); prim('uv_sphere',mat('sun',(1,.75,.4),1,emit=7,ecol=(1,.62,.25)),True,(-6.5,40,10.5),segments=40,ring_count=24,radius=3.4)
    mm=mat('mtn',(.16,.07,.09),1,emit=.05); grid(90,6,90,8,lambda x,y:3.8*abs(fbm(x*.07,.3))+2.2*math.sin(x*.12+1)-1.5,mm).location=(0,38,-7)
    def up(t):
        u=ease(t/D); p=Vector((4.8,-11.5,.4)).lerp(Vector((-1.8,-13.0,.8)),u); look(cam,p,(-.3,0,lerp(.3,.9,u)),34); dof(cam,p,(.6,-.6,0),.9); b.root.rotation_euler=(0,.02*math.sin(t*3),0); return [dict(t='SURAH AN-NAHL 16:68-69')] if t>.6 else []
    return up
def end(s,cam,D):
    bgset((.03,.22,.40),(.12,.42,.50),(.10,.30,.06),1); lights(); b=Bee(); flower(z=-1.75); bokeh([(.9,.9,.4),(.5,.8,.3),(1,.8,.5)],30,1.2)
    def up(t):
        u=ease(t/D); a=lerp(-.2,.95,u); d=lerp(14.5,7.2,u); p=Vector((d*math.sin(a),-d*math.cos(a),lerp(4.6,1.3,u))); look(cam,p,Vector((-.4,0,-.6)).lerp(Vector((1.0,0,-.15)),u),36); dof(cam,p,(1.3,-.5,0),.7); b.root.rotation_euler=(0,.03*math.sin(t*3),.05*math.sin(t*1.7)); return []
    return up
FN=dict(hook=hook,eyes=eyes,crop=crop,dance=dance,comb=comb_,spoon=spoon,ayat=ayat,end=end)
if __name__=='__main__':
    i=int(sys.argv[1]); E=json.load(open('w/s.json'))['scenes'][i]; D=E['dur']; mode=sys.argv[2]
    s,cam=reset((648,1152) if mode=='shard' else (360,640),9 if mode=='shard' else 8); s.cycles.transparent_max_bounces=24 if E['id']=='crop' else 10; s.cycles.adaptive_threshold=.08
    R.seed(4); up=FN[E['id']](s,cam,D); n=round(D*24)
    if mode=='still':
        for a in sys.argv[3].split(','): q=time.time(); up(float(a)*D); s.render.filepath=os.path.abspath(f's_{i}_{a}.jpg'); bpy.ops.render.render(write_still=True); print('T',E['id'],a,round(time.time()-q,1),flush=True)
    else:
        os.makedirs(f'w/f{i}',exist_ok=True); k,N=int(sys.argv[3]),int(sys.argv[4])
        for j in range(k,n,N):
            L=up(j/24); f=os.path.abspath(f'w/f{i}/{j:04d}.jpg'); json.dump(L,open(f[:-3]+'json','w'))
            if os.path.exists(f): continue
            s.render.filepath=f; bpy.ops.render.render(write_still=True)
        print('DONE',i,k,flush=True)

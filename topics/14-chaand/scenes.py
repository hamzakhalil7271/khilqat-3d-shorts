import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
from life import *
def hook(s,cam,D):
    space(); m=moon(3); e=earth(3); e.location=(-10,34,9)
    def f(t,u): m.rotation_euler=(0,0,t*.05); e.rotation_euler=(.3,0,t*.10)
    return shot(cam,D,(-2.2,-7.0,.6),(1.8,-15.5,1.4),(.4,0,.2),(-1.2,0,.8),f)
def rate(s,cam,D):
    space(e=30000); e=earth(2.2); m=moon(.75); L=prim('cylinder',mat('ln',(1,.75,.2),.4,emit=2,ecol=(1,.6,.1)),True,vertices=12,radius=.03,depth=1); a=Vector((-.9,0,-3.2)); e.location=a; q=Vector((.28,0,.96)).normalized()
    def f(t,u): d=lerp(4.4,7.4,ease(u)); m.location=a+q*d; e.rotation_euler=(.3,0,t*.15); L.location=a+q*((d+1.45)/2); L.scale=(1,1,d-2.95); L.rotation_euler=(0,math.atan2(q.x,q.z),0)
    return shot(cam,D,(0,-17,0),(.3,-18.5,.2),(0,0,0),(0,0,.2),f,'HAR SAAL 3.8 CM',.15)
def tide(s,cam,D):
    space(e=30000); e=earth(2.0); w=prim('uv_sphere',mat('ocn',(.10,.45,.90),.08,alpha=.42,spec=1,emit=.12,ecol=(.1,.5,1)),True,segments=64,ring_count=40,radius=1); m=moon(.7); gm=mat('pl',(.5,.85,1),.3,emit=2.6,ecol=(.3,.7,1)); B=[(prim('uv_sphere',gm,True,segments=10,ring_count=6,radius=.05),R.random(),R.uniform(-.5,.5)) for _ in range(30)]
    def f(t,u):
        a=.75+t*.14; d=5.2+.8*ease((u-.5)/.5); q=Vector((math.cos(a),math.sin(a)*.35,math.sin(a))).normalized(); m.location=q*d; k=ease(u/.3); w.scale=(2.05+.62*k,2.05,2.05); w.rotation_mode='QUATERNION'; w.rotation_quaternion=(q+Vector((-q.z,0,q.x))*.18).to_track_quat('X','Z'); e.rotation_euler=(.2,0,t*.35)
        for o,h,y in B: v=(h+t*.4)%1; v=1-v if u<.45 else v; o.location=q*lerp(2.6,d-.7,v)+Vector((-q.z,.4,q.x))*y*(1-v)
    return shot(cam,D,(1.2,-17,1),(1.0,-19,2),(1.2,0,1.4),(.8,0,1.8),f,lambda u:'SAMANDAR KA UBHAAR' if u<.45 else 'CHAAND DOOR',.12)
def ayat(s,cam,D):
    bgset((.004,.008,.035),(.06,.05,.12),(.10,.05,.05),1); L=light('SUN',5,(1,.95,.85)); m=moon(2.7); m.location=(0,0,2.0); bokeh([(1,1,1)],130,3,(24,44),(-12,32)); [setattr(o,'scale',o.scale*.42) for o in bpy.context.scene.objects if o.name.startswith('Ico')]; tm=mat('palm',(.012,.010,.012),1); p=Vector((2.3,-3,-2.4)); tube(bez((3.0,-3,-10),(2.0,-3,-5),p,12),[.26-.008*i for i in range(12)],tm,10)
    for k in range(13):
        a=k*2*math.pi/13; d=Vector((math.cos(a),.5*math.sin(a),0)); c=bez(p,p+d*1.3+Vector((0,0,1.0)),p+d*2.7+Vector((0,0,-.9)),16); tube(c,.03,tm,5); V=[];F=[]
        for i in range(2,16):
            for q in(-1,1): n=Vector((-d.y,d.x,0)).normalized()*q; j=len(V); V+=[c[i],c[i]+Vector((0,0,.07)),c[i]+n*.55+d*.25+Vector((0,0,-.42))]; F.append((j,j+1,j+2))
        mesh('lf',V,F,tm)
    def f(t,u): a=lerp(.2,2.25,ease(u*1.05)); L.rotation_euler=Vector((-math.sin(a),math.cos(a),-.10)).to_track_quat('-Z','Y').to_euler()
    return shot(cam,D,(.6,-15.5,-.6),(-.2,-17,-.2),(.3,0,.8),(.1,0,.9),f,'SURAH YA-SIN 36:39',.10)
def end(s,cam,D):
    space(); m=moon(3); return shot(cam,D,(3,-16,1.5),(-1.2,-8.0,.5),(0,0,0),(.2,0,.2),lambda t,u:setattr(m,'rotation_euler',(0,0,.8+t*.06)))
if __name__=='__main__': run(dict(hook=hook,rate=rate,tide=tide,ayat=ayat,end=end),transp=())

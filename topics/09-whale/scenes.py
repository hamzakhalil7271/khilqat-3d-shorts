import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
from life import *
def shoal(n=26):
    m=mat('fsh',(.55,.65,.72),.35,.3); d=fish(m); d.location=(0,99,0); L=[(link(S.objects.new('f',d.data)),R.uniform(-7,7),R.uniform(-6,3),R.uniform(-3.5,3.5)) for _ in range(n)]
    for o,*_ in L: o.scale=(.10,.16,.16); o.rotation_euler=(0,0,-math.pi/2)
    return lambda t:[setattr(o,'location',((x+1.1*t+8)%16-8,y,z+.1*math.sin(t*3+x))) for o,x,y,z in L]
def swim(w,t): w.swim(t); w.root.location=(0,0,.25*math.sin(t*2-1)); w.root.rotation_euler=(.04*math.sin(t),.05*math.sin(t*2),0)
def hook(s,cam,D):
    sea(); w=Whale(); F=shoal(); return shot(cam,D,orbit((3.4,0,0),.9,7.5,-.4),orbit((0,0,0),.95,21,1.2),(3.6,0,-.1),(.2,0,0),lambda t,u:(swim(w,t),F(t)))
def tongue(s,cam,D):
    dark(); w=Whale(True); m=mat('tng',(1,.30,.30),.5,emit=.7,ecol=(1,.14,.12)); g=prim('uv_sphere',m,True,(4.0,0,-.35),(1.35,.62,.26),(0,.05,0),segments=32,ring_count=20,radius=1); g.parent=w.root; e=Elephant(); e.root.scale=(.34,)*3; e.root.location=(3.4,-2.4,-3.0); light('AREA',900,(1,.95,.9),(4,-12,2),(3,-2,-3),size=4)
    return shot(cam,D,orbit((1,0,-.6),.15,21,.8),orbit((3.7,0,-1.1),.25,10.5,.6),(1,0,-.6),(3.7,0,-1.2),lambda t,u:swim(w,t*.6),'ZUBAAN = HAATHI',.4)
def hrt(s,cam,D):
    dark(); w=Whale(True); h=Heart(); m=bsdf(h.body.data.materials[0]); m.inputs['Emission Color'].default_value=(1,.05,.03,1); m.inputs['Emission Strength'].default_value=.5
    def f(t,u): swim(w,t*.6); h.beat(t,48); h.root.scale=h.root.scale*.30; h.root.location=(2.3,0,-.15+w.root.location.z)
    return shot(cam,D,orbit((1.5,0,0),.1,15,.8),orbit((2.3,0,-.1),.2,5.0,.3),(1.5,0,0),(2.3,0,-.1),f,'DIL = GAARI',.3)
def call(s,cam,D):
    sea(); w=Whale(); w.root.scale=(.55,)*3; W=[prim('torus',glow('wv%d'%i,(.35,.85,1),1.6),True,(0,0,0),1,(0,math.pi/2,0),major_radius=1,minor_radius=.018,major_segments=72,minor_segments=8) for i in range(7)]
    def f(t,u):
        w.swim(t)
        for i,o in enumerate(W): q=(i/7+t*.28)%1; o.location=(3.2+9*q,0,0); r=.3+3.6*q; o.scale=(r,r,1); o.hide_render=q>.97
    return shot(cam,D,orbit((1.5,0,0),.45,13,1.0),orbit((3.4,0,0),.75,19,2.4),(1.0,0,0),(3.0,0,0),f,lambda u:f'{int(16*ease((u-.25)/.35))*100} KM',.27)
def ayat(s,cam,D):
    bgset((.02,.10,.22),(.004,.03,.08),(.001,.004,.015),1); light('AREA',3800,(.50,.75,1),(-3,2,15),(0,0,0),size=7); light('AREA',900,(.35,.6,1),(8,-13,3),(0,0,0),size=7); bokeh([(.6,.85,1)],60,.8,(-6,24),(-9,12)); w=Whale()
    for i in range(6): prim('cone',glow('gr%d'%i,(.35,.65,1),.10,axis=2),True,(-6+2.4*i,3,6),1,(0,.15,0),vertices=24,radius1=1.6,radius2=.4,depth=18)
    return shot(cam,D,(7,-17,-1.6),(-3,-19.5,.4),(.6,0,.2),(.2,0,.8),lambda t,u:swim(w,t*.8),lambda u:'SURAH AS-SAFFAT 37:142' if u<.55 else 'SURAH AL-ANBIYA 21:87-88',.10)
def end(s,cam,D):
    sea(); w=Whale(); F=shoal(); return shot(cam,D,orbit((0,0,0),.3,21,1.5),orbit((3.6,-1,-.2),.55,5.6,.2),(0,0,0),(3.5,-1,-.2),lambda t,u:(w.swim(t*.7,.6),F(t)))
if __name__=='__main__': run(dict(hook=hook,tongue=tongue,hrt=hrt,call=call,ayat=ayat,end=end),transp=('tongue','hrt'))

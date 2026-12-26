import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
from life import *
def hook(s,cam,D):
    studio(); a,g=finger(); b=a.copy(); link(b); b.data=a.data.copy(); m=a.data.materials[0].copy(); b.data.materials[0]=m; a.location=(-1.4,0,1.35); b.location=(-1.4,0,-1.35)
    for n in m.node_tree.nodes:
        if n.type=='TEX_WAVE': n.inputs['Distortion'].default_value=9; n.inputs['Scale'].default_value=3.0; n.inputs['Detail Scale'].default_value=.28
        if n.type=='MAPPING': n.inputs['Location'].default_value=(-.95,0,.42); n.inputs['Scale'].default_value=(.60,.001,1.15)
    k=m.node_tree.nodes['GLOW'].inputs[1]
    def f(t,u): g.default_value=k.default_value=.9*ease((u-.35)/.2)*(.7+.3*math.sin(t*5)); a.rotation_euler=(.06*math.sin(t*2),0,0); b.rotation_euler=(-.06*math.sin(t*2),0,0)
    return shot(cam,D,(1.6,-6.2,.2),(.3,-10.5,.4),(.5,0,0),(-.2,0,0),f,'JUDWA, MAGAR ALAG',.40)
def form(s,cam,D):
    womb(); r,h=embryo(); q=sac()
    def f(t,u): r.rotation_euler=(0,.05*math.sin(t*1.5),.12*math.sin(t)); k=max(0,math.sin(t*11))**6; h.scale=(.22+.04*k,.60,.24+.04*k)
    return shot(cam,D,orbit((0,0,0),.3,11.5,.6),orbit((.95,-.3,.25),.35,3.9,.2),(0,0,0),(.95,-.3,.25),f,'TEESRA MAHINA',.35)
def life_(s,cam,D):
    dark(); light('AREA',700,(1,.9,.8),(4,-9,5),(0,0,0),size=4); a,g=finger(); p=prim('cube',glow('scan',(.2,.9,1),2.4),False,(0,-1.05,0),(.03,.02,1.15))
    def f(t,u): g.default_value=.5+1.2*ease(u*2); p.location=(1.4+1.35*math.sin(t*2.6),-1.12,0)
    return shot(cam,D,(-.5,-9.5,.8),(1.7,-5.0,.3),(.2,0,0),(1.6,0,0),f,'ZINDAGI BHAR WAHI',.3)
def ayat(s,cam,D):
    dusk(); a,g=finger(); light('AREA',1500,(1,.80,.60),(3,-10,4),(0,0,0),size=5); a.rotation_euler=(0,-math.pi/2,0); a.location=(0,0,-1.2); return shot(cam,D,(2.6,-9.5,.8),(-1.8,-11.5,1.2),(0,0,.2),(0,0,1.0),lambda t,u:setattr(g,'default_value',.25+.25*math.sin(t*2)),'SURAH AL-QIYAMAH 75:4',.10)
def end(s,cam,D):
    studio(); a,g=finger(); return shot(cam,D,(-1.5,-10.5,1.2),(1.8,-4.2,.2),(-.6,0,0),(1.7,0,.05),lambda t,u:setattr(g,'default_value',.8*ease((u-.4)/.3)))
if __name__=='__main__': run(dict(hook=hook,form=form,life=life_,ayat=ayat,end=end),transp=())

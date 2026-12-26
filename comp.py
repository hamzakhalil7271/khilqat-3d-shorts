import glob,json,subprocess,wave,numpy as np,sys
from PIL import Image,ImageDraw,ImageFont
from scipy.signal import butter,sosfilt
W,H,FPS,SR=1080,1920,24,48000; A=sys.argv[2] if len(sys.argv)>2 else 'w'; E=json.load(open(A+'/s.json')); SC=E['scenes']; KEY=set(E['key']); F=lambda s:ImageFont.truetype(__file__.replace('comp.py','Poppins.ttf'),s)
OR=(255,166,38,255);WH=(255,255,255,255);BK=(10,8,6,255)
def groups(ws):
    out=[];cur=[]
    for i,w in enumerate(ws):
        cur.append(w); ch=sum(len(x[2])+1 for x in cur); nx=len(ws[i+1][2]) if i+1<len(ws) else 99
        if len(cur)>=3 or ch+nx>19 or w[2][-1] in ',.!?': out.append(cur);cur=[]
    return out
def cap(g,act):
    T=[w[2].strip('.,').upper() for w in g]; s=84; f=F(s); sp=22; tot=lambda f:sum(f.getlength(x) for x in T)+sp*(len(T)-1)
    if tot(f)>940: s=int(s*940/tot(f)); f=F(s)
    im=Image.new('RGBA',(W,190),(0,0,0,0)); d=ImageDraw.Draw(im); x=(W-tot(f))/2
    for i,t in enumerate(T):
        d.text((x+3,101),t,font=f,fill=(0,0,0,150),stroke_width=13,stroke_fill=(0,0,0,110),anchor='lm'); d.text((x,95),t,font=f,fill=OR if (i==act and True) or t.strip('!?').lower() in KEY and i<=act else WH,stroke_width=9,stroke_fill=BK,anchor='lm'); x+=f.getlength(t)+sp
    return im
def tag(t):
    s=70; f=F(s); 
    while f.getlength(t)>900: s-=3; f=F(s)
    im=Image.new('RGBA',(int(f.getlength(t))+60,150),(0,0,0,0)); ImageDraw.Draw(im).text((30,75),t,font=f,fill=OR,stroke_width=9,stroke_fill=BK,anchor='lm'); return im
def paste(im,o,cx,cy,k):
    if k!=1: o=o.resize((max(1,int(o.width*k)),max(1,int(o.height*k))),Image.BILINEAR)
    im.paste(o,(int(cx-o.width/2),int(cy-o.height/2)),o)
pop=lambda t:1 if t>=.14 else .8+.2*max(0,t)/.14
def video(out):
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-vf','eq=saturation=1.2:contrast=1.06,unsharp=5:5:0.6','-c:v','libx264','-crf','19','-maxrate','10M','-bufsize','20M','-preset','fast','-pix_fmt','yuv420p',''+A+'/v.mp4'],stdin=subprocess.PIPE); C={}
    prev=None
    for i,s in enumerate(SC):
        G=groups(s['words']); n=round(s['dur']*FPS); tg=None; t0=0; nf=len(glob.glob(f'w/f{i}/*.jpg'))
        for j in range(n):
            t=j/FPS; q=min(nf-1,j*nf//n); im=Image.open(f'w/f{i}/{q:04d}.jpg').convert('RGB').resize((W,H),Image.LANCZOS)
            if E.get('flip'): im=im.transpose(Image.FLIP_LEFT_RIGHT)
            L=json.load(open(f'w/f{i}/{q:04d}.json')); x=L[0]['t'] if L else None; x=(s['tag'] if t>.35 and s['tag'] else None) if 'tag' in s else x; k=''.join(c for c in x if not c.isdigit()) if x else None
            if k!=tg: tg=k;t0=t
            if x: paste(im,C.setdefault(x,tag(x)),W/2,330,pop(t-t0))
            for a,g in enumerate(G):
                e=G[a+1][0][0] if a+1<len(G) else 99
                if g[0][0]-.04<=t<e-.04: act=max([q for q,w in enumerate(g) if w[0]-.04<=t]); key=(i,a,act); C.setdefault(key,cap(g,act)); paste(im,C[key],W/2,1330,pop(t-g[0][0]+.04))
            p.stdin.write(im.tobytes())
    p.stdin.close(); assert p.wait()==0; audio(); subprocess.check_call(['ffmpeg','-y','-v','error','-i',''+A+'/v.mp4','-i',''+A+'/mix.wav','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar','48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out])
def audio():
    T=sum(s['dur'] for s in SC); n=int(T*SR); tt=np.arange(n)/SR; vo=np.zeros(n); fx=np.zeros(n); g=np.random.default_rng(2)
    bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x); nz=lambda d:g.standard_normal(int(d*SR))
    def add(x,at,v): i=max(0,int(at*SR)); x=x[:n-i]; fx[i:i+len(x)]+=v*x/(np.max(np.abs(x))+1e-9)
    env=lambda d:np.minimum(1,np.minimum(np.arange(int(d*SR))/SR/.15,(d-np.arange(int(d*SR))/SR)/.25)).clip(0)
    def buzz(d,f=480): q=np.arange(int(d*SR))/SR; ph=2*np.pi*np.cumsum(f*(1+.03*np.sin(2*np.pi*.7*q)+.012*np.sin(2*np.pi*5.3*q)))/SR; return (np.sin(ph)+.6*np.sin(2*ph)+.35*np.sin(3*ph)+.15*np.sin(4*ph))*(.65+.35*np.sin(2*np.pi*.45*q+1))*env(d)
    def whoosh(d): q=np.linspace(0,1,int(d*SR)); return bp(nz(d),250,2600)*q**3*np.minimum(1,(1-q)*20)
    def boom(d=1.5,f=50): q=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*np.cumsum(f+80*np.exp(-q*22))/SR)*np.exp(-q*3.2)
    x=0
    for i,s in enumerate(SC):
        D=s['dur']; a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f'{A}/v{i}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32); k=int(x*SR); a=a[:n-k]; vo[k:k+len(a)]+=a; ty=s['id']
        if i: add(whoosh(.4),x-.38,.15); add(boom(1.1,58),x,.2)
        bz=E.get('buzz',480)
        if ty in('hook','end'): add(buzz(D,bz),x,.055 if ty=='hook' else .03)
        if ty=='hook': add(boom(1.8,42),x+.02,.4)
        if ty=='fly': add(buzz(D,500),x,.13)
        if ty=='breath': add(buzz(D,510),x,.05); [add(bp(nz(1.5),300,1600)*np.sin(np.linspace(0,np.pi,int(1.5*SR))),x+.2+h,.10) for h in(0,2.1)]
        if ty=='fan': [add(bp(nz(.12),2500,8000)*np.exp(-np.arange(int(.12*SR))/SR*40),x+.75+.13*h,.12) for h in range(6)]
        if ty=='saw': [add(bp(nz(.09),900,5000)*np.exp(-np.arange(int(.09*SR))/SR*25),x+.2+h*.209,.09) for h in range(int(2.6/.209))]
        if ty=='suck': add(bp(nz(D-1.7),200,900)*env(D-1.7)*(1+.6*np.sin(np.arange(int((D-1.7)*SR))/SR*2*np.pi*1.5)),x+1.6,.09); [add(boom(.3,60),x+.5+h*.8,.16) for h in range(6)]
        if ty=='ayat': add(boom(2.5,40),x,.25)
        if ty=='eyes': [add(np.sin(2*np.pi*(700+90*h)*np.arange(int(.12*SR))/SR)*np.exp(-np.arange(int(.12*SR))/SR*30),x+.75+.22*h,.10) for h in range(5)]
        if ty in('crop','spoon'): add(bp(nz(D-.5),150,700)*env(D-.5)*(1+.7*np.sin(np.arange(int((D-.5)*SR))/SR*2*np.pi*2.2)),x+.3,.07)
        if ty=='dance': add(buzz(D,bz)*(.55+.45*np.sign(np.sin(np.arange(int(D*SR))/SR*2*np.pi*1.1))),x,.07)
        tick=lambda f,v,gap,a=.3: [add(np.sin(2*np.pi*np.cumsum(f*(1+.1*(h%4))+f*np.exp(-np.arange(int(.05*SR))/SR*60))/SR)*np.exp(-np.arange(int(.05*SR))/SR*70),x+a+h*gap,v) for h in range(int(max(0,D-a-.3)/gap))]
        if ty in('trail','pair','weave','eat'): tick(420,.05,.115)
        if ty=='antenna': tick(900,.05,.34)
        if ty=='neck': [add(boom(.9,46),x+.3+h*1.25,.24) for h in range(int(D/1.25))]
        if ty in('silk','spit'): add(bp(nz(D-.5),150,700)*env(D-.5)*(1+.7*np.sin(np.arange(int((D-.5)*SR))/SR*2*np.pi*1.8)),x+.3,.07)
        if ty=='feet': tick(620,.06,.21)
        if ty=='eye': tick(1100,.05,.16,D*.3)
        if ty=='wings': add(buzz(D,bz),x,.13)
        if ty=='fall': add(whoosh(.8),x+D*.02,.22); add(boom(1.6,44),x+D*.23,.34); [add(bp(nz(.10),1500,7000)*np.exp(-np.arange(int(.10*SR))/SR*45),x+D*.24+h*.11,.08*.88**h) for h in range(14)]
        if ty=='comb': [add(np.sin(2*np.pi*np.cumsum(260+30*(h%5)+200*np.exp(-np.arange(int(.10*SR))/SR*30))/SR)*np.exp(-np.arange(int(.10*SR))/SR*30),x+.3+h*.24,.09) for h in range(int((D-.6)/.24))]
        liq=lambda f=1.8,v=.07: add(bp(nz(D-.5),150,700)*env(D-.5)*(1+.7*np.sin(np.arange(int((D-.5)*SR))/SR*2*np.pi*f)),x+.3,v)
        wind=lambda v=.08: add(bp(nz(D),250,1100)*env(D)*(.6+.4*np.sin(np.arange(int(D*SR))/SR*2*np.pi*.5)),x,v)
        def lub(bpm,v=.26): [(add(boom(.35,52),x+.15+h*60/bpm,v),add(boom(.25,64),x+.15+h*60/bpm+.22*72/max(72,bpm),v*.6)) for h in range(int((D-.5)*bpm/60))]
        if ty in('nose','lash','walk','feather'): wind()
        if ty in('water','drink','soup','tongue','divide','form','tide'): liq()
        if ty in('call','rumble'): [add(np.sin(2*np.pi*np.cumsum((95 if ty=='call' else 62)*(1+.25*np.sin(np.linspace(0,np.pi,int(1.5*SR)))))/SR)*np.sin(np.linspace(0,np.pi,int(1.5*SR)))**.5,x+.3+h,.16) for h in np.arange(0,max(.1,D-1.8),1.8)]
        if ty in('ray','brain','blind','life','spark'): tick(980,.035,.19)
        if ty=='beat': lub(115)
        if ty=='hrt': lub(48)
        if ty=='pump' or (E.get('beat') and ty in('hook','spark','ayat','end')): lub(72)
        x+=D
    # soft wordless pad: no drums, no tune
    pad=sum(v*np.sin(2*np.pi*f*tt+.8*np.sin(2*np.pi*.09*tt+f)) for f,v in((65.4,.5),(98,.35),(130.8,.25),(196,.12),(261.6,.05)))*(.7+.3*np.sin(2*np.pi*.07*tt))
    e=np.sqrt(sosfilt(butter(2,6,'low',fs=SR,output='sos'),vo**2).clip(0)); vo/=np.abs(vo).max(); pad/=np.abs(pad).max(); m=vo*.92+pad*.10+fx*(1-.3*np.clip(e/.06,0,1)); m*=np.minimum(1,(T-tt)/.2); m=np.tanh(m); m=m/np.abs(m).max()*.95
    w=wave.open(''+A+'/mix.wav','wb'); w.setparams((1,2,SR,0,'NONE','')); w.writeframes((m*32767).astype('<i2').tobytes()); w.close()
if __name__=='__main__': video(sys.argv[1])

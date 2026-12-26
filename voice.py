"""voice.py ep.json outdir voice   -> per-scene emotion (rate,pitch) + studio polish"""
import asyncio,json,os,sys,subprocess,edge_tts
ep=sys.argv[1]; out='w'; V=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'voice.txt')).read().strip(); E=json.load(open(ep,encoding='utf-8')); os.makedirs(out,exist_ok=True); PX=os.environ.get('HTTPS_PROXY')
FX='highpass=f=70,equalizer=f=140:t=q:w=1:g=3,equalizer=f=3200:t=q:w=1.2:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=4,aecho=0.9:0.5:28|47:0.10|0.06'
async def one(i,s):
    for k in range(5):
        try: return await one_(i,s)
        except edge_tts.exceptions.EdgeTTSException as e: print('retry',i,type(e).__name__); await asyncio.sleep(3*(k+1))
    raise SystemExit('voice failed')
async def one_(i,s):
    r,p=s.get('tone',[4,0]); w=[]; c=edge_tts.Communicate(s['ur'],V,rate=f'{r:+d}%',pitch=f'{p:+d}Hz',boundary='WordBoundary',proxy=PX); raw=f'{out}/r{i}.mp3'
    with open(raw,'wb') as f:
        async for ch in c.stream():
            if ch['type']=='audio': f.write(ch['data'])
            elif ch['type']=='WordBoundary': w.append([ch['offset']/1e7,ch['duration']/1e7,ch['text']])
    ro=s['ro'].split(); assert len(ro)==len(s['ur'].split())
    if len(w)!=len(ro): print(i,'BOUNDARY',len(w),len(ro),[x[2] for x in w])
    n=len(ro); T=w[-1][0]+w[-1][1]
    if len(w)==n: s['words']=[[a,b,x] for (a,b,_),x in zip(w,ro)]
    else: s['words']=[[T*k/n,T/n,x] for k,x in enumerate(ro)]
    subprocess.check_call(['ffmpeg','-y','-v','error','-i',raw,'-af',FX,'-b:a','192k',f'{out}/v{i}.mp3'])
    s['dur']=round((T+(.9 if i==len(E['scenes'])-1 else .38))*24)/24
async def go():
    for i,s in enumerate(E['scenes']): await one(i,s)
asyncio.run(go()); json.dump(E,open(f'{out}/s.json','w'),ensure_ascii=False); print(V,[round(s['dur'],1) for s in E['scenes']],round(sum(s['dur'] for s in E['scenes']),1))

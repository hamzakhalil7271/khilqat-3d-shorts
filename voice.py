"""voice.py ep.json outdir voice   -> one fixed rate and pitch, no effects"""
import asyncio,json,os,sys,edge_tts
ep=sys.argv[1]; out='w'; V=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'voice.txt')).read().strip(); E=json.load(open(ep,encoding='utf-8')); os.makedirs(out,exist_ok=True); PX=os.environ.get('HTTPS_PROXY')
async def one(i,s):
    for k in range(5):
        try: return await one_(i,s)
        except edge_tts.exceptions.EdgeTTSException as e: print('retry',i,type(e).__name__); await asyncio.sleep(3*(k+1))
    raise SystemExit('voice failed')
async def one_(i,s):
    r,p=3,-3  # the voice the owner approved, do not change
    w=[]; c=edge_tts.Communicate(s['ur'],V,rate=f'{r:+d}%',pitch=f'{p:+d}Hz',boundary='WordBoundary',proxy=PX); raw=f'{out}/v{i}.mp3'
    with open(raw,'wb') as f:
        async for ch in c.stream():
            if ch['type']=='audio': f.write(ch['data'])
            elif ch['type']=='WordBoundary': w.append([ch['offset']/1e7,ch['duration']/1e7,ch['text']])
    ro=s['ro'].split(); assert len(ro)==len(s['ur'].split())
    if len(w)!=len(ro): print(i,'BOUNDARY',len(w),len(ro),[x[2] for x in w])
    n=len(ro); T=w[-1][0]+w[-1][1]
    if len(w)==n: s['words']=[[a,b,x] for (a,b,_),x in zip(w,ro)]
    else: s['words']=[[T*k/n,T/n,x] for k,x in enumerate(ro)]
    s['dur']=round((T+(.9 if i==len(E['scenes'])-1 else .4))*24)/24
async def go():
    for i,s in enumerate(E['scenes']): await one(i,s)
asyncio.run(go()); json.dump(E,open(f'{out}/s.json','w'),ensure_ascii=False); print(V,[round(s['dur'],1) for s in E['scenes']],round(sum(s['dur'] for s in E['scenes']),1))

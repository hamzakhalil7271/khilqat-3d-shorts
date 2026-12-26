"""next topic (or PICK) -> GitHub outputs: id, matrix"""
import glob,json,math,os,sys,time
out=open(os.environ.get('GITHUB_OUTPUT','/dev/stdout'),'a'); pick=os.environ.get('PICK','').strip()
ready={os.path.basename(f)[:-5]:json.load(open(f)) for f in glob.glob('ready/*.json')}
if sys.argv[1]=='pick':
    T=[t for t in sorted(os.listdir('topics')) if t not in ready]
    if os.environ.get('EVENT')=='schedule' and any(time.time()-r['created']<14*3600 for r in ready.values()): T=[]
    if pick: T=[t for t in os.listdir('topics') if t==pick or t.startswith(pick+'-')] or sys.exit('no such topic')
    print('id='+(T[0] if T else ''),file=out); print('left',len(T))
else:
    M=[dict(scene=i,k=k,n=n) for i,s in enumerate(json.load(open('w/s.json'))['scenes']) for n in [max(2,math.ceil(s['dur']*24/40))] for k in range(n)]
    print('matrix='+json.dumps(dict(include=M)),file=out); print(len(M),'jobs')

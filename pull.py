"""pull.py : copies new automatic scripts (plain JSON data) from the writer repo into topics/. Never fails the run."""
import json,os,re,urllib.request
B='https://raw.githubusercontent.com/hamzakhalil7271/faida-3d-shorts/main/khilqat/'
get=lambda p:json.load(urllib.request.urlopen(urllib.request.Request(B+p,headers={'User-Agent':'khilqat-pull'}),timeout=60))
STUB="import os,sys\nsys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))\nimport auto\nauto.main()\n"
def clean(E,i,K):
    k=K[E['subject']]; assert E['id']==i; o={}
    for a in('id','subject','title','hashtags'): assert isinstance(E[a],str) and len(E[a])<200; o[a]=E[a]
    o['caption']=[str(x)[:300] for x in E['caption'][:3]]; o['caption'][1]=k['cap']; o['sources']=[u for u in E['sources'] if u.startswith(('https://en.wikipedia.org/wiki/','https://quran.com/'))]; o['key']=[str(x)[:30] for x in E['key']]; o['buzz']=k['buzz']; o['flip']=int(bool(E.get('flip'))); o['by']='gemini'; o['scenes']=[]
    if k.get('beat'): o['beat']=1
    for s in E['scenes']:
        b,f=s['src'].split(':'); assert b==k['base'] and (f in k['shots'] or f in('hook','ayat','end')) and re.fullmatch('[a-z]+2?',s['id'])
        x=dict(id=s['id'],src=s['src'],ur=str(s['ur']),ro=str(s['ro'])); x.update(k['ayat'] if f=='ayat' else dict(tag=str(s.get('tag',''))[:20])); assert len(x['ur'].split())==len(x['ro'].split())<=40; o['scenes'].append(x)
    assert 5<=len(o['scenes'])<=7 and o['scenes'][-2]['id']=='ayat'; return o
if __name__=='__main__':
    try:
        K=json.load(open('kits.json',encoding='utf-8')); I=get('index.json')
    except Exception as x: print('nothing to pull',repr(x)); raise SystemExit
    for i in I:
        if not re.fullmatch(r'a\d{3,4}-[a-z]+',i) or os.path.exists('topics/'+i): continue
        try: o=clean(get(f'out/{i}.json'),i,K)
        except Exception as x: print('skip',i,repr(x)); continue
        os.makedirs('topics/'+i); json.dump(o,open(f'topics/{i}/ep.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); open(f'topics/{i}/scenes.py','w').write(STUB); print('pulled',i)

"""auto.py : renders a scene of an automatic topic with the 3D shot of a hand-made topic (scene "src" = topic:function)"""
import json,os,re,runpy,sys
def main():
    import bugs; i=int(sys.argv[1]); s=json.load(open('w/s.json',encoding='utf-8'))['scenes'][i]; b,f=s['src'].split(':'); p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'topics',b,'scenes.py'); real=bugs.run; got={}
    bugs.run=lambda FN,seed=4,transp=():got.update(FN=FN,seed=seed,transp=transp)
    if re.search(r'^if __name__.*run\(',open(p,encoding='utf-8').read(),re.M): runpy.run_path(p,run_name='__main__')
    else: g=runpy.run_path(p,run_name='shots'); got.update(FN=g.get('FN') or {f:g[f]},seed=4,transp=('eggs','crop'))
    bugs.run=real; real({s['id']:got['FN'][f]},got['seed'],(s['id'],) if f in got['transp'] else ())

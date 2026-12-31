"""python3 run_all.py FIRST LAST  -> renders batches, writes Amazon files, commits and pushes each batch to branch a27."""
import json, os, sys, time, subprocess, random
from multiprocessing import Pool
import render
from mkfeed import write
BS=8000; ROOT='/home/claude/a27'; LOG='/home/claude/gen27/run_all.log'
rows=json.load(open('/home/claude/gen27/signs.json'))
def log(*a):
    s=time.strftime('%H:%M:%S ')+' '.join(str(x) for x in a)
    open(LOG,'a').write(s+'\n'); print(s,flush=True)
def work(r):
    bdir=r['_d']; f=r['sku'].lower(); p=f'{ROOT}/{bdir}/{f}.png'; ps=f'{ROOT}/{bdir}/{f}-spec.png'
    if os.path.exists(p) and os.path.exists(ps) and os.path.getsize(p)>2000 and os.path.getsize(ps)>2000: return 0
    im=render.sign(r['h'],[r['l1'],r['l2'],r['l3']]); render.save_png(im,p,r['h']); render.save_spec_png(render.spec(im),ps); return 1
def batch(k,push=True):
    t=time.time(); part=rows[(k-1)*BS:k*BS]; bdir='s%03d'%k
    if not part: return
    os.makedirs(f'{ROOT}/{bdir}',exist_ok=True); os.makedirs(f'{ROOT}/feeds',exist_ok=True)
    for r in part: r['_d']=bdir
    with Pool(2) as pool: n=sum(pool.imap_unordered(work,part,chunksize=40))
    files=len(os.listdir(f'{ROOT}/{bdir}')); assert files==2*len(part),(files,len(part))
    name='A27_%03d_Amazon.xlsm'%k; write(part,bdir,f'{ROOT}/feeds/{name}')
    sz=sum(os.path.getsize(f'{ROOT}/{bdir}/{x}') for x in os.listdir(f'{ROOT}/{bdir}'))
    log('batch',k,'rendered',n,'of',len(part),'files',files,'MB',round(sz/1e6),'sec',round(time.time()-t))
    if not push: return
    t=time.time()
    subprocess.run(['git','add','-A',bdir,'feeds/'+name],cwd=ROOT,check=True)
    subprocess.run(['git','-c','user.name=CGAP','-c','user.email=info@cgapenterprises.com','commit','-qm',f'A27 batch {k:03d}: {part[0]["sku"]} to {part[-1]["sku"]}'],cwd=ROOT,check=True)
    for attempt in range(3):
        r=subprocess.run(['git','push','-q','origin','a27'],cwd=ROOT,capture_output=True,text=True)
        if r.returncode==0: break
        log('push retry',attempt,r.stderr[-300:]); time.sleep(20)
    head=subprocess.run(['git','rev-parse','--short','HEAD'],cwd=ROOT,capture_output=True,text=True).stdout.strip()
    log('batch',k,'PUSHED' if r.returncode==0 else 'PUSH FAILED',head,part[0]['sku'],part[-1]['sku'],'sec',round(time.time()-t))
    open('/home/claude/gen27/pushed.txt','a').write(f'{k}\t{name}\t{len(part)}\t{part[0]["sku"]}\t{part[-1]["sku"]}\t{head}\t{r.returncode}\n')
if __name__=='__main__':
    a,b=int(sys.argv[1]),int(sys.argv[2])
    for k in range(a,b+1): batch(k)
    log('DONE',a,b)

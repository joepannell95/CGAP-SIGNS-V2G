"""python3 draw.py FIRST LAST : draws corrected signs, 5,000 to a folder, and pushes each folder to branch fix2."""
import json,os,sys,time,subprocess
from multiprocessing import Pool
sys.path[:0]=['/home/claude/a27/gen','/home/claude/rules']
import render; from draw4 import sign4
BS=5000; ROOT='/home/claude/fix2'; rows=json.load(open('/home/claude/fixart/rows.json'))
def log(*a):
    s=time.strftime('%H:%M:%S ')+' '.join(map(str,a)); open('/home/claude/fixart/draw.log','a').write(s+'\n'); print(s,flush=True)
def work(a):
    r,d=a; f=r['sku'].lower(); p=f'{ROOT}/{d}/{f}-r3.png'; ps=f'{ROOT}/{d}/{f}-r3-spec.png'
    if os.path.exists(ps) and os.path.getsize(ps)>2000 and os.path.getsize(p)>2000: return 0
    im=sign4(r['h'],r['l']); render.save_png(im,p,r['h']); render.save_spec_png(render.spec(im),ps); return 1
if __name__=='__main__':
    for k in range(int(sys.argv[1]),int(sys.argv[2])+1):
        t=time.time(); part=rows[(k-1)*BS:k*BS]; d='f%03d'%k
        if not part: break
        os.makedirs(f'{ROOT}/{d}',exist_ok=True)
        with Pool(2) as pool: n=sum(pool.imap_unordered(work,[(r,d) for r in part],chunksize=40))
        fs=os.listdir(f'{ROOT}/{d}'); assert len(fs)==2*len(part),(len(fs),len(part))
        log(d,'drawn',n,'files',len(fs),'MB',round(sum(os.path.getsize(f'{ROOT}/{d}/{x}') for x in fs)/1e6),'sec',round(time.time()-t))
        subprocess.run(['git','add','-A',d],cwd=ROOT,check=True); subprocess.run(['git','commit','-qm',f'corrected signs {d}: {part[0]["sku"]} to {part[-1]["sku"]}'],cwd=ROOT,check=True)
        for q in range(4):
            r=subprocess.run(['git','push','-q','origin','fix2'],cwd=ROOT,capture_output=True,text=True)
            if r.returncode==0: break
            log('push retry',q,r.stderr[-200:]); time.sleep(20)
        log(d,'PUSHED' if r.returncode==0 else 'PUSH FAILED',round(time.time()-t))
    log('DONE')

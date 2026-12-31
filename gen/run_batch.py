"""python3 run_batch.py K [limit]  -> renders batch K (8000 signs) into /home/claude/a27/aKKK and writes feeds/A27_KKK_Amazon.xlsm"""
import json, os, sys, time
import render
from mkfeed import write
BS=8000
rows=json.load(open('/home/claude/gen27/signs.json'))
k=int(sys.argv[1]); lim=int(sys.argv[2]) if len(sys.argv)>2 else None
part=rows[(k-1)*BS:k*BS]
if lim: part=part[:lim]
bdir='a%03d'%k; out='/home/claude/a27/'+bdir; os.makedirs(out,exist_ok=True); os.makedirs('/home/claude/a27/feeds',exist_ok=True)
t=time.time()
for r in part:
    f=r['sku'].lower(); p=f'{out}/{f}.png'
    if os.path.exists(p) and os.path.exists(f'{out}/{f}-spec.png'): continue
    im=render.sign(r['h'],[r['l1'],r['l2'],r['l3']]); render.save_png(im,p,r['h'])
    render.spec(im).quantize(colors=32,method=2,dither=0).save(f'{out}/{f}-spec.png',compress_level=7)
name='A27_%03d%s_Amazon.xlsm'%(k,'_test%d'%lim if lim else '')
write(part,bdir,'/home/claude/a27/feeds/'+name)
print(bdir,len(part),'signs',round(time.time()-t),'s',name, part[0]['sku'], part[-1]['sku'])

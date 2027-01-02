import csv,json,sys,re,os
sys.path.insert(0,'/home/claude/rules'); import rules
R=json.load(open('/home/claude/rules/R.json'))
def flagged(s):
    r=R.get(s)
    if not r: return False
    v,l=rules.check(r[0],r[2],r[3]); return l or v in('wrong protection','weak','no instruction')
def run(src,dst):
    csv.field_size_limit(10**9)
    with open(src,encoding='utf-8',newline='') as f: rd=csv.DictReader(f); F=rd.fieldnames; rows=list(rd)
    keep=[];hs=[];drop=0;cur=None;ok=True;n0=0
    for r in rows:
        if r['Handle']!=cur:
            cur=r['Handle']; n0+=1; ok=not flagged(r.get('Variant SKU',''))
            if ok: hs.append(cur)
            else: drop+=1
        if ok: keep.append(r)
    with open(dst,'w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,F); w.writeheader(); w.writerows(keep)
    im=[r.get('Image Src','') for r in keep if r.get('Image Src','')]
    return dict(f=os.path.basename(dst),n=len(hs),last=hs[-3:],img=im[-1]),n0,drop
if __name__=='__main__':
    print(run(sys.argv[1],sys.argv[2]))

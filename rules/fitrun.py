import json,collections,sys,re,glob,os
sys.path.insert(0,'.'); import fit
R=json.load(open('R.json')); fl=set(json.load(open('flagged.json')))
L=collections.defaultdict(set)
for r in R.values():
    for x in (r[2],r[3]): L[r[1]].add(x)
def G(l): return 'mach' if 'USE PUSH STICK' in l else 'amenity' if 'NO LIFEGUARD ON DUTY' in l else 'room' if 'EQUIPMENT CAN START AUTOMATICALLY' in l and 'KNOCK BEFORE ENTERING' in l else 'chem' if 'SDS AVAILABLE HERE' in l else 'gear' if 'LONG PANTS REQUIRED' in l else ''
grp={p:G(l) for p,l in L.items()}
new=[]; 
for s,r in R.items():
    w=[(fit.mach(r[1],x) if grp[r[1]]=='mach' else fit.place(r[1],x,grp[r[1]])) for x in (r[2],r[3])]; w=[x for x in w if x]
    if w and s not in fl: new.append([s,w[0]])
json.dump(new,open('fit_flagged.json','w'),separators=(',',':')); S={x[0] for x in new}; print('misfit, not flagged before',len(S)); print(collections.Counter(x[1] for x in new))
sold=json.load(open('/home/claude/a27/rules/sold_skus.json')) if os.path.exists('/home/claude/a27/rules/sold_skus.json') else []
sold=[x if isinstance(x,str) else x[0] for x in (sold if isinstance(sold,list) else sold)]; print('sold list',len(sold),'hit',[x for x in sold if x in S])
import csv; csv.field_size_limit(10**9); load=set()
for f in glob.glob('/home/claude/a27/shop-w/*_w.csv'):
    for r in csv.DictReader(open(f,encoding='utf-8',newline='')):
        if r.get('Variant SKU'): load.add(r['Variant SKU'])
done=set()
for r in csv.DictReader(open('/home/claude/a27/shop-w/A27_09_w.csv',encoding='utf-8',newline='')):
    if r.get('Variant SKU'): done.add(r['Variant SKU'])
print('still to load',len(S&(load-done)),'on the store now about',len(S-load)+len(S&done))

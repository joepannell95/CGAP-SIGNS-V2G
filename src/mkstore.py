"""Store import files for the corrected signs. Signs that already have a page keep their address; the rest get a new one."""
import csv,json,os,re,sys
sys.path[:0]=['/home/claude/a27/gen','/home/claude/fixart']
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
COLS=['Handle','Title','Body (HTML)','Vendor','Product Category','Type','Tags','Published','Option1 Name','Option1 Value','Variant SKU','Variant Grams','Variant Inventory Tracker','Variant Inventory Policy','Variant Fulfillment Service','Variant Price','Variant Compare At Price','Variant Requires Shipping','Variant Taxable','Image Src','Image Position','Image Alt Text','Gift Card','SEO Title','SEO Description','Variant Image','Variant Weight Unit','Status']
from text import tc
BASE='https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/fix2/'; OUT='/home/claude/fix2/shop'
T=json.load(open('/home/claude/fixart/text.json')); ON=json.load(open('/home/claude/rules/store_flagged.json'))
def prod(r,d):
    h=r['h']; N,z,a,b=r['l']; pl=r['place']; nl=' '.join(w if w.isupper() and len(w)>1 else w.lower() for w in pl.split()); biz=r['biz']; reads=' / '.join(r['l']); f=r['sku'].lower()
    body=(f"<p>{tc(z)}. This {h} sign from CGAP Safety reads: <strong>{reads}</strong>."+(f" Made for {biz.lower() if not biz.split()[0].isupper() else biz}." if biz else '')+"</p>"
      f"<h3>What it does</h3><p>Names the danger at the {nl} and tells people what to do about it: {tc(a).lower()}, {tc(b).lower()}.</p>"
      f"<h3>Where to post it</h3><p>On or right next to the {nl}, where people see it before they start.</p>"
      "<p>Heavy-gauge, rust-resistant aluminum, UV-resistant print, pre-drilled in all four corners. Made in the USA. A sign supports your site rules; it does not replace training or supervision.</p>")
    seo=next((c for c in (f"{h} {pl} Sign, {tc(z)}, {tc(a)} | CGAP Safety",f"{h} {pl} Sign, {tc(z)}, {tc(a)}",f"{h} {pl} Sign, {tc(z)} | CGAP Safety",f"{h} {pl} Sign, {tc(z)}") if len(c)<=70),f"{pl} Sign"[:70])
    tags=[t.strip() for t in r['tags'].split(',')]; tags=[h if t in('DANGER','WARNING','CAUTION','NOTICE','SAFETY FIRST') else t for t in tags]
    hd=r['hd'] if r['sku'] in ON else f"{slug(h)}-{slug(pl)}-{slug(z)}-{slug(a)}-sign-{f}"
    one={c:'' for c in COLS}; one.update({'Handle':hd,'Title':r['st'],'Body (HTML)':body,'Vendor':'CGAP Industries','Product Category':'Business & Industrial > Signage > Safety & Warning Signs','Type':'Safety Sign','Tags':', '.join(tags),'Published':'TRUE','Option1 Name':'Title','Option1 Value':'Default Title','Variant SKU':r['sku'],'Variant Grams':'227','Variant Inventory Policy':'deny','Variant Fulfillment Service':'manual','Variant Price':'29.99','Variant Requires Shipping':'TRUE','Variant Taxable':'TRUE','Image Src':f"{BASE}{d}/{f}-r3.png",'Image Position':'1','Image Alt Text':f"{h} {pl} Sign, {tc(z)}, 8x12",'Gift Card':'FALSE','SEO Title':seo,'SEO Description':f"{pl} sign reads {reads}. Heavy-gauge aluminum, pre-drilled, made in the USA."[:320],'Variant Weight Unit':'oz','Status':'active'})
    two={c:'' for c in COLS}; two.update({'Handle':hd,'Image Src':f"{BASE}{d}/{f}-r3-spec.png",'Image Position':'2','Image Alt Text':f"{h} {pl} Sign 8x12 aluminum specs"}); return hd,one,two
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); rows=[(r,'f%03d'%(i//5000+1)) for i,r in enumerate(T)]; A=[x for x in rows if x[0]['sku'] in ON]; B=[x for x in rows if x[0]['sku'] not in ON]; meta=[]; seen=set()
    for tag,L in (('FixOn',A),('FixNew',B)):
        for k in range(0,len(L),5000):
            n=f'{tag}_{k//5000+1:02d}.csv'; hs=[]
            with open(f'{OUT}/{n}','w',newline='',encoding='utf-8') as fh:
                w=csv.DictWriter(fh,COLS); w.writeheader()
                for r,d in L[k:k+5000]:
                    h,a,b=prod(r,d); assert h not in seen; seen.add(h); w.writerow(a); w.writerow(b); hs.append(h)
            meta.append(dict(f=n,n=len(hs),last=hs[-3:],img=b['Image Src'],mb=round(os.path.getsize(f'{OUT}/{n}')/1e6,1)))
    json.dump(meta,open(f'{OUT}/meta.json','w')); print('pages that exist',len(A),'new pages',len(B),'longest address',max(map(len,seen)))
    for m in meta: print(m['f'],m['n'],m['mb'],'MB')
    h,a,b=prod(*A[3000]); print({k:v for k,v in a.items() if v}); print(prod(*B[3000])[0])

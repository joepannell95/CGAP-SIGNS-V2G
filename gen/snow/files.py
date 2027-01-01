import os; os.chdir('/home/claude/a27/gen')
import sys, json, csv, re, collections, shutil, os
sys.path.insert(0,'/home/claude/a27/gen')
from build import tc, BAN_TEXT
import mkshop
from mkshop import COLS, slug, BASE
import openpyxl, warnings; warnings.filterwarnings('ignore')
csv.field_size_limit(10**9)
rows=json.load(open('/home/claude/snow/rows.json')); BD='s015'
def T(s):
    t=tc(s).replace('Lp-gas','LP-Gas').replace('Check-in','Check-In').replace('Pad-mount','Pad-Mount'); return t
for r in rows:
    hs=r['l2']=='MAY BE HIDDEN BY SNOW'
    r['subjT']=(T(r['l1'])+' May Be Hidden by Snow') if hs else r['subj']
    m3=T(r['l3'])
    extra={'CGAP-A117291-812':', Check Mattress Fit and Straps Before Each Patient Use','CGAP-A117292-812':', Recalled Products Only, Do Not Return to Stock','CGAP-A117296-812':', Use Marked Routes Only','CGAP-A117305-812':', Sign Out Before You Go, Check Back In When You Return'}.get(r['sku'],', '+m3)
    r['title']=f"{r['h']} {r['subjT']} Sign{extra}, for {r['sec']}, 8x12 Heavy-Gauge Rust-Resistant Aluminum by CGAP Safety"
    r['reads']=f"{r['l1']} / {r['l2']} / {r['l3']}"
    for c in (f"{r['h']} {r['subjT']} Sign{extra} | CGAP Safety",f"{r['h']} {r['subjT']} Sign{extra}",f"{r['subjT']} Sign{extra}",f"{r['h']} {r['subjT']} Sign | CGAP Safety",f"{r['subjT']} Sign | CGAP Safety",f"{r['subjT']} Sign"):
        if len(c)<=70: r['seo']=c; break
    r['handle']=f"{slug(r['h'])}-{slug(r['subjT'])}-sign-{r['sku'].lower()}"
    assert len(r['title'])<=200,(len(r['title']),r['title'])
    w=collections.Counter(re.findall(r"[a-z0-9]+",r['title'].lower())); big=[k for k,v in w.items() if v>2 and k not in('and','by','for')]; assert not big,(big,r['title'])
assert len({r['title'] for r in rows})==len(rows)==len({r['handle'] for r in rows})
def store():
    out=[]
    for r in rows:
        f=r['sku'].lower(); winter=r['sku'] not in('CGAP-A117291-812','CGAP-A117292-812')
        body=(f"<p>{r['why']}</p><p>This {r['h']} sign from CGAP Safety reads: <strong>{r['reads']}</strong>.</p>"
              f"<h3>Where to post it</h3><p>{r['where']}</p><h3>Who orders it</h3><p>{r['who']}</p>"
              "<p>Heavy-gauge, rust-resistant aluminum, UV-resistant print, pre-drilled in all four corners. Made in the USA. A sign supports your site rules; it does not replace training or supervision.</p>")
        tags=['CGAP Safety',r['h'],'Made in USA','8x12 Aluminum',f"Sector: {r['tag']} Signs",f"Area: {T(r['l1'])}",f"Industry: {r['ind']}"]+(['Winter Safety'] if winter else [])+['Sign Wave A27','New Signs']
        a={c:'' for c in COLS}
        a.update({'Handle':r['handle'],'Title':r['title'],'Body (HTML)':body,'Vendor':'CGAP Industries','Product Category':'Business & Industrial > Signage > Safety & Warning Signs','Type':'Safety Sign','Tags':', '.join(tags),'Published':'TRUE','Option1 Name':'Title','Option1 Value':'Default Title','Variant SKU':r['sku'],'Variant Grams':'227','Variant Inventory Policy':'deny','Variant Fulfillment Service':'manual','Variant Price':'29.99','Variant Requires Shipping':'TRUE','Variant Taxable':'TRUE','Image Src':f"{BASE}{BD}/{f}.png",'Image Position':'1','Image Alt Text':f"{r['h']} {r['subjT']} Sign 8x12",'Gift Card':'FALSE','SEO Title':r['seo'],'SEO Description':f"{r['h']} sign reads {r['reads']}. 8x12 heavy-gauge aluminum, pre-drilled, made in the USA. Free U.S. shipping.",'Variant Weight Unit':'oz','Status':'active'})
        b={c:'' for c in COLS}; b.update({'Handle':r['handle'],'Image Src':f"{BASE}{BD}/{f}-spec.png",'Image Position':'2','Image Alt Text':f"{r['h']} {r['subjT']} Sign 8x12 aluminum specs"})
        out+= [a,b]
    src=open('/home/claude/a27/shop/A27_Shopify_06.csv',encoding='utf-8',newline=''); rd=csv.DictReader(src); assert rd.fieldnames==COLS
    old=list(rd); n=sum(1 for x in old if x['Title'])
    os.makedirs('/home/claude/a27/fix-jan1',exist_ok=True)
    with open('/home/claude/a27/fix-jan1/A27_Shopify_06_plus34.csv','w',newline='',encoding='utf-8') as fh:
        w=csv.DictWriter(fh,fieldnames=COLS); w.writeheader(); w.writerows(out); w.writerows(old)
    print('store',n,'+',len(rows),'size',os.path.getsize('/home/claude/a27/fix-jan1/A27_Shopify_06_plus34.csv')/1e6, 'last', [x['Handle'] for x in old if x['Title']][-3:])
def amazon():
    from mkfeed import T as TPL, SJ
    sample={int(k):v for k,v in json.load(open(SJ)).items()}
    wb=openpyxl.load_workbook(TPL,keep_vba=True); ws=wb['Template']; i=0
    for r in rows:
        if not r['az']: continue
        f=r['sku'].lower(); first=r['why']
        d=f"{first} This {r['h']} sign reads {r['reads']}. Where it goes: {r['where'][0].lower()+r['where'][1:]} 8x12 inch Heavy-Gauge Aluminum with a rust-resistant, UV-resistant print and four pre-drilled holes. Made in the USA by CGAP Safety in Amory, Mississippi."
        b=[f"{r['l1']}: Reads {r['reads']}, so everyone gets the same rule at a glance.",
           f"WHERE IT GOES: {r['where']}",
           f"WHO USES IT: {r['who']}",
           "HEAVY-GAUGE ALUMINUM: Rigid 8x12 inch aluminum with a rust-resistant, UV-resistant printed finish for indoor and outdoor use.",
           f"READY TO MOUNT, MADE IN USA: Four pre-drilled corner holes for screws, rivets, bolts or zip ties on posts, fences, walls and doors. Bold {r['h']} header that reads from a distance."]
        kw=f"{r['kw']} {r['h'].lower()} sign aluminum metal outdoor"[:240]
        v=dict(sample); v.update({1:r['sku'],7:r['title'],20:f"{BASE}{BD}/{f}.png",22:f"{BASE}{BD}/{f}-spec.png",30:d,31:b[0],32:b[1],33:b[2],34:b[3],35:b[4],36:kw,56:r['sku'],83:('Safety' if r['h']=='NOTICE' else 'Warning'),122:4,188:14,190:11,192:2,194:8})
        txt=' '.join([r['title'],d,kw]+b); m=BAN_TEXT.search(txt)
        m2=re.search(r'propane|battery|\bcell|gallon|diesel|drug|\bgun\b|carabiner|vape|tobacco|pesticide|fumig',txt,re.I)
        if m or m2: print('BAN',r['sku'],(m or m2).group(0))
        for c,val in v.items(): ws.cell(8+i,c,val)
        i+=1
    wb.save('/home/claude/a27/feeds/Snow_Hidden_33_Amazon.xlsm'); print('amazon rows',i)
store(); amazon()
for r in rows: print(len(r['title']),r['title'][:150],'|',r['seo'])
json.dump(rows,open('/home/claude/snow/rows_full.json','w'),indent=0)

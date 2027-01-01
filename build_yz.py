import csv,glob,re,json,os,collections,sys,subprocess
sys.path.insert(0,'/home/claude/a27/gen')
csv.field_size_limit(10**7)
CO=subprocess.run(['git','-C','/home/claude/sphost2','rev-parse','HEAD'],capture_output=True,text=True).stdout.strip()
SP=f'https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/{CO}/'
loc={}
for d in sorted(glob.glob('/home/claude/sphost2/b0*')):
    b=os.path.basename(d)
    if b=='b085' or not os.path.exists(d+'/skus.json'): continue
    for s in json.load(open(d+'/skus.json')): loc[s]=b
IND={}
def put(i,n):
    for x in n.split('|'): assert x not in IND,x; IND[x]=i
put('Agriculture and Farms','Farms|Grain Elevators|Feed Mills|Dairies|Horse Barns')
put('Apartments and Residential','Apartments|HOAs|High Rise Buildings|Rental Hosts')
put('Automotive and Fleet','Auto Repair Shops|Tire Shops|Body Shops|Dealerships|Towing Companies|Fleet Yards|Salvage Yards|Car Washes|Wash Bays|Truck Stops|Transit Depots|Travel Centers|Engine Shops|Small Engine Shops')
put('Churches and Nonprofits','Churches')
put('Construction and Trades','Construction Sites|Job Sites|Electrical Contractors|Telecom Contractors|Concrete Contractors|Fence Contractors|Masonry Contractors|Steel Erectors|Tile Contractors|Paving Contractors|Plumbing Shops|HVAC Shops|Rigging Shops|Lumber Yards|Building Supply Stores|Rental Yards|Landscaping Companies|Tree Services|Truss Plants|Welding Shops')
put('Energy Utilities and Telecom','Utility Contractors|Electric Cooperatives|Water Districts|Data Centers|Utilities|Gas Utilities|Water Treatment Plants|Tower Owners|Telephone Companies')
put('Food and Beverage Production','Breweries|Bakeries|Bottling Plants|Butcher Shops|Roasteries|Food Plants')
put('Government and Public Safety','Police Departments|Courthouses|Public Works|Counties|Cities')
put('Hospitals and Healthcare','Hospitals|Clinics|Nursing Homes')
put('Hotels and Lodging','Hotels|Casinos')
put('Labs and Research','Labs')
put('Marine Aviation and Transit','Marinas')
put('Offices and Commercial Property','Offices|Office Buildings|Commercial Buildings|Self Storage|Banks|Facilities|Workplaces|Janitorial Closets')
put('Oil Gas Mining and Chemical','Quarries|Mines|Pipeline Operators')
put('Parking Signs','Parking Lots')
put('Parks Camping and Outdoors','Parks|Campgrounds|RV Parks')
put('Recreation Sports and Entertainment','Venues|Gyms|Golf Courses|Theaters|Gun Clubs|Pools|Ice Rinks')
put('Restaurants and Bars','Restaurants|Commercial Kitchens|Pizza Shops|Delis')
put('Retail and Personal Services','Grocery Stores|Hardware Stores|Retail Stores|Laundries|Dry Cleaners|Glass Studios|Pottery Studios|Makerspaces|Paint Stores|Plumbing Supply Stores|Pool Supply Stores|Supply Stores|Stores|Uniform Shops')
put('Schools and Universities','Schools|School Districts')
put('Warehouses and Logistics','Warehouses|Distribution Centers|Loading Docks|Truck Terminals|Cold Storage Plants')
HD=['SAFETY FIRST','RESTRICTED AREA','PPE REQUIRED','FIRE SAFETY','EMERGENCY','NOTICE','CAUTION','WARNING','DANGER']
SMALL={'a','an','and','as','at','before','by','for','from','in','into','of','on','or','over','the','to','up','with','after','when','not','near'}
KEEP={'PPE','EV','UV','CNC','HVAC','LP','LPG','CO2','ID','RV','HOA','OSHA','MSDS','SDS','LOTO','AED','CDL','NFPA','II','III','IV','VFD','DC','AC','TV'}
def tcase(s):
    o=[]
    for i,w in enumerate(s.split(' ')):
        if w in KEEP or any(c.isdigit() for c in w): o.append(w)
        elif i and w.lower() in SMALL and w.lower() not in ('before','after','when','not','near','over','into'): o.append(w.lower())
        else: o.append('-'.join(p.capitalize() for p in w.lower().split('-')))
    return ' '.join(o)
skip={f'CGAP-{k}-812' for k in 'Y116857 Y084417 Y081978 Y115392 Y093130 Y148892 Z000579 Z032116 Z102703'.split()}
recs=[];C=collections.Counter();miss=[]
for f in sorted(glob.glob('src/*.csv')):
    if f.endswith('Y_Shopify_08a.csv'): continue
    for a in csv.DictReader(open(f,encoding='utf-8')):
        if a['Title']: cur=a; recs.append([a,None]); H=list(a)
        else: assert a['Handle']==recs[-1][0]['Handle']; recs[-1][1]=a
recs=[r for r in recs if r[0]['Variant SKU'] not in skip]
T=collections.Counter(r[0]['Title'] for r in recs); newT=set(); S2=collections.Counter()
for a,b in recs:
    sku=a['Variant SKU']; face=re.search(r'<strong>(.*?)</strong>',a['Body (HTML)']).group(1).split(' / ')
    h=next(x for x in HD if a['Title'].startswith(x+' ')); place=re.search(r'For: ([^,]+)',a['Tags']).group(1); area=re.search(r'Area: ([^,]+)',a['Tags']).group(1)
    m=[tcase(x.replace('&amp;','&')) for x in face[1:]]
    if T[a['Title']]>1 and len(m)>1:
        t=f"{h} {area} Sign, {', '.join(m)}, for {place}, 8x12 Heavy-Gauge Rust-Resistant Aluminum Sign by CGAP Safety"; C['retitled']+=1; a['Title']=t
    assert a['Title'] not in newT,a['Title']; newT.add(a['Title']); assert len(a['Title'])<=255
    for c in ([f"{h} {area} Sign, {m[0]}, {m[1]} | CGAP Safety",f"{h} {area} Sign, {m[0]}, {m[1]}",f"{area} Sign, {m[0]}, {m[1]}"] if len(m)>1 else [])+[f"{h} {area} Sign, {m[0]} | CGAP Safety",f"{h} {area} Sign, {m[0]}",f"{area} Sign, {m[0]}",f"{h} {area} Sign"] if m else [f"{h} {area} Sign | CGAP Safety"]:
        if len(c)<=70: a['SEO Title']=c; break
    S2[a['SEO Title']]+=1
    ind=IND.get(place,'Manufacturing and Industrial'); C[ind]+=1
    a['Tags']=a['Tags'].replace(', New Signs',f', Industry: {ind}, New Signs')
    if sku in loc: b['Image Src']=f"{SP}{loc[sku]}/{sku.lower()}.png"
    else: miss.append(sku)
print(len(recs),C,'miss',len(miss),miss[:3]); print('seo unique',len(S2),sum(v-1 for v in S2.values() if v>1)); print(collections.Counter(p for r in recs for p in [re.search(r'For: ([^,]+)',r[0]['Tags']).group(1)] if p not in IND).most_common(80))
OR=['Room','Property','Chemical','Fire','Utility','Ev','Yard','Ppe','Machine']
recs.sort(key=lambda r:(OR.index(re.search(r'Theme: ([^,]+)',r[0]['Tags']).group(1)),r[0]['Variant SKU']))
os.makedirs('out',exist_ok=True); PER=int(sys.argv[1]); meta=[]
for k in range(0,len(recs),PER):
    part=recs[k:k+PER]; n='YZ_Shopify_%02d.csv'%(k//PER+1)
    with open('out/'+n,'w',newline='',encoding='utf-8') as fh:
        w=csv.DictWriter(fh,fieldnames=H); w.writeheader()
        for a,b in part: w.writerow(a); w.writerow(b)
    meta.append({'f':n,'n':len(part),'last':[r[0]['Handle'] for r in part[-3:]],'img':part[-1][1]['Image Src']})
json.dump(meta,open('out/meta.json','w')); sz=[os.path.getsize('out/'+m['f'])/1e6 for m in meta]; print(len(meta),'files max MB',max(sz),'last',meta[-1]['n'])
for i in (0,50000,120000,-1): print(recs[i][0]['Title'],'|',recs[i][0]['SEO Title'],'|',recs[i][0]['Tags'],'|',recs[i][1]['Image Src'])
json.dump([r[0]['Title'] for r in recs if 'x'==0],open('/dev/null','w'))

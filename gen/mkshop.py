"""Shopify product CSV files for the A series, same columns and body layout as the H26 batch (feeds/H26_Shopify_Import.csv on main)."""
import csv, json, os, re, sys
from build import title, tc, LIGHT, PLACE_LAST
from mkfeed import lowkeep
ROOT='/home/claude/a27'; BASE='https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/'
COLS=['Handle','Title','Body (HTML)','Vendor','Product Category','Type','Tags','Published','Option1 Name','Option1 Value','Variant SKU','Variant Grams','Variant Inventory Tracker','Variant Inventory Policy','Variant Fulfillment Service','Variant Price','Variant Compare At Price','Variant Requires Shipping','Variant Taxable','Image Src','Image Position','Image Alt Text','Gift Card','SEO Title','SEO Description','Variant Image','Variant Weight Unit','Status']
IND={}
def put(ind,names):
    for n in names.split('|'): IND[n.strip()]=ind
put('Agriculture and Farms','Greenhouses|Sod Farms|Nurseries|Horse Farms|Dairy Farms|Hog Farms|Poultry Farms|Aquaculture Farms|Vineyards|Orchards|Row Crop Farms|Cattle Ranches|Farm Shops|Feed Stores|Grain Bin Sites|Cotton Gins|Peanut Shellers|Feed Mills|Seed Plants|Irrigation Districts|Grain Terminals')
put('Animals and Pet Services','Veterinary Hospitals|Zoos|Aquariums')
put('Apartments and Residential','Apartments')
put('Automotive and Fleet','Truck Shops|Car Washes|Auto Body Shops|Quick Lube Shops|Tire Shops|Dealership Service Bays|Car Rental Lots|Car Auctions|Transit Garages|Tire Retread Shops')
put('Churches and Nonprofits','Churches')
put('Construction and Trades','Demolition Sites|Road Crews|Bridge Crews|Tunnel Projects|Concrete Crews|Steel Erectors|Roofing Crews|Painting Crews|Plumbing Shops|Electrical Shops|HVAC Shops|Scaffold Yards|Crane Shops|Elevator Shops|Rental Yards|Lumber Yards|Building Supply Yards|Ready Mix Plants|Asphalt Plants|Truss Plants')
put('Energy Utilities and Telecom','Power Plants|Hydro Plants|Substations|Wind Farms|Solar Farms|Biogas Plants|Wastewater Plants|Water Plants|Lift Stations|Telecom Sites|Data Centers|Dams and Levees')
put('Food and Beverage Production','Flour Mills|Rice Mills|Bakeries|Tortilla Plants|Pasta Plants|Snack Plants|Candy Plants|Coffee Roasters|Spice Plants|Dairy Plants|Ice Cream Plants|Meat Snack Plants|Pet Food Plants|Ethanol Plants|Breweries|Wineries|Distilleries|Bottling Plants|Ice Plants|Produce Packing Sheds|Juice Plants|Canneries|Frozen Food Plants|Seafood Plants|Poultry Plants|Egg Plants|Meat Plants|Rendering Plants|Sugar Refineries|Water Bottling Plants|Salt Plants')
put('Funeral Homes and Cemeteries','Cemeteries|Funeral Homes')
put('Government and Public Safety','Post Offices|Fire Stations|Police Stations|Courthouses|Jails|Libraries|Landfills')
put('Hospitals and Healthcare','Hospitals|Dental Labs|Optical Labs')
put('Hotels and Lodging','Hotels')
put('Labs and Research','Research Labs|Aerospace Test Sites')
put('Marine Aviation and Transit','Shipyards|Boatyards|Rail Shops|Aircraft Hangars|Airports|Ports|General Aviation Airports|Helicopter Operators|Marinas')
put('Military and Veterans','Military Bases')
put('Offices and Commercial Property','Office Buildings|Self Storage')
put('Oil Gas Mining and Chemical','Quarries|Sand Plants|Mining Operations|Coal Yards|Pipeline Stations|Oilfield Sites|Drilling Rigs|Refineries|Chemical Plants|Compressed Gas Plants|Fertilizer Plants')
put('Parking Signs','Parking Garages')
put('Parks Camping and Outdoors','Campgrounds')
put('Recreation Sports and Entertainment','Golf Courses|Ski Resorts|Ice Rinks|Bowling Centers|Amusement Parks|Water Parks|Theaters|Stadiums|Fitness Centers|Movie Theaters|Museums|Fairgrounds')
put('Restaurants and Bars','Restaurants')
put('Retail and Personal Services','Hardware Stores|Grocery Stores|Laundries|Dry Cleaners|Jewelry Shops|Pottery Studios|Glass Studios|Makerspaces')
put('Schools and Universities','Schools|University Shops')
put('Warehouses and Logistics','Cold Storage Warehouses|Parcel Hubs|Fulfillment Centers|Cotton Warehouses')
def industry(sector): return IND.get(sector,'Manufacturing and Industrial')
KEEP={'Fairgrounds','Self Storage'}
def singular(sector):
    if sector in KEEP: return sector
    if sector=='Dams and Levees': return 'Dam and Levee'
    w=sector.split(' '); x=w[-1]
    if x.endswith('ies'): x=x[:-3]+'y'
    elif x.endswith(('ches','shes')): x=x[:-2]
    elif x.endswith('s') and not x.endswith('ss'): x=x[:-1]
    w[-1]=x; return ' '.join(w)
def who(sector):
    ind=industry(sector)
    if ind=='Agriculture and Farms': return 'Farm owners, managers and crew leads.'
    if ind=='Construction and Trades': return 'Superintendents, foremen and safety coordinators.'
    if sector in LIGHT: return 'Owners, facility managers and maintenance staff.'
    return 'Plant managers, maintenance leads and safety coordinators.'
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
def product(r,bdir):
    noun=r['noun']; N=r['l1']; hdr=r['h']; nounT=noun+(' Area' if N!=noun.upper() else ''); nl=lowkeep(noun); sl=lowkeep(r['sector'])
    reads=f"{N} / {r['l2']} / {r['l3']}"; m1,m2=tc(r['l2']),tc(r['l3']); sku=r['sku']; f=sku.lower(); g=f+('-'+r['rev'] if r.get('rev') else '')
    place=noun.lower().split()[-1] in PLACE_LAST
    where=f"At each way into the {nl}, where people see it before they go further." if place else f"On or right next to the {nl}."
    body=(f"<p>{m1}. This {hdr} sign from CGAP Safety reads: <strong>{reads}</strong>. Written for {sl}.</p>"
          f"<h3>Why this sign matters</h3><p>Puts the rule for the {nl} in plain words right where the crew works, so it gets followed instead of ignored.</p>"
          f"<h3>Where to post it</h3><p>{where}</p>"
          f"<h3>Who orders it</h3><p>{who(r['sector'])}</p>"
          "<p>Heavy-gauge, rust-resistant aluminum, UV-resistant print, pre-drilled in all four corners. Made in the USA. A sign supports your site rules; it does not replace training or supervision.</p>")
    t=title(r)
    for cand in (f"{hdr} {nounT} Sign, {m1}, {m2} | CGAP Safety", f"{hdr} {nounT} Sign, {m1}, {m2}", f"{nounT} Sign, {m1}, {m2}", f"{nounT} Sign, {m1}"):
        if len(cand)<=70: seo=cand; break
    else: seo=f"{nounT} Sign"[:70]
    tags=', '.join(['CGAP Safety',hdr,'Made in USA','8x12 Aluminum',f"Sector: {singular(r['sector'])} Signs",f"Area: {noun}",f"Industry: {industry(r['sector'])}",'Sign Wave A27','New Signs'])
    handle=f"{slug(hdr)}-{slug(nounT)}-{slug(r['l2'])}-sign-{f}"
    row1={c:'' for c in COLS}
    row1.update({'Handle':handle,'Title':t,'Body (HTML)':body,'Vendor':'CGAP Industries','Product Category':'Business & Industrial > Signage > Safety & Warning Signs','Type':'Safety Sign','Tags':tags,'Published':'TRUE','Option1 Name':'Title','Option1 Value':'Default Title','Variant SKU':sku,'Variant Grams':'227','Variant Inventory Policy':'deny','Variant Fulfillment Service':'manual','Variant Price':'29.99','Variant Requires Shipping':'TRUE','Variant Taxable':'TRUE','Image Src':f"{BASE}{bdir}/{g}.png",'Image Position':'1','Image Alt Text':f"{hdr} {nounT} Sign 8x12",'Gift Card':'FALSE','SEO Title':seo,'SEO Description':f"{nounT} sign reads {reads}. Heavy-gauge aluminum, pre-drilled, made in the USA."[:320],'Variant Weight Unit':'oz','Status':'active'})
    row2={c:'' for c in COLS}; row2.update({'Handle':handle,'Image Src':f"{BASE}{bdir}/{g}-spec.png",'Image Position':'2','Image Alt Text':f"{hdr} {nounT} Sign 8x12 aluminum specs"})
    return handle,row1,row2
def write(rows,path):
    hs=[]
    with open(path,'w',newline='',encoding='utf-8') as fh:
        w=csv.DictWriter(fh,fieldnames=COLS); w.writeheader()
        for r in rows:
            n=int(r['sku'][6:12]); bdir='s%03d'%((n-1)//8000+1)
            h,a,b=product(r,bdir); w.writerow(a); w.writerow(b); hs.append(h)
    return hs
if __name__=='__main__':
    rows=json.load(open('/home/claude/gen27/signs.json')); PER=int(sys.argv[1]) if len(sys.argv)>1 else 6000
    os.makedirs(ROOT+'/shop',exist_ok=True); meta=[]; allh=set()
    for k in range(0,len(rows),PER):
        part=rows[k:k+PER]; name='A27_Shopify_%02d.csv'%(k//PER+1); hs=write(part,f'{ROOT}/shop/{name}')
        assert not (set(hs)&allh); allh|=set(hs)
        n=int(part[-1]['sku'][6:12]); meta.append({'f':name,'n':len(part),'last':hs[-3:],'img':f"{BASE}s{(n-1)//8000+1:03d}/{part[-1]['sku'].lower()}-spec.png",'mb':round(os.path.getsize(f'{ROOT}/shop/{name}')/1e6,1)})
    json.dump(meta,open(ROOT+'/shop/meta.json','w'))
    print(len(meta),'files', [m['mb'] for m in meta], 'handles',len(allh), 'max handle',max(map(len,allh)))
    write(rows[3:6],f'{ROOT}/shop/A27_Shopify_test3.csv')

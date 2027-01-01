import csv,json,os
csv.field_size_limit(10**9)
SRC='/home/claude/yz/out/YZ_Shopify_01.csv'
if not os.path.exists(SRC): SRC='/home/claude/yz/wt/YZ_Shopify_01.csv'
rd=csv.DictReader(open(SRC,encoding='utf-8',newline='')); COLS=rd.fieldnames; rows=list(rd)
B='https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/fix-jan1/'
END='<p>Heavy-gauge, rust-resistant aluminum, UV-resistant print, pre-drilled in all four corners. Made in the USA. A sign supports your site rules; it does not replace training or supervision.</p>'
def body(lead,noun,reads,forr,why,where,who): return f'<p>{lead}. This DANGER {noun} sign from CGAP Safety reads: <strong>{reads}</strong>. Written for {forr}.</p><h3>Why this sign matters</h3><p>{why}</p><h3>Where to post it</h3><p>{where}</p><h3>Who orders it</h3><p>{who}</p>'+END
T=' 8x12 Heavy-Gauge Rust-Resistant Aluminum Sign by CGAP Safety'
P=[
dict(sku='CGAP-D-FERTILIZERSTORAGE-812',h='danger-fertilizer-storage-sign-8x12-aluminum',noun='Fertilizer Storage',t='DANGER Fertilizer Storage Sign, Oxidizer, Keep Flammables Away,'+T,
 b=body('Oxidizer','Fertilizer Storage','FERTILIZER STORAGE / OXIDIZER / KEEP FLAMMABLES AWAY','farms, co-ops, grain operations and ag retailers','Some fertilizers, such as ammonium nitrate, are oxidizers. They make a fire burn hotter and faster, so fuel, oil, hay and anything else that burns needs to stay out of the storage area.','On the door or wall of the fertilizer shed, bay or bin, where people see it before they park or stack anything inside.','Farm owners, co-op managers and ag retail location managers.'),
 tags='8x12 Aluminum, CGAP Safety, Danger, Division: Agriculture / Resources & Construction, Hazard: Fire & Explosion, Industry: Agriculture and Farms, Made in USA, New Signs, Sector: Agriculture / Grain & Feed',
 st='DANGER Fertilizer Storage Sign, Oxidizer | CGAP Safety',sd='Fertilizer storage sign reads FERTILIZER STORAGE / OXIDIZER / KEEP FLAMMABLES AWAY. Heavy-gauge 8x12 aluminum, pre-drilled, made in the USA.'),
dict(sku='CGAP-D-BATTERYENERGYSTORAGECO-812',h='danger-battery-energy-storage-container-sign-8x12-aluminum',noun='Battery Energy Storage Container',t='DANGER Battery Energy Storage Container Sign, Standby Power Energized, Keep Back 10 Feet,'+T,
 b=body('Standby Power Energized','Battery Energy Storage Container','BATTERY ENERGY STORAGE CONTAINER / STANDBY POWER ENERGIZED / KEEP BACK 10 FEET','solar sites, utilities, data centers and EV charging sites','A battery container holds power even when the site looks shut down. People walking by, mowing or making a delivery need to know it is live and how far back to stay.','On each side of the container and on the fence or gate around it, where people see it before they get within 10 feet.','Site managers, electrical contractors and utility crews.'),
 tags='8x12 Aluminum, Battery, CGAP Safety, Danger, Division: Utilities / Energy & Infrastructure, Electrical Hazards, Industry: Energy Utilities and Telecom, Made in USA, New Signs, Sector: Batteries / Energy Storage & EV',
 st='DANGER Battery Energy Storage Container Sign | CGAP Safety',sd='Battery energy storage sign reads STANDBY POWER ENERGIZED / KEEP BACK 10 FEET. Heavy-gauge 8x12 aluminum, pre-drilled, made in the USA.'),
dict(sku='CGAP-D-ASBESTOSABATEMENTAREA-812',h='danger-asbestos-abatement-area-sign-8x12-aluminum',noun='Asbestos Abatement Area',t='DANGER Asbestos Abatement Area Sign, May Cause Cancer, Causes Damage to Lungs,'+T,
 b=body('May Cause Cancer','Asbestos Abatement Area','ASBESTOS ABATEMENT AREA / MAY CAUSE CANCER / CAUSES DAMAGE TO LUNGS / AUTHORIZED PERSONNEL ONLY','abatement contractors, demolition and renovation crews, schools and building owners','Asbestos fibers released during removal are too small to see and can be breathed in. A sign at each way in tells everyone but the crew to stay out.','At every entrance to the work area, including the decon unit and the waste load-out door.','Abatement supervisors, project monitors and facility managers.'),
 tags='8x12 Aluminum, CGAP Safety, Danger, Division: Agriculture / Resources & Construction, Hazard: Carcinogens & Regulated Substances, Industry: Construction and Trades, Made in USA, New Signs, Sector: Construction / Demolition & Remediation',
 st='DANGER Asbestos Abatement Area Sign | CGAP Safety',sd='Asbestos abatement sign reads MAY CAUSE CANCER / CAUSES DAMAGE TO LUNGS / AUTHORIZED PERSONNEL ONLY. Heavy-gauge 8x12 aluminum, made in the USA.')]
proto=rows[0]; new=[]
for p in P:
    f=p['sku'].lower(); r=dict(proto); r.update({'Handle':p['h'],'Title':p['t'],'Body (HTML)':p['b'],'Tags':p['tags'],'Variant SKU':p['sku'],'Image Src':B+f+'.jpg','Image Position':'1','Image Alt Text':f"DANGER {p['noun']} Sign 8x12",'SEO Title':p['st'],'SEO Description':p['sd']}); new.append(r)
    r2={c:'' for c in COLS}; r2.update({'Handle':p['h'],'Image Src':B+f+'-spec.png','Image Position':'2','Image Alt Text':f"DANGER {p['noun']} Sign 8x12 aluminum specs"}); new.append(r2); assert len(p['st'])<=70 and len(p['sd'])<=160
with open('/home/claude/a27/fix-jan1/YZ_Shopify_01_plus3.csv','w',newline='',encoding='utf-8') as fh:
    w=csv.DictWriter(fh,fieldnames=COLS); w.writeheader(); w.writerows(new+rows)
chk=list(csv.DictReader(open('/home/claude/a27/fix-jan1/YZ_Shopify_01_plus3.csv',encoding='utf-8',newline=''))); print(len({r['Handle'] for r in chk}),len(chk),{k:v for k,v in chk[0].items() if v and k not in('Body (HTML)',)}); print({k:v for k,v in chk[6].items() if v and k!='Body (HTML)'})

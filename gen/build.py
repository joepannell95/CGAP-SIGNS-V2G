import json, re, itertools, collections
from nouns_load import load, BAN as BAN_TEXT
bits=open('bits.txt').read().strip()
ALL=load()
FRESH=[x for x,b in zip(ALL,bits) if b=='0' and x[0] not in ('Trampoline Parks',) and x[1]!='Operations Building']
P={ # primaries per class: (header, text)
'R':[('DANGER','ROTATING PARTS'),('DANGER','ENTANGLEMENT HAZARD'),('WARNING','MOVING PARTS'),('WARNING','KEEP HANDS CLEAR'),('CAUTION','STARTS AUTOMATICALLY'),('CAUTION','NOISE HAZARD')],
'P':[('DANGER','CRUSH HAZARD'),('WARNING','PINCH POINT'),('DANGER','KEEP HANDS CLEAR'),('WARNING','MOVING PARTS CAN CRUSH'),('CAUTION','STAND CLEAR WHEN CYCLING'),('WARNING','STORED ENERGY')],
'C':[('DANGER','SHARP BLADE'),('WARNING','CUT HAZARD'),('DANGER','KEEP HANDS CLEAR OF BLADE'),('CAUTION','BLADE COASTS AFTER SHUTOFF'),('WARNING','FLYING DEBRIS')],
'H':[('DANGER','HOT SURFACE'),('WARNING','BURN HAZARD'),('CAUTION','HOT DO NOT TOUCH'),('WARNING','HIGH TEMPERATURE'),('CAUTION','ALLOW TO COOL BEFORE SERVICE')],
'E':[('DANGER','HIGH VOLTAGE'),('WARNING','ELECTRICAL SHOCK HAZARD'),('DANGER','ARC FLASH HAZARD'),('WARNING','QUALIFIED ELECTRICAL WORKERS ONLY'),('CAUTION','DISCONNECT POWER BEFORE SERVICE')],
'L':[('DANGER','OVERHEAD LOAD HAZARD'),('WARNING','FALLING OBJECT HAZARD'),('CAUTION','DO NOT EXCEED RATED CAPACITY'),('WARNING','STAND CLEAR OF LOAD'),('CAUTION','INSPECT BEFORE EACH USE'),('WARNING','DO NOT CLIMB')],
'V':[('WARNING','MOVING EQUIPMENT'),('CAUTION','WATCH FOR TRAFFIC'),('WARNING','PEDESTRIANS STAY CLEAR'),('CAUTION','SPEED LIMIT 5 MPH'),('WARNING','BLIND SPOTS'),('CAUTION','SOUND HORN')],
'T':[('DANGER','CONFINED SPACE'),('DANGER','PERMIT REQUIRED TO ENTER'),('DANGER','ENGULFMENT HAZARD'),('WARNING','HAZARDOUS ATMOSPHERE POSSIBLE'),('WARNING','TEST ATMOSPHERE BEFORE ENTRY'),('CAUTION','KEEP COVER CLOSED')],
'F':[('DANGER','FALL HAZARD'),('WARNING','FALL PROTECTION REQUIRED'),('WARNING','STAY BACK FROM EDGE'),('CAUTION','WATCH YOUR STEP'),('DANGER','AUTHORIZED ACCESS ONLY'),('CAUTION','MAINTAIN THREE POINTS OF CONTACT')],
'B':[('DANGER','DO NOT CLIMB SIT OR RIDE'),('WARNING','PINCH POINTS'),('CAUTION','STARTS WITHOUT WARNING'),('WARNING','KEEP HANDS OFF MOVING BELT'),('CAUTION','USE CROSSOVER')],
'X':[('DANGER','HIGH PRESSURE'),('WARNING','STORED PRESSURE'),('DANGER','RELIEVE PRESSURE BEFORE SERVICE'),('WARNING','DO NOT EXCEED RATED PRESSURE'),('CAUTION','CHECK HOSES AND FITTINGS')],
'A':[('NOTICE','AUTHORIZED PERSONNEL ONLY'),('CAUTION','PPE REQUIRED BEYOND THIS POINT'),('NOTICE','KEEP DOOR CLOSED'),('NOTICE','NO FOOD OR DRINK'),('CAUTION','VENTILATION REQUIRED'),('NOTICE','KEEP AREA CLEAN')],
'S':[('CAUTION','SLIPPERY WHEN WET'),('CAUTION','WET FLOOR'),('WARNING','SLIP HAZARD'),('NOTICE','CLEAN UP SPILLS AT ONCE'),('CAUTION','WATCH YOUR STEP')],
}
MACH=['LOCK OUT BEFORE SERVICING','AUTHORIZED OPERATORS ONLY','TRAINED PERSONNEL ONLY','EYE PROTECTION REQUIRED','STAND CLEAR WHILE OPERATING','DO NOT BYPASS SAFETY DEVICES','REPORT DAMAGE BEFORE USE','KNOW THE EMERGENCY STOP','KEEP AREA CLEAR','SHUT OFF WHEN NOT IN USE','READ MANUAL BEFORE OPERATING','INSPECT BEFORE EACH USE']
S={ # secondaries per class
'R':['DO NOT OPERATE WITHOUT GUARDS','NO LOOSE CLOTHING OR JEWELRY','TIE BACK LONG HAIR','HEARING PROTECTION REQUIRED','KEEP GUARDS IN PLACE']+MACH,
'P':['DO NOT OPERATE WITHOUT GUARDS','KEEP GUARDS IN PLACE','HEARING PROTECTION REQUIRED','SAFETY SHOES REQUIRED','ONE OPERATOR AT A TIME']+MACH,
'C':['DO NOT OPERATE WITHOUT GUARDS','CUT RESISTANT GLOVES REQUIRED','KEEP GUARDS IN PLACE','FACE SHIELD REQUIRED','HEARING PROTECTION REQUIRED']+MACH,
'H':['HEAT RESISTANT GLOVES REQUIRED','FACE SHIELD REQUIRED','KEEP COMBUSTIBLES AWAY','STAND CLEAR WHEN OPENING','LONG SLEEVES REQUIRED']+MACH,
'E':['LOCK OUT BEFORE SERVICING','AUTHORIZED PERSONNEL ONLY','KEEP DOOR CLOSED','KEEP 36 INCHES CLEAR','ARC RATED PPE REQUIRED','DO NOT BLOCK ACCESS','NO STORAGE IN THIS AREA','REPORT DAMAGE AT ONCE','TEST BEFORE TOUCH','TRAINED PERSONNEL ONLY','KEEP DRY','CALL BEFORE OPENING'],
'L':['HARD HAT REQUIRED','TRAINED PERSONNEL ONLY','KEEP AREA CLEAR','REPORT DAMAGE AT ONCE','SAFETY SHOES REQUIRED','AUTHORIZED PERSONNEL ONLY','SECURE LOAD BEFORE MOVING','KEEP HANDS CLEAR','USE PROPER LIFTING EQUIPMENT','NO RIDERS','POST LOAD RATING','STAY OUT FROM UNDER'],
'V':['HIGH VISIBILITY VEST REQUIRED','AUTHORIZED VEHICLES ONLY','YIELD TO PEDESTRIANS','STOP AND LOOK BOTH WAYS','NO RIDERS','SET BRAKE AND CHOCK WHEELS','KEEP AREA CLEAR','USE SPOTTER WHEN BACKING','TRAINED OPERATORS ONLY','HARD HAT REQUIRED','MAKE EYE CONTACT WITH OPERATOR','STAY IN MARKED WALKWAY'],
'T':['AUTHORIZED ENTRANTS ONLY','ATTENDANT REQUIRED','LOCK OUT BEFORE ENTRY','VENTILATE BEFORE ENTRY','RESCUE PLAN REQUIRED','KEEP AREA CLEAR','HARNESS AND LIFELINE REQUIRED','NO ENTRY ALONE','KEEP GRATING IN PLACE','CALL SUPERVISOR BEFORE ENTRY','BARRICADE WHEN OPEN','DO NOT LEAN OVER OPENING'],
'F':['HARNESS REQUIRED','AUTHORIZED PERSONNEL ONLY','KEEP AREA BELOW CLEAR','INSPECT BEFORE EACH USE','ONE PERSON AT A TIME','HARD HAT REQUIRED','SECURE TOOLS AND MATERIALS','SAFETY SHOES REQUIRED','REPORT DAMAGE AT ONCE','KEEP CLEAR OF OPENING','USE HANDRAIL','FACE THE LADDER'],
'B':['DO NOT OPERATE WITHOUT GUARDS','NO LOOSE CLOTHING OR JEWELRY','TIE BACK LONG HAIR','KEEP GUARDS IN PLACE','KNOW THE PULL CORD']+MACH,
'X':['FACE SHIELD REQUIRED','EYE PROTECTION REQUIRED','LOCK OUT BEFORE SERVICING','AUTHORIZED PERSONNEL ONLY','STAND TO ONE SIDE WHEN OPENING','DO NOT TIGHTEN UNDER PRESSURE','REPORT LEAKS AT ONCE','TRAINED PERSONNEL ONLY','KEEP AREA CLEAR','INSPECT BEFORE EACH USE','OPEN VALVES SLOWLY','HEARING PROTECTION REQUIRED'],
'A':['EYE PROTECTION REQUIRED','SAFETY SHOES REQUIRED','HARD HAT REQUIRED','HEARING PROTECTION REQUIRED','GLOVES REQUIRED','WASH HANDS BEFORE LEAVING','NO UNAUTHORIZED ENTRY','REPORT SPILLS AT ONCE','KEEP EXITS CLEAR','VISITORS MUST CHECK IN','KEEP AISLES CLEAR','REPORT UNSAFE CONDITIONS'],
'S':['SLIP RESISTANT SHOES REQUIRED','WALK DO NOT RUN','KEEP DRAINS CLEAR','REPORT LEAKS AT ONCE','EYE PROTECTION REQUIRED','USE HANDRAIL','KEEP HOSES OFF WALKWAY','SQUEEGEE AFTER WASHDOWN','WATERPROOF BOOTS REQUIRED','KEEP AREA CLEAR'],
}
NOT=[('AUTHORIZED PERSONNEL ONLY','TRAINED OPERATORS ONLY'),('REPORT ALL INJURIES','REPORT UNSAFE CONDITIONS'),('KEEP AREA CLEAN','RETURN TOOLS AFTER USE'),('AUTHORIZED PERSONNEL ONLY','VISITORS MUST BE ESCORTED')]
def tc(s):
    small={'and','or','of','the','to','at','in','on','a','an','for'}
    w=s.lower().split(' ')
    out=[x.upper() if x in ('ppe','mph','hv','dc','ac','uv','lp','cng','cnc','iqf','htst','cip','rap','ddgs','lact','bop','tbm','rtg','scba','ndt','pdu','ups','crah','chp','rv','ev','mri','rf','occ','is','k9','3d','o') else (x if (i>0 and x in small) else x.capitalize()) for i,x in enumerate(w)]
    return ' '.join(out)
DROPN=set("""Zamboni Door|Genie Lift Bay|Travelift Pier|K Cup Filler|Lockformer|Entoleter|Whirlpool Pump Pit|Propellant Farm|Blast Zone Gate|Blast Door|Blast And Paint Hall|Sandblaster Box|Color Sorter|Electric Eye Sorter|Color Sorter Chute|Jackhammer Rack|Met Tower Guy Anchor|Grain Spout|Rink Glass Panel|Magic Carpet|Bay Door Sensor|Queue Gate|Vomitory Gate|Hallway Gate|Round Pen Gate|Stall Gate Latch|Dasher Board Gate|Gondola Cabin Door|Bollard Line|Pit Cushion|Twistlock Bin|Large Animal Stock|Cattle Chute Headgate|Hoof Trim Chute|Sorting Scale|Load Out Chute|Corral Gate|Scale Alley|Seed Scale|Unit Latch|Show Ring Rail|Stall Barn Door|Lobby Roll Gate|Holding Room Door|Recreation Yard Gate|Sliding Detention Door|Robotics Arena|Anechoic Chamber Door|Plate Tree|Hallway Corner|Dolly Corral|Key Drop Booth|Chapel Tent Stakes|Windsock Pole|Rig Pull Up Bar|Exhibit Hot Wire|Heat Mat|Bumper Car Floor|Stock Tank Float|Curing Blanket Zone|Float Storage|Booking Bench|Usher Closet|Exit Passage|Bike Cage|Bolt Bin Wall|Removal Van Ramp|Tube System Station|Weight Room Rack|Folding Chair Cart|Sorting Bin Row|Auditorium Ramp|Jump Box Cart|Operations Building|Lift Loading Ramp|Unload Ramp|Stage Wagon Track|Requalification Stamp|Powder Feed Hopper|Doghouse|Avalanche Cache|Lint Flue|Raptor Mews|Tech Stall|Recovery Stall|Sample Shed|Prisoner Elevator|Holding Corridor|Cot Loader|Processing Station|Calf Table|Seat Riser Step|Low Clearance Bar|Exit Gate Spike|Wedging Table|Glaze Bucket Row|Storage Cage Aisle|Cage Entry|Screening Lane|Collections Freezer|Archive Vault|Microfilm Room|Evidence Locker Room|Property Cage|Turnout Room|Fire Command Room|Mail Scanner Room|Climate Hall Door""".split('|'))
RECLS={'Stacker Pile':'L','Vacuum Infusion Table':'A','Vacuum Die Valve':'P','Vacuum Caster':'H','Boom Irrigator':'P','Chase Corridor':'A','Pickling Line Hoist':'L','Plating Line Hoist':'L','Reefer Stack':'F','Light Tower Climb':'F','Radio Tower Base':'F','Beacon Tower':'F','Golf Cart Garage':'V','Tug Charging Dock':'V','Array Row Aisle':'V','Pump Station Wet Well':'T','Vibrator Whip':'R','Lift Drive Terminal':'R','Robotic Weld Enclosure':'P','Hot Aisle Door':'A','Dryer Lint Room':'A','Wire EDM Tank':'R'}
T_OK=re.compile(r'\b(tank|pit|silo|bin|hopper|vat|sump|well|manway|vault|manhole|box|tun|chest|hydropulper|digester|tower|trough|kier|basin|tunnel|trench|dome|hatch|caisson|slot|door|channel|reclaim|car|inlet|forebay|hole|lid|port|reactor|boot|kettle|clarifier|chamber)\b',re.I)
E_FULL=re.compile(r'\b(bus duct|transformer|relay|cabinet|switch|rectifier|panel|catenary|converter|dimmer|charging gantry|power box|tap box|power center|riser closet|pdu|vault|test cage|test bay|test bench|tap changer|generator bus|mega tester|control house|power)\b',re.I)
PLACE_LAST=set("area room bay zone lane aisle deck yard booth row pit pad dock door gate walkway platform tower stair stairs ladder rack bin silo floor track tunnel trench edge road path lot shed barn hall closet corner enclosure vault hatch manway loft catwalk mezzanine gallery bridge crossing ramp slip pier well sump pond dike levee chute trough flume run port stack pile wall rail cage corridor passage house shack lab shop canopy corral garage helix queue island site point span cove grid hole climb step base slope outfall forebay inlet structure farm bunker conex duct header wing bank end entry alley walk curtain peephole launder tarp cover".split())
V_PLACE=re.compile(r'\b(lane|yard|bay|lot|road|crossing|gate|zone|dock|pad|track|aisle|row|tunnel|ramp|shed|slip|pit|spot|shack|exit|path|trail|queue|island|pier|well|helix|canopy|corral|enclosure|garage|edge|site|point|door|arm|trench|pump|rack|stand|platform|leg|floor|barn|base)\b',re.I)
ROOMY=re.compile(r'\b(room|booth|lab|house|hall|chamber|enclosure|closet|shed|conex|barn)\b',re.I)
S_OUT=re.compile(r'\b(pond|dike|flume|lane|slip|barge|basin|channel|edge|runout|trench|deck|cover|cart|walkway|walk|stair|ladder|platform|ramp|road|levee|chute|structure|outfall|inlet|forebay|finger|site|box|bar|trough|pit|pier|tower|island|queue|exit|track)\b',re.I)
PDOOR=re.compile(r'\b(door|gate|arm|track|plate|leveler|lift|dock|wing|ramp|rail|runway|stacks|shelving|elevator|wall|seating|jack|stand)\b',re.I)
P['H_place']=[p for p in P['H'] if p[1]!='ALLOW TO COOL BEFORE SERVICE']
P['E_lite']=[('WARNING','ELECTRICAL SHOCK HAZARD'),('CAUTION','DISCONNECT POWER BEFORE SERVICE'),('WARNING','KEEP COVERS IN PLACE')]
S['E_lite']=['LOCK OUT BEFORE SERVICING','AUTHORIZED PERSONNEL ONLY','TRAINED PERSONNEL ONLY','REPORT DAMAGE AT ONCE','KEEP DRY','DO NOT BLOCK ACCESS','KEEP AREA CLEAR','INSPECT BEFORE EACH USE']
P['V_mach']=[('WARNING','MOVING EQUIPMENT'),('WARNING','PEDESTRIANS STAY CLEAR'),('WARNING','BLIND SPOTS'),('CAUTION','STAND CLEAR WHEN BACKING')]
S['V_mach']=['TRAINED OPERATORS ONLY','NO RIDERS','KEEP AREA CLEAR','USE SPOTTER WHEN BACKING','SET BRAKE AND CHOCK WHEELS','MAKE EYE CONTACT WITH OPERATOR','HIGH VISIBILITY VEST REQUIRED','INSPECT BEFORE EACH USE','SHUT OFF WHEN NOT IN USE','REPORT DAMAGE BEFORE USE']
P['A_open']=[('NOTICE','AUTHORIZED PERSONNEL ONLY'),('CAUTION','PPE REQUIRED BEYOND THIS POINT'),('NOTICE','KEEP AREA CLEAN'),('NOTICE','NO FOOD OR DRINK')]
P['S_out']=[('CAUTION','SLIPPERY WHEN WET'),('WARNING','SLIP HAZARD'),('CAUTION','WATCH YOUR STEP')]
S['S_out']=['SLIP RESISTANT SHOES REQUIRED','WALK DO NOT RUN','USE HANDRAIL','KEEP AREA CLEAR','AUTHORIZED PERSONNEL ONLY','REPORT UNSAFE CONDITIONS','STAY BACK FROM EDGE','NO ENTRY ALONE']
S['R_place']=['KEEP CLEAR OF MOVING PARTS','AUTHORIZED PERSONNEL ONLY','NO LOOSE CLOTHING OR JEWELRY','HEARING PROTECTION REQUIRED','EYE PROTECTION REQUIRED','LOCK OUT BEFORE SERVICING','KEEP GUARDS IN PLACE','TRAINED PERSONNEL ONLY','KEEP AREA CLEAR','REPORT DAMAGE AT ONCE']
S['P_place']=['STAND CLEAR WHILE OPERATING','KEEP AREA CLEAR','AUTHORIZED OPERATORS ONLY','TRAINED PERSONNEL ONLY','REPORT DAMAGE BEFORE USE','LOCK OUT BEFORE SERVICING','KNOW THE EMERGENCY STOP','DO NOT BYPASS SAFETY DEVICES','INSPECT BEFORE EACH USE','SAFETY SHOES REQUIRED']
S['C_place']=['CUT RESISTANT GLOVES REQUIRED','EYE PROTECTION REQUIRED','AUTHORIZED PERSONNEL ONLY','TRAINED PERSONNEL ONLY','KEEP AREA CLEAR','LOCK OUT BEFORE SERVICING','KEEP GUARDS IN PLACE','REPORT DAMAGE AT ONCE']
S['H_place']=['HEAT RESISTANT GLOVES REQUIRED','FACE SHIELD REQUIRED','KEEP COMBUSTIBLES AWAY','LONG SLEEVES REQUIRED','AUTHORIZED PERSONNEL ONLY','KEEP AREA CLEAR','EYE PROTECTION REQUIRED','TRAINED PERSONNEL ONLY','REPORT DAMAGE AT ONCE','SAFETY SHOES REQUIRED']
S['B_place']=['KEEP GUARDS IN PLACE','NO LOOSE CLOTHING OR JEWELRY','TIE BACK LONG HAIR','KNOW THE PULL CORD','AUTHORIZED PERSONNEL ONLY','LOCK OUT BEFORE SERVICING','KEEP AREA CLEAR','TRAINED PERSONNEL ONLY','REPORT DAMAGE AT ONCE','EYE PROTECTION REQUIRED']
S['L']=[x if x!='POST LOAD RATING' else 'KEEP CLEAR WHEN LOADING' for x in S['L']]
LIGHT=set("""Self Storage|Car Rental Lots|Parking Garages|Campgrounds|Hotels|Grocery Stores|Hardware Stores|Churches|Apartments|Fairgrounds|Cemeteries|Funeral Homes|Libraries|Post Offices|Movie Theaters|Museums|Schools|Hospitals|Feed Stores|Golf Courses|Car Auctions|Police Stations|Courthouses|Jails|Fire Stations|Marinas|Ski Resorts|Ice Rinks|Zoos|Amusement Parks|Water Parks|Stadiums|Theaters|Restaurants|Office Buildings|Fitness Centers|Bowling Centers|Veterinary Hospitals|Horse Farms|Car Washes|Quick Lube Shops|Aquariums|Data Centers|Dental Labs|Optical Labs|Jewelry Shops|Pottery Studios|Glass Studios|Makerspaces""".split('|'))
CHUTE=re.compile(r'\b(chute|slide)\b',re.I)
P['T_chute']=[('DANGER','DO NOT ENTER CHUTE'),('WARNING','FALLING OBJECT HAZARD'),('WARNING','KEEP HANDS AND FEET OUT'),('CAUTION','CLEAR JAMS FROM OUTSIDE ONLY')]
S['T_chute']=['LOCK OUT BEFORE CLEARING JAMS','AUTHORIZED PERSONNEL ONLY','KEEP AREA BELOW CLEAR','TRAINED PERSONNEL ONLY','DO NOT CLIMB','REPORT DAMAGE AT ONCE','HARD HAT REQUIRED','STAND CLEAR OF DISCHARGE']
P['V_pub']=[('CAUTION','WATCH FOR TRAFFIC'),('CAUTION','SPEED LIMIT 5 MPH'),('CAUTION','WATCH FOR PEDESTRIANS'),('NOTICE','KEEP LANE CLEAR'),('NOTICE','NO PARKING')]
S['V_pub']=['YIELD TO PEDESTRIANS','STOP AND LOOK BOTH WAYS','AUTHORIZED VEHICLES ONLY','DO NOT BLOCK','NO IDLING','ONE VEHICLE AT A TIME','HEADLIGHTS ON','NO STOPPING','FIRE LANE ACCESS','STAFF VEHICLES ONLY']
S['H_place']=['HEAT RESISTANT GLOVES REQUIRED','FACE SHIELD REQUIRED','KEEP COMBUSTIBLES AWAY','LONG SLEEVES REQUIRED','AUTHORIZED PERSONNEL ONLY','KEEP AREA CLEAR','EYE PROTECTION REQUIRED','TRAINED PERSONNEL ONLY','REPORT DAMAGE AT ONCE','SAFETY SHOES REQUIRED','DO NOT LEAVE UNATTENDED']
S['H']=S['H_place']+['LOCK OUT BEFORE SERVICING','STAND CLEAR WHEN OPENING','SHUT OFF WHEN NOT IN USE','AUTHORIZED OPERATORS ONLY','INSPECT BEFORE EACH USE']
EYE,HEAR,SHOES,GLV='EYE PROTECTION','HEARING PROTECTION','SAFETY SHOES','GLOVES'
PPEK={'R':[EYE,HEAR,SHOES],'P':[EYE,HEAR,SHOES,GLV],'C':[EYE,'CUT RESISTANT GLOVES',SHOES,HEAR],'H':['HEAT RESISTANT GLOVES',EYE,'FACE SHIELD','LONG SLEEVES',SHOES],'E':[EYE,'INSULATED GLOVES','ARC RATED CLOTHING',SHOES],'E_lite':[EYE,SHOES],'L':['HARD HAT',SHOES,GLV,EYE],'V':['HIGH VISIBILITY VEST',SHOES,'HARD HAT'],'V_mach':['HIGH VISIBILITY VEST',SHOES,HEAR,EYE],'V_pub':[],'T':['HARD HAT',SHOES,EYE,GLV],'T_chute':['HARD HAT',SHOES,GLV],'F':['FALL PROTECTION','HARD HAT',SHOES],'B':[EYE,HEAR,SHOES],'X':[EYE,'FACE SHIELD',HEAR,SHOES,GLV],'A':[EYE,GLV,SHOES,HEAR],'A_open':[EYE,GLV,SHOES,HEAR],'S':['SLIP RESISTANT SHOES',EYE,GLV],'S_out':['SLIP RESISTANT SHOES',EYE]}
PPEK['H_place']=PPEK['H']
PPEW=re.compile(r'(PROTECTION|SHOES|HARD HAT|GLOVES|VEST|FACE SHIELD|LONG SLEEVES|HARNESS|PPE|BOOTS)')
def resolve(sector,noun,cls):
    """noun + class letters -> list of (primary_key, secondary_key)"""
    cls=RECLS.get(noun,cls); last=noun.lower().split()[-1]; place=last in PLACE_LAST; out=[]
    for c in cls:
        if c=='T':
            if CHUTE.search(noun): out.append(('T_chute','T_chute'))
            elif T_OK.search(noun): out.append(('T','T'))
        elif c=='E':
            out.append(('E','E') if E_FULL.search(noun) else ('E_lite','E_lite'))
        elif c=='V':
            if sector in LIGHT: out.append(('V_pub','V_pub'))
            else: out.append(('V','V') if V_PLACE.search(noun) else ('V_mach','V_mach'))
        elif c=='A':
            out.append(('A','A') if ROOMY.search(noun) else ('A_open','A'))
        elif c=='S':
            out.append(('S_out','S_out') if S_OUT.search(noun) else ('S','S'))
        elif c=='P':
            out.append(('P','P_place') if (place or PDOOR.search(noun) or sector in LIGHT) else ('P','P'))
        elif c=='H':
            out.append(('H_place','H_place') if (place or last in HPL) else ('H','H'))
        elif c in 'RCB':
            out.append((c,c+'_place') if (place or sector in LIGHT) else (c,c))
        else: out.append((c,c))
    if not out: out=[('A_open','A')]
    return out
HPL={'bench','table','rack','cart','wand','stand','station','pot','warmer','port','peephole','pipe','run','tarp','lay','iron','mat','stove','range','heater','island','line','bank'}
STOPW={'REQUIRED','ONLY','BEFORE','THE','AT','OF','DO','NOT','KEEP','WHEN','AREA','TO','AND','IN','ALL','NO','ONE'}
def signs_for(sector,noun,cls,cap):
    N=noun.upper(); out=[]; seen=set(); light=sector in LIGHT
    def add(h,l1,l2,l3):
        k=(h,l1,l2,l3)
        if l2==l3 or k in seen or (h,l1,l3,l2) in seen: return
        if 'AUTHORIZED' in l2 and 'AUTHORIZED' in l3: return
        if l2.split()[:2]==l3.split()[:2]: return
        if len((set(l2.split())-STOPW)&(set(l3.split())-STOPW))>=2: return
        seen.add(k); out.append(k)
    pairs=resolve(sector,noun,cls)
    prim=[]; secs={}
    for pk,sk in pairs:
        prim+=[(pk,sk,h,t) for (h,t) in P[pk] if not (light and t=='NOISE HAZARD')]
        secs[sk]=[x for x in S[sk] if not (light and PPEW.search(x))]
    maxs=max(len(v) for v in secs.values())
    area=N if N.endswith((' AREA',' ROOM',' BAY',' ZONE',' STATION',' LANE',' AISLE',' DECK',' YARD',' BOOTH',' ROW',' PAD',' DOCK',' LAB',' SHOP',' HALL',' FLOOR',' SHED',' BARN',' LOT',' CORNER',' HOUSE')) else N+' AREA'
    pool=[]
    if not light:
        for pk,sk in pairs:
            for x in PPEK[pk]:
                if x not in pool: pool.append(x)
    ppe_pairs=[(a+' REQUIRED',b2+' REQUIRED') for a,b2 in itertools.combinations(pool,2) if a.split()[-1]!=b2.split()[-1]][:12]
    pi=0; ni=0
    shopish=any(pk[0] in 'RPCHBXAE' for pk,sk in pairs)
    nots=[x for x in NOT if shopish or x[1]!='RETURN TOOLS AFTER USE']
    for r in range(maxs):
        for (pk,sk,h,t) in prim:
            sec=secs[sk]
            if r<len(sec): add(h,N,t,sec[(r+P[pk].index((h,t)))%len(sec)])
        if pi<len(ppe_pairs): a,b2=ppe_pairs[pi]; pi+=1; add('SAFETY FIRST',area,a,b2)
        if r%3==1 and ni<len(nots): a,b2=nots[ni]; ni+=1; add('NOTICE',N,a,b2)
        if len(out)>=cap: break
    while len(out)<cap and pi<len(ppe_pairs):
        a,b2=ppe_pairs[pi]; pi+=1; add('SAFETY FIRST',area,a,b2)
    while len(out)<cap and ni<len(nots):
        a,b2=nots[ni]; ni+=1; add('NOTICE',N,a,b2)
    return out[:cap]
def build(cap=84):
    rows=[]
    for sector,noun,cls in FRESH:
        if noun in DROPN: continue
        sector={'Rocket Test Sites':'Aerospace Test Sites'}.get(sector,sector)
        for (h,l1,l2,l3) in signs_for(sector,noun,cls,cap):
            rows.append(dict(sector=sector,noun=noun,cls=cls,h=h,l1=l1,l2=l2,l3=l3))
    for i,r in enumerate(rows): r['sku']='CGAP-A%06d-812'%(i+1)
    return rows
SUF=', 8x12 Heavy-Gauge Rust-Resistant Aluminum Sign by CGAP Safety'
def title(r):
    nounT=r['noun']+(' Area' if r['l1']!=r['noun'].upper() else '')
    t=f"{r['h']} {nounT} Sign, {tc(r['l2'])}, {tc(r['l3'])}, for {r['sector']}"+SUF
    if len(t)>200: t=f"{r['h']} {nounT} Sign, {tc(r['l2'])}, {tc(r['l3'])}, for {r['sector']}, 8x12 Heavy-Gauge Aluminum Sign by CGAP Safety"
    return t
if __name__=='__main__':
    rows=build()
    print(len(FRESH),'nouns',len(rows),'signs')
    c=collections.Counter(r['h'] for r in rows); print(c)
    per=collections.Counter(r['noun'] for r in rows); print('per noun min/max',min(per.values()),max(per.values()))
    T=[title(r) for r in rows]; print('title max',max(map(len,T)), sum(len(t)>200 for t in T)); print(max(T,key=len))
    faces=collections.Counter((r['h'],r['l1'],r['l2'],r['l3']) for r in rows); print('dup faces',sum(v>1 for v in faces.values()))
    print('title dups',len(T)-len(set(T)))
    maxline=max((max(len(r['l1']),len(r['l2']),len(r['l3'])),r['l1'],r['l2'],r['l3']) for r in rows); print(maxline)
    import random; random.seed(5)
    for r in random.sample(rows,14): print(title(r)[:150])
    json.dump(rows,open('signs.json','w'))

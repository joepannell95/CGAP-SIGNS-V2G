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
PPE=['EYE PROTECTION REQUIRED','HEARING PROTECTION REQUIRED','SAFETY SHOES REQUIRED','HARD HAT REQUIRED','GLOVES REQUIRED','HIGH VISIBILITY VEST REQUIRED']
NOT=[('AUTHORIZED PERSONNEL ONLY','TRAINED OPERATORS ONLY'),('REPORT ALL INJURIES','REPORT UNSAFE CONDITIONS'),('KEEP AREA CLEAN','RETURN TOOLS AFTER USE'),('AUTHORIZED PERSONNEL ONLY','VISITORS MUST BE ESCORTED')]
def tc(s):
    small={'and','or','of','the','to','at','in','on','a','an','for'}
    w=s.lower().split(' ')
    out=[x.upper() if x in ('ppe','mph','hv','dc','ac','uv','lp','cng','cnc','iqf','htst','cip','rap','ddgs','lact','bop','tbm','rtg','scba','ndt','pdu','ups','crah','chp','rv','ev','mri','rf','occ','is','k9','3d','o') else (x if (i>0 and x in small) else x.capitalize()) for i,x in enumerate(w)]
    return ' '.join(out)
def signs_for(sector,noun,cls,cap):
    N=noun.upper(); out=[]; seen=set()
    def add(h,l1,l2,l3):
        k=(h,l1,l2,l3)
        if l2==l3 or k in seen or (h,l1,l3,l2) in seen: return
        if 'AUTHORIZED' in l2 and 'AUTHORIZED' in l3: return
        if l2.split()[:2]==l3.split()[:2]: return
        seen.add(k); out.append(k)
    prim=[]; 
    for c in cls: prim+= [(c,)+p for p in P[c]]
    # round robin: rank r, each primary gets its r-th secondary
    maxs=max(len(S[c]) for c in cls)
    area=N if N.endswith((' AREA',' ROOM',' BAY',' ZONE',' STATION',' LANE',' AISLE',' DECK',' YARD',' BOOTH')) else N+' AREA'
    ppe_pairs=list(itertools.combinations(PPE,2)); pi=0; ni=0
    for r in range(maxs):
        for (c,h,t) in prim:
            sec=S[c]
            if r<len(sec): add(h,N,t,sec[(r+P[c].index((h,t)))%len(sec)])
        # after each round add one PPE pair and occasionally a notice pair
        if pi<len(ppe_pairs): a,b=ppe_pairs[pi]; pi+=1; add('SAFETY FIRST',area,a,b)
        if r%3==1 and ni<len(NOT): a,b=NOT[ni]; ni+=1; add('NOTICE',N,a,b)
        if len(out)>=cap: break
    return out[:cap]
def build(cap=70):
    rows=[]
    for sector,noun,cls in FRESH:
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

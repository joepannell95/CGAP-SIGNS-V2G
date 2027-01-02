"""Corrected wording for the signs that were taken down. DRAFT. place / danger / two instructions that answer that danger.
Every line must fit the place, no two signs in the catalog may carry the same words."""
import json,collections,itertools,random,re,sys
sys.path.insert(0,'.'); import rules,fit
from fitrun_groups import groups
R=json.load(open('R.json')); F=json.load(open('flagged.json')); X=[x[0] for x in json.load(open('fit_flagged.json'))]
grp,L=groups(R)
ROT={'ROTATING PARTS','ENTANGLEMENT HAZARD'}
# instruction families, strongest first. (family, line)
V={
'caught':[('lock','LOCK OUT BEFORE SERVICING'),('hands','KEEP HANDS CLEAR'),('guard','KEEP GUARDS IN PLACE'),('hands','DO NOT REACH IN WHILE RUNNING'),('lock','LOCK OUT BEFORE CLEARING JAMS'),('guard','DO NOT OPERATE WITHOUT GUARDS'),('hands','KEEP HANDS AND FEET CLEAR'),('clear','STAND CLEAR WHILE OPERATING'),('guard','DO NOT BYPASS SAFETY DEVICES'),('who','TRAINED OPERATORS ONLY'),('who','AUTHORIZED OPERATORS ONLY')],
'rot':[('cloth','NO LOOSE CLOTHING OR JEWELRY'),('cloth','TIE BACK LONG HAIR')],
'starts':[('lock','LOCK OUT BEFORE SERVICING'),('hands','KEEP HANDS CLEAR'),('guard','KEEP GUARDS IN PLACE'),('clear','STAND CLEAR'),('hands','DO NOT REACH IN WHILE RUNNING'),('lock','LOCK OUT BEFORE CLEARING JAMS'),('guard','DO NOT BYPASS SAFETY DEVICES'),('hands','KEEP HANDS AND FEET CLEAR'),('who','AUTHORIZED OPERATORS ONLY'),('who','TRAINED OPERATORS ONLY')],
'energy':[('lock','LOCK OUT BEFORE SERVICING'),('hands','KEEP HANDS CLEAR'),('clear','STAND CLEAR WHILE OPERATING'),('lock','DISCONNECT POWER BEFORE SERVICE'),('guard','DO NOT BYPASS SAFETY DEVICES'),('hands','KEEP HANDS AND FEET CLEAR'),('who','TRAINED PERSONNEL ONLY'),('who','AUTHORIZED PERSONNEL ONLY')],
'blade':[('hands','KEEP HANDS CLEAR OF BLADE'),('guard','KEEP GUARDS IN PLACE'),('lock','LOCK OUT BEFORE SERVICING'),('guard','DO NOT OPERATE WITHOUT GUARDS'),('hands','DO NOT REACH IN WHILE RUNNING'),('lock','LOCK OUT BEFORE CLEARING JAMS'),('who','TRAINED OPERATORS ONLY'),('who','AUTHORIZED OPERATORS ONLY')],
'fly':[('eye','EYE PROTECTION REQUIRED'),('guard','KEEP GUARDS IN PLACE'),('clear','STAND CLEAR WHILE OPERATING'),('eye','WEAR FACE SHIELD'),('eye','WEAR SAFETY GLASSES'),('guard','DO NOT OPERATE WITHOUT GUARDS'),('who','AUTHORIZED OPERATORS ONLY'),('who','TRAINED OPERATORS ONLY')],
'noise':[('ear','HEARING PROTECTION REQUIRED'),('ear','WEAR HEARING PROTECTION')],
'noise2':[('who','AUTHORIZED PERSONNEL ONLY'),('who','AUTHORIZED OPERATORS ONLY'),('who','TRAINED OPERATORS ONLY'),('door','WHILE MACHINE IS RUNNING')],
'hot':[('touch','DO NOT TOUCH'),('cool','ALLOW TO COOL BEFORE SERVICE'),('glove','HEAT RESISTANT GLOVES REQUIRED'),('fire','KEEP COMBUSTIBLES AWAY'),('who','AUTHORIZED PERSONNEL ONLY'),('who','TRAINED OPERATORS ONLY')],
'elec':[('lock','LOCK OUT BEFORE SERVICING'),('who','QUALIFIED ELECTRICAL WORKERS ONLY'),('cover','KEEP COVERS IN PLACE'),('lock','DISCONNECT POWER BEFORE SERVICE'),('who','AUTHORIZED PERSONNEL ONLY')],
'press':[('relief','RELIEVE PRESSURE BEFORE SERVICE'),('tight','DO NOT TIGHTEN UNDER PRESSURE'),('eye','EYE PROTECTION REQUIRED'),('lock','LOCK OUT BEFORE SERVICING'),('eye','WEAR SAFETY GLASSES'),('hose','CHECK HOSES AND FITTINGS'),('who','TRAINED PERSONNEL ONLY'),('who','AUTHORIZED PERSONNEL ONLY')],
'fallobj':[('under','STAY OUT FROM UNDER'),('clear','STAND CLEAR OF LOAD'),('hat','HARD HAT REQUIRED'),('load','SECURE LOAD BEFORE MOVING'),('below','KEEP AREA BELOW CLEAR'),('who','AUTHORIZED PERSONNEL ONLY'),('who','TRAINED OPERATORS ONLY')],
'fall':[('edge','STAY BACK FROM EDGE'),('harn','FALL PROTECTION REQUIRED'),('open','KEEP CLEAR OF OPENING'),('harn','HARNESS REQUIRED'),('who','AUTHORIZED PERSONNEL ONLY')],
'space':[('permit','PERMIT REQUIRED TO ENTER'),('air','TEST ATMOSPHERE BEFORE ENTRY'),('att','ATTENDANT REQUIRED'),('air','VENTILATE BEFORE ENTRY'),('lock','LOCK OUT BEFORE ENTRY'),('att','NO ENTRY ALONE'),('who','AUTHORIZED ENTRANTS ONLY')],
'traffic':[('ped','PEDESTRIANS STAY CLEAR'),('vest','HIGH VISIBILITY VEST REQUIRED'),('look','LOOK BOTH WAYS'),('spot','USE SPOTTER WHEN BACKING'),('ped','STAY IN MARKED WALKWAY'),('who','AUTHORIZED PERSONNEL ONLY')],
'slip':[('walk','WALK DO NOT RUN'),('shoe','SLIP RESISTANT SHOES REQUIRED'),('spill','CLEAN SPILLS IMMEDIATELY'),('step','WATCH YOUR STEP')],
}
LOWMIN={'starts':1,'energy':1,'caught':1,'blade':1,'fly':1,'press':1,'elec':2,'fallobj':1,'fall':1,'space':2,'noise':0,'hot':0,'traffic':0,'slip':0}
LEV=['CAUTION','WARNING','DANGER']
TOP={'noise':1,'slip':1,'traffic':1,'hot':2}  # highest signal word
TOPX={'SHARP EDGES':1,'PINCH POINT':1,'PINCH POINTS':1}
AUTO_BAD=fit.STATIC|fit.NOELEC
NOMACH=re.compile(r'\b(RACK|RACKS|SHELF|SHELVES|SHELVING|CABINET|STORAGE|LADDER|CART|DOLLY|STACK|PILE|STAND|TRESTLE|TABLE RACK)$')
HEAVY=re.compile(r'SAW|PRESS|SHEAR|PUNCH|BRAKE$|CUTTER|SLICER|SLITTER|GUILLOTINE|CHIPPER|SHREDDER|CRUSHER|GRANULATOR|BALER|COMPACTOR|MIXER|MILL|ROLL|CONVEYOR|PALLETIZER|STACKER|LIFT|HOIST|CRANE|HAMMER|IRONWORKER|NOTCHER|AUGER|GRINDER|PLANER|JOINTER|SHAPER|MOULDER|ROUTER|LATHE|EXTRUDER|MOLDER|MOLDING|BENDER|LEVELER|ROBOT|EDGER|HEAD RIG|CANTER|DEBARKER|PULPER|WINDER|CALENDER|TRIMMER|LOADER|SPLITTER|FORKLIFT|TRUCK|TUMBLER|THERMOFORMER|FORMER|PUNCH|DIE|LAMINATOR|CORRUGATOR|FOLDER|STAMPING|FORGING|SWAGING|TENONER|VENEER|CAPPER|FILLER|BOTTLING|CANNING')
LOUD=re.compile(r'SAW|GRINDER|SANDER|MILL|CHIPPER|SHREDDER|CRUSHER|GRANULATOR|PRESS|PUNCH|HAMMER|COMPRESSOR|GENERATOR|BLAST|PLANER|JOINTER|SHAPER|MOULDER|ROUTER|LATHE|DEBARKER|HEAD RIG|EDGER|CANTER|TRIMMER|SHEAR|IRONWORKER|NAILING|BALER|COMPACTOR|SPLITTER|COMPACTOR|JACKING|PLANT|TUMBLER|BOTTLING|CANNING|CONCRETE SAW|TILE SAW|BLOWER|DUST COLLECTOR|CENTRIFUGE|PELLET|DRILL|TENONER|VENEER|CUTTER$|PALLET DISMANTLER|PULPER|CORRUGATOR|STAMPING|FORGING|SWAGING|DEBURRING|THREADER|WASHER|EXTRUDER|FOLDER|MACHINING|BORING|VACUUM PUMP|PRESSURE WASHER|WATERJET|PLASMA|SPLICING TRAILER|TROWEL|STUMP|LOADER|STAPLER|STITCHER|LOOM|SEWING|MIXER')
QUIET=re.compile(r'TANK|PLATING|COATER|COATING|INSPECTION|VAT$|EDM|DUCT$|STAND$|DYER|COOLER|FREEZER BARREL|PURIFIER|THICKENER|WAXING|APPLICATOR|INCUBATOR|SPLICE TABLE|CANE TABLE|GRAVITY TABLE|AMALGAMATOR|FRAME|FIXTURE|VISE|SHEAVE|UNWIND|WRAPPER|COMPOSER|FILLER|CAPPER|LABEL|DISTRIBUTOR|ASPIRATOR DUCT|CHARGING|STIRR')
AUTOM=re.compile(r'CONVEYOR|LINE|CNC|ROBOT|COMPRESSOR|PUMP|PALLETIZER|WRAPPER|MACHINING|PLANT|ELEVATOR|LIFT|LEVELER|DOOR|ICE MACHINE|WASHER|DRYER|MOLD|BALER|COMPACTOR|FILLER|CAPPER|LABELER|SEALER|CENTRIFUGE|DUST COLLECTOR|GENERATOR|AUTOCLAVE|OVEN|EXTRUDER|ROLL FORMER|PRESS|PUNCH|FEEDER|PELLET|MIXER|CRUSHER|SHREDDER|GRANULATOR|TUMBLER|CORRUGATOR|WINDER|SLITTER|LAMINATOR|PRINTER|LASER|PLASMA|WATERJET|STAMPING|CHARGER|AUGER|CARRIAGE|HEAD RIG|DEBARKER|EDGER|TRIMMER|COATER|PULPER|FOLDER|STITCHER|LOOM|EMBROIDERY|IRONER|STRAPPING|CUTTER$|EDGE|TENONER|MOULDER|THERMOFORMER|FORMER|FURNACE|KILN|RESTRAINT|CONVEYER|SWISS|SCREW MACHINE|BROACHING|GEAR')
LOCKG={'LOCK OUT BEFORE SERVICING','LOCK OUT BEFORE CLEARING JAMS','DISCONNECT POWER BEFORE SERVICE','KEEP GUARDS IN PLACE','DO NOT OPERATE WITHOUT GUARDS','DO NOT BYPASS SAFETY DEVICES','DO NOT REACH IN WHILE RUNNING','STAND CLEAR WHILE OPERATING'}
def fits(p,x):
    g=grp[p]
    if NOMACH.search(p) and (x in LOCKG or rules.HAZ.get(x) in('starts',)): return False
    k_=rules.HAZ.get(x)
    if k_=='noise' and (not LOUD.search(p) if g=='mach' else bool(QUIET.search(p))): return False
    if g=='mach':
        if fit.mach(p,x): return False
        if k_=='starts' and not AUTOM.search(p): return False
        if x in('AMPUTATION HAZARD','CRUSH HAZARD','MOVING PARTS CAN CRUSH','MOVING PARTS CAN CRUSH AND CUT') and not HEAVY.search(p): return False
        if x in('KEEP GUARDS IN PLACE','DO NOT OPERATE WITHOUT GUARDS') and p in fit.STATIC: return False
        if rules.HAZ.get(x)=='starts' and p in AUTO_BAD: return False
        if rules.HAZ.get(x) in('caught','energy') and p in fit.STATIC: return False
        if x in('NO LOOSE CLOTHING OR JEWELRY','TIE BACK LONG HAIR') and p in fit.NOROT: return False
        if x in('LOCK OUT BEFORE SERVICING','LOCK OUT BEFORE CLEARING JAMS','DISCONNECT POWER BEFORE SERVICE') and p in fit.NOELEC: return False
        if rules.HAZ.get(x)=='blade' and not re.search(r'SAW|SLICER|CUTTER|SHEAR|JOINTER|PLANER|SHAPER|MOULDER|ROUTER|CHIPPER|SHREDDER|GRINDER|MILL|VEGETABLE|FOOD PROCESSOR|EDGER|HEAD RIG|CANTER|VENEER|SLITTER|GUILLOTINE|TRIMMER|BAND|CHOP|DIE|PUNCH|IRONWORKER|NOTCHER|LATHE|PANEL|GLASS|TENONER|STRIPPER|CONDUIT|BROACH|HOB|KEY',p): return False
    elif fit.place(p,x,g): return False
    return True
exist={(r[0],r[1],frozenset(t for t in r[2:] if t)) for r in R.values()}
DO=lambda s:None
phaz={p:[x for x in l if x in rules.HAZ] for p,l in L.items()}
def options(p,h):
    k=rules.HAZ[h]
    if k=='noise': a=[x for x in V['noise']]; b=V['noise2']; prs=[(i,j) for i in a for j in b if j[0]!='door' or grp[p]=='mach']
    else:
        v=[x for x in (V['rot'] if h in ROT else [])+V[k] if x[1]!=h and fits(p,x[1])]
        prs=[(i,j) for i,j in itertools.combinations(v,2) if i[0]!=j[0]]
        prs=[(i,j) for i,j in prs if not(i[0]=='who' and j[0]=='who')]
    return [(i[1],j[1]) for i,j in prs]
def run():
    used=set(exist); out={}; fail=collections.Counter(); failp=collections.Counter(); S=sorted(set(F)|set(X)); rnd=random.Random(7)
    by=collections.defaultdict(list)
    for s in S: by[R[s][1]].append(s)
    for p,ss in by.items():
        allh=[h for h in phaz[p] if fits(p,h)]
        opts={h:options(p,h) for h in allh}
        for s in ss:
            hd,_,l2,l3=R[s]; own=[x for x in (l2,l3) if x in opts]; cand=own+[h for h in allh if h not in own]
            own_ins=[x for x in (l2,l3) if x not in rules.HAZ]
            done=None
            for h in cand:
                lo=LOWMIN[rules.HAZ[h]]; lv=LEV.index(hd) if hd in LEV else 1
                hi=max(lo,TOPX.get(h,TOP.get(rules.HAZ[h],2))); st=min(max(lv,lo),hi)
                levels=[LEV[st]]+[LEV[q] for q in range(lo,hi+1) if q!=st]
                o=opts[h]; o=sorted(o,key=lambda q:0 if (q[0] in own_ins or q[1] in own_ins) else 1)
                for H2 in levels:
                    for a,b in o:
                        key=(H2,p,frozenset((h,a,b)))
                        if key not in used: done=(H2,p,h,a,b); used.add(key); break
                    if done: break
                if done: break
            if done: out[s]=done
            else: fail[grp[p] or 'A wave or other']+=1; failp[p]+=1
    return out,fail,failp
if __name__=='__main__':
    out,fail,failp=run(); FS=set(F)
    print('fixed',len(out),'of',len(set(F)|set(X)),'| first group',sum(s in FS for s in out),'of',len(FS)); print('no sensible new wording left',sum(fail.values()),fail); print(failp.most_common(25))
    print(collections.Counter(v[0] for v in out.values())); keep=sum(1 for s,v in out.items() if v[2] in R[s][2:]); print('kept own danger line',keep)
    json.dump(out,open('fixed.json','w'),separators=(',',':'))
    rnd=random.Random(11)
    for s in rnd.sample(sorted(out),28): print(s,' / '.join(x for x in R[s] if x),' -> ',' / '.join(out[s]))

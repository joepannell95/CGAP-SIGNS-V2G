import re, json
REN={'O And M Building':'Operations Building','Drug Room Scale':None,'Fuel Cell Entry':'Fuel Tank Entry','Run Test Cell':'Run Test Booth','Sliding Cell Door':'Sliding Detention Door','Battery Changeout Bay':None,'Battery Room Entry':None,'Battery Swap Aisle':None,'Battery Tester Cart':None,'Battery String':None,'Cabinet Battery Tray':None,'Battery Charger Bench':None,'Battery Shop':None,'Arms Room Cage':None,'Ammunition Holding Area':None,'Armory Door':None,'Range Target Track':None,'Prep Gun Station':None,'Snow Gun Hydrant':'Snowmaking Hydrant','Gun Barrel Tank':None,'Propane Exchange Cage':None,'Propane Cage':None,'Propane Fill Station':None,'Laser Cutter Bay':None,'Laser Screed':'Screed Machine','Lead Abatement Zone':None,'Lead Reclaim Area':None,'Cremains Processor':None,'Kill Tank':None,'Body Lift':'Mortuary Lift','Stunner Cabinet':None,'Knocking Box':None,'Ozonation Room':None,'Ozone Contact Tower':None,'Playground Border':None,'Slitter Knives':'Slitter Blades','Straight Knife Cutter':'Straight Blade Cutter','Band Knife':'Band Blade Cutter','Three Knife Trimmer':'Three Blade Trimmer','Knife Station':'Board Cutoff Station','Mortality Composter':None,'Embalming Table':None,'Morgue Cooler':None,'Party Room Door':None}
DROPSEC={'Battery Plants','Fireworks Plants','Shooting Sports Clubs'}
SECREN={'O And M Building':'Operations Building','Elevators And Grain Bins':'Grain Bin Sites','Airports General Aviation':'General Aviation Airports','Dams And Levees':'Dams and Levees','Space And Rocket Sites':'Rocket Test Sites'}
BAN=re.compile(r'\b(cell|battery|batteries|gun|ammo|firearm|vape|tobacco|drug|narcotic|pesticide|fog|fogging|fumigant|formaldehyde|diesel|propane|gallon|cannabis|hemp|cbd|extraction|cultivation|ozone|carabiner|vaccine|knife|knives|laser|kid|kids|child|children|toy|baby|santa|holiday|party|weapon|explosive|magazine)\b',re.I)
def load(path='nouns.txt'):
    out=[];seen=set()
    for ln in open(path):
        ln=ln.strip()
        if not ln or ln.startswith('#'): continue
        sec,rest=ln.split('|',1)
        if sec in DROPSEC: continue
        sec=SECREN.get(sec,sec)
        for it in rest.split(';'):
            it=it.strip()
            if not it: continue
            noun,cls=it.rsplit(':',1)
            noun=noun.strip()
            if noun in REN:
                if REN[noun] is None: continue
                noun=REN[noun]
            if BAN.search(noun): print('BAN',noun); continue
            k=noun.lower()
            if k in seen: continue
            seen.add(k); out.append((sec,noun,cls.strip()))
    return out
if __name__=='__main__':
    L=load(); print(len(L),'nouns',len(set(s for s,_,_ in L)),'sectors')
    import collections
    print(collections.Counter(''.join(sorted(c)) for _,_,c in L).most_common(12))
    bad=[c for _,_,c in L if not re.fullmatch(r'[RPCHELVTFBXAS]+',c)]; print('badcls',bad[:5])
    print(max(L,key=lambda x:len(x[1])))
    json.dump([n for _,n,_ in L],open('cand.json','w'))

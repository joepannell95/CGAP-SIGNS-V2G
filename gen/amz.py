"""Amazon packs for the 63 best sellers that had none (Jan 1 2027). Parent CGAP-PK-<ASIN>, children <ASIN>-2PK/5PK/10PK/50PK/100PK.
Names follow the wording on the sign, no banned words."""
import json, re, math, warnings, sys
warnings.filterwarnings('ignore')
import openpyxl
OUT = '/home/claude/a27/feeds/Packs_Best_Sellers_63_Amazon.xlsm'
RAW = 'https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/packs/'
AMZ = 'https://m.media-amazon.com/images/I/'
# sku: (asin, main image, specs image or None = use ours on GitHub, price, name)
S = {}
def a(sku, asin, main, spec, name, price=29.99): S[sku] = (asin, main, spec, price, name)
a('CGAP-DANGER-SWITCHGEAR-ARCFLASH-8x12-AL','B0GDX9SML8','71mS1gyoGbL','71CeTzJbakL','DANGER Switchgear Room Arc Flash and Shock Hazard',25.99)
a('CGAP-V014209-812','B0HRT7MC93','61053lL-b2L','61Jz3ds9MmL','NOTICE Deliveries Accepted Mon-Fri 7 AM to 3 PM')
a('CGAP-X38120-812','B0HRRH2MJ8','511KjTPNUKL','51bkJRl6bLL','NOTICE Mold Storage Authorized Personnel Only')
a('CGAP-Y116857-812','B0HTS7TBJG','61NEltQcjWL',None,'NOTICE Eyewash Station Keep Clear 3 Feet')
a('CGAP-X02120-812','B0HRJGJ17Q','617cPNL-2tL','51iCVJ+gNFL','RESTRICTED AREA Boiler Room Maintenance Staff Only')
a('CGAP-V015003-812','B0HRT6KVSD','61YyxQm4KwL','510SROhUcqL','NOTICE Waste Oil 250 Gal Capacity')
a('CGAP-D-DRAINEDPOOL-812','B0HPXCKWRV','61ncP1HX1OL','71c+KlW+UEL','DANGER Drained Pool')
a('CGAP-X08030-812','B0HRJR62XK','618qv7Y5w2L','51QJXtF7njL',"FIRE SAFETY Inspector's Test Valve")
a('CGAP-X13182-812','B0HRKTZLBX','51Xn0Khm5aL','51NksL0kOWL','NOTICE CDL Range Training in Progress')
a('CGAP-X19537-812','B0HRLCJXYV','614-VVlSYDL','51YZqIgGifL','NOTICE Turn Off Water When Done')
a('CGAP-X24026-812','B0HRRF3QYT','61sbQQgwnYL','51rDKO7lCzL','CAUTION PRECAUCION Bilingual Fresh Concrete Do Not Walk')
a('CGAP-X69114-812','B0HRSVRB14','61EnJkurN8L','51WhBfsMtRL','NOTICE AVISO Bilingual Pool Mechanical Room Employees Only')
a('CGAP-V009305-812','B0HRT1252T','61rkoZAHKXL','51vT9v5ok7L','CAUTION Leading Edge Watch Your Step')
a('CGAP-V218669-812','B0HS63G8MS','61vrvhCMSIL','51qxtouqKVL','CAUTION Brake Cleaner Label All Containers')
a('CGAP-V350778-812','B0HT1X5CV3','61p9subwgkL','51tqXrk4ZlL','CAUTION Awning Clearance 11 ft 7 in')
a('CGAP-V350139-812','B0HT1XCWMY','61fYsmks3KL','51tjnCqb+rL','CAUTION Low Ceiling Clearance 12 ft 4 in')
a('CGAP-Y017150-812','B0HTR8ZM2J','61uzjjJc7iL','61W0Zz6zKjL','CAUTION Miter Saw Keep Hands Clear')
a('CGAP-Y084417-812','B0HTS6QFB5','61yB9e6JMNL',None,'NOTICE Pharmacy Authorized Personnel Only Escort Required')
a('CGAP-Z032116-812','B0HVKGJGHJ','61bySU-4I6L',None,'NOTICE Basketball Court No Loud Music No Profanity')
a('CGAP-D-MRIPOWERSHUTOFF-812','B0HPS6J6RW','71lAD+WkBbL','71f4pn1kvEL','DANGER MRI Power Shutoff')
a('CGAP-N16591-812','B0HQNVTHR3','61X6Aqv+qLL','71dfB4tfN2L','NOTICE Darkroom Door Knock and Wait')
a('CGAP-N21630-812','B0HQPQ1PQ9','61+SJqbJM1L','71zCIReigBL','NOTICE CO2 Cylinder Storage Refrigerant Grade R-744')
a('CGAP-I02255-812','B0HQXWKJG6','61XFnUOGcRL','71puo7bwRUL','SAFETY FIRST Rooftop Antenna Mounts')
a('CGAP-I19415-812','B0HQY4Z8VD','61xVgZWUK-L','71zBAnKrHYL','SAFETY FIRST Sharps Container')
a('CGAP-X04727-812','B0HRJ7SGH5','518s43i42hL','51PeS32amEL','CAUTION Mind the Gap')
a('CGAP-X05373-812','B0HRJB5H2X','61JQqbd+mHL','51TMBgYkr+L','RESTRICTED AREA Milking Parlor Dairy Staff Only')
a('CGAP-X10222-812','B0HRJDW7PW','61IcINnjo6L','51Q6X2-Ov5L','PPE REQUIRED Freezer Suit Past This Door')
a('CGAP-X02752-812','B0HRJM5XM6','51MvTrDau8L','51W3kAP+4rL','Parts Counter')
a('CGAP-X04583-812','B0HRJMWYW4','61HJEaJTbUL','51unPLNOzCL','EMERGENCY Naloxone Overdose Kit Inside')
a('CGAP-X04354-812','B0HRJPW5R4','51-8nak1nnL','51vKH6hVGLL','Reserved Parking Plant Manager')
a('CGAP-X05009-812','B0HRJTC688','51xFnE0TCJL','51cR5y6yqUL','No Full Swings Mini Golf')
a('CGAP-X11409-812','B0HRK23KTS','61eF0Tqe4kL','51mFRgXjDJL','DANGER Hyperbaric Chamber No Electronics Inside')
a('CGAP-X17777-812','B0HRL34MF3','51T4RTi7RML','51K2SE-CzmL','NOTICE Private Dock No Tie Up')
a('CGAP-X21574-812','B0HRLRNR2Y','51wbV2Mr06L','51Ym3rwKobL','NOTICE Replace Cover After Use Hot Tub')
a('CGAP-X37127-812','B0HRR6GKG8','61HeozlSo8L','51VFV6GH6rL','NOTICE Kayaks for Guests Use at Your Own Risk')
a('CGAP-X29282-812','B0HRR6M1ZH','51iBr1EqTiL','51gBVr4Bk-L','Guest Speaker Parking')
a('CGAP-X33138-812','B0HRRBGCQ5','619US2W7-tL','517UYQ5n8aL','WARNING Sandblast Cabinet Eye Protection Required')
a('CGAP-X46070-812','B0HRRR9L9P','51Ibt6BkKrL','51+qA1YkTRL','Reserved Parking Deacon')
a('CGAP-V004439-812','B0HRSSD3VZ','61pXrIBuvoL','51Y88tHjbmL','WARNING ADVERTENCIA Bilingual Stretch Wrapper Entanglement Hazard')
a('CGAP-X75100-812','B0HRSXHY62','61E3Ld4gGOL','516QK5hBPoL','DANGER Butane Fire Hazard')
a('CGAP-V015056-812','B0HRT69BP2','61svLWUUJ2L','513pedx8+7L','NOTICE Antifreeze 55 Gal Capacity')
a('CGAP-V015004-812','B0HRTCZP5F','616SCc82OQL','51uhXqqZVwL','NOTICE Waste Oil 275 Gal Capacity')
a('CGAP-V017081-812','B0HRTHLFFD','61X7t-V-wuL','51h+lrH9hsL','DANGER Reclaim Pit Permit Required')
a('CGAP-V024406-812','B0HRWNW6J7','513x95JdS3L','51l6Q0zSRSL','Fire Pump Room Left Arrow')
a('CGAP-V024334-812','B0HRWY812X','517krbdM1nL','61iU0o3yWzL','First Aid Kit Left Arrow')
a('CGAP-V033103-812','B0HRXCTF8Q','515dqJsnUuL','61O9Xyu4T9L','NOTICE Water Well Number 1')
a('CGAP-V193273-812','B0HS3N2Q5Z','61yWaFrjoiL','61pXp9xHYEL','WARNING ADVERTENCIA Bilingual Hydraulic Reservoir High Pressure')
a('CGAP-V222365-812','B0HS6S94RF','61P0K87OoFL','51l1Yfe+hTL','CAUTION Coolant Recycler Label All Containers')
a('CGAP-V237095-812','B0HS74JZ91','51iWLC0d0GL','512Q8eico3L','NOTICE Reclaim Pit Authorized Personnel Only')
a('CGAP-V388737-812','B0HS7541KQ','61KQt9qhTBL','51h3lCMF62L','NOTICE AVISO Bilingual Quiet Waiting Area Quiet Please')
a('CGAP-V348245-812','B0HT1QQ15H','61BLZa97sOL','51atbOLWsaL','CAUTION Underpass Clearance 13 ft 10 in')
a('CGAP-V392786-812','B0HT1WPJQ8','61hZsTR7e3L','51IUKh0vMEL','WARNING BESS Container Thermal Runaway Fire Risk')
a('CGAP-V448463-812','B0HT2MCT6V','61wMTSFTkeL','51AALxzxBjL','DANGER Phosgene Unit Entrance Toxic Gas Hazard')
a('CGAP-V582790-812','B0HT97JK5J','618VqVo0iuL',None,'DANGER Downed Power Line Stay Well Back')
a('CGAP-Y115392-812','B0HTS1FQC2','51ilgfB+2LL',None,'NOTICE Golf Cart Charging 4 Hour Limit')
a('CGAP-Y093130-812','B0HTS9P1HJ','61X6riFf2RL',None,'WARNING Utility Easement Authorized Personnel Only')
a('CGAP-Z102703-812','B0HVL2XR7C','61wvTC6Qj8L','617J8XA5ThL','CAUTION Router Table Wear Safety Glasses')
a('CGAP-X65321-812','B0HRSLJH85','612V-MMF8QL','51UmF5DRbqL','DANGER Highwall Fall Hazard')
a('CGAP-X28124-812','B0HRR379M9','61YVgMFFhnL','51dsfV3jB0L','WARNING Farm Bridge Weight Limit 20 Tons')
a('CGAP-X04792-812','B0HRJKF2D9','61X4fgVkghL','51Lf+FnnGvL','NOTICE Return in 50 Miles for Retorque')
a('CGAP-I21165-812','B0HQYK7J19','61Ss6RNE-KL','71drQLYjPAL','SAFETY FIRST Grease Trap Closet')
a('CGAP-V020024-812','B0HRWLRSNY','61GDCuAXApL','51YaE7wIxvL','EMERGENCY Shutoff Compressed Air')
a('CGAP-D-MOLTENMETALCHARGING-812','B0HPJP7PFJ','71LPM5KBocL','714Nk7ZqEgL','DANGER Molten Metal Charging')
assert len(S) == 63 and len({v[0] for v in S.values()}) == 63 and len({v[4] for v in S.values()}) == 63
BAN = re.compile(r'b[oó]veda|hemp|cannabis|cbd\b|extraction|cultivation|ozone generator|carabiner|firearm|\bgun\b|ammo|vape|tobacco|vaccine|fumigant|fogging|pesticide|formaldehyde|\bdrug|narcotic|diesel|propane tank|gallon|\bcells?\b|batter(y|ies)|hammermill', re.I)
def down5(x): return math.floor(round(x * 100) / 5 + 1e-9) * 5 / 100
def prices(p): return {2: round(2 * p, 2), 5: down5(5 * p * .9), 10: down5(10 * p * .85), 50: down5(50 * p * .8), 100: down5(100 * p * .8)}
BOX = {2: (12, 1, 14), 5: (24, 1, 24), 10: (44, 2, 44), 50: (200, 4, 204), 100: (400, 7, 404)}
def build():
    rows = json.load(open('/home/claude/packs3/rows.json')); par, ch = ({int(k): v for k, v in r.items()} for r in rows)
    wb = openpyxl.load_workbook('/home/claude/a27/feeds/Packs_50_100_part3_2_Amazon.xlsm', keep_vba=True); ws = wb['Template']
    ws.delete_rows(8, ws.max_row); r = 8; recs = []
    for sku, (asin, main, spec, price, name) in S.items():
        nm = name + ' Sign'; P = prices(price)
        m = AMZ + main + '._AC_SL1500_.jpg'; sp = (AMZ + spec + '.jpg') if spec else RAW + sku.lower() + '-spec.png'
        kw = re.sub(r"[^a-z0-9]+", ' ', name.lower()).strip()
        tail = ', 8x12 Heavy-Gauge Rust-Resistant Aluminum, by CGAP Safety'
        use = 'Safety' if re.match(r'NOTICE|SAFETY FIRST|[A-Z][a-z]', name) else 'Warning'
        v = dict(par); parent = 'CGAP-PK-' + asin
        v.update({1: parent, 7: f'{nm}, Pack of 2, 5, 10, 50 or 100{tail}', 20: m, 30: par[30].replace('DANGER Storm Drain/Culvert Sign', nm).replace('packs of 2, 5 or 10', 'packs of 2, 5, 10, 50 or 100'), 31: f'CHOOSE YOUR PACK: 2, 5, 10, 50 or 100 identical copies of the {nm}.', 36: f'{kw} sign multi pack bulk signs set aluminum', 83: use})
        out = [v]
        for n in (2, 5, 10, 50, 100):
            w, h, pw = BOX[n]; c = dict(ch); cs = f'{asin}-{n}PK'
            c.update({1: cs, 5: parent, 7: f'{nm}, Pack of {n}{tail}', 20: m, 24: sp, 30: ch[30].replace('DANGER Storm Drain/Culvert Sign', nm).replace('pack of 50', f'pack of {n}'), 31: f'PACK OF {n} MATCHING SIGNS: {n} identical copies of the {nm} for multiple doors, gates, bays or sites.', 36: f'{kw} sign pack of {n} multi pack bulk signs set aluminum', 46: n, 50: n, 56: cs, 83: use, 122: w, 127: P[n], 156: P[n], 192: h, 194: pw})
            out.append(c)
        for c in out:
            txt = ' '.join(str(c.get(k, '')) for k in (7, 30, 31, 36))
            assert not BAN.search(txt), (sku, BAN.search(txt))
            assert 'Storm Drain' not in txt and len(c[7]) <= 200, c[7]
            words = re.findall(r'[a-z0-9]+', c[7].lower()); assert max(words.count(x) for x in set(words) if x not in ('in', 'and', 'of', 'or', 'to')) <= 2, c[7]
            for k, val in c.items(): ws.cell(r, k, val)
            r += 1
        recs.append({'sku': sku, 'asin': asin, 'name': nm, 'prices': P, 'spec': sp})
    wb.save(OUT); json.dump(recs, open('/home/claude/packs3/amz63.json', 'w'), indent=0)
    print('rows', r - 8, 'signs', len(recs)); print(recs[0]); print(recs[1])
if __name__ == '__main__':
    wb = openpyxl.load_workbook('/home/claude/packs/SIGNAGE_PACKS_01.xlsm', read_only=True); p = [c for c in next(wb['Template'].iter_rows(min_row=8, max_row=8, values_only=True))]
    wb = openpyxl.load_workbook('/home/claude/a27/feeds/Packs_50_100_376_Amazon.xlsm', read_only=True); q = [c for c in next(wb['Template'].iter_rows(min_row=8, max_row=8, values_only=True))]
    f = lambda row: {i + 1: v for i, v in enumerate(row) if v not in (None, '')}
    json.dump([f(p), f(q)], open('/home/claude/packs3/rows.json', 'w')); build()

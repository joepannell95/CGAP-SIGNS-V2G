import json, os, re, sys, time, warnings
warnings.filterwarnings('ignore')
import openpyxl
from build import build, title, tc, BAN_TEXT
T='/home/claude/gen27/template_A.xlsm'; SJ='/home/claude/gen27/sample_row.json'
BASE='https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/a27/'
def make_template():
    wb=openpyxl.load_workbook('/home/claude/work/Y_Amazon_20.xlsm',keep_vba=True)
    ws=wb['Template']
    sample={c:ws.cell(8,c).value for c in range(1,ws.max_column+1) if ws.cell(8,c).value not in (None,'')}
    json.dump(sample,open(SJ,'w'))
    ws.delete_rows(8,ws.max_row)
    wb.save(T); print('template saved',ws.max_row,len(sample))
def lowkeep(s): return ' '.join(w if (w.isupper() and len(w)>1) or any(ch.isdigit() for ch in w) else w.lower() for w in s.split(' '))
def fields(r):
    noun=r['noun']; N=r['l1']; area=N!=noun.upper()
    nounT=noun+(' Area' if area else '')
    m1,m2=tc(r['l2']),tc(r['l3']); h=r['h']; sec=r['sector']; nl=lowkeep(noun); sl=lowkeep(sec)
    t=title(r)
    d=f"{h} {nounT} sign from CGAP Safety. It reads {N} / {r['l2']} / {r['l3']}. Made for {sl} and anyone who needs a clear, lasting sign at the {nl}. 8x12 inch Heavy-Gauge Aluminum with a rust-resistant, UV-resistant print and four pre-drilled holes. Made in the USA."
    b=[f"{r['l2']}: Reads {N} / {r['l2']} / {r['l3']}, so everyone near the {nl} gets the same rule at a glance.",
       f"MADE FOR {sec.upper()}: Posts at the {nl} where people work, walk or wait, and backs up your own training and rules.",
       "HEAVY-GAUGE ALUMINUM: Rigid 8x12 inch aluminum with a rust-resistant, UV-resistant printed finish for indoor and outdoor use.",
       "READY TO MOUNT: Four pre-drilled corner holes for screws, rivets, bolts or zip ties on walls, doors, fences, posts and machine guards.",
       f"EASY TO READ, MADE IN USA: Bold {h} header and plain block lettering that reads from a distance. Made by CGAP Safety in Amory, Mississippi."]
    kw=f"{nl} {r['l2']} {r['l3']} {h} sign {sl} 8x12 aluminum metal safety".lower()
    return t,d,b,kw
def write(rows,bdir,out):
    sample={int(k):v for k,v in json.load(open(SJ)).items()}
    wb=openpyxl.load_workbook(T,keep_vba=True); ws=wb['Template']
    for i,r in enumerate(rows):
        t,d,b,kw=fields(r); v=dict(sample); s=r['sku']; f=s.lower()+('-'+r['rev'] if r.get('rev') else '')
        v.update({1:s,7:t,20:f"{BASE}{bdir}/{f}.png",22:f"{BASE}{bdir}/{f}-spec.png",30:d,31:b[0],32:b[1],33:b[2],34:b[3],35:b[4],36:kw,56:s,83:('Safety' if r['h'] in ('NOTICE','SAFETY FIRST') else 'Warning'),122:4,188:14,190:11,192:2,194:8})
        assert not BAN_TEXT.search(t+' '+d+' '+kw), (s,t)
        for c,val in v.items(): ws.cell(8+i,c,val)
    wb.save(out)
if __name__=='__main__':
    if sys.argv[1]=='template': make_template()

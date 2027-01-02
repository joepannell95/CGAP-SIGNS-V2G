import json,re,html,sys
sys.path.insert(0,'/home/claude/a27/gen')
d=json.load(open('amazon_before.json')); P=dict((a,b) for a,b in json.load(open('p_products.json')))
words={l.split('|')[0]:l.strip().split('|')[1].split('/') for l in open('newwords.txt') if '|' in l}
BAN=re.compile(r'\b(B.VEDA|hemp|cannabis|CBD|extraction|cultivation|ozone|carabiner|firearm|gun|ammo|vape|tobacco|vaccine|fumigant|fogging|pesticide|formaldehyde|drug|narcotic|diesel|propane|gallon|cell|battery|hammermill)\b',re.I)
out=[]; bad=[]
def strip(s): return html.unescape(re.sub(r'<[^>]+>','',s)).strip()
for x in d:
    n=x['s'][5:12]; p=P[n]; h=p['descriptionHtml']; t=html.unescape(p['title'])
    hdr=t.split()[0]; lines=strip(re.search(r'<strong>(.*?)</strong>',h).group(1))
    L=lines.split(' / '); assert L[1:]==words[n],(n,L,words[n])
    aud=strip(re.search(r'Written for (.*?)\.</p>',h).group(1))
    where=strip(re.search(r'Where to post it</h3><p>(.*?)</p>',h).group(1)).rstrip('.'); who=strip(re.search(r'Who orders it</h3><p>(.*?)</p>',h).group(1)).rstrip('.')
    rule=' '.join(L[1:])
    b=[f"{rule}: Reads {lines}. Written for {aud}.",
       f"WHERE TO POST IT: {where}. Ordered by {who[0].lower()+who[1:] if not who[:2].isupper() and who.split()[0] not in ('EV','HV','DOT') else who}.",
       "HEAVY-GAUGE ALUMINUM: Rigid 8x12 inch aluminum with a rust-resistant, UV-resistant printed finish for indoor and outdoor use.",
       "READY TO MOUNT: Four pre-drilled corner holes for screws, rivets, bolts or zip ties on walls, doors, fences, posts and machine guards.",
       f"EASY TO READ, MADE IN USA: Bold {hdr} header and plain block lettering that reads from a distance. Made by CGAP Safety in Amory, Mississippi."]
    desc=f"{hdr} sign from CGAP Safety. It reads {lines}. Written for {aud}. Where to post it: {where}. 8x12 inch Heavy-Gauge Aluminum with a rust-resistant, UV-resistant print and four pre-drilled corner holes. Made in the USA. A sign supports your site rules; it does not replace training or supervision."
    seen=[]; 
    for w in (lines.replace('/',' ')+' '+x['k']).lower().replace(',',' ').split():
        if w in ('and','or','the','a','to','for','of','is','are','in','with'): continue
        if w not in seen: seen.append(w)
    kw=''
    for w in seen:
        if len((kw+' '+w).encode())>245: break
        kw=(kw+' '+w).strip()
    assert len(t)<=200 and all(len(z)<=500 for z in b),(n,len(t))
    hit=sorted({m.lower() for m in BAN.findall(' '.join([t,desc,kw]+b))})
    if hit: bad.append((n,hit))
    out.append(dict(s=x['s'],a=x['a'],h=hdr,t=t,b=b,d=desc,k=kw))
# one flagged sign, wording on the sign is complete, only the warranty line goes
out.append(None)
json.dump(out[:-1],open('amazon_new.json','w'),ensure_ascii=False,indent=0)
print(len(out)-1,'bad words',bad, 'dup titles',len(out)-1-len({o['t'] for o in out[:-1]}), 'max title',max(len(o['t']) for o in out[:-1]))
for o in out[:-1]: print(o['s'][5:12],'|',o['t'].split(', 8x12')[0],'|',o['b'][1][18:])
print(json.dumps(out[5],indent=1))

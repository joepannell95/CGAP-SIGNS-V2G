import json,csv,re,sys
D='/tmp/claude-tool-results/4ec58887-c3d0-556f-b517-60f68e98fffd/'
def load(f):
    t=open(D+f,encoding='utf-8').read(); return json.JSONDecoder().raw_decode(t[t.find('{"data"'):])[0]['data']
COLS=['Handle','Title','Tags','Option1 Name','Option1 Value','Option2 Name','Option2 Value','Variant SKU','Variant Grams','Variant Inventory Tracker','Variant Inventory Policy','Variant Fulfillment Service','Variant Price','Variant Requires Shipping','Variant Taxable','Variant Weight Unit']
PK=[('2 Pack','2PK','59.98',340),('5 Pack','5PK','134.95',680),('10 Pack','10PK','254.90',1247),('50 Pack','50PK','1199.60',5783),('100 Pack','100PK','2399.20',11453)]
def grams(v):
    w=v['inventoryItem']['measurement']['weight']; k={'OUNCES':28.3495,'POUNDS':453.592,'GRAMS':1}[w['unit']]; return round(w['value']*k)
def vrow(h,first,title,tags,o1n,o1v,o2n,o2v,sku,g,price):
    r={c:'' for c in COLS}
    r.update({'Handle':h,'Option1 Value':o1v,'Option2 Value':o2v,'Variant SKU':sku,'Variant Grams':str(g),'Variant Inventory Policy':'deny','Variant Fulfillment Service':'manual','Variant Price':price,'Variant Requires Shipping':'TRUE','Variant Taxable':'TRUE','Variant Weight Unit':'oz'})
    if first: r.update({'Title':title,'Tags':tags,'Option1 Name':o1n,'Option2 Name':o2n})
    return r
def prod(h,title,tags,vs,optname,skubase=None):
    """vs: list of (optvalue or None, sku, grams, price)"""
    out=[]
    for ov,sku,g,price in vs:
        assert price=='29.99',(h,sku,price)
        base=(skubase or {}).get(sku,sku)
        if optname is None:
            out.append(vrow(h,not out,title,tags,'Pack Size','Single','','',sku,g,price))
            for n,s,p,w in PK: out.append(vrow(h,False,'','','','%s'%n,'','',base+'-'+s,w,p))
        else:
            out.append(vrow(h,not out,title,tags,optname,ov,'Pack Size','Single',sku,g,price))
            for n,s,p,w in PK: out.append(vrow(h,False,'','','',ov,'',n,base+'-'+s,w,p))
    return out
def write(path,rows,cols=COLS):
    with open(path,'w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=cols); w.writeheader(); w.writerows(rows)

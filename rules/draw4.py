import sys,json,random; sys.path.insert(0,'/home/claude/a27/gen'); sys.path.insert(0,'/home/claude/rules')
import render as r
from PIL import Image,ImageDraw
def sign4(header,lines):
    if header not in r._base: r._base[header]=r.base(header)
    im=r._base[header].copy(); d=ImageDraw.Draw(im); n=len(lines); maxw=1353
    cap={3:120,4:96}[n]; w=max(r.text_w(t,round(cap/r.capratio())) for t in lines)
    if w>maxw: cap=cap*maxw/w
    cs={3:[525,695,865],4:[497,632,767,902]}[n]
    for t,cy in zip(lines,cs): r.draw_text(d,t,r.W/2,cy-cap/2,cap,(0,0,0))
    return im
if __name__=='__main__':
    R=json.load(open('/home/claude/rules/R.json')); X=json.load(open('/home/claude/rules/fixed.json')); F=set(json.load(open('/home/claude/rules/flagged.json')))
    ks=sys.argv[1].split(',') if len(sys.argv)>1 else random.Random(21).sample(sorted(k for k in X if k in F),6)
    W,H=600,400; sh=Image.new('RGB',(2*W+90,len(ks)*(H+30)+70),(245,245,245)); d=ImageDraw.Draw(sh); f=r.font(34)
    d.text((30+W/2-70,14),'BEFORE',font=f,fill=(150,0,0)); d.text((60+W+W/2-60,14),'AFTER',font=f,fill=(0,110,50))
    for i,k in enumerate(ks):
        b=[t for t in R[k] if t]; y=66+i*(H+30)
        sh.paste(r.sign(b[0],b[1:]).resize((W,H),Image.LANCZOS),(30,y)); sh.paste(sign4(X[k][0],X[k][1:]).resize((W,H),Image.LANCZOS),(60+W,y)); print(k,b,'->',X[k])
    sh.save('/home/claude/rules/samples.png')

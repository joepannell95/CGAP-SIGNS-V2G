import sys; sys.path.insert(0,'/home/claude/a27/gen'); import draw, render
from PIL import Image, ImageDraw, ImageFont
def legend(lines,maxw=1860,top=588,bot=1246):
    """lines: first one big unless it starts with *"""
    S=3; im=draw.base.copy(); d=ImageDraw.Draw(im); d.rectangle([30,562,1969,1262],fill='white')
    F=lambda c: ImageFont.truetype(draw.FONT,round(c*S/draw.CR))
    n=len(lines); gap=20; c=min(104,(bot-top-gap*(n-1)-40)/(n+0.45)); caps=[c*1.45]+[c]*(n-1)
    for i,t in enumerate(lines):
        w=(F(caps[i]).getbbox(t)[2]-F(caps[i]).getbbox(t)[0])/S
        if w>maxw:
            k=maxw/w
            if i==0: caps[0]*=k
            else: caps=[caps[0]]+[x*k for x in caps[1:]]
    for _ in range(2):
        for i,t in enumerate(lines[1:],1):
            b=F(caps[i]).getbbox(t); w=(b[2]-b[0])/S
            if w>maxw: caps=[caps[0]]+[x*maxw/w for x in caps[1:]]
    tot=sum(caps); gap=min(44,(bot-top-tot)/(n-1)); y=top+(bot-top-tot-gap*(n-1))/2
    big=Image.new('RGB',(2000*S,700*S),'white'); bd=ImageDraw.Draw(big)
    for t,cc in zip(lines,caps):
        f=F(cc); b=f.getbbox(t); h=f.getbbox('H'); bd.text((1000*S-(b[2]-b[0])/2-b[0],(y-562)*S-h[1]),t,font=f,fill=(0,0,0)); y+=cc+gap
    im.paste(big.resize((2000,700),Image.LANCZOS).crop((30,0,1970,700)),(30,562)); return im,[round(x*12/2000,2) for x in caps]
L={
'arsenic':['INORGANIC ARSENIC','MAY CAUSE CANCER','DO NOT EAT, DRINK OR SMOKE','WEAR RESPIRATORY PROTECTION IN THIS AREA','AUTHORIZED PERSONNEL ONLY'],
'beryllium':['REGULATED AREA','BERYLLIUM','MAY CAUSE CANCER','CAUSES DAMAGE TO LUNGS','AUTHORIZED PERSONNEL ONLY','WEAR RESPIRATORY PROTECTION AND PERSONAL','PROTECTIVE CLOTHING AND EQUIPMENT IN THIS AREA'],
'mda':['MDA','MAY CAUSE CANCER','CAUSES DAMAGE TO THE LIVER','RESPIRATORY PROTECTION AND PROTECTIVE','CLOTHING MAY BE REQUIRED IN THIS AREA','AUTHORIZED PERSONNEL ONLY'],
'benzene':['BENZENE','MAY CAUSE CANCER','HIGHLY FLAMMABLE LIQUID AND VAPOR','DO NOT SMOKE','WEAR RESPIRATORY PROTECTION IN THIS AREA','AUTHORIZED PERSONNEL ONLY'],
'acrylonitrile':['ACRYLONITRILE (AN)','MAY CAUSE CANCER','RESPIRATORY PROTECTION MAY BE','REQUIRED IN THIS AREA','AUTHORIZED PERSONNEL ONLY'],
'silica':['RESPIRABLE CRYSTALLINE SILICA','MAY CAUSE CANCER','CAUSES DAMAGE TO LUNGS','WEAR RESPIRATORY PROTECTION IN THIS AREA','AUTHORIZED PERSONNEL ONLY']}
if __name__=='__main__':
    f=ImageFont.truetype(draw.FONT,40); c=Image.new('RGB',(2100,2390),(232,232,232)); d=ImageDraw.Draw(c)
    for k,(n,l) in enumerate(L.items()):
        im,cp=legend(l); im.save(f'reg-{n}-new.jpg',quality=95,subsampling=0,dpi=(200,200)); render.spec(im).save(f'reg-{n}-new-spec.png'); print(n,cp)
        x,y=33+(k%2)*1034,20+(k//2)*790; d.text((x,y),f'{k+1}. '+('MDA' if n=='mda' else n.upper()),font=f,fill=(17,17,17)); c.paste(im.resize((1000,667),Image.LANCZOS),(x,y+75))
    c.save('fixed-osha-signs.png')

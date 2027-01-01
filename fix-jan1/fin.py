import sys, os, numpy as np
sys.path.insert(0,'/home/claude/a27/gen'); import draw, render
from PIL import Image, ImageDraw, ImageFont
out='/home/claude/a27/fix-jan1'; os.makedirs(out,exist_ok=True)
M={'cgap-d-fertilizerstorage-812':'cgap-d-fertilizerstorage-812.jpg','cgap-d-batteryenergystorageco-812':'cgap-d-batteryenergystorageco-812.jpg','cgap-d-asbestosabatementarea-812':'cgap-d-asbestosabatementarea-812-current-hazard-wording.jpg'}
for k,f in M.items():
    im=Image.open(f).convert('RGB'); im.save(f'{out}/{k}.jpg',quality=95,subsampling=0,dpi=(200,200)); render.spec(im).save(f'{out}/{k}-spec.png',optimize=True)
# full OSHA regulated area legend, respirator line included
im=draw.base.copy(); d=ImageDraw.Draw(im); d.rectangle([30,562,1969,1262],fill='white'); S=3
big=Image.new('RGB',(2000*S,700*S),'white'); bd=ImageDraw.Draw(big)
L=[('ASBESTOS',132),('MAY CAUSE CANCER',86),('CAUSES DAMAGE TO LUNGS',86),('AUTHORIZED PERSONNEL ONLY',86),('WEAR RESPIRATORY PROTECTION AND',86),('PROTECTIVE CLOTHING IN THIS AREA',86)]
gap=20; tot=sum(c for _,c in L)+gap*5+6; y=590-562+(655-tot)/2
for i,(t,c) in enumerate(L):
    f=ImageFont.truetype(draw.FONT,round(c*S/draw.CR)); b=f.getbbox(t); h=f.getbbox('H'); bd.text((1000*S-(b[2]-b[0])/2-b[0],y*S-h[1]),t,font=f,fill=(0,0,0)); y+=c+gap+(6 if i==0 else 0)
im.paste(big.resize((2000,700),Image.LANCZOS).crop((30,0,1970,700)),(30,562)); im.save('asbestos-regulated-area-new.jpg',quality=95,subsampling=0,dpi=(200,200)); render.spec(im).save('asbestos-regulated-area-new-spec.png')
c=Image.new('RGB',(1900,1500),(225,225,225))
c.paste(im.resize((1200,800),Image.LANCZOS),(20,20))
for i,k in enumerate(M): c.paste(Image.open(f'{out}/{k}-spec.png').resize((620,620)),(10+i*630,850))
c.save('chk.png')

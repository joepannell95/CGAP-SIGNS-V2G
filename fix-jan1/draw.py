from PIL import Image, ImageDraw, ImageFont
import numpy as np
FONT='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
base=Image.open('boiler.jpg').convert('RGB'); a=np.array(base).astype(int); dark=a.sum(2)<200
def runs(v):
    o=[];s=p=v[0]
    for q in v[1:]:
        if q!=p+1:o.append((int(s),int(p)));s=q
        p=q
    o.append((int(s),int(p)));return o
def rows(d,y0=560,y1=1262): return [(s+y0,e+y0) for s,e in runs(np.where(d[y0:y1,45:1955].any(1))[0])]
if __name__=='__main__':
    for s,e in rows(dark):
        xs=np.where(dark[s:e+1,45:1955].any(0))[0]+45; print('line',s,e,e-s+1,xs.min(),xs.max())
f1=ImageFont.truetype(FONT,1000); hb=f1.getbbox('H'); CR=(hb[3]-hb[1])/1000
def sign(lines,maxw=1880,cap=152,tops=(616,848,1081)):
    im=base.copy(); d=ImageDraw.Draw(im); d.rectangle([30,562,1969,1262],fill='white')
    S=3
    def w(t,c): 
        b=ImageFont.truetype(FONT,round(c*S/CR)).getbbox(t); return (b[2]-b[0])/S
    k=min(1,maxw/max(w(t,cap) for t in lines)); c=cap*k
    big=Image.new('RGB',(2000*S,700*S),'white'); bd=ImageDraw.Draw(big); f=ImageFont.truetype(FONT,round(c*S/CR)); h=f.getbbox('H')
    for t,tp in zip(lines,tops):
        b=f.getbbox(t); y=(tp-562+(cap-c)/2)*S
        bd.text((1000*S-(b[2]-b[0])/2-b[0],y-h[1]),t,font=f,fill=(0,0,0))
    txt=big.resize((2000,700),Image.LANCZOS); im.paste(txt.crop((30,0,1970,700)),(30,562)); return im,c

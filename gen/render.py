"""Draw CGAP mass-catalog 8x12 signs (same layout as the Z series, measured from img4). 1500 x 1000 px."""
from PIL import Image, ImageDraw, ImageFont
import functools
FONT='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
import os
if not os.path.exists(FONT):
    import subprocess
    FONT=subprocess.run(['fc-match','-f','%{file}','Anton'],capture_output=True,text=True).stdout
W,H=1500,1000
INK=(17,17,17)
STY={'DANGER':((200,16,46),(255,255,255),True),'WARNING':((255,122,0),INK,True),'CAUTION':((255,210,0),INK,True),'NOTICE':((0,104,180),(255,255,255),False),'SAFETY FIRST':((0,135,62),(255,255,255),False)}
SS=2
@functools.lru_cache(maxsize=None)
def font(sz): return ImageFont.truetype(FONT,sz)
@functools.lru_cache(maxsize=None)
def capratio():
    b=font(1000).getbbox('H'); return (b[3]-b[1])/1000
def text_w(t,sz):
    b=font(sz).getbbox(t); return b[2]-b[0]
def draw_text(d,t,cx,top,cap,fill):
    sz=round(cap/capratio()); f=font(sz); b=f.getbbox(t); hb=f.getbbox('H')
    d.text((cx-(b[2]-b[0])/2-b[0], top-hb[1]), t, font=f, fill=fill)
def base(header):
    band,head,icon=STY[header]; s=SS
    im=Image.new('RGB',(W*s,H*s),'white'); d=ImageDraw.Draw(im)
    d.rounded_rectangle([4*s,4*s,(W-4)*s-1,(H-4)*s-1],radius=36*s,fill=INK)
    d.rounded_rectangle([14*s,14*s,(W-14)*s-1,(H-14)*s-1],radius=27*s,fill='white')
    d.rounded_rectangle([28*s,28*s,1472*s-1,413*s-1],radius=30*s,fill=band)
    cap=228*s
    sz=round(cap/capratio()); f=font(sz); b=f.getbbox(header); tw=b[2]-b[0]
    iw=262*s if icon else 0; gap=52*s if icon else 0
    total=iw+gap+tw
    if total>1300*s:
        k=(1300*s-iw-gap)/tw; cap=cap*k; sz=round(cap/capratio()); f=font(sz); b=f.getbbox(header); tw=b[2]-b[0]; total=iw+gap+tw
    x0=(W*s-total)/2; cy=220*s
    if icon:
        ty,by=106*s,334*s
        d.polygon([(x0+iw/2,ty),(x0+iw,by),(x0,by)],fill=head)
        ex=x0+iw/2
        d.rounded_rectangle([ex-15*s,182*s,ex+15*s,272*s],radius=12*s,fill=band)
        d.ellipse([ex-19*s,284*s,ex+19*s,322*s],fill=band)
    hb=f.getbbox('H'); top=cy-cap/2
    d.text((x0+iw+gap-b[0], top-hb[1]), header, font=f, fill=head)
    fu=font(15*s); ub=fu.getbbox('cgapindustries.com'); d.text(((W-34)*s-(ub[2]-ub[0]), 972*s), 'cgapindustries.com', font=fu, fill=INK)
    return im.resize((W,H),Image.LANCZOS)
_base={}; _pal={}
def palette(header):
    if header not in _pal:
        band,head,_=STY[header]
        cols=[(255,255,255),(0,0,0),INK,band,head]
        # greys for antialiasing black text on white, and band/head blends
        for i in range(1,12): 
            g=round(255*i/12); cols.append((g,g,g))
        for i in range(1,8):
            t=i/8; cols.append(tuple(round(band[k]*(1-t)+head[k]*t) for k in range(3))); cols.append(tuple(round(band[k]*(1-t)+255*t) for k in range(3)))
        cols=cols[:32]+[(0,0,0)]*(32-len(cols[:32]))
        p=Image.new('P',(1,1)); flat=[v for c in cols for v in c]; p.putpalette(flat+[0]*(768-len(flat))); _pal[header]=p
    return _pal[header]
def sign(header,lines):
    if header not in _base: _base[header]=base(header)
    im=_base[header].copy(); d=ImageDraw.Draw(im)
    maxw=1353; cap=120
    sz=round(cap/capratio())
    widest=max(text_w(t,sz) for t in lines)
    if widest>maxw: cap=cap*maxw/widest
    centers=[525,695,865]
    for t,cy in zip(lines,centers):
        draw_text(d,t,W/2,cy-cap/2,cap,(0,0,0))
    return im
def save_png(im,path,header):
    im.quantize(palette=palette(header),dither=Image.NONE).save(path,compress_level=7)
_sb=None
def spec_base():
    global _sb
    if _sb is None:
        S=1000; im=Image.new('RGB',(S,S),'white'); d=ImageDraw.Draw(im); x,y=170,230; red=(200,16,46)
        d.line([(x-42,y),(x-42,y+480)],fill=red,width=3); d.line([(x-56,y),(x-28,y)],fill=red,width=3); d.line([(x-56,y+480),(x-28,y+480)],fill=red,width=3)
        d.line([(x,y+528),(x+720,y+528)],fill=red,width=3); d.line([(x,y+514),(x,y+542)],fill=red,width=3); d.line([(x+720,y+514),(x+720,y+542)],fill=red,width=3)
        f=font(44); b=f.getbbox('8 IN'); d.text((x-56-(b[2]-b[0])-12, y+240-26),'8 IN',font=f,fill=red)
        b=f.getbbox('12 IN'); d.text((x+360-(b[2]-b[0])/2, y+556),'12 IN',font=f,fill=red)
        f2=font(48); t='HEAVY-GAUGE ALUMINUM'; b=f2.getbbox(t); d.text((S/2-(b[2]-b[0])/2,100),t,font=f2,fill=INK)
        f3=font(34); t='4 PRE-DRILLED CORNER HOLES'; b=f3.getbbox(t); d.text((S/2-(b[2]-b[0])/2,860),t,font=f3,fill=INK)
        _sb=im
    return _sb
def spec(main):
    im=spec_base().copy(); x,y=170,230
    im.paste(main.resize((720,480),Image.BILINEAR),(x,y)); d=ImageDraw.Draw(im)
    for hx,hy in ((x+23,y+23),(x+720-23,y+23),(x+23,y+480-23),(x+720-23,y+480-23)):
        d.ellipse([hx-7,hy-7,hx+7,hy+7],fill='white',outline=(110,110,110),width=2)
    return im
def save_spec(im,path):
    im.save(path,quality=80,optimize=False)
if __name__=='__main__':
    tests=[('WARNING',['BRICK EXTRUDER','PINCH POINT','LOCK OUT BEFORE SERVICING']),('DANGER',['TUNNEL KILN','HOT SURFACE','HEAT RESISTANT GLOVES REQUIRED']),('CAUTION',['KILN CAR TRANSFER','WATCH FOR TRAFFIC','HIGH VISIBILITY VEST REQUIRED']),('NOTICE',['GLAZE BOOTH','AUTHORIZED PERSONNEL ONLY','EYE PROTECTION REQUIRED']),('SAFETY FIRST',['PUG MILL AREA','EYE PROTECTION REQUIRED','HEARING PROTECTION REQUIRED'])]
    import time
    c=Image.new('RGB',(1350,900),'gray')
    for k,(h,l) in enumerate(tests):
        im=sign(h,l); save_png(im,f'/home/claude/work/t{k}.png',h); c.paste(Image.open(f'/home/claude/work/t{k}.png').convert('RGB').resize((450,300)),((k%3)*450,(k//3)*300))
        sp=spec(im); save_spec(sp,f'/home/claude/work/t{k}-spec.jpg')
    c.paste(Image.open('/home/claude/work/t0-spec.jpg').resize((300,300)),(900,300))
    ref=Image.open('/home/claude/cgap-signs-v2g/img4/cgap-z040001-812.png').convert('RGB').resize((450,300)); c.paste(ref,(0,600))
    ref=Image.open('/home/claude/cgap-signs-v2g/img4/cgap-z117679-812.png').convert('RGB').resize((450,300)); c.paste(ref,(450,600))
    c.save('/home/claude/work/test_sheet.png')
    t=time.time()
    for i in range(40):
        h,l=tests[i%5]; im=sign(h,l); save_png(im,'/home/claude/work/tt.png',h); save_spec(spec(im),'/home/claude/work/tt.jpg')
    print('per sign ms',(time.time()-t)/40*1000, [os.path.getsize(f'/home/claude/work/t{k}.png') for k in range(5)], [os.path.getsize(f'/home/claude/work/t{k}-spec.jpg') for k in range(2)])

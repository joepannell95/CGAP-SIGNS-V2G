import draw, numpy as np
from PIL import Image
b=np.array(Image.open('batenc.jpg').convert('RGB')).astype(int).sum(2)<200
R=draw.rows(b); print('4 line rows',R)
T=[r[0] for r in R if r[1]-r[0]>60][:4]; cap4=max(r[1]-r[0]+1 for r in R)
J={
 'cgap-d-fertilizerstorage-812':(['FERTILIZER STORAGE','OXIDIZER','KEEP FLAMMABLES AWAY'],{}),
 'cgap-d-batteryenergystorageco-812':(['BATTERY ENERGY STORAGE CONTAINER','STANDBY POWER ENERGIZED','KEEP BACK 10 FEET'],{}),
 'cgap-d-asbestosabatementarea-812-listing-wording':(['ASBESTOS ABATEMENT AREA','CANCER AND LUNG DISEASE HAZARD','AUTHORIZED PERSONNEL ONLY'],{}),
 'cgap-d-asbestosabatementarea-812-current-hazard-wording':(['ASBESTOS ABATEMENT AREA','MAY CAUSE CANCER','CAUSES DAMAGE TO LUNGS','AUTHORIZED PERSONNEL ONLY'],dict(cap=cap4,tops=T)),
}
o=[]
for k,(l,kw) in J.items():
    im,c=draw.sign(l,**kw); im.save(k+'.jpg',quality=95,subsampling=0,dpi=(200,200)); print(k,im.size,'letter height',round(c),'px =',round(c/2000*12,2),'in'); o.append(im)
# check redraw matches original
im,_=draw.sign(['BOILER ROOM','AUTHORIZED PERSONNEL ONLY','HOT SURFACES AND STEAM']); d=np.abs(np.array(im).astype(int)-np.array(draw.base).astype(int)); print('diff vs original, share of px off by >90:',(d.max(2)>90).mean())
c=Image.new('RGB',(2100,1420),(225,225,225))
for k,i in enumerate(o): c.paste(i.resize((1000,667),Image.LANCZOS),(33+(k%2)*1034,28+(k//2)*697))
c.save('four.png')

"""Re-letter an existing 1500x1000 CGAP sign picture: keep its own header, border and web address, write new body lines in the same type and layout."""
import sys,os
sys.path.insert(0,'/home/claude/newsigns')
import numpy as np, cairocffi as cairo
from PIL import Image
import render as R
G=R.G; SRC='/home/claude/v2src/v2E/img/'
def inkw(t): a,b=G.ink(t); return (b-a)/G.cap
def layout(lines,width=1401.0):
    n=len(lines); slot=524/n; cap=min(width/max(inkw(t) for t in lines),0.744*slot); return cap,min(slot,2.1*cap)
def body(img,lines):
    a=np.array(img.convert('RGB')); a[416:962,16:1484]=255
    h,w=a.shape[:2]; surf=cairo.ImageSurface(cairo.FORMAT_RGB24,w,h); c=cairo.Context(surf); c.set_source_rgb(1,1,1); c.paint(); c.set_antialias(cairo.ANTIALIAS_BEST)
    cap,step=layout(lines); n=len(lines)
    for i,t in enumerate(lines): R.line(c,t,cap,693+(i-(n-1)/2)*step-cap/2,750,(0,0,0))
    t=np.frombuffer(surf.get_data(),np.uint8).reshape(h,surf.get_stride()//4,4)[:,:w,:3][:,:,::-1]
    a[416:962,16:1484]=t[416:962,16:1484]
    return Image.fromarray(a),cap

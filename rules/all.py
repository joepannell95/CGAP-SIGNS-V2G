import json,filt
from multiprocessing import Pool
D='/home/claude/a27/shop-w/'
J=[(f'/home/claude/a27/shop/A27_Shopify_{i:02d}.csv',f'{D}A27_{i:02d}_w.csv') for i in range(10,21)]+[(f'/home/claude/yz/out/YZ_Shopify_{i:02d}.csv',f'{D}YZ_{i:02d}_w.csv') for i in range(2,44)]
def go(j): return filt.run(*j)
if __name__=='__main__':
    m=[filt.run('/home/claude/a27/fix-jan1/A27_Shopify_09_plus32.csv',D+'A27_09_w.csv')]+Pool(4).map(go,J)
    json.dump([x[0] for x in m],open(D+'meta.json','w'))
    print(len(m),'kept',sum(x[0]['n'] for x in m),'was',sum(x[1] for x in m),'held back',sum(x[2] for x in m)); print([ (x[0]['f'],x[0]['n']) for x in m][:16], min(x[0]['n'] for x in m))

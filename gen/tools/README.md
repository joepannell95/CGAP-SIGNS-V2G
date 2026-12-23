# Plain everyday signs (CGAP-GEN100 and up)

`render.py` draws an 8x12 sign in the same layout as the live CGAP-GEN signs. `comp.py` puts that wording into the standard mounting and indoor/outdoor photos.

```python
import render
render.sign('NOTICE', ['PRIVATE PROPERTY', 'NO TRESPASSING']).save('photo.png')               # 2000 x 1333, listing photo
render.sign('NOTICE', ['NO SMOKING'], scale=1.8).save('print.png', dpi=(300, 300))             # 3600 x 2399, 12 x 8 inches at 300 dpi
```

Headers so far: NOTICE and WARNING. Needs `cairocffi`, `fonttools`, `uharfbuzz`, `pillow`, `numpy` and the Anton font (free, Google Fonts). `comp.py` also needs `opencv-python`.

A new sign also has to be added in two lists, or searches will not show it first:
- the store theme: `snippets/cgap-everyday-signs.liquid`
- Hank: `EVERYDAY` in `lib/signs.js` of the Vercel project `cgap-sales-agent`

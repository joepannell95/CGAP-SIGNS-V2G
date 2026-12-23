"""Draw CGAP 8x12 signs in the house layout (measured from the live GEN signs), at any size.
Drawn with cairo so the edges are clean. scale 1 = 2000 x 1333 (listing photo), scale 1.8 = 3600 x 2399 (print)."""
import math, sys
import cairocffi as cairo
import numpy as np
from PIL import Image, ImageFont

FONT = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
W, H = 2000, 1333
INK = (15 / 255,) * 3
STYLES = {'NOTICE': dict(band=(0, 104, 177), head=(255, 255, 255)), 'WARNING': dict(band=(255, 121, 0), head=(15, 15, 15))}


def rounded(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path()


class Glyphs:
    """Anton outlines straight from the font file, so text is a true shape at every size."""
    def __init__(self):
        from fontTools.ttLib import TTFont
        self.f = TTFont(FONT); self.gs = self.f.getGlyphSet(); self.cmap = self.f.getBestCmap(); self.upm = self.f['head'].unitsPerEm
        self.cap = self.bounds('H')[3]

    def bounds(self, ch):
        from fontTools.pens.boundsPen import BoundsPen
        p = BoundsPen(self.gs); self.gs[self.cmap[ord(ch)]].draw(p); return p.bounds or (0, 0, 0, 0)

    def places(self, text, track=0):
        """Left edge of each letter. Body text uses the font's own kerning, the spaced-out header does not."""
        import uharfbuzz as hb
        if not hasattr(self, 'hb'): self.hb = hb.Font(hb.Face(hb.Blob.from_file_path(FONT)))
        b = hb.Buffer(); b.add_str(text); b.guess_segment_properties(); hb.shape(self.hb, b, {'kern': not track, 'liga': False})
        out, x = [], 0
        for p in b.glyph_positions: out.append(x + p.x_offset); x += p.x_advance + track
        return out

    def ink(self, text, track=0):
        return self.bounds(text[0])[0], self.places(text, track)[-1] + self.bounds(text[-1])[2]

    def width(self, text, track=0):
        return self.places(text, track)[-1] + self.gs[self.cmap[ord(text[-1])]].width

    def draw(self, c, text, x, base, size, track=0):
        from fontTools.pens.basePen import BasePen
        k = size / self.upm

        class Pen(BasePen):
            def __init__(s, gs, ox): super().__init__(gs); s.ox = ox
            def P(s, p): return x + (s.ox + p[0]) * k, base - p[1] * k
            def _moveTo(s, p): c.move_to(*s.P(p))
            def _lineTo(s, p): c.line_to(*s.P(p))
            def _curveToOne(s, a, b, d): c.curve_to(*s.P(a), *s.P(b), *s.P(d))
            def _closePath(s): c.close_path()
        for ch, ox in zip(text, self.places(text, track)): self.gs[self.cmap[ord(ch)]].draw(Pen(self.gs, ox))
        c.fill()


G = Glyphs()


def line(c, text, cap, top, cx, colour, track=0):
    size = cap / (G.cap / G.upm); k = size / G.upm; a, b = G.ink(text, track)
    # The header is centred on its ink, the body on its set width, as on the live signs.
    x = cx - (a + b) * k / 2 if track else cx - G.width(text) * k / 2
    c.set_source_rgb(*colour); G.draw(c, text, x, top + cap, size, track)
    return (b - a) * k


def sign(header, lines, scale=1.0, cap=None):
    w, h = round(W * scale), round(H * scale)
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(surf); c.scale(scale, scale)
    c.set_antialias(cairo.ANTIALIAS_BEST); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    c.set_source_rgb(1, 1, 1); c.paint()
    s = STYLES[header]; band = [v / 255 for v in s['band']]; head = [v / 255 for v in s['head']]
    c.set_source_rgb(*INK); rounded(c, 0, 0, W, H, 47); c.fill()
    c.set_source_rgb(1, 1, 1); rounded(c, 16, 16, W - 32, H - 32, 31); c.fill()
    c.set_source_rgb(*band); rounded(c, 38, 38, 1924, 515, 40); c.fill()
    if header == 'NOTICE':
        line(c, 'NOTICE', HEAD_CAP, HEAD_TOP, 1000, head, HEAD_TRACK)
    else:
        c.set_source_rgb(*head); c.move_to(362, 123); c.line_to(530, 463); c.line_to(194, 463); c.close_path(); c.fill()
        c.set_source_rgb(*band); rounded(c, 340, 234, 45, 138, 17); c.fill(); c.arc(362, 415, 28, 0, 2 * math.pi); c.fill()
        line(c, 'WARNING', HEAD_CAP, HEAD_TOP, 1197.5, head, HEAD_TRACK)
    # Body: all lines one size, as large as the width (1866) and the space under the band allow. Centre line y = 924.
    unit = max((lambda ab: (ab[1] - ab[0]) / G.cap)(G.ink(t, BODY_TRACK)) for t in lines)
    n = len(lines); cap = cap or min(1862 / unit, 300 if n > 1 else 366); step = cap * 1.498
    top = 924 - ((n - 1) * step + cap) / 2
    for i, t in enumerate(lines): line(c, t, cap, top + i * step, 1000, (0, 0, 0), BODY_TRACK)
    url_cap = 20.75; size = url_cap / (G.cap / G.upm); k = size / G.upm; a, b = G.ink('cgapindustries.com')
    c.set_source_rgb(*INK); G.draw(c, 'cgapindustries.com', 1954.5 - b * k, 1310, size)
    buf = np.frombuffer(surf.get_data(), np.uint8).reshape(h, surf.get_stride() // 4, 4)[:, :w, :3][:, :, ::-1]
    return Image.fromarray(buf.copy())


HEAD_CAP, HEAD_TOP, HEAD_TRACK, BODY_TRACK = 294, 147.6, 73, 0

if __name__ == '__main__':
    pass

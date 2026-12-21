#!/usr/bin/env python3
"""Turn a line of text into an SVG of handwriting paths, one path per letter.

    python3 _tools/make_handwriting.py "The Healthy Growth Equation" eq-title

Writes _tools/partials/<name>.svg. The page animates each letter being written
(see studio.css .hw and home.js). Font: Hedvig Letters Serif (SIL Open Font License). Use | for a line break;
lines are centred.
"""
import pathlib, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen

ROOT = pathlib.Path(__file__).resolve().parent
font = TTFont(ROOT / 'fonts' / 'HedvigLettersSerif-Regular.ttf')
gs, cmap, hmtx = font.getGlyphSet(), font.getBestCmap(), font['hmtx']
text, name = sys.argv[1], sys.argv[2]
upm = font['head'].unitsPerEm
paths, bp = [], BoundsPen(gs)
lines = text.split('|')
lh = upm * 1.12
def width(line):
    return sum(hmtx[cmap[ord(c)]][0] for c in line if ord(c) in cmap)
maxw = max(width(l) for l in lines)
for li, line in enumerate(lines):
    x, y = (maxw - width(line)) / 2, li * lh
    for ch in line:
        g = cmap.get(ord(ch))
        if g is None:
            continue
        if ch != ' ':
            pen = SVGPathPen(gs)
            gs[g].draw(TransformPen(pen, (1, 0, 0, -1, x, y)))
            d = pen.getCommands()
            if d:
                paths.append(d)
            gs[g].draw(TransformPen(bp, (1, 0, 0, -1, x, y)))
        x += hmtx[g][0]
text = text.replace('|', ' ')
x0, y0, x1, y1 = bp.bounds
pad = 40
vb = f'{x0 - pad:.0f} {y0 - pad:.0f} {x1 - x0 + 2 * pad:.0f} {y1 - y0 + 2 * pad:.0f}'
body = "".join(f"<path d=\"{d}\" pathLength=\"1\" style=\"--i:{i}\"/>" for i, d in enumerate(paths))
svg = (f'<svg class="hw" viewBox="{vb}" role="img" aria-label="{text}" preserveAspectRatio="xMidYMid meet">'
       f'<g class="hw-ink">{body}</g></svg>')
(ROOT / 'partials' / f'{name}.svg').write_text(svg)
print(name, len(paths), 'letters, viewBox', vb, len(svg), 'bytes')

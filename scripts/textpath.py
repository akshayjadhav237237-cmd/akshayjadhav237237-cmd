"""Text -> SVG path outlines, shaped with HarfBuzz (kerning, ligatures).

Converting type to outlines means the README's SVGs render with the exact
fonts everywhere: GitHub serves images under a strict CSP, so web fonts
inside an <img> SVG are not reliable.
"""
import io, os, urllib.request
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONT_URLS = {
    "display": "https://raw.githubusercontent.com/google/fonts/main/ofl/spacegrotesk/SpaceGrotesk%5Bwght%5D.ttf",
    "body": "https://raw.githubusercontent.com/google/fonts/main/ofl/inter/Inter%5Bopsz,wght%5D.ttf",
    "mono": "https://raw.githubusercontent.com/google/fonts/main/ofl/jetbrainsmono/JetBrainsMono%5Bwght%5D.ttf",
}


def _num(v):
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


class Type:
    def __init__(self, cache_dir):
        self.cache_dir = cache_dir
        os.makedirs(cache_dir, exist_ok=True)
        self._fonts = {}
        self._defs = {}

    # ---- glyph reuse: each glyph outline is defined once per SVG and placed with <use>
    def begin(self):
        self._defs = {}

    def defs(self):
        return "".join(self._defs.values())

    def uses(self, text, family="body", weight=400, size=16, x=0, y=0, anchor="start", tracking=0.0, fill=None):
        tt, gs, upem, infos, pos = self._shape(text, family, weight)
        s = size / upem
        w = self.width(text, family, weight, size, tracking)
        x0 = x - (w if anchor == "end" else w / 2 if anchor == "middle" else 0)
        out, cx = [], 0.0
        for info, p in zip(infos, pos):
            gid = f"{family[0]}{weight}-{info.codepoint}"
            if gid not in self._defs:
                pen = SVGPathPen(gs, ntos=lambda v: str(round(v)))
                gs[tt.getGlyphName(info.codepoint)].draw(pen)
                d = pen.getCommands()
                self._defs[gid] = f'<path id="{gid}" d="{d}"/>' if d else ""
            if self._defs[gid]:
                ox = x0 + (cx + p.x_offset) * s
                oy = y - p.y_offset * s
                out.append(f'<use xlink:href="#{gid}" transform="matrix({s:.5f} 0 0 {-s:.5f} {_num(ox)} {_num(oy)})"/>')
            cx += p.x_advance + tracking * size / s
        f = f' fill="{fill}"' if fill else ""
        return f'<g{f}>{"".join(out)}</g>', w

    def _file(self, family):
        path = os.path.join(self.cache_dir, family + ".ttf")
        if not os.path.exists(path):
            urllib.request.urlretrieve(FONT_URLS[family], path)
        return path

    def _font(self, family, weight):
        key = (family, weight)
        if key not in self._fonts:
            tt = TTFont(self._file(family))
            axes = {"wght": weight}
            if family == "body":
                axes["opsz"] = 14
            tt = instancer.instantiateVariableFont(tt, axes)
            buf = io.BytesIO(); tt.save(buf)
            hbfont = hb.Font(hb.Face(buf.getvalue()))
            self._fonts[key] = (tt, tt.getGlyphSet(), hbfont, tt["head"].unitsPerEm)
        return self._fonts[key]

    def _shape(self, text, family, weight):
        tt, gs, hbfont, upem = self._font(family, weight)
        buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
        hb.shape(hbfont, buf, {"kern": True, "liga": True})
        for info in buf.glyph_infos:
            if info.codepoint == 0:
                raise ValueError(f"missing glyph in {family}: {text!r}")
        return tt, gs, upem, buf.glyph_infos, buf.glyph_positions

    def width(self, text, family="body", weight=400, size=16, tracking=0.0):
        _, _, upem, infos, pos = self._shape(text, family, weight)
        adv = sum(p.x_advance for p in pos) * size / upem
        return adv + tracking * size * max(len(infos) - 1, 0)

    def path(self, text, family="body", weight=400, size=16, x=0, y=0, anchor="start", tracking=0.0):
        """Returns (d, width). Baseline at y. tracking is in em."""
        tt, gs, upem, infos, pos = self._shape(text, family, weight)
        s = size / upem
        w = self.width(text, family, weight, size, tracking)
        x0 = x - (w if anchor == "end" else w / 2 if anchor == "middle" else 0)
        pen = SVGPathPen(gs, ntos=_num)
        cx = 0.0
        for info, p in zip(infos, pos):
            name = tt.getGlyphName(info.codepoint)
            ox = x0 + (cx + p.x_offset) * s
            oy = y - p.y_offset * s
            gs[name].draw(TransformPen(pen, (s, 0, 0, -s, ox, oy)))
            cx += p.x_advance + tracking * size / s
        return pen.getCommands(), w

    def wrap(self, text, maxw, family="body", weight=400, size=16):
        lines, cur = [], ""
        for word in text.split():
            trial = (cur + " " + word).strip()
            if self.width(trial, family, weight, size) <= maxw or not cur:
                cur = trial
            else:
                lines.append(cur); cur = word
        if cur:
            lines.append(cur)
        return lines

"""Minimal BPMN 2.0 drawing primitives on top of Pillow.

Only the element set needed for academic process models: pools (including
black-box pools), lanes, tasks, XOR/AND/event-based gateways, start /
intermediate / end events with message and timer markers, sequence flows with
orthogonal routing and message flows.

Every helper takes absolute canvas coordinates so callers keep full control of
the layout; nothing here does automatic placement.
"""

from PIL import Image, ImageDraw, ImageFont

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"{FONT_DIR}/{name}", size)


INK = (26, 42, 64)
INK_SOFT = (90, 104, 124)
BAND = (240, 243, 247)
WHITE = (255, 255, 255)


class Canvas:
    def __init__(self, width, height, scale=2):
        self.scale = scale
        self.w, self.h = width, height
        self.img = Image.new("RGB", (width * scale, height * scale), WHITE)
        self.d = ImageDraw.Draw(self.img)

    # -- geometry helpers ---------------------------------------------------
    def _s(self, v):
        return v * self.scale

    def _box(self, x0, y0, x1, y1):
        return [self._s(x0), self._s(y0), self._s(x1), self._s(y1)]

    def _pts(self, pts):
        return [(self._s(x), self._s(y)) for x, y in pts]

    # -- text ---------------------------------------------------------------
    def _wrap(self, text, fnt, max_width):
        words, lines, cur = text.split(), [], ""
        for w in words:
            trial = f"{cur} {w}".strip()
            if self.d.textlength(trial, font=fnt) <= self._s(max_width) or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        return lines

    def text(self, x, y, s, size=15, bold=False, color=INK, anchor="mm", max_width=None):
        fnt = font(self._s(size), bold)
        lines = self._wrap(s, fnt, max_width) if max_width else s.split("\n")
        lh = self._s(size * 1.32)
        total = lh * len(lines)
        top = self._s(y) - total / 2 + lh / 2
        for i, line in enumerate(lines):
            self.d.text((self._s(x), top + i * lh), line, font=fnt, fill=color, anchor=anchor)

    def text_rotated(self, cx, cy, s, size=15, bold=True, color=INK):
        fnt = font(self._s(size), bold)
        w = int(self.d.textlength(s, font=fnt)) + self._s(20)
        h = self._s(size * 1.6)
        tile = Image.new("RGBA", (w, int(h)), (0, 0, 0, 0))
        ImageDraw.Draw(tile).text((w / 2, h / 2), s, font=fnt, fill=color, anchor="mm")
        tile = tile.rotate(90, expand=True)
        self.img.paste(tile, (int(self._s(cx) - tile.width / 2), int(self._s(cy) - tile.height / 2)), tile)

    # -- containers ---------------------------------------------------------
    def pool(self, x0, y0, x1, y1, name, name_band=52, color=INK):
        """Expanded pool: outer border plus a vertical name band on the left."""
        self.d.rectangle(self._box(x0, y0, x1, y1), outline=color, width=self._s(2))
        self.d.rectangle(self._box(x0, y0, x0 + name_band, y1), fill=BAND, outline=color, width=self._s(2))
        self.text_rotated(x0 + name_band / 2, (y0 + y1) / 2, name, size=15, color=color)

    def blackbox_pool(self, x0, y0, x1, y1, name, color=INK):
        """Collapsed (black-box) pool: no internal detail, only the name band."""
        self.d.rectangle(self._box(x0, y0, x1, y1), fill=BAND, outline=color, width=self._s(2))
        self.text((x0 + x1) / 2, (y0 + y1) / 2, name, size=17, bold=True, color=color)

    def lane(self, x0, y0, x1, y1, name, name_band=104, color=INK, divider=True):
        if divider:
            self.d.rectangle(self._box(x0, y0, x1, y1), outline=color, width=self._s(1))
        self.d.rectangle(self._box(x0, y0, x0 + name_band, y1), fill=BAND, outline=color, width=self._s(1))
        self.text_rotated(x0 + name_band / 2, (y0 + y1) / 2, name, size=14, color=color)

    # -- flow objects -------------------------------------------------------
    def task(self, cx, cy, label, w=250, h=112, fill=WHITE, outline=INK, marker=None):
        x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
        self.d.rounded_rectangle(self._box(x0, y0, x1, y1), radius=self._s(12),
                                 fill=fill, outline=outline, width=self._s(2))
        if marker == "user":
            self._user_marker(x0 + 12, y0 + 12)
        elif marker == "service":
            self._gear_marker(x0 + 12, y0 + 12)
        self.text(cx, cy, label, size=15, max_width=w - 28)
        return (x0, y0, x1, y1)

    def _user_marker(self, x, y):
        self.d.ellipse(self._box(x + 5, y + 1, x + 13, y + 9), outline=INK, width=self._s(1))
        self.d.arc(self._box(x + 1, y + 8, x + 17, y + 20), 180, 360, fill=INK, width=self._s(1))

    def _gear_marker(self, x, y):
        self.d.ellipse(self._box(x + 2, y + 2, x + 16, y + 16), outline=INK, width=self._s(1))
        self.d.ellipse(self._box(x + 7, y + 7, x + 11, y + 11), outline=INK, width=self._s(1))

    def gateway(self, cx, cy, kind="xor", label=None, r=42, outline=INK, label_dy=68):
        pts = [(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)]
        self.d.polygon(self._pts(pts), fill=WHITE, outline=outline)
        self.d.line(self._pts(pts + [pts[0]]), fill=outline, width=self._s(2))
        k = r * 0.42
        if kind == "xor":
            self.d.line(self._pts([(cx - k, cy - k), (cx + k, cy + k)]), fill=outline, width=self._s(3))
            self.d.line(self._pts([(cx - k, cy + k), (cx + k, cy - k)]), fill=outline, width=self._s(3))
        elif kind == "and":
            self.d.line(self._pts([(cx, cy - k * 1.3), (cx, cy + k * 1.3)]), fill=outline, width=self._s(3))
            self.d.line(self._pts([(cx - k * 1.3, cy), (cx + k * 1.3, cy)]), fill=outline, width=self._s(3))
        elif kind == "event":
            self.d.ellipse(self._box(cx - k * 1.6, cy - k * 1.6, cx + k * 1.6, cy + k * 1.6),
                           outline=outline, width=self._s(2))
            self.d.ellipse(self._box(cx - k * 1.2, cy - k * 1.2, cx + k * 1.2, cy + k * 1.2),
                           outline=outline, width=self._s(2))
            p = k * 0.85
            pent = [(cx, cy - p), (cx + p, cy - p * 0.3), (cx + p * 0.62, cy + p * 0.8),
                    (cx - p * 0.62, cy + p * 0.8), (cx - p, cy - p * 0.3)]
            self.d.line(self._pts(pent + [pent[0]]), fill=outline, width=self._s(2))
        if label:
            self.text(cx, cy + label_dy, label, size=14, color=INK_SOFT, max_width=210)

    def event(self, cx, cy, kind="start", marker=None, label=None, r=30, outline=INK,
              label_dy=54, fill=WHITE):
        widths = {"start": 2, "intermediate": 2, "end": 5}
        self.d.ellipse(self._box(cx - r, cy - r, cx + r, cy + r), fill=fill,
                       outline=outline, width=self._s(widths[kind]))
        if kind == "intermediate":
            self.d.ellipse(self._box(cx - r + 6, cy - r + 6, cx + r - 6, cy + r - 6),
                           outline=outline, width=self._s(2))
        if marker == "message":
            self._envelope(cx, cy, r * 0.5, outline)
        elif marker == "timer":
            self._clock(cx, cy, r * 0.52, outline)
        if label:
            self.text(cx, cy + label_dy, label, size=14, color=INK_SOFT, max_width=230)

    def _envelope(self, cx, cy, s, color):
        x0, y0, x1, y1 = cx - s, cy - s * 0.7, cx + s, cy + s * 0.7
        self.d.rectangle(self._box(x0, y0, x1, y1), outline=color, width=self._s(1))
        self.d.line(self._pts([(x0, y0), (cx, cy + s * 0.1), (x1, y0)]), fill=color, width=self._s(1))

    def _clock(self, cx, cy, s, color):
        self.d.ellipse(self._box(cx - s, cy - s, cx + s, cy + s), outline=color, width=self._s(1))
        self.d.line(self._pts([(cx, cy), (cx, cy - s * 0.68)]), fill=color, width=self._s(1))
        self.d.line(self._pts([(cx, cy), (cx + s * 0.5, cy + s * 0.28)]), fill=color, width=self._s(1))

    # -- connectors ---------------------------------------------------------
    def _arrowhead(self, p_from, p_to, color, filled=True, size=13):
        import math
        (x0, y0), (x1, y1) = p_from, p_to
        ang = math.atan2(y1 - y0, x1 - x0)
        left = (x1 - size * math.cos(ang - 0.42), y1 - size * math.sin(ang - 0.42))
        right = (x1 - size * math.cos(ang + 0.42), y1 - size * math.sin(ang + 0.42))
        if filled:
            self.d.polygon(self._pts([(x1, y1), left, right]), fill=color)
        else:
            self.d.line(self._pts([left, (x1, y1), right]), fill=color, width=self._s(2))

    def flow(self, points, color=INK, label=None, label_at=None, label_size=14, width=2):
        self.d.line(self._pts(points), fill=color, width=self._s(width), joint="curve")
        self._arrowhead(points[-2], points[-1], color)
        if label:
            lx, ly = label_at if label_at else points[len(points) // 2]
            fnt = font(self._s(label_size), True)
            tw = self.d.textlength(label, font=fnt)
            pad = self._s(6)
            self.d.rectangle([self._s(lx) - tw / 2 - pad, self._s(ly) - self._s(label_size * 0.82),
                              self._s(lx) + tw / 2 + pad, self._s(ly) + self._s(label_size * 0.82)],
                             fill=WHITE)
            self.d.text((self._s(lx), self._s(ly)), label, font=fnt, fill=color, anchor="mm")

    def message_flow(self, points, color=INK_SOFT, label=None, label_at=None, dash=14, gap=10):
        for (x0, y0), (x1, y1) in zip(points, points[1:]):
            self._dashed(x0, y0, x1, y1, color, dash, gap)
        self.d.ellipse(self._box(points[0][0] - 5, points[0][1] - 5, points[0][0] + 5, points[0][1] + 5),
                       fill=WHITE, outline=color, width=self._s(2))
        self._arrowhead(points[-2], points[-1], color, filled=False)
        if label:
            lx, ly = label_at if label_at else points[len(points) // 2]
            fnt = font(self._s(13), False)
            tw = self.d.textlength(label, font=fnt)
            pad = self._s(6)
            self.d.rectangle([self._s(lx) - tw / 2 - pad, self._s(ly) - self._s(11),
                              self._s(lx) + tw / 2 + pad, self._s(ly) + self._s(11)], fill=WHITE)
            self.d.text((self._s(lx), self._s(ly)), label, font=fnt, fill=color, anchor="mm")

    def _dashed(self, x0, y0, x1, y1, color, dash, gap):
        import math
        dist = math.hypot(x1 - x0, y1 - y0)
        if dist == 0:
            return
        ux, uy = (x1 - x0) / dist, (y1 - y0) / dist
        pos = 0.0
        while pos < dist:
            end = min(pos + dash, dist)
            self.d.line(self._pts([(x0 + ux * pos, y0 + uy * pos), (x0 + ux * end, y0 + uy * end)]),
                        fill=color, width=self._s(2))
            pos = end + gap

    # -- page furniture -----------------------------------------------------
    def title(self, x, y, main, sub):
        self.text(x, y, main, size=30, bold=True, anchor="lm")
        self.text(x, y + 34, sub, size=15, color=INK_SOFT, anchor="lm")

    def legend(self, x, y, items):
        """Single-line legend rendered in its own reserved strip."""
        cur = x
        fnt = font(self._s(14))
        for i, item in enumerate(items):
            if i:
                self.d.text((self._s(cur), self._s(y)), "  |  ", font=fnt, fill=INK_SOFT, anchor="lm")
                cur += 26
            self.d.text((self._s(cur), self._s(y)), item, font=fnt, fill=INK_SOFT, anchor="lm")
            cur += self.d.textlength(item, font=fnt) / self.scale + 4

    def save(self, path):
        self.img.save(path, "PNG")
        return path

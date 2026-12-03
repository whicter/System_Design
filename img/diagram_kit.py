"""Icon kit for system design diagrams (the user's chosen style, 2026-12-02).

Usage:
    import sys; sys.path.insert(0, "<folder of this file>")
    from diagram_kit import Diagram
    d = Diagram(1160, 420, "One plain sentence that sums up the design")
    d.node(110, 150, "user", "User", "opens the page")
    d.node(330, 150, "gateway", "API gateway", "auth, rate limit")
    d.arrow("M158,150 L284,150")
    d.save("img/my-diagram.svg")

Icons are about 70 px wide and centered on (x, y). Leave about 50 px between an
icon's center and an arrow end, and start downward arrows at y + 80 (below the text).

Draw one flow that reads left to right, not separate rows.
Keep diagrams short, so one fits on the screen without scrolling: rows about 180 px
apart, first row at y = 75 (90 with a row title), height at most 55% of the width.
In the doc, also set a width: ![name|800](img/my-diagram.svg).
Examples: Inteview_Prep/2026-2027/Inteviews/Intuit_2026/img/ (sd1-architecture-small, sd2-flow, sd2-1/2/3-*, sd3-flow2)
"""
import math

BLUE, LIGHT, ORANGE = "#2F5D8C", "#EEF4FA", "#D9762B"


def _g(inner, color=BLUE, fill=LIGHT):
    return (f'<g fill="{fill}" stroke="{color}" stroke-width="2.6" '
            f'stroke-linecap="round" stroke-linejoin="round">{inner}</g>')


def _gear(outer, inner, teeth):
    points = []
    step = 2 * math.pi / teeth
    for i in range(teeth):
        for offset, radius in ((-0.30, inner), (-0.19, outer), (0.19, outer), (0.30, inner)):
            angle = (i + offset) * step
            points.append(f"{radius * math.cos(angle):.1f},{radius * math.sin(angle):.1f}")
    return " ".join(points)


_SERVER = ('<rect x="-32" y="-28" width="64" height="25" rx="5"/><rect x="-32" y="3" width="64" height="25" rx="5"/>'
           '<path d="M-20,-15.5 H2 M-20,15.5 H2 M19,-15.5 h0.1 M19,15.5 h0.1" stroke-width="4"/>')
_CYLINDER = '<path d="M-28,-22 V22 C-28,36 28,36 28,22 V-22"/><ellipse cx="0" cy="-22" rx="28" ry="10"/>'
_PERSON = '<circle cx="0" cy="-18" r="14"/><path d="M-28,32 C-28,-6 28,-6 28,32 Z"/>'

ICONS = {
    "user": _g(_PERSON),
    "reviewer": _g(_PERSON + '<path d="M-9,18 L-2,25 L11,11" fill="none"/>'),
    "apps": _g('<rect x="-34" y="-28" width="68" height="46" rx="5"/><path d="M-18,8 V-2 M0,8 V-14 M18,8 V-8 M0,18 V30 M-16,30 H16"/>'),
    "gateway": _g('<path d="M0,-32 L28,-21 V0 C28,18 14,28 0,34 C-14,28 -28,18 -28,0 V-21 Z"/><path d="M-11,1 L-3,9 L12,-8" fill="none"/>'),
    "lb": _g('<circle r="33"/><path d="M-19,0 H-5 M-5,0 L14,-15 M-5,0 H17 M-5,0 L14,15" fill="none"/><path d="M14,-15 h0.1 M17,0 h0.1 M14,15 h0.1" stroke-width="8"/>'),
    "server": _g(_SERVER),                      # one instance
    "servers": ('<g transform="translate(8,-8)">' + _g(_SERVER, "#B4C6D9", "#fff") + '</g>'
                '<g transform="translate(-4,4)">' + _g(_SERVER) + '</g>'),   # several instances
    "queue": _g('<rect x="-38" y="-18" width="76" height="36" rx="5"/><path d="M-19,-18 V18 M0,-18 V18 M19,-18 V18"/>'),
    "worker": _g(f'<polygon points="{_gear(34, 26, 8)}"/><circle r="11" fill="#fff"/>'),
    "db": _g(_CYLINDER + '<path d="M-28,-6 C-28,6 28,6 28,-6 M-28,9 C-28,21 28,21 28,9" fill="none"/>'),
    "cache": _g(_CYLINDER + '<path d="M4,-6 L-9,11 H8 L-4,26" fill="none"/>'),
    "vector": _g('<path d="M-30,-30 V30 H32" fill="none"/><path d="M-14,12 h0.1 M-4,2 h0.1 M-12,-6 h0.1 M18,-20 h0.1 M20,10 h0.1" stroke-width="9"/>'),
    "model": _g('<path d="M-24,-20 L22,-10 M-24,-20 L22,14 M-24,2 L22,-10 M-24,2 L22,14 M-24,24 L22,-10 M-24,24 L22,14" stroke-width="1.6"/>'
                '<circle cx="-24" cy="-20" r="8"/><circle cx="-24" cy="2" r="8"/><circle cx="-24" cy="24" r="8"/><circle cx="22" cy="-10" r="8"/><circle cx="22" cy="14" r="8"/>'),
    "clock": _g('<circle r="31"/><path d="M0,-18 V0 L13,9" fill="none"/>'),   # scheduler
    "alert": _g('<path d="M-26,18 C-18,8 -20,-4 -18,-12 C-14,-34 14,-34 18,-12 C20,-4 18,8 26,18 Z"/><path d="M-7,25 C-4,32 4,32 7,25" fill="none"/>'),
    "archive": _g('<rect x="-32" y="-24" width="64" height="16" rx="4"/><path d="M-27,-8 H27 V26 H-27 Z M-8,4 H8"/>'),  # batch job, files
    "llm": _g('<path d="M-28,28 C-48,28 -48,2 -27,2 C-28,-24 4,-34 15,-14 C34,-22 46,0 35,8 C48,14 42,28 29,28 Z"/>'
              f'<path d="M0,-8 L4,5 L17,9 L4,13 L0,26 L-4,13 L-17,9 L-4,5 Z" fill="{ORANGE}" stroke="none"/>', ORANGE, "#FDF3EA"),
    "cloud": _g('<path d="M-28,28 C-48,28 -48,2 -27,2 C-28,-24 4,-34 15,-14 C34,-22 46,0 35,8 C48,14 42,28 29,28 Z"/>'),  # outside provider
}


def _escape(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Diagram:
    def __init__(self, width, height, caption):
        self.width, self.height, self.caption, self.parts = width, height, caption, []

    def node(self, x, y, icon, title, *subtitles):
        self.parts.append(f'<g transform="translate({x},{y})">{ICONS[icon]}</g>')
        self.parts.append(f'<text x="{x}" y="{y + 53}" class="t">{_escape(title)}</text>')
        for i, subtitle in enumerate(subtitles):
            self.parts.append(f'<text x="{x}" y="{y + 70 + i * 16}" class="s">{_escape(subtitle)}</text>')

    def arrow(self, path, dashed=False):
        dash = ' stroke-dasharray="5 4"' if dashed else ''
        self.parts.append(f'<path d="{path}" class="arr"{dash}/>')

    def label(self, x, y, text, anchor="middle"):
        self.parts.append(f'<text x="{x}" y="{y}" class="l" style="text-anchor:{anchor}">{_escape(text)}</text>')

    def badge(self, x, y, letter):
        """Letter on an arrow, to show which request goes to which service."""
        self.parts.append(f'<circle cx="{x}" cy="{y}" r="12" fill="{BLUE}"/><text x="{x}" y="{y + 5}" '
                          f'style="font-size:14px;font-weight:700;fill:#fff;text-anchor:middle">{letter}</text>')

    def row_title(self, y, text, x=26):
        self.parts.append(f'<text x="{x}" y="{y}" style="font-size:15px;font-weight:600;fill:{BLUE}">{_escape(text)}</text>')

    def row_line(self, y):
        self.parts.append(f'<path d="M9,{y} H{self.width - 9}" stroke="#D5DEE8" stroke-width="1.4"/>')

    def save(self, path):
        w, h = self.width, self.height
        svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Helvetica Neue, Helvetica, Arial, sans-serif">',
               '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto"><path d="M0,0 L10,5 L0,10 L3,5 z" fill="#111"/></marker></defs>',
               '<style>.t{font-size:17px;fill:#111;text-anchor:middle}.s{font-size:13.5px;fill:#444;text-anchor:middle}.l{font-size:13.5px;fill:#111}.arr{stroke:#111;stroke-width:1.6;fill:none;marker-end:url(#a)}</style>',
               f'<rect width="{w}" height="{h}" fill="#fff"/><rect x="8" y="8" width="{w - 16}" height="{h - 50}" fill="none" stroke="#111" stroke-width="1.6"/>',
               *self.parts,
               f'<text x="{w / 2}" y="{h - 15}" class="t">{_escape(self.caption)}</text></svg>']
        with open(path, "w", encoding="utf-8") as output:
            output.write("\n".join(svg))

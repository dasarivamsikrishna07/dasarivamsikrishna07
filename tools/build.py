"""Generate the drafting-sheet SVGs used by the profile README.

Every asset shares one system: cream drafting paper, ink-navy linework,
a single signal-orange accent, a technical-drawing frame. Run:

    python tools/build.py

Output goes to ../assets. No third-party dependencies.
"""

from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"

# Night blueprint in suit colours. Contrast on PAPER: INK 15:1, INK_SOFT 6.4:1,
# ACCENT (crimson) 5.3:1, BLUE 5.0:1.
PAPER = "#0B1220"
GRID_MINOR = "#121B2C"
GRID_MAJOR = "#1B2740"
INK = "#DCE6F2"
INK_SOFT = "#8B98AD"
ACCENT = "#FF3B4E"
ACCENT_TEXT = "#FF5A6A"
BLUE = "#4A9EEA"  # steel blue sampled from the avatar suit, brightened
PANEL = "#1A2540"  # raised surface for headers and cards

MONO = "ui-monospace, 'SFMono-Regular', 'JetBrains Mono', Consolas, 'Liberation Mono', monospace"
SERIF = "Georgia, 'Iowan Old Style', 'Times New Roman', serif"

STYLE = f"""
  .mono {{ font-family: {MONO}; }}
  .serif {{ font-family: {SERIF}; }}
  .label {{ font-family: {MONO}; font-size: 13px; letter-spacing: 3px; fill: {INK_SOFT}; }}
  .tag {{ font-family: {MONO}; font-size: 13px; letter-spacing: 3px; fill: {ACCENT_TEXT}; }}
  .bob {{ animation: bob 3.2s ease-in-out infinite; }}
  @keyframes bob {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(6px); }} }}
  .flow {{ stroke-dasharray: 6 6; animation: march 1.2s linear infinite; }}
  .pulse {{ animation: pulse 2.4s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
  .draw {{ stroke-dasharray: 600; stroke-dashoffset: 600; animation: draw 2.2s ease-out .3s forwards; }}
  @keyframes march {{ to {{ stroke-dashoffset: -12; }} }}
  @keyframes pulse {{ 0%,100% {{ opacity: .25; transform: scale(.85); }} 50% {{ opacity: 1; transform: scale(1.15); }} }}
  @keyframes draw {{ to {{ stroke-dashoffset: 0; }} }}
  @media (prefers-reduced-motion: reduce) {{
    .flow, .pulse, .bob {{ animation: none; }}
    .draw {{ animation: none; stroke-dashoffset: 0; }}
    .motion {{ display: none; }}
  }}
"""


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(w: int, h: int, body: str, title: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">\n'
        f"<title>{esc(title)}</title>\n<style>{STYLE}</style>\n{body}\n</svg>\n"
    )


def paper(w: int, h: int, ticks: bool = True) -> str:
    """Drafting paper: grid, double frame and zone ticks along the edge."""
    p = [
        "<defs>",
        f'<pattern id="g" width="12" height="12" patternUnits="userSpaceOnUse">'
        f'<path d="M12 0H0V12" fill="none" stroke="{GRID_MINOR}" stroke-width="1"/></pattern>',
        f'<pattern id="G" width="60" height="60" patternUnits="userSpaceOnUse">'
        f'<rect width="60" height="60" fill="url(#g)"/>'
        f'<path d="M60 0H0V60" fill="none" stroke="{GRID_MAJOR}" stroke-width="1"/></pattern>',
        f'<marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M0 0L10 5L0 10z" fill="{INK}"/></marker>',
        "</defs>",
        f'<rect width="{w}" height="{h}" fill="{PAPER}"/>',
        f'<rect x="16" y="16" width="{w-32}" height="{h-32}" fill="url(#G)"/>',
        f'<rect x="10" y="10" width="{w-20}" height="{h-20}" fill="none" stroke="{INK}" stroke-width="2.5"/>',
        f'<rect x="16" y="16" width="{w-32}" height="{h-32}" fill="none" stroke="{INK}" stroke-width="1"/>',
    ]
    if ticks:
        cols = max(2, round((w - 32) / 200))
        step = (w - 32) / cols
        for i in range(1, cols):
            x = 16 + i * step
            p.append(f'<path d="M{x:.0f} 10V16M{x:.0f} {h-16}V{h-10}" stroke="{INK}" stroke-width="1"/>')
        for i in range(cols):
            x = 16 + (i + 0.5) * step
            p.append(f'<text x="{x:.0f}" y="{h-11.5}" class="mono" font-size="7" fill="{INK_SOFT}" text-anchor="middle">{i+1}</text>')
    return "\n".join(p)


def web(ax, ay, radius, a0, a1, spokes=7, rings=6, opacity=0.32):
    """An orb web anchored at (ax, ay), fanning from angle a0 to a1 (degrees).

    Spokes radiate from the anchor; each ring is a chain of strands that sag
    toward the anchor, which is what makes it read as silk, not a grid.
    """
    import math

    pts = []
    for i in range(spokes):
        a = math.radians(a0 + (a1 - a0) * i / (spokes - 1))
        pts.append((math.cos(a), math.sin(a)))
    g = [f'<g opacity="{opacity}" fill="none" stroke="{INK}" stroke-linecap="round">']
    for cx, cy in pts:
        g.append(f'<path d="M{ax} {ay}L{ax + cx * radius:.1f} {ay + cy * radius:.1f}" stroke-width="1.1"/>')
    for k in range(1, rings + 1):
        r = radius * (k / rings) ** 0.92
        d = []
        for i, (cx, cy) in enumerate(pts):
            x, y = ax + cx * r, ay + cy * r
            if i == 0:
                d.append(f"M{x:.1f} {y:.1f}")
                continue
            px, py = pts[i - 1]
            mx, my = ax + (px + cx) / 2 * r * 0.86, ay + (py + cy) / 2 * r * 0.86
            d.append(f"Q{mx:.1f} {my:.1f} {x:.1f} {y:.1f}")
        g.append(f'<path d="{" ".join(d)}" stroke-width="{0.8 if k < rings else 1.2}"/>')
    g.append("</g>")
    return "".join(g)


def node(x, y, w, h, num, label, accent=False):
    stroke = ACCENT if accent else INK
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{PAPER}" stroke="{stroke}" stroke-width="1.6"/>'
        f'<rect x="{x+4}" y="{y+4}" width="{w-8}" height="{h-8}" fill="none" stroke="{stroke}" stroke-width=".6" opacity=".5"/>'
        f'<text x="{x+12}" y="{y+18}" class="mono" font-size="12" fill="{ACCENT_TEXT}" letter-spacing="2">{num}</text>'
        f'<text x="{x+w/2}" y="{y+h/2+11}" class="mono" font-size="15" font-weight="700" fill="{INK}" '
        f'text-anchor="middle" letter-spacing="3">{label}</text>'
    )


# ---------------------------------------------------------------- hero

def hero() -> str:
    w, h = 1200, 460
    b = [paper(w, h)]
    b.append(web(1184, 16, 190, 90, 180, spokes=7, rings=7))
    b.append(web(16, 444, 150, 270, 360, spokes=6, rings=6, opacity=0.22))
    # a spider on a single thread, between the name and the schematic
    legs = "".join(
        f'<path d="M0 0Q{side * 9} {dy - 6} {side * 15} {dy + 4}" fill="none" stroke="{INK}" stroke-width="1.6"/>'
        for side in (-1, 1) for dy in (-6, -2, 2, 6)
    )
    b.append(
        f'<path d="M652 16V118" stroke="{INK}" stroke-width="1" opacity=".55"/>'
        f'<g transform="translate(652 130) scale(1.35)"><g class="bob">{legs}'
        f'<ellipse cx="0" cy="-2" rx="5" ry="6" fill="{ACCENT}"/>'
        f'<ellipse cx="0" cy="8" rx="6.5" ry="8" fill="{ACCENT}"/>'
        f'<path d="M-3 6L3 12M3 6L-3 12" stroke="{PAPER}" stroke-width="1.2"/></g></g>'
    )

    # Left: identity
    b.append(f'<text x="56" y="72" class="tag">SHEET 01 — PROFILE</text>')
    b.append(f'<text x="54" y="158" class="serif" font-size="66" font-weight="700" fill="{INK}">Vamsi Krishna</text>')
    b.append(f'<text x="54" y="232" class="serif" font-size="66" font-style="italic" fill="{ACCENT}">Dasari.</text>')
    b.append(f'<path class="draw" d="M56 252H600" stroke="{INK}" stroke-width="1.4" fill="none"/>')
    b.append(f'<path d="M56 246V258M600 246V258" stroke="{INK}" stroke-width="1"/>')
    b.append(f'<text x="58" y="284" class="mono" font-size="14" fill="{INK}" letter-spacing="3.5">AI ENGINEER · LLM SYSTEMS · DATA</text>')
    b.append(f'<text x="56" y="332" class="serif" font-size="21" font-style="italic" fill="{INK_SOFT}">I build AI systems you can measure,</text>')
    b.append(f'<text x="56" y="360" class="serif" font-size="21" font-style="italic" fill="{INK_SOFT}">and the tests that keep them honest.</text>')
    b.append(f'<circle cx="62" cy="406" r="4" fill="{ACCENT}" class="pulse"/>')
    b.append(f'<text x="76" y="410" class="label">NOW — LLM AGENTS FOR ENTERPRISE INTEGRATION</text>')

    # Right: the pipeline schematic  DATA -> RETRIEVE -> GENERATE -> EVALUATE -> GATE -> SHIP
    path = "M775 101H1075V221H775V296H960"
    b.append(f'<path d="{path}" fill="none" stroke="{INK}" stroke-width="1.4"/>')
    b.append(f'<path d="{path}" fill="none" stroke="{BLUE}" stroke-width="1.6" class="flow"/>')
    # feedback loop: evaluate -> data (dashed, upward)
    b.append(f'<path d="M742 196V126" fill="none" stroke="{INK_SOFT}" stroke-width="1.2" stroke-dasharray="3 4" marker-end="url(#ah)"/>')
    b.append(f'<text x="734" y="166" class="mono" font-size="12" fill="{INK_SOFT}" text-anchor="end">fail → fix</text>')
    # packet
    b.append(f'<g class="motion"><circle r="5" fill="{ACCENT}"><animateMotion dur="7s" repeatCount="indefinite" path="{path}"/></circle></g>')
    # edge annotations
    b.append(f'<text x="925" y="93" class="mono" font-size="12" fill="{INK_SOFT}" text-anchor="middle">chunks</text>')
    b.append(f'<text x="1087" y="166" class="mono" font-size="12" fill="{INK_SOFT}">context</text>')
    b.append(f'<text x="925" y="213" class="mono" font-size="12" fill="{INK_SOFT}" text-anchor="middle">answer</text>')
    b.append(f'<text x="787" y="266" class="mono" font-size="12" fill="{INK_SOFT}">score ≥ bar</text>')
    # nodes
    b.append(node(700, 76, 150, 50, "01", "DATA"))
    b.append(node(1000, 76, 150, 50, "02", "RETRIEVE"))
    b.append(node(1000, 196, 150, 50, "03", "GENERATE"))
    b.append(node(700, 196, 150, 50, "04", "EVALUATE", accent=True))
    # gate diamond + ship
    b.append(f'<path d="M870 280L886 296L870 312L854 296Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>')
    b.append(f'<text x="870" y="330" class="mono" font-size="11" fill="{INK_SOFT}" text-anchor="middle" letter-spacing="2">GATE</text>')
    b.append(f'<rect x="960" y="278" width="96" height="36" fill="{ACCENT}"/>')
    b.append(f'<text x="1008" y="301" class="mono" font-size="13" font-weight="700" fill="{PAPER}" text-anchor="middle" letter-spacing="3">SHIP</text>')
    b.append(f'<circle cx="1072" cy="296" r="5" fill="{ACCENT}" class="pulse"/>')

    # Title block (bottom right)
    tx, ty, tw, th = 784, 352, 384, 76
    b.append(f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>')
    b.append(f'<path d="M{tx} {ty+38}H{tx+tw}M{tx+128} {ty}V{ty+th}M{tx+256} {ty}V{ty+th}" stroke="{INK}" stroke-width=".8"/>')
    cells = [
        ("DRAWN BY", "V. K. DASARI", 0, 0), ("DWG NO.", "VKD-001", 1, 0), ("REV", "2026.12", 2, 0),
        ("BASE", "CHENNAI, IN", 0, 1), ("UNITS", "COMMITS", 1, 1), ("STATUS", "SHIPPING", 2, 1),
    ]
    for k, v, c, r in cells:
        x, y = tx + 10 + c * 128, ty + 14 + r * 38
        b.append(f'<text x="{x}" y="{y}" class="mono" font-size="12" fill="{INK_SOFT}" letter-spacing="1.5">{k}</text>')
        col = ACCENT_TEXT if v == "SHIPPING" else INK
        b.append(f'<text x="{x}" y="{y+17}" class="mono" font-size="13" font-weight="700" fill="{col}" letter-spacing="1">{v}</text>')

    return svg(w, h, "\n".join(b), "Vamsi Krishna Dasari — AI engineer, LLM systems and data. "
               "Schematic: data, retrieve, generate, evaluate, gate, ship.")


# ---------------------------------------------------------------- dividers

def divider(num: str, title: str) -> str:
    w, h = 1200, 64
    b = [f'<rect width="{w}" height="{h}" fill="{PAPER}"/>']
    y = 34
    label = f"{num} — {title}"
    lw = len(label) * 13.2 + 48
    x1, x2 = 600 - lw / 2, 600 + lw / 2
    b.append(f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">'
             f'<path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>')
    b.append(f'<path d="M24 {y-12}V{y+12}M{w-24} {y-12}V{y+12}" stroke="{INK}" stroke-width="1.2"/>')
    b.append(f'<path d="M30 {y}H{x1:.0f}" stroke="{INK}" stroke-width="1" marker-start="url(#a)"/>')
    b.append(f'<path d="M{x2:.0f} {y}H{w-30}" stroke="{INK}" stroke-width="1" marker-end="url(#a)"/>')
    b.append(f'<text x="600" y="{y+5}" class="mono" font-size="15" font-weight="700" fill="{INK}" '
             f'text-anchor="middle" letter-spacing="4"><tspan fill="{ACCENT_TEXT}">{num}</tspan> — {esc(title)}</text>')
    return svg(w, h, "\n".join(b), f"Section {num}: {title}")


# ---------------------------------------------------------------- project sheets

def stat(x, y, big, small):
    return (f'<text x="{x}" y="{y}" class="serif" font-size="38" font-weight="700" fill="{INK}">{esc(big)}</text>'
            f'<text x="{x+2}" y="{y+20}" class="mono" font-size="12" fill="{INK_SOFT}" letter-spacing="1.5">{esc(small)}</text>')


def sheet(num, tag, title, lines, stats, glyph, alt, note=None) -> str:
    w, h = 1200, 330
    b = [paper(w, h)]
    b.append(web(1184, 16, 110, 90, 180, spokes=6, rings=5, opacity=0.22))
    # sheet number column
    b.append(f'<text x="48" y="64" class="label">SHEET</text>')
    b.append(f'<text x="40" y="186" class="serif" font-size="132" font-weight="700" fill="none" stroke="{ACCENT}" stroke-width="1.6">{num}</text>')
    b.append(f'<path d="M230 40V290" stroke="{INK}" stroke-width="1"/>')
    # body
    b.append(f'<text x="262" y="64" class="tag">{esc(tag)}</text>')
    b.append(f'<text x="260" y="114" class="serif" font-size="42" font-weight="700" fill="{INK}">{esc(title)}</text>')
    for i, ln in enumerate(lines):
        b.append(f'<text x="262" y="{150 + i*26}" class="serif" font-size="18" fill="{INK_SOFT}">{esc(ln)}</text>')
    for i, (big, small) in enumerate(stats):
        b.append(stat(262 + i * 200, 262, big, small))
    if note:
        b.append(f'<text x="{w-48}" y="64" class="label" text-anchor="end">{esc(note)}</text>')
    b.append(f'<path d="M860 84V290" stroke="{INK}" stroke-width=".8" stroke-dasharray="2 4"/>')
    b.append(glyph)
    return svg(w, h, "\n".join(b), alt)


def glyph_gate():
    """Configs A/B/C travel to a release gate; C is blocked."""
    g = []
    gx = 1040
    g.append(f'<path d="M{gx} 96V276" stroke="{INK}" stroke-width="3"/>')
    g.append(f'<text x="{gx}" y="90" class="mono" font-size="12" fill="{INK_SOFT}" text-anchor="middle" letter-spacing="2">RELEASE GATE</text>')
    rows = [("A", "baseline", 130, INK_SOFT, None), ("B", "improved", 186, INK, "pass"), ("C", "regression", 242, ACCENT, "block")]
    for k, name, y, col, res in rows:
        g.append(f'<rect x="892" y="{y-15}" width="30" height="30" fill="{PAPER}" stroke="{col}" stroke-width="1.6"/>')
        g.append(f'<text x="907" y="{y+6}" class="serif" font-size="18" font-weight="700" fill="{col}" text-anchor="middle">{k}</text>')
        g.append(f'<text x="930" y="{y-20}" class="mono" font-size="11" fill="{INK_SOFT}">{name}</text>')
        if res == "pass":
            g.append(f'<path d="M926 {y}H1130" stroke="{INK}" stroke-width="1.4" class="flow" marker-end="url(#ah)"/>')
            g.append(f'<text x="1138" y="{y+5}" class="mono" font-size="13" font-weight="700" fill="{INK}">✓</text>')
        elif res == "block":
            g.append(f'<path d="M926 {y}H1030" stroke="{ACCENT}" stroke-width="1.4" class="flow"/>')
            g.append(f'<path d="M1050 {y-8}l16 16M1066 {y-8}l-16 16" stroke="{ACCENT}" stroke-width="2.4"/>')
            g.append(f'<text x="1076" y="{y+4}" class="mono" font-size="12" fill="{ACCENT_TEXT}" letter-spacing="1">BLOCKED</text>')
        else:
            g.append(f'<path d="M926 {y}H1030" stroke="{INK_SOFT}" stroke-width="1.2" stroke-dasharray="3 4"/>')
    return "\n".join(g)


def glyph_grid():
    """A spreadsheet with flagged cells being repaired."""
    g = []
    x0, y0, cw, ch, cols, rows = 900, 104, 54, 30, 5, 5
    g.append(f'<rect x="{x0}" y="{y0}" width="{cw*cols}" height="{ch}" fill="{PANEL}" stroke="{INK}" stroke-width="1"/>')
    for c, hd in enumerate(["id", "date", "email", "qty", "price"]):
        g.append(f'<text x="{x0+c*cw+8}" y="{y0+20}" class="mono" font-size="12" fill="{INK}">{hd}</text>')
    bad = {(1, 1), (2, 3), (3, 2), (4, 4)}
    for r in range(1, rows):
        for c in range(cols):
            x, y = x0 + c * cw, y0 + r * ch
            g.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="{PAPER}" stroke="{INK}" stroke-width=".7"/>')
            if (r, c) in bad:
                g.append(f'<rect x="{x+3}" y="{y+3}" width="{cw-6}" height="{ch-6}" fill="{ACCENT}" opacity=".18"/>')
                g.append(f'<circle cx="{x+cw-9}" cy="{y+9}" r="3.2" fill="{ACCENT}" class="pulse"/>')
                g.append(f'<path d="M{x+10} {y+15}h{cw-28}" stroke="{ACCENT}" stroke-width="2"/>')
            else:
                g.append(f'<path d="M{x+10} {y+15}h{cw-24}" stroke="{INK_SOFT}" stroke-width="2" opacity=".55"/>')
    g.append(f'<rect x="{x0}" y="{y0}" width="{cw*cols}" height="{ch*rows}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    g.append(f'<text x="{x0}" y="{y0+ch*rows+24}" class="mono" font-size="12" fill="{INK_SOFT}" letter-spacing="1.5">'
             f'DETECT → EXPLAIN → <tspan fill="{ACCENT_TEXT}">REPAIR</tspan> → UNDO</text>')
    return "\n".join(g)


def glyph_autograd():
    """A tiny computation graph: values flow forward, gradients flow back."""
    g = []
    nodes = {"x": (910, 130), "W": (910, 236), "@": (1006, 183), "ln": (1086, 183), "L": (1160, 183)}
    for a, b in [("x", "@"), ("W", "@"), ("@", "ln"), ("ln", "L")]:
        (x1, y1), (x2, y2) = nodes[a], nodes[b]
        g.append(f'<path d="M{x1+18} {y1}L{x2-18} {y2}" stroke="{INK}" stroke-width="1.4" class="flow" marker-end="url(#ah)"/>')
    for a, b in [("L", "ln"), ("ln", "@"), ("@", "W")]:
        (x1, y1), (x2, y2) = nodes[a], nodes[b]
        g.append(f'<path d="M{x1-16} {y1+14}Q{(x1+x2)/2} {max(y1, y2)+44} {x2+14} {y2+16}" fill="none" '
                 f'stroke="{ACCENT}" stroke-width="1.4" stroke-dasharray="4 4"/>')
    for k, (x, y) in nodes.items():
        g.append(f'<circle cx="{x}" cy="{y}" r="18" fill="{PANEL if k in "@ln" else PAPER}" stroke="{INK}" stroke-width="1.4"/>')
        g.append(f'<text x="{x}" y="{y+5}" class="mono" font-size="13" font-weight="700" fill="{INK}" text-anchor="middle">{esc(k)}</text>')
    g.append(f'<text x="900" y="96" class="mono" font-size="12" fill="{INK_SOFT}" letter-spacing="1.5">FORWARD →</text>')
    g.append(f'<text x="900" y="300" class="mono" font-size="12" fill="{ACCENT_TEXT}" letter-spacing="1.5">← BACKWARD · CHECKED VS PYTORCH</text>')
    return "\n".join(g)


def glyph_tree():
    """A repository tree with the files a bug report points to highlighted."""
    g = []
    rows = [(0, "django/", False), (1, "db/models/", False), (2, "query.py", True), (2, "sql/compiler.py", True),
            (1, "forms/", False), (1, "tests/", False), (2, "test_query.py", False)]
    x0, y0 = 900, 104
    g.append(f'<text x="{x0}" y="90" class="mono" font-size="12" fill="{INK_SOFT}" letter-spacing="1.5">BUG REPORT → LIKELY FILES</text>')
    for i, (depth, name, hit) in enumerate(rows):
        x, y = x0 + depth * 22, y0 + 14 + i * 26
        if depth:
            g.append(f'<path d="M{x-14} {y-18}V{y-4}H{x-4}" fill="none" stroke="{INK_SOFT}" stroke-width="1"/>')
        col = ACCENT_TEXT if hit else (INK_SOFT if name.startswith("test") or name == "tests/" else INK)
        g.append(f'<text x="{x}" y="{y}" class="mono" font-size="13" fill="{col}">{esc(name)}</text>')
        if hit:
            g.append(f'<circle cx="{x-8 if depth == 0 else x + len(name) * 8 + 10}" cy="{y-4}" r="3.4" fill="{ACCENT}" class="pulse"/>')
    return "\n".join(g)


def glyph_pages():
    """A fanned stack of lesson pages across three tracks."""
    g = []
    tracks = [("SYSTEM DESIGN", "78"), ("GATE CS · DS&AI", "245"), ("DSA", "639")]
    for i, (name, n) in enumerate(tracks):
        x, y, w, h = 900 + i * 18, 84 + i * 38, 232, 134
        front = i == len(tracks) - 1
        fill, txt = (PANEL, INK) if front else (PAPER, INK)
        g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="1.4"/>')
        g.append(f'<text x="{x+14}" y="{y+24}" class="mono" font-size="12" fill="{ACCENT_TEXT}" letter-spacing="2">{esc(name)}</text>')
        if front:
            g.append(f'<text x="{x+14}" y="{y+70}" class="serif" font-size="36" font-weight="700" fill="{txt}">{n}</text>')
            g.append(f'<text x="{x+92}" y="{y+70}" class="mono" font-size="12" fill="{txt}" opacity=".7">of 962 pages</text>')
            g.extend(f'<path d="M{x+14} {y+90+j*12}h{196 - j*40}" stroke="{txt}" stroke-width="2" opacity=".4"/>' for j in range(3))
        else:
            g.append(f'<text x="{x+w-14}" y="{y+25}" class="serif" font-size="18" font-weight="700" fill="{txt}" text-anchor="end">{n}</text>')
    return "\n".join(g)


# ---------------------------------------------------------------- revision block (footer)

def revisions() -> str:
    w, h = 1200, 272
    b = [paper(w, h, ticks=False)]
    b.append(f'<text x="48" y="58" class="tag">REVISION HISTORY</text>')
    x0, y0, rw = 48, 78, 1104
    widths = [70, 300, 734]
    heads = ["REV", "FOCUS", "WHAT CHANGED"]
    rows = [
        ("A", "Data analytics", "Power BI dashboards, SQL and pandas: reading the story in sales and loan data."),
        ("B", "Computer vision", "Flask + OpenCV DNN: real-time face, age and gender prediction from a webcam."),
        ("C", "LLM systems", "RAG, evaluation and release gates; agents that do real work. Current revision."),
    ]
    b.append(f'<rect x="{x0}" y="{y0}" width="{rw}" height="{32*4}" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>')
    b.append(f'<rect x="{x0}" y="{y0}" width="{rw}" height="32" fill="{PANEL}"/>')
    xs = [x0]
    for wd in widths[:-1]:
        xs.append(xs[-1] + wd)
    for x in xs[1:]:
        b.append(f'<path d="M{x} {y0}V{y0+128}" stroke="{INK}" stroke-width=".8"/>')
    for i in range(1, 4):
        b.append(f'<path d="M{x0} {y0+32*i}H{x0+rw}" stroke="{INK}" stroke-width=".8"/>')
    for x, hd in zip(xs, heads):
        b.append(f'<text x="{x+14}" y="{y0+21}" class="mono" font-size="11" font-weight="700" fill="{INK}" letter-spacing="2.5">{hd}</text>')
    for i, (rev, focus, what) in enumerate(rows):
        y = y0 + 32 * (i + 1) + 21
        cur = i == len(rows) - 1
        b.append(f'<text x="{xs[0]+24}" y="{y}" class="serif" font-size="16" font-weight="700" fill="{ACCENT if cur else INK}">{rev}</text>')
        b.append(f'<text x="{xs[1]+14}" y="{y}" class="mono" font-size="13" font-weight="700" fill="{INK}">{esc(focus)}</text>')
        b.append(f'<text x="{xs[2]+14}" y="{y}" class="serif" font-size="15" fill="{INK_SOFT}">{esc(what)}</text>')
    b.append(f'<circle cx="{x0+rw-18}" cy="{y0+32*3+16}" r="4.5" fill="{ACCENT}" class="pulse"/>')
    b.append(f'<text x="600" y="{h-30}" class="label" text-anchor="middle">END OF DRAWING · NEXT REVISION IN PROGRESS</text>')
    return svg(w, h, "\n".join(b), "Revision history: A, data analytics. B, computer vision. C, LLM systems (current).")


# ---------------------------------------------------------------- contact buttons

def button(label: str, detail: str, glyph: str) -> str:
    w, h = 340, 64
    b = [f'<rect width="{w}" height="{h}" fill="{PAPER}"/>',
         f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" fill="none" stroke="{INK}" stroke-width="1.6"/>',
         f'<rect x="6" y="6" width="{w-12}" height="{h-12}" fill="none" stroke="{INK}" stroke-width=".6" opacity=".45"/>',
         f'<rect x="6" y="6" width="52" height="{h-12}" fill="{ACCENT}"/>',
         f'<text x="32" y="{h/2+8}" class="mono" font-size="22" font-weight="700" fill="{PAPER}" text-anchor="middle">{glyph}</text>',
         f'<text x="74" y="28" class="mono" font-size="15" font-weight="700" fill="{INK}" letter-spacing="3">{esc(label)}</text>',
         f'<text x="74" y="47" class="mono" font-size="12" fill="{INK_SOFT}">{esc(detail)}</text>',
         f'<text x="{w-20}" y="{h/2+7}" class="mono" font-size="18" fill="{ACCENT}" text-anchor="end">↗</text>']
    return svg(w, h, "\n".join(b), f"{label}: {detail}")


def main() -> None:
    OUT.mkdir(exist_ok=True)
    files = {
        "hero.svg": hero(),
        "div-about.svg": divider("01", "ABOUT"),
        "div-work.svg": divider("02", "SELECTED WORK"),
        "div-lab.svg": divider("06", "CREATIVE LAB"),
        "div-builds.svg": divider("03", "SMALLER BUILDS"),
        "div-bom.svg": divider("04", "BILL OF MATERIALS"),
        "div-log.svg": divider("05", "FIELD LOG"),
        "sheet-ferrite.svg": sheet(
            "02", "RUST · DEEP LEARNING · FROM SCRATCH", "Ferrite",
            ["A deep learning framework written from scratch in Rust: tensor",
             "engine, autograd, a transformer language model and the GPT-2",
             "tokenizer. It runs OpenAI's GPT-2 with outputs matching HF."],
            [("45/45", "OPS MATCH PYTORCH"), ("124M", "GPT-2 RUNS IN RUST"), ("0", "ML LIBRARIES USED")],
            glyph_autograd(),
            "Ferrite: a deep learning framework from scratch in Rust. 45 of 45 operations match PyTorch, "
            "and it runs OpenAI's GPT-2 124M with outputs matching Hugging Face. No ML libraries."),
        "sheet-reposcope.svg": sheet(
            "03", "CODE SEARCH · RETRIEVAL · EVALUATION", "RepoScope",
            ["Reads a GitHub issue and ranks the files that need changing:",
             "an incremental code index with keyword + embedding search,",
             "measured on 140 real issues from SWE-bench Lite."],
            [("65%", "TOP-5 FILE ACCURACY"), ("140", "SWE-BENCH ISSUES"), ("42×", "FASTER RE-INDEX")],
            glyph_tree(),
            "RepoScope: ranks the files a GitHub issue needs changed. The right file is in the top 5 "
            "for 65 percent of 140 SWE-bench Lite issues, up from 11 percent; re-indexing is 42 times faster.",
            note="IN PROGRESS"),
        "sheet-ragops.svg": sheet(
            "04","RAG · EVALUATION · LLMOPS", "RAGOps Lab",
            ["A RAG assistant that confidently quotes last year's policy,",
             "and the labelled evaluation, grounded fix and CI release gate",
             "that catch it before it ships."],
            [("28", "LABELLED EVAL CASES"), ("3", "CONFIGS · A / B / C"), ("1", "RELEASE GATE IN CI")],
            glyph_gate(),
            "RAGOps Lab: RAG evaluation and LLMOps. 28 labelled evaluation cases, three configurations, "
            "a release gate in CI that blocks the regression."),
        "sheet-import-doctor.svg": sheet(
            "05", "DATA QUALITY · OFFLINE · DETERMINISTIC", "Import Doctor",
            ["Finds what's wrong in messy CSV, Excel, JSON and XML,",
             "explains it in plain language and repairs it reversibly.",
             "Nothing leaves the machine. No AI in the core."],
            [("342", "TESTS PASSING"), ("98%", "COVERAGE"), ("4", "FILE FORMATS")],
            glyph_grid(),
            "Import Doctor: offline data-quality engine. 342 tests, 98 percent coverage, four file formats."),
        "sheet-skillup.svg": sheet(
            "06", "LEARNING PLATFORM · STATIC · OFFLINE-FIRST", "SkillUp Arena",
            ["A study library built by one Python script: data structures",
             "and algorithms with runnable, tested solutions, GATE concepts",
             "with worked numericals, and system design."],
            [("639", "DSA PROBLEMS"), ("245", "GATE PAGES"), ("3,088", "PRACTICE QUESTIONS")],
            glyph_pages(),
            "SkillUp Arena: 962 generated lesson pages. 639 DSA problems, 245 GATE pages, 3,088 practice questions.",
            note="PRIVATE REPO"),
        "revisions.svg": revisions(),
        "btn-portfolio.svg": button("PORTFOLIO", "dasarivamsikrishna07.github.io", "~"),
        "btn-linkedin.svg": button("LINKEDIN", "in/vamsikrishna-dasari", "in"),
        "btn-email.svg": button("EMAIL", "dasarivamsikrishna07@gmail.com", "@"),
    }
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8")
        print(f"wrote assets/{name}")


if __name__ == "__main__":
    main()

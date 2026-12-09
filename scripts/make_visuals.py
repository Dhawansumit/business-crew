#!/usr/bin/env python3
"""Build the animated README visuals for the Business Crew repos.

    python3 scripts/make_visuals.py

Writes assets/hero.svg, demo.svg, steps.svg and crew.svg into each repo. Plain SVG with CSS
and SMIL animation, light/dark aware where it sits on the page, motion off for reduced-motion users.
"""
import os

HUB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(HUB)
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"


THEME = """
  svg { --bg:#ffffff; --panel:#f6f7fb; --ink:#171923; --muted:#5f6577; --line:#dfe2ea; --soft:#eef0f6; }
  @media (prefers-color-scheme: dark) {
    svg { --bg:#0d1117; --panel:#161b22; --ink:#e6edf3; --muted:#9aa3b2; --line:#30363d; --soft:#1c222b; } }
  @media (prefers-reduced-motion: reduce) { * { animation: none !important; } }
"""


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def gradient(gid, colors, x2="100%", y2="100%"):
    stops = "".join(f'<stop offset="{i / (len(colors) - 1):.2f}" stop-color="{c}"/>' for i, c in enumerate(colors))
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">{stops}</linearGradient>'


def icon(kind, x, y, size, color):
    s = size
    if kind == "camera":
        return (f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{s * .28}" fill="none" stroke="{color}" stroke-width="{s * .09}"/>'
                f'<circle cx="{x + s / 2}" cy="{y + s / 2}" r="{s * .22}" fill="none" stroke="{color}" stroke-width="{s * .09}"/>'
                f'<circle cx="{x + s * .76}" cy="{y + s * .24}" r="{s * .06}" fill="{color}"/>')
    if kind == "briefcase":
        return (f'<rect x="{x}" y="{y + s * .25}" width="{s}" height="{s * .68}" rx="{s * .12}" fill="none" stroke="{color}" stroke-width="{s * .09}"/>'
                f'<path d="M{x + s * .33},{y + s * .25} v-{s * .12} h{s * .34} v{s * .12}" fill="none" stroke="{color}" stroke-width="{s * .09}"/>'
                f'<line x1="{x}" y1="{y + s * .55}" x2="{x + s}" y2="{y + s * .55}" stroke="{color}" stroke-width="{s * .07}"/>')
    if kind == "play":
        return (f'<rect x="{x}" y="{y + s * .12}" width="{s}" height="{s * .76}" rx="{s * .22}" fill="none" stroke="{color}" stroke-width="{s * .09}"/>'
                f'<path d="M{x + s * .42},{y + s * .34} L{x + s * .68},{y + s * .5} L{x + s * .42},{y + s * .66} z" fill="{color}"/>')
    # spark (hub)
    cx, cy = x + s / 2, y + s / 2
    return (f'<path d="M{cx},{y} L{cx + s * .14},{cy - s * .14} L{x + s},{cy} L{cx + s * .14},{cy + s * .14} '
            f'L{cx},{y + s} L{cx - s * .14},{cy + s * .14} L{x},{cy} L{cx - s * .14},{cy - s * .14} z" fill="{color}"/>')


def fade_in(begin, dur, total, hold_to=0.97):
    """SMIL opacity animation: invisible until `begin`, fades in over 0.4s, holds, resets at the end of the loop."""
    a, b = begin / total, min((begin + 0.4) / total, hold_to - 0.001)
    return (f'<animate attributeName="opacity" dur="{total}s" repeatCount="indefinite" '
            f'values="0;0;1;1;0" keyTimes="0;{a:.4f};{b:.4f};{hold_to};1"/>')


def hero(spec):
    W, H = 1280, 440
    g = spec["grad"]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}" '
         f'role="img" aria-label="Business Crew {esc(spec["name"])}: {esc(spec["tagline"])}">',
         "<style>", THEME,
         ".orb{animation:float 9s ease-in-out infinite} .orb2{animation:float 11s ease-in-out infinite reverse}"
         "@keyframes float{0%,100%{transform:translate(0,0)}50%{transform:translate(18px,-14px)}}"
         ".blink{animation:blink 1s steps(2) infinite}@keyframes blink{50%{opacity:0}}",
         "</style><defs>", gradient("hg", g), gradient("hgt", g, "100%", "0"),
         '<radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff" stop-opacity=".35"/>'
         '<stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>',
         f'<clipPath id="card"><rect x="0" y="0" width="{W}" height="{H}" rx="26"/></clipPath>',
         '<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="70"/></filter></defs>',
         '<g clip-path="url(#card)">',
         f'<rect width="{W}" height="{H}" fill="#0c0d14"/>',
         '<g filter="url(#blur)">',
         f'<circle class="orb" cx="1000" cy="70" r="200" fill="{g[0]}" opacity=".55"/>',
         f'<circle class="orb2" cx="1190" cy="380" r="190" fill="{g[2]}" opacity=".6"/>',
         f'<circle class="orb" cx="720" cy="440" r="160" fill="{g[1]}" opacity=".4"/>',
         '</g>',
         # pill
         '<rect x="64" y="58" width="326" height="34" rx="17" fill="#ffffff" fill-opacity=".08" stroke="#ffffff" stroke-opacity=".18"/>',
         icon(spec["icon"], 80, 66, 18, "url(#hgt)"),
         '<text x="108" y="81" font-size="13" font-weight="700" fill="#e8e9f2" letter-spacing="1.6">CLAUDE SKILLS  ·  FREE  ·  ANY LANGUAGE</text>',
         '<text x="62" y="170" font-size="76" font-weight="850" fill="#ffffff" letter-spacing="-2">Business Crew</text>',
         f'<text x="66" y="222" font-size="40" font-weight="750" fill="url(#hgt)">{esc(spec.get("title2", "for " + spec["name"]))}</text>',
         f'<text x="66" y="270" font-size="21" fill="#d9dbe6">{esc(spec["tagline"])}</text>']
    # wrap subline
    sub = spec["sub"]
    words, lines, cur = sub.split(), [], ""
    for w in words:
        if len(cur) + len(w) > 62:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    for i, l in enumerate(lines):
        o.append(f'<text x="66" y="{302 + i * 24}" font-size="16" fill="#a7abbd">{esc(l)}</text>')
    # stats
    x = 66
    for big, small in spec["stats"]:
        o.append(f'<text x="{x}" y="{388}" font-size="34" font-weight="800" fill="#ffffff">{esc(big)}</text>')
        o.append(f'<text x="{x}" y="{410}" font-size="13" fill="#a7abbd">{esc(small)}</text>')
        x += 150
    o.append(MOCKS[spec["mock"]](spec))
    o.append("</g></svg>")
    return "\n".join(o)


def demo_static(spec):
    W, T = 1280, 14
    lines = spec["demo_lines"]
    H = 120 + len(lines) * 40 + 80
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Business Crew at work">',
         "<style>", THEME, ".caret{animation:blink 1s steps(2) infinite}@keyframes blink{50%{opacity:0}}</style>",
         "<defs>", gradient("dg", spec["grad"]), "</defs>",
         f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="#0d1017" stroke="#2a2f3a"/>',
         f'<rect x="1" y="1" width="{W - 2}" height="44" rx="18" fill="#161a23"/><rect x="1" y="30" width="{W - 2}" height="15" fill="#161a23"/>',
         '<circle cx="28" cy="23" r="7" fill="#ff5f57"/><circle cx="50" cy="23" r="7" fill="#febc2e"/><circle cx="72" cy="23" r="7" fill="#28c840"/>',
         f'<text x="{W / 2}" y="28" font-family="{FONT}" font-size="13" fill="#8b93a1" text-anchor="middle">Claude  \u2014  {esc(spec.get("demo_title", "Business Crew"))}</text>',
         f'<g font-family="{MONO}" font-size="15" style="white-space:pre" xml:space="preserve">']
    y = 50
    for i, (kind, text, col) in enumerate(lines):
        y += 40
        t0 = 0.4 + i * 1.0
        if kind == "you":
            body = f'<text x="36" y="{y}" fill="url(#dg)" font-weight="800">you</text><text x="86" y="{y}" fill="#fff">{esc(text)}</text>'
        elif kind == "crew":
            body = f'<text x="36" y="{y}" fill="#7d8597">crew</text><text x="86" y="{y}" fill="#9aa3b2">{esc(text)}</text>'
        elif kind == "head":
            body = f'<text x="86" y="{y}" fill="#ffffff" font-weight="700">{esc(text)}</text>'
        elif kind == "ok":
            body = (f'<text x="86" y="{y}" fill="{col}" font-weight="800">[ ok ]</text>'
                    f'<text x="160" y="{y}" fill="#d7dbe4">{esc(text)}</text>')
        else:
            body = f'<text x="86" y="{y}" fill="#9aa3b2">{esc(text)}</text>'
        o.append(f'<g opacity="0">{fade_in(t0, 0.4, T)}{body}</g>')
    y += 52
    tr = 0.4 + len(lines) * 1.0 + 0.3
    o.append(f'<g opacity="0">{fade_in(tr, 0.4, T)}<rect x="80" y="{y - 26}" width="{len(spec["ready"]) * 9.4 + 30}" height="38" rx="10" fill="url(#dg)"/>'
             f'<text x="96" y="{y - 1}" fill="#ffffff" font-weight="800">{esc(spec["ready"])}</text>'
             f'<rect class="caret" x="{len(spec["ready"]) * 9.4 + 120}" y="{y - 20}" width="9" height="20" fill="#ffffff"/></g>')
    o.append("</g></svg>")
    return "\n".join(o)


def steps(spec):
    W, H = 1280, 250
    T = 8
    cards = spec.get("steps_override") or [("1", "Install", "one command", "/plugin install ..."),
                                           ("2", "Set up once", "5 quick questions", "/crew"),
                                           ("3", "Just ask", "plain English works", spec["step3"]),
                                           ("4", "You post", "nothing goes out alone", spec["step4"])]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}" '
         'role="img" aria-label="Get started in four steps: install, set up once, ask, you post">',
         "<style>", THEME,
         ".card{fill:var(--panel);stroke:var(--line);stroke-width:1.4} .t{fill:var(--ink);font-size:21px;font-weight:750}"
         ".s{fill:var(--muted);font-size:14px} .c{font-family:" + MONO + ";font-size:13px;fill:var(--ink)} .chip{fill:var(--soft)}",
         "</style><defs>", gradient("sg", spec["grad"]), "</defs>"]
    cw, gap, x0 = 290, 26, 18
    for i, (n, title, sub, code) in enumerate(cards):
        x = x0 + i * (cw + gap)
        o.append(f'<rect class="card" x="{x}" y="20" width="{cw}" height="200" rx="20"/>')
        a, b, c = i / 4, (i + 0.85) / 4, (i + 1) / 4
        o.append(f'<rect x="{x}" y="20" width="{cw}" height="200" rx="20" fill="none" stroke="url(#sg)" stroke-width="3" opacity="0">'
                 f'<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" values="0;0;1;1;0;0" '
                 f'keyTimes="0;{max(a - 0.001, 0):.3f};{a + 0.02:.3f};{b:.3f};{c:.3f};1"/></rect>')
        o.append(f'<circle cx="{x + 44}" cy="68" r="24" fill="url(#sg)"/>'
                 f'<text x="{x + 44}" y="76" font-size="22" font-weight="800" fill="#fff" text-anchor="middle">{n}</text>'
                 f'<text class="t" x="{x + 24}" y="126">{esc(title)}</text>'
                 f'<text class="s" x="{x + 24}" y="150">{esc(sub)}</text>'
                 f'<rect class="chip" x="{x + 24}" y="168" width="{cw - 48}" height="34" rx="9"/>'
                 f'<text class="c" x="{x + 38}" y="190">{esc(code)}</text>')
        if i < 3:
            ax = x + cw + 4
            o.append(f'<path d="M{ax},120 l14,0 m-6,-6 l6,6 l-6,6" fill="none" stroke="var(--muted)" stroke-width="2.4" '
                     'stroke-linecap="round" stroke-linejoin="round"/>')
    o.append("</svg>")
    return "\n".join(o)


def crew(spec):
    W = 1280
    groups = spec["groups"]
    rows_max = max(len(items) for _, items in groups)
    H = 96 + rows_max * 84 + 20
    colw = (W - 36 - (len(groups) - 1) * 18) / len(groups)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}" '
         f'role="img" aria-label="The Business Crew skills, grouped by job">',
         "<style>", THEME,
         ".card{fill:var(--panel);stroke:var(--line);stroke-width:1.2} .n{fill:var(--ink);font-size:15.5px;font-weight:750;"
         "font-family:" + MONO + "} .d{fill:var(--muted);font-size:13.5px} .g{font-size:12px;font-weight:800;letter-spacing:1.8px}"
         ".shine{animation:shine 6s ease-in-out infinite}@keyframes shine{0%,100%{opacity:0}50%{opacity:.9}}",
         "</style><defs>", gradient("cg", spec["grad"]), "</defs>"]
    for gi, (gname, items) in enumerate(groups):
        x = 18 + gi * (colw + 18)
        o.append(f'<rect x="{x}" y="22" width="{colw}" height="6" rx="3" fill="url(#cg)"/>')
        o.append(f'<text class="g" x="{x}" y="62" fill="{spec["accent"]}">{esc(gname)}</text>')
        if not items[0][0][:1].isdigit():
            o.append(f'<text x="{x + colw}" y="62" font-size="12" fill="var(--muted)" text-anchor="end">{len(items)}</text>')
        for ii, (name, desc) in enumerate(items):
            y = 80 + ii * 84
            delay = (gi * 1.3 + ii * 0.6) % 6
            o.append(f'<rect class="card" x="{x}" y="{y}" width="{colw}" height="70" rx="14"/>')
            o.append(f'<rect class="shine" style="animation-delay:{delay:.1f}s" x="{x}" y="{y}" width="4" height="70" rx="2" fill="url(#cg)"/>')
            if name:
                label = name if (name[0].isdigit() or " " in name or spec.get("mock") == "formats") else "/" + name
                o.append(f'<text class="n" x="{x + 18}" y="{y + 30}">{esc(label)}</text>')
                o.append(f'<text class="d" x="{x + 18}" y="{y + 52}">{esc(desc)}</text>')
            else:
                o.append(f'<text class="d" x="{x + 18}" y="{y + 41}">{esc(desc)}</text>')
    o.append("</svg>")
    return "\n".join(o)


# ------------------------------------------------------------------ banner art

def _card(x, y, w, h, fill="#ffffff", r=16, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {extra}/>'


def mock_board(spec):
    """A sales board: deal cards travel from Lead to Won while the won total counts up."""
    T = 10
    cols = ["LEAD", "CONTACTED", "PROPOSAL", "WON"]
    x0, y0, cw, gap = 760, 70, 112, 12
    o = []
    for i, c in enumerate(cols):
        x = x0 + i * (cw + gap)
        o.append(_card(x, y0, cw, 300, "#ffffff", 14, 'fill-opacity=".08" stroke="#ffffff" stroke-opacity=".2"'))
        o.append(f'<text x="{x + cw / 2}" y="{y0 + 24}" font-size="11" font-weight="800" fill="#d9dbe6" '
                 f'text-anchor="middle" letter-spacing="1.2">{c}</text>')
    deals = [("Acme Builders", "#22c55e"), ("Green Cafe", "#38bdf8"), ("Sharma Dental", "#f59e0b")]
    for k, (name, col) in enumerate(deals):
        y = y0 + 44 + k * 70
        xs = [x0 + 8 + i * (cw + gap) for i in range(4)]
        start = 0.6 + k * 0.9
        values = ";".join(f"{v},{y}" for v in [xs[0], xs[0], xs[1], xs[1], xs[2], xs[2], xs[3], xs[3], xs[0]])
        kt = [0, start, start + 0.6, start + 2.0, start + 2.6, start + 4.0, start + 4.6, 9.7, 10]
        key_times = ";".join(f"{min(t / T, 1):.3f}" for t in kt)
        o.append(f'<g><animateTransform attributeName="transform" type="translate" dur="{T}s" repeatCount="indefinite" '
                 f'calcMode="spline" keySplines="{";".join(["0.4 0 0.2 1"] * 8)}" values="{values}" keyTimes="{key_times}"/>'
                 + _card(0, 0, cw - 16, 56, "#ffffff", 10)
                 + f'<rect x="0" y="0" width="5" height="56" rx="2" fill="{col}"/>'
                 + f'<text x="12" y="23" font-size="10" font-weight="800" fill="#1d2230">{esc(name)}</text>'
                 + f'<text x="12" y="42" font-size="10.5" font-weight="700" fill="{col}">{esc(spec["deal_values"][k])}</text></g>')
    o.append(_card(x0, y0 + 316, 4 * cw + 3 * gap, 44, "#ffffff", 12))
    o.append(f'<text x="{x0 + 18}" y="{y0 + 344}" font-size="14" font-weight="800" fill="#1d2230">Won this month</text>')
    for i, v in enumerate(spec["won_steps"]):
        o.append(f'<g opacity="0">{fade_in(1.2 + i * 1.6, 0.3, T)}<text x="{x0 + 4 * cw + 3 * gap - 18}" y="{y0 + 344}" '
                 f'font-size="16" font-weight="900" fill="#16a34a" text-anchor="end">{esc(v)}</text></g>')
    return "\n".join(o)


def mock_numbers(spec):
    """A break-even chart: monthly bars rise, the cash line climbs past zero, badges pop."""
    T = 10
    x0, y0, w, h = 790, 60, 420, 300
    o = [_card(x0, y0, w, h, "#ffffff", 18),
         f'<text x="{x0 + 22}" y="{y0 + 34}" font-size="14" font-weight="800" fill="#1d2230">Is the money there?</text>']
    base = y0 + 230
    bars = [40, 55, 70, 88, 104, 120, 138, 154]
    for i, bh in enumerate(bars):
        bx = x0 + 34 + i * 46
        o.append(f'<rect x="{bx}" y="{base - bh}" width="30" height="{bh}" rx="6" fill="url(#hg)" opacity="0">'
                 f'<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" values="0;0;1;1;0" '
                 f'keyTimes="0;{(0.4 + i * 0.35) / T:.3f};{(0.7 + i * 0.35) / T:.3f};0.97;1"/></rect>')
    zero = y0 + 170
    o.append(f'<line x1="{x0 + 24}" y1="{zero}" x2="{x0 + w - 24}" y2="{zero}" stroke="#9aa0b4" stroke-dasharray="5 5"/>')
    o.append(f'<text x="{x0 + w - 26}" y="{zero - 8}" font-size="10.5" fill="#6b7180" text-anchor="end">break-even</text>')
    pts = [(x0 + 49 + i * 46, zero + 40 - i * 18) for i in range(8)]
    path = "M" + " L".join(f"{x},{y}" for x, y in pts)
    o.append(f'<path d="{path}" fill="none" stroke="#16a34a" stroke-width="4" stroke-linecap="round" stroke-dasharray="420" '
             f'stroke-dashoffset="420"><animate attributeName="stroke-dashoffset" dur="{T}s" repeatCount="indefinite" '
             f'values="420;420;0;0;420" keyTimes="0;0.06;0.4;0.97;1"/></path>')
    for i, (label, value, col) in enumerate(spec["badges"]):
        bx = x0 + 22 + i * 134
        o.append(f'<g opacity="0">{fade_in(4.2 + i * 0.9, 0.3, T)}' + _card(bx, y0 + 248, 124, 40, col, 10)
                 + f'<text x="{bx + 10}" y="{y0 + 265}" font-size="9.5" font-weight="800" fill="#ffffff" opacity=".85" '
                 f'letter-spacing="1">{esc(label)}</text><text x="{bx + 10}" y="{y0 + 282}" font-size="13" font-weight="900" '
                 f'fill="#ffffff">{esc(value)}</text></g>')
    return "\n".join(o)


def mock_journey(spec):
    """Idea -> Validate -> Sell -> Customers, with a dot travelling the path and checkmarks appearing."""
    T = 8
    nodes = [("IDEA", "a business idea", 810, 110), ("VALIDATE", "price, numbers, offer", 1040, 150),
             ("SELL", "paying customers", 820, 270), ("FUND", "raise when it makes sense", 1050, 330)]
    path = "M880,140 C960,140 960,180 1040,180 C960,180 960,300 890,300 C960,300 980,360 1050,360"
    o = [f'<path id="jp" d="{path}" fill="none" stroke="#ffffff" stroke-opacity=".35" stroke-width="3" stroke-dasharray="8 8">'
         f'<animate attributeName="stroke-dashoffset" from="0" to="-32" dur="1s" repeatCount="indefinite"/></path>']
    for i, (title, sub, x, y) in enumerate(nodes):
        o.append(f'<g opacity="0">{fade_in(0.4 + i * 1.3, 0.3, T)}' + _card(x, y, 180, 62, "#ffffff", 14)
                 + f'<text x="{x + 16}" y="{y + 26}" font-size="12" font-weight="900" fill="#1d2230" letter-spacing="1.2">{title}</text>'
                 + f'<text x="{x + 16}" y="{y + 46}" font-size="12" fill="#5c6275">{esc(sub)}</text>'
                 + f'<circle cx="{x + 158}" cy="{y + 22}" r="10" fill="#22c55e"/><path d="M{x + 153},{y + 22} l4,4 l7,-8" '
                 f'stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round"/></g>')
    o.append('<circle r="8" fill="#fbbf24"><animateMotion dur="5s" repeatCount="indefinite"><mpath href="#jp"/></animateMotion></circle>')
    return "\n".join(o)


def mock_raise(spec):
    """Investor cards light up one by one while the raise bar fills toward the target."""
    T = 10
    x0, y0, w = 790, 58, 420
    o = [_card(x0, y0, w, 312, "#ffffff", 18),
         f'<text x="{x0 + 22}" y="{y0 + 34}" font-size="14" font-weight="800" fill="#1d2230">Your raise</text>',
         f'<text x="{x0 + w - 22}" y="{y0 + 34}" font-size="12" fill="#6b7180" text-anchor="end">{esc(spec["target"])} target</text>']
    for i, (name, stage, amount, col) in enumerate(spec["investors"]):
        y = y0 + 56 + i * 50
        o.append(f'<g opacity=".35"><animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" '
                 f'values=".35;.35;1;1;.35" keyTimes="0;{(0.8 + i * 1.5) / T:.3f};{(1.1 + i * 1.5) / T:.3f};0.97;1"/>'
                 + _card(x0 + 18, y, w - 36, 40, "#f4f5f9", 10)
                 + f'<circle cx="{x0 + 40}" cy="{y + 20}" r="8" fill="{col}"/>'
                 + f'<text x="{x0 + 58}" y="{y + 25}" font-size="12.5" font-weight="800" fill="#1d2230">{esc(name)}</text>'
                 + f'<text x="{x0 + 230}" y="{y + 25}" font-size="11.5" fill="#5c6275">{esc(stage)}</text>'
                 + f'<text x="{x0 + w - 32}" y="{y + 25}" font-size="12.5" font-weight="800" fill="{col}" '
                 f'text-anchor="end">{esc(amount)}</text></g>')
    by = y0 + 268
    o.append(f'<rect x="{x0 + 18}" y="{by}" width="{w - 36}" height="16" rx="8" fill="#e8e9f0"/>')
    o.append(f'<rect x="{x0 + 18}" y="{by}" width="0" height="16" rx="8" fill="url(#hg)"><animate attributeName="width" '
             f'dur="{T}s" repeatCount="indefinite" values="0;0;{(w - 36) * 0.4:.0f};{(w - 36) * 0.4:.0f};{(w - 36) * 0.75:.0f};'
             f'{(w - 36) * 0.75:.0f};{w - 36};{w - 36};0" keyTimes="0;0.1;0.2;0.25;0.4;0.45;0.6;0.97;1"/></rect>')
    o.append(f'<text x="{x0 + 18}" y="{by - 8}" font-size="11" font-weight="800" fill="#16a34a" letter-spacing="1">COMMITTED</text>')
    return "\n".join(o)


MOCKS = {"board": mock_board, "numbers": mock_numbers, "journey": mock_journey, "raise": mock_raise}


# ------------------------------------------------------------------ packs

PACKS = {
    "business-crew-validate": {
        "name": "Validate", "title2": "Validate", "grad": ("#0ea5e9", "#6366f1", "#22c55e"), "accent": "#4f46e5", "icon": "spark",
        "tagline": "Test the idea before you spend the money.",
        "sub": "What people already pay for, an honest review, simulated buyers, the price, the numbers and the offer.",
        "stats": [("9", "skills"), ("1", "business plan"), ("0", "API keys")],
        "mock": "numbers",
        "badges": [("PRICE", "4,999 / mo", "#4f46e5"), ("BREAK-EVEN", "month 4", "#16a34a"), ("CASH NEEDED", "84,190", "#0ea5e9")],
        "demo_title": "Business Crew Validate",
        "demo_lines": [("you", "price my website care plan for dental clinics", None),
                       ("crew", "clinics spend about 15,000 a month on this today (estimate, working shown)", None),
                       ("head", "LADDER  entry 3,750   standard 6,750   premium 10,500  per month", None),
                       ("ok", "range from a 40-buyer simulated panel: 1,600 to 5,500 (a rehearsal, not proof)", "#22c55e"),
                       ("ok", "margin 84% after direct costs, break-even 14 clients a month", "#22c55e"),
                       ("dim", "saved to plan/pricing.md for the business plan", None)],
        "ready": "PRICE SET. Lock it in, or adjust it?",
        "groups": [("FIND", [("biz-market", "what people pay for"), ("biz-panel", "sceptics + simulated buyers")]),
                   ("SHAPE", [("biz-pricing", "price from real spend"), ("biz-numbers", "break-even + cash"),
                              ("biz-offer", "an offer that passes")]),
                   ("BUILD", [("biz-brand", "name + checks"), ("biz-demo", "clickable demo")]),
                   ("LAUNCH", [("biz-launch", "day one + real-money test"), ("biz-plan", "one business plan")])],
        "steps_override": [("1", "Install", "one command", "/plugin install ..."), ("2", "Set up once", "what you sell, to whom", "/biz"),
                           ("3", "Test the idea", "step by step", "is my idea any good?"), ("4", "Get the plan", "PDF + next steps", "business-plan.pdf")],
    },
    "business-crew-sell": {
        "name": "Sell", "title2": "Sell", "grad": ("#16a34a", "#0ea5e9", "#f59e0b"), "accent": "#16a34a", "icon": "briefcase",
        "tagline": "Find customers. Follow up. Close.",
        "sub": "Leads from public sources, short honest pitches, a sales board, follow-ups, proposals and contracts.",
        "stats": [("8", "skills"), ("1", "sales board"), ("0", "API keys")],
        "mock": "board",
        "deal_values": ["12,00,000", "35,000", "60,000"],
        "won_steps": ["12,00,000", "12,35,000", "12,95,000"],
        "demo_title": "Business Crew Sell",
        "demo_lines": [("you", "who do I follow up with today?", None),
                       ("crew", "reading your sales board: 6 open deals", None),
                       ("head", "THEY REPLIED, YOUR MOVE   green-cafe: send the proposal", None),
                       ("ok", "follow up now   sharma-dental   follow-up 1 of 3 (draft ready, passes check)", "#22c55e"),
                       ("ok", "this month      likely 6,13,000   commit 12,00,000", "#22c55e"),
                       ("dim", "follow-up dates exported to your calendar", None)],
        "ready": "Draft the replies and follow-ups now?",
        "groups": [("FIND", [("biz-leads", "prospects that fit"), ("biz-pitch", "research + short email")]),
                   ("FOLLOW UP", [("biz-board", "deals + forecast"), ("biz-followup", "nudges + win-backs"),
                                  ("biz-objections", "honest answers")]),
                   ("CLOSE", [("biz-proposal", "priced, same day"), ("biz-contract", "plain-English draft")]),
                   ("GROW", [("biz-casestudy", "approved proof")])],
        "steps_override": [("1", "Install", "one command", "/plugin install ..."), ("2", "Set up once", "offer, sender details", "/biz"),
                           ("3", "Find + pitch", "drafts you approve", "find me 20 clinics"), ("4", "Close", "proposal + contract", "board: won")],
    },
    "business-crew": {
        "name": "Business Crew", "title2": "idea to income", "grad": ("#f59e0b", "#ef4444", "#8b5cf6"), "accent": "#ea580c", "icon": "spark",
        "tagline": "Your AI business team inside Claude.",
        "sub": "Test an idea, find customers, raise money when it makes sense. Honest numbers at every step.",
        "stats": [("28", "skills"), ("any", "currency"), ("0", "API keys")],
        "mock": "journey",
        "demo_title": "Business Crew",
        "demo_lines": [("you", "I want to start a website care business for clinics", None),
                       ("crew", "step 2 of 10: do buyers already spend money on this?", None),
                       ("head", "PROBLEMS RANKED  missed mobile bookings: 4,80,000 a year per clinic", None),
                       ("ok", "review panel (simulated): change first, add a 60-day results guarantee", "#22c55e"),
                       ("ok", "price 4,999 a month, break-even 14 clients, real test: 5 paid pilots", "#22c55e"),
                       ("dim", "business-plan.pdf written, next: biz-leads for your first 20 prospects", None)],
        "ready": "IDEA TESTED. Start finding customers now?",
        "groups": [("ACROSS", [("biz-start", "idea to plan, guided"), ("biz-week", "weekly review"),
                               ("biz", "profile + today")]),
                   ("VALIDATE", [("9 skills", "market, price, numbers"), ("", "offer, brand, launch, plan")]),
                   ("SELL", [("8 skills", "leads, pitch, board"), ("", "follow-ups, proposals, contracts")]),
                   ("FUND", [("8 skills", "model, deck, investors"), ("", "terms, data room, updates")])],
        "steps_override": [("1", "Install", "one command", "/plugin install ..."), ("2", "Set up once", "what you sell, to whom", "/biz"),
                           ("3", "Test + plan", "guided path", "biz-start"), ("4", "Sell", "drafts you approve", "biz-week")],
    },
}


PACKS["business-crew-fund"] = {
    "name": "Fund", "title2": "Fund", "grad": ("#8b5cf6", "#ec4899", "#f59e0b"), "accent": "#7c3aed", "icon": "spark",
    "tagline": "Raise money when it makes sense.",
    "sub": "Whether to raise, the model, the deck, the right investors, the terms and the updates after.",
    "stats": [("8", "skills"), ("1", "investor board"), ("0", "API keys")],
    "mock": "raise", "target": "2,00,00,000",
    "investors": [("Seedfund Partners", "term sheet", "1,00,00,000", "#7c3aed"),
                  ("Metro Angels", "committed", "40,00,000", "#16a34a"),
                  ("Northstar Ventures", "diligence", "60,00,000", "#0ea5e9"),
                  ("Founder friends", "committed", "20,00,000", "#f59e0b")],
    "demo_title": "Business Crew Fund",
    "demo_lines": [("you", "should I even raise money for this?", None),
                   ("crew", "reading your numbers: 52 clinics, revenue up 21% a month, 14 months of runway", None),
                   ("head", "VERDICT  not yet: raise in 4 months, after 100 paying clinics", None),
                   ("ok", "model: break-even month 10, lifetime value 13x the cost to win a clinic", "#22c55e"),
                   ("ok", "deck: 11 slides, every number traced to your plan", "#22c55e"),
                   ("dim", "term help is not legal advice: a lawyer reviews before you sign", None)],
    "ready": "Build the investor list now?",
    "groups": [("DECIDE", [("biz-raise", "raise, or not yet?")]),
               ("PROVE", [("biz-model", "market size + model"), ("biz-deck", "deck that checks out")]),
               ("REACH", [("biz-investors", "who fits, with sources"), ("biz-intro", "intros + outreach"),
                          ("biz-pitchprep", "practise the call")]),
               ("CLOSE", [("biz-close", "terms + data room"), ("biz-updates", "monthly updates")])],
    "steps_override": [("1", "Install", "one command", "/plugin install ..."), ("2", "Set up once", "what you sell, the stage", "/biz"),
                       ("3", "Decide + prove", "model and deck", "should I raise?"), ("4", "Reach", "drafts you approve", "investor board")],
}


def main():
    for repo, spec in PACKS.items():
        out = os.path.join(ROOT, repo, "assets")
        if not os.path.isdir(os.path.join(ROOT, repo)):
            continue
        os.makedirs(out, exist_ok=True)
        for name, fn in (("hero", hero), ("demo", demo_static), ("steps", steps), ("crew", crew)):
            with open(os.path.join(out, f"{name}.svg"), "w", encoding="utf-8") as fh:
                fh.write(fn(spec))
        print(f"wrote {repo}/assets: hero, demo, steps, crew")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Business Crew README art, in a business-report style: a cream page, serif headlines, number cards and a
chart drawn from real toolkit output, plus a timeline for each pack.

    python3 scripts/make_visuals.py

Writes assets/report.svg and assets/journey.svg into each Business Crew repo. Every element rests in its final
state, so the art reads correctly with motion off or in a still screenshot.
"""
import os

HUB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(HUB)
SERIF = "Georgia,'Times New Roman',serif"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
CREAM, INK, MUTED, RULE = "#faf6ee", "#1c1a17", "#6f675c", "#d9d0c1"
GREEN, RED, AMBER = "#15803d", "#b42318", "#b45309"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def fade(i, body):
    t0, t1 = 0.5 + i * 0.3, 0.9 + i * 0.3
    return (f'<g>{body}<animate attributeName="opacity" values="0;0;1" keyTimes="0;{t0 / t1:.3f};1" '
            f'dur="{t1}s" fill="freeze"/></g>')


def frame(cx, cy, cw, ch, title, note):
    return (f'<rect x="{cx - 24}" y="{cy - 34}" width="{cw + 48}" height="{ch + 86}" fill="#ffffff" stroke="{RULE}"/>'
            f'<text x="{cx}" y="{cy - 10}" font-family="{SANS}" font-size="12" font-weight="700" fill="{INK}" '
            f'letter-spacing="1">{esc(title)}</text>'
            f'<text x="{cx + cw}" y="{cy - 10}" font-family="{SANS}" font-size="11" fill="{MUTED}" text-anchor="end">'
            f'{esc(note)}</text>')


def line_chart(spec, accent, cx=840, cy=104, cw=376, ch=270):
    vals, lo, hi = spec["values"], spec["lo"], spec["hi"]
    n = len(vals)
    Y = lambda v: cy + ch - (v - lo) / (hi - lo) * ch
    X = lambda i: cx + 20 + i * (cw - 40) / (n - 1)
    o = [frame(cx, cy, cw, ch, spec["title"], spec["note"])]
    for v, lab in spec["gridlines"]:
        o.append(f'<line x1="{cx}" y1="{Y(v):.1f}" x2="{cx + cw}" y2="{Y(v):.1f}" stroke="{MUTED if v == 0 else RULE}"/>'
                 f'<text x="{cx - 6}" y="{Y(v) + 4:.1f}" font-family="{SANS}" font-size="10.5" fill="{MUTED}" '
                 f'text-anchor="end">{lab}</text>')
    for i, lab in spec["xlabels"]:
        o.append(f'<text x="{X(i):.1f}" y="{cy + ch + 18}" font-family="{SANS}" font-size="10.5" fill="{MUTED}" '
                 f'text-anchor="middle">{lab}</text>')
    pts = " L".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(vals))
    o.append(f'<path d="M{pts}" fill="none" stroke="{accent}" stroke-width="3" stroke-linejoin="round" '
             f'stroke-dasharray="1400"><animate attributeName="stroke-dashoffset" from="1400" to="0" dur="2.2s" '
             f'begin="0.4s" fill="freeze" calcMode="spline" keySplines="0.4 0 0.2 1"/></path>')
    for mark in spec["marks"]:
        i, text, color, side = mark[:4]
        dy = mark[4] if len(mark) > 4 else -12
        x, y = X(i), Y(vals[i])
        anchor = "end" if side == "left" else "start"
        dx = -10 if side == "left" else 10
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{color}"/>'
                 f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" font-family="{SANS}" font-size="11.5" fill="{color}" '
                 f'text-anchor="{anchor}">{esc(text)}</text>')
    return "\n".join(o)


def bar_chart(spec, accent, cx=840, cy=104, cw=376, ch=270):
    """Horizontal bars: label on the left, value at the end of the bar."""
    o = [frame(cx, cy, cw, ch, spec["title"], spec["note"])]
    rows = spec["rows"]
    top = max(v for _, v, _, _ in rows)
    bh = min(38, (ch - 20) / len(rows) - 14)
    for i, (label, v, shown, grey) in enumerate(rows):
        y = cy + 14 + i * (bh + 14)
        w = max(4, v / top * (cw - 196))
        color = "#c9c1b4" if grey else accent
        o.append(f'<text x="{cx}" y="{y + bh / 2 + 4:.1f}" font-family="{SANS}" font-size="12" fill="{INK}">{esc(label)}</text>')
        o.append(f'<rect x="{cx + 96}" y="{y:.1f}" width="{w:.1f}" height="{bh:.1f}" rx="3" fill="{color}">'
                 f'<animate attributeName="width" from="0" to="{w:.1f}" dur="1s" begin="{0.3 + i * 0.2:.1f}s" '
                 f'fill="freeze" calcMode="spline" keySplines="0.4 0 0.2 1"/></rect>')
        o.append(f'<text x="{cx + 104 + w:.1f}" y="{y + bh / 2 + 4:.1f}" font-family="{SANS}" font-size="12" '
                 f'font-weight="700" fill="{MUTED if grey else INK}">{esc(shown)}</text>')
    if spec.get("footnote"):
        o.append(f'<text x="{cx}" y="{cy + ch + 20}" font-family="{SANS}" font-size="11" fill="{MUTED}">{esc(spec["footnote"])}</text>')
    return "\n".join(o)


def banner(p):
    W, H = 1280, 490
    a = p["accent"]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         f'aria-label="{esc(p["label"])}: {esc(p["head"][0])} {esc(p["head"][1])}">',
         f'<rect width="{W}" height="{H}" fill="{CREAM}"/>', f'<rect width="{W}" height="8" fill="{a}"/>',
         f'<text x="62" y="138" font-family="{SERIF}" font-size="48" fill="{INK}">{esc(p["head"][0])}</text>',
         f'<text x="62" y="194" font-family="{SERIF}" font-size="48" font-style="italic" fill="{INK}">{esc(p["head"][1])}</text>',
         # the pack's name signs the page at the foot, like a report's masthead line, not as a label over the headline
         f'<line x1="64" y1="446" x2="{W - 64}" y2="446" stroke="{RULE}"/>',
         f'<text x="64" y="468" font-family="{SERIF}" font-size="15" font-style="italic" fill="{a}">{esc(p["label"])}</text>',
         f'<text x="{W - 64}" y="468" font-family="{SANS}" font-size="12.5" fill="{MUTED}" text-anchor="end">'
         f'{esc(p["kicker"])}  ·  free, MIT, no API keys</text>']
    for i, line in enumerate(p["sub"]):
        o.append(f'<text x="64" y="{244 + i * 26}" font-family="{SANS}" font-size="17" fill="{MUTED}">{esc(line)}</text>')
    for i, (lab, val, note, color) in enumerate(p["kpis"]):
        x = 64 + i * 200
        o.append(fade(i, f'<line x1="{x}" y1="318" x2="{x}" y2="402" stroke="{RULE}" stroke-width="2"/>'
                         f'<text x="{x + 16}" y="338" font-family="{SANS}" font-size="11" font-weight="700" fill="{MUTED}" '
                         f'letter-spacing="1.5">{esc(lab)}</text>'
                         f'<text x="{x + 16}" y="376" font-family="{SERIF}" font-size="30" fill="{color or INK}">{esc(val)}</text>'
                         f'<text x="{x + 16}" y="398" font-family="{SANS}" font-size="12.5" fill="{MUTED}">{esc(note)}</text>'))
    o.append(line_chart(p["chart"], a) if p["chart"]["kind"] == "line" else bar_chart(p["chart"], a))
    o.append("</svg>")
    return "\n".join(o)


def journey(p):
    W, H = 1280, 230
    steps = p["journey"]
    n = len(steps)
    pad = 80 if n <= 5 else 110
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         f'aria-label="{esc(p["label"])} timeline: ' + esc(", ".join(s[1] for s in steps)) + '">',
         f'<rect width="{W}" height="{H}" fill="{CREAM}"/>',
         f'<line x1="{pad}" y1="96" x2="{W - pad}" y2="96" stroke="{RULE}" stroke-width="2"/>']
    for i, (when, title, sub, color) in enumerate(steps):
        x = pad + i * (W - 2 * pad) / (n - 1)
        anchor = ("start" if i == 0 else ("end" if i == n - 1 else "middle")) if n <= 5 else "middle"
        c = color or p["accent"]
        o.append(f'<circle cx="{x:.0f}" cy="96" r="9" fill="{CREAM}" stroke="{c}" stroke-width="3"/>')
        o.append(f'<text x="{x:.0f}" y="62" font-family="{SANS}" font-size="12" font-weight="700" fill="{c}" '
                 f'letter-spacing="2" text-anchor="{anchor}">{esc(when)}</text>')
        o.append(f'<text x="{x:.0f}" y="138" font-family="{SERIF}" font-size="{22 if n <= 5 else 18}" fill="{INK}" '
                 f'text-anchor="{anchor}">{esc(title)}</text>')
        o.append(f'<text x="{x:.0f}" y="164" font-family="{SANS}" font-size="{13 if n <= 5 else 12}" fill="{MUTED}" '
                 f'text-anchor="{anchor}">{esc(sub)}</text>')
    o.append("</svg>")
    return "\n".join(o)


# Every number below is real output from biz.py (numbers, ladder, forecast, model) on a sample business.
HUB_CASH = [-76408, -97777, -113352, -122263, -123510, -115944, -98244, -68889, -26130, 32042, 107941, 204224]
FUND_CASH = [357976, 15246595, 15107536, 14882636, 14693895, 14543491, 14433796, 14367388, 14347069, 14375880,
             14457123, 14594379, 14791533, 15052791, 15382715, 15786244, 16268725, 16835948, 17494180, 18250200,
             19111342, 20085540, 21181376, 22408126, 23775824, 25295315, 26978323, 28837520, 30886603, 33140374,
             35614828, 38327252, 41296322, 44542218, 48086745, 51953458]

PACKS = {
    "business-crew": {
        "label": "Business Crew", "kicker": "Claude skills for founders", "accent": "#c2410c",
        "head": ("From idea to income,", "with the numbers to prove it."),
        "sub": ["Test the idea, price it, win customers, raise money when it makes sense.",
                "Twenty-eight skills inside Claude. You approve everything."],
        "kpis": [("PRICE", "₹4,999", "a month", None), ("PROFITABLE FROM", "Month 6", "at 15% growth", GREEN),
                 ("CASH NEEDED", "₹1,23,510", "lowest point", RED)],
        "chart": {"kind": "line", "title": "CASH, FIRST 12 MONTHS", "note": "from biz.py numbers", "values": HUB_CASH,
                  "lo": -140000, "hi": 220000, "gridlines": [(-100000, "-1L"), (0, "0"), (100000, "1L"), (200000, "2L")],
                  "xlabels": [(i, str(i + 1)) for i in range(12)],
                  "marks": [(4, "lowest point, month 5", RED, "right", 20), (9, "cash positive, month 10", GREEN, "left"),
                            (11, "", "#c2410c", "left")]},
        "journey": [("WEEK 1", "Test the idea", "market, panel, price, numbers", "#4338ca"),
                    ("WEEK 2", "Make the offer", "offer, demo, launch plan", "#4338ca"),
                    ("WEEK 3", "Win customers", "leads, pitch, follow-ups", GREEN),
                    ("MONTH 2", "Close and grow", "proposals, contracts, forecast", GREEN),
                    ("MONTH 6", "Raise, if it fits", "model, deck, investors", "#7c3aed")],
    },
    "business-crew-validate": {
        "label": "Business Crew Validate", "kicker": "Test it first", "accent": "#4338ca",
        "head": ("Know if it will sell,", "before you spend a rupee."),
        "sub": ["What buyers already pay, an honest panel, the right price,",
                "the break-even point and an offer people can say yes to."],
        "kpis": [("TODAY'S SPEND", "₹1,80,000", "a year, per clinic", None),
                 ("STANDARD PRICE", "₹6,750", "a month", "#4338ca"), ("THEY KEEP", "₹99,000", "a year", GREEN)],
        "chart": {"kind": "bar", "title": "PRICE LADDER", "note": "from biz.py ladder",
                  "rows": [("Spend today", 15000, "₹15,000 / mo", True), ("Entry", 3750, "₹3,750", False),
                           ("Standard", 6750, "₹6,750", False), ("Premium", 10500, "₹10,500", False)],
                  "footnote": "Each tier is clearly less than what the problem costs them now."},
        "journey": [("DAY 1", "Who pays", "biz-market", None), ("DAY 2", "Hard questions", "biz-panel", None),
                    ("DAY 3", "The price", "biz-pricing", None), ("DAY 3", "The money", "biz-numbers", None),
                    ("DAY 4", "The offer", "offer + demo", None), ("WEEK 2", "Real test", "biz-launch", None),
                    ("WEEK 2", "The plan", "biz-plan", None)],
    },
    "business-crew-sell": {
        "label": "Business Crew Sell", "kicker": "Win customers", "accent": GREEN,
        "head": ("Find them, follow up,", "and close, without the chaos."),
        "sub": ["Prospects from public sources, short honest emails, a sales board,",
                "follow-ups that stop on time, proposals and contracts the same day."],
        "kpis": [("REPLIES WAITING", "1", "answer today", AMBER), ("FOLLOW-UPS DUE", "1", "drafts ready", None),
                 ("LIKELY THIS MONTH", "₹10,12,500", "weighted by stage", GREEN)],
        "chart": {"kind": "bar", "title": "THIS MONTH'S FORECAST", "note": "from biz.py forecast",
                  "rows": [("Won", 1, "₹0", True), ("Commit", 1200000, "₹12,00,000", False),
                           ("Likely", 1012500, "₹10,12,500", False), ("Best case", 1395000, "₹13,95,000", False)],
                  "footnote": "Six open deals, each weighted by how far along it is."},
        "journey": [("MONDAY", "Find prospects", "biz-leads", None), ("MONDAY", "Research + email", "biz-pitch", None),
                    ("EVERY DAY", "Follow up", "biz-followup", None), ("AS NEEDED", "Answer pushback", "biz-objections", None),
                    ("AFTER A CALL", "Proposal", "biz-proposal", None), ("ON A YES", "Contract", "biz-contract", None)],
    },
    "business-crew-fund": {
        "label": "Business Crew Fund", "kicker": "Raise when it fits", "accent": "#7c3aed",
        "head": ("Raise money only", "when the numbers say so."),
        "sub": ["Whether to raise, the model, the deck, the right investors,",
                "the terms explained and the updates after."],
        "kpis": [("THE RAISE", "₹1.5 crore", "18+ months of runway", "#7c3aed"),
                 ("BREAK-EVEN", "Month 10", "and stays profitable", GREEN),
                 ("LIFETIME VALUE", "13.3x", "the cost to win a customer", None)],
        "chart": {"kind": "line", "title": "CASH, 36-MONTH MODEL", "note": "from biz.py model", "values": FUND_CASH,
                  "lo": 0, "hi": 56000000, "gridlines": [(0, "0"), (20000000, "2cr"), (40000000, "4cr")],
                  "xlabels": [(0, "1"), (11, "12"), (23, "24"), (35, "36")],
                  "marks": [(1, "raise lands, month 2", "#7c3aed", "right", -14), (9, "break-even, month 10", GREEN, "right", 22),
                            (35, "", "#7c3aed", "left")]},
        "journey": [("FIRST", "Raise at all?", "biz-raise", None), ("THEN", "Model + deck", "model + deck", None),
                    ("THEN", "Who fits", "biz-investors", None), ("THEN", "Reach out", "biz-intro", None),
                    ("BEFORE CALLS", "Practise", "biz-pitchprep", None), ("ON A YES", "Terms + room", "biz-close", None),
                    ("MONTHLY", "Updates", "biz-updates", None)],
    },
}


def main():
    for repo, p in PACKS.items():
        path = os.path.join(ROOT, repo)
        if not os.path.isdir(path):
            continue
        out = os.path.join(path, "assets")
        os.makedirs(out, exist_ok=True)
        for old in ("hero.svg", "demo.svg", "steps.svg", "crew.svg"):
            if os.path.exists(os.path.join(out, old)):
                os.remove(os.path.join(out, old))
        with open(os.path.join(out, "report.svg"), "w", encoding="utf-8") as fh:
            fh.write(banner(p))
        with open(os.path.join(out, "journey.svg"), "w", encoding="utf-8") as fh:
            fh.write(journey(p))
        print(f"wrote {repo}/assets: report.svg, journey.svg")


if __name__ == "__main__":
    main()

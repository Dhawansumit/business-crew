#!/usr/bin/env python3
"""Generate README.md for the three Business Crew repos.

    python3 scripts/make_visuals.py   # first: the SVGs the READMEs show
    python3 scripts/make_readmes.py
"""
import os

HUB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(HUB)
OWNER = "Dhawansumit"


def badges(color):
    return (f'<p align="center">\n'
            f'  <a href="#-get-started"><img src="https://img.shields.io/badge/Install-in%2060%20seconds-{color}?style=for-the-badge" alt="Install"></a>\n'
            f'  <a href="#-see-it-work"><img src="https://img.shields.io/badge/See%20it-work-1f2330?style=for-the-badge" alt="See it work"></a>\n'
            f'  <a href="#-meet-your-crew"><img src="https://img.shields.io/badge/Meet%20the-crew-1f2330?style=for-the-badge" alt="Meet the crew"></a>\n'
            f'</p>\n\n<p align="center">\n'
            f'  <img src="https://img.shields.io/badge/license-MIT-{color}" alt="MIT">\n'
            f'  <img src="https://img.shields.io/badge/Claude-skills-0f9d8a" alt="Claude skills">\n'
            f'  <img src="https://img.shields.io/badge/API%20keys-none-2f6fe4" alt="No API keys">\n'
            f'  <img src="https://img.shields.io/badge/currency-any-6d4aff" alt="Any currency">\n'
            f'  <img src="https://img.shields.io/badge/tests-Windows%20%7C%20Mac%20%7C%20Linux-22c55e" alt="Tested">\n</p>\n')


def why_table(items):
    cells = [f'<td width="33%" valign="top"><h3>{e} {t}</h3>{d}</td>' for e, t, d in items]
    return "<table>\n" + "\n".join("<tr>" + "".join(cells[i:i + 3]) + "</tr>" for i in range(0, len(cells), 3)) + "\n</table>"


def prompts(items):
    return "\n>\n".join(f'> *"{x}"*' for x in items)


WHERE = """| Where | Works? |
|---|---|
| **Claude Code** in the terminal, the Claude desktop app (Code tab), VS Code or JetBrains, on **Windows, Mac or Linux** | ✅ Everything, including your profile and sales board |
| **Claude Code on the web** (claude.ai/code) | ⚠️ Add the plugin from your claude.ai plugin settings; your profile and board are not kept on your computer |
| **Claude chat** in the browser or desktop app (upload skills as a ZIP) | ⚠️ Advice and drafts work; your profile and board are not remembered between chats |
| **Phone apps** | ❌ Not supported for setup |"""

SAFE = """- **Drafts only.** Nothing is emailed, posted or sent without you. You send from your own account.
- **No payments created for you.** The crew writes prices and terms; you create invoices or payment links yourself.
- **Contracts are drafts**, stamped "not legal advice"; have a qualified lawyer review before signing.
- **Cold emails follow anti-spam basics:** public business information only, your real name and address, an easy opt-out, no tricks. Every cold email passes a check before you see it. Local rules differ, so check yours.
- **Raising money stays private.** Investor outreach is one to one, never a public offer of shares; rules differ by country, so talk to a lawyer before you take money. Term sheet help is maths and plain English, not legal advice.
- **Simulations are labelled.** Simulated buyers and review panels are rehearsals, never proof. Only real buyers paying real money count.
- **Honest numbers.** No invented customers, results or market figures. Estimates show their working."""

FAQ = """<details>
<summary><b>Does it send emails or charge customers?</b></summary>

No. It drafts emails, proposals and contracts and keeps your sales board. You send, invoice and sign yourself.
</details>

<details>
<summary><b>Does it work outside the US? In my currency?</b></summary>

Yes. Set your country and currency once (any currency; rupees are shown as 12,00,000). Drafts follow your language.
</details>

<details>
<summary><b>Do I need a CRM or any accounts?</b></summary>

No. The sales board is a simple file on your computer. No logins, no API keys.
</details>

<details>
<summary><b>Is the market research real?</b></summary>

Facts come from public sources and are cited. Anything estimated is labelled with the working shown. Simulated
buyers are a rehearsal to sharpen the pitch, not evidence that people will pay.
</details>"""


PACKS = {
    "business-crew-validate": {
        "name": "Validate", "color": "4f46e5",
        "pitch": "9 Claude skills that test a business idea before you spend money: what people already pay for, a panel of sceptics and simulated buyers, the price, the numbers, the offer, the brand and a dated launch plan.",
        "prompts": ["is my idea for a website care service for clinics any good?",
                    "what should I charge, and how many clients do I need to break even?",
                    "write an offer my first customers can say yes to",
                    "turn everything into a business plan PDF"],
        "skills": [("Find", "biz-market", "Problems buyers already pay to solve, ranked by what they spend, plus a competitor map with sources."),
                   ("Find", "biz-panel", "A simulated panel: sceptics score the idea and name the fix, then buyers react, object and name a fair price."),
                   ("Shape", "biz-pricing", "Three prices from what buyers spend today, checked against competitors and your margin."),
                   ("Shape", "biz-numbers", "Profit per sale, break-even, cash needed and a month-by-month view."),
                   ("Shape", "biz-offer", "What they get, the price, the timeline and refund terms, checked for honesty."),
                   ("Build", "biz-brand", "Name ideas with the domain and trademark checks to run, your promise, voice and colours."),
                   ("Build", "biz-demo", "A clickable demo page with sample data, to show the idea before it exists."),
                   ("Launch", "biz-launch", "Day-one operations (tools, costs, routines, what to check with an accountant), then a dated launch that starts with a real-money test."),
                   ("Launch", "biz-plan", "Everything compiled into one business plan (Markdown, web page and PDF).")],
        "why": [("💰", "Starts from real spend", "Prices anchored on what buyers already pay for the problem."),
                ("📈", "Numbers you can trust", "Break-even, cash needed and payback from your own inputs."),
                ("🧪", "Rehearse, then test", "Simulated buyers sharpen the pitch; a real-money test proves it."),
                ("✅", "Honest offers", "Every offer checked for the essentials and for fake urgency."),
                ("📄", "A real business plan", "One PDF from every step, with the gaps called out."),
                ("🌍", "Any country, any currency", "Your currency, your language, your local checks.")],
    },
    "business-crew-sell": {
        "name": "Sell", "color": "16a34a",
        "pitch": "8 Claude skills that find and close customers: prospects from public sources, research and short honest pitches, a sales board with a forecast, follow-ups and win-backs that stop at the right time, proposals and contract drafts as PDFs, and approved case studies.",
        "prompts": ["find 20 dental clinics in Pune whose booking page breaks on mobile",
                    "write a short cold email to the clinic owner",
                    "who do I follow up with today?",
                    "turn my call notes into a proposal PDF"],
        "skills": [("Find", "biz-leads", "Prospects that fit your customer, from public business sources, with the gap you can fix."),
                   ("Find", "biz-pitch", "A one-page brief on the company and who decides, then a short, personal cold email checked for spam and anti-spam basics."),
                   ("Follow up", "biz-board", "Your sales board: every deal, stage and next step in one file, plus what will close this month."),
                   ("Follow up", "biz-followup", "Who replied, who is due, who to stop, and one respectful message to revive quiet deals later."),
                   ("Follow up", "biz-objections", "Honest answers to price, timing and trust objections, and knowing when to stop."),
                   ("Close", "biz-proposal", "A priced proposal from your call notes, the same day, as a PDF."),
                   ("Close", "biz-contract", "A plain-English services agreement draft, stamped not legal advice."),
                   ("Grow", "biz-casestudy", "A before-and-after from a happy customer, used only after they approve the exact text.")],
        "why": [("🎯", "Quality leads", "Fewer, better prospects, each with a gap you can actually fix."),
                ("✉️", "Emails that get read", "Short, personal, and checked before you send them."),
                ("📋", "A CRM without the CRM", "Your sales board lives in one file on your computer."),
                ("⏰", "Follow-ups that stop", "Three nudges or 30 days, then it stops by itself."),
                ("📄", "Proposals the same day", "Priced options and contract drafts as clean PDFs."),
                ("🔒", "Your data stays yours", "No logins, no API keys, nothing uploaded.")],
    },
}


PACKS["business-crew-fund"] = {
    "name": "Fund", "color": "7c3aed",
    "pitch": "8 Claude skills for raising money, only when it makes sense: should you raise at all, market size and a 36-month model, a pitch deck that checks its own numbers, the right investors from public sources, intros and outreach, pitch practice, term sheets and the data room, and monthly investor updates.",
    "prompts": ["should I raise money now, or keep growing from revenue?",
                "build my financial model and tell me my runway",
                "turn my plan into a 10-slide pitch deck",
                "explain this term sheet and what I would own after the round"],
    "skills": [("Decide", "biz-raise", "Should you raise at all? Revenue, grants, loans, angels or funds, with a go, not yet or no and the right amount."),
               ("Prove", "biz-model", "Market size with a source on every number, then a 36-month model: runway, break-even, unit economics, use of funds."),
               ("Prove", "biz-deck", "A 10 to 12 slide pitch deck in your colours, with every number traced to your plan. Saves to PDF."),
               ("Reach", "biz-investors", "Investors who fit your stage, sector, cheque size and country, ranked with reasons and a source link."),
               ("Reach", "biz-intro", "Warm intro requests and short, personal outreach you send yourself, on an investor board with follow-ups."),
               ("Reach", "biz-pitchprep", "Practise the hard questions with your own numbers, get graded answers and a plan for the call."),
               ("Close", "biz-close", "SAFEs, notes and priced rounds in plain English with the dilution maths, a term sheet scan, and your data room."),
               ("After", "biz-updates", "A monthly investor update with growth and runway, plus a short version for investors who said not now.")],
    "why": [("🧭", "Raise only if it makes sense", "It starts by asking whether you should raise at all."),
            ("📈", "A model investors trust", "Runway, break-even and unit economics from your own numbers."),
            ("🖼️", "A deck that checks itself", "Word count, use of funds and every number traced to your plan."),
            ("🎯", "The right investors", "Ranked by fit with a source for every fact, for your country."),
            ("⚖️", "Terms in plain English", "Dilution maths and the clauses to ask a lawyer about."),
            ("🔒", "Private by design", "One-to-one outreach you send yourself. Nothing uploaded.")],
}


def render(repo, p):
    groups = {}
    for g, n, d in p["skills"]:
        groups.setdefault(g, []).append((n, d))
    table = "\n".join(f"| **{g}** | `/{n}` | {d} |" if i == 0 else f"| | `/{n}` | {d} |"
                      for g, items in groups.items() for i, (n, d) in enumerate(items))
    others = [(r, n) for r, n in (("business-crew-validate", "Validate"), ("business-crew-sell", "Sell"),
                                   ("business-crew-fund", "Fund")) if r != repo]
    better = " or ".join(f"**[Business Crew {n}](https://github.com/{OWNER}/{r})**" for r, n in others)
    return f"""<p align="center">
  <img src="assets/hero.svg" width="100%" alt="Business Crew {p['name']}">
</p>

{badges(p['color'])}
<p align="center"><b>{p['pitch']}</b></p>

<br>

## ✨ See it work

<p align="center"><img src="assets/demo.svg" width="100%" alt="Business Crew {p['name']} at work"></p>

## 🚀 Get started

<p align="center"><img src="assets/steps.svg" width="100%" alt="Install, set up once, ask, get results"></p>

```
/plugin marketplace add {OWNER}/{repo}
```

```
/plugin install {repo}@{repo}
```

Then type **`/biz`** once: what you sell, to whom, your price, currency and country. Then just ask:

{prompts(p['prompts'])}

## 🧑‍🤝‍🧑 Meet your crew

<p align="center"><img src="assets/crew.svg" width="100%" alt="The skills, grouped by job"></p>

<details>
<summary><b>What every skill does</b></summary>

| | Skill | What it does |
|---|---|---|
{table}
| **Home** | `/biz` | Your profile, today's sales to-do list, and which skill to use next. |

</details>

## 💡 Why founders pick it

{why_table(p['why'])}

## 🛡️ Safe by design

{SAFE}

## 🤝 Better together

Pair it with {better}, or install everything from the
**[Business Crew hub](https://github.com/{OWNER}/business-crew)**: one profile, shared by every skill.

## 🖥️ Where it works

{WHERE}

## ❓ FAQ

{FAQ}

## 🛠️ Under the hood

The skills call `biz.py`, one toolkit on plain Python (no installs): numbers, pricing, the sales board, follow-ups,
forecast, email and offer checks, PDFs and demo pages. `python3 skills/biz/bin/biz.py -h` lists it all, and
`python3 -m unittest discover tests` runs the tests.

## 📺 Tutorials

Video walkthroughs are coming soon and will be linked here.

<br>

<p align="center"><sub>Business Crew gives drafts and analysis, not legal, tax or financial advice. MIT licensed. See <a href="LICENSE">LICENSE</a>.</sub></p>
"""


def render_hub():
    cards = "".join(
        f'<td width="33%" align="center" valign="top"><a href="https://github.com/{OWNER}/{r}">'
        f'<img src="https://img.shields.io/badge/{n}-{k}%20skills-{c}?style=for-the-badge" alt="{n}"></a>'
        f"<br><br>{d}<br><br><code>/plugin install {r}@business-crew</code></td>"
        for r, n, c, d, k in [("business-crew-validate", "Validate", "4f46e5", "Test the idea: market, price, numbers, offer, plan", "9"),
                              ("business-crew-sell", "Sell", "16a34a", "Get customers: leads, pitch, follow-up, close", "8"),
                              ("business-crew-fund", "Fund", "7c3aed", "Raise money: model, deck, investors, terms", "8")])
    why = why_table([("🧭", "A guided path", "From idea to tested plan, one step at a time."),
                     ("💰", "Honest numbers", "Prices from real spend, break-even from your inputs."),
                     ("📋", "A sales board", "Every deal and follow-up in one file, no CRM needed."),
                     ("✉️", "Drafts you approve", "Emails, proposals and contracts; you send them."),
                     ("🌍", "Any country, any currency", "Rupees, dollars, euros: your language too."),
                     ("🔒", "Private and free", "No logins, no API keys, nothing uploaded.")])
    return f"""<p align="center">
  <img src="assets/hero.svg" width="100%" alt="Business Crew: your AI business team inside Claude">
</p>

{badges('ea580c')}
<p align="center"><b>Test an idea. Price it. Find customers. Raise money when it makes sense.<br>
Your AI business team inside Claude, with honest numbers at every step. You approve everything.</b></p>

<br>

## ✨ See it work

<p align="center"><img src="assets/demo.svg" width="100%" alt="An idea walked through to a tested plan"></p>

## 🚀 Get started

<p align="center"><img src="assets/steps.svg" width="100%" alt="Install, set up, test, sell"></p>

```
/plugin marketplace add {OWNER}/business-crew
```

```
/plugin install business-crew@business-crew
```

Then add the packs you need:

<table><tr>{cards}</tr></table>

Type **`/biz`** once to set up your profile. Then just ask:

{prompts(["I have a business idea, take me through it step by step",
          "what should I focus on in sales this week?",
          "find me 20 prospects and write the first email",
          "should I raise money, and how much?"])}

## 🧑‍🤝‍🧑 Meet your crew

<p align="center"><img src="assets/crew.svg" width="100%" alt="The cross-pack skills and the two packs"></p>

| Skill | What it does |
|---|---|
| `/biz-start` | Walks an idea from "I have an idea" to a priced, tested offer and a business plan, with go, change or stop at every step. |
| `/biz-week` | A ten-minute weekly review: replies waiting, follow-ups due, stuck deals, the month's forecast, investors if you are raising, three moves. |
| `/biz` | Your profile, today's to-do list from the sales board, and which skill to use next. |

## 💡 Why founders pick it

{why}

## 🛡️ Safe by design

{SAFE}

## 🖥️ Where it works

{WHERE}

## ❓ FAQ

{FAQ}

## 🛠️ For maintainers

```bash
python3 -m unittest discover tests     # run the tests
python3 scripts/sync.py                # copy the shared toolkit into the other repos
python3 scripts/make_visuals.py        # rebuild the README visuals
python3 scripts/make_readmes.py        # rebuild all three READMEs
```

## 📺 Tutorials

Video walkthroughs are coming soon and will be linked here.

<br>

<p align="center"><sub>Business Crew gives drafts and analysis, not legal, tax or financial advice. MIT licensed. See <a href="LICENSE">LICENSE</a>.</sub></p>
"""


def main():
    for repo, p in PACKS.items():
        path = os.path.join(ROOT, repo)
        if os.path.isdir(path):
            with open(os.path.join(path, "README.md"), "w", encoding="utf-8") as fh:
                fh.write(render(repo, p))
            print(f"wrote {repo}/README.md")
    with open(os.path.join(HUB, "README.md"), "w", encoding="utf-8") as fh:
        fh.write(render_hub())
    print("wrote business-crew/README.md")


if __name__ == "__main__":
    main()

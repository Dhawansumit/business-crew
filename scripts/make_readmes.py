#!/usr/bin/env python3
"""Generate README.md for the four Business Crew repos, in the business-report style.

    python3 scripts/make_visuals.py   # first: report.svg and journey.svg for each repo
    python3 scripts/make_readmes.py

Every number quoted in a README is real output from biz.py on a sample business.
"""
import os

HUB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(HUB)
OWNER = "Dhawansumit"

RULES = [
    "Drafts only. You send every email, proposal and contract from your own account.",
    "No payments created for you. It writes prices and terms; you invoice.",
    "Honest numbers. No invented customers, results or market figures; estimates show their working.",
    "Simulations are labelled. A simulated buyer panel is a rehearsal, never proof.",
    "Cold email follows anti-spam basics: public business information, your real name and address, an easy opt-out.",
    "Raising money stays private and one to one. Contracts and term sheets are drafts, not legal advice.",
]

PACK_LINKS = [("business-crew", "Hub", "your profile, the guided path, the weekly review"),
              ("business-crew-validate", "Validate", "test the idea before you spend"),
              ("business-crew-sell", "Sell", "find, follow up, close"),
              ("business-crew-fund", "Fund", "raise when the numbers say so")]


def labels(repo, color):
    return (f'<p>\n<img src="https://img.shields.io/badge/free-MIT-{color}?style=flat-square" alt="MIT">\n'
            '<img src="https://img.shields.io/badge/any-currency-6f675c?style=flat-square" alt="Any currency">\n'
            '<img src="https://img.shields.io/badge/API%20keys-none-6f675c?style=flat-square" alt="No API keys">\n'
            f'<img src="https://github.com/{OWNER}/{repo}/actions/workflows/tests.yml/badge.svg" alt="tests">\n</p>')


def family(repo):
    rows = "\n".join(f"| {'**' + n + '**' if r == repo else f'[{n}](https://github.com/{OWNER}/{r})'} | {d} |"
                     for r, n, d in PACK_LINKS)
    return f"| Pack | For |\n|---|---|\n{rows}"


def page(repo, p):
    weeks = "\n".join(f"| {w} | *\"{ask}\"* | `/{skill}` | {get} |" for w, ask, skill, get in p["week"])
    skills = "\n".join(f"| `/{s}` | {d} |" for s, d in p["skills"])
    rules = "\n".join(f"{i}. {r}" for i, r in enumerate(RULES, 1))
    qa = "\n\n".join(f"**{q}** {a}" for q, a in p["faq"])
    install = "\n".join(p["install"])
    return f"""<img src="assets/report.svg" width="100%" alt="{p['alt']}">

{labels(repo, p['color'])}

## The short version

{p['short']}

## {p['week_title']}

<img src="assets/journey.svg" width="100%" alt="{p['journey_alt']}">

| When | You ask Claude | Skill | You walk away with |
|---|---|---|---|
{weeks}

## Numbers, not hype

{p['numbers']}

## What's inside

| Skill | What it does |
|---|---|
{skills}

## Install

**In the Claude desktop app**

1. Copy this page's address: `https://github.com/{OWNER}/{repo}`
2. In Claude, open **Plugins**, then **Add**, then **Add marketplace**
3. Paste the address and click **Sync**
4. {p['desktop_last']}

Typing `/plugin` into a normal chat does not work: use the Plugins screen, or Claude Code below.

**In Claude Code** (the terminal, or the Code tab in the desktop app)

```
{install}
```

Then type `/biz` once and answer a few questions about what you sell. Every Business Crew skill reads that profile.

## The rules it follows

{rules}

## Questions

{qa}

## Part of Business Crew

{family(repo)}

All four share one profile, one sales board and one toolkit (`skills/biz/bin/biz.py`, plain Python, nothing to install).

---

MIT licence, see [LICENSE](LICENSE) · Drafts and analysis, not legal, tax or financial advice.
"""


PACKS = {
    "business-crew": {
        "color": "c2410c", "alt": "Business Crew: from idea to income, with the numbers to prove it",
        "short": ("You have an idea for a business. Business Crew is a team of 28 Claude skills that helps you find out "
                  "whether people will pay for it, set a price that works, find your first customers, follow up until "
                  "they say yes or no, and raise money if that ever makes sense. It works in your currency and your "
                  "language, keeps everything on your computer, and never sends, charges or signs anything without you."),
        "week_title": "A founder's first six months",
        "journey_alt": "Week 1 test the idea, week 2 make the offer, week 3 win customers, month 2 close and grow, month 6 raise if it fits",
        "week": [("Week 1", "Is my idea any good?", "biz-start", "a price, a break-even point, a go or stop"),
                 ("Week 2", "Write an offer they can say yes to", "biz-offer", "an offer page, a demo and a launch calendar"),
                 ("Week 3", "Find me 20 clinics and write the first email", "biz-leads", "a sales board and drafts you send"),
                 ("Month 2", "What should I focus on this week?", "biz-week", "replies to answer, follow-ups due, three moves"),
                 ("Month 6", "Should I raise money?", "biz-raise", "a yes or not yet, and the reason")],
        "numbers": """Every figure comes from the toolkit, worked out from your inputs. A real run for a ₹4,999-a-month service:

```
$ biz.py numbers --price 4999 --unit-cost 800 --fixed 60000 --units 8 --growth 15

  one sale        ₹4,999.00 price - ₹800.00 direct cost = ₹4,199.00 (84% margin)
  break-even      14.3 sales a month (about 0.5 a day)
  ...
  cash you need   ₹1,23,510 (the lowest point of the cash line)
```

And the sales board, a month later:

```
$ biz.py forecast

  commit       ₹12,00,000   (won + contracts out)
  likely       ₹10,12,500   (each open deal weighted by its stage)
  best case    ₹13,95,000   (every open deal closes)
```""",
        "skills": [("biz", "Your profile (what you sell, to whom, price, currency, country), today's to-do list, and which skill to use next."),
                   ("biz-start", "Walks an idea step by step to a priced, tested offer and a business plan, with go, change or stop at every step."),
                   ("biz-week", "A ten-minute weekly review: replies waiting, follow-ups due, stuck deals, the month's forecast, investors if raising, three moves.")],
        "desktop_last": "All four packs appear in the list. Install *Business crew* first, then the packs you need.",
        "install": ["/plugin marketplace add Dhawansumit/business-crew", "/plugin install business-crew@business-crew",
                    "/plugin install business-crew-validate@business-crew", "/plugin install business-crew-sell@business-crew",
                    "/plugin install business-crew-fund@business-crew"],
        "faq": [("Does it work outside the US?", "Yes. Any country, any currency; rupees show as 12,00,000."),
                ("Do I need all four packs?", "No. Start with this hub and the pack you need now; add the others later."),
                ("Do I need a CRM?", "No. The sales board is one file on your computer.")],
    },
    "business-crew-validate": {
        "color": "4338ca", "alt": "Business Crew Validate: know if it will sell, before you spend a rupee",
        "short": ("Nine Claude skills that test a business idea before you spend money on it. They find what buyers "
                  "already pay to solve the problem, put the idea in front of a simulated panel of sceptics and buyers, "
                  "set a price from real spend, work out break-even and cash, write an offer that passes an honesty "
                  "check, and plan a launch that starts with a real-money test."),
        "week_title": "How a validation week goes",
        "journey_alt": "Day 1 who pays, day 2 hard questions, day 3 the price and the money, day 4 the offer, week 2 a real test and the plan",
        "week": [("Day 1", "Do people already pay to fix this?", "biz-market", "problems ranked by yearly spend, a competitor map"),
                 ("Day 2", "Poke holes in my idea", "biz-panel", "scores, the biggest risk, buyer objections (simulated)"),
                 ("Day 3", "What should I charge?", "biz-pricing", "three prices from what they spend today"),
                 ("Day 3", "When do I break even?", "biz-numbers", "profit per sale, break-even, cash needed"),
                 ("Day 4", "Write my offer", "biz-offer", "an offer that passes the honesty check"),
                 ("Week 2", "Plan the launch", "biz-launch", "day-one operations and a dated real-money test"),
                 ("Week 2", "Put it all together", "biz-plan", "one business plan as a PDF")],
        "numbers": """Prices come from what the problem already costs your buyer. A real run, for clinics spending ₹15,000 a month:

```
$ biz.py ladder --spend 15000

PRICE LADDER  from what they spend today: ₹1,80,000 a year
  entry         ₹3,750/month  (25% of today's spend, they keep ₹1,35,000 a year)
  standard      ₹6,750/month  (45% of today's spend, they keep ₹99,000 a year)
  premium      ₹10,500/month  (70% of today's spend, they keep ₹54,000 a year)
```

Then `biz.py numbers --scenarios` shows worst, expected and best cases side by side, and `biz.py check offer` refuses
an offer that leaves out the price, the timeline or the refund terms, or leans on fake urgency.""",
        "skills": [("biz-market", "Problems buyers already pay to solve, ranked by what they spend, plus a competitor map with sources."),
                   ("biz-panel", "A simulated panel: sceptics score the idea and name the fix, then buyers react, object and name a fair price."),
                   ("biz-pricing", "Three prices from what buyers spend today, checked against competitors and your margin."),
                   ("biz-numbers", "Profit per sale, break-even, cash needed and a month-by-month view, with scenarios."),
                   ("biz-offer", "What they get, the price, the timeline and the refund terms, checked for honesty."),
                   ("biz-brand", "Name ideas with the domain and trademark checks to run, your promise, voice and colours."),
                   ("biz-demo", "A clickable demo page with sample data, to show the idea before it exists."),
                   ("biz-launch", "Day-one operations, then a dated launch that starts with a real-money test."),
                   ("biz-plan", "Everything compiled into one business plan (Markdown, web page and PDF), with an investor version.")],
        "desktop_last": "Click **Install** next to *Business crew validate*.",
        "install": ["/plugin marketplace add Dhawansumit/business-crew-validate",
                    "/plugin install business-crew-validate@business-crew-validate"],
        "faq": [("Is the panel real customers?", "No, it is a simulation to sharpen the pitch. Only real buyers paying real money count as proof, which is why the launch starts with a paid test."),
                ("Where do the market numbers come from?", "Public sources, linked. Estimates are labelled with the working shown."),
                ("Can I skip steps?", "Yes. Each skill works on its own; `biz-plan` lists any gaps.")],
    },
    "business-crew-sell": {
        "color": "15803d", "alt": "Business Crew Sell: find them, follow up, and close, without the chaos",
        "short": ("Eight Claude skills that find and close customers. They build a list of prospects from public "
                  "sources, research each one, write short personal emails that pass an anti-spam check, keep every "
                  "deal on a sales board, draft follow-ups that stop at the right time, answer objections honestly, "
                  "and turn a call into a priced proposal and a contract draft the same day."),
        "week_title": "How a sales week goes",
        "journey_alt": "Monday find prospects and email them, every day follow up, as needed answer pushback, after a call send a proposal, on a yes a contract",
        "week": [("Monday", "Find me 20 clinics that fit", "biz-leads", "prospects with the gap you can fix, on the board"),
                 ("Monday", "Brief me and write the first email", "biz-pitch", "a one-page brief and a checked draft"),
                 ("Every day", "Who do I follow up with today?", "biz-followup", "replies to answer, nudges drafted, who to stop"),
                 ("As needed", "They said it's too expensive", "biz-objections", "an honest answer, or a clear stop"),
                 ("After a call", "Turn my notes into a proposal", "biz-proposal", "a priced proposal as a PDF"),
                 ("On a yes", "Draft the contract", "biz-contract", "a plain-English draft, not legal advice"),
                 ("Month end", "What will close this month?", "biz-board", "commit, likely and best case")],
        "numbers": """The sales board is one file on your computer. A real day on it:

```
$ biz.py due

  THEY REPLIED, YOUR MOVE
    lotus-spa                         they replied; answer them

  FOLLOW UP NOW
    city-vets              2026-12-13 follow-up 1 of 3
```

```
$ biz.py forecast

  commit       ₹12,00,000   (won + contracts out)
  likely       ₹10,12,500   (each open deal weighted by its stage)
  best case    ₹13,95,000   (every open deal closes)
```

Follow-ups go out on day 3, 7 and 14 after first contact and stop at the first reply, a booked call, a clear no,
three nudges or 30 days. `biz.py ics` puts them in your calendar.""",
        "skills": [("biz-leads", "Prospects that fit your customer, from public business sources, with the gap you can fix."),
                   ("biz-pitch", "A one-page brief on the company and who decides, then a short personal cold email that passes the anti-spam check."),
                   ("biz-board", "Your sales board: every deal, stage and next step in one file, plus what will close this month."),
                   ("biz-followup", "Who replied, who is due, who to stop, and one respectful message to revive quiet deals later."),
                   ("biz-objections", "Honest answers to price, timing and trust objections, and knowing when to stop."),
                   ("biz-proposal", "A priced proposal from your call notes, the same day, as a PDF."),
                   ("biz-contract", "A plain-English services agreement draft, stamped not legal advice."),
                   ("biz-casestudy", "A before-and-after from a happy customer, used only after they approve the exact text.")],
        "desktop_last": "Click **Install** next to *Business crew sell*.",
        "install": ["/plugin marketplace add Dhawansumit/business-crew-sell",
                    "/plugin install business-crew-sell@business-crew-sell"],
        "faq": [("Does it send the emails?", "No. It drafts; you send from your own account."),
                ("Is cold email legal?", "Rules differ by country. The crew uses public business information only, adds your name, address and an opt-out, and tells you to check your local rules."),
                ("Can I import my deals?", "Add them with `biz.py board add`; the board is a plain JSON file you own.")],
    },
    "business-crew-fund": {
        "color": "7c3aed", "alt": "Business Crew Fund: raise money only when the numbers say so",
        "short": ("Eight Claude skills for raising money, starting with the question most founders skip: should you "
                  "raise at all? If yes, they size the market, build a 36-month model, write a deck whose numbers check "
                  "out, find investors who fit, draft intros and outreach you send yourself, rehearse the hard "
                  "questions, explain the terms with the dilution maths, prepare the data room and write the monthly "
                  "updates."),
        "week_title": "How a raise goes",
        "journey_alt": "First decide whether to raise, then model and deck, who fits, reach out, practise, terms and data room, monthly updates",
        "week": [("First", "Should I raise money now?", "biz-raise", "go, not yet or no, the amount and the reason"),
                 ("Then", "Build my model", "biz-model", "market size and 36 months: runway, break-even, unit economics"),
                 ("Then", "Make the deck", "biz-deck", "10 to 12 slides, every number traced"),
                 ("Then", "Which investors fit us?", "biz-investors", "a ranked list with reasons and sources"),
                 ("Then", "Ask for an intro", "biz-intro", "a forwardable blurb and personal outreach drafts"),
                 ("Before calls", "Grill me", "biz-pitchprep", "hard questions, graded answers, a call plan"),
                 ("On a yes", "Explain this term sheet", "biz-close", "dilution maths, lawyer questions, a data room"),
                 ("Monthly", "Write the investor update", "biz-updates", "growth, runway, asks")],
        "numbers": """A real 36-month model and a real SAFE calculation:

```
$ biz.py model model.json

  HEADLINES
  revenue by year   Y1 ₹59,14,543   Y2 ₹2,17,35,329   Y3 ₹5,97,82,272
  break-even        month 10
  peak monthly burn ₹2,24,900
  lifetime value    ₹1,59,968 per customer  (13.3x the cost to win one)
```

```
$ biz.py terms safe --investment 25l --cap 5cr --discount 20 --round-pre 12cr --round-investment 3cr

SAFE (post-money cap)  (simplified estimate, not legal advice)
  at the cap              owns 5.00%
  at the discount         owns 2.60%
  after the priced round  owns 4.00%  (new money dilutes everyone by 20.00%)
```

`biz.py terms scan` flags the clauses to ask a lawyer about (preferences above 1x, full ratchets, long no-shops,
exploding deadlines), and `biz.py dataroom check` lists what is missing and what must never be in a data room.""",
        "skills": [("biz-raise", "Should you raise at all? Revenue, grants, loans, angels or funds, with a go, not yet or no and the right amount."),
                   ("biz-model", "Market size with a source on every number, then a 36-month model: runway, break-even, unit economics, use of funds."),
                   ("biz-deck", "A 10 to 12 slide pitch deck in your colours, with every number traced to your plan. Saves to PDF."),
                   ("biz-investors", "Investors who fit your stage, sector, cheque size and country, ranked with reasons and a source link."),
                   ("biz-intro", "Warm intro requests and short, personal outreach you send yourself, on an investor board with follow-ups."),
                   ("biz-pitchprep", "Practise the hard questions with your own numbers, get graded answers and a plan for the call."),
                   ("biz-close", "SAFEs, notes and priced rounds in plain English with the dilution maths, a term sheet scan, and your data room."),
                   ("biz-updates", "A monthly investor update with growth and runway, plus a short version for investors who said not now.")],
        "desktop_last": "Click **Install** next to *Business crew fund*.",
        "install": ["/plugin marketplace add Dhawansumit/business-crew-fund",
                    "/plugin install business-crew-fund@business-crew-fund"],
        "faq": [("Will it tell me to raise?", "Only if the numbers support it. Not yet and no are common, honest answers."),
                ("Is the term sheet help legal advice?", "No. It explains and does the maths, then lists questions for your lawyer."),
                ("Does it email investors?", "No. Outreach is private and one to one, and you send it yourself.")],
    },
}


def main():
    for repo, p in PACKS.items():
        path = os.path.join(ROOT, repo)
        if os.path.isdir(path):
            with open(os.path.join(path, "README.md"), "w", encoding="utf-8") as fh:
                fh.write(page(repo, p))
            print(f"wrote {repo}/README.md")


if __name__ == "__main__":
    main()

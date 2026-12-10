<img src="assets/report.svg" width="100%" alt="Business Crew: from idea to income, with the numbers to prove it">

<p>
<img src="https://img.shields.io/badge/free-MIT-c2410c?style=flat-square" alt="MIT">
<img src="https://img.shields.io/badge/any-currency-6f675c?style=flat-square" alt="Any currency">
<img src="https://img.shields.io/badge/API%20keys-none-6f675c?style=flat-square" alt="No API keys">
<img src="https://github.com/Dhawansumit/business-crew/actions/workflows/tests.yml/badge.svg" alt="tests">
</p>

## The short version

You have an idea for a business. Business Crew is a team of 28 Claude skills that helps you find out whether people will pay for it, set a price that works, find your first customers, follow up until they say yes or no, and raise money if that ever makes sense. It works in your currency and your language, keeps everything on your computer, and never sends, charges or signs anything without you.

## A founder's first six months

<img src="assets/journey.svg" width="100%" alt="Week 1 test the idea, week 2 make the offer, week 3 win customers, month 2 close and grow, month 6 raise if it fits">

| When | You ask Claude | Skill | You walk away with |
|---|---|---|---|
| Week 1 | *"Is my idea any good?"* | `/biz-start` | a price, a break-even point, a go or stop |
| Week 2 | *"Write an offer they can say yes to"* | `/biz-offer` | an offer page, a demo and a launch calendar |
| Week 3 | *"Find me 20 clinics and write the first email"* | `/biz-leads` | a sales board and drafts you send |
| Month 2 | *"What should I focus on this week?"* | `/biz-week` | replies to answer, follow-ups due, three moves |
| Month 6 | *"Should I raise money?"* | `/biz-raise` | a yes or not yet, and the reason |

## Numbers, not hype

Every figure comes from the toolkit, worked out from your inputs. A real run for a ₹4,999-a-month service:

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
```

## What's inside

| Skill | What it does |
|---|---|
| `/biz` | Your profile (what you sell, to whom, price, currency, country), today's to-do list, and which skill to use next. |
| `/biz-start` | Walks an idea step by step to a priced, tested offer and a business plan, with go, change or stop at every step. |
| `/biz-week` | A ten-minute weekly review: replies waiting, follow-ups due, stuck deals, the month's forecast, investors if raising, three moves. |

## Install

**In the Claude desktop app**

1. Copy this page's address: `https://github.com/Dhawansumit/business-crew`
2. In Claude, open **Plugins**, then **Add**, then **Add marketplace**
3. Paste the address and click **Sync**
4. All four packs appear in the list. Install *Business crew* first, then the packs you need.

Typing `/plugin` into a normal chat does not work: use the Plugins screen, or Claude Code below.

**In Claude Code** (the terminal, or the Code tab in the desktop app)

```
/plugin marketplace add Dhawansumit/business-crew
/plugin install business-crew@business-crew
/plugin install business-crew-validate@business-crew
/plugin install business-crew-sell@business-crew
/plugin install business-crew-fund@business-crew
```

Then type `/biz` once and answer a few questions about what you sell. Every Business Crew skill reads that profile.

## The rules it follows

1. Drafts only. You send every email, proposal and contract from your own account.
2. No payments created for you. It writes prices and terms; you invoice.
3. Honest numbers. No invented customers, results or market figures; estimates show their working.
4. Simulations are labelled. A simulated buyer panel is a rehearsal, never proof.
5. Cold email follows anti-spam basics: public business information, your real name and address, an easy opt-out.
6. Raising money stays private and one to one. Contracts and term sheets are drafts, not legal advice.

## Questions

**Does it work outside the US?** Yes. Any country, any currency; rupees show as 12,00,000.

**Do I need all four packs?** No. Start with this hub and the pack you need now; add the others later.

**Do I need a CRM?** No. The sales board is one file on your computer.

## Part of Business Crew

| Pack | For |
|---|---|
| **Hub** | your profile, the guided path, the weekly review |
| [Validate](https://github.com/Dhawansumit/business-crew-validate) | test the idea before you spend |
| [Sell](https://github.com/Dhawansumit/business-crew-sell) | find, follow up, close |
| [Fund](https://github.com/Dhawansumit/business-crew-fund) | raise when the numbers say so |

All four share one profile, one sales board and one toolkit (`skills/biz/bin/biz.py`, plain Python, nothing to install).

---

MIT licence, see [LICENSE](LICENSE) · Drafts and analysis, not legal, tax or financial advice.

---
name: biz-start
description: >-
  Walks a business idea from "I have an idea" to a tested plan and a first
  customer conversation, one step at a time: profile, the problem people pay
  for, an honest review, simulated buyers, price, the numbers, the offer, a
  demo, a cheap real-world test and the compiled business plan. Good for prompts
  like  "I have a business idea", "help me start a business", "is my idea
  any good", "take me through it step by step", "from idea to launch", or
  "biz-start".
---

# biz-start

**You get:** a guided path that turns an idea into a priced, tested offer and
a business plan, with a clear go, change or stop at each step, so the user
never has to know which skill comes next.

Toolkit: `python3 ../biz/bin/biz.py <command>` (the `biz` folder sits next to
this one; on Windows, use `py` instead of `python3` if `python3` is not found).

## How it runs

Each step below is done by the skill named in it. Run that skill's steps
properly (do not shortcut them), show its hand-over block, and ask the user
before moving on. The user can stop, skip or jump at any point. Skip any step
whose skill is not installed, and say so.

Before starting, check what already exists so nothing is repeated:

```bash
python3 ../biz/bin/biz.py profile --json
ls ~/.claude/business/plan/ 2>/dev/null
```

## The path

| Step | Skill | Question it answers | Stop and rethink if |
|---|---|---|---|
| 1 | `biz` setup | What is it, for whom, at what price, where? | the user cannot name a specific buyer |
| 2 | `biz-market` | Do buyers already spend money on this problem? | nobody pays anything for it today |
| 3 | `biz-panel` | What would sceptics poke holes in, and how might buyers react? | the panel says stop, or almost nobody would buy even when simulated |
| 4 | `biz-pricing` | What price makes the yes easy and still pays? | no price covers the direct cost |
| 5 | `biz-numbers` | When does it break even, how much cash is needed? | the cash needed is far beyond the user's means |
| 6 | `biz-offer` | What exactly do they get, and can they get a refund? | the offer fails `check offer` and cannot be fixed |
| 7 | `biz-demo` | Can we show it before it exists? (optional) | |
| 8 | `biz-launch` | How does it run on day one, and what is the cheapest real test with real money? | |
| 9 | `biz-plan` | One document with everything, and the gaps | |

If the cash needed is more than the user can fund, offer the optional branch:
`biz-raise` decides whether raising money makes sense at all, before any deck
or investor list.

After step 9, hand over to the sell side: `biz-leads` to build the first list
and `biz-pitch` to reach out, or `crew-everywhere` from Creator Crew for launch
posts if it is installed.

## Keep the user oriented

At the start of each step, one line: where they are, what this step decides,
and roughly how long it takes. At the end of each step, the skill's hand-over
block plus:

```
PATH        step 4 of 9 done: price set
NEXT        biz-numbers: does the money work at this price?
```

Ask: **"Carry on to the next step, or stop here for now?"**

Progress is not lost when the user stops: every step saves its plan section in
`~/.claude/business/plan/`, and the next run of this skill picks up from the
first missing section.

## Honest guardrails for the whole path

- Step 3 is a simulation. Say so at the start and in the summary. Only
  the real-money test in step 8 is evidence.
- A "stop" is a good outcome. If the market or the numbers say no, say it
  plainly and suggest what to change, or a different angle on the idea.
- Never invent market figures, competitors or proof to keep the path moving.

## Hand-over at the end

```
IDEA TESTED
verdict     go / change first / stop, and the one reason
price       ...
break-even  ... sales a month
real test   the dated test from biz-launch
plan        ~/.claude/business/business-plan.pdf
next        biz-leads to find the first 20 prospects
```

Ask: **"Start finding your first customers now?"** Log it:
`python3 ../biz/bin/biz.py log add --skill biz-start --kind milestone --summary "idea tested: ..."`

## Never

- skip the real-world test and call the idea validated
- present simulated reactions as customer evidence
- push past a clear stop signal without telling the user

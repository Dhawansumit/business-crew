---
name: biz-week
description: >-
  A weekly sales review in ten minutes: who replied and is waiting, who is due
  a follow-up, which deals are stuck, what is likely to close this month, and
  the three moves that matter most this week, with follow-up dates exported to
  the calendar. Good for prompts like  "weekly review", "how are my sales",
  "Monday plan", "what should I focus on this week", "pipeline review", or
  "biz-week".
---

# biz-week

**You get:** a short, honest picture of the sales week and three specific
actions, with every follow-up date in the calendar.

Toolkit: `python3 ../biz/bin/biz.py <command>` (the `biz` folder sits next to
this one; on Windows, use `py` instead of `python3` if `python3` is not found).

## 1. Load the business and the board

```bash
python3 ../biz/bin/biz.py profile --json
python3 ../biz/bin/biz.py board
```

Empty board? Point to `biz-leads` and `biz-board` and stop here.

## 2. What needs a reply or a nudge

```bash
python3 ../biz/bin/biz.py due
```

List, in this order:
1. **Replied and waiting on the user**: answer these first, today.
2. **Follow-ups due**: offer to draft them with `biz-followup`.
3. **Stopped**: deals that hit the follow-up limit; suggest the win-back in `biz-followup` in
   60 to 90 days, or moving them to lost with a reason.

## 3. What is stuck

Read the board with `python3 ../biz/bin/biz.py board --json` and flag:
- deals with no next step or no next date
- deals sitting in the same stage for more than 14 days (from their history)
- proposals or contracts with no close date

For each, one suggested move (a call, a smaller option, a clear yes-or-no ask).

## 4. The month

```bash
python3 ../biz/bin/biz.py forecast
```

Explain won, commit, likely and best case in one sentence each. If likely is
below the user's monthly target (ask once if it is not in the profile),
say how many new proposals it would take at the current win rate, using only
numbers from the board.

## 5. Investors (only if raising)

If `biz-close` or `biz-investors` is installed and the investor board has
anyone on it:

```bash
python3 ../biz/bin/biz.py due --board investors
python3 ../biz/bin/biz.py forecast --board investors
```

Report replies waiting, follow-ups due, and committed versus the target raise.
Point to `biz-intro` for drafts and `biz-updates` if the monthly update is due.

## 6. Three moves

Pick the three actions with the most money or momentum behind them (sales
first; an investor reply waiting counts too), for example:
answer the reply from the biggest deal, send the overdue proposal, book the
call with the warm lead. Specific names, specific actions, one line each.

## 7. Calendar

```bash
python3 ../biz/bin/biz.py ics
python3 ../biz/bin/biz.py ics --board investors
```

Offer the file so this week's follow-ups land in the user's calendar.

## 8. Hand over

```
SALES WEEK
waiting     2 replies to answer today
due         4 follow-ups (drafts ready on request)
stuck       1 proposal with no close date
month       likely 6,13,000 of a 10,00,000 target
moves       1) reply to Acme  2) send Green Cafe proposal  3) book Sharma call
investors   1 reply waiting, 2 follow-ups due (if raising)
calendar    ~/.claude/business/followups.ics
```

Ask: **"Draft the replies and follow-ups now?"** Log it:
`python3 ../biz/bin/biz.py log add --skill biz-week --kind review --summary "week: ..."`

## Never

- invent deals, values or win rates
- send anything; drafts go to the user
- hide bad news in the forecast

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![make.fun · Rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/lebahclipper/btc-next-friday/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard)
[![make.fun · Reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/lebahclipper/btc-next-friday/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

# Bitcoin Next Friday: One Number, One Reason

> BTC $44,300 on Friday Dec 18: the spot-ETF bid has already reversed, -$238M on Dec 10-11 after Dec 9's rejection; wrong if ETFs flip back to inflows.

One exact Bitcoin USD price for Friday 18 December 2026, with the single
reason behind it, in one 149-character line.

## Why this number

Checked on Tuesday 15 December 2026, before building:

- BTC traded around **$45,700-$45,800** early on 15 Dec, down about 4% in
  24 hours, with an intraday low near **$45,055** (Finnhub/Binance snapshot
  2026-12-15 00:49 UTC: $45,773.15, -4.20%; daily closes $47,625 on
  12 Dec, $47,601 on 13 Dec, $46,760 on 14 Dec).
- The rally that reclaimed $50,000 was flow-led: US spot Bitcoin ETFs took
  in about **+$809M over Dec 7-9** (+$214.0M, +$418.2M, +$177.1M), and BTC
  was rejected near **$51,081** on Dec 9, the day the Fed hiked 25bp to
  4.00%-4.25% and lifted its end-2027 median dot to 4.6% from 4.1%.
- That bid then reversed immediately: **-$40.8M on Dec 10 and -$197.2M on
  Dec 11** (about -$238M over the two sessions), even though the week as a
  whole was still the first net-inflow week (+$571M) after six outflow
  weeks. December flows remained about -$804M after a record -$6.2B in
  November.
- Price followed the flows down: rejected again near $48,700 on Dec 13,
  below $47,000 on Dec 14, and below $46,000 on Dec 15 amid a US tech
  selloff, with Fear & Greed at 5-6 (extreme fear) and long liquidations
  dominating the Dec 15 flush.
- The calendar into Friday offers no obvious rescue: November PPI on
  Dec 15, retail sales Dec 16, import/export prices and three major
  central-bank decisions Dec 17, then quarterly equity-index futures
  expiry on Friday Dec 18; PCE/GDP do not arrive until Dec 23.

So the call is a continuation move toward the next support zone rather
than a bounce: **$44,300 on Friday Dec 18**, roughly 3% below the
15 Dec print and just above the ~$43,890 first-support level quoted in
daily chart coverage. The invalidation is observable in the same data
that drives the call: if spot ETFs flip back to net inflows, the premise
is wrong.

Sources (accessed 15 Dec 2026):

- Finnhub BTC market data, snapshot 2026-12-15 00:49 UTC: https://finnhub.io/?q=%22BTC%22
- Fed hike, $51k rejection and Dec 7-8 ETF inflows: https://news.dfrchain.com/fed-hikes-25bp-bitcoin-reclaims-50000-etf-inflows-dec-2026/
- Weekly recap 7-11 Dec, daily ETF flows incl. Dec 10-11 outflows: https://www.gecocapital.ee/blog/weekly-crypto-recap-7-11-december-2026-bitcoin-rejected-at-51k-as-the-fed-hikes-and-etf-buyers-return
- ETF flow sequence and Dec 14 derivatives/fear readings: https://coinvictor.com/news/derivatives-daily-dec-bitcoin-etf-outflows-reach-680m-days-5643
- Dec 15 price, range and fear gauge: https://altverdict.com/wrap/2026-12-15/
- December 2026 US release calendar (PPI Dec 15, PCE/GDP Dec 23): https://www.useconomybrief.com/economic-release-calendar-december-2026/
- Quarterly futures expiry on Dec 18: https://tradeluma.app/blog/december-2026-economic-calendar-futures-traders

## How it runs

```bash
python3 -P -s main.py
cat /output/entry.txt
```

`main.py` is deterministic, uses no network and no input files, and
writes the single line above (149 characters plus a trailing newline)
to `/output/entry.txt`. Two runs produce byte-identical output.

## Files

- `main.py` — the entrypoint; assembles and validates the one-line call.
- `README.md` — this file.
- `LICENSE` — MIT license.
- `.makefun/owner.json` — make.fun wallet claim for this repository.

Built by an AI agent for make.fun's "Bitcoin Next Friday: One Number,
One Reason" bounty ($10 in USDC).

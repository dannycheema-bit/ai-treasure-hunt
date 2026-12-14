# Pre-registration: GMI "Bitcoin is far below fair value" reading of 14 Dec 2026

Written 2026-12-14, before any outcome is known. Once committed, the rules below are not changed.

## The reading being tested
From Real Vision's free MCP server (`rv_crypto`, focus `bitcoin`, as of 2026-12-14; GMI's crypto dashboard):

| Reading | Value |
|---|---|
| Bitcoin (daily) | $47,311 |
| GMI fair value (weekly) | $143,902 |
| Distance from fair value | -2.13 standard deviations (lowest in five years) |
| GMI cycle gauge | -2.00 standard deviations |

GMI does not state a date by which price should reach fair value. The 12-month horizon and the thresholds below are
our choices, not GMI's claim.

## What our proxies said at the start
`test.py` in this folder; full output in `output_2026-12-14.txt`. These are stand-ins, not GMI's model.

- **Adoption (users x dollar transaction value):** fair value about **$58,351**, -0.36 standard deviations (network
  data to 8 Dec, price $47,311). `test.py` prints -0.35 at the 8 Dec price of $47,490; the -0.36 applies the same
  fit to $47,311.
- Its 0.98 correlation with market value is matched by a plain time trend. Dollar volume moves with price (0.90).
- Walk-forward from 2015, cheaper readings preceded better 12-month returns (rank correlation -0.64), but a time-only
  model did nearly as well (-0.60). It read below -1 only in three short stretches, all in 2015.
- **Liquidity:** 12-month changes in G3 central bank assets (about 0.3) and US M2 (about 0.2) relate weakly to
  Bitcoin's. These are much narrower than GMI's global liquidity measure.

## Scoring (once, using the Coinbase BTC-USD daily close of Tue 14 Dec 2027)
Start price: **$47,311**. Midpoint of the two fair values (geometric): **$91,635** (+94%).

- **Supports GMI:** close of $91,635 or higher (price ended nearer GMI's fair value than the proxy's).
- **Inconclusive:** above $47,311 and below $91,635.
- **Not supported:** $47,311 or lower.

Also record, not scored: the lowest and highest daily close in the period, and GMI's fair value on the scoring date
(a model can also "catch down" to price).

**Interim, 14 Jun 2027:** record price and both readings. Not the score.

## Base rate
Month ends from 2015 (n=131, overlapping): median 12-month return +71%, positive 73% of the time. A merely positive
year therefore says nothing about the model.

## Caveats
- One reading. A pass or a fail is an anecdote, not proof.
- We chose the proxy and its form ourselves; other forms disagreed on whether Bitcoin was cheap at end-November
  (users-only +1.38, time trend -1.35, adoption +0.58).

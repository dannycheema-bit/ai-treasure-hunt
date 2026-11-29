# Pre-registration: Visser risk-monitor "trigger" of 27 Nov 2026

Written 2026-11-29, before any outcome is known. Frozen from this commit: the rules below are not changed after the
start. Interim checks run in `../daily_tracker/check.py` and are **not the score**.

## The claim being tested
Jordi Visser's VisserLabs Cross-Asset Risk Monitor (weekly report, data 27 Nov 2026; subscriber material, notes kept
locally) has a bottoming playbook built from every episode since 2020:
- the composite score falling to -1 is an early warning;
- the **trigger** is the composite getting back above -1 after the S&P 500 has made its low;
- when the trigger came 5-10 trading days after the low (2020, 2023, 2024, April 2025), the S&P gained **9% to 17%
  over the next 60 trading days**;
- the failure mode is a 2022-style relief rally: the composite recovers but credit does not.

His report says the trigger fired on **27 Nov 2026**, 4 trading days after the 20 Nov low. This test asks whether the
S&P then behaves like his successful episodes.

## Fixed inputs
| Item | Value |
|---|---|
| Index | S&P 500 price index (Yahoo `^GSPC`, daily close) |
| Start | Close of Fri 27 Nov 2026: **7,297.49** |
| Reference low | Close of Fri 20 Nov 2026: **6,910.39** |
| Day 20 | Mon 28 Dec 2026 (NYSE trading days; holidays 25 Dec, 1 Jan, 18 Jan, 15 Feb excluded) |
| **Day 60 (scoring date)** | **Thu 25 Feb 2027** |

## Scoring (once, after the close on 25 Feb 2027)
**Primary:** 60-day S&P price return from 7,297.49.
- **Supported:** +9.0% or more (the bottom of his playbook range; 7,954.26 or higher).
- **Partly supported:** 0% to +9.0%.
- **Not supported:** below 0%.

**Secondary: the failure mode.** Did the S&P close below 6,910.39 at any time from 30 Nov 2026 to 25 Feb 2027? A close
below it means the 20 Nov low was not the low, so the trigger came *before* the low (his "relief rally" case), whatever
the 60-day return.

**Context only (not scored):** his weekly credit pillar. His confirmation step is credit back above -0.5. It was -0.80 on
27 Nov. We record it from each weekly report but cannot compute it independently (our replication of his credit
indicators differs by about 0.4).

## Baseline
Over all trading days since 1990, the S&P's 60-day return averaged +2.3% (median +3.0%), and was +9% or more 12.9% of
the time (yfinance, my calculation). A "supported" result beats the base rate by a wide margin; a "partly supported"
result does not distinguish the signal from an ordinary market.

## Caveats
- One episode. A pass or a fail is an anecdote, not proof the monitor works.
- The trigger came 4 trading days after the low, just outside the 5-10 day window his best episodes share.
- His report contains small inconsistencies about the trigger timing (see local notes); we use his stated date, 27 Nov.

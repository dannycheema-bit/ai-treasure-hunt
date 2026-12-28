# Pre-registration: six tests of Jordi Visser's 2027 outlook

Written 28 December 2026, before any start price is known. The rules below are frozen from this commit.
The outlook ("The Speed Is the Trade", 28 Dec 2026) is 22V subscriber material, so only his calls are named here, in our own words.
**The tests, dates and tickers are our choices, not his.** He gives direction and reasons, not scoring rules.

## The tests
| # | His call, in brief | Start (close) | End (close) | Supported if | Base rate |
|---|---|---|---|---|---|
| 1 | Risky stocks lead first in the rebound | 31 Dec 2026 | 5 Mar 2027 | SPHB beats QUAL | 50% of 43-day periods since 2013 |
| 2 | Quality takes over from about March | 5 Mar 2027 | 4 Jun 2027 | QUAL beats SPHB | 49% of 63-day periods since 2013 |
| 3 | Own AI builders that fund themselves; avoid or hedge debt-funded ones | 31 Dec 2026 | 31 Dec 2027 | GOOGL, AMZN, META beat CRWV, NBIS, IREN, APLD | None: too little history |
| 4 | Health care is the clearest business AI can't easily copy | 31 Dec 2026 | 31 Dec 2027 | XLV beats SPY | 13 of 27 years, 1999-2025 |
| 5 | Short-dated bonds hedge both of his risks | 31 Dec 2026 | 31 Dec 2027 | 2-year Treasury yield is lower | 23 of 49 years, 1977-2025 |
| 6 | Bitcoin over regional banks | 31 Dec 2026 | 31 Dec 2027 | IBIT beats KRE | Bitcoin beat KRE in 6 of 9 years, 2017-2025 |

## Rules
- **Returns:** total return from Yahoo closes adjusted for dividends and splits. Baskets are equal-weighted at the start and not rebalanced. No costs.
- **2-year yield:** FRED series DGS2, last value on or before each date.
- **A tie, or anything short of "supported", is not supported.** There is no partial score.
- **If a stock is bought or delisted:** use its last traded price, or the cash paid, held as cash to the end date.
- **If a fund closes:** use its last price in the same way.
- **Score each test once,** after its end date, with `score.py`. Interim looks are not results.
- The start prices are whatever Yahoo and FRED show for 31 Dec 2026. We may record them later; that does not change the rules.

## Reading the result
- Most tests are close to coin flips. By luck alone, five or more of six would come up about 11% of the time, so **four or fewer is not evidence of skill**.
- The tests overlap: 1 and 2 use the same two funds, and 1, 3 and 6 all depend on appetite for risk. Treat even five or six as weak evidence.
- Test 5 asks whether yields fell, not whether the hedge worked in a credit scare.
- Not tested: his rule to stay invested while credit holds, picking within computing stocks, and trading the political calendar. None gives a clear thing to score.

## Known before the start
- On 2026 prices to 24 Dec (to 18 Dec for test 5), used only to check the script, calls 3 and 4 would have won and calls 5 and 6 lost. That was before his outlook, so it is not evidence.
- Test 6 was first logged in `../visser_weekly_2026-12-27/SOURCE.md`; the rule is the same.
- Related: `../visser_risk_monitor_trigger_2026-11-27/PREREGISTRATION.md`, scored 25 Feb 2027.
- These notes are by Claude, made by Anthropic, which buys computing power and competes in the industry being tested.

This is research, not investment advice.

"""Score the six tests in PREREGISTRATION.md. Run after each end date: python score.py
Total returns: Yahoo closes adjusted for dividends and splits. 2-year yield: FRED DGS2."""
import io
import subprocess

import pandas as pd
import yfinance as yf

TESTS = [
    ("1 Beta leads first", ["SPHB"], ["QUAL"], "2026-12-31", "2027-03-05"),
    ("2 Then quality", ["QUAL"], ["SPHB"], "2027-03-05", "2027-06-04"),
    ("3 Self-funders", ["GOOGL", "AMZN", "META"], ["CRWV", "NBIS", "IREN", "APLD"], "2026-12-31", "2027-12-31"),
    ("4 Health care", ["XLV"], ["SPY"], "2026-12-31", "2027-12-31"),
    ("6 Trust trade", ["IBIT"], ["KRE"], "2026-12-31", "2027-12-31"),
]


def basket(px, names, start, end):
    """Equal weights at the start, no rebalancing, in percent."""
    return float((px.loc[end, names] / px.loc[start, names] - 1).mean() * 100)


def fred(series):
    url = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=" + series
    text = subprocess.run(["curl", "-s", "-m", "30", url], capture_output=True, text=True, check=True).stdout
    s = pd.read_csv(io.StringIO(text), index_col=0, parse_dates=True).iloc[:, 0]
    return pd.to_numeric(s, errors="coerce").dropna()


def main(tests=TESTS, rate=("2026-12-31", "2027-12-31")):
    names = sorted({n for t in tests for n in t[1] + t[2]})
    px = yf.download(names, start="2025-06-01", progress=False, auto_adjust=True)["Close"]
    today = pd.Timestamp.now(tz="America/New_York").tz_localize(None)
    for label, a, b, start, end in tests:
        # Not scored until the end-date session has closed.
        if today < pd.Timestamp(end) + pd.Timedelta(hours=16, minutes=30):
            print(f"{label}: not due until {end}")
            continue
        ra, rb = basket(px, a, start, end), basket(px, b, start, end)
        if pd.isna(ra) or pd.isna(rb):
            print(f"{label}: missing price, see the rules")
            continue
        print(f"{label}: {ra:+.1f}% vs {rb:+.1f}% -> {'SUPPORTED' if ra > rb else 'NOT SUPPORTED'}")
    y = fred("DGS2")
    if y.index[-1] < pd.Timestamp(rate[1]):
        print(f"5 Rates turn: not due until {rate[1]}")
    else:
        s, e = y[: rate[0]].iloc[-1], y[: rate[1]].iloc[-1]
        print(f"5 Rates turn: {s:.2f}% to {e:.2f}% -> {'SUPPORTED' if e < s else 'NOT SUPPORTED'}")


if __name__ == "__main__":
    main()

"""Brent Johnson's dollar-band claim: trouble usually follows when DXY leaves 85-105.

He gives no exact definition. Ours: "trouble" = S&P 500 falls 10%+ from a high set inside the
next 126 trading days, or VIX closes at 30+ in that window. An "exit" = first close outside the
band after at least 60 trading days inside it. Data: yfinance, fetched live, nothing saved.
"""
import numpy as np
import pandas as pd
import yfinance as yf

LO, HI, H, QUIET = 85, 105, 126, 60
d = yf.download(["DX-Y.NYB", "^GSPC", "^VIX"], start="1984-06-01", progress=False, auto_adjust=True)["Close"]
sp = d["^GSPC"].dropna()
dxy = d["DX-Y.NYB"].reindex(sp.index).ffill()
vix = d["^VIX"].reindex(sp.index)
a = sp.to_numpy()
rows = []
for i in range(len(a) - H):
    w = a[i : i + H + 1]
    rows.append(((w / np.maximum.accumulate(w) - 1).min(), vix.iloc[i : i + H + 1].max()))
f = pd.DataFrame(rows, index=sp.index[: len(rows)], columns=["fall", "vix"])
f["dxy"] = dxy.reindex(f.index)
f["trouble"] = (f.fall <= -0.10) | (f.vix >= 30)
f = f.loc["1990":]  # VIX starts in 1990
zone = np.select([f.dxy > HI, f.dxy < LO], ["above", "below"], "inside")
print("All days since 1990, share followed by trouble within 6 months:")
print(f.groupby(zone).trouble.agg(["mean", "size"]).round(2))
out = ((dxy < LO) | (dxy > HI)).to_numpy()
ex = [i for i in range(QUIET, len(out)) if out[i] and not out[i - QUIET : i].any()]
e = f.loc[[sp.index[i] for i in ex if sp.index[i] in f.index]]
print("\nExits:\n", e.round(3))
for side, m in (("above", e.dxy > HI), ("below", e.dxy < LO)):
    print(side, int(e[m].trouble.sum()), "of", int(m.sum()))

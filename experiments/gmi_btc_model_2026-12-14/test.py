"""Tests public-data proxies for GMI's Bitcoin fair-value model (GMI's formula and history are not published).
Run: .venv/bin/python experiments/gmi_btc_model_2026-12-14/test.py
Data: blockchain.info charts API and FRED CSV, fetched live, so revisions can move results slightly."""
import subprocess, io, json, urllib.request
import numpy as np, pandas as pd

def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "research-client"}), timeout=60).read()
def fredget(url):
    return subprocess.run(["curl","-sf","--retry","3","-m","60",url],capture_output=True,check=True).stdout
def chain(name):
    v = json.loads(get(f"https://api.blockchain.info/charts/{name}?timespan=all&format=json&sampled=false"))["values"]
    return pd.Series({pd.to_datetime(r["x"], unit="s"): r["y"] for r in v}).sort_index()
def fred(sid):
    d = pd.read_csv(io.BytesIO(fredget(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}")), index_col=0, parse_dates=True)
    return pd.to_numeric(d.iloc[:, 0], errors="coerce").dropna()

raw = {n: chain(n) for n in ["market-price", "market-cap", "n-unique-addresses", "estimated-transaction-volume-usd", "estimated-transaction-volume"]}
for n, s in raw.items(): print(n, s.index[0].date(), s.index[-1].date(), len(s))
m = lambda s, how="mean": getattr(s.resample("ME"), how)()
df = pd.DataFrame({
    "px": m(raw["market-price"], "last"), "cap": m(raw["market-cap"], "last"),
    "users": m(raw["n-unique-addresses"]), "usd": m(raw["estimated-transaction-volume-usd"]),
    "btc": m(raw["estimated-transaction-volume"]),
}).loc["2011-01":"2026-11"].dropna()
df = df[(df > 0).all(axis=1)]
L = np.log
x = {"Metcalfe (users x $ value)": L(df.users * df.usd), "Users only (squared)": 2 * L(df.users),
     "Time trend only": L(pd.Series((df.index - pd.Timestamp("2009-01-03")).days, index=df.index))}
y = L(df.cap)

print("\n--- correlations with log market cap")
for k, s in x.items(): print(f"{k:28s} levels {np.corrcoef(s,y)[0,1]:.3f}   12m changes {s.diff(12).corr(y.diff(12)):.3f}   1m changes {s.diff().corr(y.diff()):.3f}")

def walk(s, start="2015-01"):
    out = {}
    for t in df.loc[start:].index:
        a, b = s.loc[:t], y.loc[:t]
        slope, c = np.polyfit(a, b, 1)
        res = b - (c + slope * a)
        out[t] = (res.iloc[-1] / res.std(), res.iloc[-1])
    return pd.DataFrame(out, index=["z", "gap"]).T
models = {k: walk(s) for k, s in x.items()}
ma = L(df.px / df.px.rolling(10).mean())
models["Price vs 10m average"] = pd.DataFrame({"z": (ma - ma.expanding(24).mean()) / ma.expanding(24).std()}).loc["2015-01":]

fwd = {h: df.px.shift(-h) / df.px - 1 for h in (6, 12)}
print("\n--- walk-forward (fit on past only), month ends from 2015")
for h, f in fwd.items():
    j = f.loc["2015-01":].dropna()
    print(f"\nhorizon {h}m: all months n={len(j)} median {j.median():+.0%} positive {(j>0).mean():.0%}")
    for k, mm in models.items():
        z = mm.z.reindex(j.index)
        line = f"  {k:28s} rank corr z vs return {z.rank().corr(j.rank()):+.2f}"
        for lab, mask in [("z<-1", z < -1), ("-1..0", (z >= -1) & (z < 0)), ("z>0", z >= 0)]:
            s = j[mask]
            line += f" | {lab}: n={len(s)}" + (f" med {s.median():+.0%} pos {(s>0).mean():.0%} worst {s.min():+.0%}" if len(s) else "")
        print(line)

print("\n--- cheap episodes (z<-1), Metcalfe")
z = models["Metcalfe (users x $ value)"].z
low = z < -1
starts = z.index[low & ~low.shift(1, fill_value=False)]
for t in starts:
    after = df.px.loc[t:].iloc[:13]
    print(t.date(), f"z {z[t]:.2f} price {df.px[t]:,.0f}  lowest next 12m {after.min()/after.iloc[0]-1:+.0%}  12m later " + (f"{after.iloc[-1]/after.iloc[0]-1:+.0%}" if len(after)==13 else "n/a"))
print("latest proxy z:", {k: round(float(v.z.iloc[-1]), 2) for k, v in models.items()}, df.index[-1].date())
print("share of $ volume change explained by price (12m log changes corr):", round(L(df.usd).diff(12).corr(L(df.px).diff(12)), 3))

print("\n--- liquidity")
me = lambda s: s.resample("ME").last()
walcl, ecb, boj = me(fred("WALCL")), me(fred("ECBASSETSW")), me(fred("JPNASSETS"))
eur, jpy = me(fred("DEXUSEU")), me(fred("DEXJPUS"))
liq = {"G3 central bank assets (USD)": (walcl + ecb * eur + boj * 100 / jpy).dropna(), "US M2": me(fred("M2SL")),
       "Nasdaq-100 (not liquidity)": me(fred("NASDAQ100"))}
for k, s in liq.items():
    s = s.loc["2012-01":"2026-11"]
    lp, ls = L(df.px).loc["2012-01":], L(s)
    j = pd.concat([lp, ls], axis=1, keys=["p", "l"]).dropna()
    t = pd.Series(range(len(j)), index=j.index)
    print(f"\n{k}: levels corr {j.p.corr(j.l):.2f} (time counter alone {j.p.corr(t):.2f}); ends {j.index[-1].date()}")
    for h in (3, 12):
        print(f"   {h}m changes, liquidity leading by 0..6m:", " ".join(f"{lag}:{j.p.diff(h).corr(j.l.diff(h).shift(lag)):+.2f}" for lag in range(7)))
    for a, b in [("2012", "2018"), ("2019", "2026")]:
        print(f"   12m changes, lag 3m, {a}-{b}: {j.p.diff(12).corr(j.l.diff(12).shift(3).loc[a:b].reindex(j.index)):+.2f}")

print("\n--- latest proxy fair value (fit on all data, 30-day inputs)")
d = pd.concat({k: raw[k].resample("D").mean() for k in ["market-cap", "n-unique-addresses", "estimated-transaction-volume-usd", "market-price"]}, axis=1).dropna()
xx = L(d["n-unique-addresses"].rolling(30).mean() * d["estimated-transaction-volume-usd"].rolling(30).sum())
f = pd.concat([xx, L(d["market-cap"])], axis=1, keys=["x", "y"]).dropna().loc["2012-01":]
b, a = np.polyfit(f.x, f.y, 1)
res = f.y - (a + b * f.x)
price = d["market-price"].iloc[-1]
print(f.index[-1].date(), "price", round(price), "z", round(res.iloc[-1] / res.std(), 2), "implied fair value", round(price / np.exp(res.iloc[-1])))
p = raw["market-price"]
print("Bitcoin high, Oct 2021:", p.loc["2021-10"].max())

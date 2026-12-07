"""Weather before the events compared with the same time of year.

For every event, the window statistics are expressed as a percentile
among all windows of the same length that end within +/-15 days of the
same date in any year (Eq. 5.5). A Wilcoxon signed-rank test checks
whether the percentiles of all events differ from 50.
"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "weather" / "processed"
WINDOWS = [3, 10, 30, 90]   # days
HALF_WIDTH = 15             # days around the same date


def percentile(value, ref):
    ref = ref.dropna()
    return 100 * ((ref < value).mean() + 0.5 * (ref == value).mean())


w = pd.read_csv(PROC / "weather_glacier_daily.csv", index_col="date", parse_dates=True)
ev = pd.read_csv(PROC / "events_weather.csv", parse_dates=["date_min"])

# same statistics for windows ending on every day of the record
daily = pd.DataFrame(index=w.index)
for n in WINDOWS:
    daily[f"T_mean_{n}d"] = w["T_glacier"].rolling(n).mean()
    daily[f"PDD_{n}d"] = w["T_glacier"].clip(lower=0).rolling(n).sum()
    daily[f"precip_{n}d"] = w["precip"].rolling(n).sum()
    daily[f"sunshine_{n}d"] = w["sunshine"].rolling(n).sum() / 60
variables = list(daily.columns)
doy = daily.index.dayofyear.values

pct = pd.DataFrame(index=ev["event_id"], columns=variables, dtype=float)
for _, e in ev.iterrows():
    diff = np.abs(doy - e["date_min"].dayofyear)
    same_season = np.minimum(diff, 365 - diff) <= HALF_WIDTH
    for v in variables:
        pct.loc[e["event_id"], v] = percentile(e[v], daily.loc[same_season, v])

pct = pct.round(0)
pct.to_csv(PROC / "events_weather_percentiles.csv")

summary = pd.DataFrame({
    "median_percentile": pct.median(),
    "p_value": [wilcoxon(pct[v].dropna() - 50).pvalue for v in variables],
}).round(3)
summary.to_csv(PROC / "weather_test_summary.csv", index_label="variable")
print(summary.to_string())

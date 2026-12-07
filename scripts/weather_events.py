"""Weather in the 3, 10, 30 and 90 days before each event.

Each window ends at date_min, the last image before the event, so it
only contains weather from before the break-off.
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "weather" / "processed"
EVENTS = ROOT / "data" / "weissmies" / "events.csv"
WINDOWS = [3, 10, 30, 90]   # days


def window_stats(w, end, n):
    x = w.loc[end - pd.Timedelta(days=n - 1):end]
    return {
        f"T_mean_{n}d": x["T_glacier"].mean(),
        f"PDD_{n}d": x["T_glacier"].clip(lower=0).sum(),
        f"precip_{n}d": x["precip"].sum(),
        f"sunshine_{n}d": x["sunshine"].sum() / 60,   # hours
    }


w = pd.read_csv(PROC / "weather_glacier_daily.csv", index_col="date", parse_dates=True)
ev = pd.read_csv(EVENTS, encoding="utf-8-sig", parse_dates=["date_min"])

rows = []
for _, e in ev.iterrows():
    row = {"event_id": e["event_id"], "date_min": e["date_min"], "sector": e["sector"]}
    for n in WINDOWS:
        row.update(window_stats(w, e["date_min"], n))
    rows.append(row)

result = pd.DataFrame(rows).round(1)
result.to_csv(PROC / "events_weather.csv", index=False)
print(result[["event_id", "date_min", "T_mean_10d", "PDD_30d", "precip_30d"]].to_string(index=False))

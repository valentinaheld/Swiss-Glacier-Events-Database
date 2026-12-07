"""Daily temperature at the release zone (about 3750 m a.s.l.).

The temperature at Gornergrat is extrapolated with a daily lapse rate
from the difference between Gornergrat and Grächen (Eqs. 5.2 and 5.3).
On days without data at Gornergrat, Grächen and the mean lapse rate are
used. Precipitation and sunshine are taken from Grächen.
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "weather" / "raw"
PROC = ROOT / "data" / "weather" / "processed"
Z_GLACIER = 3750   # m a.s.l., estimated from the swisstopo map

stations = pd.read_csv(RAW / "ogd-smn_meta_stations.csv", sep=";", encoding="latin-1")
z = stations.set_index("station_abbr")["station_height_masl"]
z_gor, z_grc = z["GOR"], z["GRC"]

gor = pd.read_csv(PROC / "gornergrat_daily.csv", index_col="date", parse_dates=True)
grc = pd.read_csv(PROC / "graechen_daily.csv", index_col="date", parse_dates=True)

lapse = (gor["T_mean"] - grc["T_mean"]) / (z_gor - z_grc)   # °C per m
mean_lapse = lapse.mean()

w = pd.DataFrame(index=grc.index)
w["lapse_rate"] = lapse
w["T_glacier"] = gor["T_mean"] + lapse * (Z_GLACIER - z_gor)
w["T_max_glacier"] = gor["T_max"] + lapse * (Z_GLACIER - z_gor)

missing = w["T_glacier"].isna()
w.loc[missing, "T_glacier"] = grc["T_mean"] + mean_lapse * (Z_GLACIER - z_grc)
w.loc[missing, "T_max_glacier"] = grc["T_max"] + mean_lapse * (Z_GLACIER - z_grc)

w["precip"] = grc["precip"]
w["sunshine"] = grc["sunshine"]
w.to_csv(PROC / "weather_glacier_daily.csv")

print(f"mean lapse rate: {100 * mean_lapse:.2f} °C per 100 m")
print(f"days filled with the mean lapse rate: {missing.sum()}")

"""Daily MeteoSwiss data for Gornergrat (GOR) and Grächen (GRC).

Input: Open Government Data files from MeteoSwiss (SwissMetNet, daily),
ogd-smn_<station>_d_historical.csv and ogd-smn_<station>_d_recent.csv,
downloaded from https://data.geo.admin.ch (collection ch.meteoschweiz.ogd-smn).
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "weather" / "raw"
OUT = ROOT / "data" / "weather" / "processed"
START = "2018-01-01"

PARAMETERS = {
    "tre200d0": "T_mean",     # daily mean air temperature (°C)
    "tre200dx": "T_max",      # daily maximum air temperature (°C)
    "rre150d0": "precip",     # daily precipitation (mm)
    "sre000d0": "sunshine",   # daily sunshine duration (min)
}


def load_station(code):
    files = [RAW / f"ogd-smn_{code}_d_{part}.csv" for part in ("historical", "recent")]
    df = pd.concat(pd.read_csv(f, sep=";", encoding="latin-1") for f in files)
    df["date"] = pd.to_datetime(df["reference_timestamp"], dayfirst=True).dt.normalize()
    df = df.drop_duplicates("date").sort_values("date")
    df = df[df["date"] >= START]
    return df[["date", *PARAMETERS]].rename(columns=PARAMETERS).set_index("date")


OUT.mkdir(parents=True, exist_ok=True)
for code, name in [("gor", "gornergrat"), ("grc", "graechen")]:
    df = load_station(code)
    df.to_csv(OUT / f"{name}_daily.csv")
    print(f"{name}: {df.index.min():%Y-%m-%d} to {df.index.max():%Y-%m-%d}, "
          f"missing values: {df.isna().sum().to_dict()}")

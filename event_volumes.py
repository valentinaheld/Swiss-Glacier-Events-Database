"""Pixel area and estimated volume of each event.

Volumes are scaled from the reference event of 2 July 2019
(Eq. 5.1 in the report):

    V_i = V_ref * A_px,i / A_px,ref

with V_ref = 150,000 m3 (upper estimate) and 100,000 m3 (lower estimate).
The sizes from rectangle_sizes.py are written into events.csv.
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
EVENTS = ROOT / "data" / "weissmies" / "events.csv"
SIZES = ROOT / "data" / "weissmies" / "rectangle_sizes.csv"

REF_IMAGE = "20190702T040343Z"
V_REF_UPPER = 150_000   # m3
V_REF_LOWER = 100_000   # m3

ev = pd.read_csv(EVENTS, encoding="utf-8-sig")
sizes = pd.read_csv(SIZES).set_index("image")

ev["width_px"] = ev["image_reference"].map(sizes["width_px"])
ev["height_px"] = ev["image_reference"].map(sizes["height_px"])
ev["area_px"] = (ev["width_px"] * ev["height_px"]).round(2)

a_ref = ev.loc[ev["image_reference"] == REF_IMAGE, "area_px"].item()
ev["magnitude_vol_m3"] = (V_REF_UPPER * ev["area_px"] / a_ref).round(2)
ev["vol_min_m3"] = (V_REF_LOWER * ev["area_px"] / a_ref).round(2)

ev.to_csv(EVENTS, index=False)

v = ev["magnitude_vol_m3"]
print(f"reference area: {a_ref:,.0f} px2")
print(f"{len(ev)} events, median {v.median():,.0f} m3, "
      f"range {v.min():,.0f} to {v.max():,.0f} m3")

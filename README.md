# Swiss Glacier Events Database

Catalog of ice avalanches from Swiss hanging glaciers, built from monitoring camera images. The first glacier in the database is the hanging glacier of Triftgletscher on the northwest face of the Weissmies (Valais), with 29 events from July 2018 to April 2026.

The data and scripts belong to the project work *Ice avalanches at Weissmies: An event catalog from monitoring camera images* (V. Held, ETH Zürich, 2026).

## Contents

```
data/
  metadata/glaciers.csv        one row per glacier
  weissmies/events.csv         one row per event
  weissmies/rectangles/        bounding rectangles (*.svg) and peak lines (*_line.svg)
  weather/raw/                 MeteoSwiss daily data (not included, see below)
scripts/                       Python scripts for all calculations and figures
data_dictionary.md             description of all fields
```

All fields are described in [data_dictionary.md](data_dictionary.md). Coordinates are in LV95, dates in YYYY-MM-DD and times in UTC.

## Running the scripts

Requires Python 3.9 or newer with pandas, NumPy, SciPy, Matplotlib and Pillow. Run the scripts from the `scripts` folder in this order:

1. `rectangle_sizes.py` – size of the bounding rectangles
2. `line_lengths.py` – check of the image scale
3. `event_volumes.py` – pixel area and volume of each event
4. `weather_prepare.py` – MeteoSwiss data for Gornergrat and Grächen
5. `weather_glacier.py` – temperature at the release zone
6. `weather_events.py` – weather before each event
7. `weather_comparison.py` – percentiles and Wilcoxon test
8. `report_figures.py` – figures

For steps 4 to 7, download the daily files of the stations GOR and GRC (`ogd-smn_gor_d_historical.csv`, `ogd-smn_gor_d_recent.csv`, and the same for `grc`) and `ogd-smn_meta_stations.csv` from the [MeteoSwiss Open Government Data](https://data.geo.admin.ch/browser/index.html#/collections/ch.meteoschweiz.ogd-smn) into `data/weather/raw/`.

The camera images belong to GEOPRÆVENT AG and are not included. `fig_example_event.py` and `fig_geometry.py` therefore only run with the images in a folder `images/`.

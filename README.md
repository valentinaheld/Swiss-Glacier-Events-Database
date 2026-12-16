# Swiss Glacier Events Database

Catalog of ice avalanches from Swiss hanging glaciers, built from monitoring camera images. The first glacier in the database is the hanging glacier of Triftgletscher on the northwest face of the Weissmies (Valais), with 29 events from July 2018 to April 2026.

The data and scripts belong to the project work *Ice avalanches at Weissmies: An event catalog from monitoring camera images* (V. Held, ETH Zürich, 2026).

## Contents

```
data/
  metadata/glaciers.csv        one row per glacier
  weissmies/events.csv         one row per event
  weissmies/rectangle_sizes.csv  size of the bounding rectangles
  weissmies/line_lengths.csv   peak-to-peak line (image scale check)
  eiger/events.csv             one row per event
  weisshorn/events.csv         one row per event
  weather/raw/                 MeteoSwiss daily data (GOR, GRC)
scripts/                       Python scripts for all calculations and figures
data_dictionary.md             description of all fields
```

All fields are described in [data_dictionary.md](data_dictionary.md). Coordinates are in LV95, dates in YYYY-MM-DD and times in UTC.

## Running the scripts

Requires Python 3.9 or newer with pandas, NumPy, SciPy, Matplotlib and Pillow. Run the scripts in this order:

1. `rectangle_sizes.py` – size of the bounding rectangles
2. `line_lengths.py` – check of the image scale
3. `event_volumes.py` – pixel area and volume of each event
4. `weather_prepare.py` – MeteoSwiss data for Gornergrat and Grächen
5. `weather_glacier.py` – temperature at the release zone
6. `weather_events.py` – weather before each event
7. `weather_comparison.py` – percentiles and Wilcoxon test
8. `report_figures.py` – figures

Steps 1 and 2 need the SVG files of the rectangles and lines, which are stored together with the camera images and are not included. Their results are included in `data/weissmies/`, so all following steps can be run directly.

The MeteoSwiss daily data used in this work are included in `data/weather/raw/` (Source: MeteoSwiss, Open Government Data, CC BY 4.0).

The camera images belong to GEOPRÆVENT AG and are not included. `fig_example_event.py` therefore only runs with the images in a folder `images/`. The outline figures of the glacier geometry were drawn by hand in Affinity.

## License and citation

Data: CC BY 4.0. Please cite as: Held, V. (2026): Swiss Glacier Events Database, https://github.com/valentinaheld/Swiss-Glacier-Events-Database

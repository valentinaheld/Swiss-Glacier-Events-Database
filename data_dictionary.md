# Data Dictionary

This file explains the columns of the CSV files in this dataset. The database is designed as a set of linked tables to analyze ice avalanche dynamics. Events are linked to glaciers via `glacier_id`.

General conventions:
* Coordinates: Swiss coordinate system CH1903+/LV95 (EPSG:2056), in meters.
* Dates: ISO 8601, YYYY-MM-DD.
* Times: HH:MM, always in UTC (not local time).
* Empty cell = unknown / not available.

## glaciers.csv (Metadata)
One row per glacier.
* **glacier_id** (string): Unique identifier of the glacier in this database. Format: country code + 3 letters (e.g. CH-TRI).
* **sgi_id** (string): Identifier of the glacier in the Swiss Glacier Inventory (SGI), used to link to GLAMOS data (e.g. B51-13).
* **name** (string): Common name of the glacier, with the mountain in brackets if needed.
* **canton** (string): Swiss canton where the glacier is located.
* **x_LV95** (number, m): Easting of a reference point on the glacier, LV95.
* **y_LV95** (number, m): Northing of a reference point on the glacier, LV95.
* **elevation_min_m** (integer, m a.s.l.): Minimum elevation of the glacier.
* **elevation_max_m** (integer, m a.s.l.): Maximum elevation of the glacier.
* **years_covered** (string): Period covered by the event catalog for this glacier (e.g. 2018-2026).
* **corr_weather_stat** (string): Corresponding MeteoSwiss weather station(s), separated by a semicolon (e.g. GOR; GRC), used to link weather data to events.

## events.csv (Ice Avalanche Catalog)
One row per ice avalanche event. One file per glacier.
* **event_id** (integer): Unique number of the event (1, 2, 3, ...). Never reused.
* **glacier_id** (string): Glacier where the event occurred; refers to `glacier_id` in glaciers.csv.
* **sector** (integer): Sector of the glacier where the event released.
* **date_min** (date, YYYY-MM-DD): Earliest possible date of the event (last image before the event).
* **date_max** (date, YYYY-MM-DD): Latest possible date of the event (first image after the event). Same as date_min if the date is known exactly.
* **time_min** (time, HH:MM, UTC): Time of the last image before the event.
* **time_max** (time, HH:MM, UTC): Time of the first image after the event.
* **height_px** (number, pixels): Height of the minimum bounding rectangle around the event in the camera image (image size 7952 × 5304 px).
* **width_px** (number, pixels): Width of the minimum bounding rectangle around the event in the camera image.
* **area_px** (number, pixels²): Area of the bounding rectangle, height_px × width_px.
* **magnitude_vol_m3** (number, m³): Estimated volume, upper estimate (reference volume 150,000 m³).
* **vol_min_m3** (number, m³): Estimated volume, lower estimate (reference volume 100,000 m³).
* **notes** (string): Type of failure, judged from the images before and after the event: `wedge` (narrow block breaking off the front), `slab` (wide plate released parallel to the slope) or `unclear`.
* **trigger_type** (string): Suspected mechanism controlling the release.
* **image_reference** (string): File name of the first camera image showing the event.
* **data_source** (string): Origin of the cataloged event (e.g. camera image, Geoformer preliminary catalog, published literature).

## weissmies/rectangle_sizes.csv
* **image** (string): File name of the event image.
* **width_px**, **height_px** (number, pixels): Side lengths of the bounding rectangle.
* **rotation_deg** (number, °): Rotation of the rectangle in the image (0 = horizontal).

## weissmies/line_lengths.csv
* **image** (string): File name of the event image.
* **line_px** (number, pixels): Length of the line between the two peaks, used to check that the image scale stayed constant.

# Pakistan Flood Risk app

A simple 5-day flood risk check for 126 districts. It is a screening tool, not an official warning.
This folder was made by `Pakistan_Flood_App_V12_FINAL.py`.

## Put it online

1. Make a **public** repository on https://github.com. Upload everything in this folder, including the
   `.github` and `.streamlit` folders and the whole `data` folder.
2. Open **Actions**, choose **Update flood data**, and press **Run workflow** once to test it.
3. Go to https://share.streamlit.io, choose your repository, and set the main file to `app.py`.

GitHub then fetches new data every 6 hours. If that stops, the app fetches the data itself.

## How the colour is chosen

| Colour | Rain in 1 day | Rain in 3 days | River |
|---|---|---|---|
| Watch | above the local limit (20-40 mm) | above the local limit (30-80 mm) | above a normal yearly peak |
| High | above the local limit (50-100 mm) | above the local limit (75-150 mm) | above a 1-in-5-year peak |

A flood model also adds Watch or High. It looks at rain nearby, rain upstream, wet ground, height, drainage
and past floods. It was trained on satellite flood records from 2007-2018.

Snow is not counted as flood water (days with a mean temperature of 1 C or less).

The highest signal decides. Local rain limits come from your NASA POWER history, 2007-2018 only.
They are in `data/points.csv`, so you can change them.

## Files

| File | Job |
|---|---|
| `app.py` | The screen people see |
| `flood_core.py` | Gets the data and works out the risk |
| `update_data.py` | Refreshes the data (GitHub runs it) |
| `check_apis.py` | Tests every data link |
| `setup_rivers.py` | One-time river setup |
| `data/model.json` | The trained flood model |
| `data/test_results.json` | Results of the test on past floods |
| `data/archive/` | One saved forecast per day, for training a real model later |

## Data sources

NASA GEOS-FP forecast (GMAO/NCCS), NASA POWER, NASA GIBS/LANCE VIIRS flood map, Open-Meteo (CC BY 4.0, free for
non-commercial use), GloFAS (Copernicus), geoBoundaries districts (2019), GeoNames towns (CC BY 4.0).

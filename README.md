# 🌧️ Pakistan Flood Risk

**A free 5-day flood risk check for all of Pakistan, covering 126 districts and tested on 58 real district floods.**

### 👉 [Open the live app](https://pakistan-flood-risk-rfuryytjbkrveud5jkkdwl.streamlit.app/)

> ⚠️ **Test version. This is not an official warning.** Always check the
> [Flood Forecasting Division (FFD)](https://ffd.pmd.gov.pk/) before you act. A **No alert** result does not mean there is no danger.

## Key results

| | |
|---|---|
| 🎯 Real district floods caught (2020-2026) | **45 of 58 (78%)** |
| 📅 Floods caught with forecasts issued 3 days before | **27 of 34 (79%)** |
| 🔔 Ordinary 5-day monsoon periods wrongly flagged | **16%** (rain signals only) |
| 🗺️ Coverage | **126 districts, 418 searchable names** |

## Why this project

Floods hit Pakistan almost every year. Forecast data is public, but it is hard for most people to read.
This app turns it into one colour and one plain sentence for each district.

## What the app shows

- **Search box** for districts and towns
- **5-day risk card:** No alert, Snow, Watch or High for each day
- **English and Urdu:** one tap changes the language. Add `?lang=ur` to the link to open it in Urdu
- **"Why this result?":** shows which of the three checks found a flood risk
- **One plain sentence** that explains the risk
- **Coloured map** of Pakistan
- **Satellite flood picture** from NASA (optional layer)
- **Last update time** and links to official FFD and PMD pages

| Colour | Meaning |
|---|---|
| 🟢 No alert | No flood signs expected |
| 🔵 Snow | Heavy snow, but no flood signs. Roads may close |
| 🟡 Watch | Stay alert and check the news |
| 🔴 High | Be ready and follow official advice |
| ⚪ No data | Data missing, check official warnings |

## How it works

```mermaid
flowchart LR
    A[NASA GEOS-FP rain forecast] --> D[Heavy-rain check]
    B[Open-Meteo rain and temperature] --> D
    A --> E[Flood model]
    B --> E
    C[GloFAS river flow] --> F[River check]
    D --> G[Highest signal decides the colour]
    E --> G
    F --> G
```

1. **Heavy-rain check.** Forecast rain over 1 and 3 days is compared with a local limit for each area.
2. **Flood model.** A logistic regression looks at rain nearby, rain upstream, wet ground, height, drainage and past floods.
3. **River check.** Forecast flow at 22 river points is compared with yearly flood peaks from 2010-2021.

The highest of the three signals decides the colour. Snow is not counted as flood water. The app separates rain from snow using the
forecast rain amount and the temperature. Heavy snow gets its own blue "not a flood" message.
If data is missing, the app shows grey or a notice.

### How the model was trained

- **Flood records:** 733 satellite checks from 32 flood events, 2007-2018 (Global Flood Database)
- **Weather history:** NASA POWER daily data for 96 areas of Pakistan, from 2007
- **Land data:** NASADEM height and HydroSHEDS drainage
- **Testing rule:** the model was scored only on flood events kept out of its training

## Test results

### 1. Floods kept out of training, 2007-2018

| | Heavy-rain check only | Heavy-rain check + model |
|---|---|---|
| Flooded cases caught | 34% | **81%** |
| Ordinary 10-day periods wrongly flagged | 3% | 11% |

### 2. Real floods, 2020-2026

None of these floods was used in training. This table uses the rain that really fell, without river levels.

| Flood | Districts caught |
|---|---|
| Sindh rain floods, Aug 2020 | 5 of 5 |
| Karachi floods, Aug 2020 | 1 of 1 |
| Balochistan flash floods, Jul 2022 | 4 of 4 |
| Koh-e-Suleman hill torrents, Aug 2022 | 2 of 2 |
| Sindh super floods, Aug 2022 | 4 of 4 |
| Kabul River at Nowshera, Aug 2022 | 1 of 1 |
| Sutlej River floods, Aug 2023 | 0 of 7 |
| KP spring floods, Apr 2024 | 7 of 7 |
| Sindh and south Punjab, Aug 2024 | 6 of 6 |
| KP flash floods, Aug 2025 | 3 of 6 |
| Punjab river floods, Aug 2025 | 8 of 8 |
| South Punjab Chenab floods, Sep 2025 | 2 of 3 |
| Nasirabad rain floods, Jul 2026 | 0 of 4 |
| **Total, rain signals only** | **43 of 58 (74%)** |
| **Total, with river levels added** | **45 of 58 (78%)** |

### 3. Forecasts exactly as they were issued, 2024-2026

| Rain used | Floods caught | Also flagged about a month from the flood |
|---|---|---|
| Rain that really fell | 26 of 34 | 18 of 34 |
| Forecast issued 1 day before | 27 of 34 | 13 of 34 |
| Forecast issued 3 days before | 27 of 34 | 14 of 34 |

This test used Open-Meteo's archived forecasts. Some of the "other dates" may have had smaller floods.

📄 **Full evidence:** [TEST_REPORT.html](TEST_REPORT.html) lists every district, date, result and source.
Download the file and open it in a browser to read it.

## Known limits

- It misses about 1 in 5 floods, and many alerts are not followed by a flood.
- It mostly missed the 2023 Sutlej floods, when the water came from India.
- It can miss sudden cloudbursts, such as those in KP in August 2025.
- Days 4 and 5, and false alarms from river levels, have not been tested.
- It does not check for avalanches, landslides, glacier floods, fast snowmelt or dam releases.
- The 58 floods come from news and aid reports, so smaller floods may be missing.

## Data sources

| Source | Used for |
|---|---|
| [NASA GEOS-FP](https://www.nccs.nasa.gov/) | 5-day rain forecast |
| [NASA POWER](https://power.larc.nasa.gov/) | Rain history and recent rain |
| [NASA GIBS / LANCE](https://earthdata.nasa.gov/data/tools/flood) | Satellite flood picture |
| [Open-Meteo](https://open-meteo.com/) | Second rain forecast and temperature |
| [GloFAS through Open-Meteo](https://open-meteo.com/en/docs/flood-api) | River flow forecast |
| Global Flood Database | Satellite flood records for training |
| NASADEM and HydroSHEDS | Height and drainage |
| geoBoundaries (2019) and GeoNames | District map and town names |

Newer districts appear inside their older ones. Boundaries are for display only.

## Run it on your computer

You need Python 3.9 or newer. No API key is needed.

```bash
pip install -r requirements.txt
streamlit run app.py
```

To test every data link:

```bash
python check_apis.py
```

## Files

| File | Job |
|---|---|
| `app.py` | The screen people see |
| `flood_core.py` | Gets live data and works out the risk |
| `texts.py` | All words in the app, in English and Urdu |
| `data_pack.py` | Districts, rain limits, trained model and river levels |
| `update_data.py` | Fetches new data and saves the daily forecast |
| `check_apis.py` | Tests every data link |
| `requirements.txt` | Python packages |
| `TEST_REPORT.html` | Full test results with sources |

## Next steps

- [ ] Save every daily forecast and compare it with real floods after the 2027 monsoon
- [ ] Add rain over the Indian side of the Sutlej, Ravi and Chenab
- [ ] Reduce extra alerts in the monsoon

## Use and disclaimer

This project is for research, education and public awareness. Please keep it **non-commercial**, because some data
sources do not allow commercial use. The app comes with no guarantee. Do not use it as the only basis for safety decisions.

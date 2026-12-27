"""Run this first. It tests every data link the app needs and prints OK or PROBLEM."""
from datetime import datetime, timezone
import flood_core as fc
now = datetime.now(timezone.utc)
P = [p for p in fc.read_csv("points.csv") if p["district"] in ("Rawalpindi", "Sukkur")]


def nasa():
    d, run = fc.fetch_nasa_forecast(P, now)
    return f"run {run}, {len(d[0])} full days, Rawalpindi {d[0]}"


def river():
    f = fc.fetch_rivers([dict(lat=27.68, lon=68.85)])[0]
    return f"Indus near Sukkur, {len(f)} days"


def gibs():
    url, day = fc.satellite_picture(now)
    if not url:
        raise RuntimeError("no picture for the last 4 days")
    return f"picture for {day}"


TESTS = [
        ("NASA GEOS-FP 5-day rain forecast", "main source; Open-Meteo is used if it fails", nasa),
        ("NASA POWER recent rain", "extra fact only", lambda: "%.1f mm in 7 days to %s" % fc.fetch_nasa_recent(33.6, 73.0, now)),
        ("NASA satellite flood map", "map layer only", gibs),
        ("Open-Meteo rain forecast", "backup source", lambda: f"{len(fc.fetch_open_meteo(P)[0])} days"),
        ("GloFAS river flow", "river risk", river),
        ("PMD / FFD website", "link only", lambda: f"{len(fc.get(fc.FFD_URL).content)} bytes")]
for name, need, fn in TESTS:
    try:
        print(f"OK       {name}: {fn()}")
    except Exception as ex:
        print(f"PROBLEM  {name} ({need}): {ex}")

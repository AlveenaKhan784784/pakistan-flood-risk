"""Finds the main river cell at each barrage, and its normal and high flow. Needed once.

Writes data/river_points.csv. If it stops half way, run it again: finished rivers are kept.
It uses the 92 monsoon days of 12 years, which keeps it inside Open-Meteo's free hourly limit.
"""
import csv, statistics, sys, time
import flood_core as fc

OUT = fc.DATA / "river_points.csv"
YEARS = range(2010, 2022)
COLS = "river_point lat lon districts watch_flow high_flow years".split()


def patient(rows, **dates):
    """If the free limit is reached, wait and try again."""
    for wait in (70, 300, 1500, 0):
        try:
            return fc._batches(fc.OPEN_METEO_FLOOD, rows, dict(daily="river_discharge", **dates))
        except RuntimeError as ex:
            if not wait:
                raise
            print(f"   the service said '{ex}'. Waiting {wait} seconds, then trying again...", flush=True)
            time.sleep(wait)


def main():
    done = {r["river_point"]: r for r in fc.read_csv("river_points.csv")}
    todo = [r for r in fc.read_csv("river_places.csv") if r["river_point"] not in done]
    for i, r in enumerate(todo, 1):
        la, lo = float(r["lat"]), float(r["lon"])
        # the strongest flow within about 10 km is taken as the main river
        near = [dict(lat=round(la + a * .05, 3), lon=round(lo + b * .05, 3))
                for a in range(-2, 3) for b in range(-2, 3)]
        js = patient(near, start_date="2021-08-01", end_date="2021-08-07")
        flow = [statistics.mean([v for v in j["daily"]["river_discharge"] if v is not None] or [0]) for j in js]
        best = near[flow.index(max(flow))]
        peaks = []
        for y in YEARS:
            v = patient([best], start_date=f"{y}-06-16", end_date=f"{y}-09-15")[0]["daily"]["river_discharge"]
            v = [x for x in v if x is not None]
            if v:
                peaks.append(max(v))
        if len(peaks) < 10:
            print(f"   {r['river_point']}: too little history, skipped", flush=True)
            continue
        # watch = a normal yearly peak; high = a peak passed in about 1 year out of 5
        x = dict(r, lat=best["lat"], lon=best["lon"], watch_flow=round(statistics.median(peaks), 1),
                 high_flow=round(statistics.quantiles(peaks, n=5, method="inclusive")[3], 1), years=len(peaks))
        done[r["river_point"]] = x
        tmp = OUT.with_suffix(".tmp")
        with open(tmp, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, COLS)
            w.writeheader()
            w.writerows(done.values())
        tmp.replace(OUT)
        print(f"   {i}/{len(todo)} {r['river_point']}: watch {x['watch_flow']} m3/s, high {x['high_flow']} m3/s", flush=True)
        time.sleep(25)
    print("   River points ready:", len(done), flush=True)


if __name__ == "__main__":
    try:
        main()
    except Exception as ex:
        print("   River setup stopped:", ex, "- run the script again later. Finished rivers are kept.", flush=True)
        sys.exit(1)

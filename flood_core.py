"""Data and risk rules for the Pakistan flood risk app. No Streamlit code in here."""
from __future__ import annotations
import base64, csv, gzip, json, math, re, time, zlib
from datetime import datetime, timedelta, timezone
from pathlib import Path
import requests

DATA = Path(__file__).parent / "data"
LATEST = DATA / "latest.json"
PKT = timezone(timedelta(hours=5))
UA = {"User-Agent": "pakistan-flood-risk-app/1.0"}

NASA_FCST = ("https://opendap.nccs.nasa.gov/dods/GEOS-5/fp/0.25_deg/fcast/"
             "tavg3_2d_smp_Nx/tavg3_2d_smp_Nx.{run}")
NASA_POWER = "https://power.larc.nasa.gov/api/temporal/daily/point"
NASA_GIBS_WMS = "https://gibs.earthdata.nasa.gov/wms/epsg3857/best/wms.cgi"
OPEN_METEO = "https://api.open-meteo.com/v1/forecast"
OPEN_METEO_FLOOD = "https://flood-api.open-meteo.com/v1/flood"
FFD_URL = "https://ffd.pmd.gov.pk/"
PMD_URL = "https://www.pmd.gov.pk/en/"



def unpack_data():
    """If the data folder is missing or incomplete, make it from data_pack.py."""
    try:
        from data_pack import PACK
    except ImportError:
        return
    DATA.mkdir(parents=True, exist_ok=True)
    for name, text in PACK.items():
        p = DATA / name
        if not p.exists() or p.stat().st_size == 0:
            tmp = p.with_name(name + ".tmp")
            tmp.write_bytes(zlib.decompress(base64.b85decode("".join(text.split()))))
            tmp.replace(p)


unpack_data()

DAYS = 5
VERSION = 3                    # results saved by an older app are ignored
NO_SNOW_ABOVE_C = 6.0         # at or above this daily mean temperature all of it is rain
SNOW_BELOW_C = 1.0            # at or below this daily mean temperature all of it is snow
SNOW_DISTRICTS = {"Skardu", "Gilgit", "Astore", "Hunza", "Nagar", "Ghizer", "Ghanche", "Diamer", "Shigar", "Kharmang", "Chitral",
                  "Upper Dir", "Lower Dir", "Swat", "Kohistan", "Shangla", "Battagram", "Mansehra", "Abbottabad", "Kurram",
                  "Azad Jammu and Kashmir", "Ziarat"}
HEAVY_SNOW_MM = 15             # mm of melted water in one day, roughly 15 cm of fresh snow or more
LEVEL_NAME = {None: "NO DATA", 0: "LOW", 1: "WATCH", 2: "HIGH"}

# NASA grid box that covers Pakistan (index numbers of the 0.25 x 0.3125 degree grid)
LAT0, LAT1, LON0, LON1 = 453, 511, 768, 828


def read_csv(name):
    p = DATA / name
    if not p.exists():
        return []
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def get(url, params=None, timeout=60, tries=2):
    err = None
    for k in range(tries):
        try:
            r = requests.get(url, params=params, timeout=timeout, headers=UA)
            if r.status_code == 200:
                return r
            err = RuntimeError(f"HTTP {r.status_code}")
            if r.status_code not in (429, 500, 502, 503, 504):
                break
        except requests.RequestException as ex:
            err = RuntimeError(type(ex).__name__)
        if k + 1 < tries:
            time.sleep(3)
    raise err


# ---------------------------------------------------------------- NASA forecast
def parse_nasa_ascii(text):
    """GrADS/OPeNDAP ascii -> {(time, lat, lon): value}. Bad values become None."""
    out = {}
    for m in re.finditer(r"^\[(\d+)\]\[(\d+)\],\s*(.+)$", text, re.M):
        t, y = int(m[1]), int(m[2])
        for x, v in enumerate(m[3].split(",")):
            f = float(v)
            out[t, y, x] = f if 0 <= f < 1 else None
    return out


def nasa_runs(now):
    """Newest 00 and 12 UTC runs first. The 06 and 18 UTC runs are too short for 5 days."""
    t = now.astimezone(timezone.utc).replace(minute=0, second=0, microsecond=0)
    t -= timedelta(hours=t.hour % 12)
    return [t - timedelta(hours=12 * k) for k in range(5)]


def fetch_nasa_forecast(points, now):
    """Daily rain (mm, Pakistan-time days) at each point, from NASA GEOS-FP."""
    err = "no recent run found"
    for run in nasa_runs(now):
        url = NASA_FCST.format(run=run.strftime("%Y%m%d_%H"))
        try:
            dds = get(url + ".dds", timeout=30, tries=1).text
            m = re.search(r"prectot\[time = (\d+)\]", dds)
            if not m or int(m[1]) < 33:          # run still arriving
                err = f"run {run:%Y-%m-%d %H} UTC incomplete"
                continue
            nt = min(int(m[1]), 57)
            q = f"?prectot[0:{nt-1}][{LAT0}:{LAT1}][{LON0}:{LON1}]"
            cube = parse_nasa_ascii(get(url + ".ascii" + q, timeout=150, tries=1).text)
            if len(cube) < nt * (LAT1 - LAT0 + 1) * (LON1 - LON0 + 1) * 0.95:
                err = "NASA answer was not in the expected format"
                break
            # each step is a 3-hour average rate; the first step starts 3 h before the run hour
            days = [(run + timedelta(hours=3 * k - 1.5)).astimezone(PKT).date().isoformat()
                    for k in range(nt)]
            res = []
            for p in points:
                y = round((float(p["lat"]) + 90) / .25) - LAT0
                x = round((float(p["lon"]) + 180) / .3125) - LON0
                tot, n = {}, {}
                for k, d in enumerate(days):
                    v = cube.get((k, y, x))
                    if v is not None:
                        tot[d] = tot.get(d, 0) + v * 10800      # kg/m2/s -> mm in 3 h
                        n[d] = n.get(d, 0) + 1
                res.append({d: round(tot[d], 1) for d in tot if n[d] == 8})   # full days only
            return res, f"{run:%d %b %Y %H:%M} UTC"
        except Exception as ex:
            err = str(ex) or type(ex).__name__
    raise RuntimeError(err)


def fetch_nasa_recent(lat, lon, now):
    """Last 7 available days of rain (mm) from NASA POWER, for one place."""
    a, b = now.date() - timedelta(days=12), now.date()
    j = get(NASA_POWER, dict(parameters="PRECTOTCORR", community="AG", longitude=lon, latitude=lat,
                             start=f"{a:%Y%m%d}", end=f"{b:%Y%m%d}", format="JSON"), timeout=30).json()
    s = {k: v for k, v in j["properties"]["parameter"]["PRECTOTCORR"].items() if v is not None and v >= 0}
    keep = sorted(s)[-7:]
    if len(keep) < 7:
        raise RuntimeError("too few days")
    return sum(s[k] for k in keep), datetime.strptime(keep[-1], "%Y%m%d").date()


MAP_BOX = [60.5, 23.3, 78.2, 37.3]          # west, south, east, north


def satellite_image_url(day=None, width=1400):
    """Official NASA picture of flood water seen in the last 2 days (VIIRS satellites, no login)."""
    def merc(lon, lat):
        r = 6378137
        return r * math.radians(lon), r * math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))
    (x0, y0), (x1, y1) = merc(*MAP_BOX[:2]), merc(*MAP_BOX[2:])
    q = dict(SERVICE="WMS", REQUEST="GetMap", VERSION="1.1.1", LAYERS="VIIRS_Combined_Flood_2-Day", STYLES="",
             SRS="EPSG:3857", FORMAT="image/png", TRANSPARENT="true", WIDTH=width,
             HEIGHT=round(width * (y1 - y0) / (x1 - x0)), BBOX=f"{x0:.0f},{y0:.0f},{x1:.0f},{y1:.0f}")
    if day:
        q["TIME"] = day
    return requests.Request("GET", NASA_GIBS_WMS, params=q).prepare().url


def satellite_picture(now=None):
    """(link, date) of the newest NASA picture that really opens, or (None, None). Tries the last 4 days."""
    today = (now or datetime.now(timezone.utc)).date()
    for k in range(4):
        day = (today - timedelta(days=k)).isoformat()
        try:
            url = satellite_image_url(day)
            if "image" in get(url, timeout=25, tries=1).headers.get("content-type", ""):
                return url, day
        except Exception:
            pass
    return None, None


# ---------------------------------------------------------------- Open-Meteo
def _batches(url, rows, extra, size=80):
    out = []
    for i in range(0, len(rows), size):
        b = rows[i:i + size]
        j = get(url, dict(latitude=",".join(str(r["lat"]) for r in b),
                          longitude=",".join(str(r["lon"]) for r in b), **extra)).json()
        j = j if isinstance(j, list) else [j]
        if len(j) != len(b):
            raise RuntimeError("wrong number of places in answer")
        out += j
    return out


def fetch_open_meteo(points, past_days=2):
    """For each place: {date: (rain and melted snow in mm, part of it that is liquid rain, 0 to 1)}."""
    js = _batches(OPEN_METEO, points, dict(daily="precipitation_sum,rain_sum,showers_sum,temperature_2m_mean",
                                           timezone="Asia/Karachi", past_days=past_days, forecast_days=DAYS))
    out = []
    for j in js:
        q = j["daily"]
        out.append({d: (v, liquid_part(v, a, b, t)) for d, v, a, b, t in zip(
            q["time"], q["precipitation_sum"], q["rain_sum"], q["showers_sum"], q["temperature_2m_mean"]) if v is not None})
    return out


def liquid_part(total, rain, showers, temp):
    """How much of the water falls as rain and not as snow. Two checks are made and the snowier one is used:
    the forecast's own rain and shower amounts, and the mean temperature (1 C or less = snow, 3 C or more = rain)."""
    if temp is not None and temp >= NO_SNOW_ABOVE_C:
        return 1.0                # too warm for snow, so a gap in the snow data can never hide a real flood
    parts = []
    if temp is not None:
        parts.append(min(max((temp - SNOW_BELOW_C) / 2, 0.0), 1.0))
    if total >= 0.5 and rain is not None and showers is not None:
        parts.append(min((rain + showers) / total, 1.0))
    return min(parts) if parts else None


def split_snow(total, liquid):
    """Snow does not run off as flood water, so it is counted separately. Returns (rain, snow)."""
    if total is None:
        return None, None
    return (total, 0.0) if liquid is None else (total * liquid, total * (1 - liquid))


def fetch_rivers(rivers):
    js = _batches(OPEN_METEO_FLOOD, rivers, dict(daily="river_discharge", forecast_days=DAYS + 1))
    return [{d: v for d, v in zip(j["daily"]["time"], j["daily"]["river_discharge"]) if v is not None}
            for j in js]


# ---------------------------------------------------------------- flood model (trained by the V12 script)
def load_model():
    try:
        return json.loads((DATA / "model.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def model_scores(model, rain, day):
    """Flood score of every grid cell for one day. rain[cell][iso date] = mm. None if data is missing.

    wet14    = rain in the 14 days before the last 3 days, compared with what is heavy there
    nearby3  = rain in the surrounding cells in the last 3 days
    upstream7= rain in the higher cells to the north in the last 7 days
    """
    d0 = datetime.fromisoformat(day).date()
    iso = [(d0 - timedelta(days=k)).isoformat() for k in range(17)]
    part = {}
    for c, m in model["cells"].items():
        v = [rain.get(c, {}).get(d) for d in iso]
        if None in v:
            part[c] = None
        else:
            v = [x / m["heavy"] for x in v]
            part[c] = (sum(v[:3]), sum(v[:7]), sum(v[3:17]))
    mean = lambda ids, k: (sum(part[i][k] for i in ids) / len(ids)) if ids else 0.0
    w, out = model["weights"], {}
    for c, m in model["cells"].items():
        if part[c] is None or any(part[i] is None for i in m["near"] + m["up"]):
            out[c] = None
            continue
        out[c] = (model["intercept"] + w["wet14"] * math.log1p(part[c][2]) + w["nearby3"] * math.log1p(mean(m["near"], 0))
                  + w["upstream7"] * math.log1p(mean(m["up"], 1)) + m["fixed"])
    return out


def model_level(score, model):
    if score is None:
        return None
    return 2 if score >= model["high"] else 1 if score >= model["watch"] else 0


# ---------------------------------------------------------------- risk rules
def higher(a, b):
    v = [x for x in (a, b) if x is not None]
    return max(v) if v else None


def rain_level(day, three, p):
    if day is None:
        return None
    if day >= float(p["high_day"]) or (three is not None and three >= float(p["high_3day"])):
        return 2
    if day >= float(p["watch_day"]) or (three is not None and three >= float(p["watch_3day"])):
        return 1
    return 0


def river_level(flow, r):
    if flow is None:
        return None
    return 2 if flow >= float(r["high_flow"]) else 1 if flow >= float(r["watch_flow"]) else 0


def explain(d):
    """What to tell people, as a code that texts.py turns into English or Urdu."""
    lv, days = d["level"], d["days"]
    if lv is None:
        return dict(code="none")
    if lv == 0:
        snowy = next((x for x in days if (x["snow"] or 0) >= HEAVY_SNOW_MM), None)
        return dict(code="snow", date=snowy["date"]) if snowy else dict(code="low")
    x = next(x for x in days if x["level"] == lv)
    day, three = x["rain"], x["rain3"]
    if x["river_level"] == lv:
        return dict(code=f"river{lv}", date=x["date"], river=x["river"])
    if x["rain_level"] != lv:
        return dict(code=f"model{lv}", date=x["date"])
    if day >= x["high_day" if lv == 2 else "watch_day"]:
        return dict(code=f"rain{lv}", date=x["date"], mm=round(day))
    if x is days[0] and day < three / 3:
        return dict(code=f"fell{lv}", date=x["date"], mm=round(three))
    return dict(code=f"sum{lv}", date=x["date"], mm=round(three))


def state(level, snow):
    """none, low, snow, watch or high. Snow alone is never shown as a flood alert."""
    if level is None:
        return "none"
    if level == 0:
        return "snow" if (snow or 0) >= HEAVY_SNOW_MM else "low"
    return "high" if level == 2 else "watch"


def wait_then(seconds, fn):
    """A short pause keeps the app inside Open-Meteo's free per-minute limit."""
    time.sleep(seconds)
    return fn()


def build(now=None):
    """Fetch everything once and work out the risk for every district."""
    now = now or datetime.now(timezone.utc)
    today = now.astimezone(PKT).date()
    dates = [(today + timedelta(days=k)).isoformat() for k in range(DAYS)]
    points, rivers, model = read_csv("points.csv"), read_csv("river_points.csv"), load_model()
    cells = [dict(cell=c, lat=m["lat"], lon=m["lon"]) for c, m in model["cells"].items()] if model else []
    if not points:
        raise RuntimeError("The data folder is missing. Upload data_pack.py next to app.py.")
    status = {}

    def attempt(key, fn):
        try:
            val = fn()
            status[key] = {"ok": True, "note": ""}
            return val
        except Exception as ex:
            status[key] = {"ok": False, "note": str(ex)[:120]}

    nasa = attempt("nasa_forecast", lambda: fetch_nasa_forecast(points + cells, now))
    if nasa:
        nasa, status["nasa_forecast"]["note"] = nasa
    om = attempt("open_meteo", lambda: fetch_open_meteo(points))
    past = attempt("model", lambda: wait_then(20 if om else 0, lambda: fetch_open_meteo(cells, 17))) if model else None
    if not model:
        status["model"] = {"ok": False, "note": "model.json is missing"}
    flows = attempt("river", lambda: fetch_rivers(rivers)) if rivers else None
    if not rivers:
        status["river"] = {"ok": False, "note": "not set up yet: run setup_rivers.py once"}
    if nasa is None and om is None:
        raise RuntimeError("No weather source answered. " + json.dumps(status))

    # the model uses past rain from Open-Meteo, and the average of the forecasts for the coming days
    scores = {}
    if past:
        rain = {}
        for i, c in enumerate(cells):
            n = nasa[len(points) + i] if nasa else {}
            rain[c["cell"]] = {d: split_snow((v + n[d]) / 2 if d in dates and d in n else v, part)[0]
                               for d, (v, part) in past[i].items()}
        scores = {d: model_scores(model, rain, d) for d in dates}

    places = {}
    for i, p in enumerate(points):
        n, o = (nasa[i] if nasa else {}), (om[i] if om else {})
        amount = {d: higher(n.get(d), o[d][0] if d in o else None) for d in dates}      # careful side: higher one
        parts = {d: split_snow(amount[d], o[d][1] if d in o else None) for d in dates}
        if om is None and today.month in (11, 12, 1, 2, 3) and p["district"] in SNOW_DISTRICTS:
            # NASA's amount alone cannot tell rain from snow, so no result is better than a false flood alert
            parts = {d: (None, None) for d in dates}
        rain, snow = {d: x[0] for d, x in parts.items()}, {d: x[1] for d, x in parts.items()}
        before = {d: split_snow(*o[d])[0] for d in o if d < dates[0]}
        rows = []
        for k, d in enumerate(dates):
            prev = [(today + timedelta(days=k - j)).isoformat() for j in (1, 2)]
            vals = [rain[d]] + [rain.get(x, before.get(x)) for x in prev]
            r3 = sum(vals) if None not in vals else None
            rows.append(dict(date=d, rain=rain[d], rain3=r3, nasa=n.get(d), open_meteo=o[d][0] if d in o else None, snow=snow[d],
                             watch_day=float(p["watch_day"]), high_day=float(p["high_day"]),
                             rain_level=rain_level(rain[d], r3, p)))
        places.setdefault(p["district"], []).append((p, rows))

    by_river = {}
    for r, f in zip(rivers, flows or []):
        for d in r["districts"].split(";"):
            by_river.setdefault(d, []).append((r, f))
    need_river = {d for r in read_csv("river_places.csv") for d in r["districts"].split(";")}

    out = {}
    for name, items in places.items():
        days = []
        for k, d in enumerate(dates):
            # the wettest checked point speaks for the district
            best = max((rows[k] for _, rows in items),
                       key=lambda x: (-1 if x["rain_level"] is None else x["rain_level"], x["rain"] or 0))
            best = dict(best, river=None, river_level=None, snow=max((rows[k]["snow"] or 0) for _, rows in items))
            for r, f in by_river.get(name, []):
                lv = river_level(f.get(d), r)
                if lv is not None and (best["river_level"] is None or lv > best["river_level"]):
                    best.update(river=r["river_point"], river_level=lv)
            sc = [scores.get(d, {}).get(c) for c in {p["nasa_cell"] for p, _ in items}]
            sc = [x for x in sc if x is not None]
            best["model_level"] = model_level(max(sc), model) if sc else None
            lv = higher(higher(best["rain_level"], best["river_level"]), best["model_level"])
            # never show green for a day whose rain forecast is missing
            best["level"] = None if best["rain_level"] is None and not lv else lv
            best["state"] = state(best["level"], best["snow"])
            days.append(best)
        lvls = [x["level"] for x in days]
        top = higher(max([v for v in lvls if v is not None], default=None), None)
        if top == 0 and None in lvls:
            top = None
        p0 = items[0][0]
        rec = dict(level=top, days=days, lat=float(p0["lat"]), lon=float(p0["lon"]),
                   model_checked=all(x["model_level"] is not None for x in days),
                   river_checked=(any(x["river_level"] is not None for x in days) if name in need_river else None),
                   past_checked=int(p0["past_checked"]), past_flooded=int(p0["past_flooded"]))
        rec["msg"] = explain(rec)
        rec["state"] = state(top, max((x["snow"] or 0) for x in days))
        out[name] = rec
    return dict(version=VERSION, updated=now.astimezone(timezone.utc).isoformat(timespec="seconds"), dates=dates,
                status=status, districts=out)


# ---------------------------------------------------------------- save and load
def save(res):
    tmp = LATEST.with_suffix(".tmp")
    tmp.write_text(json.dumps(res, separators=(",", ":")), encoding="utf-8")
    tmp.replace(LATEST)


def load():
    try:
        res = json.loads(LATEST.read_text(encoding="utf-8"))
        return res if res.get("version") == VERSION and len(res["districts"]) == len({p["district"] for p in read_csv("points.csv")}) else None
    except (OSError, ValueError, KeyError):
        return None


def age_hours(res, now=None):
    now = now or datetime.now(timezone.utc)
    return (now - datetime.fromisoformat(res["updated"])).total_seconds() / 3600


def archive(res):
    """Keep one forecast per day exactly as issued. This is the training data for a real model later."""
    issue = res["dates"][0]
    p = DATA / "archive" / f"{issue}.csv.gz"
    if p.exists():
        return False
    p.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(p, "wt", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow("issued_utc district lead_day valid_date nasa_mm open_meteo_mm rain_3day_mm snow_mm "
                   "rain_level model_level river river_level level".split())
        for n, d in res["districts"].items():
            for k, x in enumerate(d["days"]):
                w.writerow([res["updated"], n, k, x["date"], x["nasa"], x["open_meteo"], x["rain3"], x["snow"],
                            x["rain_level"], x["model_level"], x["river"], x["river_level"], x["level"]])
    return True

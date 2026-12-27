"""Pakistan Flood Risk - simple 5-day screening app. Start with:  streamlit run app.py"""
import json
from datetime import datetime, timezone
from html import escape

import pydeck as pdk
import streamlit as st

import flood_core as fc

st.set_page_config(page_title="Pakistan Flood Risk", page_icon="🌧️", layout="centered")

COLOR = {None: "#9aa0a6", 0: "#2e7d32", 1: "#f9a825", 2: "#c62828"}
TEXT = {None: "#111", 0: "#fff", 1: "#111", 2: "#fff"}
MEANING = {0: "No flood signs expected", 1: "Stay alert and check the news",
           2: "Be ready and follow official advice", None: "Data missing, check official warnings"}

CITIES = [dict(n=n, p=p) for n, p in {
    "Islamabad": [73.05, 33.70], "Lahore": [74.35, 31.56], "Karachi": [67.01, 24.86], "Quetta": [67.00, 30.18],
    "Peshawar": [71.58, 34.01], "Multan": [71.48, 30.20], "Sukkur": [68.86, 27.70], "Gilgit": [74.31, 35.92],
    "Gwadar": [62.33, 25.13]}.items()]

st.markdown("""<style>
.block-container{padding-top:2.2rem;max-width:820px}
.card{border-radius:16px;padding:18px 20px;margin:4px 0 10px}
.card .place{font-size:1.05rem}.card .lvl{font-size:2.1rem;font-weight:800;line-height:1.2}
.card .say{font-size:1.15rem;margin-top:6px}
.days{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}
.day{border-radius:12px;padding:10px 4px;text-align:center;line-height:1.35}
.day b{display:block}.day .mm{font-size:1.15rem;font-weight:700}
.key span{display:inline-block;border-radius:8px;padding:2px 10px;margin:2px 6px 2px 0;font-weight:700}
@media(max-width:520px){.days{gap:4px}.day{font-size:.78rem;padding:8px 1px}.day .mm{font-size:.95rem}}
</style>""", unsafe_allow_html=True)


@st.cache_data(ttl=2 * 3600, show_spinner="Getting the latest forecast. This can take a minute...")
def live():
    res = fc.build()
    try:
        fc.save(res)
    except OSError:
        pass
    return res


def result():
    """Use the saved result while it is fresh. Otherwise fetch now; if that fails, show the old one."""
    old = fc.load()
    today = datetime.now(fc.PKT).date().isoformat()
    if old and fc.age_hours(old) < 8 and old["dates"][0] == today:
        return old
    try:
        return live()
    except Exception:
        return old


@st.cache_data
def boundaries():
    return json.loads((fc.DATA / "districts.geojson").read_text(encoding="utf-8"))


@st.cache_data
def tested():
    try:
        return json.loads((fc.DATA / "test_results.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


@st.cache_data
def places():
    return {r["label"]: r["district"] for r in fc.read_csv("places.csv")}


@st.cache_data(ttl=12 * 3600, show_spinner=False)
def recent_rain(lat, lon):
    return fc.fetch_nasa_recent(lat, lon, datetime.now(timezone.utc))


@st.cache_data(ttl=3600, show_spinner="Getting the NASA picture...")
def satellite():
    return fc.satellite_picture()


st.title("Pakistan Flood Risk")
st.caption("A simple 5-day check for every district. This is not an official warning.")

res = result()
if res is None:
    st.error("The forecast services are not answering right now. Please use the official warnings below.")
    st.link_button("Official flood warnings (PMD / FFD)", fc.FFD_URL, type="primary")
    st.stop()

names = places()
if not names or not res["districts"]:
    st.error("The app's data files are missing. Upload data_pack.py next to app.py, then reboot the app.")
    st.stop()
labels = sorted(names, key=lambda x: ("(town" in x, x))
pick = st.selectbox("Search your district or town", labels, index=labels.index("Rawalpindi") if "Rawalpindi" in labels else 0,
                    help="Click, then start typing a name.")
name = names[pick]
d = res["districts"][name]

updated = datetime.fromisoformat(res["updated"]).astimezone(fc.PKT)
if fc.age_hours(res) > 24 or res["dates"][0] != datetime.now(fc.PKT).date().isoformat():
    st.error(f"This information is old ({updated:%d %b %Y, %I:%M %p}). New data could not be loaded. "
             "Do not rely on it. Check the official warnings.")

# ---- risk card
lv = d["level"]
st.markdown(f"""<div class="card" style="background:{COLOR[lv]};color:{TEXT[lv]}">
<div class="place">{escape(name)} &middot; next 5 days</div>
<div class="lvl">{fc.LEVEL_NAME[lv]}{" FLOOD RISK" if lv is not None else ""}</div>
<div class="say">{escape(d["sentence"])}</div></div>""", unsafe_allow_html=True)

cells = ""
for i, x in enumerate(d["days"]):
    dt = datetime.fromisoformat(x["date"])
    mm = "?" if x["rain"] is None else f"{x['rain']:.0f} mm"
    if x["rain"] is not None and (x["snow"] or 0) >= 1 and x["snow"] > x["rain"]:
        mm = "❄️ Snow"
    cells += (f'<div class="day" style="background:{COLOR[x["level"]]};color:{TEXT[x["level"]]}">'
              f'<b>{"Today" if i == 0 else dt.strftime("%a")}</b>{dt.day} {dt:%b}'
              f'<div class="mm">{mm}</div>{fc.LEVEL_NAME[x["level"]].title()}</div>')
st.markdown(f'<div class="days">{cells}</div>', unsafe_allow_html=True)
st.caption("mm = expected rain at the wettest place we check. A day can stay yellow or red after heavy rain, because "
           "water takes time to drain. Snow is shown as ❄️ and is not counted as flood water.")
if d["river_checked"] is False:
    st.warning("River level could not be checked for this district. The colour is based on rain only.")

if not d["model_checked"]:
    st.warning("The flood model could not run for this district. The colour is based on heavy rain and rivers only.")

st.markdown(f"**Last updated:** {updated:%d %b %Y, %I:%M %p} (Pakistan time)")
a, b = st.columns(2)
a.link_button("Official flood warnings (FFD)", fc.FFD_URL, type="primary", use_container_width=True)
b.link_button("Official weather (PMD)", fc.PMD_URL, use_container_width=True)

# ---- map
st.subheader("Map of Pakistan")
st.markdown('<div class="key">' + "".join(
    f'<span style="background:{COLOR[k]};color:{TEXT[k]}">{fc.LEVEL_NAME[k].title()}</span>{MEANING[k]}<br>'
    for k in (0, 1, 2, None)) + "</div>", unsafe_allow_html=True)
sat = st.toggle("Show flood water seen by NASA satellites",
                help="Clouds can hide floods, so an empty map does not prove there is no flood.")

picture = None
if sat:
    picture, day = satellite()
    if picture:
        st.caption(f"NASA picture for the 2 days up to {datetime.fromisoformat(day):%d %b %Y}. Clouds can hide floods.")
    else:
        st.warning("The NASA satellite picture is not available right now. This does not mean there is no flood.")

geo = json.loads(json.dumps(boundaries()))
for f in geo["features"]:
    q = res["districts"][f["properties"]["district"]]
    rgb = [int(COLOR[q["level"]][i:i + 2], 16) for i in (1, 3, 5)]
    mine = f["properties"]["district"] == name
    f["properties"].update(risk=fc.LEVEL_NAME[q["level"]].title(), say=q["sentence"],
                           fill=rgb + [45 if picture else 215], line=[0, 0, 0] if mine else [255, 255, 255],
                           width=3 if mine else 1)
geo["features"].sort(key=lambda f: f["properties"]["width"])      # draw the chosen district on top
layers = [pdk.Layer("GeoJsonLayer", geo, pickable=True, stroked=True, filled=True,
                    get_fill_color="properties.fill", get_line_color="properties.line",
                    get_line_width="properties.width", line_width_units="'pixels'")]
if picture:
    layers.append(pdk.Layer("BitmapLayer", image=picture, bounds=fc.MAP_BOX))
layers.append(pdk.Layer("TextLayer", CITIES, get_position="p", get_text="n", get_size=12, get_color=[255, 255, 255],
                        font_family="'sans-serif'", background=True, get_background_color=[30, 30, 30, 170],
                        background_padding=[3, 1]))
st.pydeck_chart(pdk.Deck(layers, map_provider=None,
                         initial_view_state=pdk.ViewState(latitude=30.7, longitude=69.35, zoom=3.85, min_zoom=3.5, max_zoom=9),
                         tooltip={"html": "<b>{district}</b>: {risk}<br>{say}",
                                  "style": {"maxWidth": "240px", "fontSize": "14px"}}), height=400)
st.caption("Point at or tap a district to see its risk. The black outline is the district you chose.")

# ---- extra facts, closed by default
with st.expander("More about this district"):
    try:
        total, last = recent_rain(d["lat"], d["lon"])
        st.write(f"**Recent rain (NASA):** about {total:.0f} mm in the 7 days up to {last:%d %b %Y}.")
    except Exception:
        st.write("**Recent rain (NASA):** not available right now.")
    if d["past_checked"] >= 5:
        st.write(f"**Past floods:** satellites found flood water in this wider area in {d['past_flooded']} "
                 f"of {d['past_checked']} flood events they could see (2007-2018).")
    else:
        st.write("**Past floods:** too few clear satellite pictures to say.")

with st.expander("How often is it right?"):
    t = tested()
    if t:
        st.write(f"We checked it on **{t['cases']} real district floods** from {t['years']}, which it had not learned from.")
        st.write(f"- It showed Watch or High for **{t['hit']} of {t['cases']}**, and High for {t['high']}.")
        st.write(f"- In ordinary monsoon weeks it also showed Watch or High about **{t['false']} times out of 100**.")
        st.write("- This check used the rain that really fell. Real forecasts are less exact, so expect more misses.")
        st.write("- It is weakest for river floods that start outside Pakistan, and for sudden cloudbursts.")
        st.write("- It does not check for avalanches, landslides, glacier floods or fast snowmelt.")
    else:
        st.write("Test results are not available.")

with st.expander("Where does this information come from?"):
    s = res["status"]
    def line(k, t):
        note = s[k]["note"]
        st.write(("✅ " if s[k]["ok"] else "⚠️ ") + t + (f" ({note})" if note else ""))
    line("nasa_forecast", "NASA GEOS-FP rain forecast")
    line("open_meteo", "Open-Meteo rain forecast (second opinion and backup)")
    line("model", "Flood model trained on satellite flood records (2007-2018)")
    line("river", "GloFAS river flow, from Open-Meteo")
    st.write("If the two rain forecasts differ, the heavy-rain check uses the higher one. Low risk does not mean zero risk. "
             "Local flash floods, dam releases and blocked drains can be missed.")
    st.caption("District boundaries: geoBoundaries (2019 map, 126 districts). Newer districts appear inside their "
               "older ones. Boundaries are for display only.")

"""Pakistan Flood Risk - simple 5-day flood check in English and Urdu. Start with:  streamlit run app.py"""
import json
from datetime import date, datetime, timezone
from html import escape

import pydeck as pdk
import streamlit as st

import flood_core as fc
import texts

st.set_page_config(page_title="Pakistan Flood Risk", page_icon="🌧️", layout="centered")

COLOR = {"none": "#9aa0a6", "low": "#2e7d32", "snow": "#90caf9", "watch": "#f9a825", "high": "#c62828"}
INK = {"none": "#111", "low": "#fff", "snow": "#0d2b45", "watch": "#111", "high": "#fff"}
ICON = {"none": "❔", "low": "✅", "snow": "❄️", "watch": "⚠️", "high": "🚨"}

CITIES = [dict(n=n, p=p) for n, p in {
    "Islamabad": [73.05, 33.70], "Lahore": [74.35, 31.56], "Karachi": [67.01, 24.86], "Quetta": [67.00, 30.18],
    "Peshawar": [71.58, 34.01], "Multan": [71.48, 30.20], "Sukkur": [68.86, 27.70], "Gilgit": [74.31, 35.92],
    "Gwadar": [62.33, 25.13]}.items()]

st.markdown("""<style>
.block-container{padding-top:3.6rem;max-width:820px}
.card{border-radius:16px;padding:18px 20px;margin:4px 0 10px}
.card .place{font-size:1.05rem}.card .lvl{font-size:2rem;font-weight:800;line-height:1.3}
.card .say{font-size:1.15rem;margin-top:6px}
.days{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}
.day{border-radius:12px;padding:10px 4px;text-align:center;line-height:1.35}
.day b{display:block}.day .mm{font-size:1.1rem;font-weight:700}
.key{line-height:2}.key span{display:inline-block;border-radius:8px;padding:0 10px;margin:2px 6px;font-weight:700}
@media(max-width:520px){.days{gap:4px}.day{font-size:.78rem;padding:8px 1px}.day .mm{font-size:.88rem}.card .lvl{font-size:1.6rem}.block-container h1{font-size:1.9rem}}
</style>""", unsafe_allow_html=True)


@st.cache_data(ttl=2 * 3600, show_spinner="Getting the latest forecast. This can take a minute... / تازہ معلومات آ رہی ہیں")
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


@st.cache_data(ttl=3600, show_spinner=False)
def satellite():
    return fc.satellite_picture()


# ---- language. A link that ends in ?lang=ur opens in Urdu
start = 1 if st.query_params.get("lang") == "ur" else 0
lang = st.radio("Language / زبان", ["en", "ur"], index=start, horizontal=True, key="lang",
                format_func={"en": "English", "ur": "اردو"}.get)
T = texts.LANG[lang]
if lang == "ur":
    st.markdown("""<style>
    .block-container h1,.block-container h3,.block-container p,.block-container li,.block-container label,.card,.days,.key,
    [data-testid=stCaptionContainer],[data-testid=stExpander],[data-testid=stAlert]{direction:rtl;text-align:right;line-height:2}
    .days{direction:rtl}.day{text-align:center}
    .card .lvl{line-height:1.7}
    .block-container h1{line-height:1.6}.block-container ul{padding-right:1.4rem}
    [data-testid=stRadio] *{direction:ltr}
    [data-testid=stCheckbox] label{direction:ltr}
    </style>""", unsafe_allow_html=True)

st.title(T["title"])
st.caption(T["sub"])

res = result()
if res is None:
    st.error(T["loading_fail"])
    st.link_button(T["ffd"], fc.FFD_URL, type="primary")
    st.stop()

names = places()
if not names or not res["districts"]:
    st.error("The app's data files are missing. Upload data_pack.py next to app.py, then reboot the app.")
    st.stop()
today = datetime.now(fc.PKT).date()
issued = date.fromisoformat(res["dates"][0])
labels = sorted(names, key=lambda x: ("(town" in x, x))
chosen = st.session_state.get("chosen", "Rawalpindi")          # keeps the place when the language changes
pick = st.selectbox(T["search"], labels, index=labels.index(chosen) if chosen in labels else 0, key="place_" + lang,
                    format_func=lambda x: texts.label(x, names[x], lang), help=T["search_help"])
st.session_state["chosen"] = pick
name = names[pick]
d = res["districts"][name]

updated = datetime.fromisoformat(res["updated"]).astimezone(fc.PKT)
stamp = f"{texts.show_date(updated, lang)}, {updated:%H:%M}"
if fc.age_hours(res) > 24 or issued != today:
    st.error(T["old"].format(t=stamp))

# ---- risk card
s = d["state"]
snowy = max((x["snow"] or 0) for x in d["days"]) >= fc.HEAVY_SNOW_MM
st.markdown(f"""<div class="card" style="background:{COLOR[s]};color:{INK[s]}">
<div class="place">{escape(texts.district(name, lang))} &middot; {T["next5"]}</div>
<div class="lvl">{ICON[s]} {T["card"][s]}</div>
<div class="say">{escape(texts.say(d["msg"], issued, lang))}</div></div>""", unsafe_allow_html=True)
if snowy and s in ("watch", "high"):
    st.info("❄️ " + T["also_snow"])

cells = ""
for i, x in enumerate(d["days"]):
    dt, k = date.fromisoformat(x["date"]), x["state"]
    if x["rain"] is None:
        water = "?"
    elif (x["snow"] or 0) >= 1 and x["snow"] > x["rain"]:
        water = "❄️ " + T["snow_word"]
    else:
        water = T["mm"].format(n=f"{x['rain']:.0f}")
    cells += (f'<div class="day" style="background:{COLOR[k]};color:{INK[k]}">'
              f'<b>{T["today"] if dt == today else T["days"][dt.weekday()]}</b>{dt.day} {T["months"][dt.month - 1]}'
              f'<div class="mm">{water}</div>{T["short"][k]}</div>')
st.markdown(f'<div class="days">{cells}</div>', unsafe_allow_html=True)
st.caption(T["tile_note"])

# ---- the reasons, so people can judge the result themselves
with st.expander(T["why"], expanded=s in ("watch", "high")):
    x = next((x for x in d["days"] if x["level"] == d["level"]), d["days"][0])
    if s == "snow":
        x = next(q for q in d["days"] if q["state"] == "snow")
    st.write(T["why_day"].format(d=texts.day_label(date.fromisoformat(x["date"]), lang)))
    checks = {"rain": x["rain_level"], "model": x["model_level"], "river": x["river_level"]}
    for k, v in checks.items():
        shown = T["no_river"] if k == "river" and d["river_checked"] is None else T["chk_val"][v]
        st.write(f"- **{T['chk'][k]}:** {shown}")
    done = [v for v in checks.values() if v is not None]
    st.write(T["count"].format(n=sum(v > 0 for v in done), m=len(done)))
    if (x["snow"] or 0) >= 1:
        st.write("❄️ " + T["snow_note"].format(mm=round(x["snow"])))

if d["river_checked"] is False:
    st.warning(T["no_riv"])
if not d["model_checked"]:
    st.warning(T["no_model"])

st.markdown(f"**{T['updated']}:** {stamp} ({T['pk_time']})")
a, b = st.columns(2)
a.link_button(T["ffd"], fc.FFD_URL, type="primary", use_container_width=True)
b.link_button(T["pmd"], fc.PMD_URL, use_container_width=True)

# ---- map
st.subheader(T["map"])
st.markdown('<div class="key">' + "".join(
    f'<span style="background:{COLOR[k]};color:{INK[k]}">{T["short"][k]}</span>{T["meaning"][k]}<br>'
    for k in ("low", "snow", "watch", "high", "none")) + "</div>", unsafe_allow_html=True)
sat = st.toggle(T["sat"], help=T["sat_help"], key="sat")
picture = None
if sat:
    picture, day = satellite()
    if picture:
        st.caption(T["sat_ok"].format(d=texts.show_date(date.fromisoformat(day), lang)))
    else:
        st.warning(T["sat_bad"])

geo = json.loads(json.dumps(boundaries()))
for f in geo["features"]:
    n = f["properties"]["district"]
    q = res["districts"][n]
    rgb = [int(COLOR[q["state"]][i:i + 2], 16) for i in (1, 3, 5)]
    f["properties"].update(shown=texts.district(n, lang), risk=T["short"][q["state"]], say=texts.say(q["msg"], issued, lang),
                           fill=rgb + [45 if picture else 215], line=[0, 0, 0] if n == name else [255, 255, 255],
                           width=3 if n == name else 1)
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
                         tooltip={"html": "<b>{shown}</b>: {risk}<br>{say}",
                                  "style": {"maxWidth": "240px", "fontSize": "14px",
                                            "direction": "rtl" if lang == "ur" else "ltr"}}), height=400)
st.caption(T["map_note"])

# ---- extra facts, closed by default
with st.expander(T["more"]):
    try:
        total, last = recent_rain(d["lat"], d["lon"])
        st.write(T["recent"].format(mm=round(total), d=texts.show_date(last, lang)))
    except Exception:
        st.write(T["recent_bad"])
    st.write(T["past"].format(a=d["past_flooded"], b=d["past_checked"]) if d["past_checked"] >= 5 else T["past_bad"])

with st.expander(T["right"]):
    t = tested()
    if t:
        st.write(T["right_1"].format(**t))
        for k in ("right_2", "right_3", "right_4", "right_5", "right_6"):
            st.write("- " + T[k].format(**t))
    else:
        st.write(T["right_bad"])

with st.expander(T["source"]):
    for k, text in T["src"].items():
        q = res["status"][k]
        st.write(("✅ " if q["ok"] else "⚠️ ") + text + (f" ({q['note']})" if q["note"] else ""))
    st.write(T["src_note"])
    st.caption(T["borders"])

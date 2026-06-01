import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Bird Dashboard", layout="wide", page_icon="🐦")

@st.cache_data
def load():
    df = pd.read_csv("cleaned_bird_data.csv")
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    return df

df = load()

# ── SIDEBAR FILTERS ──────────────────────────────────────
st.sidebar.title("🔍 Filters")
habitats = st.sidebar.multiselect("Habitat", df["Location_Type"].unique(), default=df["Location_Type"].unique())
years = st.sidebar.multiselect("Year", sorted(df["Year"].unique()), default=sorted(df["Year"].unique()))
seasons = st.sidebar.multiselect("Season", ["Spring","Summer","Autumn","Winter"], default=["Spring","Summer","Autumn","Winter"])
watchlist = st.sidebar.checkbox("At-Risk Species Only")

fdf = df[df["Location_Type"].isin(habitats) & df["Year"].isin(years) & df["Season"].isin(seasons)]
if watchlist:
    fdf = fdf[fdf["PIF_Watchlist_Status"] == True]

# ── KPI CARDS ────────────────────────────────────────────
st.title("🐦 Bird Species Observatory")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Observations", f"{len(fdf):,}")
c2.metric("Unique Species", fdf["Scientific_Name"].nunique())
c3.metric("Unique Plots", fdf["Plot_Name"].nunique())
c4.metric("At-Risk Species", int(fdf["PIF_Watchlist_Status"].sum()))

# ── TABS ─────────────────────────────────────────────────
t1, t2, t3, t4, t5, t6 = st.tabs(["📅 Temporal","🦜 Species","🌿 Environmental","📍 Spatial","🔭 Observer","⚠️ Conservation"])

with t1:
    col1, col2 = st.columns(2)
    yearly = fdf.groupby(["Year","Location_Type"]).size().reset_index(name="Count")
    col1.plotly_chart(px.line(yearly, x="Year", y="Count", color="Location_Type", markers=True, title="Yearly Trend"), use_container_width=True)

    monthly = fdf.groupby(["Month","Location_Type"]).size().reset_index(name="Count")
    col2.plotly_chart(px.bar(monthly, x="Month", y="Count", color="Location_Type", barmode="group", title="Monthly Distribution"), use_container_width=True)

    heatmap = fdf.groupby(["Year","Month"]).size().reset_index(name="Count")
    pivot = heatmap.pivot(index="Year", columns="Month", values="Count").fillna(0)
    st.plotly_chart(px.imshow(pivot, title="Year × Month Heatmap", color_continuous_scale="YlGn"), use_container_width=True)

with t2:
    n = st.slider("Top N species", 5, 20, 10)
    col1, col2 = st.columns(2)
    for i, loc in enumerate(["Forest","Grassland"]):
        top = fdf[fdf["Location_Type"]==loc]["Common_Name"].value_counts().head(n).reset_index()
        top.columns = ["Species","Count"]
        [col1, col2][i].plotly_chart(px.bar(top, x="Count", y="Species", orientation="h", title=f"Top {n} — {loc}"), use_container_width=True)

    col3, col4 = st.columns(2)
    sex = fdf["Sex"].value_counts().reset_index(); sex.columns = ["Sex","Count"]
    col3.plotly_chart(px.pie(sex, names="Sex", values="Count", title="Sex Ratio"), use_container_width=True)
    idm = fdf["ID_Method"].value_counts().reset_index(); idm.columns = ["Method","Count"]
    col4.plotly_chart(px.bar(idm, x="Method", y="Count", title="ID Methods"), use_container_width=True)

    search = st.text_input("🔍 Search species")
    if search:
        res = fdf[fdf["Common_Name"].str.contains(search, case=False, na=False)]
        st.dataframe(res[["Date","Location_Type","Common_Name","Scientific_Name","Sex","Distance","Temperature"]].head(30))

with t3:
    col1, col2 = st.columns(2)
    col1.plotly_chart(px.box(fdf, x="Location_Type", y="Temperature", color="Location_Type", title="Temperature by Habitat"), use_container_width=True)
    col2.plotly_chart(px.box(fdf, x="Location_Type", y="Humidity", color="Location_Type", title="Humidity by Habitat"), use_container_width=True)
    col3, col4 = st.columns(2)
    col3.plotly_chart(px.scatter(fdf, x="Temperature", y="Humidity", color="Location_Type", opacity=0.4, title="Temp vs Humidity"), use_container_width=True)
    sky = fdf["Sky"].value_counts().reset_index(); sky.columns = ["Sky","Count"]
    col4.plotly_chart(px.bar(sky, x="Sky", y="Count", title="Sky Conditions"), use_container_width=True)

with t4:
    plot_div = fdf.groupby(["Plot_Name","Location_Type"]).agg(Unique_Species=("Scientific_Name","nunique")).reset_index().sort_values("Unique_Species", ascending=False)
    n_plots = st.slider("Top N plots", 5, 30, 15)
    st.plotly_chart(px.bar(plot_div.head(n_plots), x="Plot_Name", y="Unique_Species", color="Location_Type", title=f"Top {n_plots} Biodiversity Hotspot Plots"), use_container_width=True)
    dist = fdf["Distance"].value_counts().reset_index(); dist.columns = ["Distance","Count"]
    st.plotly_chart(px.bar(dist, x="Distance", y="Count", title="Observation Distances"), use_container_width=True)

with t5:
    obs = fdf.groupby("Observer").agg(Obs=("Common_Name","count"), Species=("Scientific_Name","nunique")).reset_index()
    col1, col2 = st.columns(2)
    col1.plotly_chart(px.bar(obs, x="Observer", y="Obs", title="Total Observations"), use_container_width=True)
    col2.plotly_chart(px.bar(obs, x="Observer", y="Species", title="Unique Species Found"), use_container_width=True)

with t6:
    wl = fdf[fdf["PIF_Watchlist_Status"]==True]["Common_Name"].value_counts().reset_index()
    wl.columns = ["Species","Count"]
    st.plotly_chart(px.bar(wl, x="Count", y="Species", orientation="h", title="At-Risk Species (PIF Watchlist)", color="Count", color_continuous_scale="Reds"), use_container_width=True)
    rg = fdf[fdf["Regional_Stewardship_Status"]==True]["Common_Name"].value_counts().reset_index()
    rg.columns = ["Species","Count"]
    st.plotly_chart(px.bar(rg, x="Count", y="Species", orientation="h", title="Regional Priority Species", color="Count", color_continuous_scale="Oranges"), use_container_width=True)
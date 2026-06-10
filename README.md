# 🐦 Bird Species Observation Analysis

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![SQLite](https://img.shields.io/badge/Database-SQLite-green)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

A complete end-to-end data analysis project on bird species observed across
**Forest** and **Grassland** habitats at the **Antietam National Battlefield (ANTI Unit)**,
covering May–July 2018. The project includes data cleaning, exploratory data analysis,
SQL-based querying, and an interactive Streamlit dashboard.

---

## 📁 Project Structure
bird-species-observation-analysis/
│
├── data/
│   ├── Bird_Monitoring_Data_FOREST_XLSX_-ANTI.csv
│   └── Bird_Monitoring_Data_GRASSLAND_XLSX-_ANTI.csv
│
├── notebook.ipynb             ← Section 1: Cleaning | Section 2: EDA | Section 3: SQL
├── app.py                     ← Streamlit Interactive Dashboard
├── cleaned_bird_data.csv      ← Auto-generated after running notebook
├── bird_data.db               ← SQLite DB auto-generated after running notebook
├── requirements.txt
└── README.md
---

## 📌 Problem Statement

The project aims to analyze the **distribution and diversity of bird species**
across two distinct ecosystems — forests and grasslands. By examining observational
data, the goal is to understand how environmental factors such as vegetation type,
temperature, humidity, and terrain influence bird populations and behavior.

The findings provide insights into:
- Habitat conservation strategies
- Biodiversity management
- Effects of environmental changes on avian communities

---

## 🎯 Objectives

- Compare bird species diversity between Forest and Grassland habitats
- Identify temporal patterns (monthly and seasonal observation trends)
- Analyze environmental conditions and their impact on bird activity
- Detect at-risk species using PIF Watchlist and Regional Stewardship data
- Find biodiversity hotspot plots for targeted conservation efforts
- Build an interactive dashboard for stakeholder-friendly exploration

---

## 💼 Business Use Cases

| Use Case | Description |
|---|---|
| Wildlife Conservation | Protect critical bird habitats and enhance biodiversity efforts |
| Land Management | Optimize habitat restoration using species preference data |
| Eco-Tourism | Identify bird-rich areas for bird-watching tourism |
| Sustainable Agriculture | Minimize agricultural impact on bird populations |
| Policy Support | Provide data-driven insights for conservation policies |
| Biodiversity Monitoring | Track health and diversity of avian populations |

---

## 📊 Dataset Overview

| Feature | Details |
|---|---|
| Source | ANTI Unit — Antietam National Battlefield |
| Habitats | Forest, Grassland |
| Time Period | May – July 2018 |
| Raw Records | 3,921 |
| After Cleaning | 3,463 |
| Unique Species | 81 |
| Total Columns | 32 |
| Observers | 3 |

### Key Columns

| Column | Description |
|---|---|
| `Location_Type` | Habitat type — Forest or Grassland |
| `Common_Name` | Common name of the bird |
| `Scientific_Name` | Scientific name of the bird |
| `Plot_Name` | Specific observation plot identifier |
| `Date`, `Month`, `Season` | Temporal observation data |
| `Temperature`, `Humidity` | Environmental conditions at observation time |
| `Sky`, `Wind` | Weather conditions |
| `ID_Method` | How bird was identified — Singing / Calling / Visual |
| `Distance` | Distance between observer and bird |
| `Flyover_Observed` | Whether bird was seen flying overhead |
| `Sex` | Male / Female / Undetermined |
| `PIF_Watchlist_Status` | TRUE if species is at-risk (Partners in Flight) |
| `Regional_Stewardship_Status` | TRUE if regional conservation priority |
| `Observer` | Name of the person who recorded the observation |
| `Disturbance` | Any disturbance noted during observation |

---

## ⚙️ Setup & Installation

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/bird-species-observation-analysis.git
cd bird-species-observation-analysis
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Place Dataset Files
Make sure both CSV files are inside the `data/` folder before running.

---

## ▶️ How to Run

### Step 1 — Run the Notebook
Open `notebook.ipynb` in VS Code and run all cells from top to bottom.

This automatically generates:
- `cleaned_bird_data.csv`
- `bird_data.db`

### Step 2 — Run the Dashboard
```bash
streamlit run app.py
```
Opens at: `http://localhost:8501`

> ⚠️ Always run the notebook first — app.py depends on cleaned_bird_data.csv

---

## 📓 Notebook — Section by Section

### Section 1 — Data Cleaning & Preprocessing

| Step | Action |
|---|---|
| Load Data | Read Forest and Grassland CSVs separately |
| Column Fix | Renamed `TaxonCode` → `NPSTaxonCode` in Grassland to match Forest |
| Merge | Combined both into single DataFrame using `pd.concat` |
| Drop Column | Removed `Sub_Unit_Code` — 100% null, no analytical value |
| Date Parsing | Converted `Date` to datetime, extracted `Month`, `Month_Name` |
| Season Column | Added `Season` — Spring (Mar–May), Summer (Jun–Aug) |
| Missing Values | Filled `Sex` → Undetermined, `Distance` → Unknown, `ID_Method` → Unknown |
| Duplicates | Removed 458 duplicate records |
| Save Output | Exported `cleaned_bird_data.csv` and `bird_data.db` |

---

### Section 2 — Exploratory Data Analysis (EDA)

| Chart | Description |
|---|---|
| Habitat Bar Chart | Total observations — Forest (333) vs Grassland (3,130) |
| Monthly Chart | Month-wise split across May, June, July |
| Seasonal Chart | Spring vs Summer observation patterns |
| Top 10 Species | Most observed species per habitat (horizontal bar) |
| Sex Distribution | Male / Female / Undetermined ratio (bar chart) |
| Temperature Boxplot | Temperature distribution per habitat |
| Humidity Boxplot | Humidity distribution per habitat |
| At-Risk Species | PIF Watchlist species observation count |

---

### Section 3 — SQL Analysis

All queries executed on `bird_data.db` using `sqlite3` + `pandas.read_sql`.

| Query | Purpose |
|---|---|
| Q1 | Total observations per habitat |
| Q2 | Top 10 most observed species overall |
| Q3 | Unique species count per habitat |
| Q4 | At-risk species (PIF Watchlist) by habitat |
| Q5 | Top 10 biodiversity hotspot plots |
| Q6 | Seasonal observation patterns |
| Q7 | Observer performance — total obs + unique species found |

---

## 📱 Streamlit Dashboard

### Sidebar Filters
- Habitat Type (Forest / Grassland)
- Month (May / June / July)
- Season (Spring / Summer)
- At-Risk Species Only (checkbox)

### KPI Cards
| Metric | Description |
|---|---|
| Total Observations | Count of filtered records |
| Unique Species | Distinct scientific names |
| Unique Plots | Distinct plot locations |
| At-Risk Species | PIF Watchlist count |
| Total Observers | Number of unique observers |

### Dashboard Tabs

| Tab | Charts & Features |
|---|---|
| 📅 Temporal | Habitat bar, monthly grouped bar, seasonal bar |
| 🦜 Species | Top N species slider, sex pie chart, ID method bar, species search box |
| 🌿 Environmental | Temperature boxplot, humidity boxplot, sky condition bar |
| 📍 Spatial | Biodiversity hotspot plots bar, observation distance distribution |
| ⚠️ Conservation | PIF Watchlist species bar, regional priority species bar |

---

## 🔍 Key Findings

| Insight | Finding |
|---|---|
| Dominant habitat | Grassland — 90.5% of total observations |
| Most observed species | Field Sparrow (Grassland), Northern Cardinal (Forest) |
| At-risk species | Wood Thrush (18 obs), Prairie Warbler (4 obs) |
| Most common ID method | Singing — majority of identifications |
| Peak observation month | May for Grassland |
| Avg temperature | Forest ~22°C vs Grassland ~24°C |
| Unique species | 81 total — Grassland has higher diversity |
| Duplicates removed | 458 records cleaned |

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.8+ | Core programming language |
| Pandas | Data cleaning and manipulation |
| Matplotlib | Static EDA charts in notebook |
| Seaborn | Styled statistical visualizations |
| SQLite + sqlite3 | Database storage and SQL querying |
| Plotly | Interactive charts in dashboard |
| Streamlit | Web-based interactive dashboard |
| Jupyter (VS Code) | Notebook environment |

---

## 📦 requirements.txt
pandas
matplotlib
seaborn
plotly
streamlit
jupyter
ipykernel

 Streamlit app Demo - https://bird-species-observation-analysis-91.streamlit.app/
---

## 👨‍💻 Author

**Anil**
B.Tech Electrical Engineering — Central University of Karnataka
Self-learning AI/ML | Data Analysis | Python | Streamlit

---

## 📄 License

This project is for educational purposes only.
Dataset source: National Park Service — Bird Monitoring Program.

# ✈️ Master Documentation: Airport Authority Data Analysis (ATL 2025)

## 📋 Executive Overview & Purpose

This project provides an **end-to-end business intelligence and data engineering solution** for **Hartsfield-Jackson Atlanta International Airport (ATL)**—the world's busiest airport hub. The primary objective is to evaluate operational performance, delay root causes, airline reliability, and passenger friction proxies across the full calendar year **2025**.

### 🎯 Key Business Question
> **When delays spike, which airlines, routes, and time windows should operations prioritize, and does operational friction move with those failures?**

---

### 📌 Project Scope & Core Parameters

| Parameter | Value / Choice | Description |
| :--- | :--- | :--- |
| **Home Airport** | **ATL** | Hartsfield-Jackson Atlanta International Airport perimeter |
| **Time Period** | **Full Year 2025** | Complete 12-month calendar (Jan 1, 2025 – Dec 31, 2025) |
| **Source Dataset** | **US BTS On-Time Performance** | Reporting Carrier On-Time Data (Bureau of Transportation Statistics) |
| **Fact Scope** | **628,872 flights** | All flights originating at, arriving at, or touching ATL |
| **On-Time Threshold** | **15 Minutes** | Standard FAA/BTS definition ($\le 15$ min delay = On Time) |
| **Feedback Path** | **Path B (Ops Quality Proxies)** | Operational friction proxies (Ops Stress Index, Severe Delay Share) |

---

## 🏗️ System Architecture & Data Pipeline

The pipeline follows a modern, decoupled architecture: **Raw Data Extraction → Python Transformation & Star Modeling → Intermediate CSV Audit Checkpoint → PostgreSQL Data Warehouse → Power BI Desktop Analytical Model**.

```mermaid
flowchart TD
    A[US BTS 2025 Monthly Zips<br/>data/raw/bts_monthly/] --> B[ETL Script / Notebook<br/>scripts/build_star_schema.py]
    B --> C[Quality Snapshot<br/>data/dictionary/quality-metrics.json]
    B --> D[Auditable Star Schema CSVs<br/>data/star/*.csv]
    D --> E[PostgreSQL Warehouse Loader<br/>scripts/load_star_to_postgres.py]
    E --> F[(PostgreSQL Database<br/>schema: airport_authority)]
    F --> G[Power BI Analytical Model<br/>report/Dashboard.pbix]
    G --> H[Executive Pitch Deck & PDF<br/>report/presentation_pitch_deck.md]
```

---

## 🗄️ Primary Data Model (Power BI Star Schema)

Below is the official **Power BI Data Model Diagram** (`report/Dashboard.pbix`), depicting the multi-fact star schema architecture, relationship cardinalities ($1:*$), and dedicated DAX measure folders.

![Power BI Data Model Diagram](file:///c:/Users/amani/Data-Project-/report/powerbi_data_model.png)

---

### 🔍 Detailed Data Model & Relationship Explanation

The analytical engine is structured as a **Multi-Fact Star Schema** optimized for high-performance slicing, fast aggregations, and clear business semantics:

#### 1. Central Fact Table: `FactFlightOperations`
* **Grain:** 1 row per scheduled flight occurrence touching ATL across 2025 (**628,872 rows**).
* **Primary Key / Foreign Keys:** `FlightKey` (PK), `AirlineKey`, `Date`, `OriginAirportKey`, `DestAirportKey`, `RouteKey`.
* **Operational Metrics:** `ArrDelayMinutes`, `DepDelayMinutes`, `Distance`, `FlightNumber`, `HourOfDay`, `TailNumber`, `TimeOfDayBank`, `TouchesHomeAs`.
* **Boolean Evaluation Flags:** `IsArrDelayed`, `IsCancelled`, `IsDepDelayed`, `IsDiverted`, `IsOnTimeArrival`.
* **Wide Delay Cause Breakdown:** `CarrierDelay`, `LateAircraftDelay`, `NASDelay`, `SecurityDelay`, `WeatherDelay`.
* **Delay Severity Bucketing:** `DelayBucket` (`On time`, `15-45`, `45-120`, `120+`, `Cancelled`).

#### 2. Secondary Fact Table: `FactDelayCauseMinutes`
* **Grain:** 1 row per delay cause event exceeding 0 minutes (**212,038 rows**).
* **Role:** Enables granular root-cause analysis without wide column scanning overhead.
* **Fields:** `AirlineKey`, `CauseType` (`Carrier`, `Weather`, `NAS`, `Security`, `LateAircraft`), `Date`, `DelayCauseMinutes`, `FlightKey`.
* **Relationships:** Connected to `DimAirline` ($1:*$), `DimDate` ($1:*$), and linked to `FactFlightOperations` via `FlightKey`.

#### 3. Dimension Tables ($1:*$ Single-Direction Filtering)
* **`DimAirline` ($1:*$):** Contains `AirlineKey` and full display names (`AirlineName`, e.g., Delta Air Lines, Southwest). Filters both `FactFlightOperations` and `FactDelayCauseMinutes`.
* **`DimDate` ($1:*$):** Complete 365-day calendar (`Date`, `Year`, `Quarter`, `Month`, `MonthName`, `WeekOfYear`, `DayOfWeek`, `DayOfWeekName`, `IsWeekend`). Marked as Date Table for continuous DAX time-intelligence filtering.
* **`DimOriginAirport` ($1:*$):** Role-playing origin geography dimension (`OriginAirportKey`, `OriginCity`, `OriginState`).
* **`DimDestAirport` ($1:*$):** Role-playing destination geography dimension (`DestAirportKey`, `DestCity`, `DestState`).
* **`DimRoute` ($1:*$):** Distinct flight corridors (`RouteKey`, `OriginAirportKey`, `DestAirportKey`; 301 routes). Connected to origin/destination dimensions and `FactFlightOperations`.

#### 4. Dedicated DAX Measure Tables (Far Right Containers)
To maintain enterprise governance, measures are separated from data tables into dedicated container tables:
* 📁 **`Mesure- Delay severity`:** Holds severity and proxy metrics (`Arrival Delay Rate`, `Arrival Delay Rate Color`, `Avg Arrival Delay Min`, `Delayed Arrival Flights`, `Ops Stress Index`, `Severe Delay Flights`, `Severe Delay Share`, `Total Arrival Delay Min`, `Total Cause Delay Min`).
* 📁 **`Mesure- Volume and status`:** Holds flight count and status KPIs (`Cancellation Rate`, `Cancellation Rate Color`, `Cancelled Flights`, `On Time Arrivals`, `On Time Performance`, `Operated Flights`, `OTP Color`, `Total Flights`).
* 📁 **`Mesure- Ranking`:** Holds dynamic ranking functions (`Airline Delay Rank`, `Route Delay Rank`).

---

## 🔄 ETL Pipeline & Business Transformation Rules

The ETL pipeline transforms raw BTS monthly files (~7.0 million national flight records) into the high-performance star schema scoped to ATL.

### Pipeline Stages & Automation Scripts

| Stage | Script / Notebook | Primary Function | Output / Target |
| :--- | :--- | :--- | :--- |
| **1. Download** | [`scripts/download_bts_range.py`](file:///c:/Users/amani/Data-Project-/scripts/download_bts_range.py) | Downloads 12 monthly BTS PREZIP files for 2025. | `data/raw/bts_monthly/On_Time_2025_*.zip` |
| **2. Transform** | [`scripts/build_star_schema.py`](file:///c:/Users/amani/Data-Project-/scripts/build_star_schema.py) | Extracts, filters to ATL, cleans, enriches, and splits into Star Schema. | `data/star/*.csv`<br/>`quality-metrics.json` |
| **3. Load** | [`scripts/load_star_to_postgres.py`](file:///c:/Users/amani/Data-Project-/scripts/load_star_to_postgres.py) | Creates schema `airport_authority`, truncates, and bulk loads into PostgreSQL. | Postgres DB `postgres`, Schema `airport_authority` |
| **4. Geo Mapping**| [`scripts/build_airport_geo.py`](file:///c:/Users/amani/Data-Project-/scripts/build_airport_geo.py) | Enriches airport dimension with spatial latitude/longitude coordinates. | `data/star/DimAirportGeo.csv` |
| **5. Pitch Deck** | [`scripts/build_presentation_pptx.py`](file:///c:/Users/amani/Data-Project-/scripts/build_presentation_pptx.py) | Programmatically generates the executive PowerPoint deck. | `report/Airport_Authority_ATL_Pitch_Presentation.pptx` |

---

### 🛡️ Locked Business & Data Cleaning Rules

1. **ATL Scope Filter:** A flight record is retained if `Origin == 'ATL'` OR `Dest == 'ATL'`.
2. **Cancellation Rule:** Cancelled flights are retained to compute `Cancellation Rate`, but their delay minutes (`ArrDelayMinutes`, `DepDelayMinutes`) are forced to `NULL` to prevent skewing average delay calculations.
3. **On-Time Criteria:**
   - **`IsDepDelayed`**: `DepDelayMinutes > 15`
   - **`IsArrDelayed`**: `ArrDelayMinutes > 15`
   - **`IsOnTimeArrival`**: `NOT IsCancelled AND ArrDelayMinutes <= 15`
4. **Delay Buckets (`DelayBucket`):**
   - `On time` ($\le 15$ mins)
   - `15-45` (Moderate delay)
   - `45-120` (Significant delay)
   - `120+` (Severe delay)
   - `Cancelled`
5. **Time Window Banks (`TimeOfDayBank`):**
   - `Night` ($00:00 - 05:59$)
   - `Morning` ($06:00 - 11:59$)
   - `Afternoon` ($12:00 - 17:59$)
   - `Evening` ($18:00 - 23:59$)
6. **Deduplication:** Deduplicates flights based on composite key: `Carrier + FlightDate + FlightNumber + Origin + Dest`.
7. **Unpivoting Delay Causes:** Unpivots delay minutes into `FactDelayCauseMinutes` for delay cause categories with $> 0$ minutes (`Carrier`, `Weather`, `NAS`, `Security`, `LateAircraft`).

---

## 📐 Analytical Measures & DAX Metric Dictionary

The core DAX measures (documented in [`measures/measures.md`](file:///c:/Users/amani/Data-Project-/measures/measures.md)) power the Power BI visualization model:

### 1. Volume & Operational Efficiency Measures
```dax
Total Flights = COUNTROWS( FactFlightOperations )

Cancelled Flights = 
CALCULATE(
    [Total Flights],
    FactFlightOperations[IsCancelled] = TRUE()
)

Cancellation Rate = DIVIDE( [Cancelled Flights], [Total Flights] )

Operated Flights = [Total Flights] - [Cancelled Flights]

On Time Arrivals = 
CALCULATE(
    [Total Flights],
    FactFlightOperations[IsOnTimeArrival] = TRUE()
)

On Time Performance = DIVIDE( [On Time Arrivals], [Operated Flights] )
```

### 2. Delay Severity & Cause Measures
```dax
Avg Arrival Delay Min = 
AVERAGEX(
    FILTER( FactFlightOperations, NOT FactFlightOperations[IsCancelled] ),
    FactFlightOperations[ArrDelayMinutes]
)

Total Arrival Delay Min = 
SUMX(
    FILTER( FactFlightOperations, NOT FactFlightOperations[IsCancelled] ),
    FactFlightOperations[ArrDelayMinutes]
)

Arrival Delay Rate = DIVIDE( [Delayed Arrival Flights], [Operated Flights] )

Severe Delay Share = DIVIDE( [Severe Delay Flights], [Operated Flights] )

Total Cause Delay Min = SUM( FactDelayCauseMinutes[DelayCauseMinutes] )
```

### 3. Ops Quality Proxies (Path B Composite Index)
```dax
Ops Stress Index = 
[Arrival Delay Rate] * 0.5 
    + [Cancellation Rate] * 0.3 
    + [Severe Delay Share] * 0.2
```

---

## 📊 Power BI Dashboard Structure (6-Page Report)

The Power BI Dashboard ([`report/Dashboard.pbix`](file:///c:/Users/amani/Data-Project-/report/Dashboard.pbix)) consists of 6 structured report pages, documented in detail in [`report/report_page_documentation.md`](file:///c:/Users/amani/Data-Project-/report/report_page_documentation.md):

| Page | Title | Primary Visuals | Target Audience | Key Objective |
| :--- | :--- | :--- | :--- | :--- |
| **Page 1** | **Executive Summary** | KPI Cards, Daily OTP Line Chart, Top 5 Carrier Delay Bar Chart | C-Suite & Board Members | Executive high-level operational baseline & yearly trends |
| **Page 2** | **Flight Ops Pulse** | Stacked Severity Columns, Day $\times$ Hour Delay Heatmap Matrix, Route Treemap | Ground Ops & Air Traffic Control | Temporal failure hotspots by day of week & departure hour |
| **Page 3** | **Delay Deep Dive** | Delay Severity Donut Chart, Delay Cause Ribbon/Bar, Route Leaderboard | Root-Cause Analysts & Quality Ops | Isolating BTS delay vectors (Late Aircraft, Carrier, NAS) |
| **Page 4** | **Route & Airline Rankings** | Volume vs Delay Rate Scatter Plot, Cancellation Bar Chart, Matrix Grid | Airline Partner Managers | Comparative carrier & route efficiency with volume floors |
| **Page 5** | **Ops Quality Proxies** | Ops Stress Index Bar Chart, Severe Delay Scatter Plot, Disclaimer Banner | Service Quality Officers | Evaluating operational friction via composite indices |
| **Page 6** | **Decision Storyboard** | Action Cards (Protect / Challenge / Watch), Bookmark Controls, Checklist | Operational Action Committee | Actionable decision framework for gate & crew allocation |

---

## 📊 Headline Performance & Data Insights (ATL 2025)

As audited in [`data/dictionary/quality-metrics.json`](file:///c:/Users/amani/Data-Project-/data/dictionary/quality-metrics.json):

```text
======================================================================
ATL AIRPORT AUTHORITY 2025 HEADLINE METRICS SNAPSHOT
======================================================================
Total Flights Tracked:                628,872
Operated Flights:                      619,573
Cancelled Flights:                       9,299 (1.48% Cancellation Rate)
On-Time Arrivals (<= 15 mins):         489,662 (79.03% OTP)
Delayed Arrival Flights (> 15 mins):   128,198 (20.69% Arrival Delay Rate)
Average Delay Duration (when delayed):  47.6 minutes
Active Airlines:                       12 Carriers
Active Routes:                         301 Direct Routes
Total Unpivoted Cause Delay Minutes:   212,038 event records
======================================================================
```

### 💡 Core Operational Findings
1. **Pervasive Hub Concurrency:** Delta Air Lines handles over 70% of total volume at ATL. While maintaining respectable baseline OTP (~80%), its sheer scale means Delta generates the highest cumulative delay minutes.
2. **Cascading Late Aircraft Delays:** Over 45% of total delay minutes stem from **Late Aircraft** (cascading turn delays from previous legs), followed by internal **Carrier Operations**.
3. **Peak Bottleneck Windows:** Delay rates escalate significantly during **Afternoon (12:00–17:59)** and **Evening (18:00–23:59)** flight banks, particularly on **Thursdays and Fridays**.

---

## 🎯 Actionable Decision Framework (Protect / Challenge / Watch)

From **Page 6: Decision Storyboard**, airport management executes a 3-tier strategy:

```
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                          DECISION STORYBOARD ACTION FRAMEWORK                           │
├─────────────────────────┬─────────────────────────┬─────────────────────────────────────┤
│   🛡️ PROTECT            │   ⚔️ CHALLENGE          │   👁️ WATCH                          │
│   Priority Routes       │   Airline Partners      │   Time Windows                      │
├─────────────────────────┼─────────────────────────┼─────────────────────────────────────┤
│ Top delayed high-volume │ High-volume corridors   │ Afternoon & Evening banks           │
│ corridors (e.g. ATL-MCO,│ exceeding 25% delay     │ (12:00-23:00) on Thu/Fri             │
│ ATL-LGA, ATL-MIA).      │ rate thresholds.        │ showing peak delay compounding.     │
├─────────────────────────┼─────────────────────────┼─────────────────────────────────────┤
│ Action: Dedicated gate  │ Action: Formal monthly  │ Action: Pre-stage ground crews,     │
│ management & priority   │ SLA review meetings on  │ towing tugs, and ramp buffers       │
│ pushback tug allocation.│ turn times.             │ during peak hours.                  │
└─────────────────────────┴─────────────────────────┴─────────────────────────────────────┘
```

---

## 📁 Repository Map & File Organization

```text
c:\Users\amani\Data-Project-\
├── README.md                              # Main project readme & quickstart
├── PROJECT_DOCUMENTATION.md               # Master comprehensive documentation
├── requirements.txt                       # Python dependencies (pandas, psycopg2, etc.)
├── db.env.example                         # Postgres database connection environment template
│
├── data/                                  # Data directory
│   ├── dictionary/                        # Data metadata & dictionary artifacts
│   │   ├── airports.geojson               # Spatial GeoJSON for map visualizations
│   │   ├── quality-log.md                 # ETL execution log & audit history
│   │   ├── quality-metrics.json           # Programmatic JSON snapshot of metrics
│   │   └── source.md                      # Source data provenance & BTS specifications
│   ├── raw/                               # Raw input directory
│   │   └── bts_monthly/                   # 12 BTS PREZIP monthly files for 2025
│   └── star/                              # Curated Star Schema CSV intermediate export
│       ├── DimAirline.csv                 # Airline dimension
│       ├── DimAirportGeo.csv              # Enriched spatial airport dimension
│       ├── DimDate.csv                    # Calendar date dimension
│       ├── DimDestAirport.csv             # Destination airport dimension
│       ├── DimOriginAirport.csv           # Origin airport dimension
│       ├── DimRoute.csv                   # Route dimension
│       ├── FactDelayCauseMinutes.csv      # Delay cause fact table
│       └── FactFlightOperations.csv       # Main flight operations fact table
│
├── measures/                              # DAX measures directory
│   └── measures.md                        # Complete DAX measure dictionary
│
├── memoir-notes/                          # Technical design & background notes
│   ├── how-to-explain-etl.md              # Deep-dive explanation of ETL methodology
│   └── outline.md                         # Initial project scope outline
│
├── notebooks/                             # Jupyter notebooks for interactive execution
│   ├── 01_download_bts_range.ipynb        # Step 1: Download BTS monthly zips
│   ├── 02_build_star_schema.ipynb         # Step 2: Transform raw zips to star schema
│   └── 03_load_star_to_postgres.ipynb     # Step 3: Load star schema into PostgreSQL
│
├── report/                                # Visual reporting & presentation artifacts
│   ├── Dashboard.pbix                     # Power BI Desktop master report file
│   ├── Dashboard.pdf                      # Exported PDF report
│   ├── Airport_Authority_ATL_Pitch_Presentation.pptx # Executive pitch deck presentation
│   ├── powerbi_data_model.png             # Official Power BI Star Schema Model Diagram
│   ├── page-checklist.md                  # Power BI build checklist
│   ├── presentation_pitch_deck.md         # Slide-by-slide markdown script for pitch deck
│   └── report_page_documentation.md       # Exhaustive documentation for all 6 report pages
│
├── scripts/                               # CLI Python scripts for automation
│   ├── build_airport_geo.py               # Generates spatial airport coordinates
│   ├── build_presentation_pptx.py         # Generates PPTX pitch deck programmatically
│   ├── build_star_schema.py               # Primary ETL transform script
│   ├── download_bts_range.py              # Automation script to download BTS data
│   └── load_star_to_postgres.py           # Loads CSV star tables into PostgreSQL
│
└── sql/                                   # Database DDL & documentation
    ├── 001_star_schema.sql                # DDL script creating tables, PKs, FKs, & indexes
    └── README.md                          # PostgreSQL warehouse setup guide
```

---
*Documentation compiled for the Airport Authority Data Analysis Project (ATL 2025).*

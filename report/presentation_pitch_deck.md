# 🎤 Master Presentation & Pitch Deck
## Airport Authority Data & Analytics Project — ATL 2025

This document is your complete **Slide-by-Slide Presentation Deck** and **Pitch Guide**, specifically designed for presenting your capstone/data engineering project to executives, recruiters, technical juries, or project stakeholders.

---

## 🧭 Executive Pitch Cheat Sheet (30-Second Elevator Pitch)

> *"Good morning/afternoon. My project answers a critical operational question for the Hartsfield-Jackson Atlanta International Airport (ATL) Authority: **When delays spike, which airlines, routes, and time windows should operations prioritize, and how do operational failures impact performance?**"*
>
> *"To answer this, I engineered an end-to-end data pipeline processing **7.0 million national flight records** down to **628,872 ATL-specific flights** for the full year 2025. I built a Python ETL engine that cleans and models the data into a **PostgreSQL Star Schema**, developed custom **DAX measures** including a composite **Ops Stress Index**, and delivered a **6-page interactive Power BI decision dashboard**."*
>
> *"Instead of using invented passenger survey data, I implemented an authentic operational proxy framework (**Path B**) that gives airport ground operations an actionable **Protect, Challenge, and Watch** framework to mitigate delays."*

---

## 📽️ Slide-by-Slide Presentation Deck

---

### 📍 Slide 1: Title & Project Scope

```
========================================================================================
 SLIDE 1: TITLE
 ✈️ AIRPORT AUTHORITY DATA ANALYSIS: OPERATIONAL DELAY & STRESS MITIGATION AT ATL
 Subtitle: End-to-End Data Engineering, PostgreSQL Warehousing & Power BI Analytics
 
 Presenter: [Your Name]
 Date: July 2026 | Dataset: US BTS Airline On-Time Performance (Full Year 2025)
 Target Airport: Hartsfield-Jackson Atlanta International Airport (ATL)
========================================================================================
```

* **Key Takeaway:** End-to-end data project focused on ATL airport authority operations.
* **Speaker Notes:**
  * *"Welcome. Today I am presenting an enterprise data & analytics solution for Hartsfield-Jackson Atlanta International Airport—the world's busiest airport by passenger volume."*
  * *"This project covers the full lifecycle: raw data ingestion, Python transformation, PostgreSQL star-schema warehousing, DAX business modeling, and an executive decision report."*

---

### 📍 Slide 2: The Core Problem & Business Challenge

```
========================================================================================
 SLIDE 2: THE BUSINESS PROBLEM
 ❓ "When delays spike, where should ground operations allocate scarce resources?"
 
 THE CHALLENGE:
 1. Unfocused Delays: Millions of minutes of delay occur annually, but without granular 
    prioritization, airport authority ground teams react blindly.
 2. Disconnect Between Carriers & Airport: Airlines manage their own fleets, but the 
    Airport Authority owns gate congestion, passenger friction, and overall airport flow.
 3. Data Authenticity Gap: Most mock projects use fake passenger survey scores. This project 
    uses authentic operational failure proxies (Path B).
========================================================================================
```

* **Core Question:** When delays spike, which airlines, routes, and time windows should ops prioritize?
* **Speaker Notes:**
  * *"Airports face a major challenge: when delays compound in the afternoon, ground crews cannot be everywhere at once. Should they support a delayed Delta flight to LGA, a Southwest flight to MCO, or clear gate bottlenecks?"*
  * *"Our goal was to build a data model that gives ground operations exact priorities."*

---

### 📍 Slide 3: End-to-End Technical Architecture

```
========================================================================================
 SLIDE 3: DATA PIPELINE & ARCHITECTURE
 
 [ BTS Raw Monthly ZIPs ] (7.0M Rows / 12 Months)
         │
         ▼  (Python ETL Engine: build_star_schema.py)
 [ Cleaned & Filtered Star Tables ] (628,872 ATL Rows)
         │
         ▼  (PostgreSQL Warehouse: load_star_to_postgres.py)
 [ PostgreSQL Database: postgres / Schema: airport_authority ]
         │
         ▼  (Power BI Import Mode + DAX Analytics)
 [ 6-Page Executive Decision Dashboard: Dashboard.pbix ]
========================================================================================
```

* **Tech Stack:** Python (Pandas), PostgreSQL 17, DAX, Power BI Desktop.
* **Speaker Notes:**
  * *"Here is our 4-tier pipeline. We don't just load raw CSVs into Power BI. We process 12 monthly BTS archives in Python, enforce business rules, write auditable CSV star tables, load a PostgreSQL data warehouse, and consume the warehouse in Power BI."*

---

### 📍 Slide 4: Data Engineering & Transformation Highlights (What Was Done Exactly)

```
========================================================================================
 SLIDE 4: WHAT WAS DONE EXACTLY (DATA ENGINEERING)
 
 1. Ingestion & Filtering: Filtered 7,001,619 national flight rows down to 628,872 rows 
    touching ATL (Origin or Destination) across all 365 days of 2025.
 2. 15-Minute Threshold Rule: Standardized on-time cutoff (ArrDelay / DepDelay > 15 mins).
 3. Cancellation Rule: Kept cancelled flights for Cancellation Rate calculations, but set 
    delay minutes to NULL to prevent distorting average delay metrics.
 4. Deduplication: Deduplicated records on unique FlightKey (Carrier|Date|FlightNum|Origin|Dest).
 5. Temporal Enrichment: Parsed scheduled clock times into 24-hour buckets and 4 operational 
    time banks (Night, Morning, Afternoon, Evening).
========================================================================================
```

* **Key Metrics Snapshot:**
  * **Raw Input:** `7,001,619` rows $\rightarrow$ **ATL Scope:** `628,872` rows.
  * **Airlines:** 12 carriers | **Routes:** 301 direct routes | **Delay Cause Rows:** 212,038.
* **Speaker Notes:**
  * *"Let me highlight the data rigor: Cancelled flights represent schedule failures, but including their delay minutes as 0 or null could corrupt math. We preserved cancelled rows for rate metrics while isolating delay averages to operated flights."*

---

### 📍 Slide 5: Data Warehouse & Star Schema Design

```
========================================================================================
 SLIDE 5: STAR SCHEMA WAREHOUSE (PostgreSQL)
 
                          ┌──────────────┐
                          │   DimDate    │
                          └──────┬───────┘
                                 │
  ┌─────────────┐         ┌──────┴──────────────────┐         ┌────────────┐
  │ DimAirline  ├───1:N───┤  FactFlightOperations   ├───N:1───┤ DimRoute   │
  └─────────────┘         └──────┬──────────────────┘         └────────────┘
                                 │
                          ┌──────┴───────┐
                          │ DimAirports  │
                          └──────────────┘
                                 │
                          ┌──────┴──────────────────┐
                          │FactDelayCauseMinutes    │ (Unpivoted Cause Minutes > 0)
                          └─────────────────────────┘
========================================================================================
```

* **Tables Created in PostgreSQL (`airport_authority` schema):**
  * `fact_flight_operations` (628,872 rows)
  * `fact_delay_cause_minutes` (212,038 unpivoted rows)
  * `dim_airline` (12 carriers mapped to full display names)
  * `dim_date` (365 continuous days with week/quarter/weekend attributes)
  * `dim_origin_airport` / `dim_dest_airport` (Role-playing airport dimensions)
  * `dim_route` (301 distinct origin-destination pairs)
  * `etl_run_log` (Automated execution audit tracking)
* **Speaker Notes:**
  * *"Our star schema decouples analytical facts from descriptive dimensions. `FactDelayCauseMinutes` unpivots wide BTS delay columns into a lean long-format table, allowing instant drill-downs into Carrier, Weather, NAS, and Late Aircraft causes."*

---

### 📍 Slide 6: DAX Measures & Operational Stress Index (Path B)

```
========================================================================================
 SLIDE 6: ANALYTICS & DAX MODELING
 
 CORE DAX MEASURES:
 • Total Flights = COUNTROWS( FactFlightOperations )
 • On Time Performance (OTP %) = DIVIDE( OnTimeArrivals, OperatedFlights )
 • Arrival Delay Rate = DIVIDE( DelayedArrivalFlights, OperatedFlights )
 • Cancellation Rate = DIVIDE( CancelledFlights, TotalFlights )
 
 🌟 COMPOSITE OPS STRESS INDEX (Path B Proxy):
 Ops Stress Index = (Arrival Delay Rate * 0.5) 
                  + (Cancellation Rate * 0.3) 
                  + (Severe Delay Share * 0.2)
========================================================================================
```

* **Why Path B?** Avoided fake survey scores; calculated real operational stress from execution data.
* **Speaker Notes:**
  * *"To quantify operational friction without invented survey data, I created the **Ops Stress Index**. This weighted formula penalizes severe delays (>120 mins) and cancellations heavier than minor delays, giving ground ops a true measure of airport stress."*

---

### 📍 Slide 7: Power BI Dashboard Showcase (6-Page Architecture)

```
========================================================================================
 SLIDE 7: POWER BI DASHBOARD OVERVIEW
 
 PAGE 1: Executive Summary  --> Top-level KPIs (OTP 79.03%, Delay 47.6 min, Top 5 Airlines)
 PAGE 2: Flight Ops Pulse   --> Temporal Heatmap Matrix (DayOfWeek x HourOfDay) & Severity Stack
 PAGE 3: Delay Deep Dive    --> Cause Decomposition (Carrier, Weather, NAS, Late Aircraft)
 PAGE 4: Rankings           --> Volume vs Delay Rate Scatter Plot & Route Leaderboards
 PAGE 5: Ops Quality        --> Ops Stress Index & Severe Delay Share Analysis
 PAGE 6: Decision Storyboard--> Action Framework: PROTECT / CHALLENGE / WATCH List
========================================================================================
```

* **Speaker Notes:**
  * *"The Power BI dashboard is organized into 6 purpose-built pages. Page 1 delivers high-level KPI cards for executives. Page 2 features an interactive hour-by-day heatmap. Page 3 breaks down root causes, while Page 6 delivers a Decision Storyboard."*

---

### 📍 Slide 8: Key Analytical Findings & Operational Insights

```
========================================================================================
 SLIDE 8: KEY DATA FINDINGS (ATL 2025 BASELINE)
 
 1. System Baseline: ATL achieved 79.03% OTP with a 1.48% cancellation rate across 628,872 
    flights in 2025.
 2. Hub Volume Concentration: Delta Air Lines & Southwest account for the largest volume of 
    cumulative delay minutes due to hub flight banking.
 3. Root Cause Dominance: "Late Aircraft" (turn propagation) & "Carrier Operations" cause >60% 
    of total delay minutes.
 4. Critical Time Windows: Thursday & Friday Afternoon/Evening banks (14:00-20:00) suffer 
    the highest arrival delay rates (>28%).
========================================================================================
```

* **Speaker Notes:**
  * *"What did the data reveal? First, late aircraft turn propagation is the single largest driver of delay minutes. Second, delays compound heavily in late afternoon banks on Thursdays and Fridays, identifying exactly when ground crews must be pre-staged."*

---

### 📍 Slide 9: Actionable Decision Storyboard (Protect, Challenge, Watch)

```
========================================================================================
 SLIDE 9: OPERATIONAL DECISION FRAMEWORK
 
 🛡️ PROTECT (Priority Routes):
 • Top 3 routes by cumulative delay minutes (e.g. ATL-MCO, ATL-LGA, ATL-MIA).
 • Action: Prioritize gate assignments, rapid turnaround crews, and pushback tugs.
 
 ⚔️ CHALLENGE (Airline Partner Reviews):
 • Top 3 high-volume carriers exceeding target arrival delay rates (>25%).
 • Action: Schedule monthly SLA reviews to address ground handling bottlenecks.
 
 👁️ WATCH (Resource Pre-Staging):
 • Peak failure cells from the temporal matrix (Thursday/Friday Evening Banks).
 • Action: Pre-stage extra ramp personnel, de-icing, and towing support.
========================================================================================
```

* **Speaker Notes:**
  * *"Page 6 translates our data into three direct operational commands: **Protect** high-impact routes from cascading delays, **Challenge** underperforming high-volume airlines in monthly SLA reviews, and **Watch** vulnerable evening time windows with pre-staged ground crews."*

---

### 📍 Slide 10: Summary of Accomplishments, Value & Future Roadmap

```
========================================================================================
 SLIDE 10: VALUE DELIVERED & FUTURE EXTENSIONS
 
 ACCOMPLISHMENTS:
 ✅ Ingested 7.0M raw records, extracted 628k ATL flight fact records across 2025.
 ✅ Automated end-to-end Python -> PostgreSQL -> Power BI data pipeline.
 ✅ Delivered 100% authentic proxy framework (Path B) with zero synthetic data.
 ✅ Built 6 enterprise Power BI pages with DAX measures and interactive decision controls.
 
 FUTURE ROADMAP:
 🔮 Multi-Year Expansion: Ingest historical 5-year BTS datasets for trend analysis.
 🔮 Real-Time API Ingestion: Connect live FAA / FlightAware feeds for real-time alerts.
 🔮 Weather Integration: Join NOAA local METAR weather data to isolate severe storms.
========================================================================================
```

* **Speaker Notes:**
  * *"In summary, this project proves how structured data engineering and BI design can transform raw BTS flight data into operational intelligence. Future steps include joining live weather feeds and expanding multi-year historical trends."*

---

## 🙋‍♂️ Q&A Preparation & Technical Defense (Jury Cheat Sheet)

| Anticipated Jury Question | Recommended Answer / Defense |
| :--- | :--- |
| **"Why did you use Python instead of Power Query for the ETL step?"** | *"Full-year national BTS datasets exceed 7 million rows (~1.5 GB raw). Processing this volume in Power Query can cause severe memory throttling and unrepeatable business logic. Python handles in-memory vectorization via Pandas in seconds, ensuring clean, auditable Star CSV exports."* |
| **"Why did you set cancelled flight delay minutes to NULL instead of 0?"** | *"If a flight is cancelled, its delay minutes are technically non-existent, not 0. Setting cancelled delay minutes to 0 would artificially pull down average arrival delay calculations and distort OTP averages."* |
| **"What is Path B and why didn't you include passenger survey scores?"** | *"BTS datasets do not contain passenger satisfaction surveys. Rather than creating fake survey scores, Path B uses authentic operational failure proxies—combining arrival delay rates, cancellation rates, and severe delay shares into an **Ops Stress Index**."* |
| **"How is the star schema structured in PostgreSQL?"** | *"It consists of one primary fact table (`fact_flight_operations`), an unpivoted cause fact table (`fact_delay_cause_minutes`), and dimensions for Date, Airline, Origin/Dest Airports, and Routes, enforcing strict foreign key constraints and indexes on date and carrier keys."* |

---
*Presentation & Pitch Deck guide prepared for the Airport Authority Data Analysis Capstone Project.*

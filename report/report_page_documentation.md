# 📑 Power BI Report Page Documentation
## Airport Authority Data Analysis — Hartsfield-Jackson Atlanta International Airport (ATL)

This document provides complete specification and analytical documentation for every page of the **Power BI Executive & Operational Report** (`report/Dashboard.pbix`). 

---

## 🔍 Global Report Slicers & Page Headers

Every page in the report shares a standard upper control banner containing global slicers and context indicators:

* **Date Range Slicer:** `DimDate[Date]` (Relative date range or slider for 2025)
* **Airline Slicer:** `DimAirline[AirlineName]` (Single/Multi select dropdown)
* **Route / Airport Slicers:** `DimOriginAirport[OriginAirportKey]`, `DimDestAirport[DestAirportKey]`
* **Direction Slicer:** `FactFlightOperations[TouchesHomeAs]` (`Origin`, `Dest`, `Both`)
* **Time Window Slicer:** `FactFlightOperations[TimeOfDayBank]` (`Night`, `Morning`, `Afternoon`, `Evening`)
* **Severity Slicer:** `FactFlightOperations[DelayBucket]` (`On time`, `15-45`, `45-120`, `120+`, `Cancelled`)

---

## 📌 Page 1: Executive Summary

### 🎯 Primary Objective
Deliver an immediate, high-level operational baseline for C-suite executive leadership and airport authority board members, highlighting headline volumes, on-time performance (OTP), cancellation rates, and top carrier delay contributors.

```
┌───────────────────────────────────────────────────────────────────────────────────────┐
│                               PAGE 1: EXECUTIVE SUMMARY                               │
├───────────────┬───────────────┬───────────────┬───────────────┬───────────────────────┤
│ TOTAL FLIGHTS │     O T P     │ CANCEL RATE   │ AVG ARR DELAY │   OPS STRESS INDEX    │
│    628,872    │     79.03%    │     1.48%     │   47.6 mins   │         0.112         │
├───────────────┴───────────────┴───────────────┴───────────────┴───────────────────────┤
│  DAILY ON-TIME PERFORMANCE (OTP %) TRENDLINE (Jan 1, 2025 - Dec 31, 2025)             │
│  [──────────────────────────/\────────/\───────────────────────────────]              │
├───────────────────────────────────────────────┬───────────────────────────────────────┤
│  TOP 5 AIRLINES BY TOTAL ARRIVAL DELAY MIN    │ QUICK METRIC SUMMARY BANNER           │
│  Delta Air Lines    ■■■■■■■■■■■■■■■■          │ Scope: ATL Perimeter | 2025 Full Year │
│  Southwest Airlines ■■■■■■■                   │ Source: US BTS Reporting Carrier      │
│  American Airlines  ■■■■                      │ Fact Grain: 628,872 Flights           │
└───────────────────────────────────────────────┴───────────────────────────────────────┘
```

### 📊 Visual Component Breakdown

| Visual Type | Component Title | Data Fields & Measures | Operational Purpose |
| :--- | :--- | :--- | :--- |
| **KPI Card** | Total Flights | `[Total Flights]` | Displays total scheduled flights touching ATL. |
| **KPI Card** | On Time Performance | `[On Time Performance]` | Primary operational efficiency KPI ($\% \le 15$ min delay). |
| **KPI Card** | Cancellation Rate | `[Cancellation Rate]` | Highlights schedule disruption share. |
| **KPI Card** | Avg Arrival Delay | `[Avg Arrival Delay Min]` | Average delay duration for delayed non-cancelled flights. |
| **KPI Card** | Ops Stress Index | `[Ops Stress Index]` | Composite operational friction index (Path B). |
| **Line Chart** | Daily OTP Trend | **X:** `DimDate[Date]`<br/>**Y:** `[On Time Performance]` | Identifies major disruption spikes and seasonal trends. |
| **Horizontal Bar**| Top 5 Delayed Carriers | **Y:** `DimAirline[AirlineName]`<br/>**X:** `[Total Arrival Delay Min]` | Ranks carriers contributing highest cumulative delay minutes. |

### 💡 Key Analytical Insights
1. **System Baseline:** ATL maintained an overall OTP of **79.03%** across 628,872 flights in 2025, with an average delay of ~47.6 minutes when delays occurred.
2. **Major Offender Concentration:** A small subset of high-volume carriers (led by Delta and Southwest) generates the majority of cumulative delay minutes due to hub operations.

---

## ⚡ Page 2: Flight Ops Pulse

### 🎯 Primary Objective
Provide ground operations managers and air traffic coordination teams with a temporal breakdown of flight disruptions across days of the week, departure hours, and route volumes.

```
┌───────────────────────────────────────────────────────────────────────────────────────┐
│                               PAGE 2: FLIGHT OPS PULSE                                │
├───────────────────────────────────────────────┬───────────────────────────────────────┤
│ DAILY DELAY SEVERITY DISTRIBUTION STACKED BAR │ DAY OF WEEK x HOUR ARRIVAL DELAY RATE │
│ [ On Time | 15-45 | 45-120 | 120+ | Cancel ]  │ Mon-Sun vs 00:00-23:00 Heatmap Matrix │
├───────────────────────────────────────────────┼───────────────────────────────────────┤
│ TOP ROUTES BY FLIGHT VOLUME (TREEMAP)         │ DIVERTED FLIGHTS COUNT CARD           │
│ [ ATL-MCO | ATL-LGA | ATL-MIA | ATL-FLL ]     │ Total Diverted: 1,245 Flights         │
└───────────────────────────────────────────────┴───────────────────────────────────────┘
```

### 📊 Visual Component Breakdown

| Visual Type | Component Title | Data Fields & Measures | Operational Purpose |
| :--- | :--- | :--- | :--- |
| **Stacked Column** | Daily Severity Breakdown | **X:** `DimDate[Date]`<br/>**Y:** `[Total Flights]`<br/>**Legend:** `FactFlightOperations[DelayBucket]` | Visualizes daily flight volume segmented by delay severity tiers. |
| **Matrix (Heatmap)**| Temporal Delay Matrix | **Rows:** `DimDate[DayOfWeekName]`<br/>**Cols:** `FactFlightOperations[HourOfDay]`<br/>**Values:** `[Arrival Delay Rate]` | Color-coded heatmap locating exact hour-day failure hotspots. |
| **Treemap** | Route Volume Treemap | **Group:** `DimRoute[RouteKey]`<br/>**Values:** `[Total Flights]` | Illustrates passenger throughput density by route. |
| **Card** | Diverted Flights Count | **Measure:** `CALCULATE([Total Flights], FactFlightOperations[IsDiverted] = TRUE())` | Tracks irregular operations requiring emergency handling. |

### 💡 Key Analytical Insights
1. **Compounding Peak-Hour Delays:** Arrival delay rates escalate sharply during Afternoon (`12:00-17:59`) and Evening (`18:00+`) banks due to downstream aircraft turn propagation.
2. **Weekly Cadence:** Thursday and Friday afternoons exhibit elevated delay rates compared to early-week morning flights.

---

## 🔬 Page 3: Delay Deep Dive

### 🎯 Primary Objective
Deconstruct total delay minutes into root-cause categories defined by the US BTS (Carrier, Weather, NAS, Security, Late Aircraft) to establish operational accountability.

```
┌───────────────────────────────────────────────────────────────────────────────────────┐
│                               PAGE 3: DELAY DEEP DIVE                                 │
├───────────────────────────────────────────────┬───────────────────────────────────────┤
│ DELAY BUCKET DISTRIBUTION (DONUT / BAR)       │ DELAY CAUSE MINUTES BREAKDOWN (RIBBON) │
│ On Time (79%) | 15-45 (12%) | 45-120 (6%) etc  │ Carrier | Weather | NAS | LateAircraft│
├───────────────────────────────────────────────┴───────────────────────────────────────┤
│ TOP DELAYED ROUTES DETAILED MATRIX TABLE                                              │
│ RouteKey | Total Flights | Delayed Flights | Arr Delay Rate % | Total Delay Minutes   │
└───────────────────────────────────────────────────────────────────────────────────────┘
```

### 📊 Visual Component Breakdown

| Visual Type | Component Title | Data Fields & Measures | Operational Purpose |
| :--- | :--- | :--- | :--- |
| **Donut Chart** | Delay Severity Share | **Category:** `DelayBucket`<br/>**Values:** `[Total Flights]` | Displays percentage breakdown of delay severity categories. |
| **Ribbon / Bar** | Delay Cause Breakdown | **X:** `DimAirline[AirlineName]` or `MonthName`<br/>**Y:** `[Total Cause Delay Min]`<br/>**Legend:** `FactDelayCauseMinutes[CauseType]` | Pinpoints whether delays stem from airline internal operations vs external NAS weather. |
| **Clustered Bar**| Cause Ranking | **Y:** `CauseType`<br/>**X:** `[Total Cause Delay Min]` | Ranks overall impact of BTS cause categories. |
| **Table Grid** | Route Delay Leaderboard | **Columns:** `DimRoute[RouteKey]`, `[Total Flights]`, `[Delayed Arrival Flights]`, `[Arrival Delay Rate]`, `[Total Arrival Delay Min]` | Table listing top routes accumulated delay minutes. |

### 💡 Key Analytical Insights
1. **Dominant Cause Vectors:** **Late Aircraft** (cascading turn delays) and **Carrier Operations** account for over 60% of non-weather delay minutes at ATL.
2. **NAS Constraints:** Air Traffic Control / NAS constraints peak during summer thunderstorm windows.

---

## 📈 Page 4: Route and Airline Rankings

### 🎯 Primary Objective
Provide airline partner managers with comparative efficiency analyses, mapping flight volume against delay rates to isolate systemic underperformance from volume distortion.

```
┌───────────────────────────────────────────────────────────────────────────────────────┐
│                        PAGE 4: ROUTE AND AIRLINE RANKINGS                             │
├───────────────────────────────────────────────┬───────────────────────────────────────┤
│ CARRIER VOLUME vs ARRIVAL DELAY RATE SCATTER  │ CARRIER CANCELLATION RATE RANKING     │
│ X: Operated Flights | Y: Arrival Delay Rate   │ Carrier Name vs Cancellation Rate %   │
│ Bubble Size: Total Arrival Delay Minutes      │ [ Highlighted volume floor filter ]   │
├───────────────────────────────────────────────┴───────────────────────────────────────┤
│ ROUTE PERFORMANCE MATRIX (VOLUME FLOOR > 500 FLIGHTS)                                 │
│ RouteKey | Carrier | Volume | Delay Rate % | Cancel Rate % | Avg Delay Min          │
└───────────────────────────────────────────────────────────────────────────────────────┘
```

### 📊 Visual Component Breakdown

| Visual Type | Component Title | Data Fields & Measures | Operational Purpose |
| :--- | :--- | :--- | :--- |
| **Scatter Plot** | Volume vs Delay Rate | **X:** `[Operated Flights]`<br/>**Y:** `[Arrival Delay Rate]`<br/>**Size:** `[Total Arrival Delay Min]`<br/>**Details:** `DimAirline[AirlineName]` | Evaluates carrier performance relative to flight scale. |
| **Clustered Bar**| Carrier Cancellation Rate | **Y:** `DimAirline[AirlineName]`<br/>**X:** `[Cancellation Rate]` | Ranks carrier schedule reliability. |
| **Table Grid** | High-Volume Route Ranking | **Columns:** `DimRoute[RouteKey]`, `[Operated Flights]`, `[Arrival Delay Rate]`, `[Cancellation Rate]` | Identifies key corridor routes suffering chronic delays. |
| **Text Card** | Volume Floor Notice | Static callout banner: *"Airlines with < 500 annual flights excluded from worst-carrier rankings."* | Prevents false conclusions drawn from small sample sizes. |

### 💡 Key Analytical Insights
1. **Hub Volume vs Volatility:** Major carriers operating hub waves handle high volume at acceptable OTP, whereas regional feeder carriers exhibit higher delay rate volatility.

---

## 🛡️ Page 5: Ops Quality Proxies (Path B)

### 🎯 Primary Objective
Evaluate operational friction and passenger experience proxies using composite failure metrics in the absence of direct passenger survey data.

```
┌───────────────────────────────────────────────────────────────────────────────────────┐
│                      PAGE 5: OPS QUALITY PROXIES (PATH B)                             │
├───────────────────────────────────────────────┬───────────────────────────────────────┤
│ OPS STRESS INDEX BY AIRLINE                   │ SEVERE DELAY SHARE vs ARRIVAL DELAY   │
│ Carrier Name vs [Ops Stress Index Measure]    │ X: Arrival Delay Rate                 │
│ (0.5*DelayRate + 0.3*CancelRate + 0.2*Severe) │ Y: Severe Delay Share (120+ mins)     │
├───────────────────────────────────────────────┴───────────────────────────────────────┤
│ DATA PROVENANCE & METHODOLOGY CAPTION BANNER                                          │
│ "Passenger surveys are not included in BTS extracts; Path B operational quality      │
│ proxies quantify friction directly from operational flight execution data."          │
└───────────────────────────────────────────────────────────────────────────────────────┘
```

### 📊 Visual Component Breakdown

| Visual Type | Component Title | Data Fields & Measures | Operational Purpose |
| :--- | :--- | :--- | :--- |
| **Horizontal Bar**| Ops Stress Index | **Y:** `DimAirline[AirlineName]`<br/>**X:** `[Ops Stress Index]` | Measures overall operational disruption caused by carrier. |
| **Scatter Chart**| Severe Delay vs Delay Rate | **X:** `[Arrival Delay Rate]`<br/>**Y:** `[Severe Delay Share]`<br/>**Details:** `DimAirline[AirlineName]` | Identifies carriers whose delays frequently turn into severe ($>120$ min) disruptions. |
| **Rich Text** | Methodology Disclaimer | Static explanatory banner | Ensures clarity regarding Path B proxy methodology. |

### 💡 Key Analytical Insights
1. **Composite Impact:** The **Ops Stress Index** penalizes severe delays ($120+$ mins) and cancellations heavier than routine 20-minute delays, reflecting true operational impact on terminal gate congestion.

---

## 🎯 Page 6: Decision Storyboard (Protect / Challenge / Watch)

### 🎯 Primary Objective
Synthesize analytical findings into a clear, actionable operational decision framework for airport ground operations, gate management, and monthly airline SLA review meetings.

```
┌───────────────────────────────────────────────────────────────────────────────────────┐
│                           PAGE 6: DECISION STORYBOARD                                 │
├───────────────────────┬───────────────────────┬───────────────────────────────────────┤
│ 🛡️ PROTECT (TOP ROUTES)│ ⚔️ CHALLENGE (AIRLINES)│ 👁️ WATCH (TIME WINDOWS)               │
│ Top 3 routes by Total │ Top 3 high-volume     │ Worst DayOfWeek x TimeBank cells     │
│ Arrival Delay Minutes │ carriers failing OTP  │ requiring ground crew staging         │
├───────────────────────┴───────────────────────┴───────────────────────────────────────┤
│ WEEKLY SLA RE-MEASUREMENT TARGETS & ACTION CHECKLIST                                  │
│ [ ] Action Item 1: Adjust turn buffer times for Evening Bank                           │
│ [ ] Action Item 2: SLA Review meeting with low-OTP regional carriers                  │
├───────────────────────────────────────────────────────────────────────────────────────┤
│ INTERACTIVE BOOKMARK CONTROLS: [ Normal Operations ] | [ Severe Storm / Incident Day ]│
└───────────────────────────────────────────────────────────────────────────────────────┘
```

### 📊 Decision Framework Components

#### 1. 🛡️ PROTECT: Priority Route Corridors
* **Criteria:** Top 3 high-volume routes accumulating the highest `[Total Arrival Delay Min]`.
* **Action:** Airport operations prioritizes gate assignments, ground crews, and pushback tugs for these corridors to prevent turn propagation.

#### 2. ⚔️ CHALLENGE: Airline Partner SLA Reviews
* **Criteria:** Top 3 high-volume airlines whose `[Arrival Delay Rate]` exceeds target thresholds ($> 25\%$).
* **Action:** Airport Authority leadership initiates formal operational reviews to address turn times and ground handling bottlenecks.

#### 3. 👁️ WATCH: Vulnerable Operating Windows
* **Criteria:** Peak failure matrix cells (`DayOfWeekName` $\times$ `TimeOfDayBank`, e.g., Thursday/Friday Evening banks).
* **Action:** Ground operations pre-stages additional ramp personnel and de-icing/towing equipment during these windows.

---

## 🛠️ Summary Matrix of Visual Components Across All Pages

| Page | Primary Visuals | Core DAX Measures Used | Target User |
| :--- | :--- | :--- | :--- |
| **1. Exec Summary** | KPI Cards, Line Chart, Horizontal Bar | `[Total Flights]`, `[OTP]`, `[Cancellation Rate]`, `[Avg Arr Delay]`, `[Ops Stress Index]` | Executive Leadership |
| **2. Ops Pulse** | Stacked Column, Heatmap Matrix, Treemap | `[Arrival Delay Rate]`, `[Total Flights]`, `[IsDiverted]` | Operations Managers |
| **3. Delay Deep Dive** | Donut, Ribbon Chart, Table Grid | `[Total Cause Delay Min]`, `[Arrival Delay Rate]` | Root-Cause Analysts |
| **4. Rankings** | Scatter Plot, Clustered Bar, Matrix Table | `[Operated Flights]`, `[Arrival Delay Rate]`, `[Cancellation Rate]` | Airline Partner Leads |
| **5. Ops Quality** | Horizontal Bar, Scatter Chart | `[Ops Stress Index]`, `[Severe Delay Share]` | Quality & Service Officers |
| **6. Storyboard** | Action Cards, Bookmark Toggles, Checklist | `[Route Delay Rank]`, `[Airline Delay Rank]` | Airport Action Committee |

---
*Documentation compiled for the Airport Authority Power BI Executive Report.*

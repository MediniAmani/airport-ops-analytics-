# Airport Authority Data Analysis — Operational Delay & Stress Mitigation at ATL

Star schema data modeling, relational architecture, and a DAX measures suite for **Hartsfield-Jackson Atlanta International Airport (ATL)**.

**Question:** When delays spike, which airlines, routes, and time windows should operations prioritize, and do passenger-stress proxies move with those failures?

## Scope

| Item | Value |
|------|--------|
| Home airport | ATL |
| Period | Full year 2025 |
| Source | US BTS Airline On-Time Performance (Reporting Carrier) |
| Grain | 628,872 flights touching ATL |
| On-time rule | Arrival delay ≤ 15 minutes |
| Feedback | Path B — operational proxies (no synthetic passenger scores) |

## Results (ATL, 2025)

| Metric | Value |
|--------|--------|
| Fact rows | 628,872 |
| Cancellation rate | 1.48% |
| Arrival delay rate (operated, >15 min) | 20.7% |
| On-time performance (operated) | 79.0% |
| Airlines | 12 |
| Routes | 301 |
| Delay-cause fact rows | 212,038 |

Source: `data/dictionary/quality-metrics.json`.

## Architecture

```text
US BTS monthly zips
  → scripts/build_star_schema.py   (or notebooks/02_build_star_schema.ipynb)
  → data/star/*.csv
  → scripts/load_star_to_postgres.py
  → PostgreSQL schema airport_authority
  → Power BI Desktop (relationships + DAX from measures/measures.md)
```

### Star model

**Facts**

- `FactFlightOperations` — one row per scheduled flight occurrence touching ATL
- `FactDelayCauseMinutes` — unpivoted delay causes with minutes > 0 (`Carrier`, `Weather`, `NAS`, `Security`, `LateAircraft`)

**Dimensions**

- `DimAirline`, `DimDate`, `DimOriginAirport`, `DimDestAirport`, `DimRoute` (301 routes)

**DAX folders** (see `measures/measures.md`)

- Volume and status — `Total Flights`, `On Time Performance`, `Cancellation Rate`
- Delay severity — `Arrival Delay Rate`, `Avg Arrival Delay Min`, `Severe Delay Share`
- Ops quality proxies — `Ops Stress Index` = 0.5 × delay rate + 0.3 × cancellation rate + 0.2 × severe-delay share
- Ranking — airline and route delay ranks

## Repository layout

```text
notebooks/          walkthrough: download → star extract → Postgres load
scripts/            same pipeline as CLI
sql/                001_star_schema.sql + Postgres setup notes
data/star/          dimension CSVs (facts are rebuilt, not committed)
data/dictionary/    quality metrics and source notes
measures/           DAX measure dictionary
report/             6-page Power BI checklist and pitch notes
db.env.example      Postgres connection template (copy to db.env)
```

Large fact CSVs (`FactFlightOperations.csv`, `FactDelayCauseMinutes.csv`) and raw BTS zips are gitignored. Rebuild them after clone.

## How to run

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
copy db.env.example db.env
# edit db.env — set PGPASSWORD
python scripts/download_bts_range.py
python scripts/build_star_schema.py
python scripts/load_star_to_postgres.py
```

Postgres (local install, no Docker): follow `sql/README.md`, then in Power BI:

1. Get data → PostgreSQL → `localhost` / database `postgres` / schema `airport_authority`
2. Relationships as listed in `sql/README.md`
3. Mark `dim_date` as the date table
4. Paste DAX from `measures/measures.md`
5. Build pages from `report/page-checklist.md` (executive summary, ops pulse, delay deep dive, rankings, ops-stress proxies, decision storyboard)

Full model documentation: `PROJECT_DOCUMENTATION.md`.

## Stack

Python (pandas) · PostgreSQL (psycopg) · Power BI · DAX

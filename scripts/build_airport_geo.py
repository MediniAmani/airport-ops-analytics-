"""Build airport location tables (CSV + GeoJSON) for ATL-touching airports.

Source: OurAirports public airports extract (IATA + lat/lon).
https://davidmegginson.github.io/ourairports-data/airports.csv

Reads unique airport keys from data/star/DimOriginAirport.csv and
DimDestAirport.csv, then writes:

  data/star/DimAirportGeo.csv
  data/geo/airports.geojson

Run from airport-authority folder:
  python scripts/build_airport_geo.py
"""

from __future__ import annotations

import json
import sys
import urllib.request
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
STAR_DIR = ROOT / "data" / "star"
GEO_DIR = ROOT / "data" / "geo"
DICT_DIR = ROOT / "data" / "dictionary"

OURAIRPORTS_URL = (
    "https://davidmegginson.github.io/ourairports-data/airports.csv"
)
# Prefer larger facilities when OurAirports has more than one row per IATA.
TYPE_RANK = {
    "large_airport": 0,
    "medium_airport": 1,
    "small_airport": 2,
    "heliport": 3,
    "seaplane_base": 4,
    "balloonport": 5,
    "closed": 9,
}


def load_star_airports() -> pd.DataFrame:
    origin = pd.read_csv(STAR_DIR / "DimOriginAirport.csv")
    dest = pd.read_csv(STAR_DIR / "DimDestAirport.csv")
    origin = origin.rename(
        columns={
            "OriginAirportKey": "AirportKey",
            "OriginCity": "City",
            "OriginState": "State",
        }
    )
    dest = dest.rename(
        columns={
            "DestAirportKey": "AirportKey",
            "DestCity": "City",
            "DestState": "State",
        }
    )
    airports = (
        pd.concat([origin, dest], ignore_index=True)
        .drop_duplicates(subset=["AirportKey"])
        .sort_values("AirportKey")
        .reset_index(drop=True)
    )
    if airports.empty:
        raise SystemExit(f"No airports found in {STAR_DIR}. Run build_star_schema.py first.")
    return airports


def download_ourairports() -> pd.DataFrame:
    print("downloading", OURAIRPORTS_URL)
    req = urllib.request.Request(
        OURAIRPORTS_URL,
        headers={"User-Agent": "airport-authority-capstone/1.0"},
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        raw = pd.read_csv(resp, low_memory=False)
    needed = ["iata_code", "name", "type", "latitude_deg", "longitude_deg", "iso_country"]
    missing = [c for c in needed if c not in raw.columns]
    if missing:
        raise SystemExit(f"OurAirports CSV missing columns: {missing}")
    return raw


def match_locations(star: pd.DataFrame, our: pd.DataFrame) -> pd.DataFrame:
    keys = set(star["AirportKey"].astype(str).str.upper())
    cand = our.copy()
    cand["iata_code"] = cand["iata_code"].astype(str).str.strip().str.upper()
    cand = cand[cand["iata_code"].isin(keys)].copy()
    cand = cand.dropna(subset=["latitude_deg", "longitude_deg"])
    cand["type_rank"] = cand["type"].map(TYPE_RANK).fillna(8)
    # One row per IATA: prefer large/medium airports, then US if present.
    cand["us_first"] = (cand["iso_country"] == "US").astype(int)
    cand = cand.sort_values(
        ["iata_code", "type_rank", "us_first"],
        ascending=[True, True, False],
    )
    best = cand.drop_duplicates(subset=["iata_code"], keep="first")

    geo = star.merge(
        best[
            [
                "iata_code",
                "name",
                "type",
                "latitude_deg",
                "longitude_deg",
                "iso_country",
            ]
        ],
        left_on="AirportKey",
        right_on="iata_code",
        how="left",
    )
    unmatched = geo[geo["latitude_deg"].isna()]["AirportKey"].tolist()
    if unmatched:
        raise SystemExit(
            "No coordinates for airport keys: "
            + ", ".join(unmatched)
            + ". Refusing to write incomplete geo files."
        )

    out = pd.DataFrame(
        {
            "AirportKey": geo["AirportKey"],
            "AirportName": geo["name"],
            "City": geo["City"],
            "State": geo["State"],
            "Country": geo["iso_country"],
            "AirportType": geo["type"],
            "Latitude": geo["latitude_deg"].astype(float),
            "Longitude": geo["longitude_deg"].astype(float),
        }
    ).sort_values("AirportKey")
    return out


def write_csv(geo: pd.DataFrame) -> Path:
    STAR_DIR.mkdir(parents=True, exist_ok=True)
    path = STAR_DIR / "DimAirportGeo.csv"
    geo.to_csv(path, index=False)
    return path


def write_geojson(geo: pd.DataFrame) -> Path:
    GEO_DIR.mkdir(parents=True, exist_ok=True)
    features = []
    for row in geo.itertuples(index=False):
        features.append(
            {
                "type": "Feature",
                "geometry": {
                    "type": "Point",
                    "coordinates": [float(row.Longitude), float(row.Latitude)],
                },
                "properties": {
                    "AirportKey": row.AirportKey,
                    "AirportName": row.AirportName,
                    "City": row.City,
                    "State": row.State,
                    "Country": row.Country,
                    "AirportType": row.AirportType,
                },
            }
        )
    payload = {
        "type": "FeatureCollection",
        "name": "airport_authority_atl_network",
        "crs": {
            "type": "name",
            "properties": {"name": "urn:ogc:def:crs:OGC:1.3:CRS84"},
        },
        "features": features,
    }
    path = GEO_DIR / "airports.geojson"
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return path


def write_source_note(n: int) -> None:
    DICT_DIR.mkdir(parents=True, exist_ok=True)
    note = DICT_DIR / "geo-source.md"
    note.write_text(
        (
            "# Airport geography source\n\n"
            "- **Lookup:** OurAirports public `airports.csv`\n"
            f"- **URL:** {OURAIRPORTS_URL}\n"
            "- **Match key:** IATA code = star `AirportKey`\n"
            "- **Outputs:** `data/star/DimAirportGeo.csv`, `data/geo/airports.geojson`\n"
            f"- **Airports located:** {n}\n"
            "- **Power BI:** load `DimAirportGeo.csv`, relate `AirportKey` to "
            "`DimOriginAirport[OriginAirportKey]` and/or "
            "`DimDestAirport[DestAirportKey]`, use Latitude / Longitude on a Map visual.\n"
        ),
        encoding="utf-8",
    )


def main() -> None:
    star = load_star_airports()
    print(f"star airports: {len(star)}")
    our = download_ourairports()
    print(f"ourairports rows: {len(our)}")
    geo = match_locations(star, our)
    csv_path = write_csv(geo)
    gj_path = write_geojson(geo)
    write_source_note(len(geo))
    print(f"wrote {csv_path} ({len(geo)} rows)")
    print(f"wrote {gj_path}")
    # Quick ATL sanity check
    atl = geo.loc[geo["AirportKey"] == "ATL"].iloc[0]
    print(
        f"ATL check: {atl['AirportName']} "
        f"({atl['Latitude']:.4f}, {atl['Longitude']:.4f})"
    )


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"ERROR: {type(e).__name__}: {e}", file=sys.stderr)
        sys.exit(1)

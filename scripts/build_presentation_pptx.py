"""Script to generate a master PowerPoint (.pptx) presentation for the Airport Authority Data Analysis Project.

Includes dedicated slides for:
- Data Architecture & Pipeline
- Star Schema Data Model & Fact Grain
- Relational Schema & 1:* Entity Relationships
- DAX Measures Dictionary Part 1 (Volume, Status, OTP)
- DAX Measures Dictionary Part 2 (Delay Severity, Duration, Rankings)
- DAX Measures Dictionary Part 3 (Path B Ops Stress Index Proxy)
- Power BI 6-Page Report Showcase
- Insights & Action Framework

Creates: report/Airport_Authority_ATL_Pitch_Presentation.pptx
"""

import sys
from pathlib import Path

try:
    from pptx import Presentation
    from pptx.util import Inches, Pt
    from pptx.enum.text import PP_ALIGN
    from pptx.dml.color import RGBColor
    from pptx.enum.shapes import MSO_SHAPE
except ImportError:
    print("python-pptx module not found. Please run 'pip install python-pptx'")
    sys.exit(1)

# Project paths
ROOT = Path(__file__).resolve().parents[1]
REPORT_DIR = ROOT / "report"
OUTPUT_PPTX = REPORT_DIR / "Airport_Authority_ATL_Pitch_Presentation.pptx"

# Theme Colors
NAVY_DARK = RGBColor(10, 25, 47)       # #0A192F
NAVY_BLUE = RGBColor(15, 30, 60)       # #0F1E3C
BLUE_PRIMARY = RGBColor(37, 99, 235)   # #2563EB
BLUE_ACCENT = RGBColor(14, 165, 233)   # #0EA5E9
SLATE_BG = RGBColor(248, 250, 252)     # #F8FAFC
CARD_BG = RGBColor(255, 255, 255)      # White
TEXT_DARK = RGBColor(15, 23, 42)       # #0F172A
TEXT_MUTED = RGBColor(71, 85, 105)     # #475569
TEXT_LIGHT = RGBColor(255, 255, 255)   # White
GOLD_ACCENT = RGBColor(245, 158, 11)   # #F59E0B
GREEN_ACCENT = RGBColor(16, 185, 129)  # #10B981
CARD_BORDER = RGBColor(226, 232, 240)  # #E2E8F0
CODE_BG = RGBColor(30, 41, 59)         # #1E293B

def set_slide_background(slide, prs, color):
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_header(slide, title_text, category_text="AIRPORT AUTHORITY DATA ANALYSIS (ATL 2025)"):
    cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.35), Inches(11.5), Inches(0.35))
    tf_cat = cat_box.text_frame
    tf_cat.word_wrap = True
    p_cat = tf_cat.paragraphs[0]
    p_cat.text = category_text.upper()
    p_cat.font.size = Pt(10)
    p_cat.font.bold = True
    p_cat.font.color.rgb = BLUE_ACCENT
    p_cat.font.name = "Calibri"

    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.65), Inches(11.5), Inches(0.6))
    tf = title_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = NAVY_DARK
    p.font.name = "Calibri"

def add_card(slide, left, top, width, height, bg_color=CARD_BG, border_color=CARD_BORDER):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg_color
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1)
    else:
        shape.line.fill.background()
    return shape

def create_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # =========================================================================
    # SLIDE 1: TITLE SLIDE (Dark Navy Theme)
    # =========================================================================
    slide1 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide1, prs, NAVY_DARK)

    add_card(slide1, 0.8, 1.2, 0.15, 4.8, bg_color=BLUE_ACCENT, border_color=None)

    t_box = slide1.shapes.add_textbox(Inches(1.2), Inches(1.5), Inches(11), Inches(4.5))
    tf1 = t_box.text_frame
    tf1.word_wrap = True

    p0 = tf1.paragraphs[0]
    p0.text = "AIRPORT AUTHORITY DATA ANALYSIS"
    p0.font.size = Pt(14)
    p0.font.bold = True
    p0.font.color.rgb = BLUE_ACCENT
    p0.space_after = Pt(15)

    p1 = tf1.add_paragraph()
    p1.text = "Operational Delay & Stress Mitigation at ATL"
    p1.font.size = Pt(36)
    p1.font.bold = True
    p1.font.color.rgb = TEXT_LIGHT
    p1.space_after = Pt(15)

    p2 = tf1.add_paragraph()
    p2.text = "Star Schema Data Modeling, Relational Architecture & DAX Measures Suite"
    p2.font.size = Pt(18)
    p2.font.color.rgb = RGBColor(203, 213, 225)
    p2.space_after = Pt(35)

    p3 = tf1.add_paragraph()
    p3.text = "Scope: Hartsfield-Jackson Atlanta International Airport (ATL) | Dataset: US BTS 2025 Full Year (628,872 Flights)"
    p3.font.size = Pt(12)
    p3.font.color.rgb = GOLD_ACCENT

    f_box = slide1.shapes.add_textbox(Inches(1.2), Inches(6.5), Inches(11), Inches(0.5))
    tf_f = f_box.text_frame
    pf = tf_f.paragraphs[0]
    pf.text = "Presenter: Data Engineering & Power BI Lead | Target Database: PostgreSQL schema airport_authority"
    pf.font.size = Pt(11)
    pf.font.color.rgb = RGBColor(148, 163, 184)

    # =========================================================================
    # SLIDE 2: EXECUTIVE SUMMARY & PITCH
    # =========================================================================
    slide2 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide2, prs, SLATE_BG)
    add_header(slide2, "Executive Summary & 30-Second Pitch")

    add_card(slide2, 0.8, 1.35, 11.733, 1.8, bg_color=NAVY_DARK, border_color=BLUE_ACCENT)
    p_box = slide2.shapes.add_textbox(Inches(1.0), Inches(1.45), Inches(11.333), Inches(1.6))
    tf_p = p_box.text_frame
    tf_p.word_wrap = True
    
    pp0 = tf_p.paragraphs[0]
    pp0.text = "🗣️ THE ELEVATOR PITCH"
    pp0.font.size = Pt(12)
    pp0.font.bold = True
    pp0.font.color.rgb = GOLD_ACCENT
    pp0.space_after = Pt(6)

    pp1 = tf_p.add_paragraph()
    pp1.text = "\"When delays spike at ATL, which airlines, routes, and time windows should ground operations prioritize? I engineered an end-to-end data pipeline processing 7.0M national BTS records down to 628,872 ATL flight records, modeled a PostgreSQL Star Schema with 1:* relationships, authored a custom DAX measures suite including the Path B Ops Stress Index, and delivered a 6-page interactive Power BI decision dashboard.\""
    pp1.font.size = Pt(13)
    pp1.font.color.rgb = TEXT_LIGHT

    card_data = [
        ("📍 TARGET SCOPE", "ATL Perimeter (Full Year 2025)", "Focused strictly on flights originating or landing at Hartsfield-Jackson Atlanta International Airport across 365 days."),
        ("📐 DATA MODELING", "Star Schema & 1:* Relationships", "Multi-fact star model with role-playing geography dimensions, date dimension, and key constraints."),
        ("📊 DAX METRICS SUITE", "15 Measures & Ops Stress Index", "Complete DAX suite covering volume, delay severity, cancellation rates, cause breakdowns, and ranking functions.")
    ]

    for i, (title, sub, body) in enumerate(card_data):
        left = 0.8 + i * 3.98
        add_card(slide2, left, 3.35, 3.78, 3.6, bg_color=CARD_BG)
        c_box = slide2.shapes.add_textbox(Inches(left + 0.15), Inches(3.45), Inches(3.48), Inches(3.4))
        tf_c = c_box.text_frame
        tf_c.word_wrap = True
        
        cp0 = tf_c.paragraphs[0]
        cp0.text = title
        cp0.font.size = Pt(13)
        cp0.font.bold = True
        cp0.font.color.rgb = BLUE_PRIMARY
        cp0.space_after = Pt(4)

        cp1 = tf_c.add_paragraph()
        cp1.text = sub
        cp1.font.size = Pt(14)
        cp1.font.bold = True
        cp1.font.color.rgb = TEXT_DARK
        cp1.space_after = Pt(10)

        cp2 = tf_c.add_paragraph()
        cp2.text = body
        cp2.font.size = Pt(11)
        cp2.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 3: DATA ARCHITECTURE & PIPELINE
    # =========================================================================
    slide3 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide3, prs, SLATE_BG)
    add_header(slide3, "End-to-End Pipeline & Tech Stack")

    steps = [
        ("STAGE 1: INGESTION", "download_bts_range.py", "Downloads 12 monthly BTS PREZIP files for 2025 (~7.0M national rows)."),
        ("STAGE 2: TRANSFORM", "build_star_schema.py", "Filters for ATL scope (628k rows), cleans dates, applies 15-min delay rules, and extracts Star CSVs."),
        ("STAGE 3: WAREHOUSE", "load_star_to_postgres.py", "Truncates and bulk-loads Star CSVs into PostgreSQL (schema: airport_authority)."),
        ("STAGE 4: ANALYTICS", "Dashboard.pbix (Power BI)", "Connects via Import mode, implements DAX measures, and builds 6-page decision dashboard.")
    ]

    for i, (st, script, desc) in enumerate(steps):
        top = 1.35 + i * 1.35
        add_card(slide3, 0.8, top, 11.733, 1.2, bg_color=CARD_BG)
        add_card(slide3, 0.8, top, 2.5, 1.2, bg_color=NAVY_DARK, border_color=None)
        
        s_box = slide3.shapes.add_textbox(Inches(0.9), Inches(top + 0.35), Inches(2.3), Inches(0.7))
        tf_s = s_box.text_frame
        sp0 = tf_s.paragraphs[0]
        sp0.text = st
        sp0.font.size = Pt(13)
        sp0.font.bold = True
        sp0.font.color.rgb = BLUE_ACCENT

        d_box = slide3.shapes.add_textbox(Inches(3.5), Inches(top + 0.15), Inches(8.8), Inches(0.9))
        tf_d = d_box.text_frame
        tf_d.word_wrap = True
        dp0 = tf_d.paragraphs[0]
        dp0.text = script
        dp0.font.size = Pt(15)
        dp0.font.bold = True
        dp0.font.color.rgb = TEXT_DARK
        dp0.space_after = Pt(4)

        dp1 = tf_d.add_paragraph()
        dp1.text = desc
        dp1.font.size = Pt(12)
        dp1.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 4: THE DATA MODEL — STAR SCHEMA ARCHITECTURE
    # =========================================================================
    slide4 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide4, prs, SLATE_BG)
    add_header(slide4, "Data Model Architecture — Multi-Fact Star Schema")

    # Dark Card showing Star Model Diagram Overview
    add_card(slide4, 0.8, 1.35, 11.733, 5.6, bg_color=NAVY_DARK, border_color=BLUE_ACCENT)
    
    m_box = slide4.shapes.add_textbox(Inches(1.0), Inches(1.5), Inches(11.333), Inches(5.3))
    tf_m = m_box.text_frame
    tf_m.word_wrap = True

    mp0 = tf_m.paragraphs[0]
    mp0.text = "🏛️ STAR SCHEMA MODEL DESIGN (Schema: airport_authority)"
    mp0.font.size = Pt(14)
    mp0.font.bold = True
    mp0.font.color.rgb = GOLD_ACCENT
    mp0.space_after = Pt(12)

    schema_text = (
        "  ┌──────────────────────┐              ┌─────────────────────────────────────────┐\n"
        "  │      DimDate         │              │           DimAirline                    │\n"
        "  │ PK: date             │              │ PK: airline_key (AirlineName)           │\n"
        "  └──────────┬───────────┘              └────────────────────┬────────────────────┘\n"
        "             │ 1                                             │ 1                   \n"
        "             │                                               │                     \n"
        "             ▼ *                                             ▼ *                   \n"
        "  ┌───────────────────────────────────────────────────────────────────────────────┐\n"
        "  │                         FactFlightOperations                                  │\n"
        "  │ PK: flight_key | Grain: 1 row per scheduled flight occurrence touching ATL    │\n"
        "  │ Measures: dep_delay_minutes, arr_delay_minutes, distance                      │\n"
        "  │ Flags: is_cancelled, is_diverted, is_dep_delayed, is_arr_delayed, is_on_time  │\n"
        "  └──────────▲──────────────────────────────▲──────────────────────────▲──────────┘\n"
        "             │ *                            │ *                        │ *         \n"
        "             │ 1                            │ 1                        │ 1         \n"
        "  ┌──────────┴───────────┐      ┌───────────┴──────────┐   ┌───────────┴──────────┐\n"
        "  │   DimOriginAirport   │      │    DimDestAirport    │   │       DimRoute       │\n"
        "  │ PK: origin_airport_k │      │ PK: dest_airport_key │   │ PK: route_key        │\n"
        "  └──────────────────────┘      └──────────────────────┘   └──────────────────────┘"
    )

    mp1 = tf_m.add_paragraph()
    mp1.text = schema_text
    mp1.font.size = Pt(11)
    mp1.font.name = "Consolas"
    mp1.font.color.rgb = RGBColor(226, 232, 240)

    # =========================================================================
    # SLIDE 5: RELATIONAL MAPPINGS & 1:* ENTITY RELATIONSHIPS
    # =========================================================================
    slide5 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide5, prs, SLATE_BG)
    add_header(slide5, "Relational Mappings & Entity-Relationship Schema")

    # Table Card
    add_card(slide5, 0.8, 1.35, 11.733, 5.6, bg_color=CARD_BG)
    
    # Table Header Strip
    add_card(slide5, 0.8, 1.35, 11.733, 0.5, bg_color=NAVY_DARK, border_color=None)
    th_box = slide5.shapes.add_textbox(Inches(1.0), Inches(1.4), Inches(11.333), Inches(0.4))
    tf_th = th_box.text_frame
    p_th = tf_th.paragraphs[0]
    p_th.text = "PRIMARY KEY ➔ FOREIGN KEY RELATIONSHIP MAP (Power BI & PostgreSQL)"
    p_th.font.size = Pt(13)
    p_th.font.bold = True
    p_th.font.color.rgb = BLUE_ACCENT

    rel_box = slide5.shapes.add_textbox(Inches(1.0), Inches(1.95), Inches(11.333), Inches(4.8))
    tf_rel = rel_box.text_frame
    tf_rel.word_wrap = True

    relationships = [
        ("DimDate [Date]", "FactFlightOperations [Date]", "1 : * (One-to-Many)", "Single Direction (Dim ➔ Fact)", "Enables continuous calendar filtering, YoY analysis, and day-of-week grouping."),
        ("DimAirline [AirlineKey]", "FactFlightOperations [AirlineKey]", "1 : * (One-to-Many)", "Single Direction (Dim ➔ Fact)", "Maps carrier codes (DL, WN, AA) to full display names (Delta Air Lines, Southwest)."),
        ("DimOriginAirport [OriginKey]", "FactFlightOperations [OriginAirportKey]", "1 : * (One-to-Many)", "Single Direction (Dim ➔ Fact)", "Role-playing geography dimension filtering flights originating at specific airports."),
        ("DimDestAirport [DestKey]", "FactFlightOperations [DestAirportKey]", "1 : * (One-to-Many)", "Single Direction (Dim ➔ Fact)", "Role-playing geography dimension filtering flights landing at specific airports."),
        ("DimRoute [RouteKey]", "FactFlightOperations [RouteKey]", "1 : * (One-to-Many)", "Single Direction (Dim ➔ Fact)", "Relates origin-destination pairs (e.g. ATL-LGA) for route delay ranking."),
        ("DimDate [Date]", "FactDelayCauseMinutes [Date]", "1 : * (One-to-Many)", "Single Direction (Dim ➔ Fact)", "Relates calendar dates to unpivoted BTS delay cause minutes (>0 mins)."),
        ("DimAirline [AirlineKey]", "FactDelayCauseMinutes [AirlineKey]", "1 : * (One-to-Many)", "Single Direction (Dim ➔ Fact)", "Relates airline carriers to unpivoted delay cause categories (Carrier, Weather, NAS, etc.).")
    ]

    for from_tbl, to_tbl, card, cross, note in relationships:
        p_row = tf_rel.add_paragraph()
        p_row.text = f"• {from_tbl}  ➔  {to_tbl}  |  {card}  |  {cross}"
        p_row.font.size = Pt(12)
        p_row.font.bold = True
        p_row.font.color.rgb = BLUE_PRIMARY
        
        p_note = tf_rel.add_paragraph()
        p_note.text = f"   Purpose: {note}"
        p_note.font.size = Pt(10)
        p_note.font.color.rgb = TEXT_MUTED
        p_note.space_after = Pt(4)

    # =========================================================================
    # SLIDE 6: DAX MEASURES PART 1 — VOLUME, STATUS & OTP
    # =========================================================================
    slide6 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide6, prs, SLATE_BG)
    add_header(slide6, "DAX Measures Suite — Volume, Status & OTP Calculations")

    dax_p1 = [
        ("Total Flights", "Total Flights = COUNTROWS( FactFlightOperations )", "Counts total scheduled flight occurrences touching ATL across 2025 (628,872 baseline)."),
        ("Cancelled Flights", "Cancelled Flights = CALCULATE( [Total Flights], FactFlightOperations[IsCancelled] = TRUE() )", "Calculates total flights cancelled prior to departure."),
        ("Cancellation Rate", "Cancellation Rate = DIVIDE( [Cancelled Flights], [Total Flights] )", "Ratio of cancelled flights to total scheduled flights (1.48% baseline)."),
        ("Operated Flights", "Operated Flights = [Total Flights] - [Cancelled Flights]", "Total flight volume actually operated (denominator for OTP and delay rates)."),
        ("On Time Arrivals", "On Time Arrivals = CALCULATE( [Total Flights], FactFlightOperations[IsOnTimeArrival] = TRUE() )", "Total operated flights arriving within <= 15 minutes of scheduled time."),
        ("On Time Performance %", "On Time Performance = DIVIDE( [On Time Arrivals], [Operated Flights] )", "Primary operational efficiency KPI (79.03% baseline at ATL).")
    ]

    for i, (mname, mcode, mdesc) in enumerate(dax_p1):
        row = i // 2
        col = i % 2
        left = 0.8 + col * 5.96
        top = 1.35 + row * 1.8
        
        add_card(slide6, left, top, 5.76, 1.65, bg_color=CARD_BG)
        
        box = slide6.shapes.add_textbox(Inches(left + 0.15), Inches(top + 0.1), Inches(5.46), Inches(1.45))
        tf_b = box.text_frame
        tf_b.word_wrap = True
        
        bp0 = tf_b.paragraphs[0]
        bp0.text = f"📐 {mname}"
        bp0.font.size = Pt(13)
        bp0.font.bold = True
        bp0.font.color.rgb = BLUE_PRIMARY
        bp0.space_after = Pt(3)

        bp1 = tf_b.add_paragraph()
        bp1.text = mcode
        bp1.font.size = Pt(10)
        bp1.font.name = "Consolas"
        bp1.font.bold = True
        bp1.font.color.rgb = NAVY_DARK
        bp1.space_after = Pt(4)

        bp2 = tf_b.add_paragraph()
        bp2.text = mdesc
        bp2.font.size = Pt(10)
        bp2.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 7: DAX MEASURES PART 2 — DELAY SEVERITY & RANKINGS
    # =========================================================================
    slide7 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide7, prs, SLATE_BG)
    add_header(slide7, "DAX Measures Suite — Delay Severity, Duration & Rankings")

    dax_p2 = [
        ("Avg Arrival Delay Min", "Avg Arrival Delay Min = AVERAGEX( FILTER(FactFlightOperations, NOT FactFlightOperations[IsCancelled]), FactFlightOperations[ArrDelayMinutes] )", "Average delay duration in minutes for non-cancelled flights (47.6 min baseline)."),
        ("Total Arrival Delay Min", "Total Arrival Delay Min = SUMX( FILTER(FactFlightOperations, NOT FactFlightOperations[IsCancelled]), FactFlightOperations[ArrDelayMinutes] )", "Cumulative arrival delay minutes accumulated across the airport."),
        ("Arrival Delay Rate", "Arrival Delay Rate = DIVIDE( [Delayed Arrival Flights], [Operated Flights] )", "Share of operated flights delayed > 15 minutes (20.69% baseline)."),
        ("Severe Delay Share", "Severe Delay Share = DIVIDE( [Severe Delay Flights], [Operated Flights] )", "Share of operated flights experiencing severe delays > 120 minutes."),
        ("Airline Delay Rank", "Airline Delay Rank = RANKX( ALL( DimAirline[AirlineName] ), [Total Arrival Delay Min], , DESC, DENSE )", "Ranks airlines dynamically based on total accumulated delay minutes."),
        ("Route Delay Rank", "Route Delay Rank = RANKX( ALL( DimRoute[RouteKey] ), [Total Arrival Delay Min], , DESC, DENSE )", "Ranks routes dynamically by total delay minutes to identify top priority corridors.")
    ]

    for i, (mname, mcode, mdesc) in enumerate(dax_p2):
        row = i // 2
        col = i % 2
        left = 0.8 + col * 5.96
        top = 1.35 + row * 1.8
        
        add_card(slide7, left, top, 5.76, 1.65, bg_color=CARD_BG)
        
        box = slide7.shapes.add_textbox(Inches(left + 0.15), Inches(top + 0.1), Inches(5.46), Inches(1.45))
        tf_b = box.text_frame
        tf_b.word_wrap = True
        
        bp0 = tf_b.paragraphs[0]
        bp0.text = f"📐 {mname}"
        bp0.font.size = Pt(13)
        bp0.font.bold = True
        bp0.font.color.rgb = BLUE_PRIMARY
        bp0.space_after = Pt(3)

        bp1 = tf_b.add_paragraph()
        bp1.text = mcode
        bp1.font.size = Pt(10)
        bp1.font.name = "Consolas"
        bp1.font.bold = True
        bp1.font.color.rgb = NAVY_DARK
        bp1.space_after = Pt(4)

        bp2 = tf_b.add_paragraph()
        bp2.text = mdesc
        bp2.font.size = Pt(10)
        bp2.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 8: DAX MEASURES PART 3 — PATH B OPS STRESS INDEX PROXY
    # =========================================================================
    slide8 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide8, prs, SLATE_BG)
    add_header(slide8, "DAX Measures Suite — Path B Operational Stress Index Proxy")

    # Dark Container Card
    add_card(slide8, 0.8, 1.35, 11.733, 5.6, bg_color=NAVY_DARK, border_color=GOLD_ACCENT)
    
    o_box = slide8.shapes.add_textbox(Inches(1.1), Inches(1.5), Inches(11.133), Inches(5.3))
    tf_o = o_box.text_frame
    tf_o.word_wrap = True

    op0 = tf_o.paragraphs[0]
    op0.text = "🌟 DAX FORMULA: OPS STRESS INDEX (Path B Operational Proxy)"
    op0.font.size = Pt(14)
    op0.font.bold = True
    op0.font.color.rgb = GOLD_ACCENT
    op0.space_after = Pt(12)

    formula_text = (
        "Ops Stress Index = \n"
        "    [Arrival Delay Rate] * 0.5\n"
        "  + [Cancellation Rate] * 0.3\n"
        "  + [Severe Delay Share] * 0.2"
    )

    op1 = tf_o.add_paragraph()
    op1.text = formula_text
    op1.font.size = Pt(16)
    op1.font.name = "Consolas"
    op1.font.bold = True
    op1.font.color.rgb = TEXT_LIGHT
    op1.space_after = Pt(18)

    op2 = tf_o.add_paragraph()
    op2.text = "WHY THIS PROXY FORMULA IS SUPERIOR TO SYNTHETIC SURVEY SCORES:"
    op2.font.size = Pt(13)
    op2.font.bold = True
    op2.font.color.rgb = BLUE_ACCENT
    op2.space_after = Pt(8)

    reasons = [
        "1. Authentic Data Integrity: US BTS extracts do not contain survey data. Rather than fabricating fake survey scores, this proxy calculates operational friction directly from actual flight execution records.",
        "2. Weighted Disruption Severity: Arrival Delay Rate (50% weight) captures routine delays, Cancellation Rate (30% weight) penalizes complete schedule failure, and Severe Delay Share (>120 mins, 20% weight) captures catastrophic gate holds.",
        "3. Single Actionable Benchmark: Gives the Airport Authority a unified score (e.g. 0.112 baseline) to evaluate carrier performance, allocate ground crews, and conduct monthly SLA reviews."
    ]

    for r in reasons:
        op_r = tf_o.add_paragraph()
        op_r.text = r
        op_r.font.size = Pt(11)
        op_r.font.color.rgb = RGBColor(226, 232, 240)
        op_r.space_after = Pt(6)

    # =========================================================================
    # SLIDE 9: POWER BI REPORT ARCHITECTURE (6-PAGE SHOWCASE)
    # =========================================================================
    slide9 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide9, prs, SLATE_BG)
    add_header(slide9, "Power BI Dashboard Architecture (6-Page Report)")

    pages = [
        ("PAGE 1: EXEC SUMMARY", "Headline KPI cards, daily OTP trendline, top 5 delayed airlines."),
        ("PAGE 2: FLIGHT OPS PULSE", "DayOfWeek x HourOfDay delay heatmap matrix & severity stacked bar."),
        ("PAGE 3: DELAY DEEP DIVE", "Root-cause decomposition (Carrier, Weather, NAS, Late Aircraft)."),
        ("PAGE 4: RANKINGS", "Volume vs Delay Rate scatter plot & route volume floor leaderboards."),
        ("PAGE 5: OPS QUALITY", "Ops Stress Index by carrier & severe delay share vs arrival delay rate."),
        ("PAGE 6: STORYBOARD", "Action framework: PROTECT top routes, CHALLENGE carriers, WATCH time banks.")
    ]

    for i, (ptitle, pdesc) in enumerate(pages):
        row = i // 3
        col = i % 3
        left = 0.8 + col * 3.98
        top = 1.35 + row * 2.7
        
        add_card(slide9, left, top, 3.78, 2.4, bg_color=CARD_BG)
        add_card(slide9, left, top, 3.78, 0.45, bg_color=BLUE_PRIMARY, border_color=None)
        
        pb_box = slide9.shapes.add_textbox(Inches(left + 0.1), Inches(top + 0.05), Inches(3.58), Inches(0.35))
        tf_pb = pb_box.text_frame
        pp0 = tf_pb.paragraphs[0]
        pp0.text = ptitle
        pp0.font.size = Pt(12)
        pp0.font.bold = True
        pp0.font.color.rgb = TEXT_LIGHT

        db_box = slide9.shapes.add_textbox(Inches(left + 0.15), Inches(top + 0.55), Inches(3.48), Inches(1.7))
        tf_db = db_box.text_frame
        tf_db.word_wrap = True
        dp0 = tf_db.paragraphs[0]
        dp0.text = pdesc
        dp0.font.size = Pt(11)
        dp0.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 10: KEY DATA FINDINGS & INSIGHTS
    # =========================================================================
    slide10 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide10, prs, SLATE_BG)
    add_header(slide10, "Key Analytical Insights & Operational Findings")

    insights = [
        ("79.03% OTP BASELINE", "ATL maintained a 79.03% On-Time Performance with a 1.48% cancellation rate across 628,872 flights, averaging 47.6 delay minutes when delays occurred.", BLUE_PRIMARY),
        ("HUB VOLUME CONCENTRATION", "Delta Air Lines and Southwest account for the vast majority of total delay minutes due to massive hub volume banking at ATL.", GOLD_ACCENT),
        ("LATE AIRCRAFT DOMINANCE", "Late Aircraft (cascading turn delays) and Carrier internal operations cause >60% of non-weather delay minutes across the airport.", GREEN_ACCENT),
        ("EVENING BANK VULNERABILITY", "Thursday and Friday afternoon/evening banks (14:00-20:00) suffer the highest arrival delay rates (>28%) due to turn propagation.", BLUE_ACCENT)
    ]

    for i, (head, body, color) in enumerate(insights):
        row = i // 2
        col = i % 2
        left = 0.8 + col * 5.96
        top = 1.35 + row * 2.7
        
        add_card(slide10, left, top, 5.76, 2.4, bg_color=CARD_BG)
        add_card(slide10, left, top, 0.15, 2.4, bg_color=color, border_color=None)
        
        ib_box = slide10.shapes.add_textbox(Inches(left + 0.3), Inches(top + 0.2), Inches(5.3), Inches(2.0))
        tf_ib = ib_box.text_frame
        tf_ib.word_wrap = True
        
        ip0 = tf_ib.paragraphs[0]
        ip0.text = head
        ip0.font.size = Pt(14)
        ip0.font.bold = True
        ip0.font.color.rgb = color
        ip0.space_after = Pt(8)

        ip1 = tf_ib.add_paragraph()
        ip1.text = body
        ip1.font.size = Pt(12)
        ip1.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 11: DECISION STORYBOARD & ACTION FRAMEWORK
    # =========================================================================
    slide11 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide11, prs, SLATE_BG)
    add_header(slide11, "Operational Decision Framework — Protect, Challenge, Watch")

    actions = [
        ("🛡️ PROTECT", "Priority Corridor Support", "Top 3 routes by total delay minutes (ATL-MCO, ATL-LGA, ATL-MIA) receive priority gate assignments and rapid turn crews.", BLUE_PRIMARY),
        ("⚔️ CHALLENGE", "Airline Partner SLA Reviews", "Top 3 high-volume carriers with delay rates >25% targeted for monthly operational SLA reviews.", GOLD_ACCENT),
        ("👁️ WATCH", "Resource Pre-Staging", "Pre-stage ground ramp crews and towing equipment during peak Thursday/Friday evening time banks.", GREEN_ACCENT)
    ]

    for i, (act, subtitle, desc, color) in enumerate(actions):
        left = 0.8 + i * 3.98
        add_card(slide11, left, 1.35, 3.78, 5.6, bg_color=CARD_BG)
        add_card(slide11, left, 1.35, 3.78, 0.5, bg_color=color, border_color=None)
        
        ab_box = slide11.shapes.add_textbox(Inches(left + 0.1), Inches(1.4), Inches(3.58), Inches(0.4))
        tf_ab = ab_box.text_frame
        ap0 = tf_ab.paragraphs[0]
        ap0.text = act
        ap0.font.size = Pt(13)
        ap0.font.bold = True
        ap0.font.color.rgb = TEXT_LIGHT

        desc_box = slide11.shapes.add_textbox(Inches(left + 0.15), Inches(1.95), Inches(3.48), Inches(4.8))
        tf_db = desc_box.text_frame
        tf_db.word_wrap = True
        
        dp0 = tf_db.paragraphs[0]
        dp0.text = subtitle
        dp0.font.size = Pt(14)
        dp0.font.bold = True
        dp0.font.color.rgb = TEXT_DARK
        dp0.space_after = Pt(10)

        dp1 = tf_db.add_paragraph()
        dp1.text = desc
        dp1.font.size = Pt(11)
        dp1.font.color.rgb = TEXT_MUTED

    # Save presentation
    OUTPUT_PPTX.parent.mkdir(parents=True, exist_ok=True)
    prs.save(OUTPUT_PPTX)
    print(f"Successfully generated Master PowerPoint presentation at: {OUTPUT_PPTX}")

if __name__ == "__main__":
    create_presentation()

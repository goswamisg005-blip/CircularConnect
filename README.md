# ♻️ CircularConnect: B2B Waste-to-Resource Matching & Analytics Engine

CircularConnect is a practical circular-economy data analytics project built to connect local businesses that generate reusable waste with workshops and studios that need affordable raw materials. Instead of letting usable scraps end up in landfills, CircularConnect organizes leftover material inventory, validates its data quality and monetary value in INR, and automatically pairs suppliers with nearby buyers.

---

## 📖 Background & Problem Statement

In local commercial clusters, small businesses like **tailoring shops** and **printing presses** generate steady amounts of clean, reusable scrap every week—such as cotton cuttings, denim offcuts, silk scraps, polyester fabric, cardboard sheets, and paper trimmings.

At the same time, nearby **craft studios**, **boutiques**, and **packaging units** regularly buy these exact materials at full market prices because there is no simple way to know what leftover stock is available nearby.

CircularConnect solves this local visibility gap through an end-to-end analytics pipeline that tracks waste generation, estimates its economic value in INR, and matches suppliers with buyers based on material type, unit, and quantity requirements.

---

## 🎯 Core Objectives

1. **Centralize Waste Inventory:** Structure raw business waste logs into a clean, queryable SQLite database.
2. **Guarantee Data Quality:** Run automated checks to detect missing values, duplicate IDs, extra whitespace, and invalid quantities or INR valuations.
3. **Quantify Waste & Economic Value:** Calculate total waste volume (in kg) and estimated reuse value (in ₹ INR) across material categories.
4. **Automate B2B Supply-Demand Matching:** Use relational SQL queries to connect businesses discarding reusable waste with businesses actively looking for those materials.
5. **Deliver Clear Visual Reporting:** Present insights through both static Python charts and an interactive Tableau dashboard.

---

## 🏗️ System Architecture & End-to-End Data Pipeline

CircularConnect is designed as a modular **five-stage data pipeline**, where raw operational logs are systematically extracted, cleaned, stored, matched, and turned into visual business intelligence:

```text
┌─────────────────────────┐
│    1. Raw CSV Data      │
│  20 records, 117 kg     │
└────────────┬────────────┘
             │ pandas.read_csv()
             ▼
┌─────────────────────────┐
│  2. Python ETL & QA     │
│  Cleaning and Validation│
└────────────┬────────────┘
             │ SQLite connection
             ▼
┌─────────────────────────┐
│   3. SQLite Database    │
│ business_waste          │
│ material_demand         │
└────────────┬────────────┘
             │ SQL Queries
             ▼
┌─────────────────────────┐
│ 4. SQL Matching Engine  │
│ JOIN, GROUP BY, CASE    │
│ Full/Partial Matching   │
└────────────┬────────────┘
             │ Analysis Results
             ▼
┌─────────────────────────┐
│ 5. Data Visualization   │
│ Matplotlib & Tableau    │
└─────────────────────────┘
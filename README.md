# 🏭 Industrial X-Ray Panel Quality & Inspection Line Data Pipeline

An end-to-end data pipeline and analytics system simulating an industrial manufacturing environment for high-precision X-ray imaging panels. This project models component passing, tracks unit test durations, logs defect rates, and calculates real-time manufacturing key performance indicators (KPIs) like First-Time Yield (FTY) and station bottleneck metrics.

---

## 📐 Project Architecture & Schema Design

The system relies on a Star Schema data warehouse model running on PostgreSQL to separate contextual data (Dimensions) from high-volume inspection event logs (Facts).

   [dim_panels] ───────┐
                       ├───> [fact_inspection_events] <─── [dim_defects]
[dim_workstations] ────┘

### Database Schema Overview
* dim_panels: Tracks hardware models, target resolutions, and standard target cycle times.
* dim_workstations: Stores physical production line steps (Sensor Array Bonding, X-Ray Functional Test, Calibration, Final QA).
* dim_defects: Categorizes failure codes (ERR-01 to ERR-04), descriptions (Pixel Dropout, Artifact Blurring, Power Rail Short), and severity levels (Reworkable vs. Scrap).
* fact_inspection_events: Central event log recording serial numbers, timestamps, test durations, pass/fail statuses, and associated defect codes.

---

## 🚀 Tech Stack

* Database: PostgreSQL
* Database Management: DBeaver / pgAdmin 4
* Pipeline Scripting: Python 3 (pandas, psycopg2 / SQLAlchemy)
* Analytics & Visualization: Streamlit (Pending Integration)
* Environment: macOS (Homebrew managed PostgreSQL)

---

## 🛠️ Project Status & Development Roadmap

This repository is under active development. Below is the progress breakdown and implementation checklist:

### ✅ Completed Tasks
- [x] Database Schema Setup (db/schema.sql): Defined primary/foreign key relationships, constraints, and table definitions for star schema.
- [x] Dimension Data Seeding (db/seeds.sql): Populated baseline reference data for panel models, station configurations, and manufacturing defect definitions.
- [x] Local PostgreSQL Environment Config: Set up background service and DBeaver GUI connections.

### 🚧 Currently In Progress
- [ ] Python Data Ingestion Pipeline (pipeline/etl.py):
  - Writing the automated data generator to simulate live manufacturing runs.
  - Adding logic for random test durations, operator IDs, and realistic failure distribution (3-5% baseline failure rate).
  - Configuring secure connection pooling from Python to local PostgreSQL.

### 📋 Planned / Left to Add
- [ ] Analytical SQL Views (db/views.sql):
  - First-Time Yield (FTY): Query to evaluate pass rates on initial inspection attempts per station.
  - Station Bottleneck Identification: Window functions (RANK() OVER (...)) comparing actual test durations to target cycle times.
  - Defect Pareto Analysis: Ranked aggregations (COUNT(), SUM()) pinpointing top defect contributors.
  - Rolling Failure Moving Average: SQL window function (AVG() OVER (...)) tracking quality variance across timestamps.
- [ ] Interactive Dashboard Interface (app.py):
  - Build a Streamlit web application to execute SQL analytical queries dynamically.
  - Render KPI metric cards (Overall Yield %, Active Scrap Rate).
  - Display interactive visual charts (Defect frequency, station throughput times).
- [ ] Containerization:
  - Add a Dockerfile and docker-compose.yml file to package the PostgreSQL database, ETL script, and dashboard into a single runnable container environment.

---

## 📖 How to Run the Database Locally

1. Prerequisites: PostgreSQL 14+ installed via Homebrew and active.
2. Execute Schema: Load db/schema.sql inside DBeaver or via psql to construct the database layout.
3. Seed Data: Run db/seeds.sql to populate initial dimensions.
4. Run Pipeline: Execute python pipeline/etl.py to stream generated manufacturing logs into the database.

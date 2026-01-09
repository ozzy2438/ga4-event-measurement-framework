# 🚀 Project Upgrade: B2B Data Analytics Portfolio

This project has been upgraded to meet the requirements of a **B2B Data Analytics** role, focusing on **Funnel Analysis**, **Cohort Analysis**, **dbt (Data Build Tool)**, and **GTM Implementation**.

## 🛠️ New Technical Components Added

### 1. Data Transformation Layer (dbt)
We implemented a modern data stack using **dbt** with **DuckDB** to transform raw event data into analytical insights.

- **Location:** [`dbt_project/`](dbt_project/)
- **Models Created:**
  - `stg_events`: Cleaning and casting raw JSON/CSV data.
  - `fct_sessions`: Sessionizing event data to track user behavior per visit.
  - `mrt_funnel`: Aggregating data for conversion funnel analysis (Pricing -> Form Start -> Submit).
  - `mrt_cohort`: Calculating weekly user retention rates.

### 2. Analytical Reporting (Python + SQL)
A Python script that acts as the "BI Layer", running SQL queries against the modeled data to generate reports.

- **File:** [`analysis_report.py`](analysis_report.py)
- **Output:** Generates Markdown tables for Funnel, Cohort, and Channel Performance.

### 3. GTM Implementation Guide
A technical guide for implementing the measurement plan using Google Tag Manager.

- **Location:** [`01_Measurement_Plan/GTM_Implementation_Guide.md`](01_Measurement_Plan/GTM_Implementation_Guide.md)

---

## 📊 How to Run the Analysis

1. **Install Dependencies:**
   ```bash
   pip install dbt-duckdb pandas tabulate
   ```

2. **Build the Data Models:**
   Navigate to the dbt project folder and build the models:
   ```bash
   cd dbt_project
   dbt seed      # Loads the CSV data
   dbt run       # Transforms data into Funnel/Cohort tables
   ```

3. **Generate the Report:**
   Run the analysis script to see the insights:
   ```bash
   cd ..
   python3 analysis_report.py
   ```

## 🧠 Interview Talking Points

When presenting this to a hiring manager:

1. **"I don't just analyze data; I engineer it."**
   - Show the `dbt_project` folder to demonstrate you know how to build scalable data pipelines (ELT) and manage dependencies.

2. **"I focus on actionable B2B metrics."**
   - Show the **Funnel Analysis** (conversion optimization) and **Cohort Analysis** (retention/churn) outputs. Explain *why* retention matters more than acquisition in B2B.

3. **"I bridge the gap between technical and business."**
   - Use the **GTM Guide** to show you understand how data is collected on the frontend, ensuring data quality for backend analysis.

---
**Ready for Review:** This project now covers the full lifecycle: Strategy (Measurement Plan) -> Collection (GTM) -> Transformation (dbt) -> Analysis (SQL/Python).

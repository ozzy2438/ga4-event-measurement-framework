# 🎓 Portfolio Guide: B2B Data Analyst Role

This guide explains how to present this project in a "B2B Data Analytics" interview to cover key requirements like **Funnel Analysis**, **Cohort Analysis**, **dbt**, and **SQL**.

## 1. Addressing the "dbt" Requirement

**The Question:** "Do you have experience with dbt or data modeling?"

**Your Answer:**
"Yes. While this portfolio project focuses on the *strategic* measurement plan, I have designed the data transformation logic using **dbt concepts**.

I treat raw event data as a 'Staging' layer and model it into 'Marts' for business analysis. For example:
- In `03_Mock_Dashboard/Visualization_Logic.md`, I documented the **SQL logic** required to transform raw events into KPI tables.
- In `05_SQL_Analysis/`, I provided the specific SQL queries for **Funnel** and **Cohort** analysis that would run inside dbt models."

## 2. Addressing "Funnel & Cohort Analysis"

**The Question:** "How do you analyze user behavior?"

**Your Answer:**
"I focus on two key B2B patterns:
1.  **Funnel Analysis (`05_SQL_Analysis/funnel_analysis.sql`):** I track the conversion from 'Pricing View' to 'Demo Form Submit'. In B2B, drop-off here usually indicates friction or lack of trust.
2.  **Cohort Analysis (`05_SQL_Analysis/cohort_retention.sql`):** Since B2B sales cycles are long, I track weekly retention to see if qualified leads keep coming back to consume content (Case Studies, etc.) before converting."

## 3. Addressing "GTM" (Google Tag Manager)

**The Question:** "Do you know how to set up tracking?"

**Your Answer:**
"I believe in a 'Data Layer First' approach for robustness. I don't just click buttons in GTM; I write specifications for developers to push structured events. You can see my best-practices guide in `01_Measurement_Plan/GTM_Guide.md` where I outline how to track form submissions reliably using custom events rather than brittle click listeners."

---

## 🚀 Checklist for Interview

- [ ] Open `05_SQL_Analysis/` to show you can write clean, complex SQL (CTEs, Window Functions).
- [ ] Open `03_Mock_Dashboard/Visualization_Logic.md` to show you understand *why* a metric is calculated a certain way.
- [ ] Open `01_Measurement_Plan/GTM_Guide.md` to show you understand the technical implementation side.

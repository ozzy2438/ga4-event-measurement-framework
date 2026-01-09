import duckdb
import pandas as pd

def generate_report():
    # Connect to the dbt DuckDB database
    con = duckdb.connect('dbt_project/b2b_analytics.duckdb')

    print("### 📊 B2B Data Analytics Portfolio Report\n")

    # 1. Funnel Analysis
    print("#### 1. Funnel Analysis")
    print("Tracks user journey from Pricing Page View -> Form Start -> Form Submit\n")
    funnel_df = con.execute("SELECT * FROM mrt_funnel").fetchdf()
    print(funnel_df.to_markdown(index=False))
    print("\n")

    # 2. Cohort Analysis (Preview)
    print("#### 2. Cohort Analysis (Weekly Retention)")
    print("Tracks user retention based on their first seen week.\n")
    cohort_df = con.execute("SELECT * FROM mrt_cohort ORDER BY first_seen_week, weeks_since_first_seen LIMIT 15").fetchdf()
    print(cohort_df.to_markdown(index=False))
    print("\n")

    # 3. Channel Performance
    print("#### 3. Channel Performance (Session Volume)")
    channel_query = """
        SELECT
            utm_source,
            utm_medium,
            COUNT(*) as sessions,
            SUM(has_submitted_demo_form) as conversions,
            ROUND(SUM(has_submitted_demo_form) * 100.0 / COUNT(*), 2) as conversion_rate
        FROM fct_sessions
        GROUP BY 1, 2
        ORDER BY 3 DESC
    """
    channel_df = con.execute(channel_query).fetchdf()
    print(channel_df.to_markdown(index=False))

if __name__ == "__main__":
    try:
        generate_report()
    except Exception as e:
        print(f"Error generating report: {e}")
        print("Make sure you have run 'dbt run' inside the 'dbt_project' folder first.")

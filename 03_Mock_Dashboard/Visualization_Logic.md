# Visualization Logic & Metric Calculations

## Purpose

This document explains **how each dashboard metric is calculated**, which KPIs they connect to, and what business questions they answer.

**Philosophy:** Every chart exists to answer a specific business question. No chart is decorative.

---

## Page 1: Executive Overview

### Metric 1: Qualified Demo Requests (North Star)

**KPI:** Qualified Demo Requests
**Priority:** P0

**Calculation:**
```sql
COUNT(submit_form_demo WHERE user_qualified = TRUE)
```

**Data Source:**
- `event_name = 'submit_form_demo'`
- Filter: `user_qualified = TRUE`

**Business Question:**
"Are we hitting our qualified demo target?"

**Target:** 273 qualified demos over 8 weeks (34/week average)

**Decision Trigger:**
- If < 80% of target → Investigate traffic quality or funnel friction
- If trend declining for 2+ weeks → Review CTA effectiveness and form UX

---

###Metric 2: Qualification Rate

**KPI:** Qualification Rate
**Priority:** P0

**Calculation:**
```sql
(Qualified Demo Requests / Total Demo Requests) × 100
```

**Data Source:**
- Numerator: `COUNT(submit_form_demo WHERE user_qualified = TRUE)`
- Denominator: `COUNT(submit_form_demo)`

**Business Question:**
"What percentage of our demo requests are from our ideal customer profile (ICP)?"

**Target:** ≥60%

**Gauge Colors:**
- **Green** (≥60%): On target
- **Yellow** (50-60%): Warning — ICP targeting may need adjustment
- **Red** (<50%): Critical — attracting wrong audience

**Decision Trigger:**
- If < 60% → Review traffic sources, ad targeting, and content positioning
- If declining trend → Check if messaging is too broad or attracting unqualified leads

---

### Metric 3: Form Completion Rate

**KPI:** Demo Form Completion Rate
**Priority:** P0

**Calculation:**
```sql
(Form Submissions / Form Starts) × 100
```

**Data Source:**
- Numerator: `COUNT(submit_form_demo)`
- Denominator: `COUNT(start_form_demo)`

**Business Question:**
"Are users who start the demo form actually completing it?"

**Target:** ≥65%

**Gauge Colors:**
- **Green** (≥65%): Healthy conversion
- **Yellow** (55-65%): Friction present — investigate
- **Red** (<55%): Major UX issue — immediate action needed

**Decision Trigger:**
- If < 65% → Analyze form field errors, abandonment points, device-specific issues
- If sudden drop → Check if recent code deployment introduced bugs

**Related Metrics:**
- Form Abandonment Rate = 100 - Form Completion Rate
- See Page 2 for detailed friction analysis

---

### Metric 4: Qualified Traffic %

**KPI:** Qualified Traffic %
**Priority:** P0

**Calculation:**
```sql
(Qualified Sessions / Total Sessions) × 100
```

**Data Source:**
- Numerator: `COUNT(DISTINCT session_id WHERE user_qualified = TRUE)`
- Denominator: `COUNT(DISTINCT session_id)`

**Business Question:**
"Are we attracting our target audience (ICP)?"

**Target:** ≥40%

**Gauge Colors:**
- **Green** (≥40%): Good targeting
- **Yellow** (30-40%): Below target — review acquisition strategy
- **Red** (<30%): Poor targeting — major campaign adjustment needed

**Decision Trigger:**
- If < 40% → Review:
  - Paid ad targeting (LinkedIn, Google Ads)
  - SEO keywords (are we ranking for wrong terms?)
  - Content positioning (are we attracting students/job seekers?)
- If improving → Continue current strategy

---

### Metric 5: Weekly Trend (Qualified Demos)

**Purpose:** Show performance over time and identify patterns

**Calculation (per week):**
```sql
COUNT(submit_form_demo WHERE user_qualified = TRUE)
GROUP BY week
```

**Annotations Explained:**

**Week 2-4 Dip (Orange annotation):**
- **What happened:** Form validation errors increased
- **Impact:** Drop from 38 demos/week → 28 demos/week (-26%)
- **Cause:** Strict email validation rules causing user frustration

**Week 5 Recovery (Green annotation):**
- **What happened:** UX fix deployed (simplified email validation)
- **Impact:** Recovery to 36 demos/week (+29% vs Week 3)
- **Action taken:** Relaxed email regex, added inline help text

**Business Insight:**
> Small UX friction can cause significant conversion loss. Week 2-4 dip cost ~30 potential demos. Fix deployed in Week 5 recovered performance.

**Lesson for Recruiters:**
This shows the ability to:
1. Detect performance anomalies (dip)
2. Investigate root cause (form errors)
3. Take action (UX fix)
4. Measure impact (recovery)

---

## Page 2: Funnel & Friction Analysis

### Chart 1: Conversion Funnel (Qualified Traffic)

**Purpose:** Visualize drop-off at each stage of the demo request journey

**Funnel Stages:**

1. **Qualified Sessions** (7,006 sessions)
   - All sessions where `user_qualified = TRUE`
   - Baseline: 100%

2. **CTA Clicks** (936 clicks, 13.4% conversion)
   - Events: `click_cta_demo_*` (pricing, header, homepage)
   - **Drop-off:** 86.6% of qualified visitors don't click CTA
   - **Insight:** CTA visibility or value prop may need improvement

3. **Form Starts** (612 starts, 65.4% conversion from clicks)
   - Event: `start_form_demo`
   - **Drop-off:** 34.6% click CTA but don't start form
   - **Insight:** Landing page between CTA and form may have friction

4. **Form Submissions** (375 submissions, 61.3% conversion from starts)
   - Event: `submit_form_demo`
   - **Drop-off:** 38.7% start form but don't complete
   - **Insight:** Form UX friction (see error analysis below)

5. **Qualified Demos** (375 demos, 100% of submissions)
   - All submissions are from qualified traffic (by definition)
   - Final conversion: 5.4% of qualified sessions → demo

**Overall Funnel Efficiency:**
- **Best performing stage:** CTA → Form Start (65.4%) ✅
- **Weakest stage:** Form Start → Submit (61.3%) ⚠️ (below 65% target)

**Business Question:**
"Where are we losing qualified prospects?"

**Decision Triggers:**
- CTA click rate < 10% → Improve CTA copy, placement, or page value prop
- Form start rate < 70% → Review demo page messaging and trust signals
- Form completion < 65% → **Primary focus area** — see friction analysis

---

### Chart 2: CTA Performance by Location

**Purpose:** Identify which CTAs are most effective

**Data Source:**
```sql
SELECT cta_location, COUNT(*) as clicks
FROM events
WHERE event_name LIKE 'click_cta_demo%'
  AND user_qualified = TRUE
GROUP BY cta_location
```

**Results:**

| CTA Location | Clicks | Interpretation |
|--------------|--------|----------------|
| Pricing Page | 558    | ✅ **Best performer** — high-intent page, users ready to convert |
| Header | 335    | ✅ Persistent CTA, available across all pages |
| Homepage | 148    | ⚠️ Lowest — users need more education before clicking |

**Business Insight:**
> Pricing page CTA converts 3.8x better than homepage CTA. Users need to understand value before clicking demo.

**Recommendation:**
- Maintain prominent CTA on pricing page
- Consider adding pricing link earlier in homepage journey
- Test: "See Pricing" CTA vs "Request Demo" on homepage

---

### Chart 3: Error Types Distribution (Table)

**Purpose:** Identify specific form friction points

**Data Source:**
```sql
SELECT error_type, device_category, COUNT(*) as count
FROM events
WHERE event_name LIKE 'error_field%'
GROUP BY error_type, device_category
ORDER BY count DESC
```

**Key Findings:**

**Email Validation Errors** (Week 2-4 spike):
- Most common error type
- Caused by overly strict regex pattern
- **Action:** Simplified validation in Week 5 → errors dropped 60%

**Device-Specific Patterns:**
- Mobile error rate 1.8x higher than desktop
- Suggests mobile form UX needs optimization
- **Recommendation:** Test mobile-specific form layout

**Business Question:**
"What's causing users to abandon the form?"

**Decision Trigger:**
- If error rate > 10% → Review validation rules
- If device-specific pattern → A/B test device-optimized forms

---

## Page 3: Intent & Content Engagement

### Chart 1: High-Intent Content Engagement

**Purpose:** Measure which content types signal buying intent

**Data Source:**
```sql
-- For each content type
SELECT
  content_type,
  COUNT(DISTINCT session_id) as sessions,
  (COUNT(DISTINCT session_id) / total_qualified_sessions * 100) as engagement_rate
FROM events
WHERE user_qualified = TRUE
  AND event_name IN ('view_page_pricing', 'view_content_case_study', 'watch_video_product_tour')
GROUP BY content_type
```

**Results:**

| Content Type | Sessions | Engagement Rate | Target |
|--------------|----------|-----------------|--------|
| Pricing | 4,200 | 42% | ≥40% ✅ |
| Case Study | 3,100 | 31% | ≥30% ✅ |
| Product Tour | 1,800 | 18% | ≥15% ✅ |

**Business Insight:**
> All high-intent content exceeds targets. Pricing page is most popular (42% of qualified sessions view it).

**Related KPIs:**
- Pricing Page View Rate (P0)
- Case Study Engagement Rate (P1)
- High-Intent Event Rate (P1)

---

### Chart 2: Content Combination Impact

**Purpose:** Show how content consumption patterns affect conversion

**Calculation Logic:**
```python
# Categorize each session
if 'pricing' + 'case_study' + 'product_tour' in session_events:
    category = 'Pricing + Case + Tour'
elif 'pricing' + 'case_study' in session_events:
    category = 'Pricing + Case Study'
elif 'pricing' in session_events:
    category = 'Pricing Only'
else:
    category = 'Other'

# Calculate conversion rate per category
conversion_rate = (demos_in_category / sessions_in_category) × 100
```

**Results:**

| Content Combination | Sessions | Conversion Rate | vs Baseline |
|---------------------|----------|-----------------|-------------|
| Pricing + Case + Tour | ~200 | 24% | **4.8x** 🔥 |
| Pricing + Case Study | ~600 | 12% | **2.4x** ⬆️ |
| Pricing Only | ~3,400 | 5% | 1.0x (baseline) |
| Other | ~2,800 | 1% | 0.2x |

**Business Insight:**
> Multi-touch content drives significantly higher conversion. Users who engage with pricing + case study + product tour convert at 24% (vs 5% baseline).

**Business Question:**
"Does content consumption actually influence conversions?"

**Answer:** YES. Strong correlation between content depth and conversion.

**Recommendation:**
- Promote case studies more prominently on pricing page
- Add "Watch Product Tour" CTA after case study views
- Email nurture: Send case study → product tour → pricing sequence

---

### Chart 3: Multi-Page Engagement Trend

**KPI:** Multi-Page Engagement Rate
**Priority:** P1

**Calculation:**
```sql
-- Sessions with 3+ page views
engaged_sessions = COUNT(DISTINCT session_id WHERE events_per_session >= 3)
total_sessions = COUNT(DISTINCT session_id)

engagement_rate = (engaged_sessions / total_sessions) × 100
```

**Target:** ≥50%

**Weekly Trend:**
- Consistent performance around 52-55%
- Exceeds target ✅
- Stable across all weeks (no major dips)

**Business Question:**
"Are visitors engaging deeply with our site?"

**Interpretation:**
- 52% engagement = healthy interest
- Users are exploring multiple pages before deciding
- Not bouncing immediately (good content/UX)

---

### Chart 4: Session Depth Distribution (Histogram)

**Purpose:** Understand distribution of session engagement levels

**Data Source:**
```sql
SELECT session_id, COUNT(event_name) as events_per_session
FROM events
GROUP BY session_id
```

**Insights:**
- **Peak:** 2-4 events per session (most common)
- **Long tail:** Some sessions have 10+ events (highly engaged)
- **Single-event sessions:** Low percentage (indicates good engagement)

**Business Use:**
- Segment users by engagement level for remarketing
- High-engagement sessions → prioritize for sales outreach
- Low-engagement sessions → nurture with educational content

---

## Metric Calculation Summary

### All KPIs Mapped to Events

| KPI | Calculation | Events Used |
|-----|-------------|-------------|
| Qualified Demo Requests | `COUNT(submit_form_demo WHERE qualified=TRUE)` | `submit_form_demo` |
| Qualification Rate | `(Qualified / Total) × 100` | `submit_form_demo` |
| Form Completion Rate | `(Submits / Starts) × 100` | `start_form_demo`, `submit_form_demo` |
| Demo CTA Click Rate | `(Clicks / Page Views) × 100` | `click_cta_demo_*`, `view_page_*` |
| Pricing Page View Rate | `(Pricing Views / Qualified Sessions) × 100` | `view_page_pricing` |
| Qualified Traffic % | `(Qualified Sessions / Total) × 100` | `session_start` (with qualification filter) |
| Case Study Engagement | `(Case Views / Qualified Sessions) × 100` | `view_content_case_study` |
| Multi-Page Engagement | `(3+ Page Sessions / Total) × 100` | All `view_page_*` events |

---

## 🛠️ SQL Implementation Details

For technical reviewers interested in the underlying data transformation logic (e.g., using dbt), we follow this structure:

### 1. Funnel Analysis Logic
The funnel is calculated by aggregating binary flags per session.

**File:** `05_SQL_Analysis/funnel_analysis.sql`

```sql
-- Conceptual dbt model: mrt_funnel
WITH session_flags AS (
    SELECT
        session_id,
        MAX(CASE WHEN event_name = 'view_page_pricing' THEN 1 ELSE 0 END) as has_viewed_pricing,
        MAX(CASE WHEN event_name = 'start_form_demo' THEN 1 ELSE 0 END) as has_started_form,
        MAX(CASE WHEN event_name = 'submit_form_demo' THEN 1 ELSE 0 END) as has_submitted_form
    FROM stg_events
    GROUP BY session_id
)
SELECT
    SUM(has_viewed_pricing) as step_1,
    SUM(has_started_form) as step_2,
    SUM(has_submitted_form) as step_3
FROM session_flags
```

### 2. Cohort Analysis Logic (Retention)
Retention is calculated based on the user's "first seen" week versus their "activity" week.

**File:** `05_SQL_Analysis/cohort_retention.sql`

```sql
-- Conceptual dbt model: mrt_cohort
WITH cohorts AS (
    SELECT user_id, MIN(DATE_TRUNC('week', event_timestamp)) as cohort_week
    FROM stg_events
    GROUP BY user_id
)
SELECT
    c.cohort_week,
    DATE_DIFF('week', c.cohort_week, DATE_TRUNC('week', e.event_timestamp)) as weeks_since_first_seen,
    COUNT(DISTINCT e.user_id) as active_users
FROM stg_events e
JOIN cohorts c ON e.user_id = c.user_id
GROUP BY 1, 2
```

---

## Dashboard Philosophy

**Every chart answers a question:**
- ❌ "Here's data" → No
- ✅ "Here's the answer to your question" → Yes

**Every metric ties to action:**
- ❌ "Interesting number" → No
- ✅ "If this drops, do X" → Yes

**Every visualization tells a story:**
- ❌ Chart collection → No
- ✅ Narrative arc (North Star → Funnel → Friction → Intent) → Yes

---

## For Recruiters: What This Shows

1. **Strategic Thinking**
   - Metrics are not random — each serves a purpose
   - KPIs connect to business goals
   - Measurement framework drives dashboard design

2. **Technical Depth**
   - SQL/Python calculation logic documented
   - Event → KPI mapping is traceable
   - Data quality and accuracy are prioritized

3. **Business Acumen**
   - Annotations explain "why" (friction dip → fix → recovery)
   - Content combination analysis shows marketing sophistication
   - Decision triggers show operational maturity

4. **Communication Skills**
   - Complex metrics explained simply
   - Visual hierarchy guides the eye
   - Documentation enables stakeholder alignment

---

**Document Version:** 1.1
**Last Updated:** December 2024
**Owner:** Analytics Team
**Related Documents:**
- [Measurement Plan](../01_Measurement_Plan/Measurement_Plan.xlsx)
- [Event Taxonomy](../02_Event_Taxonomy/Event_Taxonomy.xlsx)
- [KPI Tree](../01_Measurement_Plan/KPI_Tree.md)

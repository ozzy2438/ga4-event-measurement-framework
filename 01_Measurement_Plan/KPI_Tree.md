# KPI Tree: DataFlow Analytics

## North Star Metric

```
🎯 QUALIFIED DEMO REQUESTS
```

**Definition:** Demo form submissions that meet qualification criteria (business email, Manager+ role, 50-500 employee company, target industry)

**Target:** +25% quarter-over-quarter growth

**Why this metric:** Quality leads drive revenue; unqualified demos waste sales resources

---

## KPI Hierarchy

```
                    🎯 QUALIFIED DEMO REQUESTS
                              │
        ┌─────────────────────┼─────────────────────┬──────────────────────┐
        │                     │                     │                      │
   VOLUME &              CONVERSION            INTENT &               TRAFFIC
   QUALITY                 FUNNEL              ENGAGEMENT              QUALITY
        │                     │                     │                      │
        ▼                     ▼                     ▼                      ▼
```

---

## 1️⃣ Volume & Quality Metrics

**Purpose:** Measure both quantity and quality of demo requests

| KPI | Definition | Target | Priority |
|-----|------------|--------|----------|
| **Total Demo Requests** | All form submissions (qualified + unqualified) | Track trend | P0 |
| **Qualified Demo Requests** | Submissions meeting ICP criteria | +25% QoQ | P0 |
| **Qualification Rate** | % of total requests that are qualified | ≥60% | P0 |

**Why it matters:**
- Total volume shows funnel health
- Qualification rate shows traffic quality
- Balance between volume and quality prevents wasted sales effort

**Calculated as:**
```
Qualification Rate = (Qualified Demo Requests / Total Demo Requests) × 100
```

---

## 2️⃣ Conversion Funnel Metrics

**Purpose:** Identify friction points in the demo request process

| KPI | Definition | Target | Priority |
|-----|------------|--------|----------|
| **Demo CTA Click Rate** | % of page views that result in demo CTA clicks | 8-12% | P0 |
| **Demo Form Start Rate** | % of CTA clicks that lead to form start | 70% | P0 |
| **Demo Form Completion Rate** | % of form starts that complete submission | ≥65% | P0 |
| **Form Abandonment Rate** | % of form starts that don't complete | ≤35% | P1 |
| **Field Error Rate** | % of form submissions with validation errors | ≤10% | P2 |

**Why it matters:**
- Pinpoints where users drop off
- Identifies usability issues (high error rate = form problems)
- Optimization opportunities with clear ROI

**Calculated as:**
```
Demo CTA Click Rate = (CTA Clicks / Page Views) × 100
Form Start Rate = (Form Starts / CTA Clicks) × 100
Form Completion Rate = (Form Submissions / Form Starts) × 100
Form Abandonment Rate = 100 - Form Completion Rate
```

**Funnel visualization:**
```
100 Page Views
    ↓ (8-12% click)
10 CTA Clicks
    ↓ (70% start)
7 Form Starts
    ↓ (65% complete)
4.5 Form Submissions
```

---

## 3️⃣ Intent & Engagement Metrics

**Purpose:** Measure buying signals and content effectiveness

| KPI | Definition | Target | Priority |
|-----|------------|--------|----------|
| **Case Study Engagement Rate** | % of qualified sessions viewing case studies | ≥30% | P1 |
| **Pricing Page View Rate** | % of qualified sessions viewing pricing | ≥40% | P0 |
| **High-Intent Event Rate** | % of sessions with product tour/webinar interaction | ≥15% | P1 |
| **Multi-Page Engagement Rate** | % of sessions viewing 3+ pages | ≥50% | P1 |
| **Average Engagement Time** | Avg time for engaged sessions (qualified traffic) | ≥90 sec | P2 |

**Why it matters:**
- Identifies which content drives conversions
- Signals buying intent before form submission
- Helps optimize content strategy and user journey

**Calculated as:**
```
Case Study Engagement Rate = (Sessions with case study view / Qualified sessions) × 100
Pricing Page View Rate = (Sessions with pricing view / Qualified sessions) × 100
```

**Intent signals ranked by strength:**
1. 🔥 **Strongest:** Pricing page + case study in same session
2. 🔥 **Strong:** Product tour view + multiple page engagement
3. 🟡 **Moderate:** Case study OR pricing page alone
4. 🟢 **Weak:** Blog/content only, single page

---

## 4️⃣ Traffic Quality Metrics

**Purpose:** Ensure we're attracting the right audience

| KPI | Definition | Target | Priority |
|-----|------------|--------|----------|
| **Qualified Traffic %** | % of total traffic matching ICP criteria | ≥40% | P0 |
| **Return Visitor Rate (Qualified)** | % of qualified traffic that returns within 30 days | ≥25% | P1 |
| **Channel Mix (Qualified)** | Distribution of qualified traffic by channel | Track | P1 |
| **Organic Search Share (Qualified)** | % of qualified traffic from organic search | ≥35% | P2 |

**Why it matters:**
- Low qualified traffic % = wrong audience targeting
- High return rate = strong brand awareness and consideration
- Channel mix shows which marketing efforts attract ICP

**Calculated as:**
```
Qualified Traffic % = (Qualified sessions / Total sessions) × 100
Return Visitor Rate = (Returning qualified visitors / Total qualified visitors) × 100
```

**Expected channel distribution (qualified traffic):**
- Organic Search: 35-45%
- Paid Search: 20-30%
- Direct: 15-20%
- Referral: 10-15%
- Social: 5-10%

---

## KPI Priority Framework

### P0 (Critical) — Track weekly, report to leadership
- Qualified Demo Requests
- Qualification Rate
- Form Completion Rate
- Demo CTA Click Rate
- Pricing Page View Rate
- Qualified Traffic %

### P1 (Important) — Track weekly, review bi-weekly
- Form Abandonment Rate
- Case Study Engagement Rate
- High-Intent Event Rate
- Return Visitor Rate
- Multi-Page Engagement Rate

### P2 (Supportive) — Track monthly, deep-dive as needed
- Field Error Rate
- Average Engagement Time
- Organic Search Share
- Specific channel performance

---

## How KPIs Connect to Events

Each KPI is calculated using specific GA4 events:

| KPI | Required Events | Calculation Logic |
|-----|-----------------|-------------------|
| Qualified Demo Requests | `submit_form_demo` + qualification parameters | COUNT WHERE qualified=TRUE |
| Demo CTA Click Rate | `view_page_*`, `click_cta_demo_*` | (CTA clicks / page views) × 100 |
| Form Completion Rate | `start_form_demo`, `submit_form_demo` | (submits / starts) × 100 |
| Case Study Engagement Rate | `view_content_case_study`, qualified sessions | (case study views / qualified sessions) × 100 |
| Qualified Traffic % | Session data + qualification parameters | (qualified sessions / total) × 100 |

*Full event definitions and parameters are documented in the Event Taxonomy.*

---

## Dashboard Visualization Structure

### Executive Dashboard (Leadership View)
- North Star: Qualified Demo Requests (trend line)
- Qualification Rate (gauge)
- Form Completion Rate (gauge)
- Top 3 Intent Signals (bar chart)

### Marketing Dashboard (Tactical View)
- Full funnel visualization (sankey or funnel chart)
- Channel performance (qualified vs total traffic)
- Content engagement (case study, pricing, resources)
- Week-over-week trends

### Diagnostic Dashboard (Analytics Deep-Dive)
- Form field analysis (error rates, abandonment by field)
- Session flow analysis (path to conversion)
- Cohort analysis (return visitor behavior)
- Attribution modeling (multi-touch)

---

**Document Version:** 1.0
**Last Updated:** December 2024
**Next Review:** Quarterly KPI target adjustment based on performance trends

import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.express as px
from datetime import datetime

print("📊 Creating Interactive Dashboard...")
print("=" * 80)

# Load data
df = pd.read_csv('synthetic_event_data.csv')
df['event_timestamp'] = pd.to_datetime(df['event_timestamp'])
df['week'] = df['event_timestamp'].dt.isocalendar().week - df['event_timestamp'].min().isocalendar().week + 1

print(f"✅ Loaded {len(df):,} events")

# ==============================================================================
# PAGE 1: EXECUTIVE OVERVIEW
# ==============================================================================

print("\n📈 Building Page 1: Executive Overview...")

fig1 = make_subplots(
    rows=3, cols=2,
    subplot_titles=(
        'Qualified Demo Requests (North Star)',
        'Qualification Rate',
        'Form Completion Rate',
        'Qualified Traffic %',
        'Weekly Trend: Qualified Demos',
        ''
    ),
    specs=[
        [{"type": "indicator"}, {"type": "indicator"}],
        [{"type": "indicator"}, {"type": "indicator"}],
        [{"type": "scatter", "colspan": 2}, None]
    ],
    row_heights=[0.23, 0.23, 0.54],
    vertical_spacing=0.20,
    horizontal_spacing=0.20
)

# Calculate metrics
qualified_demos_total = len(df[(df['event_name'] == 'submit_form_demo') & (df['user_qualified'] == True)])
total_demos = len(df[df['event_name'] == 'submit_form_demo'])
qualification_rate = (qualified_demos_total / total_demos * 100) if total_demos > 0 else 0

form_starts = len(df[df['event_name'] == 'start_form_demo'])
form_submits = len(df[df['event_name'] == 'submit_form_demo'])
form_completion_rate = (form_submits / form_starts * 100) if form_starts > 0 else 0

qualified_sessions = df[df['user_qualified'] == True]['session_id'].nunique()
total_sessions = df['session_id'].nunique()
qualified_traffic_pct = (qualified_sessions / total_sessions * 100) if total_sessions > 0 else 0

# Target: 273 qualified demos over 8 weeks (from Measurement Plan)
target_qualified_demos = 273
progress_to_target = (qualified_demos_total / target_qualified_demos * 100)

# Metric 1: Qualified Demo Requests
fig1.add_trace(go.Indicator(
    mode="number+delta+gauge",
    value=qualified_demos_total,
    delta={'reference': target_qualified_demos, 'relative': False, 'suffix': ' to target'},
    gauge={
        'axis': {'range': [0, target_qualified_demos * 1.2]},
        'bar': {'color': "darkblue"},
        'steps': [
            {'range': [0, target_qualified_demos * 0.8], 'color': "lightgray"},
            {'range': [target_qualified_demos * 0.8, target_qualified_demos], 'color': "lightgreen"}
        ],
        'threshold': {'line': {'color': "red", 'width': 4}, 'thickness': 0.75, 'value': target_qualified_demos}
    },
    title={'text': f"Qualified Demos<br><sub>Target: {target_qualified_demos} ({progress_to_target:.1f}% achieved)</sub>"},
    domain={'row': 0, 'column': 0}
), row=1, col=1)

# Metric 2: Qualification Rate
qual_rate_color = "green" if qualification_rate >= 60 else ("yellow" if qualification_rate >= 50 else "red")
fig1.add_trace(go.Indicator(
    mode="gauge+number",
    value=qualification_rate,
    gauge={
        'axis': {'range': [0, 100]},
        'bar': {'color': qual_rate_color},
        'steps': [
            {'range': [0, 50], 'color': "lightcoral"},
            {'range': [50, 60], 'color': "lightyellow"},
            {'range': [60, 100], 'color': "lightgreen"}
        ],
        'threshold': {'line': {'color': "darkgreen", 'width': 4}, 'thickness': 0.75, 'value': 60}
    },
    title={'text': "Qualification Rate<br><sub>Target: ≥60%</sub>"},
    number={'suffix': "%"},
    domain={'row': 0, 'column': 1}
), row=1, col=2)

# Metric 3: Form Completion Rate
form_rate_color = "green" if form_completion_rate >= 65 else ("yellow" if form_completion_rate >= 55 else "red")
fig1.add_trace(go.Indicator(
    mode="gauge+number",
    value=form_completion_rate,
    gauge={
        'axis': {'range': [0, 100]},
        'bar': {'color': form_rate_color},
        'steps': [
            {'range': [0, 55], 'color': "lightcoral"},
            {'range': [55, 65], 'color': "lightyellow"},
            {'range': [65, 100], 'color': "lightgreen"}
        ],
        'threshold': {'line': {'color': "darkgreen", 'width': 4}, 'thickness': 0.75, 'value': 65}
    },
    title={'text': "Form Completion Rate<br><sub>Target: ≥65%</sub>"},
    number={'suffix': "%"},
    domain={'row': 1, 'column': 0}
), row=2, col=1)

# Metric 4: Qualified Traffic %
traffic_color = "green" if qualified_traffic_pct >= 40 else ("yellow" if qualified_traffic_pct >= 30 else "red")
fig1.add_trace(go.Indicator(
    mode="gauge+number",
    value=qualified_traffic_pct,
    gauge={
        'axis': {'range': [0, 100]},
        'bar': {'color': traffic_color},
        'steps': [
            {'range': [0, 30], 'color': "lightcoral"},
            {'range': [30, 40], 'color': "lightyellow"},
            {'range': [40, 100], 'color': "lightgreen"}
        ],
        'threshold': {'line': {'color': "darkgreen", 'width': 4}, 'thickness': 0.75, 'value': 40}
    },
    title={'text': "Qualified Traffic %<br><sub>Target: ≥40%</sub>"},
    number={'suffix': "%"},
    domain={'row': 1, 'column': 1}
), row=2, col=2)

# Metric 5: Weekly Trend
weekly_demos = df[(df['event_name'] == 'submit_form_demo') & (df['user_qualified'] == True)].groupby('week').size().reset_index(name='demos')

# Add annotations for friction period and fix
annotations_data = [
    {'week': 2, 'text': 'Friction starts:<br>Form validation errors ⚠️', 'y_offset': 5},
    {'week': 5, 'text': 'Fix deployed:<br>Email validation simplified ✅', 'y_offset': 5}
]

fig1.add_trace(go.Scatter(
    x=weekly_demos['week'],
    y=weekly_demos['demos'],
    mode='lines+markers+text',
    name='Qualified Demos',
    line=dict(color='royalblue', width=3),
    marker=dict(size=10),
    text=weekly_demos['demos'],
    textposition='top center',
    textfont=dict(size=10, color='darkblue'),
    hovertemplate='<b>Week %{x}</b><br>Demos: %{y}<extra></extra>'
), row=3, col=1)

# Add target line using add_shape instead
fig1.add_shape(
    type="line",
    x0=0.5, x1=8.5,
    y0=target_qualified_demos/8, y1=target_qualified_demos/8,
    line=dict(color="red", width=2, dash="dash"),
    row=3, col=1
)

fig1.update_xaxes(title_text="Week", row=3, col=1)
fig1.update_yaxes(title_text="Qualified Demos", row=3, col=1)

fig1.update_layout(
    title_text="<b>Executive Overview Dashboard</b><br><sub>DataFlow Analytics - Qualified Demo Requests Performance</sub>",
    title_font_size=20,
    title_y=0.97,
    height=1100,
    showlegend=False,
    template="plotly_white",
    margin=dict(t=150, b=60, l=60, r=60)
)

# Update subplot title annotations to make them more readable
for annotation in fig1['layout']['annotations'][:4]:  # First 4 are subplot titles
    annotation['font'] = dict(size=14, color='#1f77b4')  # Larger, blue color for better contrast

# Add annotations for friction/fix periods
for anno in annotations_data:
    fig1.add_annotation(
        x=anno['week'],
        y=weekly_demos[weekly_demos['week'] == anno['week']]['demos'].values[0] + anno['y_offset'],
        text=anno['text'],
        showarrow=True,
        arrowhead=2,
        arrowsize=1,
        arrowwidth=2,
        arrowcolor="orange" if 'Friction' in anno['text'] else "green",
        ax=0,
        ay=-40,
        bgcolor="lightyellow" if 'Friction' in anno['text'] else "lightgreen",
        bordercolor="orange" if 'Friction' in anno['text'] else "green",
        borderwidth=2,
        row=3, col=1
    )

fig1.write_html('dashboard_page1_executive.html')
print("   ✅ Page 1 saved: dashboard_page1_executive.html")

# ==============================================================================
# PAGE 2: FUNNEL & FRICTION ANALYSIS
# ==============================================================================

print("\n🔍 Building Page 2: Funnel & Friction Analysis...")

fig2 = make_subplots(
    rows=2, cols=2,
    subplot_titles=(
        'Conversion Funnel (Qualified Traffic)',
        'CTA Performance by Location',
        'Form Abandonment by Device',
        'Error Types Distribution'
    ),
    specs=[
        [{"type": "funnel", "rowspan": 2}, {"type": "bar"}],
        [None, {"type": "table"}]
    ],
    row_heights=[0.5, 0.5],
    vertical_spacing=0.15,
    horizontal_spacing=0.15
)

# Funnel data (qualified traffic only)
qualified_df = df[df['user_qualified'] == True]

funnel_data = {
    'Stage': [
        'Qualified Sessions',
        'CTA Clicks',
        'Form Starts',
        'Form Submissions',
        'Qualified Demos'
    ],
    'Count': [
        qualified_sessions,
        len(qualified_df[qualified_df['event_name'].str.contains('click_cta_demo', na=False)]),
        len(qualified_df[qualified_df['event_name'] == 'start_form_demo']),
        len(qualified_df[qualified_df['event_name'] == 'submit_form_demo']),
        len(qualified_df[qualified_df['event_name'] == 'submit_form_demo'])  # All submits are qualified
    ]
}

fig2.add_trace(go.Funnel(
    y=funnel_data['Stage'],
    x=funnel_data['Count'],
    textinfo="value+percent initial+percent previous",
    marker=dict(color=['lightblue', 'lightgreen', 'lightyellow', 'orange', 'darkblue']),
    connector=dict(line=dict(color="royalblue", width=3))
), row=1, col=1)

# CTA Performance
cta_events = qualified_df[qualified_df['event_name'].str.contains('click_cta_demo', na=False)]
cta_performance = cta_events.groupby('cta_location').size().reset_index(name='clicks')
cta_performance = cta_performance.sort_values('clicks', ascending=True)

fig2.add_trace(go.Bar(
    y=cta_performance['cta_location'],
    x=cta_performance['clicks'],
    orientation='h',
    marker=dict(color='royalblue'),
    text=cta_performance['clicks'],
    textposition='outside',
    hovertemplate='<b>%{y}</b><br>Clicks: %{x}<extra></extra>'
), row=1, col=2)

fig2.update_xaxes(title_text="Clicks", row=1, col=2)
fig2.update_yaxes(title_text="CTA Location", row=1, col=2)

# Error analysis table
error_events = df[df['event_name'].str.contains('error_field', na=False)]
error_summary = error_events.groupby(['error_type', 'device_category']).size().reset_index(name='count')
error_summary = error_summary.sort_values('count', ascending=False).head(10)

fig2.add_trace(go.Table(
    header=dict(
        values=['<b>Error Type</b>', '<b>Device</b>', '<b>Count</b>'],
        fill_color='lightblue',
        align='left',
        font=dict(size=12, color='black')
    ),
    cells=dict(
        values=[error_summary['error_type'], error_summary['device_category'], error_summary['count']],
        fill_color='white',
        align='left',
        font=dict(size=11)
    )
), row=2, col=2)

fig2.update_layout(
    title_text="<b>Funnel & Friction Analysis</b><br><sub>Conversion Path and Drop-off Points</sub>",
    title_font_size=20,
    height=800,
    showlegend=False,
    template="plotly_white"
)

fig2.write_html('dashboard_page2_funnel.html')
print("   ✅ Page 2 saved: dashboard_page2_funnel.html")

# ==============================================================================
# PAGE 3: INTENT & CONTENT ENGAGEMENT
# ==============================================================================

print("\n📚 Building Page 3: Intent & Content Engagement...")

fig3 = make_subplots(
    rows=2, cols=2,
    subplot_titles=(
        'High-Intent Content Engagement',
        'Content Combination Impact',
        'Multi-Page Engagement by Week',
        'Session Depth Distribution'
    ),
    specs=[
        [{"type": "bar"}, {"type": "bar"}],
        [{"type": "scatter"}, {"type": "histogram"}]
    ],
    row_heights=[0.5, 0.5],
    vertical_spacing=0.15,
    horizontal_spacing=0.15
)

# High-intent content engagement
intent_events = ['view_page_pricing', 'view_content_case_study', 'watch_video_product_tour']
content_engagement = {}

for event in intent_events:
    sessions_with_event = qualified_df[qualified_df['event_name'] == event]['session_id'].nunique()
    engagement_rate = (sessions_with_event / qualified_sessions * 100) if qualified_sessions > 0 else 0
    content_engagement[event.replace('view_page_', '').replace('view_content_', '').replace('watch_video_', '').replace('_', ' ').title()] = {
        'sessions': sessions_with_event,
        'rate': engagement_rate
    }

content_df = pd.DataFrame(content_engagement).T.reset_index()
content_df.columns = ['Content Type', 'Sessions', 'Engagement Rate']

fig3.add_trace(go.Bar(
    x=content_df['Content Type'],
    y=content_df['Engagement Rate'],
    marker=dict(color=['royalblue', 'green', 'orange']),
    text=[f"{val:.1f}%" for val in content_df['Engagement Rate']],
    textposition='outside',
    hovertemplate='<b>%{x}</b><br>Engagement: %{y:.1f}%<extra></extra>'
), row=1, col=1)

fig3.update_xaxes(title_text="Content Type", row=1, col=1)
fig3.update_yaxes(title_text="Engagement Rate (%)", row=1, col=1)

# Content combination impact (simplified)
session_content = qualified_df.groupby('session_id')['event_name'].apply(list).reset_index()

def categorize_session(events):
    has_pricing = any('pricing' in str(e) for e in events)
    has_case = any('case' in str(e) for e in events)
    has_tour = any('tour' in str(e) for e in events)

    if has_pricing and has_case and has_tour:
        return 'Pricing + Case + Tour'
    elif has_pricing and has_case:
        return 'Pricing + Case Study'
    elif has_pricing:
        return 'Pricing Only'
    else:
        return 'Other'

session_content['category'] = session_content['event_name'].apply(categorize_session)

# Calculate conversion by category
combo_impact = []
for cat in ['Pricing Only', 'Pricing + Case Study', 'Pricing + Case + Tour', 'Other']:
    sessions_in_cat = session_content[session_content['category'] == cat]['session_id'].tolist()
    conversions = len(qualified_df[(qualified_df['event_name'] == 'submit_form_demo') &
                                   (qualified_df['session_id'].isin(sessions_in_cat))])
    total = len(sessions_in_cat)
    rate = (conversions / total * 100) if total > 0 else 0
    combo_impact.append({'Category': cat, 'Sessions': total, 'Conversion Rate': rate})

combo_df = pd.DataFrame(combo_impact)
combo_df = combo_df[combo_df['Sessions'] > 0].sort_values('Conversion Rate', ascending=True)

fig3.add_trace(go.Bar(
    y=combo_df['Category'],
    x=combo_df['Conversion Rate'],
    orientation='h',
    marker=dict(color='green'),
    text=[f"{val:.1f}%" for val in combo_df['Conversion Rate']],
    textposition='outside',
    hovertemplate='<b>%{y}</b><br>Conv Rate: %{x:.1f}%<extra></extra>'
), row=1, col=2)

fig3.update_xaxes(title_text="Conversion Rate (%)", row=1, col=2)
fig3.update_yaxes(title_text="Content Combination", row=1, col=2)

# Multi-page engagement trend
session_depth = df.groupby('session_id')['event_name'].count().reset_index(name='events_per_session')
df_with_depth = df.merge(session_depth, on='session_id')
weekly_engagement = df_with_depth[df_with_depth['events_per_session'] >= 3].groupby('week')['session_id'].nunique().reset_index(name='engaged_sessions')
weekly_total = df_with_depth.groupby('week')['session_id'].nunique().reset_index(name='total_sessions')
weekly_stats = weekly_engagement.merge(weekly_total, on='week')
weekly_stats['engagement_rate'] = (weekly_stats['engaged_sessions'] / weekly_stats['total_sessions'] * 100)

fig3.add_trace(go.Scatter(
    x=weekly_stats['week'],
    y=weekly_stats['engagement_rate'],
    mode='lines+markers',
    marker=dict(size=10, color='purple'),
    line=dict(width=3, color='purple'),
    text=[f"{val:.1f}%" for val in weekly_stats['engagement_rate']],
    textposition='top center',
    hovertemplate='<b>Week %{x}</b><br>Engagement: %{y:.1f}%<extra></extra>'
), row=2, col=1)

# Add target line for engagement
fig3.add_shape(
    type="line",
    x0=0.5, x1=8.5,
    y0=50, y1=50,
    line=dict(color="red", width=2, dash="dash"),
    row=2, col=1
)

fig3.update_xaxes(title_text="Week", row=2, col=1)
fig3.update_yaxes(title_text="Multi-Page Engagement %", row=2, col=1)

# Session depth histogram
fig3.add_trace(go.Histogram(
    x=session_depth['events_per_session'],
    nbinsx=15,
    marker=dict(color='teal'),
    hovertemplate='Events: %{x}<br>Sessions: %{y}<extra></extra>'
), row=2, col=2)

fig3.update_xaxes(title_text="Events per Session", row=2, col=2)
fig3.update_yaxes(title_text="Number of Sessions", row=2, col=2)

fig3.update_layout(
    title_text="<b>Intent & Content Engagement Analysis</b><br><sub>Content Performance and User Engagement Patterns</sub>",
    title_font_size=20,
    height=900,
    showlegend=False,
    template="plotly_white"
)

fig3.write_html('dashboard_page3_intent.html')
print("   ✅ Page 3 saved: dashboard_page3_intent.html")

print("\n" + "=" * 80)
print("✅ All 3 dashboard pages created successfully!")
print("\n📁 Files created:")
print("   - dashboard_page1_executive.html")
print("   - dashboard_page2_funnel.html")
print("   - dashboard_page3_intent.html")
print("\n💡 Open these HTML files in your browser to view interactive dashboards.")
print("=" * 80)

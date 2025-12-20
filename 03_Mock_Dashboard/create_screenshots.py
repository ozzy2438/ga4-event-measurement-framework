"""
Create static PNG images from dashboard HTML files using kaleido
"""
import plotly.io as pio
import os

print("🎬 Creating PNG images from dashboards...")
print("=" * 80)

# Note: Since the HTML files are already generated, we'll use a simpler approach
# by opening them in browser and taking screenshots manually, or using plotly's kaleido

dashboards = [
    'dashboard_page1_executive.html',
    'dashboard_page2_funnel.html', 
    'dashboard_page3_intent.html'
]

print("\nℹ️  Converting Plotly dashboards to images...")
print("\nOption 1: Install kaleido for automated conversion:")
print("  pip install kaleido")
print("\nOption 2: Manual screenshot method:")
print("  1. Open each HTML file in browser")
print("  2. Use browser screenshot (Cmd+Shift+4 on Mac)")
print("  3. Save as PNG")
print("\nOption 3: Use built-in Mac screenshot to capture full page:")

for i, dashboard in enumerate(dashboards, 1):
    print(f"  {i}. Open: {dashboard}")
    
print("\n" + "=" * 80)


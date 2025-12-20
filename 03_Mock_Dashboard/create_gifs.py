"""
Create GIF animations from dashboard HTML files using Playwright
"""
import asyncio
from playwright.async_api import async_playwright
from PIL import Image
import os

async def create_gif_from_html(html_file, output_gif, page_name):
    """Convert HTML dashboard to GIF"""
    print(f"\n📸 Processing: {page_name}...")
    
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={'width': 1600, 'height': 1200})
        
        # Load HTML file
        file_path = f"file://{os.path.abspath(html_file)}"
        await page.goto(file_path)
        
        # Wait for page to fully render
        await asyncio.sleep(3)
        
        # Take screenshot
        screenshot_path = f"temp_{html_file.replace('.html', '.png')}"
        await page.screenshot(path=screenshot_path, full_page=True)
        
        # Convert PNG to GIF
        img = Image.open(screenshot_path)
        img.save(output_gif, 'GIF', optimize=True)
        
        # Clean up
        os.remove(screenshot_path)
        await browser.close()
        
    print(f"   ✅ Created: {output_gif}")

async def main():
    print("🎬 Creating GIF animations from dashboards...")
    print("=" * 80)
    
    dashboards = [
        {
            'file': 'dashboard_page1_executive.html',
            'output': 'dashboard_page1_executive.gif',
            'name': 'Executive Overview'
        },
        {
            'file': 'dashboard_page2_funnel.html',
            'output': 'dashboard_page2_funnel.gif',
            'name': 'Funnel & Friction Analysis'
        },
        {
            'file': 'dashboard_page3_intent.html',
            'output': 'dashboard_page3_intent.gif',
            'name': 'Intent & Content Engagement'
        }
    ]
    
    for dashboard in dashboards:
        await create_gif_from_html(
            dashboard['file'],
            dashboard['output'],
            dashboard['name']
        )
    
    print("\n" + "=" * 80)
    print("✅ All GIF files created successfully!")
    print("\n📁 Files created:")
    for dashboard in dashboards:
        size = os.path.getsize(dashboard['output']) / (1024 * 1024)
        print(f"   - {dashboard['output']} ({size:.2f} MB)")
    print("=" * 80)

if __name__ == "__main__":
    asyncio.run(main())

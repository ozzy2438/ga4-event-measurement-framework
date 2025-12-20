"""
Create animated GIF by combining all 3 dashboard screenshots into a slideshow
"""
import asyncio
from playwright.async_api import async_playwright
from PIL import Image
import os

async def capture_dashboard_screenshot(html_file, output_png):
    """Capture a single dashboard as PNG"""
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={'width': 1400, 'height': 900})
        
        file_path = f"file://{os.path.abspath(html_file)}"
        await page.goto(file_path)
        await asyncio.sleep(3)
        
        await page.screenshot(path=output_png, full_page=False)
        await browser.close()

async def main():
    print("🎬 Creating animated GIF slideshow from all 3 dashboards...")
    print("=" * 80)
    
    dashboards = [
        ('dashboard_page1_executive.html', 'temp_page1.png', 'Executive Overview'),
        ('dashboard_page2_funnel.html', 'temp_page2.png', 'Funnel & Friction'),
        ('dashboard_page3_intent.html', 'temp_page3.png', 'Intent & Engagement')
    ]
    
    temp_files = []
    
    # Capture each dashboard
    for html_file, png_file, name in dashboards:
        print(f"📸 Capturing: {name}...")
        await capture_dashboard_screenshot(html_file, png_file)
        temp_files.append(png_file)
        print(f"   ✅ Captured: {png_file}")
    
    # Create animated GIF from all screenshots
    print("\n🎞️  Creating animated slideshow GIF...")
    
    images = [Image.open(f) for f in temp_files]
    
    # Save as animated GIF (each frame shows for 3 seconds)
    output_file = 'dashboard_slideshow.gif'
    images[0].save(
        output_file,
        save_all=True,
        append_images=images[1:],
        duration=3000,  # 3 seconds per frame
        loop=0,  # Loop forever
        optimize=False
    )
    
    # Clean up temp files
    for temp_file in temp_files:
        os.remove(temp_file)
    
    file_size = os.path.getsize(output_file) / (1024 * 1024)
    
    print("\n" + "=" * 80)
    print("✅ Animated GIF slideshow created successfully!")
    print(f"\n📁 File created: {output_file} ({file_size:.2f} MB)")
    print(f"   - 3 frames (one per dashboard)")
    print(f"   - 3 seconds per frame")
    print(f"   - Loops continuously")
    print("=" * 80)

if __name__ == "__main__":
    asyncio.run(main())


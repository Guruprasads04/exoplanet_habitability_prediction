import asyncio
from pathlib import Path
from playwright.async_api import async_playwright
import subprocess

async def ipynb_to_pdf(notebook_path, output_pdf_path):
    """
    Convert Jupyter notebook (.ipynb) directly to PDF
    """
    notebook_path = Path(notebook_path).resolve()
    output_pdf_path = Path(output_pdf_path).resolve()
    
    # Step 1: Convert .ipynb to HTML using nbconvert
    html_file = output_pdf_path.parent / f"{output_pdf_path.stem}.html"
    subprocess.run([
        "jupyter", "nbconvert", "--to", "html",
        str(notebook_path),
        "--output-dir", str(output_pdf_path.parent)
    ], check=True)
    
    # Step 2: Convert HTML to PDF using Playwright
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto(f"file:///{html_file}")
        await page.pdf(path=str(output_pdf_path), format="A4", margin={"top": "10mm", "bottom": "10mm"})
        await browser.close()
    
    # Clean up HTML file (optional)
    html_file.unlink()
    
    print(f"✅ PDF created: {output_pdf_path}")

# Usage
if __name__ == "__main__":
    asyncio.run(ipynb_to_pdf(
        r"c:\Users\Guruprasad\Desktop\exoplanet\notebook\Module 3&4.ipynb",
        r"c:\Users\Guruprasad\Desktop\exoplanet\document\Module 3&4.pdf"
    ))
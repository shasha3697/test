import re
from playwright.sync_api import Playwright, sync_playwright, expect
from bs4 import BeautifulSoup

def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(channel="chrome", headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://torob.com/")
    page.get_by_test_id("search-query").click()
    page.get_by_test_id("search-query").type("لپتاپ ایسوس", delay=60)
    page.get_by_test_id("search-query").press("Enter")
    for i in range(5):
        page.evaluate("window.scrollBy(0, 600)")
        page.wait_for_timeout(2000)
    
    html = page.content()
    soup = BeautifulSoup(html, "html.parser")

    for product in soup.find_all("a", href=re.compile("/p/")):
        text = product.get_text("\n", strip=True)

        if text:
            print(text)
            print("-" * 50)
    
    # ---------------------
    page.pause()

with sync_playwright() as playwright:
    run(playwright)
# from playwright.sync_api import sync_playwright
# from bs4 import BeautifulSoup

# def fetch_html(url):
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=True)
#         page = browser.new_page()
#         page.goto(url)
#         page.wait_for_selector('#inline-twister-expander-content-size_name', timeout=30000)
#         html = page.content()
#         browser.close()
#     return BeautifulSoup(html, "html.parser")
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup

def fetch_html(url):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, timeout=60000)  # wait max 60s
        # wait for main container OR product title (safety fallback)
        page.wait_for_selector('#inline-twister-expander-content-size_name', timeout=30000)
        page.wait_for_selector('#productTitle', timeout=10000)

        # optional: wait a bit more to allow all variant images to load
        page.wait_for_timeout(2000)

        html = page.content()
        browser.close()

    return BeautifulSoup(html, "html.parser")

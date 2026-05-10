# from core.fetcher import fetch_html
# from core.parser import get_soup
# from core.validator import validate
# from extractors.variants import extract_variants
# import json

# from extractors.title import extract_title
# from extractors.price import extract_price
# from extractors.images import extract_images
# from extractors.description import extract_description

# from models.product import build_product
# from utils.asin import extract_asin
# from utils.cache import save_html
# import sys
# sys.stdout.reconfigure(encoding="utf-8")
# def scrape_product(url):
#     asin = extract_asin(url)

#     try:
#         html = fetch_html(url)
#     except Exception as e:
#         print("Fetch failed:", e)
#         return None

#     # save_html(asin, html)
#     # soup = get_soup(html)
#     soup = fetch_html(url)
#     save_html(asin, str(soup))
#     # raw always exists
#     raw = {
#         "title": None,
#         "price": None,
#         "images": [],
#         "bullets": [],
#         "description": None,
#         "details": {},
#         "variants": [],   # <-- add empty list for variants
#     }

#     # extract fields
#     try:
#         raw["title"] = extract_title(soup)
#         raw["price"] = extract_price(soup)
#         raw["images"] = extract_images(soup)
#         raw["description"] = extract_description(soup)
#     except Exception as e:
#         print("Extractor error:", e)

#     # --- ADD VARIANTS ---
# # --- ADD VARIANTS ---
#     try:
#         variants = extract_variants(soup) or []

#         # Fallback: if no variants found, add single default variant
#         if not variants:
#             variants = [{
#                 "asin": raw["details"].get("ASIN", asin),
#                 "title": "Default",
#                 "price": raw["price"]
#             }]

#         raw["variants"] = variants

#     except Exception as e:
#         print("Variant extraction failed:", e)
#         # fallback to default
#         raw["variants"] = [{
#             "asin": raw["details"].get("ASIN", asin),
#             "title": "Default",
#             "price": raw["price"]
#         }]

#     # validate
#     if validate(raw):
#         return build_product(raw)

#     return None

# if __name__ == "__main__":
#     url = "https://www.amazon.ca/Amazon-Basics-Multipurpose-Printer-27-9cm/dp/B01FV0F8H8/ref=mp_s_a_1_2_maf_1?crid=1HFYJUK4DEOAQ&dib=eyJ2IjoiMSJ9.BGp6pdQoiuBqqYAtiCHQxEg39CUtuMOdNThJnrrmqbDQAI-WKVqmO_0Z6zJaBMjIewF8pdROMd9c_0PLwOt1dslaPQTF_uyqcjljICgmFweip8j_-tX05rk6GP1x5WmVs7GPBjGBsAUe-AENPUhTSBphidk76Reayyve0Awvff_eitGnT0k8eVMJgm45PWtBMTNXqx1yGWEp49Rj-gZhpA.hzN_tJ6bQACCkFHCV5mS5ku1-B_6ufXprfySAFNci2Y&dib_tag=se&keywords=a4&qid=1765054896&sprefix=a4+%2Caps%2C790&sr=8-2"
#     product = scrape_product(url)
#     if product:
#         with open("product.json", "w", encoding="utf-8") as f:
#             json.dump(product, f, indent=2, ensure_ascii=False)

#         print("✅ JSON saved as product.json")
#     else:
#         print("❌ Product scraping failed")
from core.fetcher import fetch_html
from core.parser import get_soup
from core.validator import validate
from extractors.variants import extract_variants
import json

from extractors.title import extract_title
from extractors.price import extract_price
from extractors.images import extract_images
from extractors.description import extract_description

from models.product import build_product
from utils.asin import extract_asin
from utils.cache import save_html
import sys
sys.stdout.reconfigure(encoding="utf-8")

def scrape_product(url):
    asin = extract_asin(url)

    try:
        soup = fetch_html(url)  # fetch page (Playwright/requests)
    except Exception as e:
        print("Fetch failed:", e)
        return None

    save_html(asin, str(soup))  # save raw HTML

    raw = {
        "title": None,
        "price": None,
        "images": [],
        "description": None,
        "details": {},
        "variants": [],  # always present
    }

    # Extract main fields
    try:
        raw["title"] = extract_title(soup)
        raw["price"] = extract_price(soup)
        raw["images"] = extract_images(soup)
        raw["description"] = extract_description(soup)
    except Exception as e:
        print("Extractor error:", e)

    # Extract variants
    try:
        variants = extract_variants(soup) or []
        raw["variants"] = variants  # empty list if none
    except Exception as e:
        print("Variant extraction failed:", e)
        raw["variants"] = []  # fallback to empty list

    # Validate and build product
    if validate(raw):
        return build_product(raw)

    return None

if __name__ == "__main__":
    url = "https://www.amazon.ca/Amazon-Basics-Multipurpose-Printer-27-9cm/dp/B01FV0F8H8"
    product = scrape_product(url)
    if product:
        with open("product.json", "w", encoding="utf-8") as f:
            json.dump(product, f, indent=2, ensure_ascii=False)
        print("✅ JSON saved as product.json")
    else:
        print("❌ Product scraping failed")

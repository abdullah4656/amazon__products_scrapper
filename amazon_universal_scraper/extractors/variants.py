# import json
# import re

# def extract_variants(soup):
#     variants = []

#     scripts = soup.find_all("#inline-twister-expander-content-size_name  #tp-inline-twister-dim-values-container ul li .swatch-title-text-container ")
#     v_price=spup.find("#inline-twister-expander-content-size_name  #tp-inline-twister-dim-values-container ul li .swatch-title-text-container #apex_price .aok-offscreen")
import json
import re

def extract_variants(soup):
    variants = []

    # 1️⃣ Find the parent container
    container = soup.find('div', id='inline-twister-expander-content-size_name')
    print("second-step")
    
    if not container:
        
        return variants

    # 2️⃣ Find all <ul> inside the container (#tp-inline-twister-dim-values-container)
    for ul in container.find_all('div', id='tp-inline-twister-dim-values-container'):
        # 3️⃣ Loop through each <li>
        
        
        for li in ul.find_all('li'):
            # 4️⃣ Get the variant name (.swatch-title-text-container)
            name_div = li.find('div', class_='swatch-title-text-container')
            name = name_div.get_text(strip=True) if name_div else None
            # 5️⃣ Get the variant price (#apex_price .aok-offscreen)
            price_span = li.find('span', class_='aok-offscreen')

            price = re.sub(r'[^\d.]', '', price_span.get_text(strip=True)) if price_span else None

            if name:
                variants.append({
                    'name': name,
                    'price': price
                })
    print(variants)
    return variants

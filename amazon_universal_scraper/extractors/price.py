import re

def extract_price(soup):
    # find the main price container
    container = soup.find('div', id='corePriceDisplay_desktop_feature_div')
    if container:
        # find all spans with class 'aok-offscreen' inside container
        for span in container.find_all('span', class_='aok-offscreen'):
            text = span.get_text(strip=True)
            if '$' in text:
                # remove all characters except digits and dot
                value = re.sub(r'[^\d.]', '', text)
                if value:
                    return value
    return None

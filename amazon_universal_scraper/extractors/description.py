def extract_description(soup):
    # 1️⃣ Try feature bullets first
    bullets_container = soup.find('div', id='feature-bullets')
    if bullets_container:
        # get all <li> inside <ul> and combine their text
        bullets = bullets_container.find_all('li')
        if bullets:
            return ' '.join(li.get_text(' ', strip=True) for li in bullets)

    # 2️⃣ Fallback: look for long <p> tags
    for p in soup.find_all('p'):
        text = p.get_text(strip=True)
        if len(text) > 150:  # arbitrary threshold for meaningful description
            return text

    # 3️⃣ Nothing found
    return None

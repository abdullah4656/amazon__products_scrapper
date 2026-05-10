def extract_title(soup):
    title_tag = soup.find('span', id='productTitle')
    if title_tag:
        # remove leading/trailing spaces
        return title_tag.text.strip()
    return None

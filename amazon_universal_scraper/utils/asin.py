import re

def extract_asin(url):
    m=re.search(r'/dp/([A-Z0-9]{10})',url)
    return m.group(1) if m else 'unknown_asin'
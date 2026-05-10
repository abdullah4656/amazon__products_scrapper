import os

def save_html(asin,html):
    os.makedirs('raw_pages',exist_ok=True)
    open(f'raw_pages/{asin}.html','w',encoding='utf-8').write(html)
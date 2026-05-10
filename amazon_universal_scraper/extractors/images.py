def extract_images(soup):
    images = []
    container = soup.find('div', id='imageBlock')
    if container:
        main_container = container.find('div', id='main-image-container')
        if main_container:
            # loop through all <li> inside main container
            for li in main_container.find_all('li'):
                wrapper = li.find('div', class_='imgTagWrapper')
              
                if wrapper:
                    img = wrapper.find('img')
                    if img:
                        # prefer high-res if available
                        src = img.get('data-old-hires') or img.get('src')
                        if src:
                            images.append(src)
    return list(set(images))  # remove duplicates

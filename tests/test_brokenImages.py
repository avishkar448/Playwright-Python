
from urllib.parse import urljoin

from playwright.async_api import Page, expect


def test_broken_images(page: Page):
    page.goto("https://practice-automation.com/broken-images/")
    page.wait_for_timeout(5000)
    images = page.locator("img")
    broken_images = []

    for i in range(images.count()):
        src = images.nth(i).get_attribute("src")

        if not src:
            continue
        image_url = urljoin(page.url,src)

        broken_images.append(image_url)
        response = page.request.get(image_url)

        if  response.status == 404:
            broken_images.append(image_url)

    print(f'\nTotal Broken Images: {len(broken_images)}')

    for url in broken_images:
        print(f"Broken Image image: {url}")

    assert True





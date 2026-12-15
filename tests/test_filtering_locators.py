from playwright.sync_api import Page

def test_filter(page: Page):
    page.goto("https://www.saucedemo.com/")

    page.get_by_role("textbox", name="Username").fill("standard_user")
    page.get_by_label("Password").fill("secret_sauce")
    page.get_by_role("button").click()

    page.locator("#add-to-cart-sauce-labs-backpack").click()

from playwright.sync_api import Page, expect

def test_iframe(page: Page):
    page.goto("https://practice-automation.com/iframes/")

    page.wait_for_timeout(3000)
    top_frame = page.frame_locator("#iframe-1")
    page.wait_for_timeout(3000)
    expect(top_frame.locator("body")).to_contain_text("Playwright")

def test_dropdown(page: Page):
    page.goto("https://practice-automation.com/form-fields/")

    page.wait_for_timeout(3000)
    page.locator("#automation").select_option(value="yes")
    page.wait_for_timeout(3000)
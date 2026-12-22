from playwright.sync_api import Page, expect

def test_slider(page: Page):
    page.goto("http://practice-automation.com/slider/")
    page.wait_for_timeout(3000)
    slider = page.locator("#slideMe")
    #expect(slider).to_have_value("25")
    slider.fill("80")
    page.wait_for_timeout(3000)
    expect(slider).to_have_value("80")
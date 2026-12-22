from playwright.sync_api import Page, expect

def test_dashboard(logged_in_page):

    expect(logged_in_page.locator("h6")).to_have_text("Dashboard")
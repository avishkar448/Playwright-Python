from playwright.sync_api import Page, expect

def test_reuse_login(page: Page):
    context = page.context.browser.new_context(storage_state="state.json")
    page = context.new_page()
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index")
    page.wait_for_timeout(5000)
    expect(page.get_by_role("heading", name="Dashboard")).to_be_visible()


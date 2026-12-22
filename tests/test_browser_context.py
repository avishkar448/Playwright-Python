from playwright.sync_api import Page


def test_browser_context(page):
    browser = page.context.browser

    context1 = browser.new_context()
    page1 = context1.new_page()

    page1.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    page1.get_by_role("textbox", name="Username").fill("Admin")
    page1.get_by_placeholder("Password").fill("admin123")
    page1.get_by_role("button", name="Login").click()
    page1.wait_for_timeout(5000)

    context2 = browser.new_context()
    page2 = context2.new_page()

    page2.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    page2.get_by_role("textbox", name="Username").fill("Admin")
    page2.get_by_placeholder("Password").fill("admin123")
    page2.get_by_role("button", name="Login").click()
    page2.wait_for_timeout(5000)

    page1.close()
    page2.close()
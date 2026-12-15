from playwright.sync_api import Page

def test_login(page: Page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    page.locator("input[placeholder='Username']").fill("Admin")
    page.locator("input[placeholder='Password']").fill("admin123")
    page.locator("//button[normalize-space()='Login']").click()





from playwright.sync_api import Page

def test_login(page: Page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    page.get_by_role("textbox", name="Username").fill("Admin")
    page.get_by_placeholder("Password").fill("admin123")
    page.get_by_role("button", name="Login").click()

    page.context.storage_state(path="state.json")

    page.get_by_text("John Doe", exact=True).click()
    page.get_by_text("Logout").click()



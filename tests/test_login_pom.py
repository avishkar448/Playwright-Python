from playwright.sync_api import Page, expect
from pages import Login_Page

def test_login_pom(page: Page):
    login = Login_Page(page)
    login.open()
    login.login("Admin","admin123")
    expect(login.page.get_by_role("heading", name="Dashboard")).to_be_visible()
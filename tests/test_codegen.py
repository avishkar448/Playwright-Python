import re
from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://demowebshop.tricentis.com/")
    page.get_by_role("link", name="Log in").click()
    page.get_by_role("textbox", name="Email:").fill("rrr987@gmail.com")
    page.get_by_role("textbox", name="Password:").fill("123456")
    page.get_by_role("button", name="Log in").click()
    expect(page.locator("body")).to_match_aria_snapshot("- link \"Log out\":\n  - /url: /logout")

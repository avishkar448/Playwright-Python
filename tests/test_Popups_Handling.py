from playwright.sync_api import Page, expect


def test_Alert_Popup(page: Page):
    page.goto("https://practice-automation.com/popups/")

    page.get_by_text("Alert Popup").click()
    page.wait_for_timeout(5000)
    page.once('dialog', lambda dialog: dialog.accept())
    page.wait_for_timeout(5000)


def test_Confirm_Popup(page: Page):
    page.goto("https://practice-automation.com/popups/")

    page.get_by_text("Confirm Popup").click()
    page.wait_for_timeout(5000)
    page.once('dialog', lambda dialog: dialog.dismiss())
    page.wait_for_timeout(5000)
    expect(page.locator("#confirmResult")).to_have_text("Cancel it is!")


def test_Prompt_Popup(page: Page):
    page.goto("https://practice-automation.com/popups/")

    page.once('dialog', lambda dialog: dialog.accept("Avishkar"))
    page.wait_for_timeout(5000)
    page.get_by_text("Prompt Popup").click()
    page.wait_for_timeout(5000)

    expect(page.locator("#promptResult")).to_have_text("Nice to meet you, Avishkar!")

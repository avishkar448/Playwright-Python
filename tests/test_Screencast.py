from playwright.sync_api import Page

def test_screencast(page: Page):

    page.set_viewport_size({
        "width": 1920,
        "height": 1080,
    })
    page.wait_for_timeout(3000)

    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    page.wait_for_timeout(3000)

    page.screencast.start(path="videos/screencast.webm")

    page.wait_for_timeout(3000)

    page.screencast.show_actions(
        position="top-right",
        duration=2000,
        font_size= 22
    )

    page.screencast.show_chapter(
        title="Orange hrm Screencast Demo",
        description="This is demo chapter",
        duration=5000
    )

    page.get_by_role("textbox", name="Username").fill("Admin")
    page.get_by_role("textbox", name="Password").fill("admin123")
    page.get_by_role("button", name="Login").click()
    page.screencast.stop()
    page.wait_for_timeout(3000)
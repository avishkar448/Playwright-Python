import os
from playwright.sync_api import Page, expect

def test_download(page:Page):
    page.goto("https://practice-automation.com/file-download/")
    page.wait_for_timeout(3000)
    with page.expect_download() as download_info:
        page.get_by_role("link", name="Download").nth(2).click()

    download = download_info.value
    download_path = os.path.join(os.getcwd(), download.suggested_filename)
    download.save_as(download_path)
    expected_name = "test.pdf"
    assert download.suggested_filename == expected_name
    file_name_only , file_extension = os.path.splitext(download.suggested_filename)
    assert file_extension == ".pdf"
    file_size = os.path.getsize(download_path)
    size_in_kb = round(file_size/1024,2)
    expected_size_kb = 205.74
    assert size_in_kb == expected_size_kb
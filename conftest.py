
import pytest


def pytest_html_report_title(report):
    report.title = "Playwright Automation Test Report"


# Add custom environment information
def pytest_metadata(metadata):
    metadata["Project"] = "Playwright Automation"
    metadata["Framework"] = "Pytest + Playwright"
    metadata["Environment"] = "QA"
    metadata["Browser"] = "Chromium"


# Capture screenshot when test fails
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")

        if page:
            try:
                screenshot = page.screenshot()

                extras = getattr(report, "extras", [])
                extras.append(
                    pytest_html.extras.png(
                        screenshot,
                        name="Failure Screenshot"
                    )
                )

                report.extras = extras

            except Exception as e:
                print(f"Screenshot error: {e}")

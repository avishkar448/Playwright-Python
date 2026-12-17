from playwright.sync_api import Page, expect


def test_calender(page: Page):
    exp_year = "2028"
    exp_month = "April"
    exp_day = "21"
    exp_hour = "10"
    exp_minute = "30"
    exp_am_pm = "PM"

    page.goto("https://automationtesting.co.uk/datepicker.html")

    page.wait_for_timeout(3000)

    date_Picker = page.get_by_role("textbox", name="Please select Date Time")
    date_Picker.click()

    #Month
    while True:
        current_Month = page.locator(".cur-month").first.inner_text()

        if exp_month in current_Month:
            break

        page.get_by_role("img").first.click()

    # Year
    curr_year = page.locator(".numInput.cur-year").first
    curr_year.fill(exp_year)
    curr_year.press("Enter")

    # Day
    page.locator(
        f'.fl atpickr-day[aria-label="{exp_month} {int(exp_day)}, {exp_year}"]'
    ).click()

    # hours
    curr_hours = page.locator(".numInput.flatpickr-hour").first
    curr_hours.click()
    curr_hours.press("Control+A")
    curr_hours.type(exp_hour)

    # min
    curr_min = page.locator(".numInput.flatpickr-minute").first
    curr_min.click()
    curr_min.press("Control+A")
    curr_min.type(exp_minute)

    # AM_PM
    am_pm = page.locator(".flatpickr-am-pm").first
    current_Value = am_pm.text_content()
    if current_Value != exp_am_pm:
        am_pm.click()

    page.wait_for_timeout(5000)

    selected_value = date_Picker.input_value()
    print("Selected Date Time: ", selected_value)
    assert exp_year in selected_value
    assert exp_month in selected_value
    assert exp_day in selected_value
    expect(date_Picker).not_to_be_empty()


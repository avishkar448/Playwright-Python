import json
from playwright.sync_api import Page, expect

def test_mock_user(page: Page):
    mock_data={
        "id": 120,
        "email":"avishkar120@example.com",
        "name":"avishkar",
        "status":"active"
    }

    page.route("**/public/v3/users", lambda route: route.fulfill(
        status=201,
        content_type="application/json",
        body=json.dumps(mock_data)
    ))
    with page.expect_response("**/public/v3/users") as response_info:
        page.evaluate("""
                      fetch("https://gorest.co.in/public/v3/users",{method:"POST"})
                      """)

    body = response_info.value.json()

    print(body)
    assert response_info.value.status == 201
    assert body["id"] == 120


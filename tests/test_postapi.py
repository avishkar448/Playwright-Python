import os
from urllib import request, response

import time
from playwright.sync_api import Playwright

def test_user(playwright: Playwright):
    request =playwright.request.new_context()
    url = "https://gorest.co.in/public/v3/users"

#Dynamic email
    email = f"avishkar{int(time.time())}@example.com"
    print(email)

    headers = {
        "Accept": "application/json",
        "Authorization": "Bearer gorest_KGaiAnlU5n7XQC41fxcGiCvDttvQcWz9MWuFVxXEwKa2erb0m"
    }

    payload = {
        "email":"avishkar120@example.com",
        "name":"avishkar",
        "status":"active"
    }

    response = request.post(url, headers=headers, data=payload)
    user = response.json()
    print(user)
    assert response.status == 201

    assert user["name"] == payload["name"]
    assert user["email"] == payload["email"]
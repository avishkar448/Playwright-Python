from playwright.sync_api import Playwright

def test_getapi_chaining(playwright: Playwright):
    request = playwright.request.new_context()
    url = "https://gorest.co.in/public/v3/users"

    response = request.get(url,headers={
        "content-type":"application/json",
    } )

    assert response.status ==  200
    assert response.ok

    users = response.json()
    assert len(users["data"]) > 0
   # print(users)

    user_data = users["data"][2]
    user_id = user_data["id"]
    print(user_id)

    response2 = request.get(f"https://gorest.co.in/public/v3/users/{user_id}",
        headers={
            "content-type": "application/json",
        }
    )

    user = response2.json()
    print(user)






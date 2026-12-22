from playwright.sync_api import Playwright

def test_getapi(playwright: Playwright):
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

    user = users["data"][2]
    print(user)
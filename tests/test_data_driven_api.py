import csv

from playwright.sync_api import Playwright

def read_users_from_csv(file_path):
    with open(file_path, mode='r',encoding="utf-8") as file:
        return list(csv.DictReader(file))


def test_data_driven_user(playwright: Playwright):
    request =playwright.request.new_context()
    url = "https://gorest.co.in/public/v3/users"
    users = read_users_from_csv("data/users.csv")



    for user_data in users:
        payload = {
            "name": user_data["name"],
            "email": user_data["email"],
            "status": user_data["status"]
        }

        headers = {
            "Accept": "application/json",
            "Authorization": "Bearer gorest_KGaiAnlU5n7XQC41fxcGiCvDttvQcWz9MWuFVxXEwKa2erb0m"
        }


        response = request.post(url, headers=headers, data=payload)
        user = response.json()
        print(user)

        assert response.status == 201

        assert user["name"] == payload["name"]
        assert user["email"] == payload["email"]







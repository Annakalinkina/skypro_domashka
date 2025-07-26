import requests

base_url = "https://ru.yougile.com/api-v2/projects"
tokken = "FSCphwfyxczyLuKS65z8KW6fAfAEc7HQvuEq8T+1da9tPk99riVJdzuwk+T+6sMq"


def test_creating_positive():
    body = {
        "title": "project_life",
        "users": {
            "70d2ca5e-ae96-443b-b71d-da005d6e901d": "admin"
        }
    }
    my_headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {tokken}"
    }

    response = requests.post(base_url, json=body, headers=my_headers)
    assert response.status_code == 201


def test_creating_negative():
    body = {
        "title": "",
        "users": {
            "70d2ca5e-ae96-443b-b71d-da005d6e901d": "admin"
        }
    }
    my_headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {tokken}"
    }

    response = requests.post(base_url, json=body, headers=my_headers)
    assert response.status_code == 400


def test_change_positive():
    body = {
        "title": "project_2",
        "users": {
            "70d2ca5e-ae96-443b-b71d-da005d6e901d": "admin"
        }
    }
    my_headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {tokken}"
    }
    new_body = {
        "title": "project_3"
    }

    response = requests.post(base_url, json=body, headers=my_headers)
    new_id = response.json()["id"]
    print(new_id)

    new_response = requests.put(
        base_url+"/"+new_id, json=new_body, headers=my_headers)
    assert new_response.status_code == 200


def test_change_negative():
    body = {
        "title": "project_2",
        "users": {
            "70d2ca5e-ae96-443b-b71d-da005d6e901d": "admin"
        }
    }
    my_headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {tokken}"
    }
    new_body = {
        "title": ""
    }

    response = requests.post(base_url, json=body, headers=my_headers)
    new_id = response.json()["id"]

    new_response = requests.put(
        base_url+"/"+new_id, json=new_body, headers=my_headers)
    assert new_response.status_code == 400


def test_receiving_positive():
    body = {
        "title": "project_4",
        "users": {
            "70d2ca5e-ae96-443b-b71d-da005d6e901d": "admin"
        }
    }
    my_headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {tokken}"
    }
    response = requests.post(base_url, json=body, headers=my_headers)
    new_id = response.json()["id"]

    new_response = requests.get(base_url+"/"+new_id, headers=my_headers)
    assert new_response.status_code == 200
    assert new_response.json()["title"] == "project_4"


def test_receiving_negative():
    body = {
        "title": "project_4",
        "users": {
            "70d2ca5e-ae96-443b-b71d-da005d6e901d": "admin"
        }
    }
    my_headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {tokken}"
    }
    response = requests.post(base_url, json=body, headers=my_headers)
    new_id = response.json()["id"]

    new_response = requests.get(base_url+""+new_id, headers=my_headers)
    assert new_response.status_code == 404
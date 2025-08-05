import os
import requests
import pytest

base_url = "https://ru.yougile.com/api-v2/projects"
token = os.getenv("API_TOKEN")


@pytest.fixture
def my_headers():
    return {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {token}"
    }


def test_creating_positive(my_headers):
    body = {
        "title": "valid_project_name",
        "users": {
            "valid_user_id": "admin"
        }
    }
    response = requests.post(base_url,json=body,headers=my_headers)
    assert response.status_code == 201
    assert "id" in response.json()


def test_creating_negative(my_headers):
    body = {
        "title": "",
        "users": {
            "70d2ca5e-ae96-443b-b71d-da005d6e901d": "admin"
        }
    }
    response = requests.post(base_url,json=body,headers=my_headers)
    assert response.status_code == 400


def test_change_positive(my_headers):
    body = {
        "title": "project_2",
        "users": {
            "70d2ca5e-ae96-443b-b71d-da005d6e901d": "admin"
        }
    }
    response = requests.post(base_url,json=body,headers=my_headers)
    assert response.status_code == 201
    assert "id" in response.json()

    new_id = response.json()["id"]
    new_body = {
        "title": "project_3"
    }
    new_response = requests.put(f"{base_url}/{new_id}", json=new_body, headers=my_headers)
    assert new_response.status_code == 200


def test_change_negative(my_headers):
    body = {
        "title": "project_2",
        "users": {
            "70d2ca5e-ae96-443b-b71d-da005d6e901d": "admin"
        }
    }
    response = requests.post(base_url,json=body,headers=my_headers)
    assert response.status_code == 201
    assert "id" in response.json()

    new_id = response.json()["id"]
    new_body = {
        "title": ""
    }
    new_response = requests.put(f"{base_url}/{new_id}",json=new_body,headers=my_headers)
    assert new_response.status_code == 400


def test_receiving_positive(my_headers):
    body = {
        "title": "project_4",
        "users": {
            "70d2ca5e-ae96-443b-b71d-da005d6e901d": "admin"
        }
    }
    response = requests.post(base_url,json=body,headers=my_headers)
    assert response.status_code == 201
    assert "id" in response.json()

    new_id = response.json()["id"]
    new_response = requests.get(f"{base_url}/{new_id}", headers=my_headers)
    assert new_response.status_code == 200
    assert new_response.json()["title"] == "project_4"


def test_receiving_negative(my_headers):
    body = {
        "title": "project_4",
        "users": {
            "70d2ca5e-ae96-443b-b71d-da005d6e901d": "admin"
        }
    }
    response = requests.post(base_url,json=body,headers=my_headers)
    assert response.status_code == 201
    assert "id" in response.json()

    new_id = response.json()["id"]
    new_response = requests.get(f"{base_url}/{new_id}", headers=my_headers)
    assert new_response.status_code == 404
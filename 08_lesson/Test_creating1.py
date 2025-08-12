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

def remove_project(project_id, my_headers):
    """Удаляет проект по ID."""
    body_del = {"deleted": True}
    requests.put(f"{base_url}/{project_id}", json=body_del, headers=my_headers)

def test_creating_positive(my_headers):
    body = {
        "title": "Мой тестовый проект",
        "users": {
            "6055c000-2bb9-4739-ba30-4e2f05a0de7a": "admin"
        }
    }

    response = requests.post(base_url, json=body, headers=my_headers)
    project_id = response.json()["id"]

    assert response.status_code == 201
    assert project_id

    remove_project(project_id, my_headers)

def test_creating_negative(my_headers):
    body = {
        "title": "creating_negative",
        "users": {
            "invalid_user_id": "admin"
        }
    }
    response = requests.post(base_url, json=body, headers=my_headers)
    assert response.status_code == 400

def test_change_positive(my_headers):
    body = {
        "title": "project_2"
    }
    response = requests.post(base_url, json=body, headers=my_headers)
    assert response.status_code == 201
    project_id = response.json()["id"]

    new_body = {"title": "project_3"}
    new_response = requests.put(f"{base_url}/{project_id}", json=new_body, headers=my_headers)
    assert new_response.status_code == 200

    remove_project(project_id, my_headers)

def test_change_negative(my_headers):
    body = {
        "title": "project_2",
        "users": {
            "70d2ca5e-ae96-443b-b71d-da005d6e901d": "admin"
        }
    }
    response = requests.post(base_url, json=body, headers=my_headers)
    assert response.status_code == 201
    project_id = response.json()["id"]

    new_body = {
        "title": ""
    }
    new_response = requests.put(f"{base_url}/{project_id}", json=new_body, headers=my_headers)
    assert new_response.status_code == 400

    remove_project(project_id, my_headers)

def test_receiving_positive(my_headers):
    body = {
        "title": "project_4",
        "users": {
            "70d2ca5e-ae96-443b-b71d-da005d6e901d": "admin"
        }
    }
    response = requests.post(base_url, json=body, headers=my_headers)
    assert response.status_code == 201
    project_id = response.json()["id"]

    new_response = requests.get(f"{base_url}/{project_id}", headers=my_headers)
    assert new_response.status_code == 200
    assert new_response.json()["title"] == "project_4"

    remove_project(project_id, my_headers)

def test_receiving_negative(my_headers):
    response = requests.get(f"{base_url}/wrong_id", headers=my_headers)
    expected_response = {
        "statusCode": 404,
        "message": "Проект не найден",
        "error": "Not Found"
    }

    assert response.status_code == 404
    assert response.json() == expected_response

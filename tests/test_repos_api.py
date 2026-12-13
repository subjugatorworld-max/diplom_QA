import allure
import pytest
import requests
import testit
from faker import Faker

fake = Faker()


# 1. TC-01: Создание и получение публичного репозитория
@allure.feature("Управление репозиториями (CRUD)")
@allure.title("TC-01: Создание и получение репозитория через API")
@pytest.mark.smoke
@pytest.mark.api
@testit.workItemId("4")
@testit.displayName("TC-01: Создание и получение репозитория через API")
def test_create_and_get_repository(api_client, github_username):
    repo_name = f"qa-api-{fake.slug()}-{fake.random_int(100, 999)}"

    create_resp = api_client.create_repo(name=repo_name, private=False)
    assert create_resp.status_code == 201
    assert create_resp.json()["name"] == repo_name

    try:
        get_resp = api_client.get_repo(
            owner=github_username,
            repo=repo_name,
        )
        assert get_resp.status_code == 200
        assert get_resp.json()["private"] is False
    finally:
        api_client.delete_repo(owner=github_username, repo=repo_name)


# 2. TC-02: Попытка создания репозитория с дублирующимся именем
@allure.feature("Управление репозиториями (CRUD)")
@allure.title("TC-02: Ошибка при создании дубликата репозитория")
@pytest.mark.api
@testit.workItemId("5")
@testit.displayName("TC-02: Ошибка при создании дубликата репозитория")
def test_create_duplicate_repository_fails(api_client, temp_repo):
    existing_name = temp_repo["name"]

    dup_resp = api_client.create_repo(name=existing_name, private=False)
    assert dup_resp.status_code == 422


# 3. TC-10: Удаление репозитория через API и проверка недоступности
@allure.feature("Управление репозиториями (CRUD)")
@allure.title("TC-10: Удаление репозитория и проверка статуса 404")
@pytest.mark.smoke
@pytest.mark.api
@testit.workItemId("7")
@testit.displayName("TC-10: Удаление репозитория и проверка статуса 404")
def test_delete_repository(api_client, github_username):
    repo_name = f"qa-del-{fake.slug()}-{fake.random_int(100, 999)}"
    create_resp = api_client.create_repo(name=repo_name)
    assert create_resp.status_code == 201

    del_resp = api_client.delete_repo(owner=github_username, repo=repo_name)
    assert del_resp.status_code == 204

    get_resp = api_client.get_repo(owner=github_username, repo=repo_name)
    assert get_resp.status_code == 404


# 4. TC-11: Попытка создания репозитория без токена авторизации
@allure.feature("Управление репозиториями (CRUD)")
@allure.title("TC-11: Ошибка 401 при создании репозитория без токена")
@pytest.mark.api
@testit.workItemId("8")
@testit.displayName("TC-11: Ошибка 401 при создании репозитория без токена")
def test_create_repo_unauthorized_fails(api_client):
    url = f"{api_client.base_url}/user/repos"
    headers = {"Accept": "application/vnd.github+json"}

    response = requests.post(
        url,
        json={"name": "unauth-test-repo"},
        headers=headers,
    )
    assert response.status_code == 401


# 5. TC-06: Попытка создания Issue без обязательного поля title
@allure.feature("Управление задачами (Issues)")
@allure.title("TC-06: Ошибка при создании Issue без поля title")
@pytest.mark.api
@testit.workItemId("11")
@testit.displayName("TC-06: Ошибка при создании Issue без поля title")
def test_create_issue_without_title_fails(
    api_client,
    github_username,
    temp_repo,
):
    repo_name = temp_repo["name"]
    url = (
        f"{api_client.base_url}/repos/"
        f"{github_username}/{repo_name}/issues"
    )

    response = api_client.session.post(
        url,
        json={"body": "Description without title"},
    )
    assert response.status_code == 422

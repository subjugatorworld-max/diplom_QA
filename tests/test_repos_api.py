import allure
import pytest
import requests
import testit
from faker import Faker

fake = Faker()


# 1. TC-01: Создание и получение публичного репозитория
@allure.feature("Управление репозиториями (CRUD)")
@allure.story("Создание и чтение репозитория")
@allure.title("TC-01: Создание и получение репозитория через API")
@pytest.mark.smoke
@pytest.mark.api
@testit.workItemId("4")
@testit.displayName("TC-01: Создание и получение репозитория через API")
def test_create_and_get_repository(api_client, github_username):
    repo_name = f"qa-api-{fake.slug()}-{fake.random_int(100, 999)}"

    with allure.step("Отправить POST /user/repos для создания репозитория"):
        create_resp = api_client.create_repo(name=repo_name, private=False)
        assert create_resp.status_code == 201
        assert create_resp.json()["name"] == repo_name

    try:
        with allure.step("Получить данные созданного репозитория по API"):
            get_resp = api_client.get_repo(
                owner=github_username,
                repo=repo_name,
            )
            assert get_resp.status_code == 200
            assert get_resp.json()["private"] is False
    finally:
        with allure.step("Удалить временный репозиторий после теста"):
            api_client.delete_repo(owner=github_username, repo=repo_name)


# 2. TC-02: Попытка создания репозитория с дублирующимся именем
@allure.feature("Управление репозиториями (CRUD)")
@allure.story("Валидация при создании репозитория")
@allure.title("TC-02: Ошибка при создании дубликата репозитория")
@pytest.mark.api
@testit.workItemId("5")
@testit.displayName("TC-02: Ошибка при создании дубликата репозитория")
def test_create_duplicate_repository_fails(api_client, temp_repo):
    existing_name = temp_repo["name"]

    with allure.step("Повторно создать репозиторий с существующим именем"):
        dup_resp = api_client.create_repo(name=existing_name, private=False)

    with allure.step("Проверить статус 422 Unprocessable Entity"):
        assert dup_resp.status_code == 422


# 3. TC-10: Удаление репозитория через API и проверка недоступности
@allure.feature("Управление репозиториями (CRUD)")
@allure.story("Удаление репозитория")
@allure.title("TC-10: Удаление репозитория и проверка статуса 404")
@pytest.mark.smoke
@pytest.mark.api
@testit.workItemId("7")
@testit.displayName("TC-10: Удаление репозитория и проверка статуса 404")
def test_delete_repository(api_client, github_username):
    repo_name = f"qa-del-{fake.slug()}-{fake.random_int(100, 999)}"

    with allure.step("Создать временный репозиторий для удаления"):
        create_resp = api_client.create_repo(name=repo_name)
        assert create_resp.status_code == 201

    with allure.step("Удалить репозиторий через DELETE /repos"):
        del_resp = api_client.delete_repo(
            owner=github_username,
            repo=repo_name,
        )
        assert del_resp.status_code == 204

    with allure.step("Проверить статус 404 при повторном GET-запросе"):
        get_resp = api_client.get_repo(owner=github_username, repo=repo_name)
        assert get_resp.status_code == 404


# 4. TC-11: Попытка создания репозитория без токена авторизации
@allure.feature("Управление репозиториями (CRUD)")
@allure.story("Авторизация и безопасность API")
@allure.title("TC-11: Ошибка 401 при создании репозитория без токена")
@pytest.mark.api
@testit.workItemId("8")
@testit.displayName("TC-11: Ошибка 401 при создании репозитория без токена")
def test_create_repo_unauthorized_fails(api_client):
    url = f"{api_client.base_url}/user/repos"
    headers = {"Accept": "application/vnd.github+json"}

    with allure.step("Отправить POST /user/repos без заголовка токена"):
        response = requests.post(
            url,
            json={"name": "unauth-test-repo"},
            headers=headers,
        )

    with allure.step("Проверить статус 401 Unauthorized"):
        assert response.status_code == 401


# 5. TC-06: Попытка создания Issue без обязательного поля title
@allure.feature("Управление задачами (Issues)")
@allure.story("Валидация при создании задачи")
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

    with allure.step("Отправить запрос создания Issue без поля title"):
        response = api_client.session.post(
            url,
            json={"body": "Description without title"},
        )

    with allure.step("Проверить статус 422 Unprocessable Entity"):
        assert response.status_code == 422

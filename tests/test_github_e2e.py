import allure
import pytest
import testit
from faker import Faker
from pages.repo_page import RepoPage

fake = Faker()


# 6. TC-03: Обновление описания репозитория через API и проверка в UI
@allure.feature("Управление репозиториями (CRUD)")
@allure.story("Редактирование метаданных репозитория")
@allure.title(
    "TC-03: Обновление описания репозитория через API и проверка в UI"
)
@pytest.mark.e2e
@pytest.mark.ui
@testit.workItemId("6")
@testit.displayName(
    "TC-03: Обновление описания репозитория через API и проверка в UI"
)
def test_update_repo_description_api_to_ui(
    api_client,
    github_username,
    temp_repo,
    driver,
):
    repo_name = temp_repo["name"]
    repo_url = temp_repo["html_url"]
    new_description = f"Updated QA description {fake.random_int(1000, 9999)}"

    with allure.step("Обновить описание репозитория через PATCH API"):
        patch_resp = api_client.update_repo(
            owner=github_username,
            repo=repo_name,
            description=new_description,
        )
        assert patch_resp.status_code == 200

    with allure.step("Открыть страницу репозитория и проверить описание"):
        repo_page = RepoPage(driver)
        repo_page.open(repo_url)
        assert repo_page.is_description_displayed(new_description)


# 7. TC-04: Создание Issue через API и проверка во вкладке Issues
@allure.feature("Управление задачами (Issues)")
@allure.story("Создание задачи и отображение в UI")
@allure.title(
    "TC-04: Отображение созданного через API Issue в интерфейсе GitHub"
)
@pytest.mark.e2e
@pytest.mark.ui
@testit.workItemId("9")
@testit.displayName(
    "TC-04: Отображение созданного через API Issue в интерфейсе GitHub"
)
def test_issue_created_via_api_is_visible_in_ui(
    api_client,
    github_username,
    temp_repo,
    driver,
):
    repo_name = temp_repo["name"]
    repo_url = temp_repo["html_url"]
    issue_title = f"Bug report: {fake.sentence(nb_words=4)}"

    with allure.step("Создать новую задачу Issue через REST API"):
        issue_response = api_client.create_issue(
            owner=github_username,
            repo=repo_name,
            title=issue_title,
            body="Created automatically via GitHub REST API",
        )
        assert issue_response.status_code == 201

    with allure.step("Открыть репозиторий и перейти во вкладку Issues"):
        repo_page = RepoPage(driver)
        repo_page.open(repo_url)
        assert repo_page.get_repo_name() == repo_name
        repo_page.open_issues_tab()

    with allure.step("Проверить отображение созданной задачи в списке"):
        assert repo_page.is_issue_displayed(issue_title)

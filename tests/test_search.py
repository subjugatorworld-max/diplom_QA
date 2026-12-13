import allure
import pytest
import testit
from pages.search_page import SearchPage


# 8. TC-07: Поиск публичных репозиториев по ключевому слову через API
@allure.feature("Поиск по репозиториям и задачам")
@allure.title("TC-07: Поиск публичных репозиториев через REST API")
@pytest.mark.smoke
@pytest.mark.api
@testit.workItemId("13")
@testit.displayName("TC-07: Поиск публичных репозиториев через REST API")
def test_search_repositories_api(api_client):
    query = "pytest"
    response = api_client.search_repositories(query=query, per_page=5)

    assert response.status_code == 200, (
        f"Ожидался статус 200, получен {response.status_code}"
    )
    data = response.json()
    assert data["total_count"] > 0, (
        "Количество найденных репозиториев должно быть больше 0"
    )
    assert len(data["items"]) == 5, (
        "Ожидалось ровно 5 элементов на странице"
    )


# 9. TC-08: Поиск репозитория через веб-интерфейс GitHub
@allure.feature("Поиск по репозиториям и задачам")
@allure.title("TC-08: Поиск репозитория через веб-интерфейс GitHub")
@pytest.mark.smoke
@pytest.mark.ui
@testit.workItemId("14")
@testit.displayName("TC-08: Поиск репозитория через веб-интерфейс GitHub")
def test_search_repositories_ui(driver):
    query = "selenium"
    search_page = SearchPage(driver)
    search_page.open_search(query=query, search_type="repositories")

    titles = search_page.get_result_titles()
    assert len(titles) > 0, "Список результатов поиска на странице пуст"
    assert any(query in title for title in titles), (
        f"Ни один из заголовков {titles} не содержит слово '{query}'"
    )


# 10. TC-09: Поиск по несуществующему запросу (API + UI)
@allure.feature("Поиск по репозиториям и задачам")
@allure.title("TC-09: Поиск несуществующего репозитория через API и UI")
@pytest.mark.api
@pytest.mark.ui
@testit.workItemId("15")
@testit.displayName(
    "TC-09: Поиск несуществующего репозитория через REST API и UI"
)
def test_search_nonexistent_repository(api_client, driver):
    query = "zzzzxxxxnonexistentrepo999888777"

    # Проверка через API
    response = api_client.search_repositories(query=query)
    assert response.status_code == 200
    data = response.json()
    assert data["total_count"] == 0
    assert data["items"] == []

    # Проверка через UI
    search_page = SearchPage(driver)
    search_page.open_search(query=query, search_type="repositories")
    assert search_page.is_empty_result_displayed()


# 11. TC-13: Поиск открытых задач (Issues) по ключевому слову через API
@allure.feature("Поиск по репозиториям и задачам")
@allure.title("TC-13: Поиск открытых задач Issues через REST API")
@pytest.mark.api
@testit.workItemId("16")
@testit.displayName("TC-13: Поиск открытых задач Issues через REST API")
def test_search_open_issues_api(api_client):
    response = api_client.search_issues(query="pytest state:open", per_page=5)

    assert response.status_code == 200
    data = response.json()
    assert data["total_count"] > 0
    assert all(item["state"] == "open" for item in data["items"])

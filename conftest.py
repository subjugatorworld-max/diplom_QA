import os
import pytest
from dotenv import load_dotenv
from faker import Faker
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from api.github_client import GitHubClient

load_dotenv()
fake = Faker()


@pytest.fixture(scope="session")
def github_username() -> str:
    return os.getenv("GITHUB_USERNAME")


@pytest.fixture(scope="session")
def api_client() -> GitHubClient:
    return GitHubClient(token=os.getenv("GITHUB_TOKEN"))


@pytest.fixture(scope="session")
def temp_repo(api_client, github_username):
    repo_name = f"qa-diploma-{fake.slug()}-{fake.random_int(100, 999)}"
    description = "Temporary repository for automated QA diploma tests"

    response = api_client.create_repo(
        name=repo_name,
        description=description,
        private=False,
    )
    assert response.status_code == 201, (
        f"Не удалось создать репозиторий: {response.text}"
    )
    repo_data = response.json()

    yield repo_data

    api_client.delete_repo(owner=github_username, repo=repo_name)


@pytest.fixture(scope="session")
def driver():
    options = Options()
    options.add_argument("--window-size=1920,1080")
    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()

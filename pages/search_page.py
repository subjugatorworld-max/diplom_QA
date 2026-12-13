from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class SearchPage:
    RESULTS_LIST = (By.CSS_SELECTOR, "[data-testid='results-list']")
    RESULT_LINKS = (
        By.CSS_SELECTOR,
        "[data-testid='results-list'] a[href*='/']",
    )
    EMPTY_STATE_TEXT = (
        By.XPATH,
        "//*[contains(text(), 'did not match any repositories') "
        "or contains(text(), '0 results')]",
    )

    def __init__(self, driver: WebDriver, timeout: int = 20):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open_search(self, query: str, search_type: str = "repositories"):
        base = "https://github.com"
        path = "/search"
        self.driver.get(f"{base}{path}?q={query}&type={search_type}")

    def wait_for_results(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.RESULTS_LIST)
        )

    def get_result_titles(self) -> list[str]:
        self.wait_for_results()
        elements = self.driver.find_elements(*self.RESULT_LINKS)
        return [el.text.strip().lower() for el in elements if el.text.strip()]

    def is_empty_result_displayed(self) -> bool:
        element = self.wait.until(
            EC.visibility_of_element_located(self.EMPTY_STATE_TEXT)
        )
        return element.is_displayed()

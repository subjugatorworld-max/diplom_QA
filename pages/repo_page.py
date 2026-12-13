from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class RepoPage:
    REPO_TITLE = (
        By.CSS_SELECTOR,
        "strong[itemprop='name'] a, #repo-title-component a",
    )
    ISSUES_TAB = (By.CSS_SELECTOR, "a[href$='/issues']")
    TEXT_ON_PAGE = "//*[contains(normalize-space(.), '{}')]"

    def __init__(self, driver: WebDriver, timeout: int = 20):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, repo_url: str):
        self.driver.get(repo_url)

    def get_repo_name(self) -> str:
        element = self.wait.until(
            EC.visibility_of_element_located(self.REPO_TITLE)
        )
        return element.text.strip()

    def is_description_displayed(self, description: str) -> bool:
        locator = (By.XPATH, self.TEXT_ON_PAGE.format(description))

        def _check_with_refresh(driver: WebDriver) -> bool:
            try:
                el = driver.find_element(*locator)
                if el.is_displayed():
                    return True
            except NoSuchElementException:
                pass
            driver.refresh()
            return False

        wait = WebDriverWait(self.driver, 20, poll_frequency=2)
        return wait.until(_check_with_refresh)

    def open_issues_tab(self):
        element = self.wait.until(
            EC.element_to_be_clickable(self.ISSUES_TAB)
        )
        element.click()
        self.wait.until(EC.url_contains("/issues"))

    def is_issue_displayed(self, issue_title: str) -> bool:
        locator = (
            By.XPATH,
            f"//a[contains(normalize-space(.), '{issue_title}')]",
        )

        def _check_issue_with_refresh(driver: WebDriver) -> bool:
            try:
                el = driver.find_element(*locator)
                if el.is_displayed():
                    return True
            except NoSuchElementException:
                pass
            driver.refresh()
            return False

        wait = WebDriverWait(self.driver, 20, poll_frequency=2)
        return wait.until(_check_issue_with_refresh)

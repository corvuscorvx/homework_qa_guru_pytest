from selenium.webdriver.common.by import By


class GitHubPage:
    DESKTOP_SIGN_IN = (By.CSS_SELECTOR, "a[class*='signInDesktop']")
    MOBILE_SIGN_IN = (By.CSS_SELECTOR, "a[data-analytics-event*='sign_in']:not([class*='signInDesktop'])")

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get("https://github.com")

    def click_desktop_sign_in(self):
        self.driver.find_element(*self.DESKTOP_SIGN_IN).click()

    def click_mobile_sign_in(self):
        self.driver.find_element(*self.MOBILE_SIGN_IN).click()

    def get_current_url(self):
        return self.driver.current_url
